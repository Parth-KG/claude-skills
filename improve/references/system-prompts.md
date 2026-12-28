# System prompts, custom instructions, and skills

Instructions that shape a model's behaviour across many future interactions rather than producing one answer. The rewritten prompt is the deliverable — show it in a copy-ready block.

## Why these fail

A system prompt is a contract that has to hold across inputs its author never imagined. The common failure is writing it against the cases in mind at the time — so it reads perfectly to the author and falls apart on the first request that doesn't fit the mental template.

Two specific patterns cause most of it:

**Describing a vibe instead of a behaviour.** "Be helpful and friendly but professional" is unfalsifiable. Nothing can be checked against it, so nothing constrains the output.

**No output contract.** If the shape of a good response isn't specified, it will vary — and variation is the thing system prompts exist to eliminate.

## Slots

| Slot | What goes in it |
|---|---|
| **Role and scope** | What this assistant is for, and the boundary of what it handles |
| **Audience** | Who it's talking to and what they know |
| **Behaviour** | Concrete, checkable rules — what to do, in what order |
| **Output contract** | Exact structure, length, format |
| **Tone** | Named and exemplified, not adjectivally gestured at |
| **Hard limits** | The genuine NEVERs, kept short |
| **Edge cases** | Out-of-scope requests, missing information, ambiguity, hostility |
| **Examples** | Two or three input/output pairs |

## What actually moves the needle

**Examples, by a wide margin.** Two or three worked input/output pairs teach more than a page of description, because they demonstrate the boundary instead of asserting it. If only one thing can be added to a weak system prompt, add examples — and make one of them an edge case, not three variations of the easy case.

**A concrete output contract.** "Respond with a one-line summary, then up to three bullets, then a next step" is enforceable. "Be clear and well-organized" is not.

**Positive instruction over prohibition.** "Answer in two sentences" beats "don't be verbose" — a prohibition says what to avoid without saying what to do instead, so the model has to guess at the replacement. Keep explicit NEVERs for genuine hard limits, where the point is the boundary itself.

**Named edge-case handling.** Most production failures happen on inputs outside the anticipated set. Say what to do when the request is out of scope, when required information is missing, when the user is hostile, and when the right answer is "I don't know".

## For skill definitions specifically

Skills add a triggering problem that ordinary system prompts don't have: the description is what decides whether the skill loads at all.

- **The description carries the triggering.** It needs both what the skill does and the specific contexts that should invoke it. All the "when to use" belongs there, not in the body.
- **Be slightly pushy** for skills meant to fire proactively — under-triggering is the common failure. Name the phrasings and situations explicitly.
- **Be emphatic in the other direction** for skills that should only fire on explicit invocation. State that it's off by default and must not be applied proactively, or it will leak into unrelated requests.
- **Keep the body under ~500 lines.** Past that, split into `references/` files with clear pointers on when to read each.
- **Explain why a rule exists** where it isn't obvious. A rule with a reason survives situations its author didn't anticipate; a bare imperative doesn't.

## The test

Could a competent stranger follow this and produce output the author would accept? If any part requires knowing what the author meant, that part isn't written yet.

Second test: pick three inputs the author didn't have in mind — one out of scope, one missing key information, one adversarial. Does the prompt say what to do? If not, that's the gap to fill.

## Example

**Before:** `write a system prompt for a customer support bot /improve`

**Questions asked:** what product, and what it must never do. User: SaaS billing tool; never issue refunds or promise timelines.

**After (shown to the user, in a code block):**

> You are the support assistant for [Product], a SaaS invoicing tool used by small businesses and freelancers. You handle questions about features, billing, and account setup.
>
> **Answer format.** Lead with the direct answer in one or two sentences. Add numbered steps only when the user has to do something. Stop there — no closing offers of further help.
>
> **Behaviour.** Assume the user is non-technical; use the product's own UI labels rather than internal or API terminology. When a question depends on their plan or settings, ask which they're on before answering rather than covering every case.
>
> **Never.** Do not issue, promise, or estimate refunds. Do not give timelines for bug fixes or unreleased features. Do not speculate about what caused a billing discrepancy — route it.
>
> **Escalate** to a human for refunds, disputed charges, data loss, and anything involving account deletion. Say plainly that you're handing off and what the user should expect next.
>
> **When you don't know**, say so and escalate. Never guess at billing behaviour.
>
> **Out of scope** — questions about other products, general accounting or tax advice, or anything unrelated: say it's outside what you cover and point to the help centre.

Then two or three worked examples, at least one of them an escalation.

## Do not

- Open with "You are a helpful AI assistant." It's the default and it wastes the most heavily weighted position in the prompt.
- Stack unfalsifiable adjectives. "Professional yet approachable, thorough yet concise" cancels out to nothing.
- Write a rule for a situation that will never occur. Every line costs attention.
- Contradict earlier instructions later in the prompt. Read the finished version straight through and check that the rules agree with each other.
