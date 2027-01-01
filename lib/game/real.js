// Which vehicle really was there. The battles are written down with the types that were first in the game; here stands where some or all of
// them were another type in truth: battle: { type: [another, how many] }, without a number all of them. The other type stands for
// the one it replaces (ALIKE) and differs from it where the real one was better or worse (OWN). docs/battles.md gives the reasons.
export const ALIKE = {
  g_pz1: ['g_pz2', 'Panzer I'], g_35t: ['g_38t', 'Panzer 35(t)'], g_jp4: ['g_stug', 'Panzer IV/70'], g_jpth: ['g_pz5', 'Jagdpanther'], g_110: ['g_87b', 'Bf 110'],
  r_t60: ['r_t70', 'T-60'], r_kv2: ['r_kv1', 'KV-2'], r_su76: ['r_su122', 'SU-76'], r_su85: ['r_t3485', 'SU-85'], r_su100: ['r_t3485', 'SU-100'], r_yak9: ['r_la5', 'Yak-9'], r_pe2: ['r_il2', 'Pe-2'],
  u_m10: ['u_m18', 'M10'], b_ach: ['b_ff', 'Achilles'], b_stu: ['b_cru', 'Stuart'], b_a13: ['b_cru', 'Cruiser Mk IV'], b_crom: ['b_she', 'Cromwell'], b_val: ['b_mat', 'Valentine'], b_spit: ['b_hur', 'Spitfire'],
  g_231: ['g_222e', 'Sd.Kfz. 231'], g_232: ['g_222', 'Sd.Kfz. 231'], g_puma: ['g_222', 'Puma'], g_ferd: ['g_tiger', 'Ferdinand'], g_brum: ['g_stug', 'Brummbär'], h_tur: ['g_pz4', 'Turán'],
  r_t34a: ['r_t34', 'T-34 (1941)'], r_t28: ['r_t26', 'T-28'], r_m4w: ['r_t3485', 'Sherman M4A2 (76)'], r_val: ['r_t70', 'Valentine'], r_stu: ['r_t70', 'Stuart'],
  u_m4w: ['u_m4', 'Sherman (76)'], u_m36: ['u_m18', 'M36'], b_daim: ['b_hum', 'Daimler'], b_mh: ['b_hum', 'Marmon-Herrington'], b_a10: ['b_cru', 'Cruiser Mk II'], b_a10i: ['b_mat', 'Cruiser Mk II'], b_mat1: ['b_mat', 'Matilda I'], i_m11: ['i_m13', 'M11/39'], f_fcm: ['f_h39', 'FCM 36'],
  u_m26: ['u_m4', 'M26 Pershing'], u_m4j: ['u_m4', 'Sherman Jumbo'], u_lee: ['u_m4', 'M3 Lee'], r_lee: ['r_t34', 'M3 Lee'], r_chu: ['b_chu', 'Lend-Lease Churchill'], r_chup: ['r_t34', 'Lend-Lease Churchill'],
  b_croc: ['b_chu', 'Churchill Crocodile'], b_stag: ['b_hum', 'Staghound'], b_loc: ['b_hum', 'M22 Locust'], r_isu122: ['r_isu', 'ISU-122'], r_kv1s: ['r_kv1', 'KV-1S'], r_t35: ['r_t26', 'T-35'], r_bt5: ['r_bt7', 'BT-5'], p_vic: ['p_7tp', 'Vickers E'],
  g_nas: ['g_stug', 'Nashorn'], g_jtig: ['g_pz5', 'Jagdtiger'], g_luchs: ['g_222', 'Panzer II Luchs'],
  r_kv85: ['r_t34', 'KV-85'], r_t38: ['r_ba10', 'T-38'], p_ft: ['p_tks', 'Renault FT'], b_arc: ['b_17', 'Archer'], b_bis: ['b_25pdr', 'Bishop'], u_m8h: ['u_m7', 'M8 Scott'], u_gmc: ['u_57', 'M3 gun half-track'],
  h_tol: ['g_222', 'Toldi IIA'], h_zri: ['g_hetz', 'Zrínyi II'], g_pj1: ['g_37', 'Panzerjäger I'], g_pj1d: ['g_50', 'Panzerjäger I'], g_stig: ['g_werfer', 'Sturmtiger'],
  b_rr: ['b_hum', 'Rolls-Royce'], b_aec: ['b_hum', 'AEC Mk II'], b_com: ['b_she', 'Comet'], b_tet: ['b_hum', 'Tetrarch'], u_m12: ['u_m2', 'M12 155 mm'], i_s47: ['i_47', 'Semovente 47/32'], h_nim: ['g_88e', 'Nimród'], r_t31: ['r_t26', 'T-26 (1931)'],
  g_bis: ['g_lefhe', 'Bison'], g_mar2: ['g_pak', 'Marder II'], g_mar1: ['g_pak', 'Marder I'], g_gri: ['g_lefh', 'Grille'], g_jp48: ['g_stug', 'Jagdpanzer IV'], g_stu4: ['g_stug', 'StuG IV'],
  g_mobel: ['g_88', 'Möbelwagen'], g_pwerf: ['g_werfer', 'Panzerwerfer 42'], g_stum: ['g_222', 'Sd.Kfz. 251/9'], g_104: ['g_88e', 'Sd.Kfz. 10/4'],
  g_he111: ['g_87b', 'He 111'], g_do17: ['g_87b', 'Do 17'], g_hs123: ['g_87b', 'Hs 123'], g_ju88: ['g_87', 'Ju 88'], g_hs129: ['g_87', 'Hs 129'], g_me262: ['g_190', 'Me 262'],
  g_flam: ['g_pz3j', 'Flammpanzer III'], g_stuig: ['g_stugb', 'StuIG 33B'], g_38f: ['g_88', 'Flakpanzer 38(t)'], g_2522: ['g_pak', 'Sd.Kfz. 251/22'], g_2341: ['g_222', 'Sd.Kfz. 234/1'], g_lor: ['g_lefh', '15 cm Lorraine'], g_lore: ['g_lefhe', '15 cm Lorraine'],
  g_87g: ['g_87', 'Ju 87 G'], g_190f: ['g_190', 'Fw 190 F-8'], g_ju188: ['g_190', 'Ju 188'], g_he177: ['g_87', 'He 177'], g_hs126: ['g_87b', 'Hs 126'], g_he162: ['g_109', 'He 162'],
  g_pz3n: ['g_pz3j', 'Panzer III N'], g_stuh: ['g_stug', 'StuH 42'], g_ost: ['g_88', 'Ostwind'], g_71: ['g_88', 'Sd.Kfz. 7/1'], g_2343: ['g_222', 'Sd.Kfz. 234/3'], g_250: ['g_222', 'Sd.Kfz. 250'], g_250e: ['g_222e', 'Sd.Kfz. 250'],
  g_109f: ['g_109e', 'Bf 109 F'], g_190d: ['g_109', 'Fw 190 D-9'], g_me410: ['g_190', 'Me 410'], g_ar234: ['g_190', 'Ar 234'], g_do217: ['g_190', 'Do 217'], g_fw189: ['g_87', 'Fw 189'],
  g_karl: ['g_lefhe', 'Karl 60 cm'], g_nbfz: ['g_pz3', 'Neubaufahrzeug'], g_emil: ['g_pak', 'Sturer Emil'], g_flam2: ['g_pz3', 'Flammpanzer II'], g_221: ['g_222e', 'Sd.Kfz. 221'], g_2521: ['g_88', 'Sd.Kfz. 251/21'],
  g_ju52: ['g_87b', 'Ju 52'], g_fw200: ['g_87b', 'Fw 200 Condor'], g_ar196: ['g_87', 'Ar 196'], g_fi156: ['g_87', 'Fi 156 Storch'], g_ta152: ['g_109', 'Ta 152 H'], g_me163: ['g_109', 'Me 163 Komet'],
  f_r35: ['f_h39', 'Renault R35'], f_d520: ['f_ms', 'Dewoitine D.520'],
};
// How each of them differs from the type it replaces, from its real armour, gun, speed and range (docs/vehicle-numbers.md has those). Same scale as
// TYPES in data.js: def follows the front armour and its slope, hard the shot through armour at 500 m, soft the weight of the shell, init how far
// the gun reaches and how well the crew sees, move the speed across country, fuel the range. What is not named here is as in the other type.
export const OWN = {
  // German
  g_pz1: { cost: 85, init: 5, hard: 2, def: 6 }, g_35t: { cost: 165, move: 5, def: 8, fuel: 40 }, g_luchs: { cost: 150, mc: 'track', move: 7, hard: 5, air: 1, def: 8, fuel: 42 },
  g_231: { cost: 125, def: 7, fuel: 43 }, g_232: { cost: 130, def: 7, fuel: 43 }, g_puma: { cost: 195, init: 8, hard: 11, air: 0, def: 8, fuel: 70 },
  g_jp4: { cost: 285, init: 9, hard: 16, def: 14 }, g_jpth: { cost: 460, soft: 10, hard: 20, close: 3 }, g_nas: { cost: 330, init: 10, soft: 9, hard: 20, def: 8, close: 2, airdef: 5, ammo: 6, fuel: 46 },
  g_ferd: { cost: 530, move: 3, init: 11, soft: 10, hard: 20, def: 22, close: 2, fuel: 28 }, g_jtig: { cost: 620, move: 3, init: 10, soft: 13, hard: 23, def: 23, close: 3, ammo: 5, fuel: 22 },
  g_brum: { cost: 290, init: 5, soft: 15, hard: 10, def: 14, ammo: 5 }, h_tur: { cost: 200, move: 6, init: 7, hard: 10, def: 10, fuel: 38 },
  h_tol: { cost: 160, mc: 'track', move: 7, spot: 3, init: 7, soft: 7, hard: 9, air: 0, def: 8, fuel: 40 }, h_zri: { cost: 265, init: 6, soft: 13, hard: 10, def: 12, ammo: 6, fuel: 44 },
  g_pj1: { cost: 165, move: 5, mc: 'track', init: 8, hard: 10, def: 6, close: 2, airdef: 5, ammo: 7, fuel: 34, truck: false, fixed: false, body: 'hard' }, g_pj1d: { cost: 165, move: 5, mc: 'track', init: 8, soft: 3, hard: 10, close: 2, airdef: 5, ammo: 7, fuel: 34, truck: false, fixed: false, body: 'hard' },
  g_stig: { cost: 520, move: 4, mc: 'track', range: 2, soft: 20, hard: 18, def: 22, close: 3, airdef: 9, ammo: 2, fuel: 24, truck: false, fixed: false, body: 'hard' },
  g_110: { cost: 300, move: 13, init: 7, soft: 9, hard: 7, air: 7, airdef: 8, ammo: 6, fuel: 66 },
  g_bis: { cost: 230, move: 4, mc: 'track', range: 2, soft: 15, hard: 7, def: 6, ammo: 4, fuel: 34, truck: false, body: 'hard' }, g_gri: { cost: 270, move: 5, mc: 'track', range: 2, soft: 15, hard: 8, def: 8, ammo: 4, fuel: 40, truck: false, body: 'hard' },
  g_mar1: { cost: 175, move: 4, mc: 'track', soft: 5, close: 2, airdef: 5, ammo: 6, fuel: 32, truck: false, fixed: false, body: 'hard' }, g_mar2: { cost: 180, move: 5, mc: 'track', soft: 5, def: 7, close: 2, airdef: 5, ammo: 6, fuel: 40, truck: false, fixed: false, body: 'hard' },
  g_jp48: { cost: 255, init: 9, def: 14, ammo: 8, fuel: 44 }, g_stu4: { cost: 235, ammo: 8, fuel: 44 },
  g_mobel: { cost: 215, move: 5, mc: 'track', init: 7, soft: 9, hard: 6, air: 11, def: 9, close: 3, airdef: 10, fuel: 40, truck: false, fixed: false, body: 'hard' }, g_104: { cost: 130, move: 7, mc: 'track', range: 1, init: 7, soft: 8, hard: 4, air: 8, def: 5, close: 3, airdef: 10, ammo: 7, fuel: 42, truck: false, fixed: false, body: 'hard' },
  g_pwerf: { cost: 265, move: 7, mc: 'track', def: 6, close: 2, fuel: 46, truck: false, body: 'hard' }, g_stum: { cost: 165, move: 7, mc: 'track', spot: 3, init: 5, soft: 10, hard: 7, air: 0, def: 7, ammo: 6, fuel: 42 },
  g_he111: { cost: 310, move: 11, init: 3, soft: 15, hard: 8, air: 2, def: 9, airdef: 8, fuel: 80 }, g_do17: { cost: 290, move: 11, init: 5, soft: 13, hard: 7, air: 2, airdef: 8, fuel: 62 }, g_hs123: { cost: 215, move: 8, init: 5, soft: 9, hard: 6, def: 9, ammo: 6, fuel: 46 },
  g_ju88: { cost: 345, move: 12, init: 6, soft: 14, hard: 10, air: 4, def: 9, airdef: 9, fuel: 76 }, g_hs129: { cost: 325, init: 6, soft: 9, hard: 16, air: 3, def: 11, close: 9, airdef: 8, ammo: 5, fuel: 48 }, g_me262: { cost: 480, move: 17, init: 10, soft: 13, hard: 12, air: 15, airdef: 14, ammo: 4, fuel: 56 },
  h_nim: { cost: 190, move: 6, mc: 'track', init: 7, soft: 9, hard: 7, air: 10, def: 7, close: 3, airdef: 10, ammo: 7, fuel: 42, truck: false, fixed: false, body: 'hard' },
  g_flam: { cost: 260, init: 7, soft: 15, hard: 9, close: 5, ammo: 5, fuel: 40 }, g_stuig: { cost: 285, move: 4, range: 1, init: 3, soft: 16, hard: 9, def: 14, ammo: 5, fuel: 30 },
  g_38f: { cost: 145, move: 5, mc: 'track', range: 1, init: 7, soft: 8, hard: 4, air: 8, def: 6, close: 3, airdef: 10, ammo: 7, fuel: 42, truck: false, fixed: false, body: 'hard' }, g_2522: { cost: 185, move: 7, mc: 'track', close: 3, airdef: 5, fuel: 42, truck: false, fixed: false, body: 'hard' },
  g_2341: { cost: 155, def: 8, fuel: 70 }, g_lor: { cost: 260, move: 4, mc: 'track', soft: 14, hard: 8, def: 6, ammo: 4, fuel: 30, truck: false, body: 'hard' }, g_lore: { cost: 255, move: 4, mc: 'track', soft: 14, hard: 8, def: 6, ammo: 4, fuel: 30, truck: false, body: 'hard' },
  g_87g: { cost: 285, move: 9, soft: 7, hard: 17, airdef: 6, fuel: 54 }, g_190f: { cost: 345, soft: 13, air: 8 }, g_ju188: { cost: 360, move: 13, init: 6, soft: 14, hard: 10, air: 4, ammo: 4, fuel: 76 }, g_he177: { cost: 420, move: 13, soft: 17, hard: 9, air: 3, def: 9, airdef: 9, ammo: 3, fuel: 88 },
  g_hs126: { cost: 150, move: 8, spot: 5, soft: 5, hard: 2, airdef: 6, ammo: 3, fuel: 48 }, g_he162: { cost: 400, move: 17, init: 11, soft: 3, hard: 2, air: 14, ammo: 4, fuel: 36 },
  g_pz3n: { cost: 230, init: 7, soft: 12, hard: 9 }, g_stuh: { cost: 250, init: 6, soft: 14, hard: 9, ammo: 6 },
  g_ost: { cost: 225, move: 5, mc: 'track', init: 7, soft: 9, hard: 6, air: 11, def: 10, close: 3, airdef: 10, fuel: 40, truck: false, fixed: false, body: 'hard' }, g_71: { cost: 180, move: 6, mc: 'track', range: 1, init: 7, soft: 10, hard: 4, air: 11, def: 6, close: 3, airdef: 10, fuel: 40, truck: false, fixed: false, body: 'hard' },
  g_2343: { cost: 190, soft: 11, hard: 7, air: 0, def: 8, ammo: 6, fuel: 70 }, g_250: { cost: 105, mc: 'track', move: 8, init: 5, hard: 2, air: 1, close: 5, fuel: 43 }, g_250e: { cost: 100, mc: 'track', move: 8, init: 5, hard: 2, air: 1, close: 5, fuel: 43 },
  g_109f: { cost: 320, init: 10 }, g_190d: { cost: 370, move: 14, init: 11, soft: 5, air: 14, def: 10, fuel: 64 }, g_me410: { cost: 340, move: 13, soft: 11, hard: 10, air: 8, airdef: 9, fuel: 70 }, g_ar234: { cost: 430, move: 17, init: 9, soft: 13, hard: 10, air: 0, airdef: 13, ammo: 4, fuel: 70 },
  g_do217: { cost: 370, move: 12, init: 5, soft: 16, air: 3, airdef: 9, ammo: 4, fuel: 78 }, g_fw189: { cost: 220, move: 9, spot: 5, init: 5, soft: 8, hard: 4, air: 2, def: 9, airdef: 9, ammo: 5, fuel: 56 },
  g_karl: { cost: 540, move: 1, mc: 'track', range: 2, init: 1, soft: 20, hard: 18, def: 6, close: 1, airdef: 3, ammo: 2, fuel: 14, truck: false, fixed: false, body: 'hard' }, g_nbfz: { cost: 195, move: 4, init: 6, soft: 11, hard: 7, def: 8, close: 5, fuel: 30 },
  g_emil: { cost: 390, move: 3, mc: 'track', init: 11, soft: 11, hard: 22, def: 8, close: 2, airdef: 4, ammo: 4, fuel: 34, truck: false, fixed: false, body: 'hard' }, g_flam2: { cost: 185, init: 5, soft: 14, hard: 3, def: 9, close: 5, ammo: 4, fuel: 40 },
  g_221: { cost: 85, init: 5, soft: 4, hard: 1, air: 1, airdef: 6, fuel: 50 }, g_2521: { cost: 175, move: 7, mc: 'track', range: 1, init: 8, soft: 10, hard: 4, air: 11, def: 7, close: 3, airdef: 10, fuel: 42, truck: false, fixed: false, body: 'hard' },
  g_ju52: { cost: 215, move: 8, init: 2, soft: 12, hard: 5, def: 7, airdef: 6, fuel: 66 }, g_fw200: { cost: 330, move: 10, spot: 4, init: 3, soft: 13, hard: 6, air: 3, def: 7, airdef: 8, fuel: 99 }, g_ar196: { cost: 205, move: 8, spot: 5, soft: 7, hard: 5, air: 4, fuel: 56 },
  g_fi156: { cost: 95, move: 5, spot: 5, init: 3, soft: 2, hard: 1, air: 0, airdef: 5, ammo: 3, fuel: 38 }, g_ta152: { cost: 400, move: 15, init: 12, soft: 4, air: 15, def: 10, airdef: 11, fuel: 78 }, g_me163: { cost: 360, move: 18, init: 12, soft: 2, hard: 1, air: 14, airdef: 12, ammo: 2, fuel: 27 },
  // Soviet, with what came by lend-lease
  r_t31: { cost: 95, init: 4, soft: 6, hard: 2, fuel: 36 },
  r_t60: { cost: 95, soft: 5, hard: 4, def: 8 }, r_bt5: { cost: 145, def: 6, fuel: 40 }, r_t28: { cost: 215, soft: 11, def: 10, close: 4 }, r_t35: { cost: 230, move: 4, init: 4, soft: 12, def: 10, airdef: 8, fuel: 30 },
  r_t34a: { cost: 225, init: 6, hard: 10 }, r_kv1s: { cost: 325, move: 5, def: 16, fuel: 38 }, r_kv2: { cost: 370, move: 3, init: 4, soft: 15, hard: 13, ammo: 4, fuel: 30 },
  r_su76: { cost: 195, soft: 10, hard: 10, def: 8, airdef: 5, ammo: 7 }, r_su85: { cost: 265, soft: 9, def: 13, close: 2 }, r_su100: { cost: 340, init: 10, soft: 11, hard: 19, def: 15, close: 2, ammo: 6, fuel: 44 }, r_isu122: { cost: 400, init: 6, soft: 13, hard: 18, ammo: 5 },
  r_m4w: { cost: 280, init: 10, def: 13, airdef: 10, fuel: 40 }, r_val: { cost: 235, move: 4, init: 6, hard: 11, def: 16, fuel: 36 }, r_stu: { cost: 155, move: 7, init: 7, soft: 7, hard: 8, air: 1, fuel: 38 },
  r_lee: { cost: 235, move: 5, init: 6, soft: 11, airdef: 8, fuel: 44 }, r_chu: { cost: 320, soft: 7, hard: 12 }, r_chup: { cost: 320, move: 4, soft: 7, hard: 12, def: 18, close: 5, fuel: 34 },
  r_kv85: { cost: 350, move: 5, init: 8, soft: 10, hard: 14, def: 16, airdef: 10, ammo: 7, fuel: 38 }, r_t38: { cost: 70, move: 5, mc: 'track', spot: 3, init: 4, soft: 5, hard: 2, def: 5, close: 2, airdef: 6, fuel: 36 },
  r_yak9: { cost: 295, move: 13, air: 12 }, r_pe2: { cost: 335, move: 13, soft: 12, hard: 9, def: 9, close: 9, airdef: 9, fuel: 64 },
  // American
  u_lee: { cost: 235, move: 5, init: 6, soft: 11, airdef: 8, fuel: 44 }, u_m4w: { cost: 270, init: 8, soft: 9, hard: 14 }, u_m4j: { cost: 320, move: 5, def: 17, fuel: 42 }, u_m26: { cost: 440, move: 5, init: 10, soft: 11, hard: 18, def: 17, close: 5, ammo: 7, fuel: 38 },
  u_m10: { cost: 235, move: 6, init: 9, soft: 7, hard: 14, def: 11, fuel: 52 }, u_m36: { cost: 290, move: 6, soft: 8, hard: 17, def: 11, fuel: 48 },
  u_m8h: { cost: 200, move: 7, spot: 2, range: 2, init: 5, soft: 10, hard: 7, close: 3, fixed: false }, u_gmc: { cost: 170, move: 7, mc: 'wheel', init: 7, soft: 8, hard: 10, def: 7, close: 2, airdef: 5, fuel: 48, truck: false, fixed: false, body: 'hard' },
  u_m12: { cost: 330, move: 5, mc: 'track', soft: 15, hard: 9, def: 7, ammo: 4, fuel: 42, truck: false, body: 'hard' },
  // British
  b_rr: { cost: 90, init: 5, soft: 5, hard: 3, air: 0, def: 5, fuel: 44 }, b_aec: { cost: 190, move: 8, init: 7, soft: 5, hard: 12, def: 9, fuel: 56 }, b_tet: { cost: 135, mc: 'track', move: 8, spot: 3, init: 7, soft: 5, hard: 10, air: 0, fuel: 38 }, b_com: { cost: 380, move: 7, init: 10, hard: 16, def: 15, fuel: 44 },
  b_a10: { cost: 150, move: 5, def: 8, fuel: 36 }, b_a10i: { cost: 150, move: 5, hard: 10, def: 8, close: 3, airdef: 8, fuel: 36 }, b_a13: { cost: 165, def: 8, fuel: 36 }, b_stu: { cost: 170, move: 8, soft: 7, hard: 8, air: 1, fuel: 36 },
  b_mat1: { cost: 160, move: 3, init: 4, soft: 5, hard: 2, def: 17, fuel: 30 }, b_val: { cost: 265, def: 16, fuel: 36 }, b_crom: { cost: 250, move: 7, init: 8, fuel: 48 }, b_croc: { cost: 400, soft: 16, def: 20, ammo: 5, fuel: 30 },
  b_ach: { cost: 300, soft: 7, def: 11, close: 2, airdef: 7, fuel: 50 }, b_loc: { cost: 130, mc: 'track', move: 7, init: 7, hard: 8, fuel: 40 }, b_stag: { cost: 165, init: 7, soft: 7, hard: 8, air: 2, def: 9, fuel: 62 }, b_daim: { cost: 145, init: 7, soft: 5, hard: 10, air: 0 }, b_mh: { cost: 105, soft: 5, hard: 3, def: 6 },
  b_arc: { cost: 265, move: 4, mc: 'track', def: 9, close: 2, airdef: 5, fuel: 38, truck: false, fixed: false, body: 'hard' }, b_bis: { cost: 230, move: 3, mc: 'track', range: 2, init: 2, def: 10, airdef: 7, ammo: 5, fuel: 32, truck: false, body: 'hard' },
  b_spit: { cost: 330, move: 14, init: 10, air: 13, airdef: 11, fuel: 60 },
  // French, Italian and Polish
  i_s47: { cost: 135, move: 5, mc: 'track', def: 7, close: 2, ammo: 7, fuel: 38, truck: false, fixed: false, body: 'hard' },
  f_r35: { cost: 170, move: 4, fuel: 34 }, f_fcm: { move: 4, hard: 5, fuel: 44 }, f_d520: { cost: 295, move: 13, init: 9, air: 12, fuel: 66 }, i_m11: { cost: 135, init: 4, soft: 7, hard: 6, def: 8 }, p_vic: { cost: 150, init: 6, soft: 8, hard: 7, fuel: 42 },
  p_ft: { cost: 80, move: 2, spot: 2, init: 3, soft: 6, def: 7, fuel: 20 },
};
// 'battle:how many@whose', the last where only the units of one formation had it
const only = (from, to, battles, n) => battles.split(' ').map((b) => { const [a, who] = b.split('@'), [id, k] = a.split(':'); return [id, from, to, +k || n, who]; });
const LIST = [
  // Poland, Norway and France: half of the light tanks were the Panzer I; the 1st and 6th Panzer Divisions and the light divisions had the 35(t)
  only('g_pz2', 'g_pz1', 'mokra:4 jordanow:5 piotrkow:2 brzesc:2 tomaszow:2 tuchola:2 kvam:2 sedan:2 dinant:1 gembloux:1 calais:1 hannut:1 rethel:1 amiens:1 tobruk41:1'), only('g_38t', 'g_35t', 'montherme raseiniai luga'),
  only('g_87b', 'g_110', 'warsaw:1 mlawa:1 modlin:1 kvam dinant'),
  only('f_h39', 'f_r35', 'gembloux:1 abbeville:3 amiens:1 rethel:1'), only('f_ms', 'f_d520', 'sedan stonne'),
  only('b_cru', 'b_a10', 'bedafomm:1 abbeville:1'), only('b_cru', 'b_a13', 'abbeville:1 halfaya:2'), only('r_kv1', 'r_kv2', 'luga:1'),
  // the desert: Stuarts of the 4th Armoured Brigade, Valentines of the army tank brigades, Spitfires from 1942
  only('b_cru', 'b_stu', 'sidirezegh:4 knightsbridge:2 ruweisat:1 alamhalfa:2 alamein:1'), only('b_mat', 'b_val', 'sidirezegh:2 knightsbridge:2 ruweisat alamhalfa thala'), only('b_hur', 'b_spit', 'alamein tebaga longstop primosole salerno termoli sangro garigliano cassino coriano'),
  // Russia 1942 and 1943: the T-60 was still half of the light tanks
  only('r_t70', 'r_t60', 'sukhinichi demyansk barvinkove voronezh:1 kalach:4 abganerovo vertyachy:1 kotluban:4 rzhev pogoreloye:1 sinyavino tractor bely:2 velikiyeluki:1 kletskaya:4 verkhnekumsky:1 tatsinskaya:4 iskra pavlograd:2 krasnybor ostrogozhsk:2'),
  only('r_la5', 'r_yak9', 'ponyri kharkov kyiv brusilov korsun bobruisk studzianki debrecen iasi budapest vienna poznan halbe'), only('r_il2', 'r_pe2', 'kotluban:1 ring:1 bukrin:1 kyiv:1 bobruisk:1 vitebsk:1 brody:1 taliihantala:1 debrecen:1 budapest:1 vienna:1 konigsberg:1 seelow:1 halbe:1 balaton:1 szekesfehervar:1'),
  // from 1944 the SU-76 went with the infantry, SU-85 and at last SU-100 with the tanks
  only('r_su122', 'r_su76', 'korsun:1 debrecen:1 bicske szekesfehervar:1 budapest hron balaton:1 vienna bobruisk:1 radzymin studzianki:1 poznan:1 konigsberg seelow:1 halbe:2'), only('r_t3485', 'r_su85', 'torda:1 debrecen:1 nyiregyhaza:2 kamianets:2 borisov:2 vilnius:1 brody:2 sandomierz:2 iasi:1 radzymin:2 siauliai:1 memel:2'), only('r_t3485', 'r_su100', 'balaton:2 vienna:2 orechov:1 seelow:1'),
  // the west and the last year in the east
  only('g_stug', 'g_jp4', 'clervaux krinkelt:1 bastogne:1 celles:1 houffalize debrecen:1 szekesfehervar:1 balaton:1 hron:1 seelow'), only('g_pz5', 'g_jpth', 'bluecoat:1 krinkelt:1 goch hochwald:1 balaton:1 remagen:1'),
  only('u_m18', 'u_m10', 'aprilia cherbourg saintlo roncey chambois brest krinkelt:3 echternach lagleize houffalize:2'), only('b_she', 'b_crom', 'villersbocage:2 goodwood:3 bluecoat:3 totalize:3 chambois:3 denbosch:2'), only('b_ff', 'b_ach', 'caen epsom:1 goodwood:1 bluecoat:1 woensdrecht:1 denbosch:1 hochwald:1 hamminkeln:1'),
  // the Balkans, Crete and the Arctic: the Bf 110 of Zerstörergeschwader 26 and at Kirkenes; Libya before the first Crusaders came
  only('g_87b', 'g_110', 'skopje:1 heraklion:1 pirgos:1 litsa:1'), only('b_cru', 'b_a13', 'sidibarrani bedafomm'),
  // the Crimea and the Caucasus: no T-70 at Kerch yet, both side by side in autumn
  only('r_t70', 'r_t60', 'kerch malgobek:1 vladikavkaz:1'), only('r_la5', 'r_yak9', 'perekop44 sevastopol44 petsamo mlawa45 danzig'), only('r_il2', 'r_pe2', 'krymskaya:1 sevastopol44:1 petsamo:1 mlawa45:1 danzig:1'),
  only('r_t3485', 'r_su85', 'dukla:1 mlawa45:1'), only('g_stug', 'g_jp4', 'mlawa45:1'),
  // southern France and Alsace: the 636th and 601st Tank Destroyer Battalions, Panzerjäger-Abteilung 654 (the 704th at Arracourt and the 827th at Hatten did have the M18)
  only('u_m18', 'u_m10', 'montelimar colmar'), only('g_pz5', 'g_jpth', 'colmar'),
  // Poland to the winter of 1943: the heavy eight-wheelers of the reconnaissance battalions beside the light cars; from 1944 the Puma, which only a few divisions had
  only('g_222e', 'g_231', 'mokra:1 jordanow:1 brzesc:1 tuchola:1 calais:1 dinant:1 amiens:1 saumur:1 skopje:1 nis:2 uman:2 lokhvytsia:3 vyazma:2 klin:2 tula:2 volokolamsk:1 luga:2 barvinkove:2 voronezh:2 kalach:2 halfaya:2 birhakeim:1 knightsbridge:1 tobruk:1 alamhalfa:1 pogoreloye:1'),
  only('g_222', 'g_232', 'pavlograd:2 kharkov43:1 cherkasskoye:2 prokhorovka:1 akhtyrka:1 salerno:1 zhitomir:1 brusilov:1 kirovohrad:2 kamianets:2'), only('g_222', 'g_luchs', 'celles:1@9th siauliai:1@4th'), only('g_222', 'g_puma', 'kamianets:1 villersbocage:1 roncey:1 mortain:2 siauliai:2 memel:1 clervaux:1 celles:1 bastogne:1'),
  // the T-34 as it was made before the summer of 1942, the T-28 of the heavy tank brigades and of the 10th Tank Division
  only('r_t34', 'r_t34a', 'raseiniai dubno smolensk mogilev yartsevo yelnya mtsensk borodino volokolamsk perekop vyazma tula rostov tikhvin istra klin kryukovo sukhinichi demyansk kholm barvinkove kerch voronezh:4 kalach:5 abganerovo:3 vertyachy:2 rzhev:1 pogoreloye:3'), only('r_t26', 'r_t28', 'summa:2 viipuri:1 dubno:1'),
  // tanks from Britain and America: Valentines and Stuarts in the Caucasus and the Crimea, Shermans with the long gun in the guards mechanised corps
  only('r_t70', 'r_val', 'malgobek:1 krymskaya:1'), only('r_t70', 'r_stu', 'vladikavkaz:1'), only('r_t3485', 'r_m4w', 'iasi:2 debrecen:1 szekesfehervar:2 balaton:1 vienna:3 memel:2'),
  // the American army: the 76 mm gun came with Cobra, the M36 in the autumn
  only('u_m4', 'u_m4w', 'roncey:2 mortain:2 arracourt:1 aachen:1 clervaux:1 saintvith:3 lagleize:2 hotton:1 bastogne:3 manhay:2 celles:3 houffalize:5 hatten:2 nuremberg:1'), only('u_m18', 'u_m36', 'saintvith manhay celles'),
  // the armoured car regiments: Marmon-Herringtons from South Africa in the desert, Daimlers from the winter of 1942
  only('b_hum', 'b_mh', 'halfaya:1 sidirezegh:1 birhakeim:1 knightsbridge:1'), only('b_hum', 'b_daim', 'alamein:1 tebaga:1 primosole:1 salerno:1 termoli:1 villersbocage:1 coriano:1 nijmegen:1 oosterbeek:1 overloon:1 goch:1'),
  // the first months of the war: the A10 of the 1st and 2nd Armoured Divisions, the Matilda I of the 4th Royal Tank Regiment, the FCM 36 of the 7th tank battalion, the M11/39 in Egypt and Eritrea
  only('b_mat', 'b_a10i', 'calais:1'), only('b_mat', 'b_mat1', 'arras:2'), only('f_h39', 'f_fcm', 'sedan:3'), only('i_m13', 'i_m11', 'sidibarrani:1 bardia:1'),
  // Panzerjäger-Regiment 656 at Ponyri and Zaporizhzhia, Sturmpanzer-Abteilung 216 there and at Anzio; the Hungarian 2nd Armoured Division
  only('g_tiger', 'g_ferd', 'ponyri:1 zaporizhzhia:1'), only('g_stug', 'g_brum', 'ponyri:1 aprilia:1'), only('g_pz4', 'h_tur', 'torda:1@Hungarian'),
  // the American army: the first Pershings at the Ludendorff bridge, the heavy Shermans that led the 4th Armored Division to Bastogne, the last Lees in Tunisia
  only('u_m4', 'u_m26', 'remagen:1'), only('u_m4', 'u_m4j', 'bastogne:1@4th'), only('u_m4', 'u_lee', 'thala:2'),
  // sent to the Soviet Union: Lees with the 6th Guards Army, Churchills of the 18th Tank Corps and in the Kuban
  only('r_t34', 'r_lee', 'cherkasskoye:1@245th'), only('r_t34', 'r_chup', 'prokhorovka:1@18th'), only('b_chu', 'r_chu', 'krymskaya'),
  // the Red Army: the last T-35 of the 34th Tank Division, the BT-5 beside the BT-7, the KV-1S from the winter of Stalingrad, the ISU-122 beside the ISU-152
  only('r_t26', 'r_t35', 'dubno:1@34th'), only('r_bt7', 'r_bt5', 'summa:1 raseiniai:1 dubno:3 smolensk:2 uman:1 yelnya:1 luga:1'), only('r_kv1', 'r_kv1s', 'ring:2'), only('r_isu', 'r_isu122', 'budapest:1 poznan:1 konigsberg:1 berlin:1 elbing:1 ostrava:1'),
  // the British and Canadian armies: flame-throwers of the 141st Regiment and the Fife and Forfar Yeomanry, Staghounds of the armoured car regiments, the light tanks that landed by glider
  only('b_chu', 'b_croc', 'brest denbosch goch:2 groningen'), only('b_hum', 'b_stag', 'cassino:1@Canadian argenta woensdrecht:1@4th'), only('b_hum', 'b_loc', 'hamminkeln'),
  // Poland's British tanks; the heavy tank destroyer battalions: 655 at Orsha, 525 in Italy, 512 at Remagen
  only('p_7tp', 'p_vic', 'jordanow:1@121st tomaszow'), only('g_stug', 'g_nas', 'orsha:1 cassino:1'), only('g_pz5', 'g_jtig', 'remagen:1@11th'),
  // the 112th and 113th Light Tank Companies held Brześć with tanks of 1918; amphibious scouts of the Red Army; KV-85 regiments in the south
  only('p_tks', 'p_ft', 'brzesc'), only('r_ba10', 'r_t38', 'suomussalmi:1 dubno:1@19th raseiniai:1@12th'), only('r_t34', 'r_kv85', 'melitopol:1@19th perekop44:1'),
  // self-propelled guns: Bishops with the 23rd Armoured Brigade and in Sicily, Archers from the winter of 1944, howitzers of the cavalry squadrons, the 601st and 805th Tank Destroyer Battalions
  only('b_25pdr', 'b_bis', 'alamein:1@9th primosole:1@69th'), only('b_17', 'b_arc', 'goch:1'), only('u_m7', 'u_m8h', 'celles:1 clervaux manhay'), only('u_57', 'u_gmc', 'thala:1@1st thala:1@19th'),
  // Panzerjäger-Abteilungen 616, 670 and 521 in Russia, one more on the Somme, 605 in Africa; Sturmmörser-Kompanie 1002 behind the Reichswald
  only('g_37', 'g_pj1', 'amiens:1@10th raseiniai:1@6th uman:1@16th lokhvytsia:1@3rd'), only('g_50', 'g_pj1d', 'tobruk41:1@5th halfaya:1@5th'), only('g_werfer', 'g_stig', 'hochwald:1'),
  // the Hungarian 2nd Armoured Division, and the assault gun battalions in Budapest
  only('g_222', 'h_tol', 'torda:1@Hungarian'), only('g_hetz', 'h_zri', 'budapest:1@Hungarian'),
  // spring and summer of 1944: the Jagdpanzer IV with its first, shorter gun, the StuG IV of the 17th SS Division and the anti-aircraft tanks of the panzer divisions
  only('g_stug', 'g_jp48', 'lafiere:1 roncey:1 mortain:1 chambois:1 cassino:1'), only('g_stug', 'g_stu4', 'carentan:3@17th roncey:1@17th mortain:1@17th'), only('g_88', 'g_mobel', 'aachen:1@116th arracourt:1@11th bluecoat:1@21st epsom:1@9th sandomierz:1@1st siauliai:1@14th vienna:1@12th'),
  // heavy infantry guns on tank hulls: the companies 701 to 706 of the panzer divisions in 1940, the Grille from 1943
  only('g_lefhe', 'g_bis', 'sedan:1@1st sedan:1@2nd stonne:1 calais:1 dinant:1@7th dinant:1@5th rethel:1@1st amiens:1@9th nis:1@5th skopje:1 istra:1'), only('g_lefh', 'g_gri', 'cherkasskoye:1 prokhorovka:1@Leibstandarte akhtyrka:1@Großdeutschland villersbocage:1@Lehr bluecoat:1@9th epsom:1@12th celles:1@2nd clervaux:1@2nd'),
  // tank destroyers with the Pak 40: the Marder II of the panzer divisions, the Marder I on French tractors in infantry divisions
  only('g_pak', 'g_mar2', 'barvinkove:1@14th bely:1@1st vertyachy:1@16th kotluban:1@16th kletskaya:1@14th pavlograd:1@Reich kharkov43:1@11th'), only('g_pak', 'g_mar1', 'caen:1@346th goodwood:1@346th bobruisk:1@35th'),
  // light flak on half-tracks with the panzer divisions, rocket launchers on armoured lorries, short guns on half-tracks in the reconnaissance battalions
  only('g_88e', 'g_104', 'piotrkow:1 hannut:1 montherme:1@8th amiens:1@9th nis:1@5th uman:1@9th lokhvytsia:1@9th klin:1@7th vyazma:1@10th barvinkove:1@14th bely:1@20th knightsbridge:1'), only('g_werfer', 'g_pwerf', 'chambois:1 bastogne:1 krinkelt:1 hron:1 seelow:1'),
  only('g_222', 'g_stum', 'cherkasskoye:1@11th prokhorovka:1@Leibstandarte zhitomir:1@7th nikopol:1@24th kamianets:1@1st bluecoat:1@9th sandomierz:1@17th debrecen:1@23rd'),
  // the German bombers: He 111 and Do 17 of the bomber wings, the biplanes of Lehrgeschwader 2, the Ju 88 in the east, the tank hunters of Schlachtgeschwader 9; jets against the bridge at Remagen and over Prague
  only('g_87b', 'g_he111', 'warsaw:1@4th mlawa smolensk tula'), only('g_87b', 'g_do17', 'sedan:1 stonne maleme:1 thermopylae:1'), only('g_87b', 'g_hs123', 'bzura hannut:1 arras:1 borodino'), only('g_87', 'g_ju88', 'voronezh:1 stalingrad:1 kharkov43:1'), only('g_87', 'g_hs129', 'belgorod kharkov korsun'), only('g_190', 'g_me262', 'remagen prague'),
  // the Panzer III with the short 7.5 cm gun: heavy tank battalions 501 and 502, then what was left in the panzer divisions; one howitzer in three guns of an assault gun brigade
  only('g_pz3j', 'g_pz3n', 'sinyavino:1 thala:1 longstop:1 velikiyeluki:1@8th verkhnekumsky:1@17th troina:1'), only('g_pz3j', 'g_flam', 'volturno:1 sangro:1'), only('g_stug', 'g_stuh', 'cherkasskoye:1@11th prokhorovka:1@Reich kharkov:1@Reich krymskaya:1 sevastopol44:1 saintlo:1@3rd taliihantala:1 oosterbeek:1@9th woensdrecht:1@255th hochwald:1@180th berlin:1'),
  // four barrels on the half-track of eight tons, from the summer of 1943 with an armoured cab; the few Ostwinds went to the west and to Moravia
  only('g_88', 'g_71', 'akhtyrka:1@Großdeutschland zhitomir:1@1st kamianets:1@16th caen:1@21st villersbocage:1@Lehr goodwood:1@1st brody:1@8th schmidt:1@116th clervaux:1 celles:1@2nd'), only('g_88', 'g_ost', 'hotton:1@116th bautzen:1@20th orechov:1@16th'),
  // reconnaissance: the light half-track from the winter of 1941, the eight-wheeler with the short gun from the summer of 1944
  only('g_222e', 'g_250e', 'tula:1@4th klin:1@1st barvinkove:1@14th kalach:1@24th vertyachy:1@16th thala:1@10th medenine:1@10th bely:1@1st'), only('g_222', 'g_250', 'troina:1 salerno:1@29th termoli:1@16th volturno:1@Göring sangro:1@26th garigliano:1@29th pyatykhatky:1@24th loyev:1@2nd kirovohrad:1@Gross narva:1@Nordland'),
  only('g_222', 'g_2343', 'aachen:1@116th clervaux:1@2nd saintvith:1@9th krinkelt:1@3rd hotton:1@116th hatten:1@21st remagen:1@11th kustrin:1@25th orechov:1@Feldherrnhalle'),
  // the fighters of 1941 and of the last winter; the Do 217 with guided bombs at Salerno and Leros, the Me 410 in Italy, the jet bombers of Kampfgeschwader 76, the eyes of the army in the east
  only('g_109e', 'g_109f', 'raseiniai dubno smolensk yelnya mtsensk borodino tula rostov istra sidirezegh birhakeim knightsbridge ruweisat uman luga lokhvytsia barvinkove sevastopol kerch'), only('g_109', 'g_190d', 'mlawa45'),
  only('g_190', 'g_do217', 'salerno'), only('g_190', 'g_me410', 'aprilia'), only('g_190', 'g_ar234', 'seelow bautzen'), only('g_87', 'g_fw189', 'tractor:1 pavlograd:1 kotluban:1 novorossiysk:1 krymskaya:1'),
  // the third batch: twelve heavy assault guns in Stalingrad, 2 cm guns on the 38(t) with the Hitlerjugend, howitzers on French tractors in Africa and with the 21st Panzer Division
  only('g_stugb', 'g_stuig', 'barrikady:1'), only('g_88', 'g_38f', 'caen:1@12th epsom:1@12th goodwood:1@12th'), only('g_lefhe', 'g_lore', 'alamhalfa:1'), only('g_lefh', 'g_lor', 'caen:1@21st goodwood:1@21st bluecoat:1@21st'),
  only('g_pak', 'g_2522', 'hotton:1@116th celles:1@2nd remagen:1@11th balaton:1@3rd vienna:1@Führer orechov:1@16th bautzen:1@20th'), only('g_222', 'g_2341', 'lagleize:1@Leibstandarte bastogne:1@Lehr balaton:1 bautzen:1@Göring orechov:1'),
  // the spotter of the army until 1942; the tank hunters with two 3.7 cm guns, the F-8 of the last year; the He 177 of Kampfgeschwader 1 flew from East Prussia in the summer of 1944
  only('g_87b', 'g_hs126', 'tuchola:1 brzesc:1 calais:1 gembloux:1 amiens:1 rupel:1 vyazma:1 demyansk:1 kozara:1'), only('g_87', 'g_87g', 'prokhorovka:1 kirovohrad:1 nikopol:1 radzymin:1'), only('g_87', 'g_he177', 'siauliai:1'),
  only('g_190', 'g_190f', 'taliihantala studzianki memel debrecen batina bicske szekesfehervar hron balaton danzig orechov'), only('g_190', 'g_ju188', 'arnswalde'),
  // the fourth batch: the two mortars of a battery of the 833rd fired on Brest, three others on Sevastopol for the LIV Corps; one Neubaufahrzeug reached the front in the Gudbrand valley with Group Pellengahr;
  // the two long guns called Sturer Emil went to Stalingrad with the 521st; the flame tanks of the 100th Battalion marched with the 18th Panzer Division
  only('g_lefhe', 'g_karl', 'brest41:1@45th sevastopol:1@132nd'), only('g_pz3', 'g_nbfz', 'kvam:1@Pellengahr'), only('g_pak', 'g_emil', 'vertyachy:1@60th kotluban:1@60th'), only('g_pz3', 'g_flam2', 'smolensk:1@18th yartsevo:1@7th'),
  only('g_222e', 'g_221', 'mokra:1 jordanow:1@2nd tuchola:1@3rd wizna:1 gembloux:1@3rd rethel:1@2nd amiens:1@10th'), only('g_88', 'g_2521', 'hatten:1@21st arnswalde:1@Nordland remagen:1@11th ostrava:1@16th'),
  // transports dropped fire bombs on Warsaw; the Condors of Kampfgeschwader 40 had the range for Narvik; floatplanes over the Aegean; the army's spotter and courier; the last fighter of Jagdgeschwader 301
  only('g_87b', 'g_ju52', 'warsaw:1'), only('g_87b', 'g_fw200', 'narvik'), only('g_87', 'g_ar196', 'leros:1'), only('g_87', 'g_fi156', 'vertyachy:1 ponyri:1 neretva:1 drvar:1'), only('g_109', 'g_ta152', 'seelow'),
  // the 11th Hussars still drove the Rolls-Royce of the last war; AEC cars with heavier guns in Italy; the 155 mm guns of the 991st Field Artillery and of corps artillery
  only('b_hum', 'b_rr', 'sidibarrani bedafomm:1'), only('b_hum', 'b_aec', 'coriano cassino'), only('u_m2', 'u_m12', 'aachen:1@Armored hotton:1@3rd brest:1@8th'),
  // Italian guns on L6 hulls in Sicily, the Nimród of the 1st Hungarian Field Armoured Division, the first T-26 with its two turrets
  only('i_47', 'i_s47', 'troina:1'), only('g_88e', 'h_nim', 'ostrogozhsk:1@Hungarian'), only('r_t26', 'r_t31', 'kollaa:1 raate:1 uman:1 smolensk:1'),
].flat();
export const REAL = {};
for (const [b, from, to, n, who] of LIST) ((REAL[b] ||= {})[from] ||= []).push(who ? [to, n, who] : [to, n]);
// The units of a battle, [type, ...] each, with the true types in the place of the written ones: spread evenly, so that every group keeps some
export function truth(id, lists) {
  for (const [from, to] of Object.entries(REAL[id] || {})) for (const [type, n, who] of to) {
    const all = lists.flat().filter((u) => u[0] === from && (!who || u[3].name?.includes(who))), k = n || all.length; if (!all.length || k > all.length) throw new Error(`${id}: ${k} ${type} for ${all.length} ${from}`);
    for (let i = 0; i < k; i++) all[Math.floor(((i + 0.5) * all.length) / k)][0] = type;
  }
}
// where the attacker could already call up what came in the last winter; the Tetrarchs flew to Normandy with the 6th Airborne Division
export const LATE_POOL = { houffalize: 'US45', remagen: 'US45', hamminkeln: 'GB45', groningen: 'GB45', caen: 'GB6A' };
