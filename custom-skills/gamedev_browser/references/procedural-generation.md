# Procedural Generation

Adapted from skills/disciplines/procedural-gen and its references/noise.md and references/dungeon-generation.md in the source repo recorded in SOURCES.md. Source examples were Python. The code here is JavaScript written for browser games.

## Own your randomness

- Create one seeded generator and pass it everywhere, and never call the global random function inside generation code, because global randomness makes results irreproducible and order dependent.

```js
// Mulberry32: a small seeded generator with a long enough period for level work.
function makeRng(seed) {
  let state = seed >>> 0;
  return function next() {
    state = (state + 0x6D2B79F5) >>> 0;
    let t = state;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function makeRand(seed) {
  const next = makeRng(seed);
  return {
    float: (min = 0, max = 1) => min + next() * (max - min),
    int: (min, max) => Math.floor(min + next() * (max - min + 1)),
    pick: (array) => array[Math.floor(next() * array.length)]
  };
}
```

- Store the seed in the save file so a world can be regenerated exactly, as described in `save-systems.md`.

- Keep every non-deterministic input out of generation, including frame timing, wall-clock time, and physics results, because any leak destroys reproducibility.

- Tune with the seed fixed so each parameter change shows in isolation, then sweep many seeds to check the distribution rather than trusting one lucky map.

## Generate into plain data first

- Fill a plain grid or array first, decoupled from rendering, and let a separate pass draw it, so generation stays testable without a renderer.

- Validate before shipping a layout to the player. Check that every room is reachable, the spawn is safe, and a path to the exit exists, and reject or repair layouts that fail instead of handing the player a broken map.

- Flood-fill from the spawn and discard or reconnect unreachable regions, because rooms and caves can end up isolated without a connectivity check.

- Cap placement attempts and accept fewer rooms on a small grid, because an unbounded loop that keeps trying until N rooms fit can spin forever.

## Build terrain with fractal noise

- Sum several octaves of noise for heightmaps, with each higher octave at higher frequency and lower amplitude, and normalize by the summed amplitude so values stay in range.

```js
// fBm: fractal Brownian motion over any noise function returning about 0 to 1.
function fbm(noise, x, y, octaves = 5, lacunarity = 2.0, gain = 0.5) {
  let total = 0;
  let amp = 1;
  let freq = 1;
  let norm = 0;
  for (let i = 0; i < octaves; i++) {
    total += amp * noise(x * freq, y * freq);
    norm += amp;
    amp *= gain;
    freq *= lacunarity;
  }
  return total / norm;
}

// Redistribute to carve flat valleys and sharpen peaks. Higher exponent, more lowland.
const elevation = Math.pow(fbm(noise, nx, ny), 2.2);
```

- Use a real noise library for gradient noise rather than implementing it yourself, and check whether the library returns -1 to 1 or 0 to 1 before normalizing, because octave code that assumes the wrong range pushes values out of bounds.

- Seed elevation and moisture with different seeds or offsets, because sampling both fields from the same seed makes biomes line up in correlated bands.

- Shape islands by multiplying elevation with a falloff that reaches 0 at the center and near 1 at the edges, and look biomes up over two fields, elevation and moisture, with thresholds you tune per generator.

- Scatter objects such as trees and rocks with blue-noise style spacing when even coverage matters, and use wraparound sampling when the map must tile seamlessly.

## Generate dungeons with rooms and corridors

- Place non-overlapping rooms with a gap, connect each room to the next with an L-shaped corridor, and carve the result into the grid.

```js
function generateDungeon(rng, width, height, attempts = 60) {
  const grid = Array.from({ length: height }, () => Array(width).fill(1));
  const rooms = [];
  for (let i = 0; i < attempts; i++) {
    const w = rng.int(4, 9);
    const h = rng.int(4, 7);
    const x = rng.int(1, width - w - 1);
    const y = rng.int(1, height - h - 1);
    const room = { x, y, w, h, cx: x + Math.floor(w / 2), cy: y + Math.floor(h / 2) };
    const overlaps = rooms.some((o) =>
      room.x < o.x + o.w + 1 && room.x + room.w + 1 > o.x &&
      room.y < o.y + o.h + 1 && room.y + room.h + 1 > o.y);
    if (!overlaps) rooms.push(room);
  }
  for (const room of rooms) {
    for (let y = room.y; y < room.y + room.h; y++) {
      for (let x = room.x; x < room.x + room.w; x++) grid[y][x] = 0;
    }
  }
  for (let i = 1; i < rooms.length; i++) {
    carveCorridor(grid, rooms[i - 1], rooms[i], rng);
  }
  return { grid, rooms };
}

function carveCorridor(grid, a, b, rng) {
  let x = a.cx;
  let y = a.cy;
  const horizontalFirst = rng.float() < 0.5;
  const carveH = (fromX, toX) => {
    for (let cx = Math.min(fromX, toX); cx <= Math.max(fromX, toX); cx++) grid[y][cx] = 0;
  };
  const carveV = (fromY, toY) => {
    for (let cy = Math.min(fromY, toY); cy <= Math.max(fromY, toY); cy++) grid[cy][x] = 0;
  };
  if (horizontalFirst) {
    carveH(x, b.cx);
    x = b.cx;
    carveV(y, b.cy);
  } else {
    carveV(y, b.cy);
    y = b.cy;
    carveH(x, b.cx);
  }
}
```

- Use binary space partitioning when you want rooms that fill the space in a balanced tree, and random-walk carving with cellular smoothing when you want organic caves.

- Smooth caves with a cellular rule where a cell becomes wall when most neighbors are walls, run for a few passes, and always run the connectivity check after smoothing.

## Pick weighted outcomes

- Roll proportional to weight for loot rarity and spawn tables, because weights are relative and need not sum to 100.

```js
function weightedPick(rng, table) {
  const total = table.reduce((sum, entry) => sum + entry.weight, 0);
  const roll = rng.float(0, total);
  let upto = 0;
  for (const entry of table) {
    upto += entry.weight;
    if (roll < upto) return entry.item;
  }
  return table[table.length - 1].item;
}

const loot = weightedPick(rng, [
  { item: 'common', weight: 70 },
  { item: 'rare', weight: 25 },
  { item: 'legendary', weight: 5 }
]);
```

- Add a pity or bag system when bad streaks would frustrate players, by guaranteeing a rare outcome after a set number of common rolls or by drawing from a shuffled bag that refills.

## Keep authored and procedural work complementary

- Use generation for variety and hand-authored structure for pacing, because generation gives variety rather than authored intent.

- Hand-author critical path beats and let generation fill the spaces between them when a level needs both intent and replayability, and validate the combined result the same way you validate a fully generated one.
