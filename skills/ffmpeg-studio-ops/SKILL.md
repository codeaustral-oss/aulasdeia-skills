---
name: ffmpeg-studio-ops
description: "Inspect, edit and verify local media with FFmpeg and ffprobe. Use for two-pass loudness mastering, precise trims, safe concatenation, hardware transcoding, captions, reframing, contact sheets and social exports."
---

# FFmpeg studio operations

Work locally from immutable source media.
Choose a fresh output path for each revision.
Start by identifying the target playback surface and the streams to retain.
Use the measure, edit and verify cycle for every delivery file.

## Tools and scope

Run examples from the skill directory.
The [Python helper](./scripts/ffmpeg_ops.py) uses the standard library and local binaries.
Use Python 3.9 or newer.
Inspect installed capabilities before selecting an encoder or subtitle renderer.

```sh
./scripts/ffmpeg_ops.py --help
ffmpeg -hide_banner -version
ffmpeg -hide_banner -encoders
ffmpeg -hide_banner -filters
```

Check for libx264, AAC and the filters needed by the job.
Burned captions require a build with the subtitles filter and local fonts.
Hardware acceleration requires a compatible device and a working driver.
Use [the filtergraph cookbook](./references/filtergraph-cookbook.md) for manual pipelines.

## Measure the source

```sh
./scripts/ffmpeg_ops.py probe source.mp4 > source.json
```

Read source.format for container duration, start time and tags.
Read source.streams for each candidate picture and sound track.
The helper selects the first playable video and first audio stream.
Remap languages, commentary or separate stems before using the defaults.
Preserve additional streams explicitly in a custom command when required.

| Inspect | Decision |
|---|---|
| width, height, rotation | Establish displayed orientation before cropping |
| sample_aspect_ratio, display_aspect_ratio | Resolve anamorphic material to square pixels |
| avg_frame_rate, r_frame_rate, time_base | Check timestamp precision and expected cadence |
| cadence | Inspect the final vfrdet result for variable frame durations |
| pix_fmt, bits_per_raw_sample | Identify alpha, bit depth and chroma subsampling |
| color_space, color_range | Match matrix and levels to the intended output |
| color_transfer, color_primaries | Identify HDR and wide-gamut inputs |
| sample_rate, channels, channel_layout | Choose resampling and downmix policy |
| start_time, duration | Check offsets, missing tails and container padding |

Probe decodes the video for cadence analysis.
Use probe --dry-run to inspect metadata alone on very long sources.
A difference between nominal and average rate warrants a timestamp check.
Repeated images in a CFR stream can still produce visually uneven motion.
Inspect representative pans before committing to a cadence conversion.

## Plan the operation

Use --dry-run before a costly or unfamiliar job.
It probes real files and returns command arrays as JSON.
Measurements in a planned second pass appear as symbolic fields.
Run the helper without --dry-run to collect the values and execute the graph.
Check process status before consuming stdout.
Operational failures return diagnostics on stderr.

```sh
./scripts/ffmpeg_ops.py --dry-run social-master source.mp4 review.mp4 --preset reels
```

Use existing destination directories with room for a complete new encode.
The helper stages media beside the destination and publishes via a hard link.
Use a local filesystem with hard-link support.
Intermediate command paths in completed reports are temporary.
Archive the invocation and report for reproducibility.

## Trim and join

```sh
./scripts/ffmpeg_ops.py trim source.mp4 excerpt.mp4 --start 12.48 --end 24.04
```

Times are seconds on the input timeline.
The end is exclusive and must follow the start.
Expect 11.56 seconds before frame and audio-packet rounding.
The default seeks before input and decodes to the requested boundary.
Inspect the first visible frame and final word.

Use --copy for a fast extraction where keyframe precision is acceptable.
Check the first presentation timestamp and playback after seeking.
If a preceding shot appears, repeat the cut with re-encoding.
For many cuts, normalize streams and join in one graph.
Reset each segment's video and audio timestamps to zero.
Match dimensions, SAR, frame rate, pixel format, sample rate and channel layout.
Use the cookbook's silent-track recipe for sources without sound.

## Master sound

Complete dialogue edits, music ducking and fades first.
Measure the same channel layout and sample rate in both passes.
Use the default stereo web target unless a delivery spec says otherwise.

```sh
./scripts/ffmpeg_ops.py loudnorm mix.mp4 mastered.mp4 \
  --target-i -14 --target-tp -1.0 --target-lra 11 > master.json
```

The helper measures integrated loudness, true peak, range and gating threshold.
It feeds those measurements and target offset into a second pass.
Check pass2.normalization_type to see whether linear mode was feasible.
Inspect loudness.input_i and loudness.input_tp from the decoded result.
A dynamic fallback can change the contrast between narration and music.
Listen across the quietest and loudest transitions.
If AAC overshoots, lower the peak target and encode from the source again.

Use WAV output for a PCM audio-only working master.
Use MP4 when the copied picture codec is compatible.
The loudnorm operation leaves video compressed as supplied.
For visual changes, finish the picture first or integrate normalization into the final graph.
Very short clips and silence can produce nonfinite loudness measurements.
Measure a complete program when the clip cannot sustain a meaningful reading.

## Reframe

```sh
./scripts/ffmpeg_ops.py reframe source.mp4 vertical.mp4 --aspect 9:16 --mode blur
./scripts/ffmpeg_ops.py reframe source.mp4 square.mp4 --aspect 1:1 --mode crop
./scripts/ffmpeg_ops.py reframe source.mp4 wide.mp4 --aspect 16:9 --mode pad
```

| Mode | Prefer when | Inspect |
|---|---|---|
| crop | Subject remains near the center | Faces, gestures and edge graphics |
| blur | Full foreground must remain visible | Background motion and duplicated faces |
| pad | Slides or product UI need clean borders | Foreground size and text legibility |

The output canvases are 1080×1920, 1080×1080 and 1920×1080 respectively.
Review the start, midpoint and end of each moving shot.
If the speaker crosses the crop edge, split at a motivated cut and reposition.
For interviews with two distant faces, use stacked panels from the cookbook.
Place captions after the final crop.
For HDR sources, complete color conversion or preserve a separate HDR master.
Changing pixel format alone cannot tone-map highlights.

## Caption delivery

Choose selectable text for viewer-controlled language tracks.
Use burned captions for fixed typography and word emphasis.

```sh
./scripts/ffmpeg_ops.py burn-subs vertical.mp4 captions.ass captioned.mp4
./scripts/ffmpeg_ops.py burn-subs square.mp4 captions.srt readable.mp4
```

Use UTF-8 text and confirm timing against the edited program.
Check that the chosen font covers accents and punctuation.
Set ASS PlayResX and PlayResY to the final design canvas.
Reserve space for playback controls and interface overlays.
Review wide glyphs, long names and two-line captions at phone size.
Test one cue crossing a cut and the final cue before delivery.
Use the cookbook for selectable MP4 subtitles and karaoke timing.

## Social masters

```sh
./scripts/ffmpeg_ops.py social-master source.mp4 wide.mp4 --preset youtube
./scripts/ffmpeg_ops.py social-master source.mp4 tall.mp4 --preset reels --hw auto
./scripts/ffmpeg_ops.py social-master source.mp4 feed.mp4 --preset x --hw off
```

The presets use padded framing, square pixels, 30 fps and H.264 video.
Audio, when present, receives two-pass stereo mastering at 48 kHz.
Choose youtube for a landscape master, reels for vertical and x for square.
These are workflow choices for SDR distribution.
For a native film cadence or 60 fps demonstration use a custom graph.
Use a preframed input when a center fit would make the subject too small.

Auto mode tries available hardware encoders and falls back to software.
Check fallbacks in the report for device failures.
Choose off for the libx264 CRF 18 medium preset.
Inspect gradients and small text when comparing encoders.
Hardware bitrate and software CRF use different rate controls.

## Verify the actual output

```sh
./scripts/ffmpeg_ops.py probe wide.mp4 > delivery.json
./scripts/ffmpeg_ops.py contact-sheet wide.mp4 overview.jpg --cols 4 --rows 3 --width 1920
ffmpeg -v error -xerror -i wide.mp4 -map 0:V:0 -map '0:a:0?' -f null -
```

Read the overview in row-major order.
The sheet samples the runtime uniformly in letterboxed cells.
Use direct frame inspection for single-frame defects and exact edit points.
Read the delivered file independently of the source report.

- Compare program length to the edit decision list.
- Compare video and audio end times and check lip sync near the end.
- Verify displayed dimensions, rotation, square pixels and intended cadence.
- Check yuv420p for SDR social masters.
- Inspect highlights, skin tones, shadows and any title gradients.
- Verify 48 kHz stereo and the selected language.
- Aim for −14 LUFS integrated within 0.5 LU and true peak at or below −1 dBTP.
- Listen on headphones for clicks, clipped syllables and damaged fades.
- Check caption visibility through the last cue.
- Seek to the beginning, middle and end in a playback application.

## Handoff

Return the requested media, verification report and overview.
Summarize any intentional differences from the source.
Identify copy-mode boundary drift or dynamic normalization when observed.
Keep the untouched sources and timing files available for revision.

---
Canonical reference: [PT](https://aulasdeia.com/skills/ffmpeg-studio-ops) · [ES](https://aulasdeia.com/es/skills/ffmpeg-studio-ops)
