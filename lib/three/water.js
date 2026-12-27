// Water: one calm surface for rivers, lakes, floods and the sea. Where it lies on land is worked out once, when a battle loads, as a
// picture of the distance to the bank. The ground (land.js) and the sea (sea.js) colour themselves with the same few lines below.
import * as THREE from 'three';

export const RIVER = 1.5; // half the width of a river
const { smoothstep } = THREE.MathUtils, wave = (t) => Math.sin(t) * 0.6 + Math.sin(t * 2.3 + 1) * 0.4;

// Rivers as they are mapped come in pieces that stop short of each other, of lakes and of the sea: lead the loose ends on to the next
// water. A piece that touches nothing is left out if it is short. wet(x, z): is there a lake or the sea; inside(x, z): is it on the map; sea(x, z): only the sea,
// which a river that has come near it always reaches, whatever small water it meets first.
export function joinRivers(lines, wet, inside, sea = () => false) {
  const L = lines.filter((l) => l.length > 1).map((l) => l.map(([x, z]) => [x, z])), out = [];
  L.forEach((l, n) => {
    let long = 0, held = 0; for (let i = 1; i < l.length; i++) long += Math.hypot(l[i][0] - l[i - 1][0], l[i][1] - l[i - 1][1]); const open = [false, false];
    for (const e of [0, 1]) {
      const [x, z] = e ? l[l.length - 1] : l[0]; if (!inside(x, z) || sea(x, z)) { held++; continue; }
      const reach = (is, far) => { for (let r = 2; r < far; r += 1.5) for (let k = 0; k < 24; k++) { const a = Math.cos(k * 0.2618), b = Math.sin(k * 0.2618); if (is(x + a * r, z + b * r)) return [x + a * (r + 7), z + b * (r + 7)]; } return null; };
      let best = reach(sea, 16), d = 12; if (!best && wet(x, z)) { held++; continue; }
      if (!best) L.forEach((m, k) => { if (k !== n) for (const [a, b] of m) { const q = Math.hypot(a - x, b - z); if (q < d) { d = q; best = [a, b]; } } });
      best ||= reach(wet, 34);
      if (best) { held++; if (e) l.push(best); else l.unshift(best); } else open[e] = true;
    }
    if (held || long > 25) out.push(Object.assign(l, { open }));
  }); return out;
}

// The distance to the bank, in map units: above 0 in the water, up to 6 either way. still(x, z), 0 to 1: how surely a place is under a lake (null: there are none).
// rivers: [[x, y, z]...] with open, whether each end is a spring. Second channel: how near the middle of a river, where it covers a road.
const PER = 2; // cells to a unit
export function bankMap(n, still, rivers) {
  const w = Math.round(n.w * PER), h = Math.round(n.h * PER), lake = new Float32Array(w * h), run = new Float32Array(w * h).fill(-6), X = (i) => n.x0 + (i + 0.5) / w * n.w, Z = (j) => n.z0 + (j + 0.5) / h * n.h; let any = false;
  const soft = (a, times) => { const b = new Float32Array(a.length); for (let t = 0; t < times; t++) { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const o = j * w + i; b[o] = (a[i ? o - 1 : o] + 2 * a[o] + a[i < w - 1 ? o + 1 : o]) / 4; } for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const o = j * w + i; a[o] = (b[j ? o - w : o] + 2 * b[o] + b[j < h - 1 ? o + w : o]) / 4; } } return a; };
  if (still) for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const v = still(X(i), Z(j)); lake[j * w + i] = v; if (v > 0.5) any = true; }
  if (any) { // steps to the nearest cell on the other side, straight and slanting, swept down and up again
    soft(lake, 6); const far = 6 * PER, D = [1, -1].map((s) => { const d = new Float32Array(w * h); for (let o = 0; o < d.length; o++) d[o] = (lake[o] - 0.5) * s > 0 ? 99 : 0; for (const [a, z, q] of [[0, d.length, 1], [d.length - 1, -1, -1]]) for (let o = a; o !== z; o += q) { if (!d[o]) continue; const i = o % w, j = (o / w) | 0, up = q > 0 ? j > 0 : j < h - 1, back = q > 0 ? i > 0 : i < w - 1, on = q > 0 ? i < w - 1 : i > 0; if (back) d[o] = Math.min(d[o], d[o - q] + 1); if (up) { d[o] = Math.min(d[o], d[o - q * w] + 1); if (back) d[o] = Math.min(d[o], d[o - q * w - q] + 1.41); if (on) d[o] = Math.min(d[o], d[o - q * w + q] + 1.41); } } return d; });
    for (let o = 0; o < lake.length; o++) lake[o] = (Math.min(far, D[0][o]) - Math.min(far, D[1][o])) / PER; soft(lake, 3);
  } else lake.fill(-6);
  rivers.forEach((r, k) => { let s = 0; for (let i = 1; i < r.length; i++) { const [a, , b] = r[i - 1], [c, , d] = r[i], l = Math.hypot(c - a, d - b); for (let t = 0; t < l; t += 0.8) { const x = a + (c - a) * t / l, z = b + (d - b) * t / l, R = 6.5; s += 0.8;
    const spring = Math.min(r.open?.[0] ? i : 99, r.open?.[1] ? r.length - i : 99), half = RIVER * (0.95 + 0.17 * wave(s * 0.09 + k * 5)) * Math.min(1, 0.2 + spring / 16), u = Math.round((x - n.x0) * PER), v = Math.round((z - n.z0) * PER), q = Math.ceil(R * PER);
    for (let j = Math.max(0, v - q); j <= Math.min(h - 1, v + q); j++) for (let e = Math.max(0, u - q); e <= Math.min(w - 1, u + q); e++) { const o = j * w + e, a = X(e) - x, b = Z(j) - z, f = half - Math.sqrt(a * a + b * b); if (f > run[o]) run[o] = f; } } } });
  const V = new Float32Array(w * h), D = new Uint8Array(w * h * 4); for (let o = 0; o < V.length; o++) { const a = lake[o], b = run[o], k = Math.max(0, 1 - Math.abs(a - b) / 1.6); V[o] = Math.max(a, b) + k * k * 0.4; } // rounded where a river runs into a lake
  if (rivers.length) soft(V, 2); for (let o = 0; o < V.length; o++) { D[o * 4] = Math.max(0, Math.min(255, 128 + V[o] * 20)); D[o * 4 + 1] = smoothstep(run[o], -0.6, 0.2) * 255; }
  const texture = new THREE.DataTexture(D, w, h); texture.magFilter = texture.minFilter = THREE.LinearFilter; texture.needsUpdate = true;
  return { texture, at: (x, z) => { const i = Math.floor((x - n.x0) * PER), j = Math.floor((z - n.z0) * PER); return i < 0 || j < 0 || i >= w || j >= h ? -6 : V[j * w + i]; } };
}

// ---- what it looks like. Needs uNoise and uTime. The body of the water is lit like the land, shadows and all; the sky is laid on it after.
export const WATER_GLSL = /* glsl */ `
uniform vec3 uHorizon, uZenith, uSunDir, uSunCol; uniform float uGrey;
float gust(vec2 p) { return smoothstep(0.32, 0.7, texture2D(uNoise, p * vec2(0.0042, 0.007) + uTime * 0.0011).a); } // where the wind touches it
vec3 waterUp(vec2 p, float k) { k *= 1.0 - 0.7 * smoothstep(25.0, 130.0, distance(p, cameraPosition.xz)); vec3 to = cameraPosition - vec3(p.x, 0.0, p.y); k *= 0.22 + 0.78 * smoothstep(0.15, 0.9, to.y / length(to)); /* seen along the water, the ripples hide one another */ vec2 a = texture2D(uNoise, p * 0.085 + uTime * vec2(0.010, 0.006)).rg, b = texture2D(uNoise, p.yx * 0.31 - uTime * vec2(0.013, 0.009)).gb, c = texture2D(uNoise, p * vec2(0.9, 0.62) + uTime * vec2(0.03, -0.021)).rb; return normalize(vec3((a * 0.7 + b * 0.8 + c * 0.6 - 1.05) * k, 1.0).xzy); }
// d: how far from the bank; cold: winter
vec3 waterBody(float d, float cold) { // brown over the bed along the bank, then the dull green of deep fresh water
  vec3 c = mix(vec3(0.16, 0.145, 0.075), vec3(0.075, 0.118, 0.066), 1.0 - exp(-d * 2.6)); c = mix(c, vec3(0.026, 0.082, 0.066), 1.0 - exp(-d * 0.8)); return mix(c, vec3(0.04, 0.06, 0.07) + 0.04 * exp(-d * 2.0), cold);
}
vec3 waterSky(vec3 lit, vec3 p, vec3 n, float g, float shade) { // the sky in the water, with its clouds, and the sun where the ripples catch it
  vec3 v = normalize(cameraPosition - p), r = reflect(-v, n); r.y = abs(r.y); float F = 0.03 + 0.97 * pow(1.0 - max(dot(n, v), 0.0), 5.0);
  vec3 sky = mix(uHorizon, uZenith, 1.0 - exp(-r.y * 2.2)); sky = mix(sky, vec3(dot(sky, vec3(0.3, 0.6, 0.1))), 0.2) * vec3(0.92, 1.03, 0.96);
  vec3 r2 = reflect(-v, normalize(mix(vec3(0.0, 1.0, 0.0), n, 0.18))); sky = mix(sky, uHorizon, 0.6 * cloudAt(p.xz * 0.6 + r2.xz / (abs(r2.y) + 0.2) * 190.0)); vec3 c = mix(lit, sky, min(0.72, F * (1.1 + 0.7 * g) + 0.02 + 0.06 * g));
  float s = max(dot(r, uSunDir), 0.0); return c + uSunCol * (pow(s, 260.0) * 2.2 + pow(s, 28.0) * 0.07) * (1.0 - uGrey) * shade;
}
vec3 iceBody(vec2 p) { float a = texture2D(uNoise, p * 0.011).a, b = texture2D(uNoise, p * 0.05).r; return mix(vec3(0.44, 0.54, 0.62), vec3(0.72, 0.78, 0.83), smoothstep(0.36, 0.62, a * 0.7 + b * 0.3)); }
`;
