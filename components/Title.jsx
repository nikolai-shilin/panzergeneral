import { useState } from 'react';
import { CAMPAIGNS, SCENARIOS, campaignOf, nationOf } from '../lib/game/data';
import { sceneOf } from '../lib/game/campaign';
import { Road } from './Army';

export default function Title({ play }) {
  const [save] = useState(() => play.saved('save')), C = play.camp, sc = SCENARIOS[play.pick], [tab, setTab] = useState(play.tab || 'campaign'), [side, setSide] = useState('A'), id = campaignOf(play.pick);
  const see = (scn) => scn !== play.pick && play.showTitle(scn), turn = (t) => { play.tab = t; setTab(t); }, going = C && C.phase !== 'over', now = C && sceneOf(C), single = tab === 'single';
  const start = () => { if (going) { play.want = [id, side]; play.show('replace'); } else play.enlist(id, side); };
  return (
    <section className="title">
      <h1>Hard Ground</h1>
      <div className="tabs" role="tablist">{[['campaign', 'Campaigns'], ['single', 'Single battles']].map(([k, n]) => <button key={k} role="tab" aria-selected={tab === k} onClick={() => turn(k)}>{n}</button>)}</div>
      {!single && going && <button className="go wide" disabled={play.loading} onClick={() => play.resume()}>Continue {CAMPAIGNS[C.id].title}<small>{C.phase === 'battle' ? 'In battle at' : 'Before'} {SCENARIOS[now].title}, battle {C.stage + 1} of {CAMPAIGNS[C.id].battles.length}</small></button>}
      {single && save && <button className="go wide" onClick={() => play.begin(save)}>Continue {SCENARIOS[save.scn].title}, turn {save.turn}</button>}
      {!single ? <div className="battles" role="radiogroup" aria-label="Campaign">
        {Object.entries(CAMPAIGNS).map(([k, c]) => <div key={k} className="camp"><button role="radio" aria-checked={k === id} onClick={() => see(c.battles[0])}><b>{c.title}</b><span>{c.date}</span>{k === id && <em>{c.lead}</em>}</button>{k === id && <Road id={k} />}</div>)}
      </div> : <div className="battles few" role="radiogroup" aria-label="Battle">
        {Object.entries(CAMPAIGNS).map(([k, c]) => <div key={k}><h2>{c.title}</h2>{c.battles.map((b) => <button key={b} role="radio" aria-checked={b === play.pick} onClick={() => see(b)}><b>{SCENARIOS[b].title}</b><span>{SCENARIOS[b].date}</span>{b === play.pick && <em>{SCENARIOS[b].lead}</em>}</button>)}</div>)}
      </div>}
      <div className="sides" role="radiogroup" aria-label="Your side">
        {['A', 'G'].map((s) => <button key={s} role="radio" aria-checked={s === side} onClick={() => setSide(s)}><i style={{ background: nationOf(play.pick, s).color }} />{nationOf(play.pick, s).name}{single && <small>{sc.attacker === s ? 'attacks' : 'defends'}</small>}</button>)}
      </div>
      <button className={(single ? save : going) ? 'wide' : 'go wide'} disabled={play.loading} onClick={() => (single ? play.start(play.pick, side) : start())}>{play.loading ? 'Loading the map' : single ? `Fight ${sc.title}` : `Begin ${CAMPAIGNS[id].title}`}</button>
      <p className="links"><button onClick={() => play.show('help')}>How to play</button><button onClick={() => play.show('credits')}>Sources and credits</button></p>
    </section>
  );
}
