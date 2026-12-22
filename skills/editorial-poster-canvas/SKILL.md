---
name: editorial-poster-canvas
description: Designs and preflights static posters, editorial plates and coordinated print or screen series. Excludes interactive layouts, long reports and animated campaigns.
---

# Editorial poster canvas

Use [references/preflight.md](./references/preflight.md) for implementation details.

## Establish the edition

Identify the reader, viewing distance and intended action.
Confirm the trim size or exact screen dimensions.
Separate required copy from background information.

Preserve supplied spelling, accents, dates, units and venue names.
Check that the event time has the correct local time zone.
Distinguish a single sheet from a series.

Default to one page when the brief describes one image.
Record required format, bleed, color space and delivery size.

## Write a visual thesis

Use a working title of one or two words.
Draft four short paragraphs as production notes.
- What physical form carries the idea?
- Where does the viewer enter and where does the eye rest?
- How do material and color separate information?
- Which repeated interval changes at the decisive moment?

Give each paragraph a visible constraint.
Keep the notes outside the artwork.

## Find a specific motif

Extract one relationship from the subject.
For a tide calendar, use the interval between high waters.
For a recital, map repeated phrases to repeated contours.

For a field survey, let the sampling grid organize labels.
If values are illustrative, avoid quantitative axes.
Use accurate spacing when encoding measured data.

Make the image legible to someone unfamiliar with the reference.
Remove any symbol that needs a paragraph to explain.

## Sketch the hierarchy

Draw three small monochrome studies before setting final type.
- One oversized crop with a quiet corner.
- A repeated field broken by one absence.
- A typographic mass counterweighted by a small image.

Compare at 120 px wide for silhouette and direction.
Choose the study with the clearest first and second read.
Reserve a third level for practical details.

Keep one empty region large enough to separate both reads.

## Construct the grid

Work in trim coordinates with origin at the top left.
Choose 6 columns for portrait or 12 for landscape.
Start side and top margins at 5% of the shorter dimension.

Set the bottom margin at 6% for optical weight.
Use gutters near 2% of the shorter dimension.
Subtract all gutters before dividing the usable width.

Snap text baselines to a 4 unit rhythm on a 1080 px sheet.
Keep an independent bleed rectangle outside trim.

## Correct the optics

Align visible stem edges before comparing text boxes.
Let round forms overshoot a shared cap line by 1% of cap height.
Hang opening quotes by up to 0.35em inside the safe region.

Shift a triangular mark toward its point by 1% of its width.
Review the shift at actual size and undo if balance worsens.
Measure ink after every optical adjustment.

Account for strokes, shadows and accent marks in bounds.
Keep full-bleed art distinct from protected information.

## Set the typography

Start with one expressive family and one supporting face.
Test actual numerals, punctuation and multilingual glyphs.
Choose title leading from 0.92 to 1.08 times size.

Use 1.25 to 1.45 for supporting lines.
Keep a size ratio of at least 1.25 between adjacent tiers.
Use at least 2× from smallest to largest in a three-tier study.

Set breaks by meaning before adjusting tracking.
Avoid shrinking every line to solve a single long word.
Print a life-size strip to judge small details.

## Place the image

Choose a crop that retains the decisive feature at final size.
Mark the subject boundary before overlaying text.
Preserve continuous curves through intentional cuts.

Keep small gaps at least one local stroke wide.
Resolve tangencies by clear separation or deliberate overlap.
Use one texture scale linked to the physical material.

Mask texture away from counters and small punctuation.
Inspect raster edges at 100% and vector joins at 400%.

## Control color

Begin with paper, ink and one signal color.
Use the accent for the decisive difference in the pattern.
Convert screen proofs to sRGB before checking contrast.

Sample the lightest and darkest backing under each label.
Test intermediate tones near the ink luminance as well.
Require 4.5:1 normal text and 3:1 large text for screen work.

Check essential diagrams at 3:1 against adjacent colors.
Use shape or labels as a second code for categories.
Proof ink and paper together under the intended light.

## Measure the composition

Wait for fonts and images to finish loading.
Collect the union of visible glyph bounds per text group.
Transform each box into trim coordinates.

Record effective size at final display width in CSS pixels.
Measure the nearest unsafe edge including decoration.
Declare foreground and worst local backing as opaque sRGB hex.

For mixed sizes or weights make separate records.
Follow the example in the preflight reference.

## Run the checker

Use [scripts/check_poster_contrast.py](./scripts/check_poster_contrast.py) from this directory against the bundled offline fixtures ([fixtures/proof.svg](./fixtures/proof.svg), [fixtures/proof.html](./fixtures/proof.html), [fixtures/failing-proof.html](./fixtures/failing-proof.html)) and compare with [fixtures/expected.json](./fixtures/expected.json).
```sh
python3 scripts/check_poster_contrast.py fixtures/proof.svg
python3 scripts/check_poster_contrast.py fixtures/proof.html --margin 0.05 --ratio 1.3
```
Compare record count with the layer inventory.
Correct invalid measurements before judging design failures.
Move an unsafe block inward before reducing its type.

For a weak pair, change ink or supply a solid backing.
Recompute all affected records after reflow.

## Refine by subtraction

Read the title from across the room.
Cover the leading image and verify that details still make sense.
Remove the least useful rule, ornament or label.

Compare the new and old versions at identical scale.
Tighten repeated intervals before adding another element.
Look for a lone word, uneven numeral gaps and clipped descenders.

Check the final version mirrored for accidental imbalance.
Restore normal orientation before export.

## Extend a series

Lock trim, margin logic, folio position and type roles.
Vary one primary property per sheet.
Try a shift from full object to section to fine detail.

Repeat a small identifying motif at a consistent scale.
Review the contact sheet for accidental duplicates.
Check every page independently for required information.

Use the same export profile across the set.

## Reject these failures

- A paragraph explaining the visual concept on the poster.
- Fake catalog numbers or measurement marks presented as facts.
- A border coinciding with a trim tolerance.
- Hairlines that vanish in the final size proof.
- A title interrupting a face or critical data point.
- Grain added globally after contrast measurement.
- Stretching a portrait canvas to fill landscape.
- Counting bleed as a safe margin.

## Mandatory gates

Mark each pass or fail for each output size.
- The first read identifies the subject within three seconds.
- A second read retrieves the required date, place or action.
- Every required word matches the approved copy.
- Ink bounds clear trim margins and unrelated elements.
- The measured hierarchy and screen contrast meet the brief.
- A grayscale proof preserves all essential distinctions.
- Full-size review shows no substitution or clipped glyph.
- A reopened export matches intended dimensions and crop.
- Print preflight confirms bleed, fonts and effective resolution.

Keep unverified gates open until a proof is available.

## Deliver

Provide the requested PNG or PDF and retain an editable master.
Include the visual thesis as production notes when useful.
Provide an accessible transcript for text embedded in raster output.

List trim size, profile, measured minimum contrast and proof status.

Part of the [Aulas de IA Skills](https://aulasdeia.com/skills/editorial-poster-canvas) ([ES](https://aulasdeia.com/es/skills/editorial-poster-canvas)) open-source library.
