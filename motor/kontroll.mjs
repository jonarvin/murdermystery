// Automatisk kontroll av ett byggt fall (ut/). Skriver aldrig ut koder eller svar. Avslutas med felkod om något är trasigt.
import fs from 'node:fs'; import path from 'node:path';
import http from 'node:http';
import { fall, url, walk, webblasare, koder, norm, huvud, varianter, varld } from './gemensamt.mjs'; import { graf } from './graf.mjs';
const fel = [], obs = [];
// 1. Klartextläckor och kvarglömda tokens
for (const f of walk('ut').filter(f => /\.(html|js|css|json)$/.test(f))) {
  const t = fs.readFileSync(f, 'utf8').replace(/data:[a-z+/]+[;,][^"')\s]*/g, '').replace(/"[A-Za-z0-9+/=]{200,}"/g, '""');
  if (/\{\{(art|url|qr|fall):/.test(t)) fel.push(`${f}: ej ersatt token`);
  for (const [id, k] of Object.entries(koder)) if (norm(k).length > 3 && new RegExp(`(?<![\\w#.])${k.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}(?![\\w])`, 'i').test(t)) obs.push(`${f}: koden till "${id}" förekommer i klartext (rätt om den ska gå att hitta där)`);
  if (f.endsWith('.html')) for (const m of t.matchAll(/(?:href|src)="([^"#:?]+)(?:[#?][^"]*)?"/g)) { const m2 = path.join(path.dirname(f), m[1]); if (!fs.existsSync(m2.endsWith('/') ? m2 + 'index.html' : m2)) fel.push(`${f}: trasig länk ${m[1]}`); }
}
// 2. Behövs varje del? Varje fas efter den första ska bära minst en nödvändig slutsats som inte går att nå tidigare.
const faser = fall.faser || [], S = fall.slutsatser || [];
if (!S.length) obs.push('fall.json saknar "slutsatser": det går inte att kontrollera att varje del behövs');
else { const nr = Object.fromEntries(faser.map((f, i) => [f, i]));
  for (const s of S) for (const f of s.faser) if (!(f in nr)) fel.push(`slutsats ${s.id}: okänd fas ${f}`);
  faser.forEach((f, i) => { if (i && !S.some(s => s.nodvandig && Math.min(...s.faser.map(x => nr[x])) === i)) fel.push(`Fasen "${f}" behövs inte: ingen nödvändig slutsats kräver den`); });
  fall.atal.forEach((q, i) => { if (!S.some(s => s.nodvandig && (s.svarar || []).includes(i + 1))) fel.push(`Åtalsfråga ${i + 1} har ingen slutsats som leder till svaret`); });
  const sist = Math.max(...S.filter(s => s.nodvandig && s.svarar?.length).map(s => Math.min(...s.faser.map(x => nr[x])))); if (sist < faser.length - 1) fel.push(`Åtalet går att vinna redan i fasen "${faser[sist]}"`); }
// 3. Ledtrådar
const lt = 'fall/data/ledtradar.json'; if (!fs.existsSync(lt)) fel.push('ledtradar.json saknas'); else for (const d of JSON.parse(fs.readFileSync(lt)).delar) for (const p of d.problem) if (p.steg.length < 3) obs.push(`ledtråden "${p.id}" har färre än tre steg`);
// Brottsplatsen och förhören: går allt att nå?
const G = graf(); fel.push(...G.fel); obs.push(...G.obs);
// 4. Webbläsaren: alla sidor i mobilbredd, alla lås, alla dokument, åtalet
const b = await webblasare(), ctx = await b.newContext({ viewport: { width: 360, height: 700 } });
const ny = async n => { const p = await ctx.newPage(); p.setDefaultTimeout(15000); p.on('pageerror', e => fel.push(`${n}: skriptfel ${e.message}`)); return p; };
await Promise.all([
  ...walk('ut').filter(f => f.endsWith('.html')).map(async f => { const p = await ny(f); await p.goto(url(f)); await p.waitForTimeout(400); const o = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); if (o > 1) fel.push(`${f}: ${o}px för bred i mobil`); await p.close(); }),
  (async () => { const p = await ny('lås'); await p.goto(url('ut/index.html')); for (const [id, k] of Object.entries(koder)) { if (!fs.existsSync(`ut/data/${id}.js`)) { fel.push(`låset ${id} saknar data`); continue; }
    await p.addScriptTag({ url: url(`ut/data/${id}.js`) }); const [r, n] = await p.evaluate(async ([i, k, v]) => [(await Promise.all([k, ...v].map(x => unlock(i, x)))).every(x => x !== null), (await unlock(i, k + 'X')) !== null], [id, k, varianter[id] || []]); if (!r || n) fel.push(`låset ${id} fungerar inte`); } await p.close(); })(),
  (async () => { const p = await ny('läsaren'); await p.goto(url('ut/index.html'));
    await p.evaluate(([s, k]) => k.forEach(([i, c]) => localStorage.setItem(`${s}:kuvert-${i}`, c)), [fall.slug, fall.kuvert.filter(k => k.kod).map(k => [k.id, norm(huvud(k.kod))])]); await p.reload();
    for (const k of fall.kuvert) { await p.locator(`[data-open=${k.id}]:visible:not([disabled])`).waitFor(); await p.evaluate(h => { location.hash = h; }, `#${k.id}/1`); await p.locator('#r-sel').waitFor(); const n = await p.locator('#r-sel option').count();
      for (let i = 0; i < n; i++) { await p.selectOption('#r-sel', { index: i }); await p.waitForTimeout(300);
        const o = await p.evaluate(() => { const d = document.getElementById('r-frame').contentDocument, w = d.documentElement.clientWidth; return d.documentElement.classList.contains('flow') && [...d.querySelectorAll('.sheet *')].filter(x => !x.closest('table,svg,pre') && x.getBoundingClientRect().right > w + 2).length; });
        if (o) fel.push(`kuvert ${k.id}, handling ${i + 1}: ${o} element går utanför i textläget`); } await p.click('#r-close'); } await p.close(); })(),
  (async () => { const p = await ny('åtalet'); await p.goto(url('ut/atal/index.html')); await p.click('#redo');
    const fyll = async ratt => { for (const [i, q] of fall.atal.entries()) { if (q.typ === 'person' || q.typ === 'val') { const v = q.typ === 'person' ? fall.personer.map(x => x.namn) : q.alternativ; if (!v.includes(q.svar)) return fel.push(`åtalsfråga ${i + 1}: svaret finns inte bland alternativen`); await p.locator(`[name=q${i}]`).nth(ratt ? v.indexOf(q.svar) : v.findIndex(x => x !== q.svar)).check({ force: true }); } else await p.fill('#q' + i, ratt ? q.svar : q.typ === 'tid' ? '00:00' : 'fel'); } await p.click('#prova'); };
    await fyll(false); await p.waitForFunction(() => /håller inte/.test(document.getElementById('res').textContent)); await fyll(true); await p.locator('#efter').waitFor(); await p.close(); })().catch(e => fel.push('åtalet: ' + e.message.split('\n')[0])),
  ...(fall.mobil ? [(async () => { const p = await ny('mobilen'); await p.goto(url('ut/mobil/index.html')); await p.locator('.unlockbtn').click(); for (const c of fall.mobil.kod) await p.keyboard.press(c); await p.waitForFunction(k => localStorage.getItem(k), fall.slug + ':mobil');
    for (const a of ['meddelanden', 'samtal', 'bilder', 'mejl', 'anteckningar', 'kalender', 'rost', 'halsa']) { await p.evaluate(a => { location.hash = '#/' + a; dispatchEvent(new PopStateEvent('popstate')); }, a); await p.waitForTimeout(80); if (!await p.locator('#screen h1').count()) fel.push('mobilen: appen ' + a + ' öppnas inte'); } await p.close(); })().catch(e => fel.push('mobilen: ' + e.message.split('\n')[0]))] : []),
]);
// 5. Brottsplatsen och förhörsrummet körs över http, eftersom WebGL inte får läsa bilder från file://
if (G.rum) { const TYP = { html: 'text/html', js: 'text/javascript', css: 'text/css', webp: 'image/webp', jpg: 'image/jpeg', woff2: 'font/woff2' };
  const s = http.createServer((q, r) => { const f = path.join('ut', decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TYP[f.split('.').pop()] || 'application/octet-stream' }); r.end(fs.readFileSync(f)); }); await new Promise(ok => s.listen(0, ok)); const U = `http://localhost:${s.address().port}/`;
  const c2 = await b.newContext({ viewport: { width: 390, height: 844 } }), sid = async n => { const p = await c2.newPage(); p.setDefaultTimeout(20000); p.on('pageerror', e => fel.push(`${n}: skriptfel ${e.message}`)); p.on('response', r => { if (r.status() >= 400 && !/favicon/.test(r.url())) fel.push(`${n}: saknas ${new URL(r.url()).pathname}`); }); return p; };
  try { let p = await sid('platsen'); await p.goto(U + 'index.html'); await p.evaluate(([s, k, n]) => { k.forEach(([i, c]) => localStorage.setItem(`${s}:kuvert-${i}`, c)); localStorage.setItem(s + ':beslag', JSON.stringify(n)); }, [fall.slug, fall.kuvert.filter(k => k.kod).map(k => [k.id, norm(huvud(k.kod))]), G.beslag]);
    if (fall.platsen) { await p.goto(U + 'plats/index.html'); await p.waitForFunction(() => window.PLATS?.rum && document.getElementById('laddar').hidden);
      for (const id of await p.evaluate(() => PLATS.V.rum.map(r => r.id))) { await p.evaluate(id => PLATS.gaTill(id), id); await p.waitForFunction(id => PLATS.rum.id === id && document.getElementById('laddar').hidden, id);
        for (const [i, lagen] of await p.evaluate(() => PLATS.rum.punkter.map((p, i) => [i, Object.keys(p.lagen)]))) for (const l of lagen) { const o = await p.evaluate(async ([i, l]) => { const q = PLATS.rum.punkter[i]; PLATS.titta(q, l); const n = document.getElementById('nara'); await Promise.all([...n.querySelectorAll('img')].map(x => x.decode().catch(() => {}))); await new Promise(r => setTimeout(r, 30)); return [n.scrollWidth - n.clientWidth, !!document.querySelector('.kortlager'), !!q.lagen[l].apparat && !n.querySelector('.apparat').childElementCount]; }, [i, l]); if (o[0] > 1) fel.push(`${id}, punkt ${i + 1}: ${o[0]}px för bred`); if (o[2]) fel.push(`${id}, punkt ${i + 1}: apparaten är tom`); } await p.evaluate(() => document.querySelector('#nara .x')?.click()); } }
    if (fall.forhoren) for (const person of new Set(fall.kuvert.flatMap(k => (varld(k.id)?.forhor || []).map(f => f.person)))) { await p.goto(U + 'forhor/index.html#' + person); await p.reload(); await p.locator('.gor [data-f]').waitFor(); const kort = async () => { while (await p.locator('.kortlager button, [data-vidare]').count()) await p.locator('.kortlager button, [data-vidare]').last().click(); };
      for (let sista = -1, n = 0; n !== sista;) { sista = n; for (const a of await p.locator('[data-amne]:not(.gjord)').evaluateAll(x => x.map(y => y.dataset.amne))) { await p.locator(`[data-amne="${a}"]`).click(); await kort(); n++; }
        for (const k of fall.kuvert) for (const f of (varld(k.id)?.forhor || []).filter(f => f.person === person)) for (const br of f.brott || []) { await p.click('.gor [data-b]'); const q = p.locator(`[data-pastaende="${br.pastaende}"]:not(.bruten)`); if (!await q.count()) { await p.click('.gor [data-f]'); continue; } await q.first().click(); await p.locator(`.lada .post[data-nr="${[].concat(br.bevis)[0]}"]`).click(); if (!await p.locator('.gen').count()) fel.push(`${person}: genombrottet ${br.id} går inte att utlösa`); await kort(); n++; } }
      const o = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); if (o > 1) fel.push(`förhör ${person}: ${o}px för bred`); }
  } catch (e) { fel.push('platsen/förhören: ' + e.message.split('\n')[0]); } s.close(); }
await b.close();
obs.forEach(t => console.log('OBS  ' + t)); fel.forEach(t => console.log('FEL  ' + t)); console.log(fel.length ? `${fel.length} fel.` : 'Allt fungerar.'); process.exit(fel.length ? 1 : 0);
