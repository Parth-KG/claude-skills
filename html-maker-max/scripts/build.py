#!/usr/bin/env python3
"""Authoring helpers for html-maker pages. Stdlib only.

    import sys; sys.path.insert(0, "/mnt/skills/user/html-maker-max/scripts")
    from build import new_page, fill, intro, item, variant, inline, Raw
    from highlight import code_block, annotated_block

Why this exists: a tracker page is mostly repeated structure (dozens of cards,
each with ids, data attributes and ARIA wiring). Writing that by hand is where
pages break: a duplicated id, an unescaped `<` in a summary, a tab pointing at
a panel that is not there. These helpers produce the structure; you supply
words and code. Everything the page can compute — counts, the index table, the
jump menu, mini-indexes, level splits, progress totals — is NOT written here;
the scaffold derives it from the cards when the page loads, so it is always
right, including after a `continue` pass.

Text arguments go through inline(): escaped, with `backticks` -> <code> and
**double stars** -> <strong>. Pass Raw("<em>html</em>") to skip that.
"""

import json
import os
import re
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SCAFFOLD = os.path.join(HERE, "..", "assets", "scaffold.html")

__all__ = ["Raw", "inline", "new_page", "fill", "intro", "item", "variant", "slug"]


class Raw(str):
    """Trusted HTML: inline() passes it through untouched."""


def _esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def inline(text):
    """Escape text, then turn `code` into <code> and **bold** into <strong>."""
    if text is None:
        return ""
    if isinstance(text, Raw):
        return str(text)
    out = []
    for i, part in enumerate(re.split(r"(`[^`]+`)", str(text))):
        if i % 2:
            out.append("<code>%s</code>" % _esc(part[1:-1]))
        else:
            part = _esc(part)
            out.append(re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", part))
    return "".join(out)


def slug(text):
    s = re.sub(r"[^a-z0-9]+", "-", str(text).lower()).strip("-")
    return s or "item"


# --------------------------------------------------------------------------
# page skeleton
# --------------------------------------------------------------------------
def new_page(path, *, title, description, nav_title, nav_subtitle, eyebrow, h1,
             lead, footer, sections, store_key=None, levels=("Easy", "Medium", "Hard"),
             noun=("item", "items"), done_label="Done", recall_noun="answers",
             light=False):
    """Copy the scaffold to `path` and lay the skeleton.

    sections: list of (id, title) pairs, in reading order. Each becomes a nav
      link plus a topic section stub holding `<!-- FILL:<id> -->` (for the
      intro) and `<!-- FILL:<id>-items -->` (for the cards).
    levels: 0-3 level names, easiest first. () = the page has no levels, and
      the level filter, level pills and distribution bars disappear.
    noun: singular/plural for the thing being tracked ("problem", "problems").
    done_label: the verb on the progress bar ("Solved", "Answered", "Read").
    recall_noun: what the hidden reveal holds, for "Show all <noun>".
    store_key: localStorage key for progress. Defaults to a slug of the title.
      Must stay the same when the page is rebuilt, or saved progress is lost.
    """
    if len(levels) > 3:
        raise ValueError("new_page: at most 3 levels (they map to --lv1..--lv3)")
    ids = [s[0] for s in sections]
    reserved = {"overview", "main", "nav", "tools", "q", "jump"}
    for sid in ids:
        if not re.match(r"^[a-z][a-z0-9-]*$", sid):
            raise ValueError("section id %r: use lowercase letters, digits, hyphens" % sid)
        if sid in reserved:
            raise ValueError("section id %r is used by the scaffold" % sid)
    if len(set(ids)) != len(ids):
        raise ValueError("new_page: duplicate section ids")

    shutil.copyfile(SCAFFOLD, path)
    with open(path, encoding="utf-8") as fh:
        html = fh.read()

    config = {
        "storeKey": store_key or slug(title),
        "levels": list(levels),
        "noun": list(noun),
        "doneLabel": done_label,
        "recallNoun": recall_noun,
    }
    cfg = ('<script type="application/json" id="hm-config">\n%s\n</script>'
           % json.dumps(config, ensure_ascii=False, indent=2).replace("</", "<\\/"))

    nav = ['<a class="lnk" href="#overview"><span class="num">00</span>Overview</a>']
    stubs = []
    for n, (sid, stitle) in enumerate(sections, 1):
        nav.append('<a class="lnk" href="#%s"><span class="num">%02d</span>%s</a>'
                   % (sid, n, _esc(stitle)))
        stubs.append(
            '<section id="%s" class="reveal topic">\n'
            '<div class="eyebrow">Part %02d</div>\n'
            '<h2>%s</h2>\n'
            '<!-- FILL:%s -->\n'
            '<div class="items">\n<!-- FILL:%s-items -->\n</div>\n'
            '</section>' % (sid, n, _esc(stitle), sid, sid))

    html = _replace_region(html, "NAV", "\n".join(nav))
    html = _replace_region(html, "SECTIONS", "\n\n".join(stubs))
    html = _replace_region(html, "CONFIG", cfg)
    values = {
        "PAGE_TITLE": title, "PAGE_DESCRIPTION": description, "NAV_TITLE": nav_title,
        "NAV_SUBTITLE": nav_subtitle, "EYEBROW": eyebrow, "H1_TITLE": h1,
        "LEAD_PARAGRAPH": lead, "FOOTER_TEXT": footer,
    }
    for key, val in values.items():
        html = html.replace("{{%s}}" % key, inline(val) if key not in
                            ("PAGE_TITLE", "PAGE_DESCRIPTION") else _esc(val))
    if light:
        html = html.replace("<body>", '<body class="light">', 1)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(html)
    return path


def _replace_region(html, name, content):
    rx = re.compile(r"(<!-- %s:START -->)[\s\S]*?(<!-- %s:END -->)" % (name, name))
    if not rx.search(html):
        raise RuntimeError("scaffold region %s not found" % name)
    return rx.sub(lambda m: m.group(1) + "\n" + content + "\n" + m.group(2), html, count=1)


def fill(path, marker, html, more=False):
    """Replace `<!-- FILL:<marker> -->` in the file with html.

    more=True keeps the marker after the inserted html, so a later pass can
    append more cards to the same section. Leave the last pass with more=False
    — check.py reports any marker still present as an unfinished build."""
    with open(path, encoding="utf-8") as fh:
        page = fh.read()
    tag = "<!-- FILL:%s -->" % marker
    count = page.count(tag)
    if count != 1:
        raise RuntimeError("fill: expected exactly one %s, found %d" % (tag, count))
    page = page.replace(tag, html.rstrip("\n") + ("\n" + tag if more else ""), 1)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(page)


# --------------------------------------------------------------------------
# section intro
# --------------------------------------------------------------------------
def intro(pattern, signals=(), signals_title="Reach for it when", extra=None):
    """Top of a topic section: the one-paragraph idea, then the recognition
    signals. The scaffold adds the level split and the mini-index under it."""
    out = ['<div class="topic-intro">', '<p class="pattern">%s</p>' % inline(pattern)]
    if signals:
        out.append('<div class="signals">\n<h4>%s</h4>\n<ul>\n%s\n</ul>\n</div>'
                   % (inline(signals_title),
                      "\n".join("<li>%s</li>" % inline(s) for s in signals)))
    if extra:
        out.append(str(extra))
    out.append("</div>")
    return "\n".join(out)


# --------------------------------------------------------------------------
# item cards
# --------------------------------------------------------------------------
def variant(label=None, facts=(), note=None, code=None, body=None):
    """One way of presenting the item: an approach, a language, a depth.

    facts: (label, value) pairs shown as chips — Time/Space, File/Lines,
      Assumes/Output. Values are the user's or verifiable, never estimated.
    note: one sentence under the chips explaining a fact.
    code: HTML from highlight.code_block / annotated_block.
    body: extra prose or components (text via inline, or Raw html)."""
    return {"label": label, "facts": list(facts), "note": note, "code": code, "body": body}


def _variant_html(v):
    out = []
    if v["facts"]:
        chips = "".join('<span class="fact"><span class="fact-k">%s</span>'
                        '<span class="fact-v">%s</span></span>' % (inline(k), inline(val))
                        for k, val in v["facts"])
        note = '<p class="facts-note">%s</p>' % inline(v["note"]) if v["note"] else ""
        out.append('<div class="facts">%s%s</div>' % (chips, note))
    if v["body"]:
        body = v["body"]
        out.append(str(body) if isinstance(body, Raw) else "<p>%s</p>" % inline(body))
    if v["code"]:
        out.append(str(v["code"]))
    return "\n".join(out)


def item(id, title, *, level=None, num=None, url=None, tags=(), meta=(), summary=None,
         recall=None, variants=(), stepped=False, body=None, pitfalls=None, open_body=True):
    """One tracked card.

    id: unique across the page (letters, digits, hyphens; not starting with a digit).
    level: 1-based index into the page's levels, or None.
    num: an identifier worth showing and searching (a problem number). Optional.
    url: external source for the title (opens in a new tab).
    tags: short labels; searchable and shown as chips.
    meta: short factual strings shown before the tags ("58.2% accepted").
    summary: the prompt, question or one-line definition. Always visible.
    recall: (label, text) hidden until clicked — key idea, model answer.
    variants: list of variant(); 2+ become tabs, 1 renders plainly.
    stepped: number the tabs 1, 2, 3 — for a progression (recursion → memo → table).
    body: extra content after the variants (Raw html or text).
    pitfalls: (title, [points]) — edge cases, common mistakes, gotchas.
    """
    if not re.match(r"^[A-Za-z][\w-]*$", id):
        raise ValueError("item id %r: start with a letter; letters, digits, _ and - only" % id)
    if len(variants) > 1 and not all(v["label"] for v in variants):
        raise ValueError("item %r: every variant needs a label when there are tabs" % id)

    attrs = ['id="%s"' % id, 'data-title="%s"' % _esc(title)]
    if level is not None:
        attrs.append('data-level="%d"' % int(level))
    if num is not None:
        attrs.append('data-num="%s"' % _esc(num))
    if tags:
        attrs.append('data-tags="%s"' % _esc("|".join(tags)))

    title_html = _esc(title)
    if url:
        title_html = '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (_esc(url), title_html)
    out = ['<article class="item" %s>' % " ".join(attrs),
           '<div class="item-head"><h3 class="item-title">%s</h3></div>' % title_html]
    if meta:
        out.append('<div class="item-meta">%s</div>'
                   % "".join('<span class="meta">%s</span>' % inline(m) for m in meta))
    if summary:
        out.append('<p class="item-sum">%s</p>' % inline(summary))

    inner = []
    if recall:
        label, text = recall
        text_html = str(text) if isinstance(text, Raw) else "<p>%s</p>" % inline(text)
        inner.append(
            '<div class="acc recall">\n'
            '<button type="button" class="acc-head" aria-expanded="false">%s'
            '<span class="acc-hint">try it first, then open</span></button>\n'
            '<div class="acc-body"><div class="pad">%s</div></div>\n</div>'
            % (inline(label), text_html))
    if len(variants) == 1:
        inner.append('<div class="variant-solo">\n%s\n</div>' % _variant_html(variants[0]))
    elif variants:
        inner.append('<div class="variants%s">\n%s\n</div>' % (" stepped" if stepped else "", "\n".join(
            '<div class="variant" data-label="%s">\n%s\n</div>' % (_esc(v["label"]), _variant_html(v))
            for v in variants)))
    if body:
        inner.append(str(body) if isinstance(body, Raw) else "<p>%s</p>" % inline(body))
    if pitfalls:
        ptitle, points = pitfalls
        inner.append('<div class="pitfalls">\n<h4>%s</h4>\n<ul>\n%s\n</ul>\n</div>'
                     % (inline(ptitle), "\n".join("<li>%s</li>" % inline(p) for p in points)))
    if inner:
        out.append('<div class="item-body"%s>\n%s\n</div>'
                   % ("" if open_body else " hidden", "\n".join(inner)))
    out.append("</article>")
    return "\n".join(out)
