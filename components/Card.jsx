import { CLASSES } from '../lib/game/data';
import { TRAITS } from '../lib/game/skills';
import { Badge, Learned, Stars } from './Skills';
import * as E from '../lib/game/engine';
import { MODELS } from '../lib/three/models';

export function Portrait({ play, type }) { const src = play.stage.portrait(type); return src ? <img className="portrait" src={src} alt="" width="300" height="176" /> : null; }
const Num = ({ n, children }) => <div><dt>{children}</dt><dd>{n}</dd></div>;
export default function Card({ play }) {
  const v = play.busy && play.info && play.stage.get(play.info.id)?.u, u = v ? { ...play.info, str: v.str, supp: v.supp } : play.info; if (!u || (play.busy && !v)) return null; const { s } = play, t = E.T(u), own = u.side === s.human, st = E.stars(u), p = own && E.reinforcePlan(s, u), afloat = t.mc === 'sea';
  return (
    <section className="card" aria-label={t.name}>
      {MODELS[u.type] ? <button className="closer" aria-label={`Look closer at the ${t.name}`} onClick={() => play.show('closer')}><Portrait play={play} type={u.type} /><span>Look closer</span></button> : <Portrait play={play} type={u.type} />}
      <div className="who"><h2>{t.name}</h2><p>{u.name ? `${u.name}, ` : ''}{u.name ? CLASSES[t.cls].name.toLowerCase() : CLASSES[t.cls].name}{E.isAir(u) ? '' : `, ${E.terrainAt(s, u.x, u.y).name.toLowerCase()}`}{own && u.lent ? ', on loan for this battle' : ''}</p>
        <div className="merit"><Stars n={st} /><Learned u={u} />{own && play.mine && E.points(u) > 0 && <button className="go" onClick={() => play.show('skill')}>Choose a skill</button>}</div>
        {u.leader && <button className="led" onClick={() => { play.met = u; play.show('leader'); }}><Badge leader={u.leader} nat={t.nat} /><span><b>{u.leader.rank} {u.leader.name}</b>{u.leader.skills.map((k) => TRAITS[k].name).join(', ')}</span></button>}</div>
      <dl className="nums">
        <Num n={u.str + (u.supp ? ` (${u.supp} pinned)` : '')}>Strength</Num><Num n={E.isAir(u) || afloat ? '–' : u.ent}>Dug in</Num><Num n={own ? `${u.ammo}/${E.ammoMax(u)}` : '?'}>Ammo</Num><Num n={!t.fuel ? '–' : own ? `${u.fuel}/${t.fuel}` : '?'}>Fuel</Num>
        <Num n={t.soft || '–'}>Against men</Num><Num n={t.hard || '–'}>Against armour</Num><Num n={t.air || '–'}>Against aircraft</Num><Num n={`${t.def}, close ${t.close}`}>Defence</Num>
      </dl>
      {own && play.mine ? (
        <div className="orders">
          <button disabled={!E.canSupply(s, u)} onClick={() => play.resupply()}>Resupply</button>
          <button disabled={!p} onClick={() => play.reinforce()}>{p ? `${p.elite ? 'Overstrength' : 'Replacements'} +${p.n} for ${p.cost}` : 'Replacements'}</button>
          {t.truck && <button disabled={!E.canMount(u)} onClick={() => play.mount()}>{u.mounted ? 'Dismount' : 'Load on trucks'}</button>}
          {E.upgrades(s, u).length > 0 && <button onClick={() => play.show('reequip')}>Re-equip</button>}
          {play.undo && <button onClick={() => play.takeBack()}>Undo move</button>}
          <button onClick={() => play.next()}>Next unit</button>
        </div>
      ) : <p className="note">{CLASSES[t.cls].note}</p>}
      <button className="close" aria-label="Close" onClick={() => play.select(null)}>×</button>
    </section>
  );
}
