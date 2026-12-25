import { CLASSES } from '../lib/game/data';
import { TRAITS } from '../lib/game/skills';
import { Badge, Learned, Stars } from './Skills';
import { Icon, Pips, Sign } from './Icon';
import * as E from '../lib/game/engine';
import { MODELS } from '../lib/three/models';

export function Portrait({ play, type }) { const src = play.stage.portrait(type); return src ? <img className="portrait" src={src} alt="" width="300" height="176" /> : null; }
const Num = ({ i, n, children }) => <div><Icon n={i} /><dt>{children}</dt><dd>{n}</dd></div>;
const Gauge = ({ i, n, of, children }) => <div className="gauge"><Icon n={i} /><dt>{children}</dt><dd>{n}/{of}</dd><span className="fill" aria-hidden="true"><i className={n / of < 0.3 ? 'poor' : ''} style={{ width: `${Math.min(1, n / of) * 100}%` }} /></span></div>;
export default function Card({ play }) {
  const v = play.busy && play.info && play.stage.get(play.info.id)?.u, u = v ? { ...play.info, str: v.str, supp: v.supp } : play.info; if (!u || (play.busy && !v)) return null; const { s } = play, t = E.T(u), own = u.side === s.human, st = E.stars(u), p = own && E.reinforcePlan(s, u), afloat = t.mc === 'sea';
  return (
    <section className={`card ${t.nat}`} aria-label={t.name}>
      {MODELS[u.type] ? <button className="closer" aria-label={`Look closer at the ${t.name}`} onClick={() => play.show('closer')}><Portrait play={play} type={u.type} /><span><Icon n="eye" />Look closer</span></button> : <Portrait play={play} type={u.type} />}
      <div className="who"><h2><Sign type={u.type} />{t.name}</h2><p>{u.name ? `${u.name}, ` : ''}{u.name ? CLASSES[t.cls].name.toLowerCase() : CLASSES[t.cls].name}{E.isAir(u) ? '' : `, ${E.terrainAt(s, u.x, u.y).name.toLowerCase()}`}{own && u.lent ? ', on loan for this battle' : ''}</p>
        <div className="merit"><Stars n={st} /><Learned u={u} />{own && play.mine && E.points(u) > 0 && <button className="go" onClick={() => play.show('skill')}><Icon n="star" />Choose a skill</button>}</div>
        {u.leader && <button className="led" onClick={() => { play.met = u; play.show('leader'); }}><Badge leader={u.leader} nat={t.nat} /><span><b>{u.leader.rank} {u.leader.name}</b>{u.leader.skills.map((k) => TRAITS[k].name).join(', ')}</span></button>}</div>
      <div className="life"><b>{u.str}</b><span>Strength{u.supp ? <em>{u.supp} pinned</em> : null}</span><Pips n={u.str} pinned={u.supp || 0} /></div>
      <dl className="nums">
        {own ? <Gauge i="shell" n={u.ammo} of={E.ammoMax(u)}>Ammo</Gauge> : <Num i="shell" n="?">Ammo</Num>}{own && t.fuel ? <Gauge i="fuel" n={u.fuel} of={t.fuel}>Fuel</Gauge> : <Num i="fuel" n={t.fuel ? '?' : '–'}>Fuel</Num>}
        <Num i="spade" n={E.isAir(u) || afloat ? '–' : u.ent}>Dug in</Num><Num i="shield" n={<>{t.def}<small> close {t.close}</small></>}>Defence</Num>
        <Num i="men" n={t.soft || '–'}>Against men</Num><Num i="armour" n={t.hard || '–'}>Against armour</Num><Num i="plane" n={t.air || '–'}>Against aircraft</Num>
      </dl>
      {own && play.mine ? (
        <div className="orders">
          <button disabled={!E.canSupply(s, u)} onClick={() => play.resupply()}><Icon n="crate" />Resupply</button>
          <button disabled={!p} onClick={() => play.reinforce()}><Icon n="plus" />{p ? `${p.elite ? 'Overstrength' : 'Replacements'} +${p.n} for ${p.cost}` : 'Replacements'}</button>
          {t.truck && <button disabled={!E.canMount(u)} onClick={() => play.mount()}><Icon n="truck" />{u.mounted ? 'Dismount' : 'Load on trucks'}</button>}
          {E.upgrades(s, u).length > 0 && <button onClick={() => play.show('reequip')}><Icon n="swap" />Re-equip</button>}
          {play.undo && <button onClick={() => play.takeBack()}><Icon n="undo" />Undo move</button>}
          <button onClick={() => play.next()}><Icon n="next" />Next unit</button>
        </div>
      ) : <p className="note">{CLASSES[t.cls].note}</p>}
      <button className="close" aria-label="Close" onClick={() => play.select(null)}><Icon n="close" /></button>
    </section>
  );
}
