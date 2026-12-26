// Ritar glas som SVG. Rotationssymmetriska former beskrivs med en profil: [halv bredd, höjdläge] uppifrån och ner.
(() => {
let n = 0;
const P = { // kant, mitt, dager
  klar: ['#7f9a96', '#c3d6d2', '#f4faf8'], gron: ['#1d5a3a', '#4f9a6c', '#b9e2c4'], rubin: ['#5e0a16', '#a31a2c', '#ef8a86'], opal: ['#b9bfba', '#f1f2ec', '#ffffff'],
  barnsten: ['#8a4708', '#d08a22', '#fbdc90'], turkos: ['#0c6470', '#35a3a8', '#b6ebe6'], svart: ['#0a0c0d', '#25292b', '#6f787b'], rosa: ['#a84a63', '#e39aab', '#fde0e4'],
  rod: ['#7a0f12', '#c62a24', '#ff9e86'], rok: ['#3c4143', '#7d8586', '#d3d8d7'], kobolt: ['#0a1d6b', '#1f43b4', '#8fb0f5'], orange: ['#a83c06', '#ea7220', '#ffd09a'],
  violett: ['#3d1c5a', '#7a4a9c', '#d6b8e8'], uran: ['#7f8a22', '#c2c94e', '#f0f1ad'], uv: ['#1c1240', '#2c1f5c', '#5a47a0'], lyser: ['#18b830', '#4dff52', '#e6ffd2'] };
const r = x => Math.round(x * 10) / 10;
const kurva = pts => { let d = ''; for (let i = 0; i < pts.length - 1; i++) { const a = pts[i - 1] || pts[i], b = pts[i], c = pts[i + 1], e = pts[i + 2] || c;
  d += `C${r(b[0] + (c[0] - a[0]) / 6)} ${r(b[1] + (c[1] - a[1]) / 6)} ${r(c[0] - (e[0] - b[0]) / 6)} ${r(c[1] - (e[1] - b[1]) / 6)} ${r(c[0])} ${r(c[1])}`; } return d; };
const svarv = (prof, o = {}) => { const h = prof.map(([w, y]) => [50 + w, y]), v = prof.map(([w, y]) => [50 - w, y]).reverse(), [w0, y0] = prof[0], [wn, yn] = prof.at(-1), b = o.platt ? 0 : Math.min(5, wn * .16);
  let kropp = `M${r(50 + w0)} ${y0}${kurva(h)}Q50 ${r(yn + b * 2)} ${r(50 - wn)} ${yn}${kurva(v)}`; kropp += o.stangd ? `Q50 ${r(y0 - w0 * .3)} ${r(50 + w0)} ${y0}Z` : `A${r(w0)} ${r(w0 * .17)} 0 0 0 ${r(50 + w0)} ${y0}Z`;
  const k = Math.max(1, Math.floor(prof.length * .12)), s = prof.slice(k, Math.max(k + 2, Math.ceil(prof.length * .6)));
  const dager = s.map(([w, y]) => [50 - w * .7, y]); return { kropp, rand: o.stangd ? null : [w0, y0], dager: `M${r(dager[0][0])} ${r(dager[0][1])}${kurva(dager)}`, botten: o.massiv ? null : [wn, yn] }; };
const rita = (delar, farg, extra = '') => { const [a, m, l] = P[farg], id = 'g' + ++n;
  const opak = farg === 'opal' || farg === 'svart', o = opak ? 1 : farg === 'klar' ? .62 : .9;
  let s = `<defs><linearGradient id="${id}"><stop offset="0" stop-color="${a}" stop-opacity="${o}"/><stop offset=".2" stop-color="${m}" stop-opacity="${o * .9}"/><stop offset=".45" stop-color="${l}" stop-opacity="${opak ? 1 : o * .62}"/><stop offset=".78" stop-color="${m}" stop-opacity="${o * .9}"/><stop offset="1" stop-color="${a}" stop-opacity="${o}"/></linearGradient></defs>`;
  for (const d of delar) {
    s += `<path d="${d.kropp}" fill="url(#${id})" stroke="${a}" stroke-width=".9" stroke-linejoin="round"/>`;
    if (d.botten) s += `<path d="M${r(50 - d.botten[0] * .92 + (d.dx || 0))} ${d.botten[1] - 1.5}Q50 ${r(d.botten[1] + Math.min(5, d.botten[0] * .16) - 1)} ${r(50 + d.botten[0] * .92)} ${d.botten[1] - 1.5}" fill="none" stroke="${a}" stroke-opacity=".55" stroke-width="2.6" stroke-linecap="round"/>`;
    if (d.rand) s += `<ellipse cx="50" cy="${d.rand[1]}" rx="${r(d.rand[0])}" ry="${r(d.rand[0] * .17)}" fill="${l}" fill-opacity=".45" stroke="${a}" stroke-width=".9"/>`;
    if (d.dager) s += `<path d="${d.dager}" fill="none" stroke="#fff" stroke-opacity="${farg === 'uv' ? .12 : .75}" stroke-width="2.2" stroke-linecap="round"/>`;
  }
  return `<svg viewBox="0 0 100 110" aria-hidden="true" focusable="false">${s}${extra}</svg>`; };
const V = (prof, farg, extra, o) => rita([svarv(prof, o)], farg, extra);
const klot = (R, farg, extra = '', cy = 104 - R, ry = R) => rita([{ kropp: `M${50 - R} ${cy}A${R} ${ry} 0 1 1 ${50 + R} ${cy}A${R} ${ry} 0 1 1 ${50 - R} ${cy}Z`, dager: `M${r(50 - R * .66)} ${r(cy - ry * .1)}A${r(R * .7)} ${r(ry * .7)} 0 0 1 ${r(50 - R * .12)} ${r(cy - ry * .68)}` }], farg, extra);
const fat = (R, farg, extra = '') => rita([{ kropp: `M${50 - R} ${104 - R}A${R} ${R} 0 1 1 ${50 + R} ${104 - R}A${R} ${R} 0 1 1 ${50 - R} ${104 - R}Z`, dager: `M${r(50 - R * .84)} ${r(104 - R * 1.1)}A${r(R * .86)} ${r(R * .86)} 0 0 1 ${r(50 - R * .2)} ${r(104 - R * 1.83)}` }], farg, `<circle cx="50" cy="${104 - R}" r="${r(R * .64)}" fill="none" stroke="${P[farg][0]}" stroke-opacity=".55" stroke-width="1.4"/>${extra}`);
const bubblor = (l, f = '#fff') => l.map(([x, y, q]) => `<circle cx="${x}" cy="${y}" r="${q}" fill="${f}" fill-opacity=".35" stroke="${f}" stroke-opacity=".9" stroke-width=".7"/>`).join('');
const linjer = (d, f, w = 1, o = .6) => `<path d="${d}" fill="none" stroke="${f}" stroke-opacity="${o}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const flytta = (svg, x, y, s) => `<g transform="translate(${x} ${y}) scale(${s})">${svg.replace(/^<svg[^>]*>|<\/svg>$/g, '')}</g>`;
const flera = (svg, l) => `<svg viewBox="0 0 100 110" aria-hidden="true" focusable="false">${l.map(([x, y, s]) => flytta(svg(), x, y, s)).join('')}</svg>`;
const djur = (kropp, farg, dager, extra) => rita([{ kropp, dager }], farg, extra);
const snaps = () => V([[22, 40], [20, 62], [14, 84], [15, 92], [19, 104]], 'gron');
const uggla = () => djur('M26 44L30 18Q38 28 50 28Q62 28 70 18L74 44Q84 78 68 104L32 104Q16 78 26 44Z', 'barnsten', 'M28 60Q26 80 36 94', '<circle cx="39" cy="46" r="9" fill="#fff" fill-opacity=".55" stroke="#8a4708"/><circle cx="61" cy="46" r="9" fill="#fff" fill-opacity=".55" stroke="#8a4708"/><circle cx="39" cy="46" r="3.4" fill="#5a2c04"/><circle cx="61" cy="46" r="3.4" fill="#5a2c04"/><path d="M50 50l-4 7h8z" fill="#8a4708"/>');
// Samlingen, i katalogens ordning
window.SAMLINGEN_BILD = [
  () => V([[7, 22], [8, 24], [6, 34], [7, 50], [20, 66], [29, 82], [28, 98], [24, 104]], 'klar', linjer('M34 72L44 100M44 66L54 102M56 66L46 102M66 72L56 100', '#5f7a76', 1, .55)),
  () => flera(snaps, [[2, 12, .5], [26, 12, .5], [50, 12, .5], [-4, 52, .5], [25, 52, .5], [54, 52, .5]]),
  () => V([[40, 36], [38, 50], [24, 66], [7, 74], [5, 84], [8, 92], [24, 100], [25, 104]], 'klar', '<g fill="none" stroke="#fff" stroke-width="1.5"><path d="M36 58q5-9 10 0q-5 4-10 0zM54 54q5-9 10 0q-5 4-10 0zM22 52q4-7 8 0q-4 3-8 0z"/></g>' + linjer('M20 60q30 9 58 0', '#5f7a76', 1, .5)),
  () => V([[21, 28], [18, 36], [26, 54], [30, 72], [24, 92], [21, 104]], 'rubin', linjer('M26 56L48 100M22 70L36 102M40 46L70 92M56 44L76 74M74 56L52 100M78 70L64 102M60 46L30 92M44 44L24 74', '#ffd9d4', 1, .75)),
  () => V([[6, 14], [7, 18], [9, 34], [20, 48], [22, 60], [9, 74], [8, 86], [26, 98], [28, 104]], 'opal', '<path d="M46 14V6h8v8" fill="#b08a3e"/>', { stangd: 1 }),
  () => djur('M30 96L40 80Q22 70 20 48Q16 30 6 22Q24 18 32 34Q38 46 48 48Q58 48 60 34Q60 18 72 16Q84 18 82 32L92 38L82 42Q84 70 62 80L68 96L72 104H28Z', 'klar', 'M27 44Q30 62 44 70', '<path d="M64 17q1-9 6-6q3-7 7 0q6-2 5 7" fill="#c3d6d2" fill-opacity=".9" stroke="#7f9a96"/><circle cx="74" cy="28" r="2" fill="#4c6460"/>' + linjer('M16 28Q30 34 34 54M12 34Q24 44 28 60', '#5f7a76', 1.2, .6)),
  () => fat(43, 'barnsten'),
  () => V([[14, 26], [13, 34], [26, 52], [31, 72], [27, 94], [20, 104]], 'turkos', bubblor([[40, 60, 3], [55, 52, 2], [62, 70, 4], [46, 80, 5], [34, 74, 2.4], [58, 90, 3], [66, 84, 1.8], [50, 66, 1.6]])),
  () => rita([svarv([[33, 62], [35, 80], [34, 104]], { platt: 0 }), { kropp: 'M13 62Q14 48 50 45Q86 48 87 62Q50 70 13 62Z', dager: 'M22 57Q30 51 44 50' }, { kropp: 'M43 40A7 6 0 1 1 57 40A7 6 0 1 1 43 40Z', dager: null }], 'svart'),
  () => rita([svarv([[6, 44], [5, 56], [9, 66], [22, 78], [24, 92], [19, 104]]), { kropp: 'M41 32A9 9 0 1 1 59 32A9 9 0 1 1 41 32ZM47 41H53V47H47Z', dager: 'M45 32Q45 27 49 26' }], 'rosa'),
  () => klot(33, 'gron', '<path d="M42 38q8-8 16 0" fill="none" stroke="#1d5a3a" stroke-width="3" stroke-linecap="round"/>'),
  () => V([[13, 24], [12, 30], [6, 34], [6, 38], [17, 43], [6, 48], [6, 54], [20, 60], [6, 66], [6, 72], [23, 79], [7, 86], [10, 94], [27, 100], [28, 104]], 'klar'),
  () => djur('M50 52Q66 40 80 50Q92 64 82 86Q74 104 58 104Q50 101 42 104Q26 104 18 86Q8 64 20 50Q34 40 50 52Z', 'rod', 'M24 62Q23 76 31 88', '<path d="M50 53Q49 40 57 32" fill="none" stroke="#7a0f12" stroke-width="3.4" stroke-linecap="round"/>'),
  () => V([[13, 6], [9, 18], [10, 38], [17, 62], [20, 84], [16, 104]], 'rok'),
  () => V([[42, 56], [40, 70], [31, 88], [16, 100], [15, 104]], 'opal', '<ellipse cx="50" cy="56" rx="42" ry="7" fill="none" stroke="#2f8455" stroke-width="3.6"/>'),
  () => klot(29, 'kobolt', '', 77, 27),
  () => djur('M8 104Q4 78 18 64Q34 50 56 54Q64 46 76 48Q82 42 86 49Q98 58 95 66Q88 72 78 70Q80 86 82 104H66Q66 92 60 86Q48 92 34 88Q32 96 32 104Z', 'klar', 'M18 80Q22 66 38 62', '<circle cx="83" cy="58" r="1.8" fill="#4c6460"/><circle cx="95" cy="63" r="2" fill="#7f9a96"/>'),
  () => V([[24, 26], [21, 32], [11, 42], [25, 56], [28, 66], [14, 77], [24, 90], [24, 104]], 'orange'),
  () => flera(uggla, [[2, 45, .56], [44, 45, .56]]),
  () => V([[20, 22], [19, 42], [14, 62], [4, 70], [3.4, 88], [18, 99], [19, 104]], 'klar', '<ellipse cx="50" cy="22" rx="20" ry="3.4" fill="none" stroke="#c79a35" stroke-width="2.4"/>' + linjer('M37 48q13 4 26 0M39 54q11 3 22 0', '#c79a35', 1, .8)),
  () => fat(46, 'violett', linjer('M58 20L44 52L58 54L40 92', '#f0dcff', 2.4, .9)),
  () => klot(31, 'klar'),
  () => djur('M22 104Q28 60 16 24Q32 54 34 78Q40 40 34 6Q50 40 48 76Q56 30 62 12Q64 46 58 80Q68 48 84 30Q74 64 76 104Z', 'gron', 'M39 26Q45 52 42 80', linjer('M50 100Q50 60 60 26M30 98Q32 66 22 38M66 98Q68 66 78 42', '#b9e2c4', 1.3, .8)),
  () => V([[38, 58], [38, 70], [30, 90], [20, 100], [19, 104]], 'klar', bubblor([[42, 94, 3], [52, 97, 4], [60, 92, 2.6], [47, 87, 2], [55, 88, 1.8], [36, 90, 1.8]], '#6d8a86')),
];
const U = {
  'bägare': [[27, 34], [25, 60], [21, 86], [20, 104]], 'skål': [[40, 58], [37, 74], [24, 92], [12, 98], [16, 104]], 'vas': [[19, 14], [12, 26], [17, 44], [27, 64], [25, 88], [16, 104]],
  'karaff': [[10, 10], [7, 18], [8, 38], [22, 58], [30, 78], [27, 98], [22, 104]], 'ljusstake': [[14, 28], [11, 36], [6, 42], [13, 50], [6, 58], [6, 74], [13, 82], [9, 90], [27, 99], [28, 104]], 'glas': [[23, 20], [23, 40], [15, 58], [4, 66], [3.6, 86], [20, 99], [21, 104]] };
window.uranglas = (form, farg) => form === 'fat' ? fat(38, farg) : V(U[form], farg);
window.jubileumsskal = () => V([[47, 52], [46, 62], [38, 82], [22, 97], [17, 100], [21, 104]], 'klar', linjer('M10 66q40 12 80 0M17 78q33 11 66 0', '#e9f6f2', 1, .8));
})();
