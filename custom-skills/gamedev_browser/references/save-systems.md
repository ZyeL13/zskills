# Save Systems

Adapted from skills/disciplines/save-systems and its references/versioning-and-migration.md in the source repo recorded in SOURCES.md. Source examples used engine file APIs. This module translates them to browser storage, where saves live in localStorage for small data or IndexedDB for larger data, and atomic writes become a backup-key swap.

## Save plain versioned data

- Save the data, such as health, position, seed, and unlocked flags, and never engine objects, scene nodes, or live references, because you reconstruct objects from data on load.

- Stamp every save with a `version` integer from the very first release, because the day you ship a patch, every existing save without a version becomes a guessing game.

```js
const SAVE_VERSION = 3;

function captureState(game) {
  return {
    version: SAVE_VERSION,
    player: {
      hp: game.player.hp,
      pos: [game.player.position.x, game.player.position.y, game.player.position.z]
    },
    inventory: game.player.inventory.toArray(),
    flags: game.world.flags,
    seed: game.world.seed
  };
}

function applyState(game, data) {
  game.player.hp = data.player.hp;
  game.player.position.set(...data.player.pos);
  game.player.inventory.fromArray(data.inventory);
  game.world.flags = data.flags;
}
```

- Start with JSON for readability and debuggability, and store the procedural seed rather than the generated world, so a world regenerates from the seed instead of bloating the save.

- Use a locale-invariant serializer and confirm float precision survives a round trip, because text serializers can drop precision or use comma decimal separators in some locales.

## Write with a backup, never in place

- Write the new save to a backup key first, then replace the main key, so a crash or quota error leaves either the old save or the new one, never a half-written one.

```js
function saveGame(key, data) {
  const text = JSON.stringify(data);
  const previous = localStorage.getItem(key);
  try {
    if (previous !== null) localStorage.setItem(`${key}.bak`, previous);
    localStorage.setItem(key, text);
  } catch (error) {
    console.error('Save failed, previous save kept in backup key:', error);
    throw error;
  }
}
```

- Keep the backup of the last good save and fall back to it on parse error, because saves get truncated, hand-edited, or synced stale.

- Treat localStorage as small, a few megabytes depending on the browser, and move to IndexedDB when saves grow past that, while keeping the same versioned schema and backup discipline.

## Load defensively with migration

- Read the version, migrate upward one version at a time, validate, and only then instantiate, refusing saves from a newer build rather than guessing at their shape.

```js
const MIGRATIONS = {
  1: (d) => {
    d.flags = Object.fromEntries((d.completed_quests ?? []).map((k) => [k, true]));
    delete d.completed_quests;
    return d;
  },
  2: (d) => {
    d.player.maxHp = d.player.maxHp ?? 100;
    return d;
  }
};

function loadSave(rawText) {
  const data = JSON.parse(rawText);
  let version = data.version ?? 0;
  if (version > SAVE_VERSION) throw new Error(`Save is from a newer build: ${version}`);
  while (version < SAVE_VERSION) {
    const migrate = MIGRATIONS[version];
    if (!migrate) throw new Error(`No migration from version ${version}`);
    migrate(data);
    version += 1;
    data.version = version;
  }
  validateSave(data);
  return data;
}

function validateSave(data) {
  if (typeof data.player?.hp !== 'number') throw new Error('Save missing player hp');
  if (!Array.isArray(data.player?.pos) || data.player.pos.length !== 3) {
    throw new Error('Save has a bad player position');
  }
}
```

- Write each migration as a pure function from one version shape to the next, and test loading a save from the previous version on every schema change.

- Validate required keys and ranges on load, and fall back to the backup key when validation fails, telling the player the save was recovered rather than silently resetting progress.

## Use slots and throttled autosave

- Keep manual slots and autosave in separate keys, so autosave can never clobber a manual save, and trigger autosave on safe boundaries such as level changes and checkpoints rather than mid-combat.

```js
const SLOT_KEY = (slot) => `game.save.${slot}`;
const AUTOSAVE_KEY = 'game.autosave';
let autosaveCooldown = 0;

function autosaveIfDue(dt, game) {
  autosaveCooldown -= dt;
  if (autosaveCooldown <= 0) {
    saveGame(AUTOSAVE_KEY, captureState(game));
    autosaveCooldown = 60;
  }
}
```

- Throttle autosave to at most once a minute outside checkpoints, and save immediately on checkpoints and level transitions when the state is known to be consistent.

## Never trust a local save for online state

- Treat a local save as player controlled, never store secrets in it, and never treat it as authoritative for multiplayer state, because the player can edit anything stored in the browser.

- Verify the full cycle on every save change: save, fully quit, relaunch, load, and confirm by inspection that state matches, including a load from the previous version.
