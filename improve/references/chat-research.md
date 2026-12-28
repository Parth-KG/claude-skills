# Chat and research prompts

Questions, explanations, advice, analysis, recommendations, and prose writing. The most common type and the one most easily ruined by over-improvement.

## Why these fail

Almost always the same cause: the prompt describes a **topic** instead of a **need**. "Tell me about SEO" names a subject the size of a library. The answer comes back as an encyclopedia entry because nothing in the prompt said which part matters, to whom, or what it is for.

The fix is to convert topic into need. Everything below serves that.

## Slots

Fill only what is load-bearing. Most prompts need three or four of these, not all eight.

| Slot | The question it answers | Skip when |
|---|---|---|
| **Task** | What action — explain, compare, recommend, critique, draft, decide? | Already unambiguous |
| **Situation** | Who is asking and where are they starting from? | Generic reference lookup |
| **Purpose** | What decision or output does this feed? | Idle curiosity |
| **Audience** | Who reads the result, at what level? | Only the user reads it |
| **Constraints** | Budget, location, time, tools, skill, hard limits | None apply |
| **Prior ground** | What they already know or tried, so it isn't repeated | Genuine beginner |
| **Depth** | Quick answer, working explanation, or deep treatment? | Obvious from task |
| **Format** | Prose, list, table, steps, length | User has no preference |

## Choosing the question

Rank the gaps by how much the answer would change if filled. Ask the top one or two.

The reliable pattern: **the slot that changes the answer most is usually Situation or Purpose, not Format.** Someone's current level, or what they're actually going to do with the result, reroutes the entire response. Formatting only changes how it looks.

Good picks:
- "How do I invest my savings" → time horizon and country. Both change the answer completely.
- "Is this code good" → what they want, a bug hunt or a style review.
- "Write a cover letter" → the role, and one thing they want emphasized.
- "Explain transformers" → their background. ML researcher and curious teenager need different answers.

Bad picks: preferred tone, favourite colour, whether they want bullet points — cosmetic slots that rarely change substance.

## Length discipline

The single biggest risk in this category. Calibrate:

- One-line question → two or three lines. Not a spec.
- Ordinary question with two real gaps → a short paragraph.
- Genuinely complex, multi-part, high-stakes → a structured prompt with explicit sections.

If the rewrite is more than roughly four times the original and the original wasn't vague to the point of uselessness, it has been padded. Cut it back.

## Research prompts

When the answer needs current information, add:

- **Recency** — how current does this need to be, and does older material still count?
- **Source quality** — primary sources, peer-reviewed, official, or anything credible?
- **Coverage** — one good answer, or a survey of the range of positions?
- **Disagreement handling** — present the spread, or come down on one side?

The last one matters more than it looks. "Summarize the research on X" and "tell me what the evidence actually supports about X" produce different answers, and users usually want the second.

## Example

**Before:** `how do i make my website faster /improve`

**Question asked:** what kind of site, and what feels slow — first load, or interaction? User taps: WordPress, first load.

**After (shown in the block):**

> My WordPress site takes about 6 seconds to first paint on mobile. It's a small business site — around 20 pages, a few image galleries, roughly 8 plugins, on shared hosting. Diagnose the likely causes in order of how much they typically cost on a setup like this, and give me the fixes I can do myself without a developer. Say which ones need a host or plugin change, and tell me what to measure before and after so I know whether it worked.

Show that in the block, then answer it in the same message.

## Do not

- Add "be concise" or "be thorough" when the user gave no signal. Pick from depth, or ask.
- Turn a question into a multi-section brief with headers when a paragraph would answer it.
- Insert a persona that doesn't change the substance.
- Widen a narrow question. "Which of these two laptops" is not an invitation to review the whole category.
