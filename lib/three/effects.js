// Fire, smoke, dust, thrown earth, tracers and falling bombs. Particles live on the graphics card: each is written once, with where
// and when it starts, and the shader works out the rest. Colours are premultiplied, so that flame adds light and smoke covers what
// is behind it. A fireball is hot in the middle and cools from the edge inwards, until only its soot is left.
import * as THREE from 'three';
import { AIR } from './sky.js';

// time: start, life, drag, kind (a puff's fraction makes it thinner); size: from, to, rise; col: rgb and how much of it is fire
const N = 7200, STRIDE = { aPos: 3, aVel: 3, aTime: 4, aSize: 3, aCol: 4 };
export const PUFF = 0, THIN = 0.3, FLAME = 1, CLOD = 2, SPARK = 3, FLARE = 4;
export class Effects {
  constructor(scene, land, { phone = false } = {}) {
    this.land = land; this.i = 0; this.now = 0; this.jolt = 0; this.tr = []; this.fly = []; this.few = phone ? 0.6 : 1; const g = new THREE.BufferGeometry(); this.a = {};
    for (const [k, n] of Object.entries(STRIDE)) { const b = new THREE.BufferAttribute(new Float32Array(N * n), n); b.setUsage(THREE.DynamicDrawUsage); g.setAttribute(k, b); this.a[k] = b; } g.setAttribute('position', this.a.aPos); for (let i = 0; i < N; i++) this.a.aTime.setXYZW(i, -99, 1, 1, 0);
    this.u = { uNow: { value: 0 }, uPx: { value: 800 }, uNoise: AIR.uNoise, uSunCol: AIR.uSunCol, uHorizon: AIR.uHorizon, uSunDir: AIR.uSunDir, uWind: { value: new THREE.Vector2(0.5, 0.2) } };
    this.m = new THREE.ShaderMaterial({ uniforms: this.u, transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
      vertexShader: /* glsl */ `attribute vec3 aPos, aVel, aSize; attribute vec4 aTime, aCol; uniform float uNow, uPx; uniform vec2 uWind; uniform vec3 uSunDir; varying vec4 vC; varying float vQ, vS, vK, vT, vLow, vUp; varying vec3 vL;
      void main() { float t = uNow - aTime.x, q = t / aTime.y; vQ = q; vT = t; vC = aCol; vK = aTime.w; vS = fract(aTime.x * 7.13 + aPos.x * 3.1 + aVel.x * 1.7); if (q < 0.0 || q > 1.0) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); gl_PointSize = 0.0; return; }
        float d = (1.0 - exp(-aTime.z * t)) / aTime.z; vec3 p = aPos + aVel * d; p.y += aSize.z * t * (aSize.z < 0.0 ? t : 1.0); if (vK < 0.5) p.xz += uWind * max(aSize.z, 0.0) * t * 0.8; if (vK > 1.5 && vK < 2.5) p.y = max(p.y, aPos.y - 0.45); // a clod lies where it falls
        vec4 v = viewMatrix * vec4(p, 1.0); vL = normalize((viewMatrix * vec4(uSunDir, 0.0)).xyz); gl_Position = projectionMatrix * v; gl_PointSize = min(900.0, max(vK > 1.5 ? 1.5 : 0.0, uPx * mix(aSize.x, aSize.y, vK > 3.5 ? q : sqrt(q)) / -v.z)); vUp = gl_PointSize * -v.z / uPx; vLow = (p.y - aPos.y + 0.75) / vUp; vUp = length(vec2(viewMatrix[1][0], viewMatrix[1][1])); }`, // vLow: how high its middle is over the ground, in its own size
      fragmentShader: /* glsl */ `uniform sampler2D uNoise; uniform vec3 uSunCol, uHorizon; varying vec4 vC; varying float vQ, vS, vK, vT, vLow, vUp; varying vec3 vL;
      vec3 glow(float t) { return vec3(smoothstep(0.0, 0.55, t) * 1.5, smoothstep(0.12, 1.2, t) * 0.74, smoothstep(0.7, 1.5, t) * 0.3 + smoothstep(0.0, 0.5, t) * 0.012); } // from a dull red through orange to yellow; only the first flash is white
      float swirl(vec2 p, float t) { vec2 w = texture2D(uNoise, p * 1.3 + vec2(0.17, t * 0.05)).rg - 0.5; p += w * 0.055; float a = texture2D(uNoise, p).r, b = texture2D(uNoise, p * 2.7 + 0.3 - w * 0.03).g, c = texture2D(uNoise, p * 6.9 + 0.7).r; return a * 0.56 + (1.0 - abs(2.0 * b - 1.0)) * 0.26 + c * 0.18; } // rolled over on itself, like a head of cauliflower
      float puffs(vec2 p) { return texture2D(uNoise, p).r * 0.7 + texture2D(uNoise, p * 2.6 + 0.3).g * 0.3; }
      void main() { vec3 sun = mix(uSunCol, vec3(dot(uSunCol, vec3(0.3, 0.59, 0.11))), 0.6); vec2 p = gl_PointCoord - 0.5; float r = length(p) * 2.0; vec4 o;
        if (vK > 3.5) { // the flash itself, with a few uneven rays
          float a = atan(p.y, p.x), ray = 0.55 + 0.45 * sin(a * 5.0 + vS * 40.0) * sin(a * 3.0 + vS * 17.0), k = pow(max(0.0, 1.0 - r), 4.0) * 1.7 + pow(max(0.0, 1.0 - r / ray), 2.2) * 0.45; k *= 1.0 - vQ; if (k < 0.004) discard; o = vec4(vec3(3.2, 2.1, 1.0) * k, 0.0);
        } else if (vK > 2.5) { float k = max(0.0, 1.0 - r); o = vec4(mix(vec3(3.2, 1.0, 0.18), vec3(3.4, 2.5, 1.3), k) * k * (1.0 - vQ * vQ), 0.0);
        } else if (vK > 1.5) { // a lump of earth or a piece of plate, turning over
          float a = vS * 6.28 + vQ * (vS - 0.5) * 34.0; vec2 e = mat2(cos(a), -sin(a), sin(a), cos(a)) * p; float s = max(abs(e.x) * (1.4 + vS), abs(e.y) * 2.3 + abs(e.x) * 0.5); if (s > 0.62) discard; float lit = 0.5 + 0.5 * dot(normalize(vec3(p.x, -p.y, 0.35)), vL); float a2 = 1.0 - smoothstep(0.85, 1.0, vQ);
          vec3 c = vC.rgb * (uSunCol * lit * 0.9 + uHorizon * 0.35); c = mix(c, glow(0.4) * 0.7, vC.a * (1.0 - smoothstep(0.1, 0.7, vQ))); o = vec4(c * a2, a2);
        } else if (vK > 0.5) { // a tongue of flame: wide at the foot, licking upwards, with holes in it
          float y = 0.5 - p.y, up = vT * 0.95; vec2 q = vec2(p.x + (puffs(vec2(vS + p.x * 0.16, p.y * 0.2 + up * 0.3)) - 0.5) * (0.12 + 0.75 * y), p.y); float w = 0.3 * pow(max(0.0, 1.0 - y), 0.8) * smoothstep(-0.04, 0.16, y) + 0.015, body = 1.0 - smoothstep(0.1, 1.0, abs(q.x) / w);
          float n = puffs(vec2(vS * 3.0 + q.x * 0.42, q.y * 0.17 + up * 0.42)), f = puffs(vec2(vS * 5.0 + q.x * 1.1, q.y * 0.4 + up * 0.9)), t = body * (1.0 - y * 0.62) + (n - 0.56) * 2.1 + (f - 0.5) * 0.8; t *= (1.0 - smoothstep(0.55, 0.98, y + (n - 0.5) * 0.5)) * (1.0 - smoothstep(0.3, 0.47, abs(p.x))) * smoothstep(0.0, 0.1, y);
          t *= 0.9 * smoothstep(0.0, 0.15, vQ) * (1.0 - smoothstep(0.45, 1.0, vQ)); if (t < 0.05) discard; o = vec4(glow(t * 0.95) * smoothstep(0.04, 0.4, t) * 0.92, smoothstep(0.12, 0.8, t) * 0.62); // thin at the edges: what is behind it shows through
        } else {
          if (r > 1.0) discard; float rim = 1.0 - smoothstep(0.7, 1.0, r); vec2 e = p * 0.1 + vS + vec2(0.0, vQ * 0.02); float n = swirl(e, vT), fine = puffs(e * 3.4 + 0.4), nx = swirl(e + vec2(0.007, 0.0), vT) - n, ny = swirl(e + vec2(0.0, 0.007), vT) - n;
          float body = smoothstep(1.0, 0.2, r + (n - 0.5) * (1.5 + 0.5 * vQ) + (fine - 0.5) * (0.5 + 0.4 * vQ) + vQ * 0.06) * rim, a = body * (1.0 - smoothstep(0.35, 1.0, vQ)) * smoothstep(0.0, mix(0.1, 0.04, step(0.01, vC.a)), vQ + 0.015) * (1.0 - vK * 1.7); // it thins out in holes and shreds
          a *= smoothstep(0.0, 0.16, vLow + (0.5 - gl_PointCoord.y) * vUp + (n - 0.5) * 0.12); if (a < 0.004) discard; // no straight cut where it meets the ground
          vec3 nn = normalize(vec3(p.x * 2.0 - nx * 4.0, -p.y * 2.0 + ny * 4.0, sqrt(max(0.08, 1.0 - r * r)))); float lit = 0.5 + 0.5 * dot(nn, vL); // each billow is lit from the sun's side
          vec3 smoke = vC.rgb * (sun * (0.2 + 0.5 * lit) + uHorizon * (0.36 + 0.14 * nn.y)) * (0.52 + 0.2 * fine);
          float heat = vC.a * (0.42 + 0.4 * body + (n - 0.5) * 3.4 + (fine - 0.5) * 1.6) * (0.62 + 0.5 * lit) * (1.0 - smoothstep(0.0, 0.62, max(vQ, vT) + (0.5 - n) * 0.5)), hot = smoothstep(0.08, 0.5, heat);
          a *= 0.86; o = vec4(mix(smoke, glow(min(heat, 1.0)), hot) * a, a * (1.0 - hot * 0.08));
        }
        gl_FragColor = o;
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }` });
    this.points = new THREE.Points(g, this.m); this.points.frustumCulled = false; this.points.renderOrder = 6; scene.add(this.points); this.scene = scene;
    // tracers, rockets and bombs in the air, each kind one instanced mesh
    this.tm = new THREE.MeshBasicMaterial({ color: new THREE.Color(4, 2.4, 0.9), fog: false }); this.tg = new THREE.BoxGeometry(1, 0.05, 0.05); this.beams = new THREE.InstancedMesh(this.tg, this.tm, 220);
    this.bm = new THREE.MeshStandardMaterial({ color: '#3c403a', roughness: 0.7 }); this.bg = new THREE.CapsuleGeometry(0.13, 0.42, 3, 8).rotateZ(Math.PI / 2); this.bombs = new THREE.InstancedMesh(this.bg, this.bm, 60);
    for (const m of [this.beams, this.bombs]) { m.count = 0; m.frustumCulled = false; m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); scene.add(m); } this.beams.renderOrder = 5;
    this.light = new THREE.PointLight('#ffb35c', 0, 34, 1.5); scene.add(this.light); this.o = new THREE.Object3D();
  }
  spawn(p, v, life, drag, s0, s1, rise, col, hot = 0, delay = 0, kind = PUFF) {
    const i = this.i++ % N, a = this.a; c.set(col); a.aPos.setXYZ(i, p.x, p.y, p.z); a.aVel.setXYZ(i, v[0], v[1], v[2]); a.aTime.setXYZW(i, this.now + delay, life, drag, kind); a.aSize.setXYZ(i, s0, s1, rise); a.aCol.setXYZW(i, c.r, c.g, c.b, hot);
    for (const k in a) a[k].needsUpdate = true;
  }
  times(n, f) { n = Math.max(1, Math.round(n * this.few)); for (let i = 0; i < n; i++) f(i, n); }
  // a gun: a star of light at the muzzle, a jet of burning gas along the barrel, then grey smoke that hangs and drifts
  flash(p, dir, big = 1) {
    const at2 = (l, y = 0) => ({ x: p.x + dir[0] * l, y: p.y + y, z: p.z + dir[1] * l }); this.spawn(at2(0.3 * big), [dir[0] * 4, 0, dir[1] * 4], 0.08, 4, 1.7 * big, 2.7 * big, 0, '#fff', 1, 0, FLARE); this.glow(p, 15 * big);
    this.times(5, (i) => this.spawn(at2(0.25 * big * i), [dir[0] * (9 + i * 5), 0.2, dir[1] * (9 + i * 5)], 0.13 + rnd() * 0.08, 7, 0.45 * big, (1.0 + i * 0.12) * big, 0, '#575450', 1.25));
    this.times(5 + 3 * big, () => { const f = 3 + rnd() * 9; this.spawn(at2(0.4 * big), [(dir[0] * f + j(2.4)) * big ** 0.6, 0.4 + rnd() * 1.4 * big, (dir[1] * f + j(2.4)) * big ** 0.6], 1.2 + rnd() * 1.3, 3.2, 0.5 * big, (2.0 + rnd()) * big, 0.32, '#c3c3c1', 0, 0, 0.2); });
  }
  // a rifle or machine gun: hardly more than a spark, and a wisp
  pop(p, dir, big = 1) { this.spawn(p, [dir[0] * 2, 0, dir[1] * 2], 0.06, 3, 0.75 * big, 1.05 * big, 0, '#fff', 1, 0, FLARE); if (rnd() < 0.5) this.spawn(p, [dir[0] * 1.6 + j(0.4), 0.3, dir[1] * 1.6 + j(0.4)], 0.7 + rnd() * 0.5, 2.5, 0.12, 0.6 * big, 0.2, '#c4c0b6', 0, 0.02); }
  glow(p, k) { this.light.position.copy(p).y += 1.2; this.light.intensity = Math.max(this.light.intensity, k * 12); }
  tracer(a, b, ms, delay = 0) { if (this.tr.length < 220) this.tr.push({ a: a.clone(), b: b.clone(), t: this.now + delay, d: ms / 1000 }); }
  // something thrown in an arc from a to b: a rocket on its motor, or a bomb. top: how far the arc rises above the straight line
  throw(a, b, { d = 1, top = 0, delay = 0, rocket = false, size = 1, done } = {}) { if (this.fly.length < 60) this.fly.push({ a: a.clone(), b: b.clone(), t: this.now + delay, d, top, rocket, size, done, was: a.clone(), at: new THREE.Vector3() }); else done?.(); }
  // the blast of a gun lifts the dust in front of it and to both sides
  kickUp(p, dir, y, snow, wet, big = 1) { if (wet) return; for (const [f, s] of [[2.2, 0], [1.4, 0.5], [1.4, -0.5], [0.6, 1.6], [0.6, -1.6], [-0.3, 0.9], [-0.3, -0.9]]) if (rnd() < this.few + 0.2) this.spawn({ x: p.x + dir[0] * 0.5, y: y + 0.15, z: p.z + dir[1] * 0.5 }, [dir[0] * f * 2.4 - dir[1] * s * 2.4, 0.3 + rnd() * 0.3, dir[1] * f * 2.4 + dir[0] * s * 2.4], 1.3 + rnd() * 0.9, 2.6, 0.5 * big, 2.5 * big, 0.18, snow ? '#e6eaee' : '#b0a283', 0, 0, 0.15); }
  // a shot that strikes armour: it glances off into the air, or goes in
  spark(p) { this.glow(p, 6); this.spawn(p, [0, 0, 0], 0.1, 3, 1.0, 2.1, 0, '#fff', 1, 0, FLARE); this.times(12, () => this.spawn(p, [j(13), 1 + rnd() * 7, j(13)], 0.25 + rnd() * 0.4, 1.6, 0.13, 0.04, -7, '#fff', 1, 0, SPARK)); }
  bounce(p, dir) { this.spark(p); const k = j(1.6); this.tracer(p, new THREE.Vector3(p.x + (dir[0] - dir[1] * k) * 15, p.y + 7 + rnd() * 7, p.z + (dir[1] + dir[0] * k) * 15), 330); this.times(3, () => this.spawn(p, [j(2), 0.6 + rnd(), j(2)], 0.8, 2.4, 0.2, 1.1, 0.3, '#9a9184')); }
  pierce(p) { this.spark(p); this.spawn(p, [0, 0.6, 0], 0.32, 3, 0.7, 1.9, 0.5, '#4a3a2c', 1.3); this.times(6, (i) => this.spawn(at(p, 0.3, 0.3), [j(1.4), 0.9 + rnd() * 1.4, j(1.4)], 1.4 + rnd() * 1.4, 1.5, 0.4, 2.3, 0.8, '#2a2623', i < 2 ? 0.9 : 0)); }
  smoke(p, snow) { this.times(14, (i) => this.spawn(at(p, 1.8, 0.3), [j(1.8), 0.4, j(1.8)], 3 + rnd() * 2, 1.4, 1, 4.6, 0.3, snow ? '#e4e8ec' : '#bdbab2', 0, i * 0.05)); }
  dirt(p, y = 0.4) { this.spawn({ x: p.x, y: p.y - 0.4, z: p.z }, [j(0.6), 1.3 + rnd(), j(0.6)], 0.6 + rnd() * 0.4, 3, 0.15, 0.9, 0.05, '#8d7a58'); if (rnd() < 0.6) this.spawn({ x: p.x, y: p.y - 0.4, z: p.z }, [j(2), 3 + rnd() * 2, j(2)], 0.8, 1, 0.1, 0.1, -6, '#4e3d29', 0, 0, CLOD); } // a bullet in the ground
  // a shell or a bomb: a white flash, a ball of fire that is gone in half a second, a fountain of earth, dust running out along the
  // ground, and smoke that climbs and leans with the wind
  blast(p, r = 1, { water = false, snow = false, air = false, fire = 0.5 } = {}) {
    if (air) { this.spawn(p, [0, 0, 0], 0.1, 1, r * 2, r * 4, 0, '#fff', 1, 0, FLARE); this.times(3, () => this.spawn(p, [j(3), j(3), j(3)], 0.4, 3, r * 0.6, r * 1.8, 0, '#3a3632', 1.2)); this.times(9, () => this.spawn(p, [j(4.4), j(4.4), j(4.4)], 2.6 + rnd() * 1.8, 2.6, r * 0.6, r * (2.4 + rnd()), 0.12, '#34312e', 0)); return; }
    this.glow(p, 28 * r); this.jolt = Math.max(this.jolt, 0.16 * r); this.spawn({ x: p.x, y: p.y + 0.3, z: p.z }, [0, 0, 0], 0.1, 1, 2.8 * r, 4.8 * r, 0, '#fff', 1, 0, FLARE);
    if (water) { // a tall column, white at the top, and a ring of spray
      this.times(16, (i) => this.spawn(at(p, 0.5 * r, 0.2), [j(1.1), (6 + i * 0.9) * r ** 0.5, j(1.1)], 1.5 + rnd() * 0.7, 1.5, 0.6 * r, 2.0 * r, -3.6, '#e4edf0')); this.times(12, () => { const a = rnd() * 6.28; this.spawn(p, [Math.cos(a) * 5 * r, 1.4, Math.sin(a) * 5 * r], 1.2, 2, 0.5 * r, 1.9 * r, -1.2, '#eef4f5'); }); this.times(6, () => this.spawn(at(p, r, 0.8), [j(1.4), 2.4, j(1.4)], 2.6, 1.4, r, 3.2 * r, 0.1, '#cfd9dd', 0, 0.2)); return; }
    const soil = snow ? ['#d5dade', '#4a4038', '#3d342c'] : ['#5a4930', '#42341f', '#6b5a3d'];
    this.times(9, (i, n) => { // the fountain: earth thrown out in jets, thick at the foot and thin at the point, falling back as it slows
      const a = (i + rnd()) / n * 6.28, out = i % 3 ? 0.35 + rnd() * 0.55 : rnd() * 0.3, f = (7 + rnd() * 6) * (1.15 - out * 0.55) * r ** 0.6; for (let k = 0; k < 9; k++) { const q = ((k + 0.5 + rnd() * 0.3) / 9) ** 0.85; this.spawn(at(p, 0.25 * r, 0.1), [Math.cos(a) * out * f * q + j(0.5), f * q, Math.sin(a) * out * f * q + j(0.5)], 1.0 + rnd() * 0.9, 1.7, (0.6 - 0.3 * q) * r, (2.1 - q * 1.15 + rnd() * 0.4) * r, -1.9, soil[(i + (k > 5)) % 3]); } });
    this.times(18, (i) => { const a = rnd() * 6.28, f = 2 + rnd() * 6; this.spawn(at(p, 0.3 * r, 0.3), [Math.cos(a) * f * r, (5 + rnd() * 9) * r ** 0.5, Math.sin(a) * f * r], 1.5 + rnd() * 1.4, 0.35, (0.06 + rnd() ** 3 * 0.24) * r, (0.06 + rnd() ** 3 * 0.2) * r, -7, soil[(i % 2) + 1], 0, 0, CLOD); });
    this.times(11, (i, n) => { const a = (i + rnd() * 0.6) / n * 6.28; this.spawn({ x: p.x, y: p.y - 0.25, z: p.z }, [Math.cos(a) * (6 + rnd() * 4) * r, 0.4, Math.sin(a) * (6 + rnd() * 4) * r], 1.5 + rnd() * 1.4, 2.9, 0.6 * r, (2.2 + rnd() * 1.2) * r, 0.08, snow ? '#e3e7ea' : '#a59778', 0, 0, 0.15); }); // the skirt of dust
    this.times(12, (i) => this.spawn(at(p, 0.6 * r, 0.6 * r), [j(3) * r, (0.3 + i * 0.42 + rnd()) * r, j(3) * r], 2.6 + rnd() * 3.4, 1.4, 1.0 * r, (3.0 + rnd() * 2.2) * r, 0.2 + rnd() * 0.4, snow ? ['#8d8b88', '#6d6a66', '#a9a9a8'][i % 3] : ['#645c50', '#857862', '#978a70'][i % 3], i < 9 * fire ? 0.9 : 0, 0.05 + rnd() * 0.12));
    this.times(2 + 15 * fire, (i) => { const a = rnd() * 6.28, out = 1.2 + rnd() * 4.4, up = i % 4 ? rnd() * 3.4 : 4 + rnd() * 5; this.spawn(at(p, 0.45 * r, 0.2 * r), [Math.cos(a) * out * r, up * (0.5 + 0.7 * fire) * r, Math.sin(a) * out * r], 0.3 + rnd() * (0.2 + 0.4 * fire), 3.4, 0.5 * r, (0.9 + rnd() * 1.4) * r, 0.8, '#3b322a', 1.2); }); // the fire last, so that it is drawn over the earth
  }
  // a vehicle hit where it hurts: fuel and ammunition go up together, with pieces of it trailing smoke
  brew(p, r = 1.2, opt = {}) {
    this.blast(p, r * 0.8, { ...opt, fire: 1 }); if (opt.water) return; this.times(13, (i) => this.spawn(at(p, 0.5 * r, 0.6), [j(3.4) * r, (2 + i * 0.75) * r, j(3.4) * r], 0.7 + rnd() * 0.8, 2.3, 0.7 * r, (1.7 + rnd() * 1.5) * r, 1.0, '#26211d', 1.25, 0.04 + i * 0.018));
    this.times(6, () => { const a = rnd() * 6.28, f = 5 + rnd() * 5, up = 8 + rnd() * 5; for (let k = 2; k < 8; k++) { const t = 0.07 * k; this.spawn({ x: p.x + Math.cos(a) * f * t, y: p.y + up * t - 7 * t * t, z: p.z + Math.sin(a) * f * t }, [j(0.4), 0.3, j(0.4)], 0.8 + rnd() * 0.5, 2, 0.14, 0.7, 0.2, '#47423d', 0, t, 0.25); } this.spawn(p, [Math.cos(a) * f, up, Math.sin(a) * f], 1.7, 0.25, 0.24, 0.2, -7, '#201d1a', 0.8, 0, CLOD); });
    this.times(20, () => this.spawn(at(p, 0.4, 0.5), [j(12), 4 + rnd() * 9, j(12)], 0.6 + rnd() * 0.9, 1.1, 0.14, 0.05, -5, '#fff', 1, rnd() * 0.15, SPARK));
  }
  dust(p, snow, wet, big = 1) { if (wet) return; this.spawn(at(p, 0.35, 0.1), [j(0.7), 0.35, j(0.7)], 1.5 + rnd() * 1.1, 1.8, 0.45 * big, (1.9 + rnd() * 0.7) * big, 0.22, snow ? '#e8ecf0' : '#b3a688', 0, 0, THIN); }
  puff(p, dir, hard) { this.spawn(p, [-dir[0] * 1.4 + j(0.3), 0.5, -dir[1] * 1.4 + j(0.3)], 0.9 + rnd() * 0.5, 2, 0.14, 0.9, 0.5, hard ? '#5a5753' : '#7b7873', 0, 0, 0.42); } // exhaust
  splash(p) { this.spawn(at(p, 0.6, 0.1), [j(1.6), 1.3, j(1.6)], 0.8, 2, 0.3, 1.3, -0.9, '#e6eef0'); }
  // a wreck on fire: k falls from 1 as it burns down. Flames at the openings, heavy black smoke that thins out as it climbs
  burn(p, k) {
    this.times(k > 0.8 ? 4 : 2, () => this.spawn(at(p, 0.75, 0.25), [j(0.4), 0.35, j(0.4)], 0.5 + rnd() * 0.6, 1, (0.5 + rnd() ** 2 * 0.9) * k, (0.9 + rnd() ** 2 * 1.7) * k, 0.55 + rnd() * 0.5, '#fff', 1, rnd() * 0.12, FLAME));
    if (rnd() < 0.4 * k) this.spawn(at(p, 0.4, 0.6), [j(1.2), 1.6 + rnd() * 1.6, j(1.2)], 1.2 + rnd(), 0.8, 0.07, 0.04, 0.5, '#fff', 1, 0, SPARK);
    if (rnd() < 0.5 * k) this.spawn(at(p, 0.4, 0.4), [j(0.5), 1.2, j(0.5)], 0.8, 1, 0.5 * k, 1.6 * k, 1.1, '#221e1b', 0.85); this.column(p, k);
  }
  column(p, k) { this.spawn(at(p, 0.35, 0.5), [j(0.35), 0.9, j(0.35)], 4.8 + rnd() * 2.4, 0.9, 0.7, (3.6 + rnd() * 1.6) * (0.5 + 0.5 * k), 1.15 * k + 0.45, rnd() < 0.7 ? '#322e2b' : '#544d46'); }
  update(dt, height, fov, wind) {
    this.now += dt; this.u.uNow.value = this.now; this.u.uPx.value = height / Math.tan(fov * Math.PI / 360) / 2; this.u.uWind.value.set(...wind); this.jolt *= Math.exp(-dt * 7); this.light.intensity *= Math.exp(-dt * 14); const o = this.o; let n = 0;
    this.tr = this.tr.filter((q) => { const k = (this.now - q.t) / q.d; if (k >= 1) return false; if (k < 0) return true; const l = q.a.distanceTo(q.b); o.position.lerpVectors(q.a, q.b, k); o.up.set(0, 1, 0); o.lookAt(q.b); o.rotateY(-Math.PI / 2); o.scale.set(Math.min(3.2, l * 0.3), 1, 1); o.updateMatrix(); this.beams.setMatrixAt(n++, o.matrix); return true; }); this.beams.count = n; this.beams.visible = n > 0; if (n) this.beams.instanceMatrix.needsUpdate = true; n = 0;
    this.fly = this.fly.filter((q) => {
      const k = (this.now - q.t) / q.d; if (k < 0) return true; if (k >= 1) { q.done?.(); return false; } const e = q.rocket ? k * (0.35 + 0.65 * k) : k, y = (s) => (q.top ? q.a.y + (q.b.y - q.a.y) * s + q.top * 4 * s * (1 - s) : q.a.y + (q.b.y - q.a.y) * s * s); // a bomb falls faster and faster
      o.position.lerpVectors(q.a, q.b, e); o.position.y = y(e); const f = Math.min(1, e + 0.02); o.up.set(0, 1, 0); o.lookAt(q.a.x + (q.b.x - q.a.x) * f, y(f), q.a.z + (q.b.z - q.a.z) * f); o.rotateY(-Math.PI / 2); o.scale.setScalar(q.size * (q.rocket ? 0.6 : 1)); o.updateMatrix(); this.bombs.setMatrixAt(n++, o.matrix);
      if (q.rocket && k < 0.8) { const p = o.position, l = q.was.distanceTo(p), n2 = Math.max(1, Math.round(l / 0.9 * this.few)); for (let i = 0; i < n2; i++) { q.at.lerpVectors(q.was, p, (i + rnd()) / n2); this.spawn(q.at, [j(0.5), 0.1, j(0.5)], 1.4 + rnd() * 1.4, 1.6, 0.3, 1.5 + rnd() * 0.5, 0.1, '#cfcac0', 0, 0, 0.12); } this.spawn(p, [0, 0, 0], 0.05, 1, 0.6, 0.5, 0, '#fff', 1, 0, FLARE); q.was.copy(p); } return true;
    }); this.bombs.count = n; this.bombs.visible = n > 0; if (n) this.bombs.instanceMatrix.needsUpdate = true;
  }
  dispose() { this.points.geometry.dispose(); this.m.dispose(); for (const k of ['tg', 'tm', 'bg', 'bm']) this[k].dispose(); this.beams.dispose(); this.bombs.dispose(); }
}
const c = new THREE.Color(), rnd = Math.random, j = (k) => (rnd() - 0.5) * k, at = (p, k, y) => ({ x: p.x + j(k * 2), y: p.y + rnd() * y, z: p.z + j(k * 2) });
