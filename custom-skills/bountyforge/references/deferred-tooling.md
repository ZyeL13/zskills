# Deferred Tooling

Verified dependency status for the bountyforge method on this VM, checked on 2026-11-15. Nothing in this file was installed. Install decisions belong to the user, and no install step in this skill runs on its own. When a step needs a missing tool, report the blocker plainly and do the manual work that remains possible.

## Status check method

- Each tool below was checked with a path lookup on this VM on 2026-11-15, and the result is recorded as present or missing.

- Recheck before promising a run, since the VM environment can change between sessions, and record the fresh result in your working notes.

- Never treat a missing tool as installed because a skill mentions it, and never claim a scan, fuzz run, or proof ran when the tool that performs it is absent.

## Present on this VM

- Python 3.12 is present, and supports local analysis scripts, log parsing, and evidence handling.

- Node 24 is present, and supports JavaScript analysis and local tooling that ships as Node scripts.

- Ripgrep and grep are present, and support the code search passes described in the audit references.

## Smart contract toolchain, deferred

- Foundry, including the forge compiler and the cast utility, is missing, and is needed for compiling Solidity, running tests, forking live chain state, and smoke-testing fuzz harnesses.

- The standalone Solidity compiler is missing, and is needed for compiling contracts outside a Foundry project.

- Slither is missing, and is a static analyzer for Solidity that flags common bug patterns for manual review.

- Aderyn is missing, and is a Rust-based static analyzer for Solidity with a similar role to Slither.

- Echidna is missing, and is a property-based fuzzer for EVM contracts used in invariant campaigns.

- Medusa is missing, and is a fuzzer for EVM contracts used in invariant campaigns alongside Echidna.

- Anchor and the Rust toolchain are missing, and are needed for building and testing Solana programs.

- Glider is missing, and is a query tool for deployed EVM contracts used in oracle and proxy scanning.

## Recon and web testing toolchain, deferred

- Nmap is missing, and is a port and service scanner used in infrastructure recon.

- Nuclei is missing, and is a template-based vulnerability scanner used for quick-win checks on live hosts.

- Subfinder and similar subdomain enumeration binaries are missing, and are used for multi-source subdomain discovery.

- Fuzzing tools for directories and parameters, including ffuf and gobuster, are missing, and are used for content discovery on in-scope hosts.

- Burp Suite, sqlmap, and other interactive testing proxies and injection tools are not installed on this VM, and are out of scope for automated use here.

## What to do when a tool is missing

- Do the manual work first, meaning code reading, trust mapping, hypothesis testing with minimal requests, and property design, since none of those need the missing tools.

- Write the harness, test, or scan plan so it is ready to run once the user approves an install, and label it untested until it actually runs.

- Ask the user before installing anything, naming the tool, the install source, and the reason the work needs it, and wait for explicit approval.

- Record deferred steps in the session notes and in the final report, so the user can see which checks ran and which checks are still blocked.

## Deliberately excluded tooling

- Leave out the source repository's Python attack engines, out-of-band infrastructure tooling, anti-attribution modules, and exploit generators, since no script from the source repository was copied into this skill.

- Leave out the paid scanning service and the hosted sandbox offering mentioned in the source repository, since both need accounts, funds, or external services the user has not approved.

- Leave out credential handling and vault tooling, since this skill never stores or manages secrets.
