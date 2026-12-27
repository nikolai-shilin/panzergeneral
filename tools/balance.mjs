// Finds the numbers in lib/game/balance.js: lets the computer fight each battle against itself and leans it one way or the other until the attacker
// wins between a third and two thirds. It only touches what balance.js may touch: supply and income, turns, digging in, marked places to spare.
//   node tools/balance.mjs                    every battle (about half an hour on four cores)
//   node tools/balance.mjs mokra bastogne     only these
//   node tools/balance.mjs --check [names]    only measures, with games the search has not seen, and changes nothing
// --trace also prints every setting of the dial that was tried.
import { readFileSync, writeFileSync } from 'node:fs';
import { availableParallelism } from 'node:os';
import { Worker, isMainThread, parentPort, workerData } from 'node:worker_threads';
import { BALANCE, balance } from '../lib/game/balance.js';

const GAMES = 12, TRIES = 9, TOP = 12, FILE = new URL('../lib/game/balance.js', import.meta.url);
const fair = (r) => r >= 1 / 3 && r <= 2 / 3;

// One dial from -TOP (all for the defender) to TOP (all for the attacker): supply first, then digging in, then turns, and spare places only at the very end.
function lean(n, raw, spare) {
  const a = Math.abs(n), p = Math.min(1, a / 6), least = Math.min(0, 5 - raw.turns); if (!n) return [0, 0, 0, spare];
  if (n < 0) return [-p, Math.max(least, -Math.round(raw.turns * Math.max(0, a - 5) * 0.08)), Math.round(p * 5) + Math.min(3, Math.max(0, Math.floor(a - 8))), spare];
  return [p, Math.round(raw.turns * Math.max(0, a - 3) * 0.06), -Math.min(2, Math.round(a / 4)), Math.min(raw.objectives.length - 1, spare + Math.max(0, Math.floor(a - 9)))];
}
const dial = ([p, more], raw) => Math.round(p < 0 ? (p > -0.95 ? p * 6 : -5 + Math.min(-1, more / raw.turns / 0.08)) : p > 0.95 ? 3 + Math.max(3, more / raw.turns / 0.06) : p * 6);
const tidy = (e) => { const l = e.map((v) => Math.round(v * 100) / 100 + 0); while (l.length > 2 && !l[l.length - 1]) l.pop(); return l; };

if (isMainThread) {
  const args = process.argv.slice(2), check = args.includes('--check'), names = args.filter((a) => !a.startsWith('--')), { BATTLES } = await import('../lib/game/data.js');
  const wrong = names.filter((k) => !BATTLES.includes(k)); if (wrong.length) { console.error(`No battle called ${wrong.join(', ')}`); process.exit(1); }
  const todo = names.length ? names : [...BATTLES], all = todo.length, done = {};
  await Promise.all(Array.from({ length: Math.min(all, availableParallelism()) }, () => new Promise((ok, no) => {
    const w = new Worker(new URL(import.meta.url), { workerData: { check } }), next = () => (todo.length ? w.postMessage(todo.shift()) : (w.terminate(), ok()));
    w.on('error', no); w.on('message', (r) => { done[r.id] = r; console.log(`${Object.keys(done).length}/${all} ${r.id} ${JSON.stringify(r.entry)} attacker wins ${Math.round(r.rate * 100)}%${fair(r.rate) ? '' : ' (outside)'}`); if (args.includes('--trace')) console.log('   ', r.tried?.map((q) => `${q.n}: ${Math.round(q.rate * 100)}%`).join(', ')); next(); }); next();
  })));
  const list = Object.values(done); console.log(`${list.filter((r) => fair(r.rate)).length} of ${all} between a third and two thirds, attacker wins ${Math.round(list.reduce((a, r) => a + r.rate, 0) / all * 100)}% overall`);
  if (!check) {
    const B = { ...BALANCE }; for (const r of list) if (r.entry.some(Boolean)) B[r.id] = r.entry; else delete B[r.id];
    const rows = ['']; for (const k of Object.keys(B).sort()) { const c = `${k}: [${B[k].join(', ')}],`; if (rows.at(-1).length + c.length > 134) rows.push(''); rows[rows.length - 1] += (rows.at(-1) ? ' ' : '') + c; }
    const t = readFileSync(FILE, 'utf8'), from = t.indexOf('export const BALANCE = {\n') + 'export const BALANCE = {\n'.length, to = t.indexOf('\n};', from);
    writeFileSync(FILE, t.slice(0, from) + rows.map((r) => '  ' + r).join('\n') + t.slice(to));
  }
} else {
  const now = { ...BALANCE }; for (const k in BALANCE) delete BALANCE[k]; // so that the battles load as they are written
  const { SCENARIOS } = await import('../lib/game/data.js'), E = await import('../lib/game/engine.js'), { aiTurn } = await import('../lib/game/ai.js');
  parentPort.on('message', (id) => {
    const raw = SCENARIOS[id], first = now[id] || [0, 0], tried = [];
    const play = (entry, seed) => {
      SCENARIOS[id] = balance(id, raw, entry); let wins = 0, n = 0;
      while (n < GAMES) {
        const s = E.newGame({ scn: id, seed: seed + n * 77, human: null }); while (!s.result) { for (const _ of aiTurn(s)); E.endTurn(s); }
        n++; if (s.result.winner === raw.attacker) wins++;
        if (!workerData.check && n === 5 && (!wins || wins === n)) break; // clear enough
      }
      SCENARIOS[id] = raw; return wins / n;
    };
    if (workerData.check) return parentPort.postMessage({ id, entry: first, rate: play(first, 50021) });
    let rate = play(first, 101), entry = first, lo = -TOP - 1, hi = TOP + 1, n = Math.max(-TOP, Math.min(TOP, dial(first, raw))); tried.push({ n, entry, rate }); // the numbers from before are only near a mark on the dial, so the first step starts beside it
    while (!fair(rate) && tried.length < TRIES) {
      if (tried.length > 1) { if (rate < 0.5) lo = Math.max(lo, n); else hi = Math.min(hi, n); } if (hi - lo < 1) break;
      const step = rate === 0 || rate === 1 ? 3 : 1, to = n + (rate < 0.5 ? step : -step); n = to > lo && to < hi ? to : tried.length === 1 ? n : hi - lo < 2 ? (lo + hi) / 2 : Math.round((lo + hi) / 2); // half a mark where one mark turns the battle round
      entry = tidy(lean(n, raw, first[3] || 0)); rate = play(entry, 101 + tried.length * 1009); tried.push({ n, entry, rate });
    }
    const best = tried.reduce((a, b) => (Math.abs(b.rate - 0.5) < Math.abs(a.rate - 0.5) ? b : a)); parentPort.postMessage({ id, ...best, tried });
  });
}
