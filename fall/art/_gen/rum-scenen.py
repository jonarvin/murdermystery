"""Rummet scenen. Kör rum-sal-tryck.mjs först, sedan:
  SCENTMP=… python fall/art/_gen/rum-scenen.py [--snabb] [--bara=pano,skapet-1,…]"""
import os, sys, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); _s = importlib.util.spec_from_file_location('sal', os.path.join(H, 'rum-sal.py')); sal = importlib.util.module_from_spec(_s); sys.modules['sal'] = sal; _s.loader.exec_module(sal)
from sal import *
from sal import b as bas
R = random.Random(11); vill = valda()
s = ny(4096, 2048, 160); varld('#0a0c14', .25); s.view_settings.look = 'AgX - Base Contrast'; s.view_settings.exposure = 1.0
s.render.use_persistent_data = True; s.cycles.use_guiding = False; s.cycles.max_bounces = 10; s.cycles.glossy_bounces = 6; s.cycles.transparent_max_bounces = 16
P = {}  # punkternas platser

rod = sammet('#8c1319', .22, 1.0, .12); svartsammet = sammet('#1a1618', .3, 1.0, .25); natt = sammet('#1b2a4e', .3, 1.0, .10); mahog = tra('#2a1007', '#64301a', 1.3); gg = guld(.45); ms = massing(); jn = jarn(); furu = tra('#6b4a2a', '#b08a58', 1.1); furux = tra('#6b4a2a', '#b08a58', 1.1, 'z'); svartplat = enkel('#0d0d0e', .45, .3)

# ---------- Scengolv ----------
g = scengolv(); X = 5.4
for i in range(int(2 * X / .15) + 1):
    x = -X + .075 + i * .15; y = -3.12 - R.random() * 2
    while y < 5.3:
        L = R.uniform(2.2, 3.6); a, c = max(y, -3.12), min(y + L, 5.3); y += L
        if c - a > .1 and not (abs(x) < .47 and a > 2.7 and c < 3.7): lada(.1465, c - a - .003, .03, (x, (a + c) / 2, -.015 + R.uniform(-.0012, .0012)), g, .0025, seg=1)
yta(-X, X, -3.12, 5.3, -.035, enkel('#020202', 1)); lada(2 * X, .05, .16, (0, -3.12, -.08), gg, .02)
tejp = enkel('#cfc7b0', .8)
for x, y, r in ((-.9, .55, 20), (1.15, .75, -12), (-1.75, 1.7, 40)):
    for q in (0, 90): lada(.17, .024, .0012, (x, y, .001 + q * 1e-5), tejp, 0, (0, 0, r + q))

# ---------- Fenixskåpet ----------
Y = 3.2; fram = Y - .45; rl = M('rodlack'); c = rl.co(); n = rl.brus(c, 5, 7, .65); fl = rl.ramp(rl.brus(c, 17, 8, .75), (.67, 0.0), (.70, 1.0)); rl.ut(rl.p(rl.mix(rl.math('MULTIPLY', fl, .8), rl.mix(n, '#5e090b', '#b3161a'), '#2c140c'), rl.math('ADD', .16, rl.math('MULTIPLY', n, .25)), normal=rl.bump(rl.math('ADD', n, rl.math('MULTIPLY', fl, -1.0)), .15, .004), **{'Coat Weight': .5, 'Coat Roughness': .1})); rl = rl.m
himl = monster('stjarnor', '#101a3a', r=.6, grundmat='matt', nott=.35)
def V(m, b_, h, p, rot): return kort(b_, h, p, m, rot, 0)
sk = []
for sx in (-1, 1):
    sk.append(lada(.03, .86, 1.72, (sx * .53, Y, .96), rl, .004)); q = V(himl, .84, 1.68, (sx * .5135, Y, .96), (90, 0, -sx * 90)); sk.append(q)
    sk.append(lada(.02, .90, .10, (sx * .54, Y, .05), gg, .006)); sk.append(lada(.145, .035, 1.70, (sx * .4775, fram + .02, .95), rl, .006)); sk.append(ram(.055, 1.56, .022, .014, gg, (sx * .4775, fram + .002, .95)))
    for yy in (fram + .0, Y + .44): sk.append(lagg(svarv([(0, 0), (.034, 0), (.036, .03), (.022, .05), (.026, .09), (.021, .5), (.020, 1.2), (.025, 1.60), (.021, 1.63), (.034, 1.66), (.036, 1.70), (0, 1.70)], gg, 24, 3), (sx * .565, yy, .10)))
    for zz in (.55, 1.35): sk.append(cyl(.010, .10, (sx * .402, fram - .008, zz), ms, seg=20, fas=.002))
sk.append(lada(1.06, .025, 1.72, (0, Y + .44, .96), rl, .004)); sk.append(V(himl, 1.02, 1.68, (0, Y + .426, .96), (90, 0, 0))); sk.append(lada(1.06, .86, .03, (0, Y, 1.80), rl, .004)); sk.append(V(himl, 1.0, .84, (0, Y, 1.784), (180, 0, 0)))
sk.append(lada(1.10, .03, .10, (0, fram + .005, .05), rl, .006)); sk.append(V(monster('panel', '#7d0d10', nott=.4), 1.02, .092, (0, fram - .0112, .05), (90, 0, 0))); sk.append(lada(1.14, .05, .02, (0, fram - .005, .108), gg, .006)); sk.append(lada(1.06, .03, .10, (0, Y + .44, .05), rl, .006))
for i, (d, z, h) in enumerate(((.02, 1.815, .03), (.05, 1.845, .03), (.075, 1.872, .024))): sk.append(lada(1.10 + 2 * d, .90 + 2 * d, h, (0, Y, z), gg if i != 1 else rl, .008))
# krön: välvd skylt med fenix
N = 40; w = .56; top = lambda x: .045 + .215 * math.cos(pi * x / (2 * w)) ** .8 + .02 * abs(math.sin(3 * pi * x / (2 * w)))
vs = []; uv = []
for i in range(N + 1):
    x = -w + 2 * w * i / N
    for z in (0, top(x)):
        for y in (-.015, .015): vs.append((x, y, z))
kr = obj(vs, [f for i in range(N) for f in ((4 * i, 4 * i + 4, 4 * i + 6, 4 * i + 2), (4 * i + 1, 4 * i + 3, 4 * i + 7, 4 * i + 5), (4 * i + 2, 4 * i + 6, 4 * i + 7, 4 * i + 3))], rl, mjuk=False); sk.append(lagg(kr, (0, fram + .02, 1.884)))
sk.append(ror([(-w + 2 * w * i / N, 0, top(-w + 2 * w * i / N)) for i in range(N + 1)], .014, gg, 12, 1)); lagg(sk[-1], (0, fram + .02, 1.884))
fx = M('fenixguld'); t = fx.n('TexImage', image=bild('fenix', False)); fx.satt(t.inputs[0], fx.co('UV')); tr = fx.n('BsdfTransparent'); mx = fx.n('MixShader'); fx.satt(mx.inputs[0], t.outputs[0]); fx.satt(mx.inputs[1], tr.outputs[0]); fx.satt(mx.inputs[2], fx.p('#e0aa45', .28, 1.0, normal=fx.bump(t.outputs[0], .5, .004))); fx.ut(mx.outputs[0]); fx = fx.m
sk.append(V(fx, .30, .30, (0, fram + .003, 2.005), (90, 0, 0)))
lampa = glod('#ffb45c', 9)
for i in range(11): x = -.50 + .1 * i; sk.append(klot(.0115, (x, fram - .004, 1.884 + top(x) - .012 - .004), lampa if i != 7 else enkel('#6b5a48', .1), seg=12))
# dörrar
for sx in (-1, 1):
    d = [lada(.395, .024, 1.62, (sx * -.1975, 0, 0), rl, .004), V(monster('dorr', '#8c0f13', nott=.45), .385, 1.60, (sx * -.1975, -.0125, 0), (90, 0, 0)), V(himl, .375, 1.58, (sx * -.1975, .0125, 0), (90, 0, 180)), ram(.33, 1.55, .024, .010, gg, (sx * -.1975, .012, 0), (0, 0, 180)), klot(.017, (sx * -.36, -.035, .02), ms), cyl(.006, .03, (sx * -.36, -.012, .02), ms, (90, 0, 0))]
    d = samla(d, 'dorr'); lagg(d, (sx * .402, fram - .002, .945), (0, 0, sx * 106)); sk.append(None)
# golvplattan: egna bräder, mässingskant och springa
plk = tra('#2b1a10', '#6d4a2c', 1.4, 'y', .5, .5, .3)
for i in range(7): lada(.127, .76, .03, (-.387 + .129 * i, Y, .098), plk, .003)
for a in ((.94, .012, 0, -.392), (.94, .012, 0, .392), (.012, .80, -.464, 0), (.012, .80, .464, 0)): lada(a[0], a[1], .034, (a[2], Y + a[3], .099), ms, .002)
for x in (-.42, .42):
    for y in (-.35, .35): cyl(.012, .004, (x, Y + y, .1125), ms, seg=20, fas=.001)
for a in ((1.03, .034, 0, -.424), (1.03, .034, 0, .424), (.030, .86, -.500, 0), (.030, .86, .500, 0)): lada(a[0], a[1], .02, (a[2], Y + a[3], .101), rl, .003)
yta(-.52, .52, Y - .44, Y + .44, .04, enkel('#000000', 1))
# spaken på höger innervägg
kx = .5075; lada(.012, .12, .30, (kx - .004, Y + .02, .62), jn, .004); V(tryck('spak', .35), .10, .235, (kx - .0112, Y + .02, .62), (90, 0, -90))
lada(.004, .018, .15, (kx - .012, Y + .02, .62), enkel('#050404', .8), .001); ror([(kx - .012, Y + .02, .62), (kx - .05, Y + .02, .645), (kx - .10, Y + .02, .685), (kx - .125, Y + .02, .70)], .0075, stal(.2), 14, 5); klot(.021, (kx - .137, Y + .02, .709), enkel('#7a0f10', .15, **{'Coat Weight': .5})); cyl(.012, .02, (kx - .024, Y + .02, .62), ms, (0, 90, 0))
ror([(kx - .02, Y - .035, .655), (kx - .035, Y + .02, .652), (kx - .02, Y + .075, .655)], .0045, ms, 10, 6); ror([(kx - .02, Y + .075 + .010 * math.sin(i * pi / 6), .655 - .010 + .010 * math.cos(i * pi / 6)) for i in range(13)], .0018, stal(), 8, 1)
# svärden
for nr, sx, z, vin in ((1, -1, 1.43, 2), (2, -1, 1.18, -3), (3, -1, .93, 2.5), (5, 1, 1.23, 3), (6, 1, 1.00, -2), (7, 1, .77, 2)):
    lagg(svard(nr), (sx * .705, Y - .03, z), (0, vin * sx, 0 if sx < 0 else 180))
for sx, z in ((-1, 1.43), (-1, 1.18), (-1, .93), (1, 1.46), (1, 1.23), (1, 1.00), (1, .77)):
    for xx, k in ((sx * .5465, 1), (sx * .512, 1)): lada(.004, .034, .13, (xx, Y - .03, z), ms, .0015); lada(.006, .010, .085, (xx, Y - .03, z), enkel('#030202', .9), 0)
for i, (sx, z) in enumerate(((-1, 1.43), (-1, 1.18), (-1, .93), (1, 1.46), (1, 1.23), (1, 1.00), (1, .77))):  # springans nummer
    lagg(bokstav(str(i + 1), .074, .0014, bas.snitt('playfair-display', 700), enkel('#f3d793', .4)), (sx * .5458, Y - .125, z), (90, 0, sx * 90))
# gummiblåsan i bakre vänstra hörnet
def klibb(namn, fn, w=512, h=512, farg='#7d0406', mork='#2c0102', rr=.06, tj=.5):
    """Tjock röd vätska: fn(u,v) -> fält, 0,5 är kanten"""
    v, u = np.mgrid[0:h, 0:w]; f = fn((u + .5) / w, (v + .5) / h); a = np.clip((f - .485) / .022, 0, 1); d = np.clip((f - .5) / .5, 0, 1) ** .5
    px = np.ones((h, w, 4), np.float32); px[..., 0] = a; px[..., 1] = d; px[..., 2] = 0; im = bpy.data.images.new(namn, w, h, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; im.pixels.foreach_set(px.ravel()); im.update(); im.pack()
    m = M(namn); t = m.n('TexImage', image=im); m.satt(t.inputs[0], m.co('UV')); q = m.n('SeparateColor', i={0: t.outputs[0]}).outputs; n = m.brus(m.co(), 30, 5, .6); damm = m.ramp(m.brus(m.co(), 90, 5, .7), (.62, 0.0), (.72, .4))
    p = m.p(m.mix(damm, m.mix(q[1], farg, mork), '#5a2a22'), rr, normal=m.bump(m.math('ADD', q[1], m.math('MULTIPLY', n, .06)), tj, .006), spec=.6, **{'Coat Weight': .7, 'Coat Roughness': .03}); tr = m.n('BsdfTransparent'); mx = m.n('MixShader'); m.satt(mx.inputs[0], q[0]); m.satt(mx.inputs[1], tr.outputs[0]); m.satt(mx.inputs[2], p); return m.ut(mx.outputs[0])
def brusf(u, v, k, fro=0):
    r = np.random.default_rng(fro); o = np.zeros_like(u)
    for i in range(14): a = r.uniform(0, 2 * pi); kk = k * r.uniform(.5, 2.4); o += np.sin((u * math.cos(a) + v * math.sin(a)) * kk * 2 * pi + r.uniform(0, 6)) / (kk / k + .4)
    return o / 9
def pol(u, v, cx, cy, rx, ry): return np.exp(-(((u - cx) / rx) ** 2 + ((v - cy) / ry) ** 2) * math.log(2))
kort(.34, .26, (-.34, Y + .27, .1145), klibb('kl1', lambda u, v: np.maximum(pol(u, v, .42, .55, .30, .26), pol(u, v, .74, .3, .13, .10)) + .08 * brusf(u, v, 3, 2)), (0, 0, 15), 0)
gm = M('gummi'); c = gm.co(); n = gm.brus(c, 40, 6); gm = gm.ut(gm.p(gm.mix(gm.ramp(gm.brus(c, 11, 5), (.45, 0.0), (.6, 1.0)), '#8a4a34', '#4d0a0a'), .32, normal=gm.bump(n, .2, .002), **{'Coat Weight': .35, 'Coat Roughness': .12}))
def blasa():
    # päronformad gummiblåsa, hopfallen: liggande längs +x, halsen åt +x
    def f(x, y, z, a):
        t = (z + .10) / .20; v = noise.noise((x * 22, y * 22, z * 16)) ; ve = abs(math.sin(z * 55 + 5 * v)) * .10 + .30 * v; k = 1 + ve * (1 - .6 * t); X_, Y_, Z_ = z, x * 1.10 * k, y * .46 * k
        Z_ -= .016 * math.exp(-((X_ + .02) / .035) ** 2 - (Y_ / .030) ** 2); return (X_, Y_, max(Z_, -.020 + .003 * v))
    kr = svarv([(0, -.105), (.030, -.102), (.058, -.080), (.070, -.045), (.066, -.005), (.050, .035), (.030, .062), (.018, .082), (.0155, .105), (.0155, .118), (0, .118)], gm, 120, 10, f)
    o = [kr, cyl(.0185, .010, (.092, 0, 0), stal(.3), (0, 90, 0), 30, .002), lada(.012, .010, .016, (.097, 0, .020), stal(.3), .002), cyl(.0035, .022, (.097, -.011, .022), stal(.3), (-90, 0, 0), 12)]
    # revan: en mörk flik med uppvikta kanter
    q = [Vector((-.055 + .012 * k, -.012 + .010 * math.sin(k * 1.3), 0)) for k in range(7)]
    for sg in (-1, 1): o.append(ror([(v.x, v.y + sg * .006 * math.sin(pi * k / 6), .0215 + .004 * math.sin(pi * k / 6) + .002 * math.sin(k * 2)) for k, v in enumerate(q)], lambda t: .0016 + .0016 * math.sin(pi * t), gm, 8, 5))
    o.append(obj([(v.x, v.y + sg * .006 * math.sin(pi * k / 6), .0222) for k, v in enumerate(q) for sg in (-1, 1)], [(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(6)], enkel('#120202', .3, **{'Coat Weight': .6}), False)); return samla(o, 'blasa')
lagg(blasa(), (-.325, Y + .255, .137), (0, 0, -22), 1.18)
ror([(-.215, Y + .211, .137), (-.17, Y + .185, .135), (-.10, Y + .175, .124), (-.02, Y + .22, .122), (.01, Y + .31, .123)], .0095, enkel('#b59a78', .3, **{'Coat Weight': .3}), 18, 8); lagg(svarv([(0, 0), (.014, 0), (.016, .012), (.012, .022), (.008, .024), (.008, .04), (0, .04)], svartplat, 24, 0), (.012, Y + .315, .123), (0, 90, 82))
for x, y, r in ((.18, -.12, .013), (.27, -.02, .007), (.05, -.22, .009), (.22, .16, .006)): kort(r * 2.4, r * 2.2, (x, Y + y, .1142), klibb(f'st{x}', lambda u, v: pol(u, v, .5, .5, .34, .30) + .05 * brusf(u, v, 3, 5), 64, 64, '#2a0605', '#1a0403', .5, .1), (0, 0, x * 300), 0)
pj = cyl(.0065, .0006, (-.13, Y + .345, .1150), enkel('#17a05a', .12, .9), (6, 4, 0), 24, .0001); ror([(-.215, Y + .335, .1155), (-.155, Y + .365, .1160)], .0011, enkel('#d8b27a', .7), 8, 1)
P['skapet'] = (0, fram, 1.18)

# ---------- Spillet ----------
def spill(u, v):
    x = (u - .5) * 1.5; y = v * 1.62; f = pol(x, y, .02, 1.50, .33, .16)
    for (pts, br) in (([(.02, 1.45), (.05, 1.1), (-.03, .82), (.03, .52), (-.02, .26), (.02, .14)], .075), ([(-.18, 1.45), (-.24, 1.18), (-.20, .98), (-.26, .80)], .036), ([(.22, 1.45), (.27, 1.22), (.24, 1.08)], .036), ([(.04, .95), (.16, .78), (.19, .60)], .026)):
        k = kurva(pts, 10); d = np.full_like(x, 9.0)
        for i, (a, c) in enumerate(k): d = np.minimum(d, np.hypot(x - a, y - c) / (br * (1 + .16 * math.sin(i * .7) + .10 * math.sin(i * 1.9 + 1)) * (1.15 if i > len(k) - 6 else 1)))
        f = np.maximum(f, np.exp(-d * d * math.log(2)))
    r = random.Random(5)
    for _ in range(26): a, c, q = r.gauss(0, .28), r.uniform(.05, 1.55), r.uniform(.004, .017); f = np.maximum(f, np.exp(-(np.hypot(x - a, y - c) / q) ** 2 * math.log(2)))
    return f + .07 * brusf(u, v, 7, 3) * (f > .2)
kort(1.5, 1.62, (0, fram - .81 + .02, .0032), klibb('spill', spill, 1200, 1296, '#8e0508', '#360203'), (0, 0, 0), 0); P['spillet'] = (.02, fram - .85, 0)
# avtryck av en halv sula, nästan bortgnidet
def sula(u, v):
    x = (u - .5) * .10; y = v * .16; f = np.minimum(pol(x, y, 0, .085, .042, .068) * 1.3, 1); r = (np.sin(y * 2 * pi / .011 + 8 * x * 10) > -.1) * 1.0; return f * r * np.clip(.62 + .5 * brusf(u, v, 6, 9), 0, 1)
kort(.10, .16, (.50, fram - .27, .0035), klibb('sula', sula, 256, 410, '#64170f', '#4a0f0a', .7, .05), (0, 0, 160), 0)
gul = enkel('#e9b90f', .5)
for i, (x, y, r) in enumerate(((-.72, fram - .22, 12), (.42, fram - 1.05, -10), (.70, fram - .30, -16))):
    q = [lada(.11, .003, .12, (0, -.028, .055), gul, .001, (-27, 0, 0)), lada(.11, .003, .12, (0, .028, .055), gul, .001, (27, 0, 0)), kort(.095, .095, (0, -.0305, .055), tryck(f'skylt{i + 1}', .5), (63, 0, 0), 0)]; lagg(samla(q, 'skylt'), (x, y, 0), (0, 0, r))

# ---------- Teknikerns bord ----------
gr = bas.enkel('#8d9296', .4); bp = Vector((1.98, 2.55, 0)); br_ = -38
def bord():
    o = [lada(1.30, .60, .028, (0, 0, .726), enkel('#b9bcbc', .5), .008), lada(1.31, .61, .016, (0, 0, .720), svartplat, .006)]
    for sx in (-1, 1):
        for yy in (-.24, .24): o.append(ror([(sx * .50, yy, .71), (sx * .60, yy, .0)], .013, gr, 14, 1)); o.append(cyl(.017, .02, (sx * .60, yy, 0), svartplat, seg=20))
        o.append(ror([(sx * .575, -.24, .18), (sx * .575, .24, .18)], .010, gr, 12, 1)); o.append(ror([(sx * .51, 0, .62), (sx * .15, 0, .71)], .008, gr, 12, 1))
    return samla(o, 'bord')
def pa(o, x, y, z=.740, rz=0, rx=0, ry=0):
    a = rad(br_); q = bp + Vector((x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a), z)); return lagg(o, q, (rx, ry, br_ + rz))
pa(bord(), 0, 0, 0); pp = enkel('#e7e2d6', .85)
v_ = yta(-.60, .56, -.24, .21, 0, pp, 40, 14, lambda x, y: .002 + .003 * noise.noise((x * 5, y * 5, 1)) + .010 * max(0, abs(x) - .5) ** 1.0); pa(v_, 0, 0)
sv6 = samla([svard(6, blodig=True)], 'sv6'); sv6.data.transform(Matrix.Rotation(-pi / 2, 4, 'X')); pa(sv6, -.27, -.03, .766, 3)
def pase(x, y, ov): 
    e = min(1, min(.60 - abs(x), .145 - abs(y)) / .05); mitt = math.exp(-((y / .05) ** 2)) * (1 if x > -.24 else math.exp(-((x + .24) / .05) ** 2)); fat = math.exp(-((x + .27) ** 2 + (y * .55) ** 2) / .006); return .002 + max(0, e) * (.021 * max(mitt, fat, .25) if ov else .001) + (.0045 * noise.noise((x * 9, y * 14, 3)) + .002 * noise.noise((x * 30, y * 30, 3))) * max(0, e) * (1 if ov else .2)
o1 = yta(-.60, .60, -.145, .145, 0, plast(), 150, 50, lambda x, y: pase(x, y, 1) + .012 * (abs(x) < .59)); pa(o1, .03, -.03, .745, 3); pa(lada(1.2, .012, .003, mat=enkel('#b01717', .5)), .03, .125, .752, 3)
pa(kort(.15, .07, (0, 0, 0), tryck('paseetikett', .5), tjock=.001), .30, .03, .788, 5)
lin_ = lada(.30, .028, .003, mat=enkel('#e8e6dc', .5)); pa(lin_, -.05, -.225, .744, 1)
for i in range(31): pa(lada(.0012, .010 if i % 5 else .018, .0006, mat=svartplat, fas=0), -.05 - .145 + i * .00966, -.225 + (.005 if i % 5 else .001), .7462, 1)
kam = samla([lada(.13, .07, .085, (0, 0, .0425), enkel('#141414', .5), .014, seg=4), lada(.05, .05, .03, (0, 0, .097), enkel('#141414', .5), .010, seg=3), lagg(svarv([(0, 0), (.036, 0), (.036, .05), (.032, .055), (.032, .07), (.028, .072), (.024, .062), (0, .060)], enkel('#101010', .35), 40, 0), (0, -.035, .045), (90, 0, 0)), lagg(svarv([(0, 0), (.024, 0), (.018, .006), (0, .009)], enkel('#10101a', .03), 32, 5), (0, -.094, .045), (90, 0, 0)), cyl(.009, .008, (.045, 0, .085), stal(), seg=20)], 'kamera'); pa(kam, .50, .19, .742, -25)
pa(lada(.24, .12, .075, mat=enkel('#2f6f9e', .6), fas=.003), -.46, .20, .779, 8); pa(lada(.10, .035, .002, mat=enkel('#0b0b0b', .9), fas=0), -.46, .20, .8172, 8); hs = klot(.03, (0, 0, 0), enkel('#4c62b8', .5), (1.5, .8, .7), .6, 40); pa(hs, -.45, .20, .832, 30)
# arbetslampa på stativ
lp = Vector((2.95, 3.35, 0)); 
for i in range(3): a = i * 2 * pi / 3; ror([(lp.x + .33 * math.cos(a), lp.y + .33 * math.sin(a), .01), (lp.x, lp.y, .55)], .010, gr, 12, 1)
cyl(.012, 1.75, (lp.x, lp.y, .2), gr); al = Vector((lp.x, lp.y, 1.98)); mal = Vector((1.9, 2.4, .75)); d = (mal - al).normalized(); q = d.to_track_quat('-Y', 'Z').to_euler(); r3 = tuple(math.degrees(a) for a in q)
lagg(samla([lada(.34, .06, .20, (0, .02, 0), enkel('#c99a12', .5), .01), kort(.30, .165, (0, -.0115, 0), glod('#fff1dc', 7), (90, 0, 0), 0), ram(.30, .165, .012, .01, svartplat, (0, -.010, 0))], 'arbetslampa'), al, r3)
ljus('AREA', al + d * .05, mal, 15, '#fff0dc', .28, .16, spridning=120, syns=False); P['svardet'] = tuple(bp + Vector((0, 0, .78)))

# ---------- Inspicientpulten ----------
px, py, pr = -3.42, .02, 74
def pult():
    o = []; W = tra('#3a2414', '#7d5430', 1.2, 'z'); Wx = tra('#3a2414', '#7d5430', 1.2)
    for sx in (-1, 1): o.append(obj([(sx * .48 + a, y, z) for a in (-.014, .014) for y, z in ((-.27, 0), (.27, 0), (.27, 1.30), (.10, 1.30), (.10, 1.06), (-.27, .93))], [(0, 1, 2, 3, 4, 5), (11, 10, 9, 8, 7, 6)] + [(i, 6 + i, 6 + (i + 1) % 6, (i + 1) % 6) for i in range(6)], W, mjuk=False)); ratt_platt(o[-1])
    o += [lada(.95, .40, .022, (0, -.085, .985), Wx, .004, (19.3, 0, 0)), lada(.95, .02, .30, (0, .11, 1.16), Wx, .003), lada(1.0, .22, .022, (0, .185, 1.305), Wx, .006), lada(.95, .02, .88, (0, -.24, .46), W, .003), lada(.95, .03, .030, (0, -.268, .935), Wx, .006)]
    for x in (-.235, .235): o.append(ram(.36, .60, .03, .012, W, (x, -.25, .47)))
    pl = jarn('#23272a', .5, .4); o.append(lada(.86, .012, .22, (0, .095, 1.165), pl, .004))
    for i in range(8):
        x = -.36 + i * .072; o.append(cyl(.011, .008, (x, .089, 1.115), ms, (90, 0, 0), 20, .002)); o.append(ror([(x, .085, 1.115), (x, .062, 1.115 + (.014 if i % 3 else -.014))], .0035, stal(), 8, 1))
        f = ['#1c3f1e', '#ffb03a', '#3a1210', '#1c3f1e', '#ffb03a', '#3a1210', '#3a1210', '#49d26a'][i]; o.append(cyl(.013, .006, (x, .089, 1.165), ms, (90, 0, 0), 20, .001)); o.append(klot(.009, (x, .082, 1.165), glod(f, 5) if i in (1, 4, 7) else enkel(f, .15), seg=14)); o.append(lada(.050, .002, .018, (x, .0885, 1.205), enkel('#e4dcc4', .7), 0))
    o.append(cyl(.036, .02, (.30, .089, 1.165), enkel('#8b1414', .25), (90, 0, 0), 36, .005)); o.append(cyl(.044, .010, (.30, .090, 1.165), ms, (90, 0, 0), 36, .003)); return samla(o, 'pult')
pp_ = Vector((px, py, 0))
def pap(o, x, y, z, rot=(0, 0, 0)):
    a = rad(pr); q = pp_ + Vector((x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a), z)); M_ = Matrix.Rotation(a, 4, 'Z') @ b.Euler(tuple(rad(v) for v in rot)).to_matrix().to_4x4(); return lagg(o, q, tuple(math.degrees(v) for v in M_.to_euler()))
pap(pult(), 0, 0, 0); top_ = lambda y: .996 + (y + .085) * math.tan(rad(19.3)) + .003
pap(kort(.25, .35, (0, 0, 0), tryck('korschema', .75), tjock=.0006), -.10, -.093, top_(-.093) + .004, (19.3, 0, 2.5)); pap(kort(.21, .297, (0, 0, 0), enkel('#ddd6c2', .8), tjock=.0006), -.112, -.099, top_(-.099) + .0008, (19.3, 0, 5.5))
pap(samla([lada(.10, .03, .006, (0, 0, .003), ms, .002), cyl(.008, .09, (-.045, .008, .010), ms, (0, 90, 0), 16)], 'klamma'), -.10, .075, top_(.075) + .004, (19.3, 0, 2.5))
pen = samla([lagg(cyl(.0038, .15, mat=enkel('#a5231c', .4), seg=6), (0, 0, 0), (0, 90, 0)), lagg(cyl(.0038, .02, mat=enkel('#d8b688', .7), seg=12, r2=.0006), (.15, 0, 0), (0, 90, 0))], 'penna'); pap(pen, .10, -.17, top_(-.17) + .006, (19.3, 0, 35))
pap(telefon(enkel('#0e0d0d', .14, **{'Coat Weight': .5})), .30, -.04, top_(-.04) - .012, (14, 0, -10))
pap(kort(.15, .21, (0, 0, 0), tryck('internlista', .8), tjock=.0006), .605, -.02, 1.02, (90, 0, 25)) if 0 else pap(kort(.125, .175, (0, 0, 0), tryck('internlista', .8), tjock=.0006), -.365, -.085, top_(-.085) + .003, (19.3, 0, 6))
term = samla([lagg(svarv([(0, 0), (.045, 0), (.047, .01), (.047, .20), (.040, .225), (.036, .23), (0, .23)], enkel('#1f4a3a', .35, .2), 40, 0), (0, 0, 0)), lagg(svarv([(0, 0), (.040, 0), (.040, .055), (.036, .06), (0, .06)], stal(.25), 40, 0), (0, 0, .228))], 'termos'); pap(term, -.36, .19, 1.316)
kopp = svarv([(0, .004), (.026, .004), (.030, .01), (.036, .06), (.038, .085), (.0355, .085), (.033, .055), (.027, .014), (0, .012)], enkel('#d9d2c0', .2, **{'Coat Weight': .4}), 40, 4); pap(kopp, -.24, .17, 1.316)
pap(samla([cyl(.05, .015, mat=svartplat), ror([(0, 0, .01), (0, .02, .16), (0, -.02, .30), (0, -.13, .345), (0, -.20, .32)], .006, ms, 12, 10), lagg(svarv([(.012, .06), (.02, .055), (.045, .02), (.060, 0), (.058, 0), (.043, .02), (.018, .052)], enkel('#1b4a36', .3, .2), 40, 4), (0, -.215, .275), (-14, 0, 0))], 'lampa'), .12, .19, 1.316)
def varp(x, y, z): a = rad(pr); return pp_ + Vector((x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a), z))
lagg(klot(.018, (0, 0, 0), glod('#ffd08a', 25)), varp(.12, -.03, 1.60)); ljus('POINT', varp(.12, -.035, 1.578), w=4.5, farg='#ffc47e', stl=.02, syns=False)
sto = samla([cyl(.17, .035, (0, 0, .66), mahog)] + [ror([(.10 * math.cos(a), .10 * math.sin(a), .66), (.20 * math.cos(a), .20 * math.sin(a), 0)], .014, mahog, 12, 1) for a in (.8, 2.4, 3.9, 5.5)] + [ror([(.165 * math.cos(a), .165 * math.sin(a), .22) for a in np.linspace(0, 2 * pi, 33)], .008, mahog, 8, 1)], 'stol'); lagg(sto, (-3.55, -.78, 0)); P['pulten'] = tuple(varp(0, -.1, 1.08))

# ---------- Pianot på scenen ----------
pi0 = Vector((2.82, -.42, 0))
def pip(o, x, y, z, rot=(0, 0, 0), a=-90): 
    a = rad(a); q = pi0 + Vector((x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a), z)); M_ = Matrix.Rotation(a, 4, 'Z') @ b.Euler(tuple(rad(v) for v in rot)).to_matrix().to_4x4(); return lagg(o, q, tuple(math.degrees(v) for v in M_.to_euler()))
pip(piano(lack('#0c0a0a', .10, .5)), 0, 0, 0); pip(kort(.50, .375, (0, 0, 0), tryck('noter', .8), tjock=.001, boj=.012), .0, -.093, 1.075, (78, 0, 0)); lagg(pall(lader('#3a1411'), mahog), (2.02, -.48, 0))
metr = samla([ratt_platt(obj([(-.055, -.055, 0), (.055, -.055, 0), (.055, .055, 0), (-.055, .055, 0), (-.022, -.022, .20), (.022, -.022, .20), (.022, .022, .20), (-.022, .022, .20)], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mahog, False)), klot(.012, (0, 0, .205), ms), lada(.003, .002, .15, (.004, -.047, .10), stal(), 0, (12, 6, 0)), lada(.012, .006, .014, (.010, -.042, .13), ms, .002, (12, 6, 0))], 'metronom'); pip(metr, .52, .12, 1.284, (0, 0, 15))
pip(samla([cyl(.055, .018, mat=ms), ror([(0, 0, .01), (0, .01, .12), (0, -.05, .20), (0, -.13, .215)], .006, ms, 12, 8), lada(.26, .05, .035, (0, -.15, .205), ms, .015, (12, 0, 0))], 'pianolampa'), -.12, .10, 1.284); ljus('AREA', tuple(pi0 + Vector((-.07, .12, 1.468))), tuple(pi0 + Vector((-.20, .05, 1.0))), 5, '#ffc98a', .22, .03, syns=False); P['pianot-scen'] = tuple(pi0 + Vector((-.1, 0, 1.05)))

# ---------- Kulissen: skor, kanin, rekvisita ----------
def sko(sid=1):
    """Silverfärgad scensko med klack, tå mot -y"""
    vs = []; N = 46; K = 22
    for i in range(N + 1):
        t = i / N; y = .115 - .235 * t; bredd = .026 + .016 * math.sin(pi * min(1, max(0, (t - .28) / .9))) ** 1.0 * 1.0 - .002 * math.sin(pi * min(1, t / .5)); bredd *= (1 - max(0, (t - .84) / .16) ** 2.2 * .93) * (1 - max(0, (.09 - t) / .09) ** 2 * .75); h = .062 * (1 - ss1(.12, .66, t)) + .004
        opp = .054 - .006 * t if t < .30 else (.054 - .006 * .3) * (1 - ss1(.30, .56, t)) + (.034 - .018 * max(0, (t - .6) / .4)) * ss1(.30, .56, t); half = 1.0 - (.42 * (1 - ss1(.52, .64, t)) if t > .09 else .42 * t / .09 * .6)
        for k in range(K + 1): a = pi * (k / K * 2 - 1) * half; x = math.sin(a) * bredd * (1.0 + .06 * math.cos(a)); z = h + opp * (1 - math.cos(a)) / 2 if False else h + opp * (0.5 - .5 * math.cos(a)) ** .8; vs.append((x + .006 * sid * math.sin(pi * t), y, z))
    m = M('silver'); c = m.co(); vo = m.n('TexVoronoi', i={'Vector': c, 'Scale': 420}); gl = m.ut(m.p(m.mix(m.ramp(vo.outputs[0], (0, 1.0), (.5, 0.0)), '#8d8a92', '#e6e2ea'), .22, .85, normal=m.bump(vo.outputs[1], .8, .002)))
    u = obj(vs, [(i * (K + 1) + k, i * (K + 1) + k + 1, (i + 1) * (K + 1) + k + 1, (i + 1) * (K + 1) + k) for i in range(N) for k in range(K)], gl); mod(u, 'SOLIDIFY', thickness=.0022, offset=1)
    kl = lagg(svarv([(0, 0), (.0085, 0), (.0085, .006), (.009, .03), (.016, .052), (.021, .066), (0, .070)], gl, 24, 4), (0, .092, 0), (4, 0, 0)); rem = ror([(-.027, .040, .100), (-.030, .020, .112), (-.012, .004, .122), (.012, .004, .122), (.030, .020, .112), (.027, .040, .100)], .0032, gl, 10, 8); return samla([u, kl, rem, klot(.006, (.030, .018, .112), stal(.1), seg=12)], 'sko')
def ss1(a, b_, x): t = min(1, max(0, (x - a) / (b_ - a))); return t * t * (3 - 2 * t)
sh = sko(); lagg(sh, (-1.86, 2.22, 0), (0, 0, 55)); s2 = sko(-1); s2.data.transform(Matrix.Rotation(rad(84), 4, 'Y')); lagg(s2, (-2.36, 1.93, .044), (0, 0, -70))
kista = Vector((-2.38, 2.72, 0))
def kistan():
    o = [lada(.78, .46, .36, (0, 0, .20), monster('panel', '#1c3a5c', nott=.8), .006), lada(.80, .48, .06, (0, 0, .41), tra('#20384f', '#33587a', 1), .01)]; lb = lader('#4a2c18')
    for x in (-.39, -.13, .13, .39): o.append(lada(.035, .475, .375, (x * .985, 0, .20), jn, .003))
    for x in (-.26, .26): o.append(lada(.04, .49, .44, (x, 0, .222), lb, .003)); o.append(lada(.055, .012, .06, (x, -.246, .33), ms, .003))
    for i in (-1, 1):
        for y in (-.22, .22): o.append(klot(.018, (i * .385, y, .435), ms))
    o.append(lada(.09, .012, .09, (0, -.242, .37), ms, .004)); o.append(cyl(.008, .016, (0, -.236, .355), svartplat, (90, 0, 0))); return samla(o, 'kista')
lagg(kistan(), kista, (0, 0, 38))
# plyschkaninen
def kanin():
    pl = M('plysch'); c = pl.co(); n = pl.brus(c, 60, 6, .7); L = lin('#d8cdb8'); pl = pl.ut(pl.p(pl.mix(pl.brus(c, 7, 4), '#b9ab92', '#efe7d6'), .95, normal=pl.bump(n, .9, .006), **{'Sheen Weight': .6, 'Sheen Roughness': .5})); ro = enkel('#c98a86', .9); o = [klot(.085, (0, 0, .085), pl, (1, .9, 1.05), .12, 40), klot(.060, (0, -.022, .205), pl, (1, 1.0, .95), .10, 40), klot(.028, (0, -.070, .190), pl, (1.1, .8, .8), .1, 24)]
    for s in (-1, 1):
        o += [klot(.040, (s * .055, -.075, .035), pl, (.75, 1.35, .7), .1, 24), klot(.026, (s * .070, -.050, .125), pl, (.8, 1.0, 1.7), .1, 24, (35, 0, 0)), klot(.008, (s * .028, -.074, .218), enkel('#0a0806', .05), seg=16)]
        e = [(s * .025, -.01, .25), (s * .036, -.005, .31), (s * (.060 if s > 0 else .045), -.012, .365), (s * (.105 if s > 0 else .05), -.03, .385 if s > 0 else .42)]; o.append(ror(e, lambda t: .010 + .011 * math.sin(pi * (.12 + .8 * t)), pl, 20, 8)); o[-1].data.transform(Matrix.Scale(1, 4)); o.append(ror([(x, y - .012, z) for x, y, z in e[1:]], lambda t: .003 + .008 * math.sin(pi * (.12 + .8 * t)), ro, 12, 8))
    o.append(klot(.0085, (0, -.094, .200), ro, (1.3, .7, .9), seg=16)); o.append(klot(.03, (0, .085, .06), pl, (1, 1, 1), .2, 24)); k = samla(o, 'kanin')
    q = bpy.context.view_layer.objects.active = k; k.modifiers.new('har', 'PARTICLE_SYSTEM'); ps = k.particle_systems[0].settings; ps.type = 'HAIR'; ps.count = 2600 if SNABB else 9000; ps.hair_length = .009; ps.hair_step = 3; ps.child_type = 'INTERPOLATED'; ps.rendered_child_count = 6; ps.child_percent = 1; ps.roughness_2 = .02; ps.clump_factor = .3; ps.root_radius = .25; ps.tip_radius = .05; ps.radius_scale = .004; ps.use_modifier_stack = False
    return k
try: kn = kanin()
except Exception as e: print('KANIN', e); raise
lagg(kn, kista + Vector((.05, .0, .44)), (0, 0, 28), 1.38)
hatt = samla([lagg(svarv([(0, .15), (.085, .15), (.092, .147), (.086, .09), (.082, .01), (.10, .001), (.135, .004), (.142, .012), (.138, .009), (.10, .006), (.080, .012), (.080, .14), (0, .14)], enkel('#0c0b0c', .28, **{'Sheen Weight': .4}), 64, 4), (0, 0, 0)), lagg(svarv([(.0842, .012), (.0855, .012), (.0868, .05), (.0852, .05)], rod, 64, 0), (0, 0, 0))], 'hatt'); lagg(hatt, kista + Vector((-.24, -.17, .44)), (0, 0, 0))
# kulissvägg: baksidan av en målad sida
duk = M('duk'); t = duk.n('TexImage', image=bild('schablon', False)); duk.satt(t.inputs[0], duk.co('UV')); c = duk.co(); n = duk.brus(c, 3, 7, .65); f = duk.mix(n, '#6f5f49', '#a8987a'); f = duk.mix(duk.math('MULTIPLY', t.outputs[0], duk.ramp(duk.brus(c, 30, 5), (.35, .2), (.6, .85))), f, '#1d1a18'); duk.ut(duk.p(f, .9, normal=duk.bump(duk.n('TexWave', i={'Vector': c, 'Scale': 120}).outputs[1], .2, .002)))
def sida(b_=1.5, h=3.2):
    o = [kort(b_, h, (0, 0, h / 2), duk.m, (90, 0, 0), .004)]
    for x in (-b_ / 2 + .035, b_ / 2 - .035): o.append(lada(.07, .024, h, (x, -.014, h / 2), furux, .003))
    for z in (.035, h * .36, h * .70, h - .035): o.append(lada(b_ - .14, .022, .07, (0, -.013, z), furu, .003))
    o.append(lada(.05, .02, 1.2, (-b_ * .28, -.026, h * .18), furux, .003, (0, 52, 0))); 
    return samla(o, 'sida')
lagg(sida(), (-3.25, 3.35, 0), (0, 0, 42)); lagg(sida(1.3, 3.0), (-3.95, 2.35, 0), (0, 0, 63))
for i in range(3): ror([(-2.86 + .1 * math.sin(a), 3.0, 1.52 - .012 * i + .1 * math.cos(a) - .1) for a in np.linspace(0, 2 * pi, 40)], .0035, stal(.12), 10, 1) if 0 else None
for i, (dx, rr) in enumerate(((0, .115), (.05, .115), (-.04, .115), (.01, .115))): lagg(ror([(rr * math.sin(a), 0, rr * math.cos(a)) for a in np.linspace(0, 2 * pi, 49)], .0038, stal(.1), 10, 1), (-3.05 + dx * .8, 3.09 + dx * .7 - .02 * i, 1.42), (0, 0, 42 + 8 * i))
kort(.62, .94, (-3.55, 2.42, .50), tryck('kortspel', .5), (82, 0, 55), .012); P['kulissen'] = (-2.12, 2.25, .14); 
sil = ['#b3121a', '#e0b12c', '#1c5b9c', '#2f8a4e']
for i, f in enumerate(sil): lagg(yta(0, .42, -.13, .13, 0, enkel(f, .3, **{'Sheen Weight': .5}), 30, 14, lambda x, y, i=i: .02 * noise.noise((x * 9 + i * 7, y * 12, i)) + .012 * math.sin(y * 50 + i) * (1 - x)), kista + Vector((.18 + .03 * i, .04 - .04 * i, .455 + .006 * i)), (0, 38 + 4 * i, -20 - 14 * i))

# ---------- Scenhuset ----------
for sx in (-1, 1): o = obj([(sx * X, -2.75, 0), (sx * X, 5.3, 0), (sx * X, 5.3, 8), (sx * X, -2.75, 8)], [(0, 1, 2, 3)], tegel('#54382c', '#33231d', '#1d1714', 'y'), False)
obj([(-X, 5.3, 0), (X, 5.3, 0), (X, 5.3, 8), (-X, 5.3, 8)], [(0, 1, 2, 3)], tegel('#54382c', '#33231d', '#1d1714', 'x'), False); obj([(-X, -2.75, 8), (X, -2.75, 8), (X, 5.3, 8), (-X, 5.3, 8)], [(0, 1, 2, 3)], tra('#0d0a08', '#251a12', 1, 'y'), False)
for i in range(9): lada(2 * X, .10, .22, (0, -2.3 + .9 * i, 7.6), tra('#1a110b', '#3a2718', 1), .006)
prw = tegel('#4a352c', '#2c201b', '#1a1512', 'x')
for sx in (-1, 1): lada(1.95, .30, 8, (sx * (3.5 + .975), -2.60, 4), prw, 0)
lada(7.0, .30, 3.7, (0, -2.60, 6.15), prw, 0)
drape((-5.2, 4.75), (5.2, 4.75), .02, 6.4, 22, .075, natt, fro=2)
drape((3.35, 2.25), (5.35, 2.05), .02, 6.4, 7, .07, svartsammet, fro=3); drape((-3.4, 1.15), (-5.35, .95), .02, 6.4, 7, .07, svartsammet, fro=4); drape((3.3, 4.0), (5.3, 3.8), .02, 6.4, 7, .07, svartsammet, fro=5); drape((-3.9, 4.2), (-5.3, 4.0), .02, 6.4, 5, .07, svartsammet, fro=6)
for sx in (-1, 1): drape((sx * 3.72, -2.18), (sx * 2.35, -2.18), .02, 4.75, 8, .085, rod, fro=7 + sx, samlad=(1.35, .42), nz=60); ror([(sx * 3.75, -2.25, 1.35), (sx * 3.45, -2.05, 1.27), (sx * 3.0, -2.05, 1.30), (sx * 2.96, -2.25, 1.36)], .022, gg, 14, 8)
drape((-3.75, -2.10), (3.75, -2.10), 3.75, 4.9, 16, .07, rod, 14, 9)
for i in range(150): cyl(.007, .10, (-3.72 + i * .05, -2.10 + .055 * math.sin(i * .67), 3.66), gg, seg=6, fas=.001)
for y, z0 in ((.55, 4.7), (3.0, 4.6)): drape((-5.3, y), (5.3, y), z0, 6.3, 20, .06, svartsammet, 10, int(y * 9))
rep = enkel('#8a7048', .9); 
def stralkastare(p, mot, farg='#ffcf94', w=0, vin=36, st=14, storlek=1.0):
    p, mot = Vector(p), Vector(mot); d = (mot - p).normalized(); q = d.to_track_quat('Z', 'Y').to_euler(); r3 = tuple(math.degrees(a) for a in q)
    global _strale
    try: _strale[storlek]
    except NameError: _strale = {}
    except KeyError: pass
    if storlek not in _strale:
        pl = enkel('#0e0e0f', .5, .4); _strale[storlek] = samla([lagg(svarv([(0, -.20), (.06, -.20), (.085, -.17), (.088, .06), (.082, .10), (.105, .12), (.105, .14), (.080, .14), (.078, .11), (.080, .06), (0, .05)], pl, 32, 0)), ror([(.10, 0, -.03), (.12, 0, -.03), (.12, .14, -.03), (.12, .17, -.03), (-.12, .17, -.03), (-.12, .14, -.03), (-.12, 0, -.03), (-.10, 0, -.03)], .006, pl, 8, 1)] + [lada(.13, .010, .012, (0, .085, -.16 + .03 * i), pl, .002) for i in range(5)], 'stralk')
    inst(_strale[storlek], p, r3, storlek); lagg(cyl(.074 * storlek, .004, mat=glod(farg, st if w else .35), seg=32), p + d * .075 * storlek, r3); cyl(.010, .16, (p.x, p.y, p.z + .13), jn)
    if w: ljus('SPOT', p + d * .16 * storlek, mot, w, farg, .05, vinkel=vin, mjuk=.55, syns=False)
_strale = {}
for y, z in ((-1.55, 4.55), (.95, 4.85), (3.35, 4.75)):
    cyl(.024, 8.4, (-4.2, y, z), jn, (0, 90, 0))
    for x in (-3.9, -1.3, 1.3, 3.9): ror([(x, y, z), (x + .02, y, 7.6)], .006, rep, 8, 1)
stralkastare((-1.6, -1.55, 4.35), (.0, 2.85, 1.0), '#ffd6a0', 380, 27, 30); stralkastare((1.7, -1.55, 4.35), (0, 2.8, 1.1), '#ffc27a', 280, 27, 24); stralkastare((.2, .95, 4.65), (0, 2.1, 0), '#ffd2a0', 170, 40)
stralkastare((-.9, .95, 4.65), (-2.3, 2.45, .3), '#ffca90', 420, 40); stralkastare((3.0, .95, 4.65), (2.4, -.4, .9), '#ffca8c', 330, 42); stralkastare((-2.6, .95, 4.65), (-3.5, -.1, .9), '#ffb070', 210, 48)
for x, y, z in ((-3.5, -1.55, 4.35), (-2.5, -1.55, 4.35), (-.5, -1.55, 4.35), (.55, -1.55, 4.35), (2.7, -1.55, 4.35), (3.5, -1.55, 4.35), (1.1, .95, 4.65), (1.9, .95, 4.65), (-2.0, .95, 4.65)): stralkastare((x, y, z), (x * .5 + R.uniform(-.4, .4), y + 1.6, .5))
for i, (x, f) in enumerate(((-2.4, '#3a62ff'), (-.8, '#3a62ff'), (.8, '#3a62ff'), (2.4, '#3a62ff'))): stralkastare((x, 3.35, 4.55), (x * 1.2, 4.75, 1.8), f, 85, 62, 9)
ljus('AREA', (0, 1.2, 6.9), (0, 1.2, 0), 300, '#8f9bc4', 7, 5, syns=False); ljus('AREA', (0, 1.2, 5.6), (0, 1.2, 8), 90, '#7f8fc8', 7, 5, syns=False)
for x, y, z, w in ((4.6, 3.1, 3.3, 45), (-4.6, 2.2, 3.4, 45), (-4.6, -1.2, 3.2, 40), (4.5, -.2, 3.4, 30)): ljus('POINT', (x, y, z), w=w, farg='#ffb878', stl=.12, syns=False)
# rep, sandsäckar och pinnräcke längs höger och vänster vägg
for sx, y0, n in ((1, 2.55, 11), (-1, 1.6, 13), (1, -.75, 5)):
    lada(.10, n * .14 + .1, .10, (sx * (X - .12), y0 + n * .07 - .07, 1.05), furu, .01)
    for i in range(n):
        y = y0 + i * .14; ror([(sx * (X - .17), y, 1.0), (sx * (X - .16), y + .01, 3), (sx * (X - .2), y, 7.8)], .009, rep, 8, 4); cyl(.014, .28, (sx * (X - .18), y, .93), mahog, seg=14)
        for k in range(3 + i % 2): ror([(sx * (X - .19), y + .035 * math.sin(a), .93 - .14 * (1 - math.cos(a)) * (1 + .15 * k)) for a in np.linspace(0, 2 * pi, 17)], .008, rep, 7, 2)
sack = M('sack'); sack = tyg('#6b5a3f', 90, .95, .5)
for x, y, h in ((4.9, 3.1, .5), (4.95, .35, .42), (-4.85, 1.95, .5), (-4.9, 2.6, .4)): lagg(svarv([(0, 0), (.10, .02), (.13, .10), (.12, .22), (.06, .34), (.03, .38), (.05, .42), (0, .42)], sack, 28, 5), (x, y, 0), (R.uniform(-6, 6), 5, 0)); ror([(x, y, .38), (x, y, 7)], .008, rep, 8, 1)
# stege, brandsläckare, kablar
for dx in (0, .42): ror([(5.18, -2.1 + dx, 0), (5.3, -2.1 + dx, 3.6)], .022, furu, 12, 1)
for i in range(11): ror([(5.19 + .011 * i, -2.1, .3 + .31 * i), (5.19 + .011 * i, -1.68, .3 + .31 * i)], .014, furu, 10, 1)
lagg(samla([lagg(svarv([(0, 0), (.07, 0), (.075, .02), (.075, .40), (.05, .47), (.02, .49), (.02, .53), (0, .53)], enkel('#a51414', .25, **{'Coat Weight': .5}), 36, 0)), lada(.10, .03, .03, (.02, 0, .55), svartplat, .006), ror([(.02, 0, .53), (.10, 0, .48), (.10, 0, .30), (.09, 0, .15)], .010, svartplat, 10, 6)], 'slackare'), (5.2, .25, .75))
for j in range(3): ror([(x, y, .010) for x, y in ((5.25, .55 + .05 * j), (4.0, .75 + .08 * j), (3.1 + .1 * j, 1.35), (2.6, 1.75 + .1 * j), (2.75, 2.5), (2.95, 3.2 + .05 * j))], .006, svartplat, 8, 8)
ror([(px - .1, py - .4, .01), (-4.2, -.8, .01), (-5.0, -.6, .01), (-5.3, -.7, .2)], .008, svartplat, 8, 8)

# scendörren i höger vägg
dy = 1.33
def dorren():
    fg = M('dorrfarg'); c = fg.co(); n = fg.brus(c, 4, 7, .65); sl = fg.ramp(fg.brus(c, 12, 8, .75), (.62, 0.0), (.67, 1.0)); fg = fg.ut(fg.p(fg.mix(fg.math('MULTIPLY', sl, .7), fg.mix(n, '#2b3f38', '#4a6458'), '#6a4c30'), .42, normal=fg.bump(fg.math('ADD', n, fg.math('MULTIPLY', sl, -.6)), .25, .004)))
    o = [lada(.92, .05, 2.10, (0, .03, 1.05), fg, .004), lada(1.16, .05, .13, (0, .02, 2.20), fg, .008)]
    for sx in (-1, 1): o.append(lada(.12, .10, 2.16, (sx * .52, .01, 1.08), fg, .008))
    for x in (-.21, .21):
        for z, h in ((.38, .46), (1.02, .54), (1.70, .54)): o.append(ram(.27, h, .035, .012, fg, (x, .006, z)))
    o += [lada(.055, .008, .22, (.38, .002, 1.04), ms, .003), cyl(.008, .004, (.38, -.001, 1.00), svartplat, (90, 0, 0)), lada(.006, .003, .018, (.38, -.0025, .990), svartplat, 0), ror([(.38, 0, 1.09), (.38, -.045, 1.09), (.36, -.055, 1.09), (.27, -.055, 1.085)], .009, ms, 14, 6), lada(.80, .004, .22, (0, .003, .13), jarn('#6a5a40', .4, .9), .002), kort(.42, .121, (0, -.022, 2.205), tryck('dorrskylt', .3), (90, 0, 0), .004)]
    return samla(o, 'scendorr')
lagg(dorren(), (X - .06, dy, 0), (0, 0, -90)); P['scendorren'] = (X - .06, dy, 1.12)
bur = Vector((X - .16, dy, 2.52)); klot(.045, bur, glod('#ffb866', 14)); cyl(.05, .06, (bur.x, bur.y, bur.z + .035), jn)
for i in range(6): a = i * pi / 3; ror([(bur.x + .05 * math.cos(a), bur.y + .05 * math.sin(a), bur.z + .04), (bur.x + .062 * math.cos(a), bur.y + .062 * math.sin(a), bur.z - .02), (bur.x, bur.y, bur.z - .075)], .003, jn, 6, 5)
ljus('POINT', bur + Vector((-.14, 0, -.02)), w=34, farg='#ffb870', stl=.05, syns=False)

# ---------- Rampljus ----------
snk = [lagg(svarv([(.0, 0), (.05, .004), (.075, .02), (.095, .05), (.093, .05), (.073, .022), (.05, .008), (0, .004)], ms, 28, 5, lambda x, y, z, a: (x, y if y < .02 else .02, z)), (0, 0, 0))]
sn = samla(snk, 'snacka')
for i in range(12):
    x = -2.75 + .5 * i; inst(sn, (x, -2.98, .055), (62, 0, 0)); klot(.020, (x, -2.945, .058), glod('#ffb45a', 20 if i != 8 else 2.5), (1, 1, 1.25), seg=16); cyl(.014, .035, (x, -2.945, .006), ms, seg=16)
ljus('AREA', (0, -2.90, .09), (0, 1.5, 1.0), 42, '#ffb060', 5.8, .06, syns=False)

# ---------- Salongen ----------
SB, SD, SH = 4.75, -14.2, 5.5; z0 = -.92; z_ = lambda y: z0 + max(0, min(9, (-4.0 - y) / .88)) * .075
matta = tyg('#4a1216', 60, .95, .4); par = tra('#2b170c', '#5a3820', 1, 'y')
for r_ in range(11):
    ya = -3.1 if r_ == 0 else -3.98 - .88 * (r_ - 1) - .0; yb = -3.98 - .88 * r_; zz = z0 + .075 * r_; lada(2 * SB, ya - yb, .4, (0, (ya + yb) / 2, zz - .2), par, .004); lada(1.12, ya - yb + .001, .012, (0, (ya + yb) / 2, zz + .003), matta, .002)
lada(2 * SB, 1.6, .4, (0, -13.6, z0 + .75 - .2), matta, 0)
def stol_():
    o = []; w_ = .50; o.append(lada(w_ - .05, .44, .10, (0, -.03, .42), rod, .04, (4, 0, 0), 5)); vs = []; fs = []; n1, n2 = 14, 12
    for sida_ in (0, 1):
        for j in range(n2 + 1):
            for i in range(n1 + 1):
                u, v = i / n1 * 2 - 1, j / n2; h = .50 + .06 * math.cos(u * pi / 2); x = u * (w_ / 2 - .015); zz = .44 + v * h; k = max(0, (1 - abs(u) ** 5) * (1 - abs(2 * v - 1) ** 6)); y = .20 + .10 * v - .03 * (1 - u * u) + ((-.045 * k) if sida_ == 0 else .03 + .0 * k); vs.append((x, y, zz))
    m_ = (n1 + 1) * (n2 + 1)
    for sida_ in (0, 1):
        for j in range(n2):
            for i in range(n1): a = sida_ * m_ + j * (n1 + 1) + i; fs.append((a, a + 1, a + n1 + 2, a + n1 + 1))
    kant = [i for i in range(n1 + 1)] + [j * (n1 + 1) + n1 for j in range(1, n2 + 1)] + [n2 * (n1 + 1) + i for i in range(n1 - 1, -1, -1)] + [j * (n1 + 1) for j in range(n2 - 1, 0, -1)]
    for a, c_ in zip(kant, kant[1:] + kant[:1]): fs.append((a, c_, m_ + c_, m_ + a))
    o.append(ratt(obj(vs, fs, rod))) ; o.append(ror([(-(w_ / 2 - .012), .28, .92)] + [(u * (w_ / 2 - .015), .305, .955 + .06 * math.cos(u * pi / 2)) for u in np.linspace(-1, 1, 9)] + [((w_ / 2 - .012), .28, .92)], .014, gg, 10, 3))
    for sx in (-1, 1): o.append(lada(.045, .36, .035, (sx * w_ / 2, -.03, .66), mahog, .014, seg=3)); o.append(lada(.035, .40, .62, (sx * w_ / 2, .03, .32), jn, .01))
    return samla(o, 'fatolj')
ratt = bas.ratt; ft = stol_(); ft.location = (0, 0, -50); rad1 = {}
for r_ in range(10):
    y = -4.55 - .88 * r_; zz = z0 + .075 * (r_ + (1 if r_ else 0)) if False else z0 + .075 * (r_ + 1) * (1 if r_ else 0) + (0 if r_ else 0)
    for sx in (-1, 1):
        for k in range(7): x = sx * (.82 + .52 * k); inst(ft, (x, y, zz + (.0 if r_ else 0)), (0, 0, 180 + R.uniform(-1, 1)))
fz = z0  # första radens golv
sx0 = lambda k: -(.82 + .52 * k)   # vänster om gången sett från scenen är +x; raden vi tittar på ligger på -x
def pa_sits(o, x, dy=0, dz=0, rot=(0, 0, 0)): return lagg(o, (x, -4.55 + dy, fz + .478 + dz), rot)
pr_ = kort(.148, .21, (0, 0, 0), tryck('program', .6), tjock=.002, boj=.006); pa_sits(pr_, -1.34, .06, .006, (-3, 0, 164)); lagg(kopia(pr_, (0, 0, 0)), (-.98, -4.02, fz + .012), (0, 0, 205)); lagg(kopia(pr_, (0, 0, 0)), (.90, -4.52, fz + .485), (-3, 0, 195))
sj = tyg('#2f6b63', 200, .85, .5); 
def sjal(u, v):  # hänger över ryggstödet och ner på sitsen
    t = v * 1.15; r = .02 * noise.noise((u * 5, v * 6, 2)) + .012 * math.sin(u * 26 + 3 * noise.noise((v * 3, u, 0)))
    if t < .35: return (t, 'bak', r)
    return (t, 'fram', r)
vs = []; nu, nv = 60, 70
for j in range(nv + 1):
    for i in range(nu + 1):
        u, v = i / nu - .5, j / nv; t = v * 1.10; r = .016 * noise.noise((u * 6, v * 7, 2)) + .006 * math.sin(u * 30 + 9 * noise.noise((v * 2.5, u * 2.5, 0))) * (.4 + v); w = .34 + .10 * v
        p = kurva([(.335, .62), (.335, .90), (.31, 1.035), (.265, 1.03), (.235, .90), (.17, .66), (.12, .50), (0, .487), (-.16, .482), (-.235, .455), (-.25, .33), (-.255, .22)], 1) if 0 else SJ[0] if 0 else None
        vs.append((u, v, r, w))
SK = kurva([(.345, .70), (.342, .90), (.315, 1.045), (.262, 1.04), (.222, .90), (.165, .66), (.115, .505), (0, .492), (-.16, .487), (-.262, .462), (-.285, .34), (-.285, .20)], 12); dl = np.r_[0, np.cumsum(np.hypot(*np.diff(SK, axis=0).T))]
V2 = []
for u, v, r, w in vs:
    L = v * dl[-1]; y = np.interp(L, dl, SK[:, 0]); z = np.interp(L, dl, SK[:, 1]); V2.append((u * w + .05 * v * math.sin(v * 4), y - abs(r) * .9 - (.030 if .25 < v < .62 else .006), z + abs(r) + .004))
sjo = obj(V2, [(j * (nu + 1) + i, j * (nu + 1) + i + 1, (j + 1) * (nu + 1) + i + 1, (j + 1) * (nu + 1) + i) for j in range(nv) for i in range(nu)], sj); mod(sjo, 'SOLIDIFY', thickness=.003); lagg(sjo, (-1.86, -4.55, fz), (0, 0, 180))
for i in range(40): u = i / 39 - .5; q = V2[nv * (nu + 1) + int((u + .5) * nu)]; ror([(-1.86 - q[0], -4.55 - q[1], fz + q[2]), (-1.86 - q[0] + R.uniform(-.006, .006), -4.55 - q[1] + .004, fz + q[2] - .05)], .0014, sj, 5, 1)
pinne = samla([ror([(0, 0, 0), (.20, 0, 0)], .012, enkel('#111112', .5), 18, 1), ror([(.20, 0, 0), (.50, 0, 0)], .007, stal(.15), 14, 1), ror([(.50, 0, 0), (.70, 0, 0)], .0055, stal(.12), 14, 1), klot(.012, (.71, 0, 0), svartplat), lada(.035, .02, .085, (.735, 0, .0), svartplat, .005), lada(.02, .03, .008, (.742, -.012, .044), svartplat, .002), lada(.02, .03, .008, (.742, -.012, -.044), svartplat, .002), cyl(.006, .004, (.10, 0, .011), enkel('#c01818', .3), seg=14)], 'pinne'); lagg(pinne, (-2.06, -4.44, fz + .695), (0, 0, 176)); P['salongen'] = (-1.55, -4.50, fz + .5)
# väggar, pilastrar, lampetter
tap = monster('tapet', '#5a1418', r=.6, grundmat='matt', nott=.6); kram = puts('#b49c74', .45, .15)
def tapv(p0, p1, z0_, z1_):
    p0, p1 = Vector((*p0, 0)), Vector((*p1, 0)); L = (p1 - p0).length; o = obj([(*p0[:2], z0_), (*p1[:2], z0_), (*p1[:2], z1_), (*p0[:2], z1_)], [(0, 1, 2, 3)], tap, False); l = o.data.uv_layers.new()
    for li, uvv in zip(o.data.polygons[0].loop_indices, ((0, z0_ / 1.5), (L / 1.5, z0_ / 1.5), (L / 1.5, z1_ / 1.5), (0, z1_ / 1.5))): l.data[li].uv = uvv
for sx in (-1, 1):
    tapv((sx * SB, -2.75), (sx * SB, SD), -1, SH); lada(.05, 11.4, 1.15, (sx * (SB - .025), -8.45, -.25), mahog, .004); lada(.09, 11.4, .06, (sx * (SB - .045), -8.45, .35), gg, .015); lada(.22, 11.4, .16, (sx * (SB - .11), -8.45, SH - .30), gg, .04, seg=4)
    for i in range(6):
        y = -3.3 - 2.05 * i; lada(.10, .32, 5.0, (sx * (SB - .05), y, 2.8), kram, .01); lada(.13, .20, 4.4, (sx * (SB - .05), y, 2.75), kram, .02); lada(.18, .44, .22, (sx * (SB - .09), y, 4.95), gg, .05, seg=4); lada(.16, .42, .16, (sx * (SB - .08), y, .46), gg, .02)
        if i in (1, 2, 3, 4):
            q = Vector((sx * (SB - .14), y, 2.0)); klot(.05, q, gg, (.5, .8, 1.6)); 
            for s_ in (-1, 1): ror([(q.x, q.y, q.z), (q.x - sx * .08, q.y + s_ * .08, q.z - .04), (q.x - sx * .12, q.y + s_ * .13, q.z + .02), (q.x - sx * .12, q.y + s_ * .13, q.z + .06)], .008, gg, 10, 6); klot(.045, (q.x - sx * .12, q.y + s_ * .13, q.z + .11), glod('#ffc07a', 7), (1, 1, 1.15), seg=20)
            ljus('POINT', (q.x - sx * .22, q.y, q.z + .12), w=13, farg='#ffb066', stl=.10, syns=False)
        if i < 5: o = ram(1.25, 2.9, .05, .03, gg, (sx * (SB - .01), y - 1.025, 2.55), (0, 0, -90 * sx))
# prosceniets framsida, taket
for sx in (-1, 1): lada(1.3, .10, 6.4, (sx * 4.15, -2.80, 2.3), kram, .01)
lada(9.5, .10, 1.2, (0, -2.80, 5.0), kram, 0); tak = puts('#c4ac82', .35, .15); obj([(-SB, -2.75, SH), (SB, -2.75, SH), (SB, SD, SH), (-SB, SD, SH)], [(0, 3, 2, 1)], tak, False)
for i in range(6): lada(2 * SB, .22, .16, (0, -3.3 - 2.05 * i, SH - .06), gg if i % 2 else kram, .04, seg=3)
for sx in (-1, 0, 1): lada(.18, 11.4, .13, (sx * 2.4, -8.45, SH - .05), kram, .04, seg=3)
# ljuskrona
kr0 = Vector((0, -8.0, 3.85)); lagg(svarv([(0, 0), (.04, .0), (.10, .10), (.03, .20), (.05, .35), (.02, .5), (.02, .9), (0, .9)], gg, 32, 4), kr0 + Vector((0, 0, -.15))); ror([kr0 + Vector((0, 0, .7)), kr0 + Vector((0, 0, 1.6))], .012, gg, 8, 1); kri = glas(None, 0, .0, 1.5, skugga=.8)
for ri, (rr, zz, nn) in enumerate(((.62, .02, 12), (.36, .30, 8))):
    ror([kr0 + Vector((rr * .55 * math.cos(a), rr * .55 * math.sin(a), zz - .02)) for a in np.linspace(0, 2 * pi, 49)], .012, gg, 8, 1)
    for i in range(nn):
        a = 2 * pi * i / nn; c_, s_ = math.cos(a), math.sin(a); ror([kr0 + Vector((.04 * c_, .04 * s_, zz + .08)), kr0 + Vector((rr * .5 * c_, rr * .5 * s_, zz - .06)), kr0 + Vector((rr * .9 * c_, rr * .9 * s_, zz - .05)), kr0 + Vector((rr * c_, rr * s_, zz + .05))], .009, gg, 8, 6); klot(.030, kr0 + Vector((rr * c_, rr * s_, zz + .12)), glod('#ffc483', 11), (.8, .8, 1.5), seg=14)
        for k in range(3): klot(.012, kr0 + Vector((rr * c_ * (1 - .16 * k), rr * s_ * (1 - .16 * k), zz - .07 - .015 * k)), enkel('#e9e2d6', .05, .5), (1, 1, 1.8), seg=8)
ljus('POINT', kr0 + Vector((0, 0, -.35)), w=95, farg='#ffbd78', stl=.35, syns=False)
# bakre vägg, läktare, dörrar till foajén
tapv((-SB, SD), (SB, SD), -1, SH); zf = z0 + .75; lada(2 * SB, .06, 1.15, (0, SD + .03, zf + .5), mahog, .004)
lada(2 * SB, 2.6, .25, (0, SD + 1.3, 2.62), kram, .02); lada(2 * SB, .12, .78, (0, SD + 2.6, 2.95), kram, .02); lada(2 * SB, .20, .08, (0, SD + 2.6, 3.38), gg, .03); lada(2 * SB, .18, .10, (0, SD + 2.6, 2.52), gg, .03)
for i in range(6): x = -3.95 + 1.58 * i; kort(1.3, .42, (x, SD + 2.665, 2.95), monster('panel', '#7a5a35', nott=.3), (90, 0, 180), 0); klot(.045, (x + .79, SD + 2.72, 3.0), glod('#ffc07a', 6), seg=16) if i < 5 else None
ljus('AREA', (0, SD + 2.95, 3.0), (0, SD + 6, 2), 14, '#ffbd78', 8, .2, syns=False)
for x in (-2.6, 2.6): cyl(.09, 2.5, (x, SD + 2.45, zf), kram, seg=32); cyl(.14, .14, (x, SD + 2.45, 2.36), gg)
ldr = lader('#5a1c16', .4)
for sx in (-1, 1):
    x = sx * .46; lada(.88, .06, 2.15, (x, SD + .09, zf + 1.08), ldr, .012)
    for i in range(5):
        for zz in np.arange(.2, 2.1, .16): klot(.011, (x - .38 + .19 * i, SD + .122, zf + zz + (.08 if i % 2 else 0)), ms, seg=8) if not (abs(i - 2) < 1.5 and 1.3 < zz < 1.85) else None
    lagg(svarv([(.125, 0), (.160, 0), (.165, .02), (.150, .035), (.125, .03)], ms, 48, 0), (x, SD + .115, zf + 1.55), (-90, 0, 0)); cyl(.128, .006, (x, SD + .118, zf + 1.55), glod('#ffcf90', 3.2), (-90, 0, 0)); lada(.10, .012, .34, (sx * .10, SD + .128, zf + 1.05), ms, .004); lada(.86, .008, .24, (x, SD + .124, zf + .15), ms, .003)
lada(.12, .16, 2.35, (-.98, SD + .10, zf + 1.17), gg, .02); lada(.12, .16, 2.35, (.98, SD + .10, zf + 1.17), gg, .02); lada(2.10, .18, .14, (0, SD + .11, zf + 2.30), gg, .03); kort(.95, .25, (0, SD + .22, zf + 2.52), tryck('foaje', .4), (90, 0, 180), .02)
ljus('POINT', (0, SD + 1.2, 2.2), w=22, farg='#ffc080', stl=.12, syns=False); P['foajen'] = (0, SD + .1, zf + 1.35)
P['foajen'] = (0, SD + .1, zf + 1.3)

# ---------- Bilder ----------
rum._pos = (0, 0, 1.6)
for k, v in P.items(): print('PUNKT', k, rum.riktning(v), flush=True)
ef = grad(.32, 1.06, .10)
def N(namn, pos, mot, mm, **k):
    if vill(namn): rum.nara(namn, pos, mot, mm, 24, efter=ef, **k)
if vill('pano'): bpy.context.scene.render.use_persistent_data = False; rum.pano('scenen', (0, 0, 1.6), 20, grad(.32, 1.06, .10, pan=True)); bpy.context.scene.render.use_persistent_data = True  # panoramat släpper sitt minne
N('skapet-1', (-.95, .35, 1.45), (.03, 3.0, 1.05), 36)
if vill('skapet-2'): dubbel('skapet-2', ((-1.32, 2.42, 1.26), (-.690, 3.14, 1.18)), ((1.32, 2.42, 1.20), (.695, 3.14, 1.135)), 54, 24, efter=ef)
def foto(p, mot, w, stl=.25): l = ljus('AREA', p, mot, w, '#ffe2bd', stl, syns=False); return l
if vill('skapet-3'): l = foto((.22, 2.62, 1.25), (-.25, 3.4, .13), 7); N('skapet-3', (.02, 2.80, .62), (-.20, 3.42, .135), 42); l.hide_render = True
if vill('skapet-4'): l = foto((-.25, 2.5, 1.5), (.25, 3.2, .3), 8); N('skapet-4', (-.30, 2.44, .68), (.27, 3.22, .33), 24); l.hide_render = True
N('svardet-1', (1.12, 1.62, 1.42), (1.98, 2.52, .74), 32)
a_ = rad(br_); fp = bp + Vector((-.27 * math.cos(a_) + .03 * math.sin(a_), -.27 * math.sin(a_) - .03 * math.cos(a_), .775)); N('svardet-2', fp + Vector((-.05 * .6, -.18, .27)), fp + Vector((.035, -.02, 0)), 42)
N('spillet-1', (.95, .35, 1.25), (.02, 2.12, .0), 32)
if vill('spillet-2'):  # tops som dras upp ur det röda
    tp = Vector((.03, 1.68, .004)); st = tp + Vector((.055, -.02, .115)); ps = [ror([st, st + Vector((.05, -.035, .13))], .0016, enkel('#e9e4d8', .5), 10, 1), klot(.0052, st - Vector((.003, -.002, .007)), enkel('#8e0b0c', .25, **{'Coat Weight': .6}), (1, 1, 1.9), .15, 20, (0, -22, 0))]
    trd = enkel('#7d0406', .06, **{'Coat Weight': .8, 'Transmission Weight': .25})
    for i, (dx, dy_, r0) in enumerate(((0, 0, .0017), (.007, .004, .0010), (-.006, .003, .0008))): ps.append(ror([st - Vector((.004, 0, .015)), st + Vector((-.010 + dx * .6, .004 + dy_, -.055)), tp + Vector((.028 + dx * 3, dy_ * 3, .02)), tp + Vector((.022 + dx * 4, dy_ * 4, -.003))], lambda t, r0=r0: r0 * (1 + 2.8 * abs(2 * t - 1) ** 5), trd, 10, 10))
    ps.append(klot(.012, tp + Vector((.022, 0, -.004)), trd, (1.4, 1.2, .5), .2)); N('spillet-2', (.20, 1.30, .20), (.045, 1.70, .045), 42, blandare=9, fokus=.42)
    for o in ps: o.hide_render = True
N('pulten-1', varp(-.42, -1.15, 1.72), varp(0, .02, 1.10), 32)
N('pulten-2', varp(-.098, -.235, 1.335), varp(-.099, -.066, 1.0), 37)
N('pianot-scen-1', (1.45, .55, 1.62), (2.78, -.42, .92), 31)
N('pianot-scen-2', (2.18, -.42, 1.24), (2.75, -.42, 1.068), 36)
if vill('salongen-1'): l = foto((-1.3, -2.95, 2.3), (-1.6, -4.5, -.4), 34, .5); N('salongen-1', (-1.35, -2.92, .75), (-1.88, -4.52, -.36), 31); l.hide_render = True
N('kulissen-1', (-1.35, 1.25, .95), (-2.20, 2.42, .26), 31)
N('scendorren-1', (2.95, 1.02, 1.62), (X, dy + .02, 1.34), 24)
