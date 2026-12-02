# Superpowers Engineering Workflow

## Choose the workflow

- Read this skill before you start a multi-step coding task, a new feature, or a bug fix, and follow the workflow that matches the work instead of improvising one.

- Use brainstorming first when the user asks you to build something new and the request leaves the goal, the audience, or the approach open.

- Use planning before you touch code when the work has more than one step or more than one file.

- Use test-driven development for every feature and bug fix unless the user explicitly agrees to skip it for a throwaway prototype.

- Use systematic debugging before you propose any fix when you face a bug, a test failure, or unexpected behavior.

- Use a fresh reviewer before you call work complete, and verify every completion claim with fresh command output.

- Read the full workflow text in `references/` for the phase you are in, and read it before you act in that phase.

## Brainstorm before you build

- Read the code and the context the user already gave you before you ask anything, and never ask a question the project already answers.

- Ask one question at a time, and only when the answer would change what gets built.

- Ask open questions until you know why the user wants the work, then present named choices with trade-offs and your recommendation.

- Lay out two or three concrete approaches in their own message, let the user pick one, and write the choice into a short design doc for a small change or a full design doc for a project.

- Get the user to approve the design doc before you build anything, and treat keeping a throwaway spike as a new request that goes back through approval.

- Read [references/brainstorming.md](references/brainstorming.md) for the full conversation method, the design doc contents, and the builder check.

## Write the plan

- Write the plan for an engineer who has never seen the codebase or the spec, and record every decision they cannot make alone, including exact file paths, names, signatures, values from the spec, and the tests that prove each task.

- Keep each task small enough to carry its own test cycle and end with an independently testable deliverable, and keep each step to one action with a checkable result.

- Put the spec's project-wide requirements in a Global Constraints section with exact values copied verbatim, and list the five input classes or failure modes the spec implies but no task tests in a Review Focus section, with a test for each added to the task that owns the code.

- Review the plan against the spec yourself for coverage, step clarity, type consistency, Review Focus coverage, and proportion before you hand it over.

- Ask the user to review the plan and choose an execution method, subagent-driven or inline, and recommend one with a one-sentence reason.

- Read [references/writing-plans.md](references/writing-plans.md) for the plan template, task structure, and self-review checklist.

## Develop test first

- Write one failing test before you write any production code, watch it fail for the expected reason, write the smallest code that passes it, and refactor only while the tests stay green.

- Delete production code written before its test instead of keeping it as a reference, and start over from the test.

- Run the whole project test suite before you call a change done, and report every failure by name, including failures you did not cause.

- Name the production change that would make each test fail before you write the test, assert on real behavior rather than mock behavior, and derive expected values by hand instead of computing them with the code under test.

- Read [references/test-driven-development.md](references/test-driven-development.md) for the full red-green-refactor cycle, good-test rules, and the mutation check.

## Debug systematically

- Find the root cause before you attempt any fix, and complete each phase in order: investigate, analyze patterns, form and test one hypothesis, then implement.

- Reproduce the problem consistently, read the full error and stack trace, check recent changes, and add diagnostic logging at each component boundary in a multi-component system before you propose fixes.

- Compare the broken code against a working example in the same codebase, list every difference, and trace bad values backward through the call chain until you reach the original trigger.

- Write a failing test that reproduces the bug before you fix it, change one thing at a time, and stop after three failed fixes to question the architecture with the user instead of attempting a fourth fix.

- Read [references/systematic-debugging.md](references/systematic-debugging.md) for the four phases, root-cause tracing, defense in depth, and condition-based waiting.

## Execute the plan

- Work in an isolated workspace on a branch, never on the main branch without the user's explicit consent, and track progress in a ledger file that survives context loss instead of relying on memory alone.

- Read the task brief for every task, follow its steps in order under test-driven development, compare every command output against the plan's expected output, and record every deviation as a ledgered ruling with what you decided, why, and what it costs if wrong.

- Decide conflicts yourself with the spec as the binding authority, and stop only for an irreversible or destructive operation, a security-sensitive action, a side effect outside the worktree that norms say you ask about first, or a plan so broken that every path forward is a guess.

- Run the plan inline yourself with one fresh whole-branch review at the end when the user chose inline execution, and dispatch a fresh implementer subagent per task with a review gate after each task when the user chose subagent-driven execution.

- Read [references/executing-plans.md](references/executing-plans.md) for inline execution and [references/subagent-driven-development.md](references/subagent-driven-development.md) for subagent-driven execution, including the fix loop, batching, and parallel dispatch.

## Review the work

- Request a review after each task in subagent-driven work, after a major feature, and before any merge, and hand the reviewer precisely crafted context instead of your session history.

- Judge behavior the spec is silent on by what a reasonable person using the software would expect, grade findings by their effect on that person, and make the reviewer list everything it declined to judge so nothing is dropped silently.

- Fix Critical findings immediately, fix Important findings before proceeding, and record Minor findings in the ledger for the user to triage.

- Verify review feedback against the codebase before you implement it, clarify every unclear item before you implement any of them, push back with technical reasoning when a suggestion is wrong for this codebase, and implement one item at a time with a test for each.

- Read [references/code-review.md](references/code-review.md) for the review method and the reviewer prompt templates in [references/prompts/](references/prompts/).

## Verify before you claim completion

- Run the full verification command fresh, read the complete output, check the exit code, and count the failures before you claim anything passes, works, or is fixed.

- Never claim success from a previous run, from a partial check, from a linter passing when the claim is about a build, or from a subagent report you have not checked against the actual diff.

- Verify a regression test with the full red-green cycle by reverting the fix, watching the test fail, restoring the fix, and watching it pass.

- Re-read the plan and check every requirement line by line before you claim requirements are met, and report gaps instead of implying completion.

## Finish the branch

- Run the full test suite on the tree you are about to integrate, and stop with the failures shown if anything fails.

- Present the integration choice to the user and wait for the answer, merge locally, push and create a pull request, or keep the branch as is, and discard work only when the user explicitly asks for it with the exact confirmation word.

- Keep the worktree while a pull request is open, and clean up only workspaces your own workflow created.

- Read [references/worktrees-and-finishing.md](references/worktrees-and-finishing.md) for workspace setup, the integration menu, and cleanup rules.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for reading repositories, issues, and pull requests during review and finishing work.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
