# Environment record: Playwright + pytest

- Date: 2026-11-15
- Workstream: MUSE BOUNTY ENGINEERING, Phase 2, workstream 5 of 6
- Node: v24.22.1, npm 10.9.4
- Python: 3.12.3

## Playwright package: installed and verified

- Playwright npm package version: 1.65.1
- Location: `~/workspace/bounty-engine/playwright-env/` (`package.json` plus `node_modules`, installed with `npm install playwright`)
- Version check used: `node -e "console.log(require('playwright/package.json').version)"` printed `1.65.1`
- System shared libraries verified present with `ldconfig -p`: libnss3, libgbm, libatk, libasound, libxkbcommon

## Chromium browser: NOT installed (download failures)

- Target artifacts: Chrome for Testing 159.0.8154.6 and Chrome Headless Shell 159.0.8154.6, Playwright revision v1255, from `cdn.playwright.dev`
- Browser cache `~/.cache/ms-playwright/` is empty except a `.links` directory. No system Chrome, Chromium, or Firefox binary exists on this VM.
- Attempt 1, `npx playwright install chromium`: failed. The download reached 90 percent of 199.3 MiB, then `Error: Download failed: server closed connection` for `https://cdn.playwright.dev/builds/cft/159.0.8154.6/linux64/chrome-linux64.zip`, followed by `Failed to install browsers` and `Failed to download Chrome for Testing 159.0.8154.6 (playwright chromium v1255), caused by Error: Download failure, code=1`.
- Attempt 2, same command retried: failed with `Failed to download Chrome for Testing 159.0.8154.6 (playwright chromium v1255), caused by Error: Download failure, code=1`, exit status 1. The partial download reached at least 121 MB before failing.
- Attempt 3, `npx playwright install chromium --only-shell`: failed with `Failed to download Chrome Headless Shell 159.0.8154.6 (playwright chromium-headless-shell v1255), caused by Error: Download failure, code=1`, exit status 1. The partial download reached at least 83 MB before failing.
- Failure cause: the CDN connection drops partway through large downloads from this VM. This is not a missing system library problem and not a Playwright package problem. No Docker install and no system package install was attempted, per the workstream rules.
- Retry path for a later session: run `TMPDIR=~/workspace/.tmp-pw npx playwright install chromium` from `~/workspace/bounty-engine/playwright-env/`, then `node smoke-test.mjs`. Keep downloads out of `/tmp` (512M tmpfs). Update this file with the new result when a retry runs.

## Headless launch test: FAILED (browser missing)

- Test page: `~/workspace/bounty-engine/playwright-env/smoke-test.html` (local file only, title `Playwright Smoke Test`, one heading, one click counter button)
- Test script: `~/workspace/bounty-engine/playwright-env/smoke-test.mjs` (launches headless Chromium, opens the local file, prints the title and heading, clicks the button, captures `smoke-test.png`)
- Result: exit status 1. The script parsed and ran, then failed at launch with `browserType.launch: Executable doesn't exist at /home/hatch/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell`. This is the expected error when the browser download never completed. No screenshot was produced.
- Status: launch test NOT passed. Do not report local browser testing as working until a retry installs the browser and this script prints `SMOKE TEST PASSED`.

## pytest venv: installed and verified

- Venv: `~/workspace/venvs/bounty-venv` (dedicated venv, created with `python3 -m venv`). `~/workspace/venvs/sq-alpha-venv` was not touched.
- pytest version: 9.2.0 (also installed: iniconfig 2.3.1, packaging 26.3, pluggy 1.7.0, pygments 2.21.0)
- Version check used: `~/workspace/venvs/bounty-venv/bin/python -c "import pytest; print(pytest.__version__)"` printed `9.2.0`
- Smoke run: 2 trivial tests passed in 0.01s, exit status 0 (`2 passed in 0.01s`). The scratch test directory was removed after the run.

## Fallback while Chromium is unavailable

- Use Muse browser tools (`browser.search`, `browser.open`) for read-only page checks only. They cannot click, fill forms, run local files, or play a game.
- Hand live interaction work to an agent with browser access, and mark interaction coverage as unverified in any report.
