# Performance Optimization

Adapted from skills/disciplines/performance-optimization and its references/profiling-and-budgets.md in the source repo recorded in SOURCES.md. Source profiler references were per-engine. This module translates the method to the browser, where profiling means the browser developer tools and the renderer statistics.

## Measure first, never guess

- Profile before touching code, find the single biggest cost in a representative scene on representative hardware, fix that, and re-measure to confirm the fix helped before moving on.

- Never optimize code you have not measured, because most performance fixes applied without profiling target the wrong thing and add complexity for no gain.

- Profile a production build where it matters, because development builds with debug overhead and unoptimized code mislead, and state in your report when you could only measure in development.

- Report measured numbers with before and after frame times, the bottleneck found, and the fix applied, and never write that a change should be faster without data.

## Work from a frame budget

- Turn the frame target into milliseconds. 60 FPS means 16.67 ms per frame, 30 FPS means 33.3 ms, and 120 FPS means 8.33 ms.

- Allocate sub-budgets at 60 FPS, such as gameplay and scripts near 5 ms, physics near 3 ms, render submission near 4 ms, and UI and other work near 2 ms, with slack left over, and treat the subsystem that blows its slice as the target.

- Decide whether the CPU or the GPU is the bottleneck before changing code. When GPU time far exceeds CPU time, attack draw calls, overdraw, shaders, and resolution. When CPU time dominates, attack scripts, physics, and allocations. Fixing the wrong side changes nothing.

- In the browser, read the frame split from the Performance panel recording, and read draw calls and triangle counts from `renderer.info` during a session to confirm the render load.

```js
// Log renderer load while tuning. Read it in a representative scene, not an empty one.
function logRenderInfo(renderer) {
  const info = renderer.info;
  console.log('calls:', info.render.calls, 'triangles:', info.render.triangles,
    'geometries:', info.memory.geometries, 'textures:', info.memory.textures);
}
```

## Pool frequently spawned objects

- Reuse a fixed set of bullets, particles, enemies, and damage numbers instead of creating and destroying them in hot loops, because creation and destruction thrash memory and feed the garbage collector.

```js
class Pool {
  constructor(create, initialSize = 32) {
    this.create = create;
    this.free = [];
    for (let i = 0; i < initialSize; i++) this.free.push(create());
  }
  acquire() {
    const item = this.free.pop() ?? this.create();
    item.visible = true;
    item.active = true;
    return item;
  }
  release(item) {
    item.visible = false;
    item.active = false;
    this.free.push(item);
  }
}
```

- Pre-warm pools at load time, disable and hide released items instead of freeing them, and cap pool growth so a spike cannot grow memory without bound.

## Cut draw calls and overdraw

- Share materials and atlas textures so meshes batch into fewer calls, because each unique material and texture state change is roughly a draw call, and thousands of them stall the GPU.

- Use `InstancedMesh` for many identical meshes, and merge static geometry that never moves, measuring the draw call count before and after to confirm the drop.

- Reduce overdraw by limiting large overlapping transparent and particle layers, because they re-shade the same pixels many times.

- Use fewer real-time lights and shadows, prefer one shadow-casting directional light, and bake lighting where it does not move, as described in `threejs-materials-lighting.md`.

- Set asset budgets that prevent regressions at the source, including texture sizes, triangle counts, and a draw call ceiling, and add a performance check to verification.

## Kill per-frame allocations

- Cache references once, reuse buffers and scratch vectors, and avoid building new arrays or objects every frame in hot loops, because per-frame allocation fills the heap and the collector then stalls a frame.

```js
// Reuse scratch objects in hot code instead of allocating per call.
const scratchDirection = new THREE.Vector3();
const scratchTarget = new THREE.Vector3();

function aimAt(object, targetPosition) {
  scratchDirection.copy(targetPosition).sub(object.position).normalize();
  scratchTarget.copy(object.position).add(scratchDirection);
  object.lookAt(scratchTarget);
}
```

- Prefer an algorithmic win over micro-optimizing a hot line, by doing less work, caching results, partitioning space, or running work less often, because reducing the work beats polishing it.

- Defer or spread expensive work such as generation and pathfinding across frames with a per-frame budget, and queue the rest, instead of letting one frame spike.

## Avoid the common failures

- Never optimize a prototype for performance before it is fun or measured, and never micro-optimize CPU code when the GPU is the bottleneck, or the reverse.

- Never profile only an empty scene, because an empty scene hides the worst case, and always reproduce with a repeatable worst-case scene before claiming a number.

- Never leave performance without budgets, because without per-subsystem millisecond ceilings and asset ceilings, performance silently regresses.
