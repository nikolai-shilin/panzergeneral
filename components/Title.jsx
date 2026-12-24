import { useState } from 'react';
import { BATTLES, SCENARIOS, nationOf } from '../lib/game/data';
import { store } from '../lib/play/session';

export default function Title({ play }) {
  const [save] = useState(() => { const s = store.get('save'); return s?.v === 2 && !s.result ? s : null; }), sc = SCENARIOS[play.pick], [side, setSide] = useState('A');
  return (
    <section className="title">
      <h1>Hard Ground</h1>
      <p className="lead">Three battles of 1943 and 1944, turn by turn, on the ground where they were fought.</p>
      {save && <button className="go wide" onClick={() => play.begin(save)}>Continue {SCENARIOS[save.scn].title}, turn {save.turn}</button>}
      <div className="battles" role="radiogroup" aria-label="Battle">
        {BATTLES.map((id) => <button key={id} role="radio" aria-checked={id === play.pick} onClick={() => id !== play.pick && play.showTitle(id)}><b>{SCENARIOS[id].title}</b><span>{SCENARIOS[id].date}</span>{id === play.pick && <em>{SCENARIOS[id].lead}</em>}</button>)}
      </div>
      <div className="sides" role="radiogroup" aria-label="Your side">
        {['A', 'G'].map((s) => <button key={s} role="radio" aria-checked={s === side} onClick={() => setSide(s)}><i style={{ background: nationOf(play.pick, s).color }} />{nationOf(play.pick, s).name}<small>{sc.attacker === s ? 'attacks' : 'defends'}</small></button>)}
      </div>
      <button className={save ? 'wide' : 'go wide'} disabled={play.loading} onClick={() => play.start(play.pick, side)}>{play.loading ? 'Loading the map' : `Fight ${sc.title}`}</button>
      <p className="links"><button onClick={() => play.show('help')}>How to play</button><button onClick={() => play.show('credits')}>Sources and credits</button></p>
    </section>
  );
}
