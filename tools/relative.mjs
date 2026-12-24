// After `next build`: makes the exported page work from any folder and on hosts that keep names starting with _ for themselves.
// _next becomes next, and links to it become relative to the page, or to the style sheet for those inside one.
import fs from 'node:fs';
import path from 'node:path';
const out = new URL('../out/', import.meta.url).pathname;
fs.renameSync(path.join(out, '_next'), path.join(out, 'next'));
for (const f of fs.readdirSync(out, { recursive: true })) {
  const p = path.join(out, f); if (!/\.(html|js|css|txt)$/.test(f)) continue; const was = fs.readFileSync(p, 'utf8'), up = f.endsWith('.css') ? path.posix.relative(path.posix.dirname(f), '.') + '/' : './', now = was.replace(/(["'(])\/_next\//g, `$1${up}next/`);
  if (now !== was) fs.writeFileSync(p, now);
}
