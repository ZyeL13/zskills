# Scope Guard — Five Gates Before Every Action

Use this skill as the per-action re-check inside an engagement, before any new host or any aggressive step. The field-level legality check is the authorization-gate skill; this is the check that runs again, every time, inside the work. Both must be green.

Method adapted in original wording from the SUPERAGENT-V10 pack (uploaded by the user 23 Nov 2026). The pack's commercial license bars redistribution of its source, so this file restates the method in new prose and copies no passage verbatim. Standard gate names and short factual terms are retained.

## The five gates — all must be true

1. **Authorized.** A public program scope, a written authorization, or an asset you own.
2. **In scope.** The exact asset is listed in scope and is not excluded.
3. **Allowed technique.** Not denial-of-service, not social engineering, not physical access, and inside the automation limits.
4. **Within rate limits.** Honors the rules of engagement and the kill-switch budgets.
5. **Non-destructive.** Prove the issue without damaging anything: use test accounts, never real victim data.

Any gate fails → STOP. Do not "just check" first.

## Hygiene

- Isolate the work: VPN or VM, scoped accounts only.
- Tag traffic when the program asks for it.
- Keep a session log of what was tested and when.
- Minimize blast radius, and stop at proof of impact.
