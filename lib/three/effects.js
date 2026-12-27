// Smoke, fire, dust and tracers. Particles live on the graphics card: each is written once, with where and when it starts, and the
// shader works out the rest. Colours are premultiplied, so that flame adds light and smoke covers what is behind it.
import * as THREE from 'three';
import { AIR } from './sky.js';

const N = 2600, STRIDE = { aPos: 3, aVel: 3, aTime: 3, aSize: 3, aCol: 4 }; // time: start, life, drag; size: from, to, rise; col: rgb and how much is light
export class Effects {
  constructor(scene, land) {
    this.land = land; this.i = 0; this.now = 0; this.jolt = 0; this.tr = []; const g = new THREE.BufferGeometry(); this.a = {};
    for (const [k, n] of Object.entries(STRIDE)) { const b = new THREE.BufferAttribute(new Float32Array(N * n), n); b.setUsage(THREE.DynamicDrawUsage); g.setAttribute(k, b); this.a[k] = b; } g.setAttribute('position', this.a.aPos); this.a.aTime.array.fill(-99);
    this.u = { uNow: { value: 0 }, uPx: { value: 800 }, uNoise: AIR.uNoise, uSunCol: AIR.uSunCol, uHorizon: AIR.uHorizon, uWind: { value: new THREE.Vector2(0.5, 0.2) } };
    this.m = new THREE.ShaderMaterial({ uniforms: this.u, transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
      vertexShader: /* glsl */ `attribute vec3 aPos, aVel, aTime, aSize; attribute vec4 aCol; uniform float uNow, uPx; uniform vec2 uWind; varying vec4 vC; varying float vQ, vS;
      void main() { float t = uNow - aTime.x, q = t / aTime.y; vQ = q; vC = aCol; vS = fract(aTime.x * 7.13 + aPos.x * 3.1); if (q < 0.0 || q > 1.0) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); gl_PointSize = 0.0; return; }
        float d = (1.0 - exp(-aTime.z * t)) / aTime.z; vec3 p = aPos + aVel * d; p.y += aSize.z * t * (aSize.z < 0.0 ? t : 1.0); p.xz += uWind * max(aSize.z, 0.0) * t * 0.8;
        vec4 v = viewMatrix * vec4(p, 1.0); gl_Position = projectionMatrix * v; gl_PointSize = min(900.0, uPx * mix(aSize.x, aSize.y, sqrt(q)) / -v.z); }`,
      fragmentShader: /* glsl */ `uniform sampler2D uNoise; uniform vec3 uSunCol, uHorizon; varying vec4 vC; varying float vQ, vS;
      void main() { vec2 p = gl_PointCoord - 0.5; float r = length(p) * 2.0; if (r > 1.0) discard; float n = texture2D(uNoise, p * 0.23 + vS + vQ * 0.03).r, k = texture2D(uNoise, p * 0.6 + vS * 3.0).g;
        float body = smoothstep(1.0, 0.25, r + (n - 0.5) * 0.9 + (k - 0.5) * 0.3), a = body * (1.0 - smoothstep(0.35, 1.0, vQ)) * smoothstep(0.0, 0.05, vQ + 0.02);
        float hot = vC.a * (1.0 - smoothstep(0.1, 0.6, vQ)), up = 0.55 + 0.45 * smoothstep(0.35, -0.4, p.y + (n - 0.5) * 0.5);
        vec3 smoke = vC.rgb * (uSunCol * 0.62 + uHorizon * 0.5) * up, fire = mix(vec3(1.5, 0.35, 0.05), vec3(2.6, 1.9, 0.9), smoothstep(0.35, 0.9, body)) ;
        a *= 0.85; gl_FragColor = vec4(mix(smoke, fire, hot) * a, a * (1.0 - hot * 0.75));
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }` });
    this.points = new THREE.Points(g, this.m); this.points.frustumCulled = false; this.points.renderOrder = 6; scene.add(this.points); this.scene = scene;
    this.tm = new THREE.MeshBasicMaterial({ color: new THREE.Color(4, 2.6, 1.0), fog: false }); this.tg = new THREE.BoxGeometry(1, 0.055, 0.055);
    this.light = new THREE.PointLight('#ffb35c', 0, 30, 1.6); scene.add(this.light);
  }
  spawn(p, v, life, drag, s0, s1, rise, col, hot = 0, delay = 0) {
    const i = this.i++ % N, a = this.a; c.set(col); a.aPos.setXYZ(i, p.x, p.y, p.z); a.aVel.setXYZ(i, v[0], v[1], v[2]); a.aTime.setXYZ(i, this.now + delay, life, drag); a.aSize.setXYZ(i, s0, s1, rise); a.aCol.setXYZW(i, c.r, c.g, c.b, hot);
    for (const k in a) a[k].needsUpdate = true;
  }
  flash(p, dir, big = 1) {
    this.spawn(p, [dir[0] * 3, 0.3, dir[1] * 3], 0.16, 4, 0.7 * big, 1.7 * big, 0, '#fff', 1); this.glow(p, 14 * big);
    for (let i = 0; i < 3 + 2 * big; i++) this.spawn(p, [dir[0] * (3 + rnd() * 5) + j(1.4), 0.5 + rnd(), dir[1] * (3 + rnd() * 5) + j(1.4)], 0.9 + rnd() * 0.7, 3, 0.35 * big, 1.7 * big, 0.35, '#b9b3a8', 0.35 * (i < 2));
  }
  glow(p, k) { this.light.position.copy(p).y += 1.2; this.light.intensity = Math.max(this.light.intensity, k * 12); }
  tracer(a, b, ms) { const m = new THREE.Mesh(this.tg, this.tm); m.position.copy(a); m.lookAt(b); m.rotateY(-Math.PI / 2); this.scene.add(m); this.tr.push({ m, a: a.clone(), b: b.clone(), t: this.now, d: ms / 1000 }); }
  // the blast of a gun lifts the dust in front of it and to both sides
  kickUp(p, dir, y, snow, wet, big = 1) { if (wet) return; for (const [f, s] of [[1.6, 0], [0.6, 1.5], [0.6, -1.5]]) this.spawn({ x: p.x + dir[0] * 0.5, y: y + 0.15, z: p.z + dir[1] * 0.5 }, [dir[0] * f * 2 - dir[1] * s * 2, 0.35, dir[1] * f * 2 + dir[0] * s * 2], 1 + rnd() * 0.6, 2.4, 0.5 * big, 2.3 * big, 0.2, snow ? '#eef1f5' : '#a8946c'); }
  // a shot that strikes armour: it glances off into the air, or goes in
  spark(p) { this.glow(p, 6); this.spawn(p, [0, 0.4, 0], 0.13, 3, 0.4, 1.1, 0, '#fff', 1); for (let i = 0; i < 6; i++) this.spawn(p, [j(9), 1 + rnd() * 5, j(9)], 0.3 + rnd() * 0.25, 2, 0.16, 0.05, -5, '#ffd9a0', 1); }
  bounce(p, dir) { this.spark(p); const k = j(1.6); this.tracer(p, new THREE.Vector3(p.x + (dir[0] - dir[1] * k) * 15, p.y + 7 + rnd() * 7, p.z + (dir[1] + dir[0] * k) * 15), 330); }
  pierce(p) { this.spark(p); for (let i = 0; i < 4; i++) this.spawn(at(p, 0.3, 0.3), [j(1), 0.8 + rnd(), j(1)], 1.1 + rnd() * 0.8, 1.6, 0.5, 1.9, 0.7, '#2c2825', i ? 0.1 : 0.9); }
  smoke(p, snow) { for (let i = 0; i < 9; i++) this.spawn(at(p, 1.8, 0.3), [j(1.6), 0.4, j(1.6)], 2.6 + rnd() * 1.4, 1.4, 1, 4.2, 0.3, snow ? '#e4e8ec' : '#b9b6ae', 0, i * 0.05); }
  // a shell from a howitzer, bomb or ship: seen only as a faint streak falling
  blast(p, r = 1, { water = false, snow = false, air = false } = {}) {
    if (air) { this.spawn(p, [0, 0, 0], 0.3, 1, r, r * 2, 0, '#fff', 1); for (let i = 0; i < 6; i++) this.spawn(p, [j(3), j(3), j(3)], 1.8, 2.5, r * 0.8, r * 2.6, 0.2, '#3f3c38', i < 2 ? 0.8 : 0); return; }
    this.glow(p, 26 * r); if (water) { for (let i = 0; i < 16; i++) this.spawn(p, [j(1.6), 7 + rnd() * 9 * r, j(1.6)], 1.3 + rnd() * 0.6, 1.4, 0.5 * r, 1.9 * r, -4.2, '#e9f1f3'); return; }
    for (let i = 0; i < 5; i++) this.spawn(at(p, 0.4 * r, 0.5), [j(3) * r, 1.5 + rnd() * 3 * r, j(3) * r], 0.45 + rnd() * 0.3, 3, 0.9 * r, 2.8 * r, 0.6, '#5a4632', 1);
    for (let i = 0; i < 9; i++) this.spawn(at(p, 0.7 * r, 0.2), [j(5) * r, 3 + rnd() * 6 * r, j(5) * r], 1.0 + rnd() * 0.6, 1.8, 0.35 * r, 1.1 * r, -3.2, snow ? (i % 3 ? '#e6ebf0' : '#4d4238') : '#4e3d29'); // earth thrown up and falling
    for (let i = 0; i < 9; i++) this.spawn(at(p, 0.9 * r, 0.6), [j(2.4) * r, 0.7 + rnd() * 1.8, j(2.4) * r], 2.0 + rnd() * 1.6, 1.6, 1.1 * r, 3.6 * r, 0.55, i % 2 ? '#57504a' : '#7c7165', i < 3 ? 0.5 : 0, 0.05);
    this.jolt = Math.max(this.jolt, 0.16 * r);
  }
  dust(p, snow, wet) { if (wet) return; this.spawn(at(p, 0.7, 0.1), [j(0.5), 0.3, j(0.5)], 1.1 + rnd() * 0.7, 2, 0.5, 2.1, 0.25, snow ? '#eef1f5' : '#a8946c'); }
  splash(p) { this.spawn(at(p, 0.8, 0.1), [j(1), 0.9, j(1)], 0.8, 2, 0.4, 1.4, -0.7, '#eef4f5'); }
  column(p, k) { this.spawn(at(p, 0.4, 0.4), [j(0.3), 0.6, j(0.3)], 4.6 + rnd() * 1.5, 1, 0.8, 4.4 * k, 1.5 * k + 0.3, rnd() < 0.7 ? '#25221f' : '#413b35', rnd() < 0.3 ? 0.9 : 0); }
  update(dt, height, fov, wind) {
    this.now += dt; this.u.uNow.value = this.now; this.u.uPx.value = height / Math.tan(fov * Math.PI / 360) / 2; this.u.uWind.value.set(...wind); this.jolt *= Math.exp(-dt * 7); this.light.intensity *= Math.exp(-dt * 14);
    this.tr = this.tr.filter((q) => { const k = (this.now - q.t) / q.d; if (k >= 1) { this.scene.remove(q.m); return false; } const l = q.a.distanceTo(q.b); q.m.position.lerpVectors(q.a, q.b, k); q.m.scale.x = Math.min(3.2, l * 0.3); return true; });
  }
  dispose() { this.points.geometry.dispose(); this.m.dispose(); this.tg.dispose(); this.tm.dispose(); }
}
const c = new THREE.Color(), rnd = Math.random, j = (k) => (rnd() - 0.5) * k, at = (p, k, y) => ({ x: p.x + j(k * 2), y: p.y + rnd() * y, z: p.z + j(k * 2) });
