// Ljudet i VAKEN. Allt byggs i webbläsaren, inga ljudfiler.
// Ett klipp är ett litet partitur: { l: längd, r: rum, v: rumsklang, f: frö, n: toppnivå, h: [[tid, instrument, inställningar], …] }
(() => {
const SR = 44100, Off = window.OfflineAudioContext || window.webkitOfflineAudioContext, Ctx = window.AudioContext || window.webkitAudioContext;
const slump = s => () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };

// ---- Råmaterial: tre sorters brus, samma varje gång ----
let forrad;
const brus = () => {
  if (forrad) return forrad;
  const n = SR * 6, R = slump(1117), vit = new Float32Array(n), rosa = new Float32Array(n), brun = new Float32Array(n);
  let a = 0, b = 0, c = 0, d = 0;
  for (let i = 0; i < n; i++) {
    const w = vit[i] = R() * 2 - 1;
    a = .99765 * a + w * .099046; b = .963 * b + w * .2965164; c = .57 * c + w * 1.0526913; rosa[i] = (a + b + c + w * .1848) * .22;
    d = (d + .02 * w) / 1.02; brun[i] = d * 3.4;
  }
  return forrad = { vit, rosa, brun };
};

// ---- Rum: impulssvar av avtagande brus som mörknar, med några tidiga studsar ----
const RUM = {
  rum:    { t: .42, m: 4200, s: [.007, .013, .019, .027] },
  tak:    { t: .55, m: 1500, s: [.009, .016, .031, .044] },
  kok:    { t: .5,  m: 6000, s: [.006, .011, .017, .029] },
  kapell: { t: 3.4, m: 3600, s: [.021, .038, .057, .083] },
  ute:    { t: 4.2, m: 1900, s: [.19, .43, .71] },
  mark:   { t: .16, m: 3000, s: [.012] },
};
const klang = (c, namn) => {
  const r = RUM[namn] || RUM.rum, n = Math.ceil(r.t * 1.25 * SR), b = c.createBuffer(2, n, SR);
  for (let k = 0; k < 2; k++) {
    const d = b.getChannelData(k), R = slump(31 + k * 97 + namn.length); let lp = 0, e = 0;
    for (let i = 0; i < n; i++) {
      const t = i / SR, av = Math.exp(-6.9 * t / r.t), g = 1 - Math.exp(-6.283 * r.m * (.18 + .82 * av) / SR);
      lp += g * ((R() * 2 - 1) - lp); d[i] = lp * av * Math.min(1, t / .004);
    }
    for (const s of r.s) d[Math.floor((s + R() * .002) * SR)] += .9 * Math.exp(-3 * s / r.t) * (R() < .5 ? -1 : 1);
    for (let i = 0; i < n; i++) e += d[i] * d[i];
    e = 1 / Math.sqrt(e); for (let i = 0; i < n; i++) d[i] *= e;
  }
  return b;
};

// ---- Verkstaden ----
function verkstad(c, p) {
  const R = slump(p.f || 7), ung = (x, d = .06) => x * (1 + (R() * 2 - 1) * d), mellan = (a, b) => a + R() * (b - a);
  const ut = c.createGain(), torr = c.createGain(), kedja = (...n) => { n.reduce((a, b) => (a.connect(b), b)); return n[0]; };
  const gain = g => { const x = c.createGain(); x.gain.value = g; return x; };
  const filter = (typ, f, q = .7, g = 0) => { const x = c.createBiquadFilter(); x.type = typ; x.frequency.value = f; x.Q.value = q; x.gain.value = g; return x; };
  const mjuk = k => { const x = c.createWaveShaper(), a = new Float32Array(513); for (let i = 0; i < 513; i++) a[i] = Math.tanh((i / 256 - 1) * k) / Math.tanh(k); x.curve = a; x.oversample = '2x'; return x; };
  const skick = {}; // ett ekorum per sort, skapas när det behövs
  const eko = namn => { if (!skick[namn]) { const k = c.createConvolver(); k.normalize = false; k.buffer = klang(c, namn); skick[namn] = gain(1); kedja(skick[namn], k, ut); } return skick[namn]; };
  torr.connect(ut); kedja(torr, gain(p.v ?? .3), eko(p.r || 'rum')); ut.connect(c.destination);
  const plats = (x = 0, till = torr) => { if (!c.createStereoPanner) return till; const n = c.createStereoPanner(); n.pan.value = x; n.connect(till); return n; };
  const linje = (par, t, d, fn, n = 64) => { const a = new Float32Array(n); for (let i = 0; i < n; i++) a[i] = fn(i / (n - 1)); par.setValueCurveAtTime(a, Math.max(0, t), d); };
  const kast = (namn = 'vit') => { const s = c.createBufferSource(), d = brus()[namn], b = c.createBuffer(1, d.length, SR); b.getChannelData(0).set(d); s.buffer = b; s.loop = true; return s; };
  // En skur brus genom ett filter: snabb början, avklingning
  const skur = (t, d, g, typ, f, q, till, { a = .003, k = 'vit' } = {}) => {
    const s = kast(k), e = gain(0); e.gain.setValueAtTime(0, t); e.gain.linearRampToValueAtTime(g, t + a); e.gain.exponentialRampToValueAtTime(g * .0008, t + a + d);
    kedja(s, filter(typ, f, q), e, till); s.start(t, R() * 5); s.stop(t + a + d + .02);
  };
  // Ett material som slås an: några egentoner som dör olika fort
  const slag = (t, toner, g, till, fall = .04) => { for (const [f0, a, d] of toner) {
    const o = c.createOscillator(), e = gain(0), f = ung(f0, .025), v = ung(g * a, .18);
    o.frequency.setValueAtTime(f * (1 + fall), t); o.frequency.exponentialRampToValueAtTime(f, t + .03);
    e.gain.setValueAtTime(0, t); e.gain.linearRampToValueAtTime(v, t + .0025); e.gain.exponentialRampToValueAtTime(v * .001, t + ung(d, .1));
    kedja(o, e, till); o.start(t); o.stop(t + d * 1.2 + .02); } };
  // Ojämn yta: brus vars styrka hoppar som när något dras över trä, papper eller tyg
  const yta = (t, d, g, typ, f, q, till, korn = 40, form = x => Math.sin(Math.PI * x), f2 = f) => {
    const s = kast(), e = gain(0), fi = filter(typ, f, q); let y = .5; const n = Math.max(8, Math.round(d * korn * 2));
    linje(e.gain, t, d, x => { y = y * .45 + R() * .55; return g * form(x) * (y * y * 1.9); }, n);
    if (f2 !== f) linje(fi.frequency, t, d, x => f + (f2 - f) * x);
    kedja(s, fi, e, till); s.start(t, R() * 5); s.stop(t + d + .01);
  };
  // Knarr: trä som fastnar och släpper, en ström av små ryck genom träets egna toner
  const knarr = (t, d, g, till, { a = 34, b = 62, ton = 1 } = {}) => {
    const n = Math.ceil(d * SR), bu = c.createBuffer(1, n, SR), x = bu.getChannelData(0); let i = 0;
    while (i < n) { const l = i / n, takt = (a + (b - a) * Math.sin(l * 2.4)) * mellan(.8, 1.25); x[i] = (R() < .5 ? -1 : 1) * mellan(.4, 1) * Math.sin(Math.PI * Math.min(1, l * 1.05)); i += Math.max(20, Math.round(SR / takt)); }
    const s = c.createBufferSource(); s.buffer = bu; const e = gain(g * 9);
    for (const [f, q, v] of [[390, 13, 1], [710, 17, .8], [1130, 19, .55], [1840, 15, .25]]) kedja(s, filter('bandpass', f * ton, q), gain(v), e);
    e.connect(till); s.start(t);
  };
  // Långsam slump: mjuka kurvor för vind och vatten
  const vandring = (n, m = 1) => { const k = Array.from({ length: n + 3 }, () => R()); return x => { const y = x * n, i = Math.floor(y), f = y - i, h = f * f * (3 - 2 * f); return (k[i] * (1 - h) + k[i + 1] * h) * m; }; };

  const I = {
    // Någon går på golvet ovanför. s: släpande steg
    steg(t, { g = 1, s = 0, x = 0 }) {
      const in_ = plats(x), tak = filter('lowpass', 1700, .5), kropp = gain(1); kedja(kropp, mjuk(3.2), filter('highpass', 48), filter('peaking', 430, .8, 7), tak); tak.connect(in_); kedja(tak, gain(.5), eko('tak'));
      const v = g * (s ? .8 : 1);
      if (s) yta(t - ung(.44, .05), .43, g * .15, 'bandpass', 760, .8, kropp, 34, y => .3 + .7 * y, 560);
      const a = .055; // klacken
      slag(t, [[61, .5, .2], [88, .55, .18], [131, .6, .15], [204, .65, .12], [297, .6, .09], [418, .5, .07], [633, .32, .05], [905, .14, .035]], v * .3, kropp, .12);
      skur(t, a, v * .75, 'bandpass', 230, .8, kropp); skur(t, .05, v * .8, 'bandpass', 620, .9, kropp); skur(t, .02, v * .35, 'bandpass', 1300, .9, kropp);
      if (!s) { slag(t + .1, [[79, .5, .13], [142, .4, .1], [318, .3, .05]], v * .16, kropp); skur(t + .1, .04, v * .14, 'bandpass', 420, .8, kropp); } // framfoten
      if (R() < .55) knarr(t + mellan(.1, .2), mellan(.12, .26), g * mellan(.02, .045), kropp, { a: mellan(28, 40), b: mellan(48, 75), ton: mellan(.85, 1.15) });
      for (let i = 0; i < 3; i++) skur(t + mellan(.05, .3), .008, g * mellan(.004, .018), 'bandpass', mellan(1500, 2600), 4, in_); // damm och puts
    },
    // Någon går i samma rum
    gang(t, { g = 1, x = 0 }) { const u = plats(x); slag(t, [[96, .5, .1], [183, .45, .07], [340, .3, .045], [610, .22, .035], [980, .1, .025]], g * .3, u, .1); skur(t, .05, g * .45, 'bandpass', 480, .7, u); skur(t, .015, g * .18, 'bandpass', 1500, .8, u); yta(t + .03, .16, g * .07, 'bandpass', 1500, .7, u, 60); },
    knarr(t, { g = .2, d = .5, a, b, ton, x = 0 }) { knarr(t, d, g, plats(x), { a, b, ton }); },
    // Knogar mot en trädörr
    knack(t, { g = 1, x = -.3 }) { const u = plats(x); slag(t, [[148, .5, .1], [252, .9, .085], [417, .7, .06], [688, .45, .04], [1120, .22, .025], [1740, .1, .016]], g * .5, u, .05); skur(t, .018, g * .5, 'bandpass', 900, .8, u); skur(t, .05, g * .25, 'lowpass', 260, .7, u); },
    dorr(t, { g = 1, x = -.4, stang = 1 }) {
      const u = plats(x); slag(t, [[820, .3, .03], [1460, .25, .025], [2380, .16, .02]], g * .22, u); skur(t, .012, g * .2, 'bandpass', 2600, 1.2, u); // handtaget
      knarr(t + .22, .75, g * .09, u, { a: 22, b: 46, ton: .8 });
      if (stang) { const s = t + 1.75; yta(s - .4, .4, g * .1, 'lowpass', 420, .6, u, 14, y => y * y);
        slag(s, [[52, .9, .3], [77, .9, .24], [118, .8, .17], [189, .7, .12], [305, .5, .08], [470, .45, .06], [720, .25, .04]], g * .34, u, .1); skur(s, .09, g * .9, 'bandpass', 420, .6, u);
        slag(s + .045, [[1180, .5, .04], [2155, .4, .035], [3350, .2, .025]], g * .2, u); skur(s + .045, .01, g * .3, 'highpass', 2500, .7, u); }
    },
    hasp(t, { g = 1, x = .4 }) { const u = plats(x); for (const [d, v] of [[0, 1], [.16, .5]]) { slag(t + d, [[1240, .6, .07], [2310, .5, .06], [3480, .35, .05], [5120, .2, .035]], g * v * .22, u); skur(t + d, .01, g * v * .2, 'bandpass', 3200, 1, u); } knarr(t + .42, .55, g * .1, u, { a: 46, b: 92, ton: 1.35 }); skur(t + 1.02, .06, g * .16, 'bandpass', 340, .8, u); },
    // Glaserat gods mot gods
    porslin(t, { g = 1, x = .2, n = 2, ton = 1 }) { const u = plats(x); let y = t; for (let i = 0; i < n; i++) { const v = g * (i ? mellan(.25, .55) : 1); slag(y, [[1870, .5, .16], [3120, .6, .2], [4390, .45, .13], [5870, .3, .1], [7930, .16, .06]].map(([f, a, d]) => [f * ton, a, d]), v * .17, u, .004); slag(y, [[430, .4, .035], [760, .3, .03]], v * .18, u); skur(y, .006, v * .22, 'highpass', 3500, .7, u); y += mellan(.05, .14); } },
    hall(t, { g = 1, d = 3, x = .2 }) { const u = plats(x); yta(t, d, g * .2, 'bandpass', 520, 1.6, u, 26, y => Math.min(1, y * 8, (1 - y) * 8), 1250); yta(t, d, g * .09, 'bandpass', 2600, .8, u, 40, y => Math.min(1, y * 8, (1 - y) * 8)); for (let i = 0; i < d * 9; i++) slag(t + mellan(.1, d - .1), [[mellan(420, 1150), .5, .05]], g * .07, u, -.25); },
    tyg(t, { g = 1, d = .7, x = 0, f = 1500 }) { const u = plats(x); yta(t, d, g * .34, 'bandpass', f, .6, u, 46, y => Math.sin(Math.PI * Math.pow(y, .7)), f * .7); yta(t + .02, d * .9, g * .14, 'highpass', 3400, .5, u, 70); yta(t, d, g * .3, 'lowpass', 320, .6, u, 12); },
    papper(t, { g = 1, d = .5, x = .1 }) { const u = plats(x); yta(t, d, g * .2, 'bandpass', 2300, .7, u, 80, y => Math.sin(Math.PI * Math.pow(y, .55)), 4600); yta(t + d * .5, d * .6, g * .12, 'highpass', 4200, .6, u, 110, y => (1 - y) * (1 - y)); skur(t + d * .92, .035, g * .1, 'bandpass', 700, .8, u); },
    // Två blad som möts
    metall(t, { g = 1, x = .15 }) { const u = plats(x), d = ung(.13, .15); yta(t - d, d, g * .3, 'bandpass', 3600, 1.6, u, 150, y => .25 + .75 * y, 6400); slag(t, [[2640, .5, .06], [4130, .55, .075], [6290, .4, .05], [8710, .2, .035]], g * .24, u, .01); skur(t, .009, g * .75, 'highpass', 2800, .7, u); slag(t, [[540, .3, .03], [910, .3, .025]], g * .2, u); skur(t + ung(.11, .2), .03, g * .05, 'bandpass', 5200, 1.5, u); },
    lucka(t, { g = 1, x = -.1 }) { const u = plats(x); knarr(t, .34, g * .11, u, { a: 60, b: 130, ton: 1.7 }); slag(t + 1.7, [[287, .7, .24], [713, .6, .2], [1190, .5, .16], [1874, .35, .12], [2610, .25, .09]], g * .3, u, .01); skur(t + 1.7, .03, g * .4, 'bandpass', 1400, .7, u); slag(t + 1.79, [[287, .3, .16], [713, .25, .14], [1190, .2, .1]], g * .16, u, .01); },
    tick(t, { g = 1, d = 10, x = .5 }) { const u = plats(x); for (let i = 0; i * .5 < d; i++) { const h = i % 2 ? 1 : .86, y = t + i * .5 + (i % 2 ? .012 : 0); slag(y, [[1680 * h, .5, .022], [2890 * h, .35, .016], [640 * h, .3, .02]], g * .05, u, .01); skur(y, .004, g * .06, 'bandpass', 3000 * h, 1.4, u); } },
    lur(t, { g = 1, d = 4, x = -.1 }) { const u = plats(x); slag(t, [[520, .4, .03], [1340, .4, .025]], g * .2, u); skur(t, .012, g * .2, 'bandpass', 1900, .9, u); const o = c.createOscillator(), e = gain(0); o.frequency.value = 425; e.gain.setValueAtTime(0, t + .3); e.gain.linearRampToValueAtTime(g * .018, t + .33); e.gain.setValueAtTime(g * .018, t + d); e.gain.linearRampToValueAtTime(0, t + d + .01); const v = c.createWaveShaper(); v.curve = new Float32Array([-1, -.72, 0, .72, 1]); kedja(o, v, filter('highpass', 380), filter('lowpass', 2600), e, u); o.start(t); o.stop(t + d + .1); skur(t + .3, d - .3, g * .004, 'bandpass', 1500, .5, u); slag(t + d + .25, [[210, .6, .06], [430, .5, .05], [1180, .35, .03]], g * .3, u); skur(t + d + .25, .02, g * .3, 'bandpass', 1300, .7, u); slag(t + d + .27, [[2230, .3, .5], [2810, .2, .4]], g * .03, u, 0); },
    klocka(t, { g = 1, f = 392, x = 0 }) { const u = plats(x); for (const [m, a, d] of [[.5, .5, 7], [1, .55, 5], [1.003, .3, 4.6], [1.19, .5, 4], [1.5, .3, 3], [2, .6, 2.6], [2.01, .3, 2.3], [2.52, .22, 1.6], [3.01, .2, 1.1], [4.17, .13, .7], [5.43, .08, .4]]) { const o = c.createOscillator(), e = gain(0); o.frequency.value = f * m; e.gain.setValueAtTime(0, t); e.gain.linearRampToValueAtTime(g * a * .22, t + .004); e.gain.exponentialRampToValueAtTime(g * a * .0002, t + d); kedja(o, e, u); o.start(t); o.stop(t + d); } skur(t, .02, g * .15, 'bandpass', 2600, .8, u); },
    // Isen: höga toner hinner fram först, därför faller ljudet
    is(t, { g = 1, d = 1.5, f = 2300, b = 170, inne = 1, x = 0, lang = 1 }) {
      const u = gain(1), lp = filter('lowpass', inne ? 1500 : 5200, .5); u.connect(lp); lp.connect(plats(x)); kedja(lp, gain(inne ? .9 : 1.1), eko('ute'));
      const o = c.createOscillator(), e = gain(0); linje(o.frequency, t, d, y => b + (f - b) / Math.pow(1 + 11 * y, 2), 256); linje(e.gain, t, d, y => g * .3 * Math.min(1, y * 40) * Math.pow(1 - y, 1.8), 128); kedja(o, e, u); o.start(t); o.stop(t + d);
      const o2 = c.createOscillator(), e2 = gain(0); linje(o2.frequency, t + .012, d * .8, y => b * 1.52 + (f * 1.4 - b) / Math.pow(1 + 13 * y, 2), 256); linje(e2.gain, t + .012, d * .8, y => g * .11 * Math.min(1, y * 40) * Math.pow(1 - y, 2.2), 128); kedja(o2, e2, u); o2.start(t); o2.stop(t + d);
      skur(t, .02, g * .16, 'bandpass', 1700, .8, u);
      if (lang) { const l = d * 2.3, s = t + d * .22, w = vandring(9); for (const [m, a] of [[1, 1], [2.01, .22], [2.76, .12]]) { const q = c.createOscillator(), h = gain(0); linje(q.frequency, s, l, y => m * (b * 2.5 - b * 1.45 * Math.pow(y, .6)) * (1 + .018 * (w(y) - .5)), 200); linje(h.gain, s, l, y => g * a * .2 * Math.pow(Math.sin(Math.PI * Math.pow(y, .6)), 2), 100); kedja(q, h, u); q.start(s); q.stop(s + l); } }
    },
    // Lägger sig under allt annat
    luft(t, { g = 1, d = p.l - t }) { for (const [k, typ, f, v] of [['brun', 'lowpass', 160, .03], ['rosa', 'lowpass', 2400, .016]]) { const s = kast(k), e = gain(0); linje(e.gain, t, d, y => g * v * Math.min(1, y * d * 3, (1 - y) * d * 2), 256); kedja(s, filter(typ, f), e, ut); s.start(t, R() * 5); s.stop(t + d); } },
    vind(t, { g = 1, d = p.l - t, in: a = 2.5, inne = 0 }) {
      const kant = y => Math.min(1, y * d / a, (1 - y) * d / 1.5), u = gain(1); kedja(u, filter('lowpass', inne ? 900 : 4000, .5), ut);
      const v1 = vandring(Math.ceil(d / 2.2)); let s = kast('rosa'), fi = filter('bandpass', 300, .9), e = gain(0); linje(fi.frequency, t, d, y => 190 + 420 * v1(y), 256); linje(e.gain, t, d, y => g * .42 * kant(y) * (.2 + .8 * v1(y) * v1(y)), 256); kedja(s, fi, e, u); s.start(t, R() * 5); s.stop(t + d);
      const v2 = vandring(Math.ceil(d / 1.7)); s = kast('vit'); fi = filter('bandpass', 620, 22); e = gain(0); linje(fi.frequency, t, d, y => 430 + 390 * v2(y), 256); linje(e.gain, t, d, y => g * .3 * kant(y) * Math.pow(v2(y), 3), 256); kedja(s, fi, e, u); s.start(t, R() * 5); s.stop(t + d);
      s = kast('brun'); e = gain(0); linje(e.gain, t, d, y => g * .16 * kant(y) * (.4 + v1(y)), 256); kedja(s, filter('lowpass', 150), e, u); s.start(t, R() * 5); s.stop(t + d);
    },
    // Vatten som faller. s: när det stängs av, m: hur lång tid det tar, in: hur länge det växer fram
    fors(t, { g = 1, d = p.l - t, s = 0, m = 3, in: fram = 1.2 }) {
      const slut = y => { const q = y * d; let k = Math.min(1, q / fram, (d - q) / .8); if (s) k *= q < s ? 1 : q < s + m ? Math.pow(1 - (q - s) / m, 2.2) : 0; return Math.max(0, k); };
      for (const [k, f, q, v, fart] of [['brun', 210, .5, .42, 1.2], ['rosa', 520, .7, .5, 5], ['rosa', 1150, .9, .4, 8], ['vit', 2300, .8, .07, 11], ['vit', 4300, .7, .028, 13]]) { const n = kast(k), e = gain(0), w = vandring(Math.ceil(d * fart)), fi = filter('bandpass', f, q); linje(e.gain, t, d, y => g * v * slut(y) * (.55 + .45 * w(y)), Math.ceil(d * fart * 5)); kedja(n, fi, e, plats(mellan(-.4, .4), ut)); n.start(t, R() * 5); n.stop(t + d); }
      if (s) for (let q = s + m * .7, i = 0; q < d - .6; q += mellan(.35, .7) + i++ * .13) { const f = mellan(620, 1300); slag(t + q, [[f, .5, .07], [f * 1.9, .15, .04]], g * .1 * Math.max(.25, 1 - i * .09), plats(mellan(-.3, .3)), -.3); }
    },
    // En röst utan ton: brus som formas av munnen
    visk(t, { s = '', g = 1, x = 0, fart = 1 }) {
      const V = { a: [760, 1220, 2600], e: [480, 2150, 2800], i: [350, 2450, 3150], o: [440, 820, 2500], u: [390, 1700, 2450], y: [350, 2150, 2750], å: [500, 880, 2550], ä: [660, 1850, 2600], ö: [500, 1500, 2450] };
      const n = kast('rosa'), form = [filter('bandpass', 500, 5), filter('bandpass', 1500, 8), filter('bandpass', 2600, 9)], e = gain(0), u = plats(x), v = kast('vit'), fr = filter('bandpass', 5600, 1.1), ev = gain(0);
      [.75, 1.15, .8].forEach((k, i) => kedja(n, form[i], gain(k), e)); kedja(e, u); kedja(v, fr, ev, u);
      const till = (par, y, q, k = .018) => par.setTargetAtTime(y, q, k); let q = t; const st = s.toLowerCase();
      for (let i = 0; i < st.length; i++) { const b = st[i];
        if (V[b]) { const l = ung(.125, .2) / fart; V[b].forEach((f, j) => till(form[j].frequency, f, q, .022)); till(e.gain, g * ung(1.5, .15), q); till(ev.gain, g * .008, q, .012); q += l; }
        else if (b === 's') { till(e.gain, g * .1, q, .012); till(fr.frequency, 5900, q); till(ev.gain, g * .24, q); q += .1 / fart; till(ev.gain, 0, q, .014); }
        else if (b === 'f') { till(e.gain, g * .15, q, .012); till(fr.frequency, 3600, q); till(ev.gain, g * .07, q); q += .08 / fart; till(ev.gain, 0, q, .014); }
        else if ('tdkgpb'.includes(b)) { const h = 'tkp'.includes(b); till(e.gain, 0, q, .008); till(ev.gain, 0, q, .006); q += .045 / fart; till(fr.frequency, 'kg'.includes(b) ? 2200 : 'pb'.includes(b) ? 1300 : 4600, q - .02, .004); till(ev.gain, g * (h ? .3 : .12), q, .003); q += .018; till(ev.gain, 0, q, .01); if (h) q += .02; }
        else if ('nmlrvjh'.includes(b)) { till(form[0].frequency, 330, q); till(form[1].frequency, 1350, q); till(e.gain, g * .5, q); q += .06 / fart; }
        else if (b === ' ') { till(e.gain, g * .12, q); q += .05 / fart; }
        else { till(e.gain, 0, q, .03); till(ev.gain, 0, q); q += (b === '.' ? .85 : .4) / fart; } }
      till(e.gain, 0, q, .05); till(ev.gain, 0, q, .03); n.start(t, 1); v.start(t, 2); n.stop(q + .5); v.stop(q + .5);
    },
    // En telefon mot golvet
    signal(t, { g = 1, n = 3, x = .3 }) { const u = plats(x); for (let k = 0; k < n; k++) { const s = t + k * 4;
      const o = c.createOscillator(), e = gain(0); o.type = 'sawtooth'; o.frequency.value = 158; linje(e.gain, s, 1.5, y => g * .2 * Math.min(1, y * 30, (1 - y) * 30) * (.55 + .45 * Math.sin(y * 1.5 * 6.283 * 21)), 900); kedja(o, filter('bandpass', 330, 1.3), e, u); o.start(s); o.stop(s + 1.5); yta(s, 1.5, g * .1, 'bandpass', 880, 2, u, 42, () => 1);
      [[0, 784], [.18, 988], [.36, 1175], [.72, 988], [.9, 1175], [1.08, 1568]].forEach(([d, f]) => slag(s + d, [[f, .6, .5], [f * 2, .2, .3], [f * 3, .07, .15]], g * .13, u, 0)); } },
  };
  for (const [t, namn, o] of p.h) I[namn](t, o || {});
}

async function rendera(p) {
  const c = new Off(2, Math.ceil(p.l * SR), SR); verkstad(c, p);
  const b = await new Promise((ja, nej) => { c.oncomplete = e => ja(e.renderedBuffer); const r = c.startRendering(); if (r && r.then) r.then(ja, nej); });
  const k = [b.getChannelData(0), b.getChannelData(1)], n = k[0].length; let topp = 0;
  for (const d of k) for (let i = 0; i < n; i++) topp = Math.max(topp, Math.abs(d[i]));
  topp = topp || 1; const m = p.n || .86, kant = SR * .06;
  for (const d of k) for (let i = 0; i < n; i++) d[i] = Math.tanh(d[i] / topp * 1.7) / Math.tanh(1.7) * m * Math.min(1, i / kant, (n - i) / (SR * .35));
  return b;
}

// ---- Spelaren ----
const tid = s => Math.floor(s / 60) + ':' + String(Math.floor(s % 60)).padStart(2, '0');
const fulla = [];
let ljud, aktiv = null, ko = Promise.resolve();
const IKON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path class="ga" d="M8 5v14l11-7z"/><path class="st" d="M7 7h10v10H7z"/></svg>';

function spelare(el) {
  if (el.dataset.klar) return; el.dataset.klar = 1;
  const p = JSON.parse(el.dataset.ljud[0] === '{' ? el.dataset.ljud : new TextDecoder().decode(Uint8Array.from(atob(el.dataset.ljud), c => c.charCodeAt(0))));
  const rader = +el.dataset.rader || 1, L = p.l; let buf = null, src = null, start = 0, pos = 0, toppar = null, raf = 0;
  const d = document.createElement('div'); d.className = 'sp';
  d.innerHTML = `<button type="button" class="knapp" aria-label="Spela">${IKON}</button><p class="tid"><span>0:00</span> av ${tid(L)}</p><div class="vag" role="slider" tabindex="0" aria-label="Spelposition" aria-valuemin="0" aria-valuemax="${Math.round(L)}" aria-valuenow="0">${Array.from({ length: rader }, (_, i) => `<div class="rad"><canvas></canvas>${rader > 1 ? `<small>${tid(i * L / rader)}</small>` : ''}</div>`).join('')}</div><p class="info" role="status">Hämtar ljudet …</p>`;
  el.prepend(d);
  const knapp = d.querySelector('.knapp'), klocka = d.querySelector('.tid span'), vag = d.querySelector('.vag'), dukar = [...d.querySelectorAll('canvas')], info = d.querySelector('.info');

  const rita = () => dukar.forEach((k, r) => {
    const b = k.clientWidth, h = k.clientHeight; if (!b) return; const s = Math.min(3, window.devicePixelRatio || 1);
    if (k.width !== Math.round(b * s)) { k.width = Math.round(b * s); k.height = Math.round(h * s); }
    const g = k.getContext('2d'), st = getComputedStyle(el), n = Math.floor(b / 3), rl = L / rader; g.setTransform(s, 0, 0, s, 0, 0); g.clearRect(0, 0, b, h);
    const stapel = Array.from({ length: n }, (_, i) => { let v = 0; if (toppar) for (let j = Math.floor((r + i / n) * rl * 200); j < (r + (i + 1) / n) * rl * 200 && j < toppar.length; j++) v = Math.max(v, toppar[j]); return v; });
    for (let i = 0; i < n; i++) { const t1 = (r + (i + 1) / n) * rl; let v = stapel[i];
      if (rader > 1 && (stapel[i - 1] >= v || stapel[i + 1] > v)) v *= .55; // stora vågformer: en topp, en stapel
      const y = Math.max(1.5, Math.pow(v, .9) * (h - 6)); g.fillStyle = st.getPropertyValue(t1 <= pos ? '--lampa' : '--vag').trim(); g.fillRect(i * 3, (h - y) / 2, 2, y); }
    const x = (pos / rl - r) * b; if (pos > 0 && x >= 0 && x < b) { g.fillStyle = st.getPropertyValue('--ljus').trim(); g.fillRect(x, 0, 2, h); }
  });
  const visa = () => { klocka.textContent = tid(pos); vag.setAttribute('aria-valuenow', Math.round(pos)); vag.setAttribute('aria-valuetext', `${Math.round(pos)} sekunder av ${Math.round(L)}`); rita(); };
  const lage = pa => { d.classList.toggle('pa', pa); knapp.setAttribute('aria-label', pa ? 'Stoppa' : 'Spela'); };
  const stoppa = (nolla = true) => { cancelAnimationFrame(raf); if (src) { src.onended = null; try { src.stop(); } catch {} src = null; } if (nolla) pos = 0; if (aktiv === styr) aktiv = null; lage(false); visa(); };
  const gang = () => { if (!src) return; pos = Math.max(0, Math.min(L, ljud.currentTime - start)); visa(); raf = requestAnimationFrame(gang); };
  const spela = async fran => {
    if (aktiv && aktiv !== styr) aktiv.stoppa(); stoppa(false); aktiv = styr;
    try { if (navigator.audioSession) navigator.audioSession.type = 'playback'; } catch {} // hörs även när telefonen är ljudlös
    ljud = ljud || new Ctx(); if (ljud.state !== 'running') await ljud.resume();
    if (!buf) await ladda(); if (!buf || aktiv !== styr) return;
    src = ljud.createBufferSource(); src.buffer = buf; src.connect(ljud.destination); src.onended = () => stoppa(); start = ljud.currentTime + .03 - fran; src.start(ljud.currentTime + .03, fran); lage(true); gang();
  };
  const styr = { stoppa, slapp: () => { buf = null; } };
  const ladda = () => ko = ko.then(async () => {
    if (buf) return;
    try { buf = await rendera(p); const a = buf.getChannelData(0), b = buf.getChannelData(1), w = SR / 200, n = Math.floor(a.length / w); toppar = new Float32Array(n);
      for (let i = 0; i < n; i++) { let v = 0; for (let j = Math.floor(i * w); j < (i + 1) * w; j++) v = Math.max(v, Math.abs(a[j] + b[j]) / 2); toppar[i] = v; }
      const m = Math.max(...toppar) || 1; toppar = toppar.map(v => v / m * Math.min(1, (p.n || .86) / .86)); info.hidden = true; fulla.push(styr);
      if (fulla.length > 6) { const i = fulla.findIndex(x => x !== aktiv && x !== styr); fulla.splice(i, 1)[0].slapp(); } // spara minne: ljudet görs om vid behov
    } catch (e) { info.textContent = 'Webbläsaren kan inte spela upp ljudet. Utskriften säger samma sak.'; knapp.disabled = true; toppar = new Float32Array(Math.ceil(L * 200)); for (const [t, , o] of p.h) if (t > 0) for (let i = 0; i < 30; i++) toppar[Math.floor(t * 200) + i] = (o?.g || 1) * Math.exp(-i / 9); }
    visa();
  });
  el.spela = () => spela(0);
  knapp.onclick = () => src ? stoppa() : spela(0);
  dukar.forEach((k, r) => k.onclick = e => { const b = k.getBoundingClientRect(); spela(Math.min(L - .1, (r + (e.clientX - b.left) / b.width) * L / rader)); });
  vag.onkeydown = e => { const s = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (s) { e.preventDefault(); const q = Math.max(0, Math.min(L - .1, pos + s)); src ? spela(q) : (pos = q, visa()); } if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); src ? stoppa() : spela(pos); } };
  if (window.ResizeObserver) new ResizeObserver(rita).observe(vag); else addEventListener('resize', rita);
  if (window.IntersectionObserver) { const o = new IntersectionObserver(l => { if (l.some(x => x.isIntersecting)) { o.disconnect(); ladda(); } }, { rootMargin: '500px' }); o.observe(el); } else ladda();
}
window.Ljud = { rendera, spelare, koppla: rot => rot.querySelectorAll('[data-ljud]').forEach(spelare), tyst: () => aktiv && aktiv.stoppa(), spela: el => el && el.spela && el.spela(), lyssnar: () => !!ljud };
if (document.readyState === 'loading') addEventListener('DOMContentLoaded', () => window.Ljud.koppla(document)); else window.Ljud.koppla(document);
})();
