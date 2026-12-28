# Message prompts

Emails, Slack and Teams messages, WhatsApp, and replies to a specific person. Short, frequent, and the type most likely to be mishandled — not by being rewritten badly, but by not being recognised as a type at all and producing nothing.

## Why these fail

Message prompts rarely fail from vagueness about the *content*. The user knows what they want to say. They fail on everything around the content: who is reading it, what the relationship is, what the message is actually trying to achieve, and whether it is opening a thread or continuing one.

That last one causes more wrong drafts than anything else. "What *was* the price for an A3 print" assumes a prior conversation. If there wasn't one, the message lands strangely. One question fixes it; no question and the draft is wrong half the time.

## Slots

Short list, because these are short.

| Slot | The question it answers | Skip when |
|---|---|---|
| **Recipient** | Who reads this, and what do they already know? | Stated or obvious |
| **Relationship** | Boss, colleague, vendor, friend, stranger? | Stated |
| **Channel** | Email, Slack, WhatsApp, SMS — sets length and formality | Stated |
| **Goal** | Inform, ask, decline, chase, apologise, negotiate? | Unambiguous |
| **Thread position** | Opening message, or a follow-up on something prior? | Stated |
| **Tone** | Formal, casual, Hinglish, blunt, warm | Only when it changes wording materially |
| **Constraints** | Length, what must not be said, what to omit | None apply |

## Choosing the question

Rank by how wrong the draft goes if you guess:

1. **Thread position** — opening versus follow-up changes the first sentence entirely, and getting it wrong is visible to the recipient.
2. **Goal**, when the surface request hides it. "Reply to this" does not say whether the user is conceding, pushing back, or stalling.
3. **Relationship and channel**, when neither is inferable.

Tone is usually the *last* thing to ask, not the first — it is easy to adjust after seeing a draft, and users correct it readily on their own.

## Length discipline

Sharper here than anywhere else. A one-line message gets a one-line rewrite.

The rewritten prompt for a message should almost never exceed three or four lines. If it does, check what got added: usually invented context about a relationship or a history that was never stated.

**Do not turn a short message into a formal one.** Formality is a tone choice the user did not make. "Bhaiya ek A3 print karwana hai, kitne ka padega?" is a correct output for a message to a local print shop, and rewriting it into "Dear Sir, I would like to enquire regarding your pricing" is a worse message, not a better one.

## Delivery

Message prompts follow the normal two-part shape: the `Prompt used:` block, then the drafted message in the same turn.

Offering two or three variants that differ in *approach* — hold firm versus soften, fresh enquiry versus follow-up — is usually more useful than one draft, because the choice between them is the thing the user actually has an opinion about. Variants that differ only in tone are less useful; those are a single draft the user can adjust.

## Example

**Before:** `/improve hey what was the price for a A3 size photo type print, i have the doc prepared`

**Question asked:** fresh enquiry, or following up on a quote you already got? User: fresh — hasn't asked them before.

**After (shown in the block):**

> Write a short, informal WhatsApp message to a local print shop asking the price for an A3 photo print. I have a print-ready file with four 5×7 inch photos laid out on one A3 sheet. This is a first enquiry — we have not discussed it before, so don't phrase it as a follow-up. Ask the rate, and whether they can cut the sheet to size.

Then the message itself.

Note the rewrite is four lines for a one-line request, and every line is load-bearing: the channel sets the register, "first enquiry" fixes the tense problem in the original, and the cutting question is a real gap the user would have hit later.

## Do not

- Add a signature, a subject line, or pleasantries the channel doesn't call for. Slack messages don't open with "Dear".
- Invent context — a prior conversation, a deadline, a name, a reason for the request.
- Escalate register. Casual in, casual out.
- Explain the message back to the user afterward. Hand them the draft and one line on when to pick a different variant.
