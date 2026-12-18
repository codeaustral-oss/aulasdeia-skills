---
name: mobile-ui-atelier
description: Crafts distinctive iOS, Android and React Native screens with coherent visual styles, safe areas and responsive interactions. Excludes desktop websites, posters and backend services.
---

# Mobile UI atelier

Use [references/styles.md](./references/styles.md) for implementation details.

## Start with a journey

Name one task the user can complete in one hand.
Identify the object being inspected, changed or confirmed.
Choose a starting screen, a detail and a result.

Trace return navigation and the interrupted path.
List states that must survive backgrounding.
Identify the smallest supported viewport and highest font scale.

Check platform conventions before designing custom navigation.

## Choose a visual family

Use the 36 directions in the reference as starting points.
Select by content and usage environment.
- Outdoor reading needs contrast and large numbers.
- A studio instrument needs precise controls and legible ticks.
- A collectible benefits from tactile imagery and stable inventory.
- A journal can give typography and paper more space.
- A frequent payment task needs restrained confirmation.

Choose one family across the journey.
Borrow a secondary treatment only for a distinct functional role.

## Define a reusable system

Record surface, ink, action, critical and selected colors.
Choose one material cue and identify its real-world behavior.
Define type roles, spacing, radii, rules and one motion curve.

Set an icon grid and one stroke family.
Choose media crops and an offline fallback.
Apply these decisions to list, detail and result together.

Check whether a screen remains recognizable without its logo.
If every surface looks interchangeable, refine the content treatment.

## Lay out safe regions

Use iOS points or Android dp for layout.
Read live top, right, bottom and left insets.
Let artwork extend behind system bars where appropriate.

Keep interactive content inside unobstructed space.
Assign inset ownership to the navigator or screen on each edge.
Avoid adding manual top padding under an adjusted native header.

Update after rotation, split view and presentation changes.
Respect horizontal cutouts on landscape phones.

## Size controls for hands

Start with 44 × 44 pt on iOS and 48 × 48 dp on Android.
Use 8 units between neighboring touch targets where possible.
Expand the hit region around a 20 to 24 unit glyph.

Check that expansion stays inside its parent and avoids siblings.
Place the frequent action within comfortable lower reach.
Separate destructive actions from repeat taps.

Provide a visible alternative for long press or swipe.
Keep the system back gesture region free.

## Build a responsive grid

Start with a 4 unit rhythm and 16 unit compact gutters.
Use 12 units inside a row and 24 between groups.
At 320 units prioritize names and move metadata to a second line.

At 390 units keep one primary action visible.
Use two panes only if each retains its minimum content width.
For a 320 list, 24 gap and 360 detail allow 704 usable units.

Preserve selection when changing between one and two panes.
Keep reading order consistent with visual placement.

## Make text resilient

Start iOS body at 17 pt and Android body at 16 sp.
Use platform text styles and font scaling.
Set captions around 13 units and allow growth.

Let rows expand vertically for longer names.
Stack label and value when a horizontal pair collides.
Use tabular digits for timers and changing amounts.

Check accents, mixed scripts and large currency amounts.
Preserve essential values and confirmation verbs in full.

## Prove the material

Use a single light direction for tactile controls.
Align shadow length with functional elevation.
For recessed hardware distinguish a track from its thumb.

Show the selected value with a number or mark.
Use matte surfaces behind reading and editing regions.
Limit gloss to one focal object per viewport.

In dark mode re-evaluate edge highlights and photo contrast.
Replace transparent panels with solid tokens when requested.

## Wire native behavior

Use native stacks for depth and tabs for independent destinations.
Keep scroll position and filters in each tab.
Use platform menus for secondary commands.

Match sheet detents to actual content and keyboard height.
Expose a clear close action and honor Android back.
Restore focus to the originating control after dismissal.

Use native pickers for dates and system permissions.
Give permission denial a usable recovery state.

## Handle input and keyboard

Choose a keyboard type matching the expected value.
Retain a visible field label when text is present.
Place validation beside the field and announce the repair.

Scroll the focused field and action above the keyboard.
Use one keyboard avoidance mechanism per container.
Measure occlusion in the same coordinates as the window.

Keep the last row reachable above any fixed action tray.
Preserve unsent input through an offline retry.

## Engineer React Native screens

Use Text for strings and explicit conditions for zero counts.
Start with Pressable for commands and built-in accessibility.
Use gesture recognition for continuous manipulation.

Mirror custom gesture actions through accessible controls.
Keep styles stable and use onLayout for geometry changes.
Isolate subscriptions to the smallest affected component.

Hoist locale formatters and expensive derivations.
Keep native dependencies in the app package and align versions.
Check bundled font registration before measuring text.

## Keep lists fast

Virtualize long feeds and key by persistent item ID.
Use separate recycling pools for different row structures.
Memoize costly rows with stable callbacks and data references.

Reset transient selection or motion on identity changes.
Request images close to displayed dimensions times pixel density.
Reserve aspect ratio before loading.

Avoid decoding full originals in thumbnails.
Measure fast flings with 500 mixed rows and cold caches.

## Choreograph response

Acknowledge press on the first available frame.
Use 80ms down and 120ms release with cubic-bezier(.2,0,0,1).
Animate an inner layer so the target stays fixed.

Drive continuous transforms with native or UI-thread values.
Keep navigation and keyboard motion on platform clocks.
Use haptics once per meaningful threshold when enabled.

Replace motion with static state changes for reduced motion.
Keep progress and errors understandable without vibration.

## Reject the plastic look

- Identical glossy capsules around every label.
- Floating navigation that masks the last item.
- Decorative gradients replacing product imagery.
- Fake depth with no relation to control state.
- An oversized greeting that pushes the task below the fold.
- A mascot blocking an input or apologizing without a repair.
- Hardcoded notch heights and duplicated inset padding.
- Cropped values hidden behind ellipses on confirmation.

## Mandatory gates

Record pass or fail per platform, theme and journey.
- At 320, 390 and 430 logical units the primary task is reachable.
- Portrait, landscape and keyboard changes preserve the last action.
- At 200% text and largest supported size all required values remain.
- Normal text meets 4.5:1 and essential graphics meet 3:1.
- VoiceOver and TalkBack expose name, role, state and logical order.
- A single tap and assistive activation produce identical results.
- Offline, empty, loading, denied and retry paths are usable.
- Ten rapid back-and-forth navigations preserve state and focus.
- Release traces fit 16.67ms at 60Hz or 8.33ms at 120Hz at p95.
- Fast flings reveal no blank cells or stale recycled content.

## Handoff

Deliver the three connected states and shared token values.
Include light and dark captures with the keyboard open.
Report tested device, font scale, frame cost and open coverage.

Part of the [Aulas de IA Skills](https://aulasdeia.com/skills/mobile-ui-atelier) ([ES](https://aulasdeia.com/es/skills/mobile-ui-atelier)) open-source library.
