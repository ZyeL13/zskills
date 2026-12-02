# Camera and Input

Adapted from skills/disciplines/camera-systems with references/follow-and-framing.md, and skills/disciplines/input-systems with references/buffering-and-accessibility.md, in the source repo recorded in SOURCES.md. Source examples were GDScript with Unity equivalents. The code here is JavaScript written for browser games, using Three.js cameras and DOM input APIs.

## Decide what the camera serves

- Let the genre set the camera rules: a platformer leads the jump and shows hazards, a top-down view centers with a deadzone, a third-person view orbits with collision, and a first-person view handles look only.

- Update the camera after the target moves, in the late step after movement and physics resolve, because following before the target moves yields a one-frame lag jitter.

- Verify by moving the target at low and high frame rates, into corners and walls, and at the level edges, and confirm no jitter, no view past the bounds, and smooth stops.

## Smooth with frame-rate independent math

- Move the camera toward the target with exponential smoothing, using a factor of `1 - exp(-rate * dt)` with a rate near 5 to 12, because a fixed lerp factor such as 0.1 is per-frame and changes feel with frame rate.

```js
function smoothFollow(current, target, rate, dt, out) {
  const t = 1 - Math.exp(-rate * dt);
  return out.copy(current).lerp(target, t);
}
```

- Never use a constant lerp factor per frame for follow or look smoothing, because it smooths faster at higher frame rates and feels different on every machine.

- Reset smoothing state on teleport or respawn, either with an intentional hard cut or a fast ease, because letting a large smoothing distance play out whips the camera across the level.

## Add a deadzone and look-ahead

- Add a deadzone so tiny target movements do not nudge the camera, and only follow once the target leaves the zone, because a camera that twitches with every micro-movement causes nausea.

- Lead the action with look-ahead by offsetting the camera target in the direction of motion or facing, eased in and out so it does not whip.

```js
// Focus moves only by the overflow beyond the deadzone, per axis, then leads motion.
function cameraTarget(focus, targetPos, velocity, deadzone, lookAhead, out) {
  const toX = targetPos.x - focus.x;
  const toY = targetPos.y - focus.y;
  focus.x += Math.max(Math.abs(toX) - deadzone.x, 0) * Math.sign(toX);
  focus.y += Math.max(Math.abs(toY) - deadzone.y, 0) * Math.sign(toY);
  const speed = velocity.length();
  const lead = speed > 0
    ? velocity.clone().normalize().multiplyScalar(lookAhead)
    : new THREE.Vector3();
  return out.copy(focus).add(lead);
}
```

- Pick a box or circular deadzone deliberately, because they feel different, and clamp the focus to the level bounds while accounting for the viewport half-size, so the view rather than the center stays inside.

## Build a third-person orbit camera

- Orbit with yaw and pitch on a rig, clamp pitch to about plus or minus 80 degrees so the camera never flips over the top, and pull the camera in with a ray when geometry blocks it.

```js
// Yaw and pitch on a pivot, with a raycast that shortens the boom on collision.
let yaw = 0;
let pitch = -0.3;
const boomLength = 6;
const raycaster = new THREE.Raycaster();

function updateOrbitCamera(camera, pivot, targets) {
  const offset = new THREE.Vector3(0, 0, boomLength)
    .applyEuler(new THREE.Euler(pitch, yaw, 0, 'YXZ'));
  const desired = pivot.clone().add(offset);
  const direction = desired.clone().sub(pivot).normalize();
  raycaster.set(pivot, direction);
  raycaster.far = boomLength;
  const hits = raycaster.intersectObjects(targets, false);
  const distance = hits.length > 0 ? Math.max(hits[0].distance - 0.3, 0.5) : boomLength;
  camera.position.copy(pivot).addScaledVector(direction, distance);
  camera.lookAt(pivot);
}

document.addEventListener('mousemove', (event) => {
  if (document.pointerLockElement) {
    yaw -= event.movementX * 0.002;
    pitch = Math.max(-1.4, Math.min(1.4, pitch - event.movementY * 0.002));
  }
});
```

- Never let the camera clip through walls in third person, and prefer the occlusion ray over hoping level geometry stays out of the way.

## Build a first-person look controller

- Drive look from raw mouse deltas under pointer lock, clamp pitch, and keep movement integration on delta time, because look tied to frame rate changes sensitivity with FPS.

```js
// Pointer lock look: yaw on the player, pitch on the camera, both clamped.
const player = new THREE.Object3D();
const camera = new THREE.PerspectiveCamera(75, 16 / 9, 0.1, 100);
player.add(camera);

let lookYaw = 0;
let lookPitch = 0;

document.addEventListener('mousemove', (event) => {
  if (document.pointerLockElement !== renderer.domElement) return;
  lookYaw -= event.movementX * 0.002;
  lookPitch = Math.max(-1.45, Math.min(1.45, lookPitch - event.movementY * 0.002));
  player.rotation.y = lookYaw;
  camera.rotation.x = lookPitch;
});

renderer.domElement.addEventListener('click', () => {
  renderer.domElement.requestPointerLock();
});
```

- Expose field of view and sensitivity as options, because fixed values cause motion sickness and accessibility failures.

- Expose screen shake as an additive offset applied after smooth follow, never as an input to the follow target, because shake driving the target makes follow and shake fight.

## Map inputs to named actions

- Never wire gameplay to raw keys. Map physical inputs to named actions such as `jump`, `interact`, and `move`, and let gameplay read actions, because that indirection gives rebinding, multi-device support, and accessibility almost for free.

```js
class InputMap {
  constructor() {
    this.bindings = new Map();
    this.held = new Set();
    this.pressed = new Set();
    window.addEventListener('keydown', (e) => {
      if (!e.repeat) this.pressed.add(e.code);
      this.held.add(e.code);
    });
    window.addEventListener('keyup', (e) => this.held.delete(e.code));
  }
  bind(action, codes) { this.bindings.set(action, codes); }
  isHeld(action) {
    return (this.bindings.get(action) ?? []).some((c) => this.held.has(c));
  }
  isPressed(action) {
    return (this.bindings.get(action) ?? []).some((c) => this.pressed.has(c));
  }
  endFrame() { this.pressed.clear(); }
}

const input = new InputMap();
input.bind('jump', ['Space', 'KeyW']);
input.bind('moveLeft', ['KeyA', 'ArrowLeft']);
input.bind('moveRight', ['KeyD', 'ArrowRight']);
```

- Use edge checks for discrete actions such as jump and interact, and held checks for continuous actions such as move and aim, because confusing the two causes double-fires or missed presses.

- Poll held state in the physics step for consistent movement, and capture discrete presses so none are missed between frames.

## Filter analog input with a radial deadzone

- Apply a radial deadzone on the stick vector length, not per axis, and rescale so motion ramps from zero at the deadzone edge, because per-axis deadzones carve a square hole and snap movement to the axes.

```js
function applyDeadzone(x, y, dead = 0.2, sensitivity = 1.0) {
  const mag = Math.hypot(x, y);
  if (mag < dead) return { x: 0, y: 0 };
  const scaled = Math.pow((mag - dead) / (1 - dead), sensitivity);
  return { x: (x / mag) * scaled, y: (y / mag) * scaled };
}
```

- Read gamepads through the Gamepad API each frame, apply the same deadzone, and track the last-used device so UI prompts swap between key names and gamepad glyphs.

## Add buffering and coyote time

- Remember a pressed action for about 0.12 seconds so a slightly early press still fires, and allow a jump for about 0.10 seconds after leaving a ledge, because players clearly pressed jump even when the physics says otherwise.

```js
const BUFFER_WINDOW = 0.12;
const COYOTE_WINDOW = 0.10;
let bufferTimer = 0;
let coyoteTimer = 0;

function physicsStep(dt, isOnFloor) {
  bufferTimer -= dt;
  coyoteTimer = isOnFloor ? COYOTE_WINDOW : coyoteTimer - dt;
  if (input.isPressed('jump')) bufferTimer = BUFFER_WINDOW;
  if (bufferTimer > 0 && coyoteTimer > 0) {
    velocity.y = JUMP_VELOCITY;
    bufferTimer = 0;
    coyoteTimer = 0;
  }
}
```

- Consume both timers when the jump fires so it triggers exactly once, and tune the windows by feel rather than widening them until jumps fire from clearly wrong states.

## Make rebinding first-class

- Provide a capture UI that records the next physical input, detect conflicts across actions, persist bindings, and always offer a reset to defaults.

```js
function rebind(inputMap, action, code) {
  for (const [other, codes] of inputMap.bindings) {
    if (other !== action && codes.includes(code)) return false;
  }
  inputMap.bind(action, [code]);
  saveBindings(inputMap);
  return true;
}
```

- Never let the player unbind a key they need to reach the menu without an alternative, and guarantee a way back to defaults from every screen.

- Offer remapping, toggle versus hold options, and sensitivity settings, and avoid required simultaneous presses, because fixed controls lock players out.
