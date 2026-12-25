import { SCENARIOS, clock, nationOf, flagOf } from '../lib/game/data';
import { unkey } from '../lib/game/engine';
import { Icon } from './Icon';
import Minimap from './Minimap';

const COUNT = ['none', 'one', 'two', 'three', 'four', 'five', 'six'];
export const skyName = (s) => (SCENARIOS[s.scn].snow ? { clear: 'Clear, frost', cloud: 'Low cloud', rain: 'Snowing' } : { clear: 'Clear', cloud: 'Overcast', rain: 'Rain' })[s.sky] + (s.mud ? (SCENARIOS[s.scn].snow ? ', deep snow' : ', mud') : '');
export const skyIcon = (s) => ({ clear: 'sun', cloud: 'cloud', rain: SCENARIOS[s.scn].snow ? 'snow' : 'rain' })[s.sky];

export default function Hud({ play }) {
  const { s } = play, sc = SCENARIOS[s.scn], ours = s.side === s.human || s.result;
  return (
    <>
      <header className="top">
        <dl>
          <div><Icon n="clock" /><dt>{clock(s.scn, s.turn)}</dt><dd>Turn {s.turn} of {sc.turns}</dd></div>
          <div className="sky"><Icon n={skyIcon(s)} /><dt>{skyName(s)}</dt><dd>{s.sky === 'clear' ? 'Aircraft can strike' : s.sky === 'cloud' ? 'Air attacks halved' : 'Aircraft grounded'}</dd></div>
          <div><Icon n="crate" /><dt>{s.supply[s.human]}</dt><dd>Supply</dd></div>
        </dl>
        <nav>
          <button onClick={() => play.show('menu')}><Icon n="menu" />Menu</button>
          <button className="maponly" onClick={() => play.show('map')}><Icon n="map" />Map</button>
          <button disabled={!play.mine} onClick={() => play.show('reserves')}><Icon n="truck" />Reserves</button>
          <button className="go" disabled={!play.mine} onClick={() => play.endTurn()}><Icon n="end" />{ours ? 'End turn' : 'Enemy turn'}</button>
        </nav>
      </header>
      <aside className="goals">
        <p>{s.human === sc.attacker ? `Take all ${COUNT[sc.objectives.length]}` : 'Hold at least one'}</p>
        {sc.objectives.map((k) => <button key={k} className={s.owner[k] === s.human ? 'held' : ''} aria-label={`${sc.names[k]}, held by ${nationOf(s.scn, s.owner[k]).name}. Show it`} onClick={() => play.stage.look(...unkey(k), { force: true, clear: play.clear })}><img src={flagOf(s.scn, s.owner[k])} alt="" />{sc.names[k]}</button>)}
      </aside>
      <aside className="mini"><Minimap play={play} /></aside>
      {!play.info && play.mine && <button className="nextunit" onClick={() => play.next()}><Icon n="next" />Next unit</button>}
    </>
  );
}

// whose turn it is, across the screen for a moment
export const Banner = ({ banner }) => <div className={`banner ${banner.nat}`} key={banner.id} aria-hidden="true"><div><img src={`./flags/${banner.nat.toLowerCase()}.png`} alt="" /><p><b>{banner.title}</b><span>{banner.text}</span></p></div></div>;
