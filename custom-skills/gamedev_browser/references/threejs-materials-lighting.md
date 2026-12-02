# Three.js Materials and Lighting

Adapted from skills/web-engines/threejs-materials-lighting and its references/materials-lights-table.md in the source repo recorded in SOURCES.md. Patterns target Three.js r186. Lighting is physically based by default since r155.

## Pick a material by need

- Use `MeshStandardMaterial` for PBR surfaces that react to lights and environment maps, with `roughness` from mirror at 0 to matte at 1, and `metalness` from dielectric at 0 to metal at 1.

- Use `MeshPhysicalMaterial` when you need clearcoat or transmission, `MeshBasicMaterial` when you need flat unlit color for UI or labels, and `MeshNormalMaterial` or `MeshDepthMaterial` for debugging.

- Treat a pure black mesh as a lit material with no light and no environment map, and confirm the geometry by temporarily swapping to an unlit material.

## Light the scene

- Combine a soft fill light with a directional key light, because one light alone leaves flat or harsh results.

```js
const material = new THREE.MeshStandardMaterial({
  color: 0xcc4444,
  roughness: 0.5,
  metalness: 0.0
});
const mesh = new THREE.Mesh(new THREE.SphereGeometry(1, 32, 16), material);
scene.add(mesh);

scene.add(new THREE.HemisphereLight(0xbbddff, 0x443322, 1.0));
const key = new THREE.DirectionalLight(0xffffff, 2.5);
key.position.set(5, 10, 7);
scene.add(key);
```

- Use modern intensities under physically based lighting, with a key directional light near 1 to 3, because old tutorial intensities render too dark.

- Add `AmbientLight` or `HemisphereLight` for fill, `DirectionalLight` for a sun or key, `PointLight` for local bulbs, and `SpotLight` for cones, and keep the count of real-time lights low for performance.

## Enable shadows in three places

- Turn on `renderer.shadowMap.enabled`, set `castShadow` on the light, and set `castShadow` or `receiveShadow` on each mesh, because missing any one of the three leaves no shadows at all.

```js
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFShadowMap;

const sun = new THREE.DirectionalLight(0xffffff, 3);
sun.position.set(8, 12, 6);
sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048);
const cam = sun.shadow.camera;
cam.near = 1;
cam.far = 40;
cam.left = -15;
cam.right = 15;
cam.top = 15;
cam.bottom = -15;
scene.add(sun);

mesh.castShadow = true;
ground.receiveShadow = true;
```

- Fit the directional light shadow camera tightly to the scene, because its orthographic frustum decides which shadows appear and how crisp they are.

- Visualize a bad shadow frustum with a `CameraHelper` on the light shadow camera, and fix cut-off or blocky shadows by tightening the frustum bounds and raising the shadow map size.

- Adjust `shadow.bias` with a small negative value and `shadow.normalBias` when you see shadow acne or floating peter-panning shadows.

- Prefer one shadow-casting directional light, because a shadow-casting point light renders the scene six times for its cube map and costs far more.

## Use PBR textures correctly

- Tag color maps as sRGB and leave data maps linear, because a color map without the sRGB tag looks washed out and a normal or roughness map tagged sRGB reads wrong.

```js
const loader = new THREE.TextureLoader();
const colorMap = loader.load('assets/brick_color.jpg');
colorMap.colorSpace = THREE.SRGBColorSpace;
const normalMap = loader.load('assets/brick_normal.jpg');
const roughMap = loader.load('assets/brick_rough.jpg');

const brick = new THREE.MeshStandardMaterial({
  map: colorMap,
  normalMap,
  roughnessMap: roughMap,
  metalness: 0
});
```

- Set `transparent` on materials that need alpha blending, and prefer `alphaTest` for cutout shapes such as foliage, because blended transparency sorts by distance and can show ordering artifacts.

## Add image-based lighting

- Assign an environment map to `scene.environment` so all PBR materials pick up reflections and ambient light automatically.

```js
import { HDRLoader } from 'three/addons/loaders/HDRLoader.js';

new HDRLoader().load('assets/studio.hdr', (hdr) => {
  hdr.mapping = THREE.EquirectangularReflectionMapping;
  scene.environment = hdr;
  scene.background = hdr;
});
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.0;
```

- Use `HDRLoader` for current releases, noting that older code used `RGBELoader` before r180.

- Generate an environment without an HDR file by processing a `RoomEnvironment` through `PMREMGenerator` when the project has no HDR asset to ship.

- Verify under real lighting by confirming highlights move with the key light, shadows land where expected, and reflections look plausible, rather than trusting a single screenshot.
