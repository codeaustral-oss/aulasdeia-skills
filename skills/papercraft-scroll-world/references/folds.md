# Fold and stage templates

## Printed geometry

Use a simple Three.js Shape in XY. Place both bottom endpoints on y=0. Supply a print matching its bounding box. Extrusion groups separate caps and sides.

```js
function card(T, shape, print, H) {
  const t = .008*H
  const geo = new T.ExtrudeGeometry(shape,{depth:t,bevelEnabled:false})
  geo.translate(0,0,-t/2)
  geo.computeBoundingBox()
  const {min,max} = geo.boundingBox
  const {position:p,uv} = geo.attributes
  for(let i=0;i<p.count;i++) {
    uv.setXY(i,(p.getX(i)-min.x)/(max.x-min.x),
               (p.getY(i)-min.y)/(max.y-min.y))
  }
  print.colorSpace = T.SRGBColorSpace
  const face = new T.MeshStandardMaterial({map:print,roughness:.94})
  const edge = new T.MeshStandardMaterial({color:0xc29973,roughness:1})
  const sheet = new T.Mesh(geo,[face,edge])
  sheet.castShadow = sheet.receiveShadow = true
  const heading = new T.Group(), fold = new T.Group()
  heading.add(fold)
  fold.add(sheet)
  fold.position.y = t/2
  return {heading, fold}
}
```

Mirror-sensitive lettering needs its own back print. The half-thickness lift clears a flat sheet. Add a scored foot strip across the hinge to cover the small gap when vertical.

## Seekable hinge

The approach ends with a positive velocity matched to the oscillation. A smooth envelope reaches zero with zero slope. Virtual timing remains reproducible through fast scroll and keyboard jumps.

```js
const clamp = x => Math.min(1, Math.max(0,x))
const ease = x => x*x*(3-2*x)
function rise(u) {
  const t = clamp(u), w = 2*Math.PI*4.5, A = .135
  if (t < .24) {
    const x = t/.24
    return ease(x) + .24*A*w*x*x*(x-1)
  }
  const q = t-.24
  return 1 + A*Math.sin(w*q)*Math.exp(-5*q)*(1-ease(q/.76))
}
function pose(cards,p) {
  for (const {fold,a,b,sign,rigid} of cards) {
    const u = clamp((p-a)/(b-a))
    fold.rotation.x = sign*Math.PI/2*(1-(rigid ? ease(u) : rise(u)))
  }
}
```

For live motion use `v += (k*(goal-x)-c*v)*dt` then `x += v*dt`. Begin with k=62 and c=5, switch at upright to k=`(2*pi*4.5)^2` and c=10. Clamp crossing velocity to 3.8 units/s. Sleep when `abs(1-x)<0.002` and `abs(v)<0.024`. For closing try k=10, c=4.5 and downward acceleration 5 until landing. Reflect velocity by 0.25 once, then stop at zero.

## Stage checks

| Symptom | Isolate | Repair |
|---|---|---|
| Dark standing print | Disable key | Raise frontal fill before lifting exposure |
| Tiny bright gaps | Inspect thin side view | Add a folded tab and correct base pivot |
| Shadow crawl | Freeze cards and pan | Snap light-space centre to span/mapSize |
| Empty top on portrait | Draw corner ray hits | Extend page and populate the far strip |
| Slipping boots | Plot foot against route distance | Refit step length to leg reach |
| Resize changes the beat | Log track and stage rectangles | Recompute after layout in one animation frame |

For a daylight proof use key #ffdcb2 at 3, fill #f2dcc2 at 0.8 and hemisphere #fff0da over #b39a78 at 0.42. Start with 2048 shadow samples per axis over 16H. Inspect the smallest cutout before increasing resolution. At 1080p begin with 8 px maximum lens blur and compare with a sharp control.
