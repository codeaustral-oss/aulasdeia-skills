---
name: threejs-studio-room
description: Builds interactive Three.js rooms from sketches, including folding plans, daylight, walkthroughs and inspectable desk objects. Excludes flat mockups and offline architectural renders.
---

# Light and stage a Three.js room

Build the plan, solid room and navigation from one measured layout. Use the same window to explain both the lighting and the time controls.

## Choose the view

- Record a hero position, orientation, target and vertical FOV before adding props.

- For walkthroughs mark eye height, door thresholds and a clear return route.

- For an embedded desk reserve screen space for DOM controls at the narrowest aspect.

- For a feature grid isolate the object rig and reuse the room lighting profile.

## Calibrate the drawing

- Rectify a photographed sheet using four known coplanar corners. Preserve its corrected aspect.

- Set scale from a dimensioned wall. Use `s=metres/pixels` and verify on a second span.

- Map image right to +X, image down to +Z and height to +Y.

- Trace centre lines, wall thickness, door swings and sill elevations. Mark assumed dimensions.

## Construct the shell

- Snap endpoints within the drawing precision. Split runs at openings and intersections.

- Build jambs, header and sill around an empty aperture. Include wall thickness in grazing views.

- Derive floor polygons, walk blockers and plan strokes from the same segment records.

- Give each wall a named seam and a parent pivot at floor level.

## Block the workspace

- Start with a 0.74 m desk, a 0.45 m seat and a monitor facing the working position.

- Keep the stand and panel on one turn pivot. Give the screen its own emissive surface.

- Separate dark, matte and reflective receivers along the daylight path.

- Instance keys, slats and repeated boards. Keep an instance-to-object lookup for picking.

## Fit the plan

- Compute the centred footprint with enough margin for labels and relief models.

- For overhead perspective use `height=max(depth,width/aspect)/(2*tan(fovY/2))` before padding.

- Use up vector `(0,0,-1)` for straight down. Store quaternions before leaving overhead.

- Place the drafted sheet 4 mm below zero and hide the opaque floor until the transition needs it.

## Stage a reversible opening

- Drive every state from one clamped time in seconds. Preload the hero while displaying a lightweight plan.

- From 0 to 1.25 reveal ink with a seeded diagonal threshold. Keep margin props outside labels.

- From 1.25 to 3.15 rotate walls about their seams. Retire margin props by 1.90.

- From 3.15 to 4.35 sweep clay into PBR. Finish cables and foliage by 7.20.

## Maintain continuity

- Filter hatch lines with `fwidth` and restrict crease edges to dihedral angles above 42 degrees.

- Anchor the material sweep to world coordinates. Share its weight with lamp and shaft intensity.

- Reveal indexed tubes by whole triangle rings. Restore complete draw ranges on skip.

- Interpolate camera position along a bounded path and slerp orientation. Copy exact final camera values on handoff.

## Prepare materials

- Use sRGB for base color and emissive images. Keep roughness, metalness and normals as data.

- Orient long grain with the board and remap cut ends. Generate pores at a finer frequency than color bands.

- Start with 2 mm bevels on desk edges and 0.5 mm on instrument rims.

- Enable mipmaps and cap anisotropy at the lesser of 8 and hardware support.

## Balance illumination

- Prepare a prefiltered HDR environment for diffuse and rough specular response.

- Use one directional window key, sky illumination and a local practical with distance falloff.

- Tune on a neutral patch and chrome sphere. Lock exposure while checking material response.

- Mix direction, temperature color, key intensity, environment, practical and exposure as a preset.

## Coordinate shadows

- Fit the light camera to visible receivers and relevant upstream occluders.

- Estimate shadow texel size as `span/mapWidth`. A 4 m span at 2048 yields about 2 mm.

- Expand coverage for relief props only while present. Restore the interior fit afterward.

- Disable hidden roof casters during the plan. Compare bias changes against sill contact.

## Integrate air

- Reconstruct the first opaque hit from current depth and inverse view projection.

- Intersect each camera ray with room bounds and stop at the closer surface.

- Test aperture, slats and other light blockers at each sample. Reuse the visible blind transform.

- Composite attenuated surfaces with in-scattered light in linear HDR before one output transform.

## Make objects inspectable

- Raycast from canvas-relative normalized coordinates and resolve the nearest semantic parent.

- Use a neutral outer turntable around an authored inner pose. Centre on the intended axis.

- Map pointer X to ±0.7 rad plus optional 0.58 rad/s hover spin. Return by shortest arc.

- Offer keyboard turn steps, touch activation and a reset. Cancel drag on pointer cancellation.

## Walk and resize

- Start at 1.6 m eye height with a 0.25 m horizontal collision radius.

- Sweep the footprint against expanded wall segments. Slide by removing inward normal velocity.

- Update camera aspect and projection after resize. Keep the nearest door frame beyond the near plane.

- Use one renderer with scissored card views. Suspend hidden views and dispose unused render targets.

## Reject these shortcuts

- Reject a painted window behind a solid wall, fixed beam sprites and separate blind clocks.

- Reject uniform metalness, baked highlights in albedo and double gamma conversion.

- Reject per-card WebGL contexts and hover-only controls.

- Reject timeouts that advance hidden intro state after skip. Reduced motion starts in the final pose.

## Mandatory release gates

- Inspect 0.60, 1.22, 1.85, 3.10, 3.70 and 7.20 seconds. Fail on seam drift above one display pixel.

- Require identical final camera matrices and lighting after skip, replay and uninterrupted playback.

- Sweep blind tilt and step sideways. Fail on light through opaque objects or detached beam landings.

- Check narrow and wide screens, door traversal, focus and turn reset. Record p95 against the target frame budget.

## Implementation notes

See [references/room.md](./references/room.md).

Part of the [Aulas de IA Skills](https://aulasdeia.com/skills/threejs-studio-room) ([ES](https://aulasdeia.com/es/skills/threejs-studio-room)) open-source library.
