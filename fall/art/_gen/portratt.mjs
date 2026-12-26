// Porträtten av alla elva: samma ljus, samma pensel, samma avstånd.
import { save, blob, ell, rect, lg, srand } from '../../../motor/bild/lib.mjs';
import { person } from '../../../motor/bild/ansikte.mjs';
import { F, PENSEL, penslar } from './folk.mjs';
const B = n => `filter="url(#b${n})"`;
const fonster = (x, y, w, h) => rect(x, y, w, h, '#c3d2d9', `${B(20)} opacity=".6"`) + rect(x + w / 2 - 5, y, 10, h, '#39474f', `${B(6)} opacity=".7"`) + rect(x, y + h * .46, w, 9, '#39474f', `${B(6)} opacity=".7"`);
const BG = { // två färger och en suddig antydan om rummet eller vägen bakom
  alma: ['#7b8a90', '#2b363c', () => fonster(-30, 30, 210, 360) + ell(90, 400, 60, 40, '#8f4a48', 20, .6) + ell(60, 430, 90, 40, '#3e5244', 20, .7)],
  birger: ['#82898a', '#2c3234', () => [0, 1, 2, 3, 4, 5, 6].map(i => rect(i * 92, 0, 8, 520, '#3a2f2c', `${B(8)} opacity=".6"`)).join('') + rect(0, 0, 600, 520, '#6d4a42', `${B(30)} opacity=".35"`) + rect(0, 540, 600, 220, '#aab4b8', `${B(30)} opacity=".5"`)],
  siv: ['#808b8e', '#333c40', () => rect(400, 60, 150, 190, '#4c5553', B(8)) + rect(414, 74, 122, 162, '#a9b2ad', B(10)) + fonster(-60, 20, 190, 340)],
  roland: ['#97a6ad', '#39464e', () => rect(0, 330, 600, 430, '#b9c4c9', `${B(30)} opacity=".55"`) + blob([[0, 250], [150, 210], [320, 245], [460, 200], [600, 240], [600, 360], [0, 360]], '#3c4a50', 14, .8)],
  ebba: ['#6f7c85', '#262f37', () => fonster(-40, 30, 200, 330) + [0, 1, 2, 3].map(i => rect(440 + i * 44, 70 + (i % 2) * 30, 34, 300, '#39434c', B(10))).join('')],
  gunvor: ['#7d8788', '#2e3638', () => Array.from({ length: 8 }, (_, i) => rect(400 + i * 27, 60 + (i % 3) * 10, 20, 150 - (i % 3) * 10, ['#5d4038', '#44525a', '#7a725d', '#3d4a43'][i % 4], B(8))).join('') + rect(380, 214, 240, 10, '#252b2d', B(6)) + fonster(-60, 30, 180, 350)],
  josef: ['#848f95', '#2d363c', () => fonster(430, 20, 220, 380) + rect(0, 60, 150, 420, '#515c62', `${B(20)} opacity=".6"`)],
  malin: ['#87949a', '#333e44', () => rect(0, 40, 170, 420, '#b7c5cb', `${B(30)} opacity=".6"`) + rect(450, 0, 8, 520, '#465259', B(6)) + rect(470, 120, 160, 200, '#5f6d74', `${B(14)} opacity=".7"`)],
  pontus: ['#8d9ba3', '#323e46', () => rect(0, 350, 600, 420, '#a9b6bc', `${B(30)} opacity=".6"`) + rect(420, 180, 220, 170, '#8a5a3c', `${B(14)} opacity=".6"`) + rect(440, 200, 90, 70, '#2f3a41', `${B(10)} opacity=".7"`)],
  torbjorn: ['#8b979a', '#2f393a', () => [30, 110, 175, 420, 500, 570].map((x, i) => rect(x, 0, 16 + (i % 3) * 9, 520, '#3b4441', `${B(8)} opacity=".75"`)).join('') + rect(0, 470, 600, 300, '#aab5b8', `${B(30)} opacity=".55"`)],
  katarina: ['#8a9498', '#31393d', () => blob([[-20, 420], [-20, 150], [70, 60], [160, 150], [160, 420]], '#c0ced4', 14, .7) + rect(65, 60, 9, 360, '#44525a', B(6)) + rect(440, 0, 60, 560, '#596469', `${B(20)} opacity=".6"`)],
};
const LAGE = { // x, y, skala, lutning
  alma: [300, 366, 1.52, 2], birger: [300, 356, 1.45, -2], siv: [300, 340, 1.5, -2], roland: [300, 334, 1.46, 1.5], ebba: [300, 336, 1.5, 3], gunvor: [294, 330, 1.48, 0],
  josef: [300, 330, 1.5, 1], malin: [304, 338, 1.5, -2.5], pontus: [300, 356, 1.46, 1], torbjorn: [300, 336, 1.43, -1], katarina: [300, 342, 1.46, 1.5],
};
const vill = process.argv.slice(2);
for (const [n, [a, b, x]] of Object.entries(BG)) {
  if (vill.length && !vill.includes(n)) continue;
  srand(5); const [px, py, s, rot] = LAGE[n], p = F[n];
  const fig = person({ bodyY: -46, ...p }, { x: px, y: py, s, rot, light: .45 }) + (p.efter ? `<g transform="translate(${px} ${py}) rotate(${rot}) scale(${s})">${p.efter(p)}</g>` : '');
  const body = `<g filter="url(#pensel)"><rect x="-20" y="-20" width="640" height="790" fill="url(#bg)"/>${x()}${penslar(330, a, b)}${ell(330, 480, 220, 320, '#0c1318', 50, .38)}${fig}</g>
<rect width="600" height="750" fill="url(#ljus)" style="mix-blend-mode:soft-light"/><rect width="600" height="750" fill="url(#skum)"/><g transform="rotate(-28 300 375)"><rect x="-260" y="-200" width="1120" height="1150" filter="url(#duk)" opacity=".16" style="mix-blend-mode:soft-light"/></g>`;
  save('portratt-' + n, 600, 750, PENSEL + lg('bg', [[0, a], [1, b]], 0, 0, 1, 1) + lg('ljus', [[0, '#e6f2fa', .6], [.45, '#e6f2fa', 0], [.6, '#0a1a24', 0], [1, '#0a1a24', .75]], 0, .1, 1, .6) + lg('skum', [[0, '#0c161d', 0], [.7, '#0c161d', 0], [1, '#0c161d', .4]]), body, { grain: .24, vig: .45, tint: '#7fa3b8', to: .22 });
}
