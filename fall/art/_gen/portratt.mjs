import { save, blob, ell, rect, lg, rg, line, srand, rnd } from '../../../motor/bild/lib.mjs';
import { person } from '../../../motor/bild/ansikte.mjs';
import * as F from './folk.mjs';
const bg = (c1, c2, extra) => [lg('bg', [[0, c1], [1, c2]], 0, 0, 1, 1), `<rect width="600" height="750" fill="url(#bg)"/>${extra}`];
const R = {
  agneta: ['#3b4a4e', '#0d1519', () => rect(330, 60, 210, 330, '#7d9aa3', 'filter="url(#b20)" opacity=".55"') + rect(428, 60, 14, 330, '#131c20', 'filter="url(#b8)"') + rect(330, 210, 210, 12, '#131c20', 'filter="url(#b8)"') + blob([[250, 0], [330, 0], [320, 420], [240, 480]], '#4b2a30', 20, .7)],
  simon: ['#4a5150', '#12181b', () => Array.from({ length: 5 }, (_, i) => ell(80 + i * 115, 90 + (i % 2) * 30, 46, 50, ['#b07a45', '#8e979c', '#a86c3b', '#7f8a90', '#6d4a2c'][i], 10, .7) + rect(76 + i * 115, 0, 6, 50, '#99a3a6', 'filter="url(#b4)"')).join('') + rect(0, 210, 600, 16, '#96a0a3', 'filter="url(#b8)" opacity=".5"') + rect(0, 380, 600, 200, '#0c1012', 'filter="url(#b30)"')],
  rolf: ['#6f8791', '#1d2c35', () => rect(0, 330, 600, 420, '#20343f', 'filter="url(#b8)"') + ell(440, 330, 90, 22, '#d9b98a', 14, .6) + rect(96, 120, 10, 320, '#1a2226', 'filter="url(#b6)"') + rect(520, 170, 8, 280, '#1a2226', 'filter="url(#b6)"') + blob([[0, 300], [120, 300], [170, 360], [0, 380]], '#7c2f26', 10, .9)],
  mira: ['#4b4a44', '#14150f', () => rect(40, 0, 140, 420, '#a08a5b', 'filter="url(#b30)" opacity=".7"') + Array.from({ length: 9 }, (_, i) => rect(380 + i * 25, 70 + (i % 3) * 8, 18, 130 - (i % 3) * 8, ['#6e3a2c', '#32505a', '#8b7a52', '#2d3a33'][i % 4], 'filter="url(#b8)"')).join('') + rect(360, 206, 260, 12, '#20180f', 'filter="url(#b6)"') + Array.from({ length: 9 }, (_, i) => rect(384 + i * 25, 250 + (i % 2) * 10, 18, 140 - (i % 2) * 10, ['#46604f', '#7a4a33', '#2f3f52', '#93845f'][i % 4], 'filter="url(#b8)"')).join('')],
  cecilia: ['#5c6a72', '#131a22', () => rect(330, 40, 300, 400, '#aebfc6', 'filter="url(#b30)" opacity=".5"') + [400, 480, 560].map(x => rect(x, 40, 8, 400, '#26323b', 'filter="url(#b6)" opacity=".7"')).join('') + ell(120, 200, 100, 140, '#8e7f63', 30, .5)],
  jonas: ['#54636a', '#141a1c', () => ell(480, 160, 120, 110, '#e0a45a', 30, .6) + rect(0, 420, 600, 330, '#141d22', 'filter="url(#b20)"') + blob([[0, 300], [150, 250], [300, 300], [420, 270], [600, 330], [600, 440], [0, 440]], '#26363d', 10) + ell(70, 110, 90, 60, '#9db3ba', 30, .5)],
  henrik: ['#5a4a38', '#17120d', () => ell(110, 170, 130, 130, '#e0a75c', 30, .55) + rect(380, 60, 170, 230, '#2b1d13', 'filter="url(#b6)"') + rect(398, 78, 134, 194, '#6f8a90', 'filter="url(#b8)"') + blob([[398, 200], [460, 170], [532, 210], [532, 272], [398, 272]], '#2c454d', 8)],
};
for (const [n, [a, b, x]] of Object.entries(R)) {
  srand(5); const [d, e] = bg(a, b, x());
  const body = e + ell(300, 420, 250, 320, '#05090c', 50, .45) + `<g filter="url(#rugg2)">${person(F[n], { x: 300, y: n === 'rolf' ? 345 : 322, s: n === 'cecilia' ? 1.32 : 1.38, rot: { agneta: 1, simon: 2.500, rolf: -1.500, mira: -1.500, cecilia: -1, jonas: 1, henrik: 0 }[n] })}</g>`
    + `<rect width="600" height="750" fill="url(#ljus)" style="mix-blend-mode:soft-light"/>`;
  save('portratt-' + n, 600, 750, d + lg('ljus', [[0, '#ffc98a', .55], [.45, '#ffc98a', 0], [.6, '#04202c', 0], [1, '#04202c', .8]], 0, .1, 1, .6), body, { grain: .28, vig: .6 });
}
