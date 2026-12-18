---
name: papercraft-scroll-world
description: Stages reversible papercraft scroll stories with cut sheets, hinged Three.js scenery, printed textures and miniature cameras. Excludes ordinary image parallax and physical print dielines.
---

# Choreograph a pop-up world

Make each stop legible as a still. The folded page should already show where the path goes and what will stand up.

## Write a scene score

- Name the place, season, hour, largest silhouette and destination.

- Use the hero height H as the scale unit. Without a character, use the entry door height.

- For each beat record a page location, hinge direction, reveal interval and camera target.

- Reserve a quiet area for live text at each target aspect ratio.

## Pick the construction

- Use a cut sheet for a distant silhouette seen from one angle.

- Use two interlocked sheets at 90 degrees for trees viewed from multiple sides.

- Use hinged walls and roof tabs for occupied buildings. Leave real openings along the path.

- Use a deck on stringers for a bridge and separate treads for stairs. Keep rises below 0.125H.

## Make the print

- Build a palette from ground, shadow, dark ink, light stock and one attention color.

- Separate successive landscape bands by roughly 10 to 15 percentage points of lightness.

- Layer a base wash, large cut color masses, irregular edge pigment and sparse printed detail.

- Share a quiet fibre field across each sheet. Keep fibre finer than the smallest printed ornament.

## Cut the cards

- Validate simple outlines, hole winding and minimum bridges between holes.

- Extrude 0.008H as a first stock thickness. Use matte faces and slightly darker cut edges.

- Use the actual contour for silhouettes. Reserve alpha testing for fine printed holes.

- Keep folded bases continuous and remove bright sticker borders from internal seams.

## Lay out the ground

- Project corner rays onto the page throughout the camera path. Extend the print past their union.

- Draw a path or watercourse through successive focal areas. Vary its width at turns.

- Place chunky foreground forms near the bottom edge and preserve readable gaps around the hero.

- Stagger distant rows so the tallest buildings avoid edge-on tangencies.

## Engineer the folds

- Place each origin on its crease. Store the card upright in local XY with the base at y=0.

- Use an outer group for compass heading and an inner hinge rotating about local X.

- Test the flat footprint and the entire arc against neighbours. Reverse fold direction where necessary.

- Order overlapping sheets so the top one lifts first. Offset stacked flat faces by stock thickness.

## Normalize native scroll

- Use one sticky stage inside a taller track. Start with one viewport of travel per major beat.

- Compute travel from measured track height minus measured stage height.

- Clamp `p=-trackTop/travel` to [0,1]. Select a settled view if travel is zero.

- For a beat [a,b] compute `u=clamp((p-a)/(b-a),0,1)` with b greater than a.

## Allocate the sequence

- Hold the printed route from 0 to 0.08. Let a corner tab introduce depth.

- Raise the first bank from 0.08 to 0.32. Follow with the bridge over 0.26 to 0.48.

- Move the traveller across the settled deck from 0.50 to 0.72.

- Reveal the destination from 0.68 to 0.91. Reserve the last 9% for reading.

## Choose one clock

- For direct scroll use an analytic curve or a baked spring lookup indexed by u.

- For autoplay integrate in fixed 1/240 s steps. Advance velocity before displacement.

- For interactive retargeting preserve velocity and switch the goal. Record state for reproducible playback.

- For reverse seeking sample the curve directly. Never integrate dissipative physics backward.

## Shape the response

- Start with 0.24 s to upright, 10% overshoot and a 4.5 Hz settling oscillation.

- Spread neighbouring starts over 0.2 to 0.35 virtual seconds. Delay children at least 0.02 s.

- Clamp rigid load-bearing decks to their stop. Apply quiver only where stock can flex.

- Seat a closing sheet on the page with at most one rebound below 3% of travel.

## Direct the miniature camera

- Begin at 27 degrees vertical FOV, 47 degrees downward pitch and 28 degrees off the street axis.

- Frame the traveller at 8% of picture height and aim ahead along the route.

- Glide targets with `u*u*(3-2*u)`. Leave the camera still during critical hinge contacts.

- Focus on the active crease or chest. Keep about 30% of frame height sharp.

## Add selective life

- Drive gait from distance along the deck. For a 0.58H step use phase `pi*distance/(0.58H)`.

- Swing opposed arms and legs with a shared phase. Reduce carried-arm amplitude to one quarter.

- Fade wind in after settling. Use 0.6 to 2.2 degrees at 0.42 to 0.8 Hz on flexible sheets.

- Keep walls and walkable surfaces still. Reuse a small seeded pool of weather shapes appropriate to the location.

## Light the layers

- Use a warm side key around 50 degrees elevation and a weaker frontal fill.

- Tint indirect light with the local paper color. Verify that upright faces retain printed detail.

- Fit the shadow frustum to the current group including tall casters beyond the crop.

- Disable shadows on tiny airborne flecks. Clamp blur near silhouette boundaries.

## Protect interaction

- Keep headings and navigation in document order. Link chapter controls to real scroll positions.

- With reduced motion show settled chapter illustrations and remove long pinned stretches.

- Measure layout after fonts and images settle. Recompute camera fit and progress on resize.

- Pause offscreen drawing. Cache printed canvases and batch repeated stationary cutouts.

## Reject these shortcuts

- Reject scaling a house from zero, floating hinge feet and a walk through a painted doorway.

- Reject glossy plastic bevels, thick black outlines and full-frame haze hiding empty terrain.

- Reject nested scroll interception, direction-specific callbacks and random values chosen inside draw.

- Reject continuous camera chase when a stationary hold would keep text readable.

## Mandatory release gates

- Capture flat, first contact, maximum overshoot, crossing and finale at desktop and phone sizes.

- Seek each sample from both directions. Fail if camera or hinge transforms differ at identical progress.

- Inspect 3x crops for clipping, unsupported feet, cut halos and page edges. Keep clipped highlights below 1% for matte daylight.

- Verify chapter navigation, static mode and live p95 frame time. Report any missed target with its progress value.

## Implementation notes

See [references/folds.md](./references/folds.md).

Part of the [Aulas de IA Skills](https://aulasdeia.com/skills/papercraft-scroll-world) ([ES](https://aulasdeia.com/es/skills/papercraft-scroll-world)) open-source library.
