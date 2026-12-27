import { useEffect, useRef, useState } from 'react';
import { CAMPAIGNS, MENU, SCENARIOS, SEASON_LIST, campaignOf, chapterOf, flagOf, nationOf } from '../lib/game/data';
import { sceneOf } from '../lib/game/campaign';
import { LANDS } from '../lib/game/routes';
import { Theatre } from './Theatre';
import { Level } from './Level';
import { Icon } from './Icon';

export const Art = ({ scn }) => <img className="art" src={`./art/${scn}.jpg`} alt="" width="640" height="360" />;
// the menu of campaigns: the armies of each country
const SHELVES = LANDS.map((l) => [l, MENU.filter((k) => CAMPAIGNS[k].land === l)]), many = (n) => (n === 1 ? '1 battle' : `${n} battles`);
export default function Title({ play }) {
  const [save] = useState(() => play.saved('save')), C = play.camp, sc = SCENARIOS[play.pick], [tab, setTab] = useState(play.tab || 'campaign'), [wish, setSide] = useState(null), id = MENU.includes(play.road) && CAMPAIGNS[play.road].battles.includes(play.pick) ? play.road : campaignOf(play.pick) || MENU[0], c = CAMPAIGNS[id], n = Math.max(0, chapterOf(id, play.pick)), side = tab === 'campaign' ? c.only : wish || sc.attacker, list = useRef(null);
  useEffect(() => { const box = list.current, on = box?.querySelector('[aria-checked=true]'); if (on) box.scrollTop += on.getBoundingClientRect().top - box.getBoundingClientRect().top - (single ? 34 : 4); }, [tab, id]); // eslint-disable-line
  const see = (scn, road = null) => { const same = road === play.road; play.road = road; if (scn !== play.pick) play.showTitle(scn); else if (!same) play.tell(); }, turn = (t) => { play.tab = t; setTab(t); }, going = C && C.phase !== 'over', now = C && sceneOf(C), single = tab === 'single';
  const start = () => { if (going) { play.want = [id, side, n]; play.show('replace'); } else play.enlist(id, side, n); };
  return (
    <section className="title">
      <h1>Hard Ground</h1>
      <div className="tabs" role="tablist">{[['campaign', 'Campaigns', 'flag'], ['single', 'Single battles', 'target']].map(([k, n, i]) => <button key={k} role="tab" aria-selected={tab === k} onClick={() => turn(k)}><Icon n={i} />{n}</button>)}</div>
      {!single && going && <button className="go wide" disabled={play.loading} onClick={() => play.resume()}>Continue {CAMPAIGNS[C.id].title}<small>{C.phase === 'battle' ? 'In battle at' : 'Before'} {SCENARIOS[now].title}, battle {C.stage + 1}</small></button>}
      {single && save && <button className="go wide" onClick={() => play.begin(save)}>Continue {SCENARIOS[save.scn].title}, turn {save.turn}</button>}
      {!single ? <div ref={list} className="battles long" role="radiogroup" aria-label="Campaign">
        {SHELVES.map(([land, ids]) => <div key={land}><h2>{land}</h2>{ids.map((k) => [k, CAMPAIGNS[k]]).map(([k, q]) => <div key={k} className="camp">
          <button role="radio" aria-checked={k === id} onClick={() => k !== id && see(q.battles[0], k)}><Art scn={q.battles[1]} /><b>{q.title}</b><span>{q.date}, {q.battles.length} battles</span>{k === id && <em>{q.lead}</em>}</button>
          {k === id && <><h3>Begin with</h3><div className="chapters" role="radiogroup" aria-label="Chapter">{q.chapters.map((p, i) => <button key={p.first} role="radio" aria-checked={i === n} onClick={() => see(p.battles[0], k)}><b>{p.season}</b><span>{many(p.battles.length)}</span>{i === n && <em>{p.name}. {p.goal}</em>}</button>)}</div>
            <button className="peek" aria-label={`Map of the campaign ${q.title}`} onClick={() => { play.look = side; play.show('theatre'); }}><Theatre key={`${k} ${n}`} id={k} side={side} first={play.pick} mini /><span><Icon n="map" />Campaign map</span></button></>}
        </div>)}</div>)}
      </div> : <div ref={list} className="battles few" role="radiogroup" aria-label="Battle">
        {SEASON_LIST.map(({ title, battles }) => <div key={title}><h2>{title}</h2>{battles.map((b) => <button key={b} role="radio" aria-checked={b === play.pick} onClick={() => see(b)}><Art scn={b} /><b>{SCENARIOS[b].title}</b><span>{SCENARIOS[b].date}</span>{b === play.pick && <em>{SCENARIOS[b].lead}</em>}</button>)}</div>)}
      </div>}
      <div className="sides" role="radiogroup" aria-label="Your side">
        {(single ? ['A', 'G'] : [side]).map((s) => <button key={s} role="radio" aria-checked={s === side} onClick={() => setSide(s)}><img src={flagOf(play.pick, s)} alt="" /><span>{nationOf(play.pick, s).name}{single && <small>{sc.attacker === s ? 'attacks' : 'defends'}</small>}</span></button>)}
      </div>
      <Level now={play.level} pick={(k) => play.setLevel(k)} />
      <button className={(single ? save : going) ? 'wide' : 'go wide'} disabled={play.loading} onClick={() => (single ? play.start(play.pick, side) : start())}>{play.loading ? 'Loading the map' : single ? `Fight ${sc.title}` : n ? `Begin in ${c.chapters[n].season.replace(/^\w/, (l) => l.toLowerCase())}` : `Begin ${c.title}`}</button>
      {single && <p className="when">In a campaign your units keep their experience and upgrades from battle to battle.</p>}
      <p className="links"><button onClick={() => play.show('help')}><Icon n="book" />How to play</button><button onClick={() => play.show('files')}>Save file</button><button onClick={() => play.show('credits')}>Sources and credits</button></p>
    </section>
  );
}
