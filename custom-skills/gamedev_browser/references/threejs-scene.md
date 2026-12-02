# Three.js Scene Setup

Adapted from skills/web-engines/threejs-scene-setup and its references/scene-graph.md in the source repo recorded in SOURCES.md. Patterns target Three.js r186.

## Load Three.js as an ES module

- Map both `three` and `three/addons/` in an import map when you run without a bundler, and make sure the addons path ends with a slash.

```html
<canvas id="c"></canvas>
<script type="importmap">
{
  "imports": {
    "three": "https://cdn.jsdelivr.net/npm/three@0.186.0/build/three.module.js",
    "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.186.0/examples/jsm/"
  }
}
</script>
<script type="module" src="./main.js"></script>
```

- With a bundler such as Vite, install `three` from npm and skip the import map, because the same import statements resolve through the bundler.

- Treat `Failed to resolve module specifier "three"` as a missing import map or bundler config, and check both mappings before anything else.

## Create the scene, camera, and renderer

- Build the trio of a `Scene`, a `PerspectiveCamera`, and a `WebGLRenderer`, place the camera back from the origin, and put the renderer canvas in the DOM.

```js
import * as THREE from 'three';

const canvas = document.querySelector('#c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
renderer.setSize(window.innerWidth, window.innerHeight);

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x101018);

const camera = new THREE.PerspectiveCamera(
  60,
  window.innerWidth / window.innerHeight,
  0.1,
  100
);
camera.position.set(3, 2, 5);
camera.lookAt(0, 0, 0);

const cube = new THREE.Mesh(
  new THREE.BoxGeometry(1, 1, 1),
  new THREE.MeshNormalMaterial()
);
scene.add(cube);
```

- Verify geometry with `MeshNormalMaterial` or `MeshBasicMaterial` first, because those need no light, and switch to a lit material only after the shape renders.

- Read a black canvas with no errors as a camera sitting at the origin inside the object, or a lit material with no light in the scene.

## Drive the render loop

- Use `renderer.setAnimationLoop` instead of a hand-rolled `requestAnimationFrame`, because it is the WebXR and WebGPU safe replacement.

- Use a `THREE.Timer` for delta time, call `timer.update` once per frame before `getDelta`, and scale all motion by the returned seconds so movement stays frame-rate independent.

```js
const timer = new THREE.Timer();
timer.connect(document);

renderer.setAnimationLoop((time) => {
  timer.update(time);
  const dt = timer.getDelta();
  cube.rotation.x += dt;
  cube.rotation.y += dt * 0.7;
  renderer.render(scene, camera);
});
```

- Call `renderer.setAnimationLoop(null)` to stop the loop, and confirm `renderer.render` runs inside the loop, because rendering outside it is a common reason nothing animates.

## Handle resize

- Update the camera aspect, call `updateProjectionMatrix`, and resize the renderer together, because resizing the renderer alone leaves a stretched view.

```js
function onResize() {
  const w = window.innerWidth;
  const h = window.innerHeight;
  camera.aspect = w / h;
  camera.updateProjectionMatrix();
  renderer.setSize(w, h);
}
window.addEventListener('resize', onResize);
```

## Add orbit controls while developing

- Import `OrbitControls` from `three/addons/controls/OrbitControls.js`, enable damping for an inertial feel, and call `controls.update` every frame while damping is on.

```js
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;
controls.target.set(0, 0, 0);
```

- Confirm the controls respond and a lit object renders before assuming the setup works.

## Work with the scene graph

- Treat the scene as a tree of `Object3D` nodes where a child transform is relative to its parent, and group related meshes under a `Group` so you move them as one unit.

- Use `PerspectiveCamera` for normal 3D views and `OrthographicCamera` for 2.5D or fixed-scale views where parallel projection reads better.

- Remember that Three.js uses a right-handed coordinate system with Y up, and check exporter conventions when a model arrives rotated or flipped.

- Re-parent a part under a fresh `Object3D` when you need a clean pivot instead of fighting a baked offset on the part itself.

## Dispose resources to avoid leaks

- Call `dispose` on geometries, materials, and textures you remove, because the renderer does not free GPU memory automatically when you drop the JavaScript reference.

- Remove the mesh from its parent, dispose its geometry and material, and dispose any textures the material owns, in that order, when you unload a level or replace an asset at runtime.

- Watch for growth over repeated load and unload cycles during verification, because a leak only shows after many cycles, not after one.
