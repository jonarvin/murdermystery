"""Foajén i 360 grader. Kör: python fall/art/_gen/rum-foajen.py [--snabb] [--bara=foajen,tablan-1,...]"""
import importlib.util, sys, os, json
H = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location('teater', os.path.join(H, 'rum-teater.py')); T = importlib.util.module_from_spec(s); sys.modules['teater'] = T; s.loader.exec_module(T)
from teater import *
VILL = valda(); PK = []; EFT = efterarbete()
installning(exp=.95)
bas.varld('#0a0c14', .25)
RV = 4.4; HV = 3.35

# ---------- Material ----------
MAH, MAHX = (mahogny(q, f1='#36150b', f2='#74361c') for q in 'zx'); MS, GU, KR = massing(), guld(), krom()
TAP = tapetbild('#12302b', '#a37a35', 'tapet-foaje'); PUTS = puts('#cbb288'); PUTS2 = puts('#7d2a1e'); RODS = sammet('#5c0c12'); MORK = enkel('#070505', .9)
GOLV = tra('#3a1e0e', '#8a5a30', 2.2, 'x', .42, .35, .12)

# ---------- Skalet ----------
HAL = [(88, 122), (131.5, 144.5), (241, 267)]
VAGG = [(122, 131.5), (144.5, 241), (267, 448)]
for a0, a1 in VAGG:
    svep([(RV, 0), (RV, 1.0)], a0, a1, MAH); svep([(RV + .02, 1.0), (RV + .02, HV)], a0, a1, TAP, .62, .5)
    svep([(RV - .001, 0), (RV - .03, .0), (RV - .03, .13), (RV - .018, .16), (RV - .001, .17)], a0, a1, MAHX); svep([(RV, .97), (RV - .02, .975), (RV - .035, 1.0), (RV - .045, 1.02), (RV - .045, 1.045), (RV - .02, 1.06), (RV + .02, 1.065)], a0, a1, MAHX)
for a0, a1 in HAL: svep([(RV + .02, 2.52), (RV + .02, HV)], a0, a1, TAP, .62, .5)
svep([(RV + .02, 2.98), (RV - .012, 2.99), (RV - .02, 3.01), (RV - .012, 3.03), (RV + .02, 3.035)], 0, 360, GU); svep([(RV + .018, 3.035), (RV + .018, HV)], 0, 360, PUTS2)
svep([(RV + .02, 3.22), (RV - .03, 3.23), (RV - .035, 3.26), (RV - .07, 3.28), (RV - .10, 3.33), (RV - .17, 3.38), (RV - .2, 3.385), (RV - .21, 3.41), (RV - .28, 3.43), (RV - .3, 3.45)], 0, 360, PUTS, steg=1)
svep([(RV - .205, 3.395), (RV - .222, 3.40), (RV - .215, 3.412)], 0, 360, GU)
ku = [(max(.0, (RV - .3) * math.cos(t)), 3.45 + .85 * math.sin(t)) for t in np.linspace(0, pi / 2, 26)]; svep(ku, 0, 360, PUTS, steg=2, mjuk=True)
for i in range(16):
    a = i * 22.5 + 11.25; ror([(r * .992 * math.sin(rad(a)), r * .992 * math.cos(rad(a)), z - .008) for r, z in ku[:22]], .022, PUTS, 8, 1); ror([(r * .985 * math.sin(rad(a)), r * .985 * math.cos(rad(a)), z - .028) for r, z in ku[:22]], .006, GU, 6, 1)
for t in (.42, .85, 1.18): r_, z_ = (RV - .3) * math.cos(t), 3.45 + .85 * math.sin(t); svep([(r_ + .02, z_ - .005), (r_ + .01, z_ - .03), (r_ - .015, z_ - .03), (r_ - .02, z_ + .008)], 0, 360, PUTS, steg=2)
for i in range(16):  # stjärnor i kupolfälten
    for t, k in ((.22, .16), (.64, .13), (1.02, .09)):
        a = i * 22.5; r_, z_ = (RV - .3) * math.cos(t), 3.45 + .85 * math.sin(t); st = []
        for q in range(16): w = k * (1 if q % 4 == 0 else .52 if q % 2 == 0 else .26) * .62; st.append((w * math.sin(q * pi / 8), w * math.cos(q * pi / 8), 0))
        o = obj([(0, 0, .014)] + st, [(0, q + 1, (q + 1) % 16 + 1) for q in range(16)], GU, mjuk=False); n = Vector((-math.sin(rad(a)) * math.cos(t) / 1, -math.cos(rad(a)) * math.cos(t), -math.sin(t) * 3.2)).normalized(); o.location = Vector((r_ * math.sin(rad(a)), r_ * math.cos(rad(a)), z_)) + n * .012; o.rotation_euler = n.to_track_quat('Z', 'Y').to_euler()
fr = Image.new('RGBA', (1024, 160), (0, 0, 0, 0)); d_ = ImageDraw.Draw(fr)
for i in range(4):
    fenix(d_, 128 + i * 256, 88, 120, (214, 160, 70, 255) if i % 2 == 0 else (0, 0, 0, 0))
    if i % 2: d_.ellipse([128 + i * 256 - 22, 58, 128 + i * 256 + 22, 112], (214, 160, 70, 255)); [d_.ellipse([128 + i * 256 + q * 40 - 7, 78, 128 + i * 256 + q * 40 + 7, 92], (214, 160, 70, 255)) for q in (-2, -1, 1, 2)]
o = svep([(RV + .012, 3.045), (RV + .012, 3.215)], 0, 360, bildmat(fr, 'fris', .4, alfa=True), 1.0); u = o.data.uv_layers[0]
for l in u.data: l.uv = (l.uv[0] / (2 * pi * (RV + .012)) * 26, l.uv[1] / .17)

# panel i sockelhöjd
pr = tavelram(.36, .62, .035, .02, MAH); pr.hide_render = True; fy = lada(.30, .012, .56, (0, 0, 0), MAH, .01); fy.hide_render = True
def runt(o, a, r, z, vr=0): q = kopia(o, (r * math.sin(rad(a)), r * math.cos(rad(a)), z), (0, 0, -a + vr)); q.hide_render = False; return q
for a0, a1 in VAGG:
    n = int((a1 - a0) / 6.6); w = (a1 - a0) / max(1, n)
    for i in range(n): a = a0 + (i + .5) * w; runt(pr, a, RV - .002, .57); runt(fy, a, RV - .004, .57)
# pilastrar med lampetter
for a in (23, 45, 69, 126, 148.5, 167, 193, 236, -89, -56, -24):
    with plats(a, RV - .015):
        lada(.2, .05, 1.92, (0, .0, 2.02), MAH, .008); [lada(.018, .02, 1.6, (x, -.024, 2.02), GU, .006) for x in (-.05, 0, .05)]
        lada(.25, .075, .07, (0, -.01, 1.095), MAH, .012); lada(.27, .09, .06, (0, -.015, 2.95), GU, .015); lada(.235, .07, .03, (0, -.01, 2.89), GU, .008)
        with grupp((0, -.035, 2.12)): lampett(w=8.5, armar=2, mass=MS)

# golv
golvplankor((-4.5, 4.5), (-4.6, 4.6), .085, .51, GOLV, lambda x, y: 1.75 < math.hypot(x, y) < 4.75, 'fisk')
cyl(4.6, .02, (0, 0, -.045), MORK, seg=96)
def matta():
    N = 2400; im = Image.new('RGB', (N, N), '#4a0d12'); d = ImageDraw.Draw(im); c = N / 2; R = lambda r, f_: d.ellipse([c - r * c, c - r * c, c + r * c, c + r * c], f_)
    R(1, '#12100f'); R(.965, '#8d6a34'); R(.945, '#3a0a10'); R(.90, '#8d6a34'); R(.89, '#16302e')
    for i in range(48):
        a = i * 2 * pi / 48; x, y = c + .845 * c * math.sin(a), c - .845 * c * math.cos(a); e = 26 if i % 2 else 44; d.regular_polygon((x, y, e), 4, math.degrees(-a) + 45, '#a5803f'); d.regular_polygon((x, y, e * .55), 4, math.degrees(-a) + 45, '#5c0f14')
    R(.80, '#8d6a34'); R(.79, '#4d0e13')
    def strale(n, r0, r1, b, f_, fas=0):
        for i in range(n):
            a = (i + fas) * 2 * pi / n; P = lambda r, da: (c + r * c * math.sin(a + da), c - r * c * math.cos(a + da)); d.polygon([P(r0, 0), P((r0 + r1) * .5, -b), P(r1, 0), P((r0 + r1) * .5, b)], f_)
    strale(24, .30, .78, .075, '#16302e', .5); strale(24, .30, .70, .05, '#a5803f', .5); strale(24, .32, .66, .032, '#4d0e13', .5); strale(12, .1, .62, .10, '#8d6a34'); strale(12, .12, .58, .08, '#2a070b'); strale(12, .14, .5, .05, '#a5803f')
    R(.2, '#8d6a34'); R(.19, '#16302e'); fenix(d, c, c + 20, N * .15, '#b8903f'); im = im.resize((N, N)); a = np.asarray(im, np.float32); r = np.random.default_rng(2)
    g = np.array(Image.fromarray(r.normal(size=(40, 40)).astype(np.float32), 'F').resize((N, N), Image.BICUBIC)); y, x = np.mgrid[0:N, 0:N]; dd = np.hypot(x - c, y - c) / c; sl = np.clip(.30 * np.exp(-((dd - .35) / .3) ** 2) + .1 * g, 0, .6)[..., None]
    a = a * (1 - sl) + np.array([120, 92, 70]) * sl; a *= (1 + .10 * r.normal(size=(N, N, 1)) + .05 * g[..., None]); return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
mt = matta(); V_ = [(0, 0, .012)]; UVS = [(.5, .5)]; n = 128; RM = 2.12
for k, (r_, z_) in enumerate(((RM * .5, .012), (RM * .985, .012), (RM, .006), (RM, 0))):
    for i in range(n): a = 2 * pi * i / n; V_.append((r_ * math.sin(a), r_ * math.cos(a), z_)); UVS.append((.5 + .5 * r_ / RM * math.sin(a), .5 + .5 * r_ / RM * math.cos(a)))
F_ = [(0, i + 1, (i + 1) % n + 1) for i in range(n)] + [(1 + k * n + i, 1 + (k + 1) * n + i, 1 + (k + 1) * n + (i + 1) % n, 1 + k * n + (i + 1) % n) for k in range(3) for i in range(n)]
o = uvobj(V_, F_, UVS, bildmat(mt, 'matta', .95, .8)); ratt(o)

# ---------- Takkronan ----------
with grupp((0, 0, 3.02)):
    svarv([(0, 1.28), (.34, 1.28), (.36, 1.255), (.3, 1.24), (.26, 1.215), (.12, 1.2), (.1, 1.17), (0, 1.16)], PUTS, 64, 0); ror([(0, 0, 1.2), (0, 0, .2)], .012, MS, 12, 1)
    svarv([(0, -.2), (.02, -.19), (.035, -.16), (.02, -.13), (.05, -.09), (.075, -.03), (.05, .04), (.025, .08), (.04, .13), (.022, .2), (.03, .32), (.055, .38), (.03, .45), (.015, .6), (0, .62)], MS, 48, 5)
    KG = glas(skugga=.85); pris = obj([(0, 0, 0), (.011, 0, -.014), (0, .011, -.014), (-.011, 0, -.014), (0, -.011, -.014), (0, 0, -.045)], [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1), (5, 2, 1), (5, 3, 2), (5, 4, 3), (5, 1, 4)], KG, mjuk=False); pris.hide_render = True
    for z, r_ in ((.0, .62), (.36, .36)): svarv([(r_, -.012), (r_ + .012, 0), (r_, .02), (r_ - .008, .0), (r_, -.012)], MS, 96, 0)
    for (z, r_, n) in ((0, .62, 10), (.36, .36, 5)):
        for i in range(n):
            a = 2 * pi * i / n + .2; c, s_ = math.cos(a), math.sin(a); ror([(c * .03, s_ * .03, z - .02), (c * r_ * .45, s_ * r_ * .45, z - .1), (c * r_ * .85, s_ * r_ * .85, z - .06), (c * r_, s_ * r_, z + .01)], .008, MS, 10)
            lagg(svarv([(0, 0), (.03, .003), (.04, .014), (.034, .016), (0, .012)], MS, 24), (c * r_, s_ * r_, z + .015)); cyl(.011, .07, (c * r_, s_ * r_, z + .025), enkel('#e9dcc0', .6), seg=16, fas=.002)
            b = svarv([(.009, .0), (.016, .02), (.014, .04), (.006, .065), (0, .08)], glod('#ffcf94', 14), 20, 5); lagg(b, (c * r_, s_ * r_, z + .095)); b.visible_diffuse = False; b.visible_shadow = False
            if i % 2 == 0 or n == 5: ljus('POINT', (c * r_, s_ * r_, z + .135), w=5.5, farg='#ffd4a4', stl=.03, syns=False)
            for q in range(2): k = kopia(pris, (c * r_ + (q - .5) * .05 * -s_, s_ * r_ + (q - .5) * .05 * c, z - .0), (0, 0, 0), 1.8); k.hide_render = False
        m_ = n * 6
        for i in range(m_):
            a = 2 * pi * i / m_ + .2; k = kopia(pris, (math.cos(a) * r_, math.sin(a) * r_, z - .012 - .03 * abs(math.sin(a * n / 2 - .2 * n / 2))), (0, 0, math.degrees(a)), 1.5); k.hide_render = False
    for i in range(20):  # kedjor mellan ringarna
        a = 2 * pi * i / 20
        for q in range(11): t = q / 10; r_ = .62 + (.36 - .62) * t; z = .36 * t - .13 * math.sin(pi * t); k = kopia(pris, (math.cos(a) * r_, math.sin(a) * r_, z), (0, 0, 0), .95); k.hide_render = False
with grupp((0, 0, 2.80)):  # skålen under kronan
    sk = M('skal'); lw = sk.n('LayerWeight', i={'Blend': .4}).outputs[1]; sk.ut(sk.n('Emission', i={'Color': '#ffdfb4', 'Strength': sk.math('SUBTRACT', 4.2, sk.math('MULTIPLY', lw, 2.2))}).outputs[0]); o = svarv([(0, -.075), (.06, -.066), (.12, -.03), (.15, .02), (.155, .05), (.15, .05)], sk.m, 64, 6); o.visible_diffuse = False; o.visible_shadow = False; svarv([(.15, .042), (.162, .046), (.162, .06), (.15, .064)], MS, 64, 0); svarv([(0, -.115), (.008, -.105), (.012, -.09), (.02, -.08), (.03, -.072), (0, -.07)], MS, 24, 3)
ljus('POINT', (0, 0, 2.55), w=54, farg='#ffd8ae', stl=.4, syns=False)

def skylt(txt, b, h, pos, namn, stl=.62, font=('playfair-display', 700), bg='#160d08', fg='#e0b566', ram=True):
    W = 1200; Hh = int(W * h / b); im = Image.new('RGB', (W, Hh), bg); d = ImageDraw.Draw(im)
    if ram: d.rectangle([16, 16, W - 17, Hh - 17], outline=fg, width=6)
    skriv(d, (W / 2, Hh * .5), txt, f(font[0], Hh * stl, font[1]), fg, spar=Hh * .06); lada(b + .02, .018, h + .02, (pos[0], pos[1] + .011, pos[2]), MS, .004); return bricka(im, b, h, pos, namn, r=.35)
def portal(b, h, djup=.24, topp=True, mat=None):
    """Dörromfattning i mahogny, öppning b x h, framsidan vid y=0"""
    m = mat or MAH
    for x in (-1, 1): lada(.15, djup, h + .02, (x * (b / 2 + .075), djup / 2, h / 2), m, .012); lada(.09, .02, h - .3, (x * (b / 2 + .075), -.004, h / 2 + .08), m, .008); lada(.18, djup + .03, .2, (x * (b / 2 + .075), djup / 2 - .012, .1), m, .012)
    lada(b + .3, djup, .17, (0, djup / 2, h + .085), MAHX, .012); lada(b + .4, djup + .07, .045, (0, djup / 2 - .02, h + .19), MAHX, .015); lada(b + .46, djup + .11, .025, (0, djup / 2 - .03, h + .222), GU, .008)

# ---------- Dörrarna till salongen ----------
with plats(0, 4.16) as g0:
    portal(1.9, 2.45); LA = lader('#4a1210', .34, .6)
    for sg in (-1, 1):
        with grupp((sg * .475, .1, .01)):
            lada(.94, .05, 2.42, (0, .03, 1.21), MAH, .006); stoppning(.86, 2.3, LA, .17, .032, 95, MS).location = (0, .002, .06)
            q = svarv([(0, .005), (.005, .004), (.008, 0), (0, 0)], MS, 10, 3); q.hide_render = True
            for i in range(60):
                for x in (-.44, .44): k = kopia(q, (x, .0, .05 + i * .0395), (90, 0, 0)); k.hide_render = False
            for i in range(23):
                for z in (.05, 2.375): k = kopia(q, (-.44 + i * .04, .0, z), (90, 0, 0)); k.hide_render = False
            x = -sg * .33; lada(.1, .008, .46, (x, -.036, 1.12), MS, .004); ror([(x, -.03, .97), (x, -.085, .985), (x, -.092, 1.12), (x, -.085, 1.255), (x, -.03, 1.27)], .012, MS, 14); lada(.8, .01, .2, (0, -.036, .19), MS, .004)
            lagg(svarv([(.0, 0), (.135, 0), (.15, .012), (.135, .026), (.118, .02), (.118, .004), (0, .004)], MS, 64, 0), (0, -.012, 1.72), (90, 0, 0)); lagg(cyl(.118, .004, (0, 0, 0), enkel('#0b0f12', .32), fas=.001), (0, -.018, 1.72), (90, 0, 0))
    skylt('SALONGEN', .92, .16, (0, -.03, 2.55), 's-salong', .6)
    fe = Image.new('RGBA', (1200, 760), (0, 0, 0, 0)); fenix(ImageDraw.Draw(fe), 600, 430, 1000, (255, 255, 255, 255)); al = np.asarray(sudda(fe.resize((240, 152), Image.LANCZOS), .6))[..., 3] / 255.
    vs = [((i / 239 - .5) * 1.1, -.045 * al[min(151, 151 - j), i] ** .7 + .012, j / 151 * .70) for j in range(152) for i in range(240)]; o = obj(vs, [(j * 240 + i, j * 240 + i + 1, (j + 1) * 240 + i + 1, (j + 1) * 240 + i) for j in range(151) for i in range(239) if max(al[151 - j, i], al[150 - j, i], al[151 - j, i + 1], al[150 - j, i + 1]) > .05], GU); lagg(o, (0, -.02, 2.60))
    stang = cyl(.02, 2.9, (0, 0, 0), MS); lagg(stang, (-1.45, -.13, 2.83), (0, 90, 0)); [lagg(svarv([(0, -.05), (.035, -.03), (.04, 0), (.03, .03), (0, .05)], MS, 24, 5), (x, -.13, 2.83)) for x in (-1.47, 1.47)]
    for sg in (-1, 1):
        o = gardin(.62, 2.78, RODS, 8, .05, (1.15, .42), 1, 5 + sg); lagg(o, (sg * 1.44, -.13, .03), (0, 0, 0), (-sg, 1, 1)); ror([(sg * 1.46, -.02, 1.2), (sg * 1.44, -.21, 1.16), (sg * 1.3, -.24, 1.14), (sg * 1.16, -.18, 1.17), (sg * 1.18, -.02, 1.2)], .012, GU, 12); lagg(svarv([(0, 0), (.018, -.01), (.022, -.04), (.014, -.05), (.026, -.06), (.03, -.17), (0, -.17)], GU, 24, 3), (sg * 1.27, -.25, 1.13))
        for i in range(18): x = sg * (.86 + i * .034); lagg(svarv([(.026, -.002), (.028, 0), (.026, .002), (.024, 0), (.026, -.002)], MS, 20, 0), (x, -.13, 2.825), (0, 90, 0))
PK += [('salongsdorrarna', g0.v(0, 0, 1.72)), ('dorr-scenen', g0.v(0, 0, .55))]
if g0: KSAL = (g0.v(-.35, -3.0, 1.5), g0.v(0, 0, 1.42), 28)

# ---------- Nummertablån och hustelefonen ----------
NAMN = [['KASSAN', 'LOGEN', 'SCENEN', 'SPEGEL-\nSALONGEN'], ['VERK-\nSTADEN', 'LASTKAJEN', 'PENTRYT', 'KONTORET']]
with plats(34.5, RV - .06) as gt:
    lada(1.0, .03, 1.72, (0, .05, 1.88), MAH, .01)  # panel bakom
    with grupp((0, 0, 2.02)) as gtt:
        B, Hh = .80, .54; lada(B, .10, Hh, (0, .0, 0), MAH, .012); tavelram(B - .09, Hh - .09, .045, .03, MAH, (0, -.05, 0)); lada(B + .06, .15, .03, (0, -.01, Hh / 2 + .015), MAHX, .01); lada(B + .06, .13, .025, (0, -.01, -Hh / 2 - .012), MAHX, .01)
        lada(B - .09, .006, Hh - .09, (0, -.052, 0), malat('#241a12', .5), .001); cb, ch = .172, .212
        EM = [bas.tryck(Image.new('RGB', (4, 4), '#ece4cf'), 'emalj', .2)]
        for rad_i in range(2):
            for k in range(4):
                x, z = (k - 1.5) * cb, (.5 - rad_i) * ch; W_, H_ = 640, 256; im = papper(W_, H_, '#efe6cf', 3, 3 + rad_i * 4 + k, .12); d = ImageDraw.Draw(im); d.rounded_rectangle([7, 7, W_ - 8, H_ - 8], 26, outline='#2a2018', width=6); t = NAMN[rad_i][k]; skriv(d, (W_ / 2, H_ / 2 - (4 if '\n' not in t else 6)), t, f('oswald', 112 if '\n' in t else 122, 600), '#14100c', rad_=.98, spar=3)
                nere = t.startswith('VERK'); bricka(im, .162, .065, (x, -.0575, z + .063), f'tab{rad_i}{k}', r=.22); [lagg(svarv([(0, .002), (.003, .0015), (.004, 0), (0, 0)], MS, 10, 0), (x + s_ * .073, -.0580, z + .063), (90, 0, 0)) for s_ in (-1, 1)]
                tavelram(.118, .098, .010, .010, MS, (x, -.054, z - .033)); lada(.118, .002, .098, (x, -.0545, z - .033), glod('#c0190f', .55) if nere else MORK, 0)
                if nere:
                    lagg(cyl(.030, .002, (0, 0, 0), enkel('#f3ead6', .5), seg=48, fas=.0005), (x, -.0555, z - .030), (90, 0, 0)); lada(.112, .003, .088, (x, -.098, z - .101), malat('#1d1a17', .35), .001, (62, 0, 0)); lada(.104, .0008, .080, (x, -.0975, z - .0985), enkel('#b01a12', .4), 0, (62, 0, 0))
                else:
                    lada(.114, .004, .094, (x, -.057, z - .033), malat('#1d1a17', .33), .002); lagg(svarv([(0, .012), (.006, .011), (.0075, .007), (.004, .003), (.005, 0), (0, 0)], MS, 20, 3), (x, -.059, z - .008), (90, 0, 0))
                lagg(cyl(.0025, .118, (0, 0, 0), MS, seg=10), (x - .059, -.061, z - .083), (0, 90, 0))
        lada(.03, .012, .13, (B / 2 + .012, -.03, -.1), MS, .003); ror([(B / 2 + .02, -.035, -.1), (B / 2 + .045, -.06, -.1), (B / 2 + .05, -.075, -.1)], .005, MS, 10); svk = lagg(svarv([(0, -.015), (.012, -.008), (.013, .005), (0, .015)], enkel('#120b08', .25), 24, 4), (B / 2 + .052, -.082, -.1))
        for x in (-.06, .06): lagg(svarv([(0, .035), (.02, .034), (.042, .02), (.05, .0), (.047, 0), (.038, .018), (0, .03)], MS, 48, 5), (x, -.05, Hh / 2 + .1), (90, 0, 0))
        lada(.16, .04, .05, (0, -.01, Hh / 2 + .05), MAH, .008); ror([(0, -.03, Hh / 2 + .05), (0, -.035, Hh / 2 + .1)], .003, MS, 8); lagg(svarv([(0, -.009), (.009, 0), (0, .009)], MS, 16, 4), (0, -.035, Hh / 2 + .105))
    ljus('AREA', (0, -.42, 2.78), (0, -.04, 2.0), 5, '#ffcf98', .3, .08, syns=False); lagg(cyl(.022, .5, (0, 0, 0), MS), (-.25, -.24, 2.62), (0, 90, 0)); ror([(0, .02, 2.55), (0, -.1, 2.66), (0, -.24, 2.63)], .006, MS, 10)
    # telefonen på sin hylla
    lada(.62, .26, .03, (0, -.10, 1.08), MAHX, .008); [ror([(x, .03, .9), (x, -.03, .93), (x, -.14, 1.05), (x, -.17, 1.066)], .010, MS, 10) for x in (-.24, .24)]
    BK = enkel('#0b0908', .16, 0, **{'Coat Weight': .7, 'Coat Roughness': .08}); vs = []; fs = []; N = 24
    def kropp_(prof, n=48, e=4.2):
        v_ = []; f_ = []
        for (bx, by, yo, z) in prof: v_ += [(bx * (abs(math.cos(a)) ** (2 / e)) * (1 if math.cos(a) > 0 else -1), yo + by * (abs(math.sin(a)) ** (2 / e)) * (1 if math.sin(a) > 0 else -1), z) for a in np.linspace(0, 2 * pi, n, endpoint=False)]
        for j in range(len(prof) - 1):
            for i in range(n): f_.append((j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i))
        f_.append(tuple(range((len(prof) - 1) * n, len(prof) * n))); o = obj(v_, f_, BK); ratt(o); mod(o, 'EDGE_SPLIT', split_angle=rad(50)); return o
    with grupp((.03, -.10, 1.095), 0) as gte:
        kropp_([(.108, .085, 0, 0), (.110, .087, 0, .012), (.105, .08, 0, .02), (.10, .076, .004, .05), (.086, .06, .016, .09), (.074, .046, .026, .118), (.07, .04, .028, .126), (.062, .034, .028, .130)])
        skl = cyl(.043, .006, (0, 0, 0), MS, seg=64); lagg(skl, (0, -.056, .066), (62, 0, 0)); lagg(cyl(.036, .003, (0, 0, 0), porslin(), seg=64), (0, -.0615, .069), (62, 0, 0)); skf = Image.new('RGBA', (500, 500), (0, 0, 0, 0)); d = ImageDraw.Draw(skf); d.ellipse([30, 30, 470, 470], outline='#2a1a12', width=8); skriv(d, (250, 190), 'FOAJÉN', f('oswald', 104, 600), '#1a1410'); skriv(d, (250, 320), 'Veva, lyft, tala', f('source-serif-4', 50), '#1a1410'); kort(.068, .068, (0, -.0645, .0706), bildmat(skf, 'skiva', .25, .02, alfa=True), (62, 0, 0), 0); ror([(.10, -.0, .05), (.128, .0, .05), (.13, -.0, .05), (.13, -.012, .02), (.13, -.02, .0), (.15, -.02, .002)], .004, KR, 10)
        for x in (-.052, .052): ror([(x, .028, .125), (x, .028, .148), (x * 1.25, .012, .156), (x * 1.25, .044, .156)], .006, BK, 10, 1)
        ror([(-.102, .028, .176), (-.05, .028, .196), (.05, .028, .196), (.102, .028, .176)], .0135, BK, 16)
        for x in (-1, 1): lagg(svarv([(0, .02), (.018, .018), (.022, .0), (.031, -.012), (.032, -.03), (.024, -.036), (0, -.036)], BK, 40, 4), (x * .108, .028, .172), (0, x * 16, 0))
        sp = [(-.118 - .012 * math.cos(t * 1.0) - .0009 * t, .02 + .010 * math.sin(t), .12 - .0022 * t if t < 50 else .010 + .005 * math.sin(t)) for t in np.arange(0, 62, .45)]; ror(sp, .0022, enkel('#1c110a', .8), 6, 1)
    im = papper(900, 560, '#f0e4bd', 4, 21, .2); d = ImageDraw.Draw(im); skriv(d, (450, 262), 'Luckan visar\nvem som ringer.\nNolla efter er.', f('patrick-hand', 128), '#1d2c5e', rad_=1.02); skriv(d, (800, 498), '/Bodil', f('patrick-hand', 92), '#1d2c5e', 'rm'); kort(.24, .149, (.0, .030, 1.46), bildmat(im, 'lapp-bodil', .7), (90, 0, 2), .001); [lagg(svarv([(0, .006), (.005, .005), (.006, .002), (0, 0)], enkel('#a81e18', .3), 16, 3), (x, .029, 1.52), (90, 0, 0)) for x in (-.105, .107)]
    bl = papper(500, 700, '#f3efe2', 3, 22, .05); d = ImageDraw.Draw(bl); [d.line([30, y, 470, y], '#a9bccb', 2) for y in range(90, 690, 46)]; skriv(d, (45, 66), 'glödlampor 40 W\nkattsand (Berit?)\nmer kaffe', f('patrick-hand', 50), '#26356b', 'ls', .92); ark(.10, .14, (-.225, -.11, 1.0965), bildmat(bl, 'block'), 12, .0008); lagg(cyl(.0035, .13, (0, 0, 0), enkel('#b8871f', .5), seg=6, fas=.001), (-.17, -.17, 1.1), (0, 90, 35))
PK += [('tablan', gt.v(0, 0, 2.02)), ('telefonen', gt.v(.03, -.1, 1.17))]

# ---------- Fotot och småtavlorna ----------
FOTO = HIT('fotot.webp'); AFF = HIT('affisch-79.webp')
def bild(p, w, h, farg='#6b5a44'):
    if os.path.exists(p): return Image.open(p).convert('RGB')
    print('SAKNAS', p); return papper(w, h, farg, 14, 9)
with plats(56, RV - .02) as gf:
    im = bild(FOTO, 1200, 900); k_ = im.size[0] / 1200; pp = im.crop([int(q * k_) for q in (47, 47, 1155, 857)])  # bildens egen ram byts mot en modellerad
    tavla(.62, .453, bildmat(pp, 'foto-passe', .45, .02), MAH, (0, 0, 1.72), .055, .035); tavelram(.612, .445, .008, .012, GU, (0, 0, 1.72)); ror([(-.2, .0, 1.98), (0, .0, 2.3), (.2, .0, 1.98)], .0015, MS, 6, 1); lagg(svarv([(0, .02), (.01, .018), (.012, .004), (0, 0)], MS, 16, 3), (0, .01, 2.3), (90, 0, 0))
    ljus('AREA', (0, -.5, 2.6), (0, 0, 1.72), 3.2, '#ffcf98', .25, .1, syns=False)
with plats(64.6, RV - .02):
    im = papper(700, 900, '#dccba2', 7, 33, .25); d = ImageDraw.Draw(im); d.rectangle([40, 40, 660, 860], outline='#4a3520', width=4); bx = [100, 330, 600, 760]; d.rectangle(bx, outline='#3a2a1a', width=5); d.polygon([(80, 330), (350, 170), (620, 330)], outline='#3a2a1a', width=5)
    for i in range(5): x = 130 + i * 98; d.rectangle([x, 380, x + 50, 480], outline='#3a2a1a', width=4); d.rectangle([x, 560, x + 50, 760], outline='#3a2a1a', width=4); d.arc([x, 535, x + 50, 585], 180, 360, '#3a2a1a', 4)
    fenix(d, 350, 275, 130, '#3a2a1a'); skriv(d, (350, 100), 'LILLA FENIX · 1911', f('playfair-display', 46, 600), '#3a2a1a'); skriv(d, (350, 815), 'Fasad mot Hamngatan', f('source-serif-4', 32), '#3a2a1a'); tavla(.24, .31, bildmat(im, 'fasad'), MAH, (0, 0, 1.92), .028, .025)
    im = papper(700, 500, '#d8c394', 7, 34, .25); d = ImageDraw.Draw(im); d.rounded_rectangle([40, 40, 660, 460], 40, outline='#7a1c16', width=8); skriv(d, (350, 150), 'PARKETT', f('playfair-display', 84, 700), '#7a1c16'); skriv(d, (350, 270), 'Rad 7 · Plats 12', f('source-serif-4', 54, 600), '#2a1a12'); skriv(d, (350, 380), '2 kronor, garderob ingår', f('source-serif-4', 38), '#2a1a12'); tavla(.24, .17, bildmat(im, 'biljett'), MAH, (0, 0, 1.55), .028, .025)
PK += [('tavlan', gf.v(0, 0, 1.72))]

# ---------- Affischen ----------
with plats(78.5, RV - .03) as ga:
    tavla(.80, 1.0667, bildmat(bild(AFF, 900, 1200, '#7a2a1c'), 'affisch', .55, .05, .15), GU, (0, 0, 1.83), .055, .04)
    ljus('AREA', (0, -.55, 2.85), (0, 0, 1.85), 6, '#ffcf98', .5, .08, syns=False); lagg(cyl(.02, .5, (0, 0, 0), MS), (-.25, -.2, 2.55), (0, 90, 0)); ror([(0, .02, 2.45), (0, -.08, 2.58), (0, -.2, 2.56)], .006, MS, 10)
PK += [('affischen', ga.v(0, 0, 1.83))]

# ---------- Garderoben ----------
LAGE = {}
with plats(105, RV * math.cos(rad(17))) as gg:
    BG = 2.57; DG = 1.15; NV = malat('#2d3a33', .55, .5); portal(BG - .02, 2.5, .22)
    lada(BG, .04, 2.55, (0, DG, 1.27), NV, 0); [lada(.04, DG, 2.55, (x * BG / 2, DG / 2, 1.27), NV, 0) for x in (-1, 1)]; lada(BG, DG, .04, (0, DG / 2, 2.55), NV, 0); lada(BG, DG + .3, .02, (0, DG / 2, -.012), GOLV, 0)
    for i in range(17): lada(.012, .012, 2.0, ((i - 8) * .15, DG - .022, 1.0), NV, .004)
    lada(BG - .06, .34, .03, (0, DG - .18, 1.93), MAHX, .006); lada(BG - .06, .03, .14, (0, DG - .03, 1.72), MAHX, .006); [lada(.03, .3, .16, (x, DG - .17, 1.84), MAH, .006) for x in (-1.2, -.4, .4, 1.2)]
    rst = cyl(.014, BG - .06, (0, 0, 0), MS); lagg(rst, (-BG / 2 + .03, .62, 1.78), (0, 90, 0))
    skylt('GARDEROB', .9, .15, (0, -.03, 2.585), 's-gard', .6)
    TR = ek('x'); KN = enkel('#1a120c', .3)
    plag = [  # (material, mått) – sju ytterplagg
        ('kappa', tyg('#6e6a60', 200), dict(L=1.12, b=.42, krage='slag', knapp=KN, vid=1.25, fro=1)),
        ('jakt', rutigt('#7a1f16', '#231512', '#0d0b0a', 7), dict(L=.80, b=.54, d=.2, krage='sta', knapp=MS, fro=2, arm=.072)),
        ('rock', tyg('#0c0c0f', 320, .7, .4), dict(L=1.08, b=.45, krage='slag', knapp=KN, fro=3, slag=enkel('#101014', .35))),
        ('dun', enkel('#1f4a52', .45), dict(L=.92, b=.46, d=.2, krage='luva', fro=4, arm=.07)),
        ('pals', sammet('#3b2313', .5), dict(L=1.02, b=.48, d=.22, krage='pals', knapp=KN, fro=5, arm=.075)),
        ('trench', tyg('#a98a5c', 260, .7, .1), dict(L=1.10, b=.45, krage='slag', knapp=KN, fro=6, vid=1.2)),
        ('ulster', tyg('#27324a', 180), dict(L=1.16, b=.48, krage='slag', knapp=MS, fro=7, d=.18))]
    for i, (nm, m_, k_) in enumerate(plag):
        x = (i - 3) * .335; vr = [38, 30, 34, 26, 33, 38, 30][i]
        with grupp((x, .62, 1.61), vr) as gp:
            V = rock(m_, galge=TR, krok=KR, **k_)
            if nm == 'dun':
                for z in np.arange(-.16, -.9, -.105): pass
            if nm == 'ulster': ror([(-.07, -.08, .02), (-.03, -.13, -.1), (-.05, -.13, -.45), (-.045, -.14, -.62)], .035, rutigt('#8a1f1a', '#c9b78a', '#1d2a22', 14), 14)
            if nm == 'kappa': ror([(.06, -.07, .03), (.08, -.125, -.12), (.1, -.13, -.5)], .03, tyg('#b9a27c', 120), 14)
        LAGE[nm] = (gg, x, vr)
        im = Image.new('RGB', (200, 200), '#b08a40'); d = ImageDraw.Draw(im); d.ellipse([6, 6, 193, 193], fill='#efe6d0', outline='#3a2a18', width=8); skriv(d, (100, 96), str(i + 1), f('playfair-display', 120, 700), '#1a120c'); q = Image.new('RGBA', (200, 200), (0, 0, 0, 0)); mk = Image.new('L', (200, 200), 0); ImageDraw.Draw(mk).ellipse([4, 4, 195, 195], fill=255); q.paste(im, (0, 0), mk); kort(.06, .06, (x, DG - .046, 1.735), bildmat(q, f'nr{i}', .3, alfa=True), (90, 0, 0), 0)
    # hattar, vantar, stövlar, paraplyer
    FI = tyg('#2a211b', 300, .95, .6); lagg(svarv([(0, .13), (.05, .135), (.085, .11), (.092, .02), (.095, .006), (.15, .0), (.165, .008), (.15, .004), (.09, .0), (0, .0)], FI, 64, 5, form=lambda x, y, z, a: (x * .92, y * 1.1, z - (.02 * abs(x) / .1 if z > .09 else 0))), (-.8, DG - .2, 1.955), (0, 0, 20)); lagg(svarv([(.0, .0), (.1, .0), (.115, .02), (.112, .05), (.105, .06), (.1, .13), (.05, .17), (0, .175)], tyg('#7b2c23', 90), 48, 5), (.15, DG - .2, 1.95)); lagg(svarv([(0, .0), (.02, .0), (.03, .02), (.026, .04), (0, .045)], tyg('#e7dcc6', 90), 24, 5), (.15, DG - .2, 2.115))
    lagg(svarv([(.0, .0), (.125, 0), (.14, .03), (.13, .085), (.1, .1), (0, .1)], sammet('#40281a', .7), 48, 5), (.85, DG - .2, 1.95)); [lada(.10, .2, .035, (-.25 + x, DG - .2, 1.965 + z), enkel('#2a1a10', .5), .016, (0, 0, r_), 4) for x, z, r_ in ((0, 0, 10), (.03, .03, -12))]
    GM = enkel('#16211b', .35); SK = lader('#1a100a', .4)
    def stovel(x, y, vr, m, h=.34):
        with grupp((x, y, 0), vr):
            vs = []; fs = []; N = 26; prof = [(0, .05, .145, -.045), (.02, .052, .15, -.045), (.05, .048, .138, -.04), (.085, .044, .10, -.012), (.12, .043, .066, .018), (.18, .045, .056, .03), (h * .75, .052, .062, .03), (h, .056, .066, .03)]
            for z, bx, by, yo in prof: vs += [(bx * math.cos(a), yo + by * math.sin(a), z) for a in np.linspace(0, 2 * pi, N, endpoint=False)]
            for j in range(len(prof) - 1):
                for i in range(N): fs.append((j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i))
            fs.append(tuple(range(N))[::-1]); o = obj(vs, fs, m); mod(o, 'SUBSURF', levels=1, render_levels=2); mod(o, 'SOLIDIFY', thickness=.004)
            lada(.105, .30, .018, (0, -.045, .009), enkel('#0a0807', .8), .008)
    for i, (x, m, h) in enumerate(((-1.0, GM, .34), (-.62, SK, .15), (-.25, lader('#3a2415', .5), .30), (.2, SK, .13), (.6, lader('#24160e', .45), .26), (.95, GM, .30))): stovel(x, .82 + .03 * (i % 2), 8 - 5 * i, m, h); stovel(x + .125, .84, 3 * i - 6, m, h)
    im = Image.new('RGBA', (900, 300), (0, 0, 0, 0)); r_ = np.random.default_rng(3); n_ = np.array(Image.fromarray(r_.normal(size=(9, 26)).astype(np.float32), 'F').resize((900, 300), Image.BICUBIC)); a_ = np.zeros((300, 900, 4), np.uint8); a_[..., :3] = 190; a_[..., 3] = np.clip((np.abs(n_) < .05) * 60, 0, 255); kort(2.3, .7, (0, .72, .003), bildmat(sudda(Image.fromarray(a_, 'RGBA'), 2), 'saltrand', .8, alfa=True), (0, 0, 0), 0)
    with grupp((1.08, .3, 0)):
        svarv([(.0, .0), (.1, .0), (.105, .02), (.1, .5), (.11, .52), (.1, .52), (.092, .03), (0, .02)], MS, 40, 0); [ror([(x, y, .03), (x * 1.8, y * 1.8 + .02, .78)], lambda t: .022 - .012 * t, m, 12, 1) for x, y, m in ((-.03, .0, enkel('#101012', .7)), (.03, .02, tyg('#3f1216')))]; ror([(-.054, .02, .78), (-.056, .02, .86), (-.03, .0, .9), (-.01, -.0, .86)], .010, TR, 12); ror([(.054, .055, .78), (.056, .055, .9)], .012, TR, 12)
    ljus('AREA', (0, .35, 2.5), (0, .55, 0), 26, '#ffd0a0', .5, .25, syns=False); lk = lagg(svarv([(.02, .0), (.09, -.05), (.1, -.09), (.095, -.09), (.0, -.02)], enkel('#d9cfb4', .3), 40, 4), (0, .3, 2.5)); q = lagg(svarv([(0, .03), (.03, .0), (0, -.03)], glod('#ffbf7a', 9), 20, 5), (0, .3, 2.43)); q.visible_diffuse = False
PK += [('garderoben', gg.v(0, .5, 1.25))]
# rockens foder och boken (syns bara i senare lägen)
with grupp(gg.v((2 - 3) * .335 - .02, -.12, 1.62), -105 + 6) as glf:
    FO = enkel('#5b1a2c', .32, 0, **{'Sheen Weight': .3}); RK = plag[2][1]
    def flik(oppen):
        """Rocken uppslagen: ytterstycke, foder med innerficka och uppsprättad söm"""
        Wv = lambda z: .06 + .165 * min(1, z / .075) ** .6 + .035 * max(0, z - .1); L_ = .98; nx, nz = 90, 130
        ck = lambda x, z: max(0, 1 - ((x - .02) / .13) ** 2) * max(0, 1 - ((z - .50) / .14) ** 2)
        Yv = lambda x, z: .020 * math.sin(x * 21 + z * 2.5) * (.2 + z) + .010 * math.sin(x * 47 - z * 4) * (.1 + z) - .045 * (1 - (x / Wv(z)) ** 2) * 0 + .03 * (abs(x) / Wv(z)) ** 3 - (.028 * ck(x, z) if True else 0)
        def nat(x0f, x1f, lyft, mt, tj, z0=.0, z1=L_, hal=None):
            vs = []; fs = []
            for j in range(nz + 1):
                z = z0 + (z1 - z0) * j / nz
                for i in range(nx + 1): x = x0f(z) + (x1f(z) - x0f(z)) * i / nx; vs.append((x, Yv(x, z) - lyft, -z))
            for j in range(nz):
                for i in range(nx):
                    q = j * (nx + 1) + i
                    if hal and hal(vs[q][0], -vs[q][2]): continue
                    fs.append((q, q + 1, q + nx + 2, q + nx + 1))
            o = obj(vs, fs, mt); mod(o, 'SOLIDIFY', thickness=tj); return o
        nat(lambda z: -Wv(z), lambda z: Wv(z), -.03, RK, .006); sz = .415; oh = .030 if oppen else .008
        nat(lambda z: -Wv(z) + .03, lambda z: Wv(z) - .03, 0, FO, .002, .03, L_ - .03, lambda x, z: -.05 < x < .09 and abs(z - sz - .004 * math.sin(x * 60)) < oh * (1 - ((x - .02) / .075) ** 2))
        nat(lambda z: -.004, lambda z: .004, .006, FO, .002, .05, L_ - .03)
        kb = lambda z: .052 + .045 * math.exp(-((z - .24) / .13) ** 2)
        for sg in (-1, 1):
            nat(lambda z: sg * (Wv(z) + .012), lambda z: sg * (Wv(z) + .012 - kb(z)), .016, RK, .006, .02, L_)
            nat(lambda z: sg * (Wv(z) + .006 - kb(z)), lambda z: sg * (Wv(z) + .004 - kb(z) - .006), .017, enkel('#2c0c14', .4), .003, .05, L_)
            v_ = [(sg * (.118 + .034 * math.cos(a)), Yv(sg * .118, .19) - .007, -.19 + .085 * math.sin(a)) for a in np.linspace(0, 2 * pi, 40, endpoint=False)]; obj(v_, [tuple(range(40))], enkel('#14060a', .9)); ror(v_ + v_[:1], .0045, FO, 8, 1)
            ror([(sg * .19, .03, -.08), (sg * .25, .05, -.2), (sg * .30, .05, -.45), (sg * .31, .03, -.72)], .058, RK, 24)
        ror([(-.075, .005, -.045), (-.055, -.012, .008), (0, .03, .028), (.055, -.012, .008), (.075, .005, -.045)], .017, RK, 14)
        for i in range(15):
            x = -.045 + .13 * i / 14; r_ = random.Random(i); y = Yv(x, sz) - .004; ut = oh * (1 - ((x - .02) / .075) ** 2); z = -sz + ut
            if oppen: ror([(x, y, z), (x + r_.uniform(-.006, .006), y - .010, z - .004), (x + r_.uniform(-.012, .012), y - .013, z - .018)], .0008, enkel('#e2d4ba', .7), 6, 3)
            else: ror([(x - .004, y - .001, z + .006), (x, y - .006, -sz), (x + .004, y - .001, -sz - ut - .006)], .0010, enkel('#e2d4ba', .7), 6, 3)
        if not oppen: ror([(.085, Yv(.085, sz) - .004, -sz - .01), (.10, Yv(.1, sz) - .012, -sz - .03), (.093, Yv(.09, sz) - .010, -sz - .062)], .0010, enkel('#e2d4ba', .7), 6)
        o = nat(lambda z: -.135, lambda z: -.045, .006, FO, .003, .30, .318); nat(lambda z: -.133, lambda z: -.047, .0035, enkel('#12060a', .9), .001, .295, .302)
        im = Image.new('RGB', (600, 260), '#0d0d10'); d = ImageDraw.Draw(im); d.rectangle([10, 10, 589, 249], outline='#a58a4a', width=5); skriv(d, (300, 130), 'L. VIDAL', f('playfair-display', 104, 700), '#e6cc88'); kort(.098, .0425, (0, Yv(0, .075) - .012, -.075), bildmat(im, 'etikett-rock', .5), (90, 0, 0), .001)
        ror([(-.19, .03, -.055), (-.1, .02, -.01), (0, .02, .03), (.1, .02, -.01), (.19, .03, -.055)], .012, TR, 10); ror([(0, .02, .03), (0, .02, .12), (.02, .02, .15), (0, .02, .172), (-.02, .02, .155)], .0022, KR, 8)
        ljus('AREA', (-.25, -1.0, .35), (0, 0, -.35), 12, '#ffdcb0', .4, syns=False)
    with grupp((0, 0, 0)) as fl1: flik(False)
    with grupp((0, 0, 0)) as fl2:
        flik(True)
        with grupp((.022, -.072, -.40), 0, 0) as gb:
            BO = lader('#0a0908', .4, .7); lada(.15, .046, .205, (0, .008, 0), BO, .006); lada(.143, .038, .2, (.006, .008, .0), enkel('#c9b78e', .9), .001); ror([(.03, -.017, .105), (.031, -.018, .0), (.03, -.017, -.105)], .0022, enkel('#7a1418', .6), 8); [lada(.026, .0495, .026, (sg * .066, .008, sz * .092), MS, .003) for sg in (1,) for sz in (-1, 1)]
            im = Image.new('RGBA', (400, 200), (0, 0, 0, 0)); fenix(ImageDraw.Draw(im), 200, 110, 170, (196, 152, 74, 255)); kort(.09, .045, (-.012, -.0156, .035), bildmat(im, 'bok-fenix', .4, alfa=True), (90, 0, 0), 0)
        gb.e.rotation_euler = (rad(-6), rad(-9), 0)
def barn(e):
    for o in e.children_recursive: yield o
def visa(e, v):
    for o in barn(e):
        if o.name not in MALLAR: o.hide_render = not v
MALLAR = {o.name for o in bpy.data.objects if o.hide_render}
visa(fl1.e, False); visa(fl2.e, False)

# ---------- Logegången ----------
with plats(138, RV * math.cos(rad(6.5))) as gk:
    b = .996; portal(b, 2.3, .2); KV = malat('#8a7a55', .6, .6); KN2 = malat('#3c4a3c', .5, .6); Lk = 3.4
    for x in (-1, 1): lada(.04, Lk, 1.2, (x * b / 2, Lk / 2 + .1, .6), KN2, 0); lada(.04, Lk, 1.4, (x * (b / 2), Lk / 2 + .1, 1.9), KV, 0); lada(.03, Lk, .03, (x * (b / 2 - .012), Lk / 2 + .1, 1.2), MAH, .005)
    lada(b + .3, .04, 2.6, (0, Lk + .1, 1.3), KV, 0); lada(b, Lk, .04, (0, Lk / 2 + .1, 2.5), KV, 0); lada(b, Lk + .4, .02, (0, Lk / 2, -.012), GOLV, 0); lada(b + .1, .2, .3, (0, .12, 2.45), MAHX, 0); lada(.62, Lk - .2, .006, (0, Lk / 2 + .2, .002), tyg('#4a1216', 60), .002)
    lada(.8, .05, 2.05, (0, Lk + .06, 1.03), ek('z'), .005); [lada(.28, .012, .7, (x, Lk + .03, z), ek('z'), .01) for x in (-.18, .18) for z in (.55, 1.5)]; lagg(svarv([(0, .05), (.022, .045), (.026, .03), (.01, .02), (.01, 0), (0, 0)], MS, 24, 4), (.32, Lk + .03, 1.02), (90, 0, 0))
    ror([(b / 2 - .05, .2, 2.4), (b / 2 - .05, 1.5, 2.41), (b / 2 - .05, Lk, 2.4)], .018, MS, 10); ror([(b / 2 - .09, .2, 2.44), (b / 2 - .09, Lk, 2.44)], .010, KV, 8)
    cyl(.004, .25, (0, 1.9, 2.23), KN, seg=8); q = lagg(svarv([(0, .04), (.03, .01), (.022, -.03), (0, -.045)], glod('#ffb870', 10), 24, 5), (0, 1.9, 2.2)); q.visible_diffuse = False; q.visible_shadow = False; lagg(svarv([(.02, .05), (.13, -.0), (.14, -.012), (.02, .04)], malat('#2b4a3e', .3), 40, 0), (0, 1.9, 2.21)); ljus('POINT', (0, 1.9, 2.12), w=14, farg='#ffb878', stl=.04, syns=False)
    im = papper(700, 460, '#efe8d6', 4, 41, .1); d = ImageDraw.Draw(im); d.rectangle([18, 18, 681, 441], outline='#7a1c16', width=5); skriv(d, (350, 230), 'TYSTNAD\nunder numren', f('playfair-display', 92, 600), '#7a1c16'); tavla(.30, .197, bildmat(im, 'tystnad'), MAH, (-b / 2 + .024, 1.3, 1.65), .02, .015, True, (0, 0, 90))
    lada(.34, .4, .5, (.3, 2.6, .25), ek('x'), .008); [lada(.36, .42, .012, (.3, 2.6, z), MS, .003) for z in (.1, .4)]
    skylt('LOGERNA', .7, .13, (0, -.03, 2.39), 's-loger', .6)
    for sg in (-1,): o = gardin(.5, 2.2, sammet('#1d3a33'), 6, .04, (1.05, .4), 1, 9); lagg(o, (-b / 2 + .02, .1, .03))
    lagg(cyl(.012, b, (0, 0, 0), MS), (-b / 2, .1, 2.23), (0, 90, 0)); ror([(-b / 2 + .0, .1, 1.1), (-b / 2 + .1, .02, 1.06), (-b / 2 + .24, .05, 1.08), (-b / 2 + .1, .17, 1.1)], .009, GU, 10)
PK += [('dorr-logen', gk.v(0, 0, 1.0))]

# ---------- Pentryts dörr ----------
def enkeldorr(b, h, m=None, handtag=1, spegel=False):
    """Fyllningsdörr med framsidan vid y=.06"""
    m = m or MAH; lada(b, .045, h, (0, .085, h / 2 + .005), m, .004)
    for z, hh in ((.42, .56), (1.02, .34)) if spegel else ((.42, .56), (1.02, .34), (1.62, .6)): tavelram(b - .32, hh, .035, .022, m, (0, .062, z)); lada(b - .38, .014, hh - .06, (0, .058, z), m, .010)
    x = handtag * (b / 2 - .065); lada(.045, .006, .2, (x, .058, 1.02), MS, .003); ror([(x, .058, 1.05), (x, .012, 1.05), (x - handtag * .02, .006, 1.05), (x - handtag * .115, .008, 1.047)], .0085, MS, 14); lagg(svarv([(0, .002), (.007, .002), (.009, 0), (0, 0)], MORK, 16, 0), (x, .054, .965), (90, 0, 0))
with plats(157, RV - .13) as gpe:
    portal(.78, 2.1, .16); enkeldorr(.77, 2.09, MAH, 1); skylt('PENTRY', .42, .10, (0, -.03, 2.19), 's-pent', .58)
    im = papper(600, 420, '#f2ecd9', 3, 43, .1); d = ImageDraw.Draw(im); skriv(d, (300, 200), 'Diska er kopp.\nDen diskar inte sig själv.', f('patrick-hand', 60), '#1d2c5e'); kort(.17, .119, (-.02, .0335, 1.68), bildmat(im, 'diska'), (90, 0, -1.5), .001)

# ---------- Soffan och kaffebordet ----------
with plats(180, 3.78) as gs:
    SO = sammet('#1f4238', .35); b = 2.1
    lada(b, .74, .16, (0, 0, .22), MAH, .02); [lagg(svarv([(0, 0), (.02, 0), (.03, .03), (.022, .06), (.038, .11), (.04, .15), (0, .15)], MAH, 24, 4), (x, y, 0)) for x in (-.95, 0, .95) for y in (-.3, .3)]
    for i in range(3): o = lada(.67, .66, .17, ((i - 1) * .685, -.04, .375), SO, .055, seg=8); o.data.polygons.foreach_set('use_smooth', [True] * 6)
    o = stoppning(b, .52, SO, .2, .045, 80, enkel('#1a3830', .7), .02); lagg(o, (0, .22, .42), (-10, 0, 0)); lada(b, .1, .5, (0, .36, .66), SO, .04, (-10, 0, 0)); ror([(-b / 2, .30, .95), (-b / 2 + .3, .33, 1.0), (0, .33, 1.05), (b / 2 - .3, .33, 1.0), (b / 2, .30, .95)], .034, MAH, 14)
    for sg in (-1, 1): lagg(cyl(.095, .7, (0, 0, 0), SO, fas=.02), (sg * (b / 2 + .02), .33, .60), (90, 0, 0)); lada(.13, .68, .32, (sg * (b / 2 + .02), -.0, .42), SO, .03); lagg(svarv([(0, .012), (.05, .010), (.085, .004), (.09, 0), (0, 0)], MAH, 32, 4), (sg * (b / 2 + .02), -.375, .60), (90, 0, 0))
    KU = sammet('#6d1a1e', .3); 
    for x, vr, m in ((-.72, 14, KU), (.75, -18, sammet('#8a6424', .3))):
        v_ = []; f_ = []; n = 24
        for sg in (-1, 1):
            for j in range(n + 1):
                for i in range(n + 1): u, v = 2 * i / n - 1, 2 * j / n - 1; e = (1 - u ** 4) * (1 - v ** 4); v_.append((u * .21 * (1 - .10 * (1 - v * v)), sg * .075 * max(0, e) ** .55, v * .21 * (1 - .10 * (1 - u * u))))
        for s_ in range(2):
            for j in range(n):
                for i in range(n): q = s_ * (n + 1) ** 2 + j * (n + 1) + i; f_.append((q, q + 1, q + n + 2, q + n + 1))
        o = obj(v_, f_, m); ratt(o); lagg(o, (x, .1, .64), (-20, vr * .5, vr))
    # filt över armstödet
    FL = rutigt('#5e6a52', '#2d3a34', '#c8b88a', 11); v_ = []; f_ = []; nx, nz = 40, 60
    for j in range(nz + 1):
        s_ = j / nz * 1.05 - .42
        for i in range(nx + 1):
            y = (i / nx - .5) * .5; r_ = .112; th = s_ / r_
            if abs(th) < pi / 2: X, Z = r_ * math.sin(th), r_ * math.cos(th)
            else: X, Z = r_ * (1 if th > 0 else -1), -(abs(th) - pi / 2) * r_
            v_.append((X + .008 * math.sin(i * .7 + j * .15) * min(1, abs(th) / 2), y + .02 * math.sin(j * .12), Z))
    for j in range(nz):
        for i in range(nx): q = j * (nx + 1) + i; f_.append((q, q + 1, q + nx + 2, q + nx + 1))
    o = obj(v_, f_, FL); mod(o, 'SOLIDIFY', thickness=.006); lagg(o, (b / 2 + .02, .0, .60))
with plats(180, RV - .03):  # målningen ovanför soffan
    im = Image.new('RGB', (1500, 900), '#1a1412'); d = ImageDraw.Draw(im)
    for i in range(40): t = i / 39; d.ellipse([750 - 760 * (1 - t), 560 - 620 * (1 - t), 750 + 760 * (1 - t), 560 + 520 * (1 - t)], tuple(int(a + (b_ - a) * t ** 1.4) for a, b_ in zip((26, 18, 18), (188, 92, 34))))
    for i, (s_, c) in enumerate(((880, '#5e1710'), (820, '#a53a18'), (740, '#d8792a'), (600, '#edb552'))): fenix(d, 750 + (i % 2) * 6, 470, s_, c)
    a_ = np.asarray(sudda(im, 3), np.float32); r_ = np.random.default_rng(6); st = np.array(Image.fromarray(r_.normal(size=(300, 90)).astype(np.float32), 'F').resize((1500, 900), Image.BICUBIC)); a_ = np.clip(a_ * (1 + .13 * st[..., None]) + st[..., None] * 6, 0, 255); tavla(1.35, .81, bildmat(Image.fromarray(a_.astype(np.uint8)), 'malning', .4, .25), GU, (0, 0, 1.92), .10, .06, False)
with plats(180, 2.62) as gb_:
    b, dj, h = 1.15, .62, .47; lada(b, dj, .03, (0, 0, h - .015), MAHX, .012); lada(b - .1, dj - .1, .07, (0, 0, h - .06), MAHX, .01); [ror([(x * (b / 2 - .08), y * (dj / 2 - .08), h - .04), (x * (b / 2 - .06), y * (dj / 2 - .06), .2), (x * (b / 2 - .02), y * (dj / 2 - .02), .0)], lambda t: .024 - .009 * t, MAH, 14) for x in (-1, 1) for y in (-1, 1)]
    duk = Image.new('RGB', (1000, 600), '#d9cfb8'); d = ImageDraw.Draw(duk); [d.rectangle([k_, k_, 999 - k_, 599 - k_], outline='#b9a98a', width=2) for k_ in (18, 30)]; rr_ = np.random.default_rng(7); a_ = np.asarray(duk, np.float32) * (1 + .06 * rr_.normal(size=(600, 1000, 1))); [ImageDraw.Draw(duk)]; duk = Image.fromarray(np.clip(a_, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(duk, 'RGBA'); d.ellipse([228, 392, 300, 464], outline=(96, 58, 28, 120), width=5); d.ellipse([700, 120, 768, 188], outline=(96, 58, 28, 80), width=4)
    ark(.92, .46, (0, -.0, h + .0012), bildmat(duk, 'loper', .92, .5), 0, .0004)
    POR = porslin(); KF = enkel('#1c0d05', .06, 0, **{'Coat Weight': 1.0}); KF2 = enkel('#2b1a10', .35); SI = krom(); RA = enkel('#7a1c16', .3)
    for (x, y, vr, fy_, sk, kf) in ((-.43, -.17, 25, .044, True, KF2), (-.20, -.215, -50, .006, True, KF), (.43, -.19, 200, .012, False, KF), (.46, .15, 150, .003, True, KF), (-.45, .16, 80, .009, False, KF)): koppfat(POR, kf, (x, y, h + .003), vr, RA, SI if sk else None, fyllt=fy_)
    with grupp((.09, .0, h + .003)):  # fatet med sju bakelser
        svarv([(0, .012), (.06, .012), (.07, .0), (.075, .0), (.075, .012), (.15, .022), (.168, .028), (.169, .031), (.15, .026), (0, .018)], POR, 80, 3); [lagg(svarv([(.162, 0), (.1626, .001), (.162, .002), (.161, .001), (.162, 0)], RA, 80, 0), (0, 0, .0285))]
        BU = M('bulle'); c = BU.co(); sz = BU.n('SeparateXYZ', i={'Vector': c}).outputs[2]; BU.ut(BU.p(BU.mix(BU.ramp(BU.brus(c, 40, 4), (.4, 0.0), (.7, .4)), BU.ramp(sz, (.0, '#d9a860'), (.018, '#8a4a18'), (.036, '#5e2a0c')), '#3f1c08'), .5, normal=BU.bump(BU.brus(c, 60, 4), .15, .002)))
        GR = enkel('#efe6cf', .55, 0, **{'Subsurface Weight': .3, 'Subsurface Radius': (.01, .008, .005)}); LK = M('lock'); c = LK.co(); n_ = LK.ramp(LK.brus(c, 45, 6, .7), (.30, 0.0), (.44, 1.0)); LK.ut(LK.p(LK.mix(n_, '#8a4a18', '#f2ece0'), .8, normal=LK.bump(n_, .3, .001)))
        for i in range(7):
            a = i * pi / 3; x, y = (0, 0) if i == 6 else (.098 * math.cos(a), .098 * math.sin(a)); rr = random.Random(i)
            with grupp((x, y, .021), i * 53):
                svarv([(0, 0), (.034, .0), (.043, .012), (.042, .028), (.034, .036), (0, .036)], BU.m, 40, 5); o = svarv([(0, .034), (.034, .034), (.043, .043), (.038, .054), (.0, .057)], GR, 48, 5, form=lambda x, y, z, a: (x * (1 + .07 * math.sin(9 * a)), y * (1 + .07 * math.sin(9 * a)), z)); o = svarv([(0, .0), (.034, .0), (.037, .005), (.028, .019), (0, .025)], LK.m, 40, 5); lagg(o, (.002, 0, .051 - rr.random() * .004), (rr.uniform(-9, 9), rr.uniform(-9, 9), 0))
    with grupp((.13, .21, h + .003), 200):  # kaffekanna
        KA = enkel('#7a1c16', .18, 0, **{'Coat Weight': .8}); svarv([(0, .0), (.062, .0), (.068, .008), (.074, .05), (.066, .13), (.05, .185), (.052, .20), (.047, .2), (.045, .185), (0, .18)], KA, 64, 6); svarv([(.05, .20), (.048, .208), (.02, .222), (.008, .226), (.008, .236), (.014, .246), (.0, .254)], KA, 48, 4); ror([(.055, 0, .06), (.095, 0, .09), (.108, 0, .15), (.125, 0, .175)], lambda t: .016 - .008 * t, KA, 16); ror([(-.05, 0, .175), (-.10, 0, .18), (-.115, 0, .12), (-.072, 0, .05)], .008, enkel('#0c0806', .3), 14)
    with grupp((-.2, .13, h + .003)): svarv([(0, 0), (.03, 0), (.045, .025), (.042, .05), (.045, .055), (.041, .055), (.038, .048), (0, .045)], POR, 40, 5); [lada(.013, .013, .013, (rr_.uniform(-.022, .022), rr_.uniform(-.022, .022), .052 + .004 * i), enkel('#f5f1e8', .7), .001, (rr_.uniform(0, 40), rr_.uniform(0, 40), i * 30)) for i in range(9)]
    with grupp((-.32, .06, h + .003), 30): svarv([(0, 0), (.022, 0), (.03, .02), (.024, .05), (.028, .062), (.025, .062), (.02, .045), (0, .04)], POR, 40, 5); ror([(.024, 0, .05), (.042, 0, .045), (.028, 0, .02)], .003, POR, 8)
    im = papper(400, 400, '#f3eee2', 3, 51, .02); d = ImageDraw.Draw(im); [d.regular_polygon((60 + 280 * a, 60 + 280 * b_, 22), 4, 0, '#7a1c16') for a in (0, 1) for b_ in (0, 1)]; [ark(.16, .16, (.33 + .004 * i, .04, h + .003 + .0012 * i), bildmat(im, 'servett', .9, .4), 20 + 6 * i, .0008, i) for i in range(4)]
PK += [('kaffet', gb_.v(0, 0, .52))]
for a, r_, vr, m in ((158, 2.75, 118, sammet('#6d1a1e', .35)), (203, 2.75, -118, sammet('#6d1a1e', .35))):
    with plats(a, r_, vrid=vr): stol(m, MAH)

# ---------- Porten mot gatan ----------
with plats(-142, 4.13) as gd:
    portal(1.62, 2.4, .26); SN = M('sno'); SN.ut(SN.p('#dfe8f5', .7, normal=SN.bump(SN.brus(SN.co(), 6, 6), .4, .03), **{'Subsurface Weight': .3, 'Subsurface Radius': (.05, .06, .08)}))
    FR = M('frost'); c = FR.co(); v = FR.n('TexVoronoi', feature='DISTANCE_TO_EDGE', i={'Vector': c, 'Scale': 14}).outputs[0]; kf = FR.math('ADD', FR.brus(c, 9, 8, .7, 1.5), FR.math('MULTIPLY', v, .6)); em = FR.n('Emission', i={'Color': FR.ramp(kf, (.35, '#16305c'), (.6, '#4a78b8'), (.8, '#b9d2f0')), 'Strength': .85}); gl = FR.n('BsdfGlossy', i={'Roughness': .12}); mx = FR.n('MixShader', i={0: .1}); FR.satt(mx.inputs[1], em.outputs[0]); FR.satt(mx.inputs[2], gl.outputs[0]); FR.ut(mx.outputs[0])
    for sg in (-1, 1):
        with grupp((sg * .405, .09, .01)):
            for x, bb in ((-.34, .12), (.34, .12)): lada(bb, .06, 2.38, (x, .03, 1.19), MAH, .006)
            for z, hh in ((.13, .26), (.93, .14), (2.28, .2)): lada(.6, .06, hh, (0, .03, z), MAH, .006)
            lada(.56, .02, .56, (0, .03, .56), MAH, .01); tavelram(.5, .5, .035, .02, MAH, (0, .02, .56)); kort(.58, 1.2, (0, .03, 1.59), FR.m, (90, 0, 0), 0); [lada(.022, .035, 1.2, (x, .022, 1.59), MAH, .005) for x in (-.095, .095)]; [lada(.58, .035, .022, (0, .022, z), MAH, .005) for z in (1.29, 1.59, 1.89)]
            x = -sg * .335; lada(.05, .008, .3, (x, -.004, 1.05), MS, .003); ror([(x, 0, 1.1), (x, -.055, 1.1), (x + sg * .02, -.06, 1.1), (x + sg * .13, -.058, 1.095)], .010, MS, 14)
            lagg(cyl(.011, .5, (0, 0, 0), MS), (x, -.012, .06)); lagg(cyl(.011, .4, (0, 0, 0), MS), (x, -.012, 1.9))
    lada(.1, .02, .12, (0, .05, 1.36), MS, .004); lada(1.3, .75, .022, (0, -.42, .011), tyg('#4a3a24', 60, .98, .1, .9), .008)
    im = Image.new('RGB', (900, 260), '#0a7a3c'); d = ImageDraw.Draw(im); skriv(d, (450, 126), 'NÖDUTGÅNG', f('inter', 122, 700), '#f2fff6'); p_ = os.path.join(bas.TMP, 'nod.png'); im.save(p_); m = M('nod'); t = m.n('TexImage', image=bpy.data.images.load(p_)); m.satt(t.inputs[0], m.co('UV')); m.ut(m.n('Emission', i={'Color': t.outputs[0], 'Strength': 1.3}).outputs[0]); kort(.34, .098, (0, -.075, 2.75), m.m, (90, 0, 0), 0); lada(.36, .05, .115, (0, -.045, 2.75), enkel('#dcdcd6', .5), .006)
    ljus('AREA', (0, -.0, 1.6), (0, -3, .3), 9, '#7fa8e8', 1.1, 1.1, syns=False)
    SM = enkel('#2a221c', .1, 0, Alpha=.45); r_ = random.Random(3)
    for i in range(9): x, y = r_.uniform(-.6, .6), r_.uniform(-1.2, -.85); o = svarv([(0, .0012), (r_.uniform(.03, .08), .0006), (.0, 0)], SM, 40, 3, form=lambda x, y, z, a: (x * (1 + .3 * math.sin(2 * a + i)), y * (1 + .25 * math.cos(3 * a)), z)); lagg(o, (x, y, .0008), (0, 0, i * 40))
    with grupp((1.12, -.25, 0)): svarv([(0, 0), (.12, 0), (.13, .03), (.03, .06), (.022, .3), (.03, .5), (.022, .58), (.10, .62), (.13, .66), (.12, .66), (.09, .635), (0, .63)], MS, 48, 4); cyl(.11, .01, (0, 0, .64), enkel('#c9b890', .95), fas=.002); [ror([(.03 * i - .03, .02 * i, .645), (.03 * i - .028, .02 * i + .004, .68)], .004, enkel('#e9dfc9' if i % 2 else '#b06a2c', .8), 8, 1) for i in range(3)]

# ---------- Kassan ----------
with plats(-106, RV * math.cos(rad(13))) as gka:
    b = 1.98; portal(b - .02, 2.5, .2); dd = 1.5; KV = malat('#3e4a35', .55, .5); KH = 1.02
    lada(b, .06, KH, (0, .1, KH / 2), MAH, .004); [(tavelram(.46, .66, .04, .022, MAH, (x, .07, .52)), lada(.38, .015, .58, (x, .066, .52), MAH, .012)) for x in (-.62, 0, .62)]
    lada(b, .52, .045, (0, .06, KH + .02), MAHX, .014); lada(b - .1, .3, .003, (0, .02, KH + .0435), lader('#17322a', .5, .6), 0)
    lada(b, .06, .5, (0, .12, 2.28), MAH, .004); [lada(.12, .07, 1.1, (x, .12, 1.55), MAH, .008) for x in (-.93, .93)]
    skylt('KASSA', .74, .19, (0, .075, 2.27), 's-kassa', .62); skylt('KONTOR', .3, .075, (.67, .075, 2.27), 's-kontor', .55)
    # gallret
    GY = .12; z0, z1 = 1.065, 2.03
    for i in range(33):
        x = -.86 + i * 1.72 / 32; mitt = abs(x) < .27; zb = z0 + (.36 + .05 * math.cos(x / .27 * pi / 2) if mitt else 0); lagg(cyl(.0055, z1 - zb, (0, 0, 0), MS, seg=10, fas=.001), (x, GY, zb))
    ror([(-.27, GY, z0)] + [(.27 * math.cos(a), GY, z0 + .34 + .08 * math.sin(a)) for a in np.linspace(pi, 0, 13)] + [(.27, GY, z0)], .010, MS, 12, 2); [lada(1.74, .016, .018, (0, GY, z), MS, .004) for z in (z1 - .02, 1.78)]; [lada(.6, .016, .018, (x, GY, z0 + .012), MS, .004) for x in (-.57, .57)]
    for i in range(16): x = -.86 + (i + .5) * 1.72 / 16; lagg(svarv([(.030, -.003), (.034, 0), (.03, .003), (.027, 0), (.03, -.003)], MS, 24, 0), (x, GY, 1.87), (90, 0, 0))
    # rummet innanför
    lada(b, .04, 2.6, (0, dd, 1.3), KV, 0); [lada(.04, dd, 2.6, (x * b / 2, dd / 2 + .1, 1.3), KV, 0) for x in (-1, 1)]; lada(b, dd, .04, (0, dd / 2 + .1, 2.56), KV, 0); lada(b, dd, .02, (0, dd / 2 + .1, -.01), GOLV, 0)
    lada(.72, .04, 2.0, (.52, dd - .03, 1.0), MAH, .005); tavelram(.44, .7, .04, .02, MAH, (.52, dd - .05, 1.45)); lagg(svarv([(0, .05), (.022, .045), (.026, .03), (.01, .02), (.01, 0), (0, 0)], MS, 24, 4), (.24, dd - .05, 1.02), (90, 0, 0))
    r_ = random.Random(8); farger = ['#3a1512', '#17302b', '#2a2620', '#5a4a2c', '#1d2436']; PM = [malat(q, .55) for q in farger]
    for z in (1.32, 1.68, 2.04): lada(1.02, .24, .022, (-.45, dd - .13, z), MAHX, .003)
    for z in (1.33, 1.69):
        x = -.93
        while x < -.0: w = r_.uniform(.035, .06); hh = r_.uniform(.24, .3); lada(w - .003, .19, hh, (x + w / 2, dd - .14, z + hh / 2 + .002), r_.choice(PM), .004); lada(w * .6, .002, .07, (x + w / 2, dd - .236, z + hh * .62), enkel('#d9ccab', .8), 0); x += w + (.10 if r_.random() < .08 else 0)
    [lada(.2, .18, .14, (-.8 + .26 * i, dd - .14, 2.125), enkel(q, .8), .004) for i, q in enumerate(('#6b4a2a', '#54606a', '#7a6a4a'))]
    ka = papper(600, 800, '#efe9da', 3, 61, .06); d = ImageDraw.Draw(ka); d.rectangle([0, 0, 600, 190], '#7a1c16'); skriv(d, (300, 95), 'JANUARI 2027', f('oswald', 74, 600), '#f4ecd8'); [skriv(d, (62 + 80 * ((i + 4) % 7), 260 + 92 * ((i + 4) // 7)), str(i + 1), f('oswald', 46, 400), '#a01a14' if (i + 4) % 7 == 6 or i + 1 in (1, 6) else '#1a1410') for i in range(31)]; tavla(.3, .4, bildmat(ka, 'almanacka', .7), MAH, (-.45, dd - .02, 1.04), .008, .006, False)
    # disken: kassaskrin, lampa, biljettrulle, räknemaskin
    DZ = KH + .045
    with grupp((.0, 0, DZ)) as skrin_:
        pass
    PAM = []
    for i, (fo, bel, dat) in enumerate((('Skeppsviks Elverk', '22 760 kr', '30 november 2026'), ('Hamnbolaget Värme', '18 450 kr', '4 december 2026'), ('Östkustens Försäkring', '9 875 kr', '15 december 2026'))):
        im = Image.new('RGB', (900, 1200), '#c4281e'); d = ImageDraw.Draw(im); im.paste(papper(820, 900, '#f3ebe0', 3, 70 + i, .05), (40, 260)); skriv(d, (450, 110), 'PÅMINNELSE', f('oswald', 130, 600), '#fff3ea'); skriv(d, (450, 212), ('Andra', 'Tredje', 'Andra')[i] + ' gången', f('inter', 46, 600), '#ffe3d6'); fs_ = f('inter', 47, 500); fb = f('inter', 60, 700)
        skriv(d, (90, 330), fo, f('inter', 60, 700), '#1a1410', 'lm'); skriv(d, (90, 440), 'Till:\nLilla Fenix\nHamngatan 8, Skeppsvik', fs_, '#1a1410', 'ls', 1.3); d.line([90, 660, 810, 660], '#999', 3); skriv(d, (90, 730), 'Förföll', fs_, '#1a1410', 'lm'); skriv(d, (810, 730), dat, fs_, '#1a1410', 'rm'); skriv(d, (90, 830), 'Att betala', fb, '#1a1410', 'lm'); skriv(d, (810, 830), bel, fb, '#b01a12', 'rm'); d.line([90, 890, 810, 890], '#999', 3)
        for q in range(5): d.line([90, 950 + q * 38, 780 - 90 * (q % 3), 950 + q * 38], '#b8b0a4', 9)
        PAM.append(bildmat(im, f'pam{i}', .6))
    with grupp((-.0, .0, DZ)) as g1:  # skrinet står på plats
        [ark(.148, .197, (-.02 + .012 * i, -.03 - .012 * i, .001 + .0015 * i), PAM[i], (-8, 5, 14)[i], .0006, i) for i in range(3)]
        KS = malat('#1f3b34', .35, .7)
        def skrinet():
            lada(.30, .21, .115, (0, 0, .062), KS, .010, seg=4); lada(.304, .214, .012, (0, 0, .094), KS, .003); ror([(-.05, 0, .12), (-.05, 0, .142), (.05, 0, .142), (.05, 0, .12)], .004, KR, 10, 2); lagg(cyl(.013, .004, (0, 0, 0), KR, seg=32), (0, -.105, .075), (90, 0, 0)); lada(.003, .002, .012, (0, -.110, .075), MORK, 0); im = papper(400, 160, '#eee3c4', 3, 77, .1); skriv(ImageDraw.Draw(im), (200, 78), 'Växel', f('patrick-hand', 90), '#1d2c5e'); kort(.07, .028, (-.09, -.1065, .06), bildmat(im, 'vaxel'), (90, 0, -1), 0)
        with grupp((0, .045, .006), 3): skrinet()
    with grupp((0, .0, DZ)) as g2:  # skrinet flyttat, breven framme
        ljus('AREA', (-.1, -.5, .85), (0, -.05, 0), 3, '#ffdcb0', .3, syns=False)
        [ark(.148, .197, (-.155 + .155 * i, -.045 + .012 * (i % 2), .002 + .001 * i), PAM[i], (5, -3, -7)[i], .0010, i) for i in range(3)]
        with grupp((.36, .10, 0), -16): skrinet()
    with grupp((-.60, .02, DZ)):  # biljettrulle
        im = Image.new('RGB', (600, 260), '#e0b8a0'); d = ImageDraw.Draw(im); d.rectangle([12, 12, 588, 248], outline='#7a1c16', width=5); skriv(d, (300, 90), 'LILLA FENIX', f('playfair-display', 66, 700), '#7a1c16'); skriv(d, (300, 180), 'INTRÄDE  0417', f('courier-prime', 54, 700), '#2a1a12'); BI = bildmat(im, 'biljettrulle', .85); cyl(.055, .035, (0, 0, .0), enkel('#d3a88e', .9), fas=.001); cyl(.012, .06, (0, 0, .0), MS, fas=.002); [kort(.075, .034, (.09 + .074 * i, -.054, .018 + .003 * i), BI, (90, 0, 4 * i), 0) for i in range(2)]
    with grupp((.62, .12, DZ)):  # bankirlampa
        svarv([(0, 0), (.075, 0), (.08, .012), (.03, .022), (.012, .04), (.01, .28), (0, .285)], MS, 48, 0); sk = M('skarm'); lp = sk.n('LayerWeight', i={'Blend': .3}).outputs[1]; e = sk.n('Emission', i={'Color': '#0f7a45', 'Strength': 1.1}); pg = sk.n('BsdfPrincipled', i={'Base Color': '#06321d', 'Roughness': .1, 'Coat Weight': 1.0}); a_ = sk.n('AddShader'); sk.satt(a_.inputs[0], e.outputs[0]); sk.satt(a_.inputs[1], pg.outputs[0]); sk.ut(a_.outputs[0])
        vs = []; fs = []; n = 20; m_ = 24
        for i in range(m_ + 1):
            x = (i / m_ - .5) * .26; e_ = (1 - abs(2 * i / m_ - 1) ** 6) ** .5
            for j in range(n + 1): a = pi * (.02 + .96 * j / n); vs.append((x, .065 * math.cos(a) * (.5 + .5 * e_), .058 * math.sin(a) * (.35 + .65 * e_)))
        for i in range(m_):
            for j in range(n): q = i * (n + 1) + j; fs.append((q, q + 1, q + n + 2, q + n + 1))
        o = lagg(obj(vs, fs, sk.m), (0, -.03, .27), (18, 0, 0)); mod(o, 'SOLIDIFY', thickness=.003); o.visible_shadow = False; q = lagg(cyl(.012, .18, (0, 0, 0), glod('#ffd9a0', 9), seg=16), (-.09, -.03, .285), (0, 90, 0)); q.visible_diffuse = False; ror([(.0, 0, .28), (0, 0, .36)], .003, MS, 8); ror([(.05, -.03, .28), (.05, -.05, .22), (.05, -.05, .17)], .0012, MS, 6); ljus('AREA', (0, -.04, .27), (0, -.10, 0), 2.6, '#ffd29a', .2, .06, syns=False)
    with grupp((-.45, .85, .74), 170):  # skrivbord och räknemaskin
        lada(1.0, .5, .03, (0, 0, 0), MAHX, .006)
    ljus('POINT', (-.3, .8, 2.35), w=9, farg='#ffc080', stl=.08, syns=False)
    with grupp((-.33, .10, DZ), 10):
        lada(.19, .22, .055, (0, 0, .03), malat('#c9bfa4', .4), .012, (6, 0, 0), 4); [lada(.017, .017, .012, (-.055 + .024 * i, -.07 + .026 * j, .062 + .0027 * j), enkel('#efe9da' if i < 3 else '#8a2a1c', .4), .004) for i in range(5) for j in range(4)]; lada(.15, .04, .035, (0, .07, .075), malat('#c9bfa4', .4), .008); lagg(cyl(.02, .07, (0, 0, 0), enkel('#f1ece0', .9), seg=32), (-.035, .11, .09), (0, 90, 0)); obj([(-.03, .085, .1), (.03, .085, .1), (.03, .06, .14), (-.03, .06, .14), (-.03, .05, .19), (.03, .05, .19)], [(0, 1, 2, 3), (3, 2, 5, 4)], enkel('#f1ece0', .9))
visa(g2.e, False)
PK += [('kassan', gka.v(0, 0, 1.2))]

# ---------- Montern ----------
with plats(-72.5, 3.42) as gm:
    b, dj, h = .74, .5, .86; lada(b, dj, h - .1, (0, 0, h / 2 + .03), MAH, .012); lada(b + .06, dj + .06, .1, (0, 0, .05), MAHX, .014); lada(b + .05, dj + .05, .04, (0, 0, h), MAHX, .012); tavelram(b - .24, h - .36, .03, .018, MAH, (0, -dj / 2, h / 2 + .03)); lada(b - .28, .012, h - .4, (0, -dj / 2 - .004, h / 2 + .03), MAH, .01)
    gh = .60; z0 = h + .02; GL = rutglas('#f4faf6', 0, .7)
    for x, y, bx, vr in ((0, -dj / 2, b, 0), (0, dj / 2, b, 180), (-b / 2, 0, dj, 90), (b / 2, 0, dj, -90)): kort(bx - .02, gh, (x, y, z0 + gh / 2), GL, (90, 0, vr), 0)
    kort(b - .02, dj - .02, (0, 0, z0 + gh), GL, (0, 0, 0), 0); [lada(.016, .016, gh, (x * b / 2, y * dj / 2, z0 + gh / 2), MS, .003) for x in (-1, 1) for y in (-1, 1)]
    for z in (z0 + .008, z0 + gh): [lada(b, .016, .016, (0, y * dj / 2, z), MS, .003) for y in (-1, 1)]; [lada(.016, dj, .016, (x * b / 2, 0, z), MS, .003) for x in (-1, 1)]
    lada(b - .03, dj - .03, .02, (0, 0, z0 + .005), sammet('#1b1430', .2), .004)
    with grupp((-.13, .06, z0 + .015)):  # fjädern av guldtråd
        svarv([(0, 0), (.055, 0), (.06, .01), (.04, .022), (.012, .032), (.007, .05), (0, .05)], MAH, 40, 4); sk = kurva([(0, 0, .04), (-.012, 0, .14), (-.005, 0, .26), (.035, 0, .38), (.095, .0, .47)], 24); ror([tuple(p) for p in sk], lambda t: .0022 - .0014 * t, GU, 8, 1); n = len(sk); TR2 = massing(.18, '#e0aa48', .1)
        for i in range(14, n - 1, 1):
            t = i / (n - 1); p = Vector(sk[i]); tv = Vector(sk[min(n - 1, i + 1)] - sk[i - 1]).normalized(); nv = Vector((tv.z, 0, -tv.x)); l = .105 * math.sin(pi * min(1, (t - .1) * 1.05)) ** .7 + .012
            for sg in (-1, 1): e = p + nv * sg * l + tv * l * .75; ror([tuple(p), tuple(p + nv * sg * l * .55 + tv * l * .2 + Vector((0, .006 * sg, 0))), tuple(e), tuple(e + tv * l * .10 - nv * sg * .010)], .00065, TR2, 5, 5)
        oga = kurva([(.0, 0, .0), (.022, -.004, .012), (.03, -.004, .04), (.0, -.004, .07), (-.02, -.004, .035), (0, -.004, .0)], 10); ror([(.055 + x * .9 - .015, y, .375 + z * .9) for x, y, z in oga], .0012, GU, 6, 1); lagg(svarv([(0, -.012), (.009, -.004), (.009, .004), (0, .012)], enkel('#7a0f1c', .08, 0, **{'Coat Weight': 1.0}), 24, 4), (.048, -.004, .405))
    im = Image.new('RGBA', (900, 1200), (0, 0, 0, 0)); mk = Image.new('L', (900, 1200), 0); eg = [(450 + 400 * math.sin(a) * (1 - .13 * math.cos(a)), 630 - 540 * math.cos(a)) for a in np.linspace(0, 2 * pi, 140)]; ImageDraw.Draw(mk).polygon(eg, 255); pp = papper(900, 1200, '#e8d6a8', 7, 81, .1); d = ImageDraw.Draw(pp); eg2 = [(450 + (x - 450) * .92, 630 + (y - 630) * .94) for x, y in eg]; d.line(eg2 + eg2[:1], '#8a2a1c', 7); fenix(d, 450, 420, 360, '#8a2a1c'); skriv(d, (450, 660), 'LILLA FENIX', f('playfair-display', 82, 700), '#2a1a12'); skriv(d, (450, 750), 'Invigning 1911', f('playfair-display', 56, 500), '#2a1a12'); skriv(d, (450, 870), 'Trollerier · Sång\nDressyr av gäss', f('source-serif-4', 50), '#2a1a12'); im.paste(pp, (0, 0), mk)
    with grupp((.20, .05, z0 + .015), -8, -14): kort(.195, .26, (0, 0, .135), bildmat(im, 'aggprogram', .8, .15, alfa=True), (90, 0, 0), 0); ror([(-.05, .01, .0), (-.05, .03, .1), (-.05, .09, .0)], .003, MS, 8, 1); lada(.12, .03, .01, (0, -.01, .003), MS, .003)
    im = papper(600, 200, '#efe6cf', 3, 83, .1); skriv(ImageDraw.Draw(im), (300, 98), 'Fenixfjäder, guldtråd, 1911.\nRör ej glaset.', f('source-serif-4', 40), '#1a1410'); kort(.15, .05, (-.16, -.17, z0 + .035), bildmat(im, 'monterlapp'), (55, 0, 0), .001)
    ljus('AREA', (0, 0, z0 + gh - .01), (0, 0, 0), 2.4, '#ffe0b0', .4, .2, syns=False); lada(.5, .03, .015, (0, .2, z0 + gh - .015), MS, .003)
with plats(-72.5, RV - .015) as gmv:
    W_, H_ = 1200, 720; im = Image.new('RGB', (W_, H_), '#a9843e'); a_ = np.asarray(im, np.float32); r2 = np.random.default_rng(5); a_ = a_ * (1 + .05 * np.repeat(r2.normal(size=(H_, 1, 1)), W_, 1)); im = Image.fromarray(np.clip(a_, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); d.rectangle([28, 28, W_ - 29, H_ - 29], outline='#2a1a0a', width=6); skriv(d, (W_ / 2, 175), 'TAKET 2013', f('playfair-display', 132, 700), '#1c1006', spar=8); skriv(d, (W_ / 2, 365), 'En gåva från en vän av teatern', f('source-serif-4', 76, 600), '#1c1006'); skriv(d, (W_ / 2, 535), '400 000 kr', f('playfair-display', 118, 700), '#1c1006')
    lada(.60, .02, .37, (0, .0, 2.0), MAH, .006); kort(.55, .33, (0, -.0115, 2.0), bildmat(im, 'taket', .33, .04), (90, 0, 0), .002); [lagg(svarv([(0, .004), (.006, .003), (.007, 0), (0, 0)], MS, 16, 3), (x * .258, -.0125, 2.0 + z * .148), (90, 0, 0)) for x in (-1, 1) for z in (-1, 1)]
    ljus('AREA', (0, -.5, 2.7), (0, 0, 1.95), 2.5, '#ffcf98', .3, .1, syns=False)
PK += [('montern', gm.v(0, 0, 1.15))]

# ---------- Dörren till Spegelsalongen ----------
with plats(-41, RV - .16) as gsp:
    portal(.95, 2.25, .18); enkeldorr(.94, 2.24, MAH, 1, True); kort(.5, .74, (0, .061, 1.72), spegelglas(), (90, 0, 0), 0); tavelram(.5, .74, .045, .03, GU, (0, .062, 1.72)); skylt('SPEGELSALONGEN', .78, .115, (0, -.03, 2.335), 's-spegel', .52)
    TB = Image.new('RGB', (2400, 180), '#f1f3f4'); d = ImageDraw.Draw(TB); d.rectangle([0, 0, 2400, 16], '#1c3f8c'); d.rectangle([0, 164, 2400, 180], '#1c3f8c'); [skriv(d, (300 + 600 * i, 88), 'FÖRSEGLAT', f('inter', 92, 800), '#1c3f8c') for i in range(4)]; TM = bildmat(TB, 'tejp', .3, .02)
    def tejp(x0, z0, x1, z1, y=-.018):  # följer omfattningen och går in över dörrbladet
        L_ = math.hypot(x1 - x0, z1 - z0); vs = []; uv = []; n = 40; nx, nz = -(z1 - z0) / L_ * .032, (x1 - x0) / L_ * .032
        for i in range(n + 1): t = i / n; x, z = x0 + (x1 - x0) * t, z0 + (z1 - z0) * t; k_ = ss_(abs(x) - .475); yy = .035 * (1 - k_) + y * k_ + .003 * math.sin(t * 17); vs += [(x - nx, yy, z - nz), (x + nx, yy, z + nz)]; uv += [(t * L_ / .85, 0), (t * L_ / .85, 1)]
        uvobj(vs, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], uv, TM)
    ss_ = lambda q: max(0, min(1, q / .03 + 1.1))
    tejp(-.56, 1.22, .56, 1.34); tejp(-.56, .86, .56, .74)
    im = papper(900, 560, '#fbfaf4', 2, 91, .03); d = ImageDraw.Draw(im); d.rectangle([0, 0, 900, 120], '#1c3f8c'); skriv(d, (450, 60), 'ÖSTKUSTPOLISEN', f('inter', 68, 700), '#ffffff', spar=6); skriv(d, (450, 285), 'Undersöks senare.', f('special-elite', 92), '#1a1a22'); skriv(d, (450, 430), 'LB', f('special-elite', 110), '#1a1a22'); kort(.29, .18, (.02, .028, 1.045), bildmat(im, 'lb'), (90, 0, 1.5), .001)
PK += [('spegeldorren', gsp.v(0, 0, 1.3))]
with plats(-26.5, 3.85): krukvaxt(hojd=1.75, fro=2)
with plats(145.5, 3.95): pass
with plats(-51.5, 4.27): element(.42, .5)
with plats(-124.5, 4.2): element(.5, .5)
with plats(196.5, 4.02): krukvaxt(hojd=1.35, fro=5, n=11)

# ---------- Rendering ----------
dolj_lampor()
rum._pos = (0, 0, 1.6); RI = {n: rum.riktning(p) for n, p in PK}; json.dump(RI, open(os.path.join(bas.TMP, 'foajen-riktning.json'), 'w'), indent=1); print(RI)
KAM = {
    'salongsdorrarna-1': KSAL,
    'tablan-1': (gt.v(.0, -1.15, 1.98), gt.v(0, -.05, 2.005), 45),
    'telefonen-1': (gt.v(-.12, -.95, 1.45), gt.v(0, -.06, 1.27), 42),
    'tavlan-1': (gf.v(-.06, -1.0, 1.70), gf.v(0, 0, 1.72), 42),
    'affischen-1': (ga.v(-.12, -1.75, 1.72), ga.v(0, 0, 1.84), 36),
    'affischen-2': (ga.v(-.07, -.72, 1.755), ga.v(-.09, 0, 1.755), 36),
    'kaffet-1': (gb_.v(-.12, -.98, 1.16), gb_.v(.0, -.02, .46), 36),
    'garderoben-1': (gg.v(-.35, -2.45, 1.5), gg.v(0, .5, 1.22), 27),
    'kassan-1': (gka.v(.06, -1.25, 1.66), gka.v(0.03, .05, 1.29), 32),
    'montern-1': (gm.v(.10, -1.35, 1.52), gm.v(0, .1, 1.42), 30),
    'montern-2': (gmv.v(0, -.98, 1.98), gmv.v(0, 0, 1.99), 44),
    'spegeldorren-1': (gsp.v(.35, -1.45, 1.38), gsp.v(0, 0, 1.24), 32),
}
SEN = {
    'garderoben-2': (glf.v(.06, -.98, -.10), glf.v(0.01, 0, -.255), 48, fl1.e),
    'garderoben-3': (glf.v(.08, -.80, -.18), glf.v(0.015, 0, -.345), 52, fl2.e),
}
ska = lambda n: VILL is None or n in VILL
if ska('foajen'): rum.pano('foajen', (0, 0, 1.6), 150, EFT)
for n, k in KAM.items():
    if ska(n): rum.nara(n, k[0], k[1], k[2], 150, efter=EFT)
if ska('kassan-2'): visa(g1.e, False); visa(g2.e, True); rum.nara('kassan-2', gka.v(.0, -.40, 1.585), gka.v(.0, -.050, DZ), 42, 150, efter=EFT); visa(g2.e, False); visa(g1.e, True)
for n, (p, m, mm, e) in SEN.items():
    if ska(n):
        e.hide_render = False; visa(e, True); rum.nara(n, p, m, mm, 150, efter=EFT); visa(e, False)
