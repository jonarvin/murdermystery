(() => {
const $ = i => document.getElementById(i), K = 'grynnan:atal';
const get = k => { try { return localStorage.getItem(k); } catch { return null; } }, set = (k, v) => { try { v == null ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch {} };
const NAMN = ['Agneta Wallgren', 'Simon Wallgren', 'Rolf Edsberg', 'Mira Holst', 'Cecilia Brandt', 'Jonas Tegner'];
$('val').innerHTML = NAMN.map(n => `<label><input type="radio" name="vem" value="${n}"><span>${n}</span></label>`).join('');
const visaFragor = () => { $('grind').hidden = true; $('fragor').hidden = false; };
const rakna = () => { const n = +get(K + '-forsok') || 0; $('antal').textContent = n ? `Antal försök: ${n}` : ''; };
$('redo').onclick = () => { set(K + '-redo', '1'); visaFragor(); $('val').querySelector('input').focus({ preventScroll: true }); scrollTo(0, 0); };
async function slut(kod, hopp) {
  const h = await unlock('epilog', kod); if (!h) return false;
  $('slut').innerHTML = h; $('slut').hidden = $('efter').hidden = false; $('blad').hidden = true;
  if (hopp) { scrollTo(0, 0); $('slut').focus({ preventScroll: true }); }
  return true;
}
function tid(s) { const m = s.trim().match(/^(\d{1,2})\s*[.:,]?\s*(\d{2})$/); return m && +m[1] < 24 && +m[2] < 60 ? m[1].padStart(2, '0') + m[2] : null; }
$('f').onsubmit = async e => {
  e.preventDefault(); const r = $('res'), vem = document.querySelector('[name=vem]:checked')?.value, t = tid($('tid').value), n = normCode($('namn').value);
  if (!vem) { r.textContent = 'Välj en person i den första frågan.'; return; }
  if (!t) { r.textContent = 'Skriv tiden med timmar och minuter, till exempel 21:05.'; $('tid').focus(); return; }
  if (!n) { r.textContent = 'Skriv ett efternamn i den tredje frågan.'; $('namn').focus(); return; }
  $('prova').disabled = true; r.textContent = 'Åklagaren läser …';
  try {
    const ok = (await Promise.all([unlock('svar1', vem), unlock('svar2', t), unlock('svar3', n)])).filter(Boolean).length;
    set(K + '-forsok', (+get(K + '-forsok') || 0) + 1); rakna();
    if (ok === 3) { const kod = normCode(vem) + t + n; if (await slut(kod, true)) { set(K, kod); r.textContent = ''; } else r.textContent = 'Alla tre är rätt, men slutet kunde inte öppnas. Ladda om sidan.'; }
    else r.textContent = ok === 0 ? 'Inget av de tre svaren är rätt. Åklagaren skickar tillbaka akten.' : `${ok} av 3 svar är rätt. Det räcker inte för åtal.`;
  } catch (err) { r.textContent = err.message; }
  $('prova').disabled = false;
};
$('igen').onclick = () => { set(K, null); $('slut').innerHTML = ''; $('slut').hidden = $('efter').hidden = true; $('blad').hidden = false; visaFragor(); scrollTo(0, 0); };
rakna(); if (get(K + '-redo')) visaFragor();
if (get(K)) slut(get(K)).catch(() => {});
})();
