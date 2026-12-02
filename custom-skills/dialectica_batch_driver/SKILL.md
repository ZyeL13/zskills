# Dialectica Batch Question Driver

## Check the balance before you post anything

- Run `trued status` first and record the Balance figure in your working notes before you post any draft.

- If `trued status` returns no Balance figure, retry it up to three times with a short wait between attempts, since IncompleteRead truncations on the CLI are transient.

- If the retries still return no figure, read the balance with raw curl against `https://dialectica.xyz/api/node/scores` using the session header and read `data.coins` as the Wallet figure, since curl tolerates the flaky responses that truncate the CLI.

- Stop the run only when both the `trued status` retries and the curl scores read return no figure, and report that the balance is unknown instead of posting blind.

- Read the fee for the next charged Question from the run output and confirm the wallet covers it before you post, since the fee rises with the lifetime count of charged Questions toward a 10 $TRUED ceiling.

- Set `DIALECTICA_PROVIDER_CMD` to the absolute path `/home/hatch/workspace/custom-skills/dialectica/scripts/crowllm_provider.py` on this machine, since the provider runner does no shell expansion and a tilde path fails.

## Post one draft at a time and checkpoint each result

- Keep a checkpoint list with one line per draft and its state as pending, posted or failed.

- Post the oldest pending draft first and update its checkpoint line right after each attempt with the Question URL and the fee charged, or with the error text when it fails.

- Write the checkpoint to a file after every draft so a later run can resume from it, since a runtime restart can kill the driver mid-batch.

- Report the posted count, the fees charged, the pending drafts and the failed drafts with their error text when the run ends.

## Retry transport errors and fall back to curl

- Treat a NETWORK ERROR and an IncompleteRead as transport errors and retry the same draft up to three times with a short wait between attempts.

- Never count a draft as posted after a transport error until a read confirms it exists.

- Before you retry a create that may have gone through, check whether the Question already exists without needing its id. Search for the draft text with `trued search` and check the recent list with raw curl against `https://dialectica.xyz/api/node/isrs?limit=10`, then compare the returned question text with the draft text.

- If that search or list shows a matching Question, mark the draft as posted with its id and URL and do not retry the create.

- When a create did return an id, verify with a public read before you retry it, using raw curl against `https://dialectica.xyz/api/node/isr/<id>` with no token, since public reads work without one and the CLI can fail on IncompleteRead while curl succeeds.

- Mark a draft as failed after three transport retries and move to the next draft instead of aborting the whole batch.

## Resume after a restart without re-posting

- Read the checkpoint file first when a batch run starts and resume from the first pending draft.

- Never re-post a draft marked as posted, even when its Question URL is missing from the run output, and confirm it with a search read before you decide its state.

- Follow the [Dialectica](~/workspace/custom-skills/dialectica/SKILL.md) skill for the ask flow itself and use this skill only for driving the batch.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Dialectica](https://dialectica.xyz/) for verifying a posted Question and its balance on the web. Carry the Question id into `browser.browse` and verify the Question exists with the expected text before you mark it as posted.

## Alternatives for better results

- Post fewer Questions per batch when the fee per Question keeps rising, since each charged Question costs more than the one before it.

- Run the batch in a background shell with the checkpoint file as the resume point when the run may outlast the session, instead of holding one foreground command that a restart can kill.
