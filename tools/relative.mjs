// After `next build`: makes the exported page work from any folder. Links to /_next become relative to the page, and those
// inside style sheets relative to the sheet.
import fs from 'node:fs';
import path from 'node:path';
const out = new URL('../out/', import.meta.url).pathname;
for (const f of fs.readdirSync(out, { recursive: true })) {
  const p = path.join(out, f); if (!/\.(html|js|css|txt)$/.test(f)) continue; const was = fs.readFileSync(p, 'utf8'), up = f.endsWith('.css') ? path.posix.relative(path.posix.dirname(f), '.') + '/' : './', now = was.replace(/(["'(])\/_next\//g, `$1${up}_next/`);
  if (now !== was) fs.writeFileSync(p, now);
}
