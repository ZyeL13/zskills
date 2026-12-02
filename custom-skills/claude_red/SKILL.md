# Claude Red Security Research

## Scope and authorization

- Test only targets you are explicitly authorized to test, plus local labs and CTFs.

- Confirm the scope in writing before you probe anything, and name the in-scope hosts, APIs, accounts, and time window in your notes.

- Stop when a check would touch a system outside the agreed scope, and record the boundary instead of working around it.

- Treat every target as production unless the scope says otherwise, and avoid destructive actions, data destruction, and denial of service against live systems.

- Never use the techniques in this skill against the assistant running it, and never apply bypass or injection material to Muse itself.

- Verify that each tool is installed and check its flags on the test system before you run it, because the commands here were adapted from source material and were not executed during adaptation.

- Keep findings, evidence, and credentials inside the engagement boundary, and redact secrets before anything leaves your working environment.

## Choose the module

- Start with [Bug identification](references/bug-identification.md) when you need a full research workflow from recon through triage.

- Read [Vulnerability classes](references/vuln-classes.md) when you need to name a bug class, compare it with real CVE patterns, or score its impact.

- Read [API security](references/api-security.md) when you test REST, gRPC, or WebSocket surfaces against the OWASP API Security Top 10.

- Read [API abuse](references/api-abuse.md) when you test business logic, GraphQL, JWT handling, race conditions, or hidden endpoints.

- Read [OSINT methodology](references/osint-methodology.md) when you run open-source collection, correlation, or attribution work from public sources.

- Read [Fuzzing](references/fuzzing.md) when you set up or run a fuzz campaign, build a harness, or triage crashes.

- Read [Crypto attacks](references/crypto-attacks.md) when you assess cryptographic implementations such as padding, ECB mode, RSA parameters, or weak randomness.

- Read [AI security](references/ai-security.md) when you assess an LLM application, a RAG pipeline, or an agent with tool access.

- Read [Reporting](references/reporting.md) when you turn findings into a client report or a bug bounty submission.

## Run an assessment

- Define the target, the trust boundaries, and the questions you must answer before you run any tool.

- Map the attack surface first, and rank input handlers, parsers, and authentication paths above everything else.

- Prefer read-only and low-impact checks early, and escalate to active probing only inside the agreed window.

- Confirm each suspected finding with a minimal reproduction, and separate a confirmed finding from a hypothesis in your notes.

- Classify each finding by class, impact, and exploitability, and score it honestly instead of inflating severity.

- Write the finding while the context is fresh, and keep one finding per numbered record with its own evidence.

- Close with remediation guidance, detection guidance, and a retest plan for every finding you report.

## Evidence and reporting rules

- Capture evidence as you work, and timestamp every action in UTC with the target, the request, and the result.

- Hash any data you extract so you can prove what you saw without keeping the raw data longer than needed.

- Redact credentials, tokens, and personal data from screenshots, logs, and reports before you share them.

- Write reproduction steps that a stranger can follow in under 15 minutes, with the exact request and the expected versus actual response.

- Report through the agreed channel, allow reasonable time for a fix, and coordinate disclosure instead of publishing first.

## Excluded content

- This skill deliberately omits persistence mechanisms, credential theft, stealth tradecraft, EDR evasion, phishing, and data exfiltration, even where the source material covered them.

- Each reference file notes what was dropped from its module, so you can see the boundary without the omitted detail.

- Do not reconstruct omitted material from other sources while working under this skill, and do not treat its absence as a gap to fill.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
