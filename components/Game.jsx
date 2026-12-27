'use client';
import { useEffect, useRef, useState, useSyncExternalStore } from 'react';
import { Session } from '../lib/play/session';
import { SCENARIOS } from '../lib/game/data';
import { sceneOf } from '../lib/game/campaign';
import { Stage } from '../lib/three/stage';
import { attach } from '../lib/play/input';
import { Screws } from './Icon';
import Title from './Title';
import Hud, { Banner } from './Hud';
import Card, { Glance } from './Card';
import Odds from './Odds';
import Dialogs from './Dialogs';

export default function Game() {
  const cv = useRef(null), labels = useRef(null), [play, setPlay] = useState(null), [broken, setBroken] = useState(false);
  useEffect(() => {
    let stage; const phone = matchMedia('(pointer: coarse)').matches || innerWidth < 700;
    try { stage = new Stage(cv.current, labels.current, { phone }); } catch (e) { console.error(e); setBroken(true); return undefined; }
    const p = new Session(stage), off = attach(cv.current, p); setPlay(p); globalThis.hardground = p; p.showTitle(p.camp && p.camp.phase !== 'over' ? sceneOf(p.camp) : 'mokra');
    return () => { off(); p.game++; stage.dispose(); };
  }, []);
  return (
    <main className="game">
      <canvas ref={cv} aria-label="The battlefield" />
      <div ref={labels} className="labels off" aria-hidden="true" />
      {broken && <div className="notice steel plate" role="alert"><h1>Hard Ground</h1><p>This game draws in 3D and needs WebGL 2, which this browser does not offer or has switched off.</p></div>}
      {play && <Panels play={play} />}
    </main>
  );
}

function Panels({ play }) {
  useSyncExternalStore(play.subscribe, play.version, () => 0);
  return (
    <>
      {play.title ? <Title play={play} key={play.loads} /> : play.s && !play.loading && <><Hud play={play} /><Card play={play} /><Glance play={play} /><Odds play={play} /></>}
      {play.loading && !play.title && <div className="loading dark" role="status"><p className="steel plate"><Screws /><b>{SCENARIOS[play.stage.scn || play.pick].title}</b>Loading the map</p></div>}
      {play.banner && <Banner banner={play.banner} />}
      {play.failed && <div className="notice steel plate" role="alert"><p>{play.failed}</p><button className="go" onClick={() => play.showTitle()}>Try again</button></div>}
      <div className={`toast${play.toastText ? ' on' : ''}`} role="status">{play.toastText}</div>
      {play.dialog && <Dialogs play={play} key={play.dialog} />}
    </>
  );
}
