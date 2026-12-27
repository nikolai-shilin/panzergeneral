// Where the map ends: the land is cut along the outer sides of the outermost hexes, and the cut shows the soil below it, with the
// water of a river or the sea above its bed. Nothing is drawn beyond it but a plain gray ground, see the dome in sky.js.
import * as THREE from 'three';
import { weathered } from './sky.js';

const R = 10 / Math.sqrt(3), LIP = 0.16, STEPS = 8, DEEP = 7;
const next = (x, y) => (y & 1 ? [[1, 0], [1, 1], [0, 1], [-1, 0], [0, -1], [1, -1]] : [[1, 0], [0, 1], [-1, 1], [-1, 0], [-1, -1], [0, -1]]).map(([a, b]) => [x + a, y + b]);

// the outer sides of a board of w by h hexes: [ax, az, bx, bz, nx, nz], with the normal pointing away from the board
export function outline(w, h, center) {
  const out = []; for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) next(x, y).forEach(([a, b], i) => {
    if (a >= 0 && b >= 0 && a < w && b < h) return; const [cx, cz] = center(x, y), q = i * Math.PI / 3, p = (k) => [cx + Math.cos(q + k * Math.PI / 6) * R, cz + Math.sin(q + k * Math.PI / 6) * R]; out.push([...p(-1), ...p(1), Math.cos(q), Math.sin(q)]);
  });
  return out;
}

// a road or railway as far as it runs over the board: the points past the edge go, and it ends right at the cut
export function trimmed(pts, on) {
  const cut = (P) => { let i = 0; while (i < P.length && !on(...P[i])) i++; if (!i || i >= P.length) return P.slice(i); let a = P[i], b = P[i - 1]; for (let k = 0; k < 12; k++) { const m = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; if (on(...m)) a = m; else b = m; } return [a, ...P.slice(i)]; };
  return cut(cut(pts).reverse()).reverse();
}

export function cutEdge(L, w, h, center, { snow = false, dry = false } = {}) {
  const sides = outline(w, h, center), P = [], N = [], T = [], I = [], at = (x, z) => { const bed = L.top(x, z), wet = L.bank ? L.bank.at(x, z) > 0 : false; return L.sea && bed < 0 ? [0, bed] : [bed, wet ? bed - 0.45 : bed]; };
  let low = 1e9; for (const [a, b, c, d] of sides) low = Math.min(low, at(a, b)[1], at(c, d)[1]); low -= DEEP;
  const add = (x, y, z, n, top, bed) => { P.push(x, y, z); N.push(...n); T.push(top, bed); return P.length / 3 - 1; };
  for (const [ax, az, bx, bz, nx, nz] of sides) { // along each side: from the land a small lip outward, then down
    let was; const tx = (bx - ax) / R, tz = (bz - az) / R; for (let i = 0; i <= STEPS; i++) {
      const f = i / STEPS, x = ax + (bx - ax) * f, z = az + (bz - az) * f, [top, bed] = at(x, z), s = (f - 0.5) * 2 * LIP * 0.577, ox = x + nx * LIP + tx * s, oz = z + nz * LIP + tz * s;
      const row = [add(x - nx * 0.05, top + 0.02, z - nz * 0.05, [0, 1, 0], top, bed), add(ox, top - 0.03, oz, [0, 1, 0], top, bed), add(ox, top - 0.03, oz, [nx, 0, nz], top, bed), add(ox, low, oz, [nx, 0, nz], top, bed)];
      if (was) for (const k of [0, 2]) I.push(was[k], row[k], was[k + 1], row[k], row[k + 1], was[k + 1]); was = row;
    }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('level', new THREE.Float32BufferAttribute(T, 2)); g.setIndex(I);
  const m = weathered(new THREE.MeshStandardMaterial({ roughness: 0.95 }), { key: 'edge', uniforms: { uCold: { value: snow ? 1 : 0 }, uSandy: { value: dry ? 1 : 0 } }, vsHead: 'attribute vec2 level; varying vec2 vLevel;', vs: 'vLevel = level;', fsHead: 'varying vec2 vLevel; uniform float uCold, uSandy;',
    fs: /* glsl */ `
    { float down = vLevel.y - vW.y, along = vW.x + vW.z; vec3 n = texture2D(uNoise, vec2(along * 0.06, vW.y * 0.16)).rgb; down += (n.r - 0.5) * 0.5;
      vec3 turf = mix(mix(vec3(0.075, 0.08, 0.03), vec3(0.42, 0.29, 0.15), uSandy), vec3(0.62, 0.68, 0.75), uCold), soil = mix(vec3(0.085, 0.055, 0.032), vec3(0.34, 0.22, 0.11), uSandy), clay = mix(vec3(0.17, 0.115, 0.068), vec3(0.25, 0.155, 0.078), uSandy);
      vec3 c = mix(turf, soil, smoothstep(0.2, 0.32, down)); c = mix(c, clay, smoothstep(1.0, 1.9, down)); c *= 0.75 + 0.5 * n.g;
      c = mix(c, mix(vec3(0.05, 0.11, 0.115), vec3(0.02, 0.05, 0.06), smoothstep(0.0, 1.5, vLevel.x - vW.y)), step(0.05, vLevel.x - vLevel.y) * smoothstep(0.03, -0.03, vLevel.y - vW.y));
      diffuseColor.rgb = c * mix(1.0, 0.25, smoothstep(1.0, ${DEEP.toFixed(1)}, vLevel.y - vW.y)); }` });
  const mesh = new THREE.Mesh(g, m); mesh.receiveShadow = true; return mesh;
}
