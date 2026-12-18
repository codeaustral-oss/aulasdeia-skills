# Archetypes and recipes

All sizes are resolved output pixels on a 1080 px short edge.
Use local font files and pin weights. Reflow after any font substitution.

## Shared camera and timing primitives

For an interval [a,b] with distinct endpoints, clamp u=(f-a)/(b-a) to [0,1].
Use smoothstep S=u²(3-2u) for gentle travel and Q=1-(1-u)³ for quick marks.
Use J=6u⁵-15u⁴+10u³ for a camera settling at rest.
Interpolate zoom as z=exp(log(z0)+J*log(z1/z0)) for positive endpoints.
Project world point P to screen anchor A plus z*(P-focus).
To lock a landmark during zoom, set focus to that landmark and animate A separately.
Cap octave speed at 1.5 per second. Since peak J' is 1.875, allocate at least
ceil(F*1.875*abs(log2(z1/z0))/1.5) intervals for this move.
At 30 fps a 2× push needs 38 intervals. Start on frame 0 and settle at 38.
Keep the object alive through frame 38 by assigning end >=39.
Clear cached labels, masks and depth attachments at the exclusive end.
Test a backward seek from end+1 to end-1 and compare to a clean render.

## 1. Engraved Cartographic Editorial

Use when terrain or a route explains cause and effect.

- Paper #F3E8CF, ink #213532, shoal #95B7AF, route #A03925.
- Set Source Serif 4 Semibold 76/82 for titles and IBM Plex Sans Medium 38/46 for labels.
- Project longitude and latitude into planar coordinates before fitting the camera.
- Densify long segments so projected chord error stays below 0.5 px at maximum zoom.
- Clip filled polygons against a padded viewport with full polygon clipping.
- Preserve winding and holes. Close open coastlines along known land-side boundary corners off canvas.
- A straight chord between clipped endpoints creates false triangular land.
- Hatch at 32° in world space, 1.4 px ink every 7 px at reference scale.
- Intersect the hatch mask with land. Add a second 118° pass only above the elevation threshold.
- Compute a signed distance field positive seaward in resolved pixels.
- Trace water-only contours at 6, 13 and 22 px with 1.5 px strokes at 60%, 40%, 25%.
- Offset in screen pixels. Degree offsets change apparent spacing with latitude.
- Bake static detail at the closest view and generate linear-light mipmaps.
- Select level log2(source texels per output pixel), clamp to the pyramid and blend neighboring levels.
- Fade hatch contrast as projected pitch drops from 4 to 2 px.
- Hold seeded line perturbation for two frames using floor(f/2), amplitude 0.35 px.
- Keep names and coast geometry fixed during this boil.
- Draw the route by arc length with S over 24 frames at 30 fps.
- Begin the log push only after the destination is identifiable.
- Inspect narrow straits and screen edges during the fastest zoom.

## 2. Geometric Vector Flat

Use when pieces split, flow, stack or recombine.

- Ground #FFF6DF, outline #192945, action #EA654A, secondary #63BDB3.
- Set Manrope ExtraBold 80/86 and Manrope Bold 40/48.
- Snap base geometry to a 12 px grid with 24 px corner radii and 4 px outlines.
- Build silhouettes from unions before stroking to eliminate internal seams.
- Separate moving pieces by at least 12 px at rest.
- Reveal the main piece with Q over 10 frames and trail peers by 3 frames each.
- Preserve mass by giving child areas proportional to their shares.
- For equal disks splitting into n, use child radius r/sqrt(n).
- Hold zoom at 1 during division. Recenter with J over 18 frames afterward.
- Test the silhouette at 15% scale. Remove detail if the split reads as a dissolve.

## 3. 3D Isometric Architectural Diagram

Use when exploded views expose physical dependencies.

- Ground #EBEFF0, structure #C3D2DA, cut plane #D26B39, ink #152834.
- Set IBM Plex Sans Bold 68/74 and IBM Plex Mono Medium 36/44.
- Place an orthographic camera along normalized (1,1,1) with Y up.
- Use 45° azimuth and 35.264° elevation. Fit all eight exploded bounding corners.
- Let projected width and height be w,h. Set view height to 1.12*max(h,w/aspect).
- Divide view height by log-interpolated zoom and update the projection matrix.
- Light from upper left with a 3:1 key to fill ratio and 12 px soft contact shadows.
- Lift each floor by 0.35 storey heights times its index using J over 22 frames.
- Project leaders from transformed vertices and depth-test their anchors.
- Reject hidden anchors or reroute them to the visible face.
- Offset coplanar decals with polygon offset to prevent depth flicker.
- Check the widest explosion in portrait before choosing the camera crop.

## 4. Mathematical Vector Proof

Use when an invariant must survive a transformation.

- Ground #101923, givens #E7EEF6, active #70E3BF, counterexample #FFAE78.
- Set STIX Two Math 58 px for equations and Source Sans 3 Semibold 38/46 for notes.
- Give both axes the same pixels per unit for angle or area proofs.
- Compute intersections analytically and branch near parallelism at normalized determinant <1e-8.
- Sample curves recursively until projected midpoint error is below 0.4 px.
- Break paths at singularities and explicitly test inflection intervals.
- Draw the construction with S over 18 frames. Pause 12 frames before substitution.
- Match equation terms by semantic ID and move their baselines with J.
- Cross-check equality numerically at endpoints and 11 interior samples.
- For rigid moves require relative length drift below 1e-6 in world coordinates.
- Keep zoom fixed across the equality or apply the identical log zoom to both sides.
- Retire canceled terms before inserting the simplified expression.

## 5. Kinetic Data Storytelling

Use when the size of a change carries the claim.

- Paper #FAF8F2, ink #172E37, series #246683, focus #B34323.
- Set Inter Bold 74/80 and Inter Medium 40/48 with tabular numerals.
- Map y(v)=bottom-height*(v-min)/(max-min). Reject empty or constant domains until padded.
- Include zero for bars and draw signed bars between y(0) and y(v).
- Encode bubbles by radius sqrt(value/maxValue)*R for nonnegative values.
- Keep missing data visibly distinct from zero.
- Animate a shared scalar S over 20 frames for the mark and its numeric label.
- Round only at formatting time and verify the terminal string against source data.
- Freeze rank order during growth. Reorder in a separate 16-frame J interval.
- Keep camera zoom at 1 during comparisons. Use an explicitly labeled inset for detail.
- Check units, denominator, date range and rounding at every settled state.

## 6. Terminal and Code Walkthrough

Use when a specific execution step explains an output.

- Panel #10171E, body #E6EDF3, string #A9DC96, cursor #FFD166.
- Set JetBrains Mono Medium 36/50 and Inter Semibold 48/56 for annotations.
- Measure the longest expanded line with ligatures disabled and a 2-space tab stop.
- Split at syntax boundaries when width exceeds the panel minus 64 px.
- Preserve source line numbers across wrapped continuations.
- Cache syntax tokens from the entire snippet before revealing grapheme clusters.
- Reveal identifiers as units on 2-frame steps. Hold 8 frames at a branch.
- Move a 4 px gutter indicator with Q over 6 frames.
- Derive output from a verified trace and keep stdout separate from typed input.
- Scroll in integer line heights with S over 12 frames.
- Use a log push only between reading states and rerasterize text at the final scale.
- Remove cursor, selection and old tooltips at the panel end.
- Seek to the first frame after each cut and reject stray glyphs or stale results.
