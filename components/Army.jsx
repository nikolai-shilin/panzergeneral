import { useState } from 'react';
import { CAMPAIGNS, CLASSES, SCENARIOS, TYPES, chapterOf, flagOf, nationOf } from '../lib/game/data';
import { ARMS, STARS, TRAITS, armOf, starsAt } from '../lib/game/skills';
import * as K from '../lib/game/campaign';
import { strengthOf } from '../lib/play/mapsigns';
import { Portrait } from './Card';
import { Badge, Leader, Learned, Lessons, Stars } from './Skills';
import { Theatre } from './Theatre';
import { Level } from './Level';
import { levelOf } from '../lib/game/levels';
import { Fitted, Workshop } from './Workshop';
import { Icon, Pips, Sign } from './Icon';

const T = (u) => TYPES[u.type], many = (n, one, more = one + 's') => `${n} ${n === 1 ? one : more}`;
const Step = ({ exp }) => { const n = starsAt(exp), from = n ? STARS[n - 1] : 0, to = STARS[n]; return <span className="exp" title={to ? `${exp} of ${to} experience for the next star` : `${exp} experience`}><i style={{ width: `${to ? (exp - from) / (to - from) * 100 : 100}%` }} /></span>; };

const rest = (id, b) => { const n = K.ahead(id, b); return n ? `Up to ${many(n, 'more battle')} after it` : 'The last battle of the campaign'; };
// what the army was ordered to do in the chapter it is in, and how far it has got
const Chapter = ({ C, scn }) => { const n = chapterOf(C.id, scn); if (n < 0) return null; const c = CAMPAIGNS[C.id].chapters[n], g = K.goal(C, n); return <div className="orders"><p><b>{c.season}</b><span>{c.name}</span></p><p>{c.goal}</p><p className="when">{g.reached ? 'Objective reached.' : `Win ${g.need} of ${many(c.battles.length, 'battle')} to reach the objective.`} {g.won > 0 && !g.reached ? `${g.won} won so far.` : ''}</p></div>; };
// Between two battles: replacements, skills, leaders, new units
export function Army({ play }) {
  const C = play.camp, [cid, setCid] = useState(null), [buying, setBuying] = useState(null), scn = K.sceneOf(C), sc = SCENARIOS[scn], nat = sc.nation[C.side], u = C.core.find((q) => q.cid === cid), order = (f) => play.army(f);
  const ways = K.options(C), learners = C.core.filter((q) => K.lessons(q).length), short = C.core.filter((q) => q.str < 10), pairs = C.officers.map((o) => ({ o, fit: C.core.filter((q) => !q.leader && armOf(T(q).cls) === o.arm) }));
  const need = short.reduce((a, q) => a + (10 - q.str) * Math.max(1, Math.ceil(T(q).cost / 14)), 0);
  const Shop = ({ items, pick }) => <div className="shop">{items.map(({ id, cost }) => <button key={id} disabled={cost > C.bank} onClick={() => pick(id)}><Portrait play={play} type={id} /><b><Sign type={id} />{TYPES[id].name}</b><span>{CLASSES[TYPES[id].cls].name}</span><em><Icon n="crate" />{cost}</em></button>)}</div>;
  if (buying === 'new') return <><h2>New units</h2><p>You have {C.bank} supply. New units begin without experience and stay with your army.{C.core.length >= K.CORE_LIMIT ? ' Your army is as large as you can command.' : ''}</p><Shop items={C.core.length >= K.CORE_LIMIT ? [] : K.poolOf(C).map((id) => ({ id, cost: TYPES[id].cost }))} pick={(id) => { const n = order((k, c) => k.recruit(c, id)); setBuying(null); if (n) setCid(n.cid); }} /><div className="row"><button className="go" onClick={() => setBuying(null)}>Back to the army</button></div></>;
  if (buying === 'swap' && u) return <Workshop play={play} u={u} have={C.bank} types={K.swaps(C, u)} extras={K.fits(u)} onType={(id) => order((k, c) => k.swap(c, u, id))} onExtra={(id) => order((k, c) => k.fitOut(c, u, id))} back={() => setBuying(null)} />;
  const plain = u && K.fillPlan(C, u), fine = u && K.fillPlan(C, u, true);
  return <>
    <h2>{CAMPAIGNS[C.id].title}</h2><Chapter C={C} scn={scn} /><Theatre C={C} busy={play.loading} onChoose={(b) => play.choose(b)} />
    {ways.length > 1 ? <><h3>Where next?</h3><p>{C.log.at(-1).won ? 'The victory' : 'The defeat'} at {SCENARIOS[C.log.at(-1).scn].title} leaves you a choice. Pick a place on the map or here.</p>
      <div className="ways" role="radiogroup" aria-label="Where next?">{ways.map((b) => { const q = SCENARIOS[b]; return <button key={b} role="radio" aria-checked={b === scn} disabled={play.loading} onClick={() => b !== scn && play.choose(b)}><img src={`./sheets/${b}-s.webp`} alt="" /><b>{q.title}</b><span>{q.date}</span><span><Icon n={q.attacker === C.side ? 'target' : 'shield'} />{q.attacker === C.side ? 'You attack' : 'You defend'}, {q.turns} turns</span><em>{q.lead}</em>{chapterOf(C.id, b) !== chapterOf(C.id, C.log.at(-1).scn) && <span>Opens {CAMPAIGNS[C.id].chapters[chapterOf(C.id, b)].season}</span>}<small>{rest(C.id, b)}</small></button>; })}</div></>
      : <p>Next: <b>{sc.title}</b>, {sc.date}. {sc.lead} The {nationOf(scn, C.side).name} {sc.attacker === C.side ? 'attack' : 'defend'}.</p>}
    <div className="bank"><p><Icon n="crate" /><b>{C.bank}</b> supply</p><p><Icon n="armour" /><b>{C.core.length}</b>{C.core.length > K.CORE_LIMIT ? " units" : ` of ${K.CORE_LIMIT} units`}</p>
      {short.length > 0 && <button disabled={C.bank < 5} onClick={() => order((k, c) => { for (const q of [...short].sort((a, b) => b.exp - a.exp)) k.fill(c, q); })}>Fill every unit with recruits, {Math.min(need, C.bank)}</button>}
      {learners.length > 0 && <button onClick={() => order((k, c) => k.teachAll(c))}><Icon n="star" />Choose skills for me</button>}
      <button onClick={() => setBuying('new')}><Icon n="plus" />New unit</button></div>
    {(learners.length > 0 || pairs.length > 0) && <p className="todo">{[learners.length > 0 && `${many(learners.length, 'unit has', 'units have')} a skill to choose`, pairs.length > 0 && `${many(pairs.length, 'officer is', 'officers are')} waiting for a command`].filter(Boolean).join('. ')}.</p>}
    <div className="army">
      <ul className="roll">{C.core.map((q) => <li key={q.cid}><button aria-pressed={q === u} onClick={() => setCid(q === u ? null : q.cid)}>
        <Portrait play={play} type={q.type} /><span className="what"><b><Sign type={q.type} />{T(q).name}</b><small>{q.name || 'New unit'}</small><Stars n={starsAt(q.exp)} /><Step exp={q.exp} />{q.fit?.length > 0 && <small className="up"><Icon n="wrench" />{many(q.fit.length, 'upgrade')}</small>}</span>
        <span className="side"><b className={q.str < 6 ? 'weak' : ''}>{q.str}<Pips n={q.str} /></b>{q.leader && <Badge leader={q.leader} nat={nat} />}{K.lessons(q).length > 0 && <em>Skill</em>}</span></button>
        {q === u && <div className="detail">
          <p>{strengthOf(u.type)}. {many(u.wars || 0, 'battle')}, {many(u.kills, 'unit')} destroyed, {u.exp} experience{starsAt(u.exp) < STARS.length ? `, next star at ${STARS[starsAt(u.exp)]}` : ''}</p><Step exp={u.exp} /><Fitted u={u} /><Learned u={u} />
          {u.leader && <Leader leader={u.leader} nat={nat} />}
          {K.lessons(u).length > 0 && <><h3>Choose a skill</h3><Lessons u={u} list={K.lessons(u)} pick={(k) => order((q2, c) => q2.teach(c, u, k))} /></>}
          <div className="row">
            {u.str < 10 && <button disabled={!plain} onClick={() => order((k, c) => k.fill(c, u))}>{plain ? `Recruits +${plain.n} for ${plain.cost}, experience falls to ${plain.exp}` : 'Recruits: not enough supply'}</button>}
            {u.str < 10 && u.exp > 0 && fine && <button onClick={() => order((k, c) => k.fill(c, u, true))}>Trained men +{fine.n} for {fine.cost}, experience stays</button>}
            <button onClick={() => setBuying('swap')}><Icon n="wrench" />Upgrade</button>
            {K.candidates(C, u).map((o) => <button key={o.name} onClick={() => order((k, c) => k.assign(c, u, o))}>Give the command to {o.name}: {o.skills.map((t) => TRAITS[t].name.toLowerCase()).join(', ')}</button>)}
            {u.leader && <button onClick={() => order((k, c) => k.relieve(c, u))}>Free {u.leader.name} for another unit</button>}
            {C.core.length > 1 && <button onClick={() => { order((k, c) => k.dismiss(c, u)); setCid(null); }}>Disband</button>}
          </div></div>}
      </li>)}</ul>
      {C.officers.length > 0 && <div className="pool"><h3>Officers without a command</h3>{C.officers.map((o) => <div key={o.name}><Leader leader={o} nat={nat} /><p className="when">Leads {ARMS[o.arm].name.toLowerCase()} units. Choose one above to hand over the command.</p></div>)}</div>}
    </div>
    <h3>Difficulty of the next battle</h3><Level now={levelOf(C)} pick={(k) => order((q, c) => { c.level = k; })} />
    <div className="row foot"><button className="go" disabled={play.loading} onClick={() => play.march()}>{play.loading ? 'Loading the map' : `Begin ${sc.title}`}</button><button onClick={() => play.showTitle(scn)}>Leave to the title</button></div></>;
}

// the head of the orders and of a result: whose they are, which battle, and how it ended
export const Heading = ({ flag, title, date, grade, won }) => <header className="heading"><img src={flag} alt="" /><div><h2>{title}</h2><p>{date}</p></div>{grade && <p className={`verdict ${won ? 'won' : 'lost'}`}><b>{grade}</b>{won ? 'Victory' : 'Defeat'}</p>}</header>;

// After a battle: what it did to each unit
export function Debrief({ play }) {
  const C = play.camp, r = C.report, sc = SCENARIOS[r.scn], nat = sc.nation[C.side], find = (cid) => C.core.find((u) => u.cid === cid), over = C.phase === 'over', next = K.options(C), list = r.units.filter((q) => find(q.cid)).sort((a, b) => b.gain - a.gain), led = r.leaders.map(find).filter((u) => u?.leader);
  const line = (q) => `${TYPES[q.type].name}${q.name ? `, ${q.name}` : ''}${q.leader ? `. ${q.leader} ${q.alive ? 'got out' : 'was killed'}` : ''}`;
  return <><Heading flag={flagOf(r.scn, C.side)} title={sc.title} date={sc.date} won={r.won} grade={r.grade} /><p>{sc.after}</p>
    {r.goal !== undefined && <div className="orders"><p><b>Objective reached</b><span>{CAMPAIGNS[C.id].chapters[r.goal].season}</span></p><p>{CAMPAIGNS[C.id].chapters[r.goal].goal}</p><p className="when">{K.GOAL_SUPPLY} more supply for the army.</p></div>}
    {led.length > 0 && <><h3>{led.length > 1 ? 'New leaders' : 'A new leader'}</h3>{led.map((u) => <div key={u.cid}><Leader leader={u.leader} nat={nat} /><p className="when">Commands the {T(u).name}{u.name ? `, ${u.name}` : ''}.</p></div>)}</>}
    {r.units.some((q) => q.joined) && <><h3>New in your army</h3><p>These units fought beside you and stay for the campaign.</p><ul className="plain">{r.units.filter((q) => q.joined && find(q.cid)).map((q) => { const u = find(q.cid); return <li key={q.cid}>{T(u).name}{u.name ? `, ${u.name}` : ''}</li>; })}</ul></>}
    <h3>Experience</h3><p>Every unit gains {r.bonus} for the result, and more for what it did itself.</p>
    <ul className="gains">{list.map((q) => { const u = find(q.cid); return <li key={q.cid}><span><b>{T(u).name}</b> <small>{u.name || (q.fresh ? 'joined in this battle' : '')}</small></span><Stars n={q.to} /><span className="gain">{q.gain < 0 ? '−' : '+'}{Math.abs(q.gain)}{q.to > q.from && !q.fresh ? <em> new star</em> : ''}</span></li>; })}</ul>
    {r.back.length > 0 && <><h3>Broken, but still with you</h3><p>What is left of them came back at strength 3.</p><ul className="plain">{r.back.map((q) => <li key={q.cid}>{line(q)}</li>)}</ul></>}
    {r.lost.length > 0 && <><h3>Lost</h3><ul className="plain">{r.lost.map((q, i) => <li key={i}>{line(q)}</li>)}</ul></>}
    <p>Supply for the army: {r.supply} for the result and {r.kept} left over from the battle.</p>
    {!over && next.length > 0 && <p><b>{r.won ? 'The victory' : 'The defeat'} opens the way to {next.map((b) => SCENARIOS[b].title).join(' or ')}.</b>{next.length > 1 ? ' You choose.' : ''}</p>}
    <div className="row"><button className="go" onClick={() => play.show(over ? 'epilogue' : 'army')}>{over ? 'How the campaign ended' : 'See to the army'}</button>{C.again && <button onClick={() => play.again()}>Fight this battle again</button>}<button onClick={() => play.show(null)}>Look at the map</button></div></>;
}

export function Epilogue({ play }) {
  const C = play.camp, c = CAMPAIGNS[C.id], end = K.ending(C), best = [...C.core].sort((a, b) => b.kills - a.kills || b.exp - a.exp)[0], nat = c.nation[C.side], sum = (k) => C.log.reduce((a, q) => a + q[k], 0);
  return <><h2><Icon n={end === 2 ? 'close' : 'medal'} />{['A triumph', 'The campaign is over', 'The campaign is lost'][end]}</h2><Theatre C={C} /><p>{c.epilogue[C.side][end]}</p><p>Your army destroyed {many(sum('destroyed'), 'unit')} and lost {many(sum('lost'), 'unit')} for good.{best?.kills ? ` Its best was the ${T(best).name}${best.name ? ` of the ${best.name}` : ''}, with ${best.kills} destroyed and ${many(starsAt(best.exp), 'star')}.` : ''}</p>
    {best?.leader && <Leader leader={best.leader} nat={nat} />}
    {K.entered(C).length > 0 && <ul className="plain">{K.entered(C).map((c) => <li key={c.n}><b>{c.season}</b>: {c.goal} {c.reached ? 'Reached.' : 'Not reached.'}</li>)}</ul>}<div className="row"><button className="go" onClick={() => play.leave()}>Back to the title</button>{C.again && <button onClick={() => play.again()}>Fight the last battle again</button>}</div></>;
}
