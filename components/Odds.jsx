import { T } from '../lib/game/engine';
import { Icon, Sign } from './Icon';
import { scaleOf } from '../lib/play/mapsigns';

const W = 214, COLOUR = { own: '#4a78ad', foe: '#b04a3e' };
const short = (n) => (n < 0.05 ? '0' : n < 0.5 ? '<1' : `−${Math.round(n)}`), spoken = (n) => (n < 0.05 ? 'no losses' : n < 0.5 ? 'loses under 1' : `loses about ${Math.round(n)}`);
// one side of the fight: who, what it is likely to lose, and what is left of it
const Side = ({ sign, name, lost, kind, children }) => <div className="side2"><b>{sign}<span>{name}</span></b><strong className={lost >= 0.5 ? kind : ''} aria-label={spoken(lost)}>{short(lost)}</strong>{children}</div>;
const Bar = ({ u, own, lost, pin = 0 }) => { const of = Math.max(10, u.str), w = (n) => ({ width: `${Math.max(0, n) / of * 100}%` }); return <div className="bar" aria-hidden="true"><i style={{ ...w(u.str - lost - pin), background: COLOUR[own ? 'own' : 'foe'] }} /><i style={{ ...w(pin), background: '#e0a04a' }} /><i className="gone" style={w(lost)} /></div>; };
// What an attack is likely to cost both sides, beside the target: two numbers, two bars, and a word for each thing that matters.
export default function Odds({ play }) {
  const a = play.aim, me = play.sel; if (!a || !me || !a.at) return null; const { d, f, confirm } = a, { s } = play, st = play.stage, sign = (u) => <Sign type={u.type} scale={scaleOf(s.scn, u.type)} />;
  // beside the target, or on a narrow screen, where that would cover it, below or above it
  const [ax, ay] = a.at, room = st.beside(d.x, d.y), right = ax + room + W + 56 < st.w, left = ax - room - W > 8, low = ay + room + 190 < st.h;
  const style = { width: W, left: right ? ax + room : left ? ax - room - W : Math.max(8, Math.min(st.w - W - 56, ax - W / 2)), ...(right || left ? { top: Math.max(56, Math.min(st.h - 220, ay - 90)) } : low ? { top: ay + room } : { bottom: st.h - ay + room }) };
  const pin = Math.min(f.pin, d.str - f.dmg), many = !!play.group, over = !many && f.overrun && !f.support.length, none = many && !f.n;
  const notes = none ? [['shield', 'Too strong', 'bad']] : over ? [['next', 'Can attack again', 'good']] : [ // [icon, word, whom it helps]
    f.pin >= 0.5 && ['burst', `${Math.round(f.pin)} pinned`, 'warm'], f.flank && ['swap', 'Two sides', 'good'], f.support?.length > 0 && ['shield', f.support.length > 1 ? `Covered ×${f.support.length}` : 'Covered', 'bad'], f.alone && ['men', 'No infantry', 'bad'], f.rugged >= 0.05 && ['spade', `Rugged ${Math.round(f.rugged * 100)}%`, 'bad']].filter(Boolean);
  return (
    <section className="odds steel plate" style={style} aria-label="Expected result">
      {over || none ? <div className="side2"><b>{sign(d)}<span>{T(d).name}</span></b>{over && <strong className="hit">Overrun</strong>}</div> : <>
        <Side sign={sign(d)} name={T(d).name} lost={f.dmg} kind="hit"><Bar u={d} lost={f.dmg} pin={pin} /></Side>
        <Side sign={many ? <Icon n="group" /> : sign(me)} name={many ? `${f.n} ${f.n === 1 ? 'unit' : 'units'}` : T(me).name} lost={f.loss} kind="hurt">{!many && <Bar u={me} own lost={f.loss} />}</Side></>}
      {notes.length > 0 && <ul>{notes.map(([i, text, kind]) => <li key={i} className={kind}><Icon n={i} />{text}</li>)}</ul>}
      {confirm && !none && <button className="fire" onClick={() => play.strike(d)}><Icon n="target" />Attack</button>}
    </section>
  );
}
