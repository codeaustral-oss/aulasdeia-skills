---
name: aaa-graphics-lexicon
description: Translates game art and responsiveness goals into rendering, physics and animation decisions with measurable tradeoffs. Excludes still-image prompting and general game design brainstorming.
---

# Turn graphics vocabulary into engineering decisions

Translate a request like “make the alley feel wet and heavy” into observations a reviewer can reproduce. Specify the visible cue, its cause, one implementation and a fallback.

## Establish a baseline

- Record device, resolution, refresh target, engine, renderer and supported feature tiers.

- Choose three repeatable shots covering still detail, lateral motion and newly revealed surfaces.

- Freeze seed, weather, exposure and input replay. Save a baseline frame and timing trace.

- Allocate `1000/targetHz` ms per frame. At 60 Hz reserve 2 ms of 16.67 for variation.

## Find the bottleneck

- Compare CPU submission, GPU execution and presentation intervals separately.

- Halve each render dimension. A strong GPU reduction implicates pixel work or bandwidth.

- Hold resolution and reduce object count. Inspect submission time and vertex cost.

- For sporadic spikes separate streaming, shader compilation, garbage collection and simulation catch-up.

## Choose a render path

- For few lights and hardware MSAA start with forward shading.

- For many local lights bin by screen tile and depth slice. Inspect the longest cluster list.

- For many opaque materials sharing light evaluation consider deferred shading and budget G-buffer traffic.

- Route glass and blended particles through a separate forward pass. Document depth and sort policy.

## Calibrate the image

- Decode color textures from sRGB. Keep scalar masks and tangent normals in data space.

- Accumulate scene lighting in linear HDR. Choose one tone curve and one display conversion.

- Use `EV100=log2(N²/t * 100/ISO)` for aperture N and shutter seconds t.

- Lock white balance and exposure while tuning lights. Reintroduce adaptation only after checking cuts.

## Select indirect light

- For fixed rooms bake diffuse lightmaps and use probes on moving objects.

- For moving walls try dynamic irradiance probes. Test leaks with a dark adjacent room.

- For contact bounce use screen-space GI with an offscreen fallback.

- For rapid lighting changes budget cache refresh by visibility and record time to convergence.

## Anchor contact

- For directional outdoor light fit cascades to camera depth intervals. Stabilize each in light texels.

- For acne adjust slope bias before increasing the constant offset. Check for detached feet.

- Use short-range contact shadows for missing thin detail. Disable them to diagnose disappearing screen-edge contacts.

- Apply ambient occlusion to indirect visibility and avoid compounding baked and dynamic occlusion.

## Choose reflections

- Begin with prefiltered IBL and local box-projected probes for interiors.

- For one dominant flat reflector measure the cost of a mirrored camera with clipping.

- For moving visible detail trace SSR against hierarchical depth. Fade misses into probes.

- Use ray queries for important offscreen hits when acceleration structure updates fit the frame.

## Specify surface response

- Set metalness from the exposed surface. A painted steel panel exposes dielectric paint until chipped.

- Use roughness to control lobe width. Correct normal-map variance before adding sharpness.

- Model silhouette-breaking bevels. Reserve parallax occlusion for relief inside an outline.

- For wet streets lower roughness selectively in depressions and compare at grazing incidence.

## Manage geometry

- Use instances for repeated meshes and HLOD for distant groups with stable silhouettes.

- Estimate projected radius as `r*heightPx/(2*z*tan(fovY/2))` for small objects at positive view depth z.

- Use separate enter and exit thresholds to prevent LOD oscillation.

- Test occlusion on rapid turns. Preserve recently visible objects while stale depth becomes unreliable.

## Build temporal stability

- Render a velocity debug view for rigid objects, skinned meshes and wind-deformed foliage.

- Reproject history using the engine's vector sign and jitter convention.

- Reject history on depth mismatch or camera cuts. Clamp residual history to a local color range.

- If trails remain, isolate alpha effects and reactive masks before changing global history weight.

## Direct atmosphere and effects

- Use depth-dependent extinction for aerial perspective. Test shafts against moving blockers.

- Choose Gerstner waves for a small set of directional swells and spectral synthesis for broad ocean variation.

- Fade soft particles against scene depth. Cap transparent coverage in the worst overlapping burst.

- Keep bloom downstream of HDR highlights and verify UI remains readable with bloom disabled.

## Tune response

- Sample input before simulation. Use a fixed step and interpolate visual poses between completed states.

- Begin jump forgiveness with 80 ms coyote time and 100 ms input buffering. Consume each press once.

- Smooth a camera target with `1-exp(-dt/tau)`. Begin at tau=0.12 s and measure reversal lag.

- Keep aim and collision independent of visual shake. Provide a zero-shake option.

## Coordinate impact

- Place anticipation before the active hit window. Log the exact simulation tick of contact.

- Trigger sound, particles and haptics from one contact event with a stable identifier.

- Start with 40 ms local hit stop on a heavy strike. Keep input capture and network clocks running.

- Decay trauma over real time and scale shake by trauma squared. Test repeated hits for saturation.

## Choose an integration

- Identify the missing capability and inspect existing engine support first.

- Select one candidate from the implementation notes. Define data ownership and the offline/runtime boundary.

- Prototype a representative asset with conversion, streaming and teardown included.

- Compare baseline and candidate on the same replay. Keep a switch for the previous path.

## Reject these shortcuts

- Reject effect lists without target shots, hardware tiers or failure criteria.

- Reject global contrast to repair missing contact and bloom to repair flat material response.

- Reject frame generation as evidence of lower input latency.

- Reject simultaneous changes to resolution, lighting and animation in a single-variable test.

## Mandatory acceptance gates

- Require matched A/B captures at rest, in motion and after disocclusion. Fail on new trails, light leaks or unstable edges.

- Profile a warm replay and a cold traversal separately. Report p50, p95, p99 and worst hitch with cause.

- Fail when the agreed frame, memory or input latency threshold is exceeded. Test the lowest supported tier.

- Deliver the selected technique, rejected option, measured delta, fallback and reproduction steps. Mark unmeasured claims as hypotheses.

## Implementation notes

See [references/decisions.md](./references/decisions.md).

Part of the [Aulas de IA Skills](https://aulasdeia.com/skills/aaa-graphics-lexicon) ([ES](https://aulasdeia.com/es/skills/aaa-graphics-lexicon)) open-source library.
