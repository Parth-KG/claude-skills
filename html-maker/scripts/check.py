#!/usr/bin/env python3
"""Pre-delivery check for a page built from the html-maker scaffolds
(assets/scaffold.html, or assets/language.html for Language mode).

    python3 scripts/check.py /mnt/user-data/outputs/page.html

Catches the failures a multi-message build actually produces: a section that
never got filled, a nav link pointing at nothing, an id used twice, a tag left
open. Exit code 0 = ship it, 1 = fix it first. Findings are ERROR (blocks
delivery) or WARN (look, then decide).

No third-party imports — stdlib only, so it runs anywhere.
"""

import re
import sys
from collections import Counter
from html.parser import HTMLParser

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input",
        "link", "meta", "param", "source", "track", "wbr"}
# parsers auto-close these; unbalanced ones are not worth reporting
SELF_HEALING = {"p", "li", "td", "th", "tr", "option", "thead", "tbody", "tfoot"}


class Balance(HTMLParser):
    """Tag balance, ignoring the tags browsers close on their own."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.problems = []

    def handle_starttag(self, tag, attrs):
        if tag not in VOID and tag not in SELF_HEALING:
            self.stack.append((tag, self.getpos()[0]))

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        if tag in VOID or tag in SELF_HEALING:
            return
        if not self.stack:
            self.problems.append("stray </%s> on line %d" % (tag, self.getpos()[0]))
            return
        if self.stack[-1][0] != tag:
            open_tag, open_line = self.stack[-1]
            self.problems.append(
                "</%s> on line %d closes <%s> opened on line %d"
                % (tag, self.getpos()[0], open_tag, open_line))
        else:
            self.stack.pop()


class Structure(HTMLParser):
    """Collects what the content checks need: drills and their options,
    word rows, checklist keys. Works on the element stack, so nesting is
    understood without a DOM."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []            # [(tag, classes, attrs, line)]
        self.quizzes = []          # [{"line", "answer", "opts"}]
        self.word_ids = []         # [(id, line)]
        self.check_keys = []       # [(key, line)]
        self.tallies = []          # [(id, line)]
        self.resets = []           # [(id, line)]

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = (a.get("class") or "").split()
        line = self.getpos()[0]
        if "q" in cls and tag == "div":
            self.quizzes.append({"line": line, "answer": a.get("data-answer"), "opts": 0})
        if "opt" in cls and tag == "button":
            for _, c, _, _ in reversed(self.stack):
                if "q" in c:
                    self.quizzes[-1]["opts"] += 1
                    break
        if "w" in cls and tag == "li":
            self.word_ids.append((a.get("data-id"), line))
        if "chk" in cls and a.get("data-key"):
            self.check_keys.append((a.get("data-key"), line))
        if "qset" in cls:
            self.tallies.append((a.get("data-tally"), line))
        if "qreset" in cls:
            self.resets.append((a.get("data-for"), line))
        if tag not in VOID:
            self.stack.append((tag, cls, a, line))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break


def line_of(text, index):
    return text.count("\n", 0, index) + 1


def check(path):
    with open(path, encoding="utf-8") as fh:
        html = fh.read()

    errors, warnings = [], []

    # --- unfinished build ------------------------------------------------
    for m in re.finditer(r"\{\{([A-Z0-9_]+)\}\}", html):
        errors.append("line %d: placeholder {{%s}} was never filled"
                      % (line_of(html, m.start()), m.group(1)))

    for m in re.finditer(r"<!--\s*FILL:([\w-]+)\s*-->", html):
        errors.append("line %d: section '%s' still has its FILL marker — "
                      "unfinished, or a `continue` pass was missed"
                      % (line_of(html, m.start()), m.group(1)))

    for m in re.finditer(r"\b(LOREM IPSUM|TODO|TKTK|XXX|FIXME)\b", html, re.I):
        warnings.append("line %d: leftover %r"
                        % (line_of(html, m.start()), m.group(0)))

    # --- ids and anchors -------------------------------------------------
    # (?<![\w-]) so data-id="…" and other *-id attributes are not counted as ids
    ids = re.findall(r'(?<![\w-])id="([^"]+)"', html)
    for dupe, n in Counter(ids).items():
        if n > 1:
            errors.append("id=\"%s\" is used %d times — anchors and "
                          "getElementById will hit the wrong one" % (dupe, n))
    id_set = set(ids)

    for m in re.finditer(r'href="#([^"]+)"', html):
        target = m.group(1)
        if target and target not in id_set:
            errors.append('line %d: href="#%s" has no matching element'
                          % (line_of(html, m.start()), target))

    language = bool(re.search(r'<body[^>]*\bdata-mode="language"', html))

    # every nav link should reach a real <section>
    sections = set(re.findall(r'<section[^>]*(?<![\w-])id="([^"]+)"', html))
    if language:
        # word groups are nested <section class="grp">; only top-level ones need a tab
        sections -= set(re.findall(r'<section[^>]*class="[^"]*\bgrp\b[^"]*"[^>]*\bid="([^"]+)"', html))
        sections -= set(re.findall(r'<section[^>]*\bid="([^"]+)"[^>]*class="[^"]*\bgrp\b', html))
    for m in re.finditer(r'class="lnk[^"]*"[^>]*href="#([^"]+)"', html):
        target = m.group(1)
        if target in id_set and target not in sections:
            warnings.append('nav link "#%s" points at something that is not a '
                            "<section> — scrollspy tracks sections only" % target)

    # a section nobody can navigate to
    linked = set(re.findall(r'href="#([^"]+)"', html))
    for sec in sorted(sections - linked):
        warnings.append('<section id="%s"> has no nav link' % sec)

    # --- scaffold invariants ---------------------------------------------
    if not language:
        for sec in sorted(re.findall(r'<section\b(?![^>]*class="[^"]*reveal)'
                                     r'[^>]*\bid="([^"]+)"', html)):
            warnings.append('<section id="%s"> is missing class="reveal" — '
                            "it will not animate in" % sec)

    # tokens on :root freeze at their Mocha values and break the theme toggle
    for m in re.finditer(r':root\s*\{([^}]*)\}', html):
        if re.search(r'--(accent|bg|panel|ink|paper|sheet|ink-c|ctp-)', m.group(1)):
            errors.append("line %d: colour tokens are declared on :root — they must sit "
                          "on `body` (see the scaffold's token block) or the light/dark "
                          "toggle cannot re-map them" % line_of(html, m.start()))

    # explainer kit: every tappable call needs an HM_DOCS entry
    # (comments are blanked first, keeping line numbers, so prose about the
    # pattern in a CSS/JS/HTML comment is not mistaken for a use of it)
    def _blank(m):
        return re.sub(r"[^\n]", " ", m.group(0))
    code = re.sub(r"/\*.*?\*/|<!--.*?-->", _blank, html, flags=re.S)
    doc_keys = set(re.findall(r'class="libtok"[^>]*data-doc="([^"]+)"', code))
    doc_keys |= set(re.findall(r'data-doc="([^"]+)"[^>]*class="libtok"', code))
    if doc_keys or 'class="hmref"' in code:
        m = re.search(r'HM_DOCS\s*=\s*\{', code)
        if not m:
            errors.append("the page uses libtok/hmref but never defines window.HM_DOCS")
        else:
            tail = code[m.end():]
            for k in sorted(doc_keys):
                if not re.search(r'(^|[\s,{])["\']?%s["\']?\s*:' % re.escape(k), tail, re.M):
                    warnings.append('data-doc="%s" has no HM_DOCS entry — tapping it '
                                    "will do nothing" % k)
    for m in re.finditer(r'<span class="libtok"[^>]*>[^<]*\n', code):
        errors.append("line %d: a libtok span crosses a line break — the line "
                      "numberer will cut it in half" % line_of(html, m.start()))

    if re.search(r'<div[^>]*class="[^"]*\bacc-head\b', html):
        errors.append("an .acc-head is a <div> — it must be "
                      '<button type="button"> to be keyboard-operable')

    for m in re.finditer(r'<script[^>]*\bsrc="(?!data:)([^"]+)"', html):
        errors.append("external script %r — the page must be self-contained"
                      % m.group(1))

    if not re.search(r'<html[^>]*\blang=', html):
        warnings.append("<html> has no lang attribute")

    if "prefers-reduced-motion" not in html:
        warnings.append("no prefers-reduced-motion block — animation will run "
                        "for people who asked it not to")

    # --- content: drills, word rows, checklists ---------------------------
    st = Structure()
    try:
        st.feed(html)
    except Exception:                              # noqa: BLE001
        st = None
    if st:
        for q in st.quizzes:
            if q["opts"] == 0:
                continue                           # a .q that is not a drill
            try:
                ans = int(q["answer"])
            except (TypeError, ValueError):
                errors.append("line %d: drill has no numeric data-answer" % q["line"])
                continue
            if not 0 <= ans < q["opts"]:
                errors.append("line %d: data-answer=%d but the drill has %d options "
                              "(it is 0-based)" % (q["line"], ans, q["opts"]))
        for label, items in (("word row data-id", st.word_ids),
                             ("checklist data-key", st.check_keys)):
            seen = {}
            for val, line in items:
                if val is None:
                    errors.append("line %d: %s is missing — progress cannot be saved"
                                  % (line, label.split()[-1]))
                elif val in seen:
                    errors.append('line %d: %s "%s" repeats line %d — both rows would '
                                  "share one saved state" % (line, label, val, seen[val]))
                else:
                    seen[val] = line
        for val, line in st.tallies + st.resets:
            if not val or val not in id_set:
                errors.append('line %d: drill tally/reset points at id "%s", which does '
                              "not exist" % (line, val))

    if language:
        if not re.search(r'<body[^>]*\bdata-store="[^"{]+"', html):
            errors.append("<body> needs a data-store prefix unique to this page, or "
                          "its saved progress collides with other pages")
        langs = set(re.findall(r'\slang="([a-zA-Z-]+)"', html)) - {"en"}
        if not langs:
            warnings.append("no target-language lang= attributes — fonts, speech and "
                            "screen readers all depend on them")
        elif len(langs) > 1:
            warnings.append("several target languages tagged (%s) — fine for a bilingual "
                            "page, otherwise a leftover from the scaffold"
                            % ", ".join(sorted(langs)))

    # --- structure --------------------------------------------------------
    parser = Balance()
    try:
        parser.feed(html)
    except Exception as exc:                       # noqa: BLE001
        errors.append("HTML failed to parse: %s" % exc)

    # One mismatch cascades into dozens of downstream ones. Report the first
    # few and stop — fixing the first usually clears the rest.
    if parser.problems:
        for problem in parser.problems[:3]:
            errors.append("tag mismatch: %s" % problem)
        if len(parser.problems) > 3:
            errors.append("tag mismatch: ...and %d more, probably all caused by "
                          "the first one. Fix that, then re-run."
                          % (len(parser.problems) - 3))
    else:
        for tag, line in parser.stack:
            errors.append("<%s> opened on line %d is never closed" % (tag, line))

    return errors, warnings


def main():
    if len(sys.argv) < 2:
        print("usage: check.py <page.html> [more.html ...]")
        return 2

    worst = 0
    for path in sys.argv[1:]:
        try:
            errors, warnings = check(path)
        except OSError as exc:
            print("FAIL  %s: %s" % (path, exc))
            worst = 1
            continue

        for w in warnings:
            print("WARN  %s" % w)
        for e in errors:
            print("ERROR %s" % e)

        if errors:
            print("FAIL  %s — %d error(s), %d warning(s)"
                  % (path, len(errors), len(warnings)))
            worst = 1
        else:
            print("OK    %s — 0 errors, %d warning(s)" % (path, len(warnings)))
    return worst


if __name__ == "__main__":
    sys.exit(main())
