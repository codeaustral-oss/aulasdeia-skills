# Cinema grammar

## Lens, distance and attention

Treat these as starting positions for a 36 mm horizontal gate.
At distance Z, visible width is approximately Z*36/lensMM in the same units as Z.
For another gate use lensNew=lensMM*newGateWidth/36 to preserve field of view.
Perspective depends on camera position. Change distance deliberately when matching subject size.

| Lens | Distance | Width | Framing and emotional use | Watch |
|---|---:|---:|---|---|
| 18 mm | 3 m | 6 m | wide environment, exposed figure | face stretch near edges |
| 24 mm | 1.6 m | 2.4 m | moving two-shot, shared urgency | foreground scale jumps |
| 35 mm | 1.4 m | 1.44 m | contextual medium, physical presence | distracting background lines |
| 50 mm | 1.25 m | 0.90 m | single, attentive conversation | eyeline drift |
| 65 mm | 0.9 m | 0.50 m | reaction, withheld information | focus crossing the eyes |
| 85 mm | 1 m | 0.42 m | intimate close-up, isolation | loss of spatial context |
| 100 mm | 0.55 m | 0.20 m | tactile insert, decisive detail | minimum focus and breathing |

For close focus validate the real lens or virtual projection with a scale chart.
Keep the eyes near the top third unless negative space carries information.
For a rightward look, start with 60% of horizontal breathing room on the right.
Preserve eyeline height through reverses and test silhouettes at thumbnail scale.
When cutting on the same subject, change angle by about 30° or change shot size decisively.

## Camera choreography

All frame budgets below assume 24 fps. Scale time by F/24.
Use normalized time u in [0,1] and S=u²(3-2u).

| Move | Motivation | Starting prescription | Cut condition |
|---|---|---|---|
| Locked | let a choice register | hold through action plus 12 frames | breath releases |
| Push | viewer understands | reduce distance 12% over 48 frames with S | settle before line ends |
| Pull | reveal consequence | widen distance 30% over 60 frames | new evidence readable |
| Truck | expose occluded clue | travel 0.4 m over 36 frames at 35 mm | foreground clears clue |
| Orbit | reverse allegiance | 18° around target over 48 frames | avoid unintended axis crossing |
| Pan | follow attention | gaze leads by 4 frames, pan 25° over 20 | catch second subject |
| Rack focus | transfer attention | interpolate reciprocal distance over 16 frames | target holds sharp 12 frames |
| Handheld | uncertain observation | band-limited 0.6–1.8 Hz drift under 0.25° | avoid random per-frame jitter |

For a rack between 1 m and 4 m set focus=1/((1-S)/1+S/4).
At midpoint focus reaches 1.6 m. Check foreground blur against the story clue.
For a tracking move, plot projected subject center at every frame.
Flag unintended direction reversals or a correction larger than 2% of frame width in one frame.
For a pan, use blur length approximately shutterAngle/360 times interframe displacement.
Inspect thin vertical lines for strobing at speed.

## Eight lighting and color recipes

Ratios specify isolated key illuminance divided by isolated fill at the subject.
Stops of separation equal log2(key/fill). A 4:1 setup differs by two stops.
Angles are relative to camera looking at the subject. Specify screen side separately.
White balance values are starting points in kelvin. Preserve neutral references before grading.

| Look | Motivated placement | Key / fill and balance | Color and texture | Failure cue |
|---|---|---|---|---|
| Neo-Noir | hard sign left 70°, rear strip right | 8:1, 4300 K | petrol shadows #10333D, red practical #E54939, wet glints | black jacket merges into wall |
| Golden Hour Anamorphic | low sun behind right 140°, warm bounce front | 4:1, 5200 K | straw #EDB96E, cool shade #526E81, oval defocus | flare obscures eye |
| Editorial Daylight | large window left 45°, white card right | 2:1, 5600 K | cream #EFE7D9, slate #465561, fine grain | skin turns gray |
| High-Contrast Monochrome | hard high side key 80°, negative fill | 8:1, 5000 K | restrained toe, bright edge, silver midtones | adjacent costumes collapse |
| Warm Tungsten Practical | shaded table lamp left 55°, bounce above desk | 4:1, 3400 K | amber #D58B49, tobacco #553B30, soft bloom | orange whites lose texture |
| Blue Hour Interior | window behind left 120°, small lamp facing subject | 3:1, 4100 K | blue #355474, peach #E0A079, quiet reflections | blue channel clips |
| Overcast Naturalism | sky dome, black fabric camera right | 1.5:1, 6200 K | moss #65705A, clay #A47059, soft highlights | flat eyes lack catchlight |
| Fluorescent Suspense | overhead pool 75° elevation, narrow doorway rim | 6:1, 4000 K | pale green #B3C4AE, charcoal #252C31, slight haze | green contaminates every neutral |

For anamorphic acquisition de-squeeze once using the recorded squeeze factor.
Check a round object before adding any crop or lens emulation.
For monochrome start with linear Y=0.2126R+0.7152G+0.0722B in linear Rec.709.
Separate equal-luminance wardrobe with lighting before using a stronger contrast curve.
For practicals, preserve the shade weave and allow only the bulb core to clip.
Track key direction in world coordinates across reverse angles.

## Transition and beat matrix

Let C be the first editorial frame of the incoming shot.
A negative offset precedes C. All sound offsets are relative to the sequence clock.

| Device | Picture timing | Sound timing | Seam test |
|---|---|---|---|
| Match cut | compare C-1 and C | shared hit at C | matched centers within 3% of width, scale within 10% |
| Whip pan | accelerate from C-6, decelerate through C+5 | whoosh peak C | same flow direction, speed ratio 0.8–1.25 at seam |
| J-cut | retain outgoing picture until C | incoming audio starts C-12 | 12-frame incoming audio handle |
| L-cut | incoming picture starts C | outgoing audio continues to C+18 exclusive | 18-frame outgoing audio handle |
| Ink spread | reveal over C-8 through C+7 | pen lands C-8, accent C | coverage begins at 0 and ends at 1 |
| Paper fold | rotate about crease C-6 through C+6 | snap at C | hinge stays fixed, correct reverse face |
| Cut on action | outgoing reaches preparation at C-1 | contact at planned action frame | no repeated or skipped phase |

For ink use a normalized seeded field D in [0,1] combining radial distance and fiber noise.
Set threshold h=-0.02+1.04*S and reveal 1-smoothstep(h-0.02,h+0.02,D).
Evaluate S from first through last transition frame inclusive.
For a fold transform each point by pivot+Raxis(π*S)*(point-pivot).
Render both sheet faces with depth testing and cast a moving crease shadow.
Check the edge-on frame for a background hole. Place the incoming surface behind it.
For sound bridges use short edge ramps and preserve a continuous room tone bed.
Avoid equal-power crossfades on identical correlated tracks because the center can swell.

## Finishing controls

Use scene-linear values with diffuse white normalized to 1 for this example.
Build a highlight matte H=max(Y-1,0) and blur with sigma 3 px at 1080p.
Add 0.035*blur(H)*(1,0.32,0.12) before the chosen viewing transform.
Mask the effect away from UI text and compare edges with the pass disabled.
For normalized radius r from center to corner, multiply linear exposure by
2^(-0.22*smoothstep(0.45,1,r)) to darken corners by at most 0.22 stops.
Start display grain at 0.006 RMS in normalized midtones with a shared luminance component.
Taper amplitude toward black and white with 4Y*(1-Y) using display luma.
Check encoded gradients for banding before raising grain.

## Frame-audit rubric

For each entry record version, shot ID, frame range, reference frame, observation, severity and resolution.
Use blocker for broken delivery or story continuity, major for visible craft faults and minor for polish.
Require zero blockers and majors before acceptance. Record all remaining minor items.

| Inspection | Evidence | Reject or investigate |
|---|---|---|
| Timebase | decoded PTS and count | nonmonotonic PTS, missing frames, count differs from N |
| Identity | face and costume crops across all frames | changed features, missing seams, swapped hands |
| Staging | action endpoints and contact strips | sliding feet, prop teleport, broken eyeline |
| Light | matched neutral patch and shadow direction | unmotivated exposure jump over 0.3 stops |
| Surface | tracked skin, fabric and reflections | crawling grain locked to face, inconsistent specular motion |
| Matte | edge crops on light and dark backgrounds | halo, edge chatter, exposed plate boundary |
| Seam | all overlap frames and six neighboring frames per side | flash, axis flip, duplicated action |
| Sound | decoded waveform and cue list | unplanned offset above one frame, clipping, truncated bridge |
| Master | full-program loudness and delivery tags | outside -14 ±0.5 LUFS, above -1 dBTP, wrong transfer |

Measure exposure drift on a stable linear patch as abs(log2(Y2/Y1)) for positive means.
Exclude intentional lighting changes and note the motivated cue.
Use these commands to gather evidence from the actual output.

```sh
ffprobe -v error -count_frames -show_streams -show_format -of json master.mp4
ffprobe -v error -select_streams v:0 -show_frames \
  -show_entries frame=best_effort_timestamp_time -of csv=p=0 master.mp4
ffmpeg -i master.mp4 -map 0:v:0 -fps_mode passthrough -start_number 0 audit/%06d.png
ffmpeg -i master.mp4 -af ebur128=peak=true -f null -
```

Create an empty audit directory for the selected version first.
For 5×4 pages place frame f on page floor(f/20), at column f%5 and row floor((f%20)/5).
Label cells before tiling. Mark unused cells on the last page as empty.
Require the union of reviewed frame ranges to equal [0,N) before reporting complete coverage.
