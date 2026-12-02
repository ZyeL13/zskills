# Deployment Sync Verification

## Confirm the remote contains the change

- Fetch the remote branch and compare the local head with the remote head before you tell the user to pull or merge anything.

- List the commits that exist locally and not on the remote and name the exact local head and remote head in your working notes.

- Stop and push the missing commits or create a snapshot branch when the remote head is behind the local head.

- Check for uncommitted changes on the target server before you ask for a checkout or a pull and preserve those changes before you overwrite them.

- Treat a merge that brings in nothing as a warning and recheck the remote head instead of assuming the change arrived.

## Rebuild and prove the image is new

- Rebuild the service after the pull with a build flag that forces a fresh image and read the build output for rebuilt layers.

- Treat a build that finishes in 0.0s as a stale image signal and rebuild again instead of reporting success.

- Inspect the running container logs for one value that only the new code can produce such as the new delay, the new limit or the new provider order.

- Stop and investigate when the logs still show the old delay, the old limit or the old provider order.

## Check live behavior before you report success

- Wait for one real log line or one real cycle that shows the new behavior before you tell the user the deployment worked.

- Tell the user that already queued work keeps its old schedule until it drains and name the point where new work will use the new schedule.

- Report the branch, the local head, the remote head, the rebuild result and the observed new value together so the user can check each one.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for checking remote branches and commits and for pushing a snapshot branch when the normal push cannot carry the change.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Push from the same machine that made the commits when a snapshot branch is the only way to move them and keep the snapshot head in your notes.

- Keep server edits in version control or move them into a tracked file so a later pull does not conflict with uncommitted local changes.

- Ask the user before you discard or overwrite uncommitted changes on the server.
