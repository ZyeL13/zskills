# Solana and Anchor Audit

Checklist for Solana program audits with Anchor, summarized in original wording from the bountyforge method. Solana security centers on account validation, since the runtime does not enforce ownership, signer status, or account type for you. Check every instruction's accounts against the checks below, and prove each finding with a test transaction or a precise trace of the instruction flow.

## Reading order

- Detect the protocol type first, choosing among oracle consumer, lending, staking, exchange, and governance, since each type stresses different account and pricing checks.

- Read every instruction handler with its account validation struct, and treat the validation struct as the primary security boundary for that instruction.

- Map program-derived addresses, cross-program invocations, token accounts, and sysvar uses into the trust map before judging individual handlers.

- Ignore tests, mocks, and generated interface files when judging findings, and confirm the audited source matches the deployed program where possible.

## Account validation

- Check that every account the program writes to is verified as owned by the expected program, and flag any unchecked account used without a manual ownership check.

- Check that every account whose authority matters is verified as a signer, and flag handlers that accept authority from a non-signer account.

- Check that every account is verified as initialized before the program reads or writes its data, and flag operations on zeroed or uninitialized accounts.

- Check for missing account constraints, including missing relationships between accounts, missing address checks, and missing checks on remaining accounts passed beyond the declared list.

- Check for duplicate mutable accounts in a single instruction, since the same account passed twice can break assumptions about distinct roles.

- Check that account data is reloaded after any mutation that could change it, and flag reads of stale deserialized state after a write.

- Check initialization guards for accounts created conditionally, and flag re-initialization paths that reset state an attacker can trigger.

- Check reallocation paths for zero initialization of new space, and flag leftover data that survives a resize.

## Signer and authority checks

- Check that signer status is verified for every account that authorizes a privileged action, including fee payers, owners, and delegates.

- Check that authority addresses are validated against stored state rather than trusted from the instruction input alone.

- Check that signer status is not carried into a cross-program call unintentionally, and flag calls that forward authority the callee should not receive.

## Program-derived addresses

- Check that every derived address uses canonical bump seeds, and flag non-canonical bumps that allow address confusion.

- Check seed construction for concatenation collisions, where two different inputs can produce the same seed bytes, and require separators or fixed-length fields where inputs vary in length.

- Check that each derived address serves one purpose, and flag a single global vault or shared address used for unrelated assets or roles.

- Check that derived signer addresses are verified as owned by the program before the program signs with them.

- Check for address derivation calls that can produce addresses off the expected curve or with attacker-controlled seeds.

## Cross-program invocation

- Check that every external program invoked is validated as the expected program address before the call, and flag calls to an attacker-supplied program address.

- Check that signer seeds passed to a signed invocation match the intended derived address exactly, and flag partial or wrong seed sets.

- Check for privilege escalation through account authority passed into a call, and for balance drains through calls that move lamports or tokens on behalf of the program.

- Check for ownership changes after a call returns, and for unintended account creation through system program calls.

- Check for cross-program reentrancy through callbacks, and for calls to upgradeable programs without version pinning where the callee can change behavior.

- Check that unnecessary accounts are not passed into calls, since extra accounts widen the authority the callee receives.

## Token operations

- Check that every token mint and token account owner is validated, and flag transfers that trust an attacker-supplied mint or owner.

- Check associated token account creation for the correct owner and mint, and flag initialization patterns that let an attacker claim another user's account.

- Check Token-2022 compatibility, including transfer hooks, transfer fees, interest-bearing mints, freeze authority, and close authority, and flag accounting that assumes classic token behavior.

- Check that fee and interest extensions are reflected in balance math, and flag principal-versus-balance confusion for interest-bearing mints.

- Check that freeze and mint authorities are constrained, and flag unconstrained authorities that can freeze user funds or mint unbounded supply.

## Type confusion and discriminators

- Check that every deserialized account is validated with a discriminator or an equivalent type check, and flag handlers that read account data without confirming the account type.

- Check that account structures carry discriminators, and flag shared layouts where one account type can be passed as another.

- Check remaining accounts for discriminator and ownership validation, since those accounts bypass the declared validation struct.

## Closing and state management

- Check that closed accounts have their data zeroed and carry a closed marker, and flag operations that read or write accounts marked as closed.

- Check that close constraints cannot be triggered by an unintended actor to destroy state the program still needs.

- Check slippage handling on swaps and deposits, and flag missing tolerance checks that allow extraction through price moves.

- Check lamport balance invariants across cross-program calls, and flag dust accounts that can poison or block critical operations.

- Check for unbounded collections that grow with user input and can make needed operations exceed compute limits.

- Check time unit consistency in deadline validation, and flag mixed seconds, slots, and milliseconds in the same comparison.

- Check reward accumulator ordering, and flag accumulators updated after the balance change they should precede.

## System accounts and program management

- Check that sysvar addresses are validated, and flag handlers that trust an attacker-supplied sysvar account.

- Check instruction introspection for absolute indexing, and flag logic that assumes a fixed position in the transaction.

- Check address lookup table handling for signer forgery, and durable nonce handling for transaction ordering abuse.

- Check compute budget handling for user-injected limits that can deny service, and flag uninitialized vector capacity bugs.

- Check upgrade authority status, and flag upgrade authority that was never transferred or locked as designed.

- Check logging for truncation that hides security-critical events, and flag silent failures in sensitive paths.

## Arithmetic and errors

- Check arithmetic for overflow, underflow, division by zero, and arbitrary rounding, and flag saturating math used in financial paths where silent clamping hides a loss.

- Check round-trip vault behavior for precision gaps that allow profit by depositing and withdrawing in one sequence.

- Check error handling for unclear or swallowed errors that hide failed validations, and flag handlers that continue after a failed check.

## Proof standard

- Write a test that submits the malicious instruction sequence and asserts the resulting state change or fund movement, using the Anchor test toolchain when it is available.

- Quantify impact in lamports, token amounts, or locked funds, and name the victim account for each leg of the attack.

- Reject findings that need only the upgrade authority behaving as designed, findings in view-only paths with no downstream effect, and dust-level gains that break no invariant, unless the issue chains into a larger impact.
