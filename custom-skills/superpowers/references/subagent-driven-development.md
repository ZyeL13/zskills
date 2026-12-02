# Subagent-Driven Development

Use this workflow when executing implementation plans with independent tasks in the current session.

Execute the plan by dispatching a fresh implementer subagent per task, a task review covering spec compliance plus code quality after each, and a broad whole-branch review at the end.

Why subagents: you delegate tasks to specialized agents with isolated context. By precisely crafting their instructions and context, you ensure they stay focused and succeed at their task. They should never inherit your session's context or history. You construct exactly what they need. This also preserves your own context for coordination work.

Core principle: fresh subagent per task plus task review plus broad final review equals high quality with fast iteration.

Narrate at most one short line between tool calls. The ledger and the tool results carry the record.

Continuous execution: do not pause to check in with the user between tasks. Execute all tasks from the plan without stopping. The only reasons to stop are the four named below, or all tasks complete. "Should I continue?" prompts and progress summaries waste the user's time. They asked you to execute the plan, so execute it.

Rulings, not stalls. A running plan does not wait on a human. Conflicts, ambiguities, plan defects, and a cap you would have asked to exceed: decide them. The spec is the binding authority, the plan is its argument, and your judgment settles what neither answers. Record every decision in the ledger as `Ruling: <what you decided> - <why> - <what it costs if wrong>`, and keep going. A wrong ruling costs rework the user can see and undo. A session parked on a question costs their whole day and buys nothing.

Four things stop you, and only these: an irreversible or destructive operation, a security-sensitive action, a side effect outside this worktree that norms say you ask about first, such as a merge, a push to a shared branch, or a publish, and a plan so broken that every path forward is a guess. For those, stop and ask.

## When to use

Use this workflow when you have an implementation plan, the tasks are mostly independent, and the user did not choose inline execution. When there is no plan, brainstorm or plan first. When tasks are tightly coupled, execute manually or revisit the plan. When the user chose inline, or no subagent tool is available, use [executing-plans.md](executing-plans.md).

Compared with inline execution, this workflow uses a fresh subagent per task with no context pollution instead of one context doing every task, a review after each task covering spec compliance plus code quality instead of only at the end, and costs a fresh context per task and per review, while inline costs one context plus one final reviewer. Both run in this session, share the same plan workspace and ledger, and never pause between tasks.

## Setup

Ensure the work happens in an isolated workspace: use [worktrees-and-finishing.md](worktrees-and-finishing.md) to create one or verify the existing one. Never start implementation on a main or master branch without the user's explicit consent.

Conversation memory does not survive compaction. In real sessions, controllers that lost their place have re-dispatched entire completed task sequences, the single most expensive failure observed. Track progress in a ledger file, not only in todos.

- Each plan owns a workspace. At skill start, run `bash <skill-dir>/scripts/sdd-workspace PLAN_FILE` by its absolute path, from the working tree you are executing in. It prints the plan's git-ignored directory under `<repo-root>/.superpowers/sdd/`, home to every artifact for this plan: ledger, briefs, reports, and review packages. Another plan's directory is never yours to read or write. The skill directory is `~/workspace/custom-skills/superpowers/`.
- Check for this plan's ledger at `<workspace>/progress.md`. When one exists, read the resuming section below before anything else: it says whose ledger it is and where to resume.
- Create the ledger with its identity as the first line: `# SDD ledger - plan: <plan file path>`.
- The ledger is your recovery map: the commits it names exist in git even when your context no longer remembers creating them. After compaction, trust the ledger and `git log` over your own recollection.
- `git clean -fdx` will destroy the workspace, because it is git-ignored scratch. When that happens, recover from `git log`.

Read the plan once, note its context and Global Constraints, and create a todo per task. When the plan names a Spec, read that too: the spec is the authority the plan argues from, and conflicts inside the plan resolve against it. A plan with no reachable spec gets a ledger note saying so, and rulings made without one are provisional.

Before dispatching Task 1, run the pre-flight scan described below and write its table and rulings to the ledger.

## Capability selection

Use the least capable agent tier that can handle each role, when the platform lets you choose. Mechanical implementation tasks with isolated functions, clear specs, and one or two files take a fast cheap tier. Integration and judgment tasks with multi-file coordination, pattern matching, or debugging take a standard tier. Architecture and design tasks take the most capable available tier. The final whole-branch review is one of these: dispatch it on the most capable available tier, not the session default. Review tasks scale with the diff's size, complexity, and risk: a small mechanical diff does not need the most capable tier, and a subtle concurrency change does. Scoped re-reviews of small fix diffs take a cheap to mid tier. Fix-loop escalation in rounds 4 and 5 uses a tier at least one above the implementer that got stuck.

Turn count beats token price. Wall-clock and context cost scale with how many turns a subagent takes, and the cheapest tiers routinely take two to three times the turns on multi-step work, costing more overall. Use a mid tier as the floor for reviewers and for implementers working from prose descriptions. When the task's plan text contains the complete code to write, the implementation is transcription plus testing, so use the cheapest tier for that implementer. Single-file mechanical fixes also take the cheapest tier.

When the platform does not expose a tier choice, ignore this section and dispatch normally. Never invent a model parameter the dispatch tool does not accept.

## The task loop

Small same-shape work: when the plan lists several small edits of the same kind across files, read the batching section below before dispatching them.

Everything you paste into a dispatch prompt, and everything a subagent prints back, stays resident in your context for the rest of the session and is re-read on every later turn. Hand artifacts over as files.

Waiting on dispatched subagents: never poll a wait interface with short timeouts, and never sit in one silent open-ended wait either. While you have local work, such as ledger updates, packaging the next review, or reading reports, keep working. Child results arrive on their own. When you are genuinely idle, wait in bounded stretches of five to ten minutes where the platform allows, and between stretches post one line of status and reconcile your live children: list them, and chase any that finished without reporting. A bounded stretch keeps nearly all of a long wait's efficiency while guaranteeing a stuck or lost child is noticed within minutes, not at the end of the session.

### 1. Dispatch the implementer

Record BASE with `git rev-parse HEAD` before dispatching. The review package and fix-round diffs need it.

- Task brief: before dispatching an implementer, run `bash <skill-dir>/scripts/task-brief PLAN_FILE N` by its absolute path, from the working tree you are executing in. It extracts the task's full text to a uniquely named file and prints the path. Compose the dispatch so the brief stays the single source of requirements. Your dispatch should contain one line on where this task fits in the project, the brief path introduced as "read this first, it is your requirements, with the exact values to use verbatim", interfaces and decisions from earlier tasks that the brief cannot know, your resolution of any ambiguity you noticed in the brief, and the report-file path with the report contract. Exact values such as numbers, magic strings, signatures, and test cases appear only in the brief. Never make a subagent read the whole plan file.
- Report file: name the implementer's report file after the brief, so brief `task-N-brief.md` maps to report `task-N-report.md`, and put it in the dispatch prompt. The implementer writes the full report there and returns only status, commits, a one-line test summary, and concerns.
- A dispatch prompt describes one task, not the session's history. Do not paste accumulated prior-task summaries such as "state after Tasks 1 to 3" into later dispatches. A real session's dispatch hit 42k characters of which 99 percent was pasted history. A fresh subagent needs its task, the interfaces it touches, and the global constraints. Nothing else.
- The dispatch carries the no-subagents contract, which is in the implementer template: the implementer never dispatches subagents, not helpers, and never a reviewer. Review arrives from you, after the report. In real sessions, every reviewer a worker spawned duplicated the task review the controller dispatched anyway, a full extra review seat per task.
- When an earlier task parked a finding in the area this task touches, carry a pointer to that ledger entry in the dispatch.
- Record the implementer's agent identity from the dispatch result. Fix-loop rounds 1 to 3 resume this agent.
- Never dispatch multiple implementation subagents in parallel, because they conflict.

Template: [prompts/implementer-prompt.md](prompts/implementer-prompt.md).

### 2. Handle the report

Implementer subagents report one of four statuses. Handle each appropriately.

DONE: generate the review package with `bash <skill-dir>/scripts/review-package PLAN_FILE BASE HEAD` by its absolute path, from the working tree you are executing in. It prints the unique file path it wrote. BASE is the commit you recorded before dispatching the implementer, never `HEAD~1`, which silently drops all but the last commit of a multi-commit task. Then dispatch the task reviewer with the printed path.

Any other status, DONE_WITH_CONCERNS, NEEDS_CONTEXT, or BLOCKED: follow the handling-reports section below, every time you get one.

When the implementer asks questions, before starting or mid-task, answer clearly and completely, provide additional context when needed, and do not rush it into implementation.

### 3. Review the task

Per-task reviews are task-scoped gates. The broad review happens once, at the final whole-branch review. Never skip the task review, and never accept a report missing either verdict. Spec compliance and task quality are both required. Implementer self-review never replaces the task review. Both are needed.

- Hand the reviewer its diff as a file: run `bash <skill-dir>/scripts/review-package PLAN_FILE BASE HEAD` by its absolute path, from the working tree you are executing in, and pass the reviewer the file path it prints. Without that script, redirect `git log --oneline`, `git diff --stat`, and `git diff -U10` for the range to one uniquely named file. The output never enters your own context, and the reviewer sees the commit list, stat summary, and full diff with context in one read. Use the BASE you recorded before dispatching the implementer, never `HEAD~1`, which silently truncates multi-commit tasks. Never dispatch a task reviewer without a diff file.
- Reviewer inputs: the task reviewer gets three paths, the same brief file, the report file, and the review package, plus the global constraints that bind the task.
- The global-constraints block you hand the reviewer is its attention lens. Copy the binding requirements verbatim from the plan's Global Constraints section or the spec: exact values, exact formats, and the stated relationships between components, such as "same layout as X" or "matches Y". The reviewer's template already carries the process rules such as YAGNI, test hygiene, and review method. The constraints block is for what this project's spec demands.
- Do not add open-ended directives like "check all uses" or "run race tests if useful" without a concrete, task-specific reason.
- Do not ask a reviewer to re-run tests the implementer already ran on the same code. The implementer's report carries the test evidence.
- Do not pre-judge findings for the reviewer. Never instruct a reviewer to ignore or not flag a specific issue. When you believe a finding would be a false positive, let the reviewer raise it and adjudicate it in the review loop. When the prompt you are writing contains "do not flag", "do not treat X as a defect", "at most Minor", or "the plan chose", stop: you are pre-judging, usually to spare yourself a review loop.
- When the reviewer reports "Cannot verify from diff" items, read the cannot-verify section below before you mark the task complete.

Template: [prompts/task-reviewer-prompt.md](prompts/task-reviewer-prompt.md).

### 4. The fix loop

The loop triggers when the review reports spec failure, any Critical or Important finding, or a "cannot verify" item you confirmed as a real gap. When it triggers, follow the fix-loop section below. Read it again before every round, even when you read it earlier in this session: it holds the round cap, the breaker, and the ledger line each round writes, and your memory of it does not survive compaction.

### 5. Complete the task

When the review comes back clean, or every open finding is parked with a ruling at the cap, append the completion line to the ledger in the same message as your other bookkeeping:

- `Task <N>: complete (commits <base7>..<head7>, review clean)`
- `Task <N>: complete (commits <base7>..<head7>, <K> parked)` after a tripped breaker

Then mark the todo complete and move on. Never move to the next task while the review has open Critical or Important issues that are neither fixed nor parked with a ruling at the cap.

## Pre-flight scan

Run this once, before dispatching Task 1. Scan the plan once for conflicts, writing down what you checked as you check it: tasks that contradict each other or the plan's Global Constraints, and anything the plan explicitly mandates that the review rubric treats as a defect, such as a test that asserts nothing or verbatim duplication of a logic block.

The scan's output is a table, not a verdict. Write one row for every pair of tasks that share a file or an interface: the two tasks, what one produces against what the other consumes, and what you found. Write one row for every task: whether its own text agrees with itself, meaning the tests it specifies against the code it specifies, and the files it creates against the files it later touches. "The scan is clean" without those rows is not a scan you ran.

Write the table to the ledger. Rule on everything you find before execution begins, each finding against the plan text that mandates it, and record each ruling in the ledger. When the scan is clean, proceed without comment. Rule on each conflict it surfaces, with the spec as the binding authority and the plan as its argument, record the ruling beside its row, and dispatch Task 1. The review loop remains the net for conflicts that only emerge from implementation.

## Resuming from an existing ledger

When this plan's workspace already has a ledger at `<workspace>/progress.md`, check its first line. When the ledger's first line names your plan file, tasks with a `Task <N>: complete` line are done. Do not re-dispatch them. Resume at the first task without one. A task whose last line is a fix round is mid-loop: resume the loop at the next round. A ledger whose first line names a different plan file, or a stray ledger at the old flat path `.superpowers/sdd/progress.md`, is another plan's progress: leave it in place and start your own, fresh.

## Batching small same-shape work

When the plan lists several tasks that are each a small, independent edit of the same kind, such as the same one-line fix, constant change, or field addition repeated across files, do not dispatch one subagent per task. Compose one dispatch brief listing every file and its change, send the whole batch to a single subagent, and review its diff as one unit. Reserve one dispatch per task for work that needs its own judgment, its own tests, or its own review surface.

## Handling a report that is not DONE

DONE_WITH_CONCERNS: the implementer completed the work but flagged doubts. Read the concerns before proceeding. When the concerns are about correctness or scope, address them before review. When they are observations, such as "this file is getting large", note them and proceed to review.

NEEDS_CONTEXT: the implementer needs information that was not provided. Provide the missing context and re-dispatch.

BLOCKED: the implementer cannot complete the task. Assess the blocker. When it is a context problem, provide more context and re-dispatch with the same tier. When the task requires more reasoning, re-dispatch with a more capable tier. When the task is too large, break it into smaller pieces. When the plan itself is wrong, rule on the correction, ledger it, and re-dispatch with the ruling carried in the dispatch.

Never ignore an escalation or force the same tier to retry without changes. When the implementer said it is stuck, something needs to change.

## Cannot verify from diff items

The task reviewer may report "Cannot verify from diff" items, meaning requirements that live in unchanged code or span tasks. These do not block the rest of the review, but you must resolve each one yourself before marking the task complete, because you hold the plan and cross-task context the reviewer lacks. When you confirm an item is a real gap, treat it as a failed spec review. It enters the fix loop with the other findings.

## The fix loop

Before the loop starts, two routes leave it immediately.

- Record Minor findings in the progress ledger as you go, as `Task <N>: minor (deferred): <one-liner>`, and point the final whole-branch review at that list so it can triage which must be fixed before merge. A roll-up nobody reads is a silent discard. Minor findings never enter the loop.
- A finding labeled plan-mandated, or any finding that conflicts with what the plan's text requires, is yours to rule on: weigh the finding against the plan text, decide with the spec as the binding authority, and ledger the ruling before you act on it. Do not dismiss the finding because the plan mandates it, and do not dispatch a fix that contradicts the plan without a recorded ruling.

Everything else enters the loop. A fix round is one fix dispatch plus one scoped re-review. Five rounds maximum per task.

Rounds 1 to 3 resume the original implementer. Send it the open findings verbatim. Its context is intact: it knows the task, the code, and its own choices. When your harness cannot send another message to a live subagent, dispatch a fresh implementer carrying the brief path, the report-file path, and the findings. The report file is the persistent memory either way.

Rounds 4 to 5 dispatch a fresh implementer on a more capable tier, per the capability selection section, with the brief path, the report-file path, the open findings, and this framing: "A prior implementer attempted this task N times. You own it now. Read the report file for what was tried." A loop that survives three resumes usually means the implementer cannot see its own problem. Fresh eyes and a capability bump arrive in one move.

Every round, either way: the implementer fixes, re-runs the tests covering the amended code, appends its fix report to the same report file, and returns the short contract. Before re-dispatching the reviewer, confirm the fix report contains the covering tests, the command run, and the output. Dispatch the re-review once all three are present. Name the covering test files in the fix message. A one-line fix does not need the whole suite.

The re-review is scoped. Run `bash <skill-dir>/scripts/review-package PLAN_FILE FIX_BASE HEAD` by its absolute path, from the working tree you are executing in, where FIX_BASE is the head the previous review saw, and dispatch [prompts/re-review-prompt.md](prompts/re-review-prompt.md) with the findings list, the brief, the report file, and the printed diff path. The re-reviewer verdicts each finding ADDRESSED or NOT ADDRESSED and flags new breakage in the fix diff only. New Critical or Important breakage in the fix diff joins the open findings list. Out-of-scope observations go to the ledger as deferred minors. They never extend the loop.

After each round, append to the ledger: `Task <N>: fix round <R>/5 (<X> addressed, <Y> open - <finding one-liners>; commits <a7>..<b7>)`.

Never fix findings yourself in the controller session. Your context stays clean for coordination, and controller fixes skip review.

The breaker: when round 5's re-review still leaves findings open, stop dispatching. Adjudicate each open finding yourself, because you hold the plan and the cross-task context the reviewer lacks.

- The reviewer is wrong, or the point is contestable: park it as `Task <N>: parked - <finding> - Ruling: <why the code stands>`. The final review sees both sides.
- Real, but nothing downstream builds on it: park it the same way, with a ruling that says it is real and deferred.
- Real and load-bearing, meaning a later task builds on it, or it reveals a plan defect: rule on the smallest change that unblocks the dependent work, ledger it as `Task <N>: Ruling: <finding> - <what you decided and why>`, and carry it into the next task's dispatch. Parking a structural failure silently lets every dependent task build on it. Stop only when the defect leaves every path forward a guess.

Adjudicate only at the cap. Adjudicating earlier to end a loop is pre-judging with a different name. Every adjudication is a ledger entry. A silent discard is forbidden.

## Final review

When every task is complete, run the final whole-branch review. The final review gets a package too: run `bash <skill-dir>/scripts/review-package PLAN_FILE MERGE_BASE HEAD` by its absolute path, from the working tree you are executing in, where MERGE_BASE is the commit the branch started from, for example `git merge-base main HEAD`, and include the printed path in the final review dispatch, so the final reviewer reads one file instead of re-deriving the branch diff with git commands. Dispatch on the most capable available tier, per the capability selection section, using [prompts/code-reviewer.md](prompts/code-reviewer.md). Point it at the ledger's deferred-minor and parked lines so it can triage which must be fixed before merge.

When the final whole-branch review returns findings, dispatch one fix subagent with the complete findings list, not one fixer per finding. Per-finding fixers each rebuild context and re-run suites. A real session's final-review fix wave cost more than all its tasks combined. Then run exactly one scoped re-review of the fix wave, with `review-package` over the fix range and [prompts/re-review-prompt.md](prompts/re-review-prompt.md). Adjudicate any residual findings as in the fix loop's breaker: park with rulings, or rule on the load-bearing ones and ledger what you decided. Only the four things that stop a running plan stop you here. There is no second fix wave. Residual load-bearing findings surface to the user when finishing the branch presents the options.

Before you delete anything, collect every ledger line containing `Ruling:`, including preflight rulings, parked findings, and breaker adjudications, into your final message under "Rulings I made", in the order you made them, each with what it costs if wrong. The list is exhaustive: when the ledger holds a ruling, the list holds it. That list is the only place the decisions you took on the user's behalf reach them. They read it and rework whatever you got wrong. A ruling that dies with the workspace was a decision made in secret.

When the final whole-branch review is clean and its fixes are merged, delete this plan's workspace with `rm -rf <workspace>`. The git history is the record now. Sibling directories belong to other plans. Leave them alone.

Use [worktrees-and-finishing.md](worktrees-and-finishing.md) to finish the branch.

## Dispatching parallel agents

When you face two or more independent tasks that can be worked on without shared state or sequential dependencies, dispatch one agent per independent problem domain and let them work concurrently. Use this when three or more test files fail with different root causes, when multiple subsystems are broken independently, when each problem can be understood without context from the others, and when there is no shared state between investigations. Do not use it when failures are related and fixing one might fix others, when understanding requires seeing the entire system, when you are still exploring and do not know what is broken, or when agents would interfere by editing the same files or using the same resources.

Group failures by what is broken, and give each agent a focused, self-contained prompt: a specific scope such as one test file or subsystem, a clear goal, constraints such as which code not to change, the error messages and test names as context, and a specific expected output such as a summary of the root cause and the changes made. Dispatch all of them in the same response so they run in parallel. One dispatch per response runs sequentially.

When the agents return, read each summary, verify the fixes do not conflict, run the full test suite, and spot-check the changes, because agents can make systematic errors. A prompt that is too broad, lacks context, lacks constraints, or leaves the output vague will lose the agent. Keep each prompt to one clear problem domain.

## Common rationalizations

- "Close enough on spec compliance" is wrong, because reviewer-found spec gaps mean the task is not done. Fix or hit the cap and adjudicate. Those are the only exits.
- "I will fix it myself, dispatching is overhead" is wrong, because controller fixes pollute your context and skip review. Resume the implementer.
- "One more round will converge" is wrong, because past the cap, rounds do not converge. The failure is structural. Adjudicate and route.
- "The reviewer will just find something new anyway" is wrong, because scoped re-reviews verify fixes and cannot wander. New findings on untouched code go to the ledger, not the loop.
- "This finding is obviously wrong, I will drop it" is wrong, because you adjudicate only at the cap, and every ruling is a ledger entry. Silent discards are forbidden.
- "The fix was small, skip the re-review" is wrong, because unreviewed fixes are how regressions land. Every round ends with a scoped re-review.
- "Reviews slow the loop down" is wrong, because the loop without reviews is unverified churn. Reviews are the loop's brakes and steering.
- "Ledger bookkeeping is overhead" is wrong, because the ledger is what survives compaction. Controllers without one have re-dispatched entire completed task sequences.
- "The implementer spawned its own reviewer, free extra assurance" is wrong, because it is a duplicate seat reviewing the same diff. The task review is the gate. A worker-spawned reviewer is a defect to flag, not rigor.
