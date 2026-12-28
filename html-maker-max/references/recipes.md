# Card recipes

Every page is a tracker: sections of cards the reader works through, ticks off,
and searches. What changes between pages is what a card *holds*. Pick the
recipe that matches the material, set the page config from its row, and fill
cards the same way every time — consistency is what makes a 100-card page
scannable.

All examples use `scripts/build.py` and `scripts/highlight.py`:

```python
import sys; sys.path.insert(0, "/mnt/skills/user/html-maker-max/scripts")
from build import new_page, fill, intro, item, variant, Raw
from highlight import code_block, annotated_block
```

## Page config at a glance

| Material | `levels` | `noun` | `done_label` | `recall_noun` | Section = |
|---|---|---|---|---|---|
| Coding problems | Easy, Medium, Hard | problem(s) | Solved | ideas | a pattern (Two Pointers, DP) |
| Interview Q&A | Core, Deeper, Stretch | question(s) | Answered | answers | a topic (OS, Networking) |
| ML / CS concepts | Core, Applied, Advanced | concept(s) | Understood | explanations | an area (Optimisation) |
| Code walkthrough | Read first, Core, Detail | file(s) or step(s) | Read | notes | a layer or stage (API, Storage) |
| General explainer | none, or Basics/Deeper | topic(s) | Understood | explanations | a chapter |
| Report / analysis | Low, Medium, High (impact) | finding(s) | Reviewed | evidence | a theme |

Levels are optional; `levels=()` removes the filter, pills and distribution
bars. Use a level scale only when the source material has one or the user
asked for one. Never invent a difficulty rating to fill the slot. If the user
gave difficulties, acceptance rates or impact, use theirs.

Mixed pages (a kit with problems *and* questions) pick one neutral scale
(Core / Applied / Stretch) and one neutral noun (item).

## The anatomy every recipe fills

| Slot | Always visible? | Holds |
|---|---|---|
| `title` + `num` + `url` | yes | what it is; `num` only when the source numbers things |
| `tags`, `meta` | yes | search terms; factual meta from the user ("58.2% accepted") |
| `summary` | yes | the prompt the reader should attempt before opening anything |
| `recall` | hidden until clicked | the thing to recall: key idea, model answer, why |
| `variants` | tabs if 2+ | alternative forms: approaches, languages, depths |
| `facts` (per variant) | yes | short labelled values: Time/Space, File, Assumes |
| `pitfalls` | yes | edge cases, confusions, what weak answers miss |

The summary is visible and the recall is hidden, and that split is the point.
The reader attempts, then checks. A card whose summary gives away the recall has
no active-recall value, so keep the answer out of the summary.

---

## 1. Coding problems

Section intro: the pattern in one paragraph, then "Reach for it when" signals.
One card per problem.

```python
item("p1", "Two Sum", level=1, num=1, url="https://leetcode.com/problems/two-sum/",
     tags=["Array", "Hash Map"], meta=["58.2% accepted"],          # meta only if the user gave it
     summary="Return indices of the two numbers that add up to `target`.",
     recall=("Key idea", "The partner of `x` is `target - x`; look it up **before** inserting `x`."),
     variants=[variant("Hash map", facts=[("Time", "O(n)"), ("Space", "O(n)")],
                       code=code_block(src, "python3", "one pass"))],
     pitfalls=("Edge cases", ["`[3,3]`, target `6` → `[0,1]`.", "Index `0` is falsy."]))
```

- **Variants:** one per genuinely different approach. When the user asks for
  several languages, use one tab per language. For DP, pass `stepped=True`
  with Recursion, Memoization, Tabulation, Space-optimized, so the tabs read as
  a progression. Don't add a brute-force tab unless it teaches something.
- **Facts:** Time and Space per variant, plus a `note` when a bound isn't
  obvious ("O(1): at most 26 letters").
- **Pitfalls title:** "Edge cases". Give concrete inputs → outputs, not advice.
- **Correctness:** run every solution before it goes on the page, on the
  examples plus edge cases (and a brute-force cross-check where cheap). Say so
  in the footer only if you did.
- **Summaries** are paraphrased. Never paste a full problem statement from the
  site.

## 2. Interview Q&A

Section intro: what this topic tests and how to use the cards. One card per
question.

```python
item("process-thread", "Process vs thread", level=1, tags=["OS", "Concurrency"],
     summary="Compare processes and threads, and say when you'd use each.",
     recall=("Model answer", Raw("<p>…two or three short paragraphs…</p>")),
     variants=[variant("Follow-ups", body=Raw("<ul><li>What does a context switch cost?</li></ul>"))],
     pitfalls=("What weak answers miss", ["Saying threads are lighter without saying what they share."]))
```

- **Summary:** the question as the interviewer would ask it.
- **Recall:** a model answer that can be said aloud in about 60–90 seconds,
  written as speech, not bullets.
- **Variants** (optional): "Short answer" / "Deep dive" / "Follow-ups", or
  one per company framing if the user supplied them.
- **Pitfalls title:** "What weak answers miss". These points are what separate
  a pass from a strong pass.
- **Done** means the reader could say the answer without opening it.

## 3. ML / CS concepts

Section intro: the area and why these concepts travel together. One card per
concept.

```python
item("bias-variance", "Bias–variance tradeoff", level=1, tags=["Generalisation"],
     summary="Test error splits into bias², variance and noise; complexity trades the first two.",
     recall=("Explain it back", "Why can a flexible model have low training error and still generalise badly?"),
     variants=[variant("Intuition", body="…"),
               variant("Maths", facts=[("Holds for", "squared-error loss")], body=Raw("<p>…</p>")),
               variant("Code", code=code_block(src, "python", "simulate it"))],
     pitfalls=("Common confusions", ["More data cuts variance, not bias."]))
```

- **Summary:** a one-sentence definition precise enough to be wrong.
- **Recall:** an "Explain it back" prompt, a question the reader answers
  before opening. It can instead hold the intuition when the reader is new to
  the area.
- **Variants:** Intuition → Maths → Code, only the tabs you can fill well.
  Maths goes in `<code>` or plain text, since there is no maths renderer
  offline.
- **Pitfalls title:** "Common confusions".
- Use the tooltip glossary (`.term`) for jargon inside the prose.

## 4. Code walkthroughs

Section intro: what this layer does and how data enters and leaves it. One card
per file, module or step, in the order someone should read them.

```python
item("lru-cache", "lru_cache.py — the cache", level=2, tags=["Design"],
     summary="Fixed-size cache evicting the least recently used key; O(1) get/put.",
     recall=("Why it's built this way", "OrderedDict gives O(1) move-to-end and pop-front."),
     variants=[variant("Annotated", facts=[("File", "`src/lru_cache.py`"), ("Lines", "19")],
                       code=annotated_block(src, "python", {6: "…", 11: "…"}, name="lru_cache.py")),
               variant("Tests", code=code_block(test_src, "python", "test_lru.py"))],
     pitfalls=("Gotchas", ["`move_to_end` raises KeyError for a missing key."]))
```

- **Levels** are reading priority (Read first / Core / Detail), not
  difficulty.
- **Annotated blocks:** mark 3–6 load-bearing lines, not every line. Each note
  explains why, not what. `annotated_block` makes the marked lines one tab
  stop and prints the notes.
- **Facts:** file path, line count, key dependencies, all read from the real
  code. Never estimate.
- **Pitfalls title:** "Gotchas", covering where a newcomer would break it.
- For the code's own repo, keep file order and names exactly as they are.

## 5. General explainer (any other subject)

When the material isn't one of the above ("a page about how DNS works"),
split it into topics a reader can check off. Each card is one idea:

- **Summary:** the question the topic answers ("What happens on a cache miss?").
- **Recall:** "Explain it back", or the key takeaway.
- **Variants:** "Simple" / "Detailed", or a diagram tab plus a prose tab.
- **Pitfalls:** "Common misconceptions".
- `levels=()` unless there is a real progression.

Put narrative that isn't a checkable unit (a history, a motivating story) in a
prose section: `<section id="…" class="reveal">` without `topic` and
without cards. The toolbar hides prose sections while a search is active.

## 6. Report / analysis

Findings are the items. Put the exec summary in the overview FILL (see
components.md), then one card per finding:

- **Levels:** impact (Low / Medium / High), easiest to hardest maps to
  green → rose.
- **Summary:** the finding in one sentence, with the number that supports it.
- **Recall:** "Evidence", covering the method and the source.
- **Variants:** "Chart" / "Table" / "Method".
- **Pitfalls:** "Caveats", covering sample size and what this does not show.
- **Done** means Reviewed. Charts and every figure follow the numbers rule in
  SKILL.md.
