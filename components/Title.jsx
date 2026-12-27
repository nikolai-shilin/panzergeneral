import { useEffect, useRef, useState } from 'react';
import { CAMPAIGNS, SCENARIOS, campaignOf, flagOf, nationOf } from '../lib/game/data';
import { sceneOf } from '../lib/game/campaign';
import { Theatre } from './Theatre';
import { Level } from './Level';
import { Icon } from './Icon';

export const Art = ({ scn }) => <img className="art" src={`./art/${scn}.jpg`} alt="" width="640" height="360" />;
// the menu of campaigns: whole theatres first, then single armies by the year in which their road begins
const ids = Object.keys(CAMPAIGNS), years = [...new Set(ids.map((k) => CAMPAIGNS[k].year).filter(Boolean))].sort();
const SHELVES = [['Whole theatres', ids.filter((k) => !CAMPAIGNS[k].year)], ...years.map((y) => [`One army, from ${y}`, ids.filter((k) => CAMPAIGNS[k].year === y)])];
export default function Title({ play }) {
  const [save] = useState(() => play.saved('save')), C = play.camp, sc = SCENARIOS[play.pick], [tab, setTab] = useState(play.tab || 'campaign'), [wish, setSide] = useState(null), id = !CAMPAIGNS[play.road]?.battles.includes(play.pick) || tab === 'single' ? campaignOf(play.pick) : play.road, only = tab === 'campaign' && CAMPAIGNS[id].only, side = only || wish || CAMPAIGNS[id].side || 'A', list = useRef(null);
  useEffect(() => { const box = list.current, on = box?.querySelector('[aria-checked=true]'); if (on) box.scrollTop += on.getBoundingClientRect().top - box.getBoundingClientRect().top - (single ? 34 : 4); }, [tab, id]);
  const see = (scn, road = null) => { const same = road === play.road; play.road = road; if (scn !== play.pick) play.showTitle(scn); else if (!same) play.tell(); }, turn = (t) => { play.tab = t; setTab(t); }, going = C && C.phase !== 'over', now = C && sceneOf(C), single = tab === 'single';
  const start = () => { if (going) { play.want = [id, side]; play.show('replace'); } else play.enlist(id, side); };
  return (
    <section className="title">
      <h1>Hard Ground</h1>
      <div className="tabs" role="tablist">{[['campaign', 'Campaigns', 'flag'], ['single', 'Single battles', 'target']].map(([k, n, i]) => <button key={k} role="tab" aria-selected={tab === k} onClick={() => turn(k)}><Icon n={i} />{n}</button>)}</div>
      {!single && going && <button className="go wide" disabled={play.loading} onClick={() => play.resume()}>Continue {CAMPAIGNS[C.id].title}<small>{C.phase === 'battle' ? 'In battle at' : 'Before'} {SCENARIOS[now].title}, battle {C.stage + 1}</small></button>}
      {single && save && <button className="go wide" onClick={() => play.begin(save)}>Continue {SCENARIOS[save.scn].title}, turn {save.turn}</button>}
      {!single ? <div ref={list} className="battles long" role="radiogroup" aria-label="Campaign">
        {SHELVES.map(([shelf, ids]) => <div key={shelf}><h2>{shelf}</h2>{ids.map((k) => [k, CAMPAIGNS[k]]).map(([k, c]) => <div key={k} className="camp"><button role="radio" aria-checked={k === id} onClick={() => see(c.battles[0], k)}><Art scn={c.battles[1]} /><b>{c.title}</b><span>{c.date}, {c.battles.length} battles</span>{k === id && <em>{c.lead}</em>}</button>{k === id && <button className="peek" aria-label={`Map of the campaign ${c.title}`} onClick={() => { play.look = side; play.show('theatre'); }}><Theatre id={k} side={side} mini /><span><Icon n="map" />Campaign map</span></button>}</div>)}</div>)}
      </div> : <div ref={list} className="battles few" role="radiogroup" aria-label="Battle">
        {Object.entries(CAMPAIGNS).filter(([k, c]) => c.battles.some((b) => campaignOf(b) === k)).map(([k, c]) => <div key={k}><h2>{c.title}</h2>{c.battles.filter((b) => campaignOf(b) === k).map((b) => <button key={b} role="radio" aria-checked={b === play.pick} onClick={() => see(b)}><Art scn={b} /><b>{SCENARIOS[b].title}</b><span>{SCENARIOS[b].date}</span>{b === play.pick && <em>{SCENARIOS[b].lead}</em>}</button>)}</div>)}
      </div>}
      <div className="sides" role="radiogroup" aria-label="Your side">
        {(only ? [only] : ['A', 'G']).map((s) => <button key={s} role="radio" aria-checked={s === side} onClick={() => setSide(s)}><img src={flagOf(play.pick, s)} alt="" /><span>{nationOf(play.pick, s).name}{single && <small>{sc.attacker === s ? 'attacks' : 'defends'}</small>}</span></button>)}
      </div>
      <Level now={play.level} pick={(k) => play.setLevel(k)} />
      <button className={(single ? save : going) ? 'wide' : 'go wide'} disabled={play.loading} onClick={() => (single ? play.start(play.pick, side) : start())}>{play.loading ? 'Loading the map' : single ? `Fight ${sc.title}` : `Begin ${CAMPAIGNS[id].title}`}</button>
      {single && <p className="when">In a campaign your units keep their experience and upgrades from battle to battle.</p>}
      <p className="links"><button onClick={() => play.show('help')}><Icon n="book" />How to play</button><button onClick={() => play.show('files')}>Save file</button><button onClick={() => play.show('credits')}>Sources and credits</button></p>
    </section>
  );
}
