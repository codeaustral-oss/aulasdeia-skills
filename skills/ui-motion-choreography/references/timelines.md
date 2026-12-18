# Timelines and diagnostics

## Cue sheet

| Event | Start | End | Property | Cancellation |
|---|---:|---:|---|---|
| Dialog backdrop | 0 | 150ms | opacity 0 to .32 | reverse in place |
| Dialog surface | 0 | 240ms | translateY 8px to 0 | close from live position |
| Dialog heading | 40 | 160ms | opacity .7 to 1 | remove with parent |
| Save press | 0 | 70ms | inner scale 1 to .98 | release on loss |
| Save pending | 150ms | response | static progress label | skip if already done |
| Save success | response | +140ms | check fades in | new request invalidates |
| Tour | 0 to 60ms | 60 to 300ms | highlight then move sample | skip to final |
| Tour result | 300ms | 480ms | underline settles | hold final still |

Focus the dialog on opening. Restore focus when dismissal starts.
Keep an error summary stationary. Avoid automatic success dismissal when it contains actions.

## Stable web target

```css
.action { min-inline-size: 44px; min-block-size: 44px; }
.action > span {
  display: inline-block;
  transition: transform 110ms cubic-bezier(.22,1,.36,1);
}
.action:active > span { transform: scale(.98); transition-duration: 70ms; }
.action:focus-visible { outline: 2px solid currentColor; outline-offset: 3px; }
@media (prefers-reduced-motion: reduce) {
  .action > span, .action:active > span { transition: none; transform: none; }
  .action:active { text-decoration: underline; }
}
```

## Release calculation

For a sheet with stops at 0 and 480px, y=180px and velocity 600px/s,
the projected position is 288px. The nearest stop is 480px.
For APIs expecting progress per second use 600/(480−180) = 2.
A negative initial velocity can move away from the target before returning.

For a critically damped spring, evaluate the exact solution at elapsed seconds.
Reset the initial conditions to the live state after each retarget.

```js
function settle(start, speed, goal, seconds) {
  const w = 20;
  const delta = start - goal;
  const b = speed + w * delta;
  const decay = Math.exp(-w * seconds);
  const x = goal + (delta + b * seconds) * decay;
  const v = (speed - w * b * seconds) * decay;
  return Math.abs(x-goal) < .25 && Math.abs(v) < 2
    ? { x: goal, v: 0, done: true }
    : { x, v, done: false };
}
```

## Trace triage

| Symptom | Isolate | Next experiment |
|---|---|---|
| First open hitches | image decode, font load, shader compile | predecode likely asset |
| First pixel jumps | compare layer borders | promote that element just before motion, remove after |
| All rows repaint | record component commits | move gesture subscription to active row |
| Layout spikes | find forced sync measurements | batch rectangles, transform a wrapper |
| Smooth CPU, missed presents | inspect overdraw | remove full-screen filter |
| Sluggish despite clean trace | inspect input to first frame | remove debounce on feedback |
| Disappearing shared item | inspect key and concurrent mount | defer pairing until both ends exist |
| Idle battery use | count live callbacks | stop offscreen timelines and observers |
