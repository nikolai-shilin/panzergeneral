import { NATIONS } from '../lib/game/data';
import { RANKS, SKILLS, TRAITS } from '../lib/game/skills';

export const Stars = ({ n }) => <span className="stars" role="img" aria-label={`${n} of 5 stars`}>{[0, 1, 2, 3, 4].map((i) => <i key={i} className={i < n ? 'on' : ''}>★</i>)}</span>;
const ROMAN = ['', '', ' II', ' III'];
export const Learned = ({ u }) => { const l = Object.entries(u.skills || {}); return l.length ? <ul className="skills">{l.map(([k, n]) => <li key={k} title={SKILLS[k].text + (n > 1 ? `, ${n} times over` : '')}>{SKILLS[k].name}{ROMAN[n]}</li>)}</ul> : null; };
// an officer's badge: the colours of the army and the bars of the rank
export function Badge({ leader, nat }) {
  const N = NATIONS[nat], n = RANKS[nat].indexOf(leader.rank) + 1;
  return <svg className="badge" viewBox="0 0 48 60" aria-hidden="true"><path d="M24 2L45 9V33Q45 49 24 58Q3 49 3 33V9Z" fill={N.color} stroke="#ffd58f" strokeWidth="2.5" />{Array.from({ length: n }, (_, i) => <rect key={i} x="13" y={39 - i * 7} width="22" height="4" rx="1" fill="#ffe9bd" />)}<path d="M24 8l2.6 5.4 5.9.8-4.3 4.1 1 5.9L24 21.4l-5.2 2.8 1-5.9-4.3-4.1 5.9-.8Z" fill="#ffe9bd" /></svg>;
}
export const Leader = ({ leader, nat }) => <div className="leader"><Badge leader={leader} nat={nat} /><div><b>{leader.rank} {leader.name}</b><ul>{leader.skills.map((t) => <li key={t}><strong>{TRAITS[t].name}:</strong> {TRAITS[t].text}</li>)}</ul></div></div>;
export const Lessons = ({ list, pick, u }) => <div className="lessons">{list.map((k) => <button key={k} onClick={() => pick(k)}><b>{SKILLS[k].name}{ROMAN[(u.skills?.[k] || 0) + 1]}</b><span>{SKILLS[k].text}{u.skills?.[k] ? ' more' : ''}</span></button>)}</div>;
