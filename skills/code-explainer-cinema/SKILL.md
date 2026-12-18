---
name: code-explainer-cinema
description: "Build voiceover-synced animated explainers entirely in code with Canvas, SVG, Three.js or Python. Use for deterministic frame rendering, dual-aspect layouts, procedural sound, automated readability checks and measured H.264 delivery."
---

# Code Explainer Cinema

Build a narrated explanation from local assets and executable geometry.
Keep video-generation API spend at $0.
Deliver a seekable scene, timed evidence, two layouts and measured masters.

## Establish the visual argument

Write the question the viewer can answer at the end.
Break the approved narration into claims and identify a drawable change for each.
Give each quantity a unit, each comparison a baseline and each process an initial state.
Preserve uncertainty in the graphic whenever the narration qualifies a claim.
For each sentence, sketch the state before and after the operative verb.
Delete decorations that compete with the change.

Choose one system from [Archetypes and recipes](./references/archetypes-and-recipes.md).
Use Canvas for stipple, paths and dense marks.
Use SVG for inspectable vector geometry and explicit text anchors.
Use Three.js for occlusion, lighting or genuine changes in perspective.
Use Python with Pillow and OpenCV for offline raster pipelines.
Keep one shared timeline even when mixing renderers.

## Freeze the clock

Default to 30 progressive frames per second and 48 kHz PCM.
Record the requested rate as a rational p/q and use F=p/q.
Let S be the number of samples per channel including intentional room tone.
Compute N=ceil(S*p/(48000*q)) and DUR=N/F.
Pad audio to round(48000*N/F) samples per channel.
Frame f owns [f/F,(f+1)/F), for integers 0 through N-1.
Round absolute cue times once with floor(seconds*F+0.5).
Never accumulate rounded beat lengths.
Store asset digests, font files, renderer version, dimensions and seed with the timeline.

## Align speech before animation

1. Lock the voice edit, including breaths and pickup replacements.
2. Run faster-whisper locally with word_timestamps=True.
3. Align recognized tokens to the approved transcript by sequence alignment.
4. Normalize punctuation and spoken numbers for matching only.
5. Inspect substitutions, repeated words and confidence below 0.75 by ear.
6. Mark a single beat per sentence and a stressed cue word within it.
7. Use subordinate events for internal clauses.
8. Preserve each word's start, end, evidence source and correction status.

When word alignment is unavailable, measure RMS over 20 ms windows at 10 ms hops.
Treat runs below -38 dBFS for at least 180 ms as candidate gaps.
Check the threshold against room noise and quiet consonants.
Assign phrases to voiced spans using pauses and transcript order.
Within a span [a,b], give word i weight w_i=max(1,spoken syllables).
Estimate its start as a+(b-a)*sum(weights before i)/sum(all weights).
Split spans at manually confirmed anchors and recompute within each partition.
Mark estimates and listen across every stressed cue before locking.
When only a script exists, deliver a provisional timing sheet and identify missing audio.

## Turn cues into events

Start the visual 4–6 frames before the spoken cue.
Land the meaningful change on the cue and keep the result readable.
Clamp early entries to zero or add preroll before freezing the clock.
Give each object an exclusive end and an explicit owner beat.
Transfer a persistent object by ID without drawing a second copy.

```json
{
  "id":"b03", "sentence":"The flow doubles.",
  "word":"doubles", "cue":96, "enter":91, "end":143,
  "from":12, "to":24, "unit":"L/s", "sound":"pop"
}
```

At 30 fps the onset is 3.200 s and the lead is 167 ms.
Reveal the second stream at 96 and retire its temporary pointer at 143.
Keep a short label stable for at least max(1,wordCount/3) seconds.
Trim copy or reserve the following beat if speech outruns reading.
Reject duplicate IDs, nonfinite values and intervals outside the master.

## Implement the browser contract

Expose these fields on the scene window.
Keep time in seconds at the boundary and frames inside the evaluator.

```js
window.READY = false
window.DUR = N / F
window.EV = Object.freeze(events.map(e => Object.freeze({...e})))
function state(t) {
  if (!Number.isFinite(t) || t < 0 || t >= window.DUR) throw RangeError("time")
  const f = Math.min(N-1, Math.floor(t*F + 1e-8))
  const live = window.EV.filter(e => e.enter <= f && f < e.end)
  return layout(live, f, W, H)
}
window.TEXTS = t => state(t).texts
window.render = t => {
  const scene = state(t)
  resetAndClear()
  paint(scene)
}
window.seekTo = t => window.render(t)
async function boot() {
  await loadAssets()
  await document.fonts.ready
  await buildCaches()
  window.render(0)
  window.READY = true
}
boot().catch(e => { window.bootError = String(e) })
```

Supply layout, reset, paint and loading functions in the scene module.
Explicitly load each font weight and decode images before building metrics.
Freeze nested event data too when using arrays or objects.
Reset transforms, clip stack, blend state, depth and framebuffer on each seek.
Evaluate every tween from its absolute endpoints.
Ban Math.random(), Date.now(), requestAnimationFrame clocks and free-running CSS.
Index noise by (seed,object ID,frame bucket) with a stable integer hash.
Precompute particles or solve trajectories analytically.
Rebuild temporal effects from a fixed window of prior states on every seek.

For HiDPI, keep W,H in output pixels and allocate kW by kH with k=2.
Set the drawing transform to k once per cleared frame.
Resolve to W by H with area filtering and capture at device scale 1.
For Three.js, update world matrices before projecting labels.
Read pixels in the same draw or preserve the drawing buffer.
In Python implement render(f), texts(f) and the same event selection.
Convert RGB to BGR once at the OpenCV boundary.

## Compose two independent layouts

| Layout | Live text rectangle in pixels | Default structure |
|---|---|---|
| 1920×1080 | (96,54) to (1824,1026) | diagram left 60%, reading rail right |
| 1080×1920 | (72,160) to (1008,1660) | claim above diagram, result below |

Reserve any caption band and platform controls as additional obstacles.
Recompute camera fit, line breaks, callout routes and anchors per layout.
Start with 72 px headlines and 42 px labels at either resolution.
Measure actual ascenders, descenders, stroke and multiline leading.
Move labels to an indexed legend before shrinking below 32 px.
Keep type upright and screen-sized when the world zooms.

## Run automated readcheck before encoding

Return one TEXTS record per visible text block with id, string, ink bounds and color.
Transform all four ink corners into final screen coordinates.
Include animated scale, rotation, perspective division and any halo.
Reject behind-camera labels and clipped glyphs even when their visible fragment fits.
Expand each axis-aligned box by 4 px and require containment in the live rectangle.
For every pair compute intersection width and height with negative spans clamped to zero.
Set I=width*height and IoU=I/(areaA+areaB-I).
Require positive box area and IoU == 0 on every frame.
Report the first failing frame, offending IDs and overlap dimensions.

Render a clean background pass without foreground glyphs.
Decode each normalized sRGB channel c to linear light.
Use c/12.92 below 0.04045 and ((c+0.055)/1.055)^2.4 otherwise.
Compute L=0.2126R+0.7152G+0.0722B.
Compare solid glyph interiors against the plate beneath their actual masks.
Require (Lbright+0.05)/(Ldark+0.05) >= 4.5 across the text.
Add a backing plate or relocate the label on failure.

Sample the active diagram at 320 px wide before adding grain.
Compare luma every 0.25 s on a normalized 0–1 scale.
Flag any continuous second with under 0.5% of pixels changing by over 0.03 per comparison.
Resolve dead holds with a meaningful trace, changing quantity or guided highlight.
Document deliberate reading pauses with start, end and reading target.
Reject accidental flicker even when it clears the motion threshold.

## Build sound against the same frame list

Synthesize mono Foley at 48 kHz with seeded noise and short edge ramps.
Use t in seconds from the sound onset and normalize after filtering.

| Event | Synthesis | Sync point |
|---|---|---|
| Whoosh | 220 ms noise, bandpass center 400→4200 Hz, sine-squared envelope | center at crossing |
| Pop | 85 ms sine, instantaneous frequency 820→210 Hz, exp(-45t) | reveal |
| Paper slap | 55 ms high-pass noise plus 140 Hz body decaying over 110 ms | contact |
| Marker scratch | 1.8–6 kHz noise pulsed at 23 Hz, gain follows pen speed | pen down |
| Typewriter tick | 6 ms noise plus 32 ms damped 2.4 kHz ring | glyph onset |

Integrate changing frequency into phase with increments 2π*f/48000.
Set combined effects peak near 0.3 times the voice peak in linear amplitude.
Duck music by 9 dB under speech using 30 ms lookahead and 250 ms release.
Apply gain 10^(-9/20) at full duck and bridge gaps shorter than 150 ms.
Listen for consonant masking and trim competing transients.
Print the padded stereo premix before measurement.

## Inspect proofs and encode

Seek frames A,B,A in a fresh session and compare both A pixel hashes.
Build a mandatory 10–12 frame contact sheet per aspect before the full render.
Include opening, densest labels, maximum zoom, cue contacts, exits and final frame.
Inspect thumbnails for hierarchy and full-size crops for shimmer or missing glyphs.
Fix failures in layout or timing and regenerate affected proofs.

Launch a sandboxed headless browser with fixed viewport and local assets.
Wait for READY with a timeout and fail immediately on bootError.
For each frame await page.evaluate(t => window.seekTo(t), frame / fps).
Pipe one lossless PNG per step in order, honoring stdin backpressure.
Close stdin after N frames and require a zero encoder exit.

```sh
ffmpeg -f image2pipe -framerate "$FPS" -vcodec png -i pipe:0 \
  -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" \
  -c:v libx264 -crf 16 -preset slow -colorspace bt709 picture.mp4
ffmpeg -i mix.wav -af loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json -f null -
```

Use the measured JSON input_i, input_tp, input_lra, input_thresh and target_offset below.
Set I, TP, LRA, TH and OFF respectively to those finite values.

```sh
ffmpeg -i picture.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy \
  -af "loudnorm=I=-14:TP=-1:LRA=11:measured_I=$I:measured_TP=$TP:measured_LRA=$LRA:measured_thresh=$TH:offset=$OFF:linear=true" \
  -ar 48000 -c:a aac -b:a 256k -movflags +faststart master.mp4
ffmpeg -i master.mp4 -af ebur128=peak=true -f null -
```

## Release gate

Count decoded frames with ffprobe -count_frames and require exactly N.
Check rate, dimensions, first PTS, final duration and audio drift within one frame.
Require EBU R128 integrated loudness -14 ±0.5 LUFS and true peak <= -1.0 dBTP.
If AAC overshoots, lower the limiter ceiling and repeat both measurement passes.
Review the decoded opening, cue frames and last second with headphones.
Ship both masters, source, event map, contact sheets and measured QA results.
Identify any unavailable evidence explicitly in the handoff.

---
Canonical reference: [PT](https://aulasdeia.com/skills/code-explainer-cinema) · [ES](https://aulasdeia.com/es/skills/code-explainer-cinema)
