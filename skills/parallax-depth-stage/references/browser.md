# Local layer contract

Run from the skill directory. Filenames are local siblings of the manifest. The helper reads files and writes JSON only to stdout.

```sh
python3 scripts/validate_layer_stack.py art/
python3 scripts/validate_layer_stack.py art/stack.json --max-bytes 6291456
```

```json
{"layers":[{"file":"1-sky.webp","z":12},{"file":"2-house.png","z":4},{"file":"10-vines.png","z":2}]}
```

Directory mode assigns N through 1 in natural filename order. Explicit distances must strictly decrease. The first image may have alpha. Subsequent PNGs need alpha or transparency metadata. Lossy WebP needs ALPH and lossless WebP needs its alpha hint. Use the browser to confirm actual coverage. Animated containers belong outside the stack.

For local extraction with an installed model, `rembg i source.png subject.png` gives a starting mask. Paint the missing background separately. No network service participates in playback.

## Browser adapter

Use the JSON output as `config`. For SVG construct `{width,height,layers}` with the same `src`, `zIndex` and `gain` fields. Serve trusted files from the page origin. Set a static composite as the stage background.

```css
.track { height: 260svh; }
.stage { position: sticky; top: 0; height: 100svh; overflow: hidden;
         isolation: isolate; background: center / cover no-repeat; }
.stage > img { position: absolute; inset: 0; width: 100%; height: 100%;
               object-fit: cover; pointer-events: none; transform-origin: center; }
@media (prefers-reduced-motion: reduce) {
  .track { height: auto; }
  .stage { position: relative; }
}
```

```js
async function mount(track, stage, config, baseURL) {
  const {width:w, height:h, layers} = config
  const canvas = document.createElement('canvas')
  canvas.width = w
  canvas.height = h
  const ctx = canvas.getContext('2d', {willReadFrequently:true})
  const nodes = []
  for (const row of layers) {
    const img = new Image()
    img.alt = ''
    img.src = new URL(row.src, baseURL).href
    await img.decode()
    if (img.naturalWidth !== w || img.naturalHeight !== h) throw Error(row.src)
    ctx.clearRect(0,0,w,h)
    ctx.drawImage(img,0,0,w,h)
    const data = ctx.getImageData(0,0,w,h).data
    let low = 255, high = 0
    for (let i=3; i<data.length; i+=4) {
      low = Math.min(low,data[i])
      high = Math.max(high,data[i])
    }
    if (nodes.length ? low === 255 || !high : low !== 255) throw Error(row.src)
    img.style.zIndex = row.zIndex
    nodes.push(img)
  }
  canvas.width = 0
  const reduced = matchMedia('(prefers-reduced-motion: reduce)')
  let frame = 0
  function paint() {
    frame = 0
    const r = track.getBoundingClientRect()
    const W = stage.clientWidth, H = stage.clientHeight
    if (!W || !H) return
    const span = r.height-H
    const still = reduced.matches || span <= 0
    const u = still ? 0 : 2*Math.max(0,Math.min(1,-r.top/span))-1
    const scale = still ? 1 : 1.05+4/W
    nodes.forEach((img,i) => {
      const x = -.025*W*u*layers[i].gain
      img.style.transform = 'translate3d('+x+'px,0,0) scale('+scale+')'
    })
  }
  function schedule() { if (!frame) frame = requestAnimationFrame(paint) }
  stage.append(...nodes)
  paint()
  const observer = new ResizeObserver(schedule)
  observer.observe(track)
  observer.observe(stage)
  addEventListener('scroll',schedule,{passive:true})
  reduced.addEventListener('change',schedule)
  return () => {
    observer.disconnect()
    removeEventListener('scroll',schedule)
    reduced.removeEventListener('change',schedule)
    cancelAnimationFrame(frame)
    nodes.forEach(img => img.remove())
  }
}
```

Pass an absolute directory URL ending in a slash. Keep captions in a separate higher stacking context. For a dolly move of distance D toward the planes, multiply scale by `z/(z-D)`, keeping D below the nearest depth. Multiply again by `(zHero-D)/zHero` to lock the subject. Recompute overscan from the smallest resulting scale.
