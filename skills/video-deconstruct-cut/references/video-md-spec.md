# VIDEO.md field guide

## Timeline contract

Use source presentation seconds with a decimal point. Preserve raw precision in JSON.
Each shot occupies [in, out). The end of one shot equals the start of the next.
Assign a stable ID before revising a boundary. Split S08 into S08a and S08b.
Log overlaps on separate compositing lanes so the primary timeline counts each second once.

Keep these sections in the completed document.

| Section | Required observations |
|---|---|
| Source | Filename, duration, display dimensions, rotation, cadence, audio track, time origin |
| Hook | Visual, verbal and pattern break with onset, promise and payoff time |
| Timeline | ID, in, out, frame links, class, action, outgoing transition and cues |
| Shot notes | Composition, subject path, camera, lighting, overlay timing, confidence |
| Audio | Independent lanes with source intervals, overlap, role and mix notes |
| Pacing | Shot distribution, beat counts, stalls, reading holds, proposed intervention |
| Production | Cast locks, location references, assets, method, handles and acceptance test |
| Versions | Source-to-output map, aspect ratio, retiming, captions and final checks |

## Eleven visual production classes

Choose the dominant plate first. Add secondary labels for composites.
Record confidence as high, medium or low and describe the observation that could change the decision.

| Class | Diagnostic evidence | Reproduction control |
|---|---|---|
| Live-action | Physical parallax, practical shadows, natural focus shifts | Match blocking, lens height and key direction |
| Film/archival clip | Distinct stock texture, period detail or embedded framing | Record provenance if known, match cadence and grain |
| Generative AI video | Unstable fine detail or changing topology across frames | Lock reference views and compare hands, props and reflections |
| Talking-head/avatar | Face-led delivery, gaze toward lens, lip timing | Specify eye line, mouth visibility and gesture beats |
| 3D CGI | Consistent model geometry and controlled virtual camera | Save camera transforms, material response and lights |
| 2D animation | Drawn silhouettes, cel holds or vector deformation | Note pose keys, in-betweens and line weight |
| Stop-motion | Physical sets with stepped poses and slight contact shifts | Count exposures per pose and lock the camera |
| Code-rendered motion graphics | Parameterized counters, charts and repeated easing | Specify values, easing, anchor points and frame numbers |
| Screen recording | Cursor behavior, scrolling and native control states | Rehearse the interaction at the intended viewport |
| Ken Burns still | Single flat image with continuously changing crop | Record initial and final crop rectangles |
| Freeze frame | Movement stops on a frame shared with adjacent footage | Record source timestamp and hold duration |

A talking head can be filmed or synthetic. Record origin separately if verified.
Compression errors alone give weak evidence for a synthetic source.
Compare first, middle and last samples against motion playback before choosing a label.

## Ten transition types

Assign the outgoing effect to the earlier shot. Store duration and direction explicitly.

| Type | Edit decision |
|---|---|
| Hard cut | Switch images at one boundary |
| Jump cut | Remove time within a related framing and check pose discontinuity |
| Match cut | Align shape, eyeline or action across different settings |
| Dissolve | Record first blend, equal-weight point and last blend |
| Fade through color | Measure outgoing ramp, color hold and incoming ramp |
| Wipe | Trace the matte edge and direction of travel |
| Whip pan | Match angular direction and cut at maximum blur |
| Zoom transition | Keep the focal anchor stable across a scale change |
| Graphic bridge | Place the cut under an opaque title, object or flash |
| Morph | Identify paired contours and record deformation timing |

For a J-cut, the next audio cue arrives before the picture switch.
For an L-cut, the old sound continues underneath the new shot.
Record either as an audio offset alongside the visual classification.

## Hook and sound

Inspect 0–3 seconds at full speed, muted, and audio-only.
Record when the viewer can first recognize the subject, understand the claim and perceive a change.
If a channel is absent, record that absence. A static reveal can still carry the entire hook.

| Lane | Markers | Review |
|---|---|---|
| Voice | First phoneme, stressed word, pause, breath, last consonant | Check intelligibility on a small speaker |
| BGM | Downbeat, tempo changes, riser, drop, stop | Duck beneath speech and preserve musical phrases |
| SFX | Transient onset, peak, tail, visual anchor | Align impacts with visible contact |
| Room tone | Noise floor, ambience shifts, reverb decay | Bridge edits with matching ambience where needed |

Volume detection reports mean and maximum sample levels in dB.
Measure integrated loudness and true peak separately for mastering.
Continuous music can mask every pause. Analyze an isolated dialogue stem or mark gaps manually.

## Worked pacing audit

A 12-second cut has shot lengths 1, 1, 2, 3 and 5 seconds.
Average shot length is 12 / 5 = 2.4 seconds. Median is 2 seconds.
Four internal cuts yield 20 cuts per minute.
Count a new fact, reveal or meaningful action as one editorial beat.
Group simultaneous image and text changes conveying the same fact.
Eight beats in 12 seconds yield 40 beats per minute.
Label short-window estimates with their actual sample duration.

Compare windows by recording beats, new words and uninterrupted reading time.
If the last five seconds contain only one new fact, test a shorter hold.
If that fact is a dense table, preserve the hold and simplify the table first.
Use audience analytics when available to distinguish a suspected stall from a measured drop.

## Source-to-output mapping

For keep interval k, sum prior retained lengths and subtract 0.015 seconds per prior audio join.
Add the cue's source offset within k to obtain the predicted audio position.
A cue inside a removed span needs a new placement or deletion.
Within overlaps two source times can map to the same output time.
For video-only plans omit the overlap term.

Example with source intervals [0, 2.015) and [3, 5).
The second audio segment begins at 2.000 seconds.
Its cue at source 3.500 lands at output 2.500.
The result lasts 4.000 seconds before frame and codec rounding.
Review the actual decoded output before finalizing any downstream captions.
