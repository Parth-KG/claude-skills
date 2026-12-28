#!/usr/bin/env python3
"""Build-time syntax highlighting for html-maker pages. Stdlib only.

    import sys; sys.path.insert(0, "/mnt/skills/user/html-maker-max/scripts")
    from highlight import code_block, annotated_block, highlight

    code_block(src, "python", name="Hash map, one pass")
    annotated_block(src, "sql", {3: "Rank salaries, ties share a rank."}, name="query.sql")

Languages: python, sql, javascript/js, typescript/ts, java, cpp/c++/c.
Anything else (bash, text, json, yaml...) is escaped but not coloured.

Why build-time: the page must open offline with no JS dependency, and a
highlighter written into the page would ship kilobytes of lexer per page.
Why this module and not hand-written spans: it escapes every token exactly
once. Hand-colouring invites the double-escape (&amp;lt;) and the
forgot-to-escape (a raw `<` that eats the rest of the page) failures.

Token classes, coloured by the scaffold in dark and light mode:
  tk-kw  keyword            tk-ty   type / class name in use
  tk-fn  defined function   tk-cls  class being defined
  tk-str string             tk-num  number
  tk-com comment            tk-bi   builtin function / object
  tk-dec decorator, annotation, preprocessor line
  tk-self self / this / cls

The lexers are deliberately small: they colour the common 95% well and never
break the text. Known limits: JS regex literals are not recognised, nested
${} inside template strings is coloured as string.
"""

import re

__all__ = ["highlight", "code_block", "annotated_block", "esc", "LANGS"]


def esc(s):
    """Escape text for HTML body and attribute values."""
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


# --------------------------------------------------------------------------
# word lists
# --------------------------------------------------------------------------
PY_KW = set("""and as assert async await break class continue def del elif else
except finally for from global if import in is lambda nonlocal not or pass raise
return try while with yield match case True False None""".split())
PY_BI = set("""abs all any bin bool bytearray bytes callable chr dict dir divmod
enumerate filter float format frozenset getattr hasattr hash hex id input int
isinstance issubclass iter len list map max min next object oct open ord pow print
range repr reversed round set setattr slice sorted str sum super tuple type zip
heapq bisect math functools itertools collections""".split())
PY_TY = set("""List Optional Dict Set Tuple Deque Any Union Callable Iterable
Iterator Generator ListNode TreeNode Node Counter deque defaultdict OrderedDict
namedtuple dataclass""".split())

JS_KW = set("""break case catch class const continue debugger default delete do
else export extends finally for function if import in instanceof let new return
super switch throw try typeof var void while with yield async await of static get
set true false null undefined interface type enum implements private public
protected readonly abstract declare namespace as keyof""".split())
JS_BI = set("""console Math JSON Object Array Number String Boolean Promise Map
Set WeakMap WeakSet Symbol Date RegExp Error parseInt parseFloat isNaN
setTimeout clearTimeout setInterval clearInterval document window
globalThis require module exports""".split())
JS_TY = set("""number string boolean any unknown never bigint object""".split())

JAVA_KW = set("""abstract assert break case catch class continue default do else
enum extends final finally for if implements import instanceof interface native
new package private protected public return static strictfp super switch
synchronized throw throws transient try volatile while var record yield true
false null""".split())
JAVA_TY = set("""int long short byte char boolean float double void String
Integer Long Double Boolean Character Object List ArrayList Map HashMap Set
HashSet Deque ArrayDeque Queue LinkedList PriorityQueue Arrays Collections
TreeMap TreeSet StringBuilder Stack Iterator Optional""".split())
JAVA_BI = set("""System Math""".split())

CPP_KW = set("""alignas alignof and auto break case catch class const constexpr
continue decltype default delete do else enum explicit export extern for friend
goto if inline mutable namespace new noexcept not nullptr operator or private
protected public return sizeof static static_cast dynamic_cast reinterpret_cast
const_cast struct switch template this throw try typedef typename union using
virtual while true false NULL override final""".split())
CPP_TY = set("""int long short char bool float double void unsigned signed size_t
string vector map unordered_map set unordered_set pair queue deque stack
priority_queue array list tuple optional int64_t uint64_t int32_t ListNode
TreeNode""".split())
CPP_BI = set("""std cout cin cerr endl printf scanf max min swap sort reverse
make_pair move begin end abs""".split())

SQL_KW = set("""select from where and or not in is null as join inner left right
full outer cross on group by order having limit offset distinct union all except
intersect insert into values update set delete create table view index drop alter
add primary key foreign references with recursive case when then else end exists
between like ilike asc desc over partition rows range preceding following
unbounded current row returning default constraint unique check if cascade
true false""".split())
SQL_BI = set("""count sum avg min max coalesce nullif cast round floor ceil ceiling
abs length lower upper trim substr substring concat now date extract
row_number rank dense_rank ntile lag lead first_value last_value ifnull
strftime julianday greatest least""".split())
SQL_TY = set("""int integer bigint smallint decimal numeric real float double
varchar char text boolean date timestamp time serial""".split())


# --------------------------------------------------------------------------
# lexers — each yields (kind, text); kind None means plain
# --------------------------------------------------------------------------
_NUM = r"(?:0[xX][0-9a-fA-F_]+|0[bB][01_]+|(?:\d[\d_]*\.?\d*|\.\d+)(?:[eE][+-]?\d+)?)[a-zA-Z]*"


def _lex(code, spec):
    rx = re.compile("|".join("(?P<%s>%s)" % pair for pair in spec), re.M)
    pos = 0
    for m in rx.finditer(code):
        if m.start() > pos:
            yield None, code[pos:m.start()]
        yield m.lastgroup, m.group(0)
        pos = m.end()
    if pos < len(code):
        yield None, code[pos:]


def _classify_c_like(tokens, kw, ty, bi, self_words, def_words, cap_is_type):
    """Second pass: decide identifier colours from their neighbours."""
    out = []
    toks = list(tokens)
    prev_sig = None          # previous non-space token (kind, text)
    for i, (kind, text) in enumerate(toks):
        if kind == "id":
            nxt = ""
            for k2, t2 in toks[i + 1:]:
                if k2 is None and not t2.strip():
                    continue
                nxt = t2
                break
            nxt_c = nxt.lstrip()[:1]
            p_kind, p_text = prev_sig if prev_sig else (None, "")
            if p_kind == "op" and p_text == "." and text not in self_words:
                cls = None             # member access: `seen.get(`, `it->second` stays plain
            elif text in self_words:
                cls = "tk-self"
            elif p_kind == "id" and p_text in ("class", "struct", "interface", "enum", "record"):
                cls = "tk-cls"
            elif text in kw:
                cls = "tk-ty" if text in ty else "tk-kw"
            elif p_kind == "id" and p_text in def_words:
                cls = "tk-fn"
            elif nxt_c == "(" and p_kind == "id" and (p_text in ty or p_text not in kw):
                cls = "tk-fn"          # a declaration: `int maxDepth(`, `Node build(`
            elif nxt_c == "(" and p_kind == "op" and p_text in (">", "*", "&", "]"):
                cls = "tk-fn"          # `vector<int> twoSum(`, `Node* build(`, `int[] f(`
            elif text in ty:
                cls = "tk-ty"
            elif text in bi:
                cls = "tk-bi"
            elif cap_is_type and re.match(r"[A-Z][a-z0-9]\w*$", text):
                cls = "tk-ty"
            else:
                cls = None
            out.append((cls, text))
        elif kind in ("com",):
            out.append(("tk-com", text))
        elif kind in ("str",):
            out.append(("tk-str", text))
        elif kind == "num":
            out.append(("tk-num", text))
        elif kind == "dec":
            out.append(("tk-dec", text))
        else:
            out.append((None, text))
        if kind is not None or text.strip():
            k = kind if kind else "op"
            prev_sig = (k, text.strip() if k == "op" else text)
            if k == "op":
                prev_sig = ("op", text.strip()[-1:])
    return out


def _python(code):
    spec = [
        ("str", r"(?i:[rbuf]{0,2})(?:'''[\s\S]*?(?:'''|\Z)|\"\"\"[\s\S]*?(?:\"\"\"|\Z)|'(?:\\.|[^'\\\n])*'?|\"(?:\\.|[^\"\\\n])*\"?)"),
        ("com", r"#[^\n]*"),
        ("dec", r"^[ \t]*@[\w.]+"),
        ("num", r"\b" + _NUM),
        ("id", r"[A-Za-z_]\w*"),
    ]
    out = []
    prev = None
    for kind, text in _lex(code, spec):
        if kind == "id":
            if prev == ".":
                cls = None
            elif prev in ("def",):
                cls = "tk-fn"
            elif prev == "class":
                cls = "tk-cls"
            elif text in ("self", "cls"):
                cls = "tk-self"
            elif text in PY_KW:
                cls = "tk-kw"
            elif text in PY_TY:
                cls = "tk-ty"
            elif text in PY_BI:
                cls = "tk-bi"
            elif re.match(r"[A-Z][a-z0-9]\w*$", text):
                cls = "tk-ty"
            else:
                cls = None
            out.append((cls, text))
            prev = text
        else:
            out.append(({"str": "tk-str", "com": "tk-com", "num": "tk-num",
                         "dec": "tk-dec"}.get(kind), text))
            if kind is not None or text.strip():
                prev = "." if (kind is None and text.strip().endswith(".")) else None
    return out


def _js(code):
    spec = [
        ("com", r"//[^\n]*|/\*[\s\S]*?(?:\*/|\Z)"),
        ("str", r"`(?:\\[\s\S]|[^`\\])*`?|'(?:\\.|[^'\\\n])*'?|\"(?:\\.|[^\"\\\n])*\"?"),
        ("dec", r"@[\w.]+"),
        ("num", r"\b" + _NUM),
        ("id", r"[A-Za-z_$][\w$]*"),
    ]
    return _classify_c_like(_lex(code, spec), JS_KW | JS_TY, JS_TY, JS_BI,
                            {"this"}, {"function"}, True)


def _java(code):
    spec = [
        ("com", r"//[^\n]*|/\*[\s\S]*?(?:\*/|\Z)"),
        ("str", r"\"\"\"[\s\S]*?(?:\"\"\"|\Z)|\"(?:\\.|[^\"\\\n])*\"?|'(?:\\.|[^'\\\n])*'?"),
        ("dec", r"@\w+"),
        ("num", r"\b" + _NUM),
        ("id", r"[A-Za-z_$][\w$]*"),
    ]
    return _classify_c_like(_lex(code, spec), JAVA_KW | JAVA_TY, JAVA_TY, JAVA_BI,
                            {"this"}, set(), True)


def _cpp(code):
    spec = [
        ("com", r"//[^\n]*|/\*[\s\S]*?(?:\*/|\Z)"),
        ("dec", r"^[ \t]*#[^\n]*"),
        ("str", r"\"(?:\\.|[^\"\\\n])*\"?|'(?:\\.|[^'\\\n])*'?"),
        ("num", r"\b" + _NUM),
        ("id", r"[A-Za-z_]\w*"),
    ]
    return _classify_c_like(_lex(code, spec), CPP_KW | CPP_TY, CPP_TY, CPP_BI,
                            {"this"}, set(), False)


def _sql(code):
    spec = [
        ("com", r"--[^\n]*|/\*[\s\S]*?(?:\*/|\Z)"),
        ("str", r"'(?:''|[^'])*'?"),
        ("qid", r"\"[^\"\n]*\"?|`[^`\n]*`?"),
        ("num", r"\b" + _NUM),
        ("id", r"[A-Za-z_]\w*"),
    ]
    out = []
    toks = list(_lex(code, spec))
    for i, (kind, text) in enumerate(toks):
        if kind == "id":
            low = text.lower()
            nxt = toks[i + 1][1] if i + 1 < len(toks) else ""
            if low in SQL_BI and nxt.lstrip().startswith("("):
                cls = "tk-bi"
            elif low in SQL_TY:
                cls = "tk-ty"
            elif low in SQL_KW:
                cls = "tk-kw"
            else:
                cls = None
            out.append((cls, text))
        else:
            out.append(({"str": "tk-str", "com": "tk-com", "num": "tk-num"}.get(kind), text))
    return out


LANGS = {
    "python": _python, "py": _python, "python3": _python,
    "javascript": _js, "js": _js, "typescript": _js, "ts": _js, "jsx": _js, "tsx": _js,
    "java": _java,
    "cpp": _cpp, "c++": _cpp, "c": _cpp, "cc": _cpp, "h": _cpp,
    "sql": _sql, "sqlite": _sql, "postgres": _sql, "mysql": _sql,
}


def _tokens(code, lang):
    fn = LANGS.get((lang or "").lower())
    if fn is None:
        return [(None, code)]
    return fn(code)


def highlight(code, lang):
    """Return HTML for the code: every token escaped once, coloured by class."""
    code = code.replace("\r\n", "\n").expandtabs(4).rstrip("\n")
    parts = []
    for cls, text in _tokens(code, lang):
        if not text:
            continue
        parts.append('<span class="%s">%s</span>' % (cls, esc(text)) if cls else esc(text))
    return "".join(parts)


def _split_lines(html):
    """Split highlighted HTML into lines, closing and reopening any span that
    crosses a newline (block comments, triple-quoted strings)."""
    lines, cur, open_cls = [], [], None
    for piece in re.split(r'(<span class="[^"]+">|</span>|\n)', html):
        if not piece:
            continue
        m = re.match(r'<span class="([^"]+)">', piece)
        if m:
            open_cls = m.group(1)
            cur.append(piece)
        elif piece == "</span>":
            open_cls = None
            cur.append(piece)
        elif piece == "\n":
            if open_cls:
                cur.append("</span>")
            lines.append("".join(cur))
            cur = ['<span class="%s">' % open_cls] if open_cls else []
        else:
            cur.append(piece)
    lines.append("".join(cur))
    return lines


_LANG_LABEL = {"python": "python", "py": "python", "python3": "python3",
               "js": "javascript", "ts": "typescript", "cpp": "c++", "cc": "c++"}


def code_block(code, lang, name=None, lines=False, hl=()):
    """A copyable code block. `lines=True` numbers the lines; `hl` is an
    iterable of 1-based line numbers to mark (walkthroughs)."""
    body = highlight(code, lang)
    if lines or hl:
        hl = set(hl)
        body = "".join('<span class="ln%s">%s\n</span>' % (" hl" if i in hl else "", ln)
                       for i, ln in enumerate(_split_lines(body), 1))
        body = body[:-len("\n</span>")] + "</span>"
    label = _LANG_LABEL.get((lang or "").lower(), lang or "")
    bar = ['<div class="cb-bar">']
    if label:
        bar.append('<span class="cb-lang">%s</span>' % esc(label))
    if name:
        bar.append('<span class="cb-name">%s</span>' % esc(name))
    bar.append('<button type="button" class="cb-copy" aria-live="polite">Copy</button></div>')
    cls = "codeblock lines" if (lines or hl) else "codeblock"
    return ('<div class="%s">\n%s\n<pre><code%s>%s</code></pre>\n</div>'
            % (cls, "".join(bar), ' data-numbered="1"' if (lines or hl) else "", body))


def annotated_block(code, lang, notes, name=None, hint="Pick a marked line to read what it does."):
    """Code where marked lines explain themselves.

    notes: {line_number: "note text"}; the note accepts `backticks` for inline
    code and **bold**, and is escaped for you.

    The marked lines form ONE tab stop (roving tabindex; arrow keys move between
    them), so a long listing never buries the rest of the page behind Tab
    presses. The notes are also written out as a list that prints and that
    screen readers can reach."""
    from build import inline            # local import: build.py imports us too
    body = highlight(code, lang)
    src_lines = _split_lines(body)
    notes = {int(k): v for k, v in notes.items()}
    bad = [n for n in notes if n < 1 or n > len(src_lines)]
    if bad:
        raise ValueError("annotated_block: note line(s) %s outside 1..%d" % (bad, len(src_lines)))
    first = min(notes) if notes else None
    rows = []
    for i, ln in enumerate(src_lines, 1):
        if i in notes:
            rows.append('<span class="ln has-note" data-line="%d" tabindex="%s" role="button" '
                        'aria-label="Line %d: explain">%s\n</span>'
                        % (i, "0" if i == first else "-1", i, ln))
        else:
            rows.append('<span class="ln">%s\n</span>' % ln)
    code_html = "".join(rows)
    code_html = code_html[:-len("\n</span>")] + "</span>"
    label = _LANG_LABEL.get((lang or "").lower(), lang or "")
    items = "".join('<li data-line="%d"><b>Line %d.</b> %s</li>' % (n, n, inline(notes[n]))
                    for n in sorted(notes))
    return ('<div class="codeblock lines annot">\n<div class="cb-bar">'
            + ('<span class="cb-lang">%s</span>' % esc(label) if label else "")
            + ('<span class="cb-name">%s</span>' % esc(name) if name else "")
            + '<button type="button" class="cb-copy" aria-live="polite">Copy</button></div>\n'
            + '<pre><code data-numbered="1">%s</code></pre>\n' % code_html
            + '<div class="annot-note" aria-live="polite"><span class="annot-hint">%s</span></div>\n' % esc(hint)
            + '<ol class="annot-notes">%s</ol>\n</div>' % items)


if __name__ == "__main__":
    import sys
    if len(sys.argv) != 3:
        print("usage: highlight.py <lang> <file>   (prints a code block)")
        sys.exit(2)
    with open(sys.argv[2], encoding="utf-8") as fh:
        print(code_block(fh.read(), sys.argv[1], name=sys.argv[2]))
