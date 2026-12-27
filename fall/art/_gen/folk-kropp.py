"""Människokroppar till personbilderna: laddar grundnät, former och tillbehör (CC0, MakeHuman) och blandar fram en person.
Data hämtas en gång och packas upp i FOLKDATA:
  npm pack ara3d-data@1.4.0        -> FOLKDATA/npm/x-ara3d-data-1.4.0/package/assets
  pip download --no-deps makehuman -> FOLKDATA/mhdl/mh/makehuman/data/targets.npz
De färdiga bilderna ligger inbäddade i fall/art/*.html, så bygget behöver inget av detta.
"""
import gzip, json, struct, os, functools
import numpy as np
DATA = os.environ.get('FOLKDATA', '/tmp/folkdata')
A = DATA + '/npm/x-ara3d-data-1.4.0/package/assets/'

@functools.lru_cache(None)
def pack(f):
    b = gzip.open(A + f).read(); n = struct.unpack('<I', b[4:8])[0]; j = json.loads(b[8:8 + n]); o = 8 + n
    r = {'meta': j['meta']}
    for a in j['arrays']: r[a['name']] = np.frombuffer(b, np.dtype(a['type'].replace('Array', '').lower()), a['length'], o + a['offset']).copy()
    return r

_npz = None
@functools.lru_cache(None)
def mal(namn):
    global _npz
    if _npz is None: _npz = np.load(DATA + '/mhdl/mh/makehuman/data/targets.npz')
    i = _npz[f'targets/{namn}.index.npy'].astype(int); v = _npz[f'targets/{namn}.vector.npy']
    return i, v.astype(np.float32) * (1e-3 if v.dtype.kind == 'i' else 1)

BAS = pack('base.pack')
def makro(kon, alder, muskel, vikt, ideal=.5):
    """kon 0 kvinna..1 man, alder 0 ung(25)..1 gammal(90), muskel och vikt -1..1"""
    ut = {}
    def tre(x, n): return [(f'max{n}', max(x, 0)), (f'average{n}', 1 - abs(x)), (f'min{n}', max(-x, 0))]
    for g, wg in (('male', kon), ('female', 1 - kon)):
        for a, wa in (('old', alder), ('young', 1 - alder)):
            ut[f'macrodetails/caucasian-{g}-{a}'] = wg * wa
            for m, wm in tre(muskel, 'muscle'):
                for v, wv in tre(vikt, 'weight'):
                    ut[f'macrodetails/universal-{g}-{a}-{m}-{v}'] = wg * wa * wm * wv
                    ut[f'macrodetails/proportions/{g}-{a}-{m}-{v}-' + ('ideal' if ideal > 0 else 'uncommon') + 'proportions'] = wg * wa * wm * wv * abs(ideal)
    return {k: v for k, v in ut.items() if v > 1e-4}

def grund(former):
    v = BAS['positions'].reshape(-1, 3).astype(np.float64).copy()
    for n, w in former.items():
        if n.startswith('@'): # båda sidorna: '@eyes/eye-bag-incr' -> l- och r-
            d, m = n[1:].split('/'); par = [f'{d}/{q}-{m}' for q in 'lr']
        else: par = [n]
        for p in par: i, d = mal(p); v[i] += d * w
    return v

def led(v, namn): return v[BAS['meta']['joints'][namn]].mean(0)
def vikter():
    n = len(BAS['wOff']) - 1; W = np.zeros((n, len(BAS['meta']['bones'])), np.float32)
    for k in range(n):
        for q in range(BAS['wOff'][k], BAS['wOff'][k + 1]): W[k, BAS['wBone'][q]] = BAS['wVal'][q]
    return W
_W = None; senaste = {}
def rot(axel, grader):
    a = np.asarray(axel, float); a /= np.linalg.norm(a); t = np.radians(grader); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K
def matriser(v, vridningar, bara=None):
    ben = BAS['meta']['bones']; T = {}; idx = {b['name']: b for b in ben}
    def glob(n):
        if n in T: return T[n]
        b = idx[n]; P = glob(b['parent']) if b.get('parent') else np.eye(4); h = led(v, b['head']); M = np.eye(4)
        for ax, g in vridningar.get(n, []): R = np.eye(4); R[:3, :3] = rot(ax, g); M = R @ M
        F = np.eye(4); F[:3, 3] = h; B = np.eye(4); B[:3, 3] = -h; T[n] = P @ F @ M @ B; return T[n]
    for b in (bara or [b['name'] for b in ben]): glob(b)
    return T
def posera(v, vridningar):
    """vridningar: {ben: [(axel, grader), ...]}, i världens axlar kring benets början. Barn följer med."""
    global _W
    if _W is None: _W = vikter()
    T = matriser(v, vridningar); G = np.stack([T[b['name']] for b in BAS['meta']['bones']]); senaste.clear(); senaste.update(T)
    S = np.einsum('nb,bij->nij', _W / np.maximum(_W.sum(1, keepdims=True), 1e-9), G)
    return np.einsum('nij,nj->ni', S, np.c_[v, np.ones(len(v))])[:, :3]
def arm_till(v, sida, handled, handflata=None, fingrar=None, bas=None, n=2600, fro=1, armbage=None):
    """Söker armvridningar så att handleden hamnar i punkten handled, med handflatan och fingrarna åt givet håll. sida 'L' eller 'R'."""
    s = 1 if sida == 'L' else -1; r = np.random.default_rng(fro); a = (.7 * s, -.7, 0); bas = bas or {}
    B = [f'finger3-1.{sida}', f'finger2-1.{sida}', f'finger5-1.{sida}', f'wrist.{sida}', f'lowerarm01.{sida}']; L = {b: np.r_[led(v, b + '____head'), 1] for b in B}
    def vr(x): return {**bas, f'shoulder01.{sida}': bas.get(f'shoulder01.{sida}', []) + [((0, 0, 1), -s * 8)], f'upperarm01.{sida}': [(a, s * x[0]), ((0, 0, 1), s * x[1]), ((-1, 0, 0), x[2]), ((0, 1, 0), s * x[3])], f'lowerarm01.{sida}': [((-.7, -.7 * s, 0), x[4])], f'lowerarm02.{sida}': [((.7 * s, -.62, .35), s * x[5])], f'wrist.{sida}': [((-.7, -.7 * s, 0), x[6]), ((0, .5, .87), s * x[7])]}
    gr = np.array([[-90, 100], [-50, 60], [-30, 110], [-40, 60], [-15, 115], [-150, 150], [-60, 60], [-35, 35]], float)
    def fel(x):
        T = matriser(v, vr(x), B); P = {b: (T[b] @ L[b])[:3] for b in B}; e = 9 * ((P[B[3]] - handled) ** 2).sum(); u = P[B[0]] - P[B[3]]; u /= np.linalg.norm(u); w = P[B[1]] - P[B[2]]; w /= np.linalg.norm(w); nn = np.cross(u, w) * s; nn = nn if True else -nn
        if handflata is not None: e += 2.2 * (1 - nn @ (np.array(handflata) / np.linalg.norm(handflata)))
        if fingrar is not None: e += 1.8 * (1 - u @ (np.array(fingrar) / np.linalg.norm(fingrar)))
        if armbage is not None: e += .8 * ((P[B[4]] - armbage) ** 2).sum()
        return e + 2e-5 * (x[5] ** 2 + x[6] ** 2 + 2 * x[7] ** 2 + .3 * x[1] ** 2)
    X = r.uniform(gr[:, 0], gr[:, 1], (300, 8)); X[:, 5:] *= .3; E = np.array([fel(x) for x in X]); basta = E.argsort()[:6]; ut = None
    for b in basta:
        x, e, st = X[b].copy(), E[b], 22.0
        for i in range(n // 6):
            y = np.clip(x + r.normal(0, st, 8) * (r.random(8) < .5), gr[:, 0], gr[:, 1]); q = fel(y)
            if q < e: x, e = y, q; st = min(st * 1.25, 30)
            else: st = max(st * .975, .5)
        if ut is None or e < ut[0]: ut = (e, x)
    print('arm', sida, 'fel', round(ut[0], 3), ut[1].round(0)); return vr(ut[1])

def fingrar(v, sida, krok=18, ihop=.8, tumme=0):
    """Böjer fingrarna lätt och för ihop dem"""
    n = np.cross(led(v, f'finger3-1.{sida}____head') - led(v, f'wrist.{sida}____head'), led(v, f'finger2-1.{sida}____head') - led(v, f'finger5-1.{sida}____head')); n /= np.linalg.norm(n); s = 1 if sida == 'L' else -1; p = {}
    r = lambda f: (lambda d: d / np.linalg.norm(d))(led(v, f'finger{f}-2.{sida}____head') - led(v, f'finger{f}-1.{sida}____head')); r3 = r(3)
    for f in (2, 3, 4, 5):
        d = r(f); g = np.degrees(np.arctan2(np.cross(d, r3) @ n, d @ r3)) * ihop; ax = np.cross(d, n * s); ax /= np.linalg.norm(ax)
        for l in (1, 2, 3): p[f'finger{f}-{l}.{sida}'] = ([(n, g)] if l == 1 else []) + [(ax, krok * (1 if l < 3 else .7))]
    if tumme: d = r(1); ax = np.cross(d, n * s); p[f'finger1-1.{sida}'] = [(ax / np.linalg.norm(ax), tumme)]
    return p

def fora(p, v):
    """Lägger ett tillbehör (hår, kläder, ögon) på kroppen v"""
    r = p['refs'].reshape(-1, 3); w = p['weights'].reshape(-1, 3); o = p['offsets'].reshape(-1, 3)
    s = np.array([abs(v[q[0], k] - v[q[1], k]) / q[2] if q else 1 for k, q in enumerate(p['meta'].get('scale') or [None] * 3)])
    return np.einsum('nk,nkj->nj', w, v[r]) + o * s
def ytor(p):
    """[(hörn...)], uv per hörn"""
    if 'faceSizes' in p: st = p['faceSizes'].astype(int)
    else: st = np.full(p['meta']['faceCount'], 4)
    return st, p['faceVerts'].astype(int), p['uvs'].reshape(-1, 2)[p['faceUVs'].astype(int)]
