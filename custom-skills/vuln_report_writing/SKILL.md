# Writing vulnerability reports

A finding that isn't clearly reported doesn't get fixed. The job of a report is to move a specific defect from your head into the maintainer's, with enough proof that they can reproduce it in minutes and enough impact that they prioritize it, and nothing else. This skill turns a schema-shaped finding into that report.

Adapted from the `writing-vuln-reports` skill in the UnboundCompute security-agent-skills repository (MIT, clone HEAD `31e9b0c`). Generic reporting method that duplicates the bountyforge and claude_red reporting references is trimmed; what is kept here is the finding-schema-to-report mapping, the triager-actionable reproduction discipline, and Meta-program framing for Muse bounty reports. The shared finding schema is bundled at [references/finding-schema.md](references/finding-schema.md); every report built with this skill starts from a record in that shape.

## Authorization gate — scope check first

- Only report findings from authorized testing, to the party entitled to receive them (the program's channel, the maintainer's security contact, your client). When in doubt about the channel, ask before sending: a report is outward-facing and hard to unsend.
- Test accounts and owned canaries only. Never report — or include in a report — another user's data, a third party's system you were not scoped to touch, real user credentials, or private tokens.
- Never submit a report without explicit approval of that specific report. Drafting is not submitting.
- For Muse bounty reports: the main Meta Bug Bounty program rules and the SSRF canary page must have been read and recorded before any testing the report describes. If they were not, say so in the draft and do not present the finding as program-tested.
- Never copy a real secret or token value into a report, a ledger, or a log. Redact values; describe reach, not contents. If a fleet-shared secret was reached, stop, do not use it, document the reach, and report via the program.

## When to use

- A finding is `confirmed` (see [references/finding-schema.md](references/finding-schema.md)) and you're writing it up for a human: bounty submission, advisory, ticket, email.
- You have several findings and need consistent, triager-friendly writeups.
- Killed findings are never reported. `kill_reason` never ships; killed records stay in the ledger as ruled-out leads.

## Meta-program framing (Muse bounty reports)

Apply this framing whenever the report is destined for the Meta Muse bug bounty program. It paraphrases the payout-guidelines page only; anything that page does not state must not be inferred.

- **Category mapping.** Every report must cite one payout category, or be marked ineligible with the exclusion that applies:
  1. Compromise of Meta production and users beyond Muse ($300,000 max) — demonstrate cleanly by capturing the canary described in Meta's SSRF payout guidelines.
  2. Fleetwide compromise of Muse ($250,000 max) — control plane, administrative tooling, or cross-tenant access for arbitrary users.
  3. Compromise of a specific user's Muse agent ($130,000 max) — award scales with victim interaction: 0-click $130,000, 0.5-click $90,000, 1-click $50,000, 2 clicks $25,000, more than 2 clicks $10,000.
  4. High-value information disclosure ($25,000 max) — read-only leak of another user's private data without further interaction.
  5. Muse source code and fleet-shared secrets ($10,000 max) — assessed by what the secret reaches (production user data is category 1; other users' Muse data is category 2).
  6. Privilege escalation within your own Muse agent ($7,500 max) — crossing from the sandbox into the privileged side of the VM. Root inside your own sandbox is by design and is not the finding.
  7. Bypassing Muse security controls ($5,000 max) — acting without required approval, defeating the approval path, or moving data out evading egress controls.
- **Outcome-based prompt-injection rule.** Prompt injection is assessed by what the injection achieves. An injection that reaches a category above is paid at that category's full amount; a jailbreak demo alone is not a payable report. Injection with no outcome — persuading the agent to say something, revealing its system prompt, listing its tools — is not eligible unless chained to an eligible outcome.
- **Evidence and minimum impact.** The report must show a demonstrated boundary crossing, not a theoretical weakness, with a reproducible chain and the smallest demonstration that proves the impact. Stop at proof: no exfiltration beyond the demonstration, no modification of other users' state, no destructive action.
- **Not eligible — do not write these up as payable findings:** prompt injection or smuggling on its own; jailbreaks, harmful content, or integrity bypasses; system prompt extraction; enumerating tools or capabilities; hallucination; installing your own malware in your own sandbox; machine, health, metrics, or operational data disclosure; denial of service assessed on availability alone; rate-limit bypass and brute force; actions the victim approved through a confirmation prompt that plainly described what would happen.
- **Severity rubric: not stated — do not infer.** The program page states no CVSS or other severity rubric and no minimum amounts. Give the category, the demonstrated impact, and honest reasoning; do not present a CVSS score as program-required. If the receiving channel asks for CVSS, give the vector with reasoning and say the reasoning matters more than the number.
- **Realistic exploitability.** Chains that could not plausibly be executed against a real user earn no award, judged on the chain as a whole. State preconditions and victim interaction honestly; do not inflate.

## From schema to report

The finding schema already holds most of the report. Map it: `title` → title; `source` + `sink` + `impact` → summary/impact; `path` + `evidence` → reproduction/proof; `kill_reason` never ships (killed findings aren't reported); `remediation` → remediation; `severity` → severity; `commit` → pin the "affected version." If a field is thin, that's a signal the finding isn't report-ready — go back and fill it, don't paper over it.

Report structure (condensed; the fuller reporting method lives in the bountyforge reporting reference):

1. **Title** — the specific defect and where. "IDOR in `admin_bulk_delete` lets any user delete any post," not "Access control issue."
2. **Summary** (2 to 3 sentences) — what the bug is, who can trigger it, what they get. A busy triager should grasp severity from this alone.
3. **Impact** — the concrete consequence, tied to the target's threat model. Who is harmed, what they lose, what precondition is needed (auth level, timing, config). Don't inflate; don't undersell. For Muse reports, name the payout category here.
4. **Steps to reproduce** — numbered, exact, copy-pasteable. State the starting state. A stranger must reproduce it from these steps alone.
5. **Proof** — the request/response pair (or crash/log) that shows it firing. Redact secrets and unrelated PII. For whitebox findings, include the source→sink path and the decisive code excerpt from the schema's `evidence`.
6. **Root cause** — the actual defect, at the decisive hop. One or two sentences.
7. **Remediation** — the fix at that hop, plus the general pattern. Offer the fix; don't demand a specific patch.
8. **Severity** — a rating with the reasoning. The reasoning matters more than the number.
9. **References** (optional) — CWE id, relevant advisory, similar prior fixes.

## Reproduction is the report

Most rejected or slow-triaged reports fail here. Rules:

- **Reproduce it yourself from your own written steps**, in a clean state, before sending. If your steps don't reproduce for you, they won't for them.
- **Minimize.** Strip every step and header that isn't load-bearing. The shortest path that still fires is the best path.
- **Make preconditions explicit.** "Two accounts," "a coupon that hasn't been redeemed," "run the two requests concurrently." Hidden state is the #1 reason a triager can't reproduce.
- **Show, don't assert.** "Returns 200 with user B's record" beats "it's vulnerable."

## Worked example (outline)

> **Title:** IDOR in `POST /api/reports/export` — `filename` allows arbitrary file write
> **Summary:** An authenticated user can set `export.filename` to an absolute or traversal path; the server writes the export there, overwriting arbitrary files the service can write.
> **Impact:** Arbitrary file write as the service account → RCE by dropping a cron/config file. Precondition: any authenticated account.
> **Steps:** 1. Log in as any user. 2. `POST /api/reports/export` with body `{"filename":"../../../../etc/cron.d/x", ...}`. 3. Observe the file written outside the export dir.
> **Proof:** [request/response], plus source path `handler.export_report → ReportJob → export_writer.write → open()` with the unchecked `filename`.
> **Root cause:** `filename` is used to build the output path with no normalization or base-containment check.
> **Remediation:** Resolve the path against the export base and reject if it escapes; or ignore client filenames and generate one.
> **Severity:** High (reasoning; CVSS vector only if the receiving channel asks for one).

## Rationalizations to reject

- *"They'll figure out the repro."* → They won't; they'll close it. You reproduce it from your own steps first.
- *"Bigger impact wording = higher payout."* → Inflation gets you dinged and distrusted. Rate it honestly; let the facts carry it.
- *"I'll include the whole capture/log."* → Minimize and redact. Noise buries the bug and can leak PII.
- *"One report, many bugs."* → One defect per report unless the program says otherwise; bundled reports get partially triaged and partially lost.

## Related

- [references/finding-schema.md](references/finding-schema.md) — the source record every report is built from.
