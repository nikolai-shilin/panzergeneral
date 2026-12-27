// Which country a battle is fought in, as far as its houses go, and how much of its towns lies in ruins when it begins.
import { SCENARIOS } from '../game/data.js';

const list = (s) => s.split(' ');
const PLACES = {
  poland: list('dukla mokra jordanow mlawa piotrkow bzura lwow brzesc tomaszow oksywie warsaw modlin kock tuchola wizna radzymin studzianki sandomierz magnuszew brest41 brody vilnius raseiniai siauliai memel tehumardi priekule'),
  germany: list('nuremberg hatten colmar elbing danzig mlawa45 poznan arnswalde breslau kolberg konigsberg seelow bautzen halbe berlin gumbinnen kustrin goch hochwald hamminkeln aachen remagen schmidt'),
  hungary: list('ostrava prague telgart torda debrecen nyiregyhaza kecskemet bicske szekesfehervar budapest hron balaton bratislava vienna orechov iasi belgrade batina srem nis uzice kozara bihac neretva sutjeska drvar knin lika'),
  holland: list('best nijmegen oosterbeek woensdrecht overloon breskens denbosch walcheren groningen'),
  picardy: list('arras calais abbeville lille amiens gembloux hannut rethel sedan'),
  ardennes: list('metz arracourt dinant montherme stonne clervaux echternach losheim krinkelt saintvith lagleize bastogne hotton manhay celles houffalize'),
  north: list('petsamo litsa kvam narvik'), greece: list('vevi thermopylae maleme elaia pindus korce himara klisura hill731 rupel skopje shkoder leros agia rethymno pirgos kastelli heraklion galatas suda stylos sfakia mostar'), desert: list('longstop keren'),
  ukraine: list('novorossiysk tuapse sevastopol44'),
  russia: list('malgobek vladikavkaz rostov kalach abganerovo vertyachy kotluban stalingrad kletskaya verkhnekumsky tatsinskaya ring tractor barrikady'),
};
const BY = Object.fromEntries(Object.entries(PLACES).flatMap(([k, l]) => l.map((id) => [id, k])));
export function countryOf(id) {
  const sc = SCENARIOS[id]; if (BY[id]) return BY[id]; if (sc.style === 'desert') return 'desert'; if (sc.style === 'italy') return 'italy';
  if (sc.nation.G === 'FI' || sc.nation.A === 'FI') return 'north'; if (sc.nation.A === 'SU') return sc.sun.lat < 51.2 ? 'ukraine' : 'russia'; return sc.nation.A === 'PL' ? 'poland' : 'normandy';
}
export const TOWN_OF = { russia: 'east', ukraine: 'east', poland: 'central', germany: 'central', hungary: 'central', north: 'central', normandy: 'west', picardy: 'west', ardennes: 'west', holland: 'dutch', italy: 'south', greece: 'south' };
// the share of houses that are burnt out or shelled when the battle begins; our estimate, from photographs and accounts of the time
const RUINED = { sevastopol44: 0.6, novorossiysk: 0.6, metz: 0.1, colmar: 0.15, hatten: 0.4, nuremberg: 0.7, danzig: 0.35, elbing: 0.25, melitopol: 0.2, eltigen: 0.3, prague: 0.04, barrikady: 0.75, tractor: 0.6, cassino: 0.85, stalingrad: 0.5, ring: 0.5, saintlo: 0.5, sevastopol: 0.5, konigsberg: 0.45, velikiyeluki: 0.5, kustrin: 0.5, berlin: 0.4, aachen: 0.4, rzhev: 0.45, narva: 0.5, ortona: 0.35, breslau: 0.3, budapest: 0.3, goch: 0.4, nevsky: 0.6, sinyavino: 0.6, krasnybor: 0.4, iskra: 0.5, voronezh: 0.25, stonne: 0.25, warsaw: 0.2, brest: 0.25, saintmalo: 0.25, vitebsk: 0.3, orsha: 0.25, kholm: 0.4, demyansk: 0.35, kolberg: 0.2, poznan: 0.15, smolensk: 0.2, kharkov: 0.2, kharkov43: 0.15, orel: 0.2, belgorod: 0.2, ponyri: 0.25, tobruk: 0.25, caen: 0.1, vienna: 0.1, schmidt: 0.25, tobruk41: 0.12, calais: 0.1, houffalize: 0.2, saintvith: 0.12, zaporizhzhia: 0.2, viipuri: 0.2, summa: 0.35 };
export const ruined = (id) => RUINED[id] ?? (/194[345]/.test(SCENARIOS[id].date) ? 0.06 : 0.02);
export const HARBOURS = new Set(list('danzig toulon sevastopol44 kerch novorossiysk rijeka suda heraklion leros calais cherbourg brest saintmalo tobruk tobruk41 oksywie kolberg memel sevastopol odesa narvik termoli breskens salerno'));
// what stands at a place, by its name: [kind of landmark, ...what it is made of]
export function placeKind(name, country) {
  const n = name || '', stone = { desert: ['#c9b086', 4], russia: ['#98583f', 10], ukraine: ['#98583f', 10], poland: ['#98583f', 10], germany: ['#935540', 10], picardy: ['#935642', 10], holland: ['#87503d', 10] }[country] || ['#a89f8d', 1];
  if (/airfield/i.test(n)) return ['airfield']; if (n === 'Reichstag') return ['parliament']; if (n === 'Grain Elevator') return ['elevator']; if (n === 'Gasworks') return ['gasworks']; if (n === 'Monastery Hill') return ['abbey'];
  if (/^castle( hill)?$|hermann castle|gediminas/i.test(n)) return ['castle', country === 'germany' ? '#9a6a55' : '#a39a8a']; if (/^(eastern|western|north) fort$|^fort |fortress|citadel|kob?ryn fort|kobrin fort/i.test(n)) return ['fort', ...stone];
  if (/tractor station|brick ?works|sawmill/i.test(n)) return ['depot']; if (/factory|works$|red october|^barrikady$|paper mill|power station|steelworks/i.test(n)) return ['factory']; if (/station$/i.test(n)) return ['station']; if (/ mill$/i.test(n)) return ['windmill', country === 'holland']; return null;
}
