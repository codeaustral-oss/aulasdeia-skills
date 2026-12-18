---
name: cinematic-video-director
description: "Direct cohesive short films and motion sequences across code-driven scenes, hybrid composites and generated clips. Use for treatments, lens and lighting choices, performance staging, camera choreography, sound bridges and frame-by-frame delivery audits."
---

# Cinematic Video Director

Direct a short film around a change the audience can see and hear.
Use the same shot plan for code, photographed plates, hybrid composites and generated clips.
Consult [Cinema grammar](./references/cinema-grammar.md) when choosing lenses, looks, cuts and audit thresholds.

## Write TREATMENT.md before producing a single frame

Record the brief, audience, runtime, aspect, delivery rate and available assets.
Identify the emotional state at entry, the moment it changes and the final residue.
Write one logline with a subject, desire, obstacle and visible consequence.
Set a production constraint for each risky shot, including available time and cost.
Use existing assets and code when a paid generation step lacks authorization.

Analyze two relevant benchmarks when available.
For each, record a timecode, the observable technique and its effect on attention.
Separate transferable choices such as delay, scale or light direction from distinctive content.
List the compositions, character designs, wording and signature sequences to leave out.
When references are unavailable, label proposed techniques as hypotheses.

Develop three distinct narrative candidates before choosing.

| Structure | Opening question | Turn | Return |
|---|---|---|---|
| Cause and consequence | What started this? | reveal a hidden action | repeat the space with its consequence |
| Restricted viewpoint | What lies outside the frame? | change access to information | reframe the first detail |
| Repetition and rupture | Will the ritual repeat? | break one expected beat | let a changed ritual finish |

Score each 0–3 for clarity, emotional specificity, feasibility and strength of ending.
Weight clarity and feasibility twice and sum the six weighted units.
Reject a candidate with zero feasibility and break ties by the strongest ending.
Record the winning structure and one concrete tradeoff.

### Shape the three acts

1. Hook within the first 3 seconds with a legible action or unresolved sound.
2. Escalate by changing the audience's understanding with each shot.
3. Resolve the choice and return to an opening shape, sound or camera position.

Start with act boundaries at 20% and 75% of runtime.
Move boundaries to completed gestures or breaths and record exact frames.
Reserve one move native to the medium for the emotional peak.
For paper, unfold the actual set. For 3D, cross a threshold revealed by parallax.
For live action, let an actor's movement uncover decisive evidence.
Keep other transitions subordinate so the peak remains singular.

## Lock the shot list inside the treatment

Set rate F=p/q and total frames N=round(runtimeSeconds*F).
If runtime is off grid, report the represented duration N/F.
Store each editorial interval as [in,out) using absolute frames.
Require first in=0, adjacent out=in and final out=N.
Keep transition handles outside the editorial count.
Specify source offsets and any retime separately from edit duration.

Give every shot these six fields plus ID, interval, renderer and transition.

1. **Subject and staging** — initial pose, eyeline, screen direction, action and final pose.
2. **Framing and lens** — shot size, focal length, sensor width, height and focus distance.
3. **Camera motion** — world endpoints, target, easing, duration and reason to move.
4. **Lighting and atmosphere** — motivated source, side, softness, fill ratio and air.
5. **Texture and grade** — material response, palette, contrast and shared look ID.
6. **Sound and beat** — dominant sound, onset frame, bridge and intended viewer response.

Keep a continuity sheet of identity, wardrobe, handedness, prop state and spatial axis.
Label each prop with its owner, screen position and state at both ends of the shot.
Draw a top-down plan with the line of action and camera side.
Cross the axis only with a visible crossing or a neutral re-establishing view.

### Example of a 12-second cut at 24 fps

A station keeper waiting for a reply folds an unsent letter into a signal.
Use a 36 mm sensor width, warm desk lamp camera left and cool window fill.
Keep the same frayed blue cuff and chipped brass lamp throughout.
Use warm tungsten stock with subdued blue shadows and a single grain pass.

| ID and frames | Staging and lens | Camera and light | Transition and sound |
|---|---|---|---|
| A 0–47 | empty slot, envelope below, 65 mm close | locked, lamp grazes paper | cut on two taps at 40 and 46 |
| B 48–119 | keeper looks right, 50 mm medium | push 20 cm, lamp left | paper rustle starts at 112 |
| C 120–215 | hands fold letter, 40 mm overhead | locked, lamp casts right | fold opens into signal at 192 |
| D 216–287 | same slot, flag raised, 65 mm | reuse A transform and light | matching shape, last tap at 264 |

Set focus distances A/D 0.65 m, B 1.8→1.6 m, C 1.1 m.
Heights A/D 1.2 m, B 1.5 m, C 1.85 m above floor.
B uses smooth acceleration and deceleration from frames 60 to 108.
A's first tap starts the question. B withholds the answer until the hand moves.
C carries the only impossible transformation. D holds the result for one second.
Verify that the four half-open durations sum to 288 before visual work.

## Stage performance through attention

Define the situation, what attracts attention and how the response completes.
Write each action as preparation, initiation, contact, reaction and recovery.
Choose the lowest performance tier that carries the story.

| Tier | Use | Direction at 24 fps | Acceptance |
|---|---|---|---|
| 1 | static micro-motion | 48–96 frame breath, small cloth response | stable silhouette and ground contact |
| 2 | subtle expression arc | gaze leads head by 3 frames, reaction over 12–24 | readable shift in attention |
| 3 | narrative action | block anticipation, weight transfer, contact and release | coherent anatomy and object state |

For Tier 1 isolate one living detail and avoid synchronized blinks and breathing.
For Tier 2 give the actor information that changes their next decision.
For Tier 3 block feet, pelvis and load-bearing contacts before fingers and face.
Scale timing by F/24 and round absolute marks.
Direct the keeper to hear a second tap, check the slot, then loosen their grip.
Avoid isolated commands to look sad or smile on a timer.
Check the pose in silhouette with sound muted.

Keep pores and fine skin texture stable in surface coordinates.
Preserve natural asymmetry, eyelid occlusion, wet eye highlights and hairline detail.
Maintain distinct roughness for skin, cloth, paint and metal.
Tie specular motion to source and camera direction.
Reject waxy smoothing, floating teeth, sliding texture and frozen catchlights during a turn.
For complex hand interactions, use a rig or a practical insert if continuity fails.

## Choose the production path per shot

- Use code for repeatable geometry, exact typography, optical moves and timed effects.
- Use hybrid plates when a real performance needs controlled extensions or overlays.
- Use generated clips for bounded shots with clear action and stable references.
- Put titles and exact labels in the compositor after picture selection.

For generated takes, lock the identity reference, wardrobe, environment and starting pose.
Supply the six shot fields and a single continuous action with a terminal state.
Record model settings, source IDs, seed where available and selected take.
Archive accepted frames because identical settings may yield different motion.
Compare both handles with neighboring shots before accepting a take.
Replace a broken action with a simpler staged insert if a repair would change identity.

## Build dimensional camera motion

Use a world-space camera with a target and explicit up vector.
Compute horizontal field of view as 2*atan(sensorWidth/(2*focalLength)).
Set focalPixels=W*focalLength/sensorWidth for a matching horizontal gate.
Place foreground, action and background at positive camera depths such as 2, 5 and 12 m.
For a lateral truck ΔX estimate screen displacement -focalPixels*ΔX/Z.
At 1920 px and 36 mm lens on 36 mm width, a 0.1 m truck shifts these planes 96, 38.4 and 16 px.
Extend each plate by its maximum projected travel plus filter and blur support.
Reproject all corners over the entire move for rotations or forward travel.
Rebuild newly visible surfaces behind foreground mattes.
Check depth order and contact shadows at maximum separation.
Use real geometry for rotations revealing the sides of a subject.

## Apply deterministic compositor edits

Read composition settings, existing layer IDs, parent links and property curves first.
Snapshot the current revision before writing a change.
Resolve a unique layer ID and property path for every operation.
Stop an ambiguous edit until the intended target can be identified.
Store times in frames and include units, interpolation and blend mode.

```json
{
  "shot":"B", "layer":"camera-main", "property":"position.z",
  "space":"world", "unit":"m", "clock":"sequence",
  "keys":[[60,1.8],[108,1.6]], "curve":"smootherstep",
  "operation":"replaceRange"
}
```

For a to b set u=clamp((f-a)/(b-a),0,1) and w=u³*(10-15u+6u²).
Interpolate value=v0+(v1-v0)*w and hold endpoint values outside the range.
Use step keys for switches and quaternion slerp for camera orientation.
Maintain a single owner for each property and reject duplicate key times.
Preserve keys outside the edited span and inspect boundary tangents.
Read back IDs, values and curves after writing. Reapplication must add zero duplicate keys.
Evaluate from absolute frame time and seed noise by shot, element and frame.
For a 180° shutter sample eight subframes centered over 0.5 frame of exposure.
Clamp samples to source handles and prevent temporal sampling across editorial cuts.

## Composite and finish

Convert tagged inputs into one scene-linear working space.
Unpremultiply before nonlinear color transforms and premultiply again for compositing.
Use normal over for opaque elements, multiply for occlusion and add for light emission.
Match black level, lens softness, perspective and grain scale before judging the matte.
Place defocus and motion blur at the appropriate depth before final grain.
Use the transition matrix in the reference to place visual and sound contacts.
Check J-cuts against incoming audio handles and L-cuts against outgoing handles.

Balance exposure and white point across neighboring shots.
Add highlight-driven halation in linear light before the display transform.
Choose a single AgX or ACES viewing pipeline for the delivery display.
Avoid stacking a second tone map on display-referred plates.
Apply subtle vignette and grain once, then inspect shadows after compression.
Record the transform, output primaries, transfer, range and codec.

## Preflight the edit

Require a complete treatment, named peak, checked shot arithmetic and sound map.
Inspect a low-resolution animatic at normal speed and with audio muted.
Check first and last poses against the continuity sheet before expensive rendering.
Verify every handle covers its dissolve, blur or sound bridge.
Review the peak at delivery resolution for clipping and material failure.
Lock the approved revision, assets and exact frame count.

## Audit the decoded master

Decode every frame in presentation order and preserve its timestamp.
Extract in, floor((in+out-1)/2) and out-1 per shot.
Build a full-sequence contact sheet with shot IDs and frame numbers.
Generate paginated frame strips covering every frame for the detailed audit.
Inspect each frame at full resolution, including all transition handles used.
Record reviewed ranges separately from automated scans and sampled stills.
If coverage is partial, state the unchecked ranges and leave the gate open.

Check identity, wardrobe, eyelines, prop state, illumination and screen direction.
Step across every cut from at least six frames before to six frames after.
Expand this range to include the full transition when longer.
Reject unintended flashes, duplicate frames, torn mattes and missing contacts.
Listen at speed and measure hard sound hits against their planned anchors within one frame.
Measure intentional bridges against their own offsets.
Require exactly N decoded pictures and a timeline ending at N/F.
Check audio start and end within one frame after accounting for codec padding.
Measure the complete decoded mix at -14 ±0.5 LUFS integrated and <= -1 dBTP.
Repair failed shots at source and recheck affected seams and the complete remux.

Deliver the treatment, selected shot versions, editable timeline, master and audit log.
Attach the contact sheet and identify any remaining defects by frame and severity.

---
Canonical reference: [PT](https://aulasdeia.com/skills/cinematic-video-director) · [ES](https://aulasdeia.com/es/skills/cinematic-video-director)
