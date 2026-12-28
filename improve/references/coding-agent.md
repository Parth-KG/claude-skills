# Coding and agent prompts

Writing code, debugging, refactoring, and instructions handed to a coding agent. Under-specification here is more expensive than anywhere else, because the output looks correct and fails later.

## Why these fail

A vague coding prompt does not produce a vague answer. It produces confident code built on invented assumptions — a framework version you aren't on, a folder structure you don't have, an auth pattern you rejected months ago. The cost surfaces at integration time, not at read time.

So the priority here is different from chat prompts: **eliminate assumptions, in order of how expensive they are to discover late.**

## Slots

| Slot | Detail needed | Why it's load-bearing |
|---|---|---|
| **Stack** | Language, framework, versions, package manager | Version drift silently breaks APIs |
| **Context** | Greenfield or existing codebase, and its conventions | New code that ignores house style gets rewritten |
| **Location** | File paths, module names, where this plugs in | Otherwise it lands in the wrong place |
| **Behaviour** | What it does, including edge cases and error paths | The happy path is the easy half |
| **Interface** | Inputs, outputs, types, signatures | Determines whether it composes |
| **Done** | Acceptance criteria, verifiable | Without this there's no way to check it |
| **Non-goals** | What NOT to build | Prevents unrequested scope |
| **Standards** | Tests, error handling, comments, style | Otherwise defaults get invented |

## Choosing the question

Rank by cost of getting it wrong:

1. **Stack and versions** — the most expensive assumption and the most commonly wrong. Ask first when unknown.
2. **Existing vs new** — changes everything about how the code should be written.
3. **The specific behaviour at the edges** — auth flow, error handling, concurrency, whatever the domain's hard part is.
4. Style and tests — usually inferable, or safe to default.

Do not ask what's already visible. If there's a repo in context, a stack trace, a package.json, an import block, or code already in the conversation, read it. The user's own code answers most stack questions.

## Debugging prompts

Different slot list. What's actually needed:

- The exact error text, not a paraphrase
- What was expected versus what happened
- The smallest code that reproduces it
- What already got tried and ruled out
- Environment: versions, OS, runtime
- When it started, and what changed around then

The highest-value question for a debugging prompt is almost always **what changed**. Bugs that appeared spontaneously usually didn't.

## Agent instruction prompts

When the prompt is instructions for a coding agent to execute rather than code to read, add:

- **Scope boundary** — which files or directories it may touch, and which it may not
- **Verification** — the command that proves it worked (`npm test`, `pytest`, a build)
- **Stopping condition** — when to stop and report versus keep going
- **Escalation** — what to do when blocked, rather than guessing
- **Commit and branch conventions**, if it will write to version control

Add a standing prohibition on inventing scope: no unrequested features, no new dependencies without asking, no placeholder or stubbed code left behind.

## Example

**Before:** `write a function to handle file uploads /improve`

**Questions asked:** stack, and where files go. User taps: Node/Express, S3.

**After (shown in the block):**

> Write an Express middleware in TypeScript that handles multipart file uploads to S3.
>
> - Accept a single file field named `file`, max 10MB, images only (jpeg, png, webp) — validate by magic bytes, not by the client-supplied MIME type or extension.
> - Stream to S3 rather than buffering to disk. Use `@aws-sdk/client-s3` v3.
> - Return `{ url, key, size, mimeType }` on success.
> - Handle these explicitly: file too large, wrong type, S3 failure, and no file sent. Each returns a distinct status code and a machine-readable error code.
> - Read bucket and region from environment variables. Never log file contents.
> - Export as `uploadMiddleware`. Assume Express 4 and Node 20.
> - Do not add auth, rate limiting, or image resizing.
>
> Done when it compiles under strict TypeScript and each of the four failure paths returns its documented status.

Show that in the block, then write the code in the same message.

Note what earned its place: the magic-bytes check and the explicit failure list are the difference between usable code and a demo. The non-goals line prevents three features nobody asked for.

## Do not

- Specify a framework the user never mentioned. Ask instead.
- Add tests, logging, or error handling as requirements when the user asked for a quick script — match the seriousness of the request.
- Pad with generic quality language. "Write clean, maintainable, production-ready code" changes nothing. Concrete acceptance criteria do.
- Bury the actual request under a wall of standards boilerplate.
