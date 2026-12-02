# Validation and False-Positive Filtering

Gates that decide what becomes a report, summarized in original wording from the bountyforge method. Run these gates after hunting, before drafting any report. A finding that fails a gate becomes an open lead with its evidence kept, or a killed lead with written reasons. Never let a gate kill a probe during the hunt, and never let hunting enthusiasm skip a gate before a report.

## The two halves rule

- Answer the trigger question and the impact question separately, in writing, for every candidate finding.

- Treat the trigger half as whether the path fires right now, reachable by the stated attacker, without unusual victim actions.

- Treat the impact half as what a real victim loses, in concrete terms, and how permanent that loss is.

- Promote a candidate to a finding only when both halves are proven, keep it as an open lead when only one half is proven, and kill it when both halves are refuted with evidence.

- Measure impact as victim harm, not attacker profit, and never estimate severity before tracing impact.

## Web and API gate

- Confirm you can exploit the issue right now with a concrete request or test case, written out step by step, including setup, the exact request, the observed result, the real-world consequence, and the time and cost involved.

- Confirm the impact falls on the program's accepted impact list, and kill the finding when the bug class or outcome is explicitly excluded.

- Confirm the root cause lives in an in-scope production asset, and kill the finding when the asset is out of scope, staging only, or a third-party service the target merely uses.

- Confirm the attacker does not need privileged access they cannot realistically obtain, and treat admin-only behavior that works as designed as a kill in almost every program.

- Confirm the issue is not already known or accepted, by searching disclosed reports, repository issues, changelogs, and design documentation for the endpoint and the bug class.

- Confirm the impact goes beyond technically possible, by showing data read, state changed, or an account reached, rather than by showing an error, a reflection, or a success status alone.

- Confirm the bug class is not on the always-rejected list below, unless you can chain it into a demonstrated larger impact.

- Read the draft as a tired triager would, and kill or rework anything that does not read as a real bug on first pass.

## Smart contract gate

- Confirm you can exploit the issue right now with an executable test or fork script that triggers the path and asserts the damage, and kill static observations and unexecuted speculation.

- Confirm the trigger actor is someone the protocol does not intend to perform the action, and kill findings that only a trusted role can trigger while behaving as designed.

- Confirm the impact in protocol-native terms with exact amounts, an accounting desync figure, or a named invariant breach, and kill findings that carry no number and no invariant.

- Confirm the exact deployed contract and chain are in scope, with source matching the deployed bytecode, and kill findings in testnets, unpinned versions, interfaces, libraries, mocks, and test files.

- Confirm the issue is not a duplicate by searching contest history, prior audit reports, changelogs, and known-issue lists for the protocol.

- Confirm the finding is not on the contract always-rejected list below, unless it chains into a larger demonstrated impact.

- Read the draft as a triager who knows the protocol, and kill or rework anything that overclaims beyond the executed proof.

## Always-rejected lists

- Reject self-only cross-site scripting, missing security headers without a demonstrated exploit, verbose errors without data access, and clickjacking without a sensitive framed action, unless chained into a proven larger impact.

- Reject theoretical issues with no working proof, trusted-actor-only issues with no bypass, view-only wrong values with no downstream effect, and documented admin behavior, unless chained into a proven larger impact.

- Reject dust-level profits that break no invariant, and reject market behavior the protocol explicitly accepts, such as sandwiching within documented slippage bounds, unless the profit exceeds those bounds.

- Reject issues that need five or more unusual victim actions, physical access, or a compromised victim account as preconditions, unless the impact and the chain justify a lower severity honestly.

## Deep validation gates for contracts

- Read the code literally rather than trusting documentation, and verify each claimed behavior in the deployed source.

- Trace the full reachability chain from an attacker-callable entry point to the vulnerable code, naming each hop and each check that should stop it.

- Build the threat model by naming the actor, their starting position, their capital needs, and what the protocol intends that actor to do.

- Name the invariant breach precisely, quoting the invariant from the code or the docs and showing how the trace violates it.

- Check protocol intent by reading the design docs and prior audits, and reject a finding only when the docs and the code agree that the behavior is intended.

- Quantify real financial damage with exact amounts and a realistic execution path, including capital, fees, and ordering assumptions.

- Produce a reproducible proof that another person can run, and treat a finding without a runnable proof as a lead rather than a report.

## Red-team triage questions

- Ask whether the exact asset and function are in scope, and whether the bug class is explicitly excluded by policy.

- Ask what the attacker actually needs, including accounts, capital, timing, and victim actions, and what credential or authorization is supposed to exist.

- Ask what the legitimate intended flow looks like, and what unauthorized flow was demonstrated, in concrete steps.

- Ask which security boundary is crossed, and what concrete capability the attacker gains.

- Ask for the strongest reasonable triager rebuttal, and for the specific observation that defeats it, and hold the report when no observation defeats the rebuttal.

- Classify every claim as demonstrated, inferred, or unproven, and check the draft for drift from a demonstrated primitive to an unproven escalation.

## False-positive patterns

- Reject a missing authorization header returning a different status as proof of a bypass, since a different status often means the check worked.

- Reject parameter reflection without execution as proof of script injection, since reflection alone shows no execution context.

- Reject a reflected cross-origin header without credential support as proof of a cross-origin flaw, since credential support is what makes the reflection dangerous.

- Reject a report-only content security policy as proof of a missing policy, since report-only mode is a deployment choice rather than an absence of protection.

- Reject a rate limit bypass that works once but cannot scale, since impact needs repeatability at meaningful volume.

- Reject a finding whose proof needs the victim to paste attacker content, approve an unexpected transaction, or ignore a clear warning, unless the deception is itself the demonstrated flaw.

## Duplicate and severity discipline

- Search disclosed reports by endpoint name and bug class, search repository issues by security label, and read the changelog and known-issue sections before drafting.

- Treat a duplicate as a kill, and record the matching report or issue so the user can see why the finding was dropped.

- Set severity from demonstrated impact and program guidance, not from the bug class name, and downgrade honestly when proof is partial.

- Keep a killed list with reasons, so killed findings are not resurrected without new evidence.
