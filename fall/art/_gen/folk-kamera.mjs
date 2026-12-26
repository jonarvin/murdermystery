// Hyttkamerans fyra bilder. Samma kulisser och vinkel i alla fyra.
import { save, blob, ell, rect, lg, rg, line, srand, rnd, f1, pick, mix, smooth } from '../../../motor/bild/lib.mjs';
import { person } from '../../../motor/bild/ansikte.mjs';
import { F, PENSEL, HV, KOPPAR, GRAND, satStran, har, lockar, yta as P, streck as S } from './folk-bas.mjs';
import { MARK, lem, veck, byxor, bal, balveck, arm, hand, nave, fot, brannmarke } from './folk-figur.mjs';
import { KROPP } from './folk-klader.mjs';
const B = n => `filter="url(#b${n})"`, W = 960, H = 720, mork = '#05060a';
satStran(.6, 1.1);
const GX = 545, GOLV = 452; // ugnens mitt, där golvet börjar

function kuliss() { srand(17);
  let s = rect(-10, -10, W + 20, H + 20, '#120d0c');
  // bakvägg
  for (let y = 0, r = 0; y < GOLV; y += 15, r++) for (let x = -20 - (r % 2) * 22; x < W + 20; x += 44) s += rect(x, y, 42, 13, pick(['#2c1c17', '#33201a', '#271814', '#3a251d']), `opacity="${rnd(.5, .95).toFixed(2)}"`);
  s += rect(0, 0, W, GOLV, 'url(#vaggsken)');
  // golv
  s += rect(-10, GOLV, W + 20, H, 'url(#golv)') + ell(GX, GOLV + 90, 430, 170, '#c98a52', 50, .55) + ell(GX - 30, GOLV + 150, 330, 100, '#e0a468', 50, .6);
  for (let i = 0; i < 9; i++) { const y = GOLV + Math.pow(i / 9, 1.5) * 270; s += S(`M-10 ${f1(y)}H${W + 10}`, '#2a1a12', 1.4, 0, .28); }
  for (let i = -9; i < 10; i++) s += S(`M${GX + i * 62} ${GOLV}L${GX + i * 150} ${H + 10}`, '#2a1a12', 1.4, 0, .22);
  // skorsten och ugn
  s += rect(GX - 48, -10, 96, 150, '#3a241b') + rect(GX + 8, -10, 40, 150, '#1d110d', B(6)) + rect(GX - 60, 118, 120, 14, '#191010');
  const ugn = `M${GX - 168} ${GOLV + 16}V240Q${GX - 160} 128 ${GX} 122Q${GX + 160} 128 ${GX + 168} 240V${GOLV + 16}Q${GX} ${GOLV + 52} ${GX - 168} ${GOLV + 16}Z`;
  s += ell(GX, GOLV + 26, 200, 26, '#000', 14, .7) + `<clipPath id="ugn"><path d="${ugn}"/></clipPath>` + P(ugn, '#5a3526') + `<g clip-path="url(#ugn)">`;
  for (let r = 0, y = 120; y < GOLV + 60; y += 17, r++) for (let k = -9; k < 10; k++) { const a = (k + (r % 2) / 2) * .19; if (Math.abs(a) > 1.5) continue; const x = GX + Math.sin(a) * 168, w = Math.cos(a) * 30, yy = y + Math.cos(a) * 10; s += rect(x - w / 2, yy, Math.max(1, w - 2), 15, pick(['#6d4130', '#7a4a36', '#633a2b', '#835340']), 'opacity=".8"'); }
  s += blob([[GX - 200, 100], [GX - 110, 100], [GX - 130, 480], [GX - 200, 480]], '#0a0606', 20, .75) + blob([[GX + 200, 100], [GX + 110, 100], [GX + 130, 480], [GX + 200, 480]], '#0a0606', 20, .75) + rect(GX - 170, 250, 340, 8, '#1c1210') + rect(GX - 170, 390, 340, 8, '#1c1210') + '</g>';
  // arbetsöppningen
  const op = `M${GX - 46} 350V292Q${GX - 46} 250 ${GX} 250Q${GX + 46} 250 ${GX + 46} 292V350Z`;
  s += ell(GX, 304, 190, 160, '#ff7a1c', 50, .55) + P(op, '#2a1710', 'stroke="#2a1710" stroke-width="18" stroke-linejoin="round"') + P(op, 'url(#glod)') + ell(GX, 312, 60, 52, '#ffb347', 20, .7) + ell(GX, 322, 34, 26, '#fff2c4', 8, .95) + rect(GX - 66, 350, 132, 12, '#20130e') + rect(GX - 66, 350, 132, 3, '#ffb45e', 'opacity=".8"');
  // tegelskärm till höger, blåsarpipor i ställ till vänster, fläktrör
  s += rect(800, 176, 180, GOLV - 170, '#2b1a14') + [...Array(18)].map((_, r) => [0, 1, 2, 3].map(k => rect(800 + k * 48 - (r % 2) * 20, 178 + r * 16, 45, 13, pick(['#3d251c', '#472c21', '#35201a']), 'opacity=".9"')).join('')).join('') + rect(796, 172, 8, GOLV - 164, '#c26a30', `${B(3)} opacity=".5"`) + rect(800, GOLV - 2, 180, 14, '#000', `${B(6)} opacity=".6"`);
  s += rect(56, 236, 150, 8, '#241813') + rect(56, 400, 150, 8, '#241813') + rect(60, 230, 8, GOLV - 214, '#2f2019') + rect(196, 230, 8, GOLV - 214, '#2f2019') + [84, 104, 124, 144, 164, 180].map((x, i) => S(`M${x} ${166 + (i % 3) * 14}L${x - 4} 446`, '#4d423b', 4.5) + S(`M${x + 1.5} ${168 + (i % 3) * 14}L${x - 2.5} 444`, '#d98546', 1.3, 0, .7)).join('');
  s += rect(-10, 40, 420, 34, '#1a1412') + rect(-10, 66, 420, 5, '#8a4a22', `${B(2)} opacity=".6"`) + [90, 230, 360].map(x => rect(x, 36, 8, 42, '#0f0b0a')).join('');
  return s; }
// Blåsarbänken: säte och två räcken framåt. Bakre halvan ritas före personen, främre efter.
const TR = '#7a5230', trad = (x, y, w, h) => rect(x, y, w, h, TR) + rect(x, y, w, 3, '#e0a060', 'opacity=".75"') + rect(x, y + h - 3, w, 3, '#20120a', 'opacity=".7"');
const bankBak = () => ell(420, 640, 270, 22, '#0c0706', 14, .7) + rect(660, 442, 13, 176, '#3a2415') + rect(268, 452, 13, 160, '#2b1a10') + trad(262, 428, 420, 15) + trad(214, 520, 190, 18) + rect(224, 536, 14, 100, '#4a2e1a') + rect(376, 536, 14, 100, '#3a2415');
const bankFram = () => rect(208, 478, 15, 178, '#5a3820') + rect(208, 478, 4, 178, '#8a5a34') + rect(634, 478, 15, 184, '#5a3820') + rect(645, 478, 4, 184, '#d08a4c', 'opacity=".8"') + trad(200, 464, 460, 17);
// Pipan över räckena med den glödande posten i änden
const pipan = (x0 = 494, y0 = 392, x1 = 690, y1 = 530) => S(`M${x0} ${y0}L${x1} ${y1}`, '#000', 11, 3, .5, 'transform="translate(2 8)"') + S(`M${x0} ${y0}L${x1} ${y1}`, '#5d5c5b', 7.5) + S(`M${x0 + 1} ${y0 - 2}L${x1 + 1} ${y1 - 2}`, '#ffc78a', 1.8, 0, .9) + S(`M${x0} ${y0}L${x0 + 44} ${y0 + 31}`, '#6d472a', 10);
const post = (x = 712, y = 546, r = 24) => ell(x, y, r * 2, r * 1.8, '#ff7a1c', 16, .5) + ell(x - 10, 668, 110, 16, '#ffb066', 14, .5) + `<g transform="rotate(35 ${x} ${y})">${ell(x, y, r * 1.25, r, '#ff8a26')}${ell(x + 3, y, r * .95, r * .75, '#ffc65e', 3)}${ell(x + 5, y - 2, r * .5, r * .42, '#fff4cf', 3)}</g>`;

// ---------- Gästen på bänken ----------
const LAD = ['#6b4426', '#24140a'], HSK = ['#8a7a62', '#352a1e'];
function handske(x, y, r = 0) { return `<g transform="translate(${x} ${y}) rotate(${r})">` + P(smooth([[-46, -20], [-14, -17], [8, -22], [26, -16], [34, 2], [26, 18], [2, 21], [-14, 16], [-46, 20]]), HSK[0]) + S(smooth([[-46, -20], [-14, -17], [8, -22], [26, -16], [34, 2], [26, 18], [2, 21], [-14, 16], [-46, 20]]), '#1c140d', 2.4, 0, .8) + S('M10 -10Q26 -8 30 0M8 0Q24 2 30 8M4 10Q18 12 26 15', '#352a1e', 2.2) + P('M-4 -20Q8 -34 22 -28Q24 -20 10 -16Z', HSK[0], 'stroke="#1c140d" stroke-width="2"') + S('M-46 -19V19', '#d9a064', 4, 0, .7) + '</g>'; }
function gast(sko) {
  let s = '';
  const ben = (hx, kx, ky, ax, ay, c, cd) => lem([[hx, 500, 74], [(hx + kx) / 2, (500 + ky) / 2 - 4, 72], [kx, ky, 62], [(kx + ax) / 2 + 4, (ky + ay) / 2, 48], [ax, ay, 40]], c, cd);
  const FJ = [520, 632], NA = [428, 654], hog = sko === 'grona';
  // bortre benet, skon
  const kort = hog ? 90 : 22;
  s += ben(318, 474, 486, FJ[0] - 10, FJ[1] - kort, '#33343a', '#131418') + SKUGGA(FJ) + (hog || true ? fot(sko, FJ[0], FJ[1], 1, .5, 1, 0) : '');
  // bortre armen
  s += lem([[330, 336, 40], [398, 412, 38], [470, 404, 30]], '#4b4f57', '#1b1d22') + handske(496, 402, 8);
  // närmre benet
  s += SKUGGA(NA) + (hog ? ben(312, 446, 502, NA[0] - 8, NA[1] - 92, '#3d3f46', '#17181d') + fot(sko, NA[0], NA[1], 1, .53, 1, 0) : fot(sko, NA[0], NA[1], 1, .53, 1, 0) + ben(312, 446, 502, NA[0] - 8, NA[1] - 34, '#3d3f46', '#17181d'));
  if (!hog) s = s.replace(/$/, '');
  // överkropp i grov jacka, rak och lika för alla
  s += lem([[300, 520, 132], [298, 450, 134], [306, 380, 140], [318, 330, 116], [324, 306, 66]], '#4b4f57', '#16181c', veck([[[250, 380], [280, 410], [270, 460]], [[330, 440], [300, 470], [300, 500]]], mork, 6, .5));
  // läderförkläde: bröstlapp och kjol över knäna
  const bro = 'M336 322Q372 330 384 384Q392 440 380 494L300 512Q330 420 326 330Z', kjol = 'M296 484Q360 462 468 462Q520 470 524 500L520 604Q500 616 470 610Q452 570 440 546Q440 590 436 616Q410 622 388 612Q392 560 380 540Q330 540 292 530Z';
  s += P(bro, LAD[0]) + S(bro, '#1c0f07', 2.4, 0, .8) + S('M340 324Q330 306 318 300', '#8a5a34', 7) + S('M326 440Q290 446 252 440', '#8a5a34', 7) + S(kjol, '#000', 8, 4, .4) + P(kjol, 'url(#lader)') + S(kjol, '#1c0f07', 2.4, 0, .8) + line([[470, 478], [488, 540], [492, 600]], '#ffb066', 6, 4, .5) + line([[400, 490], [426, 540], [424, 606]], '#1c0f07', 9, 6, .5) + line([[340, 500], [420, 490], [470, 490]], '#c98548', 5, 4, .35);
  // hals, huvud, keps, kåpor, visir
  s += lem([[314, 330, 56], [328, 282, 42]], '#24262b', '#101114') + P(smooth([[278, 322], [300, 304], [340, 306], [358, 322], [346, 340], [300, 340]]), '#454951', 'stroke="#15171b" stroke-width="2"') + P(smooth([[300, 236], [306, 200], [336, 182], [370, 192], [384, 224], [380, 264], [358, 288], [324, 286], [304, 266]]), '#191a1e');
  s += P(smooth([[296, 232], [298, 196], [320, 170], [352, 166], [380, 182], [388, 212], [340, 214]]), '#38424c') + P('M372 200Q412 204 428 220Q400 226 370 218Z', '#2a323a') + S('M374 200Q412 205 427 219', '#ffb066', 2, 0, .8) + line([[312, 186], [340, 172], [368, 180]], '#9aa8b4', 4, 3, .4);
  s += S('M322 246Q314 186 334 168', '#15171a', 9) + S('M318 236Q312 186 329 171', '#6b737a', 2, 0, .6) + ell(326, 248, 21, 27, '#0e0f12') + ell(324, 248, 17, 23, '#b8862a') + ell(322, 246, 10, 15, '#7d5a1a') + S('M312 232Q320 224 332 228', '#ffdf9a', 2.4, 0, .7);
  const vis = 'M366 208Q410 212 420 236Q424 290 402 330Q384 338 366 326Q386 280 366 208Z'; // mörkt visir med spegling från ugnen
  s += P(vis, 'url(#visir)') + S(vis, '#0b0c0e', 3) + S('M412 236Q416 284 396 322', '#ffd08a', 4, 1, .9) + S('M398 230Q404 276 388 316', '#ff8a30', 7, 4, .6) + P('M326 226L372 206L374 222L330 244Z', '#24282d');
  // närmre armen
  const armN = lem([[312, 352, 58], [372, 428, 54], [446, 440, 44], [472, 438, 40]], '#565b64', '#1b1d22', veck([[[350, 400], [372, 424], [396, 420]], [[356, 430], [380, 440], [404, 430]]], mork, 6, .5));
  return { bak: s, fram: armN + handske(520, 436, 12) };
}
const SKUGGA = ([x, y]) => ell(x + 28, y + 2, 74, 9, '#1a0f0a', 4, .75);

// ---------- Ljus: mörk upptill, varmt sken på golvet, kant mot ugnen ----------
const KANT = (id, dx, dy, c, b = 1) => `<filter id="${id}" x="-20%" y="-10%" width="140%" height="120%" color-interpolation-filters="sRGB"><feOffset in="SourceAlpha" dx="${dx}" dy="${dy}" result="o"/><feComposite in="SourceAlpha" in2="o" operator="out" result="k"/><feFlood flood-color="${c}"/><feComposite in2="k" operator="in"/><feGaussianBlur stdDeviation="${b}" result="r"/><feComposite in="r" in2="SourceAlpha" operator="in" result="r2"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="r2"/></feMerge></filter>`;
// Kroppen dämpas, golvnära delar får ugnens ljus. y0..y1 = övergången
let m = 0; const belys = (g, kant, y0, y1, morkt = .42, ljust = .95) => { const i = 'be' + m++; return `<defs><linearGradient id="${i}g" gradientUnits="userSpaceOnUse" x1="0" y1="${y0}" x2="0" y2="${y1}"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="${i}" maskUnits="userSpaceOnUse" x="0" y="0" width="${W}" height="${H}"><rect width="${W}" height="${H}" fill="url(#${i}g)"/></mask></defs><g filter="url(#${kant})"><g style="filter:brightness(${morkt}) saturate(.75)">${g}</g></g><g mask="url(#${i})"><g style="filter:brightness(${ljust})">${g}</g></g>`; };

// ---------- Medhjälparna ----------
const yFot = MARK * 1.06 - 46;
const hjalpare = (n, x, y, sk, armar, extra = {}) => { const p = F[n]; srand(p.seed + 100); return ell(x, y, 96, 11, '#1a0f0a', 6, .75) + person({ bodyY: -46, ...p, ...extra, body: (q, id) => KROPP[n](q, id, { armar }) }, { x, y: y - yFot * sk, s: sk, light: 0 }); };
const armarVid = { // böjda armar mot pipan, träblock i handen
  nour: p => { const sk = p.skin; return arm(sk, [136, 262], [178, 540], [150, 780], null, { w: [74, 66, 48], arm: 0 }) + hand(150, 784, sk, 1, -4, .92) + arm(sk, [-136, 262], [-190, 540], [-300, 720], null, { w: [74, 66, 48], arm: 0 }) + S('M-300 730L-420 900', '#8a5a34', 24) + nave(-306, 736, sk, -46, .95); },
  evert: (p, mt) => { const sk = p.skin; return arm(sk, [176, 270], [220, 570], [186, 820], mt, { w: [106, 88, 62], arm: .96 }) + hand(186, 826, sk, 1, -3, 1.05) + arm(sk, [-176, 270], [-240, 560], [-350, 730], mt, { w: [106, 88, 62], arm: .94 }) + S('M-350 736L-450 900', '#8a5a34', 26) + nave(-356, 744, sk, -46, 1.05); },
  blaser: (p, mt) => { const sk = p.skin; return arm(sk, [176, 270], [236, 520], [222, 520], mt, { w: [106, 84, 66], arm: .98 }).replace(/^/, '') + nave(196, 494, sk, -28, 1.1) + arm(sk, [-176, 270], [-150, 520], [60, 340], mt, { w: [106, 88, 62], arm: .9 }) + nave(104, 312, sk, -28, 1.1); },
};

const blaspipa = () => S('M503 149L604 332', '#000', 9, 3, .4) + S('M503 149L604 332', '#77716b', 5) + S('M505 149L606 332', '#ffd09a', 1.6, 0, .9) + ell(612, 352, 40, 40, '#ff7a1c', 16, .6) + ell(611, 350, 17, 22, '#ff9430') + ell(612, 351, 12, 16, '#ffd070', 3) + ell(612, 352, 6, 9, '#fff6d8', 2);
// ---------- Åskådarna bakifrån ----------
const bakhuvud = (hud, d = 'M-78 -40Q-84 90 0 124Q84 90 78 -40Q60 -130 0 -132Q-60 -130-78 -40Z') => P('M-46 60V190H46V60Z', hud[2]) + P(d, hud[2]);
const RYGG = {
  camilla: () => { const p = F.camilla, sk = p.skin, c = ['#2b3f69', '#0d1630']; return byxor('#2b3f69', '#0d1630', { hoft: 138, kna: 82, vrist: 74, ned: [-66, 64], fall: 1506 }) + fot('roda', -67, MARK, -1, 1.08, .86, 4, sk[1]) + fot('roda', 65, MARK, 1, 1.08, .86, 4, sk[1]) + bal('ryc', ...c, { sw: 156, midja: 124, hoft: 152, fall: 850 }, S('M0 220V860', '#0a1226', 3, 1, .8) + balveck('#050a14')) + bakhuvud(sk) +
      arm(sk, [-150, 268], [-184, 560], [-160, 800], c, { w: [84, 66, 48], arm: .96 }) + hand(-160, 806, sk, -1, 4, .92) + arm(sk, [150, 268], [250, 440], [236, 190], c, { w: [84, 68, 50], arm: .92 }) + nave(236, 160, sk, 0, .95) + har([[[-20, -150], [-90, -150], [-116, 0], [-108, 214]], [[-10, -156], [-40, -140], [-56, 20], [-50, 222]], [[10, -156], [40, -140], [56, 20], [50, 222]], [[20, -150], [90, -150], [116, 0], [108, 214]]], 420, KOPPAR, { shine: '#f2b184', sn: .4, so: .6, end: 4, jit: 4, w: [1, 2.6] }) + telefon(236, 60); },
  stellan: () => { const p = F.stellan, sk = p.skin, c = ['#3f5f92', '#16264a']; return fot('bruna', -90, MARK, -1, 1.2) + fot('bruna', 86, MARK, 1, 1.2) + byxor('#6d7076', '#2f3237', { hoft: 176, kna: 100, vrist: 88, ned: [-88, 84], fall: 1540 }) + bal('rys', ...c, { sw: 188, midja: 178, hoft: 192, fall: 900 }, S('M0 220V910', '#0c1730', 3, 1, .8) + S('M-60 760V910M60 760V910', '#0c1730', 3, 1, .7) + balveck('#0a1427')) + bakhuvud(sk, 'M-92 -40Q-100 96 0 126Q100 96 92 -40Q70 -132 0 -134Q-70 -132-92 -40Z') + [-1, 1].map(q => ell(q * 98, 12, 12, 26, sk[2])).join('') + P('M-74 146Q0 184 74 146L70 176Q0 208-70 176Z', '#4a6ca3') +
      arm(sk, [-176, 268], [-214, 560], [-190, 800], c, { w: [104, 84, 62], arm: .97 }) + hand(-190, 812, sk, -1, 3, 1) + arm(sk, [176, 268], [214, 560], [190, 800], c, { w: [104, 84, 62], arm: .97 }) + hand(190, 812, sk, 1, -3, 1) + har([[[-10, -150], [-80, -150], [-108, -50], [-86, 14]], [[0, -154], [-40, -130], [-66, -10], [-52, 66]], [[0, -154], [-10, -120], [-12, -10], [-10, 84]], [[0, -154], [44, -130], [68, -10], [54, 66]], [[10, -150], [84, -150], [110, -50], [88, 14]]], 360, HV.gra, { shine: '#eceeea', sn: .4, so: .6, end: 12, jit: 5, w: [1, 2.4] }); },
  mona: () => { const p = F.mona, sk = p.skin, c = ['#b9b7b2', '#74797e'], vit = '#fbfbf8'; return fot('vita', -86, MARK, -1, 1.18) + fot('vita', 82, MARK, 1, 1.18) + byxor('#3a4152', '#171b25', { hoft: 170, kna: 94, vrist: 84, ned: [-84, 80], fall: 1502 }) + bal('rym', ...c, { sw: 170, midja: 160, hoft: 172, fall: 790 }, balveck('#4b5158')) +
      P('M-164 640Q-184 760-190 900L-196 1200Q-150 1222-96 1214Q-70 960-60 650Z', vit) + P('M164 640Q184 760 190 900L196 1200Q150 1222 96 1214Q70 960 60 650Z', '#d9dbdb') + S('M-60 650Q-70 960-96 1214M60 650Q70 960 96 1214', '#6b7178', 3, 0, .7) + veck([[[-150, 700], [-160, 940], [-164, 1190]], [[-110, 700], [-122, 940], [-128, 1190]], [[116, 700], [130, 940], [136, 1190]]], '#5a6068', 9, .4) +
      S('M-110 212L112 636M110 212L-112 636', '#5a6068', 26, 3, .35) + S('M-110 208L112 632M110 208L-112 632', vit, 21) + S('M-160 640Q0 664 160 640', '#5a6068', 28, 3, .35) + S('M-160 636Q0 660 160 636', vit, 24) + P('M0 652Q-70 596-96 630Q-100 676 0 660Q70 596 96 630Q100 676 0 660Z', vit, 'stroke="#6b7178" stroke-width="3"') + S('M-6 660Q-34 760-50 850M8 660Q30 760 40 836', '#6b7178', 24, 0, .5) + S('M-6 660Q-34 760-50 850M8 660Q30 760 40 836', vit, 19) + ell(0, 654, 16, 15, '#eceeee', 0, 1, 'stroke="#6b7178" stroke-width="3"') +
      bakhuvud(sk, 'M-84 -40Q-90 80 0 116Q90 80 84 -40Q66 -126 0 -130Q-66 -126-84 -40Z') + P('M-66 140Q0 176 66 140L62 172Q0 204-62 172Z', '#fbfaf6', 'stroke="#8b9197" stroke-width="2"') +
      arm(sk, [-166, 268], [-200, 560], [-186, 800], c, { w: [98, 80, 54], arm: .64, manschett: '#f4f3ee' }) + hand(-186, 806, sk, -1, 3, .95) + arm(sk, [166, 268], [204, 560], [188, 800], c, { w: [98, 80, 54], arm: .64, manschett: '#c3c8ca' }) + hand(188, 806, sk, 1, -3, .95) + blob([[-70, -140], [0, -158], [72, -140], [106, -60], [98, 30], [56, 84], [0, 96], [-56, 84], [-98, 30], [-104, -60]], '#8b7a58', 4) + lockar([[[0, -150], [-80, -160], [-116, -50], [-90, 50]], [[0, -146], [-40, -130], [-66, -20], [-50, 90]], [[0, -146], [-6, -110], [-8, 0], [0, 100]], [[0, -146], [44, -130], [68, -20], [52, 90]], [[0, -150], [84, -160], [118, -50], [92, 50]]], 60, GRAND, { ljus: '#fbf5e0', lo: .6, end: 10, vag: [28, 40], amp: [6, 10] }); },
};
const telefon = (x, y) => `<g transform="translate(${x} ${y})">${ell(0, 0, 110, 110, '#8fb8d8', 26, .3)}<rect x="-52" y="-92" width="104" height="190" rx="14" fill="#0d0f12"/><rect x="-45" y="-82" width="90" height="170" rx="6" fill="#4a2a18"/>${ell(4, -4, 30, 40, '#ff9a34', 8)}${ell(4, 0, 12, 16, '#fff2c8', 4)}${P('M-30 88V40Q-24 14-4 10Q18 14 22 40V88Z', '#1d1410')}${ell(0, 104, 0, 0, '#000')}${ell(-30, -70, 5, 5, '#ff3b30')}</g>`;
const askadare = (n, x, y, sk) => { srand(F[n].seed + 9); return ell(x, y, 110, 13, '#120a07', 8, .8) + `<g transform="translate(${x} ${f1(y - yFot * sk)}) scale(${sk})"><g transform="translate(0 -46) scale(1.12 1.06)">${RYGG[n]().replace(/^/, '')}</g></g>`; };

// ---------- Scenerna ----------
const SCEN = {
  '2155': () => { const g = gast('bruna'); return bankBak() + belys(hjalpare('nour', 832, 636, .3, armarVid.nour), 'kantV', 470, 580) + belys(g.bak, 'kantH', 540, 610, .42, 1.1) + bankFram() + pipan() + belys(g.fram, 'kantH', 540, 610, .55) + post(); },
  '2210': () => { const g = gast('grona'); return bankBak() + belys(hjalpare('evert', 846, 640, .312, armarVid.evert), 'kantV', 470, 580) + belys(g.bak, 'kantH', 500, 580, .42, 1.1) + bankFram() + pipan() + belys(g.fram, 'kantH', 540, 610, .55) + post(713, 547, 22); },
  '2225': () => { const g = gast('vita'); return bankBak() + belys(hjalpare('evert', 850, 637, .312, armarVid.evert), 'kantV', 470, 580) + belys(g.bak, 'kantH', 540, 610, .42, 1.1) + bankFram() + pipan() + belys(g.fram, 'kantH', 540, 610, .55) + post(711, 545, 26); },
  '2240': () => bankBak() + belys(hjalpare('nour', 724, 584, .278, null), 'kantV', 440, 540) + belys(hjalpare('evert', 500, 596, .29, armarVid.blaser), 'kantM', 450, 550) + blaspipa() + belys(`<g transform="translate(500 ${f1(596 - yFot * .29)}) scale(.29)"><g transform="translate(0 -46) scale(1.12 1.06)">${nave(196, 494, F.evert.skin, -28, 1.1) + nave(104, 312, F.evert.skin, -28, 1.1)}</g></g>`, 'kantM', 450, 550, .6) + bankFram() + belys(askadare('camilla', 112, 694, .328), 'kantH', 540, 660, .5) + belys(askadare('stellan', 300, 700, .345), 'kantH', 540, 660, .45) + belys(askadare('mona', 846, 698, .33), 'kantV', 420, 640, .62),
};
const vill = process.argv.slice(2);
for (const [t, f] of Object.entries(SCEN)) { if (vill.length && !vill.includes(t)) continue;
  const text = `HYTTKAMERAN 15.08.2026 ${t.slice(0, 2)}.${t.slice(2)}`;
  const s = `<g filter="url(#lins)">${kuliss()}${f()}${ell(GX, 300, 300, 240, '#ff8a30', 50, .14)}</g>` +
    `<rect width="${W}" height="${H}" fill="url(#sken)" style="mix-blend-mode:soft-light"/><rect width="${W}" height="${H}" fill="url(#vig2)"/><rect width="${W}" height="${H}" filter="url(#brus${t})" opacity=".3" style="mix-blend-mode:overlay"/><rect width="${W}" height="${H}" fill="url(#rader)" opacity=".13"/>`;
  const stamp = `<g font-family="'Courier Prime','Courier New',monospace" font-weight="700" font-size="29"><text x="23" y="41" fill="#000" stroke="#000" stroke-width="5" stroke-linejoin="round" opacity=".75">${text}</text><text x="23" y="41" fill="#f3f1e6">${text}</text></g>`;
  save('kamera-' + t, W, H, PENSEL + KANT('kantH', -5, 2, '#ff9a4a') + KANT('kantV', 5, 2, '#ff9a4a') + KANT('kantM', 0, 4, '#ff9a4a') +
    `<filter id="lins" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation=".8"/><feColorMatrix type="saturate" values=".88"/></filter><filter id="brus${t}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".7" numOctaves="2" seed="${+t % 97}"/><feColorMatrix type="saturate" values=".25"/><feComponentTransfer><feFuncR type="linear" slope="2.6" intercept="-.8"/><feFuncG type="linear" slope="2.6" intercept="-.8"/><feFuncB type="linear" slope="2.6" intercept="-.8"/><feFuncA type="linear" slope="0" intercept="1"/></feComponentTransfer></filter><pattern id="rader" width="8" height="4" patternUnits="userSpaceOnUse"><rect width="8" height="1.600" fill="#000"/></pattern>` +
    lg('golv', [[0, '#8a5a38'], [.45, '#a8764a'], [1, '#4d3222']]) + rg('vaggsken', [[0, '#ff8a36', .4], [.5, '#a8481a', .2], [1, '#000', .45]], .57, .7, .6) + rg('glod', [[0, '#fff6d6'], [.4, '#ffd070'], [1, '#ff7a1a']], .5, .65, .7) + lg('lader', [[0, '#4a2d18'], [.6, '#6b4426'], [1, '#a06a3a']], 0, 0, 1, .3) + lg('visir', [[0, '#1b1f24'], [.5, '#2d2320'], [1, '#c8641f']], 0, 0, 1, .4) +
    rg('sken', [[0, '#ffb060', .5], [.5, '#ffb060', .05], [1, '#000', .4]], .57, .55, .65) + rg('vig2', [[0, '#000', 0], [.6, '#000', .05], [1, '#000', .62]], .52, .55, .72), s, { grain: 0, vig: 0, tint: null }, stamp); }
