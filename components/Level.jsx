import { LEVELS } from '../lib/game/levels';

// How hard it is: more units for the player, or the real count
export const Level = ({ now, pick }) => <div className="level"><div role="radiogroup" aria-label="Difficulty">{Object.entries(LEVELS).map(([k, l]) => <button key={k} role="radio" aria-checked={k === now} onClick={() => pick(k)}>{l.name}</button>)}</div><p>{LEVELS[now].text}</p></div>;
