from ute import *
W, H = 1200, 900
HX = [-12.6 + 10.6 * i for i in range(8)]
def himlen(az, el):
    e = np.clip(el, 0, 2); t = lambda *s: np.stack([np.interp(e, [p for p, _ in s], [lin(c)[i] for _, c in s]) for i in range(3)], -1); b = t((0, '#c9dcec'), (.12, '#a5c6e6'), (.4, '#6b9ed6'), (1.57, '#2f66ab')); m = ss(.53, .74, moln(az, el, 1.5, 9)) * ss(.0, .06, el); m = m[..., None] * .85; s = ss(.5, .8, moln(az + .02, el + .02, 1.5, 9))[..., None]; b = b * (1 - m) + m * (np.array([1.0, .99, .97]) * (1.0 - .25 * s)); b[el < 0] = np.array([.10, .16, .05]); return b
def panel():
    """Faluröd locklistpanel, bräderna längs lokala z"""
    m = M('panel'); c = m.co(); x = m.n('SeparateXYZ', i={0: c}); u = m.math('ADD', x.outputs[0], x.outputs[1]); w = m.math('FRACT', m.math('MULTIPLY', u, 1 / .165)); lock = m.ramp(w, (0, 0.0), (.02, 1.0), (.30, 1.0), (.32, 0.0)); sk = m.ramp(w, (0, .35), (.03, 1.0), (.29, 1.0), (.36, .55), (.42, 1.0)); n = m.brus(m.skala(c, (14, 14, .8)), 1, 5, .6); st = m.brus(c, .7, 5)
    f = m.mix(m.ramp(n, (.3, 0.0), (.7, 1.0)), '#5e170f', '#8a2a1b'); f = m.mix(m.ramp(st, (.4, 0.0), (.75, .35)), f, '#a04a36'); f = m.mix(1.0, f, sk, 'MULTIPLY'); return m.ut(m.p(f, .9, normal=m.bump(m.math('ADD', lock, m.math('MULTIPLY', n, .12)), .8, .022), spec=.15))
def tegeltak():
    m = M('tak'); c = m.co('UV'); x = m.n('SeparateXYZ', i={0: c}); u = m.math('MULTIPLY', x.outputs[0], 1 / .22); v = m.math('MULTIPLY', x.outputs[1], 1 / .34); w = m.math('SINE', m.math('MULTIPLY', u, 2 * pi)); fr = m.math('FRACT', v); h = m.math('ADD', m.math('MULTIPLY', w, .5), m.math('MULTIPLY', fr, .7)); n = m.brus(m.co(), 1.3, 6, .6)
    cell = m.n('TexWhiteNoise', i={0: m.n('CombineXYZ', i={0: m.math('FLOOR', u), 1: m.math('FLOOR', v)}).outputs[0]}).outputs[0]; f = m.mix(cell, '#74361f', '#99512f'); f = m.mix(m.ramp(n, (.45, 0.0), (.72, .75)), f, '#4a3a2c'); f = m.mix(1.0, f, m.ramp(fr, (0, .4), (.10, 1.0)), 'MULTIPLY'); return m.ut(m.p(f, .85, normal=m.bump(h, .9, .035)))
def hus(X, Y, rot, m, fro=1):
    """Arbetarbostad 1948: en och en halv våning, gavel åt sidan, vita knutar, liten bro med tak"""
    B, D, S_, R = 7.6, 6.4, 3.0, 2.75; T = Matrix.Translation((X, Y, 0)) @ Matrix.Rotation(rad(rot), 4, 'Z'); L = []; g = random.Random(fro); p, vit, tak, sten, ruta, dorr = m[:6]
    def add(o, M_=None): L.append(o); bpy.context.view_layer.update(); o.matrix_world = T @ (M_ or o.matrix_basis); return o
    b, d = B / 2, D / 2; add(lada(B + .06, D + .06, .7, (0, 0, .1), sten, .02)); z0, z1 = .45, .45 + S_; zt = z1 + R
    add(obj([(-b, -d, z0), (b, -d, z0), (b, d, z0), (-b, d, z0), (-b, -d, z1), (b, -d, z1), (b, d, z1), (-b, d, z1), (-b, 0, zt), (b, 0, zt)], [(0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 9, 5), (3, 0, 4, 8, 7)], p, mjuk=False))
    for sx in (-1, 1):
        for sy in (-1, 1): add(lada(.15, .03, S_, (sx * (b - .06), sy * (d + .01), z0 + S_ / 2), vit, .004)); add(lada(.03, .15, S_, (sx * (b + .01), sy * (d - .06), z0 + S_ / 2), vit, .004))
    ln = math.hypot(d, R); vk = math.atan2(R, d); l_ = ln + .5
    for s in (-1, 1):
        o = obj([(-b - .42, 0, 0), (b + .42, 0, 0), (b + .42, -l_, 0), (-b - .42, -l_, 0), (-b - .42, 0, .07), (b + .42, 0, .07), (b + .42, -l_, .07), (-b - .42, -l_, .07)], [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (2, 6, 7, 3), (0, 3, 7, 4), (1, 5, 6, 2)], tak, mjuk=False); u = o.data.uv_layers.new()
        for i, lo in enumerate(o.data.loops): v = o.data.vertices[lo.vertex_index].co; u.data[i].uv = (v.x, -v.y)
        q = Matrix.Translation((0, 0, zt + .03)) @ Matrix.Rotation(0 if s < 0 else pi, 4, 'Z') @ Matrix.Rotation(vk, 4, 'X'); add(o, q)
        for e in (-1, 1): add(lada(.03, l_, .17, mat=vit, fas=.004), q @ Matrix.Translation((e * (b + .43), -l_ / 2, .0)))
        add(lada(B + .86, .03, .14, mat=vit, fas=.004), q @ Matrix.Translation((0, -l_ - .01, .02))); add(ror([(-b - .4, -l_ - .06, -.0), (b + .4, -l_ - .06, -.0)], .05, vit, 8, 0), q)
    add(lada(.6, .6, 1.5, (b * .25, .25, zt + .25), m[6], .01)); add(lada(.7, .7, .08, (b * .25, .25, zt + 1.0), sten, .01))
    def fonster(x, z, w, h, yta_='fram'):
        M_ = Matrix.Translation((x, -d - .012, z)) if yta_ == 'fram' else Matrix.Translation((b + .012, x, z)) @ Matrix.Rotation(pi / 2, 4, 'Z') if yta_ == 'h' else Matrix.Translation((-b - .012, x, z)) @ Matrix.Rotation(-pi / 2, 4, 'Z'); A = lambda o: add(o, M_ @ o.matrix_basis)
        for o in [lada(w, .02, h, (0, .01, 0), ruta, 0)] + [lada(.10, .05, h + .2, (s * (w / 2 + .05), -.01, 0), vit, .004) for s in (-1, 1)] + [lada(w + .3, .06, .10, (0, -.015, h / 2 + .05), vit, .004), lada(w + .3, .10, .05, (0, -.03, -h / 2 - .03), vit, .004), lada(.05, .04, h, (0, -.012, 0), vit, .003)] + [lada(w, .03, .028, (0, -.012, h * k), vit, .003) for k in (-.12, .19)]: bpy.context.view_layer.update(); A(o)
        for s in (-1, 1):
            n = 14; vs = [(s * (w / 2 - i / n * w * .24), -.003 + .010 * math.sin(i * 1.9), q) for i in range(n + 1) for q in (-h / 2, h / 2)]; o = obj(vs, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], m[7]); A(o)
    for x in (-2.5, 2.5): fonster(x, z0 + 1.62, 1.05, 1.25)
    for s in ('h', 'v'):
        for x in (-1.6, 1.6): fonster(x, z0 + 1.62, 1.0, 1.25, s)
        fonster(0, z1 + 1.0, .95, 1.15, s)
    add(lada(.95, .05, 2.05, (0, -d - .02, z0 + 1.05), dorr, .01)); [add(lada(.12, .06, 2.2, (s * .54, -d - .02, z0 + 1.1), vit, .004)) for s in (-1, 1)]; add(lada(1.3, .06, .13, (0, -d - .02, z0 + 2.2), vit, .004)); add(lada(.5, .03, .45, (0, -d - .05, z0 + 1.65), ruta, .003))
    add(lada(1.9, 1.3, .30, (0, -d - .65, z0 - .17), sten, .01)); add(lada(1.4, .35, .16, (0, -d - 1.45, .10), sten, .01))
    for s in (-1, 1): add(lada(.09, .09, 2.3, (s * .85, -d - 1.2, z0 + 1.1), vit, .005)); add(lada(.05, 1.2, .07, (s * .85, -d - .62, z0 + .85), vit, .004)); [add(lada(.04, .03, .8, (s * .85, -d - .15 - k * .17, z0 + .42), vit, .003)) for k in range(6)]
    for s in (-1, 1): o = obj([(-1.12 * 0, 0, 0), (1.25, 0, -.62), (1.25, -1.6, -.62), (0, -1.6, 0), (0, 0, .06), (1.25, 0, -.56), (1.25, -1.6, -.56), (0, -1.6, .06)], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6)], tak, mjuk=False); add(o, Matrix.Translation((0, -d + .05, z0 + 2.95)) @ (Matrix.Identity(4) if s > 0 else Matrix.Scale(-1, 4, (1, 0, 0))))
    add(obj([(-.95, -d - 1.3, z0 + 2.45), (.95, -d - 1.3, z0 + 2.45), (0, -d - 1.3, z0 + 2.92)], [(0, 1, 2)], vit, mjuk=False))
def gungor(X, Y, rot):
    """Gungställning med två gungor och slitna gropar i sanden"""
    T = Matrix.Translation((X, Y, 0)) @ Matrix.Rotation(rad(rot), 4, 'Z'); f = M('lack'); c = f.co(); n = f.brus(c, 9, 6, .65); lack = f.ut(f.p(f.mix(f.ramp(n, (.62, 0.0), (.68, 1.0)), '#2f6b4a', '#6a4028'), f.math('ADD', .30, f.math('MULTIPLY', n, .3)), normal=f.bump(n, .12, .003))); stal = enkel('#8d8f90', .38, .95); gummi = enkel('#17181a', .55); L = []
    Hh = 2.35; b = 1.75; L.append(ror([(-b - .12, 0, Hh), (b + .12, 0, Hh)], .034, lack, 20, 0))
    for s in (-1, 1):
        for e in (-1, 1): L.append(ror([(s * b, 0, Hh - .01), (s * (b + .22), e * 1.05, -.1)], .030, lack, 18, 0))
        L.append(ror([(s * (b + .125), -.62, .98), (s * (b + .125), .62, .98)], .018, lack, 12, 0)); L.append(lagg(svarv([(0, -.05), (.05, -.05), (.05, .05), (0, .05)], lack, 20, 0), (s * b, 0, Hh)))
    for x, ut_ in ((-.82, .10), (.82, -.16)):
        z = .50; y = math.sin(ut_) * (Hh - z); zz = Hh - math.cos(ut_) * (Hh - z); L.append(ror([(x - .23, y, zz + .02), (x - .12, y, zz - .025), (x, y, zz - .035), (x + .12, y, zz - .025), (x + .23, y, zz + .02)], .001, gummi, 4, 4)); o = L.pop(); bpy.data.objects.remove(o); kv = kurva([(x - .235, zz + .03), (x - .13, zz - .02), (x, zz - .035), (x + .13, zz - .02), (x + .235, zz + .03)], 5)
        vs = [(a, y + e * .085, q + dz) for a, q in kv for e, dz in ((-1, 0), (1, 0), (1, .016), (-1, .016))]; nn = len(kv); fs = [(4 * i + j, 4 * i + (j + 1) % 4, 4 * i + 4 + (j + 1) % 4, 4 * i + 4 + j) for i in range(nn - 1) for j in range(4)] + [(3, 2, 1, 0), (4 * nn - 4, 4 * nn - 3, 4 * nn - 2, 4 * nn - 1)]; L.append(ratt(obj(vs, fs, gummi, mjuk=False)))
        for s in (-1, 1):
            p, q = Vector((x + s * .235, y, zz + .035)), Vector((x + s * .20, 0, Hh - .06)); n_ = int((q - p).length / .034)
            for i in range(n_):
                c_ = p.lerp(q, (i + .5) / n_); r = ror([(.0085 * math.cos(t), 0, .021 * math.sin(t)) for t in np.linspace(0, 2 * pi, 9)[:-1]] + [(.0085, 0, 0)], .0030, stal, 6, 2); r.location = c_; r.rotation_euler = ((p - q).normalized().to_track_quat('Z', 'Y').to_matrix().to_4x4() @ Matrix.Rotation(pi / 2 * (i % 2), 4, 'Z')).to_euler(); L.append(r)
            L.append(ror([(x + s * .20, 0, Hh - .06), (x + s * .20, 0, Hh)], .012, stal, 8, 0))
    bpy.context.view_layer.update()
    for o in L: o.matrix_world = T @ o.matrix_basis
def kor():
    ny(W, H, 200, 8, clamp=6, guide=False); himmel(himlen, 2048, 1024, 1.0); s = ljus('SUN', (0, 0, 10), w=5.6, farg='#fff0d8', stl=.6); s.rotation_euler = Vector((.75, .42, -.72)).to_track_quat('-Z', 'Y').to_euler()
    G = (-1.0, 5.4); gr = lambda x, y: 0 if y < 20 else 0
    # Slitna sandytor under gungorna och sandlådan
    lx, ly = 4.3, 8.4
    def slit(x, y): a = np.exp(-(((x - G[0]) / 1.75) ** 4 + ((y - G[1] + .1 * x) / .80) ** 4)); v = np.hypot(x - (3.0 + 0), 0) * 0; return np.clip(a, 0, 1)
    def tat(x, y): r = np.sin(x * 3.1 + y) * np.sin(y * 2.3 - x) * .12; t = 1 - ss(.25, .6, slit(x, y) + r * .8); t = np.where((np.abs(x - lx) < 1.32) & (np.abs(y - ly) < 1.32), 0, t); t = np.where((y > 14.1 + .02 * x) & (y < 17.4 + .02 * x), 0, t); return np.clip(t, 0, 1)
    m = M('mark'); p = m.n('NewGeometry').outputs['Position']; n = m.brus(p, 1.1, 6); n2 = m.brus(p, 60, 4); at = m.n('Attribute', attribute_name='sand').outputs[0]; jord = m.mix(n, '#3c4a1f', '#5d6a2c'); sa = m.mix(m.ramp(m.brus(p, 5, 6), (.35, 0.0), (.7, 1.0)), '#a48e70', '#c9b798'); f = m.mix(at, jord, m.mix(m.ramp(n2, (.35, .35), (.5, 0.0)), sa, '#5d5040')); mk = m.ut(m.p(f, .95, normal=m.bump(m.math('ADD', n2, m.math('MULTIPLY', n, 2.0)), .6, .012), spec=.1))
    nx, ny_ = 300, 330; o = yta(-14, 24, -6, 26, 0, mk, nx, ny_, lambda x, y: -.075 * float(slit(np.array(x), np.array(y))) * (1 + .8 * math.exp(-((abs(x - G[0]) - .82) / .35) ** 2)) - (.02 if 14.2 < y < 17.3 else 0)); v = np.array([q.co[:] for q in o.data.vertices]); sd = np.maximum(1 - tat(v[:, 0], v[:, 1]), 0); a_ = o.data.color_attributes.new('sand', 'FLOAT_COLOR', 'POINT'); a_.data.foreach_set('color', np.repeat(sd[:, None], 4, 1).astype(np.float32).ravel()); yta(-200, 200, 25.9, 400, -.02, enkel('#4d5a28', .95)); yta(-200, 200, -60, 26, -.6, enkel('#4d5a28', .95))
    gm = blad_mat('#3f5a16', '#7d9433', .40, .55, .5); pr = [tuva(44, (.035, .095), .07, gm, .0021, i) for i in range(5)] + [tuva(30, (.09, .2), .06, gm, .0019, 9, .35)]
    grasmatta((-9, 24, -2.6, 26), 62000 if not SNABB else 30000, pr[:5], tat, (.85, 1.5)); grasmatta((-9, 24, -2.6, 26), 3200, pr[5:], tat, (.6, 1.1), fro=9)
    # Maskrosor och prästkragar
    vit_ = enkel('#f2f0e6', .6); gul = enkel('#e8b91a', .6); stj = enkel('#5b7a2a', .6); b = svarv([(0, .14), (.004, .139), (.006, .142), (.004, .147), (0, .148)], gul, 10, 0); g2 = np.random.default_rng(4); vs = []; fs = []
    for i in range(12): t = i / 12 * 2 * pi; c, s_ = math.cos(t), math.sin(t); k = len(vs); vs += [(c * .005 - s_ * .0022, s_ * .005 + c * .0022, .143), (c * .005 + s_ * .0022, s_ * .005 - c * .0022, .143), (c * .019 + s_ * .003, s_ * .019 - c * .003, .146), (c * .019 - s_ * .003, s_ * .019 + c * .003, .146)]; fs.append((k, k + 1, k + 2, k + 3))
    kr = obj(vs, fs, vit_); st_ = ror([(0, 0, 0), (.004, 0, .07), (0, 0, .142)], .0011, stj, 5, 4); n_ = 420; x, y = g2.uniform(-8, 10, n_), 2 + 11 * g2.random(n_) ** 1.4; k = (tat(x, y) > .9) & (np.sin(x * 1.3 + 2) + np.sin(y * 1.1) > .2); P = np.c_[x, y, np.zeros(n_)][k]; Nn = np.c_[g2.normal(0, .14, (n_, 2)), np.ones(n_)][k]
    for q in (b, kr, st_): sprid(q, P, Nn, g2.uniform(.8, 1.3, len(P)) if False else 1.1, 3)
    gungor(G[0], G[1], -9)
    # Sandlåda med hink
    tr = tra('#8a7a66', '#b8a78f', 2, 'x', .75)
    for dx, dy, w, d in ((0, -1.25, 2.6, .22), (0, 1.25, 2.6, .22), (-1.25, 0, .22, 2.5), (1.25, 0, .22, 2.5)): lada(w, d, .05, (lx + dx, ly + dy, .24), tr, .006); lada(w if w > 1 else .05, d if d > 1 else .05, .24, (lx + dx, ly + dy, .11), tr, .005)
    sm = M('sand'); c = sm.co(); sn = sm.brus(c, 90, 3); smt = sm.ut(sm.p(sm.mix(sn, '#c2a87e', '#dcc7a0'), .95, normal=sm.bump(sn, .5, .006))); yta(lx - 1.24, lx + 1.24, ly - 1.24, ly + 1.24, .14, smt, 60, 60, lambda x, y: .13 + .05 * math.sin(x * 4) * math.cos(y * 3.3) + .06 * math.exp(-((x - lx - .4) ** 2 + (y - ly) ** 2) / .08))
    svarv([(0, 0), (.055, 0), (.075, .13), (.078, .13), (.072, .13), (.052, .006), (0, .006)], enkel('#1f7a9a', .3), 32, 0).location = (lx - .5, ly - .45, .15)
    # Husraden längs gatan
    ru = M('ruta'); c = ru.co(); rn = ru.brus(c, 1.5, 3); rutm = ru.ut(ru.p(ru.mix(rn, '#0e1316', '#2b3438'), .03, spec=.9)); mt = (panel(), enkel('#e6e3da', .55), tegeltak(), enkel('#8d8a84', .9), rutm, enkel('#3f5d4a', .5), enkel('#7a4636', .9), enkel('#e9e4d6', .9))
    for i, x in enumerate(HX): hus(x + 1.2, 25.2 + .02 * x + .55 * i * 0 , 1.2, mt, i)
    # Staket, häck, träd
    sv = enkel('#e4e1d8', .6)
    for i in range(640):
        x = -16 + i * .13
        if any(abs(x - (h_ + 1.2)) < .75 for h_ in HX): continue
        lada(.07, .02, .82, (x, 18.3 + .02 * x, .47), sv, 0); 
        if i % 14 == 0: lada(.09, .09, 1.0, (x, 18.36 + .02 * x, .5), sv, 0)
    for z in (.27, .68):
        for a, e in zip([-16] + [h_ + 1.95 for h_ in HX], [h_ + .45 for h_ in HX] + [70]): q = lada(e - a, .03, .06, ((a + e) / 2, 18.33 + .02 * (a + e) / 2, z), sv, 0); q.rotation_euler = (0, 0, .02)
    bl = blad_mat('#3c5f17', '#86a83a', .5, .45, .8); st = bjorkbark(); mb = tra('#3a3026', '#6b5a48', 1, 'z', .8)
    trad((-6.4, 10.6, 0), 9.5, 2.3, bl, st, .046, 46000, 2); trad((14.6, 19.6, 0), 8.0, 2.1, bl, st, .05, 24000, 3); trad((3.9, 22.4, 0), 5.0, 1.7, bl, mb, .055, 9000, 4, 'apel'); trad((-8.0, 21.5, 0), 4.6, 1.6, bl, mb, .055, 8000, 5, 'apel')
    fs_ = blad_mat('#24401a', '#4f7331', .35, .6, .05)
    for i in range(46): g3 = random.Random(i); trad((-30 + i * 2.7 + g3.uniform(-1, 1), 37 + g3.uniform(0, 14), -.3), g3.uniform(8, 14), g3.uniform(3, 4.2), fs_, mb, .26, 5200, 20 + i, 'apel')
    for i in range(16): g3 = random.Random(70 + i); trad((-7.4 + i * 5.3 + g3.uniform(-.6, .6), 30.5 + g3.uniform(0, 2), -.3), g3.uniform(3, 4.6), g3.uniform(1.5, 2.1), bl, mb, .10, 5200, 90 + i, 'apel')
    skogsrand(-90, 170, 64, enkel('#22361c', .95), (11, 18), 420, 3, bas=2)
    # Tvättlina
    for x in (-5.4, -3.0): ror([(x + 1.2 - .0, 20.2, 0), (x + 1.2, 20.2, 1.9)], .03, sv, 10, 0)
    kamera((-3.1, -1.0, 1.58), (2.75, 10, 1.58), 27, (-1.0, 5.3, 1), 9)
    a = rendera('foto-bruksgatan'); efter(a, 'foto-bruksgatan', W, H, exp=1.0, vit=5, glans=.04, vinj=.30, korn=.011, skarpa=.3, vb=(1.06, 1, .92), kontrast=.07)
