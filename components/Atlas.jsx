import { useEffect, useMemo, useRef, useState } from 'react';
import { layout, small } from '../lib/play/atlas';

const Screws = () => [35, -20, 80, 10].map((r, i) => <i key={r} className={`screw s${i}`} style={{ '--turn': `${r}deg` }} />);
const Sign = ({ x, y, w, h, text, year, on, u }) => <g className={`sign2${on ? ' on' : ''}`}><rect x={x - w / 2} y={y - h / 2} width={w} height={h} rx={2 * u} strokeWidth={u} /><text x={x} y={y + 4.8 * u} fontSize={14 * u} textAnchor="middle">{text}{year && <tspan> {year}</tspan>}</text></g>;
const degrees = (v, [plus, minus]) => `${Math.abs(v)}°${v > 0 ? plus : v < 0 ? minus : ''}`;

// A map of the menu in a steel frame with the degrees along its edge. `show` says what is on it, see layout() in lib/play/atlas.js.
// onTap gets the place on the map, the size of a pixel there, and the number of the chapter that was hit, if it was one.
export function Atlas({ map, label, show, onTap, children }) {
  const box = useRef(null), [size, setSize] = useState(null), key = JSON.stringify(show);
  useEffect(() => { const e = box.current, see = () => e.clientWidth && setSize([e.clientWidth, e.clientHeight]), o = new ResizeObserver(see); o.observe(e); see(); return () => o.disconnect(); }, []);
  const q = useMemo(() => size && layout(map, ...size, show), [map, size, key]), u = q?.u; // eslint-disable-line react-hooks/exhaustive-deps
  const tap = (e) => { const r = box.current.getBoundingClientRect(); onTap?.([q.R[0] + (e.clientX - r.left) * u, q.R[1] + (e.clientY - r.top) * u], u, e.target.closest('[data-chapter]')?.dataset.chapter); };
  return <div className="frame steel plate"><Screws />{q && <>{q.lons.map(({ v, x }) => <span key={v} className="lon" style={{ '--at': `${(x - q.R[0]) / u}px` }}>{degrees(v, 'EW')}</span>)}{q.lats.map(({ v, y }) => <span key={v} className="lat" style={{ '--at': `${(y - q.R[1]) / u}px` }}>{degrees(v, 'NS')}</span>)}</>}
    <div className="chart" ref={box}>{q && <svg viewBox={q.R.join(' ')} role="img" aria-label={label} onClick={tap}>
      <image href={`./atlas/${map}.webp`} width="1600" height={q.high} preserveAspectRatio="none" />
      <path className="net" strokeWidth={0.7 * u} d={q.lons.map(({ x }) => `M${x} 0V${q.high}`).join('') + q.lats.map(({ y }) => `M0 ${y}H1600`).join('')} />
      {q.names.map((t) => <text key={t.n} className={t.kind} x={t.x} y={t.y + 5 * u} fontSize={t.px * u} strokeWidth={3 * u} textAnchor="middle">{t.n}</text>)}
      {q.others?.map((o) => <path key={o.id} className="other" d={o.d} strokeWidth={2.2 * u} />)}
      {q.dots?.map(([x, y], i) => <circle key={i} className="every" cx={x} cy={y} r={1.9 * u} />)}
      {q.towns.map((t) => <g key={t.n} className="town2"><circle cx={t.x} cy={t.y} r={2.4 * u} /><text x={t.x + 6 * u} y={t.y + 4 * u} fontSize={12.5 * u} strokeWidth={3 * u}>{t.n}</text></g>)}
      {q.d && <><path className="edge" d={q.d} strokeWidth={8 * u} /><path className="road" d={q.d} strokeWidth={4.5 * u} /></>}
      {q.battles?.map(([b, x, y, on]) => <circle key={b} className={on ? 'spot on' : 'spot'} cx={x} cy={y} r={(on ? 5 : 3.6) * u} strokeWidth={1.2 * u} />)}
      {q.leads.map((l) => <path key={l.join()} className="string" d={`M${l[0]} ${l[1]}L${l[2]} ${l[3]}`} strokeWidth={1.4 * u} />)}
      {q.from && <><circle className="spot on" cx={q.to[0]} cy={q.to[1]} r={7 * u} strokeWidth={1.6 * u} /><circle className="spot" cx={q.from[0]} cy={q.from[1]} r={7 * u} strokeWidth={1.6 * u} /></>}
      {q.pins?.map(([b, x, y, on]) => <circle key={b} className={on ? 'spot on' : 'spot'} cx={x} cy={y} r={5 * u} strokeWidth={1.6 * u} />)}
      {q.signs.map(({ key: k, ...s }) => <Sign key={k} {...s} u={u} />)}
      {q.nodes.map((n) => <g key={n.n} data-chapter={n.n} className={`node${n.on ? ' on' : ''}`}><circle cx={n.x} cy={n.y} r={n.r} strokeWidth={1.6 * u} /><text x={n.x} y={n.y + n.r * 0.43} fontSize={n.r * 1.3} textAnchor="middle">{n.n + 1}</text></g>)}
    </svg>}</div>{children}</div>;
}
// a campaign as a small map, for the list
const W = 104, H = 70;
export function Mini({ id }) {
  const { R, u, at, d, from, to } = useMemo(() => small(id, W, H), [id]);
  return <svg className="mini" viewBox={R.join(' ')} aria-hidden="true"><image href={`./atlas/${id}-s.webp`} width="1600" height="1600" /><path className="edge" d={d} strokeWidth={4.4 * u} /><path className="road" d={d} strokeWidth={2.5 * u} />
    {at.map(([x, y], i) => <circle key={i} className="spot" cx={x} cy={y} r={1.9 * u} strokeWidth={0.8 * u} />)}<circle className="spot on" cx={to[0]} cy={to[1]} r={4 * u} strokeWidth={1.3 * u} /><circle className="spot" cx={from[0]} cy={from[1]} r={4 * u} strokeWidth={1.3 * u} /></svg>;
}
