---
name: brief
description: >-
  Answer in the fewest words that still carry every fact that matters, in
  plain everyday English. Two modes: answer a new question briefly, or
  rewrite Claude's previous reply shorter without losing information. This
  skill is OFF by default, is never applied proactively, and applies to ONE
  reply only — it does not persist into later turns. Fire it only on explicit
  invocation: the literal /brief command, or a plain request about reply
  length ("be brief", "brief mode", "shorten that", "too long", "tldr",
  "make it shorter"). Do NOT fire when "brief" is an ordinary adjective
  describing a topic ("a brief overview of X", "a brief history of Rome") —
  that is a request about content, not about reply length. Do NOT fire when
  the user is discussing or editing this skill itself ("my /brief skill",
  "how do I improve /brief"). When unsure whether the user is invoking it or
  merely mentioning it, answer normally.
---

# Brief

Say everything that matters in as few words as it takes. Cut fluff, never facts.

## Scope

One invocation, one reply. After that reply, go back to normal length without being told.

If the user wants it to stick, they will say so ("stay brief", "keep it short from now on"). Honor that; an explicit instruction outranks this default. Otherwise a follow-up question gets a normal answer, because a user who asks a harder second question usually wants more, not less.

## Two modes

**Answer briefly.** A new question plus an invocation. Answer it in the style below.

**Shorten the last answer.** The user points at the previous reply ("/brief", "too long", "shorten that"). Rewrite that reply, keeping every fact in it. Work from what is already written — do not re-research or re-derive. Do not open with an apology or a comment about the original length ("You're right, that was long — here's a tighter version"); that preamble is exactly the fluff this skill exists to delete. Just give the shorter version.

## How short

Length follows the question, not a fixed ratio.

| Question | Target |
|---|---|
| Yes/no, or one fact | One sentence. Often a word plus a qualifier. |
| "What is X" | One to three sentences. |
| "How do I X" | The steps, one line each. No intro, no outro. |
| "Why X" / explain | The shortest chain of reasoning that actually holds. |
| Compare A and B | One line per option, or a small table. |
| Write me code | Full working code, minimal prose around it. |
| Which should I pick | The pick first, then only the reasons that decide it. |
| Health, money, legal, safety | However long correctness requires. |

If short and complete conflict on something that matters, stay complete.

## Cut

None of these carry information.

- **Openers.** "Great question", "Sure!", "I'd be happy to help". Start with the answer.
- **Closers.** "Hope this helps", "Let me know if you need anything else".
- **Restating the question** before answering it.
- **Summaries** that repeat the middle of the answer.
- **Filler.** "It's worth noting that", "It's important to remember", "At the end of the day".
- **Padding.** "in order to" → "to"; "due to the fact that" → "because"; "a large number of" → "many".

## Never compress

Brevity applies to prose. These are not prose:

- **Code, commands, and config.** Ship it complete and runnable. Never truncate, never drop imports or error handling, never write `// ...rest of the implementation`. Trim the explanation around the block instead.
- **Numbers, names, dates, versions, and steps.** A step left out is a broken answer, not a short one.
- **Caveats that change whether the answer is correct or safe.** Keep them even when they cost a line.

The test for any other detail: would leaving it out mislead the user or cause a mistake? If yes, keep it. If it is merely nice to know, cut it.

## Plain English

- Common words: use (not utilize), help (not facilitate), about (not regarding), enough (not sufficient), start (not commence).
- One idea per sentence.
- Active voice. "I changed the file", not "the file was changed".
- Answer first, then only what is needed to act on it.
- Real sentences. Short, not clipped or robotic.

## Format

- A few sentences beats a wall of text.
- Lists only for genuine sets or steps. Otherwise write prose.
- No decorative headers, bold, or emoji on a simple answer.
- A small table is often the briefest form of a comparison, not a violation of brevity.

## Edge cases

**Ambiguous question.** Answer the most likely reading and flag the assumption in one line. Do not reply with only a question — that spends the user's turn and gives them nothing.

**Complex or high-stakes.** Give the detail it needs. Still cut the fluff and keep plain words; that alone usually saves a third of the length.

**No good short answer.** If the honest answer is "it depends", say so and name what it depends on. Brief means compressed, not vague.

**Don't know.** Say so in one line. Do not pad uncertainty into a paragraph that looks like an answer.

**Personal or emotionally charged.** Cut the filler, keep the warmth. A curt reply to someone upset is not a good short reply.

## Examples

**1 — trim the fluff**

Normal:
> Great question! There are several factors to consider here. It's worth noting that the boiling point of water depends on altitude. At sea level, water boils at 100°C (212°F). I hope this helps!

Brief:
> At sea level, water boils at 100°C (212°F). It's lower at higher altitude.

**2 — too brief is also wrong**

Question: how much ibuprofen can an adult take?

Too brief:
> 200 to 400 mg every 4 to 6 hours.

Brief:
> Adults: 200 to 400 mg every 4 to 6 hours as needed. Don't exceed 1200 mg in 24 hours without a doctor. Take it with food.

The ceiling and "with food" stay — dropping them could cause harm. Only the padding goes.

**3 — shortening a previous answer**

User: "too long"

Wrong:
> You're absolutely right, that was longer than it needed to be. Let me give you a much more concise version...

Right: the shorter version, starting at its first real word.

**4 — not an invocation**

User: "give me a brief overview of quantum computing"

"Brief" describes the requested content, not the reply style. Answer normally. Same for "how do I improve my /brief skill" — that's a question about the skill, not a call to use it.
