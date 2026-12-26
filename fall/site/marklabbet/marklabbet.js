(() => {
const $ = i => document.getElementById(i), KEY = window.FALL.slug + ':provsvar';
const get = () => { try { return localStorage.getItem(KEY); } catch { return null; } }, set = v => { try { v == null ? localStorage.removeItem(KEY) : localStorage.setItem(KEY, v); } catch {} };
// "2087", "ml 2087" och "ML-2087" är samma sak
const order = s => { const m = normCode(s).match(/^(?:[A-ZÅÄÖ]*)(\d{4})$/); return m && 'ML' + m[1]; };
// siffran framför namnet på en provpunkt räknas inte
const losen = s => normCode(s).replace(/^(?:PROVPUNKT|PUNKT|NR)?\d+/, '');
async function visa(kod, hopp) {
  const h = await unlock('provsvar', kod); if (h === null) return false;
  $('rapport').innerHTML = h; $('rapport').hidden = $('ut').hidden = false; $('start').hidden = true;
  if (hopp) { scrollTo(0, 0); $('rapport').focus({ preventScroll: true }); } return true;
}
let fel = 0;
$('form').onsubmit = async e => {
  e.preventDefault(); const o = order($('order').value), l = losen($('losen').value), s = $('svar');
  $('order').setAttribute('aria-invalid', !o); $('losen').setAttribute('aria-invalid', !l);
  if (!o) { s.textContent = 'Ett ordernummer består av ML och fyra siffror. Det står i mejlet från oss.'; $('order').focus(); return; }
  if (!l) { s.textContent = 'Lösenordet saknas.'; $('losen').focus(); return; }
  $('in').disabled = true; s.textContent = 'Letar i arkivet …';
  try {
    if (await visa(o + l, true)) { set(o + l); s.textContent = ''; $('form').reset(); fel = 0; }
    else { fel++; s.textContent = 'Ordernumret och lösenordet hör inte ihop.' + (fel > 1 ? ' Lösenordet är namnet på en provpunkt på beställarens egen karta. Utan kartan går det inte att gissa.' : ' Kontrollera båda och försök igen.'); }
  } catch (err) { s.textContent = err.message; }
  $('in').disabled = false;
};
$('ut').onclick = () => { set(null); $('rapport').innerHTML = ''; $('rapport').hidden = $('ut').hidden = true; $('start').hidden = false; scrollTo(0, 0); $('order').focus({ preventScroll: true }); };
if (get()) visa(get()).catch(() => {});
})();
