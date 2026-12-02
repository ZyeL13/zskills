# Game AI and Pathfinding

Adapted from skills/disciplines/game-ai and its references/pathfinding.md and references/behavior-trees.md in the source repo recorded in SOURCES.md. Source examples were engine-neutral pseudocode and GDScript. The code here is JavaScript written for browser games, using plain vectors so it works with or without Three.js.

## Separate decide, steer, and path

- Keep three layers decoupled. The decision layer picks a target, the pathfinder produces waypoints, and steering follows them.

- Let the decision layer output an intent such as a target position or an action, and never let it move the agent directly, because mixed layers turn every behavior change into a movement bug.

- Choose the decision model by complexity. Use a finite state machine for two to five states with obvious transitions, a behavior tree for many prioritized and interruptible behaviors, and utility scoring for graded trade-offs. See `behavior-trees-utility-ai.md` for the behavior tree and utility runtimes.

## Build a finite state machine

- Give each state enter, update, and exit steps, let update return the next state or null to stay, and keep transition logic inside the states or in a table.

```js
// Each state owns one behavior. The machine owns the current state.
class ChaseState {
  enter(agent) {}
  update(agent, dt) {
    if (!agent.canSee(agent.target)) return new PatrolState();
    agent.moveToward(agent.target.position, dt);
    return null;
  }
  exit(agent) {}
}

class StateMachine {
  constructor(initial) { this.current = initial; }
  tick(agent, dt) {
    const next = this.current.update(agent, dt);
    if (next) {
      this.current.exit(agent);
      next.enter(agent);
      this.current = next;
    }
  }
}
```

- Never scatter `if state === ...` checks through gameplay code, because that recreates the mess a state machine exists to prevent.

- Return a running or multi-frame action state explicitly, and add a stuck timeout that forces a repath or a state change, so agents never grind into walls forever.

## Steer with seek and arrive

- Steer with forces, not teleports. Compute a desired velocity toward the target, subtract the current velocity, and clamp the result to a maximum force.

```js
// Seek: accelerate toward a target at full speed.
function seek(pos, vel, target, maxSpeed, maxForce) {
  const desired = target.clone().sub(pos).normalize().multiplyScalar(maxSpeed);
  return desired.sub(vel).clampLength(0, maxForce);
}

// Arrive: like seek, but ramp speed down inside slowRadius so it stops cleanly.
function arrive(pos, vel, target, maxSpeed, maxForce, slowRadius) {
  const offset = target.clone().sub(pos);
  const dist = offset.length();
  if (dist < 0.001) return vel.clone().negate();
  const ramped = maxSpeed * Math.min(dist / slowRadius, 1);
  const desired = offset.divideScalar(dist).multiplyScalar(ramped);
  return desired.sub(vel).clampLength(0, maxForce);
}

// Per frame: vel.addScaledVector(steering, dt); pos.addScaledVector(vel, dt);
```

- Follow the next waypoint rather than steering straight to the goal, and advance the waypoint when the agent comes within a small radius, so agents round corners instead of hugging walls.

- Scale every steering integration by delta time, because unscaled steering changes speed with frame rate.

## Run A* on a grid or graph

- Treat A* as a graph search ordered by `f = g + h`, where `g` is the known cost from the start and `h` is a heuristic estimate to the goal, and keep `neighbors` and `cost` as the only graph-specific parts.

```js
// Minimal binary heap keyed by f score, with a counter tie-breaker.
function aStar(graph, start, goal, heuristic) {
  const frontier = [{ node: start, f: 0, tie: 0 }];
  const cameFrom = new Map([[start, null]]);
  const costSoFar = new Map([[start, 0]]);
  let counter = 0;

  const push = (node, f) => {
    frontier.push({ node, f, tie: ++counter });
    frontier.sort((a, b) => (a.f - b.f) || (a.tie - b.tie));
  };

  while (frontier.length > 0) {
    const current = frontier.shift().node;
    if (current === goal) break;
    for (const next of graph.neighbors(current)) {
      const newCost = costSoFar.get(current) + graph.cost(current, next);
      if (!costSoFar.has(next) || newCost < costSoFar.get(next)) {
        costSoFar.set(next, newCost);
        push(next, newCost + heuristic(next, goal));
        cameFrom.set(next, current);
      }
    }
  }
  return cameFrom;
}

function reconstructPath(cameFrom, start, goal) {
  if (!cameFrom.has(goal)) return null;
  const path = [];
  let node = goal;
  while (node !== start) {
    path.push(node);
    node = cameFrom.get(node);
  }
  path.push(start);
  return path.reverse();
}
```

- Check for the goal when popping from the frontier, not when pushing, because testing on push breaks as soon as edges have varying cost.

- Keep the relaxation step that accepts an edge only when it improves the best known cost, because it lets a node improve when a cheaper route appears later.

- Replace the sort-based queue above with a real binary heap when graphs grow large, because resorting on every push is only acceptable for small grids.

## Match the heuristic to the movement

- Use Manhattan distance (`dx + dy`) for four-direction grids, octile distance for eight-direction grids, and Euclidean distance for any-angle movement.

```js
function manhattan(a, b) {
  return Math.abs(a.x - b.x) + Math.abs(a.y - b.y);
}

function octile(a, b) {
  const dx = Math.abs(a.x - b.x);
  const dy = Math.abs(a.y - b.y);
  return (dx + dy) + (Math.SQRT2 - 2) * Math.min(dx, dy);
}

function euclidean(a, b) {
  return Math.hypot(a.x - b.x, a.y - b.y);
}
```

- Keep the heuristic admissible, meaning it never overestimates the true remaining cost, or A* stops returning shortest paths.

- Scale the heuristic by the minimum step cost so it stays in the same units as `g`, and treat an overestimating heuristic as weighted A*, a deliberate speed trade-off rather than an accident.

## Budget pathfinding work

- Recompute paths on a timer or when the goal moves to a new tile, never every frame, and follow cached waypoints in between.

- Shrink the graph before optimizing the search by merging open areas or using a waypoint graph instead of a dense grid.

- Cap the number of searches per frame and queue the rest, and compute one flow field from a shared goal outward when many agents head to the same place instead of running A* per agent.

- Add a line-of-sight check and a stuck timeout, because a path that ignores dynamic obstacles still needs a way out when the agent gets blocked.

## Choose grid A* or a navigation mesh

- Use hand-rolled grid or waypoint A* when the world is a discrete grid or graph, or when you need full control over the cost function.

- Use a baked navigation mesh approach for 3D worlds with arbitrary geometry, agent radius and height, and crowd avoidance, because reimplementing smoothing and avoidance by hand costs more than it saves.

- In the browser there is no built-in navigation mesh, so either generate a waypoint graph from the level data you already own, or adopt a navigation library the project already specifies, and read its docs before binding agent movement to it.

## Verify by observation

- Draw the path and the current state on screen while tuning, and watch whether the agent reaches the goal, sticks on corners, or oscillates between states.

- Test with the goal moving, with the goal unreachable, and with many agents at once, because each case exposes a different failure in the decision, path, or steering layer.
