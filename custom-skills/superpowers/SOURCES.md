# Sources and Adaptation Notes

## Source

- Repository: obra/superpowers, https://github.com/obra/superpowers
- Commit: 22f0b463e7a5e579904dd6211a520321035526f7 (Release v7.0.2)
- License: MIT, Copyright (c) 2025 Jesse Vincent. Full license text below.
- Adaptation date: 2026-11-15
- Adapted by: Muse subagent, workstream 1 of the MUSE BOUNTY ENGINEERING mission, Phase 2, approved by zyel 2026-11-15.
- Scope used: the source repo's `skills/` directory only. Nothing was re-cloned. The source clone was read only and was not modified.

## What was adapted

All 15 source skills in `skills/` were reviewed. 13 were adapted into this one skill. The table below names each source skill, where it landed, and what changed.

- `brainstorming` became `references/brainstorming.md`, with the core rules condensed into `SKILL.md`. The visual companion server flow was replaced with text sketches plus Muse artifacts or widgets. The builder check prompt became `references/prompts/builder-check-prompt.md`.
- `writing-plans` became `references/writing-plans.md`, with the core rules condensed into `SKILL.md`. Plan and spec paths kept the source defaults. Execution handoff wording kept, with references rewritten to this skill's files.
- `test-driven-development` became `references/test-driven-development.md`, with the core cycle condensed into `SKILL.md`. Its companion `writing-good-tests.md` was folded into the same file.
- `systematic-debugging` became `references/systematic-debugging.md`, with the core phases condensed into `SKILL.md`. Its companions `root-cause-tracing.md`, `defense-in-depth.md`, and `condition-based-waiting.md` were folded into the same file. The test-pollution bisection technique is described as a generic loop. The secret-logging example was rewritten to log set or unset only, never values.
- `executing-plans` became `references/executing-plans.md`.
- `subagent-driven-development` became `references/subagent-driven-development.md`. Its seven `references/` files (preflight, resuming, batching, handling-reports, cannot-verify, fix-loop, final-review) were folded into the same file. Its three prompt templates became `references/prompts/implementer-prompt.md`, `references/prompts/task-reviewer-prompt.md`, and `references/prompts/re-review-prompt.md`.
- `dispatching-parallel-agents` was folded into `references/subagent-driven-development.md` as the parallel dispatch section, since it is a dispatch pattern for the same workflow.
- `requesting-code-review` and `receiving-code-review` became `references/code-review.md`, with the reviewer template at `references/prompts/code-reviewer.md`. The "never say thanks" absolutism was softened to stating the fix instead of performing agreement. The substance (verify before implementing, clarify unclear items first, push back technically) is unchanged.
- `verification-before-completion` was folded into `SKILL.md` as a core section, since it is short and applies to every workflow.
- `using-git-worktrees` and `finishing-a-development-branch` became `references/worktrees-and-finishing.md`.
- `writing-skills` became `references/writing-skills.md`, rewritten for the Muse house format (`skill.yaml` plus frontmatter-free `SKILL.md` under `~/workspace/custom-skills/`). Anthropic and Claude Code specific mechanics were dropped. See the skipped list below.
- `using-superpowers` was adapted only in part. Its benign core (check for a relevant skill before starting work, process skills before implementation skills) became the routing section in `SKILL.md`. Its coercive bootstrap language ("MUST invoke", "not negotiable", "you do not have a choice") was stripped, because it claims authority over agent behavior and conflicts with Muse skill discovery. Its seven harness tool-mapping references were skipped as inapplicable.

## What was skipped and why

- `diagnosing-superpowers` (whole skill, including `prompts/`, `references/`, and `templates/`): harness transcript forensics for superpowers itself, built around other harnesses' session files on disk, plus a GitHub issue flow for reporting bugs upstream. Neither exists on Muse. Skipped entirely.
- `hooks/`: Muse has no hooks. Skipped per task scope, not inspected for reuse.
- All plugin manifests (`.claude-plugin`, `.codex-plugin`, `.cursor-plugin`, `.devin-plugin`, `.hermes-plugin`, `.kimi-plugin`, `.muse-plugin`, `.antigravity-plugin`, `.agents`, `.opencode`, `.pi`), `index.js`, `package.json`, and top-level `scripts/`: plugin packaging and release tooling. Skipped per task scope.
- `using-superpowers/references/` (7 harness tool maps for Claude Code, Codex, Pi, Antigravity, Hermes, Muse, Gemini): other harnesses' tool vocabularies. Skipped. Muse terms are used throughout instead.
- `brainstorming/scripts/` (`server.cjs`, `start-server.sh`, `stop-server.sh`, `helper.js`, `frame-template.html`) and `brainstorming/visual-companion.md`: a local HTTP server plus browser tab companion. Not transferable to Muse, starts a persistent listener, and was never executed. Skipped. The underlying idea (show mockups when seeing beats reading) is kept in text-sketch and artifact form.
- `writing-skills/references/` (`anthropic-best-practices.md`, `discovery.md`, `bulletproofing.md`, `flowcharts.md`, `persuasion-principles.md`, `testing-skills-with-subagents.md`, `CLAUDE_MD_TESTING.md`, `graphviz-conventions.dot`): Claude Code and Anthropic authoring mechanics (YAML frontmatter, agentskills.io spec, CLAUDE.md testing, Graphviz rendering). The durable method (TDD for skills, form matching, bulletproofing, micro-testing) was rewritten into `references/writing-skills.md` in house terms. The rest was skipped.
- `writing-skills/render-graphs.js`: Graphviz diagram renderer for skill flowcharts. Not needed. Skipped, not executed.
- `systematic-debugging/find-polluter.sh`: inspected and found clean (runs one test file at a time and checks for a pollution artifact), but it hardcodes `npm test`, so it is Node-only. Skipped as a script. The bisection technique is described generically in `references/systematic-debugging.md` so it works with any test runner.
- `systematic-debugging/condition-based-waiting-example.ts`: a TypeScript example file. The pattern is described in `references/systematic-debugging.md`. The file itself was not copied.
- `diagnosing-superpowers` templates and prompts: see the first skipped item above.

## Scripts copied

Six bash scripts were copied into `scripts/`, each read in full before copying. None contain network calls, credential handling, exfiltration, phone-home behavior, or persistence beyond the plan workspace artifacts they document. None were executed except in the fixture test described below, after inspection.

- `scripts/task-brief`: extracts one task's text from a plan into a brief file. Verbatim apart from an attribution header comment.
- `scripts/sdd-workspace`: resolves and creates the per-plan git-ignored workspace directory. Verbatim apart from an attribution header comment.
- `scripts/sdd-repo`: prints the working tree top level, with guards. Verbatim apart from an attribution header comment.
- `scripts/review-package`: writes a commit list, stat summary, and diff to a review file. Verbatim apart from an attribution header comment.
- `scripts/task-start`: extracts a brief and records BASE in one call. One path line changed: the scripts now live in a single directory, so the reference to the sibling `subagent-driven-development/scripts` directory became the script's own directory. Header comment adjusted to match. No behavior change.
- `scripts/task-done`: runs a task's test command and appends the ledger line only when it passes. Same single path-line change as `task-start`. No behavior change.

Verification: all six scripts passed `bash -n`, and were run on 2026-11-15 against a throwaway git repo in `/tmp` with a two-task plan. Workspace creation, brief extraction with correct task boundaries, review package generation, `task-start` output, `task-done` recording on a passing command, `task-done` recording nothing on a failing command, and git-ignored workspace status all behaved as documented. The fixture was deleted after the test. The scripts have not been run against a real project plan yet.

## Rewrites applied throughout

- `claude` CLI steps, slash-commands, hooks, MCP config, and `allowed-tools` frontmatter: none exist on Muse, so all such references were rewritten into generic agent-tool terms (file tools, shell, subagents) or dropped when they had no Muse equivalent.
- `superpowers:<skill>` invocations were rewritten as links to this skill's `references/` files.
- "Human partner" was rewritten as "the user", per house style.
- Model selection guidance was kept as capability-tier advice that applies only where the platform exposes a tier choice. Prompt templates carry no model parameter, since Muse dispatch has none to fill.
- No content claiming to override system or developer instructions, SOUL.md, or security policy was carried over. No credential handling, exfiltration, or persistence mechanisms were carried over. No secrets, keys, tokens, passwords, or wallet material appear in any file in this skill.

## License (MIT, from the source repository)

```
MIT License

Copyright (c) 2025 Jesse Vincent

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
