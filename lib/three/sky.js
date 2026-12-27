// The weather, brought over from ryc-regatta: its model atmosphere (atmosphere.js, unchanged) gives the colours of the
// sky, the sun and the haze for the sun's true height at that place, day and hour; its cloud field, four octaves of one
// noise carried by the wind, is drawn on the sky and throws its shade on the land; its rain falls past the camera.
// Snow is new. Scale: one world unit is 8 m for clouds, waves and rain.
import * as THREE from 'three';
import { skyLight } from './atmosphere.js';
import { SCENARIOS, skyAt, solarHour } from '../game/data.js';

export const PLACES = Object.fromEntries(Object.entries(SCENARIOS).map(([id, sc]) => [id, sc.sun])); // latitude, day of the year, wind and haze
// where the sun stands: x east, y up, z south
export function sunAt(scn, turn) {
  const P = PLACES[scn], h = solarHour(SCENARIOS[scn], turn), dec = 23.44 * Math.sin((284 + P.day) / 365 * 2 * Math.PI) * Math.PI / 180, la = P.lat * Math.PI / 180, H = (h - 12) * Math.PI / 12;
  const e = Math.max(0.12, Math.asin(Math.sin(la) * Math.sin(dec) + Math.cos(la) * Math.cos(dec) * Math.cos(H)));
  const ax = -Math.cos(dec) * Math.sin(H), az = -(Math.sin(dec) * Math.cos(la) - Math.cos(dec) * Math.sin(la) * Math.cos(H)), l = Math.hypot(ax, az);
  return new THREE.Vector3(ax / l * Math.cos(e), Math.sin(e), az / l * Math.cos(e));
}

// a tiling noise: r, g, b three independent grains, a their smooth sum
export function noiseTexture(n = 256) {
  let s = 7; const rnd = () => ((s = (s * 16807) % 2147483647) / 2147483647), out = new Uint8Array(n * n * 4);
  for (let c = 0; c < 4; c++) {
    const acc = new Float32Array(n * n); let sum = 0;
    for (let f = c === 3 ? 4 : 16 << c, a = 1; f <= (c === 3 ? 128 : n / 2); f *= 2, a *= 0.55) {
      const g = Float32Array.from({ length: f * f }, rnd); sum += a;
      for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const u = x / n * f, v = y / n * f, i = u | 0, j = v | 0, fu = u - i, fv = v - j, p = fu * fu * (3 - 2 * fu), q = fv * fv * (3 - 2 * fv), i1 = (i + 1) % f, j1 = (j + 1) % f; acc[y * n + x] += a * ((g[j * f + i] * (1 - p) + g[j * f + i1] * p) * (1 - q) + (g[j1 * f + i] * (1 - p) + g[j1 * f + i1] * p) * q); }
    }
    let lo = 1e9, hi = -1e9; for (const v of acc) { lo = Math.min(lo, v); hi = Math.max(hi, v); }
    for (let i = 0; i < n * n; i++) out[i * 4 + c] = (acc[i] - lo) / (hi - lo) * 255;
  }
  const t = new THREE.DataTexture(out, n, n); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 8; t.needsUpdate = true;
  return t;
}

// shared by everything lit: clouds overhead, the hour, the grain
export const AIR = {
  uTime: { value: 0 }, uNoise: { value: null }, uCover: { value: 0.3 }, uDrift: { value: new THREE.Vector2() }, uSunDir: { value: new THREE.Vector3(0.4, 0.8, 0.3) }, uSunCol: { value: new THREE.Color() },
  uZenith: { value: new THREE.Color() }, uHorizon: { value: new THREE.Color() }, uGlow: { value: new THREE.Color() }, uGrey: { value: 0 },
};
export const CLOUD_GLSL = /* glsl */ `
uniform sampler2D uNoise; uniform vec2 uDrift; uniform float uCover, uTime;
float cloudAt(vec2 xz) { // after ryc-regatta light.js cloudAt
  vec2 p = (xz - uDrift) * 0.0011;
  float n = texture2D(uNoise, p).a * 0.6 + texture2D(uNoise, p * 2.3 + 0.31).a * 0.26 + texture2D(uNoise, p * 6.1 + 0.67).a * 0.1 + texture2D(uNoise, p * 14.3 + 0.19).a * 0.04;
  return smoothstep(0.62 - uCover * 0.6, 0.82 - uCover * 0.5, n);
}`;

const DOME_FS = /* glsl */ `
${CLOUD_GLSL}
uniform vec3 uSunDir, uSunCol, uZenith, uHorizon, uGlow; uniform float uGrey; varying vec3 vDir;
void main() {
  vec3 d = normalize(vDir); float up = max(d.y, 0.0), mu = max(dot(d, uSunDir), 0.0);
  vec3 col = mix(uHorizon, uZenith, 1.0 - exp(-up * 4.2)); col += uGlow * pow(mu, 6.0) * (1.0 - up) * 0.5;
  col += uSunCol * (pow(mu, 900.0) * 6.0 + pow(mu, 60.0) * 0.12) * (1.0 - uGrey);
  if (d.y > 0.0) {
    vec2 q = d.xz / (d.y + 0.12) * 260.0 + cameraPosition.xz; float n = cloudAt(q), deep = cloudAt(q + uSunDir.xz * 26.0);
    vec3 lit = mix(uSunCol * 0.32 + uHorizon * 0.75, uHorizon * 0.8, uGrey), dark = uHorizon * mix(0.55, 0.62, uGrey);
    vec3 c = mix(lit, dark, deep * 0.75) + uSunCol * pow(mu, 8.0) * 0.3 * (1.0 - n) * (1.0 - uGrey);
    col = mix(col, c, n * smoothstep(0.0, 0.14, d.y));
  }
  col = mix(col, mix(vec3(0.05, 0.055, 0.06), vec3(0.016, 0.018, 0.02), smoothstep(0.2, 0.9, -d.y)), smoothstep(-0.02, -0.22, d.y)); // below the horizon: the plain ground the map lies on
  gl_FragColor = vec4(col, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;

const FALL_VS = /* glsl */ `
attribute float aEnd; uniform float uTime, uSnow, uPx; uniform vec2 uLean; varying float vA;
void main() { // after ryc-regatta rain.js: a box of streaks that follows the camera
  vec3 B = vec3(90.0, 60.0, 90.0); float own = fract(position.x * 91.7 + position.z * 37.3), v = mix(70.0, 7.0 + 4.0 * own, uSnow);
  vec3 off = vec3(uLean.x * v * uTime, -v * uTime, uLean.y * v * uTime); off.xz += uSnow * vec2(sin(uTime * 1.3 + own * 40.0), cos(uTime * 1.1 + own * 31.0)) * 1.4;
  vec3 r = mod(position * B + off - cameraPosition, B) - 0.5 * B; float l = length(r);
  vA = (0.35 + 0.65 * own) * smoothstep(3.0, 9.0, l) * (1.0 - smoothstep(0.7, 1.0, length(r.xz) / 45.0)) * (1.0 - aEnd * (1.0 - uSnow));
  gl_Position = projectionMatrix * viewMatrix * vec4(cameraPosition + r + (1.0 - uSnow) * vec3(-uLean.x, 1.0, -uLean.y) * (1.6 + own) * aEnd, 1.0);
  gl_PointSize = uPx * (14.0 + 16.0 * own) / l;
}`;
const FALL_FS = /* glsl */ `uniform vec3 uCol; uniform float uA, uSnow; varying float vA; void main() { float a = vA * uA; if (uSnow > 0.5) { vec2 q = gl_PointCoord - 0.5; a *= smoothstep(0.5, 0.15, length(q)); } if (a < 0.01) discard; gl_FragColor = vec4(uCol, a); 
#include <colorspace_fragment>
}`;

export class Sky {
  constructor(scene, renderer, { shadow = 2048 } = {}) {
    this.scene = scene; this.renderer = renderer; AIR.uNoise.value ||= noiseTexture();
    this.dome = new THREE.Mesh(new THREE.SphereGeometry(900, 32, 16), new THREE.ShaderMaterial({ uniforms: AIR, vertexShader: 'varying vec3 vDir; void main() { vDir = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }', fragmentShader: DOME_FS, side: THREE.BackSide, depthWrite: false, fog: false }));
    this.dome.frustumCulled = false; this.dome.renderOrder = -1;
    this.sun = new THREE.DirectionalLight(0xffffff, 3); this.sun.castShadow = true; this.sun.shadow.mapSize.set(shadow, shadow); this.sun.shadow.bias = -0.0006; this.sun.shadow.normalBias = 0.05; this.sun.shadow.radius = 2.5;
    this.fill = new THREE.HemisphereLight(0xffffff, 0x888866, 1); scene.fog = new THREE.Fog(0xffffff, 150, 700);
    const N = 5000, P = new Float32Array(N * 6), E = new Float32Array(N * 2); for (let i = 0; i < N; i++) { const p = [Math.random(), Math.random(), Math.random()]; P.set(p, i * 6); P.set(p, i * 6 + 3); E[i * 2 + 1] = 1; }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('aEnd', new THREE.BufferAttribute(E, 1));
    this.fallU = { uTime: AIR.uTime, uSnow: { value: 0 }, uLean: { value: new THREE.Vector2(0.15, 0.08) }, uCol: { value: new THREE.Color('#dfe6ee') }, uA: { value: 0 }, uPx: { value: 1 } };
    const m = new THREE.ShaderMaterial({ uniforms: this.fallU, vertexShader: FALL_VS, fragmentShader: FALL_FS, transparent: true, depthWrite: false });
    this.rain = new THREE.LineSegments(g, m); this.snow = new THREE.Points(g, m); for (const o of [this.rain, this.snow]) { o.frustumCulled = false; o.renderOrder = 9; o.visible = false; }
    scene.add(this.dome, this.sun, this.sun.target, this.fill, this.rain, this.snow); this.wind = [0.7, 0.3];
  }
  // sky: clear, cloud or rain, as the rules have it
  set(scn, turn, sky) {
    const P = PLACES[scn], winter = !!SCENARIOS[scn].snow, { fog, snow } = skyAt(scn, turn), flakes = winter || snow, d = sunAt(scn, turn), L = skyLight(d.toArray(), P.haze), grey = sky === 'clear' ? 0 : sky === 'cloud' ? 0.72 : 0.95;
    this.wind = P.wind; AIR.uSunDir.value.copy(d); AIR.uCover.value = sky === 'clear' ? 0.26 : sky === 'cloud' ? 0.72 : 0.95; AIR.uGrey.value = grey;
    const col = (v, k) => new THREE.Color(v[0] * k, v[1] * k, v[2] * k), lum = (c) => c.r * 0.21 + c.g * 0.72 + c.b * 0.07;
    const norm = (c, to, sat = 1) => { const l = lum(c) || 1; c.multiplyScalar(to / l); const g = to; return c.setRGB(g + (c.r - g) * sat, g + (c.g - g) * sat, g + (c.b - g) * sat); };
    const el = d.y, day = THREE.MathUtils.smoothstep(el, 0.05, 0.6), sat = 1 - grey * 0.55;
    norm(AIR.uZenith.value.copy(col(L.zenith, 1)), 0.17 + 0.1 * day + grey * 0.2, sat); norm(AIR.uHorizon.value.copy(col(L.horizon, 1)), 0.52 + 0.2 * day - grey * 0.08, 0.75 * sat); norm(AIR.uGlow.value.copy(col(L.glow, 1)), 0.55 * (1 - grey) * (1 - day * 0.6) + 0.02);
    norm(AIR.uSunCol.value.copy(col(L.sun, 1)), 1, 0.9);
    this.sun.color.copy(AIR.uSunCol.value); this.sun.intensity = (2.4 + 1.3 * day) * (1 - grey * 0.6) * (winter ? 0.86 : 1);
    norm(this.fill.color.copy(col(L.dome, 1)), 1, sat * 0.75); this.fill.groundColor.set(winter ? '#aab3bf' : SCENARIOS[scn].sea ? '#8a8265' : '#76704c'); this.fill.intensity = (1.45 + 0.2 * day + grey * 0.85 + (1 - day) * (1 - grey) * 0.8) * (winter ? 0.88 : 1);
    this.scene.fog.color.copy(AIR.uHorizon.value).multiplyScalar(0.92); this.haze = sky === 'rain' ? [110, 520] : sky === 'cloud' && fog ? [90, 460] : sky === 'cloud' ? [190, 820] : [240, 1000];
    this.rain.visible = sky === 'rain' && !flakes; this.snow.visible = sky === 'rain' ? flakes : sky === 'cloud' && winter; this.fallU.uSnow.value = flakes ? 1 : 0; this.fallU.uA.value = flakes ? (sky === 'rain' ? 0.95 : 0.4) : 0.3;
    this.fallU.uLean.value.set(P.wind[0] * (flakes ? 0.5 : 0.16), P.wind[1] * (flakes ? 0.5 : 0.16)); this.fallU.uPx.value = this.renderer.getPixelRatio();
  }
  update(dt, target, span, camera) {
    const k = Math.max(0.5, span / 130); this.scene.fog.near = this.haze[0] * k; this.scene.fog.far = this.haze[1] * k; // seen from high up, the haze thins
    AIR.uTime.value += dt; AIR.uDrift.value.x += this.wind[0] * dt * 1.4; AIR.uDrift.value.y += this.wind[1] * dt * 1.4; this.dome.position.copy(camera.position);
    // the shadow map covers what the camera looks at, moved in whole texels so that edges do not crawl
    const s = this.sun, c = s.shadow.camera, r = Math.max(26, Math.min(130, span)), step = (2 * r) / s.shadow.mapSize.x * 4;
    if (c.right !== r) { c.left = c.bottom = -r; c.right = c.top = r; c.near = 1; c.far = 420; c.updateProjectionMatrix(); }
    s.target.position.set(Math.round(target.x / step) * step, 0, Math.round(target.z / step) * step); s.position.copy(s.target.position).addScaledVector(AIR.uSunDir.value, 200);
  }
}

// Adds the clouds' shade, and the fog of war where asked, to a standard material.
export function weathered(m, extra = {}) {
  m.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, AIR, extra.uniforms || {});
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\nvarying vec3 vW;\n${extra.vsHead || ''}`).replace('#include <project_vertex>', `${extra.vs || ''}
vec4 wp4 = vec4(transformed, 1.0);
#ifdef USE_INSTANCING
wp4 = instanceMatrix * wp4;
#endif
vW = (modelMatrix * wp4).xyz;
#include <project_vertex>`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nvarying vec3 vW;\n${CLOUD_GLSL}\n${extra.fsHead || ''}`).replace('#include <map_fragment>', `#include <map_fragment>\n${extra.fs || ''}`)
      .replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\n{ float shade = 1.0 - 0.26 * cloudAt(vW.xz) * (1.0 - smoothstep(0.5, 0.8, uCover)); reflectedLight.directDiffuse *= shade; reflectedLight.directSpecular *= shade; }')
      .replace('#include <normal_fragment_begin>', `#include <normal_fragment_begin>\n${extra.norm || ''}`).replace('#include <opaque_fragment>', `${extra.last || ''}\n#include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => extra.key || 'weathered'; return m;
}
