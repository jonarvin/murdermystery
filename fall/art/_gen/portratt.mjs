// De sex porträtten från nattåget: varmt lampljus i mässing från vänster, kall snönatt i fönstret till höger.
// node fall/art/_gen/portratt.mjs [id …]
import { save, ell, rect, lg, rg, srand, rnd, f1, blob } from '../../../motor/bild/lib.mjs';
import { person } from '../../../motor/bild/ansikte.mjs';
import { F, PENSEL, penslar } from './folk.mjs';
const B = n => `filter="url(#b${n})"`;
// Kupéfönster med snöyra, gran i mörkret och mässingslist
function fonster(x, y, w, h, gran = 1) {
  let s = rect(x - 16, y - 16, w + 32, h + 32, '#2a1810', B(6)) + rect(x - 7, y - 7, w + 14, h + 14, '#a87a3c', `${B(4)} opacity=".8"`) + `<svg x="${x}" y="${y}" width="${w}" height="${h}">` + rect(0, 0, w, h, 'url(#natt)');
  if (gran) for (let i = 0; i < 6; i++) { const a = rnd(-20, w + 20), t = rnd(.25, .55) * h, b = rnd(26, 52); s += `<path d="M${f1(a)} ${f1(t)}L${f1(a + b)} ${h}H${f1(a - b)}Z" fill="#14263a" opacity=".75" ${B(6)}/>`; }
  s += ell(w / 2, h, w, h * .16, '#a9c4dc', 14, .6);
  for (let i = 0; i < 70; i++) { const a = rnd(w), b = rnd(h), r = rnd(1.2, 4.6); s += `<path d="M${f1(a)} ${f1(b)}l${f1(-r * 3.4)} ${f1(r * 1.3)}" stroke="#e8f3fc" stroke-width="${f1(r)}" stroke-linecap="round" opacity="${rnd(.3, .85).toFixed(2)}" ${B(r > 3 ? 2 : 1)}/>`; }
  return s + '</svg>' + rect(x, y + h * .3, w, 6, '#5c3f22', `${B(3)} opacity=".85"`);
}
// Mässingslampa med skärm och sken
const lampa = (x, y, s = 1) => `<g transform="translate(${x} ${y}) scale(${s})">${ell(0, 10, 190, 190, '#ffb14a', 50, .5)}${ell(0, 16, 90, 90, '#ffd486', 30, .6)}${rect(-5, 20, 10, 120, '#b98639', B(4))}${blob([[-34, 38], [-22, -26], [22, -26], [34, 38], [0, 46]], '#ffe3a6', 4)}${ell(0, 34, 30, 8, '#fff8e2', 4)}${ell(0, 140, 26, 8, '#9a6b2b', 4)}</g>`;
const panel = (n = 7, o = .5) => Array.from({ length: n + 1 }, (_, i) => rect(i * 600 / n - 3, 0, 5, 750, '#1c0e08', `${B(4)} opacity="${o}"`) + rect(i * 600 / n + 4, 0, 2, 750, '#b07a4a', `${B(2)} opacity=".25"`)).join('');
const gardin = (x, w, c = '#5e2428') => rect(x, -20, w, 640, c, B(6)) + Array.from({ length: 5 }, (_, i) => rect(x + (i + .3) * w / 5, -20, w / 14, 640, i % 2 ? '#8f4040' : '#2b0f13', `${B(6)} opacity=".6"`)).join('');
const BG = {
  helena: () => panel(6) + fonster(420, 60, 230, 380) + gardin(566, 60),
  dario: () => panel(5) + fonster(448, 40, 200, 420) + rect(-20, 330, 170, 14, '#a87a3c', B(6)) + rect(-20, 344, 150, 120, '#5b3423', `${B(10)} opacity=".8"`),
  nadja: () => panel(8, .35) + fonster(400, 90, 240, 340),
  leif: () => panel(6) + fonster(456, 50, 190, 400) + rect(-20, 60, 230, 7, '#c08d44', B(3)) + rect(-20, 84, 230, 5, '#c08d44', B(3)),
  margareta: () => panel(5) + fonster(430, 30, 230, 400) + gardin(380, 56, '#5a3a26'),
  emil: () => panel(9, .4) + fonster(410, 70, 110, 330) + fonster(562, 86, 110, 300) + rect(-20, 470, 640, 9, '#b98639', `${B(4)} opacity=".7"`),
};
const LAMPA = { helena: [74, 150, 1], dario: [100, 130, .9], nadja: [58, 200, .9], leif: [60, 210, 1], margareta: [86, 120, 1.05], emil: [64, 160, .85] };
const LAGE = { helena: [300, 340, 1.37, -1.5], dario: [300, 348, 1.36, 2.5], nadja: [300, 336, 1.4, -2.5], leif: [298, 338, 1.33, 1.5], margareta: [300, 334, 1.38, 1], emil: [300, 342, 1.37, -2.5] };
const vill = process.argv.slice(2);
for (const [n, rum] of Object.entries(BG)) {
  if (vill.length && !vill.includes(n)) continue;
  srand(5); const [x, y, s, rot] = LAGE[n], p = F[n], bak = rum();
  const fig = person({ bodyY: -46, ...p }, { x, y, s, rot, light: p.beard ? 0 : 1 }) + (p.efter ? `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${s})">${p.efter(p)}</g>` : '');
  const body = `<g filter="url(#pensel)"><rect x="-20" y="-20" width="640" height="790" fill="url(#bg)"/><g ${B(3)}>${bak}</g><g opacity=".55">${penslar(200, '#8a5a34', '#22303f')}</g>${lampa(...LAMPA[n])}${ell(320, 470, 215, 330, '#0a0d12', 50, .45)}${fig}</g>
<rect width="600" height="750" fill="url(#ljus)" style="mix-blend-mode:soft-light"/><rect width="600" height="750" fill="url(#skum)"/><g transform="rotate(-28 300 375)"><rect x="-260" y="-200" width="1120" height="1150" filter="url(#duk)" opacity=".15" style="mix-blend-mode:soft-light"/></g>`;
  save('portratt-' + n, 600, 750, PENSEL + lg('bg', [[0, '#7a4c2c'], [.5, '#472b1e'], [1, '#161a22']], 0, 0, 1, 1) + lg('natt', [[0, '#1d3654'], [.6, '#3d6184'], [1, '#86a9c6']]) + lg('ljus', [[0, '#ffd28a', .75], [.45, '#ffdca6', .12], [.62, '#0c1c30', 0], [1, '#0a1c38', .7]], 0, .15, 1, .55) + lg('skum', [[0, '#0c0f16', 0], [.7, '#0c0f16', 0], [1, '#0c0f16', .45]]), body, { grain: .22, vig: .5, tint: '#c79a68', to: .12 });
}
