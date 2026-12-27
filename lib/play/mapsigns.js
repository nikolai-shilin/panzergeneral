// Unit symbols as on a staff map of the time, after the US Army's own manual: FM 21-30, Conventional Signs, Military Symbols, and
// Abbreviations, October 1943, charts 13 (arm), 14 (size) and 26 to 40 (examples). Every army in the game is drawn with this one set.
import { NATIONS, SCENARIOS, TYPES } from '../game/data.js';
import { FORCES } from '../game/forces.js';

// Line work in a 36 by 24 box whose frame runs from 2,2 to 34,22. `fill` is the part that is solid.
const X = 'M2 2 34 22M34 2 2 22', OVAL = 'M12.500 6.500h11a5.500 5.500 0 0 1 0 11h-11a5.500 5.500 0 0 1 0-11z', dot = (r) => `M${18 - r} 12a${r} ${r} 0 1 0 ${2 * r} 0 ${r} ${r} 0 1 0 ${-2 * r} 0z`;
export const FRAME = 'M2 2h32v20H2z';
export const ARMS = {
  inf: { name: 'Infantry', line: X },
  para: { name: 'Airborne infantry', line: `${X}M10.500 21q3.700-5 7.500 0 3.800-5 7.500 0` },
  arminf: { name: 'Armoured infantry', line: X + OVAL },
  tank: { name: 'Armour', line: OVAL },
  cav: { name: 'Cavalry', line: 'M2 22 34 2' },
  mech: { name: 'Reconnaissance', line: `M2 22 34 2${OVAL}` },
  eng: { name: 'Engineers', line: 'M22.500 6.500h-8.500v11h8.500M14 12h7' },
  td: { name: 'Anti-tank', line: 'M7.500 7h9M12 7v10.500M20.500 7v10.500h2.500q5.500 0 5.500-5.250T23 7z' },
  art: { name: 'Artillery', line: '', fill: dot(3.8) },
  armart: { name: 'Self-propelled artillery', line: OVAL, fill: dot(2.7) },
  aa: { name: 'Anti-aircraft', line: 'M6 22 18 2 30 22M10.800 14h14.400' },
  ftr: { name: 'Fighters', line: 'M18 12c-4-6.500-11.500-5.500-11.500 0s7.500 6.500 11.500 0 11.500-5.500 11.500 0-7.500 6.500-11.500 0z', note: 'Fi' },
  atk: { name: 'Bombers', line: 'M18 12c-4-6.500-11.500-5.500-11.500 0s7.500 6.500 11.500 0 11.500-5.500 11.500 0-7.500 6.500-11.500 0z', note: 'Bomb' },
  nav: { name: 'Warship', line: 'M6 12 11 7.500h12L30.500 12 23 16.500H11z' }, // ours: the manual leaves ships to the navy
};
const ONE = { p_cav: 'cav', e_cav: 'cav', y_cav: 'cav', u_para: 'para', r_para: 'para', b_para: 'para', g_fj: 'para', u_arminf: 'arminf', g_pzgren: 'arminf', g_sch: 'arminf' };
export const armOf = (type) => { const t = TYPES[type]; return ONE[type] || { rec: 'mech', at: 'td', art: t.body === 'hard' ? 'armart' : 'art' }[t.cls] || t.cls; };

// The marks above the frame. A unit stands for a battalion or a battery. In the smallest battles a unit of men or tanks is a company
// or two, and in the largest two battalions or a regiment, always the same on both sides (scale: lib/game/forces.js, docs/forces.md).
export const SIZES = { section: ['Section', '••'], company: ['Company or battery', 'I'], battalion: ['Battalion or squadron', 'II'], regiment: ['Regiment', 'III'] };
const MASSED = ['inf', 'eng', 'tank', 'rec'];
export const scaleOf = (scn, type) => FORCES[scn]?.[TYPES[type].side]?.[1];
export const sizeOf = (type, scale) => { const c = TYPES[type].cls; return c === 'nav' ? null : type === 'g_mg' ? 'section' : ['art', 'at', 'aa'].includes(c) || type === 'g_tiger' || type === 'g_tig2' ? 'company' : (MASSED.includes(c) && { half: 'company', pair: 'regiment' }[scale] || MASSED.includes(c) && scale) || 'battalion'; };
// The same in words, with what the unit had on a good day
export const strengthOf = (type, scale) => {
  const t = TYPES[type], n = { g_tiger: 14, g_tig2: 14 }[type];
  if (t.cls === 'nav') return 'One ship'; if (t.mc === 'air') return 'Squadron, about 12 aircraft'; if (n) return `Company, ${n} tanks`; if (type === 'g_mg') return 'Section, two or three guns';
  if (scale === 'company' && MASSED.includes(t.cls)) return { inf: t.mounts ? 'Squadron, about 150 riders' : 'Company, 120 to 180 men', eng: 'Company, 100 to 150 men', tank: 'Company, 12 to 17 tanks', rec: 'Troop, 6 to 12 vehicles' }[t.cls];
  if (scale === 'pair' && MASSED.includes(t.cls)) return { inf: t.mounts ? 'Two cavalry regiments, about 1,000 riders' : 'Two battalions, 600 to 1,200 men', eng: 'Two battalions, 600 to 1,000 men', tank: 'Two battalions, 30 to 60 tanks', rec: 'Two battalions, 30 to 60 vehicles' }[t.cls];
  if (scale === 'half' && MASSED.includes(t.cls)) return { inf: t.mounts ? 'Two squadrons, about 300 riders' : 'Two companies, 250 to 400 men', eng: 'Two companies, 200 to 300 men', tank: 'Company, 12 to 20 tanks', rec: 'Company, 10 to 20 vehicles' }[t.cls];
  if (scale === 'regiment' && MASSED.includes(t.cls)) return { inf: 'Rifle regiment, 600 to 1,500 men', eng: 'Sapper brigade, part, about 700 men', tank: 'Tank brigade or regiment, 20 to 60 tanks', rec: 'Regiment, 20 to 40 vehicles' }[t.cls];
  return { inf: t.mounts ? 'Cavalry regiment, about 600 riders' : 'Battalion, 500 to 800 men', eng: 'Battalion, 400 to 700 men', tank: 'Battalion, 30 to 50 tanks', rec: 'Battalion, 20 to 40 vehicles', at: t.body === 'hard' ? 'Company, 10 to 14 vehicles' : 'Company, 8 to 12 guns', art: t.body === 'hard' ? 'Battery, 6 to 12 vehicles' : 'Battery, 4 to 12 guns', aa: 'Battery, 4 to 12 guns' }[t.cls];
};
// Who fought here in truth, for the briefing
export const realForces = (scn) => {
  const f = FORCES[scn]; if (!f) return null; const who = (k) => `${f[k][0]} ${NATIONS[SCENARIOS[scn].nation[k]].short}`, one = { company: 'a company', half: 'half a battalion', battalion: 'a battalion', pair: 'two battalions', regiment: 'a regiment' }[f.A[1]];
  return `About ${who('A')} and ${who('G')} battalions fought on this ground, and all of them are here or on their way. One unit of men or tanks is ${one}, on both sides.`;
};
export const sizeMark = (size) => ({ line: { company: 'M18-6.500v6', battalion: 'M15-6.500v6M21-6.500v6', regiment: 'M13-6.500v6M18-6.500v6M23-6.500v6' }[size] || '', fill: size === 'section' ? 'M12.500-3.500a2 2 0 1 0 4 0 2 2 0 1 0-4 0zM19.500-3.500a2 2 0 1 0 4 0 2 2 0 1 0-4 0z' : '' });

export function symbolSvg(arm, size, cls = '') {
  const a = ARMS[arm], m = sizeMark(size), w = a.note ? (a.note.length > 2 ? 72 : 48) : 36;
  return `<svg class="mil ${cls}" viewBox="0 -8 ${w} 32" style="aspect-ratio:${w}/32" aria-hidden="true"><path d="${FRAME}${a.line}${m.line}"/><path class="s" d="${a.fill || ''}${m.fill}"/>${a.note ? `<text x="37.500" y="17">${a.note}</text>` : ''}</svg>`;
}
export const signSvg = (type, scale) => symbolSvg(armOf(type), sizeOf(type, scale));
