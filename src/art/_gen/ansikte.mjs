import { srand, rnd, f1, smooth, blob, line, ell, lg, rg, hair, mix, pick, poly } from './lib.mjs';
let uid = 0;
export function brosch(x, y, s = 1) { // ankarbrosch, ca 40 hög
  const i = 'an' + (uid++);
  return `<g transform="translate(${x} ${y}) rotate(6) scale(${s})"><defs>${lg(i, [[0, '#fff0bd'], [.45, '#d9a83f'], [1, '#7a5012']], 0, 0, 1, 1)}</defs>
  <g filter="url(#b2)" opacity=".6" transform="translate(2.5 3)" fill="none" stroke="#000" stroke-width="5"><path d="M0-14V17M-9-7H9M-15 5C-13 15-6 19 0 19S13 15 15 5"/></g>
  <g fill="none" stroke="url(#${i})" stroke-linecap="round"><circle cx="0" cy="-18" r="4.2" stroke-width="2.6"/><path d="M0-14V18" stroke="#c8963a" stroke-width="4.4"/><path d="M-9.5-7H9.5" stroke="#d3a344" stroke-width="3.8"/><path d="M-15 5C-13 15-6 19 0 19S13 15 15 5" stroke-width="4"/></g>
  <path d="M-19.500 8L-15.500-1L-9.500 6.500ZM19.500 8L15.500-1L9.500 6.500Z" fill="url(#${i})"/><path d="M-1-13V14M-14 7C-12 13-7 16.500-3 17" stroke="#fffbe6" stroke-width="1" fill="none" opacity=".85"/></g>`;
}
export function person(P, { x = 0, y = 0, s = 1, rot = 0, body = true, light = 1 } = {}) {
  srand(P.seed || 11); const id = 'p' + (uid++) + '_';
  const { skin: [sl, sb, ss, sd], turn: T = 0, age = 0, tw = 87, cw = 85, jw = 68, chw = 26, ch = 130, eyeX = 41, eyeW = 35, eo = 10, iris = '#5b7f8c', noseW = 17, noseL = 54, mouthY = 84, mw = 30, smile = 0, open = 0, lu = 6, ll = 8, lip = '#a5574c', brow = {}, tilt = -1, fem = 0, gaze = 0, lid = 0, top = -132, squint = 0 } = P;
  const k = 1 - Math.abs(T) * .012, sgn = Math.sign(T);
  const fx = (v, d = 1) => T * d + v * (Math.sign(v) === sgn && T ? k : 1); // features
  const hx = v => v;
  const headP = [[0, top], [48, top + 9], [78, top + 42], [tw, -42], [cw + 1, 5], [cw - 3, 42], [jw + 4, 78], [jw - 14, 104], [chw + 6, ch - 7], [0, ch + 1], [-chw - 6, ch - 7], [-jw + 14, 104], [-jw - 4, 78], [-cw + 3, 42], [-cw - 1, 5], [-tw, -42], [-78, top + 42], [-48, top + 9]];
  const head = smooth(headP);
  let o = `<defs>${lg(id + 's', [[0, sl], [.42, sb], [1, mix(sb, ss, .75)]], .05, .1, 1, .55)}<clipPath id="${id}h"><path d="${head}"/></clipPath>${lg(id + 'n', [[0, ss], [.5, mix(ss, sb, .5)], [1, sd]], 0, 0, 1, .3)}</defs>`;
  if (P.hairBack) o += P.hairBack(P);
  // hals
  const nw = P.neck || 50;
  const neckD = smooth([[-nw + 4, 60], [-nw, 120], [-nw - 4, 165], [-nw - 60, 205], [0, 290], [nw + 60, 205], [nw + 4, 165], [nw, 120], [nw - 4, 60]]);
  o += `<clipPath id="${id}nk"><path d="${neckD}"/></clipPath>`;
  o += `<path d="${smooth([[-nw + 4, 60], [-nw, 120], [-nw - 4, 165], [-nw - 60, 205], [0, 290], [nw + 60, 205], [nw + 4, 165], [nw, 120], [nw - 4, 60]])}" fill="url(#${id}n)"/>`;
  o += `<g clip-path="url(#${id}nk)">` + blob([[-nw - 8, 88], [-30, 128], [5, 158], [nw + 6, 178], [nw + 12, 90]], sd, 8, .85) + line([[-22, 170], [-10, 205], [-3, 222]], sd, 5, 3, .5) + line([[26, 160], [14, 200], [4, 222]], sd, 6, 3, .6) + (age > .4 ? line([[-34, 150], [0, 160], [34, 152]], sd, 2, 1, .5) + line([[-36, 168], [0, 178], [30, 170]], sd, 2, 1, .4) : '') + '</g>';
  if (body && P.body) o += `<g transform="translate(0 ${P.bodyY ?? -38}) scale(1.12 1.06)">${P.body(P, id)}</g>`;
  // öron
  if (!P.noEars) for (const q of [-1, 1]) { const ex = q * (cw + 5) - T * .5;
    o += blob([[ex - q * 8, -14], [ex + q * 6, -18], [ex + q * 11, -2], [ex + q * 7, 22], [ex, 40], [ex - q * 10, 34]], q < 0 ? sb : mix(ss, sd, .4)) + line([[ex - q * 2, -8], [ex + q * 6, -8], [ex + q * 5, 10], [ex, 24]], sd, 2.4, 1, .7) + ell(ex - q * 1, 10, 3, 9, sd, 2, .6); }
  o += `<path d="${head}" fill="url(#${id}s)"/><g clip-path="url(#${id}h)">`;
  // stora skuggplan
  o += blob([[40, top - 10], [52, -60], [46, -30], [66, 5], [60, 40], [46, 70], [34, 100], [20, 118], [16, ch + 20], [130, ch], [130, -120]], ss, 10, .85)
    + blob([[72, -110], [78, -30], [76, 30], [58, 86], [40, 116], [30, ch + 10], [120, 120], [120, -110]], sd, 8, .7)
    + blob([[-cw - 14, 20], [-66, 42], [-50, 74], [-44, 104], [-90, 110]], ss, 8, .5)
    + blob([[-tw - 10, -100], [-76, -60], [-80, -10], [-100, 0]], ss, 6, .5);
  // rodnad + ljus
  const bl = P.blush ?? .25;
  o += ell(-50, 40, 24, 16, P.blushC || '#c4544a', 8, bl) + ell(50, 42, 20, 14, P.blushC || '#a63c38', 8, bl * .9);
  o += ell(-26, -72, 38, 20, sl, 10, .75) + ell(-52, 22, 19, 9, '#fff3dd', 6, .42) + ell(-6, 114, 13, 8, sl, 6, .6);
  // ögonhålor
  const E = q => [fx(q * eyeX, .9), eyeW * (q === sgn && T ? k * .96 : 1)];
  for (const q of [-1, 1]) { const [cx, w] = E(q);
    o += blob([[cx - q * w * .75, -14], [cx - q * w * .1, -20], [cx + q * w * .62, -13], [cx + q * w * .6, 4], [cx, 13], [cx - q * w * .6, 10]], q > 0 ? sd : ss, 6, q > 0 ? .75 : .7)
      + blob([[cx - q * (w * .5 + 8), -20], [cx - q * w * .4, -4], [cx - q * w * .5, 10], [cx - q * (w * .5 + 9), 8]], sd, 4, q > 0 ? .5 : .38); }
  // näsa
  const nx = fx(0, 1.5), nw2 = noseW, nl = noseL;
  o += blob([[nx + 5, -22], [nx + 9, 8], [nx + 8, 32], [nx + nw2 + 3, nl - 8], [nx + nw2 + 6, nl + 3], [nx + 4, nl + 5], [nx + 5, 24], [nx + 2, 0]], sd, 3, .6)
    + blob([[nx - 7, -20], [nx - 10, 8], [nx - 11, 30], [nx - nw2 - 3, nl - 6], [nx - 8, nl - 14], [nx - 5, 10]], ss, 3, .5)
    + blob([[nx - nw2 + 2, nl + 3], [nx, nl + 7], [nx + nw2 + 4, nl + 3], [nx + 12, nl + 17], [nx - 6, nl + 14]], sd, 4, .55)
    + blob([[nx - 4, -14], [nx - 1, -14], [nx + 1, nl - 22], [nx - 4, nl - 22]], '#fff1d8', 2, .55)
    + ell(nx - 2, nl - 9, 9.500, 8.500, sb, 2, .8) + ell(nx - 4, nl - 11, 4.500, 3.800, '#fff6e4', 2, .75)
    + line([[nx - nw2 + 1, nl - 14], [nx - nw2 - 3, nl - 4], [nx - nw2 + 2, nl + 2], [nx - nw2 + 6, nl]], sd, 2, 1, .75)
    + line([[nx + nw2 - 1, nl - 14], [nx + nw2 + 3, nl - 4], [nx + nw2 - 2, nl + 2], [nx + nw2 - 6, nl]], mix(sd, '#1a0c0c', .4), 2.200, 1, .85)
    + `<path d="M${f1(nx - nw2 + 5)} ${nl + 1}Q${f1(nx - 9)} ${nl - 6} ${f1(nx - 4)} ${nl + 2}Q${f1(nx - 9)} ${nl + 4} ${f1(nx - nw2 + 5)} ${nl + 1}ZM${f1(nx + nw2 - 5)} ${nl + 1}Q${f1(nx + 9)} ${nl - 6} ${f1(nx + 4)} ${nl + 2}Q${f1(nx + 9)} ${nl + 4} ${f1(nx + nw2 - 5)} ${nl + 1}Z" fill="${mix(sd, '#1a0808', .65)}" opacity=".85" filter="url(#b1)"/>`;
  // filtrum
  o += line([[nx, nl + 8], [nx - 1, mouthY - lu - 4]], sd, 5, 2, .3);
  // rynkor
  const wr = (p, w = 1.8, a = .6) => line(p, mix(sd, '#2a1010', .2), w, 1, Math.min(.95, a)) + line(p.map(([a, b]) => [a - .5, b + 2.4]), sl, 1.6, 1, a * .45);
  const na = Math.max(age * .8, smile * (.18 + age), .05), mxL = fx(-mw, 1.2), mxR = fx(mw, 1.2);
  o += wr([[nx - nw2 - 5, nl - 9], [nx - nw2 - 13 - smile * 5, nl + 5], [mxL - 9 - smile * 5, mouthY - 10], [mxL - 10 - smile * 5, mouthY + 2]], 2.4, na * .9) + wr([[nx + nw2 + 5, nl - 9], [nx + nw2 + 12 + smile * 5, nl + 5], [mxR + 8 + smile * 5, mouthY - 10], [mxR + 9 + smile * 5, mouthY + 2]], 2.6, na);
  if (age > .3) { for (let i = 0; i < (age > .8 ? 4 : 2); i++) o += wr([[-52, -60 - i * 13 + rnd(3)], [-22, -65 - i * 13 + rnd(3)], [6, -61 - i * 13], [34, -65 - i * 13], [52, -60 - i * 13]], 1.6, age * .55);
    o += wr([[mxL - 3, mouthY + 6], [mxL - 6, mouthY + 20]], 1.8, age * .6) + wr([[mxR + 3, mouthY + 6], [mxR + 5, mouthY + 20]], 1.8, age * .6);
    o += wr([[fx(-6), -32], [fx(-8), -20]], 1.6, age * .55) + wr([[fx(6), -32], [fx(7), -20]], 1.6, age * .55); }
  if (age > .25 || (smile > .5 && age > .1)) for (const q of [-1, 1]) { const [cx, w] = E(q); for (let i = 0; i < 3; i++) o += wr([[cx + q * (w * .5 + 5), -4 + i * 5], [cx + q * (w * .5 + 14 + age * 6), -10 + i * 9.500]], 1.4, Math.max(age, smile * .6) * .6); }
  for (const q of [-1, 1]) { const [cx, w] = E(q); o += line([[cx - q * w * .45, 10], [cx, 15 + age * 3], [cx + q * w * .42, 10]], sd, 2.2, 1, .25 + age * .4); if (age > .5) o += line([[cx - q * w * .4, 15], [cx, 23], [cx + q * w * .45, 15]], sd, 1.8, 1, age * .45); }
  // haka + läppskugga
  o += ell(fx(0, 1.1), mouthY + ll + 9 + open * .6, 17, 5, sd, 4, .55);
  if (P.dimple) o += line([[fx(0), ch - 20], [fx(0), ch - 8]], sd, 3.5, 2, .5);
  if (P.freckles) for (let i = 0; i < 90; i++) { const a = rnd(-66, 66), b = 14 + rnd(-14, 26) + Math.abs(a) * .06; o += ell(a, b, rnd(.7, 1.7), rnd(.7, 1.5), '#8a4526', 0, rnd(.25, .55)); }
  o += '</g>';
  // stubb
  if (P.stubble) { let q = ''; o += `<g clip-path="url(#${id}h)">${blob([[-92, 30], [-70, 62], [-44, 74], [0, 66], [44, 74], [70, 62], [92, 30], [92, 140], [0, 150], [-92, 140]], P.stubble.c, 8, P.stubble.o * .55)}${ell(fx(0,1.3), mouthY + 1, mw * .95, 9, sb, 4, .5)}</g>`; for (let i = 0; i < P.stubble.n * 3; i++) { const a = rnd(-88, 88), b = rnd(20, ch + 4); const edge = 34 + (1 - Math.pow(Math.abs(a) / 84, 2)) * 34; const inM = Math.abs(a) < 26 && b > nl + 6 && b < mouthY - 6; if (b < edge && !inM) continue; if (Math.abs(a - T) < mw && Math.abs(b - mouthY) < 9) continue; q += `<path d="M${f1(a)} ${f1(b)}l${f1(rnd(-1.5, 1.5) + a * .015)} ${f1(rnd(2, P.stubble.l || 4))}"/>`; }
    o += `<g clip-path="url(#${id}h)" stroke="${P.stubble.c}" stroke-width=".7" opacity="${P.stubble.o || .6}">${q}</g>`; }
  if (P.beard) o += P.beard(P, fx);
  // mun
  const mc = fx(0, 1.35), sm = smile * 7, my = mouthY, dk = mix(lip, '#1c0708', .75);
  const cl = [mxL - smile * 5, my - sm], cr = [mxR + smile * 4, my - sm];
  if (open) { const op = open; o += `<path d="M${f1(cl[0])} ${f1(cl[1])}Q${f1(mc)} ${my + sm * .3} ${f1(cr[0])} ${f1(cr[1])}Q${f1(mc)} ${f1(my + op * 2.1)} ${f1(cl[0])} ${f1(cl[1])}Z" fill="#2a0c0d"/><path d="M${f1(cl[0] + 5)} ${f1(cl[1] + 1.5)}Q${f1(mc)} ${my + sm * .3} ${f1(cr[0] - 5)} ${f1(cr[1] + 1.5)}Q${f1(mc)} ${f1(my + op * 1.55)} ${f1(cl[0] + 5)} ${f1(cl[1] + 1.5)}Z" fill="#e9dfcf"/>`;
    for (let i = -3; i <= 3; i++) o += line([[mc + i * 7.5, my - 2 + Math.abs(i) * -.6], [mc + i * 7.3, my + op * .8 - Math.abs(i) * 1.6]], '#8d7a6c', .8, 0, .5);
    o += blob([[mc + 8, my - 4], [cr[0], cr[1]], [mc + 14, my + op]], '#5a3530', 3, .5); }
  o += `<path d="M${f1(cl[0])} ${f1(cl[1])}C${f1(mc - mw * .5)} ${f1(my - lu - sm * .25)} ${f1(mc - 7)} ${f1(my - lu - 2.2)} ${f1(mc)} ${f1(my - lu + 1)}C${f1(mc + 7)} ${f1(my - lu - 2.2)} ${f1(mc + mw * .5)} ${f1(my - lu - sm * .25)} ${f1(cr[0])} ${f1(cr[1])}Q${f1(mc)} ${f1(my + 2 + sm * .35)} ${f1(cl[0])} ${f1(cl[1])}Z" fill="${mix(lip, sd, .35)}"/>`;
  const lb = my + open * 1.05;
  o += `<path d="M${f1(cl[0] + 2)} ${f1(cl[1] + .5)}Q${f1(mc)} ${f1(lb + 2 + sm * .35 + open)} ${f1(cr[0] - 2)} ${f1(cr[1] + .5)}Q${f1(mc + mw * .5)} ${f1(lb + ll + 2)} ${f1(mc)} ${f1(lb + ll + 2 + open * .1)}Q${f1(mc - mw * .5)} ${f1(lb + ll + 2)} ${f1(cl[0] + 2)} ${f1(cl[1] + .5)}Z" fill="${lip}"/>`
    + ell(mc - 7, lb + ll * .62 + 1.5, mw * .3, 1.900, '#ffdccb', 1, .5) + ell(mc + 14, lb + 5, 10, 4, dk, 3, .4);
  if (!open) o += `<path d="M${f1(cl[0] - 2)} ${f1(cl[1])}Q${f1(mc - mw * .5)} ${f1(my + 1.5 + sm * .2)} ${f1(mc - 5)} ${f1(my + .5 + sm * .3)}Q${f1(mc)} ${f1(my + 3 + sm * .3)} ${f1(mc + 5)} ${f1(my + .5 + sm * .3)}Q${f1(mc + mw * .5)} ${f1(my + 1.5 + sm * .2)} ${f1(cr[0] + 2)} ${f1(cr[1])}" fill="none" stroke="${dk}" stroke-width="2" stroke-linecap="round"/>`;
  o += ell(cl[0] - 2, cl[1] + .5, 3, 2.200, sd, 2, .55) + ell(cr[0] + 2, cr[1] + .5, 3, 2.200, sd, 2, .6);
  // ögon
  for (const q of [-1, 1]) { const [cx, w] = E(q), h = eo, ix = cx - q * w / 2, ox = cx + q * w / 2, oy = tilt, cid = id + 'e' + (q + 1), ld = P.lashC || '#1b1210';
    const up = `M${f1(ix)} 3.500C${f1(cx - q * w * .28)} ${f1(-h * .95)} ${f1(cx + q * w * .2)} ${f1(-h * 1.15)} ${f1(ox)} ${f1(oy)}`;
    const lo = `C${f1(cx + q * w * .25)} ${f1(h * .72 - squint * 3)} ${f1(cx - q * w * .2)} ${f1(h * .8 - squint * 3)} ${f1(ix)} 3.500`;
    const r = P.irisR || h * .93, gx = cx + gaze + T * .12, gy = -1.6 + lid;
    o += `<defs><clipPath id="${cid}"><path d="${up}${lo}Z"/></clipPath>${rg(cid + 'i', [[0, mix(iris, '#ffffff', .1)], [.55, mix(iris, '#ffffff', .22)], [.8, iris], [1, mix(iris, '#05080a', .7)]], .45, .62, .55)}</defs>`;
    o += `<g clip-path="url(#${cid})"><rect x="${f1(cx - w)}" y="-24" width="${w * 2}" height="48" fill="${q > 0 ? '#b7aea4' : '#ded6ca'}"/>${ell(ix + q * 2, 3, 4, 4, '#b06a5e', 2, .7)}
      <circle cx="${f1(gx)}" cy="${gy}" r="${f1(r)}" fill="url(#${cid}i)"/><circle cx="${f1(gx)}" cy="${gy}" r="${f1(r * .42)}" fill="#07090b"/>
      ${line([[ix, -h * .3], [cx, -h * .85], [ox, -h * .3]], '#120b0a', h * .7, 2, .55)}
      <circle cx="${f1(gx - r * .36)}" cy="${f1(gy - r * .36)}" r="${f1(r * .2)}" fill="#fff" opacity=".95"/><circle cx="${f1(gx + r * .35)}" cy="${f1(gy + r * .4)}" r="${f1(r * .13)}" fill="#fff" opacity=".35"/></g>`;
    o += `<path d="${up}" fill="none" stroke="${ld}" stroke-width="${fem ? 3 : 2.300}" stroke-linecap="round"/>`;
    if (fem) o += `<path d="M${f1(cx + q * w * .22)} ${f1(-h * .8)}Q${f1(cx + q * w * .42)} ${f1(-h * .5)} ${f1(ox + q * 5)} ${f1(oy - 4)}L${f1(ox)} ${f1(oy + 1)}Z" fill="${ld}"/>`;
    o += `<path d="M${f1(ox)} ${oy}${lo}" fill="none" stroke="${mix(sd, '#1b1210', .3)}" stroke-width="1.300" opacity=".75"/>`;
    const lc = P.hood ?? .5; // ögonlocksveck
    o += `<path d="M${f1(ix + q * 1)} ${f1(-3)}C${f1(cx - q * w * .3)} ${f1(-h * 1.1 - 5 * lc)} ${f1(cx + q * w * .25)} ${f1(-h * 1.3 - 5 * lc)} ${f1(ox + q * 3)} ${f1(oy - 3)}" fill="none" stroke="${mix(sd, '#1b1210', .25)}" stroke-width="1.800" opacity=".8" filter="url(#b1)"/>`;
    if (age > .5) o += `<path d="M${f1(cx)} ${f1(-h * 1.4 - 3)}Q${f1(cx + q * w * .4)} ${f1(-h * 1.1)} ${f1(ox + q * 4)} ${f1(oy + 1)}" fill="none" stroke="${sd}" stroke-width="3" opacity=".5" filter="url(#b1)"/>`;
    // bryn
    const by = brow.y ?? -25, bt = brow.t ?? 6, arc = brow.arc ?? 6, bi = brow.in ?? 0, bc = brow.c || '#3a2a20'; let bs = '';
    const n = brow.n || 90; for (let i = 0; i < n; i++) { const u = rnd(), th = bt * (u < .15 ? .7 + u * 2 : 1.05 - u * .75); const bx = ix - q * 5 + q * (w + 14) * u, yy = by + bi * (1 - u) - Math.sin(Math.min(1, u * 1.25) * Math.PI * .62) * arc + (u > .7 ? (u - .7) * 14 : 0) + rnd(-th / 2, th / 2);
      bs += `<path d="M${f1(bx)} ${f1(yy)}l${f1(q * rnd(4, 8))} ${f1(-3 * (1 - u) + u * 2 + rnd(-1, 1))}"/>`; }
    o += `<g stroke="${bc}" stroke-width="${brow.w || 1.6}" stroke-linecap="round" opacity="${brow.o || .85}">${bs}</g>`; }
  if (P.mole) o += ell(P.mole[0], P.mole[1], 2.200, 2.100, '#4a2418', 0, .9);
  if (P.front) o += P.front(P, fx, id);
  // kantljus
  o += `<path d="${smooth([[cw + 1, -6], [cw - 3, 42], [jw + 3, 78], [jw - 14, 104]], false)}" fill="none" stroke="#9cc3cf" stroke-width="2.200" opacity="${.38 * light}" filter="url(#b1)"/>`;
  return `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${s})">${o}</g>`;
}
