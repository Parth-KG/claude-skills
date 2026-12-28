# Language mode (from the NAT 4Q final sheet)

For studying a language: a vocabulary set, an exam-prep sheet, a grammar
drill page, a week's plan before a test. It replaces the sidebar layout with
the NAT sheet's: one narrow column like an exam booklet, sticky pill tabs,
mark-sheet bubbles in "drop-out ink", answers filled in graphite. It opens in
Catppuccin Latte (paper) and flips to Mocha with the tab-bar toggle.

Start from `assets/language.html`, not `scaffold.html`. Everything below is
already styled and wired there; this file is the markup and the per-language
setup.

## 1. Set the language up (do this first, every page)

Pick the row, then make four edits in the scaffold:
1. the Google Fonts `<link>` (both copies: the main one and the `<noscript>`)
2. the four `--f-*` stacks and `--ink-c` in the `body{}` token block
3. every `lang="de"` → the target tag (one find-and-replace; the scaffold's
   sample content is German)
4. `data-speak` on `<body>` → the voice tag, or delete it

| Language | `lang` / `data-speak` | `--ink-c` | `.w-read` holds | Extra features |
|---|---|---|---|---|
| **Japanese** | `ja` / `ja-JP` | `var(--ctp-red)` | kana reading | `<ruby>` furigana in passages; NAT fonts exactly |
| **German** | `de` / `de-DE` | `var(--ctp-mauve)` | plural, or verb forms | `data-g` gender colours; `.end` endings in case/verb tables |
| French / Spanish / Italian / Portuguese | `fr` `es` `it` `pt` / `fr-FR`… | `var(--ctp-blue)` | plural or IPA | `data-g` m/f (relabel the legend: le/la, el/la, il/la) |
| Korean | `ko` / `ko-KR` | `var(--ctp-teal)` | romanisation | |
| Chinese (Simplified) | `zh-Hans` / `zh-CN` | `var(--ctp-red)` | pinyin with tone marks | `<ruby>` pinyin over hanzi |
| Russian / Ukrainian | `ru` `uk` / `ru-RU` | `var(--ctp-blue)` | stress-marked form (моло́ко) | gender m/f/n via `data-g` |
| Arabic | `ar` / `ar-SA` | `var(--ctp-green)` | transliteration | `dir="rtl"` on every Arabic span |
| Hindi | `hi` / `hi-IN` | `var(--ctp-peach)` | romanisation | gender m/f via `data-g` |

Why ink differs: German uses red for *die*, so its ink moves to mauve to keep
the gender colours readable. Where nothing competes, red ink keeps the
mark-sheet look. For a language not listed, choose an ink that no meaning
colour on the page already uses.

### Font sets

**Japanese: the NAT sheet's set, unchanged.**
```
family=BIZ+UDPGothic:wght@400;700&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&family=Shippori+Mincho+B1:wght@500;700;800&display=swap
--f-disp:"Shippori Mincho B1","Hiragino Mincho ProN","Yu Mincho",serif;
--f-body:"IBM Plex Sans","BIZ UDPGothic","Hiragino Sans","Yu Gothic",system-ui,sans-serif;
--f-tl:"BIZ UDPGothic","Hiragino Sans","Yu Gothic",system-ui,sans-serif;
--f-mono:"IBM Plex Mono",ui-monospace,"SFMono-Regular",Menlo,monospace;
```
Also as on the NAT sheet: write learner Japanese with spaces between
phrases (「本を 読む ことに しました」), and keep the hero H1's Japanese
short (「最後の 一枚」).

**Latin script (German, French, Spanish, Italian, Portuguese, Vietnamese…):**
the scaffold's default. Newsreader for display (the digit page's maths face),
IBM Plex Sans for body and target language, IBM Plex Mono. Nothing to change.

**Korean:** `family=Nanum+Myeongjo:wght@700;800&family=IBM+Plex+Sans+KR:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500`
→ `--f-disp:"Nanum Myeongjo",serif; --f-tl:"IBM Plex Sans KR",sans-serif;`

**Chinese (Simplified):** `family=Noto+Serif+SC:wght@600;700&family=Noto+Sans+SC:wght@400;500;700&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500`
→ `--f-disp:"Noto Serif SC",serif; --f-tl:"Noto Sans SC",sans-serif;`

**Russian / Cyrillic:** `family=PT+Serif:wght@700&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500`
→ `--f-disp:"PT Serif",Georgia,serif;` (Newsreader has no Cyrillic). Plex Sans covers Cyrillic.

**Arabic:** `family=Amiri:wght@700&family=IBM+Plex+Sans+Arabic:wght@400;500;600&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500`
→ `--f-disp:"Amiri",serif; --f-tl:"IBM Plex Sans Arabic",sans-serif;`

**Hindi / Devanagari:** `family=Tiro+Devanagari+Hindi&family=Noto+Sans+Devanagari:wght@400;600&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500`
→ `--f-disp:"Tiro Devanagari Hindi",serif; --f-tl:"Noto Sans Devanagari",sans-serif;`

Keep a system fallback at the end of every stack, as above.

## 2. Content rules

- **Correctness of the target language is the whole job.** Articles, genders,
  plurals, readings, stress marks and conjugations must be right. If unsure of
  one, leave it out or flag it in the note; never guess. A wrong article
  learned the night before costs more than a missing one.
- **Choose words for the test, not by frequency.** The NAT sheet's 100 words
  were the words its questions are built from, grouped by the paper section
  they score in (`.scores` line: "Scores in: …"). Do the same for any exam:
  group by where the word earns points.
- **`data-id` and `data-key` are save slots.** Number them once and never
  renumber after the page is delivered, or the user's saved bubbles and ticks
  land on the wrong rows. Add new words with new ids at the end of a group.
- **`data-store` on `<body>` is unique per page** ("ja-nat4q-final",
  "de-a2-week3"); two pages with the same prefix share progress.
- **Numbers are the user's.** Pass marks, section minutes, past scores, the
  exam date: from the user or their documents only. Leave a fact out rather
  than invent it.
- Write the plan and the notes in the user's voice of the moment: the NAT
  sheet says "Then sleep." and "Sleep has already cost you a mock and a
  listening section once." Short, specific, kind.

## 3. Markup

### Hero
```html
<header class="wrap hero">
  <div class="kicker"><span>Goethe-Zertifikat A2</span><span>Sa. 9. Januar</span>
    <span class="cd" id="cd" data-date="2027-01-09" data-today="Heute. Viel Erfolg!" hidden></span></div>
  <h1><span lang="de">Die letzte Woche</span><span class="en">One line in English: what this sheet gets you.</span></h1>
  <div class="marks" aria-hidden="true"><span class="lab">answer</span><span class="bub">1</span><span class="bub">2</span><span class="bub fill">3</span><span class="bub">4</span></div>
  <div class="facts"><div><b>60/100</b><span>to pass</span></div><div><b>4</b><span>modules</span></div></div>
  <p class="tonight"><strong>Tonight:</strong> thirty minutes at most. Then sleep.</p>
</header>
```
The countdown reads `data-date`; `data-today` is what it says on the day.
Delete the `.marks` row if the test is not multiple choice.

### Tabs
One `<a>` per top-level section, in order. The theme button stays last.

### Section head
```html
<section id="words" aria-labelledby="h-words">
  <div class="sec-h"><span class="tk" lang="de">Wortschatz</span><h2 id="h-words">The 300 words that score</h2></div>
  <p class="lede">Why these words, in one or two sentences.</p>
  <!-- FILL:words -->
</section>
```
For the `continue` protocol, put a `<!-- FILL:id -->` marker in each section
stub exactly as in the main scaffold; the checker fails a page that still has
one.

### Timed plan and packing list
```html
<ol class="plan">
  <li class="pl"><label class="pl-l"><input type="checkbox" class="chk" data-key="sat-0900">
    <span class="pl-t">09:00</span><span class="pl-b"><strong>Words: groups 1–3</strong><span>Test mode on. 75 min.</span></span></label></li>
</ol>
<ul class="bag">
  <li><label><input type="checkbox" class="chk" data-key="bag-id"><span>Photo ID</span></label></li>
</ul>
```

### Word list
One `.wbar` and one `.wlist` per section; groups inside. The `.wbar`
(count, meter, test mode, All / Not solid, Clear with a confirming second
tap) is already in the scaffold's Words section; copy that whole block for a
second list in another section.

Row anatomy: number · body button (word + reading | meaning + note) · speak
button (added by the script when `data-speak` is set) · solid bubble.

**German noun** (`data-g` = `m` `f` `n` `pl`):
```html
<li class="w" data-id="12" data-g="f"><span class="w-n">12</span>
  <button type="button" class="w-body"><span class="w-head"><span class="w-tl" lang="de"><span class="art">die</span>Wohnung</span><span class="w-read">pl. die Wohnungen</span></span>
    <span class="w-mw"><span class="w-mean">flat, apartment</span><span class="w-note">-ung is always feminine.</span></span></button>
  <button type="button" class="mark" aria-pressed="false" aria-label="Mark die Wohnung as solid"><span class="bub" aria-hidden="true"></span></button></li>
```
**German verb** (no `data-g`; forms in `.w-read`, separable prefix with `|`):
```html
<li class="w" data-id="40"><span class="w-n">40</span>
  <button type="button" class="w-body"><span class="w-head"><span class="w-tl" lang="de">an|rufen</span><span class="w-read">rief an · hat angerufen</span></span>
    <span class="w-mw"><span class="w-mean">to phone</span><span class="w-note">Ich rufe dich morgen an.</span></span></button>
  <button type="button" class="mark" aria-pressed="false" aria-label="Mark anrufen as solid"><span class="bub" aria-hidden="true"></span></button></li>
```
**Japanese** (the NAT row):
```html
<li class="w" data-id="15"><span class="w-n">15</span>
  <button type="button" class="w-body"><span class="w-head"><span class="w-tl" lang="ja">結局</span><span class="w-read">けっきょく</span></span>
    <span class="w-mw"><span class="w-mean">in the end</span><span class="w-note">The final decision. It often reverses the first plan you heard.</span></span></button>
  <button type="button" class="mark" aria-pressed="false" aria-label="Mark 結局 as solid"><span class="bub" aria-hidden="true"></span></button></li>
```
Keep the `.glegend` under the bar only when rows carry `data-g`; relabel it
for the language.

### Grammar table (cases, conjugations, the phrase table)
```html
<div class="tscroll"><table>
  <thead><tr><th>Person</th><th>machen</th><th>fahren</th></tr></thead>
  <tbody>
    <tr><td>ich</td><td lang="de">mach<em class="end">e</em></td><td lang="de">fahr<em class="end">e</em></td></tr>
    <tr class="irr"><td>du</td><td lang="de">mach<em class="end">st</em></td><td lang="de">f<em class="end">ä</em>hr<em class="end">st</em></td></tr>
  </tbody>
</table></div>
```
`.end` inks the part to learn; `tr.irr` tags a row that breaks the pattern.
The NAT phrase table is the same element: *You hear* · *Answer with*
(`<strong>`) · *Situation*.

### Rules list
```html
<ol class="rules">
  <li><span class="bub">1</span><div><strong>Name the line's job before the replies start.</strong><span>Request, offer, apology, thanks…</span></div></li>
</ol>
```

### Drills
```html
<p class="qtally" id="t-art">Score <b>0 / 0</b></p>
<div class="qset" data-tally="t-art">
  <div class="q" data-answer="1"><p class="q-p"><span class="q-n">1</span><span lang="de">Ich warte auf ___ Bus.</span></p>
    <div class="q-opts" role="group" aria-label="Options for question 1">
      <button type="button" class="opt"><span class="bub" aria-hidden="true">1</span><span class="opt-t" lang="de">der</span></button>
      <button type="button" class="opt"><span class="bub" aria-hidden="true">2</span><span class="opt-t" lang="de">den</span></button>
      <button type="button" class="opt"><span class="bub" aria-hidden="true">3</span><span class="opt-t" lang="de">dem</span></button>
    </div>
    <p class="q-why" hidden><strong class="verdict"></strong> warten auf takes the accusative: der Bus → den Bus.</p>
    <p class="sr-only" role="status" aria-live="polite"></p></div>
</div>
<button type="button" class="btn qreset" data-for="t-art">Reset drills</button>
```
`data-answer` is 0-based. Every `.q-why` says why the right answer is right
and, when there is one, names the trap the wrong options set (the NAT sheet's
"echo trap", "the answer for people who skip the ※"). That explanation is the
point of the drill.

### Reading paper and notice
```html
<div class="paper" lang="ja"><p>わたしは 毎朝 電車で 会社に <ruby>通<rt>かよ</rt></ruby>って います。</p></div>

<div class="paper notice" lang="de">
  <p class="notice-h">Stadtbad Mitte</p>
  <div class="tscroll"><table><tbody>
    <tr><td class="k">Öffnungszeiten</td><td>Mo–Fr 7–21 Uhr</td></tr>
  </tbody></table></div>
  <p class="foot">※ Kinder unter 6 Jahren nur mit Begleitung.</p>
</div>
```
Follow a passage with its drills, and a method as `<ol class="steps">`.

### Closing note
`<p class="note"><strong>The evidence to remember on the day.</strong> …</p>`
in green: what has actually improved, from the user's own scores.
