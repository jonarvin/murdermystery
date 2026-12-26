(() => {
const D = JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(window.DATA), c => c.charCodeAt(0)))).uranskap, $ = i => document.getElementById(i);
const scen = $('scen'), skap = $('skap'), stral = $('stral'), lampa = $('lampa'), glas = [];
for (const rad of D) { const p = document.createElement('div'); p.className = 'plan';
  for (const g of rad) { const e = document.createElement('div'); e.className = 'ug';
    e.innerHTML = '<b></b>' + ['uran', 'uv', 'lyser'].map((f, i) => uranglas(g.form, f).replace('<svg', `<svg class="${'dml'[i]}"`)).join('');
    p.append(e); glas.push({ e, m: e.querySelector('.m'), l: e.querySelector('.l'), b: e.querySelector('b'), g: g.lyser }); }
  skap.insertBefore(p, stral); }
let W, H, R, x, y, tand = false, matt = null; // x, y är strålens mitt i skåpets koordinater
const klam = (v, a, b) => Math.max(a, Math.min(b, v));
const mata = () => { const s = skap.getBoundingClientRect(), f = W ? [x / W, y / H] : null; W = s.width; H = s.height; R = W * .2; matt = glas.map(({ e }) => { const r = e.getBoundingClientRect(); return [r.left - s.left + r.width / 2, r.top - s.top + r.height * .62]; });
  [x, y] = f ? [f[0] * W, f[1] * H] : [W / 2, H]; };
const rita = () => {
  const av = R * .86, kx = skap.clientLeft, ky = skap.clientTop;
  stral.style.width = stral.style.height = R * 2 + 'px'; stral.style.transform = `translate(${x - kx - R}px,${y - ky - R}px)`;
  lampa.style.transform = `translate(${skap.offsetLeft + x - 38}px,${skap.offsetTop + (tand ? y + av - 20 : H + 14)}px)`;
  glas.forEach((g, i) => { const a = Math.hypot(matt[i][0] - x, matt[i][1] - y) / R, s = tand ? klam((1.02 - a) / .22, 0, 1) : 0; g.m.style.opacity = !tand ? 0 : g.g ? .3 * (1 - s) : .3 + .7 * s; g.l.style.opacity = g.b.style.opacity = g.g ? s : 0; });
};
const ljus = v => { tand = v; scen.classList.toggle('morkt', v); document.body.classList.toggle('natt', v); $('ljus').textContent = v ? 'Tillbaka till dagsljus' : 'Tänd UV-lampan'; $('ljus').setAttribute('aria-pressed', v);
  $('hur').textContent = v ? 'Dra lampan över hyllorna, en i taget.' : 'Eller ta lampan under skåpet och dra den över hyllorna.'; };
const till = (nx, ny) => { x = klam(nx, W * .08, W * .92); y = klam(ny, H * .1, H * .9); rita(); };
let grepp = null;
scen.addEventListener('pointerdown', e => { const pa = lampa.contains(e.target); if (!pa && !tand) return; if (e.button) return; mata();
  if (!tand) { ljus(true); }
  grepp = e.pointerId; scen.setPointerCapture(grepp); flytta(e); });
const flytta = e => { const s = skap.getBoundingClientRect(); till(e.clientX - s.left, e.clientY - s.top - R * .86 - 14); };
scen.addEventListener('pointermove', e => { if (e.pointerId === grepp) flytta(e); });
for (const t of ['pointerup', 'pointercancel']) scen.addEventListener(t, e => { if (e.pointerId === grepp) grepp = null; });
lampa.addEventListener('keydown', e => { const d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key]; if (!d) return; e.preventDefault(); if (!tand) ljus(true); till(x + d[0] * W * .07, y + d[1] * H * .125); });
$('ljus').onclick = () => { mata(); ljus(!tand); if (tand) till(W / 2, H * .13); else rita(); };
addEventListener('resize', () => { mata(); rita(); }); addEventListener('load', () => { mata(); rita(); });
mata(); rita();
})();
