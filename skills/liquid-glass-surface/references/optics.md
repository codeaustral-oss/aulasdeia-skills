# Optical implementation

## Fragment kernel for GLSL ES 3.00

Bind an upright framebuffer texture with bottom-left UV origin.
All size uniforms except bufferSize are CSS pixels. Supply linear scene values.
Use premultiplied blending with ONE and ONE_MINUS_SRC_ALPHA.

```glsl
#version 300 es
precision highp float;
uniform sampler2D scene;
uniform vec2 bufferSize, viewport, center, halfSize, contact;
uniform float radius, held, phase;
out vec4 frag;
float box(vec2 p, float r) {
    vec2 q = abs(p) - halfSize + r;
    return length(max(q,0.0)) + min(max(q.x,q.y),0.0) - r;
}
vec3 readScene(vec2 p) {
    vec2 uv = p / viewport;
    return textureLod(scene, vec2(uv.x,1.0-uv.y),0.0).rgb;
}
void main() {
    vec2 xy = gl_FragCoord.xy / bufferSize;
    vec2 px = vec2(xy.x,1.0-xy.y) * viewport;
    vec2 p = px - center;
    float small = min(halfSize.x,halfSize.y);
    float r = clamp(radius,0.0,small);
    float d = box(p,r);
    float aa = max(fwidth(d),0.001);
    float coverage = 1.0-smoothstep(-aa*0.5,aa*0.5,d);
    if (coverage <= 0.0) discard;
    vec2 e = vec2(0.25,0);
    vec2 g = vec2(box(p+e.xy,r)-box(p-e.xy,r),
                  box(p+e.yx,r)-box(p-e.yx,r));
    g /= max(length(g),0.0001);
    float lip = smoothstep(-min(8.0,0.4*small),0.0,d);
    float a = 0.85*lip;
    vec3 n = normalize(vec3(g*sin(a),cos(a)));
    vec2 v = p-contact;
    float dist = length(v);
    float dent = held*exp(-dot(v,v)/(2.0*14.0*14.0));
    vec3 ray = refract(vec3(0,0,-1),n,1.0/1.46);
    vec2 bend = (12.0-3.6*dent)*ray.xy/max(0.15,-ray.z);
    float t = clamp(phase,0.0,1.0);
    float reach = length(halfSize+abs(contact));
    float z = (dist-(reach+18.0)*(2.0*t-t*t))/9.0;
    float wake = (z+1.4)/1.7;
    float envelope = smoothstep(0.0,0.06,t)*(1.0-smoothstep(0.65,1.0,t));
    float crest = exp(-z*z)*envelope;
    float wave = crest-0.42*exp(-wake*wake)*envelope;
    vec3 through = readScene(px+bend+2.0*wave*v/max(dist,0.001));
    float f0 = (1.46-1.0)/(1.46+1.0);
    float f = f0*f0+(1.0-f0*f0)*pow(max(0.0,1.0-n.z),5.0);
    vec3 color = mix(through,readScene(px+6.0*g),lip*f);
    color += lip*(0.07+0.12*crest)*max(dot(g,vec2(-0.6,-0.8)),0.0);
    frag = vec4(color*coverage,coverage);
}
```

Supply positive half extents. Contact is relative to the center in CSS pixels.
Set phase to 1 when idle. The kernel assumes an axis-aligned panel.
For rotation map p into local space and rotate bend, wave direction and g back before sampling.
At high minification use filtered mip levels with explicit gradients computed before discard.

## CSS fallback

```css
.lens { background: #f6f7fa; color: #151b26; border: 1px solid #606876; }
.lens:focus-visible { outline: 2px solid #1648ad; outline-offset: 3px; }
@supports (backdrop-filter: blur(8px)) {
  .lens[data-translucent="true"] {
    background: rgb(246 247 250 / 94%);
    backdrop-filter: blur(8px);
  }
}
@media (prefers-reduced-transparency: reduce), (forced-colors: active) {
  .lens[data-translucent="true"] { background: Canvas; color: CanvasText; backdrop-filter: none; }
}
```

| Symptom | Probe | Repair |
|---|---|---|
| Double edge | compare at fractional zoom | use actual buffer ratio |
| Reflection moves backward | label top and bottom of source | fix one UV flip |
| Dark fringe | inspect alpha on white | match blending and premultiplication |
| Trail on reverse | log frame and pose IDs | present matching pairs |
| Flat corner streak | sample near UV 0 | increase scene overscan |
