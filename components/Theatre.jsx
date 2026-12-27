import { useEffect, useMemo, useRef, useState } from 'react';
import { CAMPAIGNS, SCENARIOS } from '../lib/game/data';
import { THEATRES } from '../lib/game/theatres';
import { leads, options, sceneOf } from '../lib/game/campaign';
import { Icon } from './Icon';

const W = 1600, WIDE = 168, TALL = 104; // the picture's width, and the room a pin needs for itself and its name
// Pins stand on their battlefields, but where these lie close together they move apart, and a thin line leads back to the place.
function pinsOf(id) {
  const t = THEATRES[id], at = CAMPAIGNS[id].battles.map((b) => ({ b, x: t.at[b][0], y: t.at[b][1], ox: t.at[b][0], oy: t.at[b][1] }));
  for (let n = 0; n < 400; n++) {
    let moved = false;
    for (let i = 0; i < at.length; i++) for (let j = i + 1; j < at.length; j++) {
      const p = at[i], q = at[j], dx = q.x - p.x || 0.5, dy = q.y - p.y || 0.5, X = WIDE - Math.abs(dx), Y = TALL - Math.abs(dy); if (X <= 0 || Y <= 0) continue; moved = true;
      if (X / WIDE < Y / TALL) { const k = Math.sign(dx) * X * 0.26; p.x -= k; q.x += k; } else { const k = Math.sign(dy) * Y * 0.26; p.y -= k; q.y += k; }
    }
    for (const p of at) { p.x += (p.ox - p.x) * 0.01; p.y += (p.oy - p.y) * 0.01; p.x = Math.max(90, Math.min(W - 90, p.x)); p.y = Math.max(50, Math.min(t.high - 100, p.y)); }
    if (!moved) break;
  }
  return at;
}
const list = (l) => l.map((b) => SCENARIOS[b].title).join(l.length > 2 ? ', ' : ' or ').replace(/, ([^,]*)$/, ' or $1');

// The map of a campaign: the real country, a pin on every battlefield, and the ways between them. A victory leads along the green
// lines, a defeat along the broken red ones, and a white line follows either. C is the campaign under way, if there is one.
export function Theatre({ C, id = C?.id, side = C?.side || CAMPAIGNS[id].side || 'A', onChoose, busy, mini }) {
  const c = CAMPAIGNS[id], t = THEATRES[id], foe = side === 'A' ? 'G' : 'A', box = useRef(null), going = C && C.phase !== 'over', now = going ? sceneOf(C) : null, ways = going ? options(C) : [], way = C ? C.battles : [], log = Object.fromEntries((C?.log || []).map((q) => [q.scn, q]));
  const [see, setSee] = useState(now || c.battles[0]), pins = useMemo(() => pinsOf(id), [id]), at = Object.fromEntries(pins.map((p) => [p.b, p])), last = C?.log.at(-1)?.scn, from = c.battles.indexOf(last);
  useEffect(() => { if (now) setSee(now); }, [now]);
  const moved = useRef(false); // the first time straight there, once the dialog has its size
  useEffect(() => { const f = setTimeout(() => { const b = box.current, p = at[see]; if (b && p) b.scrollTo({ left: p.x / W * b.scrollWidth - b.clientWidth / 2, top: p.y / t.high * b.scrollHeight - b.clientHeight / 2, behavior: moved.current ? 'smooth' : 'instant' }); moved.current = true; }, 60); return () => clearTimeout(f); }, [see]); // eslint-disable-line
  const state = (b) => (log[b] ? (log[b].won ? 'won' : 'lost') : b === now ? 'now' : ways.includes(b) ? 'open' : from >= 0 && c.battles.indexOf(b) < from ? 'past' : 'later');
  const lines = c.battles.flatMap((a) => [...new Set([...leads(id, a, 'A'), ...leads(id, a, 'G')])].map((b) => {
    const win = leads(id, a, side).includes(b), loss = leads(id, a, foe).includes(b), p = at[a], q = at[b], went = way.some((r, n) => r === a && way[n + 1] === b), dx = q.x - p.x, dy = q.y - p.y, l = Math.hypot(dx, dy) || 1, bow = Math.min(60, l * 0.16) * (win && loss ? 0 : win ? -1 : 1);
    const cx = (p.x + q.x) / 2 - dy / l * bow, cy = (p.y + q.y) / 2 + dx / l * bow, r = 34, u = (x, y, o) => { const d = Math.hypot(x - o.x, y - o.y) || 1; return `${(o.x + (x - o.x) / d * r).toFixed(1)} ${(o.y + (y - o.y) / d * r).toFixed(1)}`; };
    return { key: a + b, d: `M${u(cx, cy, p)}Q${cx.toFixed(1)} ${cy.toFixed(1)} ${u(cx, cy, q)}`, kind: win && loss ? 'both' : win ? 'win' : 'loss', went, lit: a === see || (a === last && ways.includes(b)), old: !went && state(a) === 'past' };
  })).sort((a, b) => a.went - b.went || a.lit - b.lit);
  const free = (x, y, w) => pins.every((p) => Math.abs(p.x - x) > 78 + w || p.y - y > 40 || y - p.y > 62), sc = SCENARIOS[see], q = log[see], win = leads(id, see, side), loss = leads(id, see, foe);
  const map = <div className="land" style={{ aspectRatio: `${W} / ${t.high}`, backgroundImage: `url(./theatre/${id}.jpg)`, '--wide': W / t.high }}>
    <svg viewBox={`0 0 ${W} ${t.high}`} aria-hidden="true">
      <defs>{['win', 'loss', 'both', 'went'].map((k) => <marker key={k} id={`tip-${k}`} viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4.2" markerHeight="4.2" orient="auto-start-reverse"><path className={k} d="M0 0L10 5L0 10z" /></marker>)}</defs>
      {!mini && <>{t.names.filter(([n, x, y]) => free(x, y + 8, n.length * 12)).map(([n, x, y, k]) => <text key={n} x={x} y={y} className={k}>{n}</text>)}
        {t.towns.filter(([n, x, y]) => free(x + 10 + n.length * 8, y, n.length * 8)).map(([n, x, y, k]) => <g key={n} className={`town t${k}`}><circle cx={x} cy={y} r={k === 1 ? 6 : 4.5} /><text x={x + 11} y={y + 7}>{n}</text></g>)}</>}
      {pins.map((p) => Math.hypot(p.x - p.ox, p.y - p.oy) > 12 && <g key={p.b} className="lead"><path d={`M${p.x} ${p.y}L${p.ox} ${p.oy}`} /><circle cx={p.ox} cy={p.oy} r="6" /></g>)}
      {lines.map((l) => <path key={l.key} d={l.d} className={`way ${l.kind}${l.went ? ' went' : ''}${l.lit && !mini ? ' lit' : ''}${l.old ? ' old' : ''}`} markerEnd={mini ? undefined : `url(#tip-${l.went ? 'went' : l.kind})`} />)}
      {mini && pins.map((p) => <circle key={p.b} className={`dot ${state(p.b)}`} cx={p.x} cy={p.y} r="24" />)}
    </svg>
    {!mini && pins.map((p, i) => { const k = state(p.b), pick = ways.length > 1 && ways.includes(p.b); return <button key={p.b} className={`pin ${k}${p.b === see ? ' on' : ''}`} style={{ left: `${p.x / W * 100}%`, top: `${p.y / t.high * 100}%` }} aria-pressed={p.b === see} disabled={busy} onClick={() => { setSee(p.b); if (pick && p.b !== now) onChoose?.(p.b); }}>
      <i>{k === 'won' ? <Icon n="medal" /> : k === 'lost' ? <Icon n="close" /> : i + 1}</i><b>{SCENARIOS[p.b].title}</b></button>; })}
    {!mini && <span className="scale" style={{ width: `${bar(t.km)[1]}%` }}>{bar(t.km)[0]} km</span>}
  </div>;
  if (mini) return map;
  return <div className="theatre"><div className="lie" ref={box}>{map}</div>
    <p className="roadkey"><i className="win" />after a victory<i className="loss" />after a defeat<i className="both" />after either{C?.log.length > 0 && <><i className="went" />your way</>}</p>
    <div className="site"><img src={`./art/${see}.jpg`} alt="" width="640" height="360" /><div><h3>{sc.title}</h3><p className="date">{sc.date}{q ? `. ${q.grade} ${q.won ? 'victory' : 'defeat'}` : see === now ? '. Your next battle' : ways.includes(see) ? '. You can go here next' : ''}</p><p>{sc.lead}</p>
      {win.length ? <p className="then">{String(win) === String(loss) ? <>Leads to {list(win)}.</> : <><i className="win" />A victory leads to {list(win)}. <i className="loss" />A defeat leads to {list(loss)}.</>}</p> : <p className="then">The last battle of the campaign.</p>}</div></div></div>;
}
// a round number of kilometres about a seventh of the picture wide, and its width in percent
const bar = (km) => { const n = [5, 10, 20, 25, 50, 100, 200, 250, 500, 1000].filter((k) => k / km < W * 0.17).at(-1); return [n, n / km / W * 100]; };
