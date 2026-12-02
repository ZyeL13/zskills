# Make.fun Submission Verification

## Verify the prompt file before you submit

- Read the prompt file the bundle manifest names and record its byte size before you submit anything.

- Compare the file you read against the prompt the user gave and use the full verbatim file when the two differ in length or wording.

- Pass parent sessions as JSONL file paths and never as bare session IDs because bare IDs fail at submit time.

- Declare the model only from the muse.db usage rows for that build and never from memory.

- Submit with only the competition, source, commit, bundle, title, keypair and JSON flags because the bundle carries its own recorded flags.

- Bundle only the builder and reviser sessions that built the entry and leave coordinator and evidence sessions out.

## Verify the submission route before you trust it

- Prefer the bundle route with a fresh recording when that route has already passed for the same entry.

- Treat a recording only route as a suspect when it shows very low authorship against the 30 percent floor and do not present the route as the proven cause.

- Read the submission record authorship summary before you explain an intake failure and do not theorise from the failure status alone.

- Treat reproduced false as uninformative because it also appears on finished entries and only failed versus finished discriminates the outcome.

- Do not present the unwritten cap theory as settled because a rebuild with 96.4 percent authored lines still failed at intake.

## Check the rank only from the rank script

- Run `~/workspace/makefun/tools/rank-check.py` with the exact full submission ID whenever you need a rank.

- Never hand parse a leaderboard and never match by a short prefix because a short prefix can return another entrant rows.

- Report the rank, record and rating only from the script output and name the full submission ID beside them.

- Recheck the state file against a direct fetch when a rank looks inconsistent with the last known grade.

## Hold the submit and confirm the result

- Present the prepared package to the user and submit only after the user gives explicit approval.

- Submit the control entry first and the treatment entry last when a paired experiment uses Force_Last ordering.

- Record the submission ID, commit, receipt path and status right after the submit returns.

- Treat a preparing status with empty scores shortly after submit as pending and not as a failure.

- Check the grade again after the normal delay and report failed, preparing or graded exactly as the record states.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Rebuild from a prose brief with a blind builder when the intake gate keeps failing on a patched entry.

- Keep the live entry in place until a replacement finishes grading because a new entry replaces it under Force_Last even when it scores worse.
