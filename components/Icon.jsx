import { ICONS, SIGNS } from '../lib/play/symbols';

export const Icon = ({ n }) => <svg className="ico" viewBox="0 0 24 24" aria-hidden="true" dangerouslySetInnerHTML={{ __html: ICONS[n] }} />;
export const Sign = ({ cls }) => <svg className="sign" viewBox="0 0 32 20" aria-hidden="true" dangerouslySetInnerHTML={{ __html: SIGNS[cls] }} />;
// a row of blocks: full ones, pinned ones, then empty ones up to ten
export function Pips({ n, pinned = 0, of = 10 }) {
  const all = Math.max(of, n), kind = n - pinned > 6 ? 'good' : n - pinned > 3 ? 'fair' : 'poor';
  return <span className={`pips ${kind}`} aria-hidden="true">{Array.from({ length: all }, (_, i) => <i key={i} className={i < n - pinned ? 'on' : i < n ? 'pin' : ''} />)}</span>;
}
