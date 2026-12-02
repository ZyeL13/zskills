# EVM and Solidity Audit

Checklist for Ethereum and EVM-compatible contract audits, summarized in original wording from the bountyforge method. Read code before forming findings, confirm the deployed version, write invariants first, and prove each finding with an executable test or a precise trace. Static analysis and fuzz tooling is deferred on this VM, so say plainly when a check was manual only.

## Reading order

- Detect the protocol type first, choosing among exchange, lending, staking, bridge, governance, NFT, and oracle consumer, since each type has its own failure modes.

- Read the protocol-type checks below, then drill into the matching bug families, then apply the general checks across the whole codebase.

- Map roles, external functions, upgrade paths, oracle sources, and token dependencies into the trust map before judging individual functions.

- Ignore tests, mocks, libraries, interfaces, and generated files when judging findings, and check whether a suspicious pattern lives in deployed code or only in scaffolding.

## First pass code search

- Search for access control markers and sender checks to find functions that lack authorization, and compare each sensitive function against the role map.

- Search for low-level calls, value transfers, and external calls to find reentrancy surfaces, and check whether state updates happen before or after each external call.

- Search for price, rate, and oracle reads to find pricing logic, and check freshness, source, and manipulation resistance for each feed.

- Search for flash loan entry points and callback handlers to find single-transaction manipulation paths.

- Search for proxy and upgrade markers, delegate calls, and implementation pointers to find upgrade and storage risks.

- Search for accounting markers such as supply, assets, balances, and share conversion to find desync risks, and check each conversion for rounding direction and first-depositor behavior.

- Search for signature, nonce, domain separator, and recovery calls to find replay risks, and check chain binding, nonce use, and deadline handling for each one.

- Search for unchecked blocks and manual math to find arithmetic risks in older code and in precision-sensitive conversions.

## Bug families

- Check reentrancy in single-function, cross-function, cross-contract, and read-only forms, and prove it with a test that changes state or extracts value through a callback.

- Check precision errors from rounding direction, division before multiplication, and decimal mismatches, and quantify the loss or gain per operation plus whether it compounds over repeated calls.

- Check arithmetic errors in unchecked blocks, overflows in older compiler versions, and unsafe casts, and prove impact with a concrete input that produces a wrong balance or supply.

- Check access control gaps such as unprotected initializers, missing role checks, inconsistent modifiers, and sender-based authentication that a contract can spoof, and prove reachability by an unintended actor.

- Check logic errors in state machines, accounting, fee handling, and reward distribution, and name the invariant each error breaks.

- Check unchecked return values from low-level calls, token transfers, and external calls, especially with tokens that return no value or charge fees on transfer.

- Check proxy insecurities such as storage collisions, uninitialized implementations, missing upgrade guards, and upgrade paths that bypass timelocks or governance.

- Check slippage and price impact gaps in swaps, deposits, and withdrawals, and prove impact with a profitable manipulation or an unbounded loss for the user.

- Check unbounded loops and gas-driven denial of service in iterations over user-controlled collections, and prove impact with a state that makes a needed operation exceed the block gas limit.

- Check oracle manipulation through spot prices, short-window averages, stale feeds, and missing round validation, and prove impact with a price move that yields a concrete profit or loss.

## Protocol-type checks

- For exchanges, check the pricing invariant, fee-on-transfer handling, reserve accounting, liquidity locking, and minimum liquidity behavior.

- For lending, check interest model bounds, utilization caps, collateral valuation, liquidation incentives, and bad debt handling.

- For staking and yield, check reward accumulator ordering, deposit and withdrawal sequencing, first-depositor inflation, and donation attacks on share price.

- For bridges, check message replay, domain validation, attester thresholds, rotation gaps, and relayer trust assumptions.

- For governance, check timelock bypass, proposal thresholds, vote manipulation through flash loans, and execution ordering.

- For NFTs and gaming, check mint limits, ownership checks, metadata mutability, royalty handling, and marketplace settlement ordering.

## Deployment configuration layer

- Request or locate the live deployment addresses and configuration values, since source review alone cannot reveal a misconfigured oracle, a wrong decimal setting, or a role held by a hot key.

- Check each oracle and rate provider address for manipulability, freshness, and decimal alignment with the consuming contract.

- Check role holders, ownership status, and admin key arrangements against the project's stated design, and flag any hot key or unrenounced ownership that contradicts the docs.

- Check for shared dependencies such as two vaults using one accountant, and for stale computed values used at deployment time.

- Record every configuration claim with the address and the read you performed, and mark configuration findings as unproven when you could not read live state.

## Integration layer

- Check each real token the protocol holds for rebasing, fee-on-transfer, nonstandard return values, proxy behavior, and decimal differences.

- Check each external contract for hooks that can reenter, for upgradeability that changes behavior, and for read-only reentrancy through view functions that read mutable external state.

- Check newly added adapters, decoders, and tellers with extra care, since fresh integrations are often less reviewed than the core protocol.

## Proof standard

- Write an executable test or fork script for each finding that triggers the path and asserts the damage, and run it only when the toolchain is available.

- Quantify impact in exact token amounts, accounting desync amounts, or invariant breach terms, and name the victim for each leg of a multi-leg attack.

- Reject findings that need only a trusted actor behaving as designed, findings in view functions with no downstream effect, and dust-level profits that break no invariant, unless the issue chains into a larger impact.

- Check duplicates against prior audits, contest history, changelogs, and known-issue lists before drafting.
