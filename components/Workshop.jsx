import { CLASSES, TYPES } from '../lib/game/data';
import { FITTINGS, SLOTS, STAT, gains, slots } from '../lib/game/fittings';
import { stars, stat } from '../lib/game/engine';
import { Portrait } from './Card';
import { Icon, Sign } from './Icon';

const KEYS = ['hard', 'soft', 'air', 'def', 'close', 'airdef', 'init', 'move', 'spot'];
// what changes when a unit goes over to another type, best news first
const change = (u, id) => KEYS.map((k) => [k, TYPES[id][k] - TYPES[u.type][k]]).filter(([, n]) => n).sort((a, b) => b[1] - a[1]);
export const Fitted = ({ u }) => (u.fit?.length ? <ul className="fitted">{u.fit.map((id) => <li key={id} title={`${FITTINGS[id].text}: ${gains(id)}`}><Icon n="wrench" />{FITTINGS[id].name}</li>)}</ul> : null);

// The workshop: a better type for the crews, or something bolted on to what they have. The same in a battle and between two battles.
export function Workshop({ play, u, have, types, extras, bar, onType, onExtra, back }) {
  const t = TYPES[u.type], n = slots(stars(u)), used = u.fit?.length || 0;
  return <><h2>Upgrade the {t.name}</h2>
    <p>You have {have} supply. The crews keep their experience, skills and leader.</p>{bar && <p className="todo">{bar}</p>}
    <div className="bench"><Portrait play={play} type={u.type} /><dl>{KEYS.filter((k) => stat(u, k)).map((k) => <div key={k}><dt>{STAT[k]}</dt><dd>{stat(u, k)}{stat(u, k) > t[k] ? <em> +{stat(u, k) - t[k]}</em> : ''}</dd></div>)}</dl></div>
    <h3>From the workshop</h3><p className="when">{used} of {n} {n === 1 ? 'place' : 'places'} taken.{n < SLOTS ? ` The next place comes with ${n === 1 ? 'the first star' : 'three stars'}.` : ''} A fitting stays with the unit through the whole campaign.</p><Fitted u={u} />
    {extras.length > 0 && <div className="extras">{extras.map(({ id, cost }) => <button key={id} disabled={!!bar || cost > have} onClick={() => onExtra(id)}><Icon n="wrench" /><span><b>{FITTINGS[id].name}</b>{FITTINGS[id].text}<em>{gains(id)}</em></span><strong><Icon n="crate" />{cost}</strong></button>)}</div>}
    {types.length > 0 && <><h3>New equipment</h3><div className="shop">{types.map(({ id, cost }) => <button key={id} disabled={!!bar || cost > have} onClick={() => onType(id)}><Portrait play={play} type={id} /><b><Sign type={id} />{TYPES[id].name}</b><span>{CLASSES[TYPES[id].cls].name}</span><small>{change(u, id).slice(0, 5).map(([k, d]) => <i key={k} className={d > 0 ? 'up' : 'down'}>{STAT[k]} {d > 0 ? '+' : '−'}{Math.abs(d)}</i>)}</small><em><Icon n="crate" />{cost}</em></button>)}</div></>}
    <div className="row"><button className="go" onClick={back}>Done</button></div></>;
}
