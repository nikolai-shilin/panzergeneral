// What a workshop can add to a unit: up to three fittings, paid for with supply and kept until the unit is lost. The data only; the rules
// that use it are in engine.js. add: what it adds to the numbers of the type. share: price as a part of what the unit costs.
import { TYPES } from './data.js';

const armor = (t) => t.body === 'hard', foot = (t) => t.cls === 'inf' || t.cls === 'eng', gun = (t) => !!t.fixed && t.body === 'soft', air = (t) => t.mc === 'air', land = (t) => !air(t) && t.mc !== 'sea';
export const FITTINGS = {
  plates: { name: 'Extra armour', text: 'Spare track links and plates on the front', on: armor, add: { def: 2 }, share: 0.3, low: 60 },
  shells: { name: 'Hard-core shells', text: 'Shells that go through thicker armour', on: (t) => armor(t) && t.hard > 3 || t.cls === 'at', add: { hard: 2 }, share: 0.3, low: 50 },
  sights: { name: 'Better gun sights', text: 'Finds the target first', on: (t) => armor(t) || t.cls === 'at' || t.cls === 'aa', add: { init: 2 }, share: 0.22, low: 40 },
  engine: { name: 'Tuned engine', text: 'New parts from the workshop', on: (t) => armor(t) || foot(t) && t.mc === 'track', add: { move: 1 }, share: 0.25, low: 40 },
  roofgun: { name: 'Roof machine gun', text: 'Against men, and against low aircraft', on: (t) => armor(t) && t.cls !== 'aa', add: { soft: 2, airdef: 1 }, share: 0.18, low: 40 },
  racks: { name: 'Bigger ammunition racks', text: 'More shells on board', on: (t) => armor(t) || gun(t), add: { ammo: 3 }, share: 0.15, low: 30 },
  drums: { name: 'Fuel drums', text: 'Carried on the back', on: (t) => armor(t) && t.fuel > 0, add: { fuel: 16 }, share: 0.1, low: 20 },
  hunters: { name: 'Tank-hunting weapons', text: 'Charges, mines and launchers', on: foot, add: { hard: 3 }, share: 0.45, low: 45 },
  autos: { name: 'More automatic weapons', text: 'Submachine guns for house and woods', on: foot, add: { soft: 1, close: 2 }, share: 0.45, low: 45 },
  mortars: { name: 'Mortars', text: 'The battalion brings its own shells', on: foot, add: { soft: 2 }, share: 0.4, low: 40 },
  wire: { name: 'Mines and wire', text: 'Laid wherever the unit stops', on: (t) => foot(t) || gun(t), add: { def: 2 }, share: 0.35, low: 40 },
  heavy: { name: 'Heavier shells', text: 'Bigger charges for every gun', on: (t) => t.cls === 'art', add: { soft: 2, hard: 1 }, share: 0.3, low: 60 },
  radio: { name: 'Radio sets', text: 'Forward observers report back', on: land, add: { spot: 1 }, share: 0.2, low: 35 },
  cockpit: { name: 'Armoured cockpit', text: 'Steel behind the pilot, self-sealing tanks', on: air, add: { def: 2, airdef: 2 }, share: 0.25, low: 70 },
  cannon: { name: 'Heavier cannon', text: 'More weight in every burst', on: air, add: { air: 2, hard: 1 }, share: 0.25, low: 70 },
  bombs: { name: 'Bigger bombs', text: 'For the same number of sorties', on: (t) => t.cls === 'atk', add: { soft: 2, hard: 1 }, share: 0.25, low: 70 },
  droptank: { name: 'Drop tanks', text: 'Longer over the battlefield', on: air, add: { fuel: 24 }, share: 0.1, low: 30 },
};
export const STAT = { soft: 'against men', hard: 'against armour', air: 'against aircraft', def: 'defence', close: 'close defence', airdef: 'defence against aircraft', init: 'initiative', move: 'movement', ammo: 'ammunition', fuel: 'fuel', spot: 'spotting' };
export const gains = (id) => Object.entries(FITTINGS[id].add).map(([k, n]) => `+${n} ${STAT[k]}`).join(', ');
export const suits = (id, type) => FITTINGS[id].on(TYPES[type]);
export const fitCost = (id, type) => Math.max(FITTINGS[id].low, Math.round(TYPES[type].cost * FITTINGS[id].share / 5) * 5);
export const added = (u, k) => (u.fit ? u.fit.reduce((a, id) => a + (FITTINGS[id]?.add[k] || 0), 0) : 0);
// The first place for a fitting is there from the start, the others come with experience: at one star and at three.
export const SLOTS = 3;
export const slots = (stars) => 1 + (stars >= 1) + (stars >= 3);
export const fittable = (u, stars) => ((u.fit?.length || 0) >= slots(stars) ? [] : Object.keys(FITTINGS).filter((id) => suits(id, u.type) && !u.fit?.includes(id)).map((id) => ({ id, cost: fitCost(id, u.type) })));
