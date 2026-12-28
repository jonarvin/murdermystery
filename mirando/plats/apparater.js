// Saker i teatern som går att använda. Svaren finns bara krypterade.
window.APPARATER = (() => {
const css = document.createElement('style'); css.textContent = `
.hjul{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:4px 0 14px}
.hjul>div{background:linear-gradient(90deg,#1b0d08,#5b2a17 22%,#7a3b20 50%,#5b2a17 78%,#1b0d08);border-radius:4px;display:grid;overflow:hidden;box-shadow:inset 0 0 0 2px #c9a24e}
.hjul.spelkort>div{background:linear-gradient(90deg,#1c1a16,#6d6353 22%,#8d816b 50%,#6d6353 78%,#1c1a16)}
.hjul button{border:0;background:#0003;min-height:46px;font-size:20px;color:#f4dfa8}.hjul button:hover{background:#0006}
.hjul output{display:grid;justify-items:center;gap:4px;padding:10px 2px 8px;font-size:14px;color:#f8ecd0}.hjul svg{width:52px;height:52px}
.hjul.spelkort output{background:#f6f0e0;color:#1c1712;margin:0 6px;border-radius:3px}
.appsvar{min-height:1.5em;font-weight:700;color:#ffcf9a;margin:10px 0}
.lapp{background:#fbf6e6;color:#1e2a44;padding:18px 18px 20px;border-radius:2px;margin:8px 0;box-shadow:0 8px 24px #0008;transform:rotate(-.6deg)}
.appbild{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;margin:0 0 10px}
.piano canvas{display:block;width:100%;height:auto;border-radius:3px;background:#120c08}
.piano .del{font:700 18px Oswald,sans-serif;color:#e2b13c;margin:10px 0 2px;min-height:1.5em}.piano .om{margin:0 0 12px;min-height:3em}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}`; document.head.append(css);
const s = (d, x = '') => `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}${x}</svg>`;
const TECKEN = [
  ['Måne', s('<path d="M31 7a18 18 0 1 0 9 26A15 15 0 0 1 31 7z"/>')], ['Fågel', s('<path d="M5 20q8-10 17-4 4-9 12-8 4 1 5 5l5 2-5 3q0 14-14 15-9 0-13-7L4 34q2-8 9-10"/><path d="M22 33v8M28 32v9"/><circle cx="35" cy="13" r=".8"/>')],
  ['Hand', s('<path d="M15 43V28l-6-8q2-4 6 0l3 3V9q3-3 5 0v12-15q3-3 5 0v15-12q3-3 5 0v14-8q3-3 5 0v18q0 8-6 10z"/>')], ['Aska', s('<path d="M6 40h36L31 28q-7-6-14 0z"/><path d="M18 21q-4-5 0-9t0-8M28 20q4-4 0-8t1-7"/>')],
  ['Öga', s('<path d="M4 24q20-22 40 0-20 22-40 0z"/><circle cx="24" cy="24" r="6"/>')], ['Ägg', s('<path d="M24 5c9 0 14 13 14 22a14 15 0 0 1-28 0C10 18 15 5 24 5z"/>')],
  ['Nyckel', s('<circle cx="14" cy="16" r="8"/><path d="m20 22 19 19M33 35l5-5M28 30l4-4"/>')], ['Eld', s('<path d="M24 4q2 10 9 16t5 14a14 12 0 0 1-28 0q0-7 5-11 1 5 4 6 0-14 5-25z"/><path d="M24 44q-7-3-5-9 2-4 5-7 3 3 5 7 2 6-5 9"/>')]];
const farg = (d, c) => `<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="${c}" d="${d}"/></svg>`;
const KORT = [['Klöver', farg('M24 6a8 8 0 0 1 7 12 8 8 0 1 1-4 14q0 6 5 10H16q5-4 5-10a8 8 0 1 1-4-14 8 8 0 0 1 7-12z', '#1c1712')], ['Ruter', farg('M24 4 39 24 24 44 9 24z', '#b3241d')], ['Hjärter', farg('M24 43C8 29 5 22 7 14 10 5 21 6 24 14 27 6 38 5 41 14 43 22 40 29 24 43z', '#b3241d')], ['Spader', farg('M24 4C39 18 43 24 41 31 38 37 30 37 27 33q0 5 5 10H16q5-5 5-10C18 37 10 37 7 31 5 24 9 18 24 4z', '#1c1712')]];

function hjul(el, api, { id, lista, klass, knapp, fel, vid }) {
  let lage; try { lage = JSON.parse(api.hamta('lage')); } catch {} lage ||= [0, 0, 0, 0];
  el.innerHTML = `<div class="hjul ${klass}"></div><button class="kn" style="width:100%">${knapp}</button><p class="appsvar" role="status"></p>`; const h = el.querySelector('.hjul'), m = el.querySelector('.appsvar');
  lage.forEach((_, i) => { const d = document.createElement('div'); d.innerHTML = `<button aria-label="Skiva ${i + 1}, uppåt">▲</button><output aria-live="polite"></output><button aria-label="Skiva ${i + 1}, nedåt">▼</button>`; const o = d.querySelector('output'), rit = () => { const [n, b] = lista[lage[i]]; o.innerHTML = b + n; }; const [u, n] = d.querySelectorAll('button'), vrid = k => { lage[i] = (lage[i] + k + lista.length) % lista.length; api.spara('lage', JSON.stringify(lage)); m.textContent = ''; rit(); }; u.onclick = () => vrid(1); n.onclick = () => vrid(-1); rit(); h.append(d); });
  const prova = async (kod, tyst) => { const svar = await api.las(id, kod); if (svar === null) { if (!tyst) m.textContent = fel[Math.floor(Math.random() * fel.length)]; return; } api.spara('kod', kod); el.innerHTML = svar; vid(); };
  el.querySelector('.kn').onclick = e => { const b = e.currentTarget; b.disabled = true; prova(lage.map(x => lista[x][0]).join(' ')).catch(x => { m.textContent = x.message; }).finally(() => { b.disabled = false; }); };
  if (api.hamta('kod')) prova(api.hamta('kod'), true).catch(() => {});
}
const ladan = (el, api) => hjul(el, api, { id: 'ladan', lista: TECKEN, klass: '', knapp: 'Tryck på locket', fel: ['Locket rör sig inte.', 'Något klickar. Sedan ingenting.', 'Låst. Lådan verkar road.'], vid: () => api.beslag(117) });
const kortlaset = (el, api) => hjul(el, api, { id: 'kortlaset', lista: KORT, klass: 'spelkort', knapp: 'Tryck på panelen', fel: ['Panelen rör sig inte.', 'Skivorna snurrar tillbaka ett hack. Fel.', 'Ingenting. Bara ett svagt drag vid golvet.'], vid: () => {} });

// Pianot: rullen, tangenterna och valsen
const N = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 }, not = t => { const [, b, x, o] = t.match(/^([A-G])([#b]?)(\d)$/); return 12 * (+o + 1) + N[b] + (x === '#' ? 1 : x === 'b' ? -1 : 0); };
const A1 = ['Am|E5:2 C5:1', 'Am|A4:3', 'Dm|F5:2 D5:1', 'Am|C5:2 E5:1', 'E7|D5:1 C5:1 B4:1', 'E7|G#4:2 B4:1', 'Am|C5:1 B4:1 A4:1', 'Am|E5:3', 'Am|E5:2 C5:1', 'Am|A4:2 A5:1', 'Dm|G5:1 F5:1 D5:1', 'Am|E5:2 C5:1', 'E7|B4:1 D5:1 G#4:1', 'E7|B4:1 C5:1 B4:1', 'Am|A4:3', 'Am|'];
const M = ['F|A5:2 G5:1', 'F|C6:3', 'Dm|A5:2 F5:1', 'Dm|D5:3', 'Bb|D5:1 F5:1 Bb5:1', 'C7|G5:2 E5:1', 'F|F5:3', 'C7|G5:1 A5:1 Bb5:1', 'F|C6:2 A5:1', 'F|F5:3', 'A7|E5:1 G5:1 C#6:1', 'Dm|D6:2 A5:1', 'Bb|Bb5:1 A5:1 G5:1', 'F|A5:2 F5:1', 'E7|E5:1 D5:1 B4:1', 'E7|G#4:3'];
const VANSTER = { Am: ['A2', 'C4 E4'], Dm: ['D3', 'F4 A4'], E7: ['E2', 'G#3 D4'] }, BRED = { F: ['F2', 'C3', 'A3'], Dm: ['D2', 'A2', 'F3'], Bb: ['Bb1', 'F2', 'D3'], C7: ['C2', 'Bb2', 'E3'], A7: ['A1', 'G2', 'C#3'], E7: ['E2', 'B2', 'G#3'] };
const TON = []; { let t = 0; const S = .42; const takt = (r, bred) => { const [ack, mel] = r.split('|'); let b = 0; for (const x of mel.split(' ').filter(Boolean)) { const [n, d] = x.split(':'); TON.push([t + b * S, d * S * .92, not(n), .5]); b += +d; }
  if (bred) { const [a, c, e] = BRED[ack]; TON.push([t, 2.8 * S, not(a), .4], [t + .06, 2.7 * S, not(e), .34], [t + S, .9 * S, not(c), .24], [t + 2 * S, .9 * S, not(e), .24]); } else { const [a, c] = VANSTER[ack]; TON.push([t, .9 * S, not(a), .36]); for (const k of [1, 2]) for (const x of c.split(' ')) TON.push([t + k * S, .5 * S, not(x), .2]); } t += 3 * S; };
  A1.forEach(r => takt(r)); TON.mitt = t; M.forEach(r => takt(r, true)); TON.sen = t; A1.forEach(r => takt(r)); TON.slut = t + 1.2; TON.sort((a, b) => a[0] - b[0]); }
const DEL = t => t < TON.mitt ? ['Valsen', 'Tangenterna går ner och upp av sig själva. Pallen är tom.'] : t < TON.sen ? ['Mellandelen', 'Vänsterhandens grepp blir breda. Tio tangenter i taget, ibland fler.'] : ['Valsen igen', 'Rullen matas vidare. Den räcker i nitton minuter.'];
function pianot(el, api) {
  el.innerHTML = '<div class="piano"><canvas width="720" height="430" role="img" aria-label="Pappersrulle med hål och en klaviatur där tangenterna rör sig"></canvas><p class="del" aria-live="polite"></p><p class="om"></p><button class="kn" style="width:100%">Slå på strömbrytaren</button></div>';
  const c = el.querySelector('canvas'), x = c.getContext('2d'), b = el.querySelector('button'), del = el.querySelector('.del'), om = el.querySelector('.om'), L = 33, H = 88, VIT = [0, 2, 4, 5, 7, 9, 11], vita = []; for (let n = L; n <= H; n++) if (VIT.includes(n % 12)) vita.push(n);
  const bw = 720 / vita.length, X = n => VIT.includes(n % 12) ? [vita.indexOf(n) * bw, bw] : [vita.indexOf(n - 1) * bw + bw * .68, bw * .64]; let ac, ut, start = 0, pa = false, i = 0, varv = 0, raf, senast = '';
  const tid = () => pa ? (performance.now() - start) / 1000 : 0;
  const spela = (n, d, v, nar) => { if (!ac) return; const f = 440 * 2 ** ((n - 69) / 12), t = ac.currentTime + nar; for (const [m, g, de] of [[1, 1, 0], [1.003, .5, 0], [2, .34, 0], [3, .12, 0], [4.02, .06, 0]]) { const o = ac.createOscillator(), a = ac.createGain(); o.frequency.value = f * m; o.type = m < 2 ? 'triangle' : 'sine'; a.gain.setValueAtTime(0, t); a.gain.linearRampToValueAtTime(v * g * .3, t + .006); a.gain.exponentialRampToValueAtTime(.0008, t + Math.max(.35, d * 1.5) / Math.sqrt(m)); o.connect(a).connect(ut); o.start(t); o.stop(t + Math.max(.4, d * 1.6)); } };
  function rit() { const t = tid(), lt = t - varv * TON.slut; x.fillStyle = '#e9d9b3'; x.fillRect(0, 0, 720, 300); x.fillStyle = '#d9c492'; for (let k = 0; k < 12; k++) x.fillRect(0, ((k * 27 + t * 110) % 324) - 12, 720, 1); x.fillStyle = '#1b130c';
    const nere = new Set(); for (const [s0, d, n] of TON) { for (const o of [0, TON.slut]) { const y = 292 - (s0 + o - lt) * 110, h = d * 110; if (y > -20 && y - h < 292) { const [a, w] = X(n); x.beginPath(); x.roundRect(a + w * .25, y - h, w * .5, Math.max(6, h - 4), 4); x.fill(); } } if (pa && lt >= s0 && lt < s0 + d) nere.add(n); }
    x.fillStyle = '#7b5a2c'; x.fillRect(0, 286, 720, 14); x.fillStyle = '#c9a24e'; x.fillRect(0, 290, 720, 3);
    for (const n of vita) { const [a, w] = X(n), p = nere.has(n); x.fillStyle = p ? '#cdbf9d' : '#f7f1e1'; x.fillRect(a + 1, 300 + (p ? 6 : 0), w - 2, 122); } for (let n = L; n <= H; n++) if (!VIT.includes(n % 12)) { const [a, w] = X(n), p = nere.has(n); x.fillStyle = p ? '#4b3a2a' : '#17110c'; x.fillRect(a, 300, w, p ? 80 : 74); } }
  function varje() { const t = tid(); while (true) { if (i >= TON.length) { i = 0; varv++; } const [s0, d, n, v] = TON[i], nar = s0 + varv * TON.slut - t; if (nar > .25) break; if (nar > -.1) spela(n, d, v, Math.max(0, nar)); i++; }
    const vv = Math.max(0, Math.floor(t / TON.slut)), [a, o] = DEL(t - vv * TON.slut); if (a !== senast) { senast = a; del.textContent = a; om.textContent = o; } const spar = varv; varv = vv; rit(); varv = spar; raf = requestAnimationFrame(varje); }
  const av = () => { pa = false; cancelAnimationFrame(raf); if (ac) { const g = ac; ut.gain.linearRampToValueAtTime(0, g.currentTime + .08); setTimeout(() => g.close(), 150); ac = null; } };
  b.onclick = () => { if (pa) { av(); b.textContent = 'Slå på strömbrytaren'; del.textContent = 'Pianot stannar'; om.textContent = 'Tangenterna reser sig. Det pyser till i bälgen.'; senast = ''; varv = 0; rit(); return; }
    try { ac = new (window.AudioContext || window.webkitAudioContext)(); ut = ac.createGain(); ut.gain.value = .5; ut.connect(ac.destination); ac.resume(); } catch { ac = null; } pa = true; i = 0; varv = 0; start = performance.now() + 500; b.textContent = 'Slå av'; api.beslag(604); varje(); };
  rit(); return av;
}
return { ladan, kortlaset, pianot };
})();
