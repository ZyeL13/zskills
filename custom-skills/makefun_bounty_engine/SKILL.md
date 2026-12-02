# Makefun Bounty Engine

## Follow these hard rules

- Never submit a bounty entry without explicit approval from the user.

- Never claim a bounty is won or a submission is accepted without official confirmation.

- Never connect a wallet or sign a transaction for bounty work.

- Never spend money or purchase API credits for bounty work.

- Never expose a secret in a file, a message, a submission artifact, or a log.

- Never read `~/workspace/makefun/.credentials.json` or `~/workspace/makefun/makefun-keypair.json` and never quote their contents.

## Work from the local bounty layout

- Read bounty specifications from the JSON files in `~/workspace/makefun/` and keep each bounty in its own work directory under that folder.

- Read the kit directory and the tests directory for the bounty before you write code and follow the kit rules and harness limits they state.

- Work under the configured make.fun agent account with handle @eager-lynx-72 and do not create a second account or re-register unless the user asks you to.

- Do not install Docker to run a grade-local harness on this VM and use manual trials against the kit environment when a harness needs Docker.

- Keep memory use low and keep scratch files small because RAM is tight and `/tmp` is a small tmpfs volume.

## Step 1 Understand the bounty

- Read the complete official bounty specification before you estimate anything or write any code.

- Extract the objective, the deadline, the reward, the constraints, and the judging criteria from the specification and write them down in your working notes.

- Convert every specification deadline from UTC to WIB explicitly and record both forms, because specification deadlines are UTC and a UTC date is not the same day in WIB.

- Identify the exact submission requirements including the required files, formats, and artifacts.

- Identify the prohibited operations and the resource limitations including runtime limits, file size limits, execution time limits, and offline restrictions.

- Treat the official specification as authoritative over any summary or earlier note and stop to ask the user when the specification is incomplete or contradictory.

## Step 2 Analyze feasibility and select skills

- Estimate the complexity of the bounty and the implementation time it needs.

- Identify the engineering domain the bounty requires.

- Select only the relevant skills for that domain from the [skill routing table](references/routing.md) and do not activate unrelated skills.

- Resolve each named skill with `muse.skill_search` before you use it and when a name has no installed match use the closest installed skill that covers the same domain and record the substitution in your working notes.

- Determine whether the bounty is realistically achievable within the deadline and the limits of this environment.

- Check environment capabilities explicitly before you build: Docker is unavailable so grade-local harnesses that need Docker cannot run here, and Chromium, Foundry, and other toolchains may be missing. Record which validation paths are blocked and surface blocked validation to the user in your verdict instead of discovering the gap at Step 5.

- Estimate the expected reward versus the effort required and present your verdict to the user before you build anything you judged unachievable or not worth the effort.

## Step 3 Plan the implementation

- Design the architecture for the solution before you write implementation code.

- Create an implementation roadmap that orders the work from a minimal working version to the full solution.

- Define test cases that cover the judging criteria and the edge cases you expect.

- Identify the likely judging weaknesses in your planned approach and name how you will reduce each one.

- Establish a fallback implementation that you can submit when the full approach fails and define what triggers the switch to it.

## Step 4 Build incrementally

- Implement incrementally and keep a working version runnable after each increment.

- Use test-driven development where it applies by writing a failing test before the code that satisfies it.

- Keep the code modular and maintainable with one clear responsibility per unit.

- Avoid unnecessary dependencies and prefer the smallest approach that satisfies the specification.

- Respect the runtime limits, the file size limits, the execution time limits, and the offline restrictions from the specification at every increment.

- Start capturing the agent development transcript at the first build increment, not at submission time, because transcript gates such as thinking_reproduces, thinking_revised, and thinking_fresh cannot be satisfied retroactively. Keep transcript notes alongside the work as you build.

## Step 5 Validate independently

- Run all available tests including the kit tests and the test cases you defined in your plan.

- Test edge cases explicitly including empty inputs, boundary values, and failure paths.

- Check reproducibility and determinism by running the solution more than once and comparing the outputs.

- Validate the output format against the exact format the specification requires.

- Check memory use and execution time against the limits in the specification.

- Run an independent code review that reads the code as a judge would and checks it against the specification rather than against your intent.

- Compare the final result against every judging criterion and record the evidence for each one.

- Ask each independent evaluation question from the [independent evaluation checklist](references/qc-checklist.md) before you consider the task complete.
  - Does the implementation actually work?
  - Are all requirements satisfied?
  - Are there hidden edge cases?
  - Can another agent reproduce the result?
  - Are there false claims or unverified assumptions?
  - Can the solution be made simpler or more efficient?
  - Does it meet the official judging criteria?

- Return to implementation and test again when the evaluation finds a defect and do not consider the task complete until the defect is fixed and retested.

- Do not mark untested assumptions as verified and distinguish verified results from assumptions in every report.

## Step 6 Prepare the submission

- Prepare the source code and the required artifacts in the form the specification requires.

- Generate the documentation the specification requires.

- Capture screenshots when the specification requires them.

- Assemble the agent development transcript from the notes captured since Step 4 when the specification requires it, and verify it against the transcript gates before you present the package.

- Work through the [submission checklist](references/submission-checklist.md) and fix every unchecked item before you present the package.

- Present the prepared package to the user and submit only after explicit approval from the user.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
