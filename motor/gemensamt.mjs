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
// En kod kan vara en lista: första är huvudkoden, övriga är varianter som också godtas
export const huvud = k => Array.isArray(k) ? k[0] : k;
export const varianter = Object.fromEntries(fall.kuvert.filter(k => Array.isArray(k.kod)).map(k => ['kuvert-' + k.id, [...new Set(k.kod.slice(1).map(norm))]]));
// Alla låsta delar och deras koder
export const koder = {
  ...(fall.mobil ? { mobil: fall.mobil.kod } : {}),
  ...Object.fromEntries(fall.kuvert.filter(k => k.kod).map(k => ['kuvert-' + k.id, huvud(k.kod)])),
  ...fall.lasta, 'lasta-atal': fall.atal.map(q => norm(q.svar)).join(''),
};
// Allt innehåll i fall/varld/<del>/ ihopslaget
export function varld(del) {
  const f = lista('fall/varld/' + del, '.json'); if (!f.length) return null; const u = { rum: [], tillagg: {}, beslag: [], forhor: [] };
  for (const n of f) { const d = JSON.parse(fs.readFileSync(`fall/varld/${del}/${n}`, 'utf8'));
    for (const k of ['rum', 'beslag', 'forhor']) u[k].push(...(d[k] || []));
    for (const [r, t] of Object.entries(d.tillagg || {})) (u.tillagg[r] ||= { punkter: [], dorrar: [] }, u.tillagg[r].punkter.push(...(t.punkter || [])), u.tillagg[r].dorrar.push(...(t.dorrar || []))); }
  return u;
}
