// Bygger fall/ + motor/ till ut/. Användning: node motor/bygg.mjs [--bara=bild|print|webb]
import fs from 'node:fs'; import path from 'node:path'; import { webcrypto as wc } from 'node:crypto';
import QR from 'qrcode';
import { fall, BASE, url, walk, lista, webblasare, koder, norm, huvud, varianter, varld } from './gemensamt.mjs';
const bara = (process.argv.find(a => a.startsWith('--bara=')) || '').slice(7), vill = s => !bara || bara === s;
const w = (f, s) => { fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, s); };
if (!bara) fs.rmSync('ut', { recursive: true, force: true });

// Typsnitt: alla @fontsource-paket i package.json
const NAMN = { 'source-serif-4': 'Source Serif 4' }; let css = '';
for (const k of Object.keys(JSON.parse(fs.readFileSync('package.json')).devDependencies).filter(k => k.startsWith('@fontsource/')).map(k => k.slice(12))) for (const v of [400, 700]) {
  const f = `${k}-latin-${v}-normal.woff2`, p = `node_modules/@fontsource/${k}/files/${f}`; if (!fs.existsSync(p)) continue;
  w('ut/lib/fonts/' + f, fs.readFileSync(p));
  css += `@font-face{font-family:'${NAMN[k] || k.split('-').map(x => x[0].toUpperCase() + x.slice(1)).join(' ').replace(' Into ', ' Into ')}';font-weight:${v};font-display:swap;src:url(fonts/${f}) format('woff2')}\n`;
}
w('ut/lib/fonts.css', css);
const abs = css.replaceAll('url(fonts/', `url(${url('ut/lib/fonts')}/`);
const b = await webblasare(), klar = p => p.evaluate(() => document.fonts.ready.then(() => 0)); fs.mkdirSync('build/bild', { recursive: true });
const parallellt = async (l, n, f) => { const k = [...l]; await Promise.all(Array.from({ length: n }, async () => { while (k.length) await f(k.shift()); })); };

if (vill('bild')) await parallellt(lista('fall/art', '.html'), 4, async f => {
  const src = fs.readFileSync('fall/art/' + f, 'utf8'), m = src.match(/size:\s*(\d+)x(\d+)/) || [0, 1200, 900], ut = `build/bild/${f.replace('.html', '.jpg')}`;
  if (fs.existsSync(ut) && fs.statSync(ut).mtimeMs > fs.statSync('fall/art/' + f).mtimeMs) return;
  const tmp = `build/bild/_${f}`; w(tmp, `<!doctype html><meta charset=utf-8><style>${abs}body{margin:0;overflow:hidden}</style>${src}`);
  const p = await b.newPage({ viewport: { width: +m[1], height: +m[2] } }); await p.goto(url(tmp)); await klar(p); await p.waitForTimeout(150);
  await p.screenshot({ path: ut, type: 'jpeg', quality: 80 }); await p.close(); fs.unlinkSync(tmp);
});
const saknas = new Set();
const bild = n => { const p = `build/bild/${n}.jpg`; if (fs.existsSync(p)) return 'data:image/jpeg;base64,' + fs.readFileSync(p, 'base64');
  saknas.add(n); return 'data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="400" height="300"><rect width="400" height="300" fill="#aaa"/></svg>'); };
const subst = async s => {
  s = s.replace(/\{\{fall:([\w.]+)\}\}/g, (_, k) => k.split('.').reduce((o, x) => o?.[x], fall) ?? '').replace(/\{\{art:([\w-]+)\}\}/g, (_, n) => bild(n)).replace(/\{\{url:([^}]*)\}\}/g, (_, p) => BASE + p);
  for (const m of new Set(s.match(/\{\{qr:[^}]*\}\}/g) || [])) s = s.replaceAll(m, 'data:image/svg+xml,' + encodeURIComponent(await QR.toString(BASE + m.slice(5, -2), { type: 'svg', margin: 1 })));
  return s;
};
const kryptera = async (kod, text) => {
  const s = wc.getRandomValues(new Uint8Array(16)), i = wc.getRandomValues(new Uint8Array(12));
  const k0 = await wc.subtle.importKey('raw', new TextEncoder().encode(norm(kod)), 'PBKDF2', false, ['deriveKey']);
  const k = await wc.subtle.deriveKey({ name: 'PBKDF2', salt: s, iterations: 120000, hash: 'SHA-256' }, k0, { name: 'AES-GCM', length: 256 }, false, ['encrypt']);
  const c = await wc.subtle.encrypt({ name: 'AES-GCM', iv: i }, k, new TextEncoder().encode(text)), e = x => Buffer.from(x).toString('base64');
  return { s: e(s), i: e(i), c: e(c) };
};
const las = async (id, text, kod = koder[id]) => { // varianter av koden låser upp huvudkoden, som låser upp innehållet
  const d = await kryptera(kod, text), v = varianter[id.replace('varld-', 'kuvert-')] || []; if (v.length) d.v = await Promise.all(v.map(k => kryptera(k, norm(kod))));
  w(`ut/data/${id}.js`, `(window.LOCKED=window.LOCKED||{})[${JSON.stringify(id)}]=${JSON.stringify(d)};`);
};
let varningar = 0; const varna = t => { varningar++; console.warn('VARNING: ' + t); };

if (vill('print')) {
  const pcss = fs.readFileSync('motor/print.css', 'utf8'), sida = h => `<!doctype html><html lang=sv><meta charset=utf-8><style>${abs}${pcss}</style>${h}`;
  for (const k of [...fall.kuvert, { id: 'guide' }]) {
    const docs = []; for (const f of lista('fall/print/' + k.id, '.html')) { const h = await subst(fs.readFileSync(`fall/print/${k.id}/${f}`, 'utf8')); docs.push({ id: f.replace('.html', ''), title: (h.match(/title:\s*(.*?)\s*-->/) || [0, f])[1], html: h }); }
    if (!docs.length) { if (k.id !== 'guide') varna(`${k.namn} är tomt`); continue; }
    for (const d of docs) w(`build/print/${k.id}-${d.id}.html`, sida(d.html));
    await parallellt(docs, 4, async d => { const p = await b.newPage(); await p.goto(url(`build/print/${k.id}-${d.id}.html`)); await klar(p);
      const fel = await p.evaluate(() => [...document.querySelectorAll('.sheet')].map((s, i) => { const r = s.getBoundingClientRect(), fot = s.querySelector('.pfoot')?.getBoundingClientRect().top ?? r.bottom; let o = s.scrollHeight - s.clientHeight;
        if (!s.classList.contains('bleed')) for (const c of s.children) if (!c.matches('.pfoot,.stamp,style') && getComputedStyle(c).position !== 'absolute') o = Math.max(o, c.getBoundingClientRect().bottom - fot);
        return o > 1 ? `blad ${i + 1}: +${Math.round(o)}px` : 0; }).filter(Boolean));
      if (fel.length) varna(`${k.id}/${d.id} svämmar över (${fel.join(', ')})`); await p.close(); });
    w(`build/print/${k.id}.html`, sida(docs.map(d => d.html).join('\n')));
    const p = await b.newPage(); await p.goto(url(`build/print/${k.id}.html`)); await klar(p); fs.mkdirSync('build/pdf', { recursive: true });
    await p.pdf({ path: `build/pdf/${k.id}.pdf`, preferCSSPageSize: true, printBackground: true }); await p.close();
    if (k.id === 'guide') continue; // guiden innehåller lösningen och hamnar bara i build/pdf
    const data = { css: pcss, docs };
    if (k.kod) await las('kuvert-' + k.id, JSON.stringify(data));
    else { w(`ut/data/kuvert-${k.id}.js`, `(window.KUVERT=window.KUVERT||{})[${JSON.stringify(k.id)}]=${JSON.stringify(data)};`); w(`ut/pdf/${k.id}.pdf`, fs.readFileSync(`build/pdf/${k.id}.pdf`)); }
  }
}
if (vill('webb')) {
  const { kod: _k, ...mob } = fall.mobil || {}; // bara det spelaren får se: inga koder, svar eller slutsatser
  const pub = { titel: fall.titel, slug: fall.slug, ingress: fall.ingress, regler: fall.regler, mobil: fall.mobil ? mob : null, platsen: fall.platsen || null, forhoren: fall.forhoren || null, varld: fall.kuvert.map(k => k.id).filter(varld), personer: fall.personer.map(({ id, namn, roll }) => ({ id, namn, roll })),
    kuvert: fall.kuvert.map(({ kod, ...k }) => ({ ...k, last: !!kod, siffror: /^\d+$/.test(huvud(kod) || '') })), atal: fall.atal.map(({ svar, ...q }) => q) };
  w('ut/data/fall.js', `window.FALL=${JSON.stringify(pub)};window.PORTRATT=${JSON.stringify(Object.fromEntries(fall.personer.map(p => [p.id, bild(p.bild || 'portratt-' + p.id)])))};`);
  w('ut/om.json', JSON.stringify({ titel: fall.titel, slug: fall.slug, kort: fall.kort || fall.ingress[0] }));
  for (const rot of ['motor/site', 'fall/site']) for (const f of walk(rot)) { const r = path.relative(rot, f); if (!fall.mobil && r.startsWith('mobil') || !fall.platsen && r.startsWith('plats' + path.sep) || !fall.forhoren && r.startsWith('forhor' + path.sep)) continue;
    f.endsWith('.html') ? w('ut/' + r, await subst(await subst(fs.readFileSync(f, 'utf8')))) : w('ut/' + r, fs.readFileSync(f)); }
  // fall/varld/<kuvert>/*.json: rum, beslag och förhör. Öppna delar läggs i base64, låsta krypteras med kuvertets kod
  for (const k of fall.kuvert) { const v = varld(k.id); if (!v) continue; const t = JSON.stringify(v);
    if (k.kod) await las('varld-' + k.id, t, huvud(k.kod)); else w(`ut/data/varld-${k.id}.js`, `(window.VARLD=window.VARLD||{})[${JSON.stringify(k.id)}]=${JSON.stringify(Buffer.from(t).toString('base64'))};`); }
  if (fall.forhoren) for (const f of lista('build/bild', '.jpg').filter(f => f.startsWith('min-'))) w('ut/forhor/bild/' + f, fs.readFileSync('build/bild/' + f));
  // fall/data/<sida>.json blir <sida>/data.js, base64-kodad så att den inte läses av misstag
  for (const f of lista('fall/data', '.json')) w(`ut/${f.slice(0, -5)}/data.js`, `window.DATA=${JSON.stringify(Buffer.from(JSON.stringify(JSON.parse(fs.readFileSync('fall/data/' + f, 'utf8')))).toString('base64'))};`);
  for (const id of Object.keys(koder)) { if (id.startsWith('kuvert-')) continue; const f = `fall/locked/${id === 'lasta-atal' ? 'epilog' : id}.html`; if (!fs.existsSync(f)) { varna('saknar ' + f); continue; } await las(id, await subst(fs.readFileSync(f, 'utf8'))); }
}
await b.close();
if (saknas.size) varna('bilder saknas: ' + [...saknas].join(', '));
console.log(`Klart (${bara || 'allt'}), ${varningar} varningar.`);
