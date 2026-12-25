(() => {
const $ = id => document.getElementById(id), LS = 'grynnan:';
const get = k => { try { return localStorage.getItem(LS + k); } catch { return null; } };
const set = (k, v) => { try { localStorage.setItem(LS + k, v); } catch {} };
const load = src => new Promise((ok, no) => { const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = no; document.head.append(s); });
const env = {};
const count = n => n === 1 ? '1 handling' : n + ' handlingar';

// Kuvert A
load('data/kuverta.js').then(() => {
  env.a = window.KUVERT_A; $('count-a').textContent = count(env.a.docs.length);
  document.querySelector('[data-open=a]').disabled = false; fromHash();
}).catch(() => { $('count-a').textContent = 'Handlingarna kunde inte hämtas. Ladda om sidan eller använd PDF:en.'; });

// Kuvert B
let bData;
async function openB(code) {
  await (bData ||= load('data/kuvertb.js').catch(e => { bData = null; throw new Error('Kuvertet kunde inte hämtas. Kontrollera uppkopplingen och försök igen.'); }));
  const s = await unlock('kuvertb', code); if (!s) return false;
  env.b = JSON.parse(s);
  $('b-locked').hidden = true; $('b-open').hidden = false; $('env-b').classList.remove('locked');
  $('count-b').textContent = count(env.b.docs.length);
  if (env.b.pdf) $('b-pdf').href = URL.createObjectURL(new Blob([Uint8Array.from(atob(env.b.pdf), c => c.charCodeAt(0))], { type: 'application/pdf' }));
  else $('b-pdf').hidden = true;
  return true;
}
$('b-form').onsubmit = async e => {
  e.preventDefault(); const c = $('b-code').value, m = $('b-msg');
  if (!normCode(c)) { m.textContent = 'Skriv in koden först.'; return; }
  m.textContent = 'Provar koden …';
  try { if (await openB(c)) { set('kuvertb', normCode(c)); m.textContent = ''; document.querySelector('[data-open=b]').focus(); }
    else { m.textContent = 'Fel kod. Förseglingen håller.'; $('b-code').select(); } }
  catch (err) { m.textContent = err.message; }
};
if (get('kuvertb')) openB(get('kuvertb')).then(fromHash, () => {});

// Läsare. Adressen #a/3 pekar på en handling, så bakåtknappen fungerar.
let cur, zoom = 1, frameH = 1123, last;
const W = 794, SW = W + 24;
function show(k, i) {
  const e = env[k]; if (!e || !e.docs[i]) return close();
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
  f.onload = () => { try { frameH = Math.max(f.contentDocument.body.scrollHeight, 1123); } catch {} fit(); };
  f.srcdoc = `<!doctype html><html lang="sv"><meta charset="utf-8"><base target="_blank"><link rel="stylesheet" href="${new URL('lib/fonts.css', location.href).href}"><style>${e.css}body{background:#4a545e;overflow:hidden}</style>${d.html}`;
  $('r-body').scrollTo(0, 0); fit();
}
function fit() {
  const s = Math.min(1.25, $('r-body').clientWidth / SW) * zoom, f = $('r-frame'), b = $('r-fit');
  f.style.width = SW + 'px'; f.style.height = frameH + 'px'; f.style.transform = `scale(${s})`;
  b.style.width = SW * s + 'px'; b.style.height = frameH * s + 'px';
}
function setZoom(z) { const b = $('r-body'), r = z / zoom, y = b.scrollTop, x = b.scrollLeft; zoom = z; fit();
  // Första zoomsteget: börja vid textens vänsterkant, inte mitt i raden.
  const s = $('r-fit').offsetWidth / SW, left = r > 1 && x < 5 ? 60 * s : (x + b.clientWidth / 2) * r - b.clientWidth / 2;
  b.scrollTo(left, (y + b.clientHeight / 2) * r - b.clientHeight / 2);
  $('r-out').disabled = z <= 1; $('r-in').disabled = z >= 3; }
function close() { if (!cur) return; cur = null; $('reader').hidden = true; document.body.classList.remove('lock'); last?.focus?.(); }
function go(k, i, replace) { const h = `#${k}/${i + 1}`; if (replace) { history.replaceState(null, '', h); fromHash(); } else location.hash = h; }
function fromHash() { const m = location.hash.match(/^#([ab])\/(\d+)$/); if (m) { if (env[m[1]]) show(m[1], m[2] - 1); } else close(); }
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
const P = window.PERSONER, notes = JSON.parse(get('noter') || '{}');
const save = () => set('noter', JSON.stringify(notes));
for (const [id, name, role] of P) {
  const n = notes[id] ||= {}, el = document.createElement('div'); el.className = 'note';
  el.innerHTML = `<img alt="Porträtt av ${name}"><div><h3>${name}</h3><p class="role">${role}</p></div>
    <div class="seg" role="radiogroup" aria-label="Bedömning av ${name}">${['Misstänkt', 'Osäker', 'Avförd'].map(v => `<label><input type="radio" name="s-${id}" value="${v}"${n.s === v ? ' checked' : ''}><span>${v}</span></label>`).join('')}</div>
    <textarea aria-label="Anteckningar om ${name}" placeholder="Motiv, alibi, sådant som skaver …"></textarea>`;
  el.querySelector('img').src = window.PORTRATT[id];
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
