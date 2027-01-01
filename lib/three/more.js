// Vehicles and aircraft that were made in Blender from the start (tools/blender). Until a file has come from the server, or where none can
// be had, the nearest relative that lib/three can build by itself stands in for it.
import { TANKS } from './tanks.js';
import { CARS } from './cars.js';
import { EARLY } from './early.js';
import { LATE } from './late.js';
import { PLANES } from './planes.js';

const E = { ...EARLY.tanks, ...EARLY.cars }, L = { ...LATE.tanks, ...LATE.cars };
export const MORE = {
  tanks: {
    r_t60: TANKS.r_t70, r_kv2: E.r_kv1, r_su85: TANKS.r_su122, r_su100: TANKS.r_su122, r_su152: L.r_isu, r_su76: TANKS.r_t70,
    g_pz1: E.g_pz2, g_35t: E.g_38t, g_mard: E.g_38t, g_wespe: E.g_pz2, g_jp4: L.g_hetz, g_jpth: L.g_hetz,
    u_m10: TANKS.u_m18, u_m5: E.b_mk6, u_m24: TANKS.u_m4, b_ach: TANKS.u_m18, b_stu: E.b_mk6, b_sex: TANKS.u_m7, b_crom: L.b_cru, b_a13: L.b_cru, b_val: E.b_mat,
    g_ferd: TANKS.g_tiger, g_brum: TANKS.g_stug, h_tur: TANKS.g_pz4, r_t34a: TANKS.r_t34, r_t28: E.r_t26, r_m4w: TANKS.u_m4, r_val: E.b_mat, r_stu: E.b_mk6, u_m4w: TANKS.u_m4, u_m36: TANKS.u_m18, b_a10: L.b_cru, b_a10i: L.b_cru, b_mat1: E.b_mat, i_m11: L.i_m13, f_fcm: E.f_h39,
    g_231: CARS.g_222, g_232: CARS.g_222, g_puma: CARS.g_222, b_daim: L.b_hum, b_mh: L.b_hum,
    u_m26: TANKS.u_m4, u_m4j: TANKS.u_m4, u_lee: TANKS.u_m4, r_lee: TANKS.u_m4, r_chu: L.b_chu, r_chup: L.b_chu, b_croc: L.b_chu, b_stag: L.b_hum, b_loc: E.b_mk6,
    r_isu122: L.r_isu, r_kv1s: E.r_kv1, r_t35: E.r_t26, r_bt5: E.r_bt7, p_vic: E.p_7tp, g_nas: E.g_pz2, g_hum: E.g_pz2, g_jtig: L.g_tig2, g_luchs: E.g_pz2,
    r_kv85: E.r_kv1, r_t38: E.r_t26, p_ft: E.p_7tp, b_arc: E.b_mat, b_bis: E.b_mat, u_m8h: E.b_mk6, u_gmc: TANKS.u_m7, h_tol: E.g_38t, h_zri: TANKS.g_stug, g_pj1: E.g_pz2, g_pj1d: E.g_pz2, g_stig: TANKS.g_tiger, g_wirb: TANKS.g_pz4,
    b_rr: L.b_hum, b_aec: L.b_hum, b_com: L.b_cru, b_tet: E.b_mk6, u_m12: TANKS.u_m7, g_bis: E.g_pz2, g_mar2: E.g_pz2, g_gri: E.g_38t, g_jp48: L.g_hetz, i_s47: L.i_m13, h_nim: TANKS.g_pz4, r_t31: E.r_t26,
    g_flam: E.g_pz3, g_stuig: TANKS.g_stug, g_38f: CARS.g_pzgren, g_2522: CARS.g_pzgren, g_2341: CARS.g_pzgren, g_lor: CARS.g_pzgren, g_lore: CARS.g_pzgren,
    g_karl: TANKS.g_tiger, g_nbfz: E.g_pz4d || TANKS.g_pz4, g_emil: TANKS.g_tiger, g_flam2: E.g_pz2, g_221: CARS.g_222, g_2521: CARS.g_pzgren,
    g_pz3n: E.g_pz3, g_stuh: TANKS.g_stug, g_ost: TANKS.g_pz4, g_71: CARS.g_pzgren, g_2343: CARS.g_pzgren, g_250: CARS.g_pzgren, g_250e: CARS.g_pzgren,
    g_stu4: TANKS.g_stug, g_mobel: TANKS.g_pz4, g_mar1: E.g_pz2, g_pwerf: CARS.g_pzgren, g_stum: CARS.g_pzgren, g_104: CARS.g_pzgren,
    f_r35: E.f_h39, i_l6: L.i_m13, i_l3: E.b_mk6,
  },
  planes: { b_spit: PLANES.b_hur, u_p51: PLANES.b_kit, r_yak9: PLANES.f_ms, f_d520: PLANES.f_ms, i_g50: PLANES.r_i16, e_24: PLANES.p_11, r_pe2: PLANES.r_il2, g_110: PLANES.g_87, g_he111: PLANES.g_87, g_ju88: PLANES.g_87, g_do17: PLANES.g_87, g_hs129: PLANES.g_87, g_hs123: PLANES.g_87, g_me262: PLANES.g_109, g_109f: PLANES.g_109, g_190d: PLANES.g_109, g_me410: PLANES.g_87, g_ar234: PLANES.g_109, g_do217: PLANES.g_87, g_fw189: PLANES.g_87, g_87g: PLANES.g_87, g_190f: PLANES.g_109, g_ju188: PLANES.g_87, g_he177: PLANES.g_87, g_hs126: PLANES.g_87, g_he162: PLANES.g_109, g_ju52: PLANES.g_87, g_fw200: PLANES.g_87, g_ar196: PLANES.g_87, g_fi156: PLANES.g_87, g_ta152: PLANES.g_109, g_me163: PLANES.g_109 },
};
for (const l of Object.values(MORE)) for (const id in l) if (!l[id]) throw new Error('no stand-in for ' + id);
// their crews, as in seats.js
export const CREWS = {
  lcvp: [['body', 'US', 'serve', 'none', -3.16, 0.74, -0.95, 0], ['body', 'US', 'serve', 'none', -4.62, 0.95, 0.72, 0.05], ['body', 'US', 'wait', 'none', -4.62, 0.95, -0.72, -0.35]], // the coxswain and two gunners, besides the men it carries (seats.js)
  u_dd: [["body","US","wait","none",23.4,13.08,-1.0,0],["body","US","serve","none",23.0,13.08,1.2,0.3],["body","US","wait","none",18,10.8,4.2,-1.2],["body","US","serve","none",12.2,5.8,3.4,-1.2],["body","US","serve","none",12.2,5.8,-3.4,1.2],["body","US","serve","none",-22.1,6.6,1.9,-1.9],["body","US","serve","none",-22.1,6.6,-1.9,1.9],["body","US","wait","none",-23.4,6.6,-1.7,1.2],["body","US","wait","none",39.6,5.92,1.6,0.4],["body","US","wait","none",-6.4,3.37,3.9,-0.6],["body","US","stand","none",-8,3.37,3.6,0.2],["body","US","wait","none",-36.2,3.37,-2.4,2.6]],
  r_su76: [["body","SU","serve","none",-0.95,0.68,-0.62,0],["body","SU","wait","none",-1.35,0.68,0.62,0.4],["body","SU","serve","none",-1.75,0.68,-0.35,0.2]],
  g_mard: [["body","DE","serve","none",-1.35,0.82,-0.44,0],["body","DE","wait","none",-1.62,0.82,0.34,0.3]],
  g_wespe: [["body","DE","serve","none",-1.25,1.16,-0.44,0],["body","DE","wait","none",-1.5,1.16,0.42,0.35]],
  g_hum: [["body","DE","serve","none",-1.35,1.23,-0.72,0],["body","DE","wait","none",-1.62,1.23,0.70,0.35],["body","DE","serve","none",-2.15,1.23,-0.45,0.1]],
  g_nas: [["body","DE","serve","none",-1.05,1.23,-0.72,0],["body","DE","wait","none",-1.35,1.23,0.66,0.3]],
  u_m10: [["turret","US","serve","none",-0.55,-0.62,-0.55,0],["turret","US","wait","none",-0.75,-0.62,0.55,0.2]],
  u_m36: [["turret","US","serve","none",-0.55,-0.62,-0.55,0],["turret","US","wait","none",-0.80,-0.62,0.50,0.2]],
  u_m8h: [["turret","US","serve","none",-0.42,-0.78,-0.40,0],["turret","US","wait","none",-0.55,-0.78,0.36,0.3]],
  u_gmc: [["body","US","serve","none",-1.05,1.12,-0.50,0],["body","US","wait","none",-1.25,1.12,0.50,0.2],["body","US","serve","none",-1.95,1.12,-0.10,0.1]],
  g_pj1: [["body","DE","serve","none",-0.35,0.72,-0.38,0],["body","DE","wait","none",-0.50,0.72,0.38,0.3]],
  b_rr: [["turret","GB","serve","none",-0.12,-0.8,0,0]],
  u_m12: [["body","US","serve","none",-2.05,0.95,-0.75,0],["body","US","wait","none",-2.45,0.95,0.72,0.3]],
  g_bis: [["body","DE","serve","none",-0.35,1.06,-0.55,0],["body","DE","wait","none",-0.55,1.06,0.55,0.3]],
  g_mar2: [["body","DE","serve","none",-0.3,0.88,-0.52,0],["body","DE","wait","none",-0.55,0.88,0.55,0.3]],
  g_mar1: [["body","DE","serve","none",-0.95,0.78,-0.5,0],["body","DE","wait","none",-1.3,0.78,0.3,0.3]],
  g_gri: [["body","DE","serve","none",0.2,0.98,-0.6,0],["body","DE","wait","none",-0.2,0.98,0.6,0.3]],
  i_s47: [["body","IT","serve","none",-0.3,0.4,-0.45,0],["body","IT","wait","none",-0.35,0.4,0.4,0.2]],
  h_nim: [["turret","DE","serve","none",-0.42,-0.62,-0.42,0],["turret","DE","wait","none",-0.62,-0.62,0.42,0.2]],
  g_mobel: [["turret","DE","serve","none",-0.92,0.0,-0.44,0],["turret","DE","wait","none",-1.02,0.0,0.5,0.25],["body","DE","wait","none",1.15,1.73,-0.8,0.1]],
  g_stum: [["body","DE","serve","none",-0.35,0.72,-0.2,0],["body","DE","wait","none",-0.85,0.72,0.38,0.2]],
  g_104: [["turret","DE","serve","none",-0.78,0.06,-0.3,0],["turret","DE","wait","none",-0.55,0.06,0.62,0.2],["body","DE","wait","none",-2.15,1.08,-0.55,0.3]],
  g_ost: [["turret","DE","serve","none",-0.62,-0.56,-0.1,0],["turret","DE","wait","none",-0.1,-0.6,-0.58,0.3]],
  g_karl: [["body","DE","serve","none",-0.4,2.08,1.3,-0.2],["body","DE","wait","none",-2.6,2.08,-1.3,0.3],["body","DE","serve","none",-1.35,1.95,0.62,0]],
  g_emil: [["body","DE","serve","none",-1.35,1.42,-0.45,0],["body","DE","wait","none",-1.9,1.42,0.45,0.3]],
  g_2521: [["body","DE","wait","none",-1.95,0.86,0.35,0.2]],
  g_38f: [["turret","DE","serve","none",-0.66,-0.58,-0.14,0],["turret","DE","wait","none",-0.40,-0.58,-0.64,0.3]],
  g_2522: [["body","DE","serve","none",-1.05,0.86,-0.34,0],["body","DE","wait","none",-1.75,0.86,0.3,0.2]],
  g_2341: [["turret","DE","serve","none",-0.3,-0.88,-0.24,0],["turret","DE","wait","none",-0.3,-0.88,0.28,0.2]],
  g_lor: [["body","DE","serve","none",-1.45,0.96,-0.46,0],["body","DE","wait","none",-1.62,0.96,0.44,0.3]],
  g_lore: [["body","DE","serve","none",-1.45,0.96,-0.46,0],["body","DE","wait","none",-1.62,0.96,0.44,0.3]],
  g_71: [["turret","DE","serve","none",-0.86,0.02,0,0],["turret","DE","wait","none",-0.3,0.02,0.86,0.3],["body","DE","wait","none",-2.1,1.22,-0.8,0.2]],
  g_2343: [["body","DE","serve","none",0.55,0.85,-0.3,0],["body","DE","wait","none",0.1,0.85,0.3,0.2]],
  g_250: [["body","DE","serve","none",-0.42,0.7,-0.08,0],["body","DE","wait","none",-1.45,0.7,0.35,0.3]],
  g_250e: [["body","DE","serve","none",-0.42,0.7,-0.08,0],["body","DE","wait","none",-1.45,0.7,0.35,0.3]],
  g_wirb: [["turret","DE","serve","none",-0.52,-0.62,0,0],["turret","DE","wait","none",-0.30,-0.70,0.52,0.4]],
  b_mh: [["turret","GB","serve","none",-0.10,-0.72,0,0]],
  b_ach: [["turret","GB","serve","none",-0.55,-0.62,-0.55,0],["turret","GB","wait","none",-0.75,-0.62,0.55,0.2]],
  b_sex: [["body","GB","serve","none",0.0,0.9,-0.62,0],["body","GB","wait","none",-0.35,0.9,0.55,0.4],["body","GB","serve","none",-0.7,0.9,-0.45,0.1]],
};
