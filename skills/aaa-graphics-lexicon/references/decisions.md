# Graphics decision tables

## Integration map

| Candidate | When to reach for it | First contract test | Lower-cost path |
|---|---|---|---|
| Jolt Physics | Rigid bodies, contacts and constraints | Drop a stack at fixed dt, inspect sleep and layer filters | Kinematic sweeps |
| Terrain3D | Large Godot heightfields with painted regions | Cross a tile seam and compare visual height with collider | Chunked static mesh |
| Material Maker | Reproducible procedural surface maps | Export a tile, validate normal Y and linear roughness | Authored tile set |
| Effekseer | Authored particle sequences | Trigger the same burst ten times and measure overdraw and pooling | Flipbook |
| Voxel Tools | Editable Godot terrain with caves | Dig across a chunk boundary, reload and verify collision | Fixed cave pieces |
| Recast Navigation | Walkable polygons and agent corridors | Bake a narrow door with the real radius, test blocked routes | Waypoint graph |
| ozz-animation | Runtime sampling and blending of skeleton clips | Compare rest hierarchy and root displacement after conversion | Engine clip player |
| The Forge | Custom renderer device and resource infrastructure | Present a textured mesh, resize and reclaim all buffers | Existing renderer |
| meshoptimizer | Mesh simplification, locality and compression | Decode and compare UV seams, material splits and silhouette | Hand-authored LODs |
| FastNoise2 | Seeded procedural fields | Match region borders using world coordinates and fixed seeds | Cached height tiles |

A heightfield stores one elevation per horizontal point. Choose volumetric storage for stacked tunnels. After an edit, update visual geometry and collision before publishing rebuilt navigation tiles. Tag tasks by region revision so stale jobs cannot replace newer geometry.

## Vocabulary by failure

| Observation | Term and mechanism | Decisive check |
|---|---|---|
| Room stays bright behind closed door | DDGI stores directional irradiance and visibility around probes | Inspect probe relocation and wall thickness |
| Character looks detached in shade | Spherical harmonics encode low-frequency directional light | Rotate a diffuse sphere through probe cells |
| Many small lights flicker | Reservoir sampling reuses weighted candidate lights | Disable temporal reuse at a moving occluder |
| Long shadows crawl | CSM splits sun coverage by distance | Freeze split bounds and snap projection |
| Umbra sharp everywhere | PCF averages depth tests, PCSS estimates blocker distance first | Raise blocker and compare penumbra width |
| Glancing highlights sparkle | GGX microfacet distribution undersamples fine normals | Increase minimum roughness by mip level |
| Dark mirrors at screen edge | SSR lacks hidden radiance | Force misses and inspect fallback cubemap |
| Animated reflection spikes | BLAS holds geometry, TLAS holds instances | Time skin updates separately from instance transforms |
| Thin plants shimmer | Alpha-to-coverage converts opacity to MSAA sample coverage | Compare at 1x and 4x MSAA |
| Walking feet slide | Root motion disagrees with controller displacement | Plot planted foot in world space before IK |
| A landing feels late | Input-to-photon delay spans sampling through scanout | Record button and display together |
| Replayed impacts sound twice | Prediction and reconciliation both emit feedback | Deduplicate by actor, tick and event index |

## Numeric recipes

- For a dielectric, normal-incidence reflectance `F0=((ior-1)/(ior+1))²` gives 0.04 at 1.5. Schlick Fresnel uses `F0+(1-F0)*(1-cosTheta)^5`.
- A point light gives `E=I*max(0,N dot L)/r²` lux for candela I and metres r. Try a 3000 K practical, 5600 K key and 7500 K sky. Double distance and check quarter illuminance before tone mapping.
- Cascade split i of n with near a and far b uses `u=i/n`, `d=0.6*a*(b/a)^u+0.4*(a+(b-a)*u)`. Start with a 10% blend interval.
- Approximate homogeneous fog with `T=exp(-density*distance)`. For 50% transmission at 40 m choose density `ln(2)/40` per metre.
- A 2560 by 1440 buffer at 8 bytes per pixel costs 28.125 MiB per sample. Count history, resolves and overlapping lifetimes before committing transient targets.
- At 120 simulation ticks/s, round a 100 ms buffer to 12 ticks. Expire at age >=12. Clear jump eligibility on consumption and restore only on a new grounded transition.

## Example experiment

For a rain-soaked alley capture a sideways pan past a parked vehicle. Baseline uses local probes. Add half-resolution SSR with probe fallback and keep exposure locked. Set a 1.5 ms GPU increment ceiling on the test device. Inspect wheel reflections as they leave frame. Reject black gaps, visible history trails or an over-budget increment. Keep probes on the lower tier.
