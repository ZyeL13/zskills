# Behavior Trees and Utility AI

Adapted from skills/disciplines/ai-behavior-trees-utility-ai and its references/behavior-tree-core.md, references/utility-ai-system.md, references/practical-examples.md, and references/best-practices-and-pitfalls.md in the source repo recorded in SOURCES.md. Source examples were C#. The code here is JavaScript written for browser games.

## Pick the model

- Use a behavior tree for structured, prioritized, and interruptible behavior that reads top-down and left-to-right.

- Use utility AI when the decision is continuous, such as how strongly the agent wants each option right now, for targeting, needs, or item choice.

- Combine them in a hybrid when structure and graded choice both matter, by letting a behavior tree leaf delegate one choice, such as which attack or which target, to a utility evaluator.

- Read `game-ai-pathfinding.md` when you still need to choose between a finite state machine, a behavior tree, steering, or pathfinding, because this module builds the runtime after that choice.

## Design the blackboard first

- Give each agent one typed key and value store as shared memory, let leaves read and write it, and never let leaves hold references to each other.

```js
class Blackboard {
  constructor() { this.data = new Map(); }
  get(key, fallback = undefined) {
    return this.data.has(key) ? this.data.get(key) : fallback;
  }
  set(key, value) { this.data.set(key, value); }
  has(key) { return this.data.has(key); }
}
```

- Keep keys named and consistent across leaves, such as `targetPosition` and `distToPlayer`, because a typo in a key silently splits one fact into two.

## Share one status contract

- Return one of three statuses from every node, because that contract is what makes the tree composable.

```js
const Status = Object.freeze({
  Success: 'success',
  Failure: 'failure',
  Running: 'running'
});

class Node {
  tick(bb, dt) { throw new Error('tick not implemented'); }
  reset() {}
}
```

- Let conditions return success or failure immediately, and let actions return running across frames until they finish, because a multi-frame action that never returns running restarts every tick.

- Resume a running action where it left off, and only reset a subtree when a parent actually abandons it, because re-ticking a running action from the root restarts it.

## Compose with selector, sequence, and parallel

- Use a selector as a fallback, meaning the first child that is not a failure wins, and a sequence as a conjunction, meaning it stops at the first child that is not a success.

```js
class Selector extends Node {
  constructor(children) {
    super();
    this.children = children;
    this.current = 0;
  }
  tick(bb, dt) {
    for (; this.current < this.children.length; this.current++) {
      const s = this.children[this.current].tick(bb, dt);
      if (s !== Status.Failure) return s;
    }
    this.current = 0;
    return Status.Failure;
  }
  reset() {
    this.current = 0;
    for (const child of this.children) child.reset();
  }
}

class Sequence extends Node {
  constructor(children) {
    super();
    this.children = children;
    this.current = 0;
  }
  tick(bb, dt) {
    for (; this.current < this.children.length; this.current++) {
      const s = this.children[this.current].tick(bb, dt);
      if (s !== Status.Success) return s;
    }
    this.current = 0;
    return Status.Success;
  }
  reset() {
    this.current = 0;
    for (const child of this.children) child.reset();
  }
}
```

- Read a guard tree top-down as selector over a combat sequence and a patrol action, so the agent chases when it can see the player and patrols otherwise.

- Use a parallel composite only for branches that genuinely run together, and define how their statuses combine before you rely on the result.

- Wrap children with decorators for policy, such as an inverter that flips success and failure, a cooldown that blocks re-entry for a time, a repeat that runs a child a set number of times, and a force-success wrapper that never reports failure.

- Prefer shallow trees with conditional aborts, where a higher-priority condition can interrupt a lower branch, because deep trees re-evaluated wholesale each tick waste time and cause thrash.

## Tick deliberately

- Tick the tree once per decision step, often slower than the render frame, and preserve running state between ticks.

- Build the tree once at spawn and keep per-tick work allocation free, because allocating nodes, closures, or arrays every tick creates garbage collection spikes.

- Draw the active path through the tree on screen while tuning, so you can see which branch runs and which condition failed.

## Score actions with utility AI

- Map every raw fact through a normalized response curve that returns 0 to 1, because an un-normalized consideration lets one large range dominate every other.

```js
const Curves = {
  clamp01: (x) => Math.min(1, Math.max(0, x)),
  linear: (x) => Curves.clamp01(x),
  inverseLerp01: (x, from, to) => Curves.clamp01((x - from) / (to - from)),
  quadratic: (x) => Curves.clamp01(x) ** 2,
  exponential: (x, k = 3) => Curves.clamp01((Math.exp(k * Curves.clamp01(x)) - 1) / (Math.exp(k) - 1)),
  sigmoid: (x, k = 8, mid = 0.4) => 1 / (1 + Math.exp(-k * (Curves.clamp01(x) - mid))),
  smoothstep: (x) => {
    const t = Curves.clamp01(x);
    return t * t * (3 - 2 * t);
  },
  // Product with compensation: a single 0 dampens without fully vetoing.
  compensatedProduct: (scores) => {
    const n = scores.length;
    if (n === 0) return 0;
    const product = scores.reduce((acc, s) => acc * s, 1);
    const average = scores.reduce((acc, s) => acc + s, 0) / n;
    return product + (1 - product) * average * 0.5;
  }
};
```

- Combine considerations with a weighted product with compensation or a weighted sum, multiply by the action weight, and select the highest score.

- Add hysteresis by giving the currently running action a small bonus, so the agent commits instead of oscillating on near-ties.

- Use softmax or weighted random selection when you want variety rather than always picking the max, and keep the selection strategy explicit so tuning stays predictable.

```js
function scoreAttack(bb) {
  const distance01 = Curves.inverseLerp01(bb.get('distToPlayer', 20), 20, 2);
  const health01 = Curves.sigmoid(bb.get('health01', 1), 8, 0.4);
  return Curves.compensatedProduct([distance01, health01]);
}

function selectAction(scored, current, hysteresisBonus = 0.05) {
  let best = null;
  let bestScore = -Infinity;
  for (const entry of scored) {
    let score = entry.score;
    if (entry.action === current) score += hysteresisBonus;
    if (score > bestScore) {
      bestScore = score;
      best = entry.action;
    }
  }
  return best;
}
```

## Avoid the common failures

- Never let a deep tree re-evaluate wholesale each tick when a shallow tree with aborts reads the same, because full re-evaluation wastes time and thrashes decisions.

- Never mix curve output ranges, because one consideration returning 0 to 100 next to one returning 0 to 1 makes the big one dominate.

- Never allocate per tick in hot AI code, and profile the decision step on its own when frame time grows, because AI cost hides inside the gameplay slice of the frame budget.

- Verify a hybrid agent by drawing both the active tree path and the per-action utility scores, so a wrong choice shows whether the tree or the scorer caused it.
