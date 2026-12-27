import { T } from '../lib/game/engine';
import { Icon, Sign } from './Icon';
import { scaleOf } from '../lib/play/mapsigns';

const about = (n) => (n < 0.5 ? 'under 1' : `about ${Math.round(n)}`);
export default function Odds({ play }) {
  const a = play.aim, me = play.sel; if (!a || !me || !a.at) return null; const { d, f, confirm } = a, { s } = play, W = 196, st = play.stage;
  const Bar = ({ u, lost, pin }) => <div className="bar" aria-hidden="true"><i style={{ width: `${Math.max(0, u.str - lost - pin) * 6.6}%`, background: u.side === s.human ? '#4a78ad' : '#b04a3e' }} /><i style={{ width: `${pin * 6.6}%`, background: '#e0a04a' }} /><i style={{ width: `${lost * 6.6}%`, background: '#0c0f0d' }} /></div>;
  const x = a.at[0] + 102 + W < st.w ? a.at[0] + 46 : a.at[0] - 46 - W, style = { width: W, left: Math.max(8, Math.min(st.w - W - 56, x)), top: Math.max(56, Math.min(st.h - 220, a.at[1] - 90)) };
  if (play.group) return (
    <section className="odds" style={style} aria-label="Expected result">
      <b><Sign type={d.type} scale={scaleOf(s.scn, d.type)} />{T(d).name}</b><p className={f.dmg >= 0.5 ? 'hit' : ''}>{f.n ? `loses ${about(f.dmg)}${f.pin >= 0.5 ? `, ${Math.round(f.pin)} pinned` : ''}` : 'too strong for this group'}</p><Bar u={d} lost={f.dmg} pin={Math.min(f.pin, d.str - f.dmg)} />
      {f.n > 0 && <><b><Icon n="group" />{f.n} of your units</b><p className={f.loss >= 0.5 ? 'hurt' : ''}>{f.loss < 0.05 ? 'no return fire' : `lose ${about(f.loss)} together`}</p></>}
      {confirm && f.n > 0 && <button className="fire" onClick={() => play.strike(d)}><Icon n="target" />Attack</button>}
    </section>
  );
  return (
    <section className="odds" style={style} aria-label="Expected result">
      {f.overrun && !f.support.length ? <><b>Overrun {T(d).name}</b><p>The unit is broken. Your tanks roll through it and can attack again.</p></> : <>
        <b><Sign type={d.type} scale={scaleOf(s.scn, d.type)} />{T(d).name}</b><p className={f.dmg >= 0.5 ? 'hit' : ''}>loses {about(f.dmg)}{f.pin >= 0.5 ? `, ${Math.round(f.pin)} pinned` : ''}</p><Bar u={d} lost={f.dmg} pin={Math.min(f.pin, d.str - f.dmg)} />
        <b><Sign type={me.type} scale={scaleOf(s.scn, me.type)} />Your {T(me).name}</b><p className={f.loss >= 0.5 ? 'hurt' : ''}>{f.loss < 0.05 ? 'no return fire' : `loses ${about(f.loss)}`}</p><Bar u={me} lost={f.loss} pin={0} /></>}
      {f.support.length > 0 && <p>Covered by {f.support.map((u) => T(u).name).join(', ')}</p>}
      {f.flank && <p className="hit">Caught from two sides</p>}
      {f.alone && <p className="hurt">Tanks without infantry in close country</p>}
      {f.rugged >= 0.05 && <p>{Math.round(f.rugged * 100)}% risk of a rugged defence</p>}
      {confirm && <button className="fire" onClick={() => play.strike(d)}><Icon n="target" />Attack</button>}
    </section>
  );
}
