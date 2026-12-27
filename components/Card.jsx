import { useMemo } from 'react';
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
// How far the panel stands from the left edge: in the middle of the window, unless the unit itself is there. Then it stands beside the unit.
function place(play, u) {
  const st = play.stage, half = 170, mid = st.w / 2, p = st.hexSpot(u.x, u.y), room = st.beside(u.x, u.y);
  if (!p || Math.abs(p[0] - mid) > half + room || Math.abs(p[1] - st.h / 2) > 190 + room) return mid - half; const left = p[0] - room - half * 2, right = p[0] + room;
  return p[0] >= mid && left >= 10 ? left : right + half * 2 < st.w - 56 ? right : Math.max(10, left);
}
// What the panel says about a unit; `still` leaves out what can be pressed.
function About({ play, u, still }) {
  const { s } = play, t = E.T(u), q = (k) => E.stat(u, k), own = u.side === s.human, fixed = E.isAir(u) || t.mc === 'sea', picture = <Portrait play={play} type={u.type} />;
  const led = u.leader && <><Badge leader={u.leader} nat={t.nat} /><span><b>{u.leader.rank} {u.leader.name}</b>{u.leader.skills.map((k) => TRAITS[k].name).join(', ')}</span></>;
  return (
    <>
      {MODELS[u.type] && !still ? <button className="closer" aria-label={`Look closer at the ${t.name}`} title="Look closer" onClick={() => play.show('closer')}>{picture}</button> : picture}
      <div className="who"><h2>{t.name}</h2><p>{u.name || CLASSES[t.cls].name}</p><p className="size">{strengthOf(u.type, scaleOf(s.scn, u.type))}</p><Stars n={E.stars(u)} />{own && s.campaign && <p className="size">{u.lent ? 'Beside your army for this battle' : `Your army${u.wars ? `, ${u.wars} ${u.wars === 1 ? 'battle' : 'battles'} behind it` : ''}`}</p>}</div>
      <div className="life"><b>{u.str}</b><Pips n={u.str} pinned={u.supp || 0} />{u.supp ? <em>{u.supp} pinned</em> : null}</div>
      <dl className="nums">
        <Num i="shell" n={own ? `${u.ammo}/${E.ammoMax(u)}` : '?'}>Ammo</Num><Num i="fuel" n={!t.fuel ? '–' : own ? `${u.fuel}/${E.fuelMax(u)}` : '?'}>Fuel</Num><Num i="spade" n={fixed ? '–' : u.ent}>Dug in</Num><Num i="shield" title={`${q('def')}, in close fighting ${q('close')}`} n={`${q('def')}/${q('close')}`}>Defence</Num>
        <Num i="men" title="Attack against men" n={q('soft') || '–'}>Men</Num><Num i="armour" title="Attack against armour" n={q('hard') || '–'}>Armour</Num><Num i="plane" title="Attack against aircraft" n={q('air') || '–'}>Aircraft</Num><Num i="boot" title="Hexes it can move in a turn" n={q('move') || '–'}>Moves</Num>
      </dl>
      {own && <Growth u={u} />}
      <Fitted u={u} /><Learned u={u} />
      {led && (still ? <div className="led">{led}</div> : <button className="led" onClick={() => { play.met = u; play.show('leader'); }}>{led}</button>)}
      {own && play.mine && t.cls !== 'nav' && !still && <button className="swap" onClick={() => play.show('upgrade')}><Icon n="wrench" />Upgrade</button>}
    </>
  );
}
const Plate = ({ play, u, still, children }) => {
  const x = useMemo(() => (play.roomy ? place(play, u) : 0), [play, play.roomy, u.id]); // it does not move about while it is open
  return <section className={`card steel plate${play.roomy ? ' centre' : ''}${still ? ' still' : ''}`} style={play.roomy ? { left: x } : undefined} aria-label={E.T(u).name}><About play={play} u={u} still={still} />{children}</section>;
};
// The unit panel, in the middle of the window, on a phone at the bottom: opened by a right click, a long press or the I key. The orders are the buttons at the right edge.
export default function Card({ play }) {
  if (!play.panel) return null; const v = play.busy && play.info && play.stage.get(play.info.id)?.u, u = v ? { ...play.info, str: v.str, supp: v.supp } : play.info; if (!u || (play.busy && !v)) return null;
  return <Plate key={u.id} play={play} u={u}><button className="close" aria-label="Close" onClick={() => play.details(null)}><Icon n="close" /></button></Plate>;
}
// The same panel while the mouse rests on a unit. Clicks go through it to the map.
export const Glance = ({ play }) => (play.glance && !play.panel && !play.busy ? <Plate key={play.glance.id} play={play} u={play.glance} still /> : null);
