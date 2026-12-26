// Gruppfotot utanför hyttan, lördag kväll.
import { save, blob, ell, rect, lg, srand, rnd, f1, pick } from '../../../motor/bild/lib.mjs';
import { person } from '../../../motor/bild/ansikte.mjs';
import { F, PENSEL, satStran, yta as P, streck as S } from './folk-bas.mjs';
import { MARK } from './folk-figur.mjs';
import { KROPP } from './folk-klader.mjs';
const B = n => `filter="url(#b${n})"`, W = 1400, H = 900;
satStran(.8, .95); srand(41);

// ---------- Hyttan ----------
let s = rect(-20, -20, W + 40, H + 40, '#8f5a44');
const GY = 742; // där väggen möter gården
const mur = (x0, y0, x1, y1, bh = 26, bw = 88) => { let t = ''; for (let y = y0, r = 0; y < y1; y += bh, r++) for (let x = x0 - (r % 2) * bw / 2; x < x1; x += bw) t += rect(x, y, bw - 3, bh - 3, pick(['#8f5140', '#84462f', '#985a46', '#7a4133', '#935845', '#894d3a', '#6d3b2f']), `opacity="${rnd(.6, 1).toFixed(2)}"`); return t; };
s += rect(-20, -20, W + 40, GY + 20, '#8d7463') + `<g filter="url(#b1)">${mur(-20, -20, W + 20, GY)}</g>`;
// port i mitten, öppen, med ugnens sken långt in
const PX = 700, PB = 250, PT = 210; const bage = (b, t) => `M${PX - b} ${GY}V${t + 110}Q${PX - b} ${t} ${PX} ${t}Q${PX + b} ${t} ${PX + b} ${t + 110}V${GY}Z`;
s += P(bage(PB + 26, PT - 26), '#7a3d2c') + [...Array(27)].map((_, i) => { const a = Math.PI * (i / 26), x = PX - Math.cos(a) * (PB + 13), y = PT + 108 - Math.sin(a) * 122; return `<rect x="-8" y="-14" width="16" height="28" fill="${pick(['#a85a40', '#8f4630', '#b86a4e'])}" transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(-90 + (i / 26) * 180)})"/>`; }).join('') + P(bage(PB, PT), '#17100e') + `<clipPath id="port"><path d="${bage(PB, PT)}"/></clipPath><g clip-path="url(#port)">${rect(440, 560, 520, 200, '#2a1d17')}${ell(700, 470, 200, 170, '#e0651c', 50, .42)}${P('M590 640V430Q590 360 700 352Q810 360 810 430V640Z', '#3b241b')}${rect(590, 470, 220, 8, '#20130e')}${ell(700, 520, 46, 52, '#ff8c2c', 14, .9)}${P('M672 556V512Q672 490 700 490Q728 490 728 512V556Z', '#ffd98a')}${ell(700, 640, 170, 30, '#c25a1c', 20, .6)}${[480, 540, 880, 930].map(x => rect(x, 200, 7, 480, '#0c0807')).join('')}${rect(440, 318, 520, 9, '#0c0807')}</g>`;
// portblad uppslagna mot väggen
for (const q of [-1, 1]) { const x0 = q < 0 ? PX - PB - 26 - 176 : PX + PB + 26; s += rect(x0 + 6, PT + 88, 176, GY - PT - 92, '#000', `${B(8)} opacity=".4"`) + rect(x0, PT + 80, 176, GY - PT - 84, '#3f5a4c') + [...Array(8)].map((_, i) => rect(x0 + i * 22, PT + 80, 2, GY - PT - 84, '#1f3128', 'opacity=".7"')).join('') + rect(x0, PT + 130, 176, 14, '#35503f') + rect(x0, GY - 80, 176, 14, '#35503f') + S(`M${x0 + 6} ${GY - 80}L${x0 + 170} ${PT + 146}`, '#35503f', 13) + S(`M${q < 0 ? x0 + 176 : x0} ${PT + 137}h${q * 90}M${q < 0 ? x0 + 176 : x0} ${GY - 73}h${q * 90}`, '#15191a', 7); }
// skylt och lövgirland
s += rect(394, 34, 616, 74, '#000', `${B(6)} opacity=".45"`) + rect(388, 26, 624, 72, '#22352c') + `<rect x="396" y="34" width="608" height="56" fill="none" stroke="#c9a65a" stroke-width="2.500"/><text x="700" y="76" text-anchor="middle" font-family="'Source Serif 4',Georgia,serif" font-weight="700" font-size="38" textLength="540" fill="#dcbf78">GLIMMERYDS GLASBRUK</text>` + [[268, 1876], [1132, 2026]].map(([x, t]) => `<text x="${x}" y="78" text-anchor="middle" font-family="'Source Serif 4',Georgia,serif" font-weight="700" font-size="40" textLength="120" fill="#e9dcc0" opacity=".9">${t}</text>`).join('');
for (let x = -10; x < W + 20; x += 5) { const t = ((x + 1400) % 350) / 350, y = 2 + Math.sin(t * Math.PI) * 14; for (let k = 0; k < 4; k++) { const a = rnd(6.28), l = rnd(7, 15); s += `<ellipse cx="${f1(x + rnd(-5, 5))}" cy="${f1(y + rnd(-9, 9))}" rx="${f1(l * .6)}" ry="3.400" fill="${pick(['#4d6b35', '#6a8a45', '#38522a', '#83a058'])}" transform="rotate(${f1(a * 57)} ${f1(x)} ${f1(y)})"/>`; } }
// gården: ljust grus
s += rect(-20, GY - 4, W + 40, H - GY + 30, 'url(#grus)') + rect(-20, GY - 6, W + 40, 12, '#2b1d16', `${B(4)} opacity=".65"`);
for (let i = 0; i < 1700; i++) { const y = GY + Math.pow(rnd(), .8) * (H - GY), k = (y - GY) / (H - GY); s += ell(rnd(-10, W + 10), y, 1 + k * 2.4, .7 + k * 1.3, pick(['#8f8068', '#eadcbd', '#a99a7f', '#75674f', '#f3e8cc']), 0, rnd(.3, .8).toFixed(2)); }
s += ell(700, 770, 330, 40, '#e88a3a', 30, .28);
// murgröna vid hörnen
for (const [cx, w] of [[-4, 60], [W + 4, 60]]) for (let i = 0; i < 420; i++) { const t = Math.pow(rnd(), 1.4), y = GY - t * 520, x = cx + rnd(-1, 1) * w * (1.1 - t * .7); s += ell(x, y, rnd(5, 10), rnd(4, 7), pick(['#3d5a30', '#54743c', '#2c4425', '#6d8c4c']), 0, .95, `transform="rotate(${f1(rnd(180))} ${f1(x)} ${f1(y)})"`); }

// ---------- Personerna ----------
const RAD = [ // id, x, fotens y, skala, blick, leende
  ['stellan', 122, 868, .388, 1, .42], ['camilla', 318, 858, .378, 0, .3], ['filip', 500, 870, .404, 1, .2], ['mona', 692, 858, .372, 0, .42],
  ['evert', 896, 870, .388, -3.4, .16], ['nour', 1098, 858, .37, 0, .22], ['ove', 1280, 868, .396, -1, .1],
];
const yFot = (MARK + 4) * 1.06 - 46;
for (const [n, x, y, sk] of RAD) for (const [dx, w, o] of [[-34, 40, .5], [34, 40, .5]]) s += `<g transform="translate(${x + dx} ${y - 4}) skewX(-62)">${rect(-26, -8, 52, 60, '#2a1d15', `${B(6)} opacity="${o}"`)}</g>` + ell(x + dx, y - 3, w, 8, '#1c130d', 6, .6);
for (const [n, x, y, sk, gaze, smile] of RAD) { const p = F[n]; srand(p.seed + 100);
  s += person({ bodyY: -46, ...p, gaze, smile, body: KROPP[n] }, { x, y: y - yFot * sk, s: sk, rot: 0, light: .3 }); }

const body = `<g filter="url(#pensel)">${s}</g><rect width="${W}" height="${H}" fill="url(#sol)" style="mix-blend-mode:soft-light"/>`;
save('foto-grupp', W, H, PENSEL.replace(/<feTurbulence[^>]*result="n"\/><feDisplacementMap[^>]*\/><feGaussianBlur/, '<feGaussianBlur in="SourceGraphic"').replace('values=".76"', 'values=".98"').replace('".45"', '".3"') + lg('ruta', [[0, '#5a4a3c'], [.5, '#2a211d'], [1, '#6d4a30']]) + lg('grus', [[0, '#a8977a'], [1, '#d2c19c']]) + lg('sol', [[0, '#ffe2ad', .75], [.5, '#ffd9a0', .15], [1, '#241a3a', .45]], 0, .1, 1, .7), body, { grain: .14, vig: .35, tint: '#ffb870', to: .16 });
