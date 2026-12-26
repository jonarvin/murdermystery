(() => {
const D = JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(window.DATA), c => c.charCodeAt(0)))).foremal, KEY = window.FALL.slug + ':samlingen', $ = i => document.getElementById(i);
let S = new Set(); try { S = new Set(JSON.parse(localStorage.getItem(KEY)) || []); } catch {}
const spara = () => { try { localStorage.setItem(KEY, JSON.stringify([...S])); } catch {} };
const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; };
const fast = s => s.replace(/(\d) (?=\d|cm|g\b)/g, '$1\u00a0');
const stor = s => s[0].toUpperCase() + s.slice(1), alla = [];
const rakna = () => { $('antal').textContent = 'Avprickade: ' + S.size; $('lista').hidden = !S.size; };
for (const h of [...new Set(D.map(f => f.hylla))]) {
  const s = el('section', 'hylla'), i = el('div', 'in'), u = el('ul'); i.append(el('h2', '', 'Hylla ' + h), u); s.append(i); $('hyllor').append(s);
  D.forEach((f, n) => { if (f.hylla !== h) return;
    const k = el('li', 'kort'), fig = el('div', 'fig'), om = el('div', 'om'), l = el('label'), c = el('input');
    fig.innerHTML = SAMLINGEN_BILD[n]();
    om.append(el('p', 'nr', f.nr), el('h3', '', f.namn), el('p', '', fast(`${stor(f.farg)}, ${f.matt}, ${f.vikt}`))); if (f.text) om.append(el('p', '', f.text)); om.append(el('p', 'av', f.av));
    c.type = 'checkbox'; c.setAttribute('aria-label', 'Pricka av ' + f.namn); l.append(c, el('i')); k.append(fig, om, l); u.append(k);
    const visa = () => { c.checked = S.has(f.nr); k.classList.toggle('av-prickad', c.checked); }; alla.push(visa); visa();
    c.onchange = () => { c.checked ? S.add(f.nr) : S.delete(f.nr); spara(); visa(); rakna(); if (!S.size) dolj(false); };
  });
}
const dolj = v => { $('hyllor').classList.toggle('rest', v); $('rest').textContent = v ? 'Visa alla' : 'Dölj avprickade'; $('rest').setAttribute('aria-pressed', v); };
$('rest').onclick = () => dolj(!$('hyllor').classList.contains('rest'));
let saker = 0; $('om').onclick = e => { if (!saker) { e.target.textContent = 'Säkert?'; saker = setTimeout(() => { saker = 0; e.target.textContent = 'Börja om'; }, 3000); return; }
  clearTimeout(saker); saker = 0; e.target.textContent = 'Börja om'; S.clear(); spara(); alla.forEach(f => f()); dolj(false); rakna(); };
rakna();
})();
