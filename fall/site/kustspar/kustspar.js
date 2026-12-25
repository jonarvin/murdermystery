(() => {
const D = JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(window.DATA), c => c.charCodeAt(0)))).batar;
const $ = i => document.getElementById(i), n = s => s.toUpperCase().replace(/[^A-ZÅÄÖ0-9]/g, '');
let sel = -1;
function visa(b, spara = true) {
  $('hits').innerHTML = ''; $('msg').textContent = ''; $('out').hidden = false; $('q').value = b.sig;
  let day = '';
  $('out').innerHTML = `<h1>${b.namn}</h1><p class="meta">${b.sig} · ${b.typ} · ${b.hamn}</p>
  <h2>Positioner</h2><table><thead><tr><th>Tid (UTC)</th><th>Läge</th><th class="r">Fart, knop</th></tr></thead><tbody>${b.spar.map((p, i) => {
    const d = p[0] !== day ? `<tr class="day"><td colspan="3">${day = p[0]}</td></tr>` : '';
    return `${d}<tr class="pos" data-i="${i}"><td><button aria-label="Visa ${p[1]} på kartan">${p[1]}</button></td><td>${p[4] || 'Under gång'}</td><td class="r">${p[5]}</td></tr>`; }).join('')}</tbody></table>
  <h2>VHF-händelser</h2><table class="vhf"><thead><tr><th>Tid (UTC)</th><th>Kanal</th><th>Notering</th></tr></thead><tbody>${b.vhf.map(v => `<tr><td>${v[1]}</td><td>${v[2]}</td><td>${v[3]}</td></tr>`).join('')}</tbody></table>`;
  // Samma plats kan ha flera tidpunkter: slå ihop etiketterna.
  const at = {}; b.spar.forEach((p, i) => (at[p[2] + ',' + p[3]] ||= []).push(i));
  $('track').innerHTML = `<polyline class="line" points="${b.spar.map(p => p[2] + ',' + p[3]).join(' ')}"/>` + Object.entries(at).map(([k, is]) => {
    const [x, y] = k.split(',').map(Number), right = x > 178, left = x < 40, v = is.length > 1 && y > 240 ? -1 : 0;
    const tx = right ? x - 3 : left ? x + 3 : x + 3, ts = is.map(i => b.spar[i][1]);
    const rows = []; for (let i = 0; i < ts.length; i += 2) rows.push(ts.slice(i, i + 2).join(', '));
    const up = y > 262 ? 5.4 : 1.3;
    return `<circle class="pt" data-i="${is.join(' ')}" cx="${x}" cy="${y}" r="1.7"/>` + rows.map((t, r) => `<text class="tm" text-anchor="${right ? 'end' : 'start'}" x="${tx}" y="${y + up + r * 4.4}">${t}</text>`).join('');
  }).join('');
  if (spara) try { localStorage.setItem('grynnan:kustspar', b.sig); } catch {}
  mark(-1);
}
function mark(i) { sel = i;
  document.querySelectorAll('.pos').forEach(e => e.classList.toggle('on', +e.dataset.i === i));
  document.querySelectorAll('.pt').forEach(e => { const on = e.dataset.i.split(' ').includes(String(i)); e.classList.toggle('on', on); e.setAttribute('r', on ? 2.6 : 1.7); }); }
$('out').onclick = e => { const r = e.target.closest('.pos'); if (r) mark(+r.dataset.i === sel ? -1 : +r.dataset.i); };
$('track').onclick = e => { const p = e.target.closest('.pt'); if (p) { mark(+p.dataset.i.split(' ')[0]); document.querySelector('.pos.on')?.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); } };
$('f').onsubmit = e => { e.preventDefault(); const q = n($('q').value); $('hits').innerHTML = '';
  if (!q) { $('msg').textContent = 'Skriv en signal eller ett namn.'; return; }
  const exakt = D.find(b => n(b.sig) === q || n(b.namn) === q), r = exakt ? [exakt] : D.filter(b => n(b.sig).startsWith(q) || n(b.namn).includes(q));
  if (r.length === 1) return visa(r[0]);
  $('out').hidden = true; $('track').innerHTML = '';
  $('msg').textContent = r.length ? `${r.length} träffar.` : 'Ingen båt med den signalen eller det namnet sände i området.';
  r.forEach(b => { const x = document.createElement('button'); x.className = 'hit'; x.innerHTML = `${b.namn}<span>${b.sig}</span>`; x.onclick = () => visa(b); $('hits').append(x); }); };
const skala = () => { const r = $('map').getBoundingClientRect(); document.querySelector('.scale').style.setProperty('--s', 25 * Math.min(r.width / 190, r.height / 229) + 'px'); };
addEventListener('resize', skala); skala();
try { const s = localStorage.getItem('grynnan:kustspar'), b = D.find(b => b.sig === s); if (b) visa(b, false); } catch {}
})();
