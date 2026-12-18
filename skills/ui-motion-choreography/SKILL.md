---
name: ui-motion-choreography
description: Designs, implements and profiles interactive transitions, gestures and feedback on web and native screens. Excludes cinematic editing, static branding and unrelated rendering work.
---

# UI motion choreography

Use [references/timelines.md](./references/timelines.md) for implementation details.

## Decide whether to animate

State the change in one sentence using a trigger and result.
Name what the viewer must track across that change.
If a direct update conveys the same information, use it.

Skip entrances on repeated keyboard navigation and data refresh.
Give frequent actions immediate feedback within one frame.
Reserve longer sequences for teaching a new relationship.

Set an end pose that works as a still.

## Map the state machine

List idle, pressed, pending, resolved, failed and cancelled poses.
Assign one owner for semantic state.
Assign one writer for each animated property.

Write down the event that interrupts each transition.
Separate activation from the animation clock.
Let the real response decide when pending ends.

Use request IDs to reject obsolete completions.
Keep focus and the hit target stable across label changes.

## Select a driver

- CSS transitions handle reversible two-state decoration.
- Keyframes handle finite effects with known intermediate poses.
- Web Animations supports seeking and explicit cancellation.
- A spring handles variable distance and release velocity.
- Native navigation owns hierarchical screen transitions.
- UI-thread worklets handle continuous native gestures.
- Vector timelines suit isolated illustration with a still fallback.

Prefer an existing runtime when it meets the interaction contract.

## Set a timing palette

Use these starts when the product lacks motion tokens.
- Press feedback takes 70ms down and 110ms back.
- Hover takes 100ms with a fine pointer.
- A contextual icon swap takes 140ms.
- A menu opens in 170ms and closes in 120ms.
- A dialog enters in 240ms and exits in 160ms.
- A teaching sequence may take 480ms before its final hold.

Keep repeated interaction feedback under 150ms.

## Shape the trajectory

Use cubic-bezier(.22,1,.36,1) for immediate response.
Use cubic-bezier(.65,0,.35,1) for deliberate relocation.
Use cubic-bezier(.32,.72,0,1) for a timed drawer.

Use linear time for elapsed progress and constant rotation.
Avoid slow starts when someone is waiting for feedback.
Move anchored surfaces from the actual trigger edge.

Recompute origin after a popover flips for available space.
Use scale .97 to 1 for a small menu.
Keep type near its final scale to avoid raster shimmer.

## Choose a tone

For financial confirmation, use a stationary check and no overshoot.
For a creative tool, let a saved swatch settle by at most 3%.
For an alert, reveal the repair immediately and keep it still.

For play, allow one 5% overshoot on an isolated illustration.
Apply emphasis to the outcome, leaving controls stationary.
Prefer one recurring curve across related actions.

Scale distance down before speeding up on narrow screens.

## Stage attention

Pick one main event, one supporting response and a stopping point.
Start the main event at input.
Offset a supporting cue by 40 to 70ms if order matters.

Reveal peers together when order has no meaning.
For ordered steps use 30ms intervals capped at 120ms total.
On compact screens cap total delay at 80ms.

Avoid moving more than a third of the screen for decoration.
Leave at least 120ms still between independent demo beats.
Never defer interaction until the choreography ends.

## Keep gestures continuous

Read the displayed position at grab time.
Store the difference between contact and object origin.
During drag apply translation directly without easing.

Resolve horizontal intent after 10 px while preserving vertical scroll.
Sample recent movement with monotonic timestamps.
Estimate velocity over the latest 60ms, in px/s.

Project the endpoint 180ms ahead and choose a valid snap point.
Pass current position and velocity to the settling spring.
Offer buttons for every gesture-only operation.

## Tune the spring

Use mass 1, stiffness 400, damping 40 for critical damping.
Try damping 32 for a softer, slightly elastic finish.
Compute damping ratio as c / (2√(km)).

Use a ratio near 1 for utility surfaces.
Convert velocity to distance units required by the driver.
Guard division by zero for normalized velocity APIs.

Stop below 0.25 px displacement and 2 px/s speed.
Snap to the exact endpoint and retire the frame callback.

## Handle reversal

Test a second input at 25%, 50% and 90% progress.
Retarget from the visible pose on every interruption.
Preserve velocity for springs when changing targets.

Cancel delayed children with the parent.
Keep outgoing decoration inert and hidden from screen readers.
Move focus before making its current subtree inert.

Ignore stale finish callbacks using a generation number.
Clean up on route changes, pointer loss and unmount.

## Implement web transitions

Use transform and opacity for the moving layer.
Separate position and pressed scale onto nested elements.
Batch all geometry reads before writes.

For layout changes measure first and final rectangles once.
Invert the positional delta then animate to identity.
Use translation alone when scaling would distort live text.

Give shared elements unique stable names on both screens.
Fall back to a direct swap when the destination is unavailable.
Let one router or browser boundary own the transition.

## Implement native transitions

Keep pan position and derived opacity on the UI thread.
Send discrete completion events to application state.
Use platform keyboard timing for input accessories.

Avoid replaying entrances on recycled list rows.
Reset any shared value associated with the previous item ID.
Keep peer tabs immediate and preserve scroll position.

Crossfade static blur layers only after profiling.
Trigger optional haptics once when a threshold is crossed.

## Reduce motion

Read system preferences before scheduling the first frame.
Subscribe to changes and cancel active decorative loops.
Replace travel and spring motion with final state or 80ms fade.

Disable parallax, stagger, zoom and automatic replay.
Preserve progress as text and keep announcements concise.
Provide pause or stop for persistent autonomous motion.

Keep error messages until the user can act.

## Reject these patterns

- A tap that waits for a network result to acknowledge contact.
- Scaling an entire window from zero.
- Transitioning every property on an interactive container.
- Per-frame updates through the application render tree.
- Delayed dismissal that blocks the next input.
- A shimmer that continues after the data arrives.
- Repeated layout reads inside a write loop.
- A global layer promotion rule.

## Measure and release

Record first use and ten repeated interactions on a target device.
Use a release build and include a busy background state.
Budget 16.67ms at 60Hz, 11.11ms at 90Hz and 8.33ms at 120Hz.

Reserve roughly half for platform and rendering work.
Separate CPU scripting, layout, paint and GPU composition.
Compare traces before and after one change at a time.

Report the refresh rate, p95 frame work and missed presents.

## Mandatory pass or fail

- Press feedback starts on the next available frame.
- Reversals produce no visible position jump or double action.
- Escape, cancellation and retry leave the correct final pose.
- Keyboard focus follows the task and stays visible.
- Reduced motion preserves every result with no spatial travel.
- The p95 frame work fits the target interval with no repeated stalls.
- Hidden and settled scenes run no decorative frame callbacks.

Attach the timing table, trace evidence and unresolved device coverage.

Part of the [Aulas de IA Skills](https://aulasdeia.com/skills/ui-motion-choreography) ([ES](https://aulasdeia.com/es/skills/ui-motion-choreography)) open-source library.
