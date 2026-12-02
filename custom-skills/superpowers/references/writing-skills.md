# Writing Skills

Use this workflow when creating new skills, editing existing skills, or verifying skills work before deployment.

Writing skills is test-driven development applied to process documentation. You write test cases as pressure scenarios with subagents, watch them fail as baseline behavior, write the skill as documentation, watch the tests pass as agents comply, and refactor by closing loopholes.

Core principle: when you did not watch an agent fail without the skill, you do not know whether the skill teaches the right thing. Understand [test-driven-development.md](test-driven-development.md) before using this workflow. That reference defines the red-green-refactor cycle this workflow adapts to documentation.

## What a skill is

A skill is a reference guide for proven techniques, patterns, or tools. Skills help future agents find and apply effective approaches. Skills are reusable techniques, patterns, tools, and reference guides. Skills are not narratives about how you solved a problem once.

## When to create a skill

Create a skill when the technique was not intuitively obvious to you, when you would reference it again across projects, when the pattern applies broadly rather than to one project, and when others would benefit. Do not create a skill for one-off solutions, for standard practices well documented elsewhere, for project-specific conventions that belong in the project's instruction file, or for mechanical constraints. When something is enforceable with a check or validation, automate it, and save documentation for judgment calls.

## House format

Muse skills live in `~/workspace/custom-skills/<skill-name>/` with two files: `skill.yaml` holding the name, title, description, category, and prompt-inclusion choice, and `SKILL.md` holding the instructions alone, with no frontmatter. The description is one sentence naming the outcome and when to use it. The body is written in the second person, uses `-` bullets, uses `#` once for the title and `##` for sections, and keeps deep material in `references/` subfiles read on demand. The template lives at `/opt/muse/skills/custom-connector-setup/templates/skill/`. Read it before writing a new skill. Never write secrets, keys, tokens, passwords, or wallet material into any skill file.

Skill types are technique, meaning a concrete method with steps to follow, pattern, meaning a way of thinking about problems, and reference, meaning API docs, syntax guides, or tool documentation.

Use separate files for heavy reference material over 100 lines and for reusable tools such as scripts, templates, and utilities. Keep principles, concepts, and code patterns under 50 lines inline. Invoke bundled scripts through their interpreter in the prose, such as `bash scripts/tool.sh`, never by bare path, because some packagers strip executable bits.

## Code examples

One excellent example beats many mediocre ones. Choose the most relevant language for the technique. A good example is complete and runnable, well commented to explain why, taken from a real scenario, shows the pattern clearly, and is ready to adapt rather than a generic template. Do not implement the example in five or more languages, do not create fill-in-the-blank templates, and do not write contrived examples. One great example is enough, because porting is easy.

## The iron law

No skill without a failing test first. This applies to new skills and to edits of existing skills. When you wrote a skill before testing, delete it and start over. Editing a skill without testing is the same violation. There are no exceptions, not for simple additions, not for just adding a section, and not for documentation updates. Do not keep untested changes as a reference, and do not adapt while running tests. Delete means delete.

## Testing skill types

Discipline-enforcing skills, such as rules and requirements, are tested with academic questions about whether the agent understands the rules, pressure scenarios about whether the agent complies under stress, multiple pressures combined such as time plus sunk cost plus exhaustion, and identification of rationalizations with explicit counters added. Success means the agent follows the rule under maximum pressure.

Technique skills, meaning how-to guides, are tested with application scenarios about whether the agent applies the technique correctly, variation scenarios about edge cases, and missing-information tests about gaps in the instructions. Success means the agent successfully applies the technique to a new scenario.

Pattern skills, meaning mental models, are tested with recognition scenarios about when the pattern applies, application scenarios about using the mental model, and counter-examples about when not to apply it. Success means the agent correctly identifies when and how to apply the pattern.

Reference skills, meaning documentation and APIs, are tested with retrieval scenarios about finding the right information, application scenarios about using what was found correctly, and gap testing about whether common use cases are covered. Success means the agent finds and correctly applies the reference information.

## Match the form to the failure

Before writing guidance, classify the baseline failure. The form that bulletproofs one failure type measurably backfires on another.

- When the agent skips or violates a rule under pressure while knowing better, use the prohibition form: a prohibition plus a rationalization table plus a red flags list. Soft guidance such as "prefer" or "consider" is the wrong form.
- When the agent complies but the output has the wrong shape, such as a bloated prompt, a buried verdict, or a restated spec, use a positive recipe or contract: state what the output is, with its parts in order. A prohibition list is the wrong form.
- When the agent omits a required element from something it already produces, use a structural form: a required field or slot in the template it fills in. Prose reminders near the template are the wrong form.
- When behavior should depend on a condition, use a conditional keyed to an observable predicate, such as "when the brief exists, reference it". An unconditional rule plus exemption clauses is the wrong form.

Prohibitions backfire on shaping problems. Under a competing incentive such as making a prompt self-contained, agents negotiate with "do not X". In head-to-head wording tests on dispatch-prompt guidance, the prohibition wording produced clearly more of the unwanted content than the recipe wording, and trended worse than even the no-guidance control. Micro-test your own case rather than assuming, but never reach for the prohibition by default. A recipe leaves nothing to negotiate: the output matches the stated shape or it does not.

Rules for whichever form you pick: no nuance clauses, because "do not X unless it matters" reopens the negotiation, and appending a single nuance clause to a winning recipe degraded it from consistent to noisy in the same wording tests. Express a real exception as its own conditional on an observable predicate. Exemption clauses do not scope, because "this limit does not apply to code blocks" still suppresses code blocks. When part of the output must be exempt, restructure so the rule cannot reach it.

## Bulletproofing against rationalization

When the baseline failure is a discipline failure, close loopholes explicitly. Add the spirit-versus-letter line: violating the letter of the rule is violating the spirit of the rule. Build a rationalization table from the exact excuses agents used in testing, each paired with the reality. Add a red flags list of thoughts that mean the agent should stop and follow the process. Base every entry on observed behavior from the baseline runs, not on hypothetical excuses.

## Red-green-refactor for skills

Red: write the failing test as a baseline. Run pressure scenarios with a subagent without the skill. Document the exact behavior: what choices it made, what rationalizations it used verbatim, and which pressures triggered violations. This is watching the test fail. You must see what agents naturally do before writing the skill.

Green: write the minimal skill. Write the skill to address those specific rationalizations. Do not add extra content for hypothetical cases. Run the same scenarios with the skill. The agent should now comply.

Refactor: close loopholes. When the agent finds a new rationalization, add an explicit counter. Re-test until bulletproof.

Micro-test wording before full scenarios. Full pressure-scenario runs are the final gate, but they are slow and expensive per iteration. Verify the wording itself first with micro-tests: one fresh-context sample per call, meaning a raw API call or a single-shot subagent, with the system prompt set to the realistic context the guidance will live in, meaning the full skill or prompt template rather than the guidance in isolation, and a user message that tempts the failure. Always include a no-guidance control, because when the control does not exhibit the failure there is nothing to fix, so stop and do not author the guidance. Use five or more reps per variant, because single samples lie. Manually read every flagged match, because template echoes and quoted counter-examples masquerade as hits, and automated counts alone overstate both failure and success. Treat variance as a metric: when guidance lands, reps converge on the same shape, and five different interpretations across five reps means the wording is not binding, so tighten the form before adding words. Micro-tests verify wording. They do not replace pressure scenarios for discipline skills.

## Anti-patterns

- A narrative example, such as "In session 2025-10-03, we found empty projectDir caused...", is too specific and not reusable.
- Multi-language dilution, with the same example in several languages, gives mediocre quality and a maintenance burden.
- Code in flowcharts cannot be copied and pasted and is hard to read.
- Generic labels such as helper1, helper2, step3, and pattern4 carry no meaning. Labels should have semantic meaning.

## Stop before moving to the next skill

After writing any skill, stop and complete the deployment process. Do not create multiple skills in batch without testing each, do not move to the next skill before the current one is verified, and do not skip testing because batching is more efficient. Deploying untested skills is deploying untested code.

## Skill creation checklist

Create a todo for each checklist item.

Red phase, write the failing test:

- Create pressure scenarios, with three or more combined pressures for discipline skills.
- Run the scenarios without the skill and document baseline behavior verbatim.
- Identify patterns in rationalizations and failures.

Green phase, write the minimal skill:

- The name uses only lowercase letters, numbers, and underscores, and matches the folder name.
- `skill.yaml` carries the name, title, one-sentence description, category, and prompt-inclusion choice, with the description naming the outcome and when to use it.
- The description is written for discovery, with specific triggers and symptoms.
- Keywords appear throughout for search, including errors, symptoms, and tools.
- The overview states a clear core principle.
- The skill addresses the specific baseline failures identified in red.
- The guidance form matches the failure type, per the form-matching section above.
- For behavior-shaping guidance, wording is micro-tested against a no-guidance control with five or more reps, with every flagged match read manually. This does not apply to pure reference skills.
- Code is inline or linked to a separate file.
- One excellent example is included, not multi-language.
- Scenarios run with the skill verify that agents now comply.

Refactor phase, close loopholes:

- New rationalizations from testing are identified.
- Explicit counters are added for discipline skills.
- A rationalization table is built from all test iterations.
- A red flags list is created.
- Re-testing continues until bulletproof.

Quality checks:

- A small flowchart appears only when the decision is non-obvious.
- A quick reference is included.
- A common mistakes section is included.
- No narrative storytelling is present.
- Supporting files exist only for tools or heavy reference.

Deployment:

- The skill is committed to git when the skills directory is versioned.
- Contributing back upstream is considered only when the skill is broadly useful and the user agrees.
