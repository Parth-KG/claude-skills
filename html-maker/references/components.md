# Component kit

Paste-ready pieces. The scaffold's CSS already defines the base classes
(`card`, `stat`, `callout`, `acc`, `term`, `chip`, `grid`). The pieces below add
the JS-driven components. The digit-page pieces — figure panel, rail, code
cards with tappable library calls, function cards, notes, typeset maths, ledger
and the rest — are already styled and wired in the scaffold; their markup is in
`explainer-kit.md`. Language-study pages use `language.md` instead of this file. Each snippet is self-contained — drop the HTML into a
section and the `<script>` anywhere before `</body>`. All JS is plain and
event-delegated where it matters, so it survives `continue` appends.

Keep in mind the two modes:
- **Explainer** leans on: tooltip glossary, click-to-expand diagrams, the
  searchable reference, and (opt-in) flashcards / quiz / mock-interview.
- **Report** leans on: stat + callout cards, data tables, charts, pull quotes,
  and an exec-summary block up top. Report mode may freely improvise layout.

## Escaping content (read this before pasting anything verbatim)

Content that arrives as text — code, log output, config, XML, a quoted error —
becomes markup the moment it lands in the file. Three characters have to be
replaced **every time**, in this order:

| Character | Write as |
|---|---|
| `&` | `&amp;` (first, or you double-escape the others) |
| `<` | `&lt;` |
| `>` | `&gt;` |

Without this, a snippet containing `</script>`, `<div>`, or `-->` silently
truncates the page at that point — the browser shows no error, the rest of the
document just disappears. `-->` is the sharp edge, because it also closes the
`<!-- FILL:id -->` markers.

Two more rules for the same reason:
- **Inside a `<script>`, escaping is not enough.** A JS string containing
  `</script>` ends the script tag regardless of quoting. Write it as
  `"<\/script>"`. This matters for the quiz and flashcard data arrays, which
  hold author-supplied text.
- **Attribute values** (`data-tip`, `data-t`, `data-b`) additionally need `"`
  written as `&quot;`.

When the content is long or came from a file, escape it programmatically rather
than by eye — one missed `<` costs the whole page.

---

## Always-available

### Code block (copy button, optional line numbers)
The CSS and the copy/numbering JS are already in the scaffold — no `<script>` to
paste, and blocks added by a later `continue` still work. Escape the code first
(see the rule above).
```html
<div class="codeblock">
  <div class="cb-bar">
    <span class="cb-lang">python</span>
    <span class="cb-name">retry.py</span>
    <button type="button" class="cb-copy" aria-live="polite">Copy</button>
  </div>
<pre><code>def fetch(url, tries=3):
    for n in range(tries):
        if n &lt; tries - 1:
            continue
    return None</code></pre>
</div>
```
Notes that matter:
- Open `<pre>` at column zero. `<pre>` preserves whitespace, so indenting the
  tag itself indents the first line of the code with it.
- No trailing newline before `</code>` — it prints as a blank last line.
- `cb-lang` and `cb-name` are both optional; drop either span. With neither, drop
  the whole `cb-bar` only if you also don't want the copy button.
- Add `class="codeblock lines"` for line numbers. They are `::before` content,
  so they never end up in a copy or a selection. On a walkthrough you can then
  mark a line with `<span class="ln hl">…</span>` — but only if you write the
  spans yourself; the auto-numberer skips a block that already has them.
- The copy button falls back to `execCommand` when `navigator.clipboard` is
  unavailable, which happens on `file://` in some browsers. Don't "simplify" it.

### Exec-summary / TL;DR block (report mode, put it first)
```html
<section id="summary" class="reveal">
  <div class="eyebrow">In short</div>
  <div class="card" style="border-left:3px solid var(--accent)">
    <p class="lead" style="margin-bottom:10px">One-sentence bottom line.</p>
    <p>Two or three sentences of the essential context, so a skimmer who reads
       only this box still leaves with the point.</p>
  </div>
</section>
```

### Data table
```html
<div style="overflow-x:auto">
<table class="tbl">
  <thead><tr><th>Column</th><th>Value</th><th>Note</th></tr></thead>
  <tbody>
    <tr><td>Row one</td><td>123</td><td>context</td></tr>
    <tr><td>Row two</td><td>456</td><td>context</td></tr>
  </tbody>
</table>
</div>
<style>
.tbl{width:100%; border-collapse:collapse; font-size:14px; margin:16px 0}
.tbl th,.tbl td{text-align:left; padding:10px 14px; border-bottom:1px solid var(--line)}
.tbl th{font-family:var(--mono); font-size:11px; letter-spacing:.06em;
  text-transform:uppercase; color:var(--ink-faint)}
.tbl tbody tr:hover{background:var(--panel)}
.tbl td{color:var(--ink-dim)}
</style>
```

### Pull quote
```html
<blockquote class="pull">
  The single line worth pulling out of the surrounding prose.
  <cite>— attribution, optional</cite>
</blockquote>
<style>
.pull{margin:24px 0; padding:6px 0 6px 22px; border-left:3px solid var(--accent);
  font-family:var(--disp); font-size:22px; line-height:1.35; color:var(--ink)}
.pull cite{display:block; margin-top:8px; font-family:var(--sans); font-size:14px;
  font-style:normal; color:var(--ink-faint)}
</style>
```

### Charts (bar, line, donut — inline SVG, works offline)

**Before you draw anything:** a chart is a claim about numbers. Use only figures
that came from the user, their files, or a cited source. Never invent, round to
a nicer story, or extend a series past the data you were given — a fabricated
data point looks exactly as authoritative as a real one, and in report mode that
is the single most damaging thing this skill can produce. If a number is missing,
leave the gap and say so in the caption. Compute coordinates from the values;
never hand-place bar heights by eye.

Paste this helper once per page (anywhere before `</body>`), then call it per
chart. It draws gridlines and axis labels, sizes the axis to a clean round top,
adds a `<title>` on every shape for hover, and emits a visually hidden data table
so the numbers reach screen readers, in-page search, and anyone who copies the
page.

```html
<script>
/* html-maker chart helper — bar, line, donut. Inline SVG, no dependencies. */
(function(){
  "use strict";
  var W = 640, PAD_L = 54, PAD_R = 18, PAD_T = 18, PAD_B = 40;
  var PALETTE = [
    "var(--accent)", "var(--accent-2)", "var(--accent-3)",
    "color-mix(in srgb,var(--accent) 55%,var(--bg-2))",
    "color-mix(in srgb,var(--accent-2) 55%,var(--bg-2))",
    "color-mix(in srgb,var(--accent-3) 55%,var(--bg-2))"
  ];

  function esc(s){
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }
  function r1(n){ return Math.round(n * 10) / 10; }
  function fmt(n, unit){
    var s = (Math.round(n * 100) / 100).toString();
    return unit ? (unit === "%" ? s + "%" : unit + s) : s;
  }
  /* Round the axis top up so that max/4 is itself a clean number — otherwise
     the gridline labels come out as 17.75, 35.5, 53.25. */
  function niceCeil(v){
    if(!(v > 0)) return 1;
    var raw = v / 4;
    var mag = Math.pow(10, Math.floor(Math.log(raw) / Math.LN10));
    var n = raw / mag, step;
    if(n <= 1) step = 1;
    else if(n <= 1.5) step = 1.5;
    else if(n <= 2) step = 2;
    else if(n <= 2.5) step = 2.5;
    else if(n <= 4) step = 4;
    else if(n <= 5) step = 5;
    else if(n <= 7.5) step = 7.5;
    else step = 10;
    return step * mag * 4;
  }
  function gridY(max, plotH, unit){
    var out = "", i, v, y;
    for(i = 0; i <= 4; i++){
      v = max * i / 4;
      y = r1(PAD_T + plotH - (i / 4) * plotH);
      out += '<line x1="' + PAD_L + '" y1="' + y + '" x2="' + (W - PAD_R) + '" y2="' + y +
             '" stroke="var(--line)" stroke-width="1"/>' +
             '<text x="' + (PAD_L - 9) + '" y="' + (y + 4) + '" fill="var(--ink-faint)" ' +
             'font-size="10.5" text-anchor="end">' + esc(fmt(v, unit)) + '</text>';
    }
    return out;
  }
  /* a visually hidden table so the numbers are readable by screen readers,
     by search, and by anyone who copies the page */
  function srTable(caption, cols, rows){
    var t = '<table class="sr-only"><caption>' + esc(caption) + '</caption><thead><tr>';
    cols.forEach(function(c){ t += "<th>" + esc(c) + "</th>"; });
    t += "</tr></thead><tbody>";
    rows.forEach(function(row){
      t += "<tr>";
      row.forEach(function(cell){ t += "<td>" + esc(cell) + "</td>"; });
      t += "</tr>";
    });
    return t + "</tbody></table>";
  }
  function frame(label, inner, h){
    return '<svg viewBox="0 0 ' + W + " " + h + '" width="100%" role="img" ' +
           'aria-label="' + esc(label) + '" font-family="var(--mono)">' + inner + "</svg>";
  }

  function bar(data, opts){
    opts = opts || {};
    var h = opts.height || 260, plotH = h - PAD_T - PAD_B, plotW = W - PAD_L - PAD_R;
    var vals = data.map(function(d){ return d.v; });
    var max = opts.max || niceCeil(Math.max.apply(null, vals));
    var slot = plotW / data.length, bw = Math.min(slot * 0.62, 64);
    var s = gridY(max, plotH, opts.unit);
    data.forEach(function(d, i){
      var bh = r1((d.v / max) * plotH);
      var x = r1(PAD_L + i * slot + (slot - bw) / 2);
      var y = r1(PAD_T + plotH - bh);
      s += '<rect x="' + x + '" y="' + y + '" width="' + r1(bw) + '" height="' + bh +
           '" rx="4" fill="' + (d.color || PALETTE[0]) + '" opacity=".88">' +
           "<title>" + esc(d.label + ": " + fmt(d.v, opts.unit)) + "</title></rect>" +
           '<text x="' + r1(x + bw / 2) + '" y="' + r1(y - 7) + '" fill="var(--ink-dim)" ' +
           'font-size="11" text-anchor="middle">' + esc(fmt(d.v, opts.unit)) + "</text>" +
           '<text x="' + r1(x + bw / 2) + '" y="' + (h - PAD_B + 20) + '" fill="var(--ink-faint)" ' +
           'font-size="11" text-anchor="middle">' + esc(d.label) + "</text>";
    });
    return frame(opts.label || "Bar chart", s, h) +
           srTable(opts.label || "Chart data", ["Label", "Value"],
                   data.map(function(d){ return [d.label, fmt(d.v, opts.unit)]; }));
  }

  function line(series, labels, opts){
    opts = opts || {};
    var h = opts.height || 260, plotH = h - PAD_T - PAD_B, plotW = W - PAD_L - PAD_R;
    var all = [];
    series.forEach(function(s){ all = all.concat(s.values); });
    var max = opts.max || niceCeil(Math.max.apply(null, all));
    var n = labels.length;
    var xAt = function(i){ return r1(PAD_L + (n === 1 ? plotW / 2 : (i / (n - 1)) * plotW)); };
    var yAt = function(v){ return r1(PAD_T + plotH - (v / max) * plotH); };
    var s = gridY(max, plotH, opts.unit);

    labels.forEach(function(lab, i){
      s += '<text x="' + xAt(i) + '" y="' + (h - PAD_B + 20) + '" fill="var(--ink-faint)" ' +
           'font-size="11" text-anchor="middle">' + esc(lab) + "</text>";
    });
    series.forEach(function(ser, si){
      var color = ser.color || PALETTE[si % PALETTE.length];
      var pts = ser.values.map(function(v, i){ return xAt(i) + "," + yAt(v); }).join(" ");
      var draw = opts.draw ? ' class="hm-draw"' : "", fade = opts.draw ? ' class="hm-fade"' : "";
      if(opts.area && series.length === 1){
        s += '<path' + fade + ' d="M' + xAt(0) + "," + r1(PAD_T + plotH) + " L" + pts.replace(/ /g, " L") +
             " L" + xAt(n - 1) + "," + r1(PAD_T + plotH) + 'Z" fill="' + color + '" fill-opacity=".14"/>';
      }
      s += '<polyline' + draw + ' points="' + pts + '" fill="none" stroke="' + color +
           '" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"' +
           (opts.draw ? ' style="filter:drop-shadow(0 0 6px ' + color + ')"' : "") + "/>";
      ser.values.forEach(function(v, i){
        s += '<circle' + fade + ' cx="' + xAt(i) + '" cy="' + yAt(v) + '" r="3.2" fill="' + color + '">' +
             "<title>" + esc(ser.name + " " + labels[i] + ": " + fmt(v, opts.unit)) +
             "</title></circle>";
      });
    });
    if(series.length > 1){
      series.forEach(function(ser, si){
        var color = ser.color || PALETTE[si % PALETTE.length];
        var x = PAD_L + si * 130;
        s += '<rect x="' + x + '" y="4" width="9" height="9" rx="2" fill="' + color + '"/>' +
             '<text x="' + (x + 15) + '" y="12.5" fill="var(--ink-dim)" font-size="11">' +
             esc(ser.name) + "</text>";
      });
    }
    var rows = labels.map(function(lab, i){
      return [lab].concat(series.map(function(ser){ return fmt(ser.values[i], opts.unit); }));
    });
    return frame(opts.label || "Line chart", s, h) +
           srTable(opts.label || "Chart data",
                   ["Point"].concat(series.map(function(ser){ return ser.name; })), rows);
  }

  function donut(data, opts){
    opts = opts || {};
    var h = opts.height || 240;
    var cx = 130, cy = h / 2, rOut = 88, rIn = 54;
    var total = data.reduce(function(a, d){ return a + d.v; }, 0) || 1;
    var s = "", a0 = -Math.PI / 2;

    function polar(rad, ang){
      return [r1(cx + rad * Math.cos(ang)), r1(cy + rad * Math.sin(ang))];
    }
    if(data.length === 1){
      s += '<circle cx="' + cx + '" cy="' + cy + '" r="' + ((rOut + rIn) / 2) +
           '" fill="none" stroke="' + (data[0].color || PALETTE[0]) +
           '" stroke-width="' + (rOut - rIn) + '"><title>' +
           esc(data[0].label + ": 100%") + "</title></circle>";
    } else {
      data.forEach(function(d, i){
        var a1 = a0 + (d.v / total) * Math.PI * 2;
        var large = (a1 - a0) > Math.PI ? 1 : 0;
        var p0 = polar(rOut, a0), p1 = polar(rOut, a1),
            q1 = polar(rIn, a1), q0 = polar(rIn, a0);
        s += '<path d="M' + p0 + " A" + rOut + "," + rOut + " 0 " + large + " 1 " + p1 +
             " L" + q1 + " A" + rIn + "," + rIn + " 0 " + large + " 0 " + q0 + 'Z" fill="' +
             (d.color || PALETTE[i % PALETTE.length]) + '" opacity=".9"><title>' +
             esc(d.label + ": " + Math.round(d.v / total * 100) + "%") + "</title></path>";
        a0 = a1;
      });
    }
    if(opts.centre){
      s += '<text x="' + cx + '" y="' + (cy + 2) + '" fill="var(--ink)" font-size="21" ' +
           'font-weight="700" text-anchor="middle">' + esc(opts.centre) + "</text>";
      if(opts.centreCap){
        s += '<text x="' + cx + '" y="' + (cy + 20) + '" fill="var(--ink-faint)" ' +
             'font-size="10.5" text-anchor="middle">' + esc(opts.centreCap) + "</text>";
      }
    }
    data.forEach(function(d, i){
      var y = 34 + i * 25;
      s += '<rect x="272" y="' + (y - 9) + '" width="10" height="10" rx="2" fill="' +
           (d.color || PALETTE[i % PALETTE.length]) + '"/>' +
           '<text x="292" y="' + y + '" fill="var(--ink-dim)" font-size="12">' +
           esc(d.label) + "</text>" +
           '<text x="' + (W - PAD_R) + '" y="' + y + '" fill="var(--ink-faint)" font-size="12" ' +
           'text-anchor="end">' + Math.round(d.v / total * 100) + "%</text>";
    });
    return frame(opts.label || "Donut chart", s, h) +
           srTable(opts.label || "Chart data", ["Segment", "Value", "Share"],
                   data.map(function(d){
                     return [d.label, fmt(d.v, opts.unit),
                             Math.round(d.v / total * 100) + "%"];
                   }));
  }

  window.hmChart = {
    bar: function(id, data, opts){ document.getElementById(id).innerHTML = bar(data, opts); },
    line: function(id, series, labels, opts){
      document.getElementById(id).innerHTML = line(series, labels, opts);
    },
    donut: function(id, data, opts){ document.getElementById(id).innerHTML = donut(data, opts); }
  };
})();
</script>
```

Then, per chart:
```html
<figure class="chart">
  <div id="c-rev"></div>
  <figcaption>Quarterly revenue, $m. Source: 2025 annual report.</figcaption>
</figure>
<script>
  hmChart.bar("c-rev", [
    {label:"Q1", v:32}, {label:"Q2", v:57}, {label:"Q3", v:44}, {label:"Q4", v:71}
  ], {label:"Quarterly revenue in millions of dollars", unit:"$"});

  hmChart.line("c-trend",
    [{name:"2024", values:[10,25,18,40]}, {name:"2025", values:[15,30,35,38]}],
    ["Q1","Q2","Q3","Q4"],
    {label:"Revenue by quarter, 2024 versus 2025", area:false});

  hmChart.donut("c-split", [
    {label:"Direct", v:5}, {label:"Partner", v:3}, {label:"Other", v:2}
  ], {label:"Revenue by channel", centre:"10", centreCap:"$m total"});
</script>
```

Options: `label` (required in spirit — it becomes the SVG's `aria-label` and the
data table's caption, so write a real sentence), `height`, `max` to pin the axis,
`unit` (`"%"` is appended, anything else is prefixed, so `"$"` gives `$32`),
`color` per datum to override the palette, `area:true` for a filled single-series
line, `draw:true` to have a line chart trace itself the first time it scrolls into
view (the digit page's loss curve; the scaffold does the animating and skips it
under reduced motion), and `centre`/`centreCap` for donut centre text.

Wrap a chart in the explainer kit's figure panel (`.figpanel`, see
`explainer-kit.md`) when it is a centrepiece rather than a supporting figure.

Colours cycle `--accent`, `--accent-2`, `--accent-3` and then muted mixes of the
same three, so charts retint with the page.

Reach for Chart.js via CDN only if the page will definitely be online and you
need something these three can't do — inline SVG is the default, because it
survives being opened offline.

### Searchable, chip-filtered reference (the "library" pattern)
A live-filter box + category chips over a hand-written list of items — glossaries
and catalogues. **For a code walkthrough, use `hmRef` in `explainer-kit.md`
instead:** it builds the same thing from the `HM_DOCS` data that powers the
tappable calls, so the inline docs and the reference can never disagree.
```html
<div class="ref">
  <input class="filter" id="refSearch" placeholder="Filter…" aria-label="Filter reference">
  <div class="chips" id="refChips">
    <span class="chip active" data-cat="all">All</span>
    <span class="chip" data-cat="numpy">NumPy</span>
    <span class="chip" data-cat="sklearn">scikit-learn</span>
  </div>
  <div class="ref-list" id="refList">
    <div class="ref-item" data-cat="numpy"><code>np.dot(a, b)</code>
      <span>Matrix / dot product of two arrays.</span></div>
    <div class="ref-item" data-cat="sklearn"><code>train_test_split(X, y)</code>
      <span>Split arrays into train and test subsets.</span></div>
  </div>
  <div class="no-hits" id="refNone" style="display:none">No matches</div>
</div>
<style>
.ref-list{display:flex; flex-direction:column; gap:6px; margin-top:10px}
.ref-item{padding:10px 14px; border:1px solid var(--line); border-radius:var(--r-sm);
  background:var(--panel); font-size:14px}
.ref-item code{margin-right:10px}
.ref-item span{color:var(--ink-dim)}
</style>
<script>
(function(){
  var box=document.getElementById("refSearch"),
      chips=document.getElementById("refChips"),
      items=Array.prototype.slice.call(document.querySelectorAll("#refList .ref-item")),
      none=document.getElementById("refNone"), cat="all";
  function apply(){
    var q=(box.value||"").trim().toLowerCase(), hits=0;
    items.forEach(function(it){
      var okCat=(cat==="all"||it.dataset.cat===cat);
      var okQ=it.textContent.toLowerCase().indexOf(q)!==-1;
      var show=okCat&&okQ; it.style.display=show?"":"none"; if(show)hits++;
    });
    none.style.display=hits?"none":"block";
  }
  box.addEventListener("input",apply);
  chips.addEventListener("click",function(e){
    var c=e.target.closest(".chip"); if(!c)return;
    chips.querySelectorAll(".chip").forEach(function(x){x.classList.remove("active");});
    c.classList.add("active"); cat=c.dataset.cat; apply();
  });
})();
</script>
```

### Click-to-expand diagram with detail panel
Clickable nodes that populate a shared panel — good for architectures where each
box needs a paragraph. For a drawn diagram with wires and a direction toggle, or a
numbered pipeline, use the figure panel / `hmNet` / rail in `explainer-kit.md`.
```html
<div class="xdiagram">
  <div class="nodes">
    <button class="node" data-node="cam" data-t="Camera" data-b="Captures frames and streams them onward.">📷 Camera</button>
    <button class="node" data-node="srv" data-t="Server" data-b="Runs inference and returns a label.">🖥️ Server</button>
  </div>
  <div class="node-detail" id="nodeDetail" hidden>
    <h3 id="ndTitle"></h3><p id="ndBody"></p>
  </div>
</div>
<style>
.nodes{display:flex; flex-wrap:wrap; gap:10px; margin:12px 0}
.node{padding:12px 16px; border:1px solid var(--line-2); border-radius:var(--r-sm);
  background:var(--panel); color:var(--ink); font-family:var(--disp); font-weight:600;
  cursor:pointer; transition:.15s}
.node:hover,.node.sel{border-color:var(--accent);
  background:color-mix(in srgb,var(--accent) 14%,transparent)}
.node-detail{border:1px solid var(--line); border-left:3px solid var(--accent);
  border-radius:0 var(--r) var(--r) 0; padding:16px 18px; margin-top:8px}
</style>
<script>
(function(){
  var panel=document.getElementById("nodeDetail"),
      t=document.getElementById("ndTitle"), b=document.getElementById("ndBody");
  document.querySelectorAll(".node").forEach(function(n){
    n.addEventListener("click",function(){
      document.querySelectorAll(".node").forEach(function(x){x.classList.remove("sel");});
      n.classList.add("sel");
      t.textContent=n.dataset.t; b.textContent=n.dataset.b; panel.hidden=false;
    });
  });
})();
</script>
```

---

## Opt-in (use when the content suits)

### Flip flashcards
```html
<div class="cards">
  <div class="fc" tabindex="0"><div class="fc-in">
    <div class="fc-face fc-front">What does SGD stand for?</div>
    <div class="fc-face fc-back">Stochastic Gradient Descent.</div>
  </div></div>
</div>
<style>
.cards{display:grid; grid-template-columns:repeat(auto-fill,minmax(220px,1fr)); gap:12px}
.fc{perspective:1000px; cursor:pointer; min-height:130px; outline:none}
.fc-in{position:relative; width:100%; height:100%; min-height:130px;
  transition:transform .5s; transform-style:preserve-3d}
.fc.flip .fc-in{transform:rotateY(180deg)}
.fc-face{position:absolute; inset:0; backface-visibility:hidden;
  border:1px solid var(--line); border-radius:var(--r); padding:16px;
  display:flex; align-items:center; justify-content:center; text-align:center;
  background:var(--panel)}
.fc-front{font-family:var(--disp); font-weight:600}
.fc-back{transform:rotateY(180deg); color:var(--ink-dim);
  border-color:var(--accent)}
@media (prefers-reduced-motion:reduce){.fc-in{transition:none}}
</style>
<script>
(function(){
  function toggle(c){ c.classList.toggle("flip"); }
  document.querySelectorAll(".fc").forEach(function(c){
    c.addEventListener("click",function(){toggle(c);});
    c.addEventListener("keydown",function(e){
      if(e.key==="Enter"||e.key===" "){e.preventDefault();toggle(c);}
    });
  });
})();
</script>
```

### Multiple-choice quiz
```html
<div class="quiz" data-answer="1">
  <p class="q"><strong>Q.</strong> Which init keeps variance stable for ReLU nets?</p>
  <div class="opts">
    <button class="opt">Zero init</button>
    <button class="opt">He init</button>
    <button class="opt">Large random init</button>
  </div>
  <div class="explain" hidden>He initialization scales weights by √(2/n_in),
    which keeps activation variance roughly constant through ReLU layers.</div>
</div>
<style>
.opts{display:flex; flex-direction:column; gap:6px; margin:10px 0}
.opt{text-align:left; padding:10px 14px; border:1px solid var(--line-2);
  border-radius:var(--r-sm); background:var(--panel); color:var(--ink); cursor:pointer}
.opt:hover{border-color:var(--accent)}
.opt.correct{border-color:var(--ok); background:color-mix(in srgb,var(--ok) 16%,transparent)}
.opt.wrong{border-color:var(--bad); background:color-mix(in srgb,var(--bad) 16%,transparent)}
.explain{margin-top:8px; font-size:14px; color:var(--ink-dim);
  border-left:2px solid var(--accent); padding-left:12px}
</style>
<script>
(function(){
  document.querySelectorAll(".quiz").forEach(function(q){
    var ans=parseInt(q.dataset.answer,10),
        opts=Array.prototype.slice.call(q.querySelectorAll(".opt")),
        ex=q.querySelector(".explain"), done=false;
    opts.forEach(function(o,i){
      o.addEventListener("click",function(){
        if(done)return; done=true;
        opts[ans].classList.add("correct");
        if(i!==ans) o.classList.add("wrong");
        if(ex) ex.hidden=false;
      });
    });
  });
})();
</script>
```

### Mock-interview engine
Steps through questions; reveal a model answer, then self-rate to move on.
```html
<div class="mock" id="mock">
  <div class="mock-bar"><span id="mockPos">1</span> / <span id="mockTot">2</span></div>
  <p class="mock-q" id="mockQ"></p>
  <div class="mock-a" id="mockA" hidden></div>
  <div class="mock-btns">
    <button class="opt" id="mockReveal">Reveal answer</button>
    <button class="opt" id="mockNext" hidden>Next →</button>
  </div>
</div>
<style>
.mock{border:1px solid var(--line); border-radius:var(--r); padding:18px 20px}
.mock-bar{font-family:var(--mono); font-size:11px; color:var(--ink-faint);
  letter-spacing:.1em; margin-bottom:10px}
.mock-q{font-family:var(--disp); font-weight:600; font-size:18px}
.mock-a{margin:10px 0; color:var(--ink-dim);
  border-left:2px solid var(--accent); padding-left:12px}
.mock-btns{display:flex; gap:8px; margin-top:10px}
</style>
<script>
(function(){
  var Q=[
    {q:"Explain the bias–variance tradeoff.",
     a:"Simple models underfit (high bias); complex ones overfit (high variance). The goal is the sweet spot that minimizes total error on unseen data."},
    {q:"Why use mini-batch SGD over full-batch?",
     a:"Cheaper per step, fits in memory, and the gradient noise helps escape sharp minima and generalize better."}
  ];
  var i=0,
      qEl=document.getElementById("mockQ"), aEl=document.getElementById("mockA"),
      rv=document.getElementById("mockReveal"), nx=document.getElementById("mockNext"),
      pos=document.getElementById("mockPos"), tot=document.getElementById("mockTot");
  tot.textContent=Q.length;
  function render(){
    qEl.textContent=Q[i].q; aEl.textContent=Q[i].a; aEl.hidden=true;
    rv.hidden=false; nx.hidden=true; pos.textContent=i+1;
  }
  rv.addEventListener("click",function(){aEl.hidden=false; rv.hidden=true;
    nx.hidden=(i>=Q.length-1);});
  nx.addEventListener("click",function(){ if(i<Q.length-1){i++; render();} });
  render();
})();
</script>
```
