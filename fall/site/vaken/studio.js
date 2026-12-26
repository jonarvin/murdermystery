// Studions dörr och det som finns innanför
(() => {
const $ = id => document.getElementById(id), LS = window.FALL.slug + ':studio';
const minns = (k, v) => { try { if (v === undefined) return localStorage.getItem(LS + k); v === null ? localStorage.removeItem(LS + k) : localStorage.setItem(LS + k, v); } catch { return null; } };

// Lösenordet får skrivas med siffror, ord och skiljetecken hur som helst
const TAL = 'noll ett två tre fyra fem sex sju åtta nio tio elva tolv tretton fjorton femton sexton sjutton arton nitton tjugo'.split(' ');
const talen = s => { let g = (s.toLowerCase().normalize('NFC').match(/\d+|[a-zåäö]+/g) || []).map(x => /\d/.test(x) ? x : TAL.indexOf(x)).filter(x => x !== -1).map(String);
  if (g.length === 1 && g[0].length === 4) g = [g[0].slice(0, 2), g[0].slice(2)]; return g; };
const konto = s => { const n = normCode(s); return n.slice(0, 2) + n.slice(2).replace(/O/g, '0'); };

async function in_(kod, fokus) {
  const html = await unlock('studio', kod); if (html === null) return false;
  if (fokus) minns('', kod); const rum = $('rum'); rum.innerHTML = html; $('dorr').hidden = true; rum.hidden = false; $('ut').hidden = false; document.body.classList.remove('slackt');
  Ljud.koppla(rum); rum.querySelectorAll('[data-steg]').forEach(stegvis);
  if (fokus) { const h = rum.querySelector('h1'); h.tabIndex = -1; h.focus({ preventScroll: true }); scrollTo(0, 0); }
  return true;
}

// Delar som fälls fram en i taget. Platsen sparas.
function stegvis(rot) {
  const delar = [...rot.querySelectorAll('[data-del]')], mer = rot.querySelector('[data-mer]'), alla = rot.querySelector('[data-alla]'), nyckel = ':' + rot.dataset.steg;
  let n = Math.min(delar.length, Math.max(1, +minns(nyckel) || 1));
  const visa = () => { delar.forEach((d, i) => { d.hidden = i >= n; }); const kvar = n < delar.length; mer.hidden = alla.hidden = !kvar; if (kvar) mer.textContent = 'Fortsätt till ' + delar[n].dataset.del;
    document.body.classList.toggle('slackt', delar.slice(0, n).some(d => 'slack' in d.dataset)); minns(nyckel, n); };
  mer.onclick = () => { const lyssnar = Ljud.lyssnar(); Ljud.tyst(); n++; visa(); const d = delar[n - 1]; d.tabIndex = -1; d.focus({ preventScroll: true });
    d.scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' }); if (lyssnar) Ljud.spela(d.querySelector('[data-ljud]')); };
  alla.onclick = () => { n = delar.length; visa(); };
  visa();
}

$('form').onsubmit = async e => {
  e.preventDefault(); const k = konto($('konto').value), g = talen($('losen').value), s = $('svar'), b = $('oppna'); if (b.disabled) return;
  const nej = (t, f) => { s.textContent = t; $(f).focus(); };
  if (!k) return nej('Konto-id saknas.', 'konto');
  if (!/^[A-ZÅÄÖ]{2}\d{4}$/.test(k)) return nej('Så ser inget konto-id ut. Två bokstäver, sedan fyra siffror.', 'konto');
  if (!$('losen').value.trim()) return nej('Lösenordet saknas.', 'losen');
  if (!g.length) return nej('Lösenordet är inte ett ord. Det är två tal.', 'losen');
  if (g.length === 1 && g[0].length < 3) return nej('Det där är bara halva vägen. Det ska vara två tal.', 'losen');
  b.disabled = true; s.textContent = 'Öppnar …';
  try { if (!await in_(k + g.map(Number).join(''), true)) nej('Det stämmer inte. Kontrollera konto-id:t och lyssna en gång till.', 'losen'); else s.textContent = ''; }
  catch { s.textContent = 'Studion gick inte att öppna i den här webbläsaren. Prova en annan.'; }
  b.disabled = false;
};
$('ut').onclick = () => { Ljud.tyst(); minns('', null); location.reload(); };
const kod = minns(''); if (kod) in_(kod).catch(() => {});
})();
