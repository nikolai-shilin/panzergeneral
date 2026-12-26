import { CLASSES } from '../lib/game/data';
import { TRAITS } from '../lib/game/skills';
import { Badge, Learned, Stars } from './Skills';
import { Icon, Pips } from './Icon';
import * as E from '../lib/game/engine';
import { MODELS } from '../lib/three/models';

export function Portrait({ play, type }) { const src = play.stage.portrait(type); return src ? <img className="portrait" src={src} alt="" width="300" height="176" /> : null; }
const Num = ({ i, n, title, children }) => <div title={title}><Icon n={i} /><dd>{n}</dd><dt>{children}</dt></div>;
// The unit panel, small, in the corner: opened by a right click, a long press or the I key. The orders are the buttons at the right edge.
export default function Card({ play }) {
  if (!play.panel) return null; const v = play.busy && play.info && play.stage.get(play.info.id)?.u, u = v ? { ...play.info, str: v.str, supp: v.supp } : play.info; if (!u || (play.busy && !v)) return null; const { s } = play, t = E.T(u), own = u.side === s.human, still = E.isAir(u) || t.mc === 'sea';
  return (
    <section className={`card ${t.nat}`} aria-label={t.name}>
      {MODELS[u.type] ? <button className="closer" aria-label={`Look closer at the ${t.name}`} title="Look closer" onClick={() => play.show('closer')}><Portrait play={play} type={u.type} /></button> : <Portrait play={play} type={u.type} />}
      <div className="who"><h2>{t.name}</h2><p>{u.name || CLASSES[t.cls].name}{own && u.lent ? ', on loan' : ''}</p><Stars n={E.stars(u)} /></div>
      <div className="life"><b>{u.str}</b><Pips n={u.str} pinned={u.supp || 0} />{u.supp ? <em>{u.supp} pinned</em> : null}</div>
      <dl className="nums">
        <Num i="shell" n={own ? `${u.ammo}/${E.ammoMax(u)}` : '?'}>Ammo</Num><Num i="fuel" n={!t.fuel ? '–' : own ? `${u.fuel}/${t.fuel}` : '?'}>Fuel</Num><Num i="spade" n={still ? '–' : u.ent}>Dug in</Num><Num i="shield" title={`${t.def}, in close fighting ${t.close}`} n={`${t.def}/${t.close}`}>Defence</Num>
        <Num i="men" title="Attack against men" n={t.soft || '–'}>Men</Num><Num i="armour" title="Attack against armour" n={t.hard || '–'}>Armour</Num><Num i="plane" title="Attack against aircraft" n={t.air || '–'}>Aircraft</Num><Num i="boot" title="Hexes it can move in a turn" n={t.move || '–'}>Moves</Num>
      </dl>
      <Learned u={u} />
      {u.leader && <button className="led" onClick={() => { play.met = u; play.show('leader'); }}><Badge leader={u.leader} nat={t.nat} /><span><b>{u.leader.rank} {u.leader.name}</b>{u.leader.skills.map((k) => TRAITS[k].name).join(', ')}</span></button>}
      {own && play.mine && E.upgrades(s, u).length > 0 && <button className="swap" onClick={() => play.show('reequip')}><Icon n="swap" />Re-equip</button>}
      <button className="close" aria-label="Close" onClick={() => play.details(null)}><Icon n="close" /></button>
    </section>
  );
}
