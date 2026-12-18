---
name: ui-taste-craft
description: Builds or audits web pages, dashboards and components when hierarchy, copy or interaction feels generic. Excludes native screens, print layouts and backend-only work.
---

# UI taste and craft

Use [references/patterns.md](./references/patterns.md) for implementation details.

## 1. Define the job

Start with a verb and the object a visitor came to act on.
Capture a baseline at 390 and 1440 CSS px for existing routes.
Record the route, data state, theme and signed-in role.

Choose scope before changing shared styles.
- Polish preserves layout and fixes local mismatches.
- Restyle keeps navigation and changes semantic tokens.
- Rebuild can change sequence when the task demands it.
- Review returns ranked findings with reproduction steps.

Keep working behavior and deep links in every mode.

## 2. Establish evidence

Inventory fonts, assets, product nouns, tokens and existing components.
Trace the main action to its result and recovery path.
List facts required to decide, including cost and eligibility.

Tie each claim to supplied material or a visible product behavior.
Keep sample data confined to fixtures or clearly labeled demos.
Preserve legal text and place terms beside the decision.

Check a real long title and an empty record before sizing containers.
Identify one detail only this product could show.
Use that detail to decide the first screen.

## 3. Choose a structure

- For comparison, align the deciding property in a table.
- For discovery, show real items before filters grow into a sidebar.
- For a service, lead with coverage, availability and booking.
- For a tool, show the input and its transformed output.
- For a publication, lead with the strongest piece and date.
- For operations, put the exception queue before aggregate totals.

Write the next question each section answers.
Merge sections with the same question.
Keep DOM reading order valid when the grid collapses.

## 4. Prove the opening

Build the opening and one real control before repeating the system.
Choose one dominant element and one visible action per decision.
Set a subject-specific rule such as aligning departures by platform.

Repeat it where it makes another task easier.
Review in grayscale at 25% to locate the strongest mass.
At full size, read the first heading and action in isolation.

A reader should predict the result and distinguish the product.
If either fails, change the words or order before adding graphics.
Verify the route works with art and motion disabled.

## 5. Set geometry

Use the existing grid or start with 4, 8, 12, 16, 24, 32, 48, 64 px.
Keep related gaps at half the distance between groups.
Start at 16 px phone gutters and 32 px desktop gutters.

Cap reading columns at 68ch and app shells around 80rem.
Switch layout when minimum content widths plus gaps exceed space.
Use minmax(0,1fr) for tracks carrying long text.

Let actions wrap before clipping a label.
Reserve scrolling for explicit regions such as wide comparisons.
Set nested radii to max(0, outer radius minus inset).

Allow 1 px optical corrections for asymmetric shapes.

## 6. Specify type and ink

Start body at 1rem with 1.5 line height.
Use 0.875rem/1.4 for supporting metadata.
Use 1.25rem/1.25 for section heads and 1.05 leading for display.

Balance short titles and test accented capitals for collisions.
Use tabular figures for changing measurements.
Set one neutral ramp and one action color plus semantic states.

Map ink, surface, border, focus and danger in both themes.
Test actual composited colors under overlays.
Require 4.5:1 body and 3:1 large text at 24px or 18.67px bold.

Require 3:1 for essential control boundaries and state indicators.

## 7. Direct the visual

Crop a leading photograph around the action or object of interest.
Supply a separate phone crop if the subject leaves the frame.
Reserve aspect ratio before decode and prioritize the lead image.

Use a diagram when parts or sequence explain the product.
Plot measured values with units and a visible baseline.
Show denominators and distinguish missing values from zero.

Use a static poster before loading interactive 3D.
Spend 3D cost only when rotation reveals useful information.
For an unfamiliar mark, check its silhouette at 16 and 32 px.

Keep the full name visible where recognition matters.

## 8. Write the interface

Name the action and object, such as “Export invoices”.
Tell people what survives when they cancel.
For errors, identify the field, reason and repair.

Preserve input through a failed save.
Show limits before submission and remaining count while typing.
Give an empty collection a first action.

Give empty search results a way to remove filters.
Replace vague superlatives with a visible example.
Read labels aloud in sequence with only their accessible names.

## 9. Engineer the states

Use links for destinations and native buttons for commands.
Provide persistent labels, input types and autocomplete hints.
Size frequent touch targets to at least 44 × 44 CSS px.

Match a 16 px icon with about 1.5 px stroke to regular text.
Use currentColor and mirror directional arrows in RTL.
Give keyboard focus a 2 px ring with 3 px clearance.

Restrict hover enhancements to hover-capable fine pointers.
Keep hit geometry fixed during press and label changes.
Announce save results once in a live region.

Cancel pending timers on retry, navigation and unmount.

## 10. Keep it responsive

Fetch independent data concurrently and isolate slow panels.
Reserve final geometry in loading placeholders.
Split optional editors or charts off the first route.

Compose explicit variants around shared state and actions.
Subscribe rows to their own changing data.
Keep pointer coordinates outside component render state.

Use 120ms cubic-bezier(.2,0,0,1) for small state transitions.
Honor reduced motion with immediate final states.
Profile the first input at 16.67ms/frame for 60Hz.

At 120Hz the same work has 8.33ms.

## 11. Run the source audit

Run [scripts/audit_ui_slop.py](./scripts/audit_ui_slop.py) from the skill directory.
```sh
python3 scripts/audit_ui_slop.py path/to/src
```
Group component and stylesheet paths in the same invocation.
Inspect findings in the rendered cascade, including external resets.
Classify each as blocking, local polish or intentional with evidence.

Record the selector, state, measured issue and smallest repair.
Fix shared causes before individual instances.
Scan changed files again and compare issue counts by rule.

## Reject these defaults

- Identical icon tiles for unrelated actions.
- A gradient standing in for a product example.
- Floating badges that repeat the next heading.
- Placeholder-only form labels and inert calls to action.
- A shadow around every nested region.
- Decorative glass behind dense or changing data.
- Unverified customer marks, quotes or live counters.
- Global overflow clipping to conceal a broken row.
- Entrance effects that hide the main action until scroll.

## Mandatory release gates

Mark each pass or fail with route and evidence. Leave untested cases open.
- 320, 390, 768 and 1440 px show no page-level horizontal overflow.
- At 200% text size, controls expand and values remain distinguishable.
- Double-length labels and RTL preserve order and action access.
- Tab, Shift+Tab, Escape and activation complete the main flow.
- Focus remains visible below sticky regions and returns after dismissal.
- Loading, empty, failed, retried and successful states all render.
- A second rapid activation produces no duplicate transaction.
- Light, dark and forced colors preserve meaning without hue alone.
- A cold load and a warm interaction meet the agreed performance budget.
- Every audit finding has a fix or a documented rendered counterexample.

## Handoff

Show before and after captures of the same state.
Name the decision that changed the reading order.
List changed components and tokens, measured results and open risks.

For review-only work, put task blockers first and cite file and line.

Part of the [Aulas de IA Skills](https://aulasdeia.com/skills/ui-taste-craft) ([ES](https://aulasdeia.com/es/skills/ui-taste-craft)) open-source library.
