"""Kristallsalen: rum, podium, hyllor, jubileumsskål och skärvor. Enhet: meter."""
from bas import *
from scipy.spatial import Voronoi, ConvexHull

# ---------- Jubileumsskålen, 62 cm ----------
YT = kurva([(0, 0), (.095, 0), (.118, .004), (.124, .016), (.122, .034), (.128, .05), (.165, .078), (.222, .125), (.268, .182), (.296, .240), (.308, .290), (.310, .312)], 24)
IN = kurva([(0, .046), (.06, .047), (.100, .054), (.150, .084), (.210, .134), (.257, .190), (.285, .246), (.297, .292), (.3005, .312)], 24)
def _utefter(q):
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; d /= d[-1]; return lambda t: np.array([np.interp(t, d, q[:, 0]), np.interp(t, d, q[:, 1])])
yt_, in_ = _utefter(YT), _utefter(IN)
RIB = 28
def vag(a, z):
    """Vridna, mjuka räfflor i utsidan och en lätt våg i kanten"""
    return .0046 * math.cos(RIB * a + 34 * z) * float(ss(.045, .10, z)) * float(1 - .75 * ss(.20, .31, z))
def kant(a, z): return .010 * float(ss(.2, .312, z)) * math.sin(5 * a + .6)
def ute(a, r, z): rr = r + vag(a, z); return (rr * math.cos(a), rr * math.sin(a), z + kant(a, z))
def inne(a, r, z): return (r * math.cos(a), r * math.sin(a), z + kant(a, z))
def skalen(mat, seg=560):
    a_ = YT[::2]; b_ = IN[::-1][::2]; rund = [(.3095, .3165), (.306, .3185), (.3025, .3165)]
    q = [(r, z, 1) for r, z in a_] + [(r, z, 0) for r, z in rund] + [(r, z, 0) for r, z in b_]; q[-1] = (0, IN[0][1], 0); q[0] = (0, 0, 1)
    vs = []; fs = []; rg = []
    for r, z, u in q:
        if r < 1e-6: rg.append([len(vs)] * seg); vs.append((0, 0, z)); continue
        rg.append(list(range(len(vs), len(vs) + seg))); vs += [(ute if u else inne)(2 * pi * i / seg, r, z) for i in range(seg)]
    for A, B in zip(rg, rg[1:]):
        for i in range(seg):
            j = (i + 1) % seg; f = [A[i], A[j], B[j], B[i]]; f = [x for k, x in enumerate(f) if x not in f[:k]]; fs.append(f)
    return ratt(obj(vs, fs, mat, namn='skal'))

def _bit(poly, mat, ty0=.26):
    """En skärva: konvex cell i (vinkel, längd) -> böjd bit av skålens vägg"""
    P = np.array(poly); c = P.mean(0); L = []
    for a, b in zip(P, np.roll(P, -1, 0)):
        k = max(1, int(np.hypot((b[0] - a[0]) * .22, (b[1] - a[1]) * .45) / .012)); L += [a + (b - a) * i / k for i in range(k)]
    L = np.array(L); n = len(L); L = L + np.random.normal(0, 1, L.shape) * [.004, .002]; L[:, 1] = np.clip(L[:, 1], ty0, 1)
    R = max(2, int(np.hypot(*((P - c) * [.22, .45]).T).max() / .012)); vs = []; fs = []
    def lager(ute_):
        s = len(vs); vs.append(c)
        for r in range(1, R + 1): vs.extend(c + (L - c) * r / R)
        for i in range(n): fs.append((s, s + 1 + i, s + 1 + (i + 1) % n))
        for r in range(1, R):
            for i in range(n): a = s + 1 + (r - 1) * n + i; b = s + 1 + (r - 1) * n + (i + 1) % n; fs.append((a, a + n, b + n, b))
        return s + 1 + (R - 1) * n
    e1 = lager(1); m1 = len(vs); e2 = lager(0)
    for i in range(n): j = (i + 1) % n; fs.append((e1 + i, e1 + j, e2 + j, e2 + i))
    Q = []
    for k, (a, t) in enumerate(vs):
        r, z = (yt_ if k < m1 else in_)(t); Q.append((ute if k < m1 else inne)(a, r, z))
    Q = np.array(Q); m = Q.mean(0); o = obj(Q - m, fs, mat, namn='bit'); ratt(o); b_ = bmesh.new(); b_.from_mesh(o.data)
    if b_.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(b_, faces=b_.faces); b_.to_mesh(o.data)
    b_.free(); o.data.set_sharp_from_angle(angle=rad(38)); return o
def bitar(mat, n=120, fro=3, ty0=.27):
    np.random.seed(fro); g = np.random; t = 1 - (1 - ty0) * g.random(n) ** 1.0; a = g.random(n) * 2 * pi
    kl = g.random(n) < .35; a[kl] = (g.normal(1.0, .5, kl.sum())) % (2 * pi); pts = np.c_[a, t * 2.05]; alla = np.vstack([pts, pts + [2 * pi, 0], pts - [2 * pi, 0], np.c_[a, 2 * ty0 * 2.05 - t * 2.05], np.c_[a, 2 * 2.05 - t * 2.05]]); v = Voronoi(alla); ut = []
    for i in range(n):
        p = v.vertices[v.regions[v.point_region[i]]] / [1, 2.05]; h = ConvexHull(p); p = p[h.vertices]; p[:, 1] = np.clip(p[:, 1], ty0, 1); ut.append(_bit(p, mat, ty0))
    return ut
def lagg_ner(o, x, y, z=0, vrid=None, uppat=None, luta=0):
    """Vila på det konvexa höljets stabilaste sida"""
    Q = np.array([v.co[:] for v in o.data.vertices]); h = ConvexHull(Q[::max(1, len(Q) // 900)]); c = Q.mean(0); d = -(h.equations[:, :3] @ c + h.equations[:, 3]); i = int(np.argmin(d))
    if uppat: k = h.equations[:, :3] @ h.equations[i, :3] < -.3; i = int(np.flatnonzero(k)[np.argmin(d[k])]) if k.any() else i
    q = Vector(h.equations[i, :3]).rotation_difference(Vector((0, 0, -1))).to_matrix(); V = Q @ np.array(q).T; r = Matrix.Rotation(random.uniform(0, 6.28) if vrid is None else vrid, 3, 'Z') @ q
    o.rotation_euler = r.to_euler(); o.location = (x, y, z - V[:, 2].min() + .0004); return o
def smul(mat, n=14, fro=5):
    g = np.random.default_rng(fro); ut = []
    for _ in range(n):
        p = g.normal(size=(8, 3)); p /= np.linalg.norm(p, axis=1)[:, None]; p *= [1, g.uniform(.35, .9), g.uniform(.25, .6)]; h = ConvexHull(p); o = obj(p, h.simplices, mat, mjuk=False, namn='smul'); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); o.location = (0, 0, -50); ut.append(o)
    return ut
def bottenplatta(mat, fro=11):
    """Skålens botten: hel platta med taggig brottkant"""
    g = np.random.default_rng(fro); K = 46; hj = np.sort(g.random(K)) * 2 * pi; hv = g.uniform(.205, .262, K); hv[g.random(K) < .22] += .05; hv[g.random(K) < .1] += .05; seg = 460; T = lambda a: float(np.interp(a, np.r_[hj - 2 * pi, hj, hj + 2 * pi], np.r_[hv, hv, hv]))
    vs = []; fs = []; N = 26
    for lag in (0, 1):
        for i in range(N + 1):
            for j in range(seg): a = 2 * pi * j / seg; t = T(a) * (i / N); r, z = (in_ if lag else yt_)(t); r = max(r, 1e-5 * (1 + i)); vs.append((inne if lag else ute)(a, r, z))
    I = lambda l, i, j: l * (N + 1) * seg + i * seg + j % seg
    for l in (0, 1):
        for i in range(N):
            for j in range(seg): fs.append((I(l, i, j), I(l, i, j + 1), I(l, i + 1, j + 1), I(l, i + 1, j)))
    for j in range(seg): fs.append((I(0, N, j), I(0, N, j + 1), I(1, N, j + 1), I(1, N, j)))
    o = obj(vs, fs, mat, namn='botten'); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b, verts=b.verts, dist=2e-4); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); o.data.set_sharp_from_angle(angle=rad(38)); return o

# ---------- Rum ----------
def golv(x0=-5, x1=5, y0=-5, y1=5, b=.19, farg=('#3a2a1d', '#7a5b3d'), r=.42):
    m = tra(*farg, skala=1.6, langs='y', r=r, slit=.45, bump=.3); g = random.Random(4); x = x0
    # Slitage: matta fläckar och repor ovanpå ådringen
    t = m.node_tree; p = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); q = M.__new__(M); q.m = m; q.t = t; q._co = None; geo = q.n('NewGeometry').outputs['Position']
    fl = q.ramp(q.brus(geo, 2.6, 6, .65), (.42, .0), (.66, 1.0)); rep = q.ramp(q.brus(q.skala(geo, (60, 5, 1), (0, 0, .5)), 1, 2, .7), (.60, 0.0), (.66, 1.0)); damm = q.math('MULTIPLY', q.math('ADD', q.math('MULTIPLY', fl, .22), q.math('MULTIPLY', rep, .10)), 1.0)
    f0 = p.inputs['Base Color'].links[0].from_socket; q.satt(p.inputs['Base Color'], q.mix(damm, f0, '#8c8175')); r0 = p.inputs['Roughness'].links[0].from_socket; q.satt(p.inputs['Roughness'], q.math('ADD', r0, q.math('MULTIPLY', fl, .22)))
    while x < x1:
        w = b * g.uniform(.85, 1.2); y = y0 - g.uniform(0, 2)
        while y < y1: L = g.uniform(2.6, 4.4); lada(w - .004, L - .003, .03, (x + w / 2, y + L / 2, -.015 + g.uniform(-.0006, .0006)), m, .0025); y += L
        x += w
    yta(x0, x1, y0, y1, -.02, enkel('#0a0806', .9))
def puts(farg='#cfc8ba', r=.9):
    m = M('puts'); c = m.co(); a = m.brus(c, 1.3, 6, .6); b = m.brus(c, 22, 4, .6); f = m.mix(m.ramp(a, (.35, 0.0), (.7, 1.0)), tuple(x * .78 for x in lin(farg)), farg); return m.ut(m.p(f, r, normal=m.bump(m.math('ADD', m.math('MULTIPLY', a, 2.5), b), .5, .012), spec=.2))
def podium(h=.95, b=.52, farg='#6d6a66'):
    m = M('podium'); c = m.co(); a = m.brus(c, 5, 5); d = m.brus(c, 60, 3); g = m.mix(m.ramp(a, (.3, 0.0), (.75, 1.0)), tuple(x * .82 for x in lin(farg)), farg); mt = m.ut(m.p(g, m.math('ADD', .38, m.math('MULTIPLY', a, .2)), normal=m.bump(d, .12, .002)))
    lada(b, b, h - .06, (0, 0, (h - .06) / 2 + .03), mt, .004); lada(b - .06, b - .06, .06, (0, 0, .03), enkel('#1a1918', .6), .002); lada(b + .03, b + .03, .03, (0, 0, h - .015), mt, .005); return h

# ---------- Samlingen ----------
def _g(f, d=260, **k): return glas(f, d * .42, skugga=.75, **k)
def _ihalig(prof, t=.004):
    """Ytterprofil (r,z) nedifrån och upp -> glas med vägg t och tjockare botten"""
    q = kurva(prof, 10); zb = prof[0][1] + t * 1.6; k = int(np.argmax(q[:, 1] > zb)); prof = [tuple(map(float, x)) for x in prof]; bas = (float(q[k, 0]), zb + t * .6 + 1e-5)
    prof = [x for x in prof if x[1] < bas[1] - .003] + [bas] + [x for x in prof if x[1] > bas[1] + .003]
    p = [(0, prof[0][1])] + list(prof); i = [(max(.0015, r - t), z) for r, z in prof[::-1] if z >= bas[1] - 1e-6]; i = [(i[0][0], i[0][1] - .0004)] + i[1:]; return p + i + [(0, i[-1][1] - .001)]
def _klot(delar, mat, upplosning=.006):
    mb = bpy.data.metaballs.new('mb'); mb.resolution = mb.render_resolution = upplosning; o = bpy.data.objects.new('mb', mb); bpy.context.collection.objects.link(o)
    for x, y, z, r, *s in delar:
        e = mb.elements.new(type='ELLIPSOID' if s else 'BALL'); e.co = (x, y, z); e.radius = r * 1.55
        if s: e.size_x, e.size_y, e.size_z = s
    bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); me.materials.clear(); me.materials.append(mat); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); q = bpy.data.objects.new('klot', me); bpy.context.collection.objects.link(q); return q
def _pa(os_, x, y, z, v=0):
    R = Matrix.Translation((x, y, z + .0008)) @ Matrix.Rotation(rad(v), 4, 'Z')
    for o in os_: bpy.context.view_layer.update(); o.matrix_world = R @ o.matrix_basis
def _karaff(h, mat, k=1.0, propp=False):
    q = [(.055, 0), (.066, .01), (.068, .07), (.060, .12), (.030, .165), (.020, .19), (.019, .23), (.024, .265), (.031, .28)]; s = h / .28; o = [svarv(_ihalig([(r * s * k, z * s) for r, z in q]), mat, 48, 5, (lambda x, y, z, a: (x * (1 + .02 * math.cos(16 * a)), y * (1 + .02 * math.cos(16 * a)), z)))]
    if propp: o.append(lagg(svarv([(0, -.02), (.012, -.02), (.014, 0), (.011, .006), (.022, .022), (.018, .04), (0, .046)], mat, 24, 5), (0, 0, h)))
    return o
def _fat(r, mat):
    """Fat uppställt på en liten metallfot"""
    o = svarv([(0, 0), (r * .4, 0), (r * .8, r * .10), (r, r * .2), (r * .99, r * .225), (r * .78, r * .135), (r * .4, r * .04), (0, r * .035)], mat, 80, 5); lagg(o, (0, .03, r * .99 + .012), (78, 0, 0)); j = enkel('#1c1b1a', .5, .8)
    return [o, ror([(-.07, -.05, .035), (-.07, -.03, .006), (-.07, .07, .006), (-.07, .10, .15)], .004, j, 8), ror([(.07, -.05, .035), (.07, -.03, .006), (.07, .07, .006), (.07, .10, .15)], .004, j, 8)]
def _vas(prof, mat, t=.005, form=None): return [svarv(_ihalig(prof, t), mat, 64, 6, form)]
def samling():
    klar = _g('#d5ebe0', 9); opal = enkel('#e9e8e2', .12, spec=.6, **{'Subsurface Weight': .3, 'Subsurface Radius': (.02, .02, .02)}); ruta = lambda x, y, z, a: (x * (1 + .012 * math.cos(12 * a + 60 * z) * math.cos(12 * a - 60 * z)), y * (1 + .012 * math.cos(12 * a + 60 * z) * math.cos(12 * a - 60 * z)), z)
    def snaps():
        g = _g('#3f9a55', 300); o = [lagg(svarv(_ihalig([(.016, 0), (.018, .003), (.017, .02), (.021, .045), (.024, .06)], .003), g, 24, 4), (x * .056, y * .056, .012)) for x in (-1, 0, 1) for y in (-.5, .5)]; return o + [lada(.2, .135, .011, (0, 0, .0055), enkel('#9a948a', .25, .9), .004)]
    def tupp():
        return [_klot([(0, 0, .055, .038, 1.2, .7, 1), (.04, 0, .085, .022), (.055, 0, .115, .016), (.078, 0, .112, .007), (.05, 0, .135, .008), (.06, 0, .137, .007), (-.045, 0, .09, .02), (-.065, 0, .115, .018), (-.075, 0, .085, .014), (0, 0, .012, .03, 1, .8, .35), (0, 0, .025, .015)], klar)]
    def bjorn():
        return [_klot([(0, 0, .055, .040, 1.5, .8, .9), (.055, 0, .062, .026), (.078, 0, .058, .014), (-.04, 0, .058, .034), (.035, .018, .02, .015), (.035, -.018, .02, .015), (-.045, .018, .02, .016), (-.045, -.018, .02, .016), (.052, .014, .083, .006), (.052, -.014, .083, .006)], klar)]
    def ugglor():
        g = _g('#a8661c', 200); o = [_klot([(0, 0, .032, .028, .9, .8, 1.2), (0, 0, .068, .021), (.011, 0, .088, .006), (-.011, 0, .088, .006)], g) for _ in (0, 1)]; lagg(o[0], (-.035, 0, 0), (0, 0, 8)); lagg(o[1], (.035, .01, 0), (0, 0, -12)); return o
    def vass():
        g = _g('#3c8a4c', 160); r = random.Random(3); return [ror([(r.uniform(-.03, .03), r.uniform(-.02, .02), .02), (r.uniform(-.05, .05), r.uniform(-.03, .03), .22), (r.uniform(-.11, .11), r.uniform(-.05, .05), r.uniform(.36, .52))], (lambda t: .011 * (1 - t) + .003), g, 10) for _ in range(9)] + [cyl(.06, .03, (0, 0, 0), g)]
    def stake_(): return [svarv([(0, 0), (.05, 0), (.055, .01), (.02, .022), (.015, .04), (.032, .055), (.015, .07), (.014, .09), (.032, .105), (.014, .12), (.014, .14), (.032, .155), (.014, .17), (.016, .195), (.028, .21), (.028, .238), (.012, .24), (.012, .215), (0, .213)], klar, 48, 5)]
    def apple(): return [svarv([(0, .004), (.015, 0), (.032, .012), (.04, .036), (.034, .062), (.016, .070), (0, .062)], _g('#a3151a', 120), 48, 6), ror([(0, 0, .06), (.003, 0, .072), (.008, 0, .08)], .002, _g('#a3151a', 120), 8)]
    return {
        'A': [lambda: _karaff(.28, klar), snaps, lambda: [svarv([(0, 0), (.05, 0), (.052, .006), (.014, .02), (.011, .05), (.02, .075), (.07, .1), (.105, .15), (.11, .19), (.105, .19), (.098, .15), (.06, .108), (0, .092)], klar, 64, 5)], lambda: _vas([(.045, 0), (.05, .008), (.052, .03), (.075, .1), (.078, .14), (.05, .185), (.046, .2), (.06, .22)], _g('#c00a1c', 520), .005, ruta), lambda: [svarv([(0, 0), (.075, 0), (.08, .015), (.045, .04), (.03, .08), (.045, .13), (.06, .18), (.045, .24), (.022, .275), (.022, .31), (0, .31)], opal, 64, 6)], tupp],
        'B': [lambda: _fat(.17, _g('#e59a1c', 420)), lambda: _vas([(.04, 0), (.05, .008), (.07, .06), (.068, .11), (.04, .15), (.036, .165), (.046, .18)], _g('#16c0c6', 420)), lambda: [lada(.12, .09, .055, (0, 0, .0275), enkel('#0a0a0b', .06, spec=.7), .008), lada(.124, .094, .02, (0, 0, .067), enkel('#0a0a0b', .06, spec=.7), .008), svarv([(0, .075), (.008, .077), (.012, .088), (0, .098)], enkel('#0a0a0b', .06), 24, 4)], lambda: _karaff(.12, _g('#e08a9a', 170), 1.25, True), lambda: _vas([(.028, .004), (.05, .024), (.065, .065), (.056, .1), (.03, .124), (.010, .130)], _g('#4fa868', 330), .004), stake_],
        'C': [apple, lambda: _vas([(.05, 0), (.058, .01), (.062, .08), (.07, .2), (.06, .3), (.036, .36), (.034, .375), (.046, .40)], _g('#4a4643', 170), .006), lambda: [svarv([(0, 0), (.04, 0), (.045, .012), (.09, .035), (.125, .075), (.13, .095), (.126, .095), (.118, .075), (.08, .04), (0, .022)], opal, 64, 5), lagg(svarv([(.1262, .094), (.1312, .092), (.1318, .099), (.1265, .1)], enkel('#2f7d46', .1), 64, 0))], bjorn, lambda: _vas([(.04, 0), (.044, .008), (.046, .1), (.062, .14), (.062, .17), (.04, .2), (.038, .24), (.056, .27)], _g('#e06412', 260))],
        'D': [ugglor, lambda: _vas([(.035, 0), (.037, .004), (.006, .012), (.006, .07), (.02, .085), (.034, .11), (.036, .17)], klar, .002) + [svarv([(.0345, .165), (.0366, .165), (.0368, .1705), (.0345, .1705)], enkel('#c89a3a', .2, 1), 48, 0)], lambda: _fat(.19, _g('#5a2a86', 130)), vass, lambda: [svarv([(0, 0), (.04, 0), (.05, .01), (.085, .045), (.105, .10), (.101, .1), (.078, .05), (0, .028)], klar, 64, 5)]]}
def hylla(namn, S, x0, L, y, z, mat, jarn):
    lada(L, .26, .036, (x0 + L / 2, y - .13, z - .018), mat, .004); n = len(S[namn]); r = random.Random(namn)
    for x in (x0 + .25, x0 + L / 2, x0 + L - .25): lada(.03, .24, .006, (x, y - .12, z - .039), jarn, .001); lada(.03, .006, .2, (x, y - .004, z - .14), jarn, .001); ror([(x, y - .22, z - .04), (x, y - .01, z - .22)], .006, jarn, 8, 0)
    for i, f in enumerate(S[namn]): X = x0 + L * (i + .5) / n + r.uniform(-.02, .02); _pa(f(), X, y - .135 + r.uniform(-.015, .015), z, r.uniform(-8, 8)); lada(.06, .0015, .03, (X + r.uniform(-.01, .01), y - .258, z + .0155), enkel('#e8e2d0', .8), 0, (-18, 0, 0))
