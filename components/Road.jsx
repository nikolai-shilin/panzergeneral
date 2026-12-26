import { useEffect, useRef } from 'react';
import { CAMPAIGNS, SCENARIOS } from '../lib/game/data';
import { Icon } from './Icon';

const W = 132, H = 74, STEP = 84, DROP = 104; // a stop on the way, how far the next one is to the right, how far down the second row lies
// The way through a campaign. The battles stand in order of time in two rows, so that a line to the next one runs across and a line that
// skips one runs along its row. A victory leads along the full green lines, a defeat along the broken red ones, and a white line does both.
export function Road({ C, id = C?.id, side = C?.side || CAMPAIGNS[id].side || 'A' }) {
  const box = useRef(null), c = CAMPAIGNS[id], list = c.battles, log = Object.fromEntries((C?.log || []).map((q) => [q.scn, q])), now = C && C.phase !== 'over' ? C.battles[C.stage] : null, way = C ? C.battles : [], other = side === 'A' ? 'G' : 'A';
  const at = list.map((_, i) => [i * STEP, (i % 2) * DROP]), wide = (list.length - 1) * STEP + W;
  useEffect(() => { const b = box.current, i = now ? list.indexOf(now) : 0; if (b && i > 0) b.scrollLeft = at[i][0] - (b.clientWidth - W) / 2; }, [now]); // eslint-disable-line
  const lines = list.flatMap((a, i) => [...new Set([...(c.tree[a]?.A || []), ...(c.tree[a]?.G || [])])].map((b) => {
    const j = list.indexOf(b), win = c.tree[a][side].includes(b), loss = c.tree[a][other].includes(b), went = way.some((q, n) => q === a && way[n + 1] === b), flat = i % 2 === j % 2, down = i % 2 === 0, [x, y] = at[i], [u, v] = at[j];
    const d = flat ? (j - i > 2 ? `M${x + W} ${y + H / 2}C${x + W + 30} ${y + H / 2 + (down ? 50 : -50)} ${u - 30} ${v + H / 2 + (down ? 50 : -50)} ${u} ${v + H / 2}` : `M${x + W} ${y + H / 2}H${u}`) : `M${x + W * 0.72} ${down ? y + H : y}L${u + W * 0.28} ${down ? v : v + H}`;
    return { d, went, kind: win && loss ? 'both' : win ? 'win' : 'loss', key: a + b };
  })).sort((a, b) => a.went - b.went);
  return <div className="road" ref={box} tabIndex={0} role="group" aria-label={`The way through the campaign, ${list.length} battles`}><ol style={{ width: wide, height: DROP + H }}>
    <svg width={wide} height={DROP + H} aria-hidden="true">{lines.map((l) => <path key={l.key} d={l.d} className={`${l.kind}${l.went ? ' went' : ''}`} />)}</svg>
    {list.map((b, i) => { const q = log[b]; return <li key={b} style={{ left: at[i][0], top: at[i][1], width: W, height: H, backgroundImage: `url(./art/${b}.jpg)` }} className={q ? (q.won ? 'won' : 'lost') : b === now ? 'now' : C && list.indexOf(b) < list.indexOf(now ?? way.at(-1)) ? 'past' : ''}>
      <b>{SCENARIOS[b].title}</b>{q && <Icon n={q.won ? 'medal' : 'close'} />}<span>{q ? `${q.grade} ${q.won ? 'victory' : 'defeat'}` : b === now ? 'Next' : SCENARIOS[b].date.replace(/^[^A-Z]*(?=[A-Z])/, '')}</span></li>; })}
  </ol></div>;
}
export const RoadKey = () => <p className="roadkey"><i className="win" />after a victory<i className="loss" />after a defeat<i className="both" />after either</p>;
