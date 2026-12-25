import { SCENARIOS, clock, nationOf } from '../lib/game/data';
import { unkey } from '../lib/game/engine';
import Minimap from './Minimap';

const COUNT = ['none', 'one', 'two', 'three', 'four', 'five', 'six'];

export const skyName = (s) => (SCENARIOS[s.scn].snow ? { clear: 'Clear, frost', cloud: 'Low cloud', rain: 'Snowing' } : { clear: 'Clear', cloud: 'Overcast', rain: 'Rain' })[s.sky] + (s.mud ? (SCENARIOS[s.scn].snow ? ', deep snow' : ', mud') : '');
export default function Hud({ play }) {
  const { s } = play, sc = SCENARIOS[s.scn];
  return (
    <>
      <header className="top">
        <dl>
          <div><dt>{clock(s.scn, s.turn)}</dt><dd>Turn {s.turn} of {sc.turns}</dd></div>
          <div className="sky"><dt>{skyName(s)}</dt><dd>{s.sky === 'clear' ? 'Aircraft can strike' : s.sky === 'cloud' ? 'Air attacks halved' : 'Aircraft grounded'}</dd></div>
          <div><dt>{s.supply[s.human]}</dt><dd>Supply</dd></div>
        </dl>
        <nav>
          <button onClick={() => play.show('menu')}>Menu</button>
          <button className="maponly" onClick={() => play.show('map')}>Map</button>
          <button disabled={!play.mine} onClick={() => play.show('reserves')}>Reserves</button>
          <button className="go" disabled={!play.mine} onClick={() => play.endTurn()}>{s.side === s.human || s.result ? 'End turn' : 'Enemy turn'}</button>
        </nav>
      </header>
      <aside className="goals">
        <p>{s.human === sc.attacker ? `Take all ${COUNT[sc.objectives.length]}` : 'Hold at least one'}</p>
        {sc.objectives.map((k) => <button key={k} aria-label={`${sc.names[k]}, held by ${nationOf(s.scn, s.owner[k]).name}. Show it`} onClick={() => play.stage.look(...unkey(k), { force: true, clear: play.clear })}><i style={{ background: nationOf(s.scn, s.owner[k]).color }} />{sc.names[k]}</button>)}
      </aside>
      <aside className="mini"><Minimap play={play} /></aside>
      {!play.info && play.mine && <button className="nextunit" onClick={() => play.next()}>Next unit</button>}
    </>
  );
}
