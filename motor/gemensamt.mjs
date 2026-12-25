import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module'; import { pathToFileURL } from 'node:url';
export const norm = s => String(s).toUpperCase().replace(/[^A-ZÅÄÖ0-9]/g, '');
export const fall = JSON.parse(fs.readFileSync('fall/fall.json', 'utf8'));
export const BASE = (process.env.BASE_URL || `https://jonarvin.github.io/murdermystery/${fall.slug}/`).replace(/\/?$/, '/');
export const url = f => pathToFileURL(path.resolve(f)).href;
export const walk = d => fs.existsSync(d) ? fs.readdirSync(d, { withFileTypes: true }).flatMap(e => e.isDirectory() ? walk(path.join(d, e.name)) : [path.join(d, e.name)]) : [];
export const lista = (d, e) => fs.existsSync(d) ? fs.readdirSync(d).filter(f => f.endsWith(e)).sort() : [];
export function webblasare() { // projektets egen Playwright, annars den förinstallerade i molnmiljön
  for (const r of [path.resolve('x.js'), '/opt/node-tools/node_modules/x.js']) try { return createRequire(r)('playwright').chromium.launch(); } catch (e) { if (e.code !== 'MODULE_NOT_FOUND') throw e; }
  throw new Error('Playwright saknas: npm i -D playwright && npx playwright install chromium');
}
// Alla låsta delar och deras koder
export const koder = {
  ...(fall.mobil ? { mobil: fall.mobil.kod } : {}),
  ...Object.fromEntries(fall.kuvert.filter(k => k.kod).map(k => ['kuvert-' + k.id, k.kod])),
  ...fall.lasta, 'lasta-atal': fall.atal.map(q => norm(q.svar)).join(''),
};
