# Reconnaissance and Attack Surface Analysis

Passive and scope-limited discovery, summarized in original wording from the bountyforge method. Recon maps the attack surface. It does not prove vulnerabilities. Run only the stages the scope permits, keep raw results in a per-target working folder, and stop before aggressive scanning on any target whose rules forbid it.

## Before you enumerate

- Confirm the scope list in writing and record which domains, apps, contracts, and chains are in scope before collecting a single subdomain or address.

- Create separate test accounts for multi-account testing only when the program permits account creation, and keep their credentials out of every report, log, and skill file.

- Set up one working folder per target with separate files for subdomains, live hosts, URLs, endpoints of interest, and findings, so later stages can be rerun without losing earlier work.

- Prefer passive sources first, since certificate transparency, DNS records, archived URLs, and public code search teach you a great deal without touching the target.

## Subdomain and host discovery

- Gather candidate subdomains from certificate transparency logs, public DNS datasets, and the target's own public DNS records, then deduplicate and strip wildcard prefixes.

- Resolve the candidates and keep only the hosts that answer, recording status code, page title, and detected technology for each live host.

- Treat newly found hosts as unmapped until you place them in the trust map, and check whether each host falls inside the written scope before probing it further.

- Watch for hosts that point at decommissioned third-party services, since a dangling DNS record can allow a takeover, and verify any such claim by checking the DNS record and the provider state rather than by claiming the service.

## URL and endpoint collection

- Crawl live hosts to a shallow depth with JavaScript rendering where the crawler supports it, and collect every URL the crawler reaches.

- Add archived URLs from public web archives and URL index services, since old endpoints often stay live after the interface stops linking to them.

- Sort the collected URLs into trust-boundary groups, such as identifier parameters, API paths, authentication paths, admin and debug paths, upload paths, and webhook or fetch paths.

- Read client-side JavaScript for hidden endpoints, API routes, and internal hostnames, and record each newly found endpoint in the asset map before testing it.

## Technology fingerprinting

- Infer the stack from cookies, headers, error pages, and response shapes, and record the framework, language, and hosting signals you observed.

- Use the fingerprint to narrow which bug classes and known weaknesses are plausible, and to pick the right follow-up checks for that stack.

- Treat fingerprint signals as hints, not proof, and confirm the stack from at least two independent signals before letting it steer the hunt.

- Note the presence of a web application firewall, a content delivery network, or a bot defense layer, since those change how probes behave and how responses must be interpreted.

## Quick-win checks

- Check for exposed version control metadata, environment files, backup files, and open directory listings on in-scope hosts, and record only the fact of exposure plus a redacted sample, never full secret values.

- Check for default or weak credentials only on admin panels the scope explicitly permits testing, using test credentials, and stop after a small number of attempts.

- Check cross-origin behavior by sending a foreign origin with credentials, and treat a reflected origin without credential support as a weak signal rather than a finding on its own.

- Check whether GraphQL introspection is enabled, whether actuator or debug endpoints answer, and whether cloud storage or database endpoints allow unauthenticated reads, always within scope and with minimal requests.

- Check open redirect parameters, since a redirect alone is usually low value but becomes serious when it chains into an OAuth or token flow.

## Secret and leak hunting

- Search public code, public gists, build artifacts, and JavaScript bundles for leaked credentials, tokens, and private keys belonging to the target, and handle anything you find as sensitive data.

- Never use a leaked credential to access a live system, never publish or forward the credential value, and report the exposure itself through the proper channel with the value redacted.

- Check whether a found secret is live, revoked, or a test value by asking the program or vendor through the proper channel, rather than by trying it against production.

- Search the target's public repositories and documentation for hardcoded endpoints, internal hostnames, and example credentials that may also exist in production.

- Record the location, the type of secret, and the redacted evidence for each leak, and treat the leak as a finding only when the secret grants real access or the exposure itself is in scope.

## Contract and chain recon

- Identify the deployed addresses, the chain, and the verified source for each in-scope contract before reading code, and confirm the source matches the deployed bytecode.

- Map the contract's external functions, roles, upgrade pattern, oracle dependencies, and token dependencies into the trust map.

- Watch the deployer address and the program scope for newly deployed or upgraded contracts, since fresh deployments are often less reviewed than the original code.

- Collect prior audit reports, contest findings, and known-issue lists for the protocol, and check every candidate finding against them for duplicates.

## Recon tooling status

- Treat the dedicated recon binaries as deferred dependencies on this VM, and read `deferred-tooling.md` for the verified status of each one.

- Work with what is present, meaning `browser.search` and `browser.open` for public sources, `muse.exec` with `rg` and `grep` for local code and bundle analysis, and connector reads for chain data.

- Never install or run a scanner against a live target without the user's explicit approval for that tool and that target.
