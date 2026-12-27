import { useRef } from 'react';
import { CAMPAIGNS, SCENARIOS } from '../lib/game/data';
import { LEVELS, levelOf } from '../lib/game/levels';
import { anything } from '../lib/play/saves';
import { Icon } from './Icon';

const Holds = ({ got }) => <ul className="plain">
  {got.campaign && <li><b>{CAMPAIGNS[got.campaign.id].title}</b>, {got.campaign.phase === 'over' ? 'finished' : `battle ${got.campaign.stage + 1}`}, {got.campaign.core.length} units, {LEVELS[levelOf(got.campaign)].name.toLowerCase()}</li>}
  {got.save && <li><b>{SCENARIOS[got.save.scn].title}</b>, a single battle, turn {got.save.turn}</li>}</ul>;
// The save file: out of this browser, and into it
export default function Saves({ play }) {
  const box = useRef(null), f = play.found, have = anything(), read = async (e) => { const q = e.target.files[0]; e.target.value = ''; if (q) play.readSave(q.size < 2e7 ? await q.text() : ''); };
  if (f?.got) return <><h2>Load this file?</h2><p>{f.saved && !Number.isNaN(Date.parse(f.saved)) ? `Saved on ${new Date(f.saved).toLocaleString('en-GB', { dateStyle: 'long', timeStyle: 'short' })}. ` : ''}It holds:</p><Holds got={f.got} />
    {have && <p>It takes the place of the campaign and the battle in this browser. Save those to a file first if you want to keep them.</p>}
    <div className="row"><button className="go" onClick={() => play.useSave()}>{have ? 'Replace and load' : 'Load it'}</button><button onClick={() => { play.found = null; play.tell(); }}>Back</button></div></>;
  return <><h2>Save file</h2><p>The game saves by itself in this browser. A save file keeps your campaign safe and takes it to another device: save it here, then load it there.</p>
    {f?.error && <p className="hurt" role="alert">{f.error}</p>}
    <div className="list"><button disabled={!have} onClick={() => play.exportSave()}><Icon n="crate" />Save to a file</button><button onClick={() => box.current.click()}><Icon n="undo" />Load a file</button></div>
    <input ref={box} type="file" accept=".json,application/json" hidden onChange={read} aria-label="Save file" />
    {!have && <p className="when">There is nothing to save yet.</p>}
    <div className="row"><button className="go" onClick={() => { play.found = null; play.show(null); }}>Close</button></div></>;
}
