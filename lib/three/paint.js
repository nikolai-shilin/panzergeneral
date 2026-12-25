// The look of the whole game: a table of hand-painted miniatures. Three things make it, and all of them live here:
// light that falls in broad steps instead of fading evenly, an ink line round every piece, and tone mapping that keeps
// colours clean. Import this before any material is made.
import * as THREE from 'three';

// Every lit material shares one lighting function, so the steps are put in there once.
const key = 'lights_physical_pars_fragment', was = 'float dotNL = saturate( dot( geometryNormal, directLight.direction ) );';
if (!THREE.ShaderChunk[key].includes('paintedStep')) {
  if (!THREE.ShaderChunk[key].includes(was)) throw new Error('three.js has changed its lighting: see lib/three/paint.js');
  THREE.ShaderChunk[key] = THREE.ShaderChunk[key].replace('void RE_Direct_Physical', `float paintedStep( float d ) {
	float s = smoothstep( 0.02, 0.12, d ) * 0.42 + smoothstep( 0.34, 0.46, d ) * 0.33 + smoothstep( 0.74, 0.84, d ) * 0.25;
	return mix( d, s, 0.72 );
}
void RE_Direct_Physical`).replace(was, 'float dotNL = paintedStep( saturate( dot( geometryNormal, directLight.direction ) ) );');
}

export const tone = (r, exposure = 1) => { r.toneMapping = THREE.NeutralToneMapping; r.toneMappingExposure = exposure; };

// ---- the ink line: the same shape once more, inside out and a little larger, in one dark colour
const hulls = new WeakMap();
export function hull(geo) { // corners that share a place share a normal, so that the line does not break at an edge
  if (hulls.has(geo)) return hulls.get(geo);
  const P = geo.attributes.position.array, N = geo.attributes.normal.array, I = geo.index?.array, n = P.length / 3, at = new Map(), id = new Uint32Array(n), p = [], m = [], idx = [];
  for (let i = 0; i < n; i++) { const k = (Math.round(P[i * 3] * 500) + 65536) * 68719476736 + (Math.round(P[i * 3 + 1] * 500) + 65536) * 262144 + Math.round(P[i * 3 + 2] * 500) + 65536; let q = at.get(k); if (q === undefined) { q = p.length / 3; at.set(k, q); p.push(P[i * 3], P[i * 3 + 1], P[i * 3 + 2]); m.push(0, 0, 0); } id[i] = q; for (let a = 0; a < 3; a++) m[q * 3 + a] += N[i * 3 + a]; }
  for (let i = 0; i < (I ? I.length : n); i += 3) { const a = id[I ? I[i] : i], b = id[I ? I[i + 1] : i + 1], c = id[I ? I[i + 2] : i + 2]; if (a !== b && b !== c && a !== c) idx.push(a, b, c); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(m.map((v, i) => { const o = i - (i % 3), l = Math.hypot(m[o], m[o + 1], m[o + 2]) || 1; return v / l; }), 3)); g.setIndex(idx); g.boundingSphere = geo.boundingSphere?.clone() || null;
  hulls.set(geo, g); return g;
}
// width: of the line in metres of the scene, held between 'least' and 'most' pixels
export function ink({ width = 0.045, least = 0.9, most = 2.6 } = {}) {
  const m = new THREE.MeshBasicMaterial({ color: '#15120f', side: THREE.BackSide }), u = m.userData.size = { value: new THREE.Vector2(800, 600) }, ratio = m.userData.ratio = { value: 1 };
  m.onBeforeCompile = (s) => {
    s.uniforms.uSize = u; s.uniforms.uRatio = ratio;
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform vec2 uSize; uniform float uRatio;').replace('#include <project_vertex>', `#include <project_vertex>
{ vec3 q = normal;
#ifdef USE_INSTANCING
  q = mat3(instanceMatrix) * q;
#endif
  vec2 d = (projectionMatrix * vec4(normalMatrix * q, 0.0)).xy * uSize; float w = clamp(${width.toFixed(4)} * projectionMatrix[1][1] * uSize.y * 0.5 / gl_Position.w, ${least.toFixed(2)} * uRatio, ${most.toFixed(2)} * uRatio);
  gl_Position.xy += d / max(length(d), 1e-5) * w * 2.0 / uSize * gl_Position.w; gl_Position.z += 0.00012 * gl_Position.w; }`);
  };
  m.customProgramCacheKey = () => `ink${width},${least},${most}`; return m;
}
export const inkSize = (m, r) => { r.getDrawingBufferSize(m.userData.size.value); m.userData.ratio.value = r.getPixelRatio(); };
