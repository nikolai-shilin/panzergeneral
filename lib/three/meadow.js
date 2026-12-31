// What the ground is made of when the camera comes close: a picture of grass, clods, stones and sand that repeats over the land, and grass
// that really stands, always in a circle round the place the camera looks at.
import * as THREE from 'three';
import { weathered } from './sky.js';
import { grass, corn, leaves, THICKEN } from './trees.js';

// red: grass from above; green: broken soil; blue: pebbles; alpha: sand in ripples. Repeats every n points. 128 is the middle, so that it lights and darkens evenly.
export function groundDetail(n = 512) {
  let s = 41; const R = () => ((s = (s * 16807) % 2147483647) / 2147483647), out = new Uint8Array(n * n * 4), G = new Float32Array(n * n), at = (x, y) => ((y % n + n) % n) * n + (x % n + n) % n;
  for (let i = 0, all = n * n / 26; i < all; i++) { // blades, the later ones over the earlier and lighter
    const a = R() * 6.283, l = n * (0.012 + 0.016 * R()), x = R() * n, y = R() * n, v = 0.3 + 0.5 * (i / all) + 0.25 * R(), c = Math.cos(a), d = Math.sin(a), bend = (R() - 0.5) * 0.9; for (let t = 0; t < l; t += 0.7) { const f = t / l, u = Math.floor(x + c * t - d * bend * t * f), w = Math.floor(y + d * t + c * bend * t * f), k = v * (0.65 + 0.45 * f); G[at(u, w)] = k; if (f < 0.6) G[at(u + 1, w)] = k * 0.92; }
  }
  // the distance to the nearest of many points, and which it was: clods and pebbles
  const cells = (m) => { const P = Float32Array.from({ length: m * m * 3 }, R), k = n / m; return (x, y) => { const i = Math.floor(x / k), j = Math.floor(y / k); let a = 9, b = 9, own = 0; for (let q = -1; q <= 1; q++) for (let p = -1; p <= 1; p++) { const o = (((j + q + m) % m) * m + (i + p + m) % m) * 3, d = Math.hypot(i + p + P[o] - x / k, j + q + P[o + 1] - y / k); if (d < a) { b = a; a = d; own = P[o + 2]; } else if (d < b) b = d; } return [a, b, own]; }; }, clod = cells(26), crumb = cells(70), stone = cells(38);
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    const o = y * n + x, [a, b, k] = clod(x, y), [c, , q] = crumb(x, y), [e, f, z] = stone(x, y), wave = Math.sin((x * 2 + 0.03 * n * Math.sin(y / n * 12.566 + 1) + 0.022 * n * Math.sin((y * 3 + x) / n * 6.283)) / n * 6.283 * 7);
    out.set([G[o] * 255, 255 * (0.3 + 0.42 * Math.min(1, (b - a) * 1.7) * (0.7 + 0.5 * k) + 0.25 * (1 - c) * q), 255 * (z > 0.42 ? 0.24 + Math.min(1, (f - e) * 3) * (0.35 + 0.42 * z) : 0.38 + 0.12 * q), 255 * (0.5 + 0.2 * wave + 0.16 * (q - 0.5))], o * 4);
  }
  for (let c = 0; c < 4; c++) { let m = 0; for (let o = c; o < out.length; o += 4) m += out[o]; const add = 128 - m / (n * n); for (let o = c; o < out.length; o += 4) out[o] = Math.max(0, Math.min(255, out[o] + add)); }
  return out;
}
let kept = null;
export function detailTexture() {
  if (kept) return kept; const n = 512, t = kept = new THREE.DataTexture(groundDetail(n), n, n); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 8; t.needsUpdate = true; return t;
}

const BOX = 42, HIGH = 31; // how wide the square is in which grass stands, and from which distance on none is drawn, in map units
// where: (x, z) gives [height, how high grass grows there] or null; for grain also its colour, where in its row it stands and how the row runs
export class Meadow {
  constructor({ picture, at, where, count, tint = null, grain = false }) {
    this.where = where; this.high = grain ? 29 : HIGH; this.home = new Float32Array(count * 2); this.n = count; this.o = new THREE.Object3D(); this.u = { uGround: { value: picture }, uAt2: { value: at }, uMid: { value: new THREE.Vector2(1e6, 0) }, uOwn: { value: new THREE.Color(tint || '#ffffff') }, uKeep: { value: tint || grain ? 1 : 0 }, uTall: { value: 1 } };
    let s = 977; this.r = () => ((s = (s * 16807) % 2147483647) / 2147483647); for (let i = 0; i < count * 2; i++) this.home[i] = this.r() * BOX; this.at = new Float32Array(count * 2).fill(1e9); this.slot = new Int32Array(count).fill(-1); this.own = new Int32Array(count);
    const mat = weathered(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.95, map: leaves(), alphaTest: 0.36, alphaToCoverage: true, side: THREE.DoubleSide }), { key: 'meadow' + grain, uniforms: this.u,
      vsHead: 'uniform sampler2D uGround; uniform vec4 uAt2; uniform vec2 uMid; uniform vec3 uOwn; uniform float uKeep, uTall, uTime;',
      vs: `{ vec2 ip = instanceMatrix[3].xz; float far = distance(ip, uMid) / ${(BOX / 2).toFixed(1)}; ${grain ? 'transformed.y *= uTall * (1.0 - smoothstep(0.6, 0.96, far)); transformed.xz *= step(far, 0.96);' : 'transformed *= uTall * (1.0 - smoothstep(0.62, 0.98, far));'} vec2 g = (ip - uAt2.xy) * uAt2.zw; vec3 c = texture2D(uGround, vec2(g.x, 1.0 - g.y)).rgb; c = mix(c * c, uOwn, uKeep); vColor.rgb *= c * mix(vec3(0.76, 0.82, 0.68), vec3(0.91, 0.94, 0.81), fract(ip.x * 3.7 + ip.y * 5.3)); float k = position.y * position.y * 3.0, ph = ip.x * 0.31 + ip.y * 0.23; transformed.xz += vec2(sin(uTime * 1.7 + ph), cos(uTime * 1.4 + ph * 1.3)) * 0.1 * k; }`,
      fs: THICKEN, norm: 'normal = normalize((viewMatrix * vec4(0.0, 1.0, 0.0, 0.0)).xyz);' });
    this.mesh = new THREE.InstancedMesh(grain ? corn() : grass(), mat, count); if (grain) this.mesh.setColorAt(0, new THREE.Color()); this.mesh.frustumCulled = false; this.mesh.receiveShadow = true; this.mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage); this.mesh.visible = false; this.mesh.count = 0;
  }
  // x, z: what the camera looks at; d: how far it is. Only the tufts that fell behind are set again, in front.
  update(x, z, d) {
    const high = this.high, on = d < high; this.mesh.visible = on; if (!on) return; this.u.uTall.value = Math.min(1, (high - d) / (high * 0.47)); /* seen from higher up it sinks into the field, so that no specks are left */ const u = this.u.uMid.value; if (Math.hypot(u.x - x, u.y - z) < 0.5) return; u.set(x, z); let any = false; const { o, home, at } = this;
    // only what stands is drawn: slot says where in the list of the picture a tuft is, own which tuft a slot holds
    const M = this.mesh.instanceMatrix.array, C = this.mesh.instanceColor?.array, { slot, own } = this;
    for (let i = 0; i < this.n; i++) {
      const a = home[i * 2] + BOX * Math.round((x - home[i * 2]) / BOX), b = home[i * 2 + 1] + BOX * Math.round((z - home[i * 2 + 1]) / BOX); if (a === at[i * 2] && b === at[i * 2 + 1]) continue; at[i * 2] = a; at[i * 2 + 1] = b; any = true;
      const w = this.where(a, b), was = slot[i];
      if (!w) { if (was >= 0) { const last = --this.mesh.count, k = own[last]; if (last !== was) { M.copyWithin(was * 16, last * 16, last * 16 + 16); C?.copyWithin(was * 3, last * 3, last * 3 + 3); own[was] = k; slot[k] = was; } slot[i] = -1; } continue; }
      const n = was >= 0 ? was : this.mesh.count++; slot[i] = n; own[n] = i; const k = w[1] * (w[2] ? 0.92 + 0.16 * ((i * 0.618) % 1) : 0.45 + 0.65 * ((i * 0.618) % 1));
      if (w[2]) { o.position.set(w[3], w[0] - 0.01, w[4]); o.rotation.set(0, w[5] + (i % 2) * Math.PI, 0); this.mesh.setColorAt(n, w[2]); } else { o.position.set(a, w[0] - 0.01, b); o.rotation.set(0, i * 2.4, 0); } o.scale.set(k * 1.25, k, k * 1.25); o.updateMatrix(); this.mesh.setMatrixAt(n, o.matrix);
    }
    if (any) { this.mesh.instanceMatrix.needsUpdate = true; if (this.mesh.instanceColor) this.mesh.instanceColor.needsUpdate = true; }
  }
}
