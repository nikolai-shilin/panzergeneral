// Prints the staff map of each battle for the menu, taken from the game itself.
//   npm run build && node tools/art/sheets.mjs            all battles
//   npm run build && node tools/art/sheets.mjs bastogne   some of them
// Needs Playwright with Chromium. Writes public/sheets/<battle>.webp (the printed sheet, without units), <battle>-s.webp (small, for the
// lists, with the situation as the attacker sees it) and the places of the airfields in lib/game/strips.js.
import { createServer } from 'node:http';
import { createReadStream, existsSync, mkdirSync, statSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { extname, join } from 'node:path';
import { SCENARIOS } from '../../lib/game/data.js';
import { STRIPS } from '../../lib/game/strips.js';

const { chromium } = createRequire(import.meta.url)('playwright');
const root = new URL('../../', import.meta.url).pathname, out = join(root, 'out'), dir = join(root, 'public/sheets'), LARGE = 900, SMALL = 240, AT_ONCE = 3;
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp', '.css': 'text/css', '.woff2': 'font/woff2' };
const server = createServer((q, r) => {
  let f = join(out, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html';
  if (!f.startsWith(out) || !existsSync(f) || statSync(f).isDirectory()) { r.statusCode = 404; return r.end(); }
  r.setHeader('content-type', TYPES[extname(f)] || 'text/plain'); createReadStream(f).pipe(r);
}).listen(0);
const todo = process.argv.length > 2 ? process.argv.slice(2) : Object.keys(SCENARIOS), strips = { ...STRIPS }; mkdirSync(dir, { recursive: true });
const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const save = (name, url) => writeFileSync(join(dir, name + '.webp'), Buffer.from(url.split(',')[1], 'base64'));
await Promise.all(Array.from({ length: AT_ONCE }, async () => {
  const page = await browser.newPage({ viewport: { width: 320, height: 240 } }); page.on('pageerror', (e) => console.error(e.message));
  await page.goto(`http://localhost:${server.address().port}/`); await page.waitForFunction(() => window.hardground, null, { timeout: 60000, polling: 200 }); await page.evaluate(() => document.fonts.ready);
  for (let scn; (scn = todo.shift());) {
    await page.evaluate((k) => hardground.showTitle(k, true), scn); const r = await page.evaluate(([a, b]) => hardground.print(a, b), [LARGE, SMALL]);
    save(scn, r.plain); save(scn + '-s', r.small); strips[scn] = r.strips; console.log(scn, todo.length);
  }
}));
await browser.close(); server.close();
writeFileSync(join(root, 'lib/game/strips.js'), `// Written by tools/art/sheets.mjs: where the airfields of each battle lie, in map units, and whose they are. For the maps in the menu.\nexport const STRIPS = ${JSON.stringify(Object.fromEntries(Object.keys(SCENARIOS).map((k) => [k, strips[k] || []]))).replace(/\],"(\w+)":/g, '],\n"$1":')};\n`);
