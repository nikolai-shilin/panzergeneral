// The models made in Blender (tools/blender). public/models/<id>.bin holds the shapes, each wheel, track link and bogie once with
// the places where it stands, and <id>.webp their sheet: the surface's normals, the light that reaches it and its worn edges.
import * as THREE from 'three';
import { POSES, skin, grip, J } from './poses.js';

// what one army had from another: the same file, in its own paint
export const SAME = { t_t34: 'r_t3485', c_t34: 'r_t3485', t_il2: 'r_il2', e_cav: 'p_cav', y_cav: 'p_cav', e_37: 'p_37', y_37: 'p_37', c_37: 'p_37', e_65: 'p_75', e_75: 'p_75', y_75: 'p_75', t_75: 'p_75', e_aa: 'r_61k', y_40: 'p_40', t_37: 'r_61k', c_aa: 'r_61k', t_47: 'r_45', c_zis: 'r_zis', c_75: 'g_lefh', truck_GR: 'truck_IT', truck_YP: 'truck_IT', truck_YU: 'truck_FR', truck_CS: 'truck_SU', g_232: 'g_231', b_a10i: 'b_a10', r_chup: 'r_chu', g_pj1d: 'g_pj1', g_250e: 'g_250', g_lore: 'g_lor' };
const file = (id) => SAME[id] || id;
export const BAKED = new Set([...Object.keys(SAME), 'g_karl', 'g_nbfz', 'g_emil', 'g_flam2', 'g_221', 'g_2521', 'g_ju52', 'g_fw200', 'g_ar196', 'g_fi156', 'g_ta152', 'g_me163', 'g_flam', 'g_stuig', 'g_38f', 'g_2522', 'g_2341', 'g_lor', 'g_87g', 'g_190f', 'g_ju188', 'g_he177', 'g_hs126', 'g_he162', 'g_109f', 'g_190d', 'g_me410', 'g_ar234', 'g_do217', 'g_fw189', 'g_pz3n', 'g_stuh', 'g_ost', 'g_71', 'g_2343', 'g_250', 'b_rr', 'b_aec', 'b_com', 'b_tet', 'u_m12', 'g_bis', 'g_mar2', 'g_gri', 'g_jp48', 'i_s47', 'h_nim', 'r_t31', 'g_he111', 'g_ju88', 'g_do17', 'g_hs129', 'g_hs123', 'g_me262', 'g_stu4', 'g_mobel', 'g_mar1', 'g_pwerf', 'g_stum', 'g_104', 'r_kv85', 'r_t38', 'p_ft', 'b_arc', 'b_bis', 'u_m8h', 'h_tol', 'h_zri', 'g_pj1', 'g_stig', 'g_wirb', 'u_gmc', 'u_m26', 'u_m4j', 'u_lee', 'b_loc', 'b_stag', 'b_croc', 'r_isu122', 'r_kv1s', 'r_t35', 'r_bt5', 'r_lee', 'r_chu', 'p_vic', 'g_nas', 'g_hum', 'g_jtig', 'g_luchs', 'g_231', 'g_puma', 'g_ferd', 'g_brum', 'h_tur', 'r_t34a', 'r_t28', 'r_m4w', 'r_val', 'r_stu', 'u_m4w', 'u_m36', 'b_daim', 'b_mh', 'b_a10', 'b_mat1', 'i_m11', 'f_fcm', 'y_r35', 't_stu', 'c_38', 'y_109', 'i_87', 's_yp', 'b_17', 'b_25', 'b_25pdr', 'b_2pdr', 'b_40', 'b_6pdr', 'b_a13', 'b_ach', 'b_car', 'b_chu', 'b_crom', 'b_cru', 'b_ff', 'b_gra', 'b_hum', 'b_hur', 'b_kit', 'b_mat', 'b_mk6', 'b_sex', 'b_she', 'b_spit', 'b_stu', 'b_typ', 'b_val', 'e_24', 'f_25', 'f_40', 'f_75', 'f_b1', 'f_d520', 'f_h39', 'f_ms', 'f_p178', 'f_r35', 'f_s35', 'g_109', 'g_109e', 'g_110', 'g_190', 'g_222', 'g_222e', 'g_35t', 'g_37', 'g_38t', 'g_50', 'g_87', 'g_87b', 'g_88', 'g_88e', 'g_hetz', 'g_jp4', 'g_jpth', 'g_lefh', 'g_lefhe', 'g_mard', 'g_pak', 'g_pz1', 'g_pz2', 'g_pz3', 'g_pz3j', 'g_pz4', 'g_pz4d', 'g_pz4f', 'g_pz5', 'g_pzgren', 'g_sch', 'g_stug', 'g_stugb', 'g_tig2', 'g_tiger', 'g_werfer', 'g_wespe', 'i_47', 'i_75', 'i_ab', 'i_g50', 'i_l3', 'i_l6', 'i_m13', 'i_mc', 'i_sem', 'lcvp', 'n_37', 'n_76', 'n_t34', 'p_11', 'p_23', 'p_37', 'p_40', 'p_75', 'p_7tp', 'p_cav', 'p_tks', 'r_45', 'r_61k', 'r_ba10', 'r_ba64', 'r_bm13', 'r_bt7', 'r_i16', 'r_il2', 'r_is2', 'r_isu', 'r_kv1', 'r_kv2', 'r_la5', 'r_m30', 'r_pe2', 'r_su100', 'r_su122', 'r_su152', 'r_su76', 'r_su85', 'r_t26', 'r_t34', 'r_t3485', 'r_t60', 'r_t70', 'r_yak9', 'r_zis', 's_de', 's_fi', 's_fj', 's_fr', 's_gb', 's_it', 's_pl', 's_rd', 's_su', 's_t_de', 's_t_fr', 's_t_gb', 's_t_it', 's_t_pl', 's_t_su', 's_t_us', 's_us', 's_vs', 'truck_DE', 'truck_FI', 'truck_FR', 'truck_GB', 'truck_IT', 'truck_PL', 'truck_SU', 'truck_US', 'u_57', 'u_arminf', 'u_dd', 'u_m10', 'u_m16', 'u_m18', 'u_m2', 'u_m24', 'u_m4', 'u_m5', 'u_m7', 'u_m8', 'u_p47', 'u_p51']);
const ready = {}, coming = {};
export const told = new Set(); // who wants to know when a model has come
export const baked = (id) => ready[file(id)];

// a phone has little memory for pictures and a small screen: there the pictures are used at half their size
export const saving = { on: false };
function halved(t) { const { width: w, height: h } = t.image, c = Object.assign(document.createElement('canvas'), { width: w / 2, height: h / 2 }), x = c.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(t.image, 0, 0, w / 2, h / 2); t.image = c; return t; }
async function unzip(res) { return new Response(res.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); }
export async function loadBaked(ids, base = './models/') {
  await Promise.all([...new Set(ids)].filter((id) => BAKED.has(id)).map(file).map((id) => (coming[id] ||= (async () => {
    const pic = (n) => new THREE.TextureLoader().loadAsync(`${base}${n}.webp`).then((t) => (saving.on ? halved(t) : t)), [buf, sheet, more] = await Promise.all([fetch(`${base}${id}.bin`).then((r) => { if (!r.ok) throw new Error(r.status); return unzip(r); }), pic(id), pic(id + (id.startsWith('s_') ? '-c' : '-d'))]); useBaked(id, buf, sheet, more);
  })().catch((e) => { delete coming[id]; console.warn('model', id, e.message); }))));
}
export function useBaked(id, buf, sheet = new THREE.Texture(), more = null) { // more: the colours of a soldier, or the dust and wear of a vehicle
  const n = new DataView(buf).getUint32(0, true), head = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, n))), T = { int16: Int16Array, uint16: Uint16Array, uint32: Uint32Array, int8: Int8Array, uint8: Uint8Array };
  const man = id.startsWith('s_'); if (more) { more.colorSpace = man ? THREE.SRGBColorSpace : THREE.NoColorSpace; more.anisotropy = 4; head[man ? 'tint' : 'worn'] = more; } sheet.colorSpace = THREE.NoColorSpace; sheet.anisotropy = 4; sheet.needsUpdate = !!sheet.image;
  head.get = (k) => { const a = head.arrays[k]; return a && new T[a[0]](buf, 4 + n + a[1], a[2]); }; head.sheet = sheet; ready[id] = head; for (const q of [id, ...Object.keys(SAME).filter((k) => SAME[k] === id)]) for (const f of told) f(q); return head;
}

const UV = 65535 / 16384; // the sheet's coordinates are kept in 16 bits; the shader stretches them back
export const SHEET = `#define SHEET_UV ${UV.toFixed(6)}\n`;
// one layer (body, turret) of a model at one level, everything in its place
function layer(H, level, name) {
  const L = H.parts.filter((p) => p.level === level && p.layer === name); if (!L.length) return null; const E = H.grain || 4000; let N = 0, I = 0; const times = (p) => p.at?.length || (p.group === 'half' ? 2 : 1); for (const p of L) { N += p.n * times(p); I += p.t * 3 * times(p); }
  const P = new Float32Array(N * 3), Q = new Int8Array(N * 4), U = new Uint16Array(N * 2), C = new Uint16Array(N * 4), K = new Float32Array(N), M = new Float32Array(N * 4), X = new (N > 65535 ? Uint32Array : Uint16Array)(I); let v = 0, i = 0;
  for (const p of L) {
    const [pos, nor, uv, col, idx, sh] = ['p', 'n', 'u', 'c', 'i', 's'].map((k) => H.get(p.name + k)), step = H.get(p.name + 'm'), many = times(p), mark = p.move;
    for (let c = 0; c < many; c++) {
      const flip = !p.at && c === 1, m = p.at ? p.at[c] : [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, flip ? -1 : 1, 0], turned = m[0] * (m[5] * m[10] - m[6] * m[9]) - m[1] * (m[4] * m[10] - m[6] * m[8]) + m[2] * (m[4] * m[9] - m[5] * m[8]) < 0, mv = p.moves?.[c] || mark, to = mv?.[0] === 'next' ? p.at[c + mv[1]] : null;
      for (let k = 0; k < p.n; k++) {
        const x = pos[k * 3] / E, y = pos[k * 3 + 1] / E, z = pos[k * 3 + 2] / E, a = nor[k * 3], b = nor[k * 3 + 1], d = nor[k * 3 + 2], w = v + k, X0 = m[0] * x + m[1] * y + m[2] * z + m[3], Y0 = m[4] * x + m[5] * y + m[6] * z + m[7], Z0 = m[8] * x + m[9] * y + m[10] * z + m[11], s = sh ? sh[c * p.n + k] / 255 : 1;
        P[w * 3] = X0; P[w * 3 + 1] = Y0; P[w * 3 + 2] = Z0; Q[w * 4] = m[0] * a + m[1] * b + m[2] * d; Q[w * 4 + 1] = m[4] * a + m[5] * b + m[6] * d; Q[w * 4 + 2] = m[8] * a + m[9] * b + m[10] * d;
        U[w * 2] = uv[k * 2]; U[w * 2 + 1] = uv[k * 2 + 1]; for (let q = 0; q < 3; q++) C[w * 4 + q] = (col[k * 4 + q] / 255) ** 2 * s * 65535; K[w] = H.paints[col[k * 4 + 3]] + (name === 'turret' ? 2 : 0); // a turret rides high, out of the mud
        if (to) { M[w * 4] = to[0] * x + to[1] * y + to[2] * z + to[3] - X0; M[w * 4 + 1] = to[4] * x + to[5] * y + to[6] * z + to[7] - Y0; M[w * 4 + 2] = 0; M[w * 4 + 3] = 2 + mv[2]; } else if (mv) for (let q = 0; q < 4; q++) M[w * 4 + q] = mv[q]; else if (step) { for (let q = 0; q < 3; q++) M[w * 4 + q] = step[k * 3 + q] / E; M[w * 4 + 3] = -3; }
      }
      for (let k = 0; k < idx.length; k += 3) { X[i++] = v + idx[k]; X[i++] = v + idx[k + (turned ? 2 : 1)]; X[i++] = v + idx[k + (turned ? 1 : 2)]; }
      v += p.n;
    }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(Q, 4, true)); g.setAttribute('uv', new THREE.BufferAttribute(U, 2, true)); g.setAttribute('color', new THREE.BufferAttribute(C, 4, true)); g.setAttribute('paint', new THREE.BufferAttribute(K, 1)); g.setAttribute('move', new THREE.BufferAttribute(M, 4)); g.setIndex(new THREE.BufferAttribute(X, 1)); g.computeBoundingSphere(); return g;
}
export function shape(id, far) { const H = baked(id), l = far ? 'far' : 'near', m = { body: layer(H, l, 'body'), muzzle: H.muzzle, sheet: H.sheet, hatches: H.hatches || [] }, glass = layer(H, l, 'glass'), t = layer(H, l, 'turret'); if (t) { m.turret = t; m.pivot = H.pivot; } if (glass) m.glass = glass; for (const k of ['prop', 'props', 'lead', 'rise', 'stow']) if (H[k] !== undefined) m[k] = H[k]; return m; }
// a man from tools/blender/soldiers.py in a pose: M, where each bone has gone (poses.js); cols, the colours of his army by slot. In the
// file his arms are held out, so what hangs on them is first turned to where poses.js has them at rest
const OUT = 0.72 - 0.12, SLOTS = ['', 'jacket', 'trousers', 'boot', 'helmet', 'pack', 'belt', 'strap', 'leg', 'shirt', 'flap', 'stock'], AWAY = { rifle: 3, smg: 4, mg: 5 };
// ... and his legs are apart, so that neither lay in the other's shade
const LEG = 0.3, about = (m, j, a) => m.clone().multiply(new THREE.Matrix4().makeTranslation(j.x, j.y, j.z)).multiply(new THREE.Matrix4().makeRotationX(a)).multiply(new THREE.Matrix4().makeTranslation(-j.x, -j.y, -j.z));
export const bind = (M, J) => M.map((m, i) => (i < 4 ? m : i < 10 ? about(m, J[i < 7 ? 4 : 7], i < 7 ? -LEG : LEG) : about(m, J[10 + i % 2], i % 2 ? OUT : -OUT)));
export const carries = (id, arm) => ready[id]?.parts.some((p) => p.move === 'arm:' + arm);
// Where every bone is in every pose, for the graphics card: a row for each pose, three points for each bone. After the sixteen bones
// of poses.js come the weapon in his fists and the round a loader carries; a pose without them has them shrunk to nothing.
const ROWS = Object.keys(POSES), ROW = Object.fromEntries(ROWS.map((p, i) => [p, i])), BONES = 18; let table = null;
export const rowOf = (pose) => ROW[pose];
export function bones() {
  if (table) return table; const A = new Float32Array(ROWS.length * BONES * 12);
  ROWS.forEach((name, r) => { const p = POSES[name], M = bind(skin(p), J), none = new THREE.Matrix4().makeScale(0, 0, 0), m = p.grip.clone().add(p.fore).multiplyScalar(0.5); M[16] = p.empty ? none : grip(p); M[17] = name === 'carry' || name === 'stoop' ? new THREE.Matrix4().setPosition(m.x + 0.06, m.y + 0.03, m.z) : none;
    M.forEach(({ elements: e }, b) => { for (let k = 0; k < 3; k++) A.set([e[k], e[k + 4], e[k + 8], e[k + 12]], (r * BONES + b) * 12 + k * 4); }); });
  table = new THREE.DataTexture(A, BONES * 3, ROWS.length, THREE.RGBAFormat, THREE.FloatType); table.needsUpdate = true; return table;
}
// the man as he is in the file, with his bones, his weapon and what else he carries (extra: made in the game)
export function rig(id, level, cols, arm = null, extra = null) {
  const H = ready[id], L = H.parts.filter((p) => p.level === level && (!p.move || p.move === 'load' || p.move === 'arm:' + arm)), Z = extra ? plain(extra) : null, z = Z ? Z.attributes.position.count : 0, N = L.reduce((a, p) => a + p.n, z), tone = SLOTS.map((s) => new THREE.Color(s ? cols[s] : '#ffffff'));
  const P = new Float32Array(N * 3), Q = new Int8Array(N * 4), U = new Uint16Array(N * 2), C = new Uint16Array(N * 4), K = new Float32Array(N), B = new Uint8Array(N * 4), W = new Uint8Array(N * 4), X = []; let v = 0;
  for (const p of L) {
    const [pos, nor, uv, col, idx, bone, slot] = ['p', 'n', 'u', 'c', 'i', 'b', 'k'].map((k) => H.get(p.name + k)), gun = p.move && p.move !== 'load', dz = gun ? AWAY[arm] : 0; for (const q of idx) X.push(v + q); U.set(uv, v * 2);
    for (let k = 0; k < p.n; k++, v++) {
      const t = tone[slot[k]].toArray(); for (let q = 0; q < 3; q++) { P[v * 3 + q] = pos[k * 3 + q] / 4000 - (q === 2 ? dz : 0); Q[v * 4 + q] = nor[k * 3 + q]; C[v * 4 + q] = (col[k * 4 + q] / 255) ** 2 * t[q] * 65535; } K[v] = H.paints[col[k * 4 + 3]];
      if (gun) { B[v * 4] = 16; W[v * 4] = 255; } else for (let q = 0; q < 4; q++) { B[v * 4 + q] = bone[k * 8 + q]; W[v * 4 + q] = bone[k * 8 + 4 + q]; }
    }
  }
  if (Z) { const a = Z.attributes; P.set(a.position.array, v * 3); Q.set(a.normal.array, v * 4); U.set(a.uv.array, v * 2); C.set(a.color.array, v * 4); K.set(a.paint.array, v); for (let i = 0; i < z; i++) { B[(v + i) * 4] = 17; W[(v + i) * 4] = 255; X.push(v + i); } }
  const g = new THREE.BufferGeometry(); for (const [k, a, n, one] of [['position', P, 3], ['normal', Q, 4, true], ['uv', U, 2, true], ['color', C, 4, true], ['paint', K, 1], ['bone', B, 4], ['weight', W, 4, true]]) g.setAttribute(k, new THREE.BufferAttribute(a, n, one)); g.setIndex(new THREE.BufferAttribute(new Uint16Array(X), 1)); return g;
}
// one man in one pose, for pictures of him alone. arm: the weapon in his hands, hand: where it lies
export function manOf(id, level, M, cols, load, arm = null, hand = null) {
  const H = ready[id], L = H.parts.filter((p) => p.level === level && (!p.move || (load && p.move === 'load') || p.move === 'arm:' + arm)), N = L.reduce((a, p) => a + p.n, 0), I = L.reduce((a, p) => a + p.t * 3, 0), e = M.map((m) => m.elements), tone = SLOTS.map((s) => new THREE.Color(s ? cols[s] : '#ffffff'));
  const P = new Float32Array(N * 3), Q = new Int8Array(N * 4), U = new Uint16Array(N * 2), C = new Uint16Array(N * 4), K = new Float32Array(N), X = new Uint16Array(I); let v = 0, i = 0;
  for (const p of L) {
    const [pos, nor, uv, col, idx, bone, slot] = ['p', 'n', 'u', 'c', 'i', 'b', 'k'].map((k) => H.get(p.name + k)); const gun = p.move && p.move !== 'load', dz = gun ? AWAY[arm] : 0; for (const q of idx) X[i++] = v + q;
    for (let k = 0; k < p.n; k++, v++) {
      const x = pos[k * 3] / 4000, y = pos[k * 3 + 1] / 4000, z = pos[k * 3 + 2] / 4000 - dz, a = nor[k * 3], b = nor[k * 3 + 1], c = nor[k * 3 + 2], n = [0, 0, 0], t = tone[slot[k]];
      for (let q = 0; q < 4; q++) { const g = bone[k * 8 + 4 + q] / 255; if (!g) continue; const m = gun ? hand.elements : e[bone[k * 8 + q]]; for (let r = 0; r < 3; r++) { P[v * 3 + r] += g * (m[r] * x + m[4 + r] * y + m[8 + r] * z + m[12 + r]); n[r] += g * (m[r] * a + m[4 + r] * b + m[8 + r] * c); } }
      const l = 127 / (Math.hypot(...n) || 1); for (let r = 0; r < 3; r++) { Q[v * 4 + r] = n[r] * l; C[v * 4 + r] = (col[k * 4 + r] / 255) ** 2 * [t.r, t.g, t.b][r] * 65535; } U[v * 2] = uv[k * 2]; U[v * 2 + 1] = uv[k * 2 + 1]; K[v] = H.paints[col[k * 4 + 3]];
    }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(Q, 4, true)); g.setAttribute('uv', new THREE.BufferAttribute(U, 2, true)); g.setAttribute('color', new THREE.BufferAttribute(C, 4, true)); g.setAttribute('paint', new THREE.BufferAttribute(K, 1)); g.setAttribute('move', new THREE.BufferAttribute(new Float32Array(N * 4), 4)); g.setIndex(new THREE.BufferAttribute(X, 1)); return g;
}
// what dress.js adds is made as before; here it gets a neutral spot of the sheet, so that one material draws the lot
export function plain(g) {
  const n = g.attributes.position.count, q = new THREE.BufferGeometry(), N = new Int8Array(n * 4), C = new Uint16Array(n * 4), a = g.attributes; for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) { N[i * 4 + k] = a.normal.array[i * 3 + k] * 127; C[i * 4 + k] = Math.min(1, a.color.array[i * 3 + k]) * 65535; }
  q.setAttribute('position', a.position); q.setAttribute('normal', new THREE.BufferAttribute(N, 4, true)); q.setAttribute('uv', new THREE.BufferAttribute(new Uint16Array(n * 2).fill(65535), 2, true)); q.setAttribute('color', new THREE.BufferAttribute(C, 4, true)); q.setAttribute('paint', a.paint); q.setAttribute('move', a.move); q.setIndex(new THREE.BufferAttribute(Uint32Array.from({ length: n }, (_, i) => i), 1)); return q;
}
