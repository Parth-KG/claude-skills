---
name: "html-maker-max"
description: "Turn content into a polished, self-contained, interactive HTML page in a dark house style. Every page is a tracker: sticky toolbar (search, level filters, jump menu), saved progress, an overview dashboard and index, and cards with hidden answers, tabs and pitfalls. Builds in stages and asks the user to continue rather than rushing. Suits coding problem sets, interview Q&A prep, ML/CS concept notes, code walkthroughs, study guides and interactive reports. This skill is OFF by default. Use it ONLY when the user types the literal slash command /html-maker-max. Do NOT fire on natural-language requests such as \"make this an interactive HTML page\", \"turn my notes into a page\" or \"make a nice HTML page about X\", and do NOT fire on /html-maker, which is a separate skill. Do NOT fire when the message is about this skill itself (editing it, reviewing its files, asking how it works), even if it contains the literal /html-maker-max."
---

# html-maker-max

This skill produces one **self-contained, downloadable `.html` file**, with no
build step and no external JS, in a recognisable house style. Every page shares
the same spine: fonts, sidebar, toolbar, dashboard and cards. Only the accent
palette and the content change per topic.

**Every page is a tracker, whatever the content.** A reader can search it,
filter it by level, jump anywhere, hide the answers to test themselves, and tick
off what they have covered, and those ticks survive a reload. Coding problems,
interview questions, concepts and code files are all cards on that same spine
(see `references/recipes.md`).

This is the standalone-file path: write the file, deliver it with
`present_files`. It is deliberately different from an inline chat widget, so
don't use the visualizer's `var(--color-*)` tokens here. The file carries its
own `:root` tokens.

## Never rush: stop and ask to continue instead
**This rule outranks finishing in one reply.** A page built well over four
replies beats one squeezed into a single reply, and the user has said that is
what they want. Typing `continue` costs them one word. A trimmed page costs
them content they cannot see is missing, because a shortcut looks finished.

So work at full depth, and the moment the reply would have to cut anything to
fit, stop at the last clean boundary and ask to continue. Stop at the first
hint of trimming, not once the damage is obvious. **When unsure whether to
stop, stop.**

Any one of these signals means stop now:
- A card is coming out thinner than its recipe or the cards before it: a
  one-line recall, fewer pitfalls, a missing tab, skipped fact chips.
- A planned card, section, variant, language or example is about to be
  dropped, merged, pushed to "later", or replaced by a list of names.
- Code would go on the page without being run, or only some of it would be run.
- Words like "similar to above", "and so on", "etc." or "for brevity" are
  appearing, or a summary is standing in for content.
- A simpler component is being chosen because the right one is long to write.
- `check.py`, the browser check or the light-mode look would be skipped or
  hurried to save room.
- The reply is already long, and the next section is as big as the ones before.
- Later sections are coming out shorter than the first. Depth must be even
  from the first section to the last, and the last is where rushing shows most.

Stopping is never a failure and needs no apology. Calling a page complete when
anything planned was cut is the failure.

**Don't pause for plan approval.** Frame the page and start building in the
same reply. Stops happen between pieces of finished work, not before any work.

**If the user asks for everything in one reply,** build as much as fits at
full depth, then still stop rather than trim. Say in one line that the rest
comes next pass at the same depth.

## What's in the skill
- **`assets/scaffold.html`**: the working base, tested in a real browser. It
  has the design tokens, sidebar, scrollspy, theme toggle, accordions and code
  copy, plus the **tracker**: toolbar, progress storage, dashboard, card
  enhancement, tabs and annotated code. You never copy it by hand;
  `build.new_page()` does that.
- **`scripts/build.py`**: `new_page()` lays the skeleton, `fill()` writes
  content into a marker, and `item()`, `variant()` and `intro()` produce cards.
  Every text argument is escaped for you.
- **`scripts/highlight.py`**: build-time syntax colouring for Python, SQL,
  JavaScript/TypeScript, Java and C++. It provides `code_block()` and
  `annotated_block()`, and escapes every token exactly once.
- **`references/recipes.md`**: what goes in each card slot, and the page
  config, for coding problems, interview Q&A, ML/CS concepts and code
  walkthroughs, plus general explainers and reports. **Read the matching
  recipe before writing cards.**
- **`references/design-system.md`**: vibe palettes (dark and light), the rule
  that keeps level colours and "done" colours apart, and syntax colours.
- **`references/components.md`**: escaping rules, card markup for hand edits,
  and components for inside sections (exec summary, table, charts, diagram,
  pull quote, flashcards, quiz).
- **`assets/example.html`**: a finished page using all four recipes. Open it
  when a rule is ambiguous. Don't start from it; start from `new_page()`.
- **`scripts/check.py`**: the pre-delivery validator. It uses only the stdlib
  and runs in about a second.

## What the page derives, so you never write it
The tracker script reads the cards when the page opens and builds everything
countable from them:

- nav counts and section counts
- level splits, mini-indexes and next-section links
- the distribution bar, section map and full index table
- the jump menu and progress totals
- each card's checkbox, number badge, level pill, fold button, tag chips and tab strip

Hand-written counts drift the moment a card is added; derived ones stay right
across every `continue` pass. So write cards, not indexes.

## Build workflow

### 1. Frame the page (one line each, before touching files)
- **Recipe.** Match the material to a row in `recipes.md`: coding problems,
  interview Q&A, concepts, walkthrough, explainer or report. This fixes
  `levels`, `noun`, `done_label`, `recall_noun` and what each card slot holds.
- **Levels.** Use the source's own scale (LeetCode difficulty, the user's
  priority) or none. Never invent ratings.
- **Vibe.** Name an aesthetic that fits the subject and pick the closest
  palette in `design-system.md`. Check its lead accent against the level
  colours. For long-form reading (study guides, papers, research write-ups), use the Notebook theme below.
- **Sections.** List them in reading order. They become the sidebar, the
  section map and the stubs.
- **Cards.** List every planned card per section; titles are enough. This list
  is a commitment across passes. Every card on it gets built at full depth, and
  no pass quietly shrinks it. Write it as a comment at the top of the build
  script, and show it in a few lines in the first reply. If the list has to
  change, say so; never shrink it silently.
- **Store key.** A stable slug such as `leetcode-patterns`. Progress is saved
  under it, so reuse the same key when rebuilding a page the user already
  has.

Don't wait for approval. Go straight on to step 2 in the same reply.

### Notebook theme (optional, for long-form reading)
Use it when the subject is text-heavy and read for a long time. It is the one place the fixed spine changes: the fonts swap too. Apply it after `new_page()` in step 2, in place of the default tokens.

1. Replace the `:root` token block and the `body.light` token block with:
```css
:root{
  --bg:#0B0F17; --bg-2:#0E1420; --panel:#131B2A; --panel-2:#1A2436;
  --ink:#EDF0F5; --ink-dim:#AEB7C7; --ink-faint:#737E92; --ink-2:#CDD5E1;
  --accent:#8DB2FF; --accent-2:#7FD6CF; --accent-3:#F0A6C2;
  --line:rgba(180,200,235,.09); --line-2:rgba(180,200,235,.17);
  --card-shadow:none; --r:8px; --r-sm:6px;
  --disp:'Newsreader','Iowan Old Style','Palatino Linotype',Georgia,serif;
  --sans:'Atkinson Hyperlegible','Segoe UI',system-ui,-apple-system,Roboto,sans-serif;
  --mono:'IBM Plex Mono',ui-monospace,'SF Mono',Menlo,Consolas,monospace;
}
body.light{
  --bg:#F4F6F9; --bg-2:#EBEFF5; --panel:#FFFFFF; --panel-2:#F1F4F9;
  --ink:#111827; --ink-dim:#3E4A5E; --ink-faint:#6C7689; --ink-2:#27313F;
  --line:rgba(17,24,39,.09); --line-2:rgba(17,24,39,.16);
  --accent:#2447C9; --accent-2:#0E7C86; --accent-3:#B4376B; --card-shadow:none;
}
```
Keep the traffic level trio (`--lv1..3`) from `design-system.md`. The cobalt accent sits well away from it.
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
- On a phone, keep the toolbar's left gutter (about 66px) so the search field clears the menu button.

Keep the sticky toolbar, sidebar, scrollspy, tracker behaviour and reduced-motion handling as they are.
4. Before shipping, flip the theme toggle once, and check that the level colours stay distinct from `--accent`.

### 2. Lay the skeleton
Write a build script in `/home/claude/` and run it:
```python
import sys; sys.path.insert(0, "/mnt/skills/user/html-maker-max/scripts")
from build import new_page, fill, intro, item, variant, Raw
from highlight import code_block, annotated_block

OUT = "/mnt/user-data/outputs/<name>.html"
new_page(OUT, title="…", description="…", nav_title="…", nav_subtitle="…",
         eyebrow="…", h1="…", lead="…", footer="…",
         sections=[("two-pointers", "Two Pointers"), ("sliding-window", "Sliding Window")],
         store_key="…", levels=("Easy", "Medium", "Hard"),
         noun=("problem", "problems"), done_label="Solved", recall_noun="ideas")
```
This writes the nav links, the config, and a stub per section holding
`<!-- FILL:<id> -->` (intro) and `<!-- FILL:<id>-items -->` (cards), plus
`<!-- FILL:overview -->` for how-to notes or an exec summary. The page is
valid and openable from this first save.

Then retint the skin: edit `--accent`, `--accent-2` and `--accent-3` in
`:root` **and** in `body.light` with `str_replace`. Flip the theme toggle once
before shipping.

### 3. Fill sections in order
```python
fill(OUT, "two-pointers", intro("…the pattern in a paragraph…", ["signal", "signal"]))
fill(OUT, "two-pointers-items", "\n".join([
    item("p167", "Two Sum II", level=2, num=167, url="…", tags=["Array"],
         summary="…", recall=("Key idea", "…"),
         variants=[variant("Two pointers", facts=[("Time", "O(n)"), ("Space", "O(1)")],
                           code=code_block(src, "python3", "converge from both ends"))],
         pitfalls=("Edge cases", ["…"])),
]))
fill(OUT, "overview", Raw("…how-to cards / exec summary…"))
```
- Follow the recipe for each slot. Keep the summary free of the answer, since
  the hidden recall is what makes a card worth ticking.
- **Run every code sample before it goes on the page**: examples, edge cases,
  and a brute-force cross-check where cheap. The page's polish makes a wrong
  solution look authoritative.
- Keep the writing in the user's spirit. If they asked to be treated like a
  newbie, define terms with the tooltip glossary (`.term`) and go slow.

### 4. Stops and `continue` (see "Never rush" above)
**Where to stop:** only at a clean boundary. That is either after a section, or
between cards inside a section with `fill(OUT, "<id>-items", cards, more=True)`,
which keeps the marker for the next pass. Never stop mid-card or with a
half-run script. Stopping early is fine; the first stop can come right after
the skeleton and the first section.

**At every stop, in this order:**
1. Run `check.py --partial` on the file and fix every ERROR. Pending FILL
   markers are listed rather than failed; everything already built is checked
   in full.
2. Call `present_files` with the page, so the user can open what's built. A
   partial page works: finished sections are live, and pending ones show their
   heading.
3. End with a short status: what's built (sections and card counts), exactly
   where the next pass resumes (section and first card), and a line inviting
   `continue`. Don't recap unchanged work or apologise.

Example stop message:
> Built so far: Overview, Two Pointers (8 problems), and Sliding Window (6 of
> 11). Everything built passes the check, and the page is attached.
> Next: Sliding Window from #424 Longest Repeating Character Replacement, then
> Binary Search.
> Type **continue** and I'll pick up there.

**On `continue`:**
- Re-orient from the file, not from memory. `grep -n "FILL:" <file>` shows
  what's pending, and the plan comment in the build script lists the remaining
  cards.
- Run a new script that **only calls `fill()`**. Calling `new_page()` again
  overwrites the file.
- Match the depth of the first section. If unsure, re-read one finished card
  from the file before writing the next.
- The same stop signals apply on every pass, including the last.
- Counts, index and menus rebuild themselves on load, so nothing else needs
  updating.

### 5. Verify before delivering
```
python3 /mnt/skills/user/html-maker-max/scripts/check.py /mnt/user-data/outputs/<name>.html
```
It catches:

- an unfilled `{{PLACEHOLDER}}` or a leftover `FILL` marker
- a duplicate `id`, an `href="#…"` or `aria-controls` pointing at nothing, or an unclosed tag
- a code sample with a raw tag, or an annotated block with more than one tab stop
- a card with no id or title, a `data-level` outside the configured levels, or a card outside a topic section
- an unlabeled tab, a missing or placeholder `storeKey`, or an external `<script>`
- hand-written copies of derived UI

**Fix every ERROR and re-run.** WARN items are judgement calls. The final run
is **without** `--partial`: a leftover marker there means a pass was missed.
If verifying properly would not fit in this reply, that is a stop signal, not
a reason to skim.

If a headless browser is available, also open the page once and confirm there
are no console errors.

### 6. Deliver
Deliver only once every planned card is in and the final check passes. Call
`present_files` with the `.html` path, then give a short summary: what the
cards cover, the recipe and vibe, and that progress is saved in the browser. No
long postamble. If anything planned did not make it, say so plainly; never
call the page complete.

## Reports
A report is still a tracker, with findings as cards and impact as the level
(recipes.md §6). Open the overview with the exec summary so a skimmer gets the
point immediately. Report pages may improvise the hero and section breaks, such
as editorial figure treatments or the Fraunces display font, but the toolbar,
dashboard and cards stay.

## Non-negotiables (and why)
- **One self-contained file.** All CSS and JS is inline and nothing external
  is loaded except Google Fonts, which is non-blocking with a real system
  fallback in every stack. The page has to open by double-click, offline, for
  years.
- **Numbers are the user's, not yours.** Every figure in a card, fact chip,
  chart or claim comes from the user, their files or a cited source. This
  covers acceptance rates, difficulty, complexity you haven't derived, and
  line counts you haven't read. Never invent a data point, round one into a
  better story, or extend a series past the data. Where a figure is missing,
  leave the gap visible and say so. Derived counts are fine, because the page
  computes them.
- **Progress stays private and robust.** It is stored per page key in
  `localStorage`, guarded so that a blocked store (sandboxed preview,
  `file://` in some browsers) still works for the visit. Don't add anything
  that sends it anywhere.
- **Reduced-motion aware.** The scaffold disables transitions, reveal
  transforms and smooth scrolling under `prefers-reduced-motion`. Keep any new
  animation behind that guard.
- **Keyboard-navigable and accessible.**
  - Interactive things are real buttons and links. An accordion head is
    `<button type="button" class="acc-head">`, never a `<div>`.
  - A composite widget is **one** tab stop: tabs and annotated code use a
    roving tabindex with arrow keys. A page of them would otherwise bury the
    footer behind fifty presses.
  - Anything hidden visually also leaves the accessibility tree.
  - Never signal a result with colour alone; add a glyph and a sentence in a
    live region.
  - Already wired, so don't remove them: a skip link, the `:focus-visible`
    ring, `aria-current` in the nav, live regions for filter and search hit
    counts, an ARIA progress bar, `/` to search, and Escape to clear search or
    close the drawer and the phone filter panel.
- **Readable measure.** Running text stops at `--measure` (68ch). Tables, code
  and figures use the full width. Cap the copy of any new text component too.
- **Mobile.** Under 880px the sidebar becomes a drawer and the toolbar folds
  its controls behind a Filters button. Under 560px card heads wrap and tables
  drop secondary columns. Check any custom layout collapses to one column.
- **Printable.** Print gives a light background, no toolbar or sidebar, every
  card unfolded, every tab panel shown under its label, every recall open, and
  annotation notes as a list. If you add a component that hides content behind
  an interaction, force it open in `@media print`.

## Taste
- Two accents carry a page and a third is a garnish.
- Colour that encodes something (level, state, token type) owns its hues, and
  nothing else uses them.
- Glows are soft corner atmosphere, not spotlights.
- The grid texture should be barely perceptible, and sections need room to
  breathe.
- A card is scanned in two seconds: title, level, tags, one-sentence summary.
  Anything longer belongs in the body.
- When in doubt, restrain. See `design-system.md` for the guardrails.