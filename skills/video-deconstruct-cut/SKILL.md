---
name: video-deconstruct-cut
description: "Analyze reference videos shot by shot, extract storyboards and audio evidence, write a reproducible VIDEO.md, and assemble local FFmpeg rough cuts with padded silence removal, filler edits and beat-aware pacing."
---

# Video deconstruction and rough cuts

Start with the intended use of the breakdown.
For a reference study, deliver evidence and a completed VIDEO.md.
For a remake, add production instructions for each replacement shot.
For an edit, retain the source-time decisions alongside the rendered preview.
Use separate directories for the reference and the material being edited.

## Prepare the source

Work from a local file with a stable timeline.
Keep the original unchanged throughout the edit.
Use Python 3.9 or newer with ffmpeg and ffprobe on PATH.
Run examples from the skill directory or resolve the helper relative to this file.

```sh
./scripts/video_probe.py --help
ffprobe -v error -show_format -show_streams -of json take.mp4
```

Identify the first playable video and first audio track.
Check stream start times, duration, rotation and frame cadence.
Remux the intended language or isolated microphone to the first audio track if needed.
Align delayed audio and picture on a common zero origin before analyzing.
For clips with broken timestamps, make a normalized working copy and record its mapping.
Keep high dynamic range sources on a color-managed path for final finishing.

## Extract the evidence

```sh
./scripts/video_probe.py analyze take.mp4 --out review \
  --scene-threshold 0.32 --silence-db -35 --silence-min 0.35
```

Choose an empty destination so an existing annotation pass stays intact.
The helper returns JSON on stdout and saves the same analysis in the review directory.
Read [the helper](./scripts/video_probe.py) when extending the command interface.

| Artifact | How to use it |
|---|---|
| analysis.json | Inspect streams, boundaries, shot intervals, silence and levels |
| storyboard.jpg | Scan twelve chronological samples across the full runtime |
| NNNNN-start.jpg | Inspect entrance position and composition |
| NNNNN-mid.jpg | Identify the dominant action |
| NNNNN-end.jpg | Check continuity into the following shot |
| VIDEO.md | Complete the shot table and production notes |

Use the inexpensive pass for an initial threshold sweep.

```sh
./scripts/video_probe.py analyze take.mp4 --out survey --no-frames
```

This keeps the overview and skips individual triplets.
Budget three image extractions per shot for the detailed pass.
Representative images can come from any decoded frame, including predicted frames.
Very short shots may produce identical samples.

## Audit the segmentation

Read [the VIDEO.md specification](./references/video-md-spec.md) before labeling.
Treat each automatic boundary as a candidate.
A scene score measures visual change between frames.
Flash photography, fast pans and full-screen text can trigger false cuts.
Gradual transitions and similar adjacent compositions can escape detection.

1. Scrub the first three seconds frame by frame.
2. Compare the busiest ten seconds against the proposed shot list.
3. Check the longest uninterrupted span for hidden dissolves or overlays.
4. Raise the threshold toward 0.45 if flashes dominate.
5. Lower it toward 0.20 if real edits are missing.
6. Save revised boundaries separately from raw detector output.

Keep each interval inclusive at entry and exclusive at exit.
Preserve the final duration as the terminal boundary.
Use displayed timestamps for variable-rate footage.
Document ambiguous transitions as a range with a chosen edit point.
Check that the sum of all corrected shot lengths equals the program duration.

## Complete VIDEO.md

Write a one-sentence account of what the viewer learns.
Give the opening image, first spoken claim and first surprise exact times.
List the payoff and when it arrives.
Describe any mismatch between promise and payoff.

For every shot, name the subject and the visible action.
Record framing, lens cues, camera path, light direction and palette.
Attach the closest production class and describe the visible evidence.
Separate overlays from the underlying plate.
Note entrance and exit poses for any continuous movement.
Locate voice, music, effects and ambient sound on independent lanes.
Track caption appearance, placement and disappearance.
Mark uncertainty where the images support several production methods.

Calculate average shot length and median shot length.
Count meaningful information changes separately from camera edits.
Compare the hook, explanation and payoff using equal-duration windows.
Flag long holds where nothing changes and dense bursts where text becomes unreadable.
Keep deliberate reaction time when a reveal needs space.

## Build a replacement sequence

Choose one primary production route per shot.
Carry the same shot identifiers into prompts, scene files and edit decisions.

### Generated or hybrid footage

Create a cast sheet with stable identifiers for each performer.
Lock wardrobe, silhouette, hair, props, light direction and location.
Describe the starting frame and ending frame before specifying movement.
Use one principal action per generation.
Reserve handles beyond the intended edit points.
Keep titles and precise interface text in editable overlays.

```text
S04 | 1.80 s usable | 0.25 s handles each side
Cast C2 in slate jacket, right sleeve rolled, brass watch on left wrist.
Medium profile, warm window camera left, locked camera, cool gray wall.
Begin with closed notebook. Open to blank page. End with hand at top edge.
Match S03 eye line. Leave upper right clear for the number overlay.
```

Compare adjacent end and start frames before accepting continuity.
Replace only the drifting component when a background or prop changes.

### Code-rendered scenes

Specify canvas dimensions, frame rate, color tokens and asset coordinates.
Use integer frames for animation keys on a fixed-rate timeline.
Map source seconds to rounded cumulative frame positions.
Derive shot lengths by subtracting consecutive positions.
This prevents independent rounding errors across dozens of scenes.

```json
{"id":"S05","canvas":[1080,1920],"fps":30,"frames":54,
 "layers":[{"id":"counter","keys":[[0,0],[36,92]],"ease":"quartOut"}],
 "sound":[{"frame":36,"cue":"soft_tick"}],"hold_frames":18}
```

Check the scene at its first frame, peak motion and final hold.
Match the next scene's entrance to the outgoing motion vector.

## Assemble a rough cut

Generate a plan against the actual take.

```sh
./scripts/video_probe.py cut-plan take.mp4 --silence-db -35 \
  --silence-min 0.35 --pad-ms 80 > plan.json
```

Read keep_segments as source seconds.
Compare expected_seconds to the intended runtime.
Review the first and last word of every retained interval.
Use 60–120 ms speech padding around detected internal gaps.
Increase it for breaths, weak consonants and reverberant tails.
A 15 ms audio crossfade smooths each join.
Picture edges share that overlap so the planned timeline stays aligned.
The plan uses constant average source cadence and rounds cumulative frame positions.
Review irregular motion on variable-rate sources and extremely short shots.
Check sync near the middle and at the final spoken line.

### Fillers and beats

Locate filler words in a time-coded transcript and confirm by listening.
Mark the quiet edges around the word, preserving nearby consonants.
Explicit removals use exact source bounds without automatic padding.
Combine them with silence detection or select manual edits alone.

```sh
./scripts/video_probe.py cut-plan take.mp4 --manual-only \
  --remove 2.14 2.53 --remove 5.60 6.10 > plan.json
```

For music, mark a downbeat and count recurring accents.
At 120 BPM a quarter note spans 0.5 seconds.
Choose target joins on that grid and back-map through earlier removals.
Account for each 0.015 second overlap when computing the next entry.
Move cutaways first if snapping dialogue would break a syllable.
Keep continuous music on a separate track and mix after dialogue editing.

### Execute the approved intervals

Review the command and argv in the locally generated JSON.
Run the argument array directly in a fresh delivery directory.

```sh
python3 - <<'PY'
import json, subprocess
with open("plan.json", encoding="utf-8") as source:
    command = json.load(source)["argv"]
subprocess.run(command, check=True)
PY
```

The command writes rough-cut.mp4 and refuses to overwrite an existing file.
For very large graphs, split at natural chapter boundaries and reconcile handles.
A silent audio track can leave no material, so use manual mode for visual montages.
With no audio stream the planner keeps picture alone.

## Rebuild for delivery

For 16:9, exploit lateral motion and let comparison shots share the frame.
For 9:16, prioritize one focal subject and stagger competing labels.
For 1:1, recenter gestures and keep captions clear of the lower edge.
Recalculate the opening three seconds for each version.
Retain the causal order of setup, demonstration and result.
Adjust reading holds after changing line breaks.
Regenerate captions from the edited timeline.

## Acceptance checks

- Scrub every join at normal speed and again with audio isolated.
- Listen for clicks, cut breaths, clipped endings and changes in room tone.
- Confirm continuity of motion and exact alignment of important impacts.
- Compare the decoded duration with expected_seconds and investigate excess drift.
- Verify that the last frame and final word survive export.
- Deliver VIDEO.md, evidence, the chosen plan and requested media together.

---
Canonical reference: [PT](https://aulasdeia.com/skills/video-deconstruct-cut) · [ES](https://aulasdeia.com/es/skills/video-deconstruct-cut)
