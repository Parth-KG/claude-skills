# Explainer kit (from the digit-recognizer page)

The pieces that make a walkthrough *understandable* rather than just long. All
their CSS and behaviour are already in `assets/scaffold.html`, so a page only
needs the markup below. Nothing here needs a `<script>` of its own except
`HM_DOCS` (the data behind tappable calls and `hmRef`) and `hmNet` (a node
diagram generator, pasted only when a page draws one).

**Colour roles**, used consistently so a reader learns them once:
`--accent` is the forward / primary signal, `--accent-2` the counter-signal
(gradients, errors, the reverse direction), `--accent-3` the bridge (maths,
types, the project's own functions), `--ok` and `--warn` carry meaning. Pick
the accents per topic from Catppuccin (see `design-system.md`); the roles stay.

**Which pieces for which job:**

| Reader needs to… | Use |
|---|---|
| see the whole system before the parts | figure panel + `hmNet` (or any SVG), then a rail |
| read real code and look up calls without leaving it | code card with `libtok` + `HM_DOCS` |
| know exactly what a function takes and gives back | function card |
| follow code line by line | ledger |
| follow a formula | eqlabel + eq (+ frac); the one result everything hangs on → keyres |
| track how data changes shape between steps | shape chips |
| see a loop's skeleton before its details | anatomy |
| find any call again later | `hmRef` |
| see input → output once, concretely | tryit (+ samples strip for real inputs) |

Escape code before pasting it (the escaping rule is in `components.md`).

---

## Section header with jump chips

Every section after the hero opens with the scaffold's `.sec-head`. When a
section has several sub-parts, add jump chips under the lead; each `href`
points at an `h3` id in the section.
```html
<div class="sec-head">
  <div class="sec-eyebrow"><span class="idx">03</span><span>the core</span><span class="rule"></span><span class="meta">53 lines · 1 class · 7 methods</span></div>
  <h2><span class="fname">model.py</span></h2>
  <p class="lead">What this part does, in two sentences.</p>
  <div class="jumps">
    <a class="jump" href="#m-forward">forward</a>
    <a class="jump" href="#m-backward">backward</a>
  </div>
</div>
...
<h3 id="m-forward">forward<span class="tag">method</span></h3>
```
`h2 .fname` sets a filename in mono accent; for prose sections write a normal H2.

## Figure panel (with optional direction toggle)

The frame for a centrepiece figure: an SVG diagram, a chart, an image. The toggle
is optional; with it, the button marked `data-alt` turns the panel to the
counter-signal colour and reverses animated wires.
```html
<div class="figpanel">
  <div class="fp-head">
    <span class="fp-title"><span class="fp-dot" aria-hidden="true"></span><span class="fp-title-text">Forward pass: activations flow left → right</span></span>
    <div class="fp-toggle" role="group" aria-label="Direction">
      <button type="button" aria-pressed="true"
        data-title="Forward pass: activations flow left → right"
        data-cap="Each input feeds every hidden unit. <b>Toggle Backward</b> to see gradients travel the same wires in reverse.">Forward ▸</button>
      <button type="button" aria-pressed="false" data-alt
        data-title="Backward pass: gradients flow right → left"
        data-cap="The error at the output is sent back through the same weights to compute <b>dW2, dW1</b>.">◂ Backward</button>
    </div>
  </div>
  <div class="fp-body">
    <svg id="net" viewBox="0 0 900 360" role="img" aria-label="Network: 784 inputs, 64 hidden, 10 outputs"></svg>
  </div>
  <div class="fp-cap">Each input feeds every hidden unit. <b>Toggle Backward</b> to see gradients travel the same wires in reverse.</div>
</div>
```
Without a toggle, drop the `.fp-toggle` div and the data attributes. The
caption is the place for the one-sentence reading of the figure.

### hmNet: layered node-and-wire diagram

Draws layers of nodes joined by animated dashed wires into an empty SVG. Paste
once, call per diagram. Keep `n` small (4–10): it is a picture of the idea, not
every unit.
```html
<script>
function hmNet(svgId, layers, W, H){
  var NS = "http://www.w3.org/2000/svg", svg = document.getElementById(svgId);
  W = W || 900; H = H || 360; var pad = 44, di = 0;
  function el(t, a, txt){ var e = document.createElementNS(NS, t); for(var k in a) e.setAttribute(k, a[k]); if(txt != null) e.textContent = txt; svg.appendChild(e); return e; }
  layers.forEach(function(L, li){
    L.x = L.x || Math.round(pad + 100 + li * (W - 2 * pad - 200) / Math.max(1, layers.length - 1));
    var span = H - pad * 2 - 46, gap = L.n > 1 ? span / (L.n - 1) : 0;
    L.ys = []; for(var i = 0; i < L.n; i++) L.ys.push(L.n > 1 ? pad + 30 + i * gap : H / 2);
  });
  for(var l = 0; l < layers.length - 1; l++){
    layers[l].ys.forEach(function(ay){ layers[l + 1].ys.forEach(function(by){
      var ln = el("line", {x1:layers[l].x, y1:ay, x2:layers[l + 1].x, y2:by, "class":"edge"});
      ln.style.animationDelay = (-(di++ % 14) * 0.11) + "s";
    }); });
  }
  layers.forEach(function(L){
    L.ys.forEach(function(y, i){
      el("circle", {cx:L.x, cy:y, r:(L.labels ? 12 : 9), "class":"vnode"});
      if(L.labels) el("text", {x:L.x, y:y + 4, "class":"vlbl"}, L.labels[i]);
    });
    if(L.more) el("text", {x:L.x, y:L.ys[L.ys.length - 1] + 26, "class":"vlbl"}, "⋮");
    el("text", {x:L.x, y:26, "class":"vlayer"}, L.label);
    if(L.sub) el("text", {x:L.x, y:H - 16, "class":"vsub"}, L.sub);
  });
}
hmNet("net", [
  {n:5,  label:"INPUT",  sub:"784 px", more:true},
  {n:6,  label:"HIDDEN", sub:"64 · ReLU"},
  {n:10, label:"OUTPUT", sub:"10 · softmax", labels:[0,1,2,3,4,5,6,7,8,9]}
]);
</script>
```
For anything that is not layered (a state machine, an architecture), hand-write
the SVG using the same classes: `.edge` for animated wires, `.vnode` for nodes,
`.vlbl`/`.vlayer`/`.vsub` for text. They retint and flip with the toggle.

## Pipeline rail

The whole flow in one strip. Put one under the hero and, if the page is long, a
recap at the end.
```html
<div class="rail">
  <div class="rail-step"><div class="rail-n">01</div><div class="rail-f">data_loader</div><div class="rail-d">Fetch 70k images</div></div>
  <div class="rail-step"><div class="rail-n">02</div><div class="rail-f">preprocessing</div><div class="rail-d">Scale, one-hot, split</div></div>
  <div class="rail-step"><div class="rail-n">03</div><div class="rail-f">model</div><div class="rail-d">Forward, loss, backprop</div></div>
</div>
```

## Code card with tappable library calls

The scaffold's `.codeblock` plus three optional parts: traffic-light dots, a
doc panel, and `libtok` spans. Tapping a call opens its doc under the code;
tapping again, or *close*, shuts it. Copy still copies only the code.
```html
<div class="codeblock lines">
  <div class="cb-bar"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span>
    <span class="cb-name">preprocessing.py</span>
    <button type="button" class="cb-copy" aria-live="polite">Copy</button></div>
<pre><code><span class="c-kw">import</span> numpy <span class="c-kw">as</span> np
<span class="c-kw">def</span> <span class="c-def">preprocess</span>(<span class="c-par">X</span>, <span class="c-par">y</span>):
    y_onehot = np.<span class="libtok" data-doc="eye">eye</span>(<span class="c-num">10</span>)[y]  <span class="c-com"># one-hot</span>
    <span class="c-kw">return</span> X.<span class="libtok" data-doc="T">T</span>, y_onehot.<span class="libtok" data-doc="T">T</span></code></pre>
  <div class="cb-doc" hidden></div>
  <div class="cb-hint">Tap any <b>underlined</b> call to see what it does and what each argument means.</div>
</div>
```
Rules:
- **A token span never contains a line break.** The line numberer splits the
  markup on newlines; a span that crosses one is cut in half.
- Token classes (Catppuccin's own syntax mapping): `c-kw` keyword, `c-def`
  function name, `c-cls` class/type, `c-str` string, `c-num` number, `c-com`
  comment, `c-par` parameter, `c-self` self/this, `c-op` operator. Tokenise by
  hand or with a short script; never paste a highlighter's output unchecked.
- Every `data-doc` key must exist in `HM_DOCS` (the checker warns if not).
- Mark only *external* calls as `libtok`. The project's own functions get
  `c-def`, and the hint can say so ("violet calls are this project's own").

### HM_DOCS: the data behind tappable calls and hmRef

One object, anywhere in the page (a `<script>` before `</body>` is fine; the
scaffold reads it on click and on load).
```html
<script>
window.HM_DOCS = {
  eye: {src:"numpy", sig:"np.eye(10)",
    what:"Builds an N×N identity matrix. Row k <b>is</b> the one-hot vector for class k, so indexing it with the labels one-hot-encodes them all at once.",
    args:[["10","Size of the matrix: the number of classes."]]},
  T:   {src:"numpy attribute", sig:"array.T",
    what:"Transpose: rows become columns.", args:[]}
};
</script>
```
`sig`, `src` and argument names are escaped for you (they are usually code).
`what` and argument descriptions are inserted as HTML so you can use `<b>` and
`<code>`, which means they must be escaped by you if they quote code with `<`.
Optional `fam` sets the hmRef chip; otherwise the first word of `src` is used
("numpy attribute" → "numpy"), so write `src` consistently.

## hmRef: searchable reference built from HM_DOCS

One empty div. The scaffold fills it with a search box, family chips with
counts, and a card per entry, sorted by family then name.
```html
<div class="hmref"></div>
```
Put it in its own last section ("Library calls, collected").

## Function card

What a function is for, what each argument means (with type and shape), and
what comes back. Use one per function the reader must understand.
```html
<div class="fn">
  <div class="fn-head"><span class="fn-kind">function</span>
    <span class="fn-sig"><span class="nm">preprocess_data</span>(<span class="pa">X</span>, <span class="pa">y</span>)</span></div>
  <div class="fn-body">
    <p class="fn-what">Takes raw images and labels and returns four <b>training-ready</b>, transposed arrays.</p>
    <div class="argtitle">Arguments</div>
    <div class="argrow"><div><span class="nm">X</span><span class="ty">ndarray (70000, 784)</span></div>
      <div class="de">Raw pixel images, values <b>0–255</b>.</div></div>
    <div class="argrow"><div><span class="nm">y</span><span class="ty">ndarray (70000,)</span></div>
      <div class="de">Integer label 0–9 per image.</div></div>
    <div class="returns"><span class="rk">returns</span><div><b>X_train.T, X_test.T, y_train.T, y_test.T</b>: four column-major arrays.</div></div>
  </div>
</div>
```
`fn-kind` variants: plain (function), `method`, `step` (for a block of lines
rather than a function). No arguments: `<div class="noargs">none</div>`. The
`rk` label can say `returns`, `sets`, `prints`, whatever is true.

## Notes

Four kinds, each with a one-glyph tile. Keep them to one idea.
```html
<div class="note"><div class="ni">i</div><div class="nb"><b>Convention.</b> Each image is a column, so a batch is (784, m).</div></div>
<div class="note math"><div class="ni">∑</div><div class="nb"><b>Why that scale?</b> …</div></div>
<div class="note warn"><div class="ni">!</div><div class="nb">The comment on line 15 is stale; the code is right.</div></div>
<div class="note ok"><div class="ni">✓</div><div class="nb">That's the whole project.</div></div>
```
Glyphs used on the digit page: `i` info, `∑` maths, `!` warning, `→` hand-off
to the next section, `{ }` about data, `ƒ` reference, `✓` done.

## Typeset maths

No library: Newsreader italic for variables, a CSS fraction, and a small
mono note for dimensions.
```html
<div class="eqlabel">He initialization</div>
<div class="eq center">std(<span class="v">W</span>) <span class="op">=</span>
  √<span class="op">(</span><span class="frac"><span class="fr-n">2</span><span class="fr-d"><span class="v">n</span><sub>in</sub></span></span><span class="op">)</span>
  <span class="dim">n_in = inputs feeding the layer</span></div>

<div class="eq">
  <span class="t-a">Z1</span> <span class="op">=</span> <span class="v">W1</span> · <span class="v">X</span> + <span class="v">b1</span><span class="dim">64 × m</span><br>
  <span class="t-b">dZ2</span> <span class="op">=</span> <span class="t-a">A2</span> − <span class="v">Y</span><span class="dim">10 × m</span>
</div>
```
`.t-a` colours forward quantities, `.t-b` the counter-quantities (gradients,
errors), matching the figure panel's two directions. Inline maths in prose:
`<span class="mi">W · X</span>`. Every number in an equation comes from the
source material, same as charts.

## Key-result callout

The single result the rest of the section depends on. At most one per section.
```html
<div class="keyres">
  <span class="kr-tag">the key result</span>
  <div class="kr-eq"><span class="t-b">dZ2</span> = <span class="t-a">A2</span> − <i>Y</i></div>
  <div class="kr-note">Softmax and cross-entropy pair so the messy terms cancel: <b>prediction minus truth</b>.</div>
</div>
```

## Shape chips

How a quantity changes between steps. `.a` forward, `.c` bridge, `.b`
counter; the arrow's `small` names the line or operation.
```html
<div class="shapes">
  <div class="shape a"><b>X</b><i>784 × m</i></div>
  <span class="ar">·W1+b1<small>L22</small></span>
  <div class="shape c"><b>A1</b><i>64 × m</i></div>
  <span class="ar">softmax<small>L25</small></span>
  <div class="shape b"><b>A2</b><i>10 × m</i></div>
</div>
```
Also works for non-maths stages (file → grayscale → column) and for a spectrum
of options (full-batch → mini-batch → SGD).

## Ledger (line by line)

After a code card: one row per line or line range, saying what it does in
plain words.
```html
<div class="ledger">
  <div class="lrow"><span class="lno">L22</span><span class="ltxt"><code>np.dot(W1, X)</code> pushes the whole batch through layer one.</span></div>
  <div class="lrow"><span class="lno multi">L27–28</span><span class="ltxt">Stash the intermediates in <code>cache</code> for backprop.</span></div>
</div>
```

## Anatomy (a loop's skeleton)

The control flow before the details. The coloured cycle is the part that
repeats.
```html
<div class="anatomy">
  <div class="ana-row ana-fn">def train():</div>
  <div class="ana-nest">
    <div class="ana-row">setup · load · preprocess · build model</div>
    <div class="ana-row ana-loop">for epoch in range(epochs)<span>× 30</span></div>
    <div class="ana-nest">
      <div class="ana-cycle">
        <span class="cyc c1">forward</span><span class="cyc-ar">→</span>
        <span class="cyc c2">loss</span><span class="cyc-ar">→</span>
        <span class="cyc c3">backward</span><span class="cyc-ar">→</span>
        <span class="cyc c4">update</span>
      </div>
    </div>
    <div class="ana-row">save weights</div>
  </div>
</div>
```

## Spec table

Setting · value · why. First column is mono; `<b>` in a cell takes the accent;
`class="up"` on a cell turns its `<b>` green for an improvement.
```html
<table class="spec">
  <thead><tr><th>Setting</th><th>Value</th><th>Why</th></tr></thead>
  <tbody>
    <tr><td>Shape</td><td><b>784 → 64 → 10</b></td><td>One input per pixel, one output per digit</td></tr>
    <tr><td>Test accuracy</td><td class="up"><b>~95–97%</b></td><td>Up from ~77% before He-init</td></tr>
  </tbody>
</table>
```

## Worked example and sample strip

```html
<div class="samples">
  <div class="sample"><img src="data:image/png;base64,…" alt="handwritten 3"><span>3</span></div>
</div>

<div class="tryit">
  <div class="tryit-in"><img src="data:image/png;base64,…" alt="handwritten 3, white on black"></div>
  <div class="tryit-ar" aria-hidden="true">→</div>
  <div class="tryit-out"><span class="tryit-cmd">$ python predict.py assets/3.png</span>
    <span class="tryit-res">Predicted digit: <b>3</b></span></div>
</div>
```
Images are embedded as data URIs so the file stays self-contained. Use only
real inputs and outputs the user supplied; `.tryit-in` can hold text instead
of an image (a sentence, a request) for non-image examples.

## Animated chart

Use `hmChart.line(id, series, labels, {draw:true, area:true, label:"…"})` from
`components.md` inside a figure panel's `.fp-body`. The line traces itself once
when scrolled into view. Same rule as every chart: real numbers only.

## "Next up" stub (between `continue` passes)

Optional, for a page delivered mid-build: put it in a section that is still
waiting, next to its FILL marker, and remove both together on `continue`.
```html
<div class="soon"><span class="soon-chip">next up</span><p>Type <code>continue</code> to build this section.</p></div>
```
The checker still fails a page with FILL markers, so only use this when you
deliberately hand over a partial page.
