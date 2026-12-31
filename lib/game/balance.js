// Evens out the battles, found by letting the computer play both sides (docs/design.md, "Balance"). The orders of battle in battles/ stay as
// the record has them: how many units there are, how seasoned and how strong they are is never touched here. The first number helps the attacker
// when above 0 and the defender when below: supply and income. The second adds or takes away turns, the third says how much deeper the
// defender is dug in, the fourth how many of the marked places the attacker may leave, where the real attack was hopeless. A battle that is not named here needs no help.
// The numbers are found by tools/balance.mjs: run it again after a change to the computer, to the rules or to an order of battle.
export const BALANCE = {
  aachen: [-1, -7, 7], abganerovo: [0.5, 0, -1], akhtyrka: [0.67, 1, -1], alamein: [0.65, 1, -1], alamhalfa: [1, 4, -2],
  amiens: [-0.24, 0, 1], aprilia: [0.83, 2, -1], argenta: [-1, -5, 6], arnswalde: [0.67, 1, -1], arracourt: [0.17, 0],
  arras: [1, 6, -2, 2], bardia: [1, 3, -2], barrikady: [-1, -6, 7], barvinkove: [-0.08, 0], bastogne: [-0.17, 0, 1],
  bautzen: [1, 7, -2, 1], bedafomm: [0.67, 1, -1], belgorod: [-1, -6, 6], belgrade: [-1, -3, 5], bely: [1, 4, -2], berlin: [-1, -9, 6],
  best: [-0.81, -1, 4], bicske: [0.33, 0, -1], bihac: [-1, -8, 8], birhakeim: [-1, -6, 6], bluecoat: [-1, -1, 5], bobruisk: [-1, -1, 5],
  borisov: [0.67, 1, -1], borodino: [0.65, 2, -1], bratislava: [-0.81, -1, 4], breskens: [-1, -1, 5], breslau: [-1, -12, 8],
  brest: [-0.33, 0, 2], brest41: [-1, -1, 5], brody: [-0.75, 0, 4], brusilov: [-0.67, 0, 3], brzesc: [-1, -7, 8], budapest: [-1, -2, 5],
  bukrin: [-0.65, 0, 3], bzura: [0.67, 1, -1], caen: [0.67, 1, -1], calais: [-1, -6, 7], carentan: [0.17, 0], cassino: [-0.67, 0, 3],
  celles: [-1, -10, 6], chambois: [-1, -10, 8], cherbourg: [-1, -9, 6], cherkasskoye: [-0.67, 0, 3], clervaux: [-0.73, -1, 3],
  colmar: [-1, -2, 5], coriano: [-0.67, 0, 3], danzig: [-0.83, 0, 4], debrecen: [-0.83, 0, 4], demyansk: [0.5, 0, -1],
  denbosch: [-1, -6, 7], dinant: [0.67, 1, -1], drvar: [0.5, 0, -1], dubno: [-0.17, 0, 1, 3], dukla: [0.17, 0], echternach: [1, 6, -2],
  elbing: [-1, -5, 5], eltigen: [0.17, 0], epsom: [-0.5, 0, 3], galatas: [-0.92, -1, 5], garigliano: [-1, -1, 5],
  gembloux: [0.67, 1, -1], goch: [-0.5, 0, 3], goodwood: [-0.83, 0, 4], groningen: [-1, -8, 8], gumbinnen: [0.67, 1, -1],
  halbe: [-1, -6, 7], halfaya: [0.67, 1, -1], hamminkeln: [-1, -9, 6], hannut: [-1, -8, 6], hatten: [1, 8, -2, 1],
  heraklion: [-0.5, 0, 3], himara: [-1, -1, 5], hochwald: [-1, -4, 5], hotton: [1, 4, -2], houffalize: [-1, -9, 8], hron: [-1, -1, 5],
  iasi: [-1, -4, 5], ilomantsi: [-1, -1, 5], iskra: [-1, -11, 8], istra: [0.67, 1, -1], jordanow: [-1, -5, 6], kalach: [-0.65, 0, 3],
  kamianets: [1, 8, -2, 1], kastelli: [0.92, 2, -1], kecskemet: [-0.67, 0, 3], kerch: [1, 8, -2, 3], keren: [-0.5, 0, 3],
  kharkov: [-0.5, 0, 3], kharkov43: [-0.33, 0, 2], kholm: [-0.83, 0, 4], kirovohrad: [0.83, 2, -1], kletskaya: [-1, -7, 8],
  klin: [-0.33, 0, 2], klisura: [0.33, 0, -1], knightsbridge: [1, 4, -2], knin: [-0.83, 0, 4], kock: [-0.57, 0, 3], kolberg: [-1, -6, 6],
  kollaa: [0.94, 4, -1], konigsberg: [-1, -8, 8], korce: [-0.5, 0, 3], korsun: [0.58, 1, -1, 1], kotluban: [-0.5, 0, 3],
  kozara: [0.67, 1, -1], krasnybor: [0.21, 0], krinkelt: [0.75, 1, -1], kuhmo: [-0.83, 0, 4], kustrin: [-1, -13, 6], kvam: [-0.67, 0, 3],
  kyiv: [-1, -5, 6], lafiere: [-0.67, 0, 3], lagleize: [-1, -9, 8], lahaye: [-1, -1, 5], lenino: [-0.33, 0, 2], leros: [-1, -5, 6],
  lika: [-1, -7, 7], lille: [-1, -4, 6], litsa: [0.5, 0, -1], lokhvytsia: [-1, -6, 6], longstop: [-0.85, -2, 4], losheim: [1, 2, -2],
  loyev: [-0.83, 0, 4], luga: [0.5, 0, -1], lwow: [-0.65, 0, 3], magnuszew: [-0.67, 0, 3], maleme: [-0.67, 0, 3],
  malgobek: [0.92, 3, -1], manhay: [1, 5, -2], medenine: [0.83, 2, -1], melitopol: [-0.17, 0, 1], memel: [-0.33, 0, 2],
  metz: [-1, -5, 6], mlawa: [-1, -1, 5], mlawa45: [0.83, 2, -1], modlin: [-1, -1, 5], mogilev: [-1, -6, 6], mokra: [-0.5, 0, 3],
  montebourg: [-1, -5, 6], montelimar: [1, 6, -2, 2], montherme: [0.17, 0], mortain: [1, 5, -2], mostar: [-0.5, 0, 3],
  mtsensk: [0.5, 0, -1], narva: [1, 4, -2], narvik: [1, 7, -2], neretva: [-0.17, 0, 1], nevsky: [0.83, 2, -1], nijmegen: [-1, -1, 5],
  nikopol: [-0.83, 0, 4], nis: [1, 2, -2], novorossiysk: [0.5, 0, -1], nuremberg: [-1, -6, 7], nyiregyhaza: [0.83, 2, -1],
  odesa: [-0.65, 0, 3], omaha: [-1, -8, 6], oosterbeek: [0.67, 1, -1], orechov: [-1, -1, 5], orel: [-0.5, 0, 3], orsha: [1, 4, -2],
  ortona: [-0.67, 0, 3], ostrava: [-0.83, 0, 4], ostrogozhsk: [-1, -1, 5], overloon: [-0.92, -1, 5], pavlograd: [-0.98, -3, 5],
  perekop: [1, 5, -2], perekop44: [-1, -3, 5], petsamo: [-0.33, 0, 2], pindus: [1, 8, -2, 2], pirgos: [1, 6, -2, 2],
  pogoreloye: [1, 6, -2, 1], ponyri: [0.83, 2, -1], porlampi: [0.33, 0, -1], poznan: [-0.5, 0, 3], prague: [0.17, 0],
  priekule: [0.83, 2, -1], primosole: [0.67, 1, -1], prokhorovka: [0.67, 1, -1], pyatykhatky: [-1, -13, 6], raate: [-1, -6, 7],
  radzymin: [1, 3, -2], raseiniai: [-0.67, 0, 3], remagen: [-0.6, 0, 3], rethel: [-0.17, 0, 1], rethymno: [-0.5, 0, 3],
  rijeka: [-0.5, 0, 3], ring: [-1, -5, 6], rogachev: [-0.17, 0, 1], roncey: [-1, -8, 8], ropsha: [-1, -8, 7], rostov: [0.78, 2, -1],
  rupel: [-0.67, 0, 3], ruweisat: [-0.83, 0, 4], rzhev: [-0.33, 0, 2], saintlo: [-1, -3, 5], saintmalo: [-1, -1, 5],
  saintvith: [-0.67, 0, 3], sandomierz: [1, 6, -2, 2], sangro: [-1, -5, 6], saumur: [-0.17, 0, 1], schmidt: [-0.83, 0, 4],
  sedan: [-1, -4, 5], seelow: [-0.98, -3, 5], sevastopol: [-0.03, 0], sevastopol44: [-1, -5, 6], sfakia: [1, 5, -2, 1],
  shkoder: [1, 8, -2, 3], siauliai: [0.67, 1, -1], sidibarrani: [0.83, 2, -1], sidirezegh: [-1, -1, 5], sinyavino: [1, 9, -2, 2],
  skopje: [-0.17, 0, 1], soltsy: [1, 6, -2], srem: [-0.5, 0, 3], stonne: [0.67, 1, -1, 1], studzianki: [1, 3, -2], stylos: [-0.33, 0, 2],
  suda: [1, 4, -2], sukhinichi: [0.17, 0], summa: [0.67, 1, -1], suomussalmi: [-0.81, -2, 4], szekesfehervar: [0.98, 4, -2],
  taipale: [0.83, 2, -1], taliihantala: [0.81, 3, -1], tannenberg: [0.83, 2, -1], tatsinskaya: [1, 4, -2], tebaga: [-0.67, 0, 3],
  tehumardi: [0.6, 2, -1, 1], telgart: [-0.17, 0, 1], termoli: [-0.67, 0, 3], thala: [1, 4, -2, 1], thermopylae: [1, 2, -2],
  tikhvin: [1, 7, -2], tobruk: [-0.45, 0, 2], tobruk41: [-0.75, 0, 4], tolvajarvi: [-0.17, 0, 1], tomaszow: [1, 5, -2, 1],
  torda: [-0.5, 0, 3], totalize: [-1, -3, 5], toulon: [1, 7, -2], troina: [0.17, 0], tuapse: [0.92, 3, -1], tuchola: [-0.5, 0, 3],
  tula: [0.17, 0], uman: [-1, -6, 6], velikiyeluki: [-1, -17, 6], verkhnekumsky: [0.83, 2, -1], vertyachy: [0.67, 1, -1],
  vevi: [-0.5, 0, 3], vienna: [-1, -9, 8], viipuri: [-1, -6, 6], villersbocage: [-0.5, 0, 3], vilnius: [-1, -6, 6], vitebsk: [-1, -8, 7],
  vladikavkaz: [1, 6, -2], volokolamsk: [-0.08, 0], volturno: [-1, -3, 5], voronezh: [0.5, 0, -1], vuosalmi: [-0.16, 0, 1],
  vyazma: [-1, -6, 6], walcheren: [-0.67, 0, 3], warsaw: [-0.08, 0], wizna: [-1, -5, 6], woensdrecht: [0.5, 0, -1],
  yartsevo: [0.83, 2, -1], yelnya: [0.83, 2, -1], zhitomir: [-0.65, 0, 3],
};

export function balance(id, b, entry = BALANCE[id] || [0, 0]) {
  const [p, more, dig = 0, spare = 0] = entry; if (!p && !more && !dig && !spare) return b;
  const def = b.attacker === 'A' ? 'G' : 'A', q = { [b.attacker]: p, [def]: -p }, by = (v, side, step) => Math.round(v * (1 + (q[side] > 0 ? 1.6 : 0.6) * q[side]) / step) * step;
  const both = (f) => ({ A: f('A'), G: f('G') });
  const turns = b.turns + more, sky = more > 0 ? b.sky + b.sky.slice(-more) : b.sky.slice(0, turns);
  return { ...b, turns, sky, need: b.objectives.length - spare, supply: both((s) => by(b.supply[s], s, 10)), income: both((s) => by(b.income[s], s, 2)), dug: { ...b.dug, [def]: Math.max(0, (b.dug?.[def] || 0) + dig) } };
}
