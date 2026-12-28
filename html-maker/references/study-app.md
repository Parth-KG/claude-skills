# Study-app mode (from "Mein Deutschplan")

A complete, offline language-exam **study app**: one home screen and five tools,
bundled into **one .html file** that lives on the learner's phone or tablet.
First built for the Goethe-Zertifikat A2 (German) and meant to be reusable
**for any language**. The five German pages in
`assets/study-app/` are the working reference: copy them, don't rebuild them.

Use this mode when the user wants a study **app** (several tools, daily use,
progress tracking) rather than a single study sheet. For one sheet, use
Language mode (`language.md`) instead.

## What it contains

| Key | File | What's in it |
|---|---|---|
| hub | `hub.html` | Home screen: greeting, "Heute" card with today's 4 blocks, days to exam, streak, words known, grammar mastered, five tool tiles with live status, one "Back up everything" / Restore for all tools. Opens each tool full-screen; ⌂ or Android back returns. |
| tracker | `tracker.html` | Exam countdown (date input), phrase of the day (tap to hear / slowly), 4 daily blocks with ▶ timers that tick themselves, day notes, step back through days, month calendar + streak rule, weekly stamp stickers, handwriting/doodle pad per day with gender pens + lined/grid/blank paper + gallery, record-and-compare, 6-phase plan with checklists and badges, mock-score log with pass line and the "backup rule", backup/restore/reset. |
| exam | `exam.html` | Exam overview (points, pass rules, grades, how the day runs), every part (Teil) of each module as an accordion with format chips, invented sample, model answer, tips and a "practised" tick; speaking practice (topic flip cards, 1-min talk cards with timer + recorder + model answer, planning-game with two calendars and a generated dialogue); timed full-exam simulator; score calculator; 10-question format quiz; booking + exam-day checklists; links to official free material. |
| vocab | `vocab.html` | ~330 words by topic, gender colours, spaced repetition (Leitner boxes, intervals 0/1/2/4/7/14/30 days), modes: flashcards / article test / type it (special-char buttons) / listen; word list with search, status filter, 🔊 (noun + plural, verb + Perfekt); ✏️ draw-the-word dialog (drawings show on cards); add / edit / delete own words; mistake notebook (3 right in a row clears); daily goal + streak. |
| grammar | `grammar.html` | 10 topics in the book's order; each: rule tab (inked-ending tables, tap-to-hear examples, book note), drill tab (multiple choice, tap-the-tiles sentence builder with several accepted orders, typed answers), mind-map canvas per topic; topic map with best-score rings (80% = mastered), mixed 15-question review, mistake notebook (2 right clears). Every answer speaks the full correct sentence. |
| writing | `writing.html` | 12 writing tasks (6 short informal, 6 longer formal) with the 3 content points as ticks, handwriting pad or typing with live word counter, exam-pace timer, self-check list, model answer mapped line-by-line to the points; phrase bank with favourites; self-introduction builder (form → correct generated text → hear / record / compare); shadowing (hear → record → compare) in sentence groups. |

Every tool: purple + blue palette, dark/light toggle (shared), Sora / Inter /
JetBrains Mono with system fallbacks, sticky top bar with section nav and
scrollspy, toast, reduced-motion guard, 44px targets, its own backup.

## Data shapes (edit these, not the engine)

- **Vocab** (`example-vocab-data.js` → `TOPICS`): per topic `{id,n,en,ic,t,w}`;
  `t` = noun | verb | adj | small; `w` lines: noun `g|word|plural|english`
  (g = m f n pl), verb `inf|3rd-sg|past form|english`, adj `word|comparative|english`,
  small `word||english`. Item id = `topic:word`: never rename after delivery.
- **Grammar** (`example-grammar-data.js` → `G`): `{id,n,en,ic,book,rule(HTML),ex[],d[]}`;
  drills `{t:'mc',q,o,a,ex}` (`___` marks gaps; `a … b` options fill two gaps),
  `{t:'order',q,w[],acc[],ex}` (a `q` ending in `…` is a sentence stem),
  `{t:'type',q,a[],ex}`. Mistake keys are `topicId:index`: append, don't reorder.
- **Writing** (`example-writing-data.js` → `TASKS`, `PHRASES`): task
  `{id,t(1|2),title,de,en,p[3],pe[3],m:[[line,pointIndex|-1]]}`.
- **Tracker / exam** keep their content arrays inline (PHRASES, PROMPTS, BLOCKS,
  PLAN; MODS→teile, T1, T2, T3P, EV, QZ, BOOK, DAY). Search for them by name.

## Adapting to another language: checklist

1. **Ask first** (one batch): exam + level + date, current level, minutes per day,
   the materials they use (book, apps), weakest skills, device (phone/tablet,
   stylus?). Build **one page per reply** (the user asked for "one by one, no
   rushing"), each tested, then bundle.
2. **Exam facts from official sources only.** Search and fetch the exam body's
   own pages and model exam (Goethe, telc, ÖSD, France Éducation/DELF,
   Instituto Cervantes/DELE, JLPT, etc.). Parts, timings, items, plays, word
   counts, pass rules and ID rules all go on the exam page; cite them in a source
   line. Never write a number from memory.
3. **Per-language settings** in every page:
   - `lang="de"` attributes → target tag; speech `u.lang='de-DE'` and the voice
     regex `/^de(-|_)DE/` and `/^de/` → target (fr-FR, es-ES, ja-JP…).
   - Gender colours: tokens `--der --die --das --pl`. French/Spanish/Italian:
     two genders, relabel to le/la, el/la, il/la and hide the third button in the
     article test (`['m','f','n']` lists). No gender (Japanese, English…): drop the
     gender key, the article-test mode and the gender pens.
   - Special-character buttons `['ä','ö','ü','ß']` → é è ê à ç ô / ñ á é í ó ú ¿ ¡ / none
     (Japanese uses the keyboard IME); and the `norm()` folding (ä→ae…) to match.
   - Verb forms: the vocab `er`/`pf` columns become the language's useful pair
     (French: il-form + passé composé; Spanish: él-form + pretérito).
   - Rewrite every German UI word (Heute, Üben, Fehler…) to the target language or
     plain English; keep the structure.
4. **Storage prefix.** Bundle with `--prefix fr` (es, jp…): storage keys and
   IndexedDB names are rewritten, so two study apps never mix progress. Also change
   the hub's backup tag (`app:'mein-deutschplan'`) and the per-page `app:` tags.
5. **Correctness is the whole job.** Articles, plurals, genders, conjugations,
   readings: never guess. Leave a word out rather than risk it.

## Build and test

- Pages are built from a source with `%%BASE%%` (paste `base-css.html`) and the
  data inlined; the five reference pages are already fully built.
- Test every page in headless Chromium (Playwright) in **dark and light**:
  collect `pageerror` + console errors; click through each mode; stub
  `speechSynthesis.speak` to capture every sentence the page says, then **read the
  list and check the target-language correctness**; count words in model answers
  against the exam's limits; screenshot and look.
- Bundle: `python3 scripts/bundle_study_app.py --pages DIR --hub hub.html --out
  App.html --prefix xx --icon-text A2 --flag hex,hex,hex`. Re-test the bundle:
  hub → each tool → ⌂ back, a backup download, no errors.
- `scripts/check.py` can still catch broken tags and duplicate ids here, but its
  "missing class=reveal" warnings don't apply: study-app sections don't animate in.

## Delivery: what works where (learned the hard way)

- Deliver **files**, not claude.ai artifact links: the artifact viewer blocks the
  microphone (recording) and downloads (backups).
- Deliver the final app as **one file**. On Android, separate local files can't
  reliably link to each other (Chrome opens them as content:// URIs), so the hub
  holds all tools inside (srcdoc iframes share the file's storage).
- Install steps for the learner: send as a WhatsApp **Document**, open with
  **Chrome**, ⋮ → **Add to Home screen**; if Chrome doesn't offer it for a local
  file, ⋮ → ☆ bookmark (Chrome on Android has no bookmarks bar).
- Text-to-speech needs the target voice installed: Settings → Text-to-speech →
  Google → Install voice data → (language).
- Progress lives in that browser: weekly "Back up everything"; before replacing
  the file with a new version, back up, open the new one, Restore. Voice
  recordings are not in backups.
- If the user wants it online instead, the same pages can become a PWA (manifest
  + service worker + icons) on Netlify/GitHub Pages; only do that when asked.
