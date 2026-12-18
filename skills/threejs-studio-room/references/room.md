# Room recipes

## Lighting records

Use these as display-calibrated starting values with a shared environment. Kelvin labels describe approximate tints for a daylight-balanced view. Intensities are artistic renderer settings.

| State | Key K / sRGB | Source elevation | Key | IBL gain | Lamp cd at 2800 K | Exposure |
|---|---|---:|---:|---:|---:|---:|
| Work | 5500 / #fff1e1 | 42° | 3.2 | 0.65 | 0 | 1 |
| Sunset | 3200 / #ffbb78 | 14° | 2.4 | 0.36 | 4 | 1.12 |
| Rain | 7200 / #e8efff | 55° | 0.18 | 0.95 | 6 | 1.2 |
| Night | 9000 / #cbdcff | 28° | 0.12 | 0.12 | 9 | 1.4 |

Keep the sun on the exterior side. For the window at negative Z, use a normalized direction toward the light. Blend tint in linear RGB. A bright sun already present in the HDR can double the direct contribution.

```js
function setup(THREE, renderer, scene, hdr) {
  const pmrem = new THREE.PMREMGenerator(renderer)
  const env = pmrem.fromEquirectangular(hdr)
  scene.environment = env.texture
  pmrem.dispose()
  renderer.shadowMap.enabled = true
  renderer.outputColorSpace = THREE.SRGBColorSpace
  renderer.toneMapping = THREE.ACESFilmicToneMapping
  const sun = new THREE.DirectionalLight(0xfff1e1,3.2)
  sun.position.set(-3,4,-4)
  sun.castShadow = true
  sun.shadow.mapSize.set(2048,2048)
  scene.add(sun,sun.target)
  return () => {
    scene.environment = null
    env.dispose()
    sun.shadow.dispose()
    scene.remove(sun,sun.target)
  }
}
```

With a composer keep intermediate targets linear and use one final output pass. For a lacquered board start with metalness 0 and roughness 0.42, fabric 0/0.84, exposed aluminium 1/0.28, painted metal 0/0.53.

## Geometry and turn

```js
function hinge(THREE, parent, wall, point) {
  // point is in parent coordinates. Start upright with uniform scale.
  const pivot = new THREE.Group()
  parent.add(pivot)
  pivot.position.copy(point)
  pivot.attach(wall)
  return u => { pivot.rotation.x = (1-u)*Math.PI/2 }
}
function turn(group, goal, dt) {
  const a = group.rotation.y, d = goal-a
  group.rotation.y += Math.atan2(Math.sin(d),Math.cos(d)) *
                      (1-Math.exp(-10*dt))
}
```

Use the X hinge for walls along X. For arbitrary seams set the pivot quaternion from the normalized seam vector and signed angle. To fit a rotating sphere of radius R, use distance `1.1*R/sin(min(fovX,fovY)/2)`.

## Depth and shafts

For ordinary WebGL depth, unproject `(2*uv-1,2*depth-1,1)` with inverse projection and camera world matrix, then divide XYZ by W. Use the renderer's matching reconstruction for reversed or logarithmic depth.

In window coordinates with glass at z=0, intersect toward sun S at `t=-P.z/S.z`. Reject near-parallel rays, negative t and hits outside the rectangle. For accurate tilted slats use light-space depth from the same instanced geometry.

```glsl
// Within the clipped segment, L is linear sunlight including phase.
float T = 1.0;
vec3 air = vec3(0.);
float ds = max(0., exitT-entryT)/float(STEPS);
float attenuation = exp(-sigmaT*ds);
for(int i=0;i<STEPS;i++){
    vec3 p = eye + ray*(entryT+(float(i)+jitter)*ds);
    air += T*(1.-attenuation)*albedo*visibility(p)*L;
    T *= attenuation;
}
vec3 result = T*surface + air;
```

Try extinction 0.06 per metre and scattering albedo 0.75. Freeze jitter, compare 24 and 48 steps in a uniform lit patch and require mean intensity within 3%. Resolve half-resolution air with depth-aware weights. If over budget reduce shaft samples before shrinking shadow coverage.
