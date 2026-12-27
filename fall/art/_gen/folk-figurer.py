"""De sju ansiktena och deras fyra miner."""
import importlib.util, os
HAR = os.path.dirname(os.path.abspath(__file__))
def las(n):
    s = importlib.util.spec_from_file_location(n.replace('-', '_'), os.path.join(HAR, n + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
P = las('folk-personer'); fs, H, K, bas, bpy, np, M, b3 = P.fs, P.H, P.K, P.bas, P.bpy, P.np, P.M, P.b3
E_ = 'expression/units/caucasian/'
def sym(n, w, v=None): # vänster/höger, w höger, v vänster
    a, b = n.split('*'); return {E_ + a + 'left' + b: w if v is None else v, E_ + a + 'right' + b: w}
def slå(*d):
    u = {}
    for x in d:
        for k, w in x.items(): u[k] = u.get(k, 0) + w
    return u

VIT = [(0, '#a9a8a4'), (.4, '#d6d4ce'), (.8, '#efeee9'), (1, '#8d8b87')]
GRA = [(0, '#5a5a5a'), (.35, '#8f8e8c'), (.7, '#bdbbb7'), (1, '#e2e0dc')]
ROD = [(0, '#5a2a19'), (.4, '#8c4527'), (.75, '#a9623c'), (1, '#c4a184')]
SVART = [(0, '#0b0909'), (.6, '#17120f'), (1, '#2a211b')]
MORK = [(0, '#130d0a'), (.5, '#241811'), (.9, '#3a281c'), (1, '#8a8178')]

# ---------- Hår ----------
def har_goran(h, rng, farg=VIT, n=15000, faste='goran'):
    rot = h.satt(n, P.skalp(h, P.FASTE[faste], .07), rng); return [(H.vax(h, rot, P.f_bak(h, .06, .55), lambda p: np.interp(h.fi(p), [0, 55, 75, 95, 180], [1.5, 1.3, .6, .6, .8]) * np.where(h.fi(p) < 97, np.interp(h.h(p), [-.05, .4], [.12, 1]), np.where(h.fi(p) < 150, np.interp(h.h(p), [0, .45], [.35, 1]), .6)), lambda p: .07 + .15 * P.ss(80, 20, h.fi(p)), 14, .8, 0, .014, .4, 260, .5, rng, vagor=.015, vaglangd=.6), farg, .0085)]
def har_harriet(h, rng, farg=GRA, n=15000):
    rot = h.satt(n, P.skalp(h, [(0, .60), (30, .58), (48, .46), (62, .18), (74, -.05), (84, -.18), (93, .12), (108, .02), (125, -.35), (150, -.75), (180, -.95)], .06), rng); mitt = [.25, h.topp + .1, h.zm - .5]
    vi, si = P.f_virvel(h, mitt, .55, .25), P.f_bena(h, -.42, .30, .5)
    def falt(p, n): w = (P.ss(.30, .75, h.h(p)) * P.ss(115, 70, h.fi(p)))[:, None]; d = vi(p, n) * (1 - w) + si(p, n) * w; return d / np.linalg.norm(d, axis=1, keepdims=True)
    return [(H.vax(h, rot, falt, lambda p: np.interp(h.h(p), [-.3, .3, .55, .75, 1.1], [.16, .24, .34, .55, .70]), lambda p: .05 + .16 * P.ss(.3, .9, h.h(p)), 10, .8, .05, .05, .55, 340, .65, rng, vagor=.02, vaglangd=.5), farg, .0090)]
def har_sixten(h, rng, farg=GRA, n=15000):
    rot = h.satt(n, P.skalp(h, [(0, .84), (20, .90), (38, .98), (50, .72), (62, .34), (74, -.08), (84, -.3), (93, .12), (108, .02), (125, -.35), (150, -.8), (180, -1.0)], .09), rng); mitt = [-.2, h.topp + .1, h.zm - .5]
    ut = [(H.vax(h, rot, P.f_virvel(h, mitt, -.4, .5), lambda p: np.interp(h.h(p), [-.3, .2, .6, 1.1], [.35, .42, .5, .8]), lambda p: .08 + .12 * P.ss(.1, .9, h.h(p)), 10, .9, .08, .06, .5, 380, .55, rng, vagor=.03, vaglangd=.45), farg, .010)]
    r2 = h.satt(17000, P.skaggomrade(h, .20), rng); ut.append((H.vax(h, r2, P.f_skagg(h, .30, 1, .25), lambda p: np.interp(p[:, 1], [h.hak_y - .1, h.hak_y + .15, h.mun[1], h.mun[1] + .5], [.75, .95, .55, .25]), lambda p: np.interp(p[:, 1], [h.hak_y, h.mun[1], h.mun[1] + .5], [.32, .16, .06]), 9, .8, .25, .05, .5, 420, .55, rng, vagor=.03, vaglangd=.3), farg, .0095)); return ut
def har_leo(h, rng, farg=SVART, n=15000, skagg=5200):
    rot = h.satt(n, P.skalp(h, [(0, .66), (26, .70), (44, .66), (60, .34), (72, -.05), (82, -.35), (93, .12), (108, .02), (125, -.35), (150, -.7), (180, -.9)], .05), rng)
    ut = [(H.vax(h, rot, P.f_bak(h, .30, .8), lambda p: np.interp(h.h(p), [.25, .6, .82, 1.1], [.06, .34, 1.1, 1.25]), lambda p: np.interp(h.h(p), [.2, .6, 1.0], [.04, .16, .36]), 13, 1.2, 0, .035, .6, 170, .62, rng, vagor=.035, vaglangd=.7), farg, .0095)]
    if skagg: r2 = h.satt(skagg, P.skaggomrade(h, .16, mjuk=.14), rng); ut.append((H.vax(h, r2, P.f_skagg(h, .2, 1, .1), .024, .004, 3, .6, .1, .02, 0, 1, .6, rng), [(0, '#0c0a09'), (1, '#2b2420')], .0030))
    return ut
def har_vendela(h, rng, farg=MORK, n=17000):
    kn = np.array([.02, h.topp + .16, h.zm - .62]); fa = P.FASTE['kvinna']
    def falt(p, n): d = kn - p; d[:, 1] += .15; d -= n * (d * n).sum(1, keepdims=True); return P.norm(d)
    def slut(x, t, m, lag): d = kn - x; a = np.linalg.norm(d, axis=1, keepdims=True); return np.where(a < .34, kn - d / np.maximum(a, 1e-6) * .30, x)
    rot = h.satt(n, P.skalp(h, fa, .06), rng); p0 = h.punkt(rot); L = np.linalg.norm(p0 - kn, axis=1) * 1.25 + .1
    ut = [(H.vax(h, rot, falt, lambda p: L, .075, 14, .35, 0, .012, .4, 300, .45, rng, slut), farg, .009)]
    # knuten: strån i nystan
    N = 5200; t = np.linspace(0, 1, 22); a = rng.random(N) * 6.28; ax = P.norm(rng.normal(size=(N, 3)) * [.5, .35, .5] + [0, .2, .8]); u = P.norm(np.cross(ax, rng.normal(size=(N, 3)))); w = np.cross(ax, u); r = .30 * (.86 + .16 * rng.random(N)); b = rng.normal(0, .22, N) * .3
    X = kn + (u[:, None] * np.cos(a[:, None] + t * 4)[..., None] + w[:, None] * np.sin(a[:, None] + t * 4)[..., None]) * (r[:, None, None]) * [1.12, .82, 1] + ax[:, None] * b[:, None, None]; ut.append((X, farg, .009))
    # lösa slingor vid tinningarna
    r3 = h.satt(26, lambda p, n: ((np.abs(h.fi(p) - 73) < 7) & (h.h(p) > .0) & (h.h(p) < .42)).astype(float), rng); ut.append((H.vax(h, r3, lambda p, n: P.norm(np.stack([np.sign(p[:, 0]) * .25, -np.ones(len(p)), np.full(len(p), .12)], 1)), 1.5, .12, 16, 1.0, .5, .05, .55, 7, .75, rng, vagor=.05, vaglangd=.6), farg, .007)); return ut
def har_bodil(h, rng, farg=ROD, n=21000):
    x0 = -.26; rot = h.satt(n, P.skalp(h, P.FASTE['kvinna'], .05), rng); yk = h.hak_y + .10; oy = h.oga[1]
    def falt(p, n):
        j = np.random.default_rng(5).normal(0, .055, len(p)); s = np.sign(p[:, 0] - x0 + j); hh = h.h(p); d = np.stack([s * P.ss(-.1, .9, hh) * 1.25, -np.ones(len(p)) * (.35 + 1.4 * P.ss(1.1, .45, hh)), np.where(h.fi(p) < 80, .10, -.08)], 1); d -= n * (d * n).sum(1, keepdims=True) * (.85 * P.ss(0, .3, hh))[:, None]; return P.norm(d)
    def slut(x, t, m, lag):
        X = x[:, 0] / h.br; Z = (x[:, 2] - h.zm) / (h.zf - h.zm); rho = np.hypot(X, Z); a = np.arctan2(np.abs(X), Z); y = x[:, 1]; w = P.ss(oy + .62, oy + .1, y)
        S = np.interp(y, [yk - .15, yk + .15, yk + .5, oy - .1, oy + .6], [1.10, 1.26, 1.34, 1.30, 1.20]); u = (lag / .30); mal = np.clip(rho, S - .22 + u * .14, S - .06 + u * .10); a2 = np.maximum(a, np.interp(y, [yk, oy - .2, oy + .35, oy + .7], [1.02, 1.20, 1.12, .0])); r2 = rho + (mal - rho) * w; a3 = a + (a2 - a) * w * .7
        sg = np.where(X == 0, 1, np.sign(X)); return np.stack([sg * np.sin(a3) * r2 * h.br, y, np.cos(a3) * r2 * (h.zf - h.zm) + h.zm], 1)
    p0 = h.punkt(rot); L = np.maximum(.35, (p0[:, 1] - yk) * 1.06 + .42 * P.ss(.7, 1.05, h.h(p0)))
    ut = [(H.vax(h, rot, falt, lambda p: L, lambda p: .08 + .16 * P.ss(1.15, .3, h.h(p)), 20, .5, .35, .012, .42, 260, .5, rng, slut, vagor=.014, vaglangd=.8), farg, .0095)]
    r2 = h.satt(3200, lambda p, n: P.skalp(h, P.FASTE['kvinna'], .05)(p, n) * (np.abs(p[:, 0] - x0) < .16) * (h.h(p) > .5), rng); p2 = h.punkt(r2); L2 = np.maximum(.35, (p2[:, 1] - yk) * 1.06 + .42 * P.ss(.7, 1.05, h.h(p2)))
    ut.append((H.vax(h, r2, falt, lambda p: L2, lambda p: .10 + .14 * P.ss(1.15, .3, h.h(p)), 20, .5, .25, .012, .42, 60, .4, rng, slut, vagor=.014, vaglangd=.8), farg, .0095)); return ut
def har_folke(h, rng, farg=VIT, n=6000):
    rot = h.satt(n, P.skalp(h, P.FASTE['hog'], .12), rng); ut = [(H.vax(h, rot, P.f_bak(h, .05, .9), lambda p: np.interp(h.h(p), [0, .5, 1], [.22, .45, .8]), .06, 10, .4, 0, .02, .4, 200, .5, rng), farg, .0085)]
    # några långa testar kammade bakåt över hjässan
    r1 = h.satt(1500, lambda p, n: ((h.fi(p) < 75) & (h.h(p) > .74 + .1 * np.sin(p[:, 0] * 9))).astype(float), rng); ut.append((H.vax(h, r1, P.f_bak(h, .10, .3), 1.3, .035, 12, .2, 0, .012, .45, 46, .5, rng), farg, .0065))
    return ut + mustasch_folke(h, rng, farg)
def mustasch_folke(h, rng, farg, n=1000):
    r2 = h.satt(n, P.mustaschomrade(h, 1.05, .02, .045), rng); return [(H.vax(h, r2, lambda p, n: P.norm(np.stack([np.sign(p[:, 0]) * (.5 + 1.2 * np.minimum(1, np.abs(p[:, 0]) / .15)), np.full(len(p), -.42) + 1.1 * P.ss(.18, .4, np.abs(p[:, 0])), np.full(len(p), .05)], 1)), .24, .015, 7, .3, 0, .012, .6, 40, .6, rng), farg, .0075)]

# ---------- Kläder ----------
def _j(v, n): return K.led(v, n)
def kl_smoking(namn, **k):
    def f(F, v, v1, G, h=None): return P.plagg('outfit_toigo_suit_with_dinner_jacket', v, P.tyg(None, tex=P.smokingtex(namn=namn, **k), r=.62, sheen=.12, struktur=46, bump=.12))
    return f
def _arm(v1):  # avstånd längs armen, 0 vid axeln och 1 vid handleden
    a, b = _j(v1, 'upperarm01.L____head'), _j(v1, 'wrist.L____head'); p = np.c_[np.abs(v1[:, 0]), v1[:, 1:]]; return ((p - a) @ (b - a)) / ((b - a) @ (b - a))
def _bal(v1, topp):  # bål och armar upp till höjden topp
    ax = np.abs(v1[:, 0]); st = K.BAS['regions'] < 255; hb = _j(v1, 'pelvis.L____head')[1] - .3; axel = _j(v1, 'upperarm01.L____head')[0]; return st & (v1[:, 1] < topp) & (v1[:, 1] > hb) & (((ax > axel) & (_arm(v1) < 1.0)) | (ax <= axel))
def kl_polo(farg='#1d3a2c'):
    def f(F, v, v1, G):
        ny = _j(v1, 'neck02____head')[1]; mu = P.H.Huvud(K, v1).hak_y; mt = P.tyg(farg, r=.95, struktur=22, bump=.5, sheen=.5)
        P.skal(v, lambda p: np.where(v1[:, 1] > ny - .3, .09, .13), lambda p: _bal(v1, ny + .1), mt, .05, 2, 9)
        nack = lambda p: (v1[:, 1] > ny - .45) & (v1[:, 1] < mu - .16) & (np.abs(v1[:, 0]) < .95) & (K.BAS['regions'] < 255); P.skal(v, lambda p: np.interp(v1[:, 1], [ny - .45, ny - .1, mu - .4, mu - .16], [.10, .17, .17, .12]), nack, mt, .07, 2, 3)
        # slät vikt kant upptill
        yt = mu - .24; bd = (np.abs(v1[:, 1] - yt) < .13) & (np.abs(v1[:, 0]) < .95) & (K.BAS['regions'] < 255); q = v[bd]; ce = (q.min(0) + q.max(0)) / 2; an = np.arctan2(q[:, 0] - ce[0], q[:, 2] - ce[2]); rr = np.hypot(q[:, 0] - ce[0], q[:, 2] - ce[2]); t = np.linspace(-np.pi, np.pi, 41); av = lambda x: np.array([(lambda w: (w * x).sum() / w.sum())(np.exp(-((np.angle(np.exp(1j * (an - u)))) / .22) ** 2)) for u in t]); R = av(rr) + .13; P._ror(np.stack([ce[0] + R * np.sin(t), av(q[:, 1]), ce[2] + R * np.cos(t)], 1), .085, mt, 2, 14); return np.flatnonzero(_bal(v1, ny - .3)).tolist()
    return f
def kl_flanell(F, v, v1, G): return P.plagg('outfit_male_casualsuit03', v, P.tyg(None, tex=P.sparatex(P.flanell(), 'flanell'), r=.95, sheen=.4, struktur=26, bump=.35))
def kl_svart(F, v, v1, G): return P.plagg('outfit_male_casualsuit01', v, P.tyg('#0e0e11', r=.55, sheen=.35, struktur=60, bump=.08, farg2='#17181d'))
def kl_blommig(F, v, v1, G): return P.plagg('outfit_female_elegantsuit01', v, P.tyg(None, tex=P.sparatex(P.blommor(), 'blommor'), r=.8, sheen=.2, struktur=60, bump=.08))
def paljetter():
    m = M('palj'); c = m.co('Object'); vo = m.n('TexVoronoi', i={'Scale': 15.0}); m.satt(vo.inputs['Vector'], c); w = m.n('TexWhiteNoise'); m.satt(w.inputs[0], vo.outputs['Position']); n = m.n('NormalMap', i={'Strength': .75}); m.satt(n.inputs[1], m.mix(.5, w.outputs[1], (.5, .5, 1.0)))
    f = m.ramp(w.outputs[0], (0, '#12313f'), (.5, '#1f5666'), (.85, '#3d8794'), (1, '#c9d8d6')); return m.ut(m.p(f, .22, .8, normal=n.outputs[0]))
def kl_kofta(F, v, v1, G):
    P.plagg('outfit_toigo_cut_out_dress', v, paljetter()); ny = _j(v1, 'neck01____head')[1]
    m = M('kofta'); c = m.co('UV'); o = m.co('Object'); gr = m.mix(m.ramp(m.brus(o, 14, 4), (.35, 0.0), (.65, 1.0)), '#6d6c6b', '#8f8d8a'); wv = m.n('TexWave', wave_type='BANDS', bands_direction='X', i={'Scale': 7.0, 'Distortion': 1.2, 'Detail': 2.0}); m.satt(wv.inputs[0], o)
    # öppning fram: genomskinlig där |x| är mindre än en linje som smalnar nedåt
    at = m.n('Attribute', attribute_name='oppen'); a = m.math('GREATER_THAN', at.outputs[2], 0.0); kant = m.math('LESS_THAN', at.outputs[2], .16); fg = m.mix(m.math('MULTIPLY', kant, .5), gr, '#4b4a4a'); b = m.n('BsdfPrincipled', i={'Base Color': fg, 'Roughness': .95, 'Specular IOR Level': .15, 'Sheen Weight': .6}); m.satt(b.inputs['Normal'], m.bump(wv.outputs[1], .6, .03)); m.satt(b.inputs['Alpha'], a); mt = m.ut(b.outputs[0])
    ob = P.skal(v, lambda p: np.full(len(v), .20), lambda p: _bal(v1, ny + .18), mt, .06, 2, 5); anv = np.array(ob['anv']); x = v1[anv]; fram = x[:, 2] > _j(v1, 'neck01____head')[2] - .1; bred = np.interp(x[:, 1], [ny - 4.5, ny - 1.6, ny - .2, ny + .3], [.55, .62, .70, .78]); op = np.where(fram, np.abs(x[:, 0]) - bred, 1.0)
    l = ob.data.attributes.new('oppen', 'FLOAT', 'POINT'); l.data.foreach_set('value', op.astype(np.float32)); return []

# ---------- Smått ----------
def _pa(G, v0, p): return (np.c_[np.atleast_2d(p), np.ones(len(np.atleast_2d(p)))] @ G.T)[:, :3]
def ex_penna(F, h, v0, v, G, vrid):
    q = 1; y = h.oga[1] - .02; a = np.array([q * h.br * 1.22, y + .12, h.zm + .58]); b = np.array([q * h.br * 1.50, y + .92, h.zm - .35]); P._ror(vrid(np.array([a, b])), .05, bas.enkel('#d8a227', .5), 0, 6); P._ror(vrid(np.array([a + (a - b) * .11, a])), lambda t: .006 + .036 * t, bas.enkel('#d9b98c', .7), 0, 8)
def ex_ring(F, h, v0, v, G, vrid):
    i, _ = K.mal('ears/l-ear-lobe-incr'); lo = v0[i]; lo = lo[lo[:, 1] < lo[:, 1].min() + .06].mean(0); t = np.linspace(0, 6.283, 25); r = .062; pk = np.stack([np.full(25, lo[0] + .02), lo[1] - .03 + r * np.cos(t), lo[2] + r * np.sin(t)], 1); pk[:, 0] += .05 * np.sin(t); P._ror(vrid(pk), .013, bas.enkel('#c9ccd2', .15, 1.0), 0)
def ex_kedja(F, h, v0, v, G, vrid):
    ny = _j(v, 'neck01____head'); fr = lambda x, y: P.H.np.array([x, y, 0.]); st = K.BAS['regions'] < 255; vv = v[st]
    def z(x, y): d = (np.abs(vv[:, 0] - x) < .35) & (np.abs(vv[:, 1] - y) < .3); return vv[d][:, 2].max() + .20
    yg = ny[1] - 1.75; g = bas.enkel('#c9a24a', .25, 1.0); br = bas.enkel('#6b1f2a', .25)
    for q in (1, -1):
        pk = [[q * .62, ny[1] + .10, ny[2] - .15], [q * .66, ny[1] - .22, z(q * .66, ny[1] - .22) - .02], [q * .52, ny[1] - .9, z(q * .5, ny[1] - .9)], [q * .44, yg + .10, z(q * .44, yg) + .03]]; kr = bas.kurva(pk, 16)
        for p in kr[::1]: bas.lagg(bas.svarv([(0, -.022), (.022, 0), (0, .022)], g, 8, 0), b3(p))
        c = np.array([q * .24, yg, z(q * .24, yg) + .06]); t = np.linspace(0, 6.283, 33); P._ror(np.stack([c[0] + .20 * np.cos(t), c[1] + .13 * np.sin(t) - .04 * np.cos(2 * t) * 0, np.full(33, c[2])], 1), .022, br, 0)
        o = bas.obj(b3(np.array([[c[0] + .19 * np.cos(a), c[1] + .12 * np.sin(a), c[2]] for a in t[:-1]])), [tuple(range(32))], bas.enkel('#dfe8ec', .03, 0, Alpha=.25))
    P._ror([[-.05, yg + .03, z(0, yg) + .06], [0, yg + .06, z(0, yg) + .08], [.05, yg + .03, z(0, yg) + .06]], .022, br)

# ---------- Figurerna ----------
FIG = {
 'goran': dict(makro=(1, .78, -.2, -.55, .3), hud=('old_caucasian_male', dict(ton=(1.0, .93, .88), mattnad=.82, ljus=1.0)), oga='eyes_blue', bryn=('eyebrow011', '#b9b6b0', .85), frans='#4a3c34', har=har_goran, blick=(0, 0),
   form={'head/head-age-incr': .7, 'head/head-scale-horiz-decr': .75, 'head/head-scale-vert-incr': .4, 'head/head-rectangular': .35, '@cheek/cheek-volume-decr': .6, '@cheek/cheek-bones-incr': .35, 'nose/nose-scale-vert-incr': .45, 'nose/nose-hump-incr': .55, 'nose/nose-point-down': .35, 'nose/nose-width1-decr': .3, 'chin/chin-prominent-incr': .4, 'chin/chin-width-decr': .35, 'mouth/mouth-laugh-lines-in': .6, 'mouth/mouth-scale-horiz-incr': .35, 'mouth/mouth-upperlip-volume-decr': .6, 'forehead/forehead-scale-vert-incr': .1, 'forehead/forehead-temple-decr': .4, '@eyes/eye-bag-incr': .5, 'eyes/r-eye-eyefold-angle-down': .5, 'eyes/l-eye-eyefold-angle-down': .3, 'nose/nose-trans-in': .12, 'mouth/mouth-trans-out': .10, '@ears/ear-scale-incr': .3, '@ears/ear-wing-incr': .25, 'neck/neck-scale-horiz-decr': .3}),
 'harriet': dict(makro=(0, .80, -.2, -.25, .1), hud=('old_caucasian_female', dict(ton=(1.0, .92, .87), mattnad=.8, ljus=1.02)), oga='eyes_grey', bryn=('eyebrow004', '#6f6b66', .85), frans='#4a3f38', har=har_harriet, glas=dict(r=.27),
   form={'head/head-age-incr': .7, 'breast/female-old-averagemuscle-averageweight-mincup-averagefirmness': 1.0, 'head/head-square': .45, 'head/head-scale-vert-decr': .15, 'chin/chin-width-incr': .4, 'chin/chin-prominent-incr': .35, 'chin/chin-bones-incr': .4, '@cheek/cheek-bones-incr': .55, '@cheek/cheek-volume-decr': .25, 'nose/nose-scale-horiz-decr': .15, 'nose/nose-scale-vert-incr': .25, 'nose/nose-point-up': .15, 'nose/nose-greek-incr': .3, 'mouth/mouth-upperlip-volume-decr': .55, 'mouth/mouth-lowerlip-volume-decr': .35, 'mouth/mouth-scale-horiz-incr': .25, 'mouth/mouth-laugh-lines-in': .45, '@eyes/eye-bag-incr': .35, 'eyes/r-eye-corner2-down': .25, 'nose/nose-trans-out': .10, 'mouth/mouth-trans-in': .08, 'eyebrows/eyebrows-trans-down': .2, 'neck/neck-scale-horiz-decr': .1}),
 'sixten': dict(makro=(1, .72, .7, .55, -.2), hud=('old_caucasian_male', dict(ton=(1.0, .86, .78), mattnad=.95, ljus=.92)), oga='eyes_brownlight', bryn=('eyebrow009', '#8d8a85', .95), frans='#3a2e28', har=har_sixten,
   form={'head/head-age-incr': .6, 'head/head-square': .6, 'head/head-fat-incr': .3, 'head/head-scale-horiz-incr': .45, 'head/head-scale-vert-incr': .1, 'nose/nose-scale-horiz-incr': .5, 'nose/nose-point-width-incr': .8, 'nose/nose-volume-incr': .6, 'nose/nose-flaring-incr': .4, 'nose/nose-trans-in': .18, 'nose/nose-hump-incr': .2, 'chin/chin-width-incr': .5, 'forehead/forehead-nubian-incr': .3, 'eyebrows/eyebrows-trans-forward': .5, 'eyebrows/eyebrows-trans-down': .3, '@eyes/eye-bag-incr': .7, '@eyes/eye-scale-decr': .3, 'eyes/l-eye-eyefold-angle-down': .7, 'eyes/r-eye-eyefold-angle-down': .4, '@cheek/cheek-volume-incr': .3, '@ears/ear-scale-incr': .4, '@ears/ear-lobe-incr': .5, 'neck/neck-scale-horiz-incr': .4}),
 'bodil': dict(makro=(0, .62, -.3, .85, 0), hud=('old_caucasian_female', dict(ton=(1.0, .88, .84), mattnad=.85, ljus=1.06, rynk=.6)), oga='eyes_green', bryn=('eyebrow002', '#7a4a30', .8), frans='#3a2620', har=har_bodil, lapp=(.55, .16, .14, .35),
   form={'head/head-age-incr': .45, 'head/head-round': .7, 'head/head-fat-incr': .35, 'neck/neck-double-incr': .5, '@cheek/cheek-volume-incr': .55, '@cheek/cheek-bones-incr': .2, 'nose/nose-scale-vert-decr': .3, 'nose/nose-point-up': .4, 'nose/nose-point-width-incr': .35, 'nose/nose-scale-horiz-incr': .1, 'chin/chin-width-decr': .15, 'chin/chin-prominent-decr': .1, 'mouth/mouth-lowerlip-volume-incr': .25, 'mouth/mouth-dimples-in': .5, 'mouth/mouth-laugh-lines-in': .25, '@eyes/eye-scale-incr': .2, 'eyes/r-eye-corner2-down': .3, 'eyes/l-eye-bag-incr': .4, 'eyes/r-eye-bag-incr': .25, 'mouth/mouth-trans-out': .08, 'eyebrows/eyebrows-trans-up': .3, 'eyebrows/eyebrows-angle-up': .7}),
 'leo': dict(makro=(1, .16, .25, -.25, .5), hud=('middleage_caucasian_male', dict(ton=(1.0, .88, .78), mattnad=.9, ljus=.92, rynk=.3)), oga='eyes_darkbrown', bryn=('eyebrow010', '#120d0b', 1.0), frans='#120d0b', har=har_leo,
   form={'head/head-triangular': .1, 'head/head-square': .25, 'chin/chin-cleft-incr': .5, 'chin/chin-prominent-incr': .25, 'chin/chin-bones-incr': .35, '@cheek/cheek-bones-incr': .5, '@cheek/cheek-volume-decr': .35, 'nose/nose-scale-vert-incr': .15, 'nose/nose-width1-decr': .2, 'nose/nose-hump-incr': .15, 'nose/nose-trans-out': .10, 'mouth/mouth-lowerlip-volume-incr': .2, 'mouth/mouth-scale-horiz-incr': .15, 'eyebrows/eyebrows-trans-down': .35, 'eyebrows/eyebrows-angle-up': .3, 'eyes/r-eye-corner2-up': .3, 'eyes/l-eye-corner2-up': .1, '@ears/ear-scale-decr': .15, 'mouth/mouth-trans-in': .08}),
 'vendela': dict(makro=(0, .34, -.25, -.3, .4), hud=('middleage_caucasian_female', dict(ton=(1.0, .90, .85), mattnad=.8, ljus=.98, rynk=.55)), oga='eyes_brown', bryn=('eyebrow005', '#24170f', .95), frans='#140d0a', har=har_vendela, lapp=(.42, .10, .10, .35),
   form={'head/head-age-incr': .2, 'head/head-oval': .4, 'head/head-scale-horiz-decr': .3, '@cheek/cheek-bones-incr': .5, '@cheek/cheek-volume-decr': .35, 'nose/nose-scale-vert-incr': .35, 'nose/nose-greek-incr': .4, 'nose/nose-hump-incr': .35, 'nose/nose-width1-decr': .1, 'chin/chin-prominent-incr': .2, 'chin/chin-width-decr': .2, 'mouth/mouth-upperlip-volume-decr': .15, 'mouth/mouth-scale-horiz-incr': .15, '@eyes/eye-bag-incr': .6, '@eyes/eye-eyefold-angle-down': .3, 'eyes/l-eye-corner2-down': .3, 'nose/nose-trans-in': .10, 'mouth/mouth-trans-out': .08, 'forehead/forehead-scale-vert-incr': .3}),
 'folke': dict(makro=(1, .95, -.55, -.75, .2), hud=('old_caucasian_male', dict(ton=(1.0, .94, .90), mattnad=.75, ljus=1.05)), oga='eyes_lightblue', bryn=('eyebrow001', '#cfcdc7', .8), frans='#5a4c44', har=har_folke,
   form={'head/head-age-incr': .8, 'head/head-oval': .5, 'head/head-invertedtriangular': .4, 'head/head-scale-horiz-decr': .35, 'forehead/forehead-scale-vert-incr': .45, 'forehead/forehead-temple-incr': .3, '@cheek/cheek-volume-decr': .6, '@cheek/cheek-bones-incr': .6, 'nose/nose-scale-vert-incr': .2, 'nose/nose-curve-convex': .4, 'nose/nose-point-down': .2, 'nose/nose-width1-decr': .4, 'chin/chin-width-decr': .5, 'mouth/mouth-laugh-lines-in': .5, 'mouth/mouth-upperlip-volume-decr': .5, '@eyes/eye-bag-incr': .5, 'eyes/l-eye-corner2-up': .2, '@ears/ear-scale-incr': .45, '@ears/ear-wing-incr': .5, 'mouth/mouth-trans-in': .1, 'eyebrows/eyebrows-angle-up': .3}),
}

for n_, k_ in {'goran': dict(klader=kl_smoking('goran')), 'harriet': dict(klader=kl_polo()), 'sixten': dict(klader=kl_flanell, extra=ex_penna), 'bodil': dict(klader=kl_blommig, extra=ex_kedja), 'leo': dict(klader=kl_svart, extra=ex_ring), 'vendela': dict(klader=kl_kofta), 'folke': dict(klader=kl_smoking('frack', fluga='#f2efe6'))}.items(): FIG[n_].update(k_)

def bygg(namn, min_=None, F=None, klader=True, pose=None, har=True, hud_extra=None):
    """Bygger figuren. min_: dict(form, huvud=[(axel, grader)], hals, kropp, blick=(x, y)). Ger (v posad, huvudets matris, Huvud)"""
    F = F or FIG[namn]; m = min_ or {}; rng = np.random.default_rng(abs(hash_(namn)) % 1000)
    v0 = K.grund(slå(K.makro(*F['makro']), F['form'])); v1 = v0.copy()
    for n, w in m.get('form', {}).items(): i, d = K.mal(n); v1[i] += d * w
    vr = {}
    for k, l in (pose or {}).items(): vr.setdefault(k, []).extend(l)
    for k in ('neck01', 'neck02', 'head'):
        vr.setdefault(k, []).extend([(a, g * {'neck01': .2, 'neck02': .25, 'head': .55}[k]) for a, g in m.get('huvud', [])])
    for k, l in m.get('kropp', {}).items(): vr.setdefault(k, []).extend(l)
    v = K.posera(v1, vr); G = K.senaste['head']
    tex, hk = F['hud']; hk = {**hk, **(hud_extra or {})}; mask = []
    if klader and F.get('klader'): mask = F['klader'](F, v, v1, G) or []
    o = fs.kropp(v, fs.hudmat(fs.T + 'skin_' + tex + '_bare.jpg', **hk), 2, mask or None)
    b = F.get('blick', (0, 0)); b2 = m.get('blick', (0, 0)); fs.tillbehor('eyes_high-poly', v, fs.ogonmat(fs.T + F['oga'] + '.png'), 1, (b[0] + b2[0], b[1] + b2[1]), None, G)
    br, fa, al = F['bryn']; fs.tillbehor('eyebrows_' + br, v, fs.kortmat(fs.T + 'eyebrows_' + br + '.png', fa, .7, al)); fs.tillbehor('eyelashes_eyelashes0' + ('1' if F['makro'][0] else '2'), v, fs.kortmat(fs.T + 'eyelashes_eyelashes01.png' if F['makro'][0] else fs.T + 'eyelashes_eyelashes02.png', F['frans'], .7, .8))
    h = H.Huvud(K, v0); vrid = lambda p: (np.c_[p.reshape(-1, 3), np.ones(p.size // 3)] @ G.T)[:, :3].reshape(p.shape)
    if har:
        from hashlib import md5
        for X, fa, r in F['har'](h, rng):
            # skägg och lugg följer ansiktets rörelse
            i = h.narm(X[:, 0])[0]; import mathutils; kd = mathutils.kdtree.KDTree(len(h.tri) * 1); u = np.unique(h.tri); kd = mathutils.kdtree.KDTree(len(u))
            for j, a in enumerate(u): kd.insert(v0[a], j)
            kd.balance(); d = np.zeros((len(X), 3)); dv = v1 - v0
            if np.abs(dv).max() > 1e-6:
                for j, a in enumerate(X[:, 0]):
                    tr = kd.find_n(a, 4); w = np.array([1 / (t[2] + .01) for t in tr]); d[j] = (dv[u[[t[1] for t in tr]]] * w[:, None]).sum(0) / w.sum()
            H.har_obj(b3(vrid(X + d[:, None])), H.har_mat(fa), r)
    if F.get('glas'):
        g0 = P.glasogon(h, v0, **F['glas']); hv = bpy.data.objects.new('g', None); bpy.context.collection.objects.link(hv); B = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1.]]); import mathutils; hv.matrix_world = mathutils.Matrix((B @ G @ B.T).tolist())
        for q in g0: q.parent = hv
    if F.get('extra'): F['extra'](F, h, v0, v, G, vrid)
    return v, G, h
def hash_(s): return sum(ord(c) * (i + 3) for i, c in enumerate(s))

# ---------- Yngre upplagor (affischerna 1979 och 1988, fotot 2011) ----------
BRUN = [(0, '#1c120b'), (.5, '#352216'), (1, '#4d3423')]; ASK = [(0, '#3a2b1e'), (.5, '#5b4531'), (1, '#7c6349')]; GRASPR = [(0, '#2e2a27'), (.4, '#5a5450'), (.7, '#8d8883'), (1, '#c3bfb9')]; ROD2 = [(0, '#5a1f0e'), (.5, '#8c3818'), (1, '#b4562a')]
def ung(namn, alder, hud, har, form=None, bryn=None, **k):
    F = {**FIG[namn]}; m = list(F['makro']); m[1] = alder; F['makro'] = tuple(m); f = {a: (w * .45 if 'bag' in a or 'laugh' in a or 'double' in a else w) for a, w in F['form'].items() if 'age' not in a}; F['form'] = {**f, **(form or {})}; F['hud'] = (hud, {**F['hud'][1], 'rynk': .35}); F['har'] = har
    if bryn: F['bryn'] = bryn
    F.update(k); return F
def har_folke79(h, rng): return har_goran(h, rng, SVART, 14000, 'man') + mustasch_folke(h, rng, SVART, 1100)
def har_folke11(h, rng): return har_folke(h, rng, GRASPR, 9000)
def har_sixten11(h, rng): return har_sixten(h, rng, GRASPR)
def har_harriet11(h, rng): return har_harriet(h, rng, [(0, '#3a2f27'), (.6, '#5d4d40'), (1, '#8e8274')])
FIG['folke79'] = ung('folke', .10, 'young_caucasian_male', har_folke79, {'forehead/forehead-scale-vert-incr': .3, '@cheek/cheek-volume-decr': .35}, ('eyebrow001', '#17100c', .95))
FIG['goran88'] = ung('goran', .08, 'young_caucasian_male', lambda h, rng: har_goran(h, rng, ASK, 15000, 'man'), {'@cheek/cheek-volume-decr': .3}, ('eyebrow011', '#4a3726', .9))
FIG['goran11'] = ung('goran', .5, 'middleage_caucasian_male', lambda h, rng: har_goran(h, rng, GRASPR), None, ('eyebrow011', '#6d6257', .9))
FIG['harriet11'] = ung('harriet', .52, 'middleage_caucasian_female', har_harriet11, None, ('eyebrow004', '#4a3c30', .9))
FIG['sixten11'] = ung('sixten', .5, 'middleage_caucasian_male', har_sixten11, None, ('eyebrow009', '#4c433c', .95))
FIG['bodil11'] = ung('bodil', .42, 'middleage_caucasian_female', lambda h, rng: har_bodil(h, rng, ROD2), None, ('eyebrow002', '#6b3a22', .85))
FIG['folke11'] = ung('folke', .70, 'old_caucasian_male', har_folke11, None, ('eyebrow001', '#8d8882', .85))
