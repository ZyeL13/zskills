# Three.js glTF Loading

Adapted from skills/web-engines/threejs-gltf-loading and its references/loaders-and-animation.md in the source repo recorded in SOURCES.md. Patterns target Three.js r186.

## Prefer glTF for runtime models

- Use glTF or GLB for models loaded at runtime, because binary vertex data, PBR materials, and animations arrive ready to render with minimal parsing.

- Avoid OBJ for animated or structured models, because it carries no scene graph and no animation, and avoid FBX on the web, because it is heavy.

- Remember that glTF units are metres, so check scale first when a model loads but looks invisible or tiny.

## Load a model

- Load with `GLTFLoader`, add `gltf.scene` to your scene, and inspect the hierarchy with `traverse` or `getObjectByName` to find the parts you will control.

```js
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

const loader = new GLTFLoader();
loader.load(
  'assets/robot.glb',
  (gltf) => {
    const root = gltf.scene;
    scene.add(root);
    console.log('clips:', gltf.animations.map((c) => c.name));
  },
  (event) => console.log(`${(event.loaded / event.total) * 100}% loaded`),
  (error) => console.error('glTF load failed:', error)
);
```

- Treat loading as asynchronous, because `gltf` only exists inside the callback, so declare mixers and part references outside and assign them in the callback, or use `await loader.loadAsync(url)`.

- Use a `LoadingManager` with `loadAsync` when you need one progress bar across many assets, and log the loaded scene graph and animation clip names to verify what arrived.

- Validate changed glTF files with `gltf-transform validate` when the project already has that tool, and fix reported errors before loading.

## Play animations with AnimationMixer

- Create one `AnimationMixer` per animated root, create all actions from that mixer, and advance it with delta seconds every frame.

```js
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

let mixer;
const timer = new THREE.Timer();

new GLTFLoader().load('assets/character.glb', (gltf) => {
  scene.add(gltf.scene);
  mixer = new THREE.AnimationMixer(gltf.scene);
  const clip = THREE.AnimationClip.findByName(gltf.animations, 'Run')
    ?? gltf.animations[0];
  mixer.clipAction(clip).play();
});

renderer.setAnimationLoop((time) => {
  timer.update(time);
  const dt = timer.getDelta();
  if (mixer) mixer.update(dt);
  renderer.render(scene, camera);
});
```

- Check three things when an animation never moves: that `mixer.update` runs every frame, that it receives seconds rather than milliseconds, and that `play` was called on the action.

- Cross-fade between clips by resetting and playing the next action and fading the others into it over a short duration such as 0.3 seconds.

```js
const actions = {};
mixer = new THREE.AnimationMixer(gltf.scene);
for (const clip of gltf.animations) {
  actions[clip.name] = mixer.clipAction(clip);
}
actions['Idle'].play();

function transitionTo(name, duration = 0.3) {
  const next = actions[name];
  next.reset().play();
  for (const [n, action] of Object.entries(actions)) {
    if (n !== name) action.crossFadeTo(next, duration, false);
  }
}
```

## Find and animate a named part

- Walk the loaded hierarchy with `traverse` and match node names, because exporters bake the rig structure into names and transforms you must inspect before relying on them.

```js
new GLTFLoader().load('assets/car.glb', (gltf) => {
  scene.add(gltf.scene);
  const wheels = [];
  gltf.scene.traverse((node) => {
    if (node.name.startsWith('Wheel')) wheels.push(node);
  });
});
```

- Dump names with position, rotation, and scale before relying on a node local transform, because exporters sometimes bake scale or rotation onto child nodes.

- Re-export from the source when the rig is unusable, and apply transforms with one clean root in the exporter so the runtime hierarchy stays predictable.

## Decode compressed assets

- Attach a `DRACOLoader` for DRACO-compressed geometry and a `KTX2Loader` with Meshopt support for compressed textures, and point each decoder at files matching your Three.js version.

```js
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { DRACOLoader } from 'three/addons/loaders/DRACOLoader.js';

const draco = new DRACOLoader();
draco.setDecoderPath('https://cdn.jsdelivr.net/npm/three@0.186.0/examples/jsm/libs/draco/');

const loader = new GLTFLoader();
loader.setDRACOLoader(draco);
loader.load('assets/city-draco.glb', (gltf) => scene.add(gltf.scene));
```

- Treat a DRACO or KTX2 load failure as a wrong or version-mismatched decoder path first, and check `setDecoderPath` and `setTranscoderPath` before suspecting the model.

- Reuse a loaded model many times with `SkeletonUtils.clone` from the addons, because a plain clone shares skinned mesh internals incorrectly for animated characters.

## Diagnose invisible models

- Add a light or an environment map when a model loads but stays invisible, because glTF materials are lit PBR materials that render black with no light source.

- Check scale, camera framing, and the node hierarchy together, because any one of a tiny scale, a camera pointed elsewhere, or a hidden root node hides the model.
