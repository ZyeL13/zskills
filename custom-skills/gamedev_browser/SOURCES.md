# Sources and adaptation record

## Source

- Repository: https://github.com/Skyrant/gamedev-agent-skills.git
- Commit: 7eb1b53305fab881f4758e2eff2e371cd7869221
- License: Apache License, Version 2.0 (see LICENSE in the source repo)
- Copyright notice in the source repo: Copyright 2026 Abhishek Barali and the awesome-gamedev-agent-skills contributors
- Adaptation date: 2026-11-15
- Adapted by: Muse (MUSE BOUNTY ENGINEERING mission, Phase 2, Workstream 4), approved by the user on 2026-11-15

## Count note

The task brief described the source repo as having 74 skills. At the recorded commit the repo contains 76 SKILL.md files under skills/, and this record accounts for all 76: 14 adapted, 62 skipped.

## Adapted (14 source skills)

Each source skill below was read in full and rewritten into the house format. Engine-specific examples in GDScript, C#, and Python were translated to JavaScript for browser use. No source file was copied verbatim. Reference subfiles of the adapted skills were used as background and are listed with their parent skill.

- skills/web-engines/threejs-scene-setup (plus references/scene-graph.md) -> references/threejs-scene.md
- skills/web-engines/threejs-materials-lighting (plus references/materials-lights-table.md) -> references/threejs-materials-lighting.md
- skills/web-engines/threejs-gltf-loading (plus references/loaders-and-animation.md) -> references/threejs-gltf.md
- skills/disciplines/game-ai (plus references/pathfinding.md and references/behavior-trees.md) -> references/game-ai-pathfinding.md
- skills/disciplines/ai-behavior-trees-utility-ai (plus references/behavior-tree-core.md, references/utility-ai-system.md, references/practical-examples.md, references/best-practices-and-pitfalls.md) -> references/behavior-trees-utility-ai.md
- skills/disciplines/physics-tuning (plus references/timestep-and-ccd.md) -> references/physics-collision.md
- skills/disciplines/procedural-gen (plus references/noise.md and references/dungeon-generation.md) -> references/procedural-generation.md
- skills/disciplines/level-design (plus references/pacing-and-flow.md) -> references/level-design.md
- skills/disciplines/game-ui-ux (plus references/layout-and-flow.md) -> references/game-ui.md
- skills/disciplines/performance-optimization (plus references/profiling-and-budgets.md) -> references/performance.md
- skills/disciplines/camera-systems (plus references/follow-and-framing.md) -> references/camera-input.md
- skills/disciplines/input-systems (plus references/buffering-and-accessibility.md) -> references/camera-input.md
- skills/disciplines/save-systems (plus references/versioning-and-migration.md) -> references/save-systems.md
- skills/genres/fps-shooter (plus references/shooting-and-feel.md) -> references/fps-shooter.md

## Skipped (62 source skills)

Skipped means nothing from the skill was copied or adapted, not even as a reference. Reasons follow the task scope: browser and Three.js only, for browser-based game bounties.

### Godot (16): skipped, non-browser engine, out of scope by task

- skills/godot/godot-2d-movement
- skills/godot/godot-3d-essentials
- skills/godot/godot-animation
- skills/godot/godot-audio
- skills/godot/godot-csharp
- skills/godot/godot-export
- skills/godot/godot-gdscript
- skills/godot/godot-gdscript-headless-testing
- skills/godot/godot-multiplayer
- skills/godot/godot-nodes-scenes
- skills/godot/godot-physics
- skills/godot/godot-resources
- skills/godot/godot-shaders
- skills/godot/godot-signals-groups
- skills/godot/godot-tilemap
- skills/godot/godot-ui-control

### Unity (8): skipped, non-browser engine, out of scope by task

- skills/unity/unity-animation
- skills/unity/unity-build-pipeline
- skills/unity/unity-csharp-scripting
- skills/unity/unity-input-system
- skills/unity/unity-navmesh
- skills/unity/unity-physics
- skills/unity/unity-scriptableobjects
- skills/unity/unity-tilemap-2d

### Unreal (6): skipped, non-browser engine, out of scope by task

- skills/unreal/unreal-behavior-trees
- skills/unreal/unreal-blueprints
- skills/unreal/unreal-cpp-gameplay
- skills/unreal/unreal-enhanced-input
- skills/unreal/unreal-niagara
- skills/unreal/unreal-packaging

### Phaser and PixiJS (3): skipped, out of scope by task even though browser based

- skills/web-engines/phaser-arcade-physics
- skills/web-engines/phaser-core
- skills/web-engines/pixijs-rendering

### Other non-browser engines (12): skipped, out of scope

- skills/ebitengine/ebitengine-game
- skills/other-engines/bevy-ecs
- skills/other-engines/defold-core
- skills/other-engines/love2d-core
- skills/other-engines/pygame-core
- skills/other-engines/roblox-characters
- skills/other-engines/roblox-datastores
- skills/other-engines/roblox-luau
- skills/other-engines/roblox-networking
- skills/other-engines/roblox-physics
- skills/other-engines/roblox-studio-workflow
- skills/other-engines/roblox-ui

### Engine-neutral disciplines outside the named scope (5): skipped

- skills/disciplines/audio-design: audio design was not in the named scope
- skills/disciplines/create-game-assets: asset generation workflow was not in the named scope
- skills/disciplines/dialogue-systems: dialogue systems were not in the named scope
- skills/disciplines/game-feel: game feel and juice was not in the named scope, and the FPS module covers hit feedback only as far as the fps-shooter source defines it
- skills/disciplines/shader-programming: custom shader programming was not in the named scope, and the materials module stays with built-in Three.js materials

### Genres other than FPS (8): skipped, genre-specific patterns beyond the FPS, chess, strategy, and simulation objective

- skills/genres/card-game
- skills/genres/platformer
- skills/genres/puzzle
- skills/genres/roguelike
- skills/genres/rpg
- skills/genres/survival-crafting
- skills/genres/tower-defense
- skills/genres/visual-novel

### Publishing and process workflows (4): skipped, publishing workflows are out of scope for bounty game building and evaluation

- skills/workflows/game-jam
- skills/workflows/itch-publish
- skills/workflows/prototype-fast
- skills/workflows/steam-publish

## What was not carried over

- No scripts were copied. The adapted subset contains no scripts, only Markdown. Scripts exist only in skipped skills and were not read for reuse, executed, or installed.
- No install commands from the source repo were run. The repo was already cloned for review and was not re-cloned.
- No router, plugin manifest, agent definition, or Claude Code specific file was carried over, because the house format does not use them.
- Source frontmatter was stripped. House SKILL.md files carry no frontmatter, and metadata lives in skill.yaml.
- Cross-references to skipped engine skills were removed or replaced with the browser equivalent in this skill. Where a source pattern named a Godot, Unity, or Unreal API, the adapted text states the engine-neutral rule and the JavaScript or Three.js form instead.
- No secrets, keys, tokens, passwords, or wallet material appear in this skill. A scan of the adapted subset for credential handling, exfiltration, phone-home behavior, and instruction overrides found nothing of that kind. The only matches were benign prose: the words "secret paths" in level design and a warning against storing secrets in save files.

## License note

This skill is a derivative adaptation of Apache-2.0 licensed material. Keep this file with the skill so the source, commit, and license stay traceable. If you change the adapted content, note the change and the date here.
