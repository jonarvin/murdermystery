(() => {
const D = JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(window.DATA), c => c.charCodeAt(0)))), KEY = window.FALL.slug + ':ledtradar';
let S = {}; try { S = JSON.parse(localStorage.getItem(KEY)) || {}; } catch {}
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch {} };
const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; };
function rita() {
  const L = document.getElementById('lista'); L.replaceChildren();
  for (const d of D.delar) {
    L.append(el('h2', '', d.namn));
    for (const p of d.problem) {
      const t = el('details'), s = el('summary', '', p.rubrik), pr = el('span', 'pr'), inn = el('div', 'in'), n = p.steg.length;
      p.steg.forEach(() => pr.append(el('i'))); s.append(pr); t.append(s, inn); L.append(t);
      let fraga = false;
      const upp = fokus => {
        const k = S[p.id] || 0; inn.replaceChildren();
        [...pr.children].forEach((i, x) => i.classList.toggle('on', x < k)); pr.setAttribute('role', 'img'); pr.setAttribute('aria-label', `${k} av ${n} steg öppnade`);
        p.steg.slice(0, k).forEach((x, i) => { const q = el('p', 'steg' + (i === n - 1 ? ' sista' : '')); q.append(el('b', '', i + 1 + '.'), x); q.tabIndex = -1; inn.append(q); });
        if (fokus) inn.querySelector('.steg:last-of-type')?.focus({ preventScroll: true });
        if (k >= n) return;
        const sist = k === n - 1;
        if (sist && fraga) inn.append(el('p', 'varn', 'Nästa steg är hela svaret. Är ni säkra?'));
        const b = el('button', sist ? 'svar' : '', sist ? (fraga ? 'Ja, visa svaret' : 'Visa svaret') : k ? 'Nästa ledtråd' : 'Första ledtråden');
        b.onclick = () => { if (sist && !fraga) { fraga = true; upp(); inn.querySelector('button').focus(); return; } S[p.id] = k + 1; save(); upp(true); };
        inn.append(b);
      };
      upp();
    }
  }
}
document.getElementById('glom').onclick = () => { S = {}; save(); rita(); scrollTo(0, 0); };
rita();
})();
