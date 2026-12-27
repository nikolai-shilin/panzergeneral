import { ICONS } from '../lib/play/symbols';
import { signSvg, symbolSvg } from '../lib/play/mapsigns';

export const Icon = ({ n }) => <svg className="ico" viewBox="0 0 24 24" aria-hidden="true" dangerouslySetInnerHTML={{ __html: ICONS[n] }} />;
// the map symbol of a unit type, or any arm and size
export const Sign = ({ type, scale }) => <i className="sign" dangerouslySetInnerHTML={{ __html: signSvg(type, scale) }} />;
export const Symbol = ({ arm, size }) => <i className="sign" dangerouslySetInnerHTML={{ __html: symbolSvg(arm, size) }} />;
// a row of blocks: full ones, pinned ones, then empty ones up to ten
export function Pips({ n, pinned = 0, of = 10 }) {
  const all = Math.max(of, n), kind = n - pinned > 6 ? 'good' : n - pinned > 3 ? 'fair' : 'poor';
  return <span className={`pips ${kind}`} aria-hidden="true">{Array.from({ length: all }, (_, i) => <i key={i} className={i < n - pinned ? 'on' : i < n ? 'pin' : ''} />)}</span>;
}
// the four screws of a steel plate, each turned its own way
export const Screws = () => [35, -20, 80, 10].map((a, i) => <i key={a} className={`screw s${i}`} style={{ '--turn': `${a}deg` }} />);
