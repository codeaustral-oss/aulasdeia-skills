---
name: collage-broll-engine
description: "Create beat-locked paper collage B-roll for talking heads, explainers and social reels. Use for tactile photo cutouts, kinetic lettering, reusable Canvas or SVG inserts, transparent ProRes or WebM overlays and full-bleed edits."
---

# Collage B-roll Engine

Build reusable paper inserts that make one editorial point per cue.
A viewer should recognize the subject before reading the annotation.
Use [Collage recipes](./references/collage-recipes.md) for surface math, presets and proof checks.

## Choose the deliverable

| Context | Preferred output | Protect |
|---|---|---|
| Talking head | transparent corner or side card | face, hands and subtitles |
| Explainer | full-bleed comparison or evidence card | units and source detail |
| Social reel | vertical subject stack | platform controls and bottom captions |
| Music cut | isolated impact or moving strip | downbeat and next editor cut |

Match the host timeline rate F, frame dimensions, color space and audio origin.
Default to 30 fps, 1920×1080 landscape or 1080×1920 portrait.
Use s=min(W,H)/1080 to scale paper details.
Record start PTS and any trim on the host clip.
Use integer frames local to each insert and a separate timeline placement.
Keep a clean plate for reviewing transparency.
If the host is missing, test on light, dark and high-detail plates.
Mark face clearance as unverified until the intended host is available.

## Plan the cut

Write one sentence connecting the spoken point to the visible evidence.
Select one cutout silhouette, one action and at most one headline per card.
Use an underline for emphasis, an arrow for direction and a stamp for a verdict.
Delete marks that repeat a function.
For a talking head, sample the entire insert for subject movement.
Union face and gesture bounds, then pad by 36s px.
Reserve the actual subtitle band plus 24s px.
Fit the rotated card, border and shadow inside the remaining region.
When the region is too small, switch to a full-bleed insert at the cue.

## Extract reliable anchors

Decode the edit audio to mono float PCM with its sample rate sr.
Keep the unmodified audio for the final edit.
For speech, use the start of the stressed noun or action word.
For music, distinguish onset attacks from the inferred beat grid.
Use a 256-sample hop and keep frame conversion explicit.

```python
import librosa
hop = 256
y, sr = librosa.load("edit.wav", sr=None, mono=True)
env = librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop)
attacks = librosa.onset.onset_detect(onset_envelope=env, sr=sr,
                                       hop_length=hop, units="time")
tempo, grid = librosa.beat.beat_track(onset_envelope=env, sr=sr,
                                       hop_length=hop)
beats = librosa.frames_to_time(grid, sr=sr, hop_length=hop)
```

Audition the first, middle and last detected downbeats.
Correct half-time or double-time errors before assigning pictures.
Snap a grid point to the strongest attack within 50 ms if audible.
When speech is primary, preserve the word and move secondary marks to music.
Reject automatic snaps across a breath or a cut.
If detection is empty, mark attacks manually against the waveform.
Compute cue=floor((sourceSeconds-trimSeconds)*F+0.5) for a trimmed source.
For audio already trimmed, use trimSeconds=0.
Subtract the insert placement frame once to obtain local cues.
Keep original seconds beside quantized frames for reconform.

## Define a reusable card

Implement a pure function drawCard(ctx, spec, frame, layout).
Pass a decoded asset map and a stable seed through spec.
Expose transparent and full-bleed modes with identical geometry.
Use HTML for orchestration, Canvas for texture and SVG for masks and lettering.
Disable CSS clocks and advance only by requested frame.
Preload fonts and images and fail fast on missing glyphs or alpha masks.
Keep source bitmaps immutable across different sizes and seeks.

```json
{
  "id":"price", "seed":41, "frames":72, "mode":"alpha",
  "cue":12, "focus":[0.68,0.42],
  "layers":[
    {"id":"receipt","enterFrame":10,"hold":16,"exitFrame":68,"out":6},
    {"id":"sum","enterFrame":22,"hold":28,"exitFrame":62,"out":4}
  ]
}
```

Define hold as the first settled frame and out as an exit duration.
Require 0 <= enterFrame < hold < exitFrame-out <= exitFrame <= frames.
Draw only for enterFrame <= f < exitFrame.
For zero out, cut directly at exitFrame.
Reference the parent transform for attached labels and pen marks.
Constrain child visibility to the parent interval.
Release the old label slot before the next entrance.
Sort by stable z and ID to eliminate accidental layer swaps.
Clear the entire transparent surface before every draw.
Test f=exitFrame for zero remaining coverage from that layer.

## Build the tactile stack

1. Start with warm newsprint, kraft or yellow editorial board for opaque cards.
2. Anchor paper fibers to the sheet so they move with it.
3. Extract a clean silhouette and remove background color from edge pixels.
4. Apply grayscale contrast 1.25 before a 45° halftone with 5s px maximum dots.
5. Grow a white scissor border 6–8s px using low-frequency edge wobble.
6. Cast the combined silhouette shadow at (5s,7s), blur 6s, alpha 0.30–0.35.
7. Place the bordered photograph above the shadow.
8. Multiply a yellow highlighter sweep beneath the word it emphasizes.
9. Combine felt-marker and dry crayon coverage with max().
10. Cut headline letters from distinct paper scraps and expose them in reading order.

Keep the focal eyes, digits or product contour clear of heavy screens.
Bake static filters into oversampled sprites and cache by scale and seed.
Leave the outer substrate empty in overlay mode.
Resolve paper-dependent blends inside the scrap before exporting alpha.
Supply a separate multiply pass if an effect must interact with host colors.

## Animate physical contact

Use a slap-in with no opacity fade.
At 30 fps expose scale 1.12 at local age 0, 0.97 at 2 and 1.0 at 6.
The compressed pose at age 2 lands on the cue.
Hold the first exposure for two frames and the compressed pose for four.
Set the pivot at the impact point so compression stays planted.
Add a dry impact sound on the first compressed frame when sound is requested.
Keep the incoming layer absent before entry and fully present from entry.
For a cue too early for preroll, extend the edit handles or open already planted.

Use local exposure age k=2*floor((f-enterFrame)/2).
At other rates round action durations to the nearest positive even frame count.
Keep contact and settle separated by at least one two-frame exposure.
Anchor the recalculated entry to preserve exact cue alignment.
Keep holds long enough for max(0.8,wordCount/3) seconds after settling.
If the next cue arrives sooner, shorten the headline or omit a secondary mark.

Quantize paper motion on twos and refresh coarse boil every 8 frames.
Hash (seed,layer ID,floor(k/8),axis) to independent signed values.
Limit displacement to ±1.5s px per axis and rotation to ±0.4°.
Apply this once at group level so shadows and labels stay attached.
Freeze the headline baseline during dense reading.
Keep the host footage and its audio at native cadence.

## Direct moving pieces

Use cubic Bézier control points P0 to P3 in normalized safe-area coordinates.
Evaluate B(u)=(1-u)^3 P0+3(1-u)^2 u P1+3(1-u)u² P2+u³ P3.
Sample 129 points after converting to screen pixels.
Accumulate segment lengths and invert the table for constant-speed travel.
For eased travel use distance fraction u²(3-2u).
Add rotation 4°*sin(4πu)*sin(πu) relative to the base angle.
Reduce wobble until the swept silhouette clears protected subjects.
Use a static pose for zero-length paths.
For an exit, move past the edge by the bounding radius plus shadow padding.
Cut only after the final visible exposure or at a motivated hard cut.

## Assemble the scene library

### Evidence slap

Place the document center at (0.65,0.45) in the available region.
Land the paper on the noun and wait 8 frames before drawing a circle.
Sweep a marker around the total over 12 frames.
Keep the annotated total readable for a full second.
Exit the annotation with the paper.

### Before and after

Give two cutouts the same baseline and apparent scale.
Land the first at cue A and plant the replacement at cue B.
Use side-by-side slots in landscape and stacked slots in portrait.
Keep a shared measurement label stable across the swap.
Retire the previous value before exposing its successor.

### Moving route

Place a torn strip behind three pinned destinations.
Draw the route under a moving vehicle using the same arc-length table.
Plant each pin on an attack and move the vehicle between attacks.
Release intermediate captions as soon as the next leg starts.
Settle the final pin before adding a verdict stamp.

### Cut-letter sting

Use a two-to-five-word headline and premeasure every scrap.
Expose one group per attack with 2-frame offsets inside a group.
Keep letter sequence stable on reverse seeks.
Hold the complete phrase before lifting it away as one sheet.

## Proof before batch output

Generate a labeled sheet for both layouts and each export mode requested.
Include pre-entry, first exposure, compression, settle, full headline and exit boundary.
Inspect at delivery size and at 25% using the recipe checklist.
Scan every frame for intersection with protected regions.
Require zero active labels sharing a slot and zero clipped essential marks.
Compare repeated frame hashes across shuffled seeks.
Reject a failed sheet before starting the full encode.

## Encode and verify

Render sequential straight-alpha RGBA PNG files from frame zero.
Set FPS to the exact edit rate and use the required delivery command.

```sh
ffmpeg -framerate "$FPS" -i frames/%06d.png -c:v prores_ks -profile:v 4 \
  -pix_fmt yuva444p10le -alpha_bits 16 overlay.mov
ffmpeg -framerate "$FPS" -i frames/%06d.png -c:v libvpx-vp9 \
  -pix_fmt yuva420p -auto-alt-ref 0 -b:v 0 -crf 15 overlay.webm
ffmpeg -framerate "$FPS" -i opaque/%06d.png -c:v libx264 \
  -pix_fmt yuv420p -crf 16 -movflags +faststart insert.mp4
```

Use an alpha-capable decoder such as libvpx-vp9 for WebM verification.
Extract decoded alpha and compare against the source at boundaries and contact.
Require transparent corners where designed and solid interiors above 0.98 alpha.
Review composites on black, white and the intended host for dark fringes.
Check actual decoded count, rate, orientation and duration against the card spec.
Require contact within one frame of each target in the assembled edit.
Audition any supplied effects against the voice and check for doubled impacts.
Return reusable card source, media, placement frames and the proof sheet.
Document alpha interpretation, missing host checks and any retimed cues.

---
Canonical reference: [PT](https://aulasdeia.com/skills/collage-broll-engine) · [ES](https://aulasdeia.com/es/skills/collage-broll-engine)
