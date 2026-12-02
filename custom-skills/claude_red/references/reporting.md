# Reporting

Work only on authorized targets, local labs, or CTFs. Source: Skills/utility/offensive-reporting/SKILL.md in SnailSploit/Claude-Red, adapted 2026-11-15. Excluded from this module: a phishing example chain, replaced below with an in-scope API chain built from the adapted modules.

## Workflow

- Capture evidence as you work, and never reconstruct it after the fact.

- Draft each finding immediately while the context is fresh, keeping one finding per numbered record.

- Build the executive summary last, after every finding is scored.

- Review twice, first for technical accuracy, then by reading as a security executive for narrative clarity.

- Hand off with a retest plan and a machine-readable index for the client tracking system.

## Report structure

- Open with an executive summary, then an engagement overview covering scope, methodology, limitations, assumptions, timeline, and team.

- Follow with a risk summary, technical findings sorted by severity, attack narratives for critical chains, and strategic recommendations.

- Close with appendices for tools used, indicators for the defender team, raw evidence pointers, and a glossary.

## Executive summary

- Keep the summary to one page, written for readers who read nothing else.

- State the engagement context in one sentence, covering what was tested, when, and by whom.

- State the headline finding in business terms in two or three sentences, then give an overall risk verdict in one paragraph.

- Include finding counts by severity and the top three strategic recommendations, framed as programmatic fixes rather than single patches.

- Translate every technical term into business impact, covering customer data, regulatory exposure, operational disruption, and financial loss.

## Finding template

- Use one template per finding, and fill every section before you consider the finding done.

```markdown
## Finding ID - Short Descriptive Title

Severity: Critical (CVSS 9.8, vector below)
Affected scope: hosts, URLs, or components, with versions where relevant
Status: Open, Fixed in retest, or Accepted Risk
CWE: CWE-89 (SQL Injection)
OWASP: A03:2021 - Injection

### Summary
One paragraph covering what the finding is, why it matters, and the worst case.

### Background
What technology is involved and why this bug class exists. Two paragraphs max.

### Description
A detailed walkthrough of the root cause, not just the symptom.

### Reproduction steps
1. Numbered and copy-paste ready.
2. Include the exact request and response, redacted.
3. A reader with no engagement context reproduces it in under 15 minutes.

### Evidence
- Screenshots, request logs, and evidence log lines with UTC timestamps.

### Impact
Concrete and quantified where possible, such as records exposed or accounts affected.

### Remediation
1. Fix the bug with the exact code change or config flag.
2. Add defense in depth with a secondary control.
3. Add detection with the log line or SIEM rule that would catch the exploit.

### References
CWE, OWASP, CAPEC, vendor advisory, or directly relevant write-ups.

### Notes for retest
The exact request and expected response that verify the fix.
```

## Severity scoring

- Score CVSS v3.1 honestly, justify every metric in one sentence, and record why you chose a value when reasonable people could differ.

- Treat CVSS as a floor, not a ceiling, and add a business impact adjustment paragraph when business context makes a finding more severe than its vector suggests.

- Use CVSS v4.0 when the client mandates it, and use the OWASP risk rating when a web-only engagement makes CVSS feel stretched.

- Start from these typical vectors and adjust per environment: unauthenticated remote code execution at 9.8, authenticated remote code execution at 8.8, stored cross-site scripting at 5.4, IDOR reading personal data at 6.5, SSRF reaching cloud metadata at 9.0, and open redirect at 4.3.

## Evidence discipline

- Record a timestamp in UTC, the operator, the source address, the target, the action, the result, and a hash of any extracted data for every finding action.

- Keep the evidence log as the audit trail, since mature security teams will ask for it.

- Redact credentials with placeholders, hash extracted personal data instead of including it, and crop screenshots to the relevant area while checking for visible tabs and tokens.

- Strip metadata from images, remove debug toolbars that reveal infrastructure paths, and verify that URLs in screenshots carry no session tokens.

- Store evidence on an encrypted volume with a per-engagement key, wipe to the client specification at the end of the engagement, and retain only the report and a hash manifest afterward.

## Scope, limitations, and assumptions

- State scope explicitly with IPs, domains, repositories, accounts, and the engagement window, plus everything excluded by request.

- State limitations honestly, such as internet-only testing, no source review, no production mutations, or restricted testing windows.

- State assumptions explicitly, such as staging mirroring production or shared controls between environments.

## Risk summary and chains

- Show finding counts by severity with one top example per level, and place the summary where an executive reads it in seconds.

- Call out critical chains separately, since a combination often warrants higher severity than any single finding.

- Build chains only from in-scope findings, such as broken object authorization exposing records, mass assignment escalating privilege, and an unprotected admin function completing the compromise, with time taken and detection points missed.

## Strategic recommendations

- Write three to five programmatic recommendations below the per-finding fixes, each mapped to the findings it addresses.

- Frame recommendations as durable changes, such as static analysis in CI, centralized secrets management with rotation, or a tiered admin model.

## Deliverable formats

- Build every format from one Markdown source, and never maintain parallel formats by hand.

- Deliver PDF for the formal record, DOCX when the client wants to redact or extend, HTML for searchable portal upload, JSON for SIEM and GRC ingestion, CSV for tracker import, and Markdown as the source of truth.

- Generate PDF with Pandoc and a LaTeX template, including a table of contents and numbered sections.

```bash
pandoc report.md -o report.pdf \
  --template=client-template.tex \
  --pdf-engine=xelatex \
  --metadata=title:"Penetration Test Report" \
  --toc --number-sections
```

## Common mistakes

- Score honestly instead of marking every finding critical, since inflated scores destroy trust.

- Use a plain professional tone, curate tool output to the relevant lines, and give specific remediation instead of generic advice.

- Include reproduction steps for every finding, timestamp every piece of evidence, and group identical findings by class with affected items listed.

- Include a retest plan per finding, separate scope from limitations, and either write informational findings well or drop them.

## Bug bounty reporting

- Write titles that carry bug class, endpoint, and impact in about 80 characters.

- Give a single-command reproduction where possible, plus expected versus actual response, and anchor impact to the program threat model.

- Avoid walls of text, screenshots without a request log, and claims without reproduction.

- Aim for a report read in two minutes and reproduced in five.

## Retest and closeout

- Record each finding with its original severity, retest status, and verification date, covering fixed, partially fixed, not fixed, and accepted risk.

- Include the exact verification request and response for every fix claim, since an unverified fix is hearsay.

## Tooling

- Use Pandoc with LaTeX for PDF, Sphinx or mkdocs for HTML portals, DefectDojo for tracking and JSON export, Faraday for multi-engagement aggregation, Dradis for collaborative drafting, and Plextrac as a commercial platform.

## References

- NIST SP 800-115 for technical security testing reporting.
- PTES reporting section and OWASP Testing Guide reporting chapter.
- FIRST CVSS v3.1 and v4.0 specifications.
- CREST reporting standards for penetration testing.
