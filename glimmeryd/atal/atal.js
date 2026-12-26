(() => {
const $ = i => document.getElementById(i), K = window.FALL.slug + ':atal';
const get = k => { try { return localStorage.getItem(k); } catch { return null; } }, set = (k, v) => { try { v == null ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch {} };
const FR = window.FALL.atal, esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
// typ: person | val | tid | text. Svaren finns bara krypterade.
$('faltlista').innerHTML = FR.map((q, i) => { const val = q.typ === 'person' ? window.FALL.personer.map(p => p.namn) : q.alternativ;
  return val ? `<fieldset><legend><span>${i + 1}.</span> ${esc(q.fraga)}</legend><div class="val">${val.map(n => `<label><input type="radio" name="q${i}" value="${esc(n)}"><span>${esc(n)}</span></label>`).join('')}</div></fieldset>`
    : `<div class="fr"><label for="q${i}"><span>${i + 1}.</span> ${esc(q.fraga)}</label><input id="q${i}" autocomplete="off" spellcheck="false" ${q.typ === 'tid' ? 'placeholder="TT:MM" maxlength="5"' : 'maxlength="40"'}></div>`; }).join('');
const las = i => { const q = FR[i]; if (q.typ === 'person' || q.typ === 'val') return normCode(document.querySelector(`[name=q${i}]:checked`)?.value || ''); return q.typ === 'tid' ? tid($('q' + i).value) : normCode($('q' + i).value); };
const visaFragor = () => { $('grind').hidden = true; $('fragor').hidden = false; };
const rakna = () => { const n = +get(K + '-forsok') || 0; $('antal').textContent = n ? `Antal försök: ${n}` : ''; };
$('redo').onclick = () => { set(K + '-redo', '1'); visaFragor(); $('faltlista').querySelector('input').focus({ preventScroll: true }); scrollTo(0, 0); };
async function slut(kod, hopp) {
  const h = await unlock('lasta-atal', kod); if (!h) return false;
  $('slut').innerHTML = h; $('slut').hidden = $('efter').hidden = false; $('blad').hidden = true;
  if (hopp) { scrollTo(0, 0); $('slut').focus({ preventScroll: true }); }
  return true;
}
function tid(s) { const m = s.trim().match(/^(\d{1,2})\s*[.:,]?\s*(\d{2})$/); return m && +m[1] < 24 && +m[2] < 60 ? m[1].padStart(2, '0') + m[2] : null; }
$('f').onsubmit = async e => {
  e.preventDefault(); const r = $('res'), svar = FR.map((_, i) => las(i)), tom = svar.findIndex(x => !x);
  if (tom >= 0) { r.textContent = FR[tom].typ === 'tid' ? `Fråga ${tom + 1}: skriv tiden med timmar och minuter, till exempel 21:05.` : `Fråga ${tom + 1} saknar svar.`; $('q' + tom)?.focus(); return; }
  $('prova').disabled = true; r.textContent = 'Åklagaren läser …';
  try {
    set(K + '-forsok', (+get(K + '-forsok') || 0) + 1); rakna(); const kod = svar.join('');
    if (await slut(kod, true)) { set(K, kod); r.textContent = ''; }
    else r.textContent = 'Åtalet håller inte. Gå igenom bevisen en gång till och lämna in på nytt när ni är eniga.';
  } catch (err) { r.textContent = err.message; }
  $('prova').disabled = false;
};
$('igen').onclick = () => { set(K, null); $('slut').innerHTML = ''; $('slut').hidden = $('efter').hidden = true; $('blad').hidden = false; visaFragor(); scrollTo(0, 0); };
rakna(); if (get(K + '-redo')) visaFragor();
if (get(K)) slut(get(K)).catch(() => {});
})();
