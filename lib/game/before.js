// The campaigns by theatre that were on the menu until December 2026. They mixed several armies in one campaign and are no longer offered,
// but whoever has one under way can fight it to the end. New campaigns are in routes.js.
// side: the one offered first. only: the one side that can fight it, because the other side changes from battle to battle.
// tree: where the war goes from each battle, first when the A side has won it, then when the G side has.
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

const way = (A, G) => ({ A: A.split(' '), G: G.split(' ') });
export const BEFORE = {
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
// Whoever wins, the battle that came next in the war is always offered, and offered first. The others are ways to skip ahead.
for (const { battles, tree } of Object.values(BEFORE)) battles.slice(0, -1).forEach((b, i) => {
  for (const w of ['A', 'G']) tree[b][w] = [...new Set([battles[i + 1], ...tree[b][w]])].slice(0, 3);
});
