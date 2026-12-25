const $ = i => document.getElementById(i), KEY = 'grynnan:deposition';
// Kontrollsumma, så att giltiga nummer inte står i källkoden.
const sum = s => { let h = 5381; for (const c of normCode(s)) h = (h * 33 ^ c.charCodeAt(0)) >>> 0; return h; };
const NR = [1555477975];
const save = v => { try { v ? localStorage.setItem(KEY, v) : localStorage.removeItem(KEY); } catch {} };
async function open(lo) {
  const html = await unlock('deposition', lo); if (!html) return false;
  $('ut').innerHTML = html; $('las').hidden = true; $('ut').hidden = $('igen').hidden = false; return true;
}
$('f').onsubmit = async e => {
  e.preventDefault(); const nr = $('nr').value, lo = $('lo').value, m = $('m');
  if (!normCode(nr)) { m.textContent = 'Fyll i depositionsnumret.'; return $('nr').focus(); }
  if (!NR.includes(sum(nr))) { m.textContent = 'Det finns ingen deposition med det numret. Kontrollera kvittot.'; return $('nr').select(); }
  if (!normCode(lo)) { m.textContent = 'Depositionen finns. Fyll i lösenordet.'; return $('lo').focus(); }
  m.textContent = 'Söker i kassaskåpet …';
  try {
    if (await open(lo)) { save(normCode(lo)); m.textContent = ''; scrollTo(0, 0); $('ut').focus({ preventScroll: true }); }
    else { m.textContent = 'Depositionen finns, men lösenordet är fel.'; $('lo').select(); }
  } catch (err) { m.textContent = err.message; }
};
$('stang').onclick = () => { save(''); $('ut').innerHTML = ''; $('ut').hidden = $('igen').hidden = true; $('las').hidden = false; $('f').reset(); scrollTo(0, 0); };
try { const s = localStorage.getItem(KEY); if (s) open(s).catch(() => {}); } catch {}
