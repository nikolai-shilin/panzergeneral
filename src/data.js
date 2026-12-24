// All game data: terrain, unit types, leaders and battles. Numbers are our own tuning.

export const SIDES = {
  R: { name: 'Red Army', short: 'Soviet', color: '#b5382c', dark: '#74201a', light: '#f3cdbf' },
  G: { name: 'Wehrmacht', short: 'German', color: '#4b5f73', dark: '#2a3745', light: '#d3dde4' },
};
export const other = (s) => (s === 'R' ? 'G' : 'R');

// cost: movement points by movement class. 'all' takes a whole turn's movement, 0 is impassable.
export const TERRAIN = {
  '.': { name: 'Steppe', ent: 0, cost: { leg: 1, wheel: 2, track: 1 } },
  f: { name: 'Woods', ent: 2, close: true, hide: true, cost: { leg: 2, wheel: 4, track: 2 } },
  h: { name: 'Kurgan', ent: 1, cost: { leg: 2, wheel: 3, track: 2 } },
  m: { name: 'Marsh', ent: 0, cost: { leg: 2, wheel: 0, track: 4 } },
  t: { name: 'Town', ent: 3, close: true, hide: true, cost: { leg: 1, wheel: 1, track: 1 } },
  b: { name: 'Fieldworks', ent: 4, close: true, cost: { leg: 1, wheel: 3, track: 2 } },
  a: { name: 'Airstrip', ent: 0, cost: { leg: 1, wheel: 1, track: 1 } },
  s: { name: 'Shallows', ent: 0, wet: true, cost: { leg: 'all', wheel: 'all', track: 'all' } },
  w: { name: 'Lagoon', ent: 0, cost: { leg: 0, wheel: 0, track: 0 } },
};

export const CLASSES = {
  inf: { name: 'Infantry', note: 'Holds towns and woods. Best at taking them, too.' },
  eng: { name: 'Engineers', note: 'Ignore most of a dug-in defender’s protection.' },
  rec: { name: 'Recon', note: 'Sees far and can move in several short bounds.' },
  tank: { name: 'Tank', note: 'Runs over broken units in the open and keeps going.' },
  at: { name: 'Anti-tank', note: 'Covers neighbours against armour. Weak when attacking.' },
  art: { name: 'Artillery', note: 'Pins from a distance and covers neighbouring units.' },
  aa: { name: 'Anti-air', note: 'Fires on aircraft that attack its neighbours.' },
  ftr: { name: 'Fighter', note: 'Clears the sky and escorts neighbouring units.' },
  atk: { name: 'Ground attack', note: 'Hits armour and guns. Needs clear weather.' },
};

// soft/hard/air: attack values. def/close/airdef: defence values. body: what attackers aim at.
const U = (side, cls, name, cost, move, mc, spot, range, init, soft, hard, air, def, close, airdef, ammo, fuel, x = {}) =>
  ({ side, cls, name, cost, move, mc, spot, range, init, soft, hard, air, def, close, airdef, ammo, fuel,
    body: mc === 'air' ? 'air' : cls === 'tank' || x.armored ? 'hard' : 'soft', ...x });

export const TYPES = {
  r_rifle: U('R', 'inf', 'Rifle regiment', 90, 3, 'leg', 2, 1, 3, 7, 3, 0, 6, 8, 6, 8, 0, { truck: true }),
  r_sap: U('R', 'eng', 'Assault sappers', 150, 3, 'leg', 2, 1, 4, 9, 6, 0, 7, 9, 6, 6, 0, { truck: true }),
  r_ba64: U('R', 'rec', 'BA-64', 110, 9, 'wheel', 4, 1, 5, 5, 2, 0, 6, 3, 7, 7, 45, { armored: true }),
  r_t34: U('R', 'tank', 'T-34/76', 230, 6, 'track', 2, 1, 7, 9, 11, 0, 13, 4, 9, 8, 48),
  r_t3485: U('R', 'tank', 'T-34/85', 330, 6, 'track', 2, 1, 9, 10, 14, 0, 14, 4, 9, 7, 46),
  r_su85: U('R', 'at', 'SU-85', 250, 6, 'track', 2, 1, 9, 5, 15, 0, 12, 2, 8, 6, 44, { armored: true }),
  r_zis: U('R', 'at', 'ZiS-3 battery', 150, 1, 'leg', 2, 1, 8, 6, 12, 0, 6, 4, 6, 7, 0, { truck: true, fixed: true }),
  r_m30: U('R', 'art', 'M-30 howitzers', 220, 1, 'leg', 1, 3, 2, 12, 6, 0, 4, 2, 5, 6, 0, { truck: true, fixed: true }),
  r_bm13: U('R', 'art', 'BM-13 rockets', 290, 6, 'wheel', 1, 3, 3, 15, 7, 0, 4, 1, 5, 3, 40, { fixed: true }),
  r_61k: U('R', 'aa', '61-K 37 mm', 140, 1, 'leg', 2, 2, 5, 4, 3, 10, 4, 3, 9, 7, 0, { truck: true, fixed: true }),
  r_la5: U('R', 'ftr', 'La-5FN', 320, 14, 'air', 4, 1, 9, 4, 3, 13, 9, 9, 11, 6, 70),
  r_il2: U('R', 'atk', 'Il-2', 340, 11, 'air', 3, 1, 5, 11, 13, 4, 11, 11, 10, 4, 60),
  g_gren: U('G', 'inf', 'Grenadiers', 105, 3, 'leg', 2, 1, 4, 8, 4, 0, 6, 8, 6, 7, 0, { truck: true }),
  g_pio: U('G', 'eng', 'Pioniere', 160, 3, 'leg', 2, 1, 5, 9, 7, 0, 7, 9, 6, 6, 0, { truck: true }),
  g_222: U('G', 'rec', 'Sd.Kfz. 222', 120, 9, 'wheel', 4, 1, 6, 6, 3, 2, 6, 3, 7, 7, 45, { armored: true }),
  g_pz4: U('G', 'tank', 'Panzer IV H', 270, 5, 'track', 2, 1, 9, 9, 13, 0, 13, 4, 9, 7, 42),
  g_pz5: U('G', 'tank', 'Panther', 420, 6, 'track', 2, 1, 11, 9, 17, 0, 16, 4, 9, 7, 38),
  g_stug: U('G', 'at', 'StuG III G', 230, 5, 'track', 2, 1, 8, 8, 13, 0, 12, 3, 8, 7, 42, { armored: true }),
  g_pak: U('G', 'at', 'Pak 40', 165, 1, 'leg', 2, 1, 9, 4, 13, 0, 6, 4, 6, 7, 0, { truck: true, fixed: true }),
  g_lefh: U('G', 'art', 'leFH 18', 210, 1, 'leg', 1, 3, 2, 11, 6, 0, 4, 2, 5, 7, 0, { truck: true, fixed: true }),
  g_sfh: U('G', 'art', 'sFH 18', 280, 1, 'leg', 1, 4, 2, 14, 8, 0, 4, 2, 5, 5, 0, { truck: true, fixed: true }),
  g_88: U('G', 'aa', '8.8 cm Flak', 260, 1, 'leg', 2, 2, 8, 6, 13, 12, 4, 2, 9, 6, 0, { truck: true, fixed: true }),
  g_109: U('G', 'ftr', 'Bf 109 G', 330, 13, 'air', 4, 1, 10, 4, 3, 13, 9, 9, 10, 6, 62),
  g_87: U('G', 'atk', 'Ju 87 D', 290, 10, 'air', 3, 1, 4, 13, 13, 1, 8, 8, 7, 4, 58),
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
export const SURNAMES = {
  R: ['Ardashev', 'Belova', 'Gromyko-Lis', 'Dyachkov', 'Ermolin', 'Zhilina', 'Kovtun', 'Lazarenko', 'Mirzoev', 'Orlenko', 'Sayanov', 'Tishin'],
  G: ['Ahlbeck', 'Brandis', 'Dornfeld', 'Ebersohn', 'Falkner', 'Hessling', 'Kranich', 'Lindqvist', 'Mertz', 'Oberau', 'Reuss', 'Tannhof'],
};

// Battles take place in an invented sector on the salt lagoons north of Crimea, winter 1943 to spring 1944.
export const SCENARIOS = {
  causeway: {
    title: 'First light on the causeway', date: 'November 1943', turns: 14, attacker: 'R', start: 'R',
    brief: 'The lagoon is shallow enough to wade in two places, and one narrow causeway carries the road. Get across, take the three marked towns, and hold them before the garrison is reinforced.',
    briefDef: 'The far shore is stirring. Keep at least one of the three marked towns in German hands until the last turn.',
    map: [
      '......f......f........',
      '...a...t....h...t.....',
      '..f.........m......f..',
      'mm...m...mm....mm...mm',
      'wwssswwwwwwwwssswwwwww',
      'wsssswwwwwwwwsssswwwww',
      'wwssswwwwwwwwssswwwwww',
      'mm..bmm..bbb.m..b.mmmm',
      '..h....f.t...f.....h..',
      '...t.....f.....t......',
      '......h........f...f..',
      '.f.......hh.........f.',
      '....f.....t.....a..t..',
      '.......f.......f......'],
    roads: [[[7, 1], [10, 2], [10, 7], [9, 8]], [[3, 9], [9, 8], [15, 9], [19, 12]], [[9, 8], [10, 12], [19, 12]], [[7, 1], [16, 1]]],
    names: { '7,1': 'Novy Brod', '16,1': 'Ozerki', '9,8': 'Causeway Head', '3,9': 'Tarkhan', '15,9': 'Solyanka', '10,12': 'Bezvodnoye', '19,12': 'Rybachy' },
    objectives: ['9,8', '15,9', '10,12'],
    owned: { R: ['7,1', '16,1', '3,1'], G: ['9,8', '3,9', '15,9', '10,12', '19,12', '16,12'] },
    prestige: { R: 450, G: 200 }, income: { R: 35, G: 30 },
    units: {
      R: [['r_rifle', 3, 3], ['r_rifle', 14, 3], ['r_rifle', 4, 3], ['r_sap', 13, 3], ['r_t34', 10, 2], ['r_t34', 12, 3], ['r_ba64', 9, 2], ['r_m30', 11, 3], ['r_m30', 13, 2], ['r_bm13', 9, 1], ['r_61k', 8, 2], ['r_la5', 3, 1], ['r_il2', 4, 1]],
      G: [['g_gren', 9, 8], ['g_gren', 10, 7], ['g_gren', 4, 7], ['g_gren', 16, 7], ['g_gren', 10, 12], ['g_pak', 11, 7], ['g_lefh', 10, 8], ['g_pz4', 13, 9], ['g_222', 6, 9], ['g_gren', 15, 9], ['g_88', 11, 9]],
    },
  },
  kurgans: {
    title: 'The kurgan line', date: 'February 1944', turns: 16, attacker: 'R', start: 'R',
    brief: 'Old burial mounds run north to south, and every one of them has been dug into. Find a weak stretch, break it with guns and sappers, and take all four marked towns behind it.',
    briefDef: 'The line is strong but thin. Keep the reserves back, seal any gap, and hold at least one marked town to the end.',
    map: [
      '....f.....hb...f......',
      '.t......f.hb......t...',
      '...f......bh....f.....',
      '......m....b.f........',
      '..f..mm...hb.......f..',
      '.....m.....h...t......',
      't.......f.b.....h.....',
      '..a.....t..b.......a.t',
      '....h......hb....f....',
      '.f.....mm..b...h......',
      '......mmww.hb......f..',
      '.t...mwwwwm.b...t.....',
      '...f..mwwwwm...f...f..',
      '........mwwwwm........'],
    roads: [[[0, 6], [8, 7], [11, 6], [15, 5], [21, 7]], [[1, 1], [8, 2], [18, 1], [21, 7]], [[1, 11], [0, 6], [1, 1]], [[21, 7], [16, 11]]],
    names: { '1,1': 'Peski', '0,6': 'Stepnoy', '1,11': 'Vetrovka', '8,7': 'Mill Farm', '18,1': 'Kamenka', '15,5': 'Two Mounds', '21,7': 'Zarechny', '16,11': 'Glinishche' },
    objectives: ['18,1', '15,5', '21,7', '16,11'],
    owned: { R: ['1,1', '0,6', '1,11', '2,7'], G: ['8,7', '18,1', '15,5', '21,7', '16,11', '19,7'] },
    prestige: { R: 420, G: 300 }, income: { R: 40, G: 35 },
    units: {
      R: [['r_rifle', 5, 7], ['r_rifle', 5, 2], ['r_rifle', 6, 6], ['r_sap', 5, 6], ['r_sap', 6, 1], ['r_t34', 4, 6], ['r_t34', 4, 7], ['r_t3485', 3, 6], ['r_ba64', 5, 3], ['r_m30', 4, 5], ['r_m30', 5, 1], ['r_bm13', 3, 7], ['r_su85', 4, 2], ['r_61k', 3, 5], ['r_la5', 2, 7], ['r_il2', 1, 7]],
      G: [['g_gren', 8, 7], ['g_gren', 11, 1], ['g_gren', 11, 3], ['g_gren', 10, 6], ['g_pio', 11, 7], ['g_gren', 11, 9], ['g_gren', 15, 5], ['g_gren', 18, 1], ['g_pak', 11, 4], ['g_pak', 12, 6], ['g_lefh', 12, 5], ['g_sfh', 13, 7], ['g_pz4', 16, 4], ['g_stug', 14, 2], ['g_222', 13, 9], ['g_88', 13, 5], ['g_109', 19, 7]],
    },
  },
  harbour: {
    title: 'Harbour lights', date: 'April 1944', turns: 16, attacker: 'R', start: 'R',
    brief: 'The last road leads down the peninsula to the harbour, and boats are leaving every night. Take the town, both quays and the eastern battery before the evacuation is complete.',
    briefDef: 'Every hour buys another boat. Hold at least one marked place until the last turn. The armoured reserve is small, so spend it well.',
    map: [
      'w...f......t.....f...w',
      'ww.....h.......a....ww',
      'wwm..f....f......h..ww',
      'ww.t......b...f....www',
      'www...hb..b..b...t.www',
      'wwwm...f.....f....mwww',
      'wwww.....t......mwwwww',
      'wwwwm.f.......h.wwwwww',
      'wwws...h..b......mwwww',
      'wwsss....bt.b..f...www',
      'wwwsm.t....b.....t.www',
      'wwww....a.....h...wwww',
      'wwwwww...tt....mwwwwww',
      'wwwwwwwwwwwwwwwwwwwwww'],
    roads: [[[11, 0], [9, 6], [10, 9], [10, 12]], [[3, 3], [9, 6], [17, 4]], [[6, 10], [10, 9], [17, 10]]],
    names: { '11,0': 'Pereval', '3,3': 'West Bay', '17,4': 'Signal Hill', '9,6': 'Orchard', '10,9': 'Upper Town', '6,10': 'Saltworks', '17,10': 'East Battery', '9,12': 'West Quay', '10,12': 'East Quay' },
    objectives: ['10,9', '17,10', '9,12', '10,12'],
    owned: { R: ['11,0', '15,1'], G: ['3,3', '17,4', '9,6', '10,9', '6,10', '17,10', '9,12', '10,12', '8,11'] },
    prestige: { R: 500, G: 380 }, income: { R: 45, G: 35 },
    units: {
      R: [['r_rifle', 5, 1], ['r_rifle', 10, 1], ['r_rifle', 15, 2], ['r_sap', 11, 1], ['r_sap', 9, 1], ['r_t34', 12, 1], ['r_t34', 6, 1], ['r_t3485', 13, 1], ['r_ba64', 14, 2], ['r_su85', 14, 1], ['r_m30', 11, 0], ['r_m30', 13, 0], ['r_bm13', 10, 0], ['r_61k', 12, 0], ['r_la5', 15, 1], ['r_il2', 16, 1]],
      G: [['g_gren', 10, 3], ['g_gren', 10, 4], ['g_gren', 13, 4], ['g_gren', 7, 4], ['g_gren', 9, 6], ['g_gren', 17, 4], ['g_pio', 10, 9], ['g_gren', 17, 10], ['g_gren', 10, 12], ['g_pak', 11, 4], ['g_pak', 9, 9], ['g_lefh', 10, 5], ['g_sfh', 11, 9], ['g_88', 12, 9], ['g_pz5', 11, 7], ['g_pz4', 13, 8], ['g_109', 8, 11], ['g_87', 9, 11]],
    },
  },
};
export const CAMPAIGN = ['causeway', 'kurgans', 'harbour'];
