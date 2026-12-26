"""Utomhus: himmel, gräs, träd, trähus, brygga. Enhet: meter."""
from bas import *

def moln(az, el, skala=3.0, fro=1, o=6):
    """Fraktalt brus på en himmelskupol, projicerat på ett plan så att molnen drar ihop sig mot horisonten"""
    g = np.random.default_rng(fro); k = 1 / np.maximum(np.sin(np.maximum(el, .02)) + .10, .05); x = np.cos(el) * np.sin(az) * k * skala; y = np.cos(el) * np.cos(az) * k * skala; T = g.random((256, 256)); ut = np.zeros_like(x); a = .5
    for i in range(o):
        X, Y = x + 17.3 * i, y + 9.1 * i; xi, yi = np.floor(X).astype(int), np.floor(Y).astype(int); fx, fy = X - xi, Y - yi; fx = fx * fx * (3 - 2 * fx); fy = fy * fy * (3 - 2 * fy); t = lambda p, q: T[p % 256, q % 256]
        ut += a * ((t(xi, yi) * (1 - fx) + t(xi + 1, yi) * fx) * (1 - fy) + (t(xi, yi + 1) * (1 - fx) + t(xi + 1, yi + 1) * fx) * fy); x = x * 2.03; y = y * 2.03; a *= .5
    return ut
def sprid(proto, P, N, stl, fro=1):
    """Kopior av proto på små trianglar: P läge, N normal, stl skala. Slumpad vridning runt normalen"""
    g = np.random.default_rng(fro); P = np.asarray(P, float); N = np.asarray(N, float); N = N / np.linalg.norm(N, axis=1)[:, None]; stl = np.broadcast_to(stl, len(P))
    r = g.normal(size=P.shape); u = np.cross(N, r); u /= np.linalg.norm(u, axis=1)[:, None]; v = np.cross(N, u); s = (stl * math.sqrt(2) / math.sqrt(1.5 * math.sqrt(3)))[:, None]  # triangelns yta = skala²
    V = np.stack([P + (u * math.cos(t) + v * math.sin(t)) * s for t in (0, 2 * pi / 3, 4 * pi / 3)], 1).reshape(-1, 3); me = bpy.data.meshes.new('sprid'); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype(np.float32).ravel()); me.loops.add(len(V)); me.loops.foreach_set('vertex_index', np.arange(len(V), dtype=np.int32)); me.polygons.add(len(P)); me.polygons.foreach_set('loop_start', np.arange(0, len(V), 3, dtype=np.int32)); me.update(calc_edges=True)
    o = bpy.data.objects.new('sprid', me); bpy.context.collection.objects.link(o); o.instance_type = 'FACES'; o.use_instance_faces_scale = True; o.show_instancer_for_render = False
    proto.parent = o; return o
def blad_mat(c1, c2, trans=.45, r=.5, grov=.35):
    m = M('blad'); oi = m.n('ObjectInfo'); geo = m.n('NewGeometry').outputs['Position']; n = m.brus(geo, grov, 3); f = m.math('ADD', m.math('MULTIPLY', oi.outputs['Random'], .5), m.math('MULTIPLY', n, .5)); c = m.ramp(f, (.25, c1), (.75, c2)); p = m.n('BsdfPrincipled', i={'Base Color': c, 'Roughness': r, 'Specular IOR Level': .3}); t = m.n('BsdfTranslucent', i={'Color': m.mix(.35, c, '#b9c832')}); x = m.n('MixShader', i={0: trans}); m.satt(x.inputs[1], p.outputs[0]); m.satt(x.inputs[2], t.outputs[0]); return m.ut(x.outputs[0])
def tuva(n=46, h=(.03, .09), rad_=.06, mat=None, b=.0022, fro=1, lut=.5):
    g = np.random.default_rng(fro); vs = []; fs = []
    for _ in range(n):
        a = g.uniform(0, 6.28); r = rad_ * math.sqrt(g.random()); x, y = r * math.cos(a), r * math.sin(a); H = g.uniform(*h); t = g.uniform(0, 6.28); l = g.uniform(.05, lut) * H; dx, dy = math.cos(t) * l, math.sin(t) * l; w = (-math.sin(t) * b, math.cos(t) * b); i = len(vs)
        for q, z, k in ((0, 0, 1), (.25, .5, .9), (.62, .85, .6)): vs += [(x + dx * q - w[0] * k, y + dy * q - w[1] * k, H * z), (x + dx * q + w[0] * k, y + dy * q + w[1] * k, H * z)]
        vs.append((x + dx, y + dy, H * (1 - .1 * lut))); fs += [(i, i + 1, i + 3, i + 2), (i + 2, i + 3, i + 5, i + 4), (i + 4, i + 5, i + 6)]
    return obj(vs, fs, mat, namn='tuva')
def grasmatta(omr, n, protos, tathet=None, stl=(.8, 1.5), hojd=None, fro=2):
    """omr = (x0,x1,y0,y1); tathet(x,y) 0..1; punkterna tätnar mot kameran om n ges per protos"""
    g = np.random.default_rng(fro)
    for i, p in enumerate(protos):
        x = g.uniform(omr[0], omr[1], n); y = omr[2] + (omr[3] - omr[2]) * g.random(n) ** 1.9; k = np.ones(n, bool) if tathet is None else g.random(n) < tathet(x, y); x, y = x[k], y[k]; z = np.zeros_like(x) if hojd is None else hojd(x, y)
        N = np.c_[g.normal(0, .12, len(x)), g.normal(0, .12, len(x)), np.ones(len(x))]; sprid(p, np.c_[x, y, z], N, g.uniform(*stl, len(x)) * (1 + .5 * (y - omr[2]) / (omr[3] - omr[2])), fro + i)
def bjorkbark():
    m = M('bjork'); c = m.co(); a = m.brus(m.skala(c, (3, 3, 26)), 1, 4, .6); b = m.brus(m.skala(c, (2.5, 2.5, 1.6)), 1, 4); z = m.n('SeparateXYZ', i={0: c}).outputs[2]; f = m.mix(m.ramp(a, (.60, 0.0), (.66, 1.0)), '#d9d3c7', '#2b2724'); f = m.mix(m.ramp(b, (.60, 0.0), (.70, .8)), f, '#3b342d'); return m.ut(m.p(f, .8, normal=m.bump(a, .3, .01)))
def trad(pos, h=9, r=2.4, mat=None, stam=None, blad=.055, n=9000, fro=1, form='bjork', kvar=1.0):
    """Lövträd: stam, grenar, blad i klungor"""
    g = np.random.default_rng(fro); pos = np.array(pos, float); topp = np.array([g.normal(0, .3), g.normal(0, .3), h]); q = [(0, 0, -.1), (g.normal(0, .08), g.normal(0, .08), h * .3), (g.normal(0, .15), g.normal(0, .15), h * .62), tuple(topp)]; R = h * .016; ror([pos + np.array(x) for x in q], lambda t: R * (1 - .88 * t) + .01, stam, 14); K = []; kv = kurva(q, 20)
    for i in range(30 if form == 'bjork' else 24):
        t = g.uniform(.26, .97); b = kv[int(t * (len(kv) - 1))]; a = g.uniform(0, 6.28); l = r * (1.05 - .75 * abs(t - .42) / .58) * g.uniform(.7, 1.1); up = g.uniform(.15, .7) * l; e = b + np.array([math.cos(a) * l, math.sin(a) * l, up - (.45 * l if form == 'bjork' else 0)]); m_ = b + np.array([math.cos(a) * l * .55, math.sin(a) * l * .55, up * .85]); ror([pos + b, pos + m_, pos + e], lambda u: R * (.17 if form == 'bjork' else .28) * (1 - .85 * u) + .003, stam, 6)
        for s in np.linspace(.35, 1, 5): K.append((b * (1 - s) ** 2 + 2 * m_ * s * (1 - s) + e * s * s, l * .30 + .16))
    K.append((topp, r * .25)); C = np.array([k[0] for k in K]); S = np.array([k[1] for k in K]); i = g.integers(len(K), size=n); d = g.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; P = C[i] + d * (S[i] * g.random(n) ** .5)[:, None] * (np.array([1, 1, 1.25]) if form == 'bjork' else 1)
    if form == 'bjork': P[:, 2] -= g.exponential(.22, n) * r * .5
    v = [(0, 0, 0), (.32, .3, .02), (.36, .55, .03), (0, 1, 0), (-.36, .55, .03), (-.32, .3, .02)]; b = obj([(x * blad, y * blad * 1.2, z * blad) for x, y, z in v], [(0, 1, 2, 3), (0, 3, 4, 5)], mat, namn='blad'); N = d + g.normal(size=(n, 3)) * .8 + [0, 0, .5]; sprid(b, P + pos, N, g.uniform(.7, 1.3, n) * kvar, fro)
def gransiluett(h, fro):
    """Granens kontur som tunn polygon i xz-planet"""
    g = np.random.default_rng(fro); n = int(12 + h * 1.6); L = []; Rr = []; b = h * g.uniform(.17, .29)
    for i in range(n):
        t = i / n; w = b * (1 - t) ** .85; L += [(-w * g.uniform(.75, 1.15), h * (t + .02 - .02 * g.random())), (-w * .52, h * (t + .75 / n))]; Rr += [(w * g.uniform(.75, 1.15), h * (t + .02 - .02 * g.random())), (w * .52, h * (t + .75 / n))]
    return L, (0, h * 1.03), Rr
def skogsrand(x0, x1, y, mat, h=(9, 17), n=200, fro=1, z=lambda x: 0, bas=5):
    g = np.random.default_rng(fro); vs = []; fs = []
    for i in range(n):
        x = g.uniform(x0, x1); H = g.uniform(*h) * (1 + .15 * math.sin(x * .05 + fro)); yy = y + g.uniform(-4, 4); L, t, Rr = gransiluett(H, int(g.integers(1e6))); zz = z(x)
        for a, b in zip(range(len(L) - 1), range(1, len(L))): k = len(vs); vs += [(x + L[a][0], yy, zz + L[a][1]), (x + Rr[a][0], yy, zz + Rr[a][1]), (x + Rr[b][0], yy, zz + Rr[b][1]), (x + L[b][0], yy, zz + L[b][1])]; fs.append((k, k + 1, k + 2, k + 3))
        k = len(vs); vs += [(x + L[-1][0], yy, zz + L[-1][1]), (x + Rr[-1][0], yy, zz + Rr[-1][1]), (x, yy, zz + t[1])]; fs.append((k, k + 1, k + 2)); k = len(vs); vs += [(x - .2, yy, zz - bas), (x + .2, yy, zz - bas), (x + .2, yy, zz + 1), (x - .2, yy, zz + 1)]; fs.append((k, k + 1, k + 2, k + 3))
    return obj(vs, fs, mat, mjuk=False, namn='skog')
