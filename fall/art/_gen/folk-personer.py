"""Personerna i fallet: kroppsform, hud, hår, skägg och kläder."""
import importlib.util, os, math
HAR = os.path.dirname(os.path.abspath(__file__))
def las(n):
    s = importlib.util.spec_from_file_location(n.replace('-', '_'), os.path.join(HAR, n + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
fs = las('folk-scen'); H = las('folk-har'); K, bas, bpy, np, M, b3 = fs.K, fs.bas, fs.bpy, fs.np, fs.M, fs.b3
norm = H.norm
from PIL import Image, ImageDraw, ImageFilter
TMP = bas.TMP

# ---------- Kamfält ----------
def ss(a, b, x): return bas.ss(a, b, x)
def linje(h, pkt):
    """hårfäste: lägsta höjd (andel) som funktion av vinkel"""
    a, b = zip(*pkt); return lambda p: np.interp(h.fi(p), a, b)
def skalp(h, pkt, mjuk=.05, extra=None):
    f = linje(h, pkt)
    def t(p, n):
        d = h.h(p) - f(p) + H.brus3(p, 2.5, 5)[:, 0] * mjuk * .8; k = np.clip(d / mjuk, 0, 1); k = k * ((np.hypot(p[:, 0] / h.br, (p[:, 2] - h.zm) / (h.zf - h.zm)) > .62) | (h.h(p) > .5)) # inte inne i munhålan
        if extra: k = k * extra(p, n)
        return k
    return t
# Vanliga hårfästen: (vinkel, höjd). 0 = mitt fram, 90 = örat, 180 = nacken
FASTE = {'goran': [(0, .60), (20, .64), (38, .78), (52, .60), (62, .30), (74, .0), (84, -.12), (93, .12), (108, .02), (125, -.35), (150, -.75), (180, -.95)],
  'man': [(0, .62), (28, .66), (45, .60), (62, .30), (74, -.05), (84, -.22), (93, .12), (108, .02), (125, -.35), (150, -.75), (180, -.95)],
  'vik': [(0, .78), (18, .84), (38, .95), (50, .72), (62, .34), (74, -.05), (84, -.25), (93, .12), (108, .02), (125, -.35), (150, -.75), (180, -.95)],
  'kvinna': [(0, .60), (30, .60), (48, .52), (62, .22), (74, -.02), (84, -.12), (93, .12), (108, .02), (125, -.35), (150, -.8), (180, -1.0)],
  'hog': [(0, 1.12), (30, 1.12), (50, 1.02), (62, .62), (70, .20), (84, -.22), (93, .15), (108, .02), (125, -.35), (150, -.75), (180, -.95)]}

def f_bak(h, sida=0.0, ner=.35):
    def f(p, n):
        d = np.zeros_like(p); fi = h.fi(p); d[:, 2] = -1; d[:, 1] = np.where(fi < 60, .15, -ner * ss(60, 140, fi)); d[:, 0] = sida - np.sign(p[:, 0]) * .12 * ss(100, 170, fi); d -= n * (d * n).sum(1, keepdims=True); return norm(d)
    return f
def f_virvel(h, mitt, vrid=.35, ner=.2):
    """Ut från virveln i hjässan"""
    m = np.array(mitt)
    def f(p, n): d = p - m; d = d + np.cross(n, d) * vrid; d[:, 1] -= ner * ss(.7, -.2, h.h(p)); d -= n * (d * n).sum(1, keepdims=True); return norm(d)
    return f
def f_bena(h, x0=.25, fram=.15, ner=.9):
    """Ner från en bena"""
    def f(p, n): s = np.sign(p[:, 0] - x0); d = np.stack([s * 1.0, -ner * np.ones(len(p)) * ss(1.1, .4, h.h(p)), np.where(h.fi(p) < 80, fram, -.1)], 1); d -= n * (d * n).sum(1, keepdims=True) * .9; return norm(d)
    return f

def ansiktshar(h, rng, n, omr, langd, falt, vol=.06, **k):
    rot = h.satt(n, omr, rng); return rot, langd, falt, vol, k
def skaggomrade(h, kind=.35, hals=True, mustasch=True, mjuk=.12):
    """Skäggets täthet: under en kindlinje, runt munnen, ner på halsen"""
    mu, mb, ny = h.mun, h.munb, h.nasy
    def t(p, n):
        ax = np.abs(p[:, 0]); y = p[:, 1]; fr = h.fi(p); kl = np.interp(ax / h.br, [0, .35, .62, .85, 1.1], [ny - .07, ny - .05, mu[1] + kind * .35, mu[1] + kind, h.oga[1] - .1]); d = np.clip((kl - y) / mjuk, 0, 1)
        lap = ((ax / (mb * 1.12)) ** 2 + ((y - mu[1]) / .105) ** 2) < 1; d = np.where(lap & (p[:, 2] > mu[2] - .45), 0, d); d = np.where(fr > 92, 0, d) * np.where(fr > 78, ss(96, 80, fr), 1)
        hk = h.hak_y; under = y < hk; d = np.where(under, d * (ss(hk - (.28 if hals else .06), hk - .05, y)), d)
        if not mustasch: d = np.where((y > mu[1]) & (ax < mb * 1.3), 0, d)
        return d
    return t
def mustaschomrade(h, bredd=1.15, topp=.02, botten=.075):
    mu, mb, ny = h.mun, h.munb, h.nasy
    def t(p, n): ax = np.abs(p[:, 0]); y = p[:, 1]; ov = ny + .03 - topp - ax * .25; un = mu[1] + botten - ax * .12; return ((y < ov) & (y > un) & (ax < mb * bredd) & (p[:, 2] > h.oga[2] - .3)).astype(float)
    return t
def f_skagg(h, ut=.35, ner=1.0, fram=.15):
    def f(p, n): ax = p[:, 0]; d = np.stack([np.sign(ax) * ut * np.minimum(1, np.abs(ax) / .3), np.full(len(p), -ner), np.full(len(p), fram)], 1); d -= n * (d * n).sum(1, keepdims=True) * .75; return norm(d)
    return f

# ---------- Kläder ----------
def tyg(farg, namn='tyg', r=.85, struktur=30, bump=.25, sheen=.25, tex=None, spec=.2, farg2=None):
    m = M(namn); uv = m.co('UV')
    if tex is not None: t = m.n('TexImage', image=fs.bild(tex)); m.satt(t.inputs[0], uv); c = t.outputs[0]
    else: c = m.mix(m.ramp(m.brus(m.co('Object'), 1.6, 4), (.35, 0.0), (.7, 1.0)), farg, farg2 or tuple(x * .8 for x in bas.lin(farg)))
    v = m.brus(m.skala(m.co('Object'), (struktur, struktur, struktur * .3)), 1.0, 3); vk = m.brus(m.co('Object'), 1.1, 3, .5, .6); n = m.bump(vk, .22, .3, m.bump(v, bump, .02))
    return m.ut(m.p(c, r, normal=n, spec=spec, **{'Sheen Weight': sheen, 'Sheen Roughness': .5}))
def sparatex(im, namn): p = os.path.join(TMP, 'tex-' + namn + '.png'); im.save(p); return p
def flanell(a='#6e1d1c', b='#20242a', c='#c9b58e', W=2048):
    x = np.arange(W) / W * 26; f = lambda u: (np.mod(u, 1) < .42).astype(float); l = lambda u, o: (np.abs(np.mod(u, 1) - o) < .025).astype(float); A, B, C = (np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float) for h in (a, b, c))
    X, Y = np.meshgrid(x, x); r = np.random.default_rng(2); m = (f(X) + f(Y)) / 2; im = A * (1 - m[..., None]) + B * m[..., None]; q = np.maximum(l(X, .72), l(Y, .72)) * .55; im = im * (1 - q[..., None]) + C * q[..., None]; im = im * (1 + .10 * r.normal(size=(W, W, 1)))
    return Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6))
def blommor(bot='#2c3f5e', W=2048, n=1500, k=1.0, pal=('#d98a7a', '#e9c9a0', '#b5485a', '#f0e2cc', '#c9717f')):
    import random; r = random.Random(4); im = Image.new('RGB', (W, W), bot); d = ImageDraw.Draw(im)
    for _ in range(n):
        x, y, s = r.random() * W, r.random() * W, r.uniform(11, 26) * k; a0 = r.random() * 6; c = r.choice(pal)
        for q in range(3): a = a0 + q * 2.1 + r.random(); bx, by = x + math.cos(a) * s * 1.7, y + math.sin(a) * s * 1.7; d.ellipse([bx - s * .8, by - s * .42, bx + s * .8, by + s * .42], fill=r.choice(['#5f7a56', '#3f5c4c', '#7b8d62']))
        for q in range(5): a = a0 + q * 1.257; bx, by = x + math.cos(a) * s * .62, y + math.sin(a) * s * .62; d.ellipse([bx - s * .52, by - s * .52, bx + s * .52, by + s * .52], fill=c)
        d.ellipse([x - s * .28, y - s * .28, x + s * .28, y + s * .28], fill='#e8c25a')
    return im.filter(ImageFilter.GaussianBlur(.8))
def smokingtex(jacka='#17181c', slag='#050507', fluga='#8f1420', namn='smoking', vast=None):
    im = Image.open(fs.T + 'outfit_toigo_suit_with_dinner_jacket.jpg').convert('RGB'); W = im.width; a = np.asarray(im).astype(float) / 255; k = W / 480; L = a.mean(-1); u = a.copy(); hx = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])
    def ruta(x0, y0, x1, y1): m = np.zeros(L.shape, bool); m[int(y0 * k):int(y1 * k), int(x0 * k):int(x1 * k)] = True; return m
    jm = (ruta(0, 0, 82, 190) | ruta(152, 0, 320, 187) | ruta(188, 325, 320, 480)); u[jm] = hx(jacka) * (.8 + .4 * L[jm][:, None]); u[jm & (L < .5)] = hx(slag)
    sm = ruta(80, 15, 152, 180) & ~ruta(80, 176, 152, 180); u[sm] = hx(slag)
    fm = ruta(298, 416, 402, 480); u[fm] = hx(fluga) * (.7 + 1.2 * L[fm][:, None]); vm = ruta(188, 180, 322, 330) & ~ruta(188, 322, 322, 330) & (L > .6); u[vm] = np.array([.86, .85, .82]) * L[vm][:, None]
    if vast: vm = ruta(225, 235, 290, 330) & (L > .6)
    return sparatex(Image.fromarray((np.clip(u, 0, 1) * 255).astype(np.uint8)), namn)

def plagg(fil, v, mat, sub=1, flytt=None):
    p = K.pack('proxies/' + fil + '.pack'); o, w = fs.tillbehor(fil, v, mat, sub, flytt=flytt); return p['deleteVerts'].tolist()
def skal(v, ut, valj, mat, tjock=.05, sub=2, slata=2, vik=None):
    """Plagg som ett skal utanför kroppen. ut(p) = avstånd, valj(p) = vilka hörn som täcks"""
    st, hv, uv = K.ytor(K.BAS); q = hv.reshape(-1, 4); n = np.zeros_like(v); f = np.cross(v[q[:, 1]] - v[q[:, 0]], v[q[:, 3]] - v[q[:, 0]])
    for k in range(4): np.add.at(n, q[:, k], f)
    n = norm(n); w = v + n * ut(v)[:, None]; grannar = np.r_[q[:, [0, 1]], q[:, [1, 2]], q[:, [2, 3]], q[:, [3, 0]]]
    for _ in range(slata):
        s = np.zeros_like(w); c = np.zeros(len(w)); np.add.at(s, grannar[:, 0], w[grannar[:, 1]]); np.add.at(c, grannar[:, 0], 1); np.add.at(s, grannar[:, 1], w[grannar[:, 0]]); np.add.at(c, grannar[:, 1], 1); k = c > 0; w[k] = w[k] * .4 + .6 * s[k] / c[k, None]
    if vik: w = vik(w)
    b = valj(v); fk = b[q].all(1); o = fs.nat('skal', w, np.full(fk.sum(), 4), q[fk].ravel(), uv.reshape(-1, 4, 2)[fk].reshape(-1, 2), mat, sub)
    if tjock: bas.mod(o, 'SOLIDIFY', thickness=tjock, offset=1)
    return o

# ---------- Föremål ----------
def _ror(pkt, r, mat, n=6, seg=12): return bas.ror(b3(np.array(pkt)), r, mat, seg, n)
def glasogon(h, v, r=.265, dx=0, mat=None, sank=.03):
    m = mat or bas.enkel('#241a14', .3); ut = []; oy = h.oga[1] - sank; zz = v[np.unique(h.tri)]; 
    for q in (1, -1):
        c = K.led(v, 'eye.L____head' if q > 0 else 'eye.R____head'); cx = c[0] + q * .015; z = c[2] + .40; a = np.linspace(0, 2 * np.pi, 41)
        ring = np.stack([cx + r * np.cos(a), oy + r * np.sin(a) * .96, z - .05 * np.abs(np.cos(a)) ** 2 * (np.cos(a) * q > 0) - .03 * q * np.cos(a)], 1); ut.append(_ror(ring, .021, m, 0)); ut.append(_ror([[cx + q * r, oy + .06, z - .07], [q * h.br * 1.02, oy + .08, z - .45], [q * h.br * 1.05, oy + .05, h.zm + .05], [q * h.br * 1.0, oy - .15, h.zm - .15]], .018, m))
        g = [[cx, oy, z]] + [list(p) for p in ring[:-1]]; o = bas.obj(b3(np.array(g)), [(0, i + 1, (i + 1) % 40 + 1) for i in range(40)], bas.enkel('#ffffff', .02, 0, Alpha=.035)); o.visible_shadow = False; ut.append(o)
    cl, cr = K.led(v, 'eye.L____head')[0], K.led(v, 'eye.R____head')[0]; ut.append(_ror([[cr + r - .01, oy + .07, zz[:, 2].max() * 0 + K.led(v, 'eye.L____head')[2] + .42], [0, oy + .12, K.led(v, 'eye.L____head')[2] + .47], [cl - r + .01, oy + .07, K.led(v, 'eye.L____head')[2] + .42]], .02, m)); return ut
