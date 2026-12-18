# Production filtergraphs

Use these recipes after probing the actual streams. Examples assume square-pixel SDR unless a normalization step is shown. Choose new destinations and run the verification checks in SKILL.md.

## Two-pass R128 measurement

Hold the mix, downmix and sample rate constant between passes.
Run pass one to the null muxer and capture stderr.

```sh
ffmpeg -nostats -i mix.mp4 -map 0:a:0 -af \
'aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-14:TP=-1:LRA=11:print_format=json' \
-f null - 2> measure.log
```

Extract the last JSON object and reject missing or nonfinite numbers.
Use the following mapping for pass two.

| Measurement | Second-pass parameter |
|---|---|
| input_i | measured_I |
| input_tp | measured_TP |
| input_lra | measured_LRA |
| input_thresh | measured_thresh |
| target_offset | offset |

For example, with a measured −19 LUFS and −8 dBTP, a 5 LU lift leaves approximately −3 dBTP.
Use actual measurements in place of every example value.

```sh
ffmpeg -n -i mix.mp4 -map 0:V:0 -map 0:a:0 -c:v copy -af \
'aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-14:TP=-1:LRA=11:measured_I=-19:measured_TP=-8:measured_LRA=6:measured_thresh=-29:offset=0:linear=true:print_format=json,aresample=48000' \
-c:a aac -b:a 192k -ar 48000 -movflags +faststart master.mp4
```

Linear gain requires the predicted peak to fit the ceiling and input LRA to fit the target.
Check normalization_type for dynamic fallback. Dynamic processing may run internally at 192 kHz.
On FFmpeg 6.x watch for audio-length quirks around filter flushing and resampling.
Compare decoded stream end times before and after mastering, especially on short segments.
If a tail changes, inspect timestamps and the uncompressed mix before applying a duration correction.
Use apad followed by atrim only when an exact validated timeline requires it.
Avoid hiding truncated speech with an unconditional shortest-output setting.

Measure the encoded master again. Read input_i and input_tp from the new measurement.
AAC can raise true peak. Reserve more headroom on a fresh pass if needed.

## Frame boundaries and assembly

For an in-point of 7.24 and an out-point of 11.80 use a duration of 4.56.

```sh
ffmpeg -n -ss 7.24 -i input.mp4 -t 4.56 -map 0:V:0 -map '0:a:0?' \
-c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -ar 48000 clip.mp4
```

Input seeking finds an earlier seek point. Accurate transcoding discards the decoded preroll.
Stream copy can preserve it. Check the first displayed image and audio attack.
For VFR inputs inspect actual frame timestamps before translating frame numbers into seconds.

```sh
ffprobe -v error -select_streams V:0 -show_frames \
-show_entries frame=best_effort_timestamp_time,key_frame -of csv input.mp4
```

Use the concat demuxer with stream copy only for verified compatible streams including codec configuration, time bases and stream ordering.
For mismatched clips decode each branch, normalize and feed alternating video/audio pairs to concat.

```sh
ffmpeg -n -i a.mp4 -i b.mov -filter_complex "
[0:V:0]scale=trunc(iw*sar/2)*2:ih,setsar=1,scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30,setsar=1,format=yuv420p,setpts=PTS-STARTPTS[v0];
[1:V:0]scale=trunc(iw*sar/2)*2:ih,setsar=1,scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30,setsar=1,format=yuv420p,setpts=PTS-STARTPTS[v1];
[0:a:0]aresample=48000,aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS[a0];
[1:a:0]aresample=48000,aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS[a1];
[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" \
-map '[v]' -map '[a]' -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p \
-c:a aac -ar 48000 -movflags +faststart joined.mp4
```

For a silent second clip lasting exactly 3.2 seconds replace its audio branch with
`anullsrc=r=48000:cl=stereo,atrim=duration=3.2,asetpts=PTS-STARTPTS[a1]`.
Always bound generated silence. Check that longer audio tails do not freeze a segment's picture.

## Encoder selection

Test the actual target dimensions and filters on a short representative interval.
Encoder listings establish build support. A real encode establishes device availability.

| Path | Options | Constraint |
|---|---|---|
| macOS | `-c:v h264_videotoolbox -b:v 8M -pix_fmt yuv420p` | Check hardware session availability |
| NVIDIA | `-c:v h264_nvenc -b:v 8M -pix_fmt yuv420p` | Match driver and supported GPU |
| VAAPI | `-vaapi_device /dev/dri/renderD128` before input, then `-vf format=nv12,hwupload -c:v h264_vaapi -b:v 8M` | Upload after CPU filters |
| Software | `-c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -movflags +faststart` | Allow CPU time for dense footage |

Append faststart for progressive MP4 playback. Compare outputs at the same delivery dimensions.
If upload fails, remove device options and hwupload together when switching to software.

## Caption patterns

Mux a selectable UTF-8 SRT track into MP4 with an explicit language.

```sh
ffmpeg -n -i picture.mp4 -i captions.srt -map 0:V:0 -map '0:a:0?' -map 1:s:0 \
-c:v copy -c:a copy -c:s mov_text -metadata:s:s:0 language=eng soft.mp4
```

For a fixed vertical layout, save the following as captions.ass.
The 240-pixel bottom margin is a starting point for the 1920-pixel canvas.
Adjust it against the target interface and check local font availability.

```text
[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Main,Arial,72,&H0000FFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,4,1,2,90,90,240,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:01.00,0:00:02.20,Main,,0,0,0,,{\k35}Make {\k45}each {\k40}count
```

Karaoke durations are centiseconds. The three tags total 120 centiseconds.
Use \kf for a progressive sweep. For one active word at a time, emit a separate event per interval and reset the inactive words to white.
Apply `-vf subtitles=captions.ass` after resizing and encode video again.
Use simple relative filenames to avoid filtergraph escaping problems.

## Reframing recipes

For centered portrait fill use
`scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1`.
Shift the horizontal crop origin to follow an off-center subject while keeping it between zero and iw-ow.
For landscape replace the output pair with 1920:1080.

To retain the entire image over a blurred background use the following graph.

```text
[0:v]split[bg][fg];
[bg]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=30[b];
[fg]scale=1080:1920:force_original_aspect_ratio=decrease[f];
[b][f]overlay=(W-w)/2:(H-h)/2,setsar=1[v]
```

For a two-person wide interview stack the left and right halves.
Review both faces before committing to fixed crop centers.

```text
[0:v]split[l][r];
[l]crop=iw/2:ih:0:0,scale=1080:960:force_original_aspect_ratio=increase,crop=1080:960,setsar=1[top];
[r]crop=iw/2:ih:iw/2:0,scale=1080:960:force_original_aspect_ratio=increase,crop=1080:960,setsar=1[bottom];
[top][bottom]vstack=inputs=2[v]
```

## Platform export matrix

These are practical delivery choices. Preserve native cadence when required by the brief.

| Destination | Canvas | Typical choice |
|---|---|---|
| YouTube landscape | 1920×1080 16:9 | AVC, AAC stereo, native fps or 30 |
| Shorts, Reels, TikTok | 1080×1920 9:16 | 30 fps, protected captions |
| X and LinkedIn feed | 1080×1080 1:1 | Centered detail, legible muted playback |
| X and LinkedIn landscape | 1920×1080 16:9 | Use the landscape preset |
| Animated WebP | 720 px width | Short loop, 15 fps |
| GIF | 480 px width | Palette optimized for the selected interval |

```sh
ffmpeg -n -t 4 -i input.mp4 -an -vf 'fps=15,scale=720:-2:flags=lanczos' \
-c:v libwebp_anim -quality 75 -loop 0 preview.webp
ffmpeg -n -t 4 -i input.mp4 -filter_complex \
'[0:v]fps=12,scale=480:-2:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=sierra2_4a[v]' \
-map '[v]' -loop 0 preview.gif
```

Inspect the loop seam and text edges. Reduce dimensions or duration first if file size is excessive.
