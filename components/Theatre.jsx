import { useEffect, useMemo, useRef, useState } from 'react';
import { CAMPAIGNS, SCENARIOS } from '../lib/game/data';
import { THEATRES } from '../lib/game/theatres';
import { leads, options, sceneOf } from '../lib/game/campaign';
import { Icon } from './Icon';

const W = 1600, WIDE = 168, TALL = 104, LONG = 138; // the picture's width, and the room a pin needs for itself and its name, on one line or two
// Pins stand on their battlefields, but where these lie close together they move apart, and a thin line leads back to the place.
function pinsOf(t) {
  const at = Object.keys(t.at).map((b) => ({ b, x: t.at[b][0], y: t.at[b][1], ox: t.at[b][0], oy: t.at[b][1] }));
  for (let n = 0; n < 400; n++) {
    let moved = false;
    for (let i = 0; i < at.length; i++) for (let j = i + 1; j < at.length; j++) {
      const p = at[i], q = at[j], dx = q.x - p.x || 0.5, dy = q.y - p.y || 0.5, room = SCENARIOS[(dy > 0 ? p : q).b].title.length > 16 ? LONG : TALL, X = WIDE - Math.abs(dx), Y = room - Math.abs(dy); if (X <= 0 || Y <= 0) continue; moved = true;
      if (X / WIDE < Y / room) { const k = Math.sign(dx) * X * 0.26; p.x -= k; q.x += k; } else { const k = Math.sign(dy) * Y * 0.26; p.y -= k; q.y += k; }
    }
    for (const p of at) { p.x += (p.ox - p.x) * 0.01; p.y += (p.oy - p.y) * 0.01; p.x = Math.max(90, Math.min(W - 90, p.x)); p.y = Math.max(50, Math.min(t.high - 100, p.y)); }
    if (!moved) break;
  }
  return at;
}
const list = (l) => l.map((b) => SCENARIOS[b].title).join(l.length > 2 ? ', ' : ' or ').replace(/, ([^,]*)$/, ' or $1');

// A long campaign has several maps, one after the other: the sheets of an atlas, each for some chapters.
const sheetsOf = (id) => (THEATRES[id] ? [id] : Object.keys(THEATRES).filter((k) => k.replace(/-\d+$/, '') === id));

// The map of a campaign: the real country, a pin on every battlefield, and one line through them in their order. Where else a victory
// (green) or a defeat (broken, red) can lead is drawn only for the battle that is chosen. C is the campaign under way, if there is one.
export function Theatre({ C, id = C?.id, side = C?.side || CAMPAIGNS[id].side || 'A', onChoose, busy, first }) {
  const c = CAMPAIGNS[id], foe = side === 'A' ? 'G' : 'A', box = useRef(null), going = C && C.phase !== 'over', now = going ? sceneOf(C) : null, ways = going ? options(C) : [], way = C ? C.battles : [], log = Object.fromEntries((C?.log || []).map((q) => [q.scn, q]));
  const [see, setSee] = useState(now || first || C?.log.at(-1)?.scn || c.battles[0]), sheets = useMemo(() => sheetsOf(id), [id]), sheet = Math.max(0, sheets.findIndex((k) => THEATRES[k].at[see])), t = THEATRES[sheets[sheet]], pins = useMemo(() => pinsOf(t), [t]), here = c.battles.filter((b) => t.at[b]), at = Object.fromEntries(pins.map((p) => [p.b, p])), last = C?.log.at(-1)?.scn, from = c.battles.indexOf(last);
  useEffect(() => { if (now) setSee(now); }, [now]);
  const moved = useRef(false); // the first time straight there, once the dialog has its size
  useEffect(() => { const f = setTimeout(() => { const b = box.current, p = at[see]; if (b && p) b.scrollTo({ left: p.x / W * b.scrollWidth - b.clientWidth / 2, top: p.y / t.high * b.scrollHeight - b.clientHeight / 2, behavior: moved.current ? 'smooth' : 'instant' }); moved.current = true; }, 60); return () => clearTimeout(f); }, [see]); // eslint-disable-line
  const state = (b) => (log[b] ? (log[b].won ? 'won' : 'lost') : b === now ? 'now' : ways.includes(b) ? 'open' : from >= 0 && c.battles.indexOf(b) < from ? 'past' : 'later');
  const next = (a) => c.battles[c.battles.indexOf(a) + 1], step = (a, b) => !!c.chapters && b === next(a); // the campaigns from before the chapters have no single line
  const lines = here.flatMap((a) => [...new Set([...leads(id, a, 'A'), ...leads(id, a, 'G')])].filter((b) => t.at[b]).map((b) => {
    const wins = leads(id, a, side).includes(b), loses = leads(id, a, foe).includes(b), p = at[a], q = at[b], went = way.some((r, n) => r === a && way[n + 1] === b) && (!!log[b] || b === now), lit = a === see && !went, main = step(a, b); if (!went && !lit && !main) return null;
    const dx = q.x - p.x, dy = q.y - p.y, l = Math.hypot(dx, dy) || 1, bow = wins && loses || !lit ? 0 : Math.max(46, Math.min(120, l * 0.24)) * (wins ? -1 : 1), cx = (p.x + q.x) / 2 - dy / l * bow, cy = (p.y + q.y) / 2 + dx / l * bow, r = 25, u = (x, y, o) => { const d = Math.hypot(x - o.x, y - o.y) || 1; return `${(o.x + (x - o.x) / d * r).toFixed(1)} ${(o.y + (y - o.y) / d * r).toFixed(1)}`; };
    return { key: a + b, d: `M${u(cx, cy, p)}Q${cx.toFixed(1)} ${cy.toFixed(1)} ${u(cx, cy, q)}`, kind: went ? 'went' : lit && !(wins && loses) ? (wins ? 'win' : 'loss') : 'both', lit, old: !went && state(a) === 'past' };
  }).filter(Boolean)).sort((a, b) => (a.kind === 'went') - (b.kind === 'went') || a.lit - b.lit), has = (k) => lines.some((l) => l.kind === k);
  const free = (x, y, w) => y > 16 && y < t.high - 16 && x - w > 8 && x + w < W - 8 && (x - w > W * 0.2 || y < t.high - 70) && pins.every((p) => Math.abs(p.x - x) > 78 + w || p.y - y > 40 || y - p.y > 62), sc = SCENARIOS[see], q = log[see], win = leads(id, see, side), loss = leads(id, see, foe);
  const map = <div className="land" style={{ aspectRatio: `${W} / ${t.high}`, backgroundImage: `url(./theatre/${sheets[sheet]}.${t.pad ? 'webp' : 'jpg'})`, '--wide': W / t.high }}>
    <svg viewBox={`0 0 ${W} ${t.high}`} aria-hidden="true">
      <defs>{['win', 'loss', 'both', 'went'].map((k) => <marker key={k} id={`tip-${k}`} viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4.2" markerHeight="4.2" orient="auto-start-reverse"><path className={k} d="M0 0L10 5L0 10z" /></marker>)}</defs>
      {t.names.filter(([n, x, y, k]) => free(x, y + 8, n.length * (k === 'sea' ? 9 : 15))).map(([n, x, y, k]) => <text key={n} x={x} y={y} className={k}>{n}</text>)}
        {t.towns.filter(([n, x, y]) => free(x + 10 + n.length * 8, y, n.length * 8)).map(([n, x, y, k]) => <g key={n} className={`town t${k}`}><circle cx={x} cy={y} r={k === 1 ? 6 : 4.5} /><text x={x + 11} y={y + 7}>{n}</text></g>)}
      {pins.map((p) => Math.hypot(p.x - p.ox, p.y - p.oy) > 12 && <g key={p.b} className="lead"><path d={`M${p.x} ${p.y}L${p.ox} ${p.oy}`} /><circle cx={p.ox} cy={p.oy} r="6" /></g>)}
      {lines.map((l) => <path key={l.key} d={l.d} className={`way ${l.kind}${l.lit ? ' lit' : ''}${l.old ? ' old' : ''}`} markerEnd={`url(#tip-${l.kind})`} />)}
    </svg>
    {pins.map((p) => { const k = state(p.b), pick = ways.length > 1 && ways.includes(p.b); return <button key={p.b} className={`pin ${k}${p.b === see ? ' on' : ''}`} style={{ left: `${p.x / W * 100}%`, top: `${p.y / t.high * 100}%` }} aria-pressed={p.b === see} disabled={busy} onClick={() => { setSee(p.b); if (pick && p.b !== now) onChoose?.(p.b); }}>
      <i>{k === 'won' ? <Icon n="medal" /> : k === 'lost' ? <Icon n="close" /> : c.battles.indexOf(p.b) + 1}</i><b>{SCENARIOS[p.b].title}</b></button>; })}
    <span className="scale" style={{ width: `${bar(t.km)[1]}%` }}>{bar(t.km)[0]} km</span>
  </div>;
  const span = (k) => { const l = c.chapters.filter((q) => THEATRES[k].at[q.battles[0]]).map((q) => q.season); return l.length > 1 ? `${l[0]} to ${l.at(-1).replace(/^(Spring|Summer|Autumn|Winter)/, (q) => q.toLowerCase())}` : l[0]; }, turn = (n) => setSee(Object.keys(THEATRES[sheets[n]].at)[0]), part = c.chapters?.find((q) => q.battles.includes(see));
  return <div className="theatre">{sheets.length > 1 && <div className="leaf"><button aria-label="Earlier" disabled={!sheet} onClick={() => turn(sheet - 1)}><Icon n="next" /></button><p><b>{span(sheets[sheet])}</b> <small>Map {sheet + 1} of {sheets.length}</small></p><button aria-label="Later" disabled={sheet === sheets.length - 1} onClick={() => turn(sheet + 1)}><Icon n="next" /></button></div>}<div className="lie" ref={box}>{map}</div>
    <p className="roadkey"><i className="both" />on to the next battle{has('win') && <><i className="win" />also after a victory</>}{has('loss') && <><i className="loss" />also after a defeat</>}{has('went') && <><i className="went" />your way</>}</p>
    <div className="site"><img src={`./sheets/${see}-s.webp`} alt="" /><div>{part && <p className="date">{part.season}, {part.name}. {part.goal}</p>}<h3>{sc.title}</h3><p className="date">{sc.date}{q ? `. ${q.grade} ${q.won ? 'victory' : 'defeat'}` : see === now ? '. Your next battle' : ways.includes(see) ? '. You can go here next' : ''}</p><p>{sc.lead}</p>
      {win.length ? <p className="then">{String(win) === String(loss) ? <>Leads to {list(win)}.</> : <><i className="win" />A victory leads to {list(win)}. <i className="loss" />A defeat leads to {list(loss)}.</>}</p> : <p className="then">The last battle of the campaign.</p>}</div></div></div>;
}
// a round number of kilometres about a seventh of the picture wide, and its width in percent
const bar = (km) => { const n = [5, 10, 20, 25, 50, 100, 200, 250, 500, 1000].filter((k) => k / km < W * 0.17).at(-1); return [n, n / km / W * 100]; };
