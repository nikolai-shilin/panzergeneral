// Packs the game into one HTML file, dist/saltmarch.html, that opens by double-click.
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
const read = (f) => readFileSync(new URL('../' + f, import.meta.url), 'utf8');
const mods = ['data', 'engine', 'ai', 'map', 'pieces', 'effects', 'ui'];
const js = mods.map((m) => {
  const names = [];
  const src = read(`src/${m}.js`)
    .replace(/^import \* as (\w+) from '\.\/(\w+)\.js';$/gm, 'const $1 = $$$2;')
    .replace(/^import (\{[^}]+\}) from '\.\/(\w+)\.js';$/gm, 'const $1 = $$$2;')
    .replace(/^export (const|function\*?|let) ?(\w+)/gm, (_, k, n) => { names.push(n); return `${k} ${n}`; });
  if (/^(import|export) /m.test(src)) throw new Error('unhandled import or export in ' + m);
  return `const $${m} = (() => {\n${src}\nreturn { ${names.join(', ')} };\n})();`;
}).join('\n').replace(/<\/script/g, '<\\/script');
const html = read('index.html')
  .replace('<link rel="stylesheet" href="style.css">', () => `<style>\n${read('style.css')}</style>`)
  .replace('<script type="module" src="src/ui.js"></script>', () => `<script>\n'use strict';\n${js}\n</script>`);
mkdirSync(new URL('../dist/', import.meta.url), { recursive: true });
writeFileSync(new URL('../dist/saltmarch.html', import.meta.url), html);
console.log(`dist/saltmarch.html ${(html.length / 1024).toFixed(0)} KB`);
