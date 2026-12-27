import { useEffect, useRef, useState } from 'react';
import { CAMPAIGNS, CLASSES, MENU, SCENARIOS, TYPES, campaignOf, flagOf, nationOf, other } from '../lib/game/data';
import * as E from '../lib/game/engine';
import { learnable } from '../lib/game/skills';
import { Portrait } from './Card';
import { Army, Debrief, Epilogue, Verdict } from './Army';
import { Icon, Sign, Symbol } from './Icon';
import { ARMS, SIZES, realForces } from '../lib/play/mapsigns';
import { buttons, skyIcon, skyName } from './Hud';
import { Leader, Lessons } from './Skills';
import { Workshop } from './Workshop';
import { Theatre } from './Theatre';
import Minimap from './Minimap';
import { Preview } from './Preview';
import News from './News';
import Saves from './Saves';
import { LEVELS, levelOf } from '../lib/game/levels';

const HELP = [
  ['Orders', 'Select a unit. The lighter ground is where it can go, and a red border marks what it can attack. Each unit moves once and attacks once, in either order. Towed guns do one or the other. Recon can move in several bounds.', 'next'],
  ['Difficulty', 'On Hard both sides have as many units as were really there. On Normal you have a quarter more, on Easy half as many again. The enemy always has its real count, and it fights the same way on every level. In a campaign you can change the level before each battle.', 'shield'],
  ['Placing your troops', 'Before the first turn you can move your units about on the light ground where they stand, or let two of them change places. Aircraft and ships stay where they are. When all is ready, begin the battle.', 'flag'],
  ['Groups', 'Select a unit and press Group: the units of its formation near it take orders together. Pick a place, and they all march there, on trucks if it is far and no enemy is near. Pick an enemy, and all who can reach it attack, guns first, until it is gone. Who would lose far more than it gains holds back. Click a unit to add it or leave it out.', 'group'],
  ['The enemy’s turn', 'You can skip it at any time. A report then tells you what happened, and each line takes you to the place. The menu can skip every enemy turn.', 'end'],
  ['Before you attack', 'Point at a target, or tap it, to see the expected losses. Artillery first, then infantry or engineers, is the usual way into a town. Pinned strength does not shoot back. “Two sides” helps you. “Covered” means that a neighbour will fire at you first, “No infantry” that your tanks go in alone, and “Rugged” is the chance that the defence holds unexpectedly well.', 'target'],
  ['Digging in', 'Units that stay put dig in deeper each turn, and every attack on them wears it down. Attacking a dug-in unit risks a rugged defence. Engineers ignore most of it.', 'spade'],
  ['Cover', 'Artillery next to an attacked unit fires on the attacker first. Anti-tank guns do the same against armour, and anti-air guns and fighters against aircraft.', 'shield'],
  ['Zones of control', 'Moving next to an enemy ends a ground move.', 'flag'],
  ['Ambushes', 'A unit that runs into an enemy you had not seen, or comes past right beside one, is ambushed. The enemy fires first, and your unit can neither move on nor attack this turn. Aircraft are ambushed by fighters and anti-air guns. Your own units do the same to an enemy that has not seen them. Woods and towns hide units until you are two hexes away, so go forward in short moves or send recon ahead.', 'eye'],
  ['Experience and skills', 'Units gain experience by fighting, up to five stars. Each star makes a unit a little better at everything and lets it learn one skill, which you choose. Recruits thin out experience.', 'star'],
  ['Leaders', 'Now and then an officer makes a name in a unit that did well. A leader brings three superior skills that no unit can learn, and they work from that moment on.', 'medal'],
  ['Campaigns', 'A campaign follows one real army on the way it went, in chapters by season. You can begin with any chapter. Each has the objective that the army was given: win half of its battles to reach it, and more supply comes. Units keep their strength, experience, skills, leaders and upgrades, and the best units that fight beside your army join it while there is room. A victory lets you pass over a battle. After a defeat you can fight on where you are or fall back to the next chapter, and it does not end the campaign. Between battles you spend supply on replacements, new units and upgrades.', 'map'],
  ['Upgrades', 'The workshop gives a unit better equipment of the same kind, or adds a fitting: extra armour, better sights, tank-hunting weapons and more. A unit has one place for a fitting, a second with its first star and a third with three stars. An upgrade costs supply and the unit’s turn, and no enemy may be next door.', 'wrench'],
  ['Fighting together', 'An enemy caught between two of your units on opposite sides is easier to hit. Tanks fight badly in towns and woods unless infantry or engineers are right beside them. When a unit is destroyed or falls apart, its neighbours are shaken for a while.', 'burst'],
  ['How big is a unit?', 'It depends on the battle. In a small action a unit of men or tanks is a company or half a battalion, in most battles a battalion, and in the greatest two battalions or a regiment, always the same on both sides. Guns, tank destroyers and Tiger tanks come as a battery or company, aircraft as a squadron. The briefing and the unit panel say which.', 'men'],
  ['Rivers', 'Trucks and wheels need a bridge. Everyone else can ford a river, but it takes a whole turn, and troops in the water are exposed.', 'truck'],
  ['Supply', 'Units that have not moved or attacked can resupply or take replacements. Enemies next door cut the amount. Aircraft refit at the airfields behind your own map edge, within two hexes of it: look for the blue plate with an aircraft. Select an aircraft and those hexes turn blue.', 'crate'],
  ['Weather', 'Low cloud and fog halve air attacks. Rain and snow ground aircraft and slow everything on wheels and tracks. The weather follows what happened on the day, turn by turn.', 'cloud'],
  ['The beach', 'Coming ashore takes a whole turn, and troops in the surf are very exposed. Destroyers stay in the water and reach five hexes.', 'boot'],
  ['Controls', 'Rest the pointer on a unit, or keep a finger on it, for its details. Aircraft can be picked by the aircraft itself, not only by the hex below. The buttons at the right edge give the orders. The Controls screen lists every key, mouse and touch action.', 'keys']];

// [what it does, mouse or trackpad, touch screen]
const MOVES = [
  ['Select a unit, move it, attack', 'Click', 'Tap. For an attack tap Attack, or the target again'],
  ['See the details of a unit', 'Rest the pointer on it for a moment', 'Keep a finger on it, or tap it again'],
  ['Keep them open, with the buttons', 'Right click, or two-finger click on a touchpad', 'The same'],
  ['Close the panel, drop the selection', 'Click empty ground, or Esc', 'Tap empty ground'],
  ['See the expected losses', 'Point at a target', 'Tap a target once'],
  ['Move the view', 'Drag, or the arrow keys', 'Drag with one finger'],
  ['Zoom', 'Mouse wheel, pinch on a touchpad, or +\u00a0and\u00a0−', 'Pinch'],
  ['Turn the view', 'Swipe sideways with two fingers on a touchpad, drag with the right button, or Q\u00a0and\u00a0W', 'Twist two fingers'],
  ['Change the angle', 'Swipe up or down with two fingers on a touchpad, drag up or down with the right button, or T\u00a0and\u00a0F', 'Move two fingers up or down']];
function Controls({ play }) {
  return <><h2>Controls</h2>
    <table className="moves"><thead><tr><th /><th><Icon n="mouse" />Mouse and touchpad</th><th><Icon n="hand" />Touch</th></tr></thead><tbody>{MOVES.map(([a, m, t]) => <tr key={a}><th>{a}</th><td>{m}</td><td>{t}</td></tr>)}</tbody></table>
    <h3>Buttons and keys</h3><ul className="keys">{[...buttons(play), { id: 'info', i: 'eye', name: 'Unit panel', key: 'I', tip: 'opens or closes the panel of the selected unit' }, { id: 'grid', i: 'hex', name: 'Hex grid', key: 'G', tip: 'thin lines between all hexes' }, { id: 'skip', i: 'end', name: 'Skip to my turn', key: 'X', tip: 'while the enemy moves: the rest of its turn happens at once' }, { id: 'skill', i: 'star', name: 'Choose a skill', key: 'L', tip: 'when the selected unit has earned one' }].map((b) => <li key={b.id}><Icon n={b.i} /><p><b>{b.label || b.name}</b>{b.tip}</p><kbd>{b.key}</kbd></li>)}</ul></>;
}

function Shop({ play, items, pick }) {
  const have = play.s.supply[play.s.human], full = play.dialog === 'reserves' && play.s.units.filter((u) => u.side === play.s.human).length >= E.unitLimit(play.s, play.s.human);
  return <div className="shop">{items.map(({ id, cost }) => <button key={id} disabled={cost > have || full} onClick={() => pick(id)}><Portrait play={play} type={id} /><b><Sign type={id} />{TYPES[id].name}</b><span>{CLASSES[TYPES[id].cls].name}</span><em><Icon n="crate" />{cost}</em></button>)}</div>;
}
// one vehicle on its own, to turn with a finger, the mouse or the arrow keys
function Closer({ play, type }) {
  const cv = useRef(null), [ready, setReady] = useState(false), snow = !!SCENARIOS[play.s.scn].snow;
  useEffect(() => { let v, gone = false; import('../lib/three/viewer').then(({ Viewer }) => { if (gone) return; v = new Viewer(cv.current, type, snow); setReady(true); }); return () => { gone = true; v?.dispose(); }; }, [type, snow]);
  return <div className="stand"><canvas ref={cv} tabIndex={0} role="img" aria-label={`${TYPES[type].name}. Drag or use the arrow keys to turn it.`} />{!ready && <p role="status">Bringing it up</p>}</div>;
}
const PAPER = ['briefing', 'finale', 'debrief', 'epilogue', 'help', 'credits', 'leader', 'news']; // orders and reports are on paper, the rest is on steel
const STAY = ['finale', 'briefing', 'army', 'debrief', 'epilogue'];
function Body({ play }) {
  const { s, dialog } = play, sc = s && SCENARIOS[s.scn], shut = () => play.show(null), Close = ({ children = 'Close' }) => <div className="row"><button className="go" onClick={shut}>{children}</button></div>;
  if (dialog === 'army') return <Army play={play} />;
  if (dialog === 'theatre') { const id = CAMPAIGNS[play.road]?.battles.includes(play.pick) ? play.road : campaignOf(play.pick) || MENU[0], c = CAMPAIGNS[id]; return <><h2>{c.title}</h2><p className="when">{c.date}, {c.battles.length} battles. Tap a battle to see where it leads.</p><Theatre key={id} id={id} side={play.view} first={play.pick} /><Close /></>; }
  if (dialog === 'preview') return <><h2>{SCENARIOS[play.pick].title}</h2><div className="mapscroll large"><Preview scn={play.pick} side={play.view} /></div><p className="when">The first morning. Your side is blue, and you see only the enemies that your units can see.</p><Close /></>;
  if (dialog === 'news') return <News play={play} />;
  if (dialog === 'files') return <Saves play={play} />;
  if (dialog === 'debrief') return <Debrief play={play} />;
  if (dialog === 'epilogue') return <Epilogue play={play} />;
  if (dialog === 'replace') return <><h2>Start again?</h2><p>You have a campaign under way: {CAMPAIGNS[play.camp.id].title}, battle {play.camp.stage + 1}. A new one takes its place, and that army is gone.</p><div className="row"><button className="go" onClick={shut}>Keep my campaign</button><button onClick={() => { shut(); play.enlist(...play.want); }}>Start the new one</button></div></>;
  if (dialog === 'map') return <><h2>{sc.title}</h2><Minimap play={play} onGo={shut} /><p className="when">Drag to see more, tap a place to go there.</p><Close /></>;
  if (dialog === 'leader') { const m = play.met, t = TYPES[m.type]; return <><h2>{play.onMet ? 'A leader steps forward' : 'Leader'}</h2><Leader leader={m.leader} nat={t.nat} /><p>{play.onMet ? 'Takes command' : 'In command'} of the {t.name}{m.name ? `, ${m.name}` : ''}. {play.onMet ? `${m.leader.skills.length} superior skills, in force from now on.` : ''}</p><Close>{play.onMet ? 'Carry on' : 'Close'}</Close></>; }
  if (dialog === 'skill' && play.sel) return <><h2>Choose a skill</h2><p>The {E.T(play.sel).name} has earned {E.points(play.sel) > 1 ? `${E.points(play.sel)} skills` : 'a skill'}.</p><Lessons u={play.sel} list={learnable(play.sel, E.T(play.sel).cls)} pick={(k) => play.teach(k)} /><Close>Later</Close></>;
  if (dialog === 'briefing') return <><header className="verdict" style={{ backgroundImage: `url(./art/${s.scn}.jpg)` }}><h2>{sc.title}</h2><p className="date">{sc.date}</p></header><ul className="facts"><li><img src={flagOf(s.scn, s.human)} alt="" />{nationOf(s.scn, s.human).name}</li><li><Icon n={s.human === sc.attacker ? 'target' : 'shield'} />{s.human === sc.attacker ? 'Attack' : 'Defend'}</li><li><Icon n="clock" />{sc.turns} turns</li><li><Icon n="men" />{s.units.filter((u) => u.side === s.human).length} units</li><li><Icon n={skyIcon(s)} />{skyName(s)}</li></ul><p>{s.human === sc.attacker ? sc.brief : sc.briefDef}</p><p className="when">{realForces(s.scn)}{LEVELS[levelOf(s)].more > 0 && ` On ${LEVELS[levelOf(s)].name} you have ${LEVELS[levelOf(s)].more === 0.5 ? 'half as many units again' : 'a quarter more units'}.`}</p>{s.campaign && <p>Your own army fights at the front, and other units fight beside it. The best of them join your army afterwards, as long as there is room.</p>}<div className="row"><button className="go" onClick={shut}>Take command</button><button onClick={() => play.show('help')}>How to play</button></div></>;
  if (dialog === 'help') return <><h2>How to play</h2>{HELP.map(([a, b, i]) => <div key={a} className="tip"><Icon n={i} /><h3>{a}</h3><p>{b}</p></div>)}<h3>Map symbols</h3><p>Units carry the symbols of a wartime staff map, from the US Army manual FM 21-30 of October 1943. Your side is blue and the enemy red. The marks above the frame give the size of the unit. Stars over a unit show its experience, a diamond its leader.</p><ul className="symbols">{Object.entries(ARMS).map(([k, a]) => <li key={k}><Symbol arm={k} />{a.name}</li>)}{Object.entries(SIZES).map(([k, [name]]) => <li key={k}><Symbol arm="inf" size={k} />{name}</li>)}</ul><Close /></>;
  if (dialog === 'keys') return <><Controls play={play} /><Close /></>;
  if (dialog === 'menu') return <><h2>{sc.title}</h2><div className="list"><button className="go" onClick={shut}><Icon n="next" />Back to the battle</button><button onClick={() => play.show('briefing')}><Icon n="flag" />Briefing</button><button onClick={() => play.show('help')}><Icon n="book" />How to play</button><button onClick={() => play.show('keys')}><Icon n="keys" />Controls</button><button onClick={() => play.toggle('sound')}><Icon n={play.sound ? 'sound' : 'mute'} />Sound: {play.sound ? 'on' : 'off'}</button><button onClick={() => play.toggle('fast')}><Icon n="fast" />Speed: {play.fast ? 'fast' : 'normal'}</button><button onClick={() => play.toggle('quiet')}><Icon n="end" />Enemy turn: {play.quiet ? 'skipped' : 'shown'}</button><button disabled={!play.news || !play.mine} onClick={() => play.show('news')}><Icon n="eye" />Last enemy turn</button><button onClick={() => play.toggle('grid')}><Icon n="hex" />Hex grid: {play.grid ? 'on' : 'off'}</button><button onClick={() => play.toggle('swipe')}><Icon n="hand" />Touchpad swipe: {play.swipe ? 'turns the view' : 'zooms'}</button><button onClick={() => { shut(); play.stage.frameAll(); }}><Icon n="map" />See the whole map</button><button onClick={() => play.show('files')}><Icon n="crate" />Save file</button>{s.result && s.campaign ? <button onClick={() => play.show('debrief')}><Icon n="medal" />Go on with the campaign</button> : <button onClick={() => play.restart()}><Icon n="undo" />Restart the battle</button>}<button onClick={() => play.showTitle(s.scn)}><Icon n="door" />Leave to the title</button></div><p>The battle is saved in this browser after every order.</p></>;
  if (dialog === 'closer' && play.info) return <><h2>{E.T(play.info).name}</h2><Closer play={play} type={play.info.type} /><p className="when">Drag to turn it, pinch or scroll to come closer.</p><Close /></>;
  if (dialog === 'reserves') return <><h2>Reserves</h2><p>You have {s.supply[s.human]} supply. New units arrive in or beside your towns{sc.ports?.[s.human] ? ' or in the surf' : ''}, aircraft at your map edge, and can act next turn.{s.units.filter((u) => u.side === s.human).length >= E.unitLimit(s, s.human) ? ' You already have as many units as you can command.' : ''}</p><Shop play={play} items={sc.pool[s.human].map((id) => ({ id, cost: TYPES[id].cost }))} pick={(id) => play.order(id)} /><Close /></>;
  if (dialog === 'upgrade' && play.sel) { const u = play.sel, bar = E.upgradeBar(s, u) || (s.supply[s.human] < 20 ? 'There is no supply left for it.' : null); return <Workshop play={play} u={u} have={s.supply[s.human]} types={E.typesFor(s, u)} extras={E.fittingsFor(u)} bar={bar} onType={(id) => play.reequip(id)} onExtra={(id) => play.fitOut(id)} back={shut} />; }
  if (dialog === 'finale') {
    const won = s.result.winner === s.human, best = s.units.filter((u) => u.side === s.human).sort((a, b) => b.kills - a.kills)[0];
    return <><Verdict won={won} grade={s.result.grade} scn={s.scn} title={sc.title} /><ul className="facts tally"><li><Icon n="clock" /><b>{s.turn}</b>{s.turn === 1 ? 'turn' : 'turns'}</li><li><Icon n="burst" /><b>{s.lost[other(s.human)]}</b>destroyed</li><li><Icon n="close" /><b>{s.lost[s.human]}</b>lost</li></ul><p>{best?.kills ? `Your best unit was the ${E.T(best).name}, with ${best.kills} destroyed.` : 'No unit of yours destroyed an enemy.'}</p><h3>What happened in {sc.date.slice(-4)}</h3><p>{sc.after}</p><div className="row"><button className="go" onClick={() => play.start(s.scn, s.human)}>Fight it again</button><button onClick={() => play.start(s.scn, other(s.human))}>Play the other side</button><button onClick={() => play.showTitle(s.scn)}>Choose a battle</button><button onClick={shut}>Look at the map</button></div></>;
  }
  if (dialog === 'credits') return <><h2>Sources and credits</h2>
    <p>The maps are the real places, drawn from open data. The satellite pictures are recent, so some fields, woods and buildings differ from the 1940s. Heights are exaggerated to make the relief readable.</p>
    <h3>Heights</h3><p>Terrain Tiles on AWS, processed by Mapzen: SRTM and GMTED2010 courtesy of the U.S. Geological Survey; ETOPO1 from the U.S. National Oceanic and Atmospheric Administration; produced using Copernicus data and information funded by the European Union, EU-DEM layers.</p>
    <h3>Ground</h3><p>Contains modified Copernicus Sentinel data 2018 to 2020. Land cover © ESA WorldCover project, contains modified Copernicus Sentinel data (2021) processed by the ESA WorldCover consortium, CC BY 4.0.</p>
    <h3>Campaign maps</h3><p>Relief from the same height data. Coasts, rivers and lakes from Natural Earth, in the public domain.</p>
    <h3>Places</h3><p>Village positions and rivers © OpenStreetMap contributors, Overture Maps Foundation, under the ODbL.</p>
    <h3>Models and weather</h3><p>Vehicles, guns, aircraft and ships were modelled for this game from published dimensions and by comparison with photographs on Wikimedia Commons. No photograph is used in the game itself. The flags are public domain drawings from Wikimedia Commons: the Soviet flag of 1936, and the American flag with 48 stars. The others were drawn for this game. Each army flies the flag of its time, Germany that of 1935 to 1945; it is shown for the historical record only. The sky, clouds, sea, rain, trees, building method and the human figure come from the owner’s sailing game Up and down. The figure’s body is from MakeHuman, CC0.</p>
    <h3>Map symbols</h3><p>Redrawn from the US War Department’s manual FM 21-30, Conventional Signs, Military Symbols, and Abbreviations, October 1943, in the public domain. Each army of the time had its own signs; the game uses this one set for all. The warship, the attack arrows and the objective rings are our own.</p>
    <h3>History</h3><p>Start lines, dates, weather and reinforcements follow the record, simplified to fit the map. Officers’ names are invented. Rivers follow their course today.</p><Close /></>;
  return null;
}
export default function Dialogs({ play }) {
  const ref = useRef(null); useEffect(() => { const d = ref.current; if (d && !d.open) d.showModal(); }, []);
  return <dialog ref={ref} onCancel={(e) => { if (['army', 'debrief', 'epilogue'].includes(play.dialog)) e.preventDefault(); }} onClose={() => play.dialog && play.show(null)} onClick={(e) => { if (e.target === ref.current && !STAY.includes(play.dialog)) play.show(null); }}><div className={`sheet is-${play.dialog}${PAPER.includes(play.dialog) ? ' paper' : ''}`}><Body play={play} /></div></dialog>;
}
