"""Hår, skägg och mustasch som strån. Allt växer på det oposerade huvudet och vrids sedan med huvudet, så att håret är likadant i alla miner."""
import numpy as np, bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

norm = lambda a: a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-9)

class Huvud:
    """Yta och mått för ett huvud i vila. x åt personens vänster, y upp, z framåt."""
    def __init__(s, K, v):
        s.K = K; s.v = v; st, hv, _ = K.ytor(K.BAS); q = hv.reshape(-1, 4)
        yl = K.led(v, 'neck02____head')[1] - .1; q = q[(v[q][:, :, 1] > yl).all(1) & (np.abs(v[q][:, :, 0]) < 1.6).all(1)]
        s.tri = np.r_[q[:, [0, 1, 2]], q[:, [0, 2, 3]]]; s.oga = (K.led(v, 'eye.L____head') + K.led(v, 'eye.R____head')) / 2
        vn = np.zeros_like(v); f = np.cross(v[s.tri[:, 1]] - v[s.tri[:, 0]], v[s.tri[:, 2]] - v[s.tri[:, 0]])
        for k in range(3): np.add.at(vn, s.tri[:, k], f)
        s.vn = norm(vn); anv = np.unique(s.tri); s.topp = v[anv][:, 1].max(); s.hoj = s.topp - s.oga[1]; s.br = np.abs(v[anv][(v[anv][:, 1] > s.oga[1] + .3 * s.hoj)][:, 0]).max()
        zs = v[anv][(v[anv][:, 1] > s.oga[1])][:, 2]; s.zf, s.zb = zs.max(), zs.min(); s.zm = (s.zf + s.zb) / 2 - .05
        s.lapp = np.unique(np.r_[K.mal('mouth/mouth-lowerlip-volume-incr')[0], K.mal('mouth/mouth-upperlip-volume-incr')[0]])
        lp = v[s.lapp]; s.mun = np.array([0, (lp[:, 1].max() + lp[:, 1].min()) / 2, lp[:, 2].max()]); s.munb = np.abs(lp[:, 0]).max() * .8
        s.nas = v[np.unique(K.mal('nose/nose-base-down')[0])]; s.nasy = s.nas[:, 1].min()
        hk = v[np.unique(K.mal('chin/chin-prominent-incr')[0])]; s.hak_y = hk[np.abs(hk[:, 0]) < .15][:, 1].min()
        s.bvh = BVHTree.FromPolygons([tuple(p) for p in v], [tuple(map(int, t)) for t in s.tri], all_triangles=True)
    def narm(s, p):
        """Närmaste punkt på ytan och mjuk normal"""
        q = np.empty_like(p); n = np.empty_like(p); idx = np.empty(len(p), int)
        for i, a in enumerate(p):
            l, _, k, _ = s.bvh.find_nearest(Vector(a)); q[i] = l; idx[i] = k
        t = s.tri[idx]; a, b, c = (s.v[t[:, j]] for j in range(3)); v0, v1, v2 = b - a, c - a, q - a
        d00, d01, d11, d20, d21 = [(x * y).sum(1) for x, y in ((v0, v0), (v0, v1), (v1, v1), (v2, v0), (v2, v1))]; dn = np.maximum(d00 * d11 - d01 * d01, 1e-12)
        w1 = (d11 * d20 - d01 * d21) / dn; w2 = (d00 * d21 - d01 * d20) / dn; w0 = 1 - w1 - w2
        return q, norm(w0[:, None] * s.vn[t[:, 0]] + w1[:, None] * s.vn[t[:, 1]] + w2[:, None] * s.vn[t[:, 2]])
    def satt(s, n, tat, rng):
        """Slumpar n rötter där tat(p, n) i 0..1 är tätheten. Ger (triangel, barycentriska vikter)"""
        a = np.linalg.norm(np.cross(s.v[s.tri[:, 1]] - s.v[s.tri[:, 0]], s.v[s.tri[:, 2]] - s.v[s.tri[:, 0]]), axis=1); ut = []; m = 0
        for _ in range(80):
            t = rng.choice(len(a), n * 2, p=a / a.sum()); r = rng.random((n * 2, 2)); r1 = np.sqrt(r[:, 0]); w = np.c_[1 - r1, r1 * (1 - r[:, 1]), r1 * r[:, 1]]
            p = np.einsum('nk,nkj->nj', w, s.v[s.tri[t]]); nn = np.einsum('nk,nkj->nj', w, s.vn[s.tri[t]]); k = rng.random(n * 2) < tat(p, nn); ut.append((t[k], w[k])); m += k.sum()
            if m >= n: break
        if not m: raise ValueError('inga rötter i området')
        return np.concatenate([u[0] for u in ut])[:n], np.concatenate([u[1] for u in ut])[:n]
    def punkt(s, rot, v=None):
        v = s.v if v is None else v; return np.einsum('nk,nkj->nj', rot[1], v[s.tri[rot[0]]])
    # koordinater: fi = vinkel från framåt (0) till bakåt (180), h = höjd över ögonen i andel av pannan+hjässan
    def fi(s, p): return np.degrees(np.arctan2(np.abs(p[:, 0]) / s.br, (p[:, 2] - s.zm) / (s.zf - s.zm)))
    def h(s, p): return (p[:, 1] - s.oga[1]) / s.hoj

def brus3(p, k, rng_seed=0):
    """Mjukt pseudobrus, vektor per punkt"""
    r = np.random.default_rng(rng_seed); ut = np.zeros_like(p)
    for _ in range(5): w = r.normal(size=(3, 3)) * k; f = r.random(3) * 6.28; ut += np.sin(p @ w + f)
    return ut / 5

def vax(H, rot, falt, langd, vol=.1, steg=12, lyft=.6, tyngd=0, frizz=.02, klump=0, klumpar=300, stel=.55, rng=None, slut=None, vagor=0, vaglangd=.35, drag=.35):
    """falt(p, n) -> kamriktning. langd skalär eller fn(p). vol tjocklek eller fn(p)"""
    p = H.punkt(rot); _, n = H.narm(p); N = len(p); L = langd(p) if callable(langd) else np.full(N, langd); L = L * rng.uniform(.72, 1.08, N); V = vol(p) if callable(vol) else np.full(N, vol); lag = V * np.sqrt(rng.random(N))
    ds = (L / steg)[:, None]; P = [p - n * .02]; d = norm(n * lyft + falt(p, n)); x = p.copy()
    for i in range(steg):
        t = (i + 1) / steg; q, m = H.narm(x); f = falt(x, m); d = norm(d * stel + f * (1 - stel) + np.array([0, -1, 0]) * tyngd * t + brus3(x, 2.2) * frizz * 3)
        x = x + d * ds; q, m = H.narm(x); hh = ((x - q) * m).sum(1); mal = lag * min(1, t * 3.2) + .012; fel = mal - hh; x = x + m * np.where(fel > 0, fel, np.where(tyngd > 0, 0, fel * drag))[:, None]
        if slut is not None: x = slut(x, t, m, lag)
        P.append(x.copy())
    P = np.stack(P, 1); t = np.linspace(0, 1, steg + 1)[None, :, None]
    if klump:
        c = rng.choice(N, min(klumpar, N), replace=False); c0 = P[c, 0]; k = np.empty(N, int)
        for a in range(0, N, 2000): k[a:a + 2000] = ((P[a:a + 2000, None, 0] - c0[None]) ** 2).sum(-1).argmin(1)
        kl = klump * rng.uniform(.3, 1.1, N)[:, None, None]; P = P + (P[c[k]] - P) * kl * t ** 1.3
    if vagor: ph = brus3(P[:, 0], 1.4, 7)[:, :1] * 5 + rng.normal(0, .35, (N, 1)); s_ = np.cumsum(np.r_['1', np.zeros((N, 1)), np.linalg.norm(np.diff(P, axis=1), axis=2)], 1); P = P + (np.sin(s_ / vaglangd * 6.28 + ph)[..., None] * norm(brus3(P[:, 0], 1.1, 3))[:, None]) * vagor * t
    P = P + np.cumsum(rng.normal(0, frizz * .25, P.shape), 1) * t
    return P

def har_mat(farger, r=.32, rr=.35, ljus=1.0):
    """farger: [(andel, hex)...] slumpas per strå"""
    m = bpy.data.materials.new('har'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); o = t.nodes.new('ShaderNodeOutputMaterial'); b = t.nodes.new('ShaderNodeBsdfHairPrincipled'); b.parametrization = 'COLOR'
    i = t.nodes.new('ShaderNodeHairInfo'); c = t.nodes.new('ShaderNodeValToRGB'); e = c.color_ramp.elements
    while len(e) < len(farger): e.new(.5)
    li = lambda h: tuple((lambda x: x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4)(int(h[k:k + 2], 16) / 255) * ljus for k in (1, 3, 5))
    for q, (a, h) in zip(e, farger): q.position = a; q.color = (*li(h), 1)
    t.links.new(i.outputs['Random'], c.inputs[0]); t.links.new(c.outputs[0], b.inputs['Color']); b.inputs['Roughness'].default_value = r; b.inputs['Radial Roughness'].default_value = rr; b.inputs['Random Roughness'].default_value = .3; t.links.new(b.outputs[0], o.inputs[0]); return m

def har_obj(P, mat, r=.011, spets=.25, namn='har'):
    """P (strån, punkter, 3) i Blenders axlar"""
    N, k, _ = P.shape; c = bpy.data.hair_curves.new(namn); c.add_curves([k] * N); c.points.foreach_set('position', P.reshape(-1, 3).astype(np.float32).ravel())
    t = np.linspace(0, 1, k); rad = r * (1 - (1 - spets) * t ** 2.2); c.points.foreach_set('radius', np.tile(rad, N).astype(np.float32)); o = bpy.data.objects.new(namn, c); bpy.context.collection.objects.link(o); c.materials.append(mat); return o
