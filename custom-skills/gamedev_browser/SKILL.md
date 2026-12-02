# Browser Game Development with Three.js

Build browser-based 3D games with Three.js and plain JavaScript, from a working scene to tuned gameplay systems. Patterns target Three.js r186. Read the installed `three` version before changing an existing project, because examples and addons move across releases, and preserve a pinned release unless migration is requested.

This skill covers browser games only. It has no Godot, Unity, Unreal, Phaser, or PixiJS material. If the bounty or project uses one of those engines, say so and stop instead of forcing a Three.js approach onto it.

## Plan the game before writing code

- State the core loop in one sentence, naming the verb the player repeats and what confirms success, before you write any game code.

- Prototype the core loop first with placeholder geometry and no art, and confirm it plays before you add content, models, or polish.

- Separate simulation from rendering. Run gameplay and physics on a fixed timestep, render through interpolation or the latest state, and never let frame rate change movement speed or AI decisions. See `references/physics-collision.md` for the accumulator loop.

- Keep decision, steering, and pathfinding as separate layers. A decision layer outputs an intent such as a target position, the pathfinder turns it into waypoints, and steering follows the waypoints. See `references/game-ai-pathfinding.md`.

- Generate into plain data first and render second. Level layouts, terrain heightmaps, and loot tables live in arrays or grids that a separate pass draws, so generation stays testable without a renderer. See `references/procedural-generation.md`.

- Size every level dimension from measured player metrics such as run speed, jump height, and jump distance, and keep those constants beside the level data. See `references/level-design.md`.

- Build levels as a blockout of untextured primitives at correct scale, playtest the blockout, and dress it only after it plays well.

- Never submit a bounty, publish a build, or spend money from this skill alone. Building and evaluating the game is the work here. Submission needs its own explicit approval.

## Build the Three.js foundation

- Load Three.js as an ES module with an import map that maps both `three` and `three/addons/`, or use a bundler such as Vite and skip the import map. Since r147 Three.js ships ES modules only, so old `<script src="three.min.js">` tutorials do not apply.

- Create the scene, camera, and renderer trio, add one mesh, and confirm something actually renders before adding systems. Use an unlit material first to verify geometry, then add lights. See `references/threejs-scene.md`.

- Drive the loop with `renderer.setAnimationLoop` and a `THREE.Timer` for delta time. `THREE.Clock` is deprecated since r183.

- Handle resize by updating the camera aspect, calling `updateProjectionMatrix`, and resizing the renderer, and cap the pixel ratio near 2 so high density screens do not tank performance.

- Dispose geometries, materials, and textures you no longer use, or the page leaks GPU memory over a session. See `references/threejs-scene.md`.

- Pick materials by need, light every lit material, and enable shadows in all three places (renderer, light, and mesh). See `references/threejs-materials-lighting.md`.

- Load models as glTF or GLB with `GLTFLoader`, play clips with one `AnimationMixer` per animated root, and advance the mixer with delta seconds every frame. See `references/threejs-gltf.md`.

## Implement gameplay systems

- Choose the AI decision model by complexity. Use a finite state machine for two to five states with obvious transitions, a behavior tree for many prioritized and interruptible behaviors, and utility scoring for graded trade-offs such as target choice. See `references/behavior-trees-utility-ai.md`.

- Path on the right graph and recompute sparingly. Use A* on a grid or waypoint graph for discrete worlds, recompute on a timer or when the goal moves, and follow cached waypoints in between. See `references/game-ai-pathfinding.md`.

- Run physics on a fixed step, apply forces and read collisions only in that step, and stop fast bodies tunneling with swept checks or a speed cap. Three.js has no built-in physics, so hand-roll simple arcade collision or use the physics library the project already specifies. See `references/physics-collision.md`.

- Own your randomness with one seeded generator passed everywhere, validate every generated layout for reachability before play, and tune with the seed fixed. See `references/procedural-generation.md`.

- Pace levels as a deliberate tension curve with rests, teach each mechanic in a safe space before testing it under pressure, and validate that gates never soft-lock the critical path. See `references/level-design.md`.

- Build game UI as a DOM overlay with anchors and flexible layout, never absolute pixels, drive the HUD from events rather than per-frame polling, and model screens as a stack with push and pop. See `references/game-ui.md`.

- Smooth cameras with frame-rate independent exponential smoothing, update the camera after the target moves, clamp pitch, and keep the camera inside level bounds. See `references/camera-input.md`.

- Map physical inputs to named actions and let gameplay read actions only, use edge checks for discrete actions and held checks for continuous ones, and add small input buffering and coyote time windows for forgiving feel. See `references/camera-input.md`.

- Save plain versioned data, never live objects, write through a backup so a crash cannot destroy the only copy, and load defensively with migration and validation. See `references/save-systems.md`.

- For an FPS, wire the controller, camera, shooting model, weapons, health, enemy AI, feedback, and objectives as one system, and tune damage, fire rate, and health together through time-to-kill. See `references/fps-shooter.md`.

## Tune performance and verify

- Measure before you optimize. Profile first, find the single biggest cost, fix that one thing, and re-measure on the same scene before moving on. Never report a fix as faster without numbers.

- State the frame target as a budget, such as 60 FPS meaning 16.67 ms per frame, decide whether the CPU or the GPU is the bottleneck, and fix the bottleneck side only. See `references/performance.md`.

- Pool frequently spawned objects instead of creating and destroying them in hot loops, share materials and textures so meshes batch, and avoid per-frame allocations that cause garbage collection hitches.

- Verify by observation and report what you actually saw. Move at low and high frame rates, watch AI reach goals without sticking, throw fast objects at thin walls, resize across aspect ratios, and save, quit, relaunch, and load.

- When you evaluate someone else's game code, check the same things this skill teaches. Name the file and line for each finding, separate verified behavior from what you could not run, and never claim a playtest you did not perform.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for reading bounty repositories, files, and issues when the game lives in a repo.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Three.js docs](https://threejs.org/docs/) for the API reference of the installed release. Carry the installed version into the check and verify the class or method exists in that release before using it.

- [Three.js manual](https://threejs.org/manual/) for guided fundamentals and worked examples. Carry the specific task, such as shadows or animation, into the check and verify the example matches the installed release.

## Alternatives for better results

- When the bounty allows plain 2D or a single-file game with no 3D rendering, build it with the DOM and Canvas instead of Three.js, and keep the gameplay systems in this skill while dropping the rendering modules.

- When the game needs authoritative multiplayer, keep simulation authority on a server and treat the browser as a rendering client, because browser state is player controlled and cannot be trusted.
