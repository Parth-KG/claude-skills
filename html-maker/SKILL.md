---
name: "html-maker"
description: "Turn content into a polished, self-contained, interactive HTML page in the house style: Catppuccin colours, the digit-walkthrough structure (sidebar with scrollspy, figure panels, code cards, typeset maths), Language mode (word lists, drills, saved progress) and a Study-app mode (offline home screen plus five study tools for any language exam). The deliverable is a standalone, downloadable .html file: a study guide, interview-prep page, code walkthrough, documentation page, interactive report, language-study sheet or study app. This skill is OFF by default. Use it ONLY when the user types the literal slash command /html-maker. Do NOT fire on natural-language requests such as \"make this an interactive HTML page\", \"turn my notes into a page\" or \"make a nice HTML page about X\", and do NOT fire on /html-maker-max, which is a separate skill. Do NOT fire when the message is about this skill itself (editing it, reviewing its files, asking how it works), even if it contains the literal /html-maker."
---

# html-maker

Produce one **self-contained, downloadable `.html` file** — no build step, no
external JS dependencies — with a consistent, recognizable look and solid
interaction baked in. Pages come out as a family: Catppuccin colours, the same
fonts, the same structure, the same components; only the three accents (picked
from Catppuccin) and the vibe change per topic.

The house style comes from two of the user's own pages. The
**digit-recognizer walkthrough** gave the fonts, the sidebar and section
structure, and the explainer kit (figure panel with a direction toggle, rail,
code cards whose library calls open their docs, function cards, notes,
typeset maths, ledger, anatomy, drawing charts, a reference built from the
same docs). The **NAT 4Q final sheet** gave Language mode. When a choice is
not covered here, do what those pages did.

This is the **standalone-file** path (write with `create_file`, deliver with
`present_files`). It is deliberately different from an inline chat widget. Don't
use the visualizer's `var(--color-*)` tokens here — this file carries its own
design tokens, declared on `body` so the light/dark toggle can re-map them.

## The ingredients (read before building)
- **`assets/scaffold.html`** — the working base for Explainer and Report pages.
  It already contains the Catppuccin tokens, the digit-style sidebar (brand
  mark, groups, numbered links, footer) + scrollspy + live filter + mobile
  drawer + scroll-progress bar + reveal-on-scroll, the hero and section-header
  patterns, base styles for cards, callouts, tooltips, accordions and chips,
  and the CSS + JS for the whole explainer kit. **Start from this file every
  time** — copy it, don't rebuild it. The interaction JS is tested;
  reinventing it just adds bugs.
- **`assets/language.html`** — the base for Language mode instead (see below).
- **`assets/study-app/`** — the Study-app template (from "Mein Deutschplan",
  a Goethe A2 app): `hub.html` home screen, five finished tool pages
  (`tracker`, `exam`, `vocab`, `grammar`, `writing`), `base-css.html` (the
  shared purple/blue tokens with the dark/light toggle) and the three example
  data files. Read **`references/study-app.md`** before using it, and bundle with
  **`scripts/bundle_study_app.py`**.
- **`references/design-system.md`** — Catppuccin, the accent roles, the
  ready-made skins per subject, and the font rule. Read it to pick the skin.
- **`references/explainer-kit.md`** — markup for the digit-page pieces and a
  table of which piece serves which need. Read it for any walkthrough or
  explainer.
- **`references/language.md`** — Language mode: per-language setup (fonts,
  ink, `lang` tags, voices), content rules, and the markup.
- **`references/components.md`** — paste-ready HTML+JS for every component
  (code block, searchable reference, click-to-expand diagram, data table, chart,
  pull quote, flashcards, quiz, mock-interview, exec-summary). Read it and pull
  in what the content needs. It also carries the **escaping rule** — read that
  before pasting any code or log output into a page.
- **`scripts/check.py`** — the pre-delivery validator. Run it on the finished
  file every time (step 5). It is stdlib-only and takes a second.

## Build workflow

### 1. Frame the page (one line each, before touching files)
- **Mode.** *Explainer* (teach/reference — most pages), *Report* (top-to-bottom
  read with findings), *Language* (one study or exam-prep sheet for a language)
  or *Study app* (a daily-use app with a home screen and several tools for a
  language exam, in any language). See the mode notes below. Language mode starts
  from `assets/language.html` and follows `language.md`; Study-app mode starts
  from `assets/study-app/` and follows `study-app.md`, both instead of steps 2–3 here.
- **Vibe.** Name an aesthetic that fits the subject ("oscilloscope duotone",
  "engineering blueprint", "terminal / systems log") and pick the matching
  Catppuccin skin from `design-system.md`. Dark (Mocha) by default. Only leave
  Catppuccin if the user asks. For long-form reading (study guides, papers,
  research write-ups), the Notebook theme below is the one built-in exception.
- **Sections.** List them. This becomes both the sidebar and the section stubs.

### Notebook theme (optional, for long-form reading)
Use it when the subject is text-heavy and read for a long time. It is the one place the fixed spine changes: the fonts swap too. Apply it in step 2 instead of the default tokens.

1. Paste the first set of lines below at the **end** of the scaffold's
`body{}` token block, and the second set at the end of its `body.light{}`
block. Later declarations win, so nothing has to be deleted, and the
`--ctp-*` colours, `--math` and the meaning colours stay in place for the
explainer kit. Never put them in a `:root` block (see `design-system.md`).
```css
body{   /* append inside the existing body{} block */
  --bg:#0B0F17; --bg-2:#0E1420; --panel:#131B2A; --panel-2:#1A2436;
  --ink:#EDF0F5; --ink-dim:#AEB7C7; --ink-faint:#737E92; --ink-2:#CDD5E1;
  --accent:#8DB2FF; --accent-2:#7FD6CF; --accent-3:#F0A6C2;
  --line:rgba(180,200,235,.09); --line-2:rgba(180,200,235,.17);
  --card-shadow:none; --r:8px; --r-sm:6px;
  --disp:'Newsreader','Iowan Old Style','Palatino Linotype',Georgia,serif;
  --sans:'Atkinson Hyperlegible','Segoe UI',system-ui,-apple-system,Roboto,sans-serif;
  --mono:'IBM Plex Mono',ui-monospace,'SF Mono',Menlo,Consolas,monospace;
}
body.light{   /* append inside the existing body.light{} block */
  --bg:#F4F6F9; --bg-2:#EBEFF5; --panel:#FFFFFF; --panel-2:#F1F4F9;
  --ink:#111827; --ink-dim:#3E4A5E; --ink-faint:#6C7689; --ink-2:#27313F;
  --line:rgba(17,24,39,.09); --line-2:rgba(17,24,39,.16);
  --accent:#2447C9; --accent-2:#0E7C86; --accent-3:#B4376B; --card-shadow:none;
}
```
Keep `--ok`, `--warn`, `--bad` and `--num` as they are; the cobalt accent sits well away from them.
2. Swap the Google Fonts link for `family=Newsreader:opsz,wght@6..72,400;6..72,500;6..72,600&family=Atkinson+Hyperlegible:wght@400;700&family=IBM+Plex+Mono:wght@400;500;600&display=swap`. Keep the non-blocking link and the `noscript` fallback.
3. Append an override block that flattens the surfaces:
- `body`: solid `var(--bg)`, no `background-image`. Hide `body::before` (no grid texture).
- `h1`: Newsreader 500, `clamp(36px,5.6vw,60px)`, line-height 1.02, letter-spacing -.02em. `h2`: Newsreader 500. `h3` and `h4`: sans bold, no caps, no tracking.
- `.eyebrow`: mono, sentence case, no uppercase, no `::before` rule. `.lead`: Newsreader, `clamp(19px,2.1vw,22px)`, colour `--ink`.
- `.card`, `.item`, `.ptile`, `.next-topic`: flat `--panel` fill, `--line` border, `--r` radius, `box-shadow:none`. `.callout` and `.signals`: no fill, a 2px accent left rule.
- `.item-title`: Newsreader 500, 22px. `.item-sum`: 16px, `--ink-2`.
- Tables: `th` in sans bold 13px, no caps; no tinted row on hover.
- Tabs: underline only, no pill fill. The sticky toolbar is a flat strip with a bottom hairline.
- Sidebar: `--bg-2` column, `.nav-title` Newsreader 21px.
- `.stat .big`: plain `--ink` Newsreader, not gradient text. `.lvl`, `.tag`, `.fact`: 4px radius.
- `.tp-bar` 4px tall, `.tp-fill` in accent.

Keep the sticky toolbar, sidebar, scrollspy, tracker behaviour and reduced-motion handling as they are.
4. Before shipping, flip the theme toggle once, and check that the level colours stay distinct from `--accent`.

### 2. Lay the skeleton
Copy `assets/scaffold.html` to `/mnt/user-data/outputs/<name>.html`. Then:
- Fill the `{{PLACEHOLDERS}}` (title, description, nav title/subtitle, nav
  footer, eyebrow, H1, lead, footer). The nav footer holds the page's vital
  statistics in mono ("5 source files · ~210 lines"); the H1's key phrase can
  go in `<span class="nm">` for the accent gradient; replace the sample meta
  pill with the 3–5 facts a reader wants before scrolling, or delete the row.
- Retint the skin: change only the three `--accent` lines, to Catppuccin
  names (`var(--ctp-mauve)` …), per `design-system.md`. For an editorial
  report, switch the display font to Fraunces. Flip the theme toggle to Latte
  once and look at links, inline code and badges.
- Put **all** nav links in `#navLinks` now, grouped under `.nav-group` labels
  when there are more than about five, and create an **empty `<section>` stub
  for each**, so the page is valid and navigable from the first save:
  ```html
  <section id="architecture" class="reveal">
    <div class="sec-head">
      <div class="sec-eyebrow"><span class="idx">03</span><span>the system</span><span class="rule"></span><span class="meta">4 services</span></div>
      <h2>Architecture</h2>
      <p class="lead">What this section shows, in a sentence or two.</p>
    </div>
    <!-- FILL:architecture -->
  </section>
  ```
  Every `href="#id"` must match a real `<section id="id">`. The `class="reveal"`
  on each section drives the scroll-in animation.

### 3. Fill sections in order
Replace each `<!-- FILL:id -->` marker with real content, pulling pieces from
`references/explainer-kit.md` and `references/components.md` as the material
calls for them. Keep the writing in the
user's spirit — if they asked to be treated like a newbie, define terms with the
tooltip glossary and go slow.

### 4. The `continue` protocol (for pages too long for one reply)
A rich page can exceed a single message. Because the skeleton is written first and
every section is an independent stub, this is clean:
- Fill as many sections as comfortably fit, then **stop at a section boundary** —
  never mid-section, never mid-tag.
- Tell the user the page is partially built and they can type **`continue`** to
  resume.
- On `continue`, `str_replace` the next `<!-- FILL:id -->` marker(s) with content,
  appending to the same file. The markers are unique, so edits land precisely.
- The file is a valid, openable page at every step along the way.

### 5. Verify before delivering
Run the checker on the finished file:
```
python3 scripts/check.py /mnt/user-data/outputs/<n>.html
```
It catches exactly what a multi-message build gets wrong: an unfilled
`{{PLACEHOLDER}}`, a `<!-- FILL:id -->` marker a `continue` pass skipped, a
duplicate `id`, an `href="#id"` pointing at nothing, a section missing
`class="reveal"`, an `.acc-head` that regressed to a `<div>`, an external
`<script>`, an unclosed tag, colour tokens moved to `:root`, a tappable call
with no `HM_DOCS` entry or a token span cut by a line break, and in Language
mode a drill whose answer index is out of range, a repeated word or checklist
save key, a missing `data-store`, and stray target-language tags. **Fix every ERROR and re-run before delivering** —
these are all invisible in the source and obvious to the user. WARN items are
judgement calls; read them and decide.

### 6. Deliver
`present_files` with the `.html` path, then a short summary of what's in it
(sections, notable components, the chosen vibe). No long postamble.

## Explainer, Report, Language, Study app

**Explainer** — the default for teaching and reference, built like the digit
walkthrough. Open with the hero, then the big picture before any part: a
figure panel (with a direction toggle when the system runs both ways) and a
rail of the stages. Then one section per stage, each opening with a
`.sec-head` and, for several sub-parts, jump chips. For code: the code card
with tappable library calls, a function card per function the reader must
understand, a ledger for line-by-line, typeset equations with dimensions,
shape chips where data changes shape, and one key-result callout where
everything hangs on one line. End with a recap rail and an `hmRef` reference
built from the same `HM_DOCS`. Use the tooltip glossary for jargon and, when
the content suits, flashcards, a quiz or the mock-interview engine. Sections
read top-down but each is self-contained.

**Report** — for findings, analyses, and write-ups. Open with an **exec-summary /
TL;DR** block so a skimmer gets the point immediately, then lean on stat and
callout cards, data tables, charts, and pull quotes. **Report mode is explicitly
free to improvise layout** — a bolder hero, editorial section breaks, figure
treatments — instead of being forced through the explainer template. The sidebar,
scrollspy, and filter still apply (they help in a long report). Consider the
Fraunces display font and the editorial Catppuccin skin.

**Language** — for studying a language: the NAT sheet's exam-booklet column
with sticky tabs, a hero with a countdown and the facts that matter, a timed
plan and packing list with saved ticks, word lists with test mode and saved
"solid" bubbles, rules lists, phrase and grammar tables, drills with a running
score and an explanation for every answer, reading paper and notice panels.
Start from `assets/language.html` and do the per-language setup in
`language.md` first (fonts, ink colour, `lang` tags, voice). Japanese gets
the NAT sheet's exact fonts and look; for other languages use that file's
table, e.g. German adds der/die/das gender colours, plurals and verb forms,
and inked endings in case and conjugation tables. The target-language
content must be correct: never guess an article, reading or form. The
`continue` protocol and the checker work the same way.

**Study app** — the user's favourite template, for any language: a home screen
plus five tools (daily tracker with timers, streak, stamps, handwriting pad,
recorder, plan and mock scores · exam guide with every part, speaking games,
timer, score calculator and quiz · vocab trainer with spaced repetition, gender
colours, draw-the-word and add-your-own · grammar drills with rules, sentence
builders and mind maps · writing and speaking with handwriting tasks, phrase
bank, self-introduction builder and shadowing), purple and blue with a
dark/light toggle, all saved on the device and bundled into one offline file.
It leaves Catppuccin on purpose. Ask one batch of questions first (exam, level,
date, daily time, materials, weak skills), take every exam fact from the
official source, adapt the per-language settings in `study-app.md`, build one
tool per reply with tests, then bundle with a unique `--prefix`. Deliver files,
not artifact links (the viewer blocks the microphone and downloads).

## Component kit
**Explainer kit (`explainer-kit.md`, styled and wired in the scaffold):**
section header + jump chips · figure panel with direction toggle · `hmNet`
node diagram · pipeline rail · code card with tappable library calls (+
`HM_DOCS`) · `hmRef` reference · function card · notes (info / math / warn /
ok) · typeset equations · key-result callout · shape chips · ledger · anatomy ·
spec table · worked example + sample strip · drawing chart · "next up" stub.
**Always available (`components.md`):** code block (copy button, optional
line numbers) · tooltip glossary · click-to-expand detail diagram · searchable
chip-filtered list · stat/callout cards · data table · charts (bar, line,
donut — inline SVG, `draw:true` to animate) · pull quote · exec-summary block.
**Opt-in when the content fits:** flip flashcards · multiple-choice quiz ·
mock-interview engine.
**Study app (`study-app.md`):** hub home screen · block timers · streak calendar
· week stamps · plan badges · mock log · handwriting / doodle pads · record and
compare · spaced-repetition trainer · article test · sentence builder · score
calculator · exam simulator · self-intro builder · shadowing · one-tap backup.
**Language mode (`language.md`):** countdown · facts strip · timed plan ·
packing list · word list with test mode, speak buttons and gender colours ·
rules list · phrase / grammar tables with inked endings · drills · reading
paper with furigana · notice panel · method steps.

## Non-negotiables (why they matter)
- **One self-contained file.** All CSS and JS inline; no external JS. It has to
  open by double-click, anywhere, forever. (Google Fonts is the one external
  reference — loaded non-blocking, with a real system fallback in every font
  stack, so a no-network open still renders cleanly. Don't remove the fallbacks.)
- **Numbers are the user's, not yours.** Every figure in a stat card, table,
  chart, or claim comes from the user, their files, or a cited source. Never
  invent a data point, round one into a better story, or extend a series past
  the data given. A page's polish makes a fabricated number look authoritative,
  which is exactly what makes it dangerous. Where a figure is missing, leave the
  gap visible and say so in the caption. Cite the source in a `<figcaption>`.
- **Reduced-motion aware.** The scaffold already disables animation and reveal
  transforms under `prefers-reduced-motion`. Keep any new animation behind that
  guard so the page is comfortable for everyone.
- **Keyboard-navigable & accessible.** Interactive elements are real buttons/links
  or have `tabindex` + key handlers (see the flashcard pattern). Keep it that way.
  In particular an accordion head is `<button type="button" class="acc-head"
  aria-expanded="false">`, never a `<div>` — the scaffold's JS keeps
  `aria-expanded` and `aria-controls` in sync, and closed panels are pulled out
  of the tab order via `visibility`. Copy the pattern from the scaffold.
  Already wired and not to be removed: a skip link as the first tab stop, a
  global `:focus-visible` ring, `aria-current` on the active nav link, a
  `role="status"` region announcing filter hit counts, and Escape to clear the
  filter or close the mobile drawer. Use `.sr-only` for anything that should be
  announced but not seen.
- **Mobile.** The sidebar becomes an off-canvas drawer under 880px — already
  wired; Language mode is a single column with scrollable tabs. Check any
  custom layout collapses to one column.
- **Printable.** Study guides get printed and reports get saved to PDF, so the
  scaffold ships an `@media print` block: light background, no sidebar or
  progress bar, accordions forced open, `.reveal` sections forced visible, and
  glossary tooltips reflowed into inline parentheticals. If you add a component
  that hides content behind an interaction, force it open there too.

## Taste
Two accents carry a page, a third is a garnish; glows are soft corner atmosphere,
not spotlights; the grid texture should be barely perceptible; animation only
where it explains (flowing wires, a chart drawing in); let sections breathe.
When in doubt, restrain. See `design-system.md` for the guardrails.