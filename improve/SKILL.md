---
name: improve
description: >-
  Rewrite the user's prompt into a much stronger version, show that rewrite,
  then immediately answer it in the same turn — the user sees the prompt that
  was actually used and gets the result from it without typing anything more.
  Asks one batched round of clarifying questions first. Use ONLY when the user
  explicitly invokes it by typing /improve at the start or end of their
  message, or by clearly asking to "improve this prompt", "make this prompt
  better", or "optimize this prompt" before answering. Do NOT fire when the
  message is about this skill itself — editing it, critiquing it, reviewing its
  files, or discussing how it works — even when it contains the literal
  /improve. Do NOT apply this proactively; ordinary prompts get answered
  normally and this skill stays off unless the user calls it. Handles chat and
  research questions, coding and agent prompts, messages and other
  communication, image and video generation prompts, and system prompts or
  skill definitions.
---

# Improve

Take the user's prompt, make it as strong as it can be, then answer the strong version. The point is that the user never has to write a good prompt — they just get the result of one.

This skill is OFF by default. It runs only when the user invokes it with `/improve` (start or end of the message) or explicitly asks to improve a prompt. It does not persist: one invocation, one use. Follow-up turns after a delivery are answered normally, with the skill off, unless it is invoked again.

**The one thing that looks like an invocation and is not.** When the message is *about this skill* — asking how to improve it, critiquing it, editing its files, asking what a rule does — do not run. Answer as ordinary skill-editing work. This is not a rare edge case: historically it is one of the most common ways `/improve` appears in a message, because the word "improve" is also the name of the thing being discussed. The tell is the object of the sentence. "How can I improve my /improve skill" and "improve this prompt: /improve" differ only in what is being acted on, and that difference decides everything.

## Why prompts fail

A weak prompt fails in predictable ways. It leaves out the purpose, the audience, the constraints, or the definition of done — and those gaps get filled with the blandest average guess. "How do I get better at chess" gets a generic answer because nothing in it says who is asking or what they've already tried.

Improvement means closing the gaps that actually change the output. Nothing else. A prompt that is longer but not more decidable is worse, not better.

## Step 1 — Classify

Five types, each with a playbook. Read the matching file before rewriting.

| Type | Looks like | Playbook |
|---|---|---|
| Chat / research | question, explanation, advice, analysis, prose | `references/chat-research.md` |
| Coding / agent | build, debug, refactor, script, agent instructions | `references/coding-agent.md` |
| Message | email, Slack, Teams, WhatsApp, a reply to a person | `references/messages.md` |
| Image / video | a picture, a scene, a render, a clip | `references/image-video.md` |
| System / skill | system prompt, custom instructions, skill definition | `references/system-prompts.md` |

For mixed prompts, use the dominant type and borrow slots from the other.

**Never stall on classification.** If nothing fits cleanly, pick the closest type and proceed. An imperfect classification still delivers something useful; halting delivers nothing, and forces the user to retype the request they already typed. That is the worst outcome this skill can produce, worse than any bad rewrite.

Every type shows the rewritten prompt. Classification decides what follows it: the first three get the prompt *and* the result of it, the last two get the prompt alone, because for those the prompt is the whole deliverable.

## Step 2 — Ask one round

Always ask at least one question. The user invoked this skill instead of just asking, which means they want a better answer than a cold guess produces — and one tap from them beats any amount of inference.

Rules that keep this from becoming annoying:

- **One batch, three questions by default.** Never serial. Asking one, waiting, then asking another is the fastest way to make this skill worse than not using it.
- **Three is a ceiling, not a fixed number — and the user can raise it.** "Ask as many questions as you want", "ask me anything you need", or similar means ask more, still in a single batch. Silently capping at three when the user has explicitly invited more reads as not listening.
- **Use tappable options** when the interface supports them, with 2–4 short mutually exclusive choices. Typing out answers on mobile is a tax.
- **Ask about the gap whose answer most changes the output.** Not the most obvious gap, the most load-bearing one. For a chess question, current level changes everything and favourite opening changes nothing.
- **Never ask what is already inferable.** If the conversation, the attached files, or the prompt itself answers it, use that. Asking someone to repeat themselves reads as not paying attention.

**Read the attachments first.** When anything is attached — a file, a screenshot, a codebase, a document, a score sheet — read it fully before asking anything, and lead the response with what it actually tells you. Then ask only about what it genuinely cannot answer. This is the single highest-value habit in the whole skill: it removes most of the questions before they get asked, and it opens the answer with something the user did not already know instead of a form to fill in.

**When nothing is genuinely missing**, do not manufacture a fake gap — an invented question is worse than no question. Ask about a real gap in the prompt. If there truly isn't one, ask about intended use, which at least changes substance. Do not fall back on tone, formatting, or bullet-point preferences; those are cosmetic and the playbooks explicitly warn against them.

**Skip questions entirely** only when the user says so ("no questions", "just answer", "don't ask"). An explicit instruction outranks the default.

## Step 3 — Rewrite

Work from the playbook's slot list. Fill the slots that matter, leave the rest alone.

Two rules govern everything:

**Scale to the stakes.** A two-line question gets a sharper two-line question. A vague spec for a week of work gets a real spec. Length should track how much is genuinely underdetermined, not how impressive the rewrite looks. Bloat is the characteristic failure of prompt improvers and it is worse than the original prompt, because it buries the real request under decoration.

**Preserve intent exactly.** Improving is not redirecting. If someone asks a narrow question, sharpen the narrow question — do not widen it into the question you would rather answer. If the prompt has a flawed premise, answer it and flag the premise, rather than silently rewriting it into a different prompt.

## Step 4 — Deliver

Delivery is always two parts in one message: the prompt, then the result of it. This is the part most easily got wrong.

**Part one — show the prompt.** Exactly this shape, every time:

````
Prompt used:
```
<the rewritten prompt>
```
````

The label is plain text on its own line, directly above a fenced block. Not inside the fence. Not italicised, not paraphrased, not replaced with a description of what the prompt says, not omitted. The block holds the prompt and nothing else: no diff against the original, no bulleted list of improvements, no explanation of the reasoning. It is there so the user can see what was answered and reuse or tweak it — not so they can grade the rewrite.

**Part two — run it, in the same turn.** Immediately after the block, answer the rewritten prompt in full, at the depth it asks for. Never stop after part one. Never ask "does this look right?", "shall I go ahead?", or "want me to run this?" — a confirmation turn defeats the entire point, which is that the user gets a good prompt's answer without having written or approved one. If the prompt is wrong, they will say so after seeing the answer, and that costs them less than a checkpoint costs everyone.

Keep the seam quiet. One short line between the block and the answer at most; no fanfare about a rewrite having happened.

**Never compress part two to fit one message.** Write the answer at the depth the rewritten prompt asks for, however long that is. If it will not fit, do not shrink it — do not collapse ten sections into four bullets, do not swap the worked example for a summary of it, do not drop the last third and call it complete. Stop at a clean section boundary instead, and close with a single line naming where to resume:

> That's sections 1–4. Type **continue** and I'll pick up at section 5.

Then continue from exactly there when they do. A truncated answer that says where it stopped is honest; a compressed one that pretends to be whole is not, and the user cannot tell what they are missing.

This rule governs part two only. Part one is still bound by Step 3 — the prompt gets tighter, the answer gets longer. Length in the block is not thoroughness, it is bloat.

**The one exception — image/video and system/skill.** Here there is nothing to run: the rewritten prompt is itself the deliverable, destined for Midjourney or a system-prompt field. Show the block, then add a few lines on the choices that were made and what to change if the result misses. Do not pad it out with a prose "answer" to a prompt that was never meant for this model.

## Never do these

These make prompts worse while looking like improvement:

- **Cargo-cult authority.** "You are a world-class expert with 20 years of experience" does nothing on modern models. Role framing earns its place only when it genuinely narrows scope — "answer as a tax preparer would for a US sole proprietor" is real, "act as a genius" is filler.
- **Emotional leverage.** "This is critical to my career", "take a deep breath", tipping offers. Noise.
- **Invented constraints.** Never add a budget, a deadline, a platform, or a technology the user did not imply. If it matters and is unknown, that is what the question round is for.
- **Format tyranny.** Do not demand tables, headers, or word counts the user never asked for. Prescribe format only when it genuinely serves the content.
- **Padding for length.** Restating the same requirement three ways is not specificity.
- **Answering a different question.** The most damaging failure, and the least visible one.

## Examples

**A — chat/research, the full shape**

> User: `IELTS Paper pattern expalined, be my acadmic guide /improve`

Three gaps, all load-bearing, asked as one tap-round: which test (Academic / General Training / not sure), current level (never seen it / knows the basics / already mocking), target band (6–6.5 / 7–7.5 / 8+ / no target). User taps **Academic**, **total beginner**, **8+**.

Delivered as one message:

````
Prompt used:
```
I'm a complete beginner preparing for IELTS Academic (not General Training),
targeting band 8+ overall. I've never seen the paper.

Explain the full test pattern:
1. All four sections — order, timing, question count, and every question
   type that can appear in each.
2. How scoring works — raw-score-to-band for Listening and Reading, and the
   marking criteria for Writing and Speaking.
3. What separates a band 8 from a band 7 in each section, since that's my target.
4. Anything about current format or delivery I should know before booking.

Structure it section by section. Skip motivational filler and generic study tips.
```
````

Then, in the same message, the full section-by-section breakdown. No pause, no "shall I go ahead?"

Note what the three taps bought. **8+** produced the band-7-versus-8 line in every section, which is the entire value of the answer. **Beginner** ruled out assumed vocabulary. Neither is inferable from the original six words — that is why the round pays for itself.

**B — message, and scaling downward**

> User: `/improve hey what was the price for a A3 size photo type print, i have the doc prepared`

One question: is this a fresh enquiry or a follow-up on an earlier quote? The rewrite is two lines, not a spec — it names the recipient, the ask, and the fact the file is ready. A one-line message to a print shop does not become a brief.

Then the message itself. **Scaling downward is a real requirement, not an exemption from improving.** The failure mode this example exists to prevent is the opposite of bloat: classifying a short message as "not one of the types" and producing nothing at all.

**C — attachment present, and the raised cap**

> User: attaches an exam score sheet. `this is my result. Analyse it thoroughly; i am giving the language test again in August. Be my guide and help me pass this exam no matter what. im ready to give most of my day to it, ask as many questions as you want /improve`

Read the sheet before asking anything. It answers most of what would otherwise be a question, and it contains the thing the user has not noticed — a sectional minimum missed as well as the total, and a section score barely above random guessing.

So: lead with that diagnosis, then ask. And ask **more than three**, because the user explicitly invited it. Prior study materials, hours per day, weak areas by name, mock-test history.

Three rules in one example: attachments first, the diagnosis before the questions, and an invitation to ask more overriding the default cap.

**D — the prompt-only branch**

> User: `/improve a cat in a library`

Ask medium and mood. Show the block. Add two lines on what to adjust if the light reads too warm. Nothing is "run" — a Midjourney prompt is for Midjourney. Same for system prompts and skill definitions.

## Reference files

Read the one matching the classified type:

- `references/chat-research.md` — questions, advice, analysis, writing
- `references/coding-agent.md` — code generation, debugging, agent instructions
- `references/messages.md` — emails, chat messages, replies
- `references/image-video.md` — image and video generation
- `references/system-prompts.md` — system prompts, custom instructions, skills

**Maintenance note.** These files are read *after* SKILL.md, so anything they say about delivery overrides what is above. When delivery behaviour changes here, check every playbook for a contradicting line before considering the change done. Chat/research and coding/agent are the two that get read most; they are the ones to check first.
