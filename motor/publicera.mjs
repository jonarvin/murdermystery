// Lägger det byggda fallet (ut/) i grenen webb under /<slug>/ och uppdaterar startsidan.
// node motor/publicera.mjs [--testa] [--trailer="Rad: värde"]...   (--testa: gör allt utom push)
import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process';
import { fall, BASE } from './gemensamt.mjs';
const git = (...a) => execFileSync('git', a, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] }).trim(), T = path.resolve('build/webb');
if (!fs.existsSync('ut/om.json')) throw new Error('Bygg först: npm run bygg');
if (!/^[a-z0-9-]+$/.test(fall.slug)) throw new Error('Ogiltig slug i fall.json');
fs.rmSync(T, { recursive: true, force: true }); git('worktree', 'prune');
let finns = false; try { git('fetch', 'origin', 'webb'); finns = true; } catch (e) { if (!/couldn't find remote ref/i.test(String(e.stderr))) throw e; }
git('worktree', 'add', '--detach', T, finns ? 'FETCH_HEAD' : 'HEAD');
const g = (...a) => git('-C', T, ...a);
if (!finns) { try { git('branch', '-D', 'webb-ny'); } catch {} g('checkout', '--orphan', 'webb-ny'); g('rm', '-rfq', '.'); }
fs.rmSync(path.join(T, fall.slug), { recursive: true, force: true }); fs.cpSync('ut', path.join(T, fall.slug), { recursive: true });
fs.writeFileSync(path.join(T, '.nojekyll'), '');
const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
const fallen = fs.readdirSync(T).filter(d => fs.existsSync(path.join(T, d, 'om.json'))).map(d => JSON.parse(fs.readFileSync(path.join(T, d, 'om.json')))).sort((a, b) => a.titel.localeCompare(b.titel, 'sv'));
fs.writeFileSync(path.join(T, 'index.html'), fs.readFileSync('motor/startsida.html', 'utf8').replace('<!--FALL-->', fallen.map(f => `<li><a href="${f.slug}/"><b>${esc(f.titel)}</b><span>${esc(f.kort)}</span></a></li>`).join('\n')));
g('add', '-A');
if (!g('status', '--porcelain')) console.log('Inget nytt att publicera.');
else { const tr = process.argv.filter(a => a.startsWith('--trailer=')).flatMap(a => ['--trailer', a.slice(10)]); g('commit', '-qm', `Publicera ${fall.titel}`, ...tr);
  if (process.argv.includes('--testa')) console.log('Test klart, inget pushat. Resultat: ' + T); else { g('push', 'origin', 'HEAD:refs/heads/webb'); g('checkout', '-q', '--detach'); try { git('branch', '-D', 'webb-ny'); } catch {} console.log('Publicerat: ' + BASE); } }
