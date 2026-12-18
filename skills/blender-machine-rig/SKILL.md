---
name: blender-machine-rig
description: Builds and audits rigid Blender machines from drawings or meshes, including constrained joints, animated mechanisms and export checks. Excludes organic skinning and static prop styling.
---

# Rig a machine in Blender

Start with the load path. A parked crane should explain how the boom reaches the deck through pins, bearings and supports even with every material disabled.

## Define the delivery

- Record dimensions, moving parts, supported poses, target format and effective fps as `fps/fps_base`.

- Preserve the working control rig. Bake a duplicate skeleton for interchange.

- Choose metres, Z up, forward -Y and a station origin on the support plane unless the receiving kit specifies otherwise.

- Record a single conversion matrix at the import boundary. Test it on forward and up arrows.

## Reconcile the views

- Calibrate each orthographic view with `metresPerPixel = knownSpan / measuredPixels`.

- Mark shaft centres in two views. Triangulate the missing coordinate from the other elevation.

- Rank dimensioned drawings above perspective estimates. Log conflicts before committing a bore.

- Sketch both stops for each mechanism and label the fixed and moving sides.

## Choose a construction route

- Build repeating pins, rails and telescoping sections parametrically from the parts list.

- For an imported shell, isolate rigid islands and rebuild fused hinges around measured centres.

- Keep replacement modules in the station frame. Share hook sockets between hull and lifting gear.

- Compare rotor sweep with the deck perimeter and obstacle heights before detailing the blades.

## Write the blueprint

- Use the example in the implementation notes. Give every moving bone a unique `j_` name and optional `.L` or `.R`.

- Reserve `root` for the fixed station. Use `geo_` for render objects and `ctl_` for controls.

- Declare relative pivot vectors in armature rest axes. Supply degrees for hinges and metres for slides.

- Run [scripts/verify_rig_spec.py](./scripts/verify_rig_spec.py) on the JSON and resolve every failure before assembly.

## Block the mechanism

- Place fork cheeks around the tongue. Model a pin through all three coaxial bores.

- For a slide, extend the guide far enough to retain bearing overlap at full travel.

- Leave intentional running gaps. Record each allowed contact pair and tolerance.

- Check silhouettes from front, side, top and a matching three-quarter camera.

## Control surface density

- Mark panel boundaries before bending or denting sheet stock.

- Use local subdivisions on broad curved skins. Preserve bolt threads and small bevels separately.

- Solidify open skins, bevel marked seams and rims, then inspect weighted normals in grazing light.

- Freeze geometry and UV fingerprints before baking. Invalidate maps when either changes.

## Place the armature

- Apply object scale before binding. Clear negative determinants by repairing mirrored geometry and winding.

- Create edit bones parent first. Set `use_connect=False` to preserve independent pin locations.

- Local Y runs head to tail. Set roll explicitly and verify transformed local basis vectors.

- Probe +5 degrees or +5 mm. Confirm sign against the drawing on each mirrored side.

## Bind rigid parts

- Assign each rigid vertex to one deform group at weight 1. Remove stale deform influences.

- Use one Armature modifier for skinned export. Avoid adding a second transform through bone parenting.

- Check that the rest pose reproduces world vertices within 0.01 mm for a desktop mechanism.

- Lock unused pose channels and keep all three scale components at one.

## Drive the stops

- Expose one normalized property per independent motion. Initialize it at `-lo/(hi-lo)`.

- Clamp before mapping to travel. Convert angular stops to radians once.

- Use local rotation or local translation limits as a second check. Keep the other channels locked.

- Drive coupled gears from a shared input with `thetaB = -thetaA * teethA/teethB` for external mesh.

## Solve dependent hardware

- Place cylinder and rod origins on opposite anchors. Aim their long axes along the connecting line.

- Compute both endpoints from upstream bones to avoid dependency cycles.

- Sweep candidate anchors across every action. Reject bottoming, loss of overlap and a zero moment arm under load.

- Rank remaining candidates by the minimum usable moment arm over travel.

## Key and bake

- Call `scene.frame_set(f)` before assigning a pose. Key the input property on the control copy.

- Use linear travel for constant velocity. Ease only through acceleration and braking intervals.

- Sample evaluated transforms into the export copy. Remove live dependencies after collecting samples.

- For continuous spin, keep consecutive samples below 180 degrees. Check quaternion sign continuity.

## Inspect motion

- Test rest, both stops, midpoint and combinations where adjacent mechanisms approach.

- Subdivide steps until fastest tip travel per sample is below half the smallest tested gap.

- Check evaluated geometry for collisions and containment. Use swept tests for critical fast crossings.

- Measure the world minimum Z for every rigid assembly. Compare with declared bounds and allowed contacts.

## Frame the proof

- Reserve a normalized safe rectangle from `(0.05,0.05)` to `(0.95,0.95)` in bottom-left coordinates.

- Project evaluated vertices through the active camera at delivery aspect. Check near and far clipping separately.

- Render the tightest frames and close-ups of pin alignment and clearances. Check actual occlusion.

- Compare clay against calibrated views, fix the largest deviation and repeat with final materials.

## Reject these shortcuts

- Reject uniform remeshing that rounds mating faces or erases small gaps.

- Reject auto weights across bearings, stretched rods and centred bounding-box hinges.

- Reject a camera fit measured only at rest or a loop judged only by matching endpoint values.

- Reject an export verified solely by opening the working file.

## Mandatory release gates

- Fail structure on orphan bones, duplicate names, changed bind pose or nonrigid weights.

- Fail motion on unexpected contact, detached fasteners, ground penetration or stroke violations.

- Reimport each requested format into an empty scene. Compare clip names, durations, bone counts and socket trajectories.

- Pass only when sampled errors meet the declared tolerances and all required shots pass. Report worst frame, gap and coverage.

## Implementation notes

See [references/blueprint.md](./references/blueprint.md).

Part of the [Aulas de IA Skills](https://aulasdeia.com/skills/blender-machine-rig) ([ES](https://aulasdeia.com/es/skills/blender-machine-rig)) open-source library.
