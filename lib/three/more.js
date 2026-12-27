// Vehicles and aircraft that were made in Blender from the start (tools/blender). Until a file has come from the server, or where none can
// be had, the nearest relative that lib/three can build by itself stands in for it.
import { TANKS } from './tanks.js';
import { EARLY } from './early.js';
import { LATE } from './late.js';
import { PLANES } from './planes.js';

const E = { ...EARLY.tanks, ...EARLY.cars }, L = { ...LATE.tanks, ...LATE.cars };
export const MORE = {
  tanks: {
    r_t60: TANKS.r_t70, r_kv2: E.r_kv1, r_su85: TANKS.r_su122, r_su100: TANKS.r_su122, r_su152: L.r_isu, r_su76: TANKS.r_t70,
    g_pz1: E.g_pz2, g_35t: E.g_38t, g_mard: E.g_38t, g_wespe: E.g_pz2, g_jp4: L.g_hetz, g_jpth: L.g_hetz,
    u_m10: TANKS.u_m18, u_m5: E.b_mk6, u_m24: TANKS.u_m18, b_ach: TANKS.u_m18, b_stu: E.b_mk6, b_sex: TANKS.u_m7, b_crom: L.b_cru, b_a13: L.b_cru, b_val: E.b_mat,
    f_r35: E.f_h39, i_l6: L.i_m13, i_l3: E.b_mk6,
  },
  planes: { b_spit: PLANES.b_hur, u_p51: PLANES.b_kit, r_yak9: PLANES.f_ms, f_d520: PLANES.f_ms, i_g50: PLANES.r_i16, e_24: PLANES.p_11, r_pe2: PLANES.r_il2, g_110: PLANES.g_87 },
};
for (const l of Object.values(MORE)) for (const id in l) if (!l[id]) throw new Error('no stand-in for ' + id);
// their crews, as in seats.js
export const CREWS = {
  r_su76: [["body","SU","serve","none",-0.95,1.01,-0.62,0],["body","SU","wait","none",-1.35,1.01,0.62,0.4],["body","SU","serve","none",-1.75,1.01,-0.35,0.2]],
  g_mard: [["body","DE","serve","none",-1.2,1.11,-0.6,0],["body","DE","wait","none",-1.35,1.11,0.58,0.3]],
  g_wespe: [["body","DE","serve","none",-1.25,1.46,-0.62,0],["body","DE","wait","none",-1.5,1.46,0.6,0.35]],
  u_m10: [["turret","US","serve","none",-0.55,-0.62,-0.55,0],["turret","US","wait","none",-0.75,-0.62,0.55,0.2]],
  b_ach: [["turret","GB","serve","none",-0.55,-0.62,-0.55,0],["turret","GB","wait","none",-0.75,-0.62,0.55,0.2]],
  b_sex: [["body","GB","serve","none",0.0,1.13,-0.62,0],["body","GB","wait","none",-0.35,1.13,0.55,0.4],["body","GB","serve","none",-0.7,1.13,-0.45,0.1]],
};
