// All game data: terrain, unit types, battles and campaigns. Unit numbers are our own tuning. Skills and leaders are in skills.js.
// The battles follow the record: places, dates, start lines and the units that were there. See docs/battles.md. They are
// written down in battles/, their maps come from maps.js, and this file puts the two together.
import { MAPS } from './maps.js';
import { ARMIES } from './armies.js';
import { balance } from './balance.js';
import poland from './battles/poland.js';
import europe from './battles/europe.js';
import russia from './battles/russia.js';
import kursk from './battles/kursk.js';
import normandy from './battles/normandy.js';
import ardennes from './battles/ardennes.js';
import africa from './battles/africa.js';
import stalingrad from './battles/stalingrad.js';
import italy from './battles/italy.js';
import holland from './battles/holland.js';
import hungary from './battles/hungary.js';
import berlin from './battles/berlin.js';
import single from './battles/armies.js';

// Two sides, A (Allied) and G (German). Which army side A is depends on the battle. The Italians fight on side G until 1943.
export const NATIONS = {
  FI: { name: 'Finnish Army', short: 'Finnish', color: '#4a6f9c', dark: '#22374f', ink: '#eef5fd' },
  SU: { name: 'Red Army', short: 'Soviet', color: '#c2402f', dark: '#74201a', ink: '#fff1ec' },
  US: { name: 'US Army', short: 'American', color: '#5d7a35', dark: '#33451b', ink: '#f6fbe9' },
  PL: { name: 'Polish Army', short: 'Polish', color: '#a84768', dark: '#5a1d33', ink: '#fff0f4' },
  FR: { name: 'French Army', short: 'French', color: '#7061ab', dark: '#342b5c', ink: '#f4f0ff' },
  GB: { name: 'British forces', short: 'British', color: '#9d7a3e', dark: '#523c1a', ink: '#fff7e8' },
  DE: { name: 'German forces', short: 'German', color: '#51657a', dark: '#2a3745', ink: '#eef4f9' },
  IT: { name: 'Italian Army', short: 'Italian', color: '#4f7f6c', dark: '#24453a', ink: '#eefaf5' },
};
export const other = (s) => (s === 'A' ? 'G' : 'A');
export const nationOf = (scn, side) => NATIONS[SCENARIOS[scn].nation[side]];
export const flagOf = (scn, side) => `./flags/${SCENARIOS[scn].nation[side].toLowerCase()}.png`;

// cost: movement points by movement class. 'all' takes a whole turn's movement, 0 is impassable.
export const TERRAIN = {
  '.': { name: 'Open ground', ent: 0, cost: { leg: 1, wheel: 2, track: 1 } },
  f: { name: 'Woods', ent: 2, close: true, hide: true, cost: { leg: 2, wheel: 4, track: 2 } },
  g: { name: 'Hedgerows', ent: 2, close: true, hide: true, cost: { leg: 1, wheel: 3, track: 2 } },
  h: { name: 'High ground', ent: 1, cost: { leg: 2, wheel: 3, track: 2 } },
  m: { name: 'Marsh', ent: 0, cost: { leg: 2, wheel: 0, track: 4 } },
  d: { name: 'Anti-tank ditch', ent: 2, cost: { leg: 1, wheel: 0, track: 4 } },
  t: { name: 'Village', ent: 3, close: true, hide: true, cost: { leg: 1, wheel: 1, track: 1 } },
  b: { name: 'Strongpoint', ent: 4, close: true, cost: { leg: 1, wheel: 3, track: 2 } },
  e: { name: 'Beach', ent: 0, cost: { leg: 1, wheel: 3, track: 2 } },
  s: { name: 'Surf', ent: 0, wet: true, cost: { leg: 'all', wheel: 'all', track: 'all', sea: 2 } },
  r: { name: 'River', ent: 0, wet: true, cost: { leg: 'all', wheel: 0, track: 'all' } },
  w: { name: 'Sea', ent: 0, cost: { leg: 0, wheel: 0, track: 0, sea: 1 } },
  i: { name: 'Ice', ent: 0, cost: { leg: 1, wheel: 3, track: 2 } }, // lakes and rivers in the hard winters, see ice in a battle
};

export const CLASSES = {
  inf: { name: 'Infantry', note: 'Holds towns and woods. Best at taking them, too.' },
  eng: { name: 'Engineers', note: 'Ignore most of a dug-in defender’s protection.' },
  rec: { name: 'Recon', note: 'Sees far and can move in several short bounds.' },
  tank: { name: 'Tank', note: 'Runs over broken units in the open and keeps going.' },
  at: { name: 'Anti-tank', note: 'Covers neighbours against armour. Weak when attacking.' },
  art: { name: 'Artillery', note: 'Pins from a distance and covers neighbouring units.' },
  nav: { name: 'Naval gunfire', note: 'Heavy guns that stay offshore. Pins strongpoints from far out.' },
  aa: { name: 'Anti-air', note: 'Fires on aircraft that attack its neighbours.' },
  ftr: { name: 'Fighter', note: 'Clears the sky and escorts neighbouring units.' },
  atk: { name: 'Ground attack', note: 'Hits armour and guns. Needs clear weather.' },
};

// soft/hard/air: attack values. def/close/airdef: defence values. body: what attackers aim at.
const U = (nat, cls, name, cost, move, mc, spot, range, init, soft, hard, air, def, close, airdef, ammo, fuel, x = {}) =>
  ({ nat, side: nat === 'DE' || nat === 'IT' || nat === 'FI' ? 'G' : 'A', cls, name, cost, move, mc, spot, range, init, soft, hard, air, def, close, airdef, ammo, fuel,
    body: mc === 'air' ? 'air' : cls === 'tank' || x.armored ? 'hard' : 'soft', ...x });

export const TYPES = {
  r_rifle: U('SU', 'inf', 'Guards riflemen', 90, 3, 'leg', 2, 1, 3, 7, 3, 0, 6, 8, 6, 8, 0, { truck: true }),
  r_para: U('SU', 'inf', 'Guards airborne', 110, 3, 'leg', 2, 1, 4, 8, 5, 0, 7, 9, 6, 7, 0, { truck: true }),
  r_sap: U('SU', 'eng', 'Sappers', 150, 3, 'leg', 2, 1, 4, 9, 6, 0, 7, 9, 6, 6, 0, { truck: true }),
  r_ba64: U('SU', 'rec', 'BA-64', 110, 9, 'wheel', 4, 1, 5, 5, 2, 0, 6, 3, 7, 7, 45, { armored: true }),
  r_t34: U('SU', 'tank', 'T-34/76', 230, 6, 'track', 2, 1, 7, 9, 11, 0, 13, 4, 9, 8, 48),
  r_t70: U('SU', 'tank', 'T-70', 130, 6, 'track', 2, 1, 5, 6, 7, 0, 9, 3, 7, 8, 46),
  r_su122: U('SU', 'art', 'SU-122', 250, 5, 'track', 2, 2, 4, 12, 8, 0, 11, 2, 8, 5, 42, { armored: true }),
  r_zis: U('SU', 'at', 'ZiS-3 battery', 150, 1, 'leg', 2, 1, 8, 6, 12, 0, 6, 4, 6, 7, 0, { truck: true, fixed: true }),
  r_m30: U('SU', 'art', 'M-30 howitzers', 220, 1, 'leg', 1, 3, 2, 12, 6, 0, 4, 2, 5, 6, 0, { truck: true, fixed: true }),
  r_bm13: U('SU', 'art', 'BM-13 rockets', 290, 6, 'wheel', 1, 3, 3, 15, 7, 0, 4, 1, 5, 3, 40, { fixed: true }),
  r_61k: U('SU', 'aa', '61-K 37 mm', 140, 1, 'leg', 2, 2, 5, 4, 3, 10, 4, 3, 9, 7, 0, { truck: true, fixed: true }),
  r_la5: U('SU', 'ftr', 'La-5FN', 320, 14, 'air', 4, 1, 9, 4, 3, 13, 9, 9, 11, 6, 70),
  r_il2: U('SU', 'atk', 'Il-2', 340, 11, 'air', 3, 1, 5, 11, 13, 4, 11, 11, 10, 4, 60),
  u_rifle: U('US', 'inf', 'Rifle battalion', 95, 3, 'leg', 2, 1, 4, 8, 4, 0, 6, 8, 6, 8, 0, { truck: true }),
  u_ranger: U('US', 'inf', 'Rangers', 140, 3, 'leg', 3, 1, 6, 9, 5, 0, 7, 10, 6, 7, 0),
  u_para: U('US', 'inf', 'Parachute infantry', 130, 3, 'leg', 2, 1, 5, 9, 5, 0, 7, 10, 6, 7, 0),
  u_arminf: U('US', 'inf', 'Armored infantry', 150, 6, 'track', 2, 1, 5, 9, 5, 2, 7, 8, 7, 8, 44),
  u_eng: U('US', 'eng', 'Combat engineers', 150, 3, 'leg', 2, 1, 4, 9, 6, 0, 7, 9, 6, 6, 0, { truck: true }),
  u_m8: U('US', 'rec', 'M8 Greyhound', 120, 9, 'wheel', 4, 1, 6, 6, 5, 2, 7, 3, 7, 7, 46, { armored: true }),
  u_m4: U('US', 'tank', 'M4 Sherman', 240, 6, 'track', 2, 1, 7, 10, 11, 1, 13, 4, 9, 8, 46),
  u_m18: U('US', 'at', 'M18 Hellcat', 250, 8, 'track', 2, 1, 10, 6, 15, 1, 9, 2, 7, 7, 50, { armored: true }),
  u_57: U('US', 'at', '57 mm gun M1', 130, 1, 'leg', 2, 1, 8, 4, 11, 0, 5, 4, 6, 7, 0, { truck: true, fixed: true }),
  u_m2: U('US', 'art', 'M2A1 105 mm', 220, 1, 'leg', 1, 3, 2, 12, 6, 0, 4, 2, 5, 8, 0, { truck: true, fixed: true }),
  u_m7: U('US', 'art', 'M7 Priest', 290, 6, 'track', 1, 3, 2, 12, 6, 0, 9, 2, 7, 7, 42, { armored: true, fixed: true }),
  u_m16: U('US', 'aa', 'M16 quad .50', 180, 7, 'wheel', 2, 2, 7, 9, 2, 11, 7, 3, 10, 7, 44, { armored: true }),
  u_p47: U('US', 'atk', 'P-47 Thunderbolt', 360, 14, 'air', 3, 1, 8, 12, 12, 9, 11, 11, 11, 5, 74),
  u_dd: U('US', 'nav', 'Destroyer', 420, 4, 'sea', 3, 5, 6, 13, 9, 8, 15, 15, 13, 9, 0, { armored: true }),
  g_gren: U('DE', 'inf', 'Grenadiers', 105, 3, 'leg', 2, 1, 4, 8, 4, 0, 6, 8, 6, 7, 0, { truck: true }),
  g_pzgren: U('DE', 'inf', 'Panzergrenadiers', 140, 6, 'track', 2, 1, 5, 9, 5, 2, 7, 8, 7, 7, 42),
  g_pio: U('DE', 'eng', 'Pioniere', 160, 3, 'leg', 2, 1, 5, 9, 7, 0, 7, 9, 6, 6, 0, { truck: true }),
  g_mg: U('DE', 'inf', 'MG 42 nest', 85, 1, 'leg', 2, 1, 7, 11, 2, 1, 6, 9, 6, 9, 0),
  g_222: U('DE', 'rec', 'Sd.Kfz. 222', 120, 9, 'wheel', 4, 1, 6, 6, 3, 2, 6, 3, 7, 7, 45, { armored: true }),
  g_pz4: U('DE', 'tank', 'Panzer IV H', 270, 5, 'track', 2, 1, 9, 9, 13, 0, 13, 4, 9, 7, 42),
  g_tiger: U('DE', 'tank', 'Tiger I', 480, 4, 'track', 2, 1, 12, 11, 18, 0, 19, 5, 10, 7, 34),
  g_pz5: U('DE', 'tank', 'Panther', 420, 6, 'track', 2, 1, 11, 9, 17, 0, 16, 4, 9, 7, 38),
  g_stug: U('DE', 'at', 'StuG III G', 230, 5, 'track', 2, 1, 8, 8, 13, 0, 12, 3, 8, 7, 42, { armored: true }),
  g_pak: U('DE', 'at', 'Pak 40', 165, 1, 'leg', 2, 1, 9, 4, 13, 0, 6, 4, 6, 7, 0, { truck: true, fixed: true }),
  g_lefh: U('DE', 'art', 'leFH 18', 210, 1, 'leg', 1, 3, 2, 11, 6, 0, 4, 2, 5, 7, 0, { truck: true, fixed: true }),
  g_werfer: U('DE', 'art', 'Nebelwerfer 41', 240, 1, 'leg', 1, 3, 2, 14, 5, 0, 4, 1, 5, 4, 0, { truck: true, fixed: true }),
  g_88: U('DE', 'aa', '8.8 cm Flak', 260, 1, 'leg', 2, 2, 8, 6, 13, 12, 4, 2, 9, 6, 0, { truck: true, fixed: true }),
  g_109: U('DE', 'ftr', 'Bf 109 G', 330, 13, 'air', 4, 1, 10, 4, 3, 13, 9, 9, 10, 6, 62),
  g_87: U('DE', 'atk', 'Ju 87 D', 290, 10, 'air', 3, 1, 4, 13, 13, 1, 8, 8, 7, 4, 58),
  // ---- 1939 to 1941
  p_inf: U('PL', 'inf', 'Polish infantry', 85, 3, 'leg', 2, 1, 3, 7, 3, 0, 6, 8, 6, 8, 0, { truck: true }),
  p_cav: U('PL', 'inf', 'Uhlans', 125, 5, 'leg', 3, 1, 5, 8, 4, 0, 6, 8, 6, 7, 0, { mounts: true }),
  p_sap: U('PL', 'eng', 'Polish sappers', 140, 3, 'leg', 2, 1, 4, 9, 5, 0, 7, 9, 6, 6, 0, { truck: true }),
  p_tks: U('PL', 'rec', 'TKS tankette', 85, 6, 'track', 3, 1, 5, 5, 4, 0, 6, 3, 7, 7, 40, { armored: true }),
  p_7tp: U('PL', 'tank', '7TP', 175, 5, 'track', 2, 1, 7, 6, 9, 0, 8, 3, 7, 8, 40),
  p_37: U('PL', 'at', 'Bofors 37 mm', 125, 1, 'leg', 2, 1, 9, 3, 9, 0, 5, 4, 6, 8, 0, { truck: true, fixed: true }),
  p_75: U('PL', 'art', '75 mm field guns', 185, 1, 'leg', 1, 3, 3, 10, 6, 0, 4, 2, 5, 8, 0, { truck: true, fixed: true }),
  p_40: U('PL', 'aa', 'Bofors 40 mm', 145, 1, 'leg', 2, 2, 5, 4, 4, 10, 4, 3, 9, 7, 0, { truck: true, fixed: true }),
  p_11: U('PL', 'ftr', 'PZL P.11', 220, 11, 'air', 4, 1, 7, 3, 2, 9, 7, 9, 9, 6, 58),
  p_23: U('PL', 'atk', 'PZL.23 Karaś', 230, 10, 'air', 3, 1, 4, 9, 9, 2, 8, 8, 7, 4, 58),
  f_inf: U('FR', 'inf', 'French infantry', 90, 3, 'leg', 2, 1, 3, 8, 3, 0, 6, 8, 6, 8, 0, { truck: true }),
  f_sap: U('FR', 'eng', 'French sappers', 145, 3, 'leg', 2, 1, 4, 9, 6, 0, 7, 9, 6, 6, 0, { truck: true }),
  f_p178: U('FR', 'rec', 'Panhard 178', 130, 9, 'wheel', 4, 1, 6, 5, 7, 0, 7, 3, 7, 7, 46, { armored: true }),
  f_h39: U('FR', 'tank', 'Hotchkiss H39', 175, 5, 'track', 2, 1, 5, 6, 6, 0, 12, 3, 8, 7, 38),
  f_s35: U('FR', 'tank', 'Somua S35', 245, 6, 'track', 2, 1, 7, 7, 11, 0, 13, 3, 8, 8, 42),
  f_b1: U('FR', 'tank', 'Char B1 bis', 330, 4, 'track', 2, 1, 7, 11, 11, 0, 17, 3, 9, 7, 26),
  f_25: U('FR', 'at', '25 mm gun', 115, 1, 'leg', 2, 1, 9, 2, 9, 0, 5, 4, 6, 8, 0, { truck: true, fixed: true }),
  f_75: U('FR', 'art', '75 mm model 1897', 195, 1, 'leg', 1, 3, 3, 11, 7, 0, 4, 2, 5, 8, 0, { truck: true, fixed: true }),
  f_40: U('FR', 'aa', 'Bofors 40 mm', 145, 1, 'leg', 2, 2, 5, 4, 4, 10, 4, 3, 9, 7, 0, { truck: true, fixed: true }),
  f_ms: U('FR', 'ftr', 'MS.406', 260, 12, 'air', 4, 1, 7, 3, 3, 10, 8, 9, 9, 6, 60),
  b_inf: U('GB', 'inf', 'British infantry', 95, 3, 'leg', 2, 1, 4, 8, 3, 0, 6, 9, 6, 8, 0, { truck: true }),
  b_eng: U('GB', 'eng', 'Royal Engineers', 150, 3, 'leg', 2, 1, 4, 9, 6, 0, 7, 9, 6, 6, 0, { truck: true }),
  b_car: U('GB', 'rec', 'Universal Carrier', 95, 7, 'track', 3, 1, 5, 6, 2, 1, 6, 4, 7, 8, 42, { armored: true }),
  b_mk6: U('GB', 'tank', 'Light Tank Mk VI', 120, 7, 'track', 3, 1, 5, 6, 4, 0, 7, 3, 7, 8, 42),
  b_mat: U('GB', 'tank', 'Matilda II', 310, 4, 'track', 2, 1, 7, 6, 11, 0, 18, 4, 9, 8, 32),
  b_25: U('GB', 'at', '25 mm gun', 115, 1, 'leg', 2, 1, 9, 2, 9, 0, 5, 4, 6, 8, 0, { truck: true, fixed: true }),
  b_2pdr: U('GB', 'at', '2-pounder', 140, 1, 'leg', 2, 1, 9, 2, 11, 0, 6, 4, 6, 8, 0, { truck: true, fixed: true }),
  b_25pdr: U('GB', 'art', '25-pounder', 225, 1, 'leg', 1, 3, 3, 12, 8, 0, 4, 2, 5, 8, 0, { truck: true, fixed: true }),
  b_40: U('GB', 'aa', 'Bofors 40 mm', 145, 1, 'leg', 2, 2, 5, 4, 4, 10, 4, 3, 9, 7, 0, { truck: true, fixed: true }),
  b_hur: U('GB', 'ftr', 'Hurricane', 300, 13, 'air', 4, 1, 9, 4, 3, 12, 9, 9, 10, 6, 62),
  r_rif: U('SU', 'inf', 'Riflemen', 75, 3, 'leg', 2, 1, 3, 6, 2, 0, 6, 8, 6, 8, 0, { truck: true }),
  r_ba10: U('SU', 'rec', 'BA-10', 120, 8, 'wheel', 4, 1, 5, 6, 7, 0, 6, 3, 7, 7, 44, { armored: true }),
  r_t26: U('SU', 'tank', 'T-26', 130, 5, 'track', 2, 1, 5, 7, 8, 0, 7, 3, 7, 8, 40),
  r_bt7: U('SU', 'tank', 'BT-7', 155, 8, 'track', 2, 1, 6, 7, 8, 0, 7, 3, 7, 8, 46),
  r_kv1: U('SU', 'tank', 'KV-1', 340, 4, 'track', 2, 1, 7, 10, 11, 0, 18, 4, 10, 7, 34),
  r_45: U('SU', 'at', '45 mm gun', 115, 1, 'leg', 2, 1, 8, 4, 9, 0, 5, 4, 6, 8, 0, { truck: true, fixed: true }),
  r_i16: U('SU', 'ftr', 'I-16', 230, 11, 'air', 4, 1, 7, 4, 2, 10, 7, 9, 9, 6, 52),
  g_inf: U('DE', 'inf', 'Infantry', 95, 3, 'leg', 2, 1, 4, 8, 4, 0, 6, 8, 6, 7, 0, { truck: true, coat: 'DE40' }),
  g_sch: U('DE', 'inf', 'Motorised riflemen', 135, 6, 'track', 2, 1, 5, 9, 4, 1, 6, 8, 7, 7, 42, { coat: 'DE40' }),
  g_pie: U('DE', 'eng', 'Pioniere', 155, 3, 'leg', 2, 1, 5, 9, 6, 0, 7, 9, 6, 6, 0, { truck: true, coat: 'DE40' }),
  g_222e: U('DE', 'rec', 'Sd.Kfz. 222', 115, 9, 'wheel', 4, 1, 6, 6, 3, 2, 6, 3, 7, 7, 45, { armored: true, coat: 'DE40' }),
  g_pz2: U('DE', 'tank', 'Panzer II', 125, 6, 'track', 3, 1, 7, 7, 5, 1, 8, 3, 8, 8, 42, { coat: 'DE40' }),
  g_38t: U('DE', 'tank', 'Panzer 38(t)', 180, 6, 'track', 2, 1, 8, 7, 8, 0, 9, 3, 8, 8, 44, { coat: 'DE40' }),
  g_pz3: U('DE', 'tank', 'Panzer III', 215, 6, 'track', 2, 1, 9, 7, 9, 0, 11, 4, 8, 8, 42, { coat: 'DE40' }),
  g_pz4d: U('DE', 'tank', 'Panzer IV D', 235, 5, 'track', 2, 1, 7, 12, 8, 0, 10, 4, 8, 7, 42, { coat: 'DE40' }),
  g_stugb: U('DE', 'art', 'StuG III B', 240, 5, 'track', 2, 2, 4, 12, 8, 0, 12, 2, 8, 6, 40, { armored: true, coat: 'DE40' }),
  g_37: U('DE', 'at', 'Pak 36', 120, 1, 'leg', 2, 1, 9, 3, 8, 0, 5, 4, 6, 8, 0, { truck: true, fixed: true, coat: 'DE40' }),
  g_lefhe: U('DE', 'art', 'leFH 18', 205, 1, 'leg', 1, 3, 2, 11, 6, 0, 4, 2, 5, 7, 0, { truck: true, fixed: true, coat: 'DE40' }),
  g_88e: U('DE', 'aa', '8.8 cm Flak', 260, 1, 'leg', 2, 2, 8, 6, 13, 11, 4, 2, 9, 6, 0, { truck: true, fixed: true, coat: 'DE40' }),
  g_109e: U('DE', 'ftr', 'Bf 109 E', 305, 13, 'air', 4, 1, 9, 4, 3, 12, 8, 9, 10, 6, 58, { coat: 'DE40' }),
  g_87b: U('DE', 'atk', 'Ju 87 B', 270, 10, 'air', 3, 1, 4, 12, 11, 1, 8, 8, 7, 4, 56, { coat: 'DE40' }),
  // ---- 1941 to 1943, the desert and Italy
  b_para: U('GB', 'inf', 'Red Devils', 130, 3, 'leg', 2, 1, 5, 9, 5, 0, 7, 10, 6, 7, 0, { dress: 'RD' }),
  b_hum: U('GB', 'rec', 'Humber armoured car', 120, 9, 'wheel', 4, 1, 6, 6, 4, 1, 7, 3, 7, 7, 48, { armored: true }),
  b_cru: U('GB', 'tank', 'Crusader', 190, 7, 'track', 2, 1, 7, 6, 10, 0, 10, 3, 8, 8, 42),
  b_gra: U('GB', 'tank', 'Grant', 265, 5, 'track', 2, 1, 7, 11, 11, 0, 13, 4, 8, 8, 44),
  b_she: U('GB', 'tank', 'Sherman', 240, 6, 'track', 2, 1, 7, 10, 11, 1, 13, 4, 9, 8, 46),
  b_6pdr: U('GB', 'at', '6-pounder', 145, 1, 'leg', 2, 1, 9, 4, 12, 0, 6, 4, 6, 7, 0, { truck: true, fixed: true }),
  b_kit: U('GB', 'atk', 'Kittyhawk', 320, 13, 'air', 3, 1, 7, 10, 10, 8, 9, 9, 10, 5, 66),
  n_inf: U('FI', 'inf', 'Finnish infantry', 95, 3, 'leg', 2, 1, 5, 8, 4, 0, 6, 9, 6, 7, 0, { truck: true }),
  n_ski: U('FI', 'inf', 'Ski troops', 125, 5, 'leg', 3, 1, 6, 8, 4, 0, 6, 9, 6, 6, 0, {}),
  n_eng: U('FI', 'eng', 'Finnish engineers', 145, 3, 'leg', 2, 1, 5, 9, 6, 0, 7, 9, 6, 6, 0, { truck: true }),
  n_37: U('FI', 'at', '37 mm Bofors', 120, 1, 'leg', 2, 1, 9, 3, 9, 0, 5, 4, 6, 7, 0, { truck: true, fixed: true }),
  n_76: U('FI', 'art', '76 mm field guns', 180, 1, 'leg', 1, 3, 3, 10, 6, 0, 4, 2, 5, 6, 0, { truck: true, fixed: true }),
  i_inf: U('IT', 'inf', 'Italian infantry', 80, 3, 'leg', 2, 1, 3, 7, 3, 0, 6, 8, 6, 8, 0, { truck: true }),
  i_bers: U('IT', 'inf', 'Bersaglieri', 115, 4, 'leg', 2, 1, 5, 8, 4, 0, 7, 9, 6, 8, 0, { truck: true }),
  i_eng: U('IT', 'eng', 'Guastatori', 145, 3, 'leg', 2, 1, 4, 9, 6, 0, 7, 9, 6, 6, 0, { truck: true }),
  i_ab: U('IT', 'rec', 'AB 41', 115, 9, 'wheel', 4, 1, 6, 6, 3, 2, 6, 3, 7, 7, 46, { armored: true }),
  i_m13: U('IT', 'tank', 'M13/40', 165, 5, 'track', 2, 1, 6, 6, 8, 0, 9, 3, 7, 8, 40),
  i_sem: U('IT', 'art', 'Semovente 75/18', 235, 5, 'track', 2, 2, 5, 11, 9, 0, 11, 2, 7, 6, 40, { armored: true }),
  i_47: U('IT', 'at', '47 mm gun', 120, 1, 'leg', 2, 1, 8, 4, 9, 0, 5, 4, 6, 8, 0, { truck: true, fixed: true }),
  i_75: U('IT', 'art', '75 mm field guns', 185, 1, 'leg', 1, 3, 3, 10, 6, 0, 4, 2, 5, 8, 0, { truck: true, fixed: true }),
  i_mc: U('IT', 'ftr', 'Macchi C.202', 300, 13, 'air', 4, 1, 9, 3, 3, 12, 8, 9, 10, 6, 58),
  g_pz3j: U('DE', 'tank', 'Panzer III J', 235, 6, 'track', 2, 1, 9, 7, 11, 0, 12, 4, 8, 8, 42, { coat: 'DE40' }),
  g_pz4f: U('DE', 'tank', 'Panzer IV F2', 265, 5, 'track', 2, 1, 9, 9, 13, 0, 12, 4, 8, 7, 42, { coat: 'DE40' }),
  g_50: U('DE', 'at', 'Pak 38', 145, 1, 'leg', 2, 1, 9, 4, 11, 0, 6, 4, 6, 8, 0, { truck: true, fixed: true, coat: 'DE40' }),
  g_fj: U('DE', 'inf', 'Fallschirmjäger', 140, 3, 'leg', 2, 1, 6, 9, 5, 0, 7, 10, 6, 7, 0, { dress: 'FJ' }),
  // ---- 1944 and 1945
  b_ff: U('GB', 'tank', 'Sherman Firefly', 330, 6, 'track', 2, 1, 10, 8, 17, 0, 13, 4, 9, 6, 44),
  b_chu: U('GB', 'tank', 'Churchill', 330, 4, 'track', 2, 1, 7, 10, 11, 0, 18, 5, 9, 8, 34),
  b_17: U('GB', 'at', '17-pounder', 190, 1, 'leg', 2, 1, 10, 4, 17, 0, 6, 4, 6, 6, 0, { truck: true, fixed: true }),
  b_typ: U('GB', 'atk', 'Typhoon', 360, 14, 'air', 3, 1, 8, 12, 13, 8, 10, 10, 11, 4, 64),
  r_t3485: U('SU', 'tank', 'T-34/85', 275, 6, 'track', 2, 1, 9, 10, 14, 0, 14, 4, 9, 7, 48),
  r_is2: U('SU', 'tank', 'IS-2', 430, 4, 'track', 2, 1, 9, 14, 17, 0, 19, 4, 10, 5, 34),
  r_isu: U('SU', 'art', 'ISU-152', 390, 4, 'track', 2, 2, 4, 16, 14, 0, 16, 3, 9, 4, 34, { armored: true }),
  g_volk: U('DE', 'inf', 'Volkssturm', 60, 2, 'leg', 2, 1, 3, 6, 5, 0, 5, 7, 5, 5, 0, { dress: 'VS' }),
  g_hetz: U('DE', 'at', 'Jagdpanzer 38', 235, 5, 'track', 2, 1, 9, 7, 14, 0, 13, 3, 8, 7, 42, { armored: true }),
  g_tig2: U('DE', 'tank', 'Tiger II', 560, 4, 'track', 2, 1, 12, 11, 20, 0, 21, 5, 10, 6, 28),
  g_190: U('DE', 'atk', 'Fw 190 F', 350, 14, 'air', 3, 1, 8, 12, 11, 9, 10, 10, 10, 5, 62),
};

export const TRUCK = { move: 8, mc: 'wheel', def: 2, close: 1, airdef: 3 };

// What each army can call up.
const POOLS = {
  FI: ['n_inf', 'n_ski', 'n_eng', 'n_37', 'n_76'],
  SU: ['r_t34', 'r_t70', 'r_su122', 'r_rifle', 'r_para', 'r_sap', 'r_zis', 'r_m30', 'r_bm13', 'r_61k', 'r_ba64', 'r_la5', 'r_il2'],
  US: ['u_rifle', 'u_para', 'u_ranger', 'u_arminf', 'u_eng', 'u_m4', 'u_m18', 'u_57', 'u_m2', 'u_m7', 'u_m16', 'u_m8', 'u_p47'],
  PL: ['p_inf', 'p_cav', 'p_sap', 'p_7tp', 'p_tks', 'p_37', 'p_75', 'p_40', 'p_11', 'p_23'],
  FR: ['f_inf', 'f_sap', 'f_h39', 'f_s35', 'f_b1', 'f_p178', 'f_25', 'f_75', 'f_40', 'f_ms'],
  GB: ['b_inf', 'b_eng', 'b_mat', 'b_mk6', 'b_car', 'b_2pdr', 'b_25pdr', 'b_40', 'b_hur'],
  SU41: ['r_rif', 'r_sap', 'r_t26', 'r_bt7', 'r_t34', 'r_kv1', 'r_45', 'r_m30', 'r_61k', 'r_ba10', 'r_i16', 'r_il2'],
  GB42: ['b_inf', 'b_eng', 'b_cru', 'b_mat', 'b_gra', 'b_hum', 'b_car', 'b_2pdr', 'b_6pdr', 'b_25pdr', 'b_40', 'b_hur', 'b_kit'],
  GB43: ['b_inf', 'b_para', 'b_eng', 'b_she', 'b_cru', 'b_gra', 'b_hum', 'b_car', 'b_6pdr', 'b_25pdr', 'b_40', 'b_hur', 'b_kit'],
  GB44: ['b_inf', 'b_para', 'b_eng', 'b_she', 'b_ff', 'b_chu', 'b_hum', 'b_car', 'b_6pdr', 'b_17', 'b_25pdr', 'b_40', 'b_typ'],
  SU42: ['r_rif', 'r_rifle', 'r_sap', 'r_t34', 'r_t70', 'r_kv1', 'r_45', 'r_zis', 'r_m30', 'r_bm13', 'r_61k', 'r_ba64', 'r_la5', 'r_il2'],
  SU44: ['r_rifle', 'r_sap', 'r_t3485', 'r_t34', 'r_is2', 'r_su122', 'r_isu', 'r_zis', 'r_m30', 'r_bm13', 'r_61k', 'r_ba64', 'r_la5', 'r_il2'],
  AK41: ['g_inf', 'g_sch', 'g_pie', 'g_pz2', 'g_pz3', 'g_pz4d', 'g_37', 'g_50', 'g_lefhe', 'g_88e', 'g_222e', 'g_109e', 'g_87b', 'i_inf', 'i_bers', 'i_m13', 'i_47', 'i_75', 'i_ab', 'i_mc'],
  AK42: ['g_inf', 'g_sch', 'g_pie', 'g_pz3', 'g_pz3j', 'g_pz4f', 'g_50', 'g_lefhe', 'g_88e', 'g_222e', 'g_109e', 'g_87b', 'i_inf', 'i_bers', 'i_eng', 'i_m13', 'i_sem', 'i_47', 'i_75', 'i_ab', 'i_mc'],
  DE42: ['g_inf', 'g_sch', 'g_pie', 'g_pz3', 'g_pz3j', 'g_pz4f', 'g_stugb', 'g_50', 'g_pak', 'g_lefhe', 'g_werfer', 'g_88e', 'g_222e', 'g_109', 'g_87'],
  DE44A: ['g_gren', 'g_fj', 'g_pzgren', 'g_mg', 'g_pio', 'g_pz4', 'g_pz5', 'g_tig2', 'g_stug', 'g_hetz', 'g_pak', 'g_lefh', 'g_werfer', 'g_88', 'g_222', 'g_109'],
  CRETE: ['g_inf', 'g_fj', 'g_sch', 'g_pie', 'g_pz2', 'g_pz3', 'g_37', 'g_lefhe', 'g_88e', 'g_222e', 'g_109e', 'g_87b'],
  DE43I: ['g_gren', 'g_fj', 'g_pzgren', 'g_mg', 'g_pio', 'g_pz3j', 'g_pz4', 'g_stug', 'g_pak', 'g_lefh', 'g_werfer', 'g_88', 'g_222', 'g_109', 'g_190'],
  DE45: ['g_gren', 'g_fj', 'g_volk', 'g_pzgren', 'g_pio', 'g_pz4', 'g_pz5', 'g_tiger', 'g_tig2', 'g_stug', 'g_hetz', 'g_pak', 'g_lefh', 'g_werfer', 'g_88', 'g_222', 'g_109', 'g_190'],
  DE39: ['g_inf', 'g_sch', 'g_pie', 'g_pz2', 'g_pz3', 'g_pz4d', 'g_37', 'g_lefhe', 'g_88e', 'g_222e', 'g_109e', 'g_87b'],
  DE40: ['g_inf', 'g_sch', 'g_pie', 'g_pz2', 'g_38t', 'g_pz3', 'g_pz4d', 'g_37', 'g_lefhe', 'g_88e', 'g_222e', 'g_109e', 'g_87b'],
  DE41: ['g_inf', 'g_sch', 'g_pie', 'g_pz2', 'g_38t', 'g_pz3', 'g_pz4d', 'g_stugb', 'g_37', 'g_lefhe', 'g_88e', 'g_222e', 'g_109e', 'g_87b'],
  DE43: ['g_gren', 'g_pzgren', 'g_pio', 'g_pz4', 'g_pz5', 'g_tiger', 'g_stug', 'g_pak', 'g_lefh', 'g_werfer', 'g_88', 'g_222', 'g_109', 'g_87'],
  DE44: ['g_gren', 'g_pzgren', 'g_mg', 'g_pio', 'g_pz4', 'g_pz5', 'g_stug', 'g_pak', 'g_lefh', 'g_werfer', 'g_88', 'g_222', 'g_109'],
};

// Turns a battle as written into what the rules use: places become hexes 'x,y', and groups of units spread over the free
// hexes round the place they are given, nearest first and towards their own side.
const cube = (x, y) => { const q = x - (y - (y & 1)) / 2; return [q, y, -q - y]; };
const gap = (a, b, c, d) => { const p = cube(a, b), q = cube(c, d); return Math.max(Math.abs(p[0] - q[0]), Math.abs(p[1] - q[1]), Math.abs(p[2] - q[2])); };
function compose(id, written) {
  const b = balance(id, written);
  const M = MAPS[id], map = b.ice ? M.map.map((r) => r.replace(/[wr]/g, 'i')) : M.map, h = map.length, w = map[0].length, names = { ...M.places, ...b.names }, by = {}; for (const k in names) by[names[k]] = k;
  const at = (p) => { if (Array.isArray(p)) return p; const k = /^\d+,\d+$/.test(p) ? p : by[p]; if (!k) throw new Error(`${id}: no place called ${p}`); return k.split(',').map(Number); }, k = (p) => at(p).join();
  const roads = b.roads.map((l) => l.map(at)), rails = b.rails || [], objectives = b.objectives.map(k), other = { A: 'G', G: 'A' };
  const owned = { A: [], G: [] }; for (const side in b.owned) owned[side] = b.owned[side].map(k);
  if (b.rest) for (const q in names) { const [x, y] = q.split(',').map(Number); if ((map[y][x] === 't' || objectives.includes(q)) && !owned[other[b.rest]].includes(q) && !owned[b.rest].includes(q)) owned[b.rest].push(q); }
  const spread = (groups, side, taken) => {
    const out = [], back = (x, y) => ({ n: y, s: h - 1 - y, w: x, e: w - 1 - x })[b.edge[side]];
    for (const [place, types, name = null, exp = 0, str = 10] of groups) for (const type of types.split(' ')) {
      const [x, y] = at(place), mc = TYPES[type].mc, air = mc === 'air', surf = map[y][x] === 's'; let best = null;
      for (let c = 0; c < h; c++) for (let a = 0; a < w; a++) {
        const t = map[c][a], d = gap(a, c, x, y), score = d * 10 + back(a, c) * 0.1; if (d > 8 || (best && score >= best.score) || taken.has(a + ',' + c + air) || (d && owned[other[side]].includes(a + ',' + c))) continue; // never into a town the enemy holds
        if (!air && (mc === 'sea' ? t !== 'w' : surf ? t !== 's' : d ? 'wsmdr'.includes(t) : 'wsr'.includes(t))) continue; best = { a, c, score };
      }
      if (!best) throw new Error(`${id}: no room for ${type} at ${place}`); taken.add(best.a + ',' + best.c + air); out.push([type, best.a, best.c, { ...(name && { name }), ...(exp && { exp }), ...(str < 10 && { str }) }]);
    }
    return out;
  };
  const taken = new Set(), units = { A: spread(b.units.A, 'A', taken), G: spread(b.units.G, 'G', taken) };
  const waves = (b.waves || []).map((v) => ({ ...v, units: spread(v.units, v.side, new Set()) }));
  const ports = b.ports && Object.fromEntries(Object.entries(b.ports).map(([s, l]) => [s, l.map(k)])), pool = { A: POOLS[b.pool.A], G: POOLS[b.pool.G] };
  const show = b.show ? [at(b.show[0]), ...b.show.slice(1)] : [at(b.objectives[0]), 72, 0.5]; // the view behind the title: where, how far off, which way round
  return { ...b, id, show, map, rivers: M.rivers || [], hexKm: M.hexKm, style: M.style, sea: !!M.sea, names, roads, rails, objectives, owned, units, waves, ports, pool };
}
export const SCENARIOS = Object.fromEntries(Object.entries({ ...poland, ...europe, ...russia, ...africa, ...stalingrad, ...kursk, ...italy, ...normandy, ...holland, ...ardennes, ...hungary, ...berlin, ...single }).map(([id, b]) => [id, compose(id, b)]));
export const BATTLES = Object.keys(SCENARIOS);

// Battles fought in a row by one army that grows, or shrinks, with every one of them. epilogue: how it closes, by how it went.
// side: the one offered first. only: the one side that can fight a campaign whose other side changes from battle to battle.
// tree: where the war goes from each battle, first when the A side has won it, then when the G side has. With more than one the player chooses.
const way = (A, G) => ({ A: A.split(' '), G: G.split(' ') });
export const CAMPAIGNS = {
  poland: { title: 'Poland', date: 'September to October 1939', battles: Object.keys(poland),
    tree: {
      mokra: way('jordanow mlawa', 'piotrkow jordanow mlawa'), jordanow: way('mlawa lwow', 'piotrkow mlawa lwow'), mlawa: way('piotrkow oksywie', 'piotrkow brzesc oksywie'), piotrkow: way('bzura lwow', 'bzura warsaw lwow'),
      bzura: way('lwow brzesc', 'warsaw lwow modlin'), lwow: way('brzesc tomaszow', 'tomaszow brzesc'), brzesc: way('tomaszow oksywie', 'oksywie tomaszow kock'), tomaszow: way('oksywie warsaw kock', 'warsaw oksywie kock'),
      oksywie: way('warsaw modlin', 'warsaw modlin'), warsaw: way('modlin', 'modlin kock'), modlin: way('kock', 'kock') }, nation: { A: 'PL', G: 'DE' }, side: 'G',
    lead: 'The five weeks in which the war began, from the border woods at Mokra to the barricades of Warsaw, and the army that fought on after it.',
    epilogue: {
      A: ['Warsaw is still free when the rains come. Nothing like it happened: in truth Poland was overrun from both sides in five weeks, and its soldiers went on fighting abroad.', 'You held longer than anyone in the west believed possible. The men who got out will fight again in Norway, in France and over England.', 'The front is gone, and the country is about to be divided between its neighbours. The government goes abroad and does not surrender.'],
      G: ['The campaign is over in a month. For the people of Poland the worst is only beginning.', 'Poland is beaten, at a higher price than the newspapers will say.', 'The attack has stuck fast in front of Warsaw, and in the west the French are starting to move.'] } },
  europe: { title: 'Norway to Greece', date: 'April 1940 to May 1941', battles: Object.keys(europe),
    tree: {
      kvam: way('narvik', 'hannut narvik'), narvik: way('calais abbeville', 'calais arras abbeville'), hannut: way('sedan', 'sedan arras'), sedan: way('stonne arras', 'arras stonne calais'),
      stonne: way('arras abbeville', 'calais arras abbeville'), arras: way('calais abbeville', 'calais abbeville'), calais: way('abbeville saumur', 'abbeville saumur'), abbeville: way('saumur vevi', 'saumur vevi'),
      saumur: way('vevi', 'vevi thermopylae'), vevi: way('thermopylae', 'thermopylae maleme'), thermopylae: way('maleme', 'maleme') }, nation: { A: 'GB', G: 'DE' }, side: 'G', only: 'G',
    lead: 'One year and four countries: a Norwegian valley, the plains of Belgium, the Meuse, Arras, a pass in Greece and an airfield on Crete.',
    epilogue: {
      G: ['From the North Cape to the Aegean the maps are redrawn. A dozen peoples live under occupation, and Britain has not given in.', 'The countries fell one after another, but the army that is about to turn east is more tired than it looks.', 'The quick victories have stopped. There is a front in France again, as there was in 1914.'] } },
  russia: { title: 'Russia 1941', date: 'June to December 1941', battles: Object.keys(russia),
    tree: {
      raseiniai: way('dubno mogilev', 'dubno smolensk mogilev'), dubno: way('mogilev smolensk', 'smolensk mogilev yelnya'), mogilev: way('smolensk yelnya', 'smolensk yelnya'), smolensk: way('yelnya mtsensk', 'mtsensk yelnya tikhvin'),
      yelnya: way('mtsensk borodino', 'borodino mtsensk rostov'), mtsensk: way('borodino tula', 'borodino tula'), borodino: way('tula rostov tikhvin', 'rostov istra tula'), tula: way('rostov tikhvin istra', 'istra rostov tikhvin'),
      rostov: way('tikhvin istra', 'istra tikhvin'), tikhvin: way('istra klin', 'istra klin'), istra: way('klin', 'klin') }, nation: { A: 'SU', G: 'DE' }, side: 'G',
    lead: 'From the first week of the invasion to the snow in front of Moscow.',
    epilogue: {
      A: ['The invader is stopped far from Moscow, and the winter is on your side. In truth it was a much closer thing.', 'The enemy has seen the towers of Moscow through field glasses, and that is all he will see.', 'The road to Moscow is open, and the government is packing its papers.'],
      G: ['Your tanks stand at the city limits of Moscow. Nothing like it happened: in truth the army froze in the suburbs and was thrown back.', 'You came within sight of Moscow, and there the strength ran out.', 'The army is stuck in the snow, far from anywhere, and the enemy is attacking.'] } },
  africa: { title: 'North Africa', date: 'June 1941 to April 1943', battles: Object.keys(africa),
    tree: {
      halfaya: way('sidirezegh', 'sidirezegh birhakeim'), sidirezegh: way('birhakeim knightsbridge', 'birhakeim knightsbridge'), birhakeim: way('knightsbridge tobruk', 'knightsbridge tobruk'), knightsbridge: way('ruweisat alamhalfa tobruk', 'tobruk ruweisat'),
      tobruk: way('ruweisat alamhalfa', 'ruweisat alamhalfa'), ruweisat: way('alamhalfa alamein', 'alamhalfa alamein'), alamhalfa: way('alamein', 'alamein'), alamein: way('thala medenine tebaga', 'thala medenine'),
      thala: way('medenine tebaga', 'medenine tebaga'), medenine: way('tebaga longstop', 'tebaga'), tebaga: way('longstop', 'longstop') }, nation: { A: 'GB', G: 'DE' },
    lead: 'From the siege of Tobruk to the hills of Tunisia, with the Italians beside the Germans and six nations in the Eighth Army.',
    epilogue: {
      A: ['The last hill in front of Tunis is yours, and the harbour behind it is empty of ships. Italy is next.', 'The desert is behind you. By May a quarter of a million men will lay down their arms at Tunis.', 'The army is stuck in front of the hills of Tunisia, and the landing in Italy must wait.'],
      G: ['The way to Tunis is still shut. Nothing like it happened: in truth more than 230,000 men went into captivity there in May 1943.', 'You bought time with petrol you did not have. Some of the army will get out over Sicily.', 'The army has its back to the sea, and there are no ships.'] } },
  stalingrad: { title: 'Stalingrad', date: 'July 1942 to March 1943', battles: Object.keys(stalingrad),
    tree: {
      voronezh: way('kalach vertyachy', 'kalach abganerovo'), kalach: way('abganerovo vertyachy kotluban', 'abganerovo vertyachy stalingrad'), abganerovo: way('vertyachy kotluban stalingrad', 'vertyachy stalingrad kotluban'), vertyachy: way('kotluban stalingrad', 'stalingrad kotluban'),
      kotluban: way('stalingrad kletskaya', 'stalingrad kletskaya'), stalingrad: way('kletskaya verkhnekumsky', 'kletskaya verkhnekumsky'), kletskaya: way('verkhnekumsky tatsinskaya ring', 'verkhnekumsky tatsinskaya'), verkhnekumsky: way('tatsinskaya ring', 'tatsinskaya ring'),
      tatsinskaya: way('ring pavlograd kharkov43', 'ring pavlograd'), ring: way('pavlograd kharkov43', 'pavlograd kharkov43'), pavlograd: way('kharkov43', 'kharkov43') }, nation: { A: 'SU', G: 'DE' },
    lead: 'From the bend of the Don to the ruins on the Volga, to the snow in which an army was lost, and to Kharkov.',
    epilogue: {
      A: ['The ring holds, and nobody will ever call this army unbeatable again. The way back to the Dnieper begins here.', 'The city is yours, or what is left of it. The guns fall silent on 2 February.', 'The ring was opened, and the war on the Volga goes on for another winter.'],
      G: ['The road to the pocket is open and the army comes out. Nothing like it happened: in truth hardly one in fifty of the men in Stalingrad ever came home.', 'Something of the army was saved. The Caucasus is lost, and the front goes back to where it was in the spring.', 'An army of 300,000 men is gone, and nothing stands between the enemy and the Donets.'] } },
  kursk: { title: 'Kursk to Korsun', date: 'July 1943 to February 1944', battles: Object.keys(kursk),
    tree: {
      cherkasskoye: way('ponyri prokhorovka orel', 'prokhorovka ponyri'), ponyri: way('prokhorovka orel belgorod', 'prokhorovka orel'), prokhorovka: way('orel belgorod kharkov', 'orel belgorod'), orel: way('belgorod kharkov', 'belgorod akhtyrka'),
      belgorod: way('kharkov akhtyrka', 'kharkov akhtyrka'), kharkov: way('akhtyrka bukrin kyiv', 'akhtyrka bukrin'), akhtyrka: way('bukrin kyiv', 'bukrin kyiv'), bukrin: way('kyiv korsun', 'kyiv zhitomir'),
      kyiv: way('zhitomir brusilov korsun', 'zhitomir brusilov'), zhitomir: way('brusilov korsun', 'brusilov korsun'), brusilov: way('korsun', 'korsun') }, nation: { A: 'SU', G: 'DE' },
    lead: 'From the first shots of the last German summer offensive in the east, over the Dnieper to Kyiv, and to a pocket in the winter mud.',
    epilogue: {
      A: ['Your army stands far west of the Dnieper, and the front never comes back this way. Your guards colours are paid for.', 'Kyiv is free, a few weeks later than it was. The road to the west is open.', 'The winter ends with the army stuck on the Dnieper, and the west of Ukraine must wait.'],
      G: ['The front holds on the Dnieper. Nothing like it happened: in truth the army never took the offensive in the east again.', 'You bought weeks, no more. The army goes back to the west in good order.', 'The line on the Dnieper is broken, and there is no other river to stand behind.'] } },
  italy: { title: 'Sicily and Italy', date: 'July 1943 to April 1945', battles: Object.keys(italy),
    tree: {
      primosole: way('troina salerno', 'troina salerno'), troina: way('salerno termoli', 'salerno termoli'), salerno: way('termoli volturno', 'volturno termoli'), termoli: way('volturno sangro', 'volturno sangro'),
      volturno: way('sangro ortona garigliano', 'sangro garigliano'), sangro: way('ortona garigliano', 'ortona garigliano'), ortona: way('garigliano aprilia cassino', 'garigliano aprilia'), garigliano: way('aprilia cassino', 'aprilia cassino'),
      aprilia: way('cassino coriano', 'cassino coriano'), cassino: way('coriano argenta', 'coriano'), coriano: way('argenta', 'argenta') }, nation: { A: 'GB', G: 'DE' },
    lead: 'Up the boot one river at a time: the bridge below Etna, the beaches of Salerno, Ortona at Christmas, the abbey at Cassino, and the last swamp in front of the Po.',
    epilogue: {
      A: ['The gap is open, and the whole plain of the Po lies behind it. On 2 May the German armies in Italy lay down their arms, six days before all the others.', 'You are through at last, after twenty months and as many rivers. The partisans are already in the streets of Milan.', 'The mud has won. The front in Italy will not move before the war is decided elsewhere.'],
      G: ['The line in front of the Po still stands. Nothing like it happened: in truth it broke in a week in April 1945.', 'You made them fight for each river for twenty months, and Italy paid for it.', 'The line is broken, and there are no bridges left over the Po.'] } },
  normandy: { title: 'Normandy', date: 'June to September 1944', battles: Object.keys(normandy),
    tree: {
      omaha: way('lafiere montebourg carentan', 'lafiere montebourg'), lafiere: way('montebourg carentan', 'montebourg carentan'), montebourg: way('carentan cherbourg', 'carentan cherbourg'), carentan: way('cherbourg lahaye saintlo', 'cherbourg lahaye'),
      cherbourg: way('lahaye saintlo roncey', 'lahaye saintlo'), lahaye: way('saintlo roncey', 'saintlo roncey'), saintlo: way('roncey mortain', 'roncey mortain'), roncey: way('mortain saintmalo chambois', 'mortain saintmalo'),
      mortain: way('saintmalo chambois brest', 'chambois saintmalo'), saintmalo: way('chambois brest', 'chambois brest'), chambois: way('brest', 'brest') }, nation: { A: 'US', G: 'DE' },
    lead: 'From the tide line at Omaha to the last gap at Chambois, one hedgerow at a time, and to the forts of Brest.',
    epilogue: {
      A: ['Normandy and Brittany are free, and Paris with them. The army is already at the borders of Germany.', 'Normandy is yours, at a price that every field remembers.', 'The army is ashore but going nowhere, and autumn is near.'],
      G: ['The beachhead is still a beachhead. Nothing like it happened: in truth the armies in Normandy were gone by the end of August.', 'You made them pay for each hedge, and saved most of the army from the pocket.', 'The front in Normandy has gone, and with it most of the army that held it.'] } },
  holland: { title: 'Holland to the Rhine', date: 'September 1944 to April 1945', battles: Object.keys(holland),
    tree: {
      best: way('nijmegen oosterbeek', 'nijmegen'), nijmegen: way('oosterbeek woensdrecht overloon', 'oosterbeek overloon'), oosterbeek: way('woensdrecht overloon breskens', 'woensdrecht overloon'), woensdrecht: way('overloon breskens walcheren', 'breskens overloon'),
      overloon: way('breskens denbosch goch', 'breskens denbosch'), breskens: way('denbosch walcheren', 'denbosch walcheren'), denbosch: way('walcheren goch', 'walcheren goch'), walcheren: way('goch hochwald', 'goch hochwald'),
      goch: way('hochwald hamminkeln', 'hochwald'), hochwald: way('hamminkeln groningen', 'hamminkeln'), hamminkeln: way('groningen', 'groningen') }, nation: { A: 'GB', G: 'DE' },
    lead: 'Paratroopers on the Dutch bridges, a winter in the mud west of the Maas, and the last river before the heart of Germany.',
    epilogue: {
      A: ['The Rhine is far behind you, and the plain of northern Germany lies open. In Holland the people who starved through the winter are waiting for food and for you.', 'You are across the last river. It took half a year longer than the men at Arnhem had been promised.', 'The army still stands on the wrong bank of the Rhine, and in the towns of Holland people are eating tulip bulbs.'],
      G: ['The Rhine is still a border. Nothing like it happened: in truth the Allies crossed it in one night in March 1945.', 'You made them pay for each dyke and wood. It changed the date, and nothing else.', 'There is no line behind the Rhine, and no army to stand in one.'] } },
  ardennes: { title: 'The Ardennes', date: 'November 1944 to January 1945', battles: Object.keys(ardennes),
    tree: {
      schmidt: way('clervaux echternach losheim', 'clervaux losheim'), clervaux: way('echternach losheim krinkelt', 'losheim saintvith echternach'), echternach: way('losheim krinkelt', 'losheim krinkelt saintvith'), losheim: way('krinkelt lagleize', 'krinkelt saintvith lagleize'),
      krinkelt: way('saintvith lagleize', 'saintvith bastogne'), saintvith: way('lagleize bastogne hotton', 'lagleize hotton manhay'), lagleize: way('bastogne hotton celles', 'bastogne hotton'), bastogne: way('hotton manhay celles', 'hotton manhay'),
      hotton: way('manhay celles', 'manhay celles'), manhay: way('celles houffalize', 'celles houffalize'), celles: way('houffalize', 'houffalize') }, nation: { A: 'US', G: 'DE' },
    lead: 'Six weeks of snow, fog and crossroads, from the first breakthrough to the last.',
    epilogue: {
      A: ['The Bulge is gone from the map, and the Rhine is next.', 'The line is back where it was in December. It took longer than anyone at home was told.', 'The winter ends with the front bent and the armies worn out.'],
      G: ['The panzers got home across the Our. Nothing like it happened: in truth most of their tanks stayed in the snow.', 'Much of the army got away, though not much of its armour.', 'The last reserves in the west are spent.'] } },
  hungary: { title: 'Hungary and Vienna', date: 'September 1944 to April 1945', battles: Object.keys(hungary),
    tree: {
      torda: way('debrecen nyiregyhaza', 'debrecen nyiregyhaza'), debrecen: way('nyiregyhaza kecskemet bicske', 'nyiregyhaza kecskemet'), nyiregyhaza: way('kecskemet bicske', 'kecskemet bicske'), kecskemet: way('bicske szekesfehervar budapest', 'bicske szekesfehervar'),
      bicske: way('szekesfehervar budapest', 'szekesfehervar budapest'), szekesfehervar: way('budapest hron', 'budapest hron'), budapest: way('hron balaton bratislava', 'hron balaton'), hron: way('balaton bratislava vienna', 'balaton bratislava'),
      balaton: way('bratislava vienna', 'bratislava vienna'), bratislava: way('vienna orechov', 'vienna orechov'), vienna: way('orechov', 'orechov') }, nation: { A: 'SU', G: 'DE' },
    lead: 'Tanks on the great plain, a siege of fifty days, the last German offensive of the war, and Vienna in spring.',
    epilogue: {
      A: ['Vienna has fallen with its great bridge still standing, and Brno after it. In two weeks the war in Europe is over.', 'The Danube is yours from the Iron Gates to the Vienna Woods, and the price stands on the memorials of every town along it.', 'The army is still fighting for the lakes and hills of Hungary while others race for Berlin.'],
      G: ['The front in Hungary still holds. Nothing like it happened: in truth the last offensive drowned in mud, and Vienna was lost three weeks later.', 'You kept the oil wells for a few more weeks, for tanks that were no longer there.', 'The last armoured army is gone, and the enemy is in Vienna.'] } },
  berlin: { title: 'The road to Berlin', date: 'June 1944 to May 1945', battles: Object.keys(berlin),
    tree: {
      bobruisk: way('radzymin studzianki', 'radzymin studzianki'), radzymin: way('studzianki poznan', 'studzianki'), studzianki: way('poznan arnswalde breslau', 'poznan breslau'), poznan: way('arnswalde breslau konigsberg', 'arnswalde breslau'),
      arnswalde: way('breslau kolberg seelow', 'breslau kolberg'), breslau: way('kolberg konigsberg', 'kolberg konigsberg'), kolberg: way('konigsberg seelow', 'konigsberg seelow'), konigsberg: way('seelow bautzen', 'seelow'),
      seelow: way('bautzen halbe berlin', 'bautzen halbe'), bautzen: way('halbe berlin', 'halbe berlin'), halbe: way('berlin', 'berlin') }, nation: { A: 'SU', G: 'DE' },
    lead: 'From the swamps of Belarus over the Vistula and the Oder to the Reichstag.',
    epilogue: {
      A: ['The war in Europe is over. The men who are left write their names on the walls of the Reichstag, and the towns they came from.', 'Berlin has surrendered. It took longer than the marshals had promised, and cost more.', 'The city still holds out, and the armies of the west are at the Elbe.'],
      G: ['The city has held for a week longer. It changes nothing: the war was lost long before, and every day of it cost thousands of lives.', 'The end came a little later. Many used the time to flee to the west.', 'It is over. On 8 May the guns fall silent in Europe.'] } },
};
// Step by step: whoever wins, the battle that came next in the war is always offered, and offered first. The others are ways to skip ahead.
for (const { battles, tree } of Object.values(CAMPAIGNS)) battles.slice(0, -1).forEach((b, i) => {
  for (const w of ['A', 'G']) tree[b][w] = [...new Set([battles[i + 1], ...tree[b][w]])].slice(0, 3);
});
for (const [id, { battles, side, epilogue, ...c }] of Object.entries(ARMIES)) {
  const list = battles.split(' '), way = (i, skip) => [list[i + 1], list[i + skip]].filter(Boolean).slice(0, skip || 1), tree = {};
  list.slice(0, -1).forEach((b, i) => { tree[b] = side ? { [side]: way(i, 2), [other(side)]: way(i) } : { A: way(i, 2), G: way(i, 3) }; }); // where both can be played, each side's victory passes over another battle
  CAMPAIGNS[id] = side ? { ...c, side, only: side, battles: list, tree, epilogue: { [side]: epilogue } } : { ...c, side: 'A', battles: list, tree, epilogue }; // without a side both can be played
}
export const campaignOf = (scn) => Object.keys(CAMPAIGNS).find((c) => CAMPAIGNS[c].battles.includes(scn));

const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], LONG = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
// What the clock says on a turn.
export function clock(scn, turn) {
  const sc = SCENARIOS[scn];
  if (sc.days) { // the days of the battle, spread over its turns so that the last turn falls on the last day
    const { from: [m, d], to: [m2, d2], parts } = sc.days, days = (m2 === m ? d2 : d2 + LONG[m - 1]) - d, blocks = Math.ceil(sc.turns / parts.length) - 1;
    const block = Math.floor((turn - 1) / parts.length), n = d + (blocks ? Math.round((block * Math.max(days, blocks)) / blocks) : 0), over = n > LONG[m - 1];
    return `${over ? n - LONG[m - 1] : n} ${MONTHS[(m - 1 + over) % 12]}, ${parts[(turn - 1) % parts.length][0]}`;
  }
  const [h, m] = sc.hours[0].split(':').map(Number), t = h * 60 + m + (turn - 1) * sc.hours[1];
  return `${String(Math.floor(t / 60) % 24).padStart(2, '0')}:${String(t % 60).padStart(2, '0')}`;
}
// True solar time on a turn, for the light.
export const solarHour = (sc, turn) => (sc.days ? sc.days.parts[(turn - 1) % sc.days.parts.length][1] : sc.sun.solar + (turn - 1) * sc.sun.step);
