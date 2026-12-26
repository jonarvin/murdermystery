// De åtta porträtten: samma rum, samma ljus, samma avstånd.
import { save, blob, ell, rect, lg, rg, srand, rnd, f1, pick, mix } from '../../../motor/bild/lib.mjs';
import { person } from '../../../motor/bild/ansikte.mjs';
import { F, PENSEL, penslar, yta as P, streck as S } from './folk-bas.mjs';
import { underarmMedPipa } from './folk-figur.mjs';
const B = n => `filter="url(#b${n})"`;
// Hyttan bakom, oskarp: tegel, ett bågfönster eller ugnens sken
const tegel = (a, b) => { let s = ''; for (let r = 0; r < 24; r++) for (let k = -1; k < 9; k++) s += rect(k * 78 + (r % 2) * 39, r * 32, 74, 28, mix(a, b, rnd(0, 1)), `opacity="${rnd(.25, .6).toFixed(2)}"`); return `<g filter="url(#b4)">${s}</g>`; };
const fonster = (x, y, w, h, c = '#cfd3c2') => P(`M${x} ${y + h}V${y + w / 2}Q${x} ${y} ${x + w / 2} ${y}Q${x + w} ${y} ${x + w} ${y + w / 2}V${y + h}Z`, c, `${B(14)} opacity=".55"`) + rect(x + w / 2 - 4, y, 8, h, '#2b221d', `${B(6)} opacity=".6"`) + rect(x, y + h * .5, w, 8, '#2b221d', `${B(6)} opacity=".6"`);
const glod = (x, y, r = 90, o = .8) => ell(x, y, r * 2.2, r * 2.2, '#d9611e', 50, .4 * o) + ell(x, y, r, r, '#ff9a3c', 30, .7 * o) + ell(x, y, r * .45, r * .45, '#ffe2a0', 20, .8 * o);
const LAGE = { // x, y, skala, lutning, ton, bakgrund
  ingegerd: [300, 366, 1.44, 2, '#6d5a4c', '#241c1a', () => fonster(430, 40, 190, 380)],
  filip: [300, 338, 1.46, -1.5, '#66594f', '#221c1c', () => glod(70, 300, 60, .6)],
  camilla: [300, 334, 1.48, 1.5, '#6a5b50', '#221d1e', () => fonster(-60, 30, 190, 390)],
  stellan: [300, 338, 1.4, 1, '#6b5a4c', '#241d1b', () => fonster(440, 30, 190, 390)],
  evert: [300, 354, 1.42, -1.5, '#6d5344', '#241a17', () => glod(520, 330, 80)],
  nour: [282, 384, 1.42, 1.5, '#6b5143', '#221917', () => glod(60, 340, 80)],
  ove: [300, 338, 1.46, 1, '#6a5c50', '#231d1b', () => fonster(-70, 40, 190, 380)],
  mona: [300, 342, 1.44, -1.5, '#6d5a4b', '#241c1a', () => glod(530, 340, 60, .6)],
};
const vill = process.argv.slice(2);
for (const [n, [px, py, s, rot, a, b, x]] of Object.entries(LAGE)) {
  if (vill.length && !vill.includes(n)) continue;
  srand(5); const p = F[n];
  const bak = tegel(a, b) + rect(0, 0, 600, 750, 'url(#djup)') + x() + penslar(200, a, b);
  const fig = person({ bodyY: -46, ...p }, { x: px, y: py, s, rot, light: .35 }) + (n === 'nour' ? underarmMedPipa(p) : '');
  const body = `<g filter="url(#pensel)"><rect x="-20" y="-20" width="640" height="790" fill="url(#bg)"/>${bak}${ell(330, 480, 230, 330, '#0e0a0a', 50, .45)}${fig}</g>
<rect width="600" height="750" fill="url(#ljus)" style="mix-blend-mode:soft-light"/><rect width="600" height="750" fill="url(#skum)"/><g transform="rotate(-28 300 375)"><rect x="-260" y="-200" width="1120" height="1150" filter="url(#duk)" opacity=".08" style="mix-blend-mode:soft-light"/></g>`;
  save('portratt-' + n, 600, 750, PENSEL + lg('bg', [[0, a], [1, b]], 0, 0, 1, 1) + lg('djup', [[0, '#120c0b', .1], [1, '#120c0b', .7]]) + lg('ljus', [[0, '#ffe9c8', .7], [.45, '#ffe9c8', 0], [.6, '#120a10', 0], [1, '#120a10', .75]], 0, .1, 1, .6) + lg('skum', [[0, '#120c0c', 0], [.7, '#120c0c', 0], [1, '#120c0c', .4]]), body, { grain: .24, vig: .45, tint: '#c98a55', to: .16 });
}
