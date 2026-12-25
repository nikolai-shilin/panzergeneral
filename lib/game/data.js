// All game data: terrain, unit types, battles and campaigns. Unit numbers are our own tuning. Skills and leaders are in skills.js.
// The battles follow the record: places, dates, start lines and the units that were there. See docs/battles.md. They are
// written down in battles/, their maps come from maps.js, and this file puts the two together.
import { MAPS } from './maps.js';
import kursk from './battles/kursk.js';
import normandy from './battles/normandy.js';
import ardennes from './battles/ardennes.js';

// Two sides, A (Allied) and G (German). Which army side A is depends on the battle.
export const NATIONS = {
  SU: { name: 'Red Army', short: 'Soviet', color: '#c2402f', dark: '#74201a', ink: '#fff1ec' },
  US: { name: 'US Army', short: 'American', color: '#5d7a35', dark: '#33451b', ink: '#f6fbe9' },
  DE: { name: 'German forces', short: 'German', color: '#51657a', dark: '#2a3745', ink: '#eef4f9' },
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
  ({ nat, side: nat === 'DE' ? 'G' : 'A', cls, name, cost, move, mc, spot, range, init, soft, hard, air, def, close, airdef, ammo, fuel,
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
};

export const TRUCK = { move: 8, mc: 'wheel', def: 2, close: 1, airdef: 3 };

// What each army can call up.
const POOLS = {
  SU: ['r_t34', 'r_t70', 'r_su122', 'r_rifle', 'r_para', 'r_sap', 'r_zis', 'r_m30', 'r_bm13', 'r_61k', 'r_ba64', 'r_la5', 'r_il2'],
  US: ['u_rifle', 'u_para', 'u_ranger', 'u_arminf', 'u_eng', 'u_m4', 'u_m18', 'u_57', 'u_m2', 'u_m7', 'u_m16', 'u_m8', 'u_p47'],
  DE43: ['g_gren', 'g_pzgren', 'g_pio', 'g_pz4', 'g_pz5', 'g_tiger', 'g_stug', 'g_pak', 'g_lefh', 'g_werfer', 'g_88', 'g_222', 'g_109', 'g_87'],
  DE44: ['g_gren', 'g_pzgren', 'g_mg', 'g_pio', 'g_pz4', 'g_pz5', 'g_stug', 'g_pak', 'g_lefh', 'g_werfer', 'g_88', 'g_222', 'g_109'],
};

// Turns a battle as written into what the rules use: places become hexes 'x,y', and groups of units spread over the free
// hexes round the place they are given, nearest first and towards their own side.
const cube = (x, y) => { const q = x - (y - (y & 1)) / 2; return [q, y, -q - y]; };
const gap = (a, b, c, d) => { const p = cube(a, b), q = cube(c, d); return Math.max(Math.abs(p[0] - q[0]), Math.abs(p[1] - q[1]), Math.abs(p[2] - q[2])); };
function compose(id, b) {
  const M = MAPS[id], map = M.map, h = map.length, w = map[0].length, names = { ...M.places, ...b.names }, by = {}; for (const k in names) by[names[k]] = k;
  const at = (p) => { if (Array.isArray(p)) return p; const k = /^\d+,\d+$/.test(p) ? p : by[p]; if (!k) throw new Error(`${id}: no place called ${p}`); return k.split(',').map(Number); }, k = (p) => at(p).join();
  const roads = b.roads.map((l) => l.map(at)), rails = b.rails || [], objectives = b.objectives.map(k), other = { A: 'G', G: 'A' };
  const owned = { A: [], G: [] }; for (const side in b.owned) owned[side] = b.owned[side].map(k);
  if (b.rest) for (const q in names) { const [x, y] = q.split(',').map(Number); if ((map[y][x] === 't' || objectives.includes(q)) && !owned[other[b.rest]].includes(q) && !owned[b.rest].includes(q)) owned[b.rest].push(q); }
  const spread = (groups, side, taken) => {
    const out = [], back = (x, y) => ({ n: y, s: h - 1 - y, w: x, e: w - 1 - x })[b.edge[side]];
    for (const [place, types, name = null, exp = 0] of groups) for (const type of types.split(' ')) {
      const [x, y] = at(place), mc = TYPES[type].mc, air = mc === 'air', surf = map[y][x] === 's'; let best = null;
      for (let c = 0; c < h; c++) for (let a = 0; a < w; a++) {
        const t = map[c][a], d = gap(a, c, x, y), score = d * 10 + back(a, c) * 0.1; if (d > 5 || (best && score >= best.score) || taken.has(a + ',' + c + air)) continue;
        if (!air && (mc === 'sea' ? t !== 'w' : surf ? t !== 's' : d ? 'wsmdr'.includes(t) : 'ws'.includes(t))) continue; best = { a, c, score };
      }
      if (!best) throw new Error(`${id}: no room for ${type} at ${place}`); taken.add(best.a + ',' + best.c + air); out.push([type, best.a, best.c, { ...(name && { name }), ...(exp && { exp }) }]);
    }
    return out;
  };
  const taken = new Set(), units = { A: spread(b.units.A, 'A', taken), G: spread(b.units.G, 'G', taken) };
  const waves = (b.waves || []).map((v) => ({ ...v, units: spread(v.units, v.side, new Set()) }));
  const ports = b.ports && Object.fromEntries(Object.entries(b.ports).map(([s, l]) => [s, l.map(k)])), pool = { A: POOLS[b.pool.A], G: POOLS[b.pool.G] };
  const show = b.show ? [at(b.show[0]), ...b.show.slice(1)] : [at(b.objectives[0]), 72, 0.5]; // the view behind the title: where, how far off, which way round
  return { ...b, id, show, map, rivers: M.rivers || [], hexKm: M.hexKm, style: M.style, sea: !!M.sea, names, roads, rails, objectives, owned, units, waves, ports, pool };
}
export const SCENARIOS = Object.fromEntries(Object.entries({ ...kursk, ...normandy, ...ardennes }).map(([id, b]) => [id, compose(id, b)]));
export const BATTLES = Object.keys(SCENARIOS);

// Battles fought in a row by one army that grows, or shrinks, with every one of them. epilogue: how it closes, by how it went.
export const CAMPAIGNS = {
  kursk: { title: 'Kursk to Kharkov', date: 'July to August 1943', battles: Object.keys(kursk), nation: { A: 'SU', G: 'DE' },
    lead: 'From the first shots of the last German offensive in the east to the day Kharkov was free.',
    epilogue: {
      A: ['By autumn your army stands on the Dnieper, and the front never comes back this way. Your guards colours are paid for.', 'Kharkov is free, a few weeks later than it was. The way to the Dnieper is open.', 'The summer ends in the same trenches it began in, and Kharkov must wait for another year.'],
      G: ['The front holds from Kursk to Kharkov. Nothing like it happened: in truth the army never took the offensive in the east again.', 'You bought weeks, no more. The army goes back to the Dnieper in good order.', 'The front is broken, and the retreat to the Dnieper is a race.'] } },
  normandy: { title: 'Normandy', date: 'June to August 1944', battles: Object.keys(normandy), nation: { A: 'US', G: 'DE' },
    lead: 'From the tide line at Omaha to the hill at Mortain, one hedgerow at a time.',
    epilogue: {
      A: ['The gap is closed behind the enemy, and Paris is eleven days away.', 'Normandy is yours, at a price that every field remembers.', 'The army is ashore but going nowhere, and autumn is near.'],
      G: ['The beachhead is still a beachhead. Nothing like it happened: in truth the armies in Normandy were gone by the end of August.', 'You made them pay for each hedge, and saved most of the army from the pocket.', 'The front in Normandy has gone, and with it most of the army that held it.'] } },
  ardennes: { title: 'The Ardennes', date: 'December 1944 to January 1945', battles: Object.keys(ardennes), nation: { A: 'US', G: 'DE' },
    lead: 'Six weeks of snow, fog and crossroads, from the first breakthrough to the last.',
    epilogue: {
      A: ['The Bulge is gone from the map, and the Rhine is next.', 'The line is back where it was in December. It took longer than anyone at home was told.', 'The winter ends with the front bent and the armies worn out.'],
      G: ['The panzers got home across the Our. Nothing like it happened: in truth most of their tanks stayed in the snow.', 'Much of the army got away, though not much of its armour.', 'The last reserves in the west are spent.'] } },
};
export const campaignOf = (scn) => Object.keys(CAMPAIGNS).find((c) => CAMPAIGNS[c].battles.includes(scn));

const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], LONG = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
// What the clock says on a turn.
export function clock(scn, turn) {
  const sc = SCENARIOS[scn];
  if (sc.days) { const { from: [m, d], parts } = sc.days, n = d + Math.floor((turn - 1) / parts.length), over = n > LONG[m - 1]; return `${over ? n - LONG[m - 1] : n} ${MONTHS[(m - 1 + over) % 12]}, ${parts[(turn - 1) % parts.length][0]}`; }
  const [h, m] = sc.hours[0].split(':').map(Number), t = h * 60 + m + (turn - 1) * sc.hours[1];
  return `${String(Math.floor(t / 60) % 24).padStart(2, '0')}:${String(t % 60).padStart(2, '0')}`;
}
// True solar time on a turn, for the light.
export const solarHour = (sc, turn) => (sc.days ? sc.days.parts[(turn - 1) % sc.days.parts.length][1] : sc.sun.solar + (turn - 1) * sc.sun.step);
