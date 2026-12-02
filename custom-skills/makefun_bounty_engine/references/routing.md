# Skill routing table

Activate only the skills listed for the bounty type. Do not activate unrelated skills.

| Bounty type | Skills to activate |
| --- | --- |
| General coding | superpowers |
| Bug bounty | bountyforge + claude_red |
| Smart contract audit | bountyforge + claude_red |
| AI security | claude_red + superpowers |
| Three.js FPS | gamedev_browser + playwright_testing |
| Chess engine | superpowers + gamedev_browser + pytest |
| Browser game | gamedev_browser + playwright_testing |
| Performance optimization | superpowers + gamedev_browser |
| Technical reporting | bountyforge + superpowers |

- Every name in the table is an installed skill, except pytest, which is the test runner in `~/workspace/venvs/bounty-venv`. The `claude_red` rows use its crypto-attacks and ai-security references; the `gamedev_browser` rows use its game-AI, Three.js, and physics references.

- Resolve each name with `muse.skill_search` before you use it.

- Treat a name that describes a domain rather than one installed skill as a pointer to the closest installed skill covering that domain and record the substitution in your working notes.

- When a bounty spans two types, use the union of the listed skills and still leave every other skill inactive.

- Revisit the routing choice when Step 2 analysis changes the engineering domain and record the change in your working notes.
