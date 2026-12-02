# Level Design

Adapted from skills/disciplines/level-design and its references/pacing-and-flow.md in the source repo recorded in SOURCES.md. Source examples were GDScript data sketches. The data here is JavaScript written for browser games.

## Derive metrics first

- Measure the character once, including run speed, maximum jump height, maximum jump distance, reach, and camera range, and size every gap, ledge, and corridor in those units.

```js
const METRICS = Object.freeze({
  runSpeed: 6.0, // metres per second
  maxJumpHeight: 2.0, // metres at the peak of a full jump
  maxJumpDistance: 4.5 // metres of a running jump
});
const SAFE_GAP = METRICS.maxJumpDistance * 0.7; // comfortable, not pixel-perfect
const HARD_GAP = METRICS.maxJumpDistance * 0.95; // a deliberate skill check
```

- Lock the metrics before building geometry, and re-derive gaps when the jump changes, because a platform placed one unit past the maximum jump distance is impossible while one at the safe gap is fair.

- Keep the metric constants beside the level data so designers and code agree, and place required jumps at the safe gap while reserving the hard gap for optional rewards.

## Block out before dressing

- Build the whole level from untextured primitives at correct scale, validate flow, sightlines, and reachability while changes are cheap, and add no art yet.

- Play the blockout, fix the blockout, and only dress the level when it plays well, because detailing an unvalidated layout wastes the most expensive work on geometry you will change.

- In Three.js, build blockouts from boxes, planes, and cylinders with flat unlit materials, and keep them in a separate group you can hide or replace when art arrives.

## Define the critical path

- Define the critical path from start to goal and the golden path you expect most players to take, then layer optional and secret paths off it.

- Model the level as rooms with gated connections, and validate that the goal is reachable with the keys and abilities the player can actually obtain in order.

```js
const ROOMS = {
  entry: { exits: [{ to: 'hall_1' }] },
  hall_1: {
    exits: [
      { to: 'vista', needs: 'double_jump' },
      { to: 'side_room' }
    ]
  },
  side_room: { exits: [{ to: 'hall_1' }], grants: 'double_jump' },
  vista: { exits: [{ to: 'boss', needs: 'red_key' }] }
};

function canReachGoal(rooms, start, goal, startingItems = new Set()) {
  const items = new Set(startingItems);
  const visited = new Set();
  const queue = [start];
  while (queue.length > 0) {
    const name = queue.shift();
    if (name === goal) return true;
    if (visited.has(name)) continue;
    visited.add(name);
    const room = rooms[name];
    if (room.grants) items.add(room.grants);
    for (const exit of room.exits) {
      if (!exit.needs || items.has(exit.needs)) queue.push(exit.to);
    }
  }
  return false;
}
```

- Treat a gate that needs an ability obtainable only past the gate as a soft-lock, and prove the key and ability order with a reachability check, not just raw connectivity.

- Telegraph one-way drops and other irreversible moves, because unmarked drops strand or surprise players.

## Pace the experience

- Author the level as a sequence of beats with an intended intensity from 0 to 1, and read the intensity column top to bottom to confirm it rises overall but dips for rests.

```js
const BEATS = [
  { room: 'entry', type: 'teach', intensity: 0.1 },
  { room: 'hall_1', type: 'combat', intensity: 0.5 },
  { room: 'vista', type: 'rest', intensity: 0.1 },
  { room: 'gauntlet', type: 'combat', intensity: 0.8 },
  { room: 'save_room', type: 'rest', intensity: 0.2 },
  { room: 'boss', type: 'climax', intensity: 1.0 }
];
```

- Alternate tension and rest in a deliberate curve, because wall-to-wall combat numbs the player, and place a breather and a save point before the climax.

- Drive spawns and music intensity from the beat data when the game supports it, so the pacing curve stays explicit and reviewable before rooms are built.

## Teach, then test

- Introduce each mechanic in a safe space, let the player practice it, then test it under pressure, following an introduce, develop, twist, and test loop.

- Let difficulty rise in a sawtooth rather than a straight line, with each new mechanic resetting pressure briefly while the player learns it.

- Never introduce a hazard for the first time in a lethal spot, because players who meet a mechanic only under pressure read the death as unfair.

## Guide without walls

- Guide with light, leading lines, color, and landmarks rather than walls, and draw the eye toward the path with the brightest or most distinct element in view.

- Gate with intent using locks and keys, abilities, and one-way drops to control order and pacing, and keep every gate readable from the moment the player sees it.

- Watch real players during playtests and note where they get lost, stuck, bored, or killed unfairly, then fix the blockout and test again before dressing.

## Review the blockout

- Check that every gap and ledge matches the locked metrics, the critical path validates with keys and abilities in order, and the pacing curve dips for rests.

- Check that each mechanic is taught before it is tested, that guidance points toward the golden path, and that no corridor is narrower than the camera needs.

- Check 3D-specific issues such as sightlines that reveal the goal too early, vertical spaces the camera cannot frame, and drops the player cannot see before committing.
