"""Hyttan: den runda ugnen, golv, verktyg. Enhet: meter. Ugnen står i origo, verkstadssidan mot -y."""
from bas import *
R0 = .98; TOPP = 1.52
OPP = ((-33, 1.02), (31, 1.02))   # arbetsöppningar (grader från -y, höjd)

def tegelmat(farg1='#6f3423', farg2='#a55c3a', fog='#8d8173', sot=True):
    """Murverk i cylinderkoordinater (UV i meter)"""
    m = M('tegel'); uv = m.co('UV'); b = m.n('TexBrick', i={'Vector': uv, 'Color1': farg1, 'Color2': farg2, 'Mortar': fog, 'Scale': 1.0, 'Mortar Size': .009, 'Mortar Smooth': .25, 'Bias': -.1, 'Brick Width': .235, 'Row Height': .073}); o = m.co(); n = m.brus(o, 5, 7, .65); f = m.brus(o, 55, 4, .6)
    c = m.mix(m.ramp(n, (.35, 0.0), (.72, .75)), b.outputs[0], '#2c1d16', 'MULTIPLY') if sot else b.outputs[0]; c = m.mix(m.ramp(f, (.3, 0.0), (.8, .35)), c, '#c9a58a')
    h = m.math('ADD', m.math('MULTIPLY', b.outputs[1], -1.0), m.math('MULTIPLY', f, .5)); return m.ut(m.p(c, .82, normal=m.bump(h, .8, .006), spec=.25))
def cylmur(r, z0, z1, mat, hal=(), tjock=.24, seg=360, nz=90, a0=0, a1=2 * pi, smalna=0):
    """Cylindrisk mur med välvda öppningar. hal = [(vinkel, zmitt, halvbredd, halvhöjd)]"""
    vs = []; fs = []; uv = []; sl = abs(a1 - a0 - 2 * pi) < 1e-6; I = {}
    zs = np.linspace(z0, z1, nz + 1); As = np.linspace(a0, a1, seg + 1)
    def inne(a, z):
        for (ah, zh, bh, hh) in hal:
            d = ((a - ah + pi) % (2 * pi) - pi) * r
            if abs(d) < bh and zh - hh < z < zh + hh - bh * .85 * (1 - math.sqrt(max(0, 1 - (d / bh) ** 2))): return True
        return False
    for l in (0, 1):
        for j, z in enumerate(zs):
            for i, a in enumerate(As): rr = r - smalna * ((z - z0) / (z1 - z0)) ** 2 - l * tjock; I[l, i, j] = len(vs); vs.append((rr * math.cos(a), rr * math.sin(a), z)); uv.append((a * r, z))
    da = (a1 - a0) / seg; dz = (z1 - z0) / nz; hel = lambda i, j: 0 <= i % seg < seg and 0 <= j < nz and not inne(a0 + (i % seg + .5) * da, z0 + (j + .5) * dz)
    for j in range(nz):
        for i in range(seg):
            if not hel(i, j): continue
            fs.append((I[0, i, j], I[0, i + 1, j], I[0, i + 1, j + 1], I[0, i, j + 1])); fs.append((I[1, i, j + 1], I[1, i + 1, j + 1], I[1, i + 1, j], I[1, i, j]))
            for di, dj, p, q in ((1, 0, (i + 1, j), (i + 1, j + 1)), (-1, 0, (i, j + 1), (i, j)), (0, 1, (i + 1, j + 1), (i, j + 1)), (0, -1, (i, j), (i + 1, j))):
                if not hel(i + di, j + dj): fs.append((I[(0,) + p], I[(1,) + p], I[(1,) + q], I[(0,) + q]))
    o = obj(vs, fs, mat, mjuk=False); l = o.data.uv_layers.new()
    for k, lo in enumerate(o.data.loops): l.data[k].uv = uv[lo.vertex_index]
    return o
def jarn(r=.45): m = M('jarn'); c = m.co(); n = m.brus(c, 14, 6, .65); return m.ut(m.p(m.ramp(n, (.35, '#1b1918'), (.6, '#33291f'), (.75, '#5a3520')), m.math('ADD', r - .1, m.math('MULTIPLY', n, .3)), .75, normal=m.bump(n, .25, .004)))
def glodmat(styrka=60):
    """Ugnens inre: vitgult nertill, orange upptill"""
    m = M('glod'); z = m.n('SeparateXYZ', i={0: m.n('NewGeometry').outputs['Position']}).outputs[2]; n = m.brus(m.n('NewGeometry').outputs['Position'], 5, 4); t = m.math('ADD', m.math('MULTIPLY', m.math('SUBTRACT', z, .85), 1.7), m.math('MULTIPLY', m.math('SUBTRACT', n, .5), .5)); c = m.ramp(t, (0.0, '#ffb95c'), (.45, '#ff8526'), (1.0, '#ff470c')); return m.ut(m.n('Emission', i={'Color': c, 'Strength': styrka}).outputs[0])
def lera():
    m = M('lera'); c = m.co(); a = m.brus(c, 2.2, 7, .62); b = m.brus(c, 26, 5, .6); v = m.n('TexVoronoi', feature='DISTANCE_TO_EDGE', i={'Vector': m.mix(.12, c, m.n('TexNoise', i={'Vector': c, 'Scale': 3.0}).outputs[1]), 'Scale': 2.6}); s = m.ramp(v.outputs[0], (0, 0.0), (.012, 1.0))
    f = m.mix(m.ramp(a, (.32, 0.0), (.70, 1.0)), '#3a2a20', '#94765a'); f = m.mix(s, '#1a120d', f); return m.ut(m.p(f, .9, normal=m.bump(m.math('ADD', m.math('MULTIPLY', a, 1.5), m.math('ADD', b, m.math('MULTIPLY', s, .8))), .55, .012), spec=.2))
def ugn(styrka=60, luckor=(0, 0), sken=60):
    mur = tegelmat(); j = jarn(); hal = [(rad(-90 + a), z, .17, .185) for a, z in OPP]
    cylmur(R0 + .10, 0, .62, mur, nz=30, tjock=.3); svarv([(R0 - .05, .60), (R0 + .13, .60), (R0 + .14, .62), (R0 + .14, .66), (R0 + .13, .675), (R0 - .05, .675)], j, 180, 0)
    cylmur(R0, .64, TOPP, mur, hal, nz=72 if SNABB else 170, seg=360 if SNABB else 900)
    # Valv
    k = svarv([(R0 + .02, TOPP - .02), (R0 + .03, TOPP + .03), (R0 - .08, TOPP + .17), (.72, TOPP + .33), (.45, TOPP + .43), (.34, TOPP + .47), (.30, TOPP + .47), (.30, TOPP + .40), (R0 - .1, TOPP - .02)], lera(), 180, 5)
    for z in (.74, TOPP - .10): svarv([(R0 - .01, z), (R0 + .014, z), (R0 + .014, z + .06), (R0 - .01, z + .06)], j, 180, 0)
    # Rökhuv och rör
    svarv([(.62, TOPP + .62), (.63, TOPP + .62), (.30, TOPP + 1.15), (.22, TOPP + 1.3), (.22, 6), (.21, 6), (.21, TOPP + 1.3), (.29, TOPP + 1.14)], j, 64, 0)
    g = glodmat(styrka); q = svarv([(0, .80), (R0 - .27, .80), (R0 - .255, .84), (R0 - .255, 1.25), (R0 - .4, 1.42), (0, 1.46)], g, 64, 0); q.data.flip_normals()
    for (a, z), oppen in zip(OPP, luckor):
        w = rad(-90 + a); d = Vector((math.cos(w), math.sin(w), 0)); s = Vector((-d.y, d.x, 0)); R = Matrix((s, d, Vector((0, 0, 1)))).transposed().to_4x4()
        def satt(o, p, extra=None): o.matrix_world = Matrix.Translation(d * R0) @ R @ Matrix.Translation(p) @ (extra or Matrix.Identity(4)); return o
        # Valvbåge av eldfast sten, hylla, gaffelstöd
        bl = enkel('#c9a37c', .85)
        for i in range(9):
            t = pi * (i + .5) / 9; satt(lada(.068, .10, .085, mat=bl, fas=.006), (.215 * math.cos(t), .02, z + .035 + .200 * math.sin(t)), Matrix.Rotation(pi / 2 - t, 4, 'Y'))
        for e in (-1, 1):
            for i in range(2): satt(lada(.075, .10, .10, mat=bl, fas=.006), (.212 * e, .02, z - .135 + i * .105))
        satt(lada(.62, .20, .035, mat=j, fas=.004), (0, .10, z - .215)); satt(lada(.46, .13, .03, mat=bl, fas=.006), (0, .055, z - .185))
        for e in (-.24, .24): satt(ror([(e, .01, z - .45), (e, .17, z - .235)], .011, j, 8, 0), (0, 0, 0))
        l = ljus('AREA', d * (R0 - .10) + Vector((0, 0, z - .02)), d * (R0 + 1.6) + Vector((0, 0, .1)), sken, '#ff7a26', .26, .28, syns=False, spridning=150)
        # Lucka på skena, uppskjuten åt sidan
        satt(lada(.40, .035, .40, mat=j, fas=.006), (.47 if a > 0 else -.47, .035, z + .02)); satt(ror([(-.72, .06, z + .285), (.72, .06, z + .285)], .012, j, 8, 0), (0, 0, 0))
        satt(ror([((.47 if a > 0 else -.47) + e, .06, z + q) for e, q in ((-.06, -.02), (-.06, .05), (.06, .05), (.06, -.02))], .008, j, 8, 0), (0, .02, 0))
def pipa(p, q, glasbit=None, r=.0115):
    """Blåspipa från p till q med trähandtag"""
    p, q = Vector(p), Vector(q); st = M('stal'); n = st.brus(st.co(), 30, 4); sm = st.ut(st.p('#8d8a86', st.math('ADD', .18, st.math('MULTIPLY', n, .25)), 1)); ror([p, q], r, sm, 14, 0); ror([p.lerp(q, .10), p.lerp(q, .34)], r + .006, enkel('#5b3a20', .55), 14, 0); ror([p.lerp(q, .985), q], r + .005, sm, 14, 0); return sm
def golv_hytta():
    m = M('betong'); c = m.co(); a = m.brus(c, .9, 7, .62); b = m.brus(c, 9, 6, .65); s = m.n('TexVoronoi', feature='DISTANCE_TO_EDGE', i={'Vector': c, 'Scale': .55}); spr = m.ramp(s.outputs[0], (0, 0.0), (.006, 1.0)); f = m.mix(a, '#3a3632', '#716960'); f = m.mix(m.ramp(b, (.5, 0.0), (.75, .6)), f, '#211d1a'); f = m.mix(spr, '#14110f', f)
    return yta(-6, 6, -6, 5, 0, m.ut(m.p(f, m.ramp(a, (.35, .22), (.6, .5)), normal=m.bump(m.math('ADD', b, m.math('MULTIPLY', spr, .6)), .35, .006))))
def tegelvagg(y=3.4, b=12, h=5.2, x=0, rotz=0):
    m = tegelmat('#5e3a2c', '#7c5240', '#4b443c'); o = yta(-b / 2, b / 2, 0, h, 0, m); l = o.data.uv_layers.new()
    for i, lo in enumerate(o.data.loops): v = o.data.vertices[lo.vertex_index].co; l.data[i].uv = (v.x, v.y)
    o.matrix_world = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(rad(rotz), 4, 'Z') @ Matrix.Rotation(rad(90), 4, 'X'); return o
def hink(pos, vatten=True):
    z = enkel('#7b7f80', .4, .9); svarv([(0, .004), (.11, 0), (.112, .006), (.142, .27), (.148, .275), (.146, .28), (.138, .275), (.108, .012), (0, .012)], z, 64, 0).location = pos
    if vatten: v = svarv([(0, .235), (.137, .235)], enkel('#050608', .02, spec=.8), 48, 0); v.location = pos
    ror([Vector(pos) + Vector((.148 * math.cos(t), .06 - .11 * math.sin(t) * 1, .265 + .02 * math.sin(t))) for t in np.linspace(0, pi, 12)], .003, z, 8, 3)
def bank(pos, v=0):
    """Glasblåsarens bänk med två armar, sax och träklossar"""
    t = tra('#3a2416', '#6d4a2c', 2, 'x', .6); j = jarn(.35); L = []
    L.append(lada(1.0, .34, .05, (0, 0, .48), t, .008))
    for x in (-.44, .44): L += [lada(.06, .30, .48, (x, 0, .24), t, .006), lada(.05, 1.0, .05, (x, -.32, .70), t, .006), lada(.035, .98, .008, (x, -.32, .729), j, .002), lada(.05, .05, .22, (x, -.75, .60), t, .005), lada(.05, .05, .20, (x, -.02, .6), t, .005), lada(.05, .05, .58, (x, -.75, .29), t, .005)]
    L.append(lada(.36, .30, .03, (.72, .02, .50), t, .006)); L += [cyl(.045, .09, (.66, .05, .515), enkel('#2a1a10', .7)), cyl(.035, .07, (.78, .0, .515), enkel('#33200f', .7)), ror([(.60, -.10, .522), (.86, -.06, .525)], .006, j, 8, 0), ror([(.60, -.07, .522), (.86, -.10, .525)], .006, j, 8, 0)]
    T = Matrix.Translation(pos) @ Matrix.Rotation(rad(v), 4, 'Z')
    for o in L: bpy.context.view_layer.update(); o.matrix_world = T @ o.matrix_basis
