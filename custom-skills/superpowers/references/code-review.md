# Code Review

This reference covers both sides of review: requesting a review of completed work, and receiving review feedback.

## Requesting code review

Dispatch a code reviewer subagent to catch issues before they cascade. The reviewer gets precisely crafted context for evaluation, never your session's history. Core principle: review early, review often.

Request a review after each task in subagent-driven development, after completing a major feature, and before merging to main. A review is also valuable when you are stuck and need a fresh perspective, before refactoring as a baseline check, and after fixing a complex bug.

To request a review:

1. Get the git SHAs. Use `git rev-parse HEAD` for the head, and the recorded task BASE or `git merge-base origin/main HEAD` for the base. Never use `HEAD~1` for a multi-commit task, because it silently drops all but the last commit.
2. Dispatch a reviewer subagent, filling in the template at [prompts/code-reviewer.md](prompts/code-reviewer.md) with a brief summary of what was built, the plan or requirements it should meet, the base SHA, and the head SHA.
3. Act on the feedback. Fix Critical issues immediately, fix Important issues before proceeding, note Minor issues for later, and push back when the reviewer is wrong, with reasoning.

Never skip review because the work is simple, never ignore Critical issues, never proceed with unfixed Important issues, and never argue with valid technical feedback. Reviewing the diff yourself instead of dispatching a reviewer burns the context you need to keep driving the work: dispatching keeps the diff and the evaluation in the reviewer's context, and only the findings come back to you. The reviewer does not need your whole session history to understand the change. Precisely crafted context keeps the reviewer on the work product, not your thought process.

## The reviewer template in brief

The full template lives at [prompts/code-reviewer.md](prompts/code-reviewer.md). Its key rules are: the spec is a vision document, so behavior the spec is silent on is judged by what a reasonable person using the software would expect, and findings are graded by their effect on that person rather than by whether the spec mentions the trigger. The reviewer lists every behavior it declined to judge, one line each with the reason, so the executor rules on each line and nothing is dropped silently. The review is read-only on the checkout: no mutation of the working tree, the index, HEAD, or branch state. The reviewer does not dispatch subagents and reviews the diff itself, in passes when the diff is large.

The reviewer checks plan alignment, code quality, architecture, testing, and production readiness, categorizes issues as Critical, Important, or Minor by actual severity, acknowledges what was done well with specifics before listing issues, gives file and line references with what is wrong, why it matters, and how to fix it, and ends with a clear verdict on whether the work is ready to merge.

## Receiving code review

Code review requires technical evaluation, not emotional performance. Core principle: verify before implementing, ask before assuming, and put technical correctness over social comfort.

Follow this response pattern: read the complete feedback without reacting, understand it by restating the requirement in your own words or asking, verify it against codebase reality, evaluate whether it is technically sound for this codebase, respond with a technical acknowledgment or reasoned pushback, and implement one item at a time, testing each.

Avoid performative agreement such as "You are absolutely right!", "Great point!", or "Let me implement that now" before verification. Instead restate the technical requirement, ask clarifying questions, push back with technical reasoning when the feedback is wrong, or just start working, because actions speak louder than words.

### Handling unclear feedback

When any item is unclear, stop and do not implement anything yet. Ask for clarification on the unclear items. Items may be related, and partial understanding means wrong implementation. For example, when the user says "Fix 1 to 6" and you understand items 1, 2, 3, and 6 but not 4 and 5, the wrong move is implementing the clear ones now and asking about 4 and 5 later. The right move is saying you understand 1, 2, 3, and 6 and need clarification on 4 and 5 before proceeding.

### Source-specific handling

Feedback from the user is trusted: implement it after understanding it, still ask when the scope is unclear, skip performative agreement, and go straight to action or a technical acknowledgment.

Feedback from external reviewers needs checking before implementing: is it technically correct for this codebase, does it break existing functionality, is there a reason for the current implementation, does it work on all platforms and versions, and does the reviewer understand the full context? When a suggestion seems wrong, push back with technical reasoning. When you cannot easily verify it, say so and ask whether to investigate, ask, or proceed. When it conflicts with the user's prior decisions, stop and discuss with the user first. The rule for external feedback is to be skeptical but check carefully.

### YAGNI check for "professional" features

When a reviewer suggests implementing something properly, grep the codebase for actual usage. When nothing uses it, ask whether to remove it under YAGNI. When something uses it, implement it properly. The reviewer and you both report to the user. When the feature is not needed, do not add it.

### Implementation order

For multi-item feedback, clarify anything unclear first, then implement in this order: blocking issues such as breaks and security problems, simple fixes such as typos and imports, and complex fixes such as refactoring and logic changes. Test each fix individually and verify no regressions.

### When to push back

Push back when a suggestion breaks existing functionality, when the reviewer lacks full context, when it violates YAGNI for an unused feature, when it is technically incorrect for this stack, when legacy or compatibility reasons exist, or when it conflicts with the user's architectural decisions. Push back with technical reasoning rather than defensiveness, ask specific questions, reference working tests and code, and involve the user when the issue is architectural. When you pushed back and were wrong, state the correction factually and move on, such as "You were right. I checked X and it does Y. Implementing now." Skip long apologies and over-explaining.

When feedback is correct, state the fix briefly, such as "Fixed. The validation now runs before the write, in auth.ts:42." Do not perform gratitude. The code itself shows you heard the feedback.

### Common mistakes

- Performative agreement: state the requirement or just act.
- Blind implementation: verify against the codebase first.
- Batching without testing: implement one item at a time and test each.
- Assuming the reviewer is right: check whether it breaks things.
- Avoiding pushback: technical correctness matters more than comfort.
- Partial implementation: clarify all items first.
- Cannot verify, proceeding anyway: state the limitation and ask for direction.

### GitHub thread replies

When replying to inline review comments on GitHub, reply in the comment thread through the replies endpoint for that comment, not as a top-level pull request comment.
