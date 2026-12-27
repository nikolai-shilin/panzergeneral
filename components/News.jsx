import { TYPES } from '../lib/game/data';
import { Icon, Sign } from './Icon';

const HOW = { destroyed: 'destroyed', overrun: 'overrun', surrendered: 'surrendered', 'out of fuel': 'out of fuel' };
// What the enemy did while the player skipped its turn. Every line leads to the place.
export default function News({ play }) {
  const n = play.news, go = (at) => { play.show(null); if (at) play.stage.look(...at, { force: true, clear: play.clear }); }, many = (k, one, more) => `${k} ${k === 1 ? one : more}`; if (!n) return null;
  const Line = ({ q, children }) => <li><button onClick={() => go(q.at)}><Sign type={q.type} /><b>{TYPES[q.type].name}</b><small>{q.name}</small><em>{children}</em></button></li>;
  const quiet = !n.lost.length && !n.damaged.length && !n.beaten.length && !n.places.length;
  return <><h2>The enemy’s turn</h2>
    <p>{quiet ? 'Nothing happened that your troops could see.' : `${many(n.lost.length, 'unit', 'units')} lost, ${n.damaged.length} damaged, ${many(n.beaten.length, 'enemy unit', 'enemy units')} destroyed.`}</p>
    {n.places.length > 0 && <><h3>Places taken by the enemy</h3><ul className="news">{n.places.map((q) => <li key={q.k}><button onClick={() => go(q.k.split(',').map(Number))}><Icon n="flag" /><b>{q.name}</b><em>{q.goal ? 'objective' : ''}</em></button></li>)}</ul></>}
    {n.lost.length > 0 && <><h3>Lost</h3><ul className="news">{n.lost.map((q) => <Line key={q.id} q={q}>{HOW[q.how]}</Line>)}</ul></>}
    {n.damaged.length > 0 && <><h3>Damaged</h3><ul className="news">{n.damaged.map((q) => <Line key={q.id} q={q}>−{q.n}</Line>)}</ul></>}
    {n.beaten.length > 0 && <><h3>Enemy units destroyed</h3><ul className="news">{n.beaten.map((q) => <Line key={q.id} q={q}>{HOW[q.how]}</Line>)}</ul></>}
    {n.others.length > 0 && <ul className="plain">{n.others.map((q, i) => <li key={i}>{q.text}</li>)}</ul>}
    <div className="row"><button className="go" onClick={() => play.show(null)}>{play.mine ? `Your turn, ${play.s.turn} of ${play.turns}` : 'Close'}</button></div></>;
}
