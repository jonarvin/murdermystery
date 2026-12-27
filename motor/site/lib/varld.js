// Delat av brottsplatsen och förhörsrummet: hämtar de delar som är upplåsta och håller reda på beslagen.
(() => {
const F = window.FALL, LS = F.slug + ':';
const get = k => { try { return localStorage.getItem(LS + k); } catch { return null; } }, set = (k, v) => { try { localStorage.setItem(LS + k, v); } catch {} };
const lista = k => { try { return JSON.parse(get(k) || '[]'); } catch { return []; } };
const esc = t => String(t ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
const load = src => new Promise((ok, no) => { const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = no; document.head.append(s); });
const V = window.VARLDEN = { rum: [], beslag: {}, forhor: [], delar: [], get, set, lista, esc, load,
  bild: n => !n ? '' : n.startsWith('min-') ? `../forhor/bild/${n}.jpg` : '../plats/bild/' + (/\.\w+$/.test(n) ? n : n + '.webp'),
  har: nr => lista('beslag').includes(+nr) };

V.ladda = async () => {
  for (const k of F.kuvert.filter(k => F.varld.includes(k.id))) {
    let d; if (!k.last) { await load(`../data/varld-${k.id}.js`).catch(() => {}); const t = window.VARLD?.[k.id]; if (t) d = JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(t), c => c.charCodeAt(0)))); }
    else { const kod = get('kuvert-' + k.id); if (!kod) continue; await load(`../data/varld-${k.id}.js`).catch(() => {}); if (window.LOCKED?.['varld-' + k.id]) { const t = await unlock('varld-' + k.id, kod); if (t) d = JSON.parse(t); } }
    if (!d) continue; V.delar.push(k.id);
    V.rum.push(...d.rum); for (const b of d.beslag) V.beslag[b.nr] = b; V.forhor.push(...d.forhor.map(f => ({ ...f, del: k.id })));
    for (const [id, t] of Object.entries(d.tillagg)) { const r = V.rum.find(r => r.id === id); if (!r) continue; for (const p of t.punkter) { const i = r.punkter.findIndex(x => x.id === p.id); i < 0 ? r.punkter.push(p) : r.punkter[i] = { ...p, ny: k.id }; } r.dorrar = [...(r.dorrar || []), ...t.dorrar]; }
  }
  if (!V.delar.length) throw new Error('Innehållet kunde inte hämtas. Kontrollera uppkopplingen och ladda om sidan.');
};

// Registrera ett beslag. Ett kort från ett förhör räknas också som att förhöret har kommit dit.
V.registrera = nr => { nr = +nr; if (!V.beslag[nr]) return false; const l = lista('beslag'); if (!l.includes(nr)) { l.push(nr); set('beslag', JSON.stringify(l)); }
  for (const f of V.forhor) for (const b of [...(f.brott || []), ...(f.slut ? [{ ...f.slut, id: f.person + '-' + f.del + '-slut' }] : [])]) if ([].concat(b.ger || []).includes(nr)) V.brutet(b.id);
  rita(); return true; };
V.brutet = id => { const l = lista('brott'); if (!l.includes(id)) { l.push(id); set('brott', JSON.stringify(l)); } };

// Kortet som visas när något säkras
V.visaKort = (nrs, efter, nya) => { const ko = [].concat(nrs).filter(n => V.beslag[n]); const nasta = () => { const nr = ko.shift(); if (nr == null) return efter?.(); const b = V.beslag[nr], ny = nya || !V.har(nr); V.registrera(nr);
    const d = document.createElement('div'); d.className = 'kortlager'; d.innerHTML = `<div class="kort" role="dialog" aria-modal="true" aria-label="Beslag ${nr}">${b.bild ? `<img src="${esc(V.bild(b.bild))}" alt="">` : ''}<p class="nr">${nr}</p><h2>${esc(b.namn)}</h2><p>${esc(b.text)}</p><p class="hog">${ny ? 'Säg numret högt, så kan de andra föra in det.' : 'Det här har ni redan.'}</p><button class="kn">Fortsätt</button></div>`;
    document.body.append(d); const btn = d.querySelector('button'); btn.focus(); btn.onclick = () => { d.remove(); nasta(); }; d.onkeydown = e => { if (e.key === 'Escape') btn.click(); }; }; nasta(); };

// Beslagslådan
const lada = document.createElement('div'); lada.className = 'lada'; lada.hidden = true; lada.setAttribute('role', 'dialog'); lada.setAttribute('aria-label', 'Beslag'); lada.setAttribute('aria-modal', 'true');
let val = null, forra;
function rita() { document.querySelectorAll('[data-antal]').forEach(e => { e.textContent = lista('beslag').filter(n => V.beslag[n]).length; }); if (lada.hidden) return;
  const l = lista('beslag').filter(n => V.beslag[n]);
  lada.innerHTML = `<div class="ltopp"><h2>${val ? 'Vilket bevis lägger ni fram?' : 'Beslag'}</h2><button class="x" aria-label="Stäng">✕</button></div>
    ${val ? '' : '<form class="infor"><label for="bnr">För in ett nummer som någon annan har hittat</label><div><input id="bnr" inputmode="numeric" maxlength="3" autocomplete="off" placeholder="000"><button class="kn">För in</button></div><p class="besked" role="status"></p></form>'}
    <div class="kortlista">${l.length ? l.map(n => { const b = V.beslag[n]; return `<${val ? 'button' : 'details'} class="post" data-nr="${n}">${val ? '' : '<summary>'}${b.bild ? `<img src="${esc(V.bild(b.bild))}" alt="" loading="lazy">` : '<i aria-hidden="true"></i>'}<span><b>${n}</b> ${esc(b.namn)}</span>${val ? '' : '</summary><p>' + esc(b.text) + '</p>'}${val ? '</button>' : '</details>'}`; }).join('') : '<p class="tomt">Inga beslag än. Undersök brottsplatsen eller för in ett nummer.</p>'}</div>`;
  lada.querySelector('.x').onclick = V.stang; const f = lada.querySelector('form');
  if (f) f.onsubmit = e => { e.preventDefault(); const n = +f.querySelector('input').value, m = f.querySelector('.besked');
    if (V.har(n) && V.beslag[n]) m.textContent = 'Det har ni redan fört in.'; else if (V.beslag[n]) { V.visaKort(n); } else m.textContent = 'Numret finns inte bland det som är öppet i den här telefonen. Kontrollera siffrorna, eller öppna samma kuvert här först.'; };
  if (val) lada.querySelectorAll('.post').forEach(b => b.onclick = () => { const v = val; V.stang(); v(+b.dataset.nr); }); }
V.oppna = valj => { val = typeof valj === 'function' ? valj : null; forra = document.activeElement; lada.hidden = false; rita(); lada.scrollTop = 0; lada.querySelector('.x').focus(); };
V.stang = () => { lada.hidden = true; val = null; forra?.focus?.(); };
V.start = () => { document.body.append(lada); lada.addEventListener('keydown', e => { if (e.key === 'Escape') { e.stopPropagation(); V.stang(); } }); document.querySelectorAll('[data-beslag]').forEach(b => b.onclick = () => V.oppna()); rita(); };
addEventListener('storage', e => { if (!e.key || e.key === LS + 'beslag') rita(); if (e.key?.startsWith(LS + 'kuvert-')) location.reload(); });
})();
