# Patterns for a working interface

## Starting values

| Context | Track | Row minimum | Group gap | Visual evidence |
|---|---|---|---|---|
| Inventory | flexible name, 9ch count, 12ch action | 48px | 24px | quantity aligned by digit |
| Booking | 7 date columns above 420px, agenda below | 52px | 32px | next open slot |
| Gallery | min(100%,18rem) tiles | intrinsic | 16px | one complete subject per crop |
| Documentation | 16rem index, 65ch article | 44px | 40px | runnable example |
| Product demo | 5:7 text to stage | intrinsic | 32px | selected input and output |

Switch the booking view earlier if translated weekday names collide.
Preserve the selected date and focus across the switch.

```css
:root {
  --paper: #faf9f6;
  --ink: #192327;
  --secondary: #495961;
  --action: #075c55;
  --ring: #8b3700;
}
@media (prefers-color-scheme: dark) {
  :root {
    --paper: #121c20;
    --ink: #f6f6f1;
    --secondary: #bfccd0;
    --action: #8ee4d7;
    --ring: #ffbc88;
  }
}
.command {
  font: inherit;
  color: var(--paper);
  background: var(--action);
  min-block-size: 44px;
  min-inline-size: 44px;
  padding: 8px 16px;
  border: 1px solid transparent;
  border-radius: 8px;
}
.command:focus-visible { outline: 2px solid var(--ring); outline-offset: 3px; }
@media (forced-colors: active) {
  .command { border-color: ButtonText; }
  .command:focus-visible { outline-color: Highlight; }
}
```

## Teach a feature in one frame

For a reconciliation tool, show two records and the matched amount.
Align currency decimals and distinguish transaction date from posting date.
At 360px stack records, retain the shared identifier and drop the connector.
At desktop size draw a leader between the matching values.
Measure both rectangles after fonts load and on resize.
Subtract the stage origin before placing endpoints.
Route around text with 8px clearance and hide the line from assistive tech.
If animated, select the row first, reveal the match, then hold the result.
Use the matched frame as the still. Give the interactive version a replay control.

## Source audit interpretation

| Rule | Inspect | Resolve |
|---|---|---|
| gradient | violet utility stops or common hex stops | compare with approved palette and flat treatment |
| raw | bare form tag | inspect inherited styles, hit area and forced colors |
| focus | no visible-focus selector in supplied set | test native outline and every custom state |
| copy | stock phrase | replace with a task, object or consequence |
| depth | repeated shadows or blur | remove layers until elevation describes overlap |
| contrast | pale ink, opacity or weak hex pair | sample final pixels in every state |

The scanner reads UTF-8 source as text. It can flag comments and misses values assembled at runtime.
A shared focus rule establishes presence only. Inspect each interactive element.
Exit 0 means no matches, 1 means review findings and 2 means invalid or unreadable input.
