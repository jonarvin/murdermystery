from ute import *
W, H = 1200, 900
def himlen(az, el):
    """Skymning strax efter solnedgången, kameran ser mot az=0"""
    e = np.clip(el, 0, 2); t = lambda *s: np.stack([np.interp(e, [p for p, _ in s], [lin(c)[i] for _, c in s]) for i in range(3)], -1)
    b = t((0, '#f2a45c'), (.035, '#f0a566'), (.10, '#d99a86'), (.20, '#9d8ea3'), (.36, '#5f749c'), (.7, '#2f4a7c'), (1.57, '#1a2f5c')); so = np.exp(-((az - .30) / .75) ** 2) * np.exp(-e / .16); b = b * (.62 + .75 * so)[..., None] + (so ** 2)[..., None] * np.array([.55, .20, .04])
    m = moln(az * 1.0, el, 1.15, 5); m = ss(.50, .74, m) * ss(.015, .09, el) * ss(1.1, .35, el); u = np.stack([.50 * np.exp(-e / .30) + .06, .22 * np.exp(-e / .30) + .07, .20 * np.exp(-e / .4) + .12], -1); b = b * (1 - .62 * m[..., None]) + u * (.75 * m)[..., None]; b[el < 0] = np.array([.03, .035, .05]); return b
def vatten():
    m = M('vatten'); g = m.n('NewGeometry').outputs['Position']; a = m.brus(m.skala(g, (.55, 1.9, 1)), 1.0, 3, .5); b = m.brus(m.skala(g, (2.4, 6.5, 1)), 1.0, 3, .5); c = m.brus(m.skala(g, (.05, .16, 1)), 1.0, 3); k = m.ramp(c, (.38, .12), (.62, 1.0)); h = m.math('ADD', m.math('MULTIPLY', a, .055), m.math('MULTIPLY', m.math('MULTIPLY', b, k), .014)); return m.ut(m.p('#04090d', .015, normal=m.bump(h, 1.0, 1.0), IOR=1.33))
def lykta(pos, gl, ljusv, fro):
    """Blåst glaslykta med stearinljus och ståltrådsbygel"""
    r = random.Random(fro); x, y, z = pos; pr = [(0, 0), (.052, 0), (.060, .008), (.066, .05), (.068, .10), (.060, .145), (.050, .165), (.052, .185), (.0565, .19), (.049, .188), (.0462, .165), (.056, .143), (.0635, .10), (.0615, .05), (.052, .016), (0, .014)]; k = r.uniform(1.25, 1.42); K_ = 1.3
    svarv([(a * k, b * K_) for a, b in pr], gl, 64, 6, lambda X, Y, Z, a: (X * (1 + .018 * math.cos(9 * a + Z * 22)), Y * (1 + .018 * math.cos(9 * a + Z * 22)), Z)).location = pos
    h = r.uniform(.06, .10); vax = M('vax'); vv = vax.ut(vax.p('#f3e3c4', .5, **{'Subsurface Weight': .6, 'Subsurface Radius': (.03, .015, .006), 'Emission Color': '#ff9a3c', 'Emission Strength': .35})); svarv([(0, 0), (.026, 0), (.027, h), (.022, h + .001), (.010, h - .004), (0, h - .005)], vv, 32, 0).location = (x, y, z + .0145)
    svarv([(0, 0), (.0055, .006), (.0068, .014), (.0045, .028), (.0012, .041), (0, .043)], glod('#ffb257', 420), 16, 4).location = (x + r.uniform(-.002, .002), y, z + .0145 + h + .004)
    l = ljus('POINT', (x, y, z + .0145 + h + .024), w=ljusv, farg='#ff9a45', stl=.012, syns=False); l.visible_glossy = False
    ror([(x + .056 * k * math.cos(t), y + .01, z + .172 * K_ + .16 * math.sin(t)) for t in np.linspace(0, pi, 9)], .0014, enkel('#3a3a3a', .4, .9), 6, 3)
def kor():
    ny(W, H, 260, 14, clamp=8); himmel(himlen, 2048, 1024, 1.0); yta(-900, 900, -30, 1500, 0, vatten())
    # Bryggan
    tr = M('gratra'); oi = tr.n('ObjectInfo').outputs['Random']; c = tr.n('VectorMath', operation='ADD'); tr.satt(c.inputs[0], tr.co()); q = tr.n('VectorMath', operation='SCALE', i={0: (9.1, 5.3, 3.7)}); tr.satt(q.inputs['Scale'], oi); tr.satt(c.inputs[1], q.outputs[0]); c = c.outputs[0]; f = tr.brus(tr.skala(c, (2.2, 34, 34)), 1, 7, .65, .7); s = tr.brus(tr.skala(c, (5, 170, 170)), 1, 3); b = tr.ramp(f, (.3, '#3d3833'), (.5, '#77706a'), (.72, '#a29a90')); b = tr.mix(tr.ramp(s, (.36, .8), (.52, 0.0)), b, '#1d1a18'); b = tr.mix(1.0, b, tr.ramp(oi, (0, .62), (1, 1.12)), 'MULTIPLY'); tm = tr.ut(tr.p(b, .6, normal=tr.bump(tr.math('ADD', f, s), .45, .006)))
    g = random.Random(5); y = -3.2; Z = .52; L = 15.5
    while y < L: w = g.uniform(.135, .15); lada(2.0 + g.uniform(-.03, .03), w, .032, (g.uniform(-.012, .012), y, Z + g.uniform(-.002, .002)), tm, .004, (g.uniform(-.25, .25), g.uniform(-.2, .2), g.uniform(-.35, .35))); y += w + g.uniform(.008, .014)
    for x in (-.78, .78): lada(.07, L + 3.2, .15, (x, (L - 3.2) / 2, Z - .095), tm, .004)
    for i, y in enumerate(np.arange(.9, L + .1, 2.9)):
        for x in (-1.06, 1.06): cyl(.062, 1.6 + (.42 if True else 0), (x, y, -.9), tm, (g.uniform(-1, 1), g.uniform(-1, 1), 0), 20, .01)
    # Lyktor längs kanterna
    gl = glas('#e6f0ea', 1.0, skugga=.8)
    for i, y in enumerate((-.30, .85, 2.5, 4.4, 6.7, 9.2, 11.8, 14.6)):
        for x in (-.84, .84):
            if i == 0 and x > 0: continue
            lykta((x + g.uniform(-.03, .03), y + g.uniform(-.12, .12) + (.35 if x > 0 else 0), Z + .0165), gl, 2.6, i * 7 + int(x > 0))
    # Eka vid bryggan
    em = tra('#2c1d14', '#5e4331', 3, 'y', .5); vs = []; fs = []; n = 24; mm = 9
    for sk in (1, .93):
        for i in range(n + 1):
            t = i / n; b_ = .62 * math.sin(min(1, .24 + t * .98) * pi) ** .55 * (1 if t < .985 else .6); k_ = .20 * (2 * t - 1) ** 2
            for j in range(mm + 1): a = pi * j / mm; vs.append((-math.cos(a) * b_ * sk * (1 if j in (0, mm) else 1.0), (t - .5) * 4.2 * (1 if sk == 1 else .975), k_ + .42 - (.50 if sk == 1 else .46) * math.sin(a) ** .55))
    N = (n + 1) * (mm + 1)
    for s_ in (0, 1):
        for i in range(n):
            for j in range(mm): a = s_ * N + i * (mm + 1) + j; fs.append((a, a + 1, a + mm + 2, a + mm + 1))
    for i in range(n):
        for j in (0, mm): a = i * (mm + 1) + j; fs.append((a, a + mm + 1, a + mm + 1 + N, a + N))
    for i in (0, n):
        for j in range(mm): a = i * (mm + 1) + j; fs.append((a, a + 1, a + 1 + N, a + N))
    ek = obj(vs, fs, em); ek.data.set_sharp_from_angle(angle=rad(40)); T = Matrix.Translation((2.15, 5.4, .02)) @ Matrix.Rotation(rad(-7), 4, 'Z'); ek.matrix_world = T
    for y_ in (-.9, .35): q = lada(1.12, .24, .03, mat=em, fas=.005); q.matrix_world = T @ Matrix.Translation((0, y_, .30))
    ror([(1.06, 6.9, .72), (1.35, 7.05, .42), (1.75, 7.25, .50), (2.33, 7.38, .60)], .009, enkel('#b8ab8e', .9), 8)
    # Vass
    vm = blad_mat('#1d2413', '#3e4a22', .3, .6); g2 = np.random.default_rng(3); pr = [tuva(26, (.9, 1.75), .20, vm, .0055, i, .22) for i in range(4)]
    for i, p in enumerate(pr): n_ = 46; x = np.r_[g2.uniform(-5.6, -1.9, n_), g2.uniform(3.6, 7.5, n_ // 2)]; y = np.r_[g2.uniform(.6, 5.2, n_), g2.uniform(2.2, 7, n_ // 2)]; k = np.r_[x[:n_] < -1.75 - .35 * y[:n_] + 1.0, x[n_:] > 0]; sprid(p, np.c_[x, y, np.full(len(x), -.12)][k], np.c_[g2.normal(0, .05, len(x)), g2.normal(0, .05, len(x)), np.ones(len(x))][k], g2.uniform(.75, 1.1, len(x))[k], i)
    # Skogsranden på andra sidan, tre lager med dis
    for y_, c_, h_, f_ in ((300, '#0f151a', (7, 12), 1), (380, '#1d2632', (9, 13), 2), (560, '#46506a', (13, 17), 3)):
        mt = M('skog'); mm_ = mt.ut(mt.n('Emission', i={'Color': c_, 'Strength': .55}).outputs[0]); z_ = (lambda x, k=y_, q=f_: (k - 300) * .035 + 3 * math.sin(x * .013 + q) + 2 * math.sin(x * .031 + 2 * q)); skogsrand(-460, 460, y_, mm_, h_, 520, f_, z_, 40); yta(-900, 900, y_ + 3, y_ + 3.1, 0, None).hide_render = True
        q = obj([p for x in np.linspace(-700, 700, 90) for p in ((x, y_ + 2, -2), (x, y_ + 2, z_(x) + h_[0] * .62))], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(89)], mm_, mjuk=False)
    kamera((-.32, -3.05, 2.02), (.22, 6.0, .92), 27, (0, 2.6, .7), 4.5, roll=-.4)
    a = rendera('foto-sjon'); efter(a, 'foto-sjon', W, H, exp=1.85, vit=5, glans=.09, glans_s=9, vinj=.35, korn=.013, nyans=.4, kontrast=.04)
