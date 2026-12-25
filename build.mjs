// OBS: innehåller spelets koder (spoiler).
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
import { webcrypto as wc } from 'node:crypto'; import { pathToFileURL } from 'node:url';
import QR from 'qrcode';
const { chromium } = createRequire('/opt/node-tools/node_modules/')('playwright');
const BASE = (process.env.BASE_URL || 'https://jonarvin.github.io/murdermystery/').replace(/\/?$/, '/');
const only = (process.argv.find(a => a.startsWith('--only=')) || '').slice(7);
const want = s => !only || only === s;
const CODES = {
  mobil: '1409', kuvertb: '1409', anteckning: 'SJHL', deposition: 'VENDELA38',
  svar1: 'CECILIABRANDT', svar2: '0341', svar3: 'NORLING', epilog: 'CECILIABRANDT0341NORLING',
};
const ls = (d, e) => fs.existsSync(d) ? fs.readdirSync(d).filter(f => f.endsWith(e)).sort() : [];
const mk = d => fs.mkdirSync(d, { recursive: true });
const w = (f, s) => { mk(path.dirname(f)); fs.writeFileSync(f, s); };
const walk = d => fs.readdirSync(d, { withFileTypes: true }).flatMap(e => e.isDirectory() ? walk(path.join(d, e.name)) : [path.join(d, e.name)]);

// Typsnitt
const FAM = { 'homemade-apple':'Homemade Apple', caveat:'Caveat', 'dancing-script':'Dancing Script', 'permanent-marker':'Permanent Marker', 'patrick-hand':'Patrick Hand', 'shadows-into-light':'Shadows Into Light', 'rock-salt':'Rock Salt', kalam:'Kalam', 'special-elite':'Special Elite', 'courier-prime':'Courier Prime', 'source-serif-4':'Source Serif 4', inter:'Inter', 'playfair-display':'Playfair Display', oswald:'Oswald' };
let css = ''; mk('docs/lib/fonts');
for (const [k, n] of Object.entries(FAM)) for (const wt of [400, 700]) {
  const f = `${k}-latin-${wt}-normal.woff2`, p = `node_modules/@fontsource/${k}/files/${f}`;
  if (!fs.existsSync(p)) continue;
  fs.copyFileSync(p, `docs/lib/fonts/${f}`);
  css += `@font-face{font-family:'${n}';font-weight:${wt};font-display:swap;src:url(fonts/${f}) format('woff2')}\n`;
}
w('docs/lib/fonts.css', css);
const fontAbs = css.replaceAll('url(fonts/', `url(${pathToFileURL(path.resolve('docs/lib/fonts'))}/`);

const browser = await chromium.launch();
mk('build/art'); mk('build/print');
if (want('art')) for (const f of ls('src/art', '.html')) {
  const src = fs.readFileSync('src/art/' + f, 'utf8'), m = src.match(/size:\s*(\d+)x(\d+)/) || [0, 1200, 900];
  const out = `build/art/${f.replace('.html', '.jpg')}`;
  if (fs.existsSync(out) && fs.statSync(out).mtimeMs > fs.statSync('src/art/' + f).mtimeMs) continue;
  const tmp = `build/art/_${f}`; w(tmp, `<!doctype html><meta charset=utf-8><style>${fontAbs}body{margin:0;overflow:hidden}</style>${src}`);
  const pg = await browser.newPage({ viewport: { width: +m[1], height: +m[2] } });
  await pg.goto(pathToFileURL(path.resolve(tmp)).href); await pg.evaluate(() => document.fonts.ready.then(() => 0)); await pg.waitForTimeout(150);
  await pg.screenshot({ path: out, type: 'jpeg', quality: 80 }); await pg.close(); fs.unlinkSync(tmp);
}
const missing = new Set();
const art = n => { const p = `build/art/${n}.jpg`; if (fs.existsSync(p)) return 'data:image/jpeg;base64,' + fs.readFileSync(p, 'base64');
  missing.add(n); return 'data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="400" height="300"><rect width="400" height="300" fill="#aaa"/></svg>'); };
const subst = async s => {
  s = s.replace(/\{\{art:([\w-]+)\}\}/g, (_, n) => art(n)).replace(/\{\{url:([^}]*)\}\}/g, (_, p) => BASE + p);
  for (const m of new Set(s.match(/\{\{qr:[^}]*\}\}/g) || []))
    s = s.replaceAll(m, 'data:image/svg+xml,' + encodeURIComponent(await QR.toString(BASE + m.slice(5, -2), { type: 'svg', margin: 1 })));
  return s;
};
const enc = async (id, text) => {
  const s = wc.getRandomValues(new Uint8Array(16)), i = wc.getRandomValues(new Uint8Array(12));
  const base = await wc.subtle.importKey('raw', new TextEncoder().encode(CODES[id]), 'PBKDF2', false, ['deriveKey']);
  const key = await wc.subtle.deriveKey({ name: 'PBKDF2', salt: s, iterations: 120000, hash: 'SHA-256' }, base, { name: 'AES-GCM', length: 256 }, false, ['encrypt']);
  const c = await wc.subtle.encrypt({ name: 'AES-GCM', iv: i }, key, new TextEncoder().encode(text));
  const b = x => Buffer.from(x).toString('base64');
  w(`docs/data/${id}.js`, `(window.LOCKED=window.LOCKED||{})[${JSON.stringify(id)}]=${JSON.stringify({ s: b(s), i: b(i), c: b(c) })};`);
};
const printCss = fs.readFileSync('src/print/print.css', 'utf8');
const docsOf = async d => { const r = []; for (const f of ls('src/print/' + d, '.html')) {
  const s = await subst(fs.readFileSync(`src/print/${d}/${f}`, 'utf8'));
  r.push({ id: f.replace('.html', ''), title: (s.match(/title:\s*(.*?)\s*-->/) || [0, f])[1], html: s }); } return r; };
if (want('print')) {
  const A = await docsOf('a'), B = await docsOf('b'), G = await docsOf('guide');
  for (const [k, docs, name] of [['a', A, 'Kuvert-A'], ['b', B, 'Kuvert-B'], ['guide', G, 'Spelledarguide']]) {
    if (!docs.length) continue;
    const page = h => `<!doctype html><html lang=sv><meta charset=utf-8><title>${name}</title><style>${fontAbs}${printCss}</style>${h}`;
    for (const d of docs) w(`build/print/${k}-${d.id}.html`, page(d.html));
    w(`build/print/${name}.html`, page(docs.map(d => d.html).join('\n')));
    const pg = await browser.newPage(); await pg.goto(pathToFileURL(path.resolve(`build/print/${name}.html`)).href); await pg.evaluate(() => document.fonts.ready.then(() => 0));
    for (const d of docs) { const p2 = await browser.newPage(); await p2.goto(pathToFileURL(path.resolve(`build/print/${k}-${d.id}.html`)).href); await p2.evaluate(() => document.fonts.ready.then(() => 0));
      const bad = await p2.evaluate(() => [...document.querySelectorAll('.sheet')].map((s, i) => {
        const r = s.getBoundingClientRect(), foot = s.querySelector('.pfoot')?.getBoundingClientRect().top ?? r.bottom;
        let o = s.scrollHeight - s.clientHeight;
        if (!s.classList.contains('bleed')) for (const c of s.children) if (!c.matches('.pfoot,.stamp,style') && getComputedStyle(c).position !== 'absolute') o = Math.max(o, c.getBoundingClientRect().bottom - foot);
        return o > 1 ? `blad ${i + 1}: +${Math.round(o)}px` : 0; }).filter(Boolean));
      if (bad.length) console.warn(`SVÄMMAR ÖVER ${k}/${d.id}: ${bad.join(', ')}`); await p2.close(); }
    mk('build/pdf'); await pg.pdf({ path: `build/pdf/${name}.pdf`, preferCSSPageSize: true, printBackground: true }); await pg.close();
  }
  mk('docs/pdf'); if (A.length) fs.copyFileSync('build/pdf/Kuvert-A.pdf', 'docs/pdf/Kuvert-A.pdf');
  // Kuvert A öppet, kuvert B krypterat: JSON {css, docs:[{id,title,html}], pdf: base64}
  w('docs/data/kuverta.js', `window.KUVERT_A=${JSON.stringify({ css: printCss, docs: A })};`);
  await enc('kuvertb', JSON.stringify({ css: printCss, docs: B, pdf: B.length ? fs.readFileSync('build/pdf/Kuvert-B.pdf', 'base64') : '' }));
}
if (want('site')) {
  for (const f of walk('src/site')) { const o = path.join('docs', path.relative('src/site', f)); mk(path.dirname(o));
    if (f.endsWith('.html')) w(o, await subst(fs.readFileSync(f, 'utf8'))); else fs.copyFileSync(f, o); }
  for (const id of Object.keys(CODES)) { if (id === 'kuvertb') continue;
    const p = `src/locked/${id}.html`; await enc(id, id.startsWith('svar') ? 'ok' : fs.existsSync(p) ? await subst(fs.readFileSync(p, 'utf8')) : '<p>Saknas</p>'); }
  w('docs/.nojekyll', '');
}
await browser.close();
// Kopiera spelet till rotmappen, som GitHub Pages publicerar (se _config.yml)
for (const f of fs.readdirSync('docs')) if (f !== '.nojekyll') { fs.rmSync(f, { recursive: true, force: true }); fs.cpSync('docs/' + f, f, { recursive: true }); }
if (missing.size) console.warn('Saknad art:', [...missing].join(', '));
console.log('Klart', only || 'allt');
