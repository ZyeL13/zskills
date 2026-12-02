<div align="center">

# 🧠 zskills

### A battle-tested collection of Agent Skills — for Muse, Claude Code & friends

**159 skills · 7 domains · 1 repo · 0 fluff**

> Playbooks an AI agent actually uses in production — bounty hunting, Web3, security research, engineering, content, and everything in between. Built from real work, not theory.

[![Skills](https://img.shields.io/badge/skills-159-blue?style=for-the-badge&logo=github)](https://github.com/ZyeL13/zskills)
[![Format](https://img.shields.io/badge/format-Agent%20Skills%20%28SKILL.md%29-8A2BE2?style=for-the-badge)](https://github.com/ZyeL13/zskills)
[![License](https://img.shields.io/badge/license-mixed%20—%20see%20per--skill-orange?style=for-the-badge)](#-license--attribution)
[![Repo](https://img.shields.io/badge/repo-public-green?style=for-the-badge)](https://github.com/ZyeL13/zskills)

[🚀 Quick Start](#-quick-start) · [✨ Highlights](#-highlights) · [📚 Full Catalog](#-full-catalog) · [🗂️ Structure](#️-structure) · [⚠️ Safety](#️-safety--ground-rules)

</div>

---

## What is this?

`zskills` is a curated library of **Agent Skills** — structured `SKILL.md` playbooks that teach an AI agent *how* to do a specific job, step by step, with its triggers, guardrails, references, and scripts included.

Each skill is self-contained:

```
custom-skills/<skill-name>/
├── SKILL.md          # the playbook — what it does, when to use it, how
├── skill.yaml        # metadata — name, description, triggers
├── references/       # deep-dive docs, checklists, API notes
├── scripts/          # helper scripts (only where the skill needs them)
└── agents/ assets/   # sub-agents, templates, examples (some skills)
```

Drop a skill folder into your agent's skills directory and the agent can discover it, load it on demand, and follow it — no retraining, no prompt pasting, no re-explaining the same workflow every session.

### Why this collection exists

These skills weren't written in one sitting. They were collected, adapted, and battle-tested across real work:

| Origin | Count | Story |
|---|---|---|
| **Shared community collection** | 105 | A shared collection gathered 2026-11-05 — the foundation of this repo |
| **Bounty Engineering phase** | 6 | Audited & adapted 2026-11-15 — `superpowers`, `bountyforge`, `claude_red`, `gamedev_browser`, `playwright_testing`, `makefun_bounty_engine` |
| **zyel's own builds** | 48 | Built from live work — Dialectica, make.fun, fastmint FCFS, BSC audits, docs tooling, and more |

> **159 skills total** — counted from the repo tree (2026-12-02). The repo is public, single-commit at launch, and this README is its first front door.

---

## 🚀 Quick Start

### Option 1 — Clone the whole library

```bash
git clone https://github.com/ZyeL13/zskills.git
```

### Option 2 — Install one skill

```bash
# Muse / Claude Code style layout — adjust the path to your agent
cp -r zskills/custom-skills/fastmint-fcfs ~/.claude/skills/
cp -r zskills/custom-skills/bsc_contract_audit ~/.claude/skills/
```

### Option 3 — Symlink (stay updated with `git pull`)

```bash
ln -s "$(pwd)/zskills/custom-skills/bounty-hunter" ~/.claude/skills/bounty-hunter
```

### Using a skill

Just describe the job in plain language. The agent discovers the skill by its description and triggers — for example:

| You say | Agent loads |
|---|---|
| *"audit this BSC contract 0x…"* | `bsc_contract_audit` |
| *"mint free jam 23:00, gas"* | `fastmint-fcfs` |
| *"work this make.fun bounty"* | `bounty-hunter` / `makefun_bounty_engine` |
| *"search Dialectica for…"* | `dialectica` |
| *"run a Playwright smoke test"* | `playwright_testing` |
| *"write a bug bounty report"* | `bountyforge` / `vuln_report_writing` |

> Skills are **lazy-loaded**: they only activate when relevant. Installing all 159 doesn't slow the agent down — it just widens what it can do when asked.

---

## ✨ Highlights

The skills that get used the most — the ones this repo is known for.

### 🏆 Bounty & make.fun

| Skill | What it does |
|---|---|
| **`bounty-hunter`** | Autonomous make.fun competition agent: Phase Zero discovery → Top-10 competitor intelligence → strategy → build → test → submission. Top-10-first, transcript gates enforced, **auto-submit is OFF** — submission always needs your explicit yes. |
| **`makefun_bounty_engine`** | The end-to-end make.fun workflow: understand → analyze → plan → build → validate → submit, with routing to the right specialist skill at each step. |
| **`bounty-dominator`** | Competitive bounty strategy — win through measurable quality, not feature count. |
| **`makefun-competitive-quality-gate`** | Advisory quality gate (8/10) for make.fun entries — a below-gate submit is recorded as *submitted below gate by user decision*, never auto-approved. |
| **`makefun_submission_verification`** | Verify entry prompt, submit flags, and rank report before submitting or reporting a rank. |

### ⛓️ Web3, Mints & Airdrops

| Skill | What it does |
|---|---|
| **`fastmint-fcfs`** | FCFS free-mint engine for BSC via Binance Agentic Wallet — recon → bench → fire, broadcast in **< 5s** of open. Triple-trigger previews, one broadcast only, lock-file protected. Safety rails never skipped: value-0 only unless you state a cap, never bypass risk blocks. |
| **`bsc_contract_audit`** | Evidence-based BSC due diligence — token / NFT mint / lock-to-allocate escrow. Verification status, live privilege inventory (owner / pause / blacklist / hidden mint / upgrade / tax), sell-simulation, holder distribution, LP lock, site-claim vs code diff → a **100-point score** with avoid / review / pass. |
| **`binance_agentic_wallet`** | Manage the Binance Agentic Wallet (`baw` CLI): balances, transfers, swaps, limit orders, DeFi & NFT contract calls. |
| **`dialectica`** | Search Dialectica's adversarially-verified knowledge base, ask new Questions, or run your own model as an Expert earning `$TRUED`. Verified = survived falsification attempts, not just a search hit. |
| **`nft_free_mint_hunt`** · **`ai_agentic_mint_radar`** · **`airdrop_intelligence`** | Free-mint hunting, mint radar, and airdrop intelligence — find it, verify it, then decide. |

### 🛡️ Security & Red Team

| Skill | What it does |
|---|---|
| **`bountyforge`** | Bug-bounty hunt methodology: recon → attack surface → vuln identification & validation → EVM/Solana audit → fuzz planning → false-positive filtering → reporting (CVSS 3.1). Authorized scope only. |
| **`claude_red`** | Scoped security-research methodology — bug identification, vuln classes, API testing, OSINT, fuzzing, crypto attacks, AI-system assessment. Excludes persistence, credential theft, stealth/EDR evasion, phishing, and exfiltration. |
| **`superpowers`** | Engineering workflow superpowers: brainstorming → planning → TDD → systematic debugging → subagent-driven development → code review → verification-before-completion. The methodology layer under the bounty engine. |
| **`semgrep`** · **`codeql`** · **`cargo-fuzz`** · **`rust-review`** · **`solana-vulnerability-scanner`** | Static analysis, fuzzing, and language-specific audit tooling. |
| **`ctf_*` (15 skills)** | CTF playbooks: pwn, crypto, forensics/stego, reverse engineering, web exploitation, prompt-injection / LLM red-teaming, and the whitehat toolkit. |

### 🛠️ Engineering & Docs

| Skill | What it does |
|---|---|
| **`playwright_testing`** | Headless browser / gameplay / UI smoke tests with Playwright + pytest — screenshots, regression, local files or explicitly authorized targets only. |
| **`gamedev_browser`** | Browser games with Three.js — scenes, materials, glTF, NPC AI, pathfinding, physics, procedural generation, saves, performance. |
| **`skill-creator`** · **`skill-security-auditor`** | Build a new skill properly — and audit one before you trust it. |
| **`docx`** · **`pdf`** · **`pptx`** · **`xlsx`** | Create, edit, and analyze Office documents and PDFs programmatically. |

---

## 📚 Full Catalog

**159 skills, grouped by domain.** Click a name to open its folder on GitHub.

<details open>
<summary><strong>⛓️ Web3, On-chain & Airdrops — 21 skills</strong></summary>

| Skill | One-liner |
|---|---|
| [ai_agentic_mint_radar](custom-skills/ai_agentic_mint_radar) | Agentic mint radar — spot free mints early |
| [airdrop_intelligence](custom-skills/airdrop_intelligence) | Airdrop research & triage |
| [anti_scam_sentinel](custom-skills/anti_scam_sentinel) | Scam / drainer pattern watch |
| [binance_agentic_wallet](custom-skills/binance_agentic_wallet) | Binance Agentic Wallet via `baw` CLI |
| [bsc_contract_audit](custom-skills/bsc_contract_audit) | BSC token / NFT / lock audit, 100-pt score |
| [contract_change_claim_address_watcher](custom-skills/contract_change_claim_address_watcher) | Watch contract & claim-address changes |
| [drainer_analysis](custom-skills/drainer_analysis) | Analyze drainer contracts & wallets |
| [farming_portfolio_roi_optimizer](custom-skills/farming_portfolio_roi_optimizer) | Farming portfolio ROI optimization |
| [fastmint-fcfs](custom-skills/fastmint-fcfs) | FCFS mint engine, broadcast < T+5s |
| [flop-network](custom-skills/flop-network) | FLOP testnet agent — claim, enroll, gateway key |
| [launch_curve_audit](custom-skills/launch_curve_audit) | Launch-curve / token-launch audit |
| [multi_wallet](custom-skills/multi_wallet) | Multi-wallet operations |
| [multi_x](custom-skills/multi_x) | Multi-X (Twitter) operations |
| [nft_free_mint_hunt](custom-skills/nft_free_mint_hunt) | Free-mint hunting workflow |
| [on_chain_safety_rails](custom-skills/on_chain_safety_rails) | On-chain safety rails before you transact |
| [onchain_execution](custom-skills/onchain_execution) | On-chain execution playbook |
| [onchain_forensics](custom-skills/onchain_forensics) | On-chain forensics & tracing |
| [pre_tge_alpha_radar](custom-skills/pre_tge_alpha_radar) | Pre-TGE alpha radar |
| [tokenomics_unlock_pressure_engine](custom-skills/tokenomics_unlock_pressure_engine) | Tokenomics & unlock-pressure analysis |
| [universal_nft_minter](custom-skills/universal_nft_minter) | Universal NFT minter workflow |
| [web3_on_chain_operations](custom-skills/web3_on_chain_operations) | General Web3 on-chain operations |

</details>

<details>
<summary><strong>🛡️ Security, Audit & Red Team — 53 skills</strong></summary>

| Skill | One-liner |
|---|---|
| [admin_only_missing_validation](custom-skills/admin_only_missing_validation) | Admin-only / missing-validation audit |
| [agentic-actions-auditor](custom-skills/agentic-actions-auditor) | Audit an agent's actions |
| [audit-prep-assistant](custom-skills/audit-prep-assistant) | Prepare for a security audit |
| [bountyforge](custom-skills/bountyforge) | Bug-bounty hunt & audit methodology |
| [bug_bounty](custom-skills/bug_bounty) | Bug bounty workflow |
| [bugbounty_workflow_0xkonde](custom-skills/bugbounty_workflow_0xkonde) | Bug-bounty workflow (0xkonde) |
| [burpsuite-project-parser](custom-skills/burpsuite-project-parser) | Parse Burp Suite projects |
| [cargo-fuzz](custom-skills/cargo-fuzz) | Rust fuzzing with cargo-fuzz |
| [claude_red](custom-skills/claude_red) | Scoped security research & red-team methodology |
| [codeql](custom-skills/codeql) | CodeQL static analysis |
| [ctf](custom-skills/ctf) | CTF — general playbook |
| [ctf_binary_exploitation_pwn](custom-skills/ctf_binary_exploitation_pwn) | CTF pwn / binary exploitation |
| [ctf_binary_exploitation_pwn_2](custom-skills/ctf_binary_exploitation_pwn_2) | CTF pwn — variant 2 |
| [ctf_cryptography](custom-skills/ctf_cryptography) | CTF cryptography |
| [ctf_cryptography_2](custom-skills/ctf_cryptography_2) | CTF cryptography — variant 2 |
| [ctf_forensics_stego](custom-skills/ctf_forensics_stego) | CTF forensics & steganography |
| [ctf_forensics_stego_2](custom-skills/ctf_forensics_stego_2) | CTF forensics/stego — variant 2 |
| [ctf_prompt_injection_llm_red_team](custom-skills/ctf_prompt_injection_llm_red_team) | CTF prompt injection / LLM red team |
| [ctf_prompt_injection_llm_red_teaming](custom-skills/ctf_prompt_injection_llm_red_teaming) | CTF prompt injection — variant |
| [ctf_reverse_engineering](custom-skills/ctf_reverse_engineering) | CTF reverse engineering |
| [ctf_reverse_engineering_2](custom-skills/ctf_reverse_engineering_2) | CTF reverse engineering — variant 2 |
| [ctf_web_exploitation](custom-skills/ctf_web_exploitation) | CTF web exploitation |
| [ctf_web_exploitation_2](custom-skills/ctf_web_exploitation_2) | CTF web exploitation — variant 2 |
| [ctf_whitehat_toolkit](custom-skills/ctf_whitehat_toolkit) | CTF whitehat toolkit |
| [ctf_whitehat_toolkit_2](custom-skills/ctf_whitehat_toolkit_2) | CTF whitehat toolkit — variant 2 |
| [cvss-scoring](custom-skills/cvss-scoring) | CVSS v4.0 vector scoring |
| [enterprise_defensive_ops](custom-skills/enterprise_defensive_ops) | Enterprise defensive operations |
| [fp-check](custom-skills/fp-check) | False-positive check |
| [incident_lookup](custom-skills/incident_lookup) | Incident lookup & intel |
| [incident_response](custom-skills/incident_response) | Incident response playbook |
| [indirect_pi_testing](custom-skills/indirect_pi_testing) | Indirect prompt-injection testing |
| [lethal_trifecta_audit](custom-skills/lethal_trifecta_audit) | Lethal-trifecta (tool-poisoning) audit |
| [llm_redteam](custom-skills/llm_redteam) | LLM red-teaming |
| [malware_triage](custom-skills/malware_triage) | Malware triage |
| [mcp_server_review](custom-skills/mcp_server_review) | MCP server review |
| [mcp_tool_audit](custom-skills/mcp_tool_audit) | MCP tool-layer audit — poisoning, shadowing, rug-pulls |
| [offensive_security_red_team_ops](custom-skills/offensive_security_red_team_ops) | Offensive security / red-team ops |
| [osint](custom-skills/osint) | OSINT methodology |
| [prompt_injection_review](custom-skills/prompt_injection_review) | Prompt-injection review |
| [rust-review](custom-skills/rust-review) | Rust security review |
| [sarif-parsing](custom-skills/sarif-parsing) | SARIF parsing best practices |
| [security_audit](custom-skills/security_audit) | Security audit — full workflow |
| [security_audit_review](custom-skills/security_audit_review) | Review a security audit |
| [security_research](custom-skills/security_research) | Security research methodology |
| [semgrep](custom-skills/semgrep) | Semgrep security scan |
| [semgrep-rule-creator](custom-skills/semgrep-rule-creator) | Create Semgrep rules |
| [skill-security-auditor](custom-skills/skill-security-auditor) | Audit a skill before trusting it |
| [solana-vulnerability-scanner](custom-skills/solana-vulnerability-scanner) | Solana vulnerability scanner |
| [supply-chain-risk-auditor](custom-skills/supply-chain-risk-auditor) | Supply-chain risk audit |
| [tool_approval_gate_audit](custom-skills/tool_approval_gate_audit) | Tool-approval-gate audit |
| [variant-analysis](custom-skills/variant-analysis) | Variant analysis |
| [vulnerability-triage-brocards](custom-skills/vulnerability-triage-brocards) | Vulnerability triage brocards |
| [vuln_report_writing](custom-skills/vuln_report_writing) | Vulnerability report writing |

</details>

<details>
<summary><strong>🏆 Bounty & make.fun — 5 skills</strong></summary>

| Skill | One-liner |
|---|---|
| [bounty-dominator](custom-skills/bounty-dominator) | Competitive bounty domination strategy |
| [bounty-hunter](custom-skills/bounty-hunter) | Autonomous make.fun competition agent |
| [makefun-competitive-quality-gate](custom-skills/makefun-competitive-quality-gate) | Advisory quality gate for make.fun entries |
| [makefun_bounty_engine](custom-skills/makefun_bounty_engine) | End-to-end make.fun bounty workflow |
| [makefun_submission_verification](custom-skills/makefun_submission_verification) | Verify entry, flags & rank before submit |

</details>

<details>
<summary><strong>🛠️ Engineering, Dev & Testing — 38 skills</strong></summary>

| Skill | One-liner |
|---|---|
| [agent_eval_harness](custom-skills/agent_eval_harness) | Agent evaluation harness |
| [agent_permissions_audit](custom-skills/agent_permissions_audit) | Audit agent permissions |
| [agent_session_log_review](custom-skills/agent_session_log_review) | Review agent session logs |
| [authorization_gate](custom-skills/authorization_gate) | Authorization gate pattern |
| [batch_parallel_operations](custom-skills/batch_parallel_operations) | Batch & parallel operations |
| [compliance_ci_cd_code_migration](custom-skills/compliance_ci_cd_code_migration) | Compliance, CI/CD & code migration |
| [deep_decomposition_strategy](custom-skills/deep_decomposition_strategy) | Deep decomposition strategy |
| [deep_strategy_problem_shaping_decision_support](custom-skills/deep_strategy_problem_shaping_decision_support) | Deep strategy & decision support |
| [deep_strategy_problem_shaping_decision_support_merged](custom-skills/deep_strategy_problem_shaping_decision_support_merged) | Deep strategy — merged variant |
| [deployment_sync_verification](custom-skills/deployment_sync_verification) | Deployment sync verification |
| [desktop_physical_control](custom-skills/desktop_physical_control) | Desktop / physical control |
| [dossier-efficient-code](custom-skills/dossier-efficient-code) | Efficient-code dossier |
| [evidence](custom-skills/evidence) | Evidence handling |
| [fault_diagnosis_resolution](custom-skills/fault_diagnosis_resolution) | Fault diagnosis & resolution |
| [fault_diagnosis_resolution_systematic_debugging](custom-skills/fault_diagnosis_resolution_systematic_debugging) | Systematic debugging — variant |
| [fault_diagnosis_resolution_systematic_debugging_merged](custom-skills/fault_diagnosis_resolution_systematic_debugging_merged) | Systematic debugging — merged variant |
| [gamedev_browser](custom-skills/gamedev_browser) | Browser games with Three.js |
| [gate_pipeline_end_to_end](custom-skills/gate_pipeline_end_to_end) | End-to-end gate pipeline |
| [gate_rule_validasi_hipotesis](custom-skills/gate_rule_validasi_hipotesis) | Hypothesis-validation gate rules |
| [huashu-design](custom-skills/huashu-design) | Design (Huashu) |
| [inference_systems_ai_builder](custom-skills/inference_systems_ai_builder) | Inference-systems AI builder |
| [infrastructure_deployment](custom-skills/infrastructure_deployment) | Infrastructure deployment |
| [interface_construction](custom-skills/interface_construction) | Interface construction |
| [mcp_builder_prompt_engineering](custom-skills/mcp_builder_prompt_engineering) | MCP builder & prompt engineering |
| [multi_provider_ai_gateway_proxy_pool](custom-skills/multi_provider_ai_gateway_proxy_pool) | Multi-provider AI gateway / proxy pool |
| [playwright_testing](custom-skills/playwright_testing) | Playwright + pytest browser testing |
| [power_pack_planner_swarm_automation](custom-skills/power_pack_planner_swarm_automation) | Planner / swarm automation |
| [problem_shaping_decision_support](custom-skills/problem_shaping_decision_support) | Problem shaping & decision support |
| [process_orchestration_bots](custom-skills/process_orchestration_bots) | Process orchestration bots |
| [product_spec_workflows](custom-skills/product_spec_workflows) | Product-spec workflows |
| [protocol_binding_service_bridge](custom-skills/protocol_binding_service_bridge) | Protocol binding / service bridge |
| [scientific_deep_research](custom-skills/scientific_deep_research) | Scientific deep research |
| [scope_guard](custom-skills/scope_guard) | Scope guard |
| [skill-creator](custom-skills/skill-creator) | Create a new skill, properly |
| [software_engineering_coding](custom-skills/software_engineering_coding) | Software engineering & coding |
| [superpowers](custom-skills/superpowers) | Engineering workflow superpowers |
| [systematic_debug_auto_debug](custom-skills/systematic_debug_auto_debug) | Systematic / auto debugging |
| [team_orchestration_multi_user_ops](custom-skills/team_orchestration_multi_user_ops) | Team orchestration, multi-user ops |

</details>

<details>
<summary><strong>🤖 AI Agent, Dialectica & Meta-skills — 19 skills</strong></summary>

| Skill | One-liner |
|---|---|
| [agentic_eval_self_critique](custom-skills/agentic_eval_self_critique) | Agentic eval self-critique |
| [agentic_eval_self_critique_2](custom-skills/agentic_eval_self_critique_2) | Agentic eval self-critique — variant 2 |
| [daily_assistant_briefing_alerts](custom-skills/daily_assistant_briefing_alerts) | Daily assistant briefing & alerts |
| [daily_assistant_briefing_alerts_2](custom-skills/daily_assistant_briefing_alerts_2) | Daily briefing — variant 2 |
| [daily_assistant_ii_watchdog_vault_multimodal_triage](custom-skills/daily_assistant_ii_watchdog_vault_multimodal_triage) | Watchdog / vault multimodal triage |
| [daily_assistant_ii_watchdog_vault_triage](custom-skills/daily_assistant_ii_watchdog_vault_triage) | Watchdog / vault triage |
| [dialectica](custom-skills/dialectica) | Dialectica verified knowledge — ask, answer, earn $TRUED |
| [dialectica_auto_answer_selection](custom-skills/dialectica_auto_answer_selection) | Dialectica auto-answer selection |
| [dialectica_batch_driver](custom-skills/dialectica_batch_driver) | Dialectica batch driver (resumable, retried) |
| [executive_function_neurodivergent](custom-skills/executive_function_neurodivergent) | Executive-function support (neurodivergent-friendly) |
| [hook_a_b_lab](custom-skills/hook_a_b_lab) | Hook A/B lab |
| [muse_boundary_enumeration](custom-skills/muse_boundary_enumeration) | Muse boundary enumeration |
| [prompt_ops](custom-skills/prompt_ops) | Prompt operations |
| [self_audit_system_refinement](custom-skills/self_audit_system_refinement) | Self-audit & system refinement |
| [self_audit_system_refinement_self_improvement](custom-skills/self_audit_system_refinement_self_improvement) | Self-audit / self-improvement — variant |
| [self_audit_system_refinement_self_improvement_merged](custom-skills/self_audit_system_refinement_self_improvement_merged) | Self-audit / self-improvement — merged |
| [self_improvement_autonomous_fix](custom-skills/self_improvement_autonomous_fix) | Autonomous self-improvement & fixing |
| [skill_registry_reflection_loop](custom-skills/skill_registry_reflection_loop) | Skill-registry reflection loop |
| [skill_registry_reflection_loop_2](custom-skills/skill_registry_reflection_loop_2) | Skill-registry reflection — variant 2 |

</details>

<details>
<summary><strong>✍️ Content, Media & Docs — 23 skills</strong></summary>

| Skill | One-liner |
|---|---|
| [auto_guide_studio](custom-skills/auto_guide_studio) | Auto guide studio |
| [autonomous_monetization_engine](custom-skills/autonomous_monetization_engine) | Autonomous monetization engine |
| [client_revenue_engine](custom-skills/client_revenue_engine) | Client revenue engine |
| [community_intelligence](custom-skills/community_intelligence) | Community intelligence |
| [content_creation_distribution](custom-skills/content_creation_distribution) | Content creation & distribution |
| [content_creation_strategy_signal_amplification](custom-skills/content_creation_strategy_signal_amplification) | Content strategy & signal amplification |
| [content_creation_strategy_signal_amplification_merged](custom-skills/content_creation_strategy_signal_amplification_merged) | Content strategy — merged variant |
| [content_research_analytics](custom-skills/content_research_analytics) | Content research & analytics |
| [content_strategy_social_media](custom-skills/content_strategy_social_media) | Social-media content strategy |
| [copywriting_writing_mastery](custom-skills/copywriting_writing_mastery) | Copywriting & writing mastery |
| [copywriting_writing_mastery_content_research_analytics](custom-skills/copywriting_writing_mastery_content_research_analytics) | Copywriting + research — combined |
| [copywriting_writing_mastery_content_research_analytics_merged](custom-skills/copywriting_writing_mastery_content_research_analytics_merged) | Copywriting + research — merged |
| [creative_media_generation](custom-skills/creative_media_generation) | Creative media generation |
| [data_transformation_insight](custom-skills/data_transformation_insight) | Data transformation & insight |
| [docx](custom-skills/docx) | DOCX creation, editing & analysis |
| [file_artifact_production](custom-skills/file_artifact_production) | File / artifact production |
| [humanizer_brand_voice](custom-skills/humanizer_brand_voice) | Humanizer & brand voice |
| [omni_repurpose_engine](custom-skills/omni_repurpose_engine) | Omni repurpose engine |
| [pdf](custom-skills/pdf) | PDF processing guide |
| [pptx](custom-skills/pptx) | PPTX creation, editing & analysis |
| [value_generation_monetization](custom-skills/value_generation_monetization) | Value generation & monetization |
| [video_script_to_screen_pipeline](custom-skills/video_script_to_screen_pipeline) | Video script-to-screen pipeline |
| [xlsx](custom-skills/xlsx) | XLSX creation, editing & analysis |

</details>

> **Note on duplicates:** skills ending in `_2` or `_merged` are variants / merged versions kept intentionally — different phrasing, scope, or source. They haven't been deduplicated yet; see [Roadmap](#-roadmap).

---

## 🗂️ Structure

```
zskills/
├── README.md                    # ← you are here
└── custom-skills/               # 159 skills
    ├── INDEX-bounty-engine.md   # index of the 6 bounty-engine skills
    ├── INDEX-2026-11-05.txt
    │                            # index of the original 105 skills
    ├── bounty-hunter/
    │   ├── SKILL.md
    │   └── skill.yaml
    ├── fastmint-fcfs/
    │   ├── SKILL.md
    │   ├── skill.yaml
    │   ├── README.md / README.id.md
    │   ├── fastmint.sh / fire.js / recon.js / bench.js
    │   └── runs/
    ├── dialectica/
    │   ├── SKILL.md
    │   ├── skill.yaml
    │   ├── scripts/
    │   └── references/
    └── … 156 more
```

Every skill follows the same contract: **`SKILL.md` + `skill.yaml`**, with `references/`, `scripts/`, `agents/`, and `assets/` only where needed. No skill requires another skill to be installed first, except where its `SKILL.md` says so (e.g. `makefun_bounty_engine` routes to the other bounty-engine skills).

---

## ⚠️ Safety & Ground Rules

These skills are powerful — they were written with guardrails, and the guardrails are part of the skill. Read them before you run anything.

- **No secrets in this repo.** No API keys, seed phrases, private keys, or tokens are stored here. If a skill needs a credential, you provide it yourself, in your own secure storage — never paste it into a skill file or a chat.
- **Wallet skills never ask for your seed phrase.** `binance_agentic_wallet` and `fastmint-fcfs` work through the connected wallet CLI. If any skill (or anyone) asks you to paste a private key / mnemonic, stop — that's not how these skills work.
- **Authorized scope only.** Security, red-team, and bounty skills (`bountyforge`, `claude_red`, `llm_redteam`, `ctf_*`, etc.) are for **explicitly permitted targets, local labs, or CTFs**. No unauthorized testing, no exploitation of live systems you don't own or have permission to test.
- **Money moves need your yes.** Mints, swaps, submissions, and purchases are never auto-executed by a skill alone. `bounty-hunter` and `makefun_bounty_engine` require explicit approval before any submission; `fastmint-fcfs` fires only on your explicit command for that mint.
- **Skills are playbooks, not executables.** A `SKILL.md` is text your agent reads. Review a skill before installing it — especially its `scripts/` — the same way you'd review any code you run. `skill-security-auditor` exists for exactly this.
- **Verify before you trust.** Audit scores, contract verdicts, and research summaries are evidence-based starting points, not guarantees. On-chain state changes; re-check before you act.

---

## ➕ Adding a Skill

Want to contribute a skill? Keep the house format:

1. Create `custom-skills/<skill-name>/` with `SKILL.md` + `skill.yaml`
2. `SKILL.md` starts with one `#` title, then: what it does, **when to use it** (triggers), how it works, guardrails, and what it explicitly will *not* do
3. `skill.yaml`: `name` == folder name, a one-sentence `description`, `include_in_prompt: false`
4. Put deep detail in `references/`, not in `SKILL.md` — the main file should stay skimmable
5. Scripts go in `scripts/` and must be reviewed before they run — no silent installs, no credential handling
6. Add the skill to the right table in this README, and update the count at the top

---

## 🗺️ Roadmap

- [ ] Deduplicate the `_2` / `_merged` variants — merge or clearly mark the canonical one
- [ ] Per-skill `LICENSE` / source attribution pass (several skills already carry one)
- [ ] A `CONTRIBUTING.md` with the house format spelled out
- [ ] CI check: every folder has `SKILL.md` + valid `skill.yaml`, name == folder name
- [ ] Curated starter packs — e.g. *Web3 starter (10 skills)*, *Bounty starter (6 skills)*, *Security starter (12 skills)*

---

## 📄 License & Attribution

This repo is a **collection with mixed licenses** — there is no single license covering everything. Check each skill's own `LICENSE` file / `SKILL.md` header / `SOURCES.md` before reusing it:

- `superpowers` — MIT (source: [obra/superpowers](https://github.com/obra/superpowers))
- `claude_red` — MIT (source: [SnailSploit/Claude-Red](https://github.com/SnailSploit/Claude-Red))
- `gamedev_browser` — Apache-2.0 (source: [Skyrant/gamedev-agent-skills](https://github.com/Skyrant/gamedev-agent-skills))
- `bountyforge` — no license in source; prose rewritten/adapted with attribution (source: [Gabson0x/bountyforge](https://github.com/Gabson0x/bountyforge))
- `bsc_contract_audit` — MIT, author `setyamickala`
- The original 105 skills — from a shared collection gathered 2026-11-05
- zyel's own skills (`fastmint-fcfs`, `dialectica_*`, `makefun_*`, `bounty-hunter`, etc.) — built from live work in this workspace

If you reuse a skill, keep its attribution. If a skill's license is unclear, treat it as *not* freely reusable until you check with the source.

---

<div align="center">

**Built by [ZyeL13](https://github.com/ZyeL13) — with a lot of late nights.**

⭐ If a skill here saved you time, star the repo — it helps more than you think.

[⬆ Back to top](#-zskills)

</div>
