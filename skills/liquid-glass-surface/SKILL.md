---
name: liquid-glass-surface
description: Implements refractive panels, draggable lenses and localized button presses over live scenes. Excludes ordinary opaque controls, static illustrations and full optical simulations.
---

# Liquid glass surfaces

Use [references/optics.md](./references/optics.md) for implementation details.

## Select a rendering path

Identify the information behind the surface that should remain visible.
Use a single lens for a floating control or inspection tool.
Prefer opaque material for long reading or dense forms.
- Owned scene texture permits spatial refraction.
- Regular DOM content permits a translucent CSS treatment.
- Unknown contrast or reduced transparency calls for solid fill.

Keep one semantic control tree across all three paths.
Keep labels, icons and focus rings above the effect.

## Build a calibration scene

Draw a 1 CSS px diagonal on a 24 px grid.
Add adjacent black, white and saturated patches.
Put a moving object behind the panel.

Start with a 280 × 96 px face and a 24 px corner radius.
Add a 160 × 48 px button and a 48 px circular control.
Record the same scene with the effect off.

Compare face, shoulder and exterior separately.
Use the same fixture after every renderer change.

## Align coordinates

Use CSS pixels, positive right and down, for all distances.
Read the canvas and control client rectangles in one layout pass.
Subtract the canvas origin from the control center.

Allocate the buffer at rounded CSS dimensions times device scale.
Divide by actual buffer dimensions when normalizing fragments.
Flip fragment Y once into the top-left coordinate system.

Convert scene UV separately for its storage orientation.
Recompute on resize, viewport changes, scroll and density changes.
Use an inverse transform for rotated or skewed local hit tests.

## Prepare transmission

Draw the background without glass into a separate color attachment.
Resolve multisampling before reading the texture.
Share the result across non-overlapping controls.

Avoid sampling an attachment currently bound for drawing.
Choose explicit ordering for stacked lenses or merge them.
Decode source color to linear RGB before lighting.

Encode for display once after compositing.
Use clamp-to-edge and add overscan near cropped boundaries.
Refresh the source only when its scene changes.

## Construct the shoulder

Compute signed distance to the nearest rounded edge.
Use negative distance inside and zero on the contour.
Clamp radius to half the shorter dimension.

Start shoulder width at 8 px, capped at 40% of the half-height.
Apply a smooth ramp over the inner shoulder.
Keep tilt zero in the center and cap at 0.85 radians.

Normalize the outward gradient with a guarded denominator.
Use fwidth for coverage before any divergent discard.
Inspect corners for diagonal seams and isolated bright pixels.

## Bend and light

Use incident direction (0,0,-1) and an eye-facing normal.
Start air-to-glass index ratio at 1/1.46.
Project the refracted ray to a backing plane 12 px away.

Clamp the forward denominator to 0.15.
Sample a second color 6 px outward for rim reflection.
Use angle-dependent weighting and suppress reflection on the face.

Reserve a thin highlight for the light-facing edge.
Avoid a constant white border on both sides.
Keep chromatic separation below 0.6 CSS px at the crest.

## Protect legibility

Use an opaque backing under text when the scene can change freely.
Target 4.5:1 for normal type and 3:1 for large type.
Large begins at 24 CSS px regular or 18.67 px bold.

Require 3:1 for necessary outlines, icons and focus indicators.
Test on the lightest and darkest moving frame.
Place a 2 px focus ring outside the clip with 3 px separation.

Use a second contrasting outline for variable surroundings.
Make decorative canvases ignore pointer events and accessibility focus.
Keep hit targets at least 44 × 44 CSS px.

## Track a press

Let a native button own click and keyboard behavior.
Store one pointer ID and one contact per control.
Use the untouched rectangle to normalize the first contact.

Capture the active pointer and ignore unrelated releases.
Anchor the dent at the initial contact throughout a hold.
Drive held strength from 0 to 1 over 80ms ease-out.

Reduce local thickness by up to 30% within a 14 px Gaussian.
Move the visual label at most 1 px while held.
Keep the layout box fixed.

## Resolve activation

Use a dedicated grip for drag when possible.
If shared, classify travel above 6 px as drag and suppress its click.
Check release coordinates explicitly when capture retargets events.

Reject outside release and clear visuals on cancel or window blur.
Treat lost capture as cancellation only while still tracking.
Clear tracking before intentional capture release.

Use centered contact for Space and Enter.
Handle key repeat without creating extra waves.
Commit through click only, independently of animation completion.

## Send the wave

Start the visual on successful activation.
Replace the previous wave on this control, leaving others alone.
Use elapsed time divided by 760ms, clamped to [0,1].

Measure travel to the most distant corner in actual pixels.
Set the band width to 9 px and peak displacement to 2 px.
Subtract a wider, weaker wake from the leading pulse.

Gate rim glints by both crest strength and shoulder weight.
Fade to exact zero before retiring the clock.
Skip the wave under reduced motion.

## Drag and settle

Capture on the grip and store the offset from panel origin.
Track pointer translation directly while moving.
Feed velocity into optional secondary shear capped at 2 degrees.

Pivot the shear at the grip and transform normals consistently.
Use one matrix for the lens, content and hit conversion.
For worker rendering, pair pose and frame by sequence number.

Drop obsolete acknowledgments after cancellation.
On release, damp shear with mass 1, stiffness 400 and damping 40.
Stop below 0.02 degrees and 0.1 degrees/s.

## Provide alternatives

Support arrow-key movement by 8 px and Shift+arrow by 32 px.
Offer reset and a tap-based move control.
Keep the grip reachable after viewport rotation.

Restore the starting pose on Escape.
Use a static tint for held feedback under reduced motion.
Disable elastic lag and settle immediately.

Respect reduced transparency independently of motion.
On graphics context loss reveal the CSS fallback immediately.
Recreate targets and uniforms before resuming.

## Budget the pass

Profile a 10 second drag over the busiest scene.
Allow 16.67ms per frame at 60Hz or 8.33ms at 120Hz.
Start with a lens GPU allocation of 2ms at 60Hz.

Scissor to the visible bounds plus antialias coverage.
Remove spectral taps first when over budget.
Reduce background effects before reducing edge resolution.

Suspend rendering while hidden or stationary over static content.
Dispose textures and detach listeners on teardown.

## Reject these defects

- A screenshot that slides with the lens.
- A blurred center that erases the calibration grid.
- Ring waves stretched into ellipses on wide controls.
- Text or focus sampled into the refractive pass.
- Multiple activations from pointer and click handlers.
- A cancelled press that emits a success pulse.
- One global wave clock restarted by any button.

## Mandatory gates

Record pass or fail per path and density.
- At 1× and 2× the central grid aligns within 0.5 CSS px.
- Exterior pixels beyond antialias coverage match the baseline.
- All four corners bend continuously during scrolling.
- An edge tap reaches the opposite edge last.
- Rapid taps replace the pulse without accumulating brightness.
- Long hold, drag-away and pointer cancellation leave no stuck state.
- Keyboard and touch each commit once per valid action.
- Reversing a drag leaves the grip under the pointer.
- Opaque mode passes contrast and still exposes every action.
- Reduced motion produces no autonomous displacement.
- Idle static scenes schedule zero extra animation frames.

Report measured frame cost, chosen fallback and any untested devices.

Part of the [Aulas de IA Skills](https://aulasdeia.com/skills/liquid-glass-surface) ([ES](https://aulasdeia.com/es/skills/liquid-glass-surface)) open-source library.
