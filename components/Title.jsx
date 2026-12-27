import { useEffect, useRef, useState } from 'react';
import { CAMPAIGNS, MENU, SCENARIOS, SEASON_LIST, campaignOf, chapterOf, flagOf, nationOf } from '../lib/game/data';
import { sceneOf } from '../lib/game/campaign';
import { LANDS } from '../lib/game/routes';
import { ATLAS } from '../lib/game/atlas';
import { nearest, sheetOf, shortSeason } from '../lib/play/atlas';
import { Atlas, Mini } from './Atlas';
import { Preview } from './Preview';
import { Level } from './Level';
import { Icon } from './Icon';

const many = (n) => (n === 1 ? '1 battle' : `${n} battles`), low = (s) => s.replace(/^(Spring|Summer|Autumn|Winter)/, (l) => l.toLowerCase()), years = (c) => c.date.replace(' to ', '–');
// the campaigns under the countries whose armies they follow, with the flags of those armies
const SHELVES = LANDS.map((land) => { const ids = MENU.filter((k) => CAMPAIGNS[k].land === land); return { land, ids, flags: [...new Set(ids.map((k) => flagOf(CAMPAIGNS[k].battles[0], CAMPAIGNS[k].only)))] }; });
const MOST = Math.max(...SEASON_LIST.map((s) => s.battles.length)), YEARS = Object.entries(SEASON_LIST.reduce((o, { title }) => { const y = title.match(/\d{4}/)[0]; return { ...o, [y]: (o[y] || 0) + 1 }; }, {}));
const NARROW = '(max-width: 959px), (max-height: 559px)'; // the same as in app/menu.css: one column, and a page of its own for what was chosen

// The menu: a list on the left, a map in the middle, and what was chosen on the right.
export default function Title({ play }) {
  const [save] = useState(() => play.saved('save')), [tab, setTab] = useState(play.tab || 'campaign'), [wish, setSide] = useState(null), [close, setClose] = useState(false), [deep, setDeep] = useState(false), [more, setMore] = useState(false), page = useRef(null), list = useRef(null);
  const single = tab === 'single', scn = play.pick, sc = SCENARIOS[scn], id = MENU.includes(play.road) && CAMPAIGNS[play.road].battles.includes(scn) ? play.road : campaignOf(scn) || MENU[0], c = CAMPAIGNS[id], n = Math.max(0, chapterOf(id, scn)), part = c.chapters[n], at = SEASON_LIST.findIndex((s) => s.battles.includes(scn)), season = SEASON_LIST[at], side = single ? wish || sc.attacker : c.only;
  const C = play.camp, going = C && C.phase !== 'over', now = going && sceneOf(C), narrow = () => matchMedia(NARROW).matches;
  useEffect(() => { const box = list.current, on = box?.querySelector('[aria-checked=true]'); if (!on || narrow()) return; const a = on.getBoundingClientRect(), b = box.getBoundingClientRect(); if (a.top < b.top + 34 || a.bottom > b.bottom - 8) box.scrollTop += a.top - b.top - 40; }, [tab, id, scn]);
  useEffect(() => { page.current.scrollTop = 0; }, [deep, tab]);
  const see = (b, road = null) => { play.road = road; play.look(b); }, open = () => { if (narrow()) { setDeep(true); setClose(true); } }, back = () => { setDeep(false); setClose(false); }, turn = (t) => { play.tab = t; setTab(t); back(); };
  const campaign = (k) => { if (k !== id || play.road !== k) see(CAMPAIGNS[k].battles[0], k); open(); }, battle = (b) => { see(b); open(); }, chapter = (i) => see(c.chapters[i].battles[0], id);
  const start = () => { if (going) { play.want = [id, side, n]; play.show('replace'); } else play.enlist(id, side, n); };
  const tapFronts = ([x, y], u) => { const b = nearest('all', Object.keys(ATLAS.all.at), x, y, 26 * u), of = b && MENU.filter((k) => CAMPAIGNS[k].battles.includes(b)); if (of?.length) campaign(of[(of.indexOf(id) + 1) % of.length]); }; // again on the same place: the next army that fought there
  const tapChapter = ([x, y], u, hit) => { const b = hit || nearest(sheetOf(id, n), part.battles, x, y, 24 * u); if (b) { see(b, id); play.view = side; play.show('theatre'); } }; // where this battle leads
  const tapBattles = ([x, y], u) => { const b = nearest('all', season.battles, x, y, 24 * u) || nearest('all', Object.keys(ATLAS.all.at), x, y, 16 * u); if (b) battle(b); };
  const links = [['How to play', 'book', 'help'], ['Save file', 'crate', 'files'], ['Sources and credits', 'eye', 'credits']].map(([t, i, d]) => <button key={d} onClick={() => { setMore(false); play.show(d); }}><Icon n={i} />{t}</button>);
  const Go = ({ children, act }) => <div className="foot2"><Level now={play.level} pick={(k) => play.setLevel(k)} /><button className="go" disabled={play.loading} onClick={act}>{play.loading ? 'Loading the map' : children}</button></div>;
  const kept = single ? save && [SCENARIOS[save.scn].title, `Turn ${save.turn} of ${SCENARIOS[save.scn].turns}`, () => play.begin(save)] : going && [CAMPAIGNS[C.id].title, `${C.phase === 'battle' ? 'In battle at' : 'Before'} ${SCENARIOS[now].title}, battle ${C.stage + 1}`, () => play.resume()];
  return (
    <section className={`menu${deep ? ' deep' : ''}`} ref={page}>
      <header className="top steel"><h1>Hard Ground</h1><button className="back" onClick={back}><Icon n="next" /><span>{single ? sc.title : c.title}</span></button>
        <div className="tabs well" role="tablist">{[['campaign', 'Campaigns', 'flag'], ['single', 'Single battles', 'target']].map(([k, t, i]) => <button key={k} role="tab" aria-selected={tab === k} onClick={() => turn(k)}><Icon n={i} />{t}</button>)}</div>
        <button className="burger" aria-label="More" aria-expanded={more} onClick={() => setMore(!more)}><Icon n="menu" /></button><nav className={more ? 'links open' : 'links'}>{links}</nav></header>
      <div className="cols">
        <div className="choose">
          {kept && <button className="kept steel plate" disabled={play.loading} onClick={kept[2]}><span><small>Continue</small><b>{kept[0]}</b><small>{kept[1]}</small></span><Icon n="next" /></button>}
          {!single ? <div ref={list} className="rack dark plate" role="radiogroup" aria-label="Campaign">{SHELVES.map(({ land, ids, flags }) => <div key={land}><h2>{flags.map((f) => <img key={f} src={f} alt="" />)}{land}</h2>
            {ids.map((k) => <button key={k} className="item steel plate" role="radio" aria-checked={k === id} onClick={() => campaign(k)}><Mini id={k} /><span><b>{CAMPAIGNS[k].title}</b><small>{years(CAMPAIGNS[k])} · {many(CAMPAIGNS[k].battles.length)}</small></span></button>)}</div>)}</div>
            : <div ref={list} className="rack dark plate" role="radiogroup" aria-label="Battle"><div><div className="leaf2"><button aria-label="Earlier" disabled={!at} onClick={() => see(SEASON_LIST[at - 1].battles[0])}><Icon n="next" /></button><h2>{season.title}<small>{many(season.battles.length)}</small></h2><button aria-label="Later" disabled={at === SEASON_LIST.length - 1} onClick={() => see(SEASON_LIST[at + 1].battles[0])}><Icon n="next" /></button></div>
              {season.battles.map((b) => <button key={b} className="item steel plate" role="radio" aria-checked={b === scn} onClick={() => battle(b)}><img className="mini" src={`./sheets/${b}-s.webp`} alt="" loading="lazy" width="240" height="160" /><span><b>{SCENARIOS[b].title}</b><small>{SCENARIOS[b].date}</small></span></button>)}</div></div>}
        </div>
        <div className="mid">
          {single ? <><Atlas map="all" label={`Map of Europe with the battles of ${low(season.title)}`} show={{ all: true, pins: season.battles, pin: scn }} onTap={tapBattles} />
            <div className="time dark plate" role="radiogroup" aria-label="Season"><div>{SEASON_LIST.map((s, i) => <button key={s.title} role="radio" aria-checked={i === at} aria-label={`${s.title}, ${many(s.battles.length)}`} onClick={() => see(s.battles[0])}><i style={{ height: `${6 + s.battles.length / MOST * 38}px` }} /><span>{s.title.split(' ')[0]}</span></button>)}</div><p aria-hidden="true">{YEARS.map(([y, k]) => <b key={y} style={{ flexGrow: k }}>{y}</b>)}</p></div></>
            : <Atlas map={close ? sheetOf(id, n) : 'all'} label={close ? `Map of ${c.title}, ${low(part.season)}` : `Map of Europe with the way of ${c.title}`} show={{ id, corner: [245, 62], ...(close ? { chapter: n } : { all: true }) }} onTap={close ? tapChapter : tapFronts}><div className="zoom dark plate" role="radiogroup" aria-label="Map">{['All fronts', 'This chapter'].map((t, i) => <button key={t} role="radio" aria-checked={close === !!i} onClick={() => setClose(!!i)}>{t}</button>)}</div></Atlas>}
        </div>
        {single ? <div className="brief2 dark plate"><div className="read">
          <button className="sheet2" aria-label="See the map larger" onClick={() => { play.view = side; play.show('preview'); }}><Preview scn={scn} side={side} /></button>
          <div><h3>{sc.title}</h3><p className="meta">{sc.date}, {sc.turns} turns</p></div><p>{sc.lead}</p>
          <h4>Your side</h4><div className="sides2" role="radiogroup" aria-label="Your side">{['A', 'G'].map((s) => <button key={s} className="steel plate" role="radio" aria-checked={s === side} onClick={() => setSide(s)}><img src={flagOf(scn, s)} alt="" /><span>{nationOf(scn, s).name}<small>{sc.attacker === s ? 'attacks' : 'defends'}</small></span></button>)}</div>
        </div><Go act={() => play.start(scn, side)}>Fight this battle</Go></div>
          : <div className="brief2 dark plate"><div className="read">
            <div><h3>{c.title}</h3><p className="meta"><img src={flagOf(c.battles[0], side)} alt="" />{nationOf(c.battles[0], side).name}, {c.date}, {many(c.battles.length)}</p></div><p>{c.lead}</p>
            <h4>Begin with</h4><div className="parts well" role="radiogroup" aria-label="Chapter">{c.chapters.map((p, i) => <button key={p.first} className="steel plate" role="radio" aria-checked={i === n} onClick={() => chapter(i)}><i>{i + 1}</i><b>{shortSeason(p.season)}</b><small>{many(p.battles.length)}</small>{i === n && <em>{p.goal}</em>}</button>)}</div>
            <p className="goal">{part.name}, {many(part.battles.length)}. {part.goal}</p>
            <h4>Battles</h4><ol>{part.battles.map((b, i) => <li key={b}><i>{i + 1}</i>{SCENARIOS[b].title}<small>{SCENARIOS[b].date.replace(/ \d{4}$/, '')}</small></li>)}</ol>
            <button className="steel plate where" onClick={() => { play.view = side; play.show('theatre'); }}><Icon n="map" />Where each battle leads</button>
          </div><Go act={start}>{n ? `Begin in ${low(shortSeason(part.season))}` : 'Begin the campaign'}</Go></div>}
      </div>
    </section>
  );
}
