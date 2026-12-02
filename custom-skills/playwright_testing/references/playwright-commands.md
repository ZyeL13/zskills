# Playwright command and pattern reference

This file holds the commands and script patterns behind the Playwright Testing skill. Commands marked verified ran on 2026-11-15. Browser side patterns are written from Playwright's documented model and have NOT run here because the Chromium download failed (see `ENVIRONMENT.md` beside the skill). Do not present an unrun pattern as verified.

## Verified commands

Run these from `~/workspace/bounty-engine/playwright-env/` unless a full path is shown.

```sh
npm install playwright
node -e "console.log(require('playwright/package.json').version)"
TMPDIR=~/workspace/.tmp-pw npx playwright install chromium
TMPDIR=~/workspace/.tmp-pw npx playwright install chromium --only-shell
node smoke-test.mjs
~/workspace/venvs/bounty-venv/bin/python -c "import pytest; print(pytest.__version__)"
~/workspace/venvs/bounty-venv/bin/python -m pytest -q
```

Outcomes on 2026-11-15: the package install and both version checks passed, both browser installs failed on CDN download drops, the launch script failed at launch with the missing executable error, and the pytest smoke run passed 2 tests.

## Minimal launch pattern

Open a local file, assert visible state, click once, capture a screenshot, close the browser.

```js
import { chromium } from 'playwright'

const browser = await chromium.launch({ headless: true })
const page = await browser.newPage()
await page.goto('file:///home/hatch/workspace/bounty-engine/playwright-env/smoke-test.html')
console.log(await page.title())
await page.locator('#counter-btn').click()
await page.screenshot({ path: 'smoke-test.png' })
await browser.close()
```

The runnable copy of this pattern is `~/workspace/bounty-engine/playwright-env/smoke-test.mjs` with its page at `~/workspace/bounty-engine/playwright-env/smoke-test.html`.

## Interaction patterns

Prefer locators that describe what the user sees.

```js
await page.getByRole('button', { name: 'Start game' }).click()
await page.getByText('Score: 0').waitFor()
await page.keyboard.press('ArrowRight')
await page.mouse.click(400, 300)
await page.waitForFunction(() => window.gameState === 'over')
```

Assert the visible result after each input instead of trusting that the input landed.

## Screenshot and regression patterns

Capture full page and single element shots with stable names.

```js
await page.screenshot({ path: 'step-1-board.png' })
await page.locator('#board').screenshot({ path: 'step-1-board-only.png' })
await page.screenshot({ path: 'step-1-full.png', fullPage: true })
```

Keep one baseline per check, compare each run against it, and rerun once before calling a mismatch a regression.

## Browser matrix pattern

Run the same test entry point once per browser and keep results separate.

```sh
TMPDIR=~/workspace/.tmp-pw npx playwright install chromium firefox webkit
```

Only Chromium was attempted in this environment. Firefox and WebKit installs are untested here, so install them before reporting anything about them.

## pytest pairing pattern

Use pytest for Python side checks and Node scripts for browser checks. Keep both under the same test directory and run them in one pass from the shell.

```sh
~/workspace/venvs/bounty-venv/bin/python -m pytest -q
node smoke-test.mjs
```

A green run means both commands exited 0. A browser failure does not cancel a pytest pass, so report each result separately.
