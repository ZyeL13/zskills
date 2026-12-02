# Fuzz Testing and Invariant Testing

Workflow for stateful invariant fuzzing of smart contracts, summarized in original wording from the bountyforge fuzz method. Fuzzing tests the state machine against long sequences of calls. It finds accounting breaks, rounding exploits, and state transitions that reading alone misses. The fuzz toolchain is not installed on this VM, so treat every run step below as deferred until the user approves installing the tools. You can still write the property list, select entry points, and design handlers without running anything.

## Decide whether fuzzing fits

- Use invariant fuzzing when the target has meaningful mutable state, such as vault shares, balances, allowances, positions, or reward accumulators.

- Skip fuzzing for purely view-only code, for single-call checks better served by a unit test, and for targets whose setup you cannot reproduce locally.

- Reuse the project's existing deployment and test setup wherever it exists, and never invent a deployment flow that contradicts the repository's own tests.

- Keep the fuzz suite isolated in its own test folder and keep generated metadata in its own folder, so the suite never mixes with the project's shipped code.

## Verify tooling before promising a run

- Check for the Foundry compiler and test runner, and stop with a plain blocker report when it is missing, since compilation and smoke testing depend on it.

- Check for the Medusa fuzzer and the Echidna fuzzer, and report exactly which one is missing rather than claiming a campaign ran.

- Read `deferred-tooling.md` for the verified install status of each tool on this VM, and never install a toolchain without the user's explicit approval.

- Compile the project first and confirm a clean build before generating any harness, since harness generation on a broken build wastes the whole run.

## Understand the protocol first

- Read the project documentation, prior audit notes, and existing tests, and write a short protocol summary covering the actors, the assets, the core flows, and the value at risk.

- List the invariants before writing any harness code, covering solvency, supply conservation, share price behavior, permission boundaries, and accounting round trips.

- Note any upgradeable contracts, proxies, and signature-dependent setup, since those change how the harness must deploy and initialize the target.

- Record setup decisions and open questions in the metadata folder, and resolve every open question before generating handlers.

## Select entry points

- Prefer public and external state-changing functions that an ordinary user or an attacker can reach, and prioritize functions that move funds, change shares, or alter permissions.

- Exclude test helpers, mocks, libraries, and view-only functions by default, and include a view function only when its output feeds a downstream state decision.

- Include privileged functions carefully, with separate handlers that model the privileged actor, so the fuzzer can test ordering between admin and user actions without conflating the actors.

- Classify functions into tiers by reachability and value at risk, and cover the top tier fully before expanding to lower tiers.

- Estimate the cost of the campaign in time and compute before running, and agree the budget with the user when the campaign is large.

## Design handlers

- Write one handler per selected function, translating fuzzer-chosen inputs into a call with the right actor, amounts, and preconditions.

- Clamp inputs to realistic ranges for most handlers, keeping amounts within deployed balances and deadlines within plausible windows, so the fuzzer spends its budget on reachable states.

- Add unclamped handlers for a small set of functions where raw input ranges matter, such as arithmetic edge cases, and keep those handlers separate so their failures stay interpretable.

- Add boundary handlers for near-zero values, full balances, maximum values, and type boundaries, since accounting breaks cluster at the edges.

- Add donation-style handlers that send funds or tokens directly to the target outside the normal flows, since direct transfers break share and accounting assumptions.

- Add admin handlers that model privileged actions such as pausing, fee changes, and upgrades, so the fuzzer can interleave them with user flows.

- Use a dispatcher for secondary-tier functions when the suite grows large, keeping the main handler set focused on the highest-value functions.

## Write properties

- Name each property after the invariant it checks, and write the property so a failure names the invariant, the call sequence, and the observed values.

- Cover conservation properties first, such as total assets equaling the sum of valued balances, and supply never exceeding the sum of individual balances.

- Cover round-trip properties, such as deposit followed by withdraw returning no profit beyond documented fees, and repeated small operations never compounding into a gain.

- Cover monotonicity properties, such as share price behaving as documented across deposits, withdrawals, and loss events.

- Cover permission properties, such as state changes by unauthorized actors never succeeding, and privileged actions never reachable from an ordinary account.

- Cover rounding properties, such as each conversion rounding in the documented direction and never favoring the caller at the protocol's expense.

## Track ghost state and snapshots

- Define ghost variables that mirror the expected accounting independently of the target, such as expected total deposits, expected shares, and expected fees.

- Update ghost variables inside each handler at the same point the real state changes, so the ghost and the target stay comparable after every call.

- Snapshot relevant state before and after each call sequence, including balances, shares, allowances, and oracle values, so a property can compare before and after values.

- Keep assertion helpers small and shared, with one helper per recurring comparison, so property failures produce readable output.

## Run the campaign

- Smoke test the harness with a short run first, confirming that handlers execute, properties evaluate, and the setup deploys without errors.

- Run the full campaign with the agreed fuzzer and budget, and keep the run logs with the suite so failures can be replayed.

- Triage failures in order of value at risk, minimizing each failing sequence to the shortest call list that still breaks the property.

- Reproduce each minimized failure as a standalone test before calling it a finding, and run it against a fork of live state when the bug depends on deployed configuration.

- Treat a campaign with no failures as evidence about the tested properties only, and report which properties, handlers, and call counts the campaign covered.

## Report fuzz results

- Write a short campaign report covering the properties tested, the handlers used, the coverage achieved, each reproduced failure with its minimized sequence, and the properties that held.

- Promote a reproduced failure to the validation gates in `validation.md`, and never promote a raw fuzzer crash without minimization and an impact trace.

- Keep the suite and its metadata with the project so the user or a reviewer can rerun the campaign after a fix.
