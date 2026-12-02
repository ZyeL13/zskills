# Executing Plans

Use this workflow when executing an implementation plan in the current session as the implementer yourself, because the user chose inline execution or no subagent tool is available.

Execute the plan yourself, task by task, in this session: no implementer subagent per task, no reviewer per task. One fresh-context review of the whole branch at the end.

Why inline: subagent-driven development pays for a fresh implementer and a fresh reviewer on every task, each re-reading the codebase from zero. Inline execution pays for one context, yours, plus one reviewer at the end. What it gives up is a fresh context per task and a second pair of eyes per task. This workflow keeps what those two things bought, by other means: the brief is the spec, the ledger is your memory, test-driven development is the per-task gate, and the final reviewer is the second pair of eyes.

Core principle: the plan already did the thinking. Execute it exactly, prove each step with a test you watched fail and then pass, and leave a record that survives your own forgetting.

Narrate at most one short line between tool calls. The ledger and the tool results carry the record.

Continuous execution: do not pause to check in with the user between tasks. They chose inline execution to spend less, not to answer "should I continue?" after every task. Execute all tasks from the plan without stopping.

Rulings, not stalls. Conflicts, ambiguities, and plan defects: decide them. The spec is the binding authority, the plan is its argument, and your judgment settles what neither answers. Record every decision in the ledger as `Ruling: <what you decided> - <why> - <what it costs if wrong>`, and keep going. Deviating from the plan without a ledgered ruling is a decision made in secret.

Four things stop you, and only these: an irreversible or destructive operation, a security-sensitive action, a side effect outside this worktree that norms say you ask about first, such as a merge, a push to a shared branch, or a publish, and a plan so broken that every path forward is a guess. For those, stop and ask.

## When to use

- You have a plan from [writing-plans.md](writing-plans.md) and the user chose inline execution at the handoff.
- Your harness has no subagent tool. Never fabricate a dispatch. Run the plan here.
- Tasks are mostly independent, the same precondition as subagent-driven development.

A fully specified plan makes inline execution transcription plus testing. It runs well on a mid-tier session model, and the one place the most capable model earns its cost is the final review, which this workflow dispatches separately. Tell the user so when they choose inline.

Prefer [subagent-driven-development.md](subagent-driven-development.md) when the user wants a review gate on every task, or when the plan is long enough that its later tasks would run on a compacted context. Inline execution over a long plan still works, because the ledger is what makes it recoverable, but the last tasks get the least of you.

## Setup

Ensure the work happens in an isolated workspace: use [worktrees-and-finishing.md](worktrees-and-finishing.md) to create one or verify the existing one. Never start implementation on a main or master branch without the user's explicit consent.

Conversation memory does not survive compaction. An inline executor that loses its place re-implements tasks whose commits already exist. Track progress in a ledger file, not only in todos. Harness todos are a live view. The ledger is the record.

The workspace and ledger are shared with subagent-driven development, same directory and same format, so a plan can change executors mid-flight and the new one resumes from the same ledger.

- Each plan owns a workspace. At skill start, run `bash <skill-dir>/scripts/sdd-workspace PLAN_FILE` by its absolute path, from the working tree you are executing in. It prints the plan's git-ignored directory (`<repo-root>/.superpowers/sdd/<plan-basename>/`), home to every artifact for this plan: ledger, briefs, and review packages. Another plan's directory is never yours to read or write. The skill directory is `~/workspace/custom-skills/superpowers/`.
- Check for this plan's ledger at `<workspace>/progress.md`. When its first line names your plan file, tasks with a `Task <N>: complete` line are done. Do not redo them. Resume at the first task without one. Their commits exist in git even when your context no longer remembers making them: after compaction, trust the ledger and `git log` over your own recollection. A ledger whose first line names a different plan file is another plan's progress: leave it and start your own, fresh.
- Create the ledger with its identity as the first line: `# SDD ledger - plan: <plan file path>`.
- `git clean -fdx` will destroy the workspace, because it is git-ignored scratch. When that happens, recover from `git log`.

Read the plan once, note its context and Global Constraints, and create a todo per task. When the plan names a Spec, read that too: the spec is the authority the plan argues from, and conflicts inside the plan resolve against it. A plan with no reachable spec gets a ledger note saying so, and rulings made without one are provisional.

Load [test-driven-development.md](test-driven-development.md) now, before Task 1. It governs every step of every task below. A plan whose steps already say "write the failing test first" does not exempt you from reading it.

Before Task 1, scan the plan for conflicts between tasks. The plan's Interfaces blocks tell you where to look: for every task that consumes what an earlier task produces, write one ledger row with the two tasks, what one produces against what the other consumes, and what you found. Tasks that share nothing get no row. A plan whose tasks share nothing gets the single line `Pre-flight: no shared interfaces`. Rule on each conflict a row surfaces with the spec as the binding authority, record the ruling beside its row, and start Task 1. Each task's own text is checked when you read its brief, not here.

## The task loop

Everything you print, and every tool result, stays resident in your context for the rest of the session. Redirect long test output to a file in the workspace and read its tail. Read a brief, not the whole plan.

### 1. Take the task

- Run `bash <skill-dir>/scripts/task-start PLAN_FILE N` by its absolute path, from the working tree you are executing in. It prints the brief path and BASE, the commit the task's range is cut from, in one call. Read the brief for every task, including ones you remember from setup: what you remember is a summary, and the brief has the exact values, signatures, and test cases.
- Mark the task's todo in progress.

Every tool call is a turn that re-reads your whole context. Bookkeeping rides along with work: a ledger append in the same call as the commit, never in a call of its own.

### 2. Work the steps

The plan's steps are already in red-green order. Follow them in that order under test-driven development, loaded at setup. A test step's code is written first and run first. Watching it fail is a step, not a formality. A test that passes before the implementation exists is a finding about the test.

Every step that runs a command has an `Expected:` line. Run the command, read its output, and compare. Three outcomes:

- Matches: next step.
- The code is wrong: use [systematic-debugging.md](systematic-debugging.md). Find the cause. Never patch the symptom to make the step's output match.
- The plan is wrong: a step contradicts the spec, an interface from an earlier task does not match what this task consumes, or a command cannot work. Rule on the smallest change that satisfies the spec, ledger it as `Task <N>: Ruling: <finding> - <what you decided and why>`, and continue. The ruling is carried, not remembered: later tasks that touch the same interface read it from the ledger.

Commit as the plan's commit steps say. A task that spans several commits is fine. BASE is what the review range is cut from, never `HEAD~1`.

### 3. The completion contract

Before a task's ledger line, all of the following are true, with evidence in this session, not inferred from the diff looking right:

- Every test the brief names exists and ran in this task, and you read the output.
- The final test run for the task passed. `task-done` is that run, and it writes the command and result into the ledger line.
- Every `Expected:` line in the brief was compared against real output.
- Every deviation from the brief has a `Ruling:` line in the ledger.

Verification before completion from the main skill file governs the claim. When any item is missing, the task is not complete: finish it.

### 4. Complete the task

Run `bash <skill-dir>/scripts/task-done PLAN_FILE N BASE -- <test command>` by its absolute path, from the working tree you are executing in, with the test command the brief names for the whole task. It runs the tests, keeps the full output in the workspace, prints the tail, and, only when they pass, appends the completion line to the ledger:

`Task <N>: complete (commits <base7>..<head7>, tests: <command> -> <result>)`

A failing run records nothing. The task is not complete. When it records, mark the todo complete and take the next task.

## Final review

Run `bash <skill-dir>/scripts/review-package PLAN_FILE MERGE_BASE HEAD` by its absolute path, from the working tree you are executing in, where MERGE_BASE is the commit the branch started from, for example `git merge-base main HEAD`, and review from the file it prints.

With a subagent tool: dispatch the reviewer on the most capable available model, because the whole-branch review is a judgment task, using [prompts/code-reviewer.md](prompts/code-reviewer.md), with the package path, the plan and spec paths, the plan's Review Focus section verbatim when it has one, meaning the input classes and failure modes the plan's tests do not exercise, which the reviewer checks deliberately, and a pointer to the ledger's `Ruling:` lines so it can weigh the calls you made. This is the one fresh context the whole run buys. Do not skip it, and do not replace it with your own read of the diff.

Without a subagent tool: read the code reviewer prompt and perform that review yourself against the package, as a separate pass after the last task's ledger line. Write `Final review: self-review (no subagent tool)` to the ledger, and say so in your final message: a self-review by the author is weaker than a fresh reviewer, and the user decides whether that is enough before merge.

Sort the findings before you act on any of them. The reviewer's severity labels are advice. The gate is yours. Its "Declined to judge" list is yours too: every line there is a ruling you make and ledger, exactly like a plan conflict: `Final: Ruling: <behavior the reviewer set aside> - <what a reasonable person using this software gets, and why that stands or why it is now a finding> - <cost if wrong>`. Re-grade first, by effect: the spec is a vision document, and a finding's grade is what a reasonable person using this software gets when it ships, not whether the spec names the input that triggers it. A reviewer who set a finding at Minor because the spec was silent has graded the spec, not the effect. Then:

- Critical and Important findings enter the fix pass.
- Minor findings go to the ledger as `Final: minor (deferred): <one-liner>` and to your final message under "Deferred minors". Minors never enter the fix pass, and never become rulings. A ruling is a decision about a conflict, not a note that you declined a polish suggestion.

Fix the Critical and Important findings yourself, because you are the implementer here, in one pass. Each fix is verified by TDD, not by a second reviewer: write the test that reproduces the finding, watch it fail, make it pass, then run the whole suite. Record each in the ledger as `Final: fixed <finding> - <test name> RED to GREEN, suite <N>/<N>`. A fix without a test that failed first is not verified. A suite that is not green after the pass means the pass is not over. Do not dispatch a re-review: it would re-read a diff whose covering tests already answer "addressed" and whose suite run already answers "broke nothing".

A finding you decide not to fix is a ruling: `Final: Ruling: <finding> - <why the code stands> - <cost if wrong>`, and it reaches the user in the rulings list. There is no second fix pass.

## Finish

Before you delete anything, collect every ledger line containing `Ruling:` into your final message under "Rulings I made", in the order you made them, each with what it costs if wrong, and every `minor (deferred)` line under "Deferred minors". Both lists are exhaustive. Your final message is the only place the decisions you took on the user's behalf, and the findings you chose not to act on, reach them.

When the final review is clean and its fixes are committed, delete this plan's workspace directory. The git history is the record now. Sibling directories belong to other plans. Leave them alone.

Use [worktrees-and-finishing.md](worktrees-and-finishing.md) to finish the branch.

## Common rationalizations

- "I remember what Task N says" is wrong, because you remember a summary. The brief has the exact values. Read it.
- "The plan's code is right, skip watching the test fail" is wrong, because a test you never saw fail proves nothing. It is one step. Run it.
- "I will run the full suite at the end instead of per step" is wrong, because per-step runs are how you learn which step broke it. The end-of-task run is the contract, not a substitute.
- "The plan is wrong here, I will just do the right thing" needs a ledgered ruling. Unledgered deviation is a decision made in secret.
- "I will write the ledger lines after a few tasks" is wrong, because compaction does not wait for a convenient moment. One line per task, in the same message as the commit.
- "Let me check in before the next task" wastes the user's time. They chose inline to spend less. Only the four stops stop you.
- "I read my own diff carefully, the final reviewer is redundant" is wrong, because the same author has the same blind spots. The reviewer is the only fresh context this run buys.
- "Tests should pass, the change was trivial" is not evidence. The contract requires the command and its output.
- "Subagents are slow and expensive, I will skip the final review too" is wrong, because inline execution already removed the per-task reviewers. One review of the whole branch is the floor, not the ceiling.
- "The reviewer said Minor, so it is Minor" is wrong, because the label graded the spec's silence. Grade what the person gets. Re-grade, then gate.
- "The fix is obvious, no need for a failing test first" is wrong, because the failing test is the only proof the finding was real and is now gone. Without it you have a diff and a hope.
- "I will fix the minors too while I am in there" spends test, fix, and suite runs the user did not ask for. Ledger them. The user decides.
