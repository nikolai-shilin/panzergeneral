import { NATIONS } from '../lib/game/data';
import { RANKS, SKILLS, TRAITS } from '../lib/game/skills';
import { SKILL_ICON } from '../lib/play/symbols';
import { Icon } from './Icon';

export const Stars = ({ n }) => <span className="stars" role="img" aria-label={`${n} of 5 stars`}>{[0, 1, 2, 3, 4].map((i) => <i key={i} className={i < n ? 'on' : ''}><Icon n="star" /></i>)}</span>;
const ROMAN = ['', '', ' II', ' III'];
export const Learned = ({ u }) => { const l = Object.entries(u.skills || {}); return l.length ? <ul className="skills">{l.map(([k, n]) => <li key={k} title={SKILLS[k].text + (n > 1 ? `, ${n} times over` : '')}><Icon n={SKILL_ICON[k]} />{SKILLS[k].name}{ROMAN[n]}</li>)}</ul> : null; };
// an officer's badge: the colours of the army and the bars of the rank
export function Badge({ leader, nat }) {
  const N = NATIONS[nat], n = RANKS[nat].indexOf(leader.rank) + 1;
  return <svg className="badge" viewBox="0 0 48 60" aria-hidden="true"><path d="M24 1.500L46 9V33Q46 50 24 59Q2 50 2 33V9Z" fill="#15120f" /><path d="M24 4L43.500 10.700V33Q43.500 48 24 56.300Q4.500 48 4.500 33V10.700Z" fill="#e8b64a" /><path d="M24 7.500L40.300 13V33Q40.300 45.700 24 52.800Q7.700 45.700 7.700 33V13Z" fill={N.color} /><path d="M24 7.500L40.300 13V28L7.700 33V13Z" fill="#fff" opacity=".16" />{Array.from({ length: n }, (_, i) => <rect key={i} x="14" y={42 - i * 6} width="20" height="3.600" fill="#ffe9bd" stroke="#15120f" strokeWidth=".8" />)}<path d="M24 11l2.600 5.400 5.900.8-4.300 4.100 1 5.900L24 24.400l-5.200 2.800 1-5.900-4.300-4.100 5.900-.8Z" fill="#ffe9bd" stroke="#15120f" strokeWidth=".8" /></svg>;
}
export const Leader = ({ leader, nat }) => <div className="leader"><Badge leader={leader} nat={nat} /><div><b>{leader.rank} {leader.name}</b><ul>{leader.skills.map((t) => <li key={t}><Icon n={SKILL_ICON[t]} /><span><strong>{TRAITS[t].name}:</strong> {TRAITS[t].text}</span></li>)}</ul></div></div>;
export const Lessons = ({ list, pick, u }) => <div className="lessons">{list.map((k) => <button key={k} onClick={() => pick(k)}><Icon n={SKILL_ICON[k]} /><b>{SKILLS[k].name}{ROMAN[(u.skills?.[k] || 0) + 1]}</b><span>{SKILLS[k].text}{u.skills?.[k] ? ' more' : ''}</span></button>)}</div>;
