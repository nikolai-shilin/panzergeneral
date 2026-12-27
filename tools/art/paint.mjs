// Takes the picture of each battle from the game itself, for the menus, briefings and loading screens.
//   npm run build && node tools/art/paint.mjs bastogne:3.6:1 celles:0.6:0
// Each argument is battle[:yaw[:n]]: n picks the n-th best group of armour to stand in front of, or names a type of unit. Needs Playwright with Chromium.
// Writes public/art/<battle>.jpg, 640 by 360. Look at the result and try another yaw or n if a tree or a house is in the way.
import { createServer } from 'node:http';
import { createReadStream, existsSync, mkdirSync, statSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { extname, join } from 'node:path';

const { chromium } = createRequire(import.meta.url)('playwright');
const root = new URL('../../', import.meta.url).pathname, out = join(root, 'out'), art = join(root, 'public/art');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.css': 'text/css', '.woff2': 'font/woff2' };
const server = createServer((q, r) => {
  let f = join(out, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html';
  if (!f.startsWith(out) || !existsSync(f) || statSync(f).isDirectory()) { r.statusCode = 404; return r.end(); }
  r.setHeader('content-type', TYPES[extname(f)] || 'text/plain'); createReadStream(f).pipe(r);
}).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage({ viewport: { width: 640, height: 360 } });
page.on('pageerror', (e) => console.error(e.message));
const ready = async () => { await page.waitForFunction(() => window.hardground && !hardground.loading, null, { timeout: 60000 }); await page.evaluate(() => { const s = hardground.stage; s.auto = false; s.calm = true; s.step(0.05); }); };
await page.goto(`http://localhost:${server.address().port}/`); await page.addStyleTag({ content: '.menu, .labels { display: none !important } canvas { visibility: visible !important }' }); await page.waitForFunction(() => window.hardground); mkdirSync(art, { recursive: true });

for (const arg of process.argv.slice(2)) {
  const [scn, yaw = 0.6, n = 0] = arg.split(':');
  await page.evaluate((k) => { hardground.stage.auto = false; return hardground.showTitle(k, true); }, scn); await ready();
  const type = await page.evaluate(async ([yaw, n]) => {
    const s = hardground.stage, units = [...s.pieces.views.values()].map((v) => v.u), armour = (u) => ['tank', 'at', 'recon'].includes(u.cls) || /_(t34|t26|bt|kv|su|is|tiger|pz|panther|stug|m4|m5|m10|m18|m36|hetzer|char|s35|h39|b1|mat|mk6|38t|7tp|cav)/.test(u.type);
    const near = (u) => units.reduce((a, v) => a + (v !== u && Math.hypot(u.x - v.x, u.y - v.y) < 3.2 ? (armour(v) ? 2 : 0.7) * (v.side !== u.side ? 1.5 : 1) : 0), 0);
    const ranked = (units.some((v) => v.type === n) ? units.filter((v) => v.type === n) : units.some(armour) ? units.filter(armour) : units).sort((a, b) => near(b) - near(a)), u = ranked[Math.min(+n || 0, ranked.length - 1)];
    s.spin = false; s.flags.group.visible = false; s.land.uGrid.value = 0; s.land.show(() => [0, 0, 0]);
    Object.assign(s.view, { x: (u.x + (u.y & 1) / 2 + 0.5) * 10, z: (u.y * Math.sqrt(3) / 2 + 0.577) * 10, d: 19, yaw, tilt: 0.34 });
    for (let i = 0; i < 9; i++) { s.step(0.08, false); await new Promise((r) => setTimeout(r, 40)); } s.step(0.08); s.step(0.08); return u.type;
  }, [+yaw, n]);
  const shot = (await page.screenshot({ type: 'png' })).toString('base64');
  // a little lighter than the game, so that it reads as a small picture
  const jpg = await page.evaluate(async (b) => { const i = new Image(); i.src = 'data:image/png;base64,' + b; await i.decode(); const c = document.createElement('canvas'); c.width = 640; c.height = 360; const g = c.getContext('2d'); g.filter = 'brightness(1.05) saturate(0.95) contrast(1.08)'; g.drawImage(i, 0, 0); return c.toDataURL('image/jpeg', 0.78).split(',')[1]; }, shot);
  writeFileSync(join(art, scn + '.jpg'), Buffer.from(jpg, 'base64')); console.log(scn, type);
}
await browser.close(); server.close();
