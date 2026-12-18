# Collage recipes

Use resolved pixels at a 1080 px short edge. Multiply spatial constants by s.
Use a 2× backing store for cut paths and 4× for tiny dot screens.
Resolve premultiplied color and alpha together before converting to straight RGBA.

## Palette and type decisions

| Stock | Ground | Ink | Accent | Scrap | Headline / annotation |
|---|---|---|---|---|---|
| Sunday newsprint | #F2E9D5 | #231F1B | #AB3023 | #FFFCF4 | Archivo Black 88/92, Source Serif 4 Bold 42/50 |
| Workshop kraft | #BC9063 | #201A15 | #164756 | #FFF0CF | Oswald Bold 96/98, IBM Plex Mono Medium 38/46 |
| Yellow desk | #FFD847 | #181818 | #A12035 | #FFFDF2 | Anton 94/100, Manrope Bold 42/50 |
| Blue archive | #CADBE3 | #13293A | #924022 | #F9F6EE | Fraunces Black 84/92, IBM Plex Sans Bold 40/48 |

Sizes are font size/line height in pixels. Measure loaded glyphs before cutting.
Reserve accent for a single verb, correction or arrow.
On kraft place small lettering on a light scrap.
Require 4.5:1 text contrast against the final local stock.
For alternating dark scraps invert ink and scrap together.

## Stable surface fields

Use this stateless noise source with unsigned numeric layer seeds.
Choose independent channel numbers for translation, angle, cut width and fiber.

```js
function noise(seed, x, y, channel) {
  let h = seed ^ Math.imul(x, 374761393) ^ Math.imul(y, 668265263)
  h ^= Math.imul(channel, 1274126177)
  h = Math.imul(h ^ (h >>> 16), 0x7feb352d)
  h = Math.imul(h ^ (h >>> 15), 0x846ca68b)
  return ((h ^ (h >>> 16)) >>> 0) / 2147483648 - 1
}
```

Define V(x,y,c) by bilinear interpolation of noise at the four neighboring lattice points.
Use local paper coordinates x,y in reference pixels, before rotation.
For each 8-bit stock channel add 4V(x/48,y/48,0)+3V(x/9,y/1.5,1)+2V(x,y,2).
Round and clamp to [0,255]. Keep all three channels correlated for neutral fibers.
Use a separate stationary field for the background board.
Reject time-varying grain that sparkles in a hold.

## Cut, mount and shadow

1. Preserve the source alpha A. For an opaque source, trace a closed subject mask first.
2. Compute signed Euclidean distance d to its 0.5 contour, positive outside.
3. Set border width w=7+V(x/16,y/16,3). This keeps the wobble between 6 and 8 px.
4. Compute paper mask P=1-smoothstep(w-0.5,w+0.5,d).
5. Fill P with white, then draw the screened image through A.
6. Preserve intentional holes by subtracting a separate aperture mask from P.
7. Compute shadow coverage H(x,y)=0.33*(GaussianSigma6 * P)(x-5,y-7).
8. Composite dark brown through H behind the paper. Reserve 34 px padding on each side.

Use the following CSS on a wrapper containing the finished bordered sprite at scale 1.

```css
.scrap { filter: drop-shadow(5px 7px 6px rgb(35 23 12 / 33%)); }
.photo { filter: grayscale(1) contrast(1.25); }
.swipe { mix-blend-mode: multiply; }
.board { isolation: isolate; }
```

Use the CSS photo filter for previews. Skip it when contrast is already baked.
Scale the wrapper around a fixed pivot. Avoid applying the shadow to a rectangular parent.
For physical consistency, transform the mask before applying a screen-fixed shadow.

## Dot screen with controlled coverage

Use normalized display RGB and clamp all computed coverage to [0,1].
Let g=clamp(0.5+1.25*(dot(rgb,[0.2126,0.7152,0.0722])-0.5)).
Rotate local coordinates by 45° with u=(x+y)/sqrt(2), v=(y-x)/sqrt(2).
Set pitch p=5 and cell offset q=p*(fract([u,v]/p)-0.5).
Let r=min(2.5,p*sqrt((1-g)/π)). Maximum dot diameter is 5 px.
Compute D=1-smoothstep(r-0.25,r+0.25,length(q)) and force D=0 for r=0.
When the circle saturates, fill residual shadows with base ink B=max(0,(1-g-π/4)/(1-π/4)).
Mix paper and ink by D+(1-D)*B. Apply the silhouette mask last.
Blend 30% continuous grayscale back into eyes and small type for detail.
When projected pitch drops below 3 px, crossfade to continuous tone by 2 px.
Keep phase attached to the photograph to prevent dots crawling during motion.

## Marker, crayon and highlighter

Resample a pen path at 1 px arc intervals and find nearest path distance d.
Reveal only the prefix whose arc length is <= totalLength*progress.
Use a round tip and taper the last 12 px of the revealed path.
Define felt coverage M=0.87*(1-smoothstep(3,4,d)).
Define tooth T=smoothstep(-0.45,0.35,V(x/2,y/2,7)).
Define dry coverage C=0.75*T*(1-smoothstep(4,6,d)).
Use inkAlpha=max(M,C) once. Repeated source-over stamping darkens slow corners.
For a yellow sweep use RGB #FFE332 at 0.68 coverage and height 0.88 em.
Apply result=base*(1-a+a*yellow) in normalized channels inside the reveal mask.
Advance the right edge by 1-(1-u)^3 over 10 frames with a 6° nib slant.
Restore Canvas globalCompositeOperation after each isolated pass.

## Type and motion presets

Measure each grapheme including accents. Pad ink bounds by 8 px horizontally and 6 vertically.
Perturb each scrap corner by up to 3 px and rotate each letter by at most 3°.
Set baseline shift to 3*noise(seed,index,0,8) px.
Project the rotated bounds and advance until adjacent ink has 5 px clearance.
Keep spaces at least 0.35 em. Break only between words.

| Preset at 30 fps | Exposures relative to cue | Position or scale |
|---|---|---|
| Slap | -2, 0, +2, +4 | 1.12, 0.97, 0.97, 1.00 |
| Pin | -4, -2, 0, +2 | y offsets -36, -12, 0, 0 px |
| Tear away | 0, +2, +4, +6 | x offsets 0, 0.12W, 0.48W, 1.4W |
| Arc | 0 through +24 on twos | (0.1,0.7), (0.3,0.1), (0.7,0.1), (0.9,0.6) |

For tear away, increase the last displacement until the entire rotated scrap clears.
For a 72-frame card with contact at 12, sample 9,10,12,14,16,22,28,57,61,62,67,68.
Include a separate peak-overlap sample if the sweep intersects the subject between samples.

## Contact-sheet acceptance

- [ ] At thumbnail size the cutout reads before the headline and the headline before marginalia.
- [ ] At 100% the border has continuous coverage and no rectangular shadow.
- [ ] At 200% no background-colored fringe survives on hair, fingers or paper holes.
- [ ] Compression lands at the annotated frame. Adjacent exposure pairs match during a plain hold.
- [ ] Dot pitch resolves without bands in the decoded file at delivery size.
- [ ] No scrap covers a protected face, gesture, caption or unit at any point.
- [ ] The final exposure and first absent frame match the exit schedule.
- [ ] On light and dark hosts alpha edges remain clean and multiply effects stay localized.
- [ ] Each failed tile has an object ID, frame, correction and replacement proof.
