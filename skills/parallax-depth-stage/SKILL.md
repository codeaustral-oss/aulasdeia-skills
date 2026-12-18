---
name: parallax-depth-stage
description: Creates scroll or pointer parallax from local PNG, WebP and SVG planes, validates depth stacks and preserves source detail. Excludes free camera 3D and single-image color grading.
---

# Build a layered depth stage

Keep the image intact at the centre pose. Every pixel revealed by motion needs a plausible surface behind it.

## Map the composition

- Save the original, trim confirmed scanner margins once and record the crop rectangle.

- Mark the horizon, eye line, subject outline and objects crossing it.

- Group details moving together. Use three planes for a portrait with framing leaves, more for separate ridges.

- Assign positive distances from the camera. Sort descending so the nearest layer paints last.

## Prepare local inputs

- Use hand masks, local rembg output, vector groups or transparent artwork from any generator.

- Keep the source width, height, origin and orientation. Flatten orientation metadata before extracting.

- For SVG, use one shared `viewBox` and explicit dimensions. Embed fonts as outlines where fidelity requires it.

- For generated repairs request only the missing area, matching perspective, texture frequency and lighting.

## Reconstruct hidden surfaces

- Build an opaque far plate with foreground silhouettes removed. Extend repeating lines across the hole.

- Retain cast shadows on their receiver where motion permits. Split shadows needing relative movement.

- Complete partially hidden contours before placing them in front. A notch hugging the hero will expose daylight.

- Keep reflections tied to the reflecting surface. Mask them at the shoreline.

## Recover source detail

- Compare landmarks on unoccluded regions. Correct translation and uniform scale before altering color.

- Measure channel gain and bias on shared midtones. Exclude highlights and thin alpha boundaries.

- Copy original RGB into opaque visible interiors. Erode that mask by two source pixels to protect edge coverage.

- Inspect hair and glass over black, white and checker backgrounds. Remove matte contamination before resizing.

## Validate the stack

- Run [scripts/validate_layer_stack.py](./scripts/validate_layer_stack.py) on the raster directory or manifest.

- Confirm the reported natural ordering or specify explicit distances. Inspect the nearest plane first for accidental reversals.

- Check decoded alpha extrema in the browser. Reject a fully opaque overlay, invisible sheet or perforated base.

- For SVG use the same runtime contract directly. Check its rasterized alpha at delivery resolution.

## Budget memory

- Start with an 8 MiB total transfer ceiling. Record compressed and decoded totals separately.

- Estimate one RGBA copy as `4*width*height*count` bytes. Include compositor surfaces and decode buffers in device tests.

- Five 1920 by 1080 planes need about 39.6 MiB per copy. Cap source resolution to the intended display density.

- For a smaller tier, merge distant sheets with similar movement and resize the entire stack consistently.

## Choose a camera

- For a corridor, push toward the vanishing point. Place every transform origin on that point.

- For a panorama, drift laterally while monitoring frame-touching branches.

- For a portrait, lock the face plane and let the background drift with a smaller amplitude.

- For an idle loop, use `(sin(t), 0.4*sin(2*t))` over one full turn. Disable idle motion during active scroll.

## Compute travel

- Use `g_i = zNear/z_i`. Doubling distance halves translation for a fixed camera shift.

- For hero lock subtract `gHero` from each gain. Negative offsets then move in the opposite direction.

- Map normalized input `(u,v)` in [-1,1] to `(-Ax*u*g, -Ay*v*g)` CSS pixels.

- Start with `Ax=0.025W` and `Ay=0.012H`. Reduce both if the plate lacks repaired margin.

## Cover the frame

- Apply identical base cover and overscan to all planes. Different default scales destroy registration.

- For centred cover use `s >= 1 + 2*max(maxDx/W,maxDy/H)` with absolute displacements.

- Add two pixels per side for rounding. Include optional bob and pointer contributions in the bound.

- For layer pairs extend hidden paint by at least `Ax*abs(gi-gj)` horizontal CSS pixels converted to source space.

## Wire interaction

- Keep the scroll track taller than its sticky viewport. Read progress relative to the track start.

- Use `p=clamp(-trackTop/(trackHeight-stageHeight),0,1)` when travel is positive.

- Map `u=2p-1`. Normalize pointer input within the stage rectangle and clamp combined motion.

- On leave or cancel centre the pointer contribution. Preserve native touch scrolling.

## Schedule compositing

- Decode before replacing the poster. Leave the poster visible on any load failure.

- Read layout once per scheduled frame. Write only `translate3d` and scale on the image elements.

- Use temporary `will-change` during interaction if profiling shows a benefit. Release it after settling.

- For pointer damping use `1-exp(-dt/0.09)` with seconds. Snap below 0.05 CSS pixels.

## Respect the page

- Keep text, links and focus indicators in the DOM above the isolated stack.

- Give decorative sheets empty alt text. Describe meaningful imagery once in the surrounding figure.

- With reduced motion, show a static centre composition and collapse excess scrolling distance.

- Cancel callbacks, remove listeners and disconnect observers on unmount.

## Audit fidelity

- Composite at zero displacement and compare against the same crop, cover scale and color profile.

- Compute mean absolute RGB error on an 8-bit scale. Start with a maximum of 2 inside restored opaque subject regions.

- Inspect a 4x difference image and the three strongest residual clusters. Look for double eyes and shifted lettering.

- Repair the offending mask or patch, then repeat the same comparison.

## Reject these shortcuts

- Reject checkerboard art masquerading as transparency and cutouts trimmed to independent bounds.

- Reject negative CSS stacking indices that place sheets behind the stage.

- Reject background-position animation, unbounded scale growth and permanent animation loops on idle pages.

- Reject a wider sweep that reveals duplicate limbs or disconnected contact shadows.

## Mandatory release gates

- Fail on unreadable images, alpha failures, mixed canvases, incorrect depth order or exceeded budgets.

- Scrub both directions at 0, 25, 50, 75 and 100 percent. Check all pointer corners at portrait and landscape sizes.

- Fail on visible frame edges, ghost silhouettes, broken keyboard navigation or motion in static mode.

- Record the worst error crop, transfer total and p95 frame time on the target device. Require the agreed frame budget.

## Implementation notes

See [references/browser.md](./references/browser.md).

Part of the [Aulas de IA Skills](https://aulasdeia.com/skills/parallax-depth-stage) ([ES](https://aulasdeia.com/es/skills/parallax-depth-stage)) open-source library.
