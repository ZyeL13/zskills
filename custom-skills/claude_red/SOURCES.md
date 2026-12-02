# Sources and adaptation record

## Source

- Repository: SnailSploit/Claude-Red (https://github.com/SnailSploit/Claude-Red)
- Commit: fd81441b613c7d4fab39256720a31c96859d138b
- License: MIT (Copyright (c) 2024-2025 SnailSploit / Kai Aizen)
- Adaptation date: 2026-11-15
- Adapted by: manual rewrite into the house skill format for the MUSE BOUNTY ENGINEERING mission, Phase 2

## Module map

- Bug identification came from Skills/fuzzing/offensive-bug-identification/SKILL.md
- Vulnerability classes came from Skills/fuzzing/offensive-vuln-classes/SKILL.md
- API security came from Skills/api/offensive-api-security/SKILL.md
- API abuse came from Skills/api/offensive-api-abuse/SKILL.md
- OSINT methodology came from Skills/recon/offensive-osint-methodology/SKILL.md
- Fuzzing came from Skills/fuzzing/offensive-fuzzing/SKILL.md
- Crypto attacks came from Skills/crypto/offensive-crypto-attacks/SKILL.md
- AI security came from Skills/ai/offensive-ai-security/SKILL.md
- Reporting came from Skills/utility/offensive-reporting/SKILL.md

## How the adaptation was done

- Each source file was read in full and rewritten as condensed methodology, not copied verbatim.
- Claude Code frontmatter, trigger phrases, and roleplay preambles were removed.
- Cross-references to out-of-scope modules in the source repo were removed.
- The installer script install.sh was never run, and no source script was executed.
- The converter script convert_skills.py was read for reference only and was not run.
- No tool, command, or script from the source material was executed during adaptation, so commands in the references are documented patterns to verify on the test system, not verified runs.
- No secrets, keys, tokens, passwords, or wallet material appear in this skill.

## Excluded content log

- Persistence mechanisms were dropped from the vulnerability classes and bug identification modules, including a Secure Boot case study framed around long-term persistence and a firmware implant mention.
- Credential theft material was dropped, including a credential harvesting case study, credential brute-force scripting, and MLOps attacks that assumed compromised or stolen keys.
- Stealth tradecraft was dropped, including sock-puppet creation guidance and an evasion pointer in the bug identification module.
- EDR evasion material was dropped, including the EDR engine fuzzing subsection, the EDR driver research subsection, and a vulnerable-driver abuse section.
- Phishing material was dropped, including the phishing example chain in the reporting module, which was replaced with an in-scope API chain.
- Data exfiltration material was dropped, including exfiltration chaining in the AI security module, bulk-harvest framing in pagination testing, webhook data interception, and a cross-site WebSocket test page that forwarded received data to an external log.
- Face search tooling was dropped from the OSINT module.
- Verbatim prompt-injection and jailbreak example payloads, bypass recipes, and fake authorization payloads were dropped from the AI security module, which keeps category names and defensive test areas only.
- Exploit weaponization and packaging guidance was dropped from the bug identification module, which stops at lab proof-of-concept confirmation.
