import { useEffect, useRef, useState } from 'react';
import { CLASSES, SCENARIOS, TYPES, nationOf, other } from '../lib/game/data';
import * as E from '../lib/game/engine';
import { Portrait } from './Card';

const HELP = [
  ['Orders', 'Select a unit. Pale hexes are where it can go and red ones are what it can attack. Each unit moves once and attacks once, in either order. Towed guns do one or the other. Recon can move in several bounds.'],
  ['Before you attack', 'Point at a target, or tap it, to see the expected losses. Artillery first, then infantry or engineers, is the usual way into a town. Pinned strength does not shoot back.'],
  ['Digging in', 'Units that stay put dig in deeper each turn, and every attack on them wears it down. Attacking a dug-in unit risks a rugged defence. Engineers ignore most of it.'],
  ['Cover', 'Artillery next to an attacked unit fires on the attacker first. Anti-tank guns do the same against armour, and anti-air guns and fighters against aircraft.'],
  ['Zones of control', 'Moving next to an enemy ends a ground move. Unseen enemies can ambush you, so scout first.'],
  ['Supply', 'Units that have not moved or attacked can resupply or take replacements. Enemies next door cut the amount. Aircraft refit within two hexes of the map edge they came from.'],
  ['Weather', 'Low cloud halves air attacks. Rain and snow ground aircraft and slow everything on wheels and tracks. The weather follows what happened on the day, turn by turn.'],
  ['The beach', 'Coming ashore takes a whole turn, and troops in the surf are very exposed. Destroyers stay in the water and reach five hexes.'],
  ['Looking around', 'Drag to move, scroll or pinch to zoom. Turn the view with the right mouse button, or twist two fingers.'],
  ['Keys', 'N next unit, S resupply, R replacements, M trucks, U undo, E end turn, arrows to move the view, Q and W to turn it, plus and minus to zoom.']];

function Shop({ play, items, pick }) {
  const have = play.s.supply[play.s.human], full = play.dialog === 'reserves' && play.s.units.filter((u) => u.side === play.s.human).length >= E.UNIT_LIMIT;
  return <div className="shop">{items.map(({ id, cost }) => <button key={id} disabled={cost > have || full} onClick={() => pick(id)}><Portrait play={play} type={id} /><b>{TYPES[id].name}</b><span>{CLASSES[TYPES[id].cls].name}, {cost}</span></button>)}</div>;
}
// one vehicle on its own, to turn with a finger, the mouse or the arrow keys
function Closer({ play, type }) {
  const cv = useRef(null), [ready, setReady] = useState(false), snow = play.s.scn === 'bastogne';
  useEffect(() => { let v, gone = false; import('../lib/three/viewer').then(({ Viewer }) => { if (gone) return; v = new Viewer(cv.current, type, snow); setReady(true); }); return () => { gone = true; v?.dispose(); }; }, [type, snow]);
  return <div className="stand"><canvas ref={cv} tabIndex={0} role="img" aria-label={`${TYPES[type].name}. Drag or use the arrow keys to turn it.`} />{!ready && <p role="status">Bringing it up</p>}</div>;
}
function Body({ play }) {
  const { s, dialog } = play, sc = s && SCENARIOS[s.scn], shut = () => play.show(null), Close = ({ children = 'Close' }) => <div className="row"><button className="go" onClick={shut}>{children}</button></div>;
  if (dialog === 'briefing') return <><h2>{sc.title}</h2><p className="when">{sc.date}</p><p>{s.human === sc.attacker ? sc.brief : sc.briefDef}</p><p>You command the {nationOf(s.scn, s.human).name}. The battle lasts {sc.turns} turns.</p><div className="row"><button className="go" onClick={shut}>Take command</button><button onClick={() => play.show('help')}>How to play</button></div></>;
  if (dialog === 'help') return <><h2>How to play</h2>{HELP.map(([a, b]) => <div key={a}><h3>{a}</h3><p>{b}</p></div>)}<Close /></>;
  if (dialog === 'menu') return <><h2>{sc.title}</h2><div className="list"><button className="go" onClick={shut}>Back to the battle</button><button onClick={() => play.show('briefing')}>Briefing</button><button onClick={() => play.show('help')}>How to play</button><button onClick={() => play.toggle('sound')}>Sound: {play.sound ? 'on' : 'off'}</button><button onClick={() => play.toggle('fast')}>Speed: {play.fast ? 'fast' : 'normal'}</button><button onClick={() => { shut(); play.stage.frameAll(); }}>See the whole map</button><button onClick={() => play.show('credits')}>Sources and credits</button><button onClick={() => play.start(s.scn, s.human)}>Restart the battle</button><button onClick={() => play.showTitle(s.scn)}>Leave to the title</button></div><p>The battle is saved in this browser after every order.</p></>;
  if (dialog === 'closer' && play.info) return <><h2>{E.T(play.info).name}</h2><Closer play={play} type={play.info.type} /><p className="when">Drag to turn it, pinch or scroll to come closer.</p><Close /></>;
  if (dialog === 'reserves') return <><h2>Reserves</h2><p>You have {s.supply[s.human]} supply. New units arrive in or beside your towns{sc.ports?.[s.human] ? ' or in the surf' : ''}, aircraft at your map edge, and can act next turn.{s.units.filter((u) => u.side === s.human).length >= E.UNIT_LIMIT ? ' You already have as many units as you can command.' : ''}</p><Shop play={play} items={sc.pool[s.human].map((id) => ({ id, cost: TYPES[id].cost }))} pick={(id) => play.order(id)} /><Close /></>;
  if (dialog === 'reequip' && play.sel) return <><h2>Re-equip the {E.T(play.sel).name}</h2><p>The crews keep their experience. This uses the unit’s turn.</p><Shop play={play} items={E.upgrades(s, play.sel)} pick={(id) => play.reequip(id)} /><Close /></>;
  if (dialog === 'finale') {
    const won = s.result.winner === s.human, best = s.units.filter((u) => u.side === s.human).sort((a, b) => b.kills - a.kills)[0];
    return <><h2>{s.result.grade} {won ? 'victory' : 'defeat'}</h2><p>It ended on turn {s.turn}. You lost {s.lost[s.human]} units and destroyed {s.lost[other(s.human)]}.{best?.kills ? ` Your best unit was the ${E.T(best).name}, with ${best.kills} destroyed.` : ''}</p><h3>What happened in {sc.date.slice(-4)}</h3><p>{sc.after}</p><div className="row"><button className="go" onClick={() => play.start(s.scn, s.human)}>Fight it again</button><button onClick={() => play.start(s.scn, other(s.human))}>Play the other side</button><button onClick={() => play.showTitle(s.scn)}>Choose a battle</button><button onClick={shut}>Look at the map</button></div></>;
  }
  if (dialog === 'credits') return <><h2>Sources and credits</h2>
    <p>The maps are the real places, drawn from open data. The satellite pictures are recent, so some fields, woods and buildings differ from the 1940s. Heights are exaggerated to make the relief readable.</p>
    <h3>Heights</h3><p>Terrain Tiles on AWS, processed by Mapzen: SRTM and GMTED2010 courtesy of the U.S. Geological Survey; ETOPO1 from the U.S. National Oceanic and Atmospheric Administration; produced using Copernicus data and information funded by the European Union, EU-DEM layers.</p>
    <h3>Ground</h3><p>Contains modified Copernicus Sentinel data 2018 to 2020. Land cover © ESA WorldCover project, contains modified Copernicus Sentinel data (2021) processed by the ESA WorldCover consortium, CC BY 4.0.</p>
    <h3>Places</h3><p>Village positions © OpenStreetMap contributors, Overture Maps Foundation, under the ODbL.</p>
    <h3>Models and weather</h3><p>Vehicles, guns, aircraft and ships were modelled for this game from published dimensions and by comparison with photographs on Wikimedia Commons. No photograph is used in the game itself. The flags are public domain drawings from Wikimedia Commons: the Soviet flag of 1936, the American flag with 48 stars, and the German war flag of 1933 to 1935, the last one without a swastika. The sky, clouds, sea, rain, trees, building method and the human figure come from the owner’s sailing game Up and down. The figure’s body is from MakeHuman, CC0.</p>
    <h3>History</h3><p>Start lines, dates, weather and reinforcements follow the record, simplified to fit the map. Officers’ names are invented.</p><Close /></>;
  return null;
}
export default function Dialogs({ play }) {
  const ref = useRef(null); useEffect(() => { const d = ref.current; if (d && !d.open) d.showModal(); }, []);
  return <dialog ref={ref} onClose={() => play.dialog && play.show(null)} onClick={(e) => { if (e.target === ref.current && !['finale', 'briefing'].includes(play.dialog)) play.show(null); }}><div className="sheet"><Body play={play} /></div></dialog>;
}
