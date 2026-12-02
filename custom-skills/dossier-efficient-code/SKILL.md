# dossier-efficient-code

Write code that fits make.fun's dossier/source budget while staying readable and judge-creditable. Use on any make.fun build or patch where the source budget binds — program/v1 game bounties, agent/v1 code bounties, and patches that add scope to an existing entry.

## The budget (verified against the kit's `vendor/makefun-game.ts`)

- **program/v1 (games): dossier text cap 163,840 bytes (`text_max_bytes`).** Each file adds a header line plus its text, so the real room is a little under the cap.
- **What counts as source:** a file under `game/` with extension `.html`, `.js`, `.mjs`, `.css`, `.glsl`, `.vert`, `.frag`, `.wgsl` or `.json`, NOT under a directory named `vendor`, NOT named `*.min.js` / `*.min.mjs` / `*.min.css`. Everything else (a library under `vendor/`, a minified file, an image, a sound, a `.wasm` build) is only counted in the Game block, never shown as text.
- **Order:** `index.html` first, then scripts in document order, each module followed by its **static** imports depth-first, then every other source file by path. The import scan is a lexical scan of static `import` / `export ... from` specifiers only — **dynamic `import()` modules are NOT followed**, so they land in the by-path tail and are cut first. Never rely on dynamic `import()` for a core system.
- **Cut rule:** files that fit go in whole; the first file that does not fit is shown up to its last complete line (fence closed, with a line naming how many of its lines are not shown); the rest are dropped, ending with an "N files and M bytes of source left out" note.
- **Other caps:** 993 files and directories in `game/`, 48 MiB of game files, paths under 1,000 bytes, 3–4 screenshots each at most 256 KiB. Dossier total ≤1.5 MiB. Screenshots are a separate budget; shrinking them frees nothing in the dossier.
- **agent/v1 (e.g. tiny-chess): `main.py` ≤4,096 B, whole repo ≤8,192 B.** Same principle, tighter cap.

## Measure first (read what the judge actually sees)

1. Build: `rm -rf /tmp/o && mkdir /tmp/o && MAKEFUN_OUTPUT_DIR=/tmp/o node main.ts`
2. Read `dossier.json`'s `text`: list the `### game/...` headers, and the last line (the "left out" note). Files with no header are invisible; a header with a "lines not shown" line is truncated.
3. Source total: `find game -type f \( -name '*.js' -o -name '*.html' -o -name '*.css' -o -name '*.json' \) -not -path '*/vendor/*' | xargs wc -c`
4. Record before and after for every change: source bytes, dossier text bytes, files cut, bytes cut, screenshot sizes, any gameplay change. Then verify: dossier builds, `node serve.ts` loads, each `?shot=` route runs with no console errors, and the normal game path (title, movement, cars, shooting, wanted, missions, shop, pause, mute, save and load) still works.

## When over the cap, in this order

1. **Find what is actually cut.** Fix the tail, not the whole project. Read the dossier headers first.
2. **Delete dead code and duplicated logic.** It wastes bytes and the code criterion marks it down.
3. **Cut comments that say WHAT**, banner comments, and runs of blank lines. Keep short WHY comments; the judge reads this code.
4. **Share systems.** One helper serving many features beats copies (one lighting pass for night grade, headlights and sirens).
5. **Make content data-driven only where logic is genuinely duplicated.** Check first; a module that is already table-driven has little left to give (Marisol Heat's `missions.js` is already data-driven).
6. **Reorder imports** so core systems are statically imported early and land inside the cap, and let the cut fall on support files. This changes WHAT is visible, not the total — with a big overage the cut still falls somewhere, so combine it with 2–3.

## Shrink without losing function — measured (Nov 2026)

Zyel's assumption is directionally right: every byte saved under the cap is a byte another feature can use. But the magnitude is bounded — measure before betting a build on it.

- **Experiment:** `missions.js` (18,947 B, already data-driven) copied to /tmp, transforms applied and measured: blank lines + trailing whitespace −52 B (0.3%); single-statement arrow braces → expression form −56 B; indent 2 spaces → 1 space −818 B (4.3%, the biggest single lever, denser nesting but still readable); LANDMARKS table → positional arrays −176 B; stage objects → positional arrays −319 B. **Total −1,421 B = 7.5%.**
- **Scale:** ~7.5% on the whole v3 project (196,401 B) ≈ 14,700 B — less than half the 32,561 B overage. Micro-compaction alone never closes a big gap; it buys room for one more small system, not a whole feature set.
- **Where the savings live:** indentation and data-table shape, not whitespace or arrow syntax (those are already tight — v3 has 0 full-line comments and 458 blank lines ≈ 458 B). Comment cleanup, the v1/v2 lever, is exhausted in v3.
- **Positional arrays hide content the judge grades.** Fine for pure numeric/coordinate tables; never for story text, mission briefings, or names — the judge reads those as content. If the table IS the content, keep the keys.
- **Fresh build vs patch (authorship):** compact-but-clear names are free on a fresh build — the author writes them from the start. On a patch, a mass rename of identifiers already in the repo counts as COPIED against the 30% authored share and risks the unwritten-cap intake failure. Never rename to save bytes in a patch; choose short names at build time instead.

## Vendor rule (default: do not move your own modules there)

`game/vendor/` is for real third-party libraries (three.js, Phaser, WebAssembly builds) — the kit's own language says "any library it uses vendored under game/". Do not move your own modules there, including art or audio: it mislabels first-party code as a library, hides it from the judge, and it cannot be credited. The kit's classification is mechanical (any path under a directory named `vendor` = vendored), so the move would technically work — but prefer reorder + trim and let the cut fall on support files. If the only way to fit is to hide your own code, that is a decision for zyel, not for the builder — report the numbers instead of doing it silently.

## Code bounties: size IS the tie-break

- For agent/v1 and code tasks (tiny-stack-vm, sokoban) the repo has a hard cap AND ranking at equal score is by repo size. tiny-stack-vm: ours ~3,957 B beat the leader's 6,217 B at the same 1,000,000 score. Sokoban: the whole top-10 sits at 1,000,000 with ~26-byte loader files — we lose the tie-break ~160×/~320× on size. The loader gambit (a tiny file that fetches the real code) was evaluated and NOT shipped: it trades away judge-readable code for a tie-break win, with rules/baseline concerns.
- So for code bounties, size efficiency is not just room for more features — it is rank. But the extreme end (opaque loaders, minified blobs) is the same trap as in games: invisible to the judge.

## Traps — do NOT do these

- **Minify or pack** (Terser, UglifyJS, Roadroller, RegPack). The js13k tools are open source and real, but they solve a different problem: minimizing ZIP bytes. Their output is an opaque `eval` blob or `*.min.*` file — the dossier explicitly never reads `*.min.*`, and the judge cannot evaluate packed code. It kills the code criterion.
- **Adding features with freed bytes without re-measuring.** Every feature has a price: a night-lighting pass cost +2,793 B (measured).
- **Heredoc / printf / sed writes.** Not credited as authored lines by the transcript analyzer (cover-art lesson: a `main.ts` written via heredoc earned zero authored lines).
- **Global rename passes.** Renames count as COPIED against the 30% authored share.
- **Reading a file and then removing most of it.** Consistent with the unwritten-cap failure mode below: lines identical to what was read count as READ even when re-written fresh.
- **Copying code from outside the recording into the repo.** Re-author it from a prose description instead — copied lines count as read/absent toward the unwritten cap (read+absent ≳40% fails intake with `reproduced:false` and no error string; data points: cover-art fix round 1 at 49.2%, tiny-chess B at 54.6%, even with authored share above 30%).
- **Token rules for builds:** template at `~/workspace/makefun/AGENTS.md` (never-read list, tail outputs, diff-only output). Verification steps (kit check, fuzz, screenshots, dossier build) are exempt — they are submit gates, not extra checks. Never copy the template into a repo-cap bounty (it counts toward the 8,192 B).

## Reference numbers (measured, Nov 2026)

- Marisol Heat v1 source: 189,253 B, 25,413 over the cap. Dossier text 163,812 B with 2 files and 26,578 B left out.
- v1 plus night-lighting, text-outline and chase-staging polish: 192,046 B; dossier text 163,814 B with 3 files and 29,310 B left out.
- v2 (garage + races): 240,765 B total, 76,925 over the cap, with 51,770 B of comments and blanks. Comment cleanup alone covers the v1 overage (51,770 > 25,413) but NOT the v2 overage — v2 still needs reorder + the cut falling on support files.
- `art.js` 11,912 + `audio.js` 9,404 = 21,316 B; biggest file `main.js` 41,402 B.
- Marisol Heat v3 (measured 22 Nov 2026): source 196,401 B, 32,561 over the cap. Dossier text 163,755 B; `shots.js` truncated (161 of 242 lines not shown); 4 files and 33,837 B left out: `traffic.js` (10,108), `art.js` (8,423), `audio.js` (7,217), `input.js` (~8,089). The cut fell on support systems — good for visibility of the core, but those four systems get no code credit.
