(async () => {
const $ = i => document.getElementById(i), V = window.VARLDEN, esc = V.esc, F = window.FALL;
try { await V.ladda(); } catch (e) { $('folk').textContent = e.message; return; }
V.start();
const MAX = 3, PAUS = 45, har = n => !n || [].concat(n).every(V.har), brutet = id => !id || [].concat(id).every(i => V.lista('brott').includes(i));
const omg = id => V.forhor.filter(f => f.person === id), fragat = () => V.lista('fragat'), nyck = (f, a) => `${f.person}/${f.del}/${a.id}`;
const synliga = id => omg(id).flatMap(f => f.amnen.filter(a => har(a.kraver) && brutet(a.efter)).map(a => ({ f, a })));
const regi = t => /^\(.*\)$/s.test(t.trim()) ? `<p class="regi">${esc(t.trim())}</p>` : `<p class="sv">${esc(t).replace(/\([^)]*\)/g, m => `<i class="regi">${m}</i>`)}</p>`;
const lagg = (k, v) => { const l = V.lista(k); l.push(v); V.set(k, JSON.stringify(l)); };
let nu = null, klocka;

function galleri() { clearInterval(klocka); nu = null; $('rum').hidden = true; $('valj').hidden = false; $('folk').innerHTML = '';
  for (const p of F.personer) { const s = synliga(p.id); if (!s.length) continue; const kvar = s.filter(x => !fragat().includes(nyck(x.f, x.a))).length, b = document.createElement('button'); b.className = 'pers'; b.dataset.person = p.id;
    b.innerHTML = `<img src="bild/min-${p.id}-lugn.jpg" alt=""><span><b>${esc(p.namn)}</b><small>${esc(p.roll)}</small><em>${kvar ? kvar + (kvar === 1 ? ' ny fråga' : ' nya frågor') : 'Inga nya frågor'}</em></span>`; b.onclick = () => { location.hash = p.id; }; $('folk').append(b); } }

function rum(id) { const p = F.personer.find(p => p.id === id); if (!p || !synliga(id).length) return galleri(); nu = p; const f = omg(id).at(-1); $('valj').hidden = true; const r = $('rum'); r.hidden = false;
  r.innerHTML = `<div class="scen"><img alt=""><img alt=""><div class="fbar"><a class="x" href="#" aria-label="Till de andra">‹</a><h1>${esc(p.namn)}</h1><div class="tal"></div></div></div><section class="sagt" aria-live="polite"></section><div class="gor"></div>`;
  r.querySelector('.fbar .x').onclick = e => { e.preventDefault(); history.replaceState(null, '', location.pathname + location.search); galleri(); scrollTo(0, 0); };
  min(f.min || 'lugn'); tal(); visa(null, [].concat(f.inled || [])); fragor(); scrollTo(0, 0); }
function min(m) { const [a, b] = $('rum').querySelectorAll('.scen img'), till = a.classList.contains('pa') ? b : a, bort = till === a ? b : a, s = `bild/min-${nu.id}-${m}.jpg`; if (bort.classList.contains('pa') && bort.getAttribute('src') === s) return; till.onload = () => { till.classList.add('pa'); bort.classList.remove('pa'); }; till.src = s; till.alt = `${nu.namn}`; }
const kvar = () => { const t = V.get('tal-' + nu.id); return t == null ? MAX : +t; };
function tal() { $('rum').querySelector('.tal').innerHTML = `Tålamod ${Array.from({ length: MAX }, (_, i) => `<i class="${i < kvar() ? '' : 'slut'}"></i>`).join('')}`; $('rum').querySelector('.tal').setAttribute('aria-label', `Tålamod ${kvar()} av ${MAX}`); }
function visa(q, svar, gen) { const s = $('rum').querySelector('.sagt'); s.innerHTML = (q ? `<p class="fr">${esc(q)}</p>` : '') + (gen ? '<p class="gen">Genombrott</p>' : '') + svar.map(regi).join(''); if (q) lagg('prot-' + nu.id, [q, svar]); scrollTo(0, 0); }

const gor = () => $('rum').querySelector('.gor');
const flikar = pa => `<div class="flik"><button class="kn ${pa === 'f' ? '' : 'tyst'}" data-f>Ställ en fråga</button><button class="kn ${pa === 'b' ? '' : 'tyst'}" data-b>Lägg fram bevis</button></div>`;
const koppla = () => { gor().querySelector('[data-f]').onclick = fragor; gor().querySelector('[data-b]').onclick = pastaenden; };
function vila() { const t = +V.get('paus-' + nu.id) || 0; return Math.max(0, Math.ceil((t - Date.now()) / 1000)); }
function fragor() { clearInterval(klocka); if (vila()) return pausa(); const g = gor(), l = synliga(nu.id), gjorda = fragat(); g.innerHTML = '<div class="fragor"></div>' + flikar('f'); const d = g.querySelector('.fragor');
  // Nya frågor först, senaste omgången överst
  const ord = l.map((x, i) => ({ ...x, i, g: gjorda.includes(nyck(x.f, x.a)) })).sort((a, b) => a.g - b.g || F.kuvert.findIndex(k => k.id === b.f.del) - F.kuvert.findIndex(k => k.id === a.f.del) || a.i - b.i);
  for (const { f, a, g: gj } of ord) { const b = document.createElement('button'); b.textContent = a.fraga; b.dataset.amne = nyck(f, a); if (gj) b.className = 'gjord'; b.onclick = () => fraga(f, a); d.append(b); }
  const pr = document.createElement('button'); pr.textContent = 'Läs protokollet hittills'; pr.className = 'gjord'; pr.onclick = protokoll; if (V.lista('prot-' + nu.id).length) d.append(pr); koppla(); }
function fraga(f, a) { const k = nyck(f, a), ny = !fragat().includes(k); if (ny) lagg('fragat', k); min(a.min || f.min || 'lugn'); const s = $('rum').querySelector('.sagt'); if (ny) visa(a.fraga, [].concat(a.svar)); else { s.innerHTML = `<p class="fr">${esc(a.fraga)}</p>` + [].concat(a.svar).map(regi).join(''); scrollTo(0, 0); }
  fragor(); vidare([].concat(a.ger || []).filter(n => !V.har(n)), fragor); }
// Beslagen räknas direkt, men kortet visas först när svaret är uppläst
function vidare(nr, sedan) { if (!nr.length) return; nr.forEach(V.registrera); gor().innerHTML = '<button class="kn" data-vidare style="width:100%;display:block">Fortsätt</button>'; gor().firstChild.onclick = () => { sedan(); V.visaKort(nr, null, true); }; }
function pastaenden() { clearInterval(klocka); if (vila()) return pausa(); const g = gor(), gj = fragat(), l = omg(nu.id).flatMap(f => f.amnen.filter(a => a.pastaende && gj.includes(nyck(f, a))).map(a => ({ f, p: a.pastaende }))).reverse();
  g.innerHTML = `<div class="fragor"><h2>Vilket påstående vill ni pröva?</h2>${l.length ? '' : '<p>Ställ några frågor först. Det ni får höra går att pröva mot era beslag.</p>'}</div>` + flikar('b'); const d = g.querySelector('.fragor');
  for (const { f, p } of l) { const br = (f.brott || []).find(b => b.pastaende === p.id && brutet(b.id)), b = document.createElement('button'); b.textContent = `”${p.text}”`; b.dataset.pastaende = p.id; if (br) { b.className = 'bruten'; b.onclick = () => { min(br.min || 'bruten'); $('rum').querySelector('.sagt').innerHTML = `<p class="fr">”${esc(p.text)}”</p>` + [].concat(br.replik).map(regi).join(''); scrollTo(0, 0); }; } else b.onclick = () => V.oppna(nr => prova(f, p, nr)); d.append(b); } koppla(); }

function prova(f, p, nr) { const b = V.beslag[nr], q = `”${p.text}” Ni lägger fram ${b.nr}: ${b.namn}.`, lika = x => x.pastaende === p.id && [].concat(x.bevis).includes(nr);
  const br = (f.brott || []).find(lika); if (br && brutet(br.efter)) { V.brutet(br.id); min(br.min || 'bruten'); visa(q, [].concat(br.replik), true); V.set('tal-' + nu.id, MAX); tal(); fragor();
    const s = f.slut, sid = `${f.person}-${f.del}-slut`, slut = () => { if (s && brutet(s.nar) && !brutet(sid)) { V.brutet(sid); min(s.min || 'sluten'); visa('Det blir tyst i rummet.', [].concat(s.replik), true); vidare([].concat(s.ger || []), fragor); } };
    const g = [].concat(br.ger || []).filter(n => !V.har(n)), sista = s && brutet(s.nar) && !brutet(sid); if (g.length) vidare(g, sista ? slut : fragor); else if (sista) { gor().innerHTML = '<button class="kn" data-vidare style="width:100%;display:block">Fortsätt</button>'; gor().firstChild.onclick = slut; } return; }
  // En senare omgång kan ha svar på ett äldre påstående: "a:hemma"
  const na = (f.nastan || []).find(lika) || omg(f.person).filter(x => x !== f).flatMap(x => x.nastan || []).find(x => x.pastaende === `${f.del}:${p.id}` && [].concat(x.bevis).includes(nr)), provat = V.lista('provat'), k = `${f.person}/${f.del}/${p.id}/${nr}`, igen = provat.includes(k); if (!igen) lagg('provat', k);
  if (na) { min(na.min || 'spand'); visa(q, [].concat(na.replik)); return pastaenden(); }
  const fel = f.fel || ['Vad har det med saken att göra?'], i = +V.get('fel-' + nu.id) || 0; V.set('fel-' + nu.id, i + 1); min(kvar() > 2 ? 'spand' : 'sluten'); visa(q, [].concat(fel[i % fel.length])); const sc = $('rum').querySelector('.scen'); sc.classList.remove('skak'); void sc.offsetWidth; sc.classList.add('skak');
  if (!igen) { V.set('tal-' + nu.id, kvar() - 1); tal(); } if (kvar() <= 0) { V.set('paus-' + nu.id, Date.now() + PAUS * 1000); visa('Förhöret bryts.', [].concat(f.avbrott || 'Nu tar vi en paus.')); min('sluten'); return pausa(); } pastaenden(); }
function pausa() { const g = gor(); const rit = () => { const v = vila(); if (!nu) return clearInterval(klocka); if (!v) { clearInterval(klocka); V.set('tal-' + nu.id, MAX); V.set('paus-' + nu.id, 0); tal(); return fragor(); } g.innerHTML = `<div class="fragor"><h2>Paus i ${v} sekunder</h2><p>Gå igenom vad ni vet. Vilket påstående går emot något ni har sett?</p></div>`; }; clearInterval(klocka); rit(); klocka = setInterval(rit, 1000); }
function protokoll() { const d = document.createElement('div'); d.className = 'prot'; d.tabIndex = 0; d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', 'Protokoll'); d.innerHTML = `<div class="ltopp"><h2>Protokoll: ${esc(nu.namn)}</h2><button class="x" aria-label="Stäng">✕</button></div>` + V.lista('prot-' + nu.id).map(([q, s]) => `<p class="f">${esc(q)}</p>` + s.map(t => `<p${/^\(.*\)$/s.test(t) ? ' class="regi"' : ''}>${esc(t)}</p>`).join('')).join(''); const bort = () => d.remove(); d.querySelector('.x').onclick = bort; d.onkeydown = e => { if (e.key === 'Escape') bort(); }; document.body.append(d); d.querySelector('.x').focus(); }
const fran = () => { const h = decodeURIComponent(location.hash.slice(1)); h ? rum(h) : galleri(); };
addEventListener('hashchange', fran); fran();
})();
