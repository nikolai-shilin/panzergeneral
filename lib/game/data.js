// All game data: terrain, unit types, leaders and battles. Unit numbers are our own tuning.
// The battles follow the record: places, dates, start lines and the units that were there. See docs/battles.md.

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
  g_pz5: U('DE', 'tank', 'Panther G', 420, 6, 'track', 2, 1, 11, 9, 17, 0, 16, 4, 9, 7, 38),
  g_stug: U('DE', 'at', 'StuG III G', 230, 5, 'track', 2, 1, 8, 8, 13, 0, 12, 3, 8, 7, 42, { armored: true }),
  g_pak: U('DE', 'at', 'Pak 40', 165, 1, 'leg', 2, 1, 9, 4, 13, 0, 6, 4, 6, 7, 0, { truck: true, fixed: true }),
  g_lefh: U('DE', 'art', 'leFH 18', 210, 1, 'leg', 1, 3, 2, 11, 6, 0, 4, 2, 5, 7, 0, { truck: true, fixed: true }),
  g_werfer: U('DE', 'art', 'Nebelwerfer 41', 240, 1, 'leg', 1, 3, 2, 14, 5, 0, 4, 1, 5, 4, 0, { truck: true, fixed: true }),
  g_88: U('DE', 'aa', '8.8 cm Flak', 260, 1, 'leg', 2, 2, 8, 6, 13, 12, 4, 2, 9, 6, 0, { truck: true, fixed: true }),
  g_109: U('DE', 'ftr', 'Bf 109 G', 330, 13, 'air', 4, 1, 10, 4, 3, 13, 9, 9, 10, 6, 62),
  g_87: U('DE', 'atk', 'Ju 87 D', 290, 10, 'air', 3, 1, 4, 13, 13, 1, 8, 8, 7, 4, 58),
};

export const TRUCK = { move: 8, mc: 'wheel', def: 2, close: 1, airdef: 3 };

export const TRAITS = {
  quick: { name: 'Quick off the mark', text: '+3 initiative' },
  breaker: { name: 'Wall breaker', text: 'ignores half of entrenchment' },
  march: { name: 'Forced marcher', text: '+2 movement' },
  guide: { name: 'Knows the ground', text: 'rough ground costs 1 to cross' },
  shield: { name: 'Steady hand', text: '+2 to every defence' },
  eyes: { name: 'Sharp eyes', text: '+2 spotting' },
};
// Invented officers. Nobody here is a real person.
export const SURNAMES = {
  SU: ['Ardashev', 'Belov', 'Dyachkov', 'Ermolin', 'Kovtun', 'Lazarenko', 'Mirzoev', 'Orlenko', 'Sayanov', 'Tishin'],
  US: ['Abbott', 'Calder', 'Dunning', 'Farrow', 'Hollis', 'Kessel', 'Moreno', 'Prentiss', 'Tully', 'Whitlock'],
  DE: ['Ahlbeck', 'Brandis', 'Dornfeld', 'Ebersohn', 'Falkner', 'Hessling', 'Kranich', 'Mertz', 'Oberau', 'Tannhof'],
};

// map rows are 22 hexes, odd rows shifted half a hex right. area: the terrain files in public/terrain.
// edge: the map edge each side's aircraft fly in from and refit at. pool: what each side can call up.
// sky: weather by turn (c clear, o overcast, r rain). waves: reinforcements. ports: surf hexes where troops can land.
export const SCENARIOS = {
  prokhorovka: {
    title: 'Prokhorovka', date: '12 July 1943', turns: 14, hours: ['08:30', 60], attacker: 'A', start: 'A', nation: { A: 'SU', G: 'DE' }, edge: { A: 'e', G: 'w' }, sky: 'ooccorroccocco',
    lead: 'Two armies’ tanks meet on a strip of fields between the Psel river and a railway.',
    brief: 'The II SS Panzer Corps has reached the last ridge before Prokhorovka. The 5th Guards Tank Army has driven 300 km to stop it, and attacks this morning. Retake the Oktyabrsky farm, Hill 252.2, Andreevka and Komsomolets. Mind the anti-tank ditch below the hill: on the day it stopped many of the first wave.',
    briefDef: 'You hold the ridge at Hill 252.2, one push short of Prokhorovka, and hundreds of Soviet tanks are coming down the road. Your guns reach further than theirs. Keep at least one of the four marked places.',
    after: 'On the day the Soviet corps lost far more tanks than the Germans and did not take the ridge, but the German advance went no further. Hitler called off the offensive soon after.',
    map: [
      '.....mm...............',
      '..h.mm..........tt....',
      '...mm...........tt....',
      '..mmt........b........',
      'mm.t......t...b.......',
      '.........d.h..b...f...',
      '.........dh..t.....t..',
      '.............f........',
      '........h.ff...f......',
      '.......hfff...........',
      '....f...ffff..........',
      '....ft...t............',
      '.................ft...',
      '.......ffff.......f...'],
    roads: [[[17, 2], [12, 5], [8, 8], [5, 11], [3, 13]], [[17, 2], [10, 4], [4, 3], [3, 4], [0, 6]], [[17, 2], [19, 6], [18, 12]], [[16, 2], [13, 6], [9, 11]], [[17, 1], [18, 0]]],
    rails: [[[6, 13], [9, 9], [14, 4], [18, 0]]],
    names: { '17,2': 'Prokhorovka', '4,3': 'Prelestnoye', '3,4': 'Andreevka', '10,4': 'Oktyabrsky', '10,6': 'Hill 252.2', '13,6': 'Yamki', '19,6': 'Grushki', '5,11': 'Komsomolets', '9,11': 'Storozhevoye', '18,12': 'Pravorot' },
    objectives: ['10,4', '10,6', '3,4', '5,11'],
    owned: { A: ['17,2', '16,2', '17,1', '16,1', '4,3', '13,6', '19,6', '9,11', '18,12'], G: ['3,4', '10,4', '10,6', '5,11'] },
    supply: { A: 560, G: 200 }, income: { A: 60, G: 28 },
    pool: { A: ['r_t34', 'r_t70', 'r_su122', 'r_rifle', 'r_para', 'r_sap', 'r_zis', 'r_m30', 'r_bm13', 'r_61k', 'r_ba64', 'r_la5', 'r_il2'], G: ['g_pzgren', 'g_gren', 'g_pio', 'g_pz4', 'g_tiger', 'g_stug', 'g_pak', 'g_lefh', 'g_werfer', 'g_88', 'g_222', 'g_109', 'g_87'] },
    units: {
      A: [['r_t34', 13, 4], ['r_t34', 13, 5], ['r_t34', 12, 4], ['r_t34', 12, 3], ['r_t34', 7, 2], ['r_t34', 8, 2], ['r_t70', 14, 5], ['r_t70', 9, 2], ['r_t34', 11, 11], ['r_su122', 14, 4], ['r_para', 13, 6], ['r_para', 13, 3], ['r_rifle', 4, 3], ['r_rifle', 5, 2], ['r_rifle', 9, 11], ['r_rifle', 12, 7], ['r_sap', 12, 6], ['r_m30', 15, 3], ['r_m30', 14, 6], ['r_bm13', 16, 3], ['r_zis', 14, 7], ['r_61k', 16, 2], ['r_la5', 18, 3], ['r_il2', 17, 4]],
      G: [['g_pzgren', 10, 4], ['g_pzgren', 10, 6], ['g_gren', 3, 4], ['g_gren', 5, 11], ['g_gren', 8, 9], ['g_pio', 9, 7], ['g_pzgren', 10, 7], ['g_pz4', 8, 5], ['g_pz4', 8, 6], ['g_tiger', 8, 7], ['g_stug', 9, 4], ['g_stug', 7, 9], ['g_pak', 11, 7], ['g_pak', 4, 5], ['g_lefh', 7, 7], ['g_lefh', 5, 6], ['g_werfer', 6, 8], ['g_88', 7, 6], ['g_222', 6, 5], ['g_109', 3, 7], ['g_87', 2, 8], ['g_pz4', 2, 2], ['g_gren', 2, 1]],
    },
    waves: [{ turn: 5, side: 'A', text: '5th Guards Mechanized Corps comes up from the reserve', units: [['r_t34', 16, 3], ['r_t34', 15, 4], ['r_rifle', 17, 3]] }],
  },
  omaha: {
    title: 'Omaha Beach', date: '6 June 1944', turns: 16, hours: ['06:30', 60], attacker: 'A', start: 'A', nation: { A: 'US', G: 'DE' }, edge: { A: 'n', G: 's' }, sky: 'ooocccccoccccccc',
    lead: 'Open sand, then a shingle bank, then bluffs with a strongpoint over every way up.',
    brief: 'The 1st and 29th Divisions come in at low tide under the guns of the 352nd Division. The bombing missed, and nearly all of one battalion’s swimming tanks have sunk. Get off the sand between the strongpoints, bring the destroyers close, and take Vierville, Les Moulins, Saint-Laurent and Colleville before nightfall.',
    briefDef: 'The landing craft are in sight. You have the bluffs, the strongpoints and no reserves worth the name. Keep at least one of the four marked villages until dark.',
    after: 'Small groups climbed the bluffs between the draws and took the strongpoints from behind. By dark the Americans held a strip two and a half kilometres deep at most. Estimates of their casualties run from 2,400 to over 5,000.',
    map: [
      'fhwwwwwwwwwwwwwwwwwwww',
      '.hwwwwwwwwwwwwwwwwwwww',
      'g.hhwwwwwwwwwwwwwwwwww',
      'f.ghswwwwwwwwwwwwwwwww',
      '.g..gbessswwwwwwwwwwww',
      'g..gt.hessswwwwwwwwwww',
      '.g.g..ghbesssswwwwwwww',
      'g..g.g.g.teessswwwwwww',
      '.gt.g..g.hhbeesssswwww',
      'g..g.g..g.gfhbeessswww',
      '.g..g.g..t.gffhbheesss',
      'g.g..g.g..g.fgfhh..hhe',
      '.g.g..g.g.g.g..f.t.g.g',
      'g..g.g..g..g.t.g.g..t.'],
    roads: [[[2, 8], [4, 5], [5, 4]], [[4, 5], [9, 10], [13, 13], [17, 12], [20, 13]], [[9, 10], [9, 7]], [[9, 10], [12, 9], [12, 8]], [[13, 13], [16, 10]], [[4, 5], [9, 7]]],
    rails: [],
    names: { '2,8': 'Louvières', '4,5': 'Vierville', '9,7': 'Les Moulins', '9,10': 'Saint-Laurent', '13,13': 'Colleville', '17,12': 'Cabourg', '20,13': 'Le Grand Hameau', '5,4': 'WN 72', '8,6': 'WN 68', '11,8': 'WN 65', '13,9': 'WN 62', '15,10': 'WN 61' },
    objectives: ['4,5', '9,7', '9,10', '13,13'],
    owned: { A: [], G: ['2,8', '4,5', '9,7', '9,10', '13,13', '17,12', '20,13'] },
    ports: { A: ['7,4', '8,5', '10,6', '12,7', '14,8', '16,9', '19,10'] },
    dug: { G: 4 }, supply: { A: 160, G: 180 }, income: { A: 26, G: 32 },
    pool: { A: ['u_rifle', 'u_ranger', 'u_eng', 'u_m4', 'u_57', 'u_m2', 'u_m7', 'u_m16', 'u_p47'], G: ['g_gren', 'g_mg', 'g_pio', 'g_pak', 'g_lefh', 'g_stug', 'g_88'] },
    units: {
      A: [['u_ranger', 7, 4], ['u_rifle', 8, 5], ['u_rifle', 10, 6], ['u_rifle', 12, 7], ['u_rifle', 14, 8], ['u_rifle', 16, 9], ['u_rifle', 15, 8], ['u_rifle', 19, 10], ['u_eng', 11, 6], ['u_eng', 17, 9], ['u_m4', 9, 5], ['u_m4', 13, 7], ['u_dd', 11, 5], ['u_dd', 15, 6], ['u_dd', 20, 8], ['u_p47', 10, 1]],
      G: [['g_mg', 5, 4], ['g_gren', 4, 5], ['g_mg', 8, 6], ['g_gren', 9, 7], ['g_mg', 11, 8], ['g_mg', 13, 9], ['g_pak', 14, 10], ['g_mg', 15, 10], ['g_gren', 13, 13], ['g_gren', 9, 10], ['g_lefh', 12, 11], ['g_lefh', 6, 8], ['g_mg', 6, 5], ['g_gren', 10, 8], ['g_gren', 16, 11], ['g_pak', 8, 7], ['g_mg', 9, 8], ['g_lefh', 10, 11], ['g_gren', 14, 11]],
    },
    waves: [
      { turn: 3, side: 'A', text: 'The second wave is coming in', units: [['u_rifle', 8, 5], ['u_rifle', 14, 8], ['u_rifle', 16, 9], ['u_m4', 12, 7]] },
      { turn: 5, side: 'A', text: 'The 115th and 18th Infantry are landing', units: [['u_rifle', 10, 6], ['u_rifle', 15, 8], ['u_m7', 13, 7], ['u_eng', 7, 4]] },
      { turn: 6, side: 'G', text: 'Kampfgruppe Meyer sends a battalion', units: [['g_gren', 16, 13], ['g_stug', 15, 13]] }],
  },
  bastogne: {
    title: 'Bastogne', date: '19 to 26 December 1944', turns: 16, hours: null, attacker: 'G', start: 'G', nation: { A: 'US', G: 'DE' }, edge: { A: 's', G: 'e' }, sky: 'oororoooccccoccc',
    lead: 'Seven roads meet in one small town, and the snow has started.',
    brief: 'Bastogne’s roads are the only way west for the whole army. The 101st Airborne got here first. Press from every side while the cloud keeps their aircraft away, and take both halves of the town, Marvie and Hemroulle before Patton’s tanks arrive from the south.',
    briefDef: 'Three German divisions are closing round the town and the sky is shut. Hold the ring of villages with the 101st, move your few tanks to wherever the line bends, and last until the weather clears and the 4th Armored Division breaks through. Keep at least one marked place.',
    after: 'The paratroopers were surrounded from 21 December. The sky cleared on the 23rd and supplies came by parachute. The 4th Armored Division reached the town through Assenois on the afternoon of the 26th.',
    map: [
      '..f....ft...t..f...ff.',
      '..ff......ff.tff...f..',
      '.......tfffff.ff...f..',
      '...f....f.f.fff.......',
      '....t...t.h...t....f..',
      '.........t.t...t......',
      '..ff...h......t.......',
      '...f.t....t.t.......f.',
      '....ff....t........fff',
      '...ff.ff....t..t...fff',
      '.....t........f..f...f',
      '.......f......ffffff.f',
      '....t...t.t..fffffff.f',
      '...f.......t.ff.f..ff.'],
    roads: [[[14, 0], [13, 1], [11, 5], [10, 7], [10, 8], [10, 12], [10, 13]], [[10, 7], [12, 7], [14, 6], [15, 5], [21, 3]], [[10, 7], [4, 4], [0, 2]], [[10, 8], [5, 10], [4, 12]], [[10, 8], [8, 12], [8, 13]], [[10, 7], [12, 9], [15, 9], [21, 10]], [[10, 7], [8, 4], [7, 2], [8, 0]], [[14, 6], [15, 9]], [[12, 0], [13, 1]]],
    rails: [[[21, 6], [14, 6], [10, 8], [6, 9], [0, 10]]],
    names: { '8,0': 'Longchamps', '12,0': 'Recogne', '13,1': 'Foy', '7,2': 'Champs', '4,4': 'Mande-Saint-Étienne', '8,4': 'Hemroulle', '14,4': 'Bizory', '9,5': 'Savy', '11,5': 'Luzery', '15,5': 'Mageret', '14,6': 'Neffe', '5,7': 'Senonchamps', '10,7': 'Bastogne', '12,7': 'Mont', '10,8': 'Bastogne station', '12,9': 'Marvie', '15,9': 'Wardin', '5,10': 'Villeroux', '4,12': 'Sibret', '8,12': 'Assenois', '10,12': 'Remoifosse', '11,13': 'Lutrebois' },
    objectives: ['10,7', '10,8', '12,9', '8,4'],
    owned: { A: ['8,0', '12,0', '13,1', '7,2', '4,4', '8,4', '14,4', '9,5', '11,5', '14,6', '5,7', '10,7', '12,7', '10,8', '12,9', '5,10', '4,12', '8,12', '10,12', '11,13'], G: ['15,5', '15,9'] },
    dug: { A: 3 }, supply: { A: 260, G: 220 }, income: { A: 40, G: 40 },
    pool: { A: ['u_para', 'u_rifle', 'u_eng', 'u_m4', 'u_m18', 'u_57', 'u_m2', 'u_m7', 'u_m16', 'u_m8', 'u_arminf', 'u_p47'], G: ['g_gren', 'g_pzgren', 'g_pio', 'g_pz4', 'g_pz5', 'g_stug', 'g_pak', 'g_lefh', 'g_werfer', 'g_88', 'g_222', 'g_109'] },
    units: {
      A: [['u_para', 13, 1], ['u_para', 14, 4], ['u_para', 14, 6], ['u_para', 12, 3], ['u_para', 12, 9], ['u_para', 7, 2], ['u_para', 8, 0], ['u_rifle', 5, 7], ['u_eng', 10, 11], ['u_m4', 12, 7], ['u_m18', 11, 5], ['u_57', 13, 5], ['u_m2', 9, 5], ['u_m2', 10, 9], ['u_m16', 10, 7], ['u_m8', 5, 10], ['u_para', 10, 8], ['u_para', 8, 4], ['u_m2', 11, 8], ['u_m18', 13, 8], ['u_para', 11, 4]],
      G: [['g_gren', 14, 1], ['g_gren', 16, 4], ['g_gren', 15, 6], ['g_gren', 16, 8], ['g_pzgren', 15, 5], ['g_pzgren', 15, 9], ['g_pio', 15, 7], ['g_pz4', 16, 6], ['g_pz5', 16, 5], ['g_pz5', 15, 0], ['g_stug', 16, 9], ['g_222', 17, 10], ['g_lefh', 17, 4], ['g_lefh', 17, 7], ['g_werfer', 17, 6], ['g_88', 18, 5], ['g_pzgren', 14, 0]],
    },
    waves: [
      { turn: 5, side: 'G', text: 'Panzer Lehr and the 5th Parachute Division close the ring in the south', units: [['g_gren', 13, 12], ['g_pzgren', 14, 11], ['g_pz4', 14, 12], ['g_gren', 12, 13]] },
      { turn: 9, side: 'A', text: 'The sky is clear. Transports drop supplies over the town', supply: 220, units: [['u_p47', 8, 13], ['u_p47', 11, 12]] },
      { turn: 12, side: 'G', text: 'Christmas: the 15th Panzergrenadier Division strikes from the north-west', units: [['g_pz4', 3, 1], ['g_pzgren', 4, 1], ['g_pzgren', 4, 2]] },
      { turn: 14, side: 'A', text: 'The 4th Armored Division is on the Assenois road', units: [['u_m4', 8, 13], ['u_m4', 7, 13], ['u_arminf', 9, 13]] }],
  },
};
export const BATTLES = ['prokhorovka', 'omaha', 'bastogne'];

// What the clock says on a turn.
export function clock(scn, turn) {
  const sc = SCENARIOS[scn];
  if (!sc.hours) return `${19 + Math.floor((turn - 1) / 2)} December, ${turn % 2 ? 'morning' : 'afternoon'}`;
  const [h, m] = sc.hours[0].split(':').map(Number), t = h * 60 + m + (turn - 1) * sc.hours[1];
  return `${String(Math.floor(t / 60) % 24).padStart(2, '0')}:${String(t % 60).padStart(2, '0')}`;
}
