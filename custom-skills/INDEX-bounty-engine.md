# Bounty Engine Skill Index

Installed 2026-11-15 (Phase 2 of the MUSE BOUNTY ENGINEERING mission, approved by zyel 2026-11-15 16:03 WIB). Phase 1 audit: `~/workspace/bounty-engine/audit-phase1-2026-11-15.md`. Review clones (read-only sources, `--depth 1`): `~/workspace/skill-review/`.

All six skills use the house format (`SKILL.md` with no frontmatter + `skill.yaml`, `include_in_prompt: false`, lazy-loaded via `muse.skill_search`). No existing skill was overwritten. Total: 71 files, 469,181 bytes (~458 KB).

## 1. superpowers

- Path: `~/workspace/custom-skills/superpowers/` (23 files, 188,205 bytes)
- Source: https://github.com/obra/superpowers — commit `22f0b463e7a5e579904dd6211a520321035526f7`, MIT license
- Dependencies: none installed. Six inspected bash helper scripts ship in `scripts/` (`task-brief`, `sdd-workspace`, `sdd-repo`, `review-package`, `task-start`, `task-done`); git worktrees assumed for the worktree workflow.
- Activation triggers: brainstorming, architecture/implementation planning, test-driven development, systematic debugging, subagent-driven development, code review, verification before completion, any multi-step coding task.
- Adapted: 13 of 15 source skills (brainstorming, writing-plans, TDD, systematic-debugging, executing-plans, subagent-driven-development incl. parallel dispatch, requesting/receiving code review, verification-before-completion, git worktrees, finishing-a-branch, writing-skills rewritten for house format). `claude`-CLI/slash-command/hook/MCP references rewritten to generic agent-tool terms; coercive "must invoke" bootstrap language stripped.
- Skipped: `diagnosing-superpowers` (no Muse transcript equivalent), `hooks/`, all plugin manifests, `index.js`, top-level `scripts/`, brainstorming visual-companion server (persistent HTTP listener; replaced with text sketches + artifacts), `render-graphs.js`, `find-polluter.sh` (technique described generically).
- Overlap notes: deeper methodology than the thin Olivia checklists `software_engineering_coding`, `systematic_debug_auto_debug`, `fault_diagnosis_resolution` (+merged), `deep_decomposition_strategy`, `product_spec_workflows`, `agentic_eval_self_critique`. Prefer `superpowers` for bounty engineering work; the older skills remain for their narrow triggers.

## 2. bountyforge

- Path: `~/workspace/custom-skills/bountyforge/` (11 files, 69,781 bytes)
- Source: https://github.com/Gabson0x/bountyforge — commit `068399d6309b58d413daeb5b14ac691301302373`, NO LICENSE (all prose rewritten/adapted with attribution; no verbatim bulk copy, no scripts copied)
- Dependencies: none installed. DEFERRED (all verified missing 2026-11-15): forge, cast, solc, slither, aderyn, echidna, medusa, anchor, cargo, nmap, nuclei, subfinder, ffuf, gobuster. Documented in `references/deferred-tooling.md` with an ask-before-install rule. Fuzz/static-analysis/active-scan sections are plans with explicit blockers until tooling exists.
- Activation triggers: authorized bug bounty hunt, reconnaissance + attack-surface analysis, vulnerability identification/validation, EVM or Solana smart-contract audit, fuzz planning, false-positive filtering, vulnerability reporting.
- Adapted: methodology, recon, web/API vuln classes (~30, check-plus-proof-plus-false-positive, no payload catalog), EVM audit, Solana audit, invariant fuzz workflow, validation gates, reporting (incl. CVSS 3.1, platform adaptations).
- Skipped/stripped: Wild Mode payload-first doctrine + Godmod persona (conflicts with authorized-scope rule); OPSEC, OOB infrastructure, exploit generation, bulk payload/WAF-bypass catalogs; Move/TON/Cosmos/Near/Cardano checklists, meme-coin audit, triage-marketplace workflow, cloud-sandbox vectors; paid scanning MCP + hosted sandbox; 106 KB CWE base + ~2 MB case files condensed to family checklists. All 31 `tools/` scripts inspected; none copied (active exploitation, credential handling, Claude-Code state-bus orchestration, or unrunnable without absent toolchains).
- Overlap notes: overlaps `bug_bounty`, `bugbounty_workflow_0xkonde`, `security_research`, `security_audit_review`, `bsc_contract_audit`, `admin_only_missing_validation`, `drainer_analysis`. `bountyforge` is the primary hunt/audit methodology for bounty work; `bsc_contract_audit` stays the specialist for BSC token/NFT due diligence.

## 3. claude_red

- Path: `~/workspace/custom-skills/claude_red/` (12 files, 89,811 bytes)
- Source: https://github.com/SnailSploit/Claude-Red — commit `fd81441b613c7d4fab39256720a31c96859d138b`, MIT license
- Dependencies: none. No tool/command from the source was executed; SKILL.md instructs verifying tool availability and flags on the test system. CVE summaries are condensed teaching summaries; verify against advisories before citing.
- Activation triggers: authorized-scope security research, bug identification, vulnerability classes, API security/abuse testing, OSINT methodology, fuzzing, cryptographic attacks, AI-system security assessment, security finding reports — only on explicitly permitted targets, local labs, or CTFs.
- Adapted (9 modules only, manually rewritten, not verbatim): offensive-bug-identification, offensive-vuln-classes, offensive-api-security, offensive-api-abuse, offensive-osint-methodology, offensive-fuzzing, offensive-crypto-attacks, offensive-ai-security, offensive-reporting. `install.sh` never run; `convert_skills.py` read for reference only.
- Excluded (never copied; full log in `SOURCES.md` + per-file notes): persistence, credential theft, stealth, EDR evasion, phishing, data exfiltration — including mixed-content sections cut from otherwise-allowed modules (EDR subsections, weaponization/packaging, NTLM harvesting case study, brute-force/harvest scripts, sock-puppet guidance, verbatim injection/jailbreak payloads, system-prompt extraction how-to).
- Overlap notes: overlaps `offensive_security_red_team_ops`, `llm_redteam`, the 11 `ctf_*` skills, `osint`, `security_research`. `claude_red` is the scoped, exclusion-clean reference; the older skills contain broader material that was NOT re-vetted here.

## 4. gamedev_browser

- Path: `~/workspace/custom-skills/gamedev_browser/` (16 files, 96,514 bytes)
- Source: https://github.com/Skyrant/gamedev-agent-skills — commit `7eb1b53305fab881f4758e2eff2e371cd7869221`, Apache-2.0 license (NOTICE: copyright 2026 Abhishek Barali and contributors)
- Dependencies: none. Markdown-only; no scripts. Three.js API claims (r186 patterns) taken from source, NOT independently re-verified against threejs.org; the skill instructs checking the installed `three` version and docs links before use. No physics library is named or endorsed.
- Activation triggers: browser-based game with Three.js (FPS, chess, strategy, simulation), scene setup, materials/lighting, glTF loading, NPC/enemy AI, behavior trees/utility AI, pathfinding, physics + collision, procedural generation, level design, game UI, camera/input, saves, performance optimization.
- Adapted: 14 of 76 source skills (repo actually holds 76 SKILL.md files, not 74 as briefed). GDScript/C#/Python examples rewritten as JavaScript; engine API references replaced with engine-neutral rules + Three.js/DOM forms. All 54 fenced JS blocks pass `node --check` (parse-only; runtime untested).
- Skipped (62): Godot 16, Unity 8, Unreal 6, Phaser 2, PixiJS 1, other engines 12 (Ebitengine, Bevy, Defold, LÖVE, pygame, Roblox), engine-neutral disciplines outside scope 5 (audio, assets, dialogue, game-feel, shaders), non-FPS genres 8, publishing workflows 4. Full per-path list in `SOURCES.md`.
- Overlap notes: no direct overlap — this filled a genuine gap. Adjacent only: `huashu-design` (visual design, not game logic), `interface_construction`.

## 5. playwright_testing

- Path: `~/workspace/custom-skills/playwright_testing/` (4 files, 13,888 bytes)
- Source: written fresh from Playwright's documented model (no source repo; operational playbook, not copied docs).
- Dependencies: Playwright **1.65.1** installed at `~/workspace/bounty-engine/playwright-env/` (Node v24.22.1). **Chromium NOT installed**: 3 download attempts from `cdn.playwright.dev` failed (connection drops partway through the ~199 MB download; target Chrome for Testing / Headless Shell 159.0.8154.6, revision v1255). Cache `~/.cache/ms-playwright/` is empty except `.links`. Retry command + `TMPDIR` workaround recorded in the skill. Headless launch test FAILED as expected (browser executable missing); the smoke script parses and runs up to `launch()`. **pytest 9.2.0** installed in dedicated venv `~/workspace/venvs/bounty-venv` (Python 3.12.3; smoke run 2 passed). `~/workspace/venvs/sq-alpha-venv` untouched.
- Activation triggers: headless browser tests, gameplay smoke tests, UI interaction tests, screenshot capture, regression testing, browser compatibility checks — against local files or explicitly authorized targets only.
- Fallback: Muse's own browser tools (read-only checks; no clicks, forms, local files, or gameplay). Local browser testing is NOT usable until a Chromium download completes.
- Overlap notes: no direct overlap — genuine gap filled.

## 6. makefun_bounty_engine

- Path: `~/workspace/custom-skills/makefun_bounty_engine/` (5 files, 10,982 bytes)
- Source: written fresh from the mission spec (no source repo).
- Dependencies: the other five skills above, via the routing table. Routed names resolve through `muse.skill_search`; when a routed name has no installed match, use the closest installed skill and record the substitution.
- Activation triggers: make.fun coding bounty, end-to-end bounty workflow (understand, analyze, plan, build, validate, submission preparation).
- Encoded: all 6 workflow steps; the 9-row routing table; the 7 independent-evaluation QC questions + defect loop; hard rules (no submission without explicit approval, no win/acceptance claim without official confirmation, no wallet connect/sign, no spending/API credits, no secret exposure, never read the two mode-600 make.fun files). References the `~/workspace/makefun/` layout, account @eager-lynx-72, and environment limits (no Docker, tight RAM, 512M `/tmp`).
- Overlap notes: none. Adjacent: `bugbounty_workflow_0xkonde` covers security-program bounties, a different bounty type.

## Verification (2026-11-15, coordinator)

- All 6 dirs contain `SKILL.md` (no frontmatter, one `#` title) + valid `skill.yaml` (`name` == folder name, category `Work and knowledge`, `include_in_prompt: false`) — checked by command.
- All 6 rank #1 in `muse.skill_search` for their domain queries (engineering methodology, bug bounty/audit, offensive security, Three.js game dev, Playwright testing, make.fun workflow).
- All 4 review-clone SHAs re-verified and matching.
- Read-only dry run of the `makefun_bounty_engine` workflow (steps 1–3 + QC checklist) against `~/workspace/makefun/comp-tiny-chess-01.json` + `req-tiny-chess-01.json` completed with no code changes, no submission, no wallet ops; `~/workspace/makefun/` mtimes unchanged. Findings: routing table names two descriptors ("Game AI", "testing") that are not installed skill names (substitution rule covers it); transcript-bundle capture must start at build time, not at submission prep, or the transcript gates (`thinking_reproduces`, `thinking_revised`, `thinking_fresh`) cannot be satisfied retroactively; grade-local reproduction needs Docker, which this VM lacks; spec deadlines are UTC and must be converted to WIB explicitly.

## Storage

- Skills: ~458 KB. Review clones: ~40 MB. Playwright env: ~19 MB. bounty-venv: ~30 MB. Total new footprint ≈ 90 MB against 148 GB free.
