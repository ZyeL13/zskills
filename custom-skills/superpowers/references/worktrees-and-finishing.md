# Worktrees and Finishing a Branch

This reference covers setting up an isolated workspace for feature work and deciding how to integrate finished work.

## Using git worktrees

Ensure work happens in an isolated workspace. Prefer the platform's native worktree tools. Fall back to manual git worktrees only when no native tool is available. Core principle: detect existing isolation first, then use native tools, then fall back to git. Never fight the harness.

### Step 0: detect existing isolation

Before creating anything, check whether you are already in an isolated workspace:

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
BRANCH=$(git branch --show-current)
```

Submodule guard: `GIT_DIR` differing from `GIT_COMMON` is also true inside git submodules. Before concluding you are already in a worktree, verify you are not in a submodule:

```bash
git rev-parse --show-superproject-working-tree 2>/dev/null
```

When this returns a path, you are in a submodule, not a worktree. Treat it as a normal repo.

When `GIT_DIR` differs from `GIT_COMMON` and you are not in a submodule, you are already in a linked worktree. Skip to project setup. Do not create another worktree. Report with branch state: on a branch, say "Already in isolated workspace at `<path>` on branch `<name>`." On a detached HEAD, say "Already in isolated workspace at `<path>` (detached HEAD, externally managed). Branch creation needed at finish time."

When `GIT_DIR` equals `GIT_COMMON`, or you are in a submodule, you are in a normal repo checkout. When the user has not already indicated a worktree preference in your instructions, ask for consent before creating a worktree: "Would you like me to set up an isolated worktree? It protects your current branch from changes." Honor any existing declared preference without asking. When the user declines consent, work in place and skip to project setup.

### Step 1: create an isolated workspace

Try the two mechanisms in this order.

Native worktree tools, preferred: when you already have a way to create a worktree, such as a tool, a command, or a flag provided by the platform, use it and skip to project setup. Native tools handle directory placement, branch creation, and cleanup automatically. Using `git worktree add` when you have a native tool creates phantom state the harness cannot see or manage. Only proceed to the git fallback when you have no native worktree tool available.

Git worktree fallback: only when no native tool applies, create a worktree manually with git.

Directory selection follows this priority order, and an explicit user preference always beats observed filesystem state. First, check your instructions for a declared worktree directory preference and use it without asking. Second, check for an existing project-local worktree directory, `.worktrees` preferred and `worktrees` as the alternative, and use it when found. When both exist, `.worktrees` wins. Third, when there is no other guidance, default to `.worktrees/` at the project root.

Safety verification for project-local directories: verify the directory is ignored before creating the worktree, with `git check-ignore -q .worktrees` or the equivalent for `worktrees`. When it is not ignored, add it to `.gitignore`, commit the change, then proceed. This prevents accidentally committing worktree contents to the repository.

Create the worktree:

```bash
path="$LOCATION/$BRANCH_NAME"
git worktree add "$path" -b "$BRANCH_NAME"
cd "$path"
```

Sandbox fallback: when `git worktree add` fails with a permission error, tell the user the sandbox blocked worktree creation and you are working in the current directory instead. Then run setup and baseline tests in place.

### Step 2: project setup

Auto-detect and run the appropriate setup: `npm install` when `package.json` exists, `cargo build` when `Cargo.toml` exists, `pip install -r requirements.txt` when `requirements.txt` exists, `poetry install` when `pyproject.toml` uses Poetry, and `go mod download` when `go.mod` exists. Skip dependency install when none of these files exist.

### Step 3: verify a clean baseline

Run the tests to ensure the workspace starts clean, using the project-appropriate command such as `npm test`, `cargo test`, `pytest`, or `go test ./...`. When tests fail, report the failures and ask whether to proceed or investigate. When tests pass, report ready with the worktree path, the test count with zero failures, and the feature name.

Common mistakes: skipping the isolation check because you assume you are not in a worktree, bypassing a native tool because `git worktree add` is quicker, assuming the worktree directory is ignored without checking, using any directory name instead of the priority order, and skipping baseline tests because the workspace is fresh. A dirty baseline makes every later failure ambiguous.

## Finishing a development branch

Use this when implementation is complete, all tests pass, and you need to decide how to integrate the work. Core principle: verify tests, detect environment, present options, execute the choice, clean up.

### Step 1: verify tests

Run the project's full test suite. When tests fail, report the failures and stop. The menu comes after a green suite. When tests pass, continue.

### Step 2: detect environment

Capture these values now, while still inside the workspace, because later steps change directory before cleanup needs them:

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
WORKTREE_PATH=$(git rev-parse --show-toplevel)
```

This determines which menu to show and how cleanup works. A normal repo, where `GIT_DIR` equals `GIT_COMMON`, gets the standard three options and has no worktree to clean up. A linked worktree on a named branch gets the standard three options with provenance-based cleanup. A linked worktree on a detached HEAD gets a reduced two options menu with no merge, and its workspace is externally managed, so leave it in place.

### Step 3: determine the base branch

The base branch is whatever this work forked from, usually named in the plan, the conversation, or the branch's upstream. When it is not already known, ask: "This branch split from `<your best guess>`. Is that correct?" Confirm before merging. Merging into the wrong base is expensive to undo.

### Step 4: present options

For a normal repo and a named-branch worktree, present exactly these three options:

```
Implementation complete. What would you like to do?

1. Merge back to <base-branch> locally
2. Push and create a Pull Request
3. Keep the branch as-is (I'll handle it later)

Which option?
```

For a detached HEAD, present exactly these two options:

```
Implementation complete. You're on a detached HEAD (externally managed workspace).

1. Push as new branch and create a Pull Request
2. Keep as-is (I'll handle it later)

Which option?
```

Present the menu exactly as written, concise, with every option coming from the list above. Discarding the work happens only in response to the user explicitly asking for it, as described below. Wait for their answer. The integration decision is theirs.

### Step 5: execute the choice

Option 1, merge locally: change to the main repo root, check out the base branch, pull, and merge the feature branch. Verify tests on the merged result. When tests fail on the merged result, stop, leave the worktree and branch in place, and investigate. Nothing has been pushed, so the merge is local and recoverable. Once the merged result is green, clean up the worktree as described below, then delete the branch with `git branch -d <feature-branch>`.

Option 2, push and create a pull request: push with `git push -u origin <feature-branch>`, or from a detached HEAD push with `git push origin HEAD:refs/heads/<new-branch>`. Then create the pull or merge request against the base branch with the forge's tooling, its CLI when one is available, or the creation URL most forges print when you push, following the repo's pull request template and conventions when present, and report the URL to the user. Keep the worktree, because the user iterates on pull request feedback there.

Option 3, keep as is: report "Keeping branch `<name>`. Worktree preserved at `<path>`."

When the user asks to discard the work: this path exists only as a response to an explicit request to throw the work away. Confirm first by showing what will be permanently deleted: the branch name, all commits, and the worktree path, and asking the user to type the exact word `discard` to confirm. Wait for that exact confirmation. When it arrives, change to the main repo root, clean up the worktree, and force-delete the branch with `git branch -D <feature-branch>`.

### Step 6: cleanup workspace

Cleanup runs for Option 1 and confirmed discards. Options 2 and 3 always preserve the worktree. Both callers have already changed directory to the main repo root, because worktree removal must run from outside the worktree, and use the `GIT_DIR`, `GIT_COMMON`, and `WORKTREE_PATH` values captured in Step 2, from before that directory change.

When `GIT_DIR` equals `GIT_COMMON`, this is a normal repo with no worktree to clean up. Done.

When `WORKTREE_PATH` is under `.worktrees/` or `worktrees/`, this workflow created the worktree and owns cleanup. Remove it with `git worktree remove "$WORKTREE_PATH"` followed by `git worktree prune` to clean up stale registrations.

When removal is refused because the worktree contains modified or untracked files, the worktree holds files that exist nowhere else, such as uncommitted plans, notes, or scratch work. Never force removal on your own initiative. Show the user what is at stake with `git -C "$WORKTREE_PATH" status --porcelain -uall` and ask them to choose: commit the files to the branch before cleanup, move them into the main repo root, or delete them knowing the deletion is unrecoverable. Carry out the choice, then remove the worktree.

Otherwise the host environment owns this workspace. Leave it in place. When the platform provides a workspace-exit tool, use it.

### Common rationalizations

- "Tests passed earlier this session" is not enough. Run the suite on the tree you are about to integrate. A green run only proves the tree it ran on.
- "They obviously want it merged" is not your call. Integration is the user's decision. Present the menu and wait.
- "They seem done with this feature, I will offer to discard it" is wrong. The menu is complete as written. Discard happens only when the user asks for it in so many words.
- "Yeah, get rid of it" does not count as confirmation. Only the typed word `discard` authorizes deletion.
- "The pull request is up, so the worktree is clutter now" is wrong. Pull request feedback gets fixed in that worktree. It stays until the work lands.
- "This other worktree looks stale, I will clean it too" is wrong. Clean up only worktrees under `.worktrees/` or `worktrees/`. Everything else belongs to the host.
- "Removal refused, force is just finishing the cleanup" is wrong. The refusal means files exist only in that worktree. Forcing destroys them permanently. Show the user and ask.
- "The merged-result failure is probably flaky" does not override the rule. A failing merged result stops everything. Branch and worktree stay put while you investigate.
- "The base branch is obviously main" is an assumption. Confirm the fork point or ask. Merging into the wrong base is expensive to undo.
- "The push was rejected, force-push will fix it" is wrong. A rejected push means the remote moved. Investigate, and force-push only on the user's explicit request.
