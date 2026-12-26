import { CLASSES } from '../lib/game/data';
import { TRAITS } from '../lib/game/skills';
import { Badge, Learned, Stars } from './Skills';
import { Icon, Pips } from './Icon';
import * as E from '../lib/game/engine';
import { MODELS } from '../lib/three/models';
import { STARS, starsAt } from '../lib/game/skills';
import { scaleOf, strengthOf } from '../lib/play/mapsigns';
import { Fitted } from './Workshop';

export function Portrait({ play, type }) { const src = play.stage.portrait(type); return src ? <img className="portrait" src={src} alt="" width="300" height="176" /> : null; }
const Num = ({ i, n, title, children }) => <div title={title}><Icon n={i} /><dd>{n}</dd><dt>{children}</dt></div>;
// how far it is to the next star
export const Growth = ({ u }) => { const n = starsAt(u.exp), from = n ? STARS[n - 1] : 0, to = STARS[n]; return <div className="growth"><span className="exp"><i style={{ width: `${to ? (u.exp - from) / (to - from) * 100 : 100}%` }} /></span><small>{to ? `${u.exp} of ${to} experience` : `${u.exp} experience, as good as they get`}</small></div>; };
// The unit panel, small, in the corner: opened by a right click, a long press or the I key. The orders are the buttons at the right edge.
export default function Card({ play }) {
  if (!play.panel) return null; const v = play.busy && play.info && play.stage.get(play.info.id)?.u, u = v ? { ...play.info, str: v.str, supp: v.supp } : play.info; if (!u || (play.busy && !v)) return null; const { s } = play, t = E.T(u), q = (k) => E.stat(u, k), own = u.side === s.human, still = E.isAir(u) || t.mc === 'sea';
  return (
    <section className={`card ${t.nat}`} aria-label={t.name}>
      {MODELS[u.type] ? <button className="closer" aria-label={`Look closer at the ${t.name}`} title="Look closer" onClick={() => play.show('closer')}><Portrait play={play} type={u.type} /></button> : <Portrait play={play} type={u.type} />}
      <div className="who"><h2>{t.name}</h2><p>{u.name || CLASSES[t.cls].name}</p><p className="size">{strengthOf(u.type, scaleOf(s.scn, u.type))}</p><Stars n={E.stars(u)} />{own && s.campaign && <p className="size">{u.lent ? 'Beside your army for this battle' : `Your army${u.wars ? `, ${u.wars} ${u.wars === 1 ? 'battle' : 'battles'} behind it` : ''}`}</p>}</div>
      <div className="life"><b>{u.str}</b><Pips n={u.str} pinned={u.supp || 0} />{u.supp ? <em>{u.supp} pinned</em> : null}</div>
      <dl className="nums">
        <Num i="shell" n={own ? `${u.ammo}/${E.ammoMax(u)}` : '?'}>Ammo</Num><Num i="fuel" n={!t.fuel ? '–' : own ? `${u.fuel}/${E.fuelMax(u)}` : '?'}>Fuel</Num><Num i="spade" n={still ? '–' : u.ent}>Dug in</Num><Num i="shield" title={`${q('def')}, in close fighting ${q('close')}`} n={`${q('def')}/${q('close')}`}>Defence</Num>
        <Num i="men" title="Attack against men" n={q('soft') || '–'}>Men</Num><Num i="armour" title="Attack against armour" n={q('hard') || '–'}>Armour</Num><Num i="plane" title="Attack against aircraft" n={q('air') || '–'}>Aircraft</Num><Num i="boot" title="Hexes it can move in a turn" n={q('move') || '–'}>Moves</Num>
      </dl>
      {own && <Growth u={u} />}
      <Fitted u={u} /><Learned u={u} />
      {u.leader && <button className="led" onClick={() => { play.met = u; play.show('leader'); }}><Badge leader={u.leader} nat={t.nat} /><span><b>{u.leader.rank} {u.leader.name}</b>{u.leader.skills.map((k) => TRAITS[k].name).join(', ')}</span></button>}
      {own && play.mine && t.cls !== 'nav' && <button className="swap" onClick={() => play.show('upgrade')}><Icon n="wrench" />Upgrade</button>}
      <button className="close" aria-label="Close" onClick={() => play.details(null)}><Icon n="close" /></button>
    </section>
  );
}
