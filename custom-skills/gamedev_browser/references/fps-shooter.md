# FPS Shooter

Adapted from skills/genres/fps-shooter and its references/shooting-and-feel.md in the source repo recorded in SOURCES.md. The source was a compositional playbook over engine skills. This module composes the browser modules in this skill, with shooting code in JavaScript using Three.js raycasting.

## Know the core loop

- Build around one micro-loop: scan, acquire a target, aim and fire, confirm the kill through feedback, then reposition, reload, or advance.

- Treat the aim-and-fire feel as the whole experience, because responsive look, clear hit feedback, and a death that reads instantly decide whether the guns feel good.

## Build the must-have systems

- Build a first-person controller with WASD movement, mouse look under pointer lock, gravity, and jump or crouch, following `camera-input.md` for look and `physics-collision.md` for the fixed step.

- Build a camera at eye height with configurable field of view and sensitivity plus a recoil kick, following `camera-input.md`.

- Build a shooting model with hitscan raycasts, projectiles, or both, feeding one impact path for feedback so every shot confirms the same way.

- Build weapons with damage, fire rate, magazine, reload, and switching, and health with hit and headshot multipliers and death, shared by the player and enemies.

- Build enemy AI as perceive, alert, attack, and search, with cover use and reaction delays, following `game-ai-pathfinding.md` and `behavior-trees-utility-ai.md`.

- Build feedback for every shot: hitmarkers, impact particles or decals, hit sounds, screen shake, and a distinct kill confirm, because no feedback leaves players unable to tell whether shots land.

- Build objectives beyond shooting, such as clear, capture, survive, or escort, because shooting without a goal empties quickly.

## Tune the design knobs together

- Tune time-to-kill as one system across damage, fire rate, and health, because tuning any one alone breaks the balance the other two set.

- Use hitscan for flick aim and projectiles for lead and dodge play, and pick deliberately per weapon rather than mixing both without intent.

- Apply damage falloff so hitscan weapons cannot snipe across the map, keeping full damage to about 20 metres and reaching a floor by about 60 metres.

- Set the headshot multiplier near 1.5 to 2.0 times damage to reward skill without making body shots pointless.

- Use a fixed, learnable recoil pattern rather than pure random kick, and keep the first shot accurate, because random recoil feels uncontrollable and unfair.

- Grow spread while firing and recover it over time, so sustained fire suppresses laser accuracy without punishing the opening shot.

- Treat reload as a vulnerability window, and balance fire rate, magazine size, and reload time as the rhythm and downtime of each weapon.

- Always expose field of view and sensitivity as options, and add aim assist magnetism or slowdown near targets for gamepad parity.

## Fire a hitscan shot

- Cast from the camera along its forward vector with spread applied, take the first hit, scale damage by range and headshot, and spawn impact feedback at the hit point.

```js
const raycaster = new THREE.Raycaster();

function fireHitscan(camera, shootables, options) {
  const direction = new THREE.Vector3();
  camera.getWorldDirection(direction);
  applySpread(direction, options.currentSpread);
  raycaster.set(camera.getWorldPosition(new THREE.Vector3()), direction);
  raycaster.far = options.range;
  const hits = raycaster.intersectObjects(shootables, true);
  if (hits.length === 0) return;
  const hit = hits[0];
  let damage = options.baseDamage * falloff(hit.distance, 20, 60, 0.4);
  if (hit.object.userData.isHead) damage *= options.headshotMult;
  hit.object.userData.actor?.takeDamage(damage);
  spawnImpactFx(hit.point, hit.face?.normal ?? new THREE.Vector3(0, 1, 0));
}

function falloff(distance, near, far, floor) {
  if (distance <= near) return 1;
  if (distance >= far) return floor;
  const t = (distance - near) / (far - near);
  return 1 + (floor - 1) * t;
}
```

- Keep one impact path for hitscan and projectiles, so decals, sounds, and hitmarkers stay consistent no matter which weapon fired.

## Fire a projectile shot

- Spawn a moving body at the muzzle with velocity along the camera forward vector, deal damage on its own collision, and despawn it after its lifetime so shots never live forever.

```js
function fireProjectile(pool, muzzle, camera, options) {
  const projectile = pool.acquire();
  const direction = new THREE.Vector3();
  camera.getWorldDirection(direction);
  projectile.position.copy(muzzle.getWorldPosition(new THREE.Vector3()));
  projectile.velocity.copy(direction).multiplyScalar(options.speed);
  projectile.lifetime = options.range / options.speed;
  projectile.damage = options.baseDamage;
  projectile.onHit = (other, point) => {
    other.takeDamage(projectile.damage);
    spawnImpactFx(point, new THREE.Vector3(0, 1, 0));
    pool.release(projectile);
  };
}
```

- Pool projectiles following `performance.md`, and sweep fast projectiles against thin geometry following `physics-collision.md`, because discrete checks let them tunnel.

## Balance with time-to-kill math

- Compute shots to kill and time-to-kill from health, damage, and fire rate together, remembering the first shot lands at time zero.

```js
function timeToKill(targetHp, damagePerShot, fireRatePerSecond) {
  const shotsToKill = Math.ceil(targetHp / damagePerShot);
  return (shotsToKill - 1) / fireRatePerSecond;
}
```

- Treat too-low time-to-kill as twitchy and unfair and too-high time-to-kill as spongy, and adjust the trio together until the feel matches the intended lethality.

## Avoid the common failures

- Never tie look to frame rate or leave movement unscaled by delta time, because sensitivity then changes with FPS.

- Never ship pure random recoil or spread, hitscan without falloff, or shooting without hit feedback, because each one breaks trust in the core loop.

- Never trust the client in multiplayer, because it invites cheating and shot disputes, and keep authority server-side with lag compensation handled by the netcode layer, which this skill does not cover.

- Verify aim feel with a prototype before building content, and tune recoil, spread, and time-to-kill by playing the prototype, not by reading the numbers alone.
