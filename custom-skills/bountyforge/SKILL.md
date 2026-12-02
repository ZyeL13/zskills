# BountyForge Bug Bounty and Audit Method

Use this skill to run a disciplined bug bounty hunt or smart contract audit on a target you are allowed to test. Work through scope, mapping, hypothesis testing, validation, and reporting in that order. Keep every claim tied to evidence you actually observed.

Adapted in original wording from the Gabson0x bountyforge repository at commit 068399d6309b58d413daeb5b14ac691301302373, version 4.1.1. That repository carries no license, so this skill summarizes its method in new prose and copies no passage verbatim. Standard methodology names, vulnerability class names, and short tool names are retained as factual terms.

## Stay inside the authorized scope

- Test only targets the user is authorized to test, meaning an explicit bounty program scope, a written engagement, a local lab, or a CTF environment.

- Read the program rules before you probe anything, and record the in-scope assets, the excluded asset and bug classes, the safe harbor terms, and any testing limits such as rate limits or forbidden techniques.

- Stop probing a surface the moment you learn it is out of scope, and never treat a finding on an out-of-scope asset as reportable without asking the user first.

- Use only test accounts created for the engagement, and never use real user data, real credentials, or another person's account to demonstrate impact.

- Prove impact with the smallest demonstration that shows the harm, and stop before exfiltrating data, modifying other users' state, or degrading the service.

- Never submit a bounty report, contact a vendor, spend funds, sign a transaction, or connect a wallet on the user's behalf without explicit approval for that specific action.

- Never write secrets, keys, tokens, passwords, or wallet material into a skill file, a report draft, or a log you keep.

## Map the target before testing

- Build a trust map before you send a single probe, listing who trusts whom across identities, inputs, stored state, and connected services.

- Read the methodology reference for the full hunt loop and the five working maps, and keep those maps current as each test teaches you something new.

- Identify the protocol or application type early, since lending, exchange, bridge, staking, governance, and NFT systems fail in different places.

- Check disclosed reports and changelogs for the program before hunting, so you do not spend the session rediscovering known or accepted behavior.

- Read `references/methodology.md` for the hunt loop and `references/recon.md` for the recon pipeline.

## Run the hunt loop

- Generate one hypothesis per trust boundary by asking what breaks if that trust is misplaced, and name the exact violation in each hypothesis.

- Rank hypotheses by how much a test teaches you whether it succeeds or fails, favoring identity and authorization boundaries, high-impact outcomes, cheap tests, untested surfaces, and leads that could chain with others.

- Test with the smallest change that can confirm or deny the hypothesis, changing one variable at a time and comparing the result against a clean baseline request.

- Treat every response as information about the system model, and update the maps and generate fresh hypotheses after each test instead of discarding failed probes silently.

- Work one bug class at a time and rotate surfaces on a timer when a line of testing stops producing signal, rather than sinking a whole session into one parameter.

- Combine confirmed primitives into chains, since a read primitive plus a write primitive or an open redirect plus a weak OAuth flow can turn two small issues into one serious finding.

- Read `references/web-vuln-classes.md` for the web and API class checklist and `references/recon.md` for asset discovery and leak hunting.

## Audit smart contracts

- Start from the deployed code and its configuration, not from documentation alone, and confirm which source version matches the deployed bytecode before judging a finding.

- Write down the protocol invariants first, covering solvency, supply, permissions, pricing, and accounting, and name the invariant each candidate finding would break plus the value at risk.

- Check deployment configuration with the same care as source code, since oracle addresses, decimal settings, role holders, and shared dependencies are a common source of serious issues on otherwise audited code.

- Check the integration layer, meaning the real tokens, oracles, and external contracts the target talks to, because token quirks and manipulable price feeds break assumptions that look safe in isolation.

- Read `references/evm-audit.md` for EVM and Solidity checks and `references/solana-audit.md` for Solana and Anchor checks.

## Plan fuzz testing

- Use invariant fuzzing to test the state machine against realistic sequences of calls, not to replace reading the code, and define the properties before generating any harness.

- Select entry points by reachability and value at risk, excluding tests, mocks, libraries, and view-only helpers unless a view function feeds a downstream decision.

- Design handlers that cover normal flows, boundary values, near-zero and maximum amounts, and privileged actions, and track ghost state and snapshots so properties can compare expected and actual accounting.

- Treat every fuzzer failure as a lead that still needs a minimized reproduction and an impact trace, not as a finished finding.

- Read `references/fuzz-testing.md` for the full workflow and `references/deferred-tooling.md` before promising any fuzz run, since the fuzz toolchain is not installed on this VM.

## Validate before reporting

- Answer the trigger question and the impact question separately for every candidate finding, and keep a finding that proves only one half as an open lead rather than promoting it to a report.

- Run the full validation gates in `references/validation.md` before drafting any report, including scope, policy, preconditions, actor, intended flow, demonstrated flow, boundary crossed, concrete impact, the strongest triager rebuttal, and the evidence that defeats it.

- Label every claim in a draft as demonstrated, inferred, or unproven, and never let a demonstrated primitive drift into an unclaimed escalation such as a host escape or a full drain you did not reproduce.

- Kill a finding with written evidence when the trigger cannot fire, the impact is only theoretical, the actor is trusted and behaving as designed, or the issue is a known duplicate.

- Check duplicates against disclosed reports, prior audits, issue trackers, and changelogs before drafting, and record what you searched.

## Write the report

- Draft reports in the defensive-proof structure in `references/reporting.md`, leading with scope and engagement context, then summary, intended versus demonstrated flow, root cause, reproduction steps, proof, impact, and a concrete fix.

- Keep the draft under 600 words where the platform allows it, use present tense, state only what you proved, and include copy-pasteable reproduction steps with exact requests or test commands.

- Score severity from demonstrated impact with the CVSS 3.1 guide in `references/reporting.md`, justifying each metric in one line, and never inflate a score beyond what the evidence shows.

- Adapt the draft to the target platform only after the generic draft passes validation, using the platform notes in `references/reporting.md`.

- Present the draft to the user for review and approval, and never submit it yourself.

## Know the limits of this skill

- Treat the fuzzing, static analysis, and active scanning toolchains as deferred dependencies, and say plainly when a step needs a tool that is not installed instead of pretending the check ran.

- Read `references/deferred-tooling.md` for the verified install status of each tool on this VM and for what each tool would add once installed.

- Leave out the source repository's payload-first hunting doctrine, persona modes, anti-attribution tooling, out-of-band infrastructure, exploit generation, paid scanning service, and hosted sandbox offering, since none of those fit authorized, evidence-first work on this VM.

- Cover EVM and Solana contracts in depth, and treat Move, TON, Cosmos, Near, and Cardano as out of scope for this skill unless the user asks for a separate adaptation.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for reading public target repositories, issues, and prior audit reports.

- [Alchemy](~/workspace/custom-connectors/custom.alchemy/CONNECTOR.md) for read-only chain data and call simulation on BSC when checking deployed contract state.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
