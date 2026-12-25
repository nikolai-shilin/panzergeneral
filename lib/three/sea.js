// The Channel: ryc-regatta's FFT sea (ocean.js, unchanged: a JONSWAP spectrum for the day's wind) on a flat sheet, coloured by
// the depth under it, with surf where it runs out on the sand. One world unit is 8 m of its waves.
import * as THREE from 'three';
import { Ocean, OCEAN_GLSL, oceanUniforms } from './ocean.js';
import { AIR, CLOUD_GLSL } from './sky.js';
import { BOARD } from './land.js';

const M = 8;
const VS = /* glsl */ `
${OCEAN_GLSL}
varying vec3 vW; varying float vFogD;
void main() { vec3 p = (modelMatrix * vec4(position, 1.0)).xyz; float near = 1.0 - smoothstep(60.0, 200.0, distance(p, cameraPosition)); if (near > 0.0) { vec3 d = fftDisp(p.xz * ${M}.0) / ${M}.0; p += d * near * 1.4; } vW = p; vec4 v = viewMatrix * vec4(p, 1.0); vFogD = -v.z; gl_Position = projectionMatrix * v; }`;
const FS = /* glsl */ `
${OCEAN_GLSL}
${CLOUD_GLSL}
uniform vec3 uSunDir, uSunCol, uZenith, uHorizon, uFogCol; uniform float uGrey; uniform vec2 uFogR; uniform sampler2D uDepth; uniform vec4 uDepthAt; uniform float uLit; varying vec3 vW; varying float vFogD;
void main() {
  vec2 q = vW.xz * ${M}.0; float dist = distance(vW, cameraPosition), far = smoothstep(40.0, 260.0, dist);
  vec4 s = fftSlope(q); vec2 sl = s.xy + fftFine(q, vec2(1.0, 1.0 - far)); sl += (texture2D(uNoise, vW.xz * 0.02 + uTime * 0.004).rg - 0.5) * 0.12;
  vec3 n = normalize(vec3(-sl.x, 1.0, -sl.y)), v = normalize(cameraPosition - vW), r = reflect(-v, n); r.y = abs(r.y);
  vec2 uv = (vW.xz - uDepthAt.xy) * uDepthAt.zw; float inside = step(0.0, uv.x) * step(uv.x, 1.0) * step(0.0, uv.y) * step(uv.y, 1.0), edge = smoothstep(0.0, 0.05, min(min(uv.x, 1.0 - uv.x), min(uv.y, 1.0 - uv.y))) * inside, depth = mix(4.0, max(texture2D(uDepth, uv).r, (1.0 - uv.y) > 0.72 ? 2.0 * smoothstep(0.72, 0.8, 1.0 - uv.y) : 0.0), edge);
  float F = 0.02 + 0.98 * pow(1.0 - max(dot(n, v), 0.0), 5.0), shade = 1.0 - 0.45 * cloudAt(vW.xz);
  vec3 sand = vec3(0.42, 0.36, 0.24), shoal = vec3(0.1, 0.33, 0.31), deep = vec3(0.03, 0.15, 0.2); // painted: flat colours in steps, wavelets as light and dark strokes, foam with a hard edge
  float dn = depth + (texture2D(uNoise, vW.xz * 0.05).r - 0.5) * 0.35; vec3 body = mix(sand, shoal, smoothstep(0.06, 0.14, dn) * 0.6 + smoothstep(0.26, 0.32, dn) * 0.4); body = mix(body, deep, smoothstep(0.7, 0.8, dn) * 0.45 + smoothstep(1.5, 1.65, dn) * 0.55); body *= uLit * (0.55 + 0.45 * shade);
  float wv = dot(sl, vec2(-0.45, 0.89)) + (texture2D(uNoise, vW.xz * vec2(0.09, 0.2)).g - 0.5) * 0.12, fw = fwidth(wv) + 0.012; body *= 1.0 - 0.2 * smoothstep(0.1 - fw, 0.1 + fw, -wv); body = mix(body, body * 1.45 + vec3(0.012, 0.03, 0.03) * uLit, smoothstep(0.12 - fw, 0.12 + fw, wv) * (1.0 - far * 0.5));
  vec3 sky = mix(uHorizon, uZenith, 1.0 - exp(-r.y * 4.0)); vec3 col = mix(body, sky, F * 0.35);
  col += uSunCol * pow(max(dot(r, uSunDir), 0.0), 240.0) * 5.0 * (1.0 - uGrey) * shade;
  float nn = texture2D(uNoise, vW.xz * 0.11 + vec2(uTime * 0.01, 0.0)).r, run = fract(depth * 1.6 + uTime * 0.09 + nn * 0.35), shoreK = 1.0 - smoothstep(0.1, 0.55, depth);
  float surf = smoothstep(0.7, 0.96, run) * (1.0 - smoothstep(0.96, 1.0, run)) * shoreK * smoothstep(0.35, 0.6, nn + 0.12) + (1.0 - smoothstep(0.02, 0.16, depth)) * (0.35 + 0.5 * nn) * step(0.42, nn + 0.12 * sin(uTime * 0.7 + vW.x * 0.2));
  float foam = clamp(surf + smoothstep(0.45, 1.0, s.w) * smoothstep(0.5, 0.72, texture2D(uNoise, vW.xz * 0.31 + uTime * 0.01).g) * 0.6 * (1.0 - far * 0.6), 0.0, 1.0); 
  foam = smoothstep(0.24, 0.34, foam); col = mix(col, vec3(0.9, 0.93, 0.9) * uLit * (0.7 + 0.3 * shade), foam * 0.9); float a = clamp(0.35 + depth * 2.6 + foam, 0.0, 1.0);
  col = mix(col, uFogCol, smoothstep(uFogR.x, uFogR.y, vFogD)); gl_FragColor = vec4(col, a);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;

export class Sea {
  constructor(scene, renderer, land) {
    const N = land.near, d = new Float32Array(N.gw * N.gh); for (let i = 0; i < d.length; i++) d[i] = Math.max(0, -N.y[i]);
    const t = new THREE.DataTexture(Float32Array.from(d), N.gw, N.gh, THREE.RedFormat, THREE.FloatType); t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; if (!renderer.extensions.has('OES_texture_float_linear')) t.minFilter = t.magFilter = THREE.NearestFilter;
    this.scene = scene; this.u = { ...oceanUniforms(), ...AIR, uDepth: { value: t }, uDepthAt: { value: new THREE.Vector4(N.x0, N.z0, 1 / N.w, 1 / N.h) }, uFogCol: { value: scene.fog.color }, uFogR: { value: new THREE.Vector2() }, uLit: { value: 1 } };
    const m = new THREE.ShaderMaterial({ uniforms: this.u, vertexShader: VS, fragmentShader: FS, transparent: true });
    const F = land.far, g = new THREE.PlaneGeometry(F.w * 1.6, F.h * 1.6, 1, 1).rotateX(-Math.PI / 2), g2 = new THREE.PlaneGeometry(N.w, N.h * 0.8, 260, 140).rotateX(-Math.PI / 2);
    this.wide = new THREE.Mesh(g, m); this.wide.position.set(BOARD[0] / 2, -0.06, BOARD[1] / 2); this.mesh = new THREE.Mesh(g2, m); this.mesh.position.set(N.x0 + N.w / 2, 0, N.z0 + N.h * 0.4); this.mesh.frustumCulled = false; this.wide.renderOrder = 1; this.mesh.renderOrder = 2; scene.add(this.wide, this.mesh);
    if (Ocean.supported(renderer)) { this.ocean = new Ocean(renderer, 128, [160, 41, 9]); this.ocean.setWind(13, 60000); this.u.uFftOn.value = 1; this.u.uFftN.value = 3; this.u.uFftL.value.set(160, 41, 9); this.u.uFftW.value.set(-0.45, 0.89); this.u.uFftH.value = this.ocean.rms; }
  }
  update(t, lit) {
    this.u.uFogR.value.set(this.scene.fog.near, this.scene.fog.far); this.u.uLit.value = lit;
    if (!this.ocean) return; this.ocean.update(t); this.u.uFftD.value = this.ocean.disp.texture; this.u.uFftS.value = this.ocean.slope(0); this.u.uFftS1.value = this.ocean.slope(1); this.u.uFftS2.value = this.ocean.slope(2);
  }
}
