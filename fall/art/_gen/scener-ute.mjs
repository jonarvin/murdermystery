// foto-sno, foto-kantorsgarden, foto-tjarnen, foto-kyrkogard, foto-forsen, foto-lussekrona, bakgrund-mobil
import { sr, R, vn, fbm, lerp, cl, ss, hex, mixc, add, sub, mul, nrm, Mesh, merge, grid, box, spline, lathe, tube, cyl, ball, sdf, sdBox, smin, cloth, refine, ptex, svgtex, Scen, bild, klar, kor } from './scener-motor.mjs';
import { tra, brusyta, rynk } from './scener-rekvisita.mjs';
import { granmat, gran, lovtrad, husmat, hus, stjarnhimmel, mark, gras, fonsterljus, lockpanel } from './scener-natur.mjs';
const W = 1200, H = 900;

bild('foto-sno', async namn => {
  const him = ptex(1024, 512, (u, v) => { const e = cl((.5 - v) * 2), m = fbm(u * 8, v * 14, 4, 6, 8, 14); let c = mixc([196, 186, 184], [122, 138, 160], Math.pow(e, .55)); c = mixc(c, [168, 174, 186], .55 * ss(.4, .7, m)); return v > .5 ? [150, 158, 172] : c; });
  const S = new Scen({ W, H, spp: 200, kam: { p: [-330, 172, 2150], mot: [40, 205, 0], fov: 40, roll: -.5 }, himmel: { tex: him, texI: 1 }, dimma: { d: .000035, c: '#a9b2c0', I: 1 }, djup: 4, langt: 60000 });
  const sno = S.mat({ c: '#e9eef5', r: .95, spec: .01, nbump: .035, nbscale: .5 }), sno2 = S.mat({ c: '#eaeff6', r: .95, spec: 0, nbump: .05, nbscale: .12 });
  const my = (x, z) => 16 + 40 * (fbm(x * .0016 + 5, z * .0016 + 5, 3, 4) - .5) + 11 * (fbm(x * .008, z * .008, 8, 3) - .5) + 10 * Math.exp(-((Math.max(0, Math.abs(x) - 440) / 90) ** 2) - ((Math.max(0, Math.abs(z) - 350) / 70) ** 2)) - (z > 1850 ? 0 : 0); S.add(mark(-2600, 2600, -2600, 2200, 420, 420, my), sno);
  const m = husmat(S, { farg: '#6e2a20' }); hus(S, m, { ry: -14, w: 880, d: 640, h: 285, res: 320, sockel: 45, snod: 17, snom: sno2, fram: [[-290, 160, 105, 120], [270, 160, 105, 120], [130, 160, 90, 120]].filter((_, i) => i !== 2), gavelH: [[0, 160, 105, 120], [0, 385, 80, 100]], gavelV: [[-130, 160, 95, 120], [130, 160, 95, 120], [0, 385, 80, 100]], dorr: { x: -20 } });
  // Vedbod och uthus
  const m2 = husmat(S, { farg: '#5e2a22' }); hus(S, m2, { x: 1050, z: -500, ry: -24, w: 520, d: 380, h: 210, res: 170, sockel: 15, snod: 17, snom: sno2, skorsten: 0 });
  // Staket, grindstolpar och brevlåda, alla med snömössor
  const vit = S.mat({ c: '#a8a69c', r: .8 }), mossa = (x, y, z, w, d) => S.add(sdf(q => sdBox(q, [w, 8, d], 7), [-w - 4, -10, -d - 4], [w + 4, 11, d + 4], 1.3).t(x, y + 7, z), sno2); for (let i = 0; i < 16; i++) { const x = -1500 + i * 180 + (i > 7 ? 230 : 0), z = 1080 + 30 * Math.sin(i), y = my(x, z); S.add(box(11, 115, 11, 1).t(x, y + 40, z), vit); mossa(x, y + 97, z, 9, 9); if (i !== 7 && i < 15) { const nx = x + 180, nz = 1080 + 30 * Math.sin(i + 1), ny = my(nx, nz); for (const h of [38, 74]) { S.add(tube([[x, y + h, z + 7], [nx, ny + h, nz + 7]], 4.5, 8), vit); S.add(grid(30, 5, (u, v) => { const a = v * Math.PI, t = Math.min(1, u * 20, (1 - u) * 20); return [lerp(x, nx, u) , lerp(y, ny, u) + h + 3 + 12 * Math.sin(a) * t, lerp(z, nz, u) + 7 + 4.8 * Math.cos(a)]; }), sno2); } } }
  { const x = 128, z = 1240, y = my(x, z); S.add(box(9, 130, 9, .8).t(x, y + 60, z), vit); S.add(box(30, 34, 22, 1.5).t(x, y + 125, z + 6), S.mat({ c: '#33443d', r: .5, spec: .04 })); S.add(box(24, 3, 1.4, .4).t(x, y + 132, z + 17.4), S.mat({ c: '#151a18' })); mossa(x, y + 142, z + 6, 16, 12); }
  const gm = await granmat(S, { snott: true }); let k = 0; for (const [x, z, h] of [[-1300, -900, 1150], [-1020, -1250, 1400], [-760, -900, 980], [-480, -1300, 1500], [-160, -1150, 1250], [160, -1350, 1550], [470, -1050, 1200], [760, -1350, 1450], [1100, -1200, 1300], [1500, -900, 1250], [1750, -1400, 1600], [-1650, -500, 1200], [-1900, -1200, 1500], [1700, -200, 900], [-1450, 200, 700], [2100, -700, 1400]]) gran(S, gm, x, z, h, { y: my(x, z), seed: ++k, tat: .8 }); for (let i = 0; i < 22; i++) gran(S, gm, -3400 + i * 320 + R(-90, 90), -2300 + R(-200, 200), R(1200, 1700), { y: 20, seed: 50 + i, tat: .5 });
  S.add(lovtrad(-820, 250, 1050, { y: my(-820, 250), seed: 9 }), S.mat({ c: '#8a8780', r: .95, nvar: .5, nscale: .1 }));
  await klar(namn, S.render(namn), { exp: 1.5, vb: [.95, 1, 1.07], vinj: .22, bloom: .05, matt: .85, kontrast: 1.06 });
});
await kor();
