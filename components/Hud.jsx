import { SCENARIOS, clock, nationOf, flagOf, skyAt } from '../lib/game/data';
import * as E from '../lib/game/engine';
import { Icon, Screws } from './Icon';

const COUNT = ['none', 'one', 'two', 'three', 'four', 'five', 'six'];
export const skyName = (s) => { const { fog, snow } = skyAt(s.scn, s.turn), cold = SCENARIOS[s.scn].snow; return { clear: cold ? 'Clear, frost' : 'Clear', cloud: fog ? 'Fog' : cold ? 'Low cloud' : 'Overcast', rain: snow ? 'Snowing' : 'Rain' }[s.sky] + (s.mud ? (SCENARIOS[s.scn].snow ? ', deep snow' : ', mud') : ''); };
export const skyIcon = (s) => ({ clear: 'sun', cloud: 'cloud', rain: skyAt(s.scn, s.turn).snow ? 'snow' : 'rain' })[s.sky];
const FLYING = { clear: 'Aircraft can strike', cloud: 'Air attacks halved', rain: 'Aircraft grounded' };

// The buttons at the right edge, from top to bottom. The same list is on the Controls screen. [icon, name, key, what it does, when it can be used]
export const buttons = (play) => {
  const { s, sel, mine } = play, p = mine && sel && !play.group && E.reinforcePlan(s, sel), air = play.layer === 'air';
  return [
    { id: 'next', i: 'next', name: 'Next unit', key: 'N', tip: 'goes to the next unit without orders', off: !mine, go: () => play.next() },
    { id: 'group', i: 'group', name: play.group ? 'Leave the group' : 'Group', label: 'Group', key: 'C', tip: 'the formation of the selected unit takes orders together', on: !!play.group, off: !mine || (!sel && !play.group), go: () => play.toggleGroup() },
    { id: 'supply', i: 'crate', name: 'Resupply', key: 'S', tip: 'ammunition and fuel for the selected unit', off: !play.canSupply, go: () => play.resupply() },
    { id: 'plus', i: 'plus', name: p ? `${p.elite ? 'Overstrength' : 'Replacements'} +${p.n} for ${p.cost}` : 'Replacements', label: 'Replacements', key: 'R', tip: 'brings the selected unit back up to strength, for supply', off: !p, go: () => play.reinforce() },
    { id: 'upgrade', i: 'wrench', name: 'Upgrade', key: 'P', tip: 'better equipment or a fitting for the selected unit, for supply', off: !mine || !sel || !!play.group || !!E.upgradeBar(s, sel), go: () => play.show('upgrade') },
    { id: 'truck', i: 'truck', name: sel?.mounted ? 'Dismount' : 'Load on trucks', label: 'Trucks', key: 'M', tip: 'loads the selected unit on trucks, or unloads it', off: !mine || !sel || !!play.group || !E.T(sel).truck || !E.canMount(sel), go: () => play.mount() },
    { id: 'undo', i: 'undo', name: 'Undo move', key: 'U', tip: 'takes the last move back, if it revealed nothing', off: !mine || !play.undo, go: () => play.takeBack() },
    { id: 'layer', i: air ? 'plane' : 'armour', name: air ? 'Clicks take aircraft' : 'Clicks take ground units', label: 'Air or ground', key: 'A', tip: 'which one a click takes when an aircraft is over a ground unit', on: air, go: () => play.swapLayer() },
    { id: 'goals', i: 'flag', name: play.goals ? 'Hide objectives' : 'Show objectives', label: 'Objectives', key: 'O', tip: 'shows or hides the objectives', on: play.goals, go: () => play.showGoals() },
    { id: 'north', i: 'compass', name: 'North up', key: 'H', tip: 'turns the view back to north and the usual angle; on the map it shows only while the view is turned', hide: !play.turned, go: () => play.north() },
    { id: 'map', i: 'map', name: 'Map', key: 'V', tip: 'the staff map of the whole battlefield', go: () => play.show('map') },
    { id: 'reserves', i: 'men', name: 'Reserves', key: 'B', tip: 'buy new units', off: !mine, go: () => play.show('reserves') },
    { id: 'keys', i: 'keys', name: 'Controls', key: 'K', tip: 'this screen', go: () => play.show('keys') },
    { id: 'menu', i: 'menu', name: 'Menu', key: 'Esc', tip: 'briefing, sound, speed, how to play', go: () => play.show('menu') },
    s.deploy ? { id: 'end', i: 'end', name: 'Begin the battle', label: 'Begin', key: 'E', tip: 'ends the placing of your troops', off: !play.deploying, go: () => play.commence() } : { id: 'end', i: 'end', name: s.side === s.human || s.result ? 'End turn' : 'Enemy turn', label: 'End turn', key: 'E', tip: 'ends your turn', off: !mine, go: () => play.endTurn() },
  ];
};

// one line on the map: time, weather and supply, then what is under the pointer or selected
function Strip({ play }) {
  const { s } = play, sc = SCENARIOS[s.scn], h = play.hover ? E.unkey(play.hover) : play.info ? [play.info.x, play.info.y] : null, u = h && !play.busy && (play.over || (play.hover ? play.at(...h) : play.info));
  return (
    <header className="strip">
      <p><b>{clock(s.scn, s.turn)}</b><span>{s.deploy ? 'Before the battle' : play.mine || s.result || s.side === s.human ? `Turn ${s.turn} of ${sc.turns}` : 'Enemy turn'}</span><span title={FLYING[s.sky]}><Icon n={skyIcon(s)} />{skyName(s)}</span><span title="Supply"><Icon n="crate" />{s.supply[s.human]}<i className="hush">supply</i></span></p>
      {h && !play.busy && <p className="where">{u ? <><b>{E.T(u).name} {u.str}</b> </> : null}{sc.names[h.join()] || E.terrainAt(s, ...h).name} ({h.join(', ')}){play.sel && E.isAir(play.sel) && E.refits(s, s.human, ...h) ? ' · aircraft refit here' : ''}</p>}
    </header>
  );
}

// what is going on, when it is not simply the player's turn, and the way out of it
function Status({ play }) {
  const { group } = play;
  if (play.waiting) return <div className="status"><button className="go" onClick={() => play.skipTurn()}><Icon n="end" />Skip to my turn<kbd>X</kbd></button></div>;
  if (play.deploying) return <div className="status"><p><b>Place your troops</b>{play.sel ? 'Pick a light hex, or another unit to change places' : 'Pick a unit to move it, or begin as they stand'}</p><button className="go" onClick={() => play.commence()}>Begin the battle</button></div>;
  if (group && play.mine) return <div className="status"><p><b>{group.length} {group.length === 1 ? 'unit' : 'units'} together</b>Pick where to march, what to attack, or a unit to add or leave out</p><button onClick={() => play.toggleGroup()}>Done</button></div>;
  return null;
}

export default function Hud({ play }) {
  const { s } = play, sc = SCENARIOS[s.scn], need = E.goal(sc), all = sc.objectives.length;
  return (
    <>
      <Strip play={play} />
      <Status play={play} />
      {play.goals && <aside className="goals">
        <p>{s.human === sc.attacker ? need < all ? `Take any ${COUNT[need]} of the ${COUNT[all]}` : `Take all ${COUNT[all]}` : need < all ? `Do not lose ${COUNT[need]} at once` : 'Hold at least one'}</p>
        {sc.objectives.map((k) => <button key={k} aria-label={`${sc.names[k]}, held by ${nationOf(s.scn, s.owner[k]).name}. Show it`} onClick={() => play.stage.look(...E.unkey(k), { force: true, clear: play.clear })}><img src={flagOf(s.scn, s.owner[k])} alt="" />{sc.names[k]}</button>)}
      </aside>}
      <nav className="tools" aria-label="Orders">
        {play.canLearn && <button className="on" data-tip="Choose a skill  L" aria-label="Choose a skill" onClick={() => play.show('skill')}><Icon n="star" /></button>}
        {buttons(play).filter((b) => !b.hide).map((b) => <button key={b.id} className={b.id === 'end' ? 'end' : b.on ? 'on' : ''} disabled={b.off} data-tip={`${b.name}  ${b.key}`} aria-label={b.name} aria-pressed={b.id === 'goals' ? !!b.on : undefined} onClick={(e) => { if (e.detail) e.currentTarget.blur(); b.go(); }}><Icon n={b.i} /></button>)}
      </nav>
    </>
  );
}

// whose turn it is, across the screen for a moment
export const Banner = ({ banner }) => <div className={`banner ${banner.own ? 'own' : 'foe'}`} key={banner.id} aria-hidden="true"><div className="steel plate"><Screws /><img src={`./flags/${banner.nat.toLowerCase()}.png`} alt="" /><p><b>{banner.title}</b><span>{banner.text}</span></p></div></div>;
