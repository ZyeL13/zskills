# Physics and Collision

Adapted from skills/disciplines/physics-tuning and its references/timestep-and-ccd.md in the source repo recorded in SOURCES.md. Source examples were GDScript with Unity equivalents. The code here is JavaScript written for browser games. Three.js has no built-in physics, so this module covers the loop and the tuning rules that apply whether you hand-roll arcade collision or use a physics library the project already specifies.

## Run physics on a fixed timestep

- Simulate at a constant rate such as 50 to 60 Hz, because a fixed step makes integration and collisions consistent while a variable step makes the same scene behave differently at 30 and 144 FPS.

- Put all simulation work in the fixed step and use only that step delta for integration, forces, and collision reads, never the render frame delta.

- Clamp giant frame deltas and cap the step count per frame, because a hitch that requests dozens of steps makes the game slower still, in the spiral of death.

```js
const PHYSICS_HZ = 60;
const FIXED_DT = 1 / PHYSICS_HZ;
const MAX_STEPS = 5;
let accumulator = 0;

function frame(renderDt) {
  accumulator += Math.min(renderDt, FIXED_DT * MAX_STEPS);
  let steps = 0;
  while (accumulator >= FIXED_DT && steps < MAX_STEPS) {
    storePreviousState();
    physicsStep(FIXED_DT);
    accumulator -= FIXED_DT;
    steps += 1;
  }
  const alpha = accumulator / FIXED_DT;
  render(interpolateStates(alpha));
}
```

- Accept that zero, one, or several physics steps per frame is normal and correct, and interpolate the visual transform between the previous and current physics states by the leftover fraction.

```js
// Interpolate positions linearly and rotations spherically.
function interpolateStates(alpha) {
  return {
    position: prevPos.clone().lerp(currPos, alpha),
    quaternion: prevQuat.clone().slerp(currQuat, alpha)
  };
}
```

- Expect up to one physics step of latency from interpolation, and prefer it over visible stutter when the render rate and the physics rate differ.

## Keep simulation and rendering separate

- Apply forces, integrate velocity, and resolve collisions only in the fixed step, and let the render frame only draw the interpolated result.

- Treat movement that depends on frame rate as a loop bug first, and check whether forces or integration leaked into the render callback before tuning any constant.

- Update cameras after movement and physics resolve, so the camera never lags one frame behind the target.

## Stop tunneling

- Recognize tunneling when a small fast body passes through a thin collider between steps, because discrete collision only tests positions once per step.

- Sweep fast bodies along their motion and catch the first contact, using a raycast from the previous position to the new position when you hand-roll collision, or the continuous collision mode of the physics library when the project has one.

```js
// Swept check with a Three.js raycaster: cast along the motion, not from rest.
function sweptHit(raycaster, from, to, targets) {
  const direction = to.clone().sub(from);
  const distance = direction.length();
  if (distance === 0) return null;
  raycaster.set(from, direction.normalize());
  raycaster.far = distance;
  const hits = raycaster.intersectObjects(targets, false);
  return hits.length > 0 ? hits[0] : null;
}
```

- Cap maximum velocity so one step moves less than the thinnest wall, following the rule that speed divided by physics rate stays below the thinnest collider thickness.

- Enable swept or continuous checks only on bodies that need them, such as bullets and fast balls, because sweeping costs more than discrete checks.

- Thicken thin walls or raise the physics rate as complementary fixes when a cap alone does not hold.

## Tune bodies for feel

- Treat mass as relative weight in collisions, not as fall speed, because gravity accelerates all masses equally, and shape fall feel with drag and a per-object gravity multiplier instead.

- Set drag so objects stop in a believable time, set restitution between 0 and 1 for bounce, and set friction for surface grip, keeping those values in the material or body config rather than scattered through code.

- Keep mass ratios modest, near 1 to 10 where you can, because extreme ratios such as a feather under a boulder are inherently unstable.

- Raise solver iterations when stacks explode or joints jitter, and enable sleeping with sane thresholds so resting bodies stop simulating and stop micro-jittering, while making sure gameplay-critical bodies wake on collisions and applied forces.

## Control who collides with whom

- Use layers and masks as named constants, where a body sits on its layers and scans the layers in its mask, and verify both directions of every pair.

```js
const LAYER = Object.freeze({
  WORLD: 1 << 0,
  PLAYER: 1 << 1,
  ENEMY: 1 << 2,
  PICKUP: 1 << 3
});

function canCollide(a, b) {
  return (a.mask & b.layer) !== 0 && (b.mask & a.layer) !== 0;
}
```

- Keep a named layer table, never magic numbers, and check the full matrix when a pair fails to interact, because a one-directional setup where only one side scans the other is a common silent failure.

- In Three.js, use `Raycaster.layers` with the same bitmask idea to limit raycasts to the layers a query should hit.

## Hand-roll simple arcade collision

- Use sphere and axis-aligned box tests for simple browser games, and resolve overlap by pushing the mover out along the smallest penetration axis before applying velocity.

- Separate horizontal and vertical resolution for character movement, so landing on ground does not cancel sideways motion and hitting a wall does not cancel falling.

- Add small input buffering and coyote time windows at the controller layer for forgiving jumps, as described in `camera-input.md`, rather than bending the physics step to fake them.

## Verify stability

- Play at low and high frame rates and under CPU load, throw fast objects at thin walls, stack and shove bodies, and confirm resting bodies sleep without twitching.

- Work through the stability checklist on every physics change: fixed step with interpolation, clamped deltas and step counts, swept checks and speed caps on fast bodies, modest mass ratios, enough solver iterations, sleeping enabled, and the layer matrix verified in both directions.
