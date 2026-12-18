# Mobile direction catalog

Use logical units for spacing. Each row supplies a signature, one response and a reusable surface/ink pair.
Keep the same type roles across navigation. Apply the timing palette from the playbook unless overridden.

| # | Use and style | Layout or material | Interaction | Surface / ink |
|---|---|---|---|---|
| 01 | Minimal ledger | 56 rows, hairline rules | underline selected amount | FFFFFF / 18232D |
| 02 | Library index | serif 28 titles, 20 gutter | bookmark fills | F8F4EA / 29221E |
| 03 | Dispatch board | 8 digit columns | changed digit gains weight | 101722 / F1F6FA |
| 04 | Clinical intake | 24 group gaps | check appears beside valid field | F1FAFA / 14383A |
| 05 | Quiet calendar | 7 equal columns | date ring follows tap | F9F8FF / 282240 |
| 06 | Travel ticket | punched edge outside text | reveal gate below route | FFF6DF / 38260F |
| 07 | Tape recorder | brushed metal dial | detent tick on selection | 222528 / F5F4EF |
| 08 | Recessed mixer | 6 deep track, 24 thumb | level follows finger | E5E8EC / 212734 |
| 09 | Camera body | matte black frame | shutter border flashes once | 111214 / F8F8F8 |
| 10 | Synthesizer | 48 pads, etched labels | pad sinks 2 units | 27213B / FFF5DD |
| 11 | Mechanical timer | radial 5-minute ticks | pointer snaps to tick | F5EADC / 271C14 |
| 12 | Paper notebook | 28 baseline rules | margin check draws in | FDF7E7 / 30271D |
| 13 | Vinyl collection | square cover grid | sleeve reveals track count | 201D1D / FDEACC |
| 14 | Toy cabinet | soft painted object, flat shelf | selected toy tips 3 degrees | FFEFD7 / 42251F |
| 15 | Sticker album | 3 unit cutline | stamp settles from 1.04 | FFEFF5 / 461C32 |
| 16 | Trading cards | 3:4 art, fixed rarity line | reveal duplicate count | 131F36 / F5EBD8 |
| 17 | Pet diary | portrait beside milestones | ear lifts on logged walk | F3F5DE / 263818 |
| 18 | Learning companion | character in 64 margin | nod after correct answer | FFF5E1 / 393025 |
| 19 | Hiking map | contour lines under solid key | waypoint gains flag | EDF0DF / 182F21 |
| 20 | Marine log | navy field, 32 bearings | heading marker rotates shortest arc | 08293B / E7FAFE |
| 21 | Running watch | 56 numerals, flat splits | lap locks into row | 101810 / EEFFD6 |
| 22 | Cycling console | 2-column instrument panel | cadence marker advances | 202324 / F9FCDD |
| 23 | Weather almanac | horizon band, 24 labels | scrub changes hour readout | E9F2FF / 162944 |
| 24 | Garden journal | macro leaf crops | watering mark fills | F7F4E8 / 283619 |
| 25 | Fashion lookbook | 4:5 edge crops | swatch changes garment preview | FAFAF8 / 201E1B |
| 26 | Street culture | condensed 36 headlines | selected tab gets heavy rule | FFE844 / 161619 |
| 27 | Concert zine | torn edge outside facts | timetable unfolds inline | FDE8DD / 351D18 |
| 28 | Gallery label | 32 whitespace, tiny accession row | tap toggles caption | F5F3F0 / 26231E |
| 29 | Coffee counter | ink stamp on kraft | quantity stamp updates | EEDCC2 / 392318 |
| 30 | Restaurant menu | right-aligned price rail | add reveals stepper | FFF8E9 / 43251E |
| 31 | Meditation | broad tonal fields | session ring advances with time | E3F0EB / 193530 |
| 32 | Sleep log | muted night histogram | highlight one sleep interval | 17192B / EAEAFB |
| 33 | Transit map | route stripe and shape code | stop expands departure list | F6F8FA / 172630 |
| 34 | Warehouse scanner | high contrast 48 code line | scan locks bounding corners | 16191C / FFFFFF |
| 35 | Audio transcript | 64 timestamp rail | active phrase gets side rule | F7F7F3 / 262928 |
| 36 | Recipe bench | ingredient columns, paper tab | checked amount strikes through | FFF4DF / 342719 |

## Inset arithmetic

For a full-height window with an overlay tray, let B be bottom safe inset,
K the height obscured from the bottom by a docked keyboard and H the tray height excluding insets.
Place the tray bottom max(B,K) above the window bottom. Reserve H + max(B,K) + 12 in scroll content.
For B=34, K=310 and H=64 reserve 386. With keyboard hidden reserve 110.
When the OS has resized the root, measure only remaining overlap.
For a floating keyboard, intersect its rectangle with the focused field and scroll only if needed.

## Example journey for 19

- Trail list uses 16 gutters, 56 minimum rows and a solid distance column.
- Detail expands the map while keeping the trail name and save control outside map gestures.
- Saved state changes flag outline to fill and announces the trail name.
- Offline failure keeps the selection and offers retry plus access to downloaded maps.
- Dark mode uses #15251B with #F4F7E9. Reduced motion updates the flag instantly.
