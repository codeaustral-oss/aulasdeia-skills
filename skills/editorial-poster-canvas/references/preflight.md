# Poster preflight

## Geometry presets

| Trim | Safe sides/top | Bottom | Production |
|---|---:|---:|---|
| 1080 × 1350 px | 54 px | 64.8 px | opaque sRGB PNG |
| 1920 × 1080 px | 54 px | 64.8 px | recompose for wide reading |
| A3 297 × 420 mm | 14.85 mm | 17.82 mm | vector PDF, confirm bleed |
| A2 420 × 594 mm | 21 mm | 25.2 mm | inspect fine rules at size |

At 1080 wide with six columns and 24px gutters, each column is
(1080 − 108 − 120) / 6 = 142px. Place a two-column caption in 308px.
At 300ppi an A3 trim raster needs approximately 3508 × 4961 pixels.
For 3mm bleed on all edges the artwork spans 303 × 426mm.
Use the printer's specified profile, bleed and minimum line weight.
Verify TrimBox and BleedBox separately. Embed permitted fonts and inspect overprint.

## Measurement contract

Use a single data-poster attribute with trim width and height.
Each data-box contains left, top, width and height in the same units.
Measure visible ink, including transformed strokes. Use a flattened proof
or transform all four corners of a local SVG bounding box into trim space.
HTML line boxes can serve as conservative bounds if overhangs are included.
Supply data-size in final CSS px and data-weight as numeric weight (default 400).
For a 1080px image displayed at 360px, multiply source type by 1/3.
Supply data-fg and data-bg as #RGB or #RRGGBB. Use the weakest measured pair.
Record only protected text. Review crops and nontext marks separately.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 800" data-poster="600 800">
  <rect width="600" height="800" fill="#fff"/>
  <text x="48" y="120" font-size="64" data-box="44 52 300 80"
    data-size="64" data-fg="#111" data-bg="#fff" fill="#111">Tides</text>
  <text x="48" y="720" font-size="20" data-box="44 694 240 32"
    data-size="20" data-fg="#333" data-bg="#fff" fill="#333">Field notes</text>
</svg>
```

```html
<main data-poster="600 800">
  <h1 data-box="40 48 520 96" data-size="72" data-weight="700"
      data-fg="#222" data-bg="#fafafa">Soundings</h1>
  <p data-box="40 680 360 42" data-size="20"
     data-fg="#333" data-bg="#fafafa">Low water</p>
</main>
```

The checker consumes measurement attributes only. It never loads assets or evaluates styles.
Compare the printed count with every text layer, including labels converted to paths.
Each distinct size is a tier. Require two or more tiers.
The bottom minimum is 1.2 times the base margin. Check adjacent size ratios in ascending order.
Exit 0 passes declared checks, 1 signals a design failure and 2 signals invalid input.
Both examples above are bundled as offline fixtures in [../fixtures/proof.svg](../fixtures/proof.svg) and [../fixtures/proof.html](../fixtures/proof.html), alongside a negative case in [../fixtures/failing-proof.html](../fixtures/failing-proof.html) and verified outputs in [../fixtures/expected.json](../fixtures/expected.json).

## Contrast calculation

Normalize 8-bit channels to [0,1]. Below or at 0.03928 divide by 12.92.
Otherwise use ((c + 0.055) / 1.055)^2.4.
L = 0.2126R + 0.7152G + 0.0722B in linear light.
Compute (lighter + 0.05) / (darker + 0.05) before rounding.
Use 3 for 24px regular or 18⅔px at weight 700+, otherwise 4.5.
For print use a physical proof to assess gain and paper tint.
