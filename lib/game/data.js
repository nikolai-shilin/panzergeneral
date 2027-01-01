// All game data: terrain, unit types, battles and campaigns. Unit numbers are our own tuning. Skills and leaders are in skills.js.
// The battles follow the record: places, dates, start lines and the units that were there. See docs/battles.md. They are
// written down in battles/, their maps come from maps.js, and this file puts the two together.
import { MAPS } from './maps.js';
import { ROUTES } from './routes.js';
import { BEFORE } from './before.js';
import { balance } from './balance.js';
import { ALIKE, LATE_POOL, OWN, truth } from './real.js';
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
import marches from './battles/routes.js';
import balkans from './battles/balkans.js';
import crete from './battles/crete.js';
import crimea from './battles/crimea.js';
import fronts from './battles/fronts.js';

// Two sides, A (Allied) and G (German). Which army side A is depends on the battle. The Italians fight on side G until 1943.
export const NATIONS = {
  FI: { name: 'Finnish Army', short: 'Finnish', color: '#4a6f9c', dark: '#22374f', ink: '#eef5fd' },
  SU: { name: 'Red Army', short: 'Soviet', color: '#c2402f', dark: '#74201a', ink: '#fff1ec' },
  US: { name: 'US Army', short: 'American', color: '#5d7a35', dark: '#33451b', ink: '#f6fbe9' },
  PL: { name: 'Polish Army', short: 'Polish', color: '#a84768', dark: '#5a1d33', ink: '#fff0f4' },
  FR: { name: 'French Army', short: 'French', color: '#7061ab', dark: '#342b5c', ink: '#f4f0ff' },
  GB: { name: 'British forces', short: 'British', color: '#9d7a3e', dark: '#523c1a', ink: '#fff7e8' },
  DE: { name: 'German forces', short: 'German', color: '#51657a', dark: '#2a3745', ink: '#eef4f9' },
  GR: { name: 'Greek Army', short: 'Greek', color: '#3f6fa3', dark: '#1f3a59', ink: '#eef6ff' },
  YU: { name: 'Yugoslav Army', short: 'Yugoslav', color: '#5a6b94', dark: '#2b3550', ink: '#f0f4ff' },
  YP: { name: 'Yugoslav Partisans', short: 'Partisan', color: '#a8483a', dark: '#5f231b', ink: '#fff1ec' },
  CS: { name: 'Czechoslovak forces', short: 'Czechoslovak', color: '#3d63a8', dark: '#1d3158', ink: '#eef3ff' },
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
  n_t34: U('FI', 'tank', 'Captured T-34/76', 230, 6, 'track', 2, 1, 7, 9, 11, 0, 13, 4, 9, 8, 48),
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
  // ---- the Balkans, 1940 to 1945
  e_inf: U('GR', 'inf', 'Greek infantry', 85, 3, 'leg', 2, 1, 3, 7, 3, 0, 6, 9, 6, 7, 0, { truck: true }),
  e_evz: U('GR', 'inf', 'Evzones', 115, 4, 'leg', 2, 1, 5, 9, 4, 0, 6, 10, 6, 7, 0, {}),
  e_cav: U('GR', 'inf', 'Greek cavalry', 120, 5, 'leg', 3, 1, 4, 8, 3, 0, 6, 8, 6, 7, 0, { mounts: true }),
  e_sap: U('GR', 'eng', 'Greek sappers', 140, 3, 'leg', 2, 1, 4, 9, 5, 0, 7, 9, 6, 6, 0, { truck: true }),
  e_37: U('GR', 'at', '37 mm gun', 120, 1, 'leg', 2, 1, 9, 3, 8, 0, 5, 4, 6, 7, 0, { truck: true, fixed: true }),
  e_65: U('GR', 'art', '75 mm mountain guns', 175, 2, 'leg', 1, 3, 3, 10, 5, 0, 4, 3, 5, 7, 0, { truck: true }),
  e_75: U('GR', 'art', '75 mm field guns', 185, 1, 'leg', 1, 3, 3, 10, 6, 0, 4, 2, 5, 8, 0, { truck: true, fixed: true }),
  e_aa: U('GR', 'aa', '37 mm anti-air', 140, 1, 'leg', 2, 2, 5, 4, 3, 10, 4, 3, 9, 7, 0, { truck: true, fixed: true }),
  e_24: U('GR', 'ftr', 'PZL P.24', 245, 12, 'air', 4, 1, 8, 4, 2, 10, 7, 9, 9, 6, 58),
  y_inf: U('YU', 'inf', 'Yugoslav infantry', 80, 3, 'leg', 2, 1, 3, 7, 3, 0, 6, 8, 6, 8, 0, { truck: true }),
  y_ass: U('YU', 'inf', 'Assault battalion', 115, 3, 'leg', 2, 1, 5, 9, 4, 0, 6, 9, 6, 7, 0, { truck: true }),
  y_cav: U('YU', 'inf', 'Yugoslav cavalry', 120, 5, 'leg', 3, 1, 4, 8, 3, 0, 6, 8, 6, 7, 0, { mounts: true }),
  y_sap: U('YU', 'eng', 'Yugoslav sappers', 140, 3, 'leg', 2, 1, 4, 9, 5, 0, 7, 9, 6, 6, 0, { truck: true }),
  y_r35: U('YU', 'tank', 'Renault R35', 170, 4, 'track', 2, 1, 5, 6, 6, 0, 12, 3, 8, 7, 34),
  y_37: U('YU', 'at', 'Škoda 37 mm', 125, 1, 'leg', 2, 1, 9, 3, 9, 0, 5, 4, 6, 8, 0, { truck: true, fixed: true }),
  y_75: U('YU', 'art', '75 mm field guns', 185, 1, 'leg', 1, 3, 3, 10, 6, 0, 4, 2, 5, 8, 0, { truck: true, fixed: true }),
  y_40: U('YU', 'aa', 'Bofors 40 mm', 145, 1, 'leg', 2, 2, 5, 4, 4, 10, 4, 3, 9, 7, 0, { truck: true, fixed: true }),
  y_109: U('YU', 'ftr', 'Bf 109 E', 305, 13, 'air', 4, 1, 9, 4, 3, 12, 8, 9, 10, 6, 58),
  t_inf: U('YP', 'inf', 'Partisans', 75, 4, 'leg', 3, 1, 4, 7, 3, 0, 5, 9, 6, 6, 0, {}),
  t_pro: U('YP', 'inf', 'Proletarians', 110, 4, 'leg', 3, 1, 5, 9, 4, 0, 6, 10, 6, 6, 0, {}),
  t_bom: U('YP', 'eng', 'Bomb throwers', 135, 4, 'leg', 2, 1, 5, 9, 6, 0, 6, 9, 6, 5, 0, {}),
  t_stu: U('YP', 'tank', 'M3A3 Stuart', 165, 7, 'track', 2, 1, 7, 6, 8, 1, 9, 3, 8, 8, 46),
  t_t34: U('YP', 'tank', 'T-34/85', 275, 6, 'track', 2, 1, 9, 10, 14, 0, 14, 4, 9, 7, 48),
  t_47: U('YP', 'at', 'Captured 47 mm gun', 115, 1, 'leg', 2, 1, 8, 4, 9, 0, 5, 4, 6, 6, 0, { truck: true, fixed: true }),
  t_75: U('YP', 'art', '75 mm mountain guns', 175, 2, 'leg', 1, 3, 3, 10, 6, 0, 4, 3, 5, 6, 0, { truck: true }),
  t_37: U('YP', 'aa', '37 mm anti-air', 140, 1, 'leg', 2, 2, 5, 4, 3, 10, 4, 3, 9, 7, 0, { truck: true, fixed: true }),
  t_il2: U('YP', 'atk', 'Il-2', 340, 11, 'air', 3, 1, 5, 11, 13, 4, 11, 11, 10, 4, 60),
  i_alp: U('IT', 'inf', 'Alpini', 115, 4, 'leg', 2, 1, 5, 8, 3, 0, 7, 9, 6, 7, 0, {}),
  i_l3: U('IT', 'rec', 'L3/35 tankette', 85, 6, 'track', 3, 1, 5, 6, 2, 0, 6, 3, 7, 7, 40, { armored: true }),
  i_g50: U('IT', 'ftr', 'Fiat G.50', 260, 12, 'air', 4, 1, 8, 3, 2, 10, 8, 9, 9, 6, 56),
  i_87: U('IT', 'atk', 'Ju 87 B', 270, 10, 'air', 3, 1, 4, 12, 11, 1, 8, 8, 7, 4, 56),
  // ---- Czechoslovaks: the Slovak rising, Prague, and the corps that came with the Red Army
  c_inf: U('CS', 'inf', 'Czechoslovak infantry', 95, 3, 'leg', 2, 1, 4, 8, 5, 0, 6, 9, 6, 7, 0, { truck: true }),
  c_ins: U('CS', 'inf', 'Insurgents', 70, 4, 'leg', 3, 1, 4, 7, 5, 0, 5, 9, 6, 6, 0, {}),
  c_sap: U('CS', 'eng', 'Czechoslovak sappers', 140, 3, 'leg', 2, 1, 5, 9, 6, 0, 7, 9, 6, 6, 0, { truck: true }),
  c_38: U('CS', 'tank', 'LT vz. 38', 160, 6, 'track', 2, 1, 7, 6, 7, 0, 10, 3, 8, 7, 42),
  c_t34: U('CS', 'tank', 'T-34/85', 275, 6, 'track', 2, 1, 9, 10, 14, 0, 14, 4, 9, 7, 48),
  c_37: U('CS', 'at', 'Škoda 37 mm', 125, 1, 'leg', 2, 1, 9, 3, 9, 0, 5, 4, 6, 8, 0, { truck: true, fixed: true }),
  c_zis: U('CS', 'at', 'ZiS-3 battery', 150, 1, 'leg', 2, 1, 8, 6, 12, 0, 6, 4, 6, 7, 0, { truck: true, fixed: true }),
  c_75: U('CS', 'art', '10 cm howitzers', 195, 1, 'leg', 1, 3, 3, 11, 7, 0, 4, 2, 5, 7, 0, { truck: true, fixed: true }),
  c_aa: U('CS', 'aa', '37 mm anti-air', 140, 1, 'leg', 2, 2, 5, 4, 3, 10, 4, 3, 9, 7, 0, { truck: true, fixed: true }),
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
  // ---- on call where they came late or in small numbers; the computer calls up others
  g_mard: U('DE', 'at', 'Marder III', 185, 5, 'track', 2, 1, 9, 5, 13, 0, 8, 2, 5, 7, 42, { armored: true }),
  g_wespe: U('DE', 'art', 'Wespe', 260, 5, 'track', 1, 3, 2, 11, 6, 0, 7, 2, 5, 6, 40, { armored: true, fixed: true }),
  g_hum: U('DE', 'art', 'Hummel', 345, 5, 'track', 1, 3, 2, 14, 8, 0, 8, 2, 5, 5, 38, { armored: true, fixed: true }),
  g_wirb: U('DE', 'aa', 'Wirbelwind', 230, 5, 'track', 2, 2, 7, 10, 5, 13, 10, 3, 10, 6, 40, { armored: true }),
  r_su152: U('SU', 'art', 'SU-152', 370, 4, 'track', 2, 2, 4, 16, 14, 0, 15, 3, 8, 4, 32, { armored: true }),
  u_m5: U('US', 'tank', 'M5A1 Stuart', 150, 7, 'track', 3, 1, 7, 6, 7, 1, 9, 3, 8, 8, 46),
  u_m24: U('US', 'tank', 'M24 Chaffee', 220, 7, 'track', 3, 1, 8, 9, 11, 1, 10, 3, 8, 8, 48),
  u_p51: U('US', 'ftr', 'P-51 Mustang', 360, 15, 'air', 4, 1, 11, 5, 4, 14, 10, 10, 11, 6, 84),
  b_sex: U('GB', 'art', 'Sexton', 295, 6, 'track', 1, 3, 3, 12, 8, 0, 9, 2, 7, 7, 42, { armored: true, fixed: true }),
  i_l6: U('IT', 'rec', 'L6/40', 120, 6, 'track', 3, 1, 6, 6, 4, 2, 8, 3, 7, 7, 40, { armored: true }),
};
// those that stand in for another, with what they do better or worse (real.js)
for (const [id, [as, name]] of Object.entries(ALIKE)) TYPES[id] = { ...TYPES[as], ...OWN[id], name };

export const TRUCK = { move: 8, mc: 'wheel', def: 2, close: 1, airdef: 3 };

// What each army can call up.
const POOLS = {
  GR: ['e_inf', 'e_evz', 'e_cav', 'e_sap', 'e_37', 'e_65', 'e_75', 'e_aa', 'e_24'],
  GRGB: ['e_inf', 'e_evz', 'e_sap', 'e_65', 'b_inf', 'b_eng', 'b_mk6', 'b_mat', 'b_car', 'b_2pdr', 'b_25pdr', 'b_40', 'b_hur'], // Crete and the end in Greece
  YU: ['y_inf', 'y_ass', 'y_cav', 'y_sap', 'y_r35', 'y_37', 'y_75', 'y_40', 'y_109'],
  YP: ['t_inf', 't_pro', 't_bom', 't_47', 't_75'],
  YP44: ['t_inf', 't_pro', 't_bom', 't_stu', 't_47', 't_75', 't_37', 'b_25pdr'],
  YP45: ['t_inf', 't_pro', 't_bom', 't_t34', 't_stu', 't_47', 't_75', 'r_m30', 't_37', 't_il2'],
  IT40: ['i_inf', 'i_alp', 'i_bers', 'i_eng', 'i_l3', 'i_m13', 'i_47', 'i_75', 'i_g50', 'i_87'],
  DEHR: ['g_inf', 'g_pie', 'g_pz3', 'g_50', 'g_lefhe', 'g_222e', 'g_87', 'i_inf', 'i_l3', 'i_75'], // occupation troops in Yugoslavia
  CS44: ['c_inf', 'c_ins', 'c_sap', 'c_38', 'c_37', 'c_zis', 'c_75', 'c_aa'],
  CS45: ['c_inf', 'c_ins', 'c_sap', 'c_38', 'c_37', 'c_75'],
  DEHR44: ['g_gren', 'g_pzgren', 'g_pio', 'g_pz4', 'g_stug', 'g_pak', 'g_lefh', 'g_222'], // against the rising in Slovakia
  FR44: ['f_inf', 'f_sap', 'u_m4', 'u_m18', 'u_57', 'u_m2', 'u_m7', 'u_m16', 'u_m8', 'u_p47'], // the French army that America armed
  AUS: ['b_inf', 'b_eng', 'b_mat', 'b_mk6', 'b_cru', 'b_car', 'b_2pdr', 'b_25pdr', 'b_40', 'b_hur'],
  MTN: ['g_inf', 'g_pie', 'g_37', 'g_lefhe', 'g_109e', 'g_87'], // mountain troops in the Arctic, 1941
  MTN42: ['g_inf', 'g_pie', 'g_stugb', 'g_50', 'g_pak', 'g_37', 'g_lefhe', 'g_werfer', 'g_109', 'g_87'], // mountain troops and Jäger
  MTN43: ['g_gren', 'g_pio', 'g_stug', 'g_pak', 'g_lefh', 'g_werfer', 'g_88', 'g_109', 'g_87', 'g_190'],
  FI: ['n_inf', 'n_ski', 'n_eng', 'n_37', 'n_76'],
  SU: ['r_t34', 'r_t70', 'r_su122', 'r_su152', 'r_rifle', 'r_para', 'r_sap', 'r_zis', 'r_m30', 'r_bm13', 'r_61k', 'r_ba64', 'r_la5', 'r_il2'],
  US: ['u_rifle', 'u_para', 'u_ranger', 'u_arminf', 'u_eng', 'u_m4', 'u_m5', 'u_m18', 'u_57', 'u_m2', 'u_m7', 'u_m16', 'u_m8', 'u_p47', 'u_p51'],
  US45: ['u_rifle', 'u_para', 'u_ranger', 'u_arminf', 'u_eng', 'u_m4', 'u_m5', 'u_m24', 'u_m18', 'u_57', 'u_m2', 'u_m7', 'u_m16', 'u_m8', 'u_p47', 'u_p51'],
  PL: ['p_inf', 'p_cav', 'p_sap', 'p_7tp', 'p_tks', 'p_37', 'p_75', 'p_40', 'p_11', 'p_23'],
  FR: ['f_inf', 'f_sap', 'f_h39', 'f_s35', 'f_b1', 'f_p178', 'f_25', 'f_75', 'f_40', 'f_ms'],
  GB: ['b_inf', 'b_eng', 'b_mat', 'b_mk6', 'b_car', 'b_2pdr', 'b_25pdr', 'b_40', 'b_hur'],
  SU41: ['r_rif', 'r_sap', 'r_t26', 'r_bt7', 'r_t34', 'r_kv1', 'r_45', 'r_m30', 'r_61k', 'r_ba10', 'r_i16', 'r_il2'],
  GB42: ['b_inf', 'b_eng', 'b_cru', 'b_mat', 'b_gra', 'b_hum', 'b_car', 'b_2pdr', 'b_6pdr', 'b_25pdr', 'b_40', 'b_hur', 'b_kit'],
  GB43: ['b_inf', 'b_para', 'b_eng', 'b_she', 'b_cru', 'b_gra', 'b_hum', 'b_car', 'b_6pdr', 'b_25pdr', 'b_40', 'b_hur', 'b_kit'],
  GB44: ['b_inf', 'b_para', 'b_eng', 'b_she', 'b_ff', 'b_chu', 'b_hum', 'b_car', 'b_6pdr', 'b_17', 'b_25pdr', 'b_sex', 'b_40', 'b_typ'],
  GB45: ['b_inf', 'b_para', 'b_eng', 'b_she', 'b_ff', 'b_com', 'b_chu', 'b_hum', 'b_car', 'b_6pdr', 'b_17', 'b_25pdr', 'b_sex', 'b_40', 'b_typ'],
  GB6A: ['b_inf', 'b_para', 'b_eng', 'b_she', 'b_ff', 'b_chu', 'b_hum', 'b_tet', 'b_car', 'b_6pdr', 'b_17', 'b_25pdr', 'b_sex', 'b_40', 'b_typ'],
  SU42: ['r_rif', 'r_rifle', 'r_sap', 'r_t34', 'r_t70', 'r_kv1', 'r_45', 'r_zis', 'r_m30', 'r_bm13', 'r_61k', 'r_ba64', 'r_la5', 'r_il2'],
  SU44: ['r_rifle', 'r_sap', 'r_t3485', 'r_t34', 'r_is2', 'r_su122', 'r_isu', 'r_su152', 'r_zis', 'r_m30', 'r_bm13', 'r_61k', 'r_ba64', 'r_la5', 'r_il2'],
  AK41: ['g_inf', 'g_sch', 'g_pie', 'g_pz2', 'g_pz3', 'g_pz4d', 'g_37', 'g_50', 'g_lefhe', 'g_88e', 'g_222e', 'g_109e', 'g_87b', 'i_inf', 'i_bers', 'i_m13', 'i_47', 'i_75', 'i_ab', 'i_l6', 'i_mc'],
  AK42: ['g_inf', 'g_sch', 'g_pie', 'g_pz3', 'g_pz3j', 'g_pz4f', 'g_50', 'g_lefhe', 'g_88e', 'g_222e', 'g_109e', 'g_87b', 'i_inf', 'i_bers', 'i_eng', 'i_m13', 'i_sem', 'i_47', 'i_75', 'i_ab', 'i_l6', 'i_mc'],
  DE42: ['g_inf', 'g_sch', 'g_pie', 'g_pz3', 'g_pz3j', 'g_pz4f', 'g_stugb', 'g_50', 'g_pak', 'g_mard', 'g_lefhe', 'g_werfer', 'g_88e', 'g_222e', 'g_109', 'g_87'],
  DE44A: ['g_gren', 'g_fj', 'g_pzgren', 'g_mg', 'g_pio', 'g_pz4', 'g_pz5', 'g_tig2', 'g_stug', 'g_hetz', 'g_pak', 'g_mard', 'g_lefh', 'g_wespe', 'g_hum', 'g_werfer', 'g_88', 'g_wirb', 'g_222', 'g_109'],
  CRETE: ['g_inf', 'g_fj', 'g_sch', 'g_pie', 'g_pz2', 'g_pz3', 'g_37', 'g_lefhe', 'g_88e', 'g_222e', 'g_109e', 'g_87b'],
  DE43I: ['g_gren', 'g_fj', 'g_pzgren', 'g_mg', 'g_pio', 'g_pz3j', 'g_pz4', 'g_stug', 'g_pak', 'g_mard', 'g_lefh', 'g_wespe', 'g_hum', 'g_werfer', 'g_88', 'g_222', 'g_109', 'g_190'],
  DE45: ['g_gren', 'g_fj', 'g_volk', 'g_pzgren', 'g_pio', 'g_pz4', 'g_pz5', 'g_tiger', 'g_tig2', 'g_stug', 'g_hetz', 'g_pak', 'g_lefh', 'g_werfer', 'g_88', 'g_wirb', 'g_222', 'g_109', 'g_190d', 'g_ta152', 'g_he162', 'g_me163', 'g_190f'],
  DE39: ['g_inf', 'g_sch', 'g_pie', 'g_pz2', 'g_pz3', 'g_pz4d', 'g_37', 'g_lefhe', 'g_88e', 'g_222e', 'g_109e', 'g_87b'],
  DE40: ['g_inf', 'g_sch', 'g_pie', 'g_pz2', 'g_38t', 'g_pz3', 'g_pz4d', 'g_37', 'g_lefhe', 'g_88e', 'g_222e', 'g_109e', 'g_87b'],
  DE41: ['g_inf', 'g_sch', 'g_pie', 'g_pz2', 'g_38t', 'g_pz3', 'g_pz4d', 'g_stugb', 'g_37', 'g_lefhe', 'g_88e', 'g_222e', 'g_109e', 'g_87b'],
  DE43: ['g_gren', 'g_pzgren', 'g_pio', 'g_pz4', 'g_pz5', 'g_tiger', 'g_stug', 'g_pak', 'g_mard', 'g_lefh', 'g_wespe', 'g_hum', 'g_werfer', 'g_88', 'g_222', 'g_109', 'g_87'],
  DE44: ['g_gren', 'g_pzgren', 'g_mg', 'g_pio', 'g_pz4', 'g_pz5', 'g_stug', 'g_pak', 'g_mard', 'g_lefh', 'g_wespe', 'g_hum', 'g_werfer', 'g_88', 'g_wirb', 'g_222', 'g_109'],
};

// Turns a battle as written into what the rules use: places become hexes 'x,y', and groups of units spread over the free
// hexes round the place they are given, nearest first and towards their own side.
const cube = (x, y) => { const q = x - (y - (y & 1)) / 2; return [q, y, -q - y]; };
const gap = (a, b, c, d) => { const p = cube(a, b), q = cube(c, d); return Math.max(Math.abs(p[0] - q[0]), Math.abs(p[1] - q[1]), Math.abs(p[2] - q[2])); };
const COUNT = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve'];
// Where the attacker may leave some of the marked places, both orders say how many count. The number comes from balance.js, so the battles do not name it.
function orders(b) {
  const all = b.objectives.length, need = b.need ?? all, keep = all - need + 1; if (need >= all) return {};
  const mine = `Hold ${COUNT[need]} of the ${COUNT[all]} marked places at once.`, theirs = b.briefDef.replace(/at least one (of the marked places|marked place)/, `at least ${COUNT[keep]} marked places`);
  return { brief: `${b.brief} ${mine}`, briefDef: theirs === b.briefDef ? `${theirs} Keep at least ${COUNT[keep]} marked places.` : theirs };
}
function compose(id, written) {
  const b = balance(id, written); Object.assign(b, orders(b));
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
  const waves = (b.waves || []).map((v) => ({ ...v, units: spread(v.units, v.side, new Set()) })); truth(id, [units.A, units.G, ...waves.map((v) => v.units)]);
  const ports = b.ports && Object.fromEntries(Object.entries(b.ports).map(([s, l]) => [s, l.map(k)])), pool = { A: POOLS[LATE_POOL[id] || b.pool.A], G: POOLS[b.pool.G] };
  const show = b.show ? [at(b.show[0]), ...b.show.slice(1)] : [at(b.objectives[0]), 72, 0.5]; // the view behind the title: where, how far off, which way round
  return { ...b, id, show, map, rivers: M.rivers || [], hexKm: M.hexKm, style: M.style, sea: !!M.sea, names, roads, rails, objectives, owned, units, waves, ports, pool };
}
export const SCENARIOS = Object.fromEntries(Object.entries({ ...poland, ...europe, ...russia, ...africa, ...stalingrad, ...kursk, ...italy, ...normandy, ...holland, ...ardennes, ...hungary, ...berlin, ...single, ...marches, ...balkans, ...crete, ...crimea, ...fronts }).map(([id, b]) => [id, compose(id, b)]));
export const BATTLES = Object.keys(SCENARIOS);

// The campaigns: each a real army on the way it went (routes.js), in chapters. The next battle always follows. A victory can also pass over
// one, and a defeat can also give up the chapter and go on where the army stood next. Those in before.js are only there to be finished.
export const CAMPAIGNS = {};
for (const [id, { chapters, side, epilogue, ...r }] of Object.entries(ROUTES)) {
  const battles = chapters.flatMap((c) => c.battles), tree = {}, years = chapters.map((c) => c.season.match(/19\d\d/g)), from = years[0][0], to = years.at(-1).at(-1); let first = 0;
  const parts = chapters.map((c) => { const q = { ...c, first }; first += c.battles.length; return q; });
  for (const [n, c] of parts.entries()) c.battles.forEach((b, i) => {
    const k = c.first + i, next = battles[k + 1]; if (!next) return;
    tree[b] = { [side]: battles.slice(k + 1, k + 3), [other(side)]: [...new Set([next, parts[n + 1]?.battles[0] || next])] };
  });
  CAMPAIGNS[id] = { ...r, side, only: side, date: from === to ? from : `${from} to ${to}`, battles, chapters: parts, tree, epilogue: { [side]: epilogue } };
}
export const MENU = Object.keys(CAMPAIGNS);
for (const [id, c] of Object.entries(BEFORE)) CAMPAIGNS[id] = { ...c, old: true };
export const campaignOf = (scn) => MENU.find((c) => CAMPAIGNS[c].battles.includes(scn));
export const chapterOf = (id, scn) => CAMPAIGNS[id]?.chapters?.findIndex((c) => c.battles.includes(scn)) ?? -1;

const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], LONG = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
// Every battle in the order of time, under the season it was fought in.
const SEASONS = ['Winter', 'Spring', 'Summer', 'Autumn'], when = (b) => { const sc = SCENARIOS[b], [day, month] = sc.date.match(/(\d+)(?: \w+ \d+)?/) ? [+sc.date.match(/\d+/)[0], MONTHS.findIndex((m) => sc.date.includes(m) && !MONTHS.some((o) => sc.date.includes(o) && sc.date.indexOf(o) < sc.date.indexOf(m)))] : [1, 0]; const y = +sc.date.match(/19\d\d/)[0]; return { y, month, day }; };
export const SEASON_LIST = BATTLES.map((b) => ({ b, ...when(b) })).sort((a, b) => a.y - b.y || a.month - b.month || a.day - b.day).reduce((out, { b, y, month }) => {
  const s = SEASONS[Math.floor(((month + 1) % 12) / 3)], w = month === 11 ? y : y - 1, title = s === 'Winter' ? `Winter ${w} to ${w + 1}` : `${s} ${y}`; if (out.at(-1)?.title !== title) out.push({ title, battles: [] }); out.at(-1).battles.push(b); return out;
}, []);
// What the clock says on a turn.
// The weather as a battle writes it, one letter for each turn: what the rules make of it, and what it is where it differs from the plain word.
export const SKY = { c: { sky: 'clear' }, o: { sky: 'cloud' }, f: { sky: 'cloud', fog: true }, r: { sky: 'rain' }, s: { sky: 'rain', snow: true } };
export function skyAt(scn, turn) { const { sky: row, snow } = SCENARIOS[scn], q = SKY[row[Math.min(turn, row.length) - 1]]; return { ...q, snow: q.sky === 'rain' && !!(q.snow || snow) }; }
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
