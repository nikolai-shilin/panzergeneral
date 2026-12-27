// The sea: a flat sheet with the water of water.js on it, clear in the shallows, with a line of surf where it runs out on the shore.
import * as THREE from 'three';
import { weathered } from './sky.js';
import { WATER_GLSL } from './water.js';
import { BOARD, GRID, HEX_GLSL } from './land.js';

export class Sea {
  constructor(scene, renderer, land) {
    const N = land.near, omaha = land.scn === 'omaha', t = new THREE.DataTexture(Float32Array.from(N.y, (y) => Math.max(0, -y)), N.gw, N.gh, THREE.RedFormat, THREE.FloatType);
    t.minFilter = t.magFilter = renderer.extensions.has('OES_texture_float_linear') ? THREE.LinearFilter : THREE.NearestFilter; t.needsUpdate = true;
    const m = weathered(new THREE.MeshStandardMaterial({ roughness: 1, transparent: true }), { key: 'sea', uniforms: { uDepth: { value: t }, uAt: { value: new THREE.Vector4(N.x0, N.z0, 1 / N.w, 1 / N.h) }, /* at Omaha the picture's shallows end in the north */ uOmaha: { value: omaha ? 1 : 0 }, uCold: { value: land.snow ? 1 : 0 }, uBank: { value: (land.bank || land.bankFar).texture }, uRun: { value: land.bank ? 1 : 0 }, uBoard: { value: new THREE.Vector2(GRID[0] - 1, GRID[1] - 1) }, uHex: { value: null } },
      fsHead: `${HEX_GLSL} ${WATER_GLSL} uniform sampler2D uDepth, uBank; uniform float uRun; uniform vec4 uAt; uniform float uOmaha, uCold; float foam, wind, depth;`,
      fs: /* glsl */ `
      { float e; vec2 cell; hexInfo(vW.xz, e, cell); if (e < 0.0) discard; }
      vec2 uv = (vW.xz - uAt.xy) * uAt.zw, off = max(max(-uv, uv - 1.0), 0.0); float out_ = max(off.x, off.y); depth = mix(max(texture2D(uDepth, uv).r, uOmaha * 2.0 * smoothstep(0.72, 0.8, 1.0 - uv.y)), 4.0, smoothstep(0.0, 0.5, out_));
      vec2 one = uAt.zw; float slope = length(vec2(texture2D(uDepth, uv + vec2(one.x, 0.0)).r - texture2D(uDepth, uv - vec2(one.x, 0.0)).r, texture2D(uDepth, uv + vec2(0.0, one.y)).r - texture2D(uDepth, uv - vec2(0.0, one.y)).r)) * 0.5; // so that the edge is as wide on a flat as on a steep shore
      wind = gust(vW.xz); vec3 body = mix(vec3(0.2, 0.24, 0.16), vec3(0.055, 0.15, 0.135), 1.0 - exp(-depth * 3.0)); body = mix(body, mix(vec3(0.014, 0.066, 0.08), vec3(0.022, 0.044, 0.058), uCold), 1.0 - exp(-depth * 0.8));
      float nn = texture2D(uNoise, vW.xz * 0.09 + uTime * 0.004).r, roll = fract(depth * 1.7 + uTime * 0.07 + nn * 0.3), shoal = 1.0 - smoothstep(0.08, 0.5, depth);
      foam = smoothstep(0.78, 0.95, roll) * (1.0 - smoothstep(0.95, 1.0, roll)) * shoal * smoothstep(0.42, 0.62, nn + 0.1) * 0.8 + (1.0 - smoothstep(0.0, 0.5 + 0.7 * nn, depth / max(slope, 0.03))) * 0.75; foam *= step(out_, 0.0);
      { vec2 q = vW.xz * vec2(0.17, 0.06) + uTime * vec2(0.02, 0.004); float cap = texture2D(uNoise, q).g * 0.6 + texture2D(uNoise, q * 2.7 + 0.4).b * 0.4; foam = max(foam, smoothstep(0.76, 0.86, cap + 0.05 * wind) * wind * smoothstep(0.6, 1.4, depth) * 0.4 * (1.0 - smoothstep(60.0, 190.0, distance(vW, cameraPosition)))); } // a few white crests where the wind is up
      diffuseColor = vec4(mix(body, vec3(0.8, 0.84, 0.84), foam), clamp(0.4 + depth * 2.4 + foam, 0.0, 1.0) * (1.0 - uRun * step(out_, 0.0) * texture2D(uBank, uv).g * (1.0 - smoothstep(0.3, 0.9, depth)))); // a river stays on top until the sea is deep`,
      norm: 'vec3 up = waterUp(vW.xz, 0.2 + 0.12 * wind); { vec2 q = vW.xz + (texture2D(uNoise, vW.xz * 0.013).rg - 0.5) * 26.0; float k = 0.045 * smoothstep(0.2, 1.6, depth) * (1.0 - 0.6 * smoothstep(90.0, 330.0, distance(vW, cameraPosition))); up = normalize(up + vec3(0.92, 0.0, 0.39) * k * cos(dot(q, vec2(0.92, 0.39)) * 0.72 - uTime * 0.9) + vec3(0.7, 0.0, -0.71) * k * 0.6 * cos(dot(q, vec2(0.7, -0.71)) * 1.13 - uTime * 1.2)); } /* the swell */ normal = normalize((viewMatrix * vec4(up, 0.0)).xyz);',
      last: 'outgoingLight = mix(waterSky(outgoingLight, vW, up, wind, 1.0 - 0.45 * cloudAt(vW.xz)), outgoingLight, foam);' });
    this.mesh = new THREE.Mesh(new THREE.PlaneGeometry(BOARD[0], BOARD[1]).rotateX(-Math.PI / 2), m); this.mesh.position.set(BOARD[0] / 2, 0, BOARD[1] / 2); this.mesh.receiveShadow = true; this.mesh.renderOrder = 1; scene.add(this.mesh);
  }
}
