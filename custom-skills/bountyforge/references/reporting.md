# Vulnerability Reporting

Report structure, severity scoring, and platform notes, summarized in original wording from the bountyforge method. Draft reports only after a finding passes the gates in `validation.md`. Present every draft to the user for review. Never submit a report yourself.

## Draft structure

- Open with the scope and engagement context, naming the engagement type, the exact target asset, whether the asset is in scope, the exclusions you checked, the governing policy clause, the boundary crossed, and the evidence that proves eligibility.

- Add a metadata strip naming severity, vulnerability type, and the affected component with its exact path, port, or address.

- Write a summary of three to five sentences covering what the flaw is, where it lives, how it triggers, and what the attacker gains, stating plainly what you are not claiming when the scope or severity is sensitive.

- Describe the intended flow and the demonstrated flow side by side, so the reader can see the legitimate path, the unauthorized path, and the exact authorization barrier that was bypassed.

- For unauthenticated findings, list each credential or artifact that was absent from the attack request, with the verification evidence for each absence, such as the headers sent and the empty session state.

- Add a claim matrix that labels each claim as demonstrated, inferred, or unproven, with the evidence or reasoning for each label, and never claim an escalation you did not execute.

- Write the root cause as tight bullets that reference exact files, lines, endpoints, or ports, with one clause per bullet and no prose paragraphs.

- Write reproduction steps as numbered, copy-pasteable actions, each with a short action heading, one sentence of context, and the request, command, or code block that performs it.

- State the expected secure behavior and the actual behavior after the steps, so the gap is unmistakable.

- Write the impact section from demonstrated capability only, naming the attacker access level, the exact action, and the concrete harm, and tie it to the program policy threshold it meets.

- Close with a recommended fix as concrete actionable steps, such as enforcing a check, binding a listener, validating an input, or correcting an accounting order.

## Writing rules

- Keep every sentence technically loaded, cut filler, and keep the draft under 600 words where the platform allows it.

- Write in present tense, state proven facts directly, and avoid hedging words that soften a proven claim or inflate an unproven one.

- Use one top-level heading for the title and second-level headings for each major section, with dividers between major sections.

- Avoid tables, collapsible sections, and emoji in report drafts, since triage tooling and copy-paste flows handle plain structure best.

- Include screenshots or code blocks only where they show the proof, and keep each proof block tied to the step it demonstrates.

## Title formula

- Build the title from the bug class, the endpoint or contract, and the impact, so a triager understands the finding without opening the report.

- Lead the first sentence with what the attacker can do, not with background about the target.

- Keep the title specific and honest, and never promise an escalation the proof does not show.

## CVSS 3.1 scoring

- Build the vector from eight metrics in order, namely attack vector, attack complexity, privileges required, user interaction, scope, confidentiality, integrity, and availability.

- Score attack vector as Network when the flaw is reachable remotely, Adjacent when it needs the same network segment, Local when it needs local access, and Physical when it needs physical access.

- Score attack complexity as Low when the attack succeeds reliably without special conditions, and High when it needs a race window, a specific configuration, or hard-to-control state.

- Score privileges required as None when no authentication is needed, Low when an ordinary account suffices, and High when an admin or privileged role is needed.

- Score user interaction as None when no victim action is needed, and Required when the victim must click, approve, or otherwise participate.

- Score scope as Unchanged when impact stays inside the vulnerable component, and Changed when impact extends beyond it, such as cross-chain effects, stored script execution affecting other users, or internal network access through a server-side request.

- Score confidentiality, integrity, and availability each as None, Low, or High, matching the demonstrated disclosure, modification, or denial of service.

- Compute the base score from the vector with a standard CVSS calculator, and show the vector, the number, and a one-line justification for each metric in the draft.

- Check the score against the demonstrated impact, and lower any metric the evidence does not support rather than defending an inflated vector.

## Common scoring patterns

- Treat a remote fund drain with no privileges and no interaction as a high-severity integrity loss with no confidentiality or availability effect.

- Treat an unprotected initializer that yields full control as the maximum score, with changed scope and full impact on all three measures.

- Treat a stored script flaw in an admin panel as high severity with changed scope, since the victim session extends the impact beyond the vulnerable page.

- Treat a non-financial object reference flaw as a confidentiality loss for a low-privilege attacker, and raise it when financial data or account takeover follows.

- Treat an unbounded loop denial of service as an availability loss, and a subdomain takeover as a changed-scope finding with limited confidentiality and integrity effects.

## Platform adaptations

- For HackerOne, append the CVSS 3.1 vector string as a code block when the program asks for it, and follow the program's own severity and disclosure guidance.

- For Immunefi, add the asset type, the blockchain and tech stack, and the vulnerability category to the metadata, and quantify impact in protocol-native amounts.

- For Bugcrowd, include the Bugcrowd priority label alongside the plain severity label, using the program's mapping.

- For Intigriti, add the impact tag field to the metadata strip, and follow the program's template for reproduction evidence.

- For a generic vendor disclosure, keep the same structure, lead with scope and impact, and include a clear fix and a requested response window agreed with the user.

## Before handing the draft over

- Reread the draft as a triager, checking that the title matches the proof, the steps reproduce, the impact is concrete, and no claim drifts beyond the evidence.

- Confirm the duplicate search from `validation.md` is recorded, and confirm the severity matches the demonstrated impact.

- Remove any secret, token, password, or real user data from the draft, redacting values while keeping the structure of the evidence clear.

- Hand the draft to the user with a short note naming what was proven, what stays unproven, and what decision you need from them.
