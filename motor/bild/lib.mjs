// Delade hjälpare för illustrationer. Skript i fall/art/_gen importerar härifrån; save() skriver fall/art/<namn>.html
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const OUT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../fall/art');
let seed = 1;
export const srand = s => { seed = s; };
export const rnd = (a = 1, b) => { seed = (seed * 16807) % 2147483647; const r = seed / 2147483647; return b === undefined ? r * a : a + r * (b - a); };
export const f1 = n => +(+n).toFixed(1);
export const pick = a => a[Math.floor(rnd(a.length))];
// Mjuk kurva genom punkter (Catmull-Rom)
export function smooth(p, closed = true, t = 1) {
  const n = p.length, g = i => closed ? p[(i + n) % n] : p[Math.max(0, Math.min(n - 1, i))];
  let d = `M${f1(p[0][0])} ${f1(p[0][1])}`;
  for (let i = 0; i < (closed ? n : n - 1); i++) {
    const a = g(i - 1), b = g(i), c = g(i + 1), e = g(i + 2), k = t / 6;
    d += `C${f1(b[0] + (c[0] - a[0]) * k)} ${f1(b[1] + (c[1] - a[1]) * k)} ${f1(c[0] - (e[0] - b[0]) * k)} ${f1(c[1] - (e[1] - b[1]) * k)} ${f1(c[0])} ${f1(c[1])}`;
  }
  return d + (closed ? 'Z' : '');
}
export const poly = p => 'M' + p.map(q => q.map(f1).join(' ')).join('L') + 'Z';
export const blob = (p, fill, blur = 0, o = 1, x = '') => `<path d="${smooth(p)}" fill="${fill}"${o < 1 ? ` opacity="${o}"` : ''}${blur ? ` filter="url(#b${blur})"` : ''} ${x}/>`;
export const line = (p, stroke, w = 1, blur = 0, o = 1, x = '') => `<path d="${smooth(p, false)}" fill="none" stroke="${stroke}" stroke-width="${w}" stroke-linecap="round"${o < 1 ? ` opacity="${o}"` : ''}${blur ? ` filter="url(#b${blur})"` : ''} ${x}/>`;
export const ell = (x, y, rx, ry, fill, blur = 0, o = 1, ex = '') => `<ellipse cx="${f1(x)}" cy="${f1(y)}" rx="${f1(rx)}" ry="${f1(ry)}" fill="${fill}"${o < 1 ? ` opacity="${o}"` : ''}${blur ? ` filter="url(#b${blur})"` : ''} ${ex}/>`;
export const rect = (x, y, w, h, fill, ex = '') => `<rect x="${f1(x)}" y="${f1(y)}" width="${f1(w)}" height="${f1(h)}" fill="${fill}" ${ex}/>`;
export const lg = (id, stops, x1 = 0, y1 = 0, x2 = 0, y2 = 1, ex = '') => `<linearGradient id="${id}" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" ${ex}>${stops.map(([o, c, a]) => `<stop offset="${o}" stop-color="${c}"${a !== undefined ? ` stop-opacity="${a}"` : ''}/>`).join('')}</linearGradient>`;
export const rg = (id, stops, cx = .5, cy = .5, r = .5, ex = '') => `<radialGradient id="${id}" cx="${cx}" cy="${cy}" r="${r}" ${ex}>${stops.map(([o, c, a]) => `<stop offset="${o}" stop-color="${c}"${a !== undefined ? ` stop-opacity="${a}"` : ''}/>`).join('')}</radialGradient>`;
export const g = (tf, ...c) => `<g transform="${tf}">${c.join('')}</g>`;
export function mix(a, b, t) { const h = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16)); const A = h(a), B = h(b); return '#' + A.map((v, i) => Math.round(v + (B[i] - v) * t).toString(16).padStart(2, '0')).join(''); }
// Hårslingor mellan styrkurvor. guides: [[p0,c1,c2,p3],...]
export function hair(guides, n, cols, { w = [1, 3], jit = 4, end = 10, shine = null, sn = .25, so = .5, sd = [28, 30], base = true, alpha = 1 } = {}) {
  let s = ''; const at = (u, j, e) => { const k = Math.min(guides.length - 1.0001, u * (guides.length - 1)), i = Math.floor(k), f = k - i;
    return [0, 1, 2, 3].map(q => { const a = guides[i][q], b = guides[Math.min(i + 1, guides.length - 1)][q], jj = q === 3 ? e : j; return [a[0] + (b[0] - a[0]) * f + rnd(-jj, jj), a[1] + (b[1] - a[1]) * f + rnd(-jj, jj)]; }); };
  const d = q => `M${f1(q[0][0])} ${f1(q[0][1])}C${q.slice(1).map(p => p.map(f1).join(' ')).join(' ')}`;
  if (base) { const m = 46; for (let i = 0; i <= m; i++) s += `<path d="${d(at(i / m, 1, 2))}" stroke="${cols[0]}" stroke-width="${w[1] * 3.4}"/>`; }
  n = Math.round(n * 1.5); for (let i = 0; i < n; i++) s += `<path d="${d(at(rnd(), jit, end))}" stroke="${pick(cols)}" stroke-width="${f1(rnd(w[0], w[1]) * .72)}"/>`;
  if (shine) for (let i = 0; i < n * sn; i++) { const L = Math.max(4, sd[1] * rnd(.2, 1.15)); s += `<path d="${d(at(rnd(), jit * .6, end))}" stroke="${shine}" stroke-width="${f1(rnd(w[0], w[1]) * .55)}" pathLength="100" stroke-dasharray="0 ${f1(sd[0] + sd[1] / 2 - L / 2 + rnd(-6, 6))} ${f1(L)} 200" opacity="${rnd(so * .25, so * .7).toFixed(2)}"/>`; }
  return `<g fill="none" stroke-linecap="round"${alpha < 1 ? ` opacity="${alpha}"` : ''}>${s}</g>`;
}
export const BLURS = [1, 2, 3, 4, 6, 8, 10, 14, 20, 30, 50].map(b => `<filter id="b${b}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="${b}"/></filter>`).join('');
export const COMMON = BLURS + `
<filter id="korn" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".82" numOctaves="2" seed="7"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  1.1 1.1 0 0 -.62"/><feComponentTransfer/></filter>
<filter id="kornL" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".7" numOctaves="2" seed="3"/><feColorMatrix values=".33 .33 .33 0 0 .33 .33 .33 0 0 .33 .33 .33 0 0 0 0 0 0 1"/><feComponentTransfer><feFuncR type="linear" slope="2.4" intercept="-.7"/><feFuncG type="linear" slope="2.4" intercept="-.7"/><feFuncB type="linear" slope="2.4" intercept="-.7"/></feComponentTransfer></filter>
<filter id="rugg" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="3" seed="4"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
<filter id="rugg2" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".06" numOctaves="2" seed="9"/><feDisplacementMap in="SourceGraphic" scale="1.6"/></filter>`;
export function grade(W, H, { grain = .3, vig = .6, tint = '#0b2a3a', to = .25, warm = null, wo = .25 } = {}) {
  return `${tint ? `<rect width="${W}" height="${H}" fill="${tint}" opacity="${to}" style="mix-blend-mode:soft-light"/>` : ''}${warm ? `<rect width="${W}" height="${H}" fill="${warm}" opacity="${wo}" style="mix-blend-mode:soft-light"/>` : ''}
<rect width="${W}" height="${H}" fill="url(#vig)" opacity="${vig}"/><rect width="${W}" height="${H}" filter="url(#kornL)" opacity="${grain}" style="mix-blend-mode:soft-light"/>`;
}
export function save(name, W, H, defs, body, gr = {}, after = '') {
  const s = `<!-- size: ${W}x${H} -->\n<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" style="display:block"><defs>${COMMON}${rg('vig', [[0, '#000', 0], [.55, '#000', 0], [1, '#04080c', .95]], .5, .47, .75)}${defs}</defs>\n${body}\n${grade(W, H, gr)}${after}</svg>\n`;
  const p = path.join(OUT, name + '.html');
  if (!fs.existsSync(p) || fs.readFileSync(p, 'utf8') !== s) { fs.writeFileSync(p, s); console.log(name, Math.round(s.length / 1024) + ' kB'); }
}
