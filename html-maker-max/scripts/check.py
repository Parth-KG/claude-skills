#!/usr/bin/env python3
"""Pre-delivery check for a page built from the html-maker scaffold.

    python3 scripts/check.py /mnt/user-data/outputs/page.html
    python3 scripts/check.py --partial /mnt/user-data/outputs/page.html   # at a continue stop

Catches what a multi-message build actually gets wrong: a section that never
got filled, a nav link pointing at nothing, an id used twice, a tag left open,
code pasted without escaping, a card the tracker can't read. Exit code 0 =
ship it, 1 = fix it first. Findings are ERROR (blocks delivery) or WARN (look,
then decide).

--partial is for the stops between `continue` passes: remaining FILL markers
are listed as PENDING instead of failing, and empty sections that are still
waiting for their cards don't warn. Everything already built is checked in
full. The final run before delivery is always without --partial.

No third-party imports — stdlib only, so it runs anywhere.
"""

import json
import re
import sys
from collections import Counter
from html.parser import HTMLParser

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input",
        "link", "meta", "param", "source", "track", "wbr"}
# parsers auto-close these; unbalanced ones are not worth reporting
SELF_HEALING = {"p", "li", "td", "th", "tr", "option", "thead", "tbody", "tfoot",
                "optgroup", "dt", "dd"}


class Node:
    __slots__ = ("tag", "attrs", "children", "parent", "line", "text")

    def __init__(self, tag, attrs, parent, line):
        self.tag, self.attrs, self.parent, self.line = tag, dict(attrs), parent, line
        self.children, self.text = [], []

    def cls(self):
        return (self.attrs.get("class") or "").split()

    def has(self, c):
        return c in self.cls()

    def walk(self):
        for ch in self.children:
            yield ch
            yield from ch.walk()

    def find(self, pred):
        return [n for n in self.walk() if pred(n)]

    def up(self, pred):
        n = self.parent
        while n is not None:
            if pred(n):
                return n
            n = n.parent
        return None

    def inner_text(self):
        out = list(self.text)
        for ch in self.children:
            out.append(ch.inner_text())
        return "".join(out)


class Tree(HTMLParser):
    """A forgiving DOM: enough structure to query, plus tag-balance problems."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", {}, None, 0)
        self.cur = self.root
        self.stack = []
        self.problems = []
        self.scripts = []          # (attrs, text, line)
        self._script = None

    # an opening tag implicitly closes these open elements first
    CLOSES = {"li": {"li"}, "option": {"option"}, "optgroup": {"option", "optgroup"},
              "td": {"td", "th"}, "th": {"td", "th"}, "tr": {"td", "th", "tr"},
              "tbody": {"td", "th", "tr", "thead"}, "tfoot": {"td", "th", "tr", "tbody"},
              "p": {"p"}, "dt": {"dt", "dd"}, "dd": {"dt", "dd"}}

    def handle_starttag(self, tag, attrs):
        while self.cur is not self.root and self.cur.tag in self.CLOSES.get(tag, ()):
            self.cur = self.cur.parent
        node = Node(tag, attrs, self.cur, self.getpos()[0])
        self.cur.children.append(node)
        if tag in VOID:
            return
        if tag in ("script", "style"):
            self._script = (dict(attrs), [], self.getpos()[0], tag)
        self.cur = node
        if tag not in SELF_HEALING:
            self.stack.append((tag, self.getpos()[0]))

    def handle_startendtag(self, tag, attrs):
        self.cur.children.append(Node(tag, attrs, self.cur, self.getpos()[0]))

    def handle_data(self, data):
        if self._script is not None:
            self._script[1].append(data)
            return
        self.cur.text.append(data)

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self._script is not None:
            attrs, text, line, _ = self._script
            if tag == "script":
                self.scripts.append((attrs, "".join(text), line))
            self._script = None
        if tag in VOID:
            return
        # climb to the matching open element, if any
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n is not self.root:
            self.cur = n.parent
        if tag in SELF_HEALING:
            return
        if not self.stack:
            self.problems.append("stray </%s> on line %d" % (tag, self.getpos()[0]))
            return
        if self.stack[-1][0] != tag:
            open_tag, open_line = self.stack[-1]
            self.problems.append("</%s> on line %d closes <%s> opened on line %d"
                                 % (tag, self.getpos()[0], open_tag, open_line))
            if any(t == tag for t, _ in self.stack):
                while self.stack and self.stack[-1][0] != tag:
                    self.stack.pop()
                if self.stack:
                    self.stack.pop()
        else:
            self.stack.pop()


def line_of(text, index):
    return text.count("\n", 0, index) + 1


def check(path, partial=False):
    with open(path, encoding="utf-8") as fh:
        html = fh.read()
    errors, warnings, pending = [], [], []
    E, W = errors.append, warnings.append

    # --- unfinished build ------------------------------------------------
    for m in re.finditer(r"\{\{([A-Z0-9_]+)\}\}", html):
        E("line %d: placeholder {{%s}} was never filled" % (line_of(html, m.start()), m.group(1)))
    for m in re.finditer(r"<!--\s*FILL:([\w-]+)\s*-->", html):
        if partial:
            pending.append(m.group(1))
        else:
            E("line %d: marker FILL:%s is still there — unfinished, or a `continue` pass "
              "was missed" % (line_of(html, m.start()), m.group(1)))
    for m in re.finditer(r"\b(LOREM IPSUM|TODO|TKTK|FIXME)\b", html, re.I):
        W("line %d: leftover %r" % (line_of(html, m.start()), m.group(0)))

    tree = Tree()
    try:
        tree.feed(html)
        tree.close()
    except Exception as exc:                       # noqa: BLE001
        E("HTML failed to parse: %s" % exc)
        return errors, warnings, pending
    nodes = list(tree.root.walk())

    # --- ids and anchors -------------------------------------------------
    ids = [n.attrs["id"] for n in nodes if n.attrs.get("id")]
    for dupe, count in Counter(ids).items():
        if count > 1:
            E('id="%s" is used %d times — anchors and getElementById will hit the wrong one'
              % (dupe, count))
    id_set = set(ids)
    for n in nodes:
        href = n.attrs.get("href") or ""
        if n.tag == "a" and href.startswith("#") and len(href) > 1 and href[1:] not in id_set:
            E('line %d: href="%s" has no matching element' % (n.line, href))
        for attr in ("aria-controls", "aria-labelledby", "aria-describedby"):
            for ref in (n.attrs.get(attr) or "").split():
                if ref not in id_set:
                    E('line %d: %s="%s" points at nothing' % (n.line, attr, ref))

    sections = {n.attrs["id"]: n for n in nodes if n.tag == "section" and n.attrs.get("id")}
    links = [n for n in nodes if n.tag == "a" and n.has("lnk")]
    linked = {(n.attrs.get("href") or "")[1:] for n in nodes if n.tag == "a"}
    for a in links:
        target = (a.attrs.get("href") or "")[1:]
        if target in id_set and target not in sections:
            W('nav link "#%s" points at something that is not a <section> — scrollspy '
              "tracks sections only" % target)
    for sid in sorted(set(sections) - linked):
        W('<section id="%s"> has no nav link' % sid)
    for sid, sec in sorted(sections.items()):
        if not sec.has("reveal"):
            W('<section id="%s"> is missing class="reveal" — it will not animate in' % sid)

    # --- scaffold invariants ---------------------------------------------
    for n in nodes:
        if n.has("acc-head") and n.tag != "button":
            E('line %d: an .acc-head is a <%s> — it must be <button type="button"> to be '
              "keyboard-operable" % (n.line, n.tag))
    for attrs, _, line in tree.scripts:
        src = attrs.get("src")
        if src and not src.startswith("data:"):
            E("line %d: external script %r — the page must be self-contained" % (line, src))
    if not re.search(r"<html[^>]*\blang=", html):
        W("<html> has no lang attribute")
    if "prefers-reduced-motion" not in html:
        W("no prefers-reduced-motion block — animation will run for people who asked it not to")

    # --- code: escaping and tab stops ------------------------------------
    for code in (n for n in nodes if n.tag == "code" and n.parent is not None and n.parent.tag == "pre"):
        stray = [c for c in code.walk() if c.tag != "span"]
        if stray:
            E("line %d: a code sample contains a raw <%s> — escape & < > before pasting "
              "(scripts/highlight.py does it for you)" % (code.line, stray[0].tag))
    for block in (n for n in nodes if n.has("codeblock")):
        stops = [s for s in block.walk() if s.has("ln") and s.attrs.get("tabindex") == "0"]
        if len(stops) > 1:
            E("line %d: a code block has %d lines at tabindex=0 — marked lines are ONE tab "
              "stop (current line 0, the rest -1)" % (block.line, len(stops)))
        if block.has("annot"):
            marked = {s.attrs.get("data-line") for s in block.walk() if s.has("has-note")}
            notes = {li.attrs.get("data-line") for li in block.walk() if li.tag == "li"}
            if marked != notes:
                E("line %d: annotated block's marked lines %s don't match its notes %s"
                  % (block.line, sorted(marked - notes), sorted(notes - marked)))

    # --- tracker ----------------------------------------------------------
    items = [n for n in nodes if n.tag == "article" and n.has("item")]
    cfg_script = [s for s in tree.scripts if s[0].get("id") == "hm-config"]
    tracker_present = "html-maker tracker" in html and "tools" in id_set
    levels = []
    if cfg_script:
        try:
            cfg = json.loads(cfg_script[0][1])
            levels = cfg.get("levels") or []
            if len(levels) > 3:
                E("#hm-config: %d levels — the scaffold colours at most 3" % len(levels))
            key = str(cfg.get("storeKey") or "")
            if not key or "{{" in key or key == "html-maker-page":
                E("#hm-config: storeKey is unset — progress from every page would collide")
            noun = cfg.get("noun")
            if not (isinstance(noun, list) and len(noun) == 2):
                E('#hm-config: noun must be ["singular", "plural"]')
        except ValueError as exc:
            E("line %d: #hm-config is not valid JSON (%s)" % (cfg_script[0][2], exc))
    elif items:
        E("cards exist but #hm-config is missing — copy the scaffold, don't rebuild it")
    if items and not tracker_present:
        E("cards exist but the tracker script or #tools toolbar is missing")

    nums = Counter()
    for card in items:
        cid = card.attrs.get("id")
        where = "line %d" % card.line
        if not cid:
            E("%s: an article.item has no id — progress can't be saved for it" % where)
            continue
        if not re.match(r"^[A-Za-z][\w-]*$", cid):
            E('%s: item id "%s" must start with a letter (letters, digits, _ and -)' % (where, cid))
        heads = [h for h in card.children if h.has("item-head")]
        if not heads or not [t for t in heads[0].walk() if t.has("item-title")]:
            E('%s: item "%s" needs <div class="item-head"><h3 class="item-title">' % (where, cid))
        lv = card.attrs.get("data-level")
        if lv is not None:
            if not lv.isdigit() or not 1 <= int(lv) <= max(len(levels), 0):
                E('%s: item "%s" has data-level="%s" but the page defines %d level(s) — use '
                  "1..%d" % (where, cid, lv, len(levels), len(levels)))
        if not card.up(lambda p: p.tag == "section" and p.has("topic")):
            E('%s: item "%s" is not inside a <section class="topic"> — it will be missed by '
              "counts, the map and section filtering" % (where, cid))
        if card.attrs.get("data-num"):
            nums[card.attrs["data-num"]] += 1
        for v in (x for x in card.walk() if x.has("variants")):
            panels = [p for p in v.children if p.has("variant")]
            if len(panels) < 2:
                W("line %d: .variants in \"%s\" has %d panel — use .variant-solo for one"
                  % (v.line, cid, len(panels)))
            for p in panels:
                if not p.attrs.get("data-label"):
                    E('line %d: a .variant in "%s" has no data-label — its tab would be unnamed'
                      % (p.line, cid))
        for a in (x for x in card.walk() if x.tag == "a" and x.attrs.get("target") == "_blank"):
            if "noopener" not in (a.attrs.get("rel") or ""):
                W('line %d: external link in "%s" lacks rel="noopener noreferrer"' % (a.line, cid))
    for num, count in nums.items():
        if count > 1:
            W('data-num="%s" is used by %d items — number search will return all of them'
              % (num, count))
    for sid, sec in sections.items():
        if sid + "-items" in pending:
            continue                       # still waiting for its cards
        if sec.has("topic") and not [n for n in sec.walk() if n.tag == "article" and n.has("item")]:
            W('<section id="%s" class="topic"> has no items — drop "topic" for a prose section'
              % sid)

    derived = {"h2-count": "section counts", "mini-index": "mini-indexes",
               "next-topic": "next-section links", "done-box": "done checkboxes",
               "tabs": "tab strips"}
    for n in nodes:
        for c, what in derived.items():
            if n.has(c):
                W("line %d: hand-written .%s — the tracker builds %s from the cards; a "
                  "written copy drifts" % (n.line, c, what))
                derived.pop(c)
                break
    legacy = [n for n in nodes if n.tag == "article" and n.has("prob")] or \
             [n for n in nodes if n.has("solve-box")]
    if legacy:
        W("line %d: legacy .prob / .solve-box markup from an older html-maker page — the "
          "tracker reads article.item" % legacy[0].line)

    # --- structure --------------------------------------------------------
    if tree.problems:
        for problem in tree.problems[:3]:
            E("tag mismatch: %s" % problem)
        if len(tree.problems) > 3:
            E("tag mismatch: ...and %d more, probably caused by the first. Fix that, then "
              "re-run." % (len(tree.problems) - 3))
    else:
        for tag, line in tree.stack:
            E("<%s> opened on line %d is never closed" % (tag, line))

    return errors, warnings, pending


def main():
    args = sys.argv[1:]
    partial = "--partial" in args
    paths = [a for a in args if a != "--partial"]
    if not paths:
        print("usage: check.py [--partial] <page.html> [more.html ...]")
        return 2
    worst = 0
    for path in paths:
        try:
            errors, warnings, pending = check(path, partial)
        except OSError as exc:
            print("FAIL  %s: %s" % (path, exc))
            worst = 1
            continue
        for w in warnings:
            print("WARN  %s" % w)
        for e in errors:
            print("ERROR %s" % e)
        for marker in pending:
            print("PENDING FILL:%s" % marker)
        tail = (", %d marker(s) pending — partial build" % len(pending)) if partial else ""
        if errors:
            print("FAIL  %s — %d error(s), %d warning(s)%s" % (path, len(errors), len(warnings), tail))
            worst = 1
        else:
            print("OK    %s — 0 errors, %d warning(s)%s" % (path, len(warnings), tail))
    return worst


if __name__ == "__main__":
    sys.exit(main())
