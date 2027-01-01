// The colours of the ground. The satellite picture says where the fields, woods and towns lie, but not how they look: its
// brightness and season differ from place to place. So when a battle loads, the picture is simplified once on the graphics
// card into large calm patches, and every patch gets a bright natural colour from the palette of the country.
import * as THREE from 'three';

// from the greenest to the barest patches of a picture: how far along (0 to 1) and which colour
const FIELDS = {
  prokhorovka: [[0, '#5c7338'], [0.28, '#788d45'], [0.5, '#98a254'], [0.68, '#bba952'], [0.84, '#cfa850'], [1, '#a07d52']],
  omaha: [[0, '#577238'], [0.35, '#728c46'], [0.6, '#90a455'], [0.78, '#bbab56'], [0.92, '#d0ae5c'], [1, '#a38054']],
  italy: [[0, '#687a42'], [0.3, '#86934e'], [0.55, '#aaa04f'], [0.8, '#cba758'], [0.94, '#c0a060'], [1, '#aa8557']],
  desert: [[0, '#cb9f5c'], [0.4, '#d9b06b'], [0.8, '#e2bf7e'], [1, '#c89350']],
  bastogne: [[0, '#d9e2ea'], [0.5, '#e6edf3'], [1, '#f1f4f6']],
};
const OTHER = { // under trees, between houses, wet meadow
  prokhorovka: ['#4f6433', '#a08a56', '#7b8d48'], omaha: ['#4b6231', '#9d8c58', '#6f8848'], italy: ['#5e6f3c', '#b0935e', '#88964f'], desert: ['#a89a5c', '#c8aa78', '#a89a5c'], bastogne: ['#b9c6d0', '#d2d8dd', '#c8d3da'],
};
// how far the colours of the fields are drawn towards their middle: the land is one country, not a quilt
const CLOSE = { prokhorovka: 0.64, omaha: 0.64, italy: 0.58, desert: 0.72, bastogne: 0.5 };
const calmed = (P, k) => { const m = P.reduce((a, [, c]) => a.map((v, i) => v + new THREE.Color(c).toArray()[i] / P.length), [0, 0, 0]), to = new THREE.Color(...m); return P.map(([t, c]) => [t, '#' + new THREE.Color(c).lerp(to, k).getHexString()]); };
// the land in other seasons than summer, which the palettes above show: drawn towards a colour, by so much
const TURN = { gold: ['#9c9150', 0.22], bare: ['#8b8059', 0.5], fresh: ['#83a548', 0.24] };
const lin = (h) => { const c = new THREE.Color(h); return [c.r, c.g, c.b]; }, root = (v) => Math.round(Math.sqrt(Math.max(0, Math.min(1, v))) * 255);

// 256 steps: the palette against the share of the land that is greener than this. The picture's own spread is measured first.
const turned = (P, year) => (TURN[year] ? P.map(([t, c]) => [t, '#' + new THREE.Color(c).lerp(new THREE.Color(TURN[year][0]), TURN[year][1]).getHexString()]) : P);
function ramps(img, style, cover, cw, ch, year) {
  const W = 256, H = Math.round(W * img.height / img.width), c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(img, 0, 0, W, H);
  const d = g.getImageData(0, 0, W, H).data, warm = [], light = []; for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const k = cover[Math.floor(y / H * ch) * cw + Math.floor(x / W * cw)]; if (k === 80 || k === 50 || !k) continue; const o = (y * W + x) * 4, s = d[o] + d[o + 1] + d[o + 2] + 1; if (k !== 10) warm.push((d[o] - d[o + 1]) / s); light.push(s / 765); }
  const table = (list, lo, hi) => { list.sort((a, b) => a - b); const out = []; let j = 0; for (let i = 0; i < 256; i++) { const v = lo + (hi - lo) * i / 255; while (j < list.length && list[j] < v) j++; out.push(list.length ? j / list.length : 0.5); } return out; };
  const w = table(warm, -0.25, 0.25), l = table(light, 0, 1), P = turned(calmed(FIELDS[style], CLOSE[style]), year), data = new Uint8Array(256 * 2 * 4);
  for (let i = 0; i < 256; i++) { const t = w[i]; let k = 1; while (k < P.length - 1 && P[k][0] < t) k++; const [a, ca] = P[k - 1], [b, cb] = P[k], f = Math.max(0, Math.min(1, (t - a) / (b - a))), A = lin(ca), B = lin(cb); data.set([0, 1, 2].map((q) => root(A[q] + (B[q] - A[q]) * f)).concat(255), i * 4); data.set([Math.round(l[i] * 255), 0, 0, 255], (256 + i) * 4); }
  const t = new THREE.DataTexture(data, 256, 2); t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; return t;
}
// woods, buildings and wet ground, blurred a little so that no square cells show
function classes(cover, cw, ch) {
  const D = new Uint8Array(cw * ch * 4); for (let y = 0; y < ch; y++) for (let x = 0; x < cw; x++) { const s = [0, 0, 0, 0]; let n = 0; for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const a = x + i, b = y + j; if (a < 0 || b < 0 || a >= cw || b >= ch) continue; n++; const k = cover[b * cw + a]; if (k === 10) s[0]++; else if (k === 50) s[1]++; else if (k === 90) s[2]++; else if (k === 80) s[3]++; } D.set(s.map((v) => v / n * 255), (y * cw + x) * 4); }
  const t = new THREE.DataTexture(D, cw, ch); t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; return t;
}

const COARSE = 2.6; // the picture is simplified at this fraction of its size, so that small patches run together
const VS = 'varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }';
// the calmest of the four quarters round a point (Kuwahara): flat inside a field, sharp at its edge
const CALM = /* glsl */ `varying vec2 vUv; uniform sampler2D uPic; uniform vec2 uPx, uTurn;
void main() { vec4 best = vec4(0.0, 0.0, 0.0, 1e9); for (int q = 0; q < 4; q++) { vec2 side = vec2(q == 0 || q == 3 ? 1.0 : -1.0, q < 2 ? 1.0 : -1.0); vec3 m = vec3(0.0), s = vec3(0.0);  float n = 0.0; for (int j = 0; j < 6; j++) for (int i = 0; i < 6; i++) { if (i * i + j * j > 27) continue; n += 1.0; vec3 c = texture2D(uPic, vUv + (uTurn.x * vec2(float(i), float(j)) * side + uTurn.y * vec2(-float(j), float(i)) * vec2(side.y, side.x)) * uPx).rgb; m += c; s += c * c; } m /= n; s = abs(s / n - m * m); float v = s.r + s.g + s.b; if (v < best.w) best = vec4(m, v); } gl_FragColor = vec4(best.rgb, 1.0); }`;
const COLOUR = /* glsl */ `varying vec2 vUv; uniform sampler2D uPic, uRamp, uKind; uniform vec3 uWood, uTown, uWet; uniform float uDeep, uCrop, uOpen;
uniform vec2 uPx;
vec3 sum(vec2 o) { return texture2D(uPic, vUv + o * uPx).rgb; }
void main() { vec3 p = vec3(0.0); for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) p += texture2D(uPic, vUv + vec2(float(i), float(j)) * uPx).rgb / 9.0; float s = p.r + p.g + p.b + 0.004, w = (p.r - p.g) / s; vec3 c = texture2D(uRamp, vec2(clamp(w * 2.0 + 0.5, 0.002, 0.998), 0.25)).rgb; c *= c;
  float l = texture2D(uRamp, vec2(clamp(s / 3.0, 0.002, 0.998), 0.75)).r; c *= 1.0 + (l - 0.5) * uDeep; float rim = smoothstep(0.09, 0.22, length(sum(vec2(1.6, 0.0)) - sum(vec2(-1.6, 0.0))) + length(sum(vec2(0.0, 1.6)) - sum(vec2(0.0, -1.6)))); vec4 k = texture2D(uKind, vec2(vUv.x, 1.0 - vUv.y));
  c = mix(c, uWood * 1.35, rim * uCrop * 0.24); /* a grassy balk between two fields */ c = mix(c, uWood, smoothstep(0.35, 0.75, k.r) * 0.85); c = mix(c, uTown, smoothstep(0.3, 0.8, k.g) * 0.55); c = mix(c, uWet, smoothstep(0.3, 0.8, k.b) * 0.7); c = mix(c, uWet, smoothstep(0.05, 0.4, k.a)); /* water is laid on later, by water.js */ float open = (1.0 - smoothstep(0.1, 0.5, k.r + k.g + k.b + k.a)) * uOpen; gl_FragColor = vec4(sqrt(clamp(c, 0.0, 1.0)), 0.5 + 0.5 * open); }`;

// Gives back a render target. Its picture holds square roots of the colours, to keep the dark ones fine, and in alpha how open
// the land is (0.5: wood, town or water, 1: fields).
export function paintGround(renderer, L, width) {
  const n = L.near, pic = L.picNear, img = pic.image, W = width, H = Math.round(W * img.height / img.width), scene = new THREE.Scene(), cam = new THREE.Camera(), quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); quad.frustumCulled = false; scene.add(quad);
  const w = Math.round(W / COARSE), h = Math.round(H / COARSE), target = (x, y, o) => new THREE.WebGLRenderTarget(x, y, { depthBuffer: false, ...o }), style = L.snow ? 'bastogne' : L.style === 'bastogne' ? 'omaha' : L.style, was = renderer.getRenderTarget(), tone = renderer.toneMapping; renderer.toneMapping = THREE.NoToneMapping; pic.colorSpace = THREE.NoColorSpace; pic.needsUpdate = true;
  const calm = new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: CALM, depthTest: false, blending: THREE.NoBlending, uniforms: { uPic: { value: pic }, uPx: { value: new THREE.Vector2(1 / w, 1 / h) }, uTurn: { value: new THREE.Vector2(1, 0) } } }), a = target(w, h), b = target(w, h), draw = (m, t) => { quad.material = m; renderer.setRenderTarget(t); renderer.render(scene, cam); };
  const turn = (v) => calm.uniforms.uTurn.value.set(Math.cos(v), Math.sin(v)); draw(calm, a); turn(0.52); calm.uniforms.uPic.value = a.texture; draw(calm, b); turn(1.05); calm.uniforms.uPic.value = b.texture; draw(calm, a); // turned each time, so that no edge lines up with the pixels
  const ramp = ramps(img, style, n.cover, n.cw, n.ch, L.year), kind = classes(n.cover, n.cw, n.ch), [wood, town, wet] = turned(OTHER[style].map((h) => [0, h]), L.year).map(([, h]) => new THREE.Vector3(...lin(h)));
  const col = new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: COLOUR, depthTest: false, blending: THREE.NoBlending, uniforms: { uPic: { value: a.texture }, uRamp: { value: ramp }, uKind: { value: kind }, uWood: { value: wood }, uTown: { value: town }, uWet: { value: wet }, uPx: { value: new THREE.Vector2(1 / w, 1 / h) }, uCrop: { value: style === 'desert' || L.snow ? 0 : 1 }, uOpen: { value: style === 'desert' ? 0 : 1 }, uDeep: { value: L.snow ? 0.12 : style === 'desert' ? 0.05 : 0.1 } } });
  const out = target(W, H, { generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter }); out.texture.anisotropy = 8; draw(col, out);
  renderer.setRenderTarget(was); renderer.toneMapping = tone; for (const o of [a, b, calm, col, ramp, kind, quad.geometry, pic]) o.dispose(); return out;
}
