(() => {
const $ = id => document.getElementById(id), LS = window.FALL.slug + ':';
const get = k => { try { return localStorage.getItem(LS + k); } catch { return null; } };
const set = (k, v) => { try { localStorage.setItem(LS + k, v); } catch {} };
const load = src => new Promise((ok, no) => { const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = no; document.head.append(s); });
const env = {};
const count = n => n === 1 ? '1 handling' : n + ' handlingar';

const F = window.FALL, esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
$('ingress').innerHTML = F.ingress.map((t, i) => `<p${i ? '' : ' class="lead"'}>${esc(t)}</p>`).join('');
$('regler').innerHTML = F.regler.map(([b, t]) => `<li><b>${esc(b)}</b> ${esc(t)}</li>`).join('');

// Kuvert och beslag. Öppna kuvert läses direkt, låsta öppnas med kod.
const TEL = '<svg class="phone" viewBox="0 0 90 60" aria-hidden="true"><rect x="28" y="2" width="33" height="58" rx="5" fill="#14181d"/><rect x="31" y="7" width="27" height="46" fill="#2c3d4c"/><path d="M39 14h11M41 19h7" stroke="#cfdbe4" stroke-width="2"/><g fill="#cfdbe4"><circle cx="38" cy="32" r="1.6"/><circle cx="44.5" cy="32" r="1.6"/><circle cx="51" cy="32" r="1.6"/><circle cx="38" cy="39" r="1.6"/><circle cx="44.5" cy="39" r="1.6"/><circle cx="51" cy="39" r="1.6"/></g></svg>';
const kuvertHtml = k => `<article class="env${k.last ? ' locked' : ''}" id="env-${k.id}"><div class="flap" aria-hidden="true"></div><h3>${esc(k.namn)}</h3>
  ${k.last && k.efter ? `<div id="innan-${k.id}" hidden><p>${esc(k.textInnan || 'Öppnas senare.')}</p><div class="act"><button class="btn alt" data-visa="${k.id}">Vi har redan kommit dit</button></div></div>` : ''}
  ${k.last ? `<div id="last-${k.id}"><p>${esc(k.text)}</p><form class="code"><label for="kod-${k.id}">Kod</label><input id="kod-${k.id}" ${k.siffror ? 'inputmode="numeric"' : 'autocapitalize="characters"'} autocomplete="off" maxlength="40"><button class="btn">Bryt förseglingen</button></form><p class="msg" id="msg-${k.id}" role="status"></p></div>` : ''}
  <div id="oppen-${k.id}"${k.last ? ' hidden' : ''}><p>${esc(k.last ? k.textOppen || '' : k.text)}</p><p class="count" id="count-${k.id}">${k.last ? '' : 'Hämtar handlingarna …'}</p>
  <div class="act"><button class="btn" data-open="${k.id}"${k.last ? '' : ' disabled'}>Läs handlingarna</button>${k.last ? '' : `<a class="btn alt" href="pdf/${k.id}.pdf" download>Ladda ner PDF</a>`}</div></div></article>`;
const mobilHtml = F.mobil ? `<article class="bag"><div class="zip" aria-hidden="true"></div><h3>${esc(F.mobil.rubrik)}</h3><p>${esc(F.mobil.text)}</p>${TEL}<div class="act"><a class="btn" href="mobil/index.html">Ta fram mobilen</a></div></article>` : '';
const PLATS = '<svg class="ikon" viewBox="0 0 90 60" aria-hidden="true"><path d="M8 52V14l37-8 37 8v38" fill="#24384f"/><path d="M8 52h74L62 36H28z" fill="#3c5674"/><path d="M28 36V20h34v16" fill="#e2b13c"/><path d="M40 36V25h10v11" fill="#24384f"/><path d="M0 47l90-9" stroke="#e2b13c" stroke-width="5"/><path d="M0 47l90-9" stroke="#14181d" stroke-width="5" stroke-dasharray="6 7"/></svg>';
const SAMTAL = '<svg class="ikon" viewBox="0 0 90 60" aria-hidden="true"><path d="M45 0v9" stroke="#24384f" stroke-width="2"/><path d="M34 16a11 8 0 0 1 22 0z" fill="#24384f"/><path d="M34 17 12 46h66L56 17z" fill="#e2b13c" opacity=".45"/><path d="M10 46h70v4H10z" fill="#24384f"/><path d="M16 50v10M74 50v10" stroke="#24384f" stroke-width="3"/></svg>';
const delHtml = (d, bild, lank, knapp, k) => d ? `<article class="bag akt" id="akt-${k}"><div class="zip" aria-hidden="true"></div><h3>${esc(d.rubrik)}</h3><p>${esc(d.text)}</p>${bild}<div class="act"><a class="btn" href="${lank}">${knapp}</a></div></article>` : '';
const extra = delHtml(F.platsen, PLATS, 'plats/index.html', 'Gå in', 'plats') + delHtml(F.forhoren, SAMTAL, 'forhor/index.html', 'Till förhören', 'forhor');
$('items').innerHTML = F.kuvert.map((k, i) => kuvertHtml(k) + (i ? '' : mobilHtml + extra)).join('');

// Ett kuvert med "efter" visar sin fråga först när det föregående är öppnat, så att frågan inte avslöjar något i förväg.
function innan() {
  for (const k of F.kuvert) { if (!k.last || !k.efter || env[k.id]) continue;
    const klar = get('visa-' + k.id) || (k.efter.startsWith('beslag:') ? JSON.parse(get('beslag') || '[]').includes(+k.efter.slice(7)) : get(k.efter === 'mobil' ? 'mobil' : 'kuvert-' + k.efter)); $('innan-' + k.id).hidden = !!klar; $('last-' + k.id).hidden = !klar; }
}
document.querySelectorAll('[data-visa]').forEach(b => b.onclick = () => { set('visa-' + b.dataset.visa, '1'); innan(); $('kod-' + b.dataset.visa).focus(); });
innan(); addEventListener('pageshow', innan); addEventListener('storage', innan);

async function oppna(k, code) {
  await load(`data/kuvert-${k.id}.js`).catch(() => { throw new Error('Kuvertet kunde inte hämtas. Kontrollera uppkopplingen och försök igen.'); });
  if (k.last) { const s = await unlock('kuvert-' + k.id, code); if (!s) return false; env[k.id] = JSON.parse(s); if (k.efter) $('innan-' + k.id).hidden = true; $('last-' + k.id).hidden = true; $('oppen-' + k.id).hidden = false; $('env-' + k.id).classList.remove('locked'); }
  else { env[k.id] = window.KUVERT[k.id]; document.querySelector(`[data-open=${k.id}]`).disabled = false; }
  $('count-' + k.id).textContent = count(env[k.id].docs.length); return true;
}
for (const k of F.kuvert) {
  const nyckel = 'kuvert-' + k.id;
  if (!k.last) { oppna(k).then(() => fromHash(), () => { $('count-' + k.id).textContent = 'Handlingarna kunde inte hämtas. Ladda om sidan.'; }); continue; }
  $('last-' + k.id).querySelector('form').onsubmit = async e => {
    e.preventDefault(); const f = $('kod-' + k.id), m = $('msg-' + k.id), c = normCode(f.value);
    if (!c) { m.textContent = 'Skriv in koden först.'; return; }
    m.textContent = 'Provar koden …';
    try { if (await oppna(k, c)) { set(nyckel, c); innan(); m.textContent = ''; document.querySelector(`[data-open=${k.id}]`).focus(); } else { m.textContent = 'Fel kod. Förseglingen håller.'; f.select(); } }
    catch (err) { m.textContent = err.message; }
  };
  if (get(nyckel)) oppna(k, get(nyckel)).then(() => fromHash(), () => {});
}

// Läsare. Adressen #a/3 pekar på en handling, så bakåtknappen fungerar.
let cur, zoom = 1, frameH = 1123, last;
const W = 794, SW = W + 24;
// Läsläge på smala skärmar: textdokument flödar om i skärmens bredd. Kartor, tidningar och ritningar visas alltid som A4.
let flow = get('visning') !== 'a4', canFlow = false;
const FLOW = `html.flow body{background:#fff;font-size:16px}
.flow .sheet{width:auto;height:auto;min-height:0;padding:22px 18px 26px;margin:0;box-shadow:none;overflow:visible;font-size:16px;line-height:1.5}
.flow .sheet+.sheet{border-top:8px solid #4a545e}
.flow .sheet *{max-width:100%;min-width:0;overflow-wrap:break-word}.flow .sheet p,.flow .sheet dd,.flow .sheet li,.flow .sheet td{font-size:max(15px,1em);overflow-wrap:break-word}
.flow .phead h1{font-size:22px;line-height:1.2}.flow .phead small{font-size:11px}
.flow .kv{grid-template-columns:minmax(0,34%) minmax(0,1fr);gap:4px 12px}.flow .kv dt{font-size:12px;line-height:1.5}
.flow table{display:block;overflow-x:auto}.flow table.grid td,.flow table.grid th{font-size:14px;min-width:4.5em}
.flow .sheet :is(.tva,.film,.gr,article,.par){display:block}
.flow .sheet article img{width:112px;height:140px;margin-bottom:10px}.flow .sheet .film img{width:100%}.flow .sheet .par figure{margin-bottom:18px}
.flow .sheet .tel{margin:22px auto 0}
.flow .sheet .mn{float:none;display:block;width:auto;margin:6px 0 14px;font-size:17px;transform:rotate(-1deg)}
.flow .sheet pre,.flow .sheet .ra{overflow-x:auto}.flow .sheet .ra pre{overflow:visible;width:max-content;max-width:none}
.flow .sheet .ph{display:block}.flow .sheet .ph div:last-child{text-align:left;font-size:12px;margin-top:6px}
.flow .sheet table.grid th{min-width:2.6em}.flow .sheet.bred table.grid td:last-child{min-width:12em}
.flow figure img,.flow .sheet img[alt^=Bild]{width:100%;height:auto}.flow .pfoot{position:static;margin-top:22px;font-size:10px;gap:8px}
.flow .stamp{position:static;display:inline-block;margin:10px 0 14px}`;
const flowing = () => flow && canFlow && $('r-body').clientWidth < 700;
function show(k, i) {
  const e = env[k]; if (!e || !e.docs[i]) return close();
  $('r-bild')?.remove();
  if (!cur) last = document.activeElement;
  const docChange = !cur || cur.k !== k || cur.i !== i;
  if (!cur || cur.k !== k) $('r-sel').replaceChildren(...e.docs.map((d, n) => new Option(d.title, n)));
  cur = { k, i }; $('r-sel').value = i;
  $('r-prev').disabled = i === 0; $('r-next').disabled = i === e.docs.length - 1;
  $('reader').hidden = false; document.body.classList.add('lock');
  if (!docChange) return;
  const f = $('r-frame'), d = e.docs[i];
  frameH = (d.html.match(/<section[^>]*class="[^"]*\bsheet\b/g) || [1]).length * 1154 + 31;
  f.title = d.title;
  f.onload = () => { fit(); bilder(f.contentDocument); ruler(f.contentDocument, /<!-- linjal/.test(d.html)); if (!canFlow && $('r-body').clientWidth < 700) { const t = $('r-tip'); t.textContent = 'Tryck på + för att zooma in.'; t.hidden = false; setTimeout(() => { if (t.textContent.startsWith('Tryck på +')) t.hidden = true; }, 5000); } f.contentDocument?.fonts?.ready.then(fit); };
  f.srcdoc = `<!doctype html><html lang="sv"><meta charset="utf-8"><base target="_blank"><link rel="stylesheet" href="${new URL('lib/fonts.css', location.href).href}"><style>${e.css}body{background:#4a545e;overflow:hidden}</style>${d.html}<style>${FLOW}</style>`;
  canFlow = /class="sheet police/.test(d.html) && !/<!-- visa: a4/.test(d.html);
  $('r-body').scrollTo(0, 0); fit();
}
// Tryck på en bild i läsläget så visas den stor. Dra för att flytta, tryck för att stänga.
function bilder(doc) {
  if (!flowing()) return;
  doc.querySelectorAll('.sheet img').forEach(i => { if (i.clientWidth < 240) return; i.style.cursor = 'zoom-in';
    i.onclick = () => { const d = document.createElement('div'), b = new Image(); d.id = 'r-bild'; d.tabIndex = 0; d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', i.alt || 'Bild');
      b.src = i.src; b.alt = i.alt; const p = document.createElement('p'); p.textContent = 'Dra för att se hela bilden. Tryck för att stänga.'; d.append(p, b); $('reader').append(d);
      const bort = () => d.remove(); d.onclick = bort; d.onkeydown = e => { if (e.key === 'Escape') { e.stopPropagation(); bort(); } };
      b.decode().catch(() => {}).then(() => { d.scrollLeft = (d.scrollWidth - d.clientWidth) / 2; }); d.focus(); }; });
}
// Linjal på kartor och ritningar: tryck på två punkter så dras en linje.
let ruling = false;
function ruler(doc, on) {
  const b = $('r-rule'), u = $('r-undo'), tip = $('r-tip'), sheet = doc?.querySelector('.sheet');
  ruling = false; b.hidden = !(on && sheet); u.hidden = tip.hidden = true; b.setAttribute('aria-pressed', 'false');
  if (b.hidden) return;
  const NS = 'http://www.w3.org/2000/svg', svg = doc.createElementNS(NS, 'svg'), lines = []; let start = null;
  svg.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:99'; sheet.append(svg);
  const mk = (t, a) => { const n = doc.createElementNS(NS, t); for (const k in a) n.setAttribute(k, a[k]); svg.append(n); };
  const draw = () => { svg.replaceChildren();
    for (const [x1, y1, x2, y2] of lines) { mk('line', { x1, y1, x2, y2, stroke: '#d3122a', 'stroke-width': 1.4 }); mk('circle', { cx: x1, cy: y1, r: 3, fill: 'none', stroke: '#d3122a' }); mk('circle', { cx: x2, cy: y2, r: 3, fill: 'none', stroke: '#d3122a' }); }
    if (start) mk('circle', { cx: start[0], cy: start[1], r: 5, fill: 'none', stroke: '#d3122a', 'stroke-width': 2 });
    tip.textContent = start ? 'Tryck på den andra punkten.' : 'Tryck på två punkter så dras en linje.'; u.hidden = !(ruling && (lines.length || start)); };
  sheet.addEventListener('click', e => { if (!ruling) return; const r = sheet.getBoundingClientRect(), p = [e.clientX - r.left, e.clientY - r.top];
    if (start) { lines.push([...start, ...p]); start = null; } else start = p; draw(); });
  b.onclick = () => { ruling = !ruling; start = null; b.setAttribute('aria-pressed', ruling); tip.hidden = !ruling; draw(); };
  u.onclick = () => { if (start) start = null; else lines.pop(); draw(); };
}
function fit() {
  const fl = flowing(), doc = $('r-frame').contentDocument;
  $('r-mode').hidden = !(canFlow && $('r-body').clientWidth < 700); $('r-mode').textContent = fl ? 'A4' : 'Text';
  $('r-mode').setAttribute('aria-label', fl ? 'Visa som A4-sida' : 'Visa som lättläst text');
  doc?.documentElement?.classList.toggle('flow', fl);
  if (fl) { const f = $('r-frame'), b = $('r-fit'), w = $('r-body').clientWidth;
    f.style.transform = 'none'; f.style.width = b.style.width = w + 'px'; f.style.height = '10px';
    if (doc?.body) { doc.body.style.zoom = zoom; frameH = Math.ceil(doc.documentElement.scrollHeight); }
    f.style.height = b.style.height = frameH + 'px'; return; }
  if (doc?.body) { doc.body.style.zoom = ''; $('r-frame').style.width = SW + 'px'; $('r-frame').style.height = '10px'; frameH = Math.max(doc.documentElement.scrollHeight, 1123); }
  const s = Math.min(1.25, $('r-body').clientWidth / SW) * zoom, f = $('r-frame'), b = $('r-fit');
  f.style.width = SW + 'px'; f.style.height = frameH + 'px'; f.style.transform = `scale(${s})`;
  b.style.width = SW * s + 'px'; b.style.height = frameH * s + 'px';
}
function setZoom(z) { const b = $('r-body'), r = z / zoom, y = b.scrollTop, x = b.scrollLeft; zoom = z; fit();
  if (flowing()) { b.scrollTo(0, y * r); $('r-out').disabled = z <= 1; $('r-in').disabled = z >= 3; return; }
  // Första zoomsteget: börja vid textens vänsterkant, inte mitt i raden.
  const s = $('r-fit').offsetWidth / SW, left = r > 1 && x < 5 ? 60 * s : (x + b.clientWidth / 2) * r - b.clientWidth / 2;
  b.scrollTo(left, (y + b.clientHeight / 2) * r - b.clientHeight / 2);
  $('r-out').disabled = z <= 1; $('r-in').disabled = z >= 3; }
function close() { if (!cur) return; cur = null; $('reader').hidden = true; document.body.classList.remove('lock'); last?.focus?.(); }
function go(k, i, replace) { const h = `#${k}/${i + 1}`; if (replace) { history.replaceState(null, '', h); fromHash(); } else location.hash = h; }
function fromHash() { const m = location.hash.match(/^#([a-z])\/(\d+)$/); if (m) { if (env[m[1]]) show(m[1], m[2] - 1); } else close(); }
$('r-mode').onclick = () => { flow = !flow; set('visning', flow ? 'text' : 'a4'); zoom = 1; $('r-out').disabled = true; $('r-in').disabled = false; fit(); $('r-body').scrollTo(0, 0); };
addEventListener('hashchange', fromHash); addEventListener('resize', () => cur && fit());
document.querySelectorAll('[data-open]').forEach(b => b.onclick = () => { go(b.dataset.open, +(get('sida-' + b.dataset.open) || 0)); $('r-close').focus(); });
const step = i => { set('sida-' + cur.k, i); go(cur.k, i, true); };
$('r-sel').onchange = e => step(+e.target.value);
$('r-prev').onclick = () => step(cur.i - 1); $('r-next').onclick = () => step(cur.i + 1);
$('r-close').onclick = () => { history.replaceState(null, '', location.pathname + location.search); close(); };
$('r-in').onclick = () => setZoom(Math.min(3, zoom + .5)); $('r-out').onclick = () => setZoom(Math.max(1, zoom - .5)); $('r-out').disabled = true;
addEventListener('keydown', e => { if (!cur) return;
  if (e.key === 'Escape') $('r-close').click();
  if (e.target.tagName === 'SELECT') return;
  if (e.key === 'ArrowRight' && !$('r-next').disabled) $('r-next').click();
  if (e.key === 'ArrowLeft' && !$('r-prev').disabled) $('r-prev').click(); });

// Anteckningar
const P = F.personer, notes = JSON.parse(get('noter') || '{}');
const save = () => set('noter', JSON.stringify(notes));
for (const { id, namn: name, roll: role } of P) {
  const n = notes[id] ||= {}, el = document.createElement('div'); el.className = 'note';
  el.innerHTML = `<img alt="Porträtt av ${name}"><div><h3>${name}</h3><p class="role">${role}</p></div>
    <div class="seg" role="radiogroup" aria-label="Bedömning av ${name}">${['Misstänkt', 'Osäker', 'Avförd'].map(v => `<label><input type="radio" name="s-${id}" value="${v}"${n.s === v ? ' checked' : ''}><span>${v}</span></label>`).join('')}</div>
    <textarea aria-label="Anteckningar om ${name}" placeholder="Motiv, alibi, sådant som skaver …"></textarea>`;
  el.querySelector('img').src = (window.PORTRATT || {})[id] || '';
  const t = el.querySelector('textarea'); t.value = n.t || ''; t.oninput = () => { n.t = t.value; save(); };
  el.querySelectorAll('input').forEach(r => r.onchange = () => { n.s = r.value; save(); });
  $('notes').append(el);
}
{ const el = document.createElement('div'); el.className = 'note free'; el.innerHTML = '<h3>Tider, koder och lösa trådar</h3><textarea aria-label="Fria anteckningar"></textarea>';
  const t = el.querySelector('textarea'); t.value = notes.fritt || ''; t.oninput = () => { notes.fritt = t.value; save(); }; $('notes').append(el); }

$('reset').onclick = () => { if (!confirm('Alla anteckningar och upplåsta delar raderas i den här webbläsaren. Vill ni börja om?')) return;
  try { Object.keys(localStorage).filter(k => k.startsWith(LS)).forEach(k => localStorage.removeItem(k)); } catch {}
  location.href = location.pathname; };
fromHash();
})();
