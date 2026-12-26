// foto-fat-1, foto-fat-3, foto-fat-5, foto-lapp
import { sr, R, vn, fbm, lerp, cl, ss, hex, mixc, add, sub, mul, nrm, Mesh, merge, grid, box, spline, lathe, tube, cyl, ball, cloth, refine, ptex, svgtex, Scen, bild, klar, kor } from './scener-motor.mjs';
import { tra, vav, brusyta, fat, FATBOTTEN, vek, strospel, stopljus, vekstump, stake, skala } from './scener-rekvisita.mjs';
const W = 1200, H = 900;
const MASS = { mat: { c: '#b58a45', metall: 1, r: .32, nvar: .25, nscale: .5, nbump: .02, nbscale: 3 }, svart: { c: '#15110e', r: .85, spec: .03, nvar: .5, nscale: 4 }, veke: { c: '#efe8d6', r: .95, spec: .02 } };
// Fatet med vekbitar. Antal och slag är givna, resten är slump
function duka(S, { n, kol, seed, r = 7.8, L = [1.2, 1.6], fatC = '#cfd2d2', at = [0, 0], y = 0, kant }) { S.add(fat(r).t(at[0], y, at[1]), S.mat({ c: fatC, r: .14, spec: .045, nvar: .04, nscale: .2 })); if (kant) S.add(kant.t(at[0], y, at[1]), S.mat({ c: '#cfd2d2', r: .14, spec: .045 }));
  sr(seed); const p = strospel(n, r * .5, r * .3), m = S.mat(kol ? MASS.svart : MASS.veke); p.forEach(([x, z], i) => S.add(vek(kol, R(...L)).ry(R(360)).t(x + at[0], y + FATBOTTEN + .005, z + at[1]), m)); if (p.length !== n) throw new Error('fel antal'); console.log('vekbitar:', p.length, kol ? 'svarta' : 'vita'); return p; }

bild('foto-fat-5', async namn => {
  const S = new Scen({ W, H, spp: 200, kam: { p: [.6, 33, 19], mot: [-.3, 0, .9], fov: 33, roll: -1.5 }, himmel: { zenit: '#2a3038', horisont: '#1b2026', I: .6 } });
  sr(5); const t = tra('#8a5f3c', '#4a2c18', { seed: 4, tat: 20, kvist: 1 }); S.add(grid(1, 1, (u, v) => [(u - .5) * 120, 0, (v - .5) * 80], (u, v) => [u * 120, v * 80]), S.mat({ tex: t, tw: 60, th: 30, r: .42, spec: .04, bump: t, bs: .02 }));
  duka(S, { n: 8, kol: false, seed: 77, L: [1.5, 1.6], fatC: '#b9bdbd' });
  const lj = S.mat({ c: '#e6d6ab', r: .5, spec: .035, nvar: .08, nscale: .8 }); S.add(stake(4.6, 3).t(-12.4, 0, -5.6), S.mat(MASS.mat)); S.add(stopljus(9, 1.2, { seed: 8 }).t(-12.4, 1.7, -5.6), lj); S.add(vekstump(10.6).t(-12.4, 0, -5.6), S.mat(MASS.svart));
  const sk = await skala(10); S.add(sk.mesh.ry(3).t(1.4, 0, 10.4), S.mat({ tex: sk.tex, r: .5 }));
  S.ljus({ p: [-15, 38, 16], r: 1.4, I: 9800, c: '#eef4ff' });
  await klar(namn, S.render(namn), { exp: 1, vb: [.97, 1, 1.04], vinj: .35, bloom: .04 });
});
bild('foto-fat-3', async namn => {
  const S = new Scen({ W, H, spp: 200, kam: { p: [-1.2, 34, 18.6], mot: [.3, 0, 1.6], fov: 34, roll: 2 }, himmel: { zenit: '#2a3038', horisont: '#1b2026', I: .6 } });
  // Målat nattduksbord med virkad rund duk
  sr(3); const t = tra('#a9b7ae', '#93a49b', { seed: 9, tat: 9, slit: .2 }), bt = brusyta('#707070', '#b0b0b0', 5, { seed: 8, o: 4 }); S.add(grid(1, 1, (u, v) => [(u - .5) * 120, 0, (v - .5) * 80], (u, v) => [u * 120, v * 80]), S.mat({ tex: t, tw: 70, th: 35, r: .5, spec: .04, bump: bt, bs: .06 }));
  let g = ''; const C = 700, ring = (r, w, d) => `<circle cx="${C}" cy="${C}" r="${r}" fill="none" stroke="#fff" stroke-width="${w}"${d ? ` stroke-dasharray="${d}"` : ''}/>`; g += `<circle cx="${C}" cy="${C}" r="330" fill="#fff"/>`; for (let r = 340; r < 600; r += 44) { g += ring(r, 13); const n = Math.round(r * 6.283 / 34); for (let i = 0; i < n; i++) { const a = i / n * 6.283, b = a + 3.1 / n * (i % 2 ? 1 : -1); g += `<path d="M${C + Math.cos(a) * r} ${C + Math.sin(a) * r}L${C + Math.cos(b) * (r + 44)} ${C + Math.sin(b) * (r + 44)}" stroke="#fff" stroke-width="10"/>`; } } g += ring(604, 14); for (let i = 0; i < 40; i++) { const a = i / 40 * 6.283; g += `<circle cx="${C + Math.cos(a) * 640}" cy="${C + Math.sin(a) * 640}" r="42" fill="none" stroke="#fff" stroke-width="13"/><circle cx="${C + Math.cos(a) * 640}" cy="${C + Math.sin(a) * 640}" r="14" fill="#fff"/>`; }
  const lace = await svgtex(1400, 1400, g, true), th = vav('#808080', { n: 90, dj: .7 }); S.add(grid(80, 80, (u, v) => { const x = (u - .5) * 31, z = (v - .5) * 31; return [x + .6, .14 + .16 * fbm(x * .22, z * .22, 4, 3), z - .3]; }), S.mat({ tex: lace, alfa: 1, c: '#ddd8ca', r: .95, spec: .01 }));
  duka(S, { n: 7, kol: true, seed: 41, y: .22, fatC: '#d3d3ce' });
  const lj = S.mat({ c: '#e6d6ab', r: .5, spec: .035, nvar: .08, nscale: .8 }); S.add(stake(4.8, 3).t(12.6, .1, -6.4), S.mat({ c: '#8f9498', metall: 1, r: .38, nvar: .3, nscale: .4 })); S.add(stopljus(5.4, 1.15, { seed: 18 }).t(12.6, 1.8, -6.4), lj); S.add(vekstump(6.9).t(12.6, 0.1, -6.4), S.mat(MASS.svart));
  const sk = await skala(10); S.add(sk.mesh.ry(-2).t(-.6, .3, 10.6), S.mat({ tex: sk.tex, r: .5 }));
  // Glasögonetui i kanten
  S.add(box(15, 2.6, 6.2, 1.25, 6).ry(64).t(-14.6, 1.3, 2.5), S.mat({ c: '#4f2a2c', r: .6, nbump: .25, nbscale: 6 }));
  S.ljus({ p: [15, 38, 15], r: 1.4, I: 9000, c: '#eef4ff' });
  await klar(namn, S.render(namn), { exp: 1, vb: [.97, 1, 1.04], vinj: .35, bloom: .04 });
});
bild('foto-fat-1', async namn => {
  const S = new Scen({ W, H, spp: 200, kam: { p: [2.5, 30, 24], mot: [.3, 0, .2], fov: 36, roll: 4, skak: [2, 1, 0] }, himmel: { zenit: '#4a4c52', horisont: '#3a3a3e', I: .7 } });
  // Vävd julduk: röd botten, vit bård med granar, hjärtan och stjärnor
  sr(1); const px = 11, cw = 96, ch = 128, ton = ['#8e1f22', '#e9e2d0', '#2f5a3a'], G = Array.from({ length: ch }, () => new Array(cw).fill(0)), pl = (x, y, c) => { x = (x % cw + cw) % cw; if (y >= 0 && y < ch) G[y][x] = c; };
  const gran = (x, y) => { for (let i = 0; i < 12; i++) { const w = [0, 1, 2, 1, 2, 3, 2, 3, 4, 3, 4, 5][i]; for (let k = -w; k <= w; k++) pl(x + k, y + i, 1); } for (let i = 12; i < 15; i++) pl(x, y + i, 1); }, hj = (x, y) => ['0110110', '1111111', '1111111', '0111110', '0011100', '0001000'].forEach((r, j) => [...r].forEach((c, i) => +c && pl(x - 3 + i, y + j, 1))), stj = (x, y) => ['0001000', '0101010', '0011100', '1111111', '0011100', '0101010', '0001000'].forEach((r, j) => [...r].forEach((c, i) => +c && pl(x - 3 + i, y + j, 1)));
  for (let x = 0; x < cw; x++) { for (const y of [4, 5, 33, 34, 98, 99, 122, 123]) pl(x, y, 1); if (x % 4 < 2) for (const y of [7, 31, 101, 120]) pl(x, y, 1); } for (let i = 0; i < 4; i++) { gran(12 + i * 24, 12); hj(i * 24, 16); hj(12 + i * 24, 107); stj(i * 24, 107); } for (let y = 40; y < 96; y += 14) for (let i = 0; i < 6; i++) stj(8 + i * 16 + (y / 14 % 2 < 1 ? 8 : 0), y); for (let y = 0; y < ch; y++) for (let x = 0; x < cw; x++) if (!G[y][x] && y > 36 && y < 96 && (x * 7 + y * 3) % 29 === 0) G[y][x] = 0;
  const tc = ton.map(hex), t = ptex(cw * px, ch * px, (u, v, x, y) => { const c = tc[G[Math.floor(y / px)][Math.floor(x / px)]], a = (x % px) / px, b = (y % px) / px, o = (Math.floor(x / px) + Math.floor(y / px)) % 2, k = .62 + .38 * Math.sin((o ? a : b) * Math.PI) * (.75 + .25 * Math.sin((o ? b : a) * Math.PI)); return c.map(q => q * k * (.9 + .2 * vn(x * .5, y * .5, 3))); });
  S.add(grid(160, 120, (u, v) => { const x = (u - .5) * 90, z = (v - .5) * 66; const d = Math.hypot(x, z); return [x, .3 * fbm(x * .1, z * .1, 6, 3) + .5 * Math.exp(-(((x * .5 + z * .85 + 13.5) / .8) ** 2)) * ss(8, 14, d) * ss(5.4, 8, Math.hypot(x + 12.8, z + 7.6)) + .35 * Math.exp(-(((x * .9 - z * .35 - 15) / .7) ** 2)) * ss(8, 14, d) - .3, z]; }, (u, v) => [u * 90, v * 66 + 27.5]), S.mat({ tex: t, tw: 27, th: 36, r: .95, spec: .01, bump: t, bs: .03 }));
  // Fatet har räfflad kant
  duka(S, { n: 7, kol: true, seed: 23, r: 7.9, y: 0, fatC: '#d9d6cd' });
  const lj = S.mat({ c: '#e8d9b0', r: .5, spec: .035, nvar: .08, nscale: .8 }); S.add(stake(4.9, 4.2).t(-12.8, 0, -7.6), S.mat({ ...MASS.mat, nvar: .5 })); S.add(stopljus(4.2, 1.15, { seed: 28 }).t(-12.8, 3, -7.6), lj); S.add(vekstump(6.9).t(-12.8, 0, -7.6), S.mat(MASS.svart));
  // En kvarglömd pepparkaka och en ask tändstickor utan text
  sr(12); const kaka = grid(60, 4, (u, v) => { const a = u * 6.28318, q = (3.1 + .42 * Math.pow(Math.abs(Math.cos(a * 4)), .8)); return v < .7 ? [Math.cos(a) * q * v / .7, .62 + .05 * vn(a * 3, v * 5, 3), Math.sin(a) * q * v / .7] : [Math.cos(a) * q * (1 + .02 * (1 - v)), .62 * (1 - v) / .3, Math.sin(a) * q]; }); S.add(kaka.t(14.2, .05, -5.4), S.mat({ c: '#7a431f', r: .8, nbump: .25, nbscale: 5, nvar: .25, nscale: 3 }));
  S.ljus({ p: [4, 36, 27], r: .8, I: 7600, c: '#fff6e8' }).ljus({ p: [-120, 90, -60], r: 30, I: 11000, c: '#cfe0ff' });
  await klar(namn, S.render(namn), { exp: 1.05, vb: [1.03, 1, .96], vinj: .3, bloom: .06, brus: .012 });
});
bild('foto-lapp', async namn => {
  const S = new Scen({ W, H, spp: 200, kam: { p: [0, 26, 11], mot: [.2, 0, 1.3], fov: 35.5, roll: -2 }, himmel: { zenit: '#2a3038', horisont: '#1b2026', I: .6 } });
  sr(6); const t = tra('#8d8274', '#5a5045', { seed: 14, tat: 16, kvist: 2, slit: .35 }); for (let i = -2; i <= 2; i++) S.add(box(90, 2, 11.6, .25).t(0, -1, i * 11.9 + 3.2), S.mat({ tex: t, tw: 60, th: 30, r: .9, spec: .01, bump: t, bs: .12, c: ['#ffffff', '#f0ece6', '#e4e2de'][(i + 2) % 3] })); S.add(grid(1, 1, (u, v) => [(u - .5) * 200, -3, (v - .5) * 200]), S.mat({ c: '#0a0908', r: 1 }));
  const w = 1500, h = 1000, sv = await svgtex(w, h, `<rect width="${w}" height="${h}" fill="#e9e3d0"/>${Array.from({ length: 13 }, (_, i) => `<path d="M0 ${118 + i * 74}H${w}" stroke="#9fb6c4" stroke-width="2.500" opacity=".75"/>`).join('')}<path d="M172 0V${h}" stroke="#c98d86" stroke-width="2.500" opacity=".7"/><g font-family="Patrick Hand" fill="#23304f" opacity=".95"><text x="212" y="325" font-size="215">22.</text><text x="212" y="560" font-size="122" transform="rotate(-.8 212 560)">41 brev på elva månader.</text><text x="212" y="706" font-size="122" transform="rotate(-.5 212 706)">Ett handskrivet.</text></g>`);
  const pap = ptex(w, h, (u, v, x, y) => { const i = (y * w + x) * 4, f = fbm(u * 5, v * 4, 3, 5), n = .95 + .08 * f - .12 * ss(.62, .8, fbm(u * 3 + 5, v * 3, 8, 4)) - .1 * Math.exp(-(((u - .5) / .004) ** 2)) * vn(v * 60, 1); return [0, 1, 2].map(k => sv.d[i + k] * n * [1, .985, .95][k] ** (f * 2)); });
  const bw = 17, bh = 11.4; S.add(grid(120, 80, (u, v) => { const x = (u - .5) * bw, z = (v - .5) * bh, fold = .55 * Math.abs(u - .5) * 2, hrn = 1.5 * ss(.72, 1, u) * ss(.55, 1, v) ** 1.5 + .8 * ss(.3, 0, u) * ss(.4, 0, v); return [x - (u > .985 ? .12 * vn(v * 30, 1, 3) : 0), .05 + fold + hrn + .12 * fbm(u * 4, v * 3, 5, 3), z]; }).ry(3.5).t(-.4, 0, -.6), S.mat({ tex: pap, r: .85, spec: .02, trans: .06, nbump: .03, nbscale: 1.2 }));
  const sk = await skala(10); S.add(sk.mesh.ry(-1).t(1.2, 0, 8.2), S.mat({ tex: sk.tex, r: .5 }));
  sr(44); for (let i = 0; i < 26; i++) S.add(box(R(.05, .3), R(.05, .15), R(.05, .25), .02, 1).ry(R(360)).t(R(-14, 14), .06, R(-9, 9.5)), S.mat({ c: '#a98a5a', r: 1 }));
  S.ljus({ p: [-13, 30, 10], r: 1.2, I: 5200, c: '#eef4ff' });
  await klar(namn, S.render(namn), { exp: 1, vb: [.97, 1, 1.04], vinj: .35, bloom: .04 });
});
await kor();
