// Sets the real battalions of every battle (forces.json, written by check.py from forces.txt) beside the units in the game.
// Writes docs/forces.md, and lib/game/forces.js with what the game shows: the real numbers and what one unit stands for.
import fs from 'node:fs';
import { SCENARIOS as S, BATTLES, CAMPAIGNS, TYPES } from '../../lib/game/data.js';
import { NATIONS } from '../../lib/game/data.js';

const at = (p) => new URL(p, import.meta.url), F = JSON.parse(fs.readFileSync(at('forces.json')));
const MEN = ['inf', 'eng', 'tank', 'rec'], sum = (l) => l.reduce((a, q) => a + q[1], 0), n = (l) => l.filter((u) => MEN.includes(TYPES[u[0]].cls) && u[0] !== 'g_mg').length;
const MARK = { d: '', s: '', e: '*' }, WORD = { company: 'two or three companies', battalion: 'battalion', regiment: 'regiment' };
const out = [], game = {}, all = { d: 0, s: 0, e: 0 };
for (const c of Object.values(CAMPAIGNS)) {
  const rows = [];
  for (const id of c.battles.filter((b) => S[b] && !out.includes(b))) {
    const f = F[id], s = S[id], cell = {}, notes = []; if (!f) { console.log('no forces for', id); continue; } out.push(id); game[id] = {};
    for (const k of ['A', 'G']) {
      const late = s.waves.filter((w) => w.side === k).flatMap((w) => w.units), a = n(s.units[k]), b = n(late), rest = s.units[k].length + late.length - a - b, real = sum(f[k]), per = (a + b) / real, scale = per > 1.42 ? 'company' : per < 0.5 ? 'regiment' : 'battalion';
      const sure = sum(f[k].filter((q) => q[2] !== 'e')); for (const q of f[k]) all[q[2]] += 1;
      game[id][k] = [real, scale]; cell[k] = [`${real}${sure < real * 0.6 ? '*' : ''}`, `${a}${b ? ` + ${b}` : ''}`, WORD[scale], rest];
      notes.push(`${NATIONS[s.nation[k]].name}: ${f[k].map((q) => `${q[0]} ${q[1]}${MARK[q[2]]}`).join('; ')}.`);
    }
    rows.push({ s, cell, notes, src: f.src });
  }
  c.rows = rows;
}
const link = (t) => `[${t}](https://en.wikipedia.org/wiki/${encodeURIComponent(t.replace(/ /g, '_'))})`, total = all.d + all.s + all.e;
let md = `# Real battalions and units in the game

Every battle of the game set beside the troops that fought there, inside the area of the map and on its dates. Written by
\`tools/forces/table.mjs\`; the lists behind it are in \`tools/forces/forces.txt\`.

- **Real battalions** are infantry, tank, cavalry, engineer and reconnaissance battalions, or units of that size. Guns and aircraft are left out: in the game they are batteries, companies and squadrons.
- **Where the numbers come from.** ${total} formations are listed. ${all.d + all.s} of them are named in the article given under the table. Their battalions are the usual number for such a formation, less those that we judged to be outside the map${all.s ? `; only for ${all.s} does the article itself give the battalions` : ''}. The other ${all.e} are marked with a star: they are our estimate, because the articles do not name them. A star on a total means that more than two fifths of it is estimated.
- **Units in the game** counts the same kinds of troops: those there at the start, plus those that arrive later.
- **One unit is** what a unit of men or tanks stands for in that battle. The Red Army of 1943 to 1945 is counted in regiments in the largest battles. Its rifle battalions were by then often down to a few hundred men, so a regiment was close to a battalion of the other side.
- **Why the two do not always match.** A map has about 700 hexes, so a side gets at most about 60 units at the start. The largest battles therefore show a part of the troops. The strength of each side is then set so that both can win.
`;
for (const c of Object.values(CAMPAIGNS)) {
  if (!c.rows?.length) continue; md += `\n## ${c.title}, ${c.date}\n\n| Battle | Side | Real battalions | Units in the game | One unit is | Guns, aircraft and others |\n|---|---|---|---|---|---|\n`;
  for (const { s, cell } of c.rows) for (const k of ['A', 'G']) md += `| ${k === 'A' ? `**${s.title}**` : s.date} | ${NATIONS[s.nation[k]].name} | ${cell[k].join(' | ')} |\n`;
  md += '\n'; for (const { s, notes, src } of c.rows) md += `- **${s.title}.** ${notes.join(' ')} Source: ${src.length ? src.map(link).join(', ') : 'none found, all estimated'}.\n`;
}
fs.writeFileSync(at('../../docs/forces.md'), md);
fs.writeFileSync(at('../../lib/game/forces.js'), `// Written by tools/forces/table.mjs. For each side: the real battalions on the map, and what one unit of men or tanks stands for.\nexport const FORCES = {\n${Object.entries(game).map(([id, g]) => `  ${id}: { A: [${g.A[0]}, '${g.A[1]}'], G: [${g.G[0]}, '${g.G[1]}'] },`).join('\n')}\n};\n`);
console.log(out.length, 'battles', all);
