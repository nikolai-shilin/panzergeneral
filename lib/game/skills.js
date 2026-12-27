// What a unit learns and who leads it. A unit earns a star for experience and picks a skill with each star; an ordinary skill has
// up to three grades. A leader is rarer: an officer with three superior skills of their own, stronger than anything a unit can learn.
const FOOT = ['inf', 'eng'], ARMOR = ['tank', 'at', 'rec'], GUNS = ['art', 'nav', 'aa'], AIR = ['ftr', 'atk'], GROUND = [...FOOT, ...ARMOR, 'art', 'aa'], ALL = [...FOOT, ...ARMOR, ...GUNS, ...AIR];

export const STARS = [100, 225, 375, 550, 750]; // experience for each star
export const TOP_EXP = 899;
export const starsAt = (exp) => STARS.filter((n) => exp >= n).length;

// text: what one grade does. for: the classes that can learn it. max: grades
export const SKILLS = {
  aim: { name: 'Marksmanship', text: '+1 to every attack', for: ALL, max: 3 },
  grit: { name: 'Steadiness', text: '+1 to every defence', for: ALL, max: 3 },
  drill: { name: 'Battle drill', text: '+1 initiative', for: ALL, max: 3 },
  storm: { name: 'Close assault', text: '+2 attack into villages, woods and strongpoints', for: [...FOOT, 'tank'], max: 3 },
  spade: { name: 'Spadework', text: 'digs in one level deeper', for: [...FOOT, 'at', 'art', 'aa'], max: 3 },
  stride: { name: 'Hard marching', text: '+1 movement', for: [...FOOT, 'tank', 'rec', ...AIR], max: 2 },
  scout: { name: 'Fieldcraft', text: '+1 spotting', for: [...FOOT, 'rec', 'at', ...AIR], max: 2 },
  rounds: { name: 'Extra rounds', text: '+2 ammunition', for: [...ARMOR, ...GUNS, ...AIR], max: 2 },
  mend: { name: 'Repair crews', text: 'regains 1 strength after a turn at rest', for: [...FOOT, ...ARMOR, 'art', 'aa'], max: 1 },
  fire: { name: 'Fire control', text: 'pins a fifth more', for: ['art', 'nav'], max: 3 },
  flak: { name: 'Air gunnery', text: '+2 attack against aircraft', for: ['aa', 'ftr'], max: 3 },
};
export const learnable = (u, cls) => Object.keys(SKILLS).filter((k) => SKILLS[k].for.includes(cls) && (u.skills?.[k] || 0) < SKILLS[k].max);

// a leader's skills
export const TRAITS = {
  breaker: { name: 'Wall breaker', text: 'ignores half of any entrenchment', for: [...FOOT, 'tank', 'atk'] },
  again: { name: 'Exploiter', text: 'after destroying a unit, can attack once more', for: [...FOOT, 'tank', 'rec', ...AIR] },
  ghost: { name: 'Slips through', text: 'moves past enemies without being stopped', for: [...FOOT, 'tank', 'rec'] },
  hunter: { name: 'Tank hunter', text: '+3 attack against armour', for: [...FOOT, 'tank', 'at', 'atk'] },
  reach: { name: 'Long reach', text: '+1 range', for: GUNS },
  inspire: { name: 'Lifts the line', text: 'neighbouring units get +1 attack and defence', for: GROUND },
  steady: { name: 'Cool under fire', text: 'pinned only half as easily', for: GROUND },
  quick: { name: 'First to fire', text: '+3 initiative', for: ALL },
  shield: { name: 'Steady hand', text: '+2 to every defence', for: ALL },
  march: { name: 'Forced marcher', text: '+2 movement', for: [...FOOT, 'tank', 'rec', 'at', ...AIR] },
  guide: { name: 'Knows the ground', text: 'rough ground costs 1 to cross', for: [...FOOT, ...ARMOR] },
  eyes: { name: 'Sharp eyes', text: '+2 spotting', for: ALL },
  store: { name: 'Quartermaster', text: 'resupplies in full with enemies next door', for: GROUND },
  weather: { name: 'Flies in anything', text: 'cloud and rain do not matter', for: AIR },
};
// the first skill comes from the leader's own arm
const OWN = { inf: ['breaker', 'inspire', 'ghost'], eng: ['breaker', 'guide'], rec: ['ghost', 'eyes', 'march'], tank: ['again', 'hunter', 'quick'], at: ['hunter', 'quick'], art: ['reach', 'steady'], nav: ['reach'], aa: ['reach', 'quick'], ftr: ['weather', 'again'], atk: ['weather', 'hunter', 'breaker'] };
export const fits = (trait, cls) => TRAITS[trait].for.includes(cls);

// Which leaders a unit can take over between battles: officers stay with their own kind of troops.
export const ARMS = { foot: { name: 'Infantry', cls: FOOT }, armor: { name: 'Armour', cls: ARMOR }, guns: { name: 'Artillery', cls: GUNS }, air: { name: 'Air', cls: AIR } };
export const armOf = (cls) => Object.keys(ARMS).find((k) => ARMS[k].cls.includes(cls));

// Invented officers. Nobody here is a real person.
export const RANKS = { GR: ['Lochagos', 'Tagmatarchis', 'Antisyntagmatarchis'], YU: ['Kapetan', 'Major', 'Potpukovnik'], YP: ['Kapetan', 'Major', 'Potpukovnik'], CS: ['Kapitán', 'Major', 'Podplukovník'], FI: ['Kapteeni', 'Majuri', 'Everstiluutnantti'], SU: ['Captain', 'Major', 'Lt Colonel'], US: ['Captain', 'Major', 'Lt Colonel'], DE: ['Hauptmann', 'Major', 'Oberstleutnant'], PL: ['Kapitan', 'Major', 'Podpułkownik'], FR: ['Capitaine', 'Commandant', 'Lt-colonel'], GB: ['Captain', 'Major', 'Lt Colonel'], IT: ['Capitano', 'Maggiore', 'Tenente Colonnello'] };
export const SURNAMES = {
  SU: ['Ardashev', 'Belov', 'Dyachkov', 'Ermolin', 'Kovtun', 'Lazarenko', 'Mirzoev', 'Orlenko', 'Sayanov', 'Tishin', 'Barsukov', 'Gulyaev', 'Yurlov', 'Nazarenko', 'Pestov', 'Ragimov'],
  US: ['Abbott', 'Calder', 'Dunning', 'Farrow', 'Hollis', 'Kessel', 'Moreno', 'Prentiss', 'Tully', 'Whitlock', 'Beaudry', 'Ingram', 'Lindqvist', 'Navarro', 'Ostrow', 'Radley'],
  DE: ['Ahlbeck', 'Brandis', 'Dornfeld', 'Ebersohn', 'Falkner', 'Hessling', 'Kranich', 'Mertz', 'Oberau', 'Tannhof', 'Behrning', 'Gerlau', 'Lohfink', 'Pahlke', 'Riedorf', 'Vossberg'],
  PL: ['Barszczyk', 'Dębicz', 'Gorczyński', 'Jaworek', 'Kalinka', 'Lisowicz', 'Mroczek', 'Olszak', 'Pietrusz', 'Radwan', 'Sokolnik', 'Tarnicki', 'Wierzbicz', 'Zawilski'],
  FR: ['Aubertin', 'Bressac', 'Chauvel', 'Darmont', 'Estève', 'Fourcade', 'Garrigue', 'Lormeau', 'Marchal', 'Perrault', 'Rocheblave', 'Sauvat', 'Tessier', 'Vauquelin'],
  GB: ['Ashdown', 'Birkett', 'Cawthorne', 'Drummond', 'Elphick', 'Fairlie', 'Garside', 'Hathaway', 'Kerslake', 'Loxley', 'Merriman', 'Penhale', 'Rushton', 'Thornley'],
  FI: ['Aaltovirta', 'Hirvelä', 'Jokirinne', 'Kallasmaa', 'Koskenniitty', 'Lehtorinne', 'Metsäperä', 'Niittylahti', 'Pihlajavaara', 'Rantakari', 'Suolammi', 'Tuomikangas', 'Vainionperä', 'Ylirinne'],
  GR: ['Arvanitopoulos', 'Chrysikos', 'Damaskos', 'Galanakis', 'Kalogridis', 'Kontoleon', 'Lampridis', 'Mavroeidis', 'Nikoletos', 'Panagoulas', 'Rallidis', 'Stergiadis', 'Tzavaras', 'Xenidis'],
  YU: ['Andrejević', 'Bogunović', 'Drenovac', 'Gavrančić', 'Hrastnik', 'Ilinčić', 'Kolarec', 'Lukovac', 'Milutinac', 'Obradić', 'Pavličević', 'Rakitić', 'Stamenov', 'Vukotinac'],
  YP: ['Babajić', 'Brezovac', 'Čolaković', 'Dragišić', 'Grabovac', 'Jelačin', 'Krnjača', 'Lončarek', 'Marušić', 'Oblakov', 'Petelin', 'Smrekar', 'Trebinjac', 'Zorić'],
  CS: ['Bartáček', 'Čermin', 'Dolanský', 'Hrabina', 'Jablonka', 'Kolářik', 'Lipnický', 'Mazanec', 'Ondrušek', 'Polanský', 'Rusnák', 'Slezina', 'Trnavec', 'Zábranský'],
  IT: ['Alberani', 'Bertozzi', 'Cavriani', 'Dellarocca', 'Fantuzzi', 'Gherardini', 'Lomazzi', 'Marchetto', 'Nardelli', 'Ottaviani', 'Pasquinelli', 'Ravenna', 'Serristori', 'Tedaldi'],
};
export function newLeader(nat, cls, rnd, taken = []) {
  const pick = (l) => l[Math.floor(rnd() * l.length)], names = SURNAMES[nat].filter((n) => !taken.includes(n)), skills = [pick(OWN[cls])];
  const rest = Object.keys(TRAITS).filter((t) => fits(t, cls) && !skills.includes(t));
  while (skills.length < 3 && rest.length) skills.push(...rest.splice(Math.floor(rnd() * rest.length), 1));
  return { name: pick(names.length ? names : SURNAMES[nat]), rank: pick(RANKS[nat]), arm: armOf(cls), skills };
}
