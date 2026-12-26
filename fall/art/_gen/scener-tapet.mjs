// bakgrund-mobil: fiolens snäcka i varmt sidoljus
import { sr, R, vn, fbm, lerp, cl, ss, hex, mixc, grid, merge, tube, spline, ptex, Scen, bild, klar, kor } from './scener-motor.mjs'; import { tra } from './scener-rekvisita.mjs'; import { snacka, skruv, SKRUVAR } from './scener-fiol.mjs';
bild('bakgrund-mobil', async namn => { const S = new Scen({ W: 900, H: 1600, spp: 110, kam: { p: [17, 3.4, 38], mot: [-.5, -.6, 0], fov: 27, ap: .32, fokus: 40.5 }, himmel: { zenit: '#1a2028', horisont: '#0c0a09', I: .10 }, djup: 5 }); sr(5);
  const t = tra('#c87a37', '#7a3a16', { seed: 6, tat: 15, slit: .3 }), slit = ptex(512, 512, (u, v) => { const n = fbm(u * 6, v * 6, 4, 5, 6, 6); return [90 + 150 * n, 90 + 150 * n, 90 + 150 * n]; }), m = S.mat({ tex: t, tw: 15, th: 8, r: .26, rtex: slit, p2: .35, spec: .05, nvar: .35, nscale: .7, nbump: .015, nbscale: 6 }), eb = S.mat({ c: '#141110', r: .28, spec: .05 }), st = S.mat({ c: '#c9b27c', metall: 1, r: .3 });
  S.add(snacka(.04), m); for (const [x, y, s] of SKRUVAR) S.add(skruv().rx(s > 0 ? 90 : -90).t(x, y, s * -1.6), eb);
  // Hals och greppbräda försvinner nedåt
  S.add(grid(20, 24, (u, v) => { const y = lerp(-10.2, -40, u), a = v * Math.PI, w = lerp(1.24, 1.7, u); return [1.35 + .045 * (-10 - y) - Math.sin(a) * 1.9 - .1, y, Math.cos(a) * w]; }, (u, v) => [u * 30, v * 4]), m); S.add(grid(20, 20, (u, v) => { const y = lerp(-10.3, -40, u), a = (v - .5) * 2, w = lerp(1.24, 1.75, u); return [1.6 + .05 * (-10 - y) + 1.05 * (Math.cos(a) - .54), y, Math.sin(a) / Math.sin(1) * w]; }), eb);
  for (let i = 0; i < 4; i++) { const [x, y, s] = SKRUVAR[i], z = (i - 1.5) * .55; S.add(tube([[x + .1, y + .28, z * .6], [2.05, -10.25, z], [3.500, -40, z * 1.6]], .032 + .009 * i, 8, false), st); }
  S.add(grid(1, 1, (u, v) => [(u - .5) * 400, v * 300 - 150, -70]), S.mat({ c: '#1b1512', r: .95, nvar: .3, nscale: .03 }));
  S.ljus({ p: [-19, 17, 21], r: 3.2, I: 3300, c: '#ffc686' }); S.ljus({ p: [26, 10, -20], r: 5, I: 3000, c: '#ffcf98' }); S.ljus({ p: [22, -14, 40], r: 9, I: 700, c: '#a9c0dc' }); S.ljus({ p: [30, 20, -40], r: 6, I: 2600, c: '#b06a34' });
  await klar(namn, S.render(namn), { brus: .014, lyft: [.012, .009, .008], exp: 1.3, vb: [1.02, 1, .97], vinj: .4, bloom: .08, bs: 14, matt: .92 }); });
await kor();
