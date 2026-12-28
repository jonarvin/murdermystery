"""Rummet spegelsalongen. Kör rum-sal-tryck.mjs först, sedan:
  SCENTMP=… python fall/art/_gen/rum-spegelsalongen.py [--snabb] [--bara=pano,pianot-1,…]"""
import os, sys, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); _s = importlib.util.spec_from_file_location('sal', os.path.join(H, 'rum-sal.py')); sal = importlib.util.module_from_spec(_s); sys.modules['sal'] = sal; _s.loader.exec_module(sal)
from sal import *
from sal import b as bas
R = random.Random(23); vill = valda(); AFF = os.path.join(rum.UT, 'affisch-88.webp')
s = ny(4096, 2048, 160); varld('#0a0a10', .2); s.view_settings.look = 'AgX - Base Contrast'; s.view_settings.exposure = 1.1
s.render.use_persistent_data = True; s.cycles.use_guiding = False; s.cycles.max_bounces = 14; s.cycles.glossy_bounces = 12; s.cycles.diffuse_bounces = 4; s.cycles.transparent_max_bounces = 16
P = {}; X, YF, YB, Z = 3.25, 3.45, -3.45, 3.7
gg = guld(.45, ljust=True); ms = massing(); jn = jarn(); mahog = tra('#2a1007', '#64301a', 1.3); valn = tra('#2c1509', '#74421f', 1.25); valnz = tra('#2c1509', '#74421f', 1.25, 'z'); grs = sammet('#1f5a48', .25, 1.0, .2); svartp = enkel('#0d0d0e', .45); kram = puts('#c9b48c', .3, .1); lam = tra('#3a1c0d', '#7a4524', 1.2, 'z')
def T(o, bas_, a, x=0, y=0, z=0, rot=(0, 0, 0)):
    """Ställ ett föremål i en grupps lokala rum: bas_ i världen, vriden a grader"""
    c, s_ = math.cos(rad(a)), math.sin(rad(a)); q = Vector(bas_) + Vector((x * c - y * s_, x * s_ + y * c, z)); m = Matrix.Rotation(rad(a), 4, 'Z') @ bas.Euler(tuple(rad(v) for v in rot)).to_matrix().to_4x4(); return lagg(o, q, tuple(math.degrees(v) for v in m.to_euler()))
def TP(bas_, a, x, y, z): c, s_ = math.cos(rad(a)), math.sin(rad(a)); return Vector(bas_) + Vector((x * c - y * s_, x * s_ + y * c, z))

# ---------- Golv: fiskben ----------
stav = M('stav'); c = stav.co(); oi = stav.n('ObjectInfo').outputs['Random']; w = pos(stav); v = stav.n('VectorMath', operation='SCALE', i={0: (17, 9, 3)}); stav.satt(v.inputs['Scale'], oi); a = stav.n('VectorMath', operation='ADD'); stav.satt(a.inputs[0], c); stav.satt(a.inputs[1], v.outputs[0])
ad = stav.brus(stav.skala(a.outputs[0], (2, 34, 34)), 1, 7, .6, .6); f = stav.ramp(ad, (.3, '#3b2110'), (.52, '#7a4c26'), (.72, '#a4713f')); f = stav.mix(1.0, f, stav.ramp(oi, (0, .55), (1, 1.2)), 'MULTIPLY'); dm = stav.ramp(stav.brus(w, 3, 7, .7), (.45, 0.0), (.8, .45)); f = stav.mix(dm, f, '#8d7c66')
stav = stav.ut(stav.p(f, stav.math('ADD', .20, stav.math('MULTIPLY', stav.brus(w, 6, 6, .65), .38)), normal=stav.bump(ad, .15, .002), **{'Coat Weight': .25, 'Coat Roughness': .15}))
L, B = .42, .07; m0 = lada(L - .001, B - .001, .02, mat=stav, fas=.0015, seg=1); d = bpy.context.evaluated_depsgraph_get(); m0.modifiers.clear(); m0.location = (0, 0, -9); u = L / math.sqrt(2); w2 = B / math.sqrt(2)
for col in range(-13, 14):
    for k in range(-90, 91):
        for sgn in (0, 1):
            a, c = (k * B + 2 * L * col + L / 2, k * B + B / 2) if sgn == 0 else (k * B + L + 2 * L * col + B / 2, k * B + B - L / 2); x, y = (a - c) / math.sqrt(2), (a + c) / math.sqrt(2)
            if abs(x) < X + .3 and abs(y) < 3.8: inst(m0, (x, y, -.010 + R.uniform(-.0004, .0004)), (0, 0, 45 if sgn == 0 else 135))
yta(-X - 1, X + 1, YB - 1, YF + 1, -.02, enkel('#120a05', .9))
# mattan
mt = M('matta'); t = mt.n('TexImage', image=bild('matta')); mt.satt(t.inputs[0], mt.co('UV')); c = mt.co(); n = mt.brus(c, 260, 3); slt = mt.ramp(mt.brus(c, 3, 6, .7), (.45, 0.0), (.75, .4)); mt.ut(mt.p(mt.mix(slt, mt.mix(1.0, t.outputs[0], mt.ramp(n, (.3, .55), (.7, 1.25)), 'MULTIPLY'), '#7a705c'), .95, normal=mt.bump(n, .9, .004), spec=.15, **{'Sheen Weight': .3}))
def mattyta(b_, h, nx, ny_):
    vs = []; fs = []; uv = []
    for j in range(ny_ + 1):
        for i in range(nx + 1): x, y = (i / nx - .5) * b_, (j / ny_ - .5) * h; e = min(b_ / 2 - abs(x), h / 2 - abs(y)); vs.append((x, y, .009 * min(1, e / .02) + .004 * noise.noise((x * 2, y * 2, 0)) + .004 * math.exp(-((x - .9 + y * .3) / .05) ** 2) * (y < 0))); uv.append((i / nx, j / ny_))
    for j in range(ny_):
        for i in range(nx): a = j * (nx + 1) + i; fs.append((a, a + 1, a + nx + 2, a + nx + 1))
    o = obj(vs, fs, mt.m); l = o.data.uv_layers.new()
    for li in range(len(o.data.loops)): l.data[li].uv = uv[o.data.loops[li].vertex_index]
    return o
lagg(mattyta(3.0, 2.2, 90, 66), (.05, 1.75, .001)); fr = enkel('#cbbd98', .95)
for sx in (-1, 1):
    vs = []; fs = []
    for i in range(190): y = -1.09 + i * .0115; k = len(vs); q = R.uniform(-.012, .012); vs += [(sx * 1.49, y, .006), (sx * 1.49, y + .004, .006), (sx * (1.55 + R.uniform(0, .015)), y + q + .003, .002), (sx * (1.55 + R.uniform(0, .015)), y + q, .002)]; fs.append((k, k + 1, k + 2, k + 3))
    lagg(obj(vs, fs, fr), (.05, 1.75, .001))

# ---------- Väggar ----------
tap = monster('tapet', '#254c46', r=.62, grundmat='matt', nott=.7, styrka=.6)
def tapv(p0, p1, z0_, z1_):
    p0, p1 = Vector((*p0, 0)), Vector((*p1, 0)); L = (p1 - p0).length; o = obj([(*p0[:2], z0_), (*p1[:2], z0_), (*p1[:2], z1_), (*p0[:2], z1_)], [(0, 1, 2, 3)], tap, False); l = o.data.uv_layers.new(); u0 = (p0.x + p0.y) / 1.3
    for li, uvv in zip(o.data.polygons[0].loop_indices, ((u0, z0_ / 1.3), (u0 + L / 1.3, z0_ / 1.3), (u0 + L / 1.3, z1_ / 1.3), (u0, z1_ / 1.3))): l.data[li].uv = uvv
GY, GB, GH0, GH1 = .72, .80, .10, 2.22  # öppningen bakom spegeln
tapv((-X, YF), (X, YF), 0, Z); tapv((-X, YB), (-X, YF), 0, Z)
tapv((X, YF), (X, GY + GB / 2), 0, Z); tapv((X, GY - GB / 2), (X, YB), 0, Z); tapv((X, GY + GB / 2), (X, GY - GB / 2), GH1, Z); tapv((X, GY + GB / 2), (X, GY - GB / 2), 0, GH0)
for a, c in ((-X, -.62), (.62, X)): tapv((c, YB), (a, YB), 0, Z)
tapv((.62, YB), (-.62, YB), 2.30, Z)
def fot(p0, p1):  # sockel och taklist, rummet till vänster om riktningen
    list_((*p0, 0), (*p1, 0), [(0, 0), (.030, 0), (.030, .15), (.022, .165), (.026, .185), (.012, .20), (0, .20)], lam if 0 else mahog); list_((*p0, 0), (*p1, 0), [(0, Z - .34), (.02, Z - .34), (.03, Z - .30), (.012, Z - .28), (.012, Z - .18), (.05, Z - .15), (.09, Z - .10), (.10, Z - .05), (.16, Z - .03), (.16, Z)], gg)
fot((X, YF), (-X, YF)); fot((-X, YF), (-X, YB)); fot((-X, YB), (-.70, YB)); fot((.70, YB), (X, YB)); list_((X, YB, 0), (X, YF, 0), [(0, Z - .34), (.02, Z - .34), (.03, Z - .30), (.012, Z - .28), (.012, Z - .18), (.05, Z - .15), (.09, Z - .10), (.10, Z - .05), (.16, Z - .03), (.16, Z)], gg); list_((-.7, YB, 0), (.7, YB, 0), [(0, Z - .34), (.02, Z - .34), (.03, Z - .30), (.012, Z - .28), (.012, Z - .18), (.05, Z - .15), (.09, Z - .10), (.10, Z - .05), (.16, Z - .03), (.16, Z)], gg)
SO = [(0, 0), (.030, 0), (.030, .15), (.022, .165), (.026, .185), (.012, .20), (0, .20)]; list_((X, YB, 0), (X, GY - .56, 0), SO, mahog); list_((X, GY + .56, 0), (X, YF, 0), SO, mahog)
obj([(-X, YB, Z), (X, YB, Z), (X, YF, Z), (-X, YF, Z)], [(0, 3, 2, 1)], puts('#cbb893', .4, .12), False)
lagg(svarv([(0, .0), (.10, .0), (.13, -.05), (.20, -.03), (.26, -.06), (.34, -.03), (.40, -.055), (.46, -.02), (.52, 0), (0, .001)], gg, 72, 4, lambda x, y, z, a: (x * (1 + .03 * math.cos(16 * a)), y * (1 + .03 * math.cos(16 * a)), z)), (0, 0, Z - .002))
for sx in (-1, 1):
    lada(.05, 4.6, .03, (sx * 1.9, 0, Z - .01), kram, .012); lada(3.8, .05, .03, (0, sx * 2.3, Z - .01), kram, .012)

# ---------- Speglar ----------
SB, SH = .92, 2.38
def spegeln(b_=SB, h=SH, br=.085, krona=True, mat=None):
    """Hög spegel i guldram, underkant z=0, framsida mot -y, baksida vid y=0"""
    gl = lada(b_ + .02, .006, h + .02, (0, -.014, h / 2 + br), spegel(R.uniform(.55, .9)), 0); o = [lada(b_ + 2 * br - .02, .012, h + 2 * br - .02, (0, -.004, h / 2 + br), mahog, 0), ram(b_, h, br, .055, gg, (0, -.004, h / 2 + br)), ram(b_ - .02, h - .02, .012, .024, ms, (0, -.012, h / 2 + br), prof=[(0, 0), (0, 1), (.5, 1.2), (1, 1), (1, 0)])]
    for sx in (-1, 1):
        for z in (br * .5, h + br * 1.5): o.append(klot(.040, (sx * (b_ / 2 + br / 2), -.048, z), gg, (1, .45, 1), .25)); o.append(klot(.018, (sx * (b_ / 2 + br / 2), -.066, z), ms, (1, .6, 1)))
    if krona:
        top = h + 2 * br
        for sx in (-1, 1): o.append(ror([(0, -.03, top + .13), (sx * .07, -.035, top + .155), (sx * .15, -.035, top + .10), (sx * .22, -.035, top + .035), (sx * .30, -.035, top + .045), (sx * .33, -.035, top + .085), (sx * .295, -.035, top + .10), (sx * .275, -.035, top + .075)], lambda t: .021 - .013 * t, gg, 14, 8)); o.append(ror([(sx * .05, -.035, top + .005), (sx * .10, -.035, top + .06), (sx * .17, -.035, top + .045)], lambda t: .015 - .009 * t, gg, 12, 6))
        o.append(klot(.050, (0, -.035, top + .075), gg, (.9, .5, 1.35), .1)); o.append(lada(.70, .035, .022, (0, -.028, top + .005), gg, .008))
    g_ = samla(o, 'spegelram'); gl.name = 'spegelglas'; return [g_, gl]
def hang(delar, p, a, z=.16):
    for o in delar: T(o, (p[0], p[1], 0), a, 0, 0, z + (o.location.z if o.name.startswith('spegelglas') else 0)) if 0 else None
    M_ = Matrix.Translation((p[0], p[1], z)) @ Matrix.Rotation(rad(a), 4, 'Z')
    for o in delar: bpy.context.view_layer.update(); o.matrix_world = M_ @ o.matrix_world
    return delar
# a: 0 = vänd mot -y (framväggen), -90 = högra väggen (mot -x), 90 = vänstra, 180 = bakre
for y in (1.92, -.48, -1.68, -2.82): hang(spegeln(SB if y > -2.7 else .62), (X - .002, y if y != 1.92 else 1.92), -90)
for y in (-.10, -1.30, -2.50): hang(spegeln(), (-X + .002, y), 90)
hang(spegeln(.62), (-X + .002, 2.86), 90)
for x in (-1.32, 1.32): pass
hang(spegeln(1.50, 1.28, .09), (0, YF - .002), 0, 1.50); hang(spegeln(.78), (-1.45 - .15, YF - .002), 0); hang(spegeln(.62), (-2.72, YF - .002), 0)
for x in (-1.45, 1.45): hang(spegeln(), (x, YB + .002), 180)
for x in (-2.62, 2.62): hang(spegeln(.62), (x, YB + .002), 180)
gs = hang(spegeln(), (X - .002, GY), -90); P['spegeln-s'] = (X - .05, GY, 1.45)

# ---------- Bakom spegeln: trappan ner ----------
tg = tegel('#6a4c3c', '#46322a', '#2a2320', 'y'); tgx = tegel('#6a4c3c', '#46322a', '#2a2320', 'x'); y0, y1 = GY - GB / 2, GY + GB / 2; st = puts('#5d5348', .5, .4)
for yy, m_ in ((y0, tgx), (y1, tgx)): obj([(X, yy, -3), (X + 5, yy, -3), (X + 5, yy, 2.3), (X, yy, 2.3)], [(0, 1, 2, 3)], m_, False)
obj([(X, y0, GH1), (X + .9, y0, GH1), (X + .9, y1, GH1), (X, y1, GH1)], [(0, 1, 2, 3)], tra('#20140c', '#43301f', 1), False); obj([(X + .9, y0, GH1), (X + 5, y0, GH1 - 2.4), (X + 5, y1, GH1 - 2.4), (X + .9, y1, GH1)], [(0, 1, 2, 3)], tra('#20140c', '#43301f', 1), False)
trp = tra('#33231a', '#75573c', 1.2, 'y', .6, .5, .3); lada(.46, GB, .05, (X + .21, GY, GH0 - .025), trp, .006)
for i in range(12): lada(.31, GB, .035, (X + .57 + .28 * i, GY, GH0 - .02 - .165 * (i + 1)), trp, .006); lada(.02, GB, .15, (X + .44 + .28 * i, GY, GH0 - .11 - .165 * i), trp, 0)
ror([(X + .35, y1 - .06, GH0 + .85), (X + .55, y1 - .06, GH0 + .82), (X + 3.8, y1 - .06, GH0 - 1.08)], .019, trp, 14, 1)
for x in (.42, 1.4, 2.4): ror([(X + x, y1, GH0 + .74 - max(0, x - .55) * .585), (X + x, y1 - .06, GH0 + .80 - max(0, x - .55) * .585)], .008, jn, 8, 1)
for z in (.55, 1.75): lada(.05, .012, .16, (X + .02, y1 - .008, z), jn, .003); cyl(.011, .15, (X - .006, y1 - .004, z - .075), jn)
lada(.05, .03, .09, (X + .03, y0 + .016, 1.16), ms, .005); ror([(X + .02, y0 + .03, 1.16), (X - .005, y0 + .035, 1.16), (X - .012, y0 + .02, 1.16)], .006, ms, 10, 5)
for sg, k in ((1, 0), (-1, 0)): pass
GANG = ljus('POINT', (X + .75, GY, 1.95), w=0, farg='#ffc890', stl=.08, syns=False)

# ---------- Pianot ----------
pb = (0, 2.98, 0); vita_ned = (12, 16, 19, 28, 30, 33); PI0 = piano(valn, 0); PI1 = piano(valn, 1); PI2 = piano(valn, 1)
for o in (PI0, PI1, PI2): lagg(o, pb)
def pi_(n):
    for i, o in enumerate((PI0, PI1, PI2)): o.hide_render = i != n
pi_(0); P['pianot'] = (0, 2.70, 1.0)
# strömbrytare av bakelit med tygsladd
lagg(svarv([(0, 0), (.022, 0), (.023, .006), (.018, .016), (0, .018)], enkel('#14100e', .15, **{'Coat Weight': .4}), 36, 4), TP(pb, 0, .655, -.225, .672)); vr = lada(.020, .005, .010, TP(pb, 0, .655, -.225, .694), enkel('#14100e', .15), .002, (0, 0, 40)); ror([TP(pb, 0, .70, -.20, .674), TP(pb, 0, .765, -.21, .66), TP(pb, 0, .772, -.15, .40), TP(pb, 0, .78, -.02, .06), TP(pb, 0, .86, .16, .012), TP(pb, 0, 1.0, .35, .02), TP(pb, 0, 1.03, .45, .30)], .0042, tyg('#6b4a26', 400), 10, 10)
lada(.075, .012, .075, (1.03, YF - .008, .33), enkel('#efe6d2', .3), .012)
# på locket: lampa, ljusstake, inramat inget foto
lp = Vector((-.50, 3.05, 1.284)); samla([lagg(svarv([(0, 0), (.07, 0), (.075, .012), (.03, .03), (.016, .06), (.022, .12), (.012, .20), (.012, .30), (0, .30)], ms, 40, 5), lp), lagg(svarv([(.055, .20), (.075, .17), (.125, .06), (.135, .0), (.130, .0), (.120, .06), (.072, .165), (.055, .194)], enkel('#c9843a', .5, **{'Transmission Weight': .5, 'Emission Color': '#ff9a40', 'Emission Strength': 1.6}), 48, 5), lp + Vector((0, 0, .22)))], 'bordslampa'); ljus('POINT', lp + Vector((0, 0, .30)), w=11, farg='#ffc68c', stl=.05, syns=False)
for i, (x, h, a) in enumerate(((.38, .010, 4), (.385, .008, -5), (.375, .012, 9))): lada(.23, .30, h, (x, 3.08, 1.290 + .011 * i), enkel(['#5a2a20', '#d6c9a6', '#3a4a40'][i], .8), .002, (0, 0, a))
met = [lagg(svarv([(0, 0), (.028, 0), (.030, .006), (.009, .02), (.007, .10), (.018, .115), (.018, .13), (0, .13)], ms, 32, 4), (.68, 3.05, 1.284)), lagg(svarv([(0, 0), (.0105, 0), (.0105, .07), (.006, .076), (0, .070)], enkel('#e9dcc0', .5), 24, 0), (.68, 3.05, 1.41))]

# ---------- Pallen och golvet ----------
PL = (.42, 2.02, 0); lagg(pall(grs, valn), (PL[0], PL[1], .010), (0, 0, 20)); P['pallen'] = (PL[0] - .1, PL[1] - .12, .02)
sp = M('span'); oi = sp.brus(pos(sp), 300, 1); sp = sp.ut(sp.p(sp.mix(oi, '#94180f', '#e2503c'), .85)); vs = []; fs = []
def flis(x, y, z):
    a, k = R.uniform(0, 6.3), len(vs); l, br = R.uniform(.0018, .0085), R.uniform(.0012, .0036); t = R.uniform(-.0008, .0034); c_, s_ = math.cos(a), math.sin(a)
    for q, r_, h in ((-1, -1, 0), (1, -1, t), (1, 1, t + .0008), (-1, 1, .0006)): vs.append((x + (q * l * c_ - r_ * br * s_), y + (q * l * s_ + r_ * br * c_), z + max(0, h)))
    fs.append((k, k + 1, k + 2, k + 3))
for cx, cy, sd, n_ in ((PL[0] - .28, PL[1] - .06, .075, 900), (PL[0] - .02, PL[1] - .26, .10, 700), (.02, 2.42, .055, 420), (PL[0] - .15, PL[1] + .20, .16, 420), (.95, 1.35, .10, 160), (1.6, 1.05, .10, 90)):
    for _ in range(n_): x, y = R.gauss(cx, sd), R.gauss(cy, sd * .8); flis(x, y, .0105 + .004 * noise.noise(((x - .05) * 2, (y - 1.75) * 2, 0)) + .002 if abs(x - .05) < 1.49 else .002)
obj(vs, fs, sp, mjuk=False)

# ---------- Bordet: kopp och glas ----------
gb = (-1.52, 2.30, 0); lagg(samla([lagg(svarv([(0, .70), (.27, .70), (.29, .706), (.29, .72), (.275, .728), (.26, .724), (0, .724)], mahog, 72, 0), (0, 0, 0)), lagg(svarv([(0, .10), (.05, .10), (.045, .16), (.025, .22), (.045, .34), (.03, .46), (.022, .58), (.05, .66), (.07, .70), (0, .70)], mahog, 40, 6), (0, 0, 0))] + [ror([(.02 * math.cos(a), .02 * math.sin(a), .15), (.12 * math.cos(a), .12 * math.sin(a), .13), (.20 * math.cos(a), .20 * math.sin(a), .04), (.26 * math.cos(a), .26 * math.sin(a), .018)], lambda t: .022 - .008 * t, mahog, 14, 8) for a in (.5, 2.6, 4.7)], 'rundbord'), gb)
pors = enkel('#ebe4d4', .12, **{'Coat Weight': .6}); kf = [lagg(svarv([(0, .004), (.030, .004), (.034, .008), (.060, .014), (.075, .020), (.0745, .022), (.058, .0165), (.032, .011), (0, .010)], pors, 64, 4)), lagg(svarv([(0, 0), (.022, 0), (.024, .004), (.030, .015), (.039, .040), (.042, .058), (.040, .058), (.037, .040), (.028, .016), (0, .010)], pors, 64, 4), (0, 0, .011)), lagg(svarv([(0, 0), (.0365, 0), (.0365, .001), (0, .001)], enkel('#1a0c05', .05), 48, 0), (0, 0, .050)), ror([(.040, 0, .060), (.060, 0, .062), (.064, 0, .042), (.050, 0, .030), (.036, 0, .032)], .0032, pors, 12, 8), ror([(.0745 * math.cos(a), .0745 * math.sin(a), .0215) for a in np.linspace(0, 2 * pi, 65)], .0009, ms, 6, 1), ror([(.0415 * math.cos(a), .0415 * math.sin(a), .0692) for a in np.linspace(0, 2 * pi, 65)], .0009, ms, 6, 1)]
kf = samla(kf, 'kopp'); lagg(kf, (gb[0] + .10, gb[1] - .09, .726), (0, 0, -30)); sk = samla([ror([(-.055, 0, .003), (-.01, 0, .005), (.03, 0, .003)], .0022, stal(.12), 10, 6), klot(.012, (.045, 0, .004), stal(.12), (1.5, .85, .28))], 'sked'); lagg(sk, (gb[0] + .09, gb[1] - .158, .742), (0, 4, 15))
vg = glas(None, 0, 0, 1.5, skugga=.75); vgl = svarv([(0, .0), (.028, 0), (.031, .004), (.034, .06), (.036, .118), (.0355, .120), (.0342, .118), (.0320, .06), (.0290, .012), (0, .010)], vg, 72, 0); lagg(vgl, (gb[0] - .10, gb[1] - .06, .7255)); inst(vgl, (gb[0] - .015, gb[1] + .07, .7255), (0, 0, 40)); 
for i in range(9): klot(.0016, (gb[0] - .10 + .0325 * math.cos(i * 2.1), gb[1] - .06 + .0325 * math.sin(i * 2.1), .7255 + .02 + .009 * i), vg, seg=8)
for dx, dy in ((.02, -.16), (-.15, .06)): ror([(gb[0] + dx + .034 * math.cos(a), gb[1] + dy + .034 * math.sin(a), .7243) for a in np.linspace(.4, 5.8, 40)], .0012, enkel('#b08a60', .3), 6, 1)
srv = yta(-.08, .08, -.08, .08, 0, tyg('#e9e2d0', 300, .9, .4), 24, 24, lambda x, y: .004 + .010 * noise.noise((x * 14, y * 14, 2)) + .006 * abs(math.sin(x * 40 + y * 20))); lagg(srv, (gb[0] - .02, gb[1] - .17, .727), (0, 0, 25)); P['glasen-s'] = (gb[0], gb[1], .80)

# ---------- Affischen ----------
af = (-X + .004, 1.62); aw, ah = .72, .96
if os.path.exists(AFF): am = M('affisch'); t = am.n('TexImage', image=bild(AFF)); am.satt(t.inputs[0], am.co('UV')); am.ut(am.p(t.outputs[0], .65))
else: print('AFFISCH SAKNAS'); am = M('affisch'); am.ut(am.p('#c9b58a', .7))
o = [kort(aw, ah, (0, -.012, 0), am.m, (90, 0, 0), 0), ram(aw, ah, .055, .030, valnz, (0, -.004, 0)), ram(aw - .004, ah - .004, .010, .018, gg, (0, -.010, 0)), lada(aw + .05, .008, ah + .05, (0, -.005, 0), svartp, 0)]
gl = M('ramglas'); g1 = gl.n('BsdfGlossy', i={'Roughness': .02}); t1 = gl.n('BsdfTransparent'); fr_ = gl.n('Fresnel', i={'IOR': 1.35}); mx = gl.n('MixShader'); gl.satt(mx.inputs[0], fr_.outputs[0]); gl.satt(mx.inputs[1], t1.outputs[0]); gl.satt(mx.inputs[2], g1.outputs[0]); gl.ut(mx.outputs[0]); o.append(kort(aw, ah, (0, -.018, 0), gl.m, (90, 0, 0), 0))
lagg(samla(o, 'affisch'), (af[0], af[1], 1.62), (0, 0, 90)); P['affisch-88'] = (af[0], af[1], 1.62)
ma = [ror([(af[0] + .02, af[1], 2.20), (af[0] + .10, af[1], 2.27), (af[0] + .17, af[1], 2.25)], .006, ms, 10, 6), cyl(.018, .34, (af[0] + .17, af[1] + .17, 2.24), ms, (90, 0, 0), 24)]; ljus('AREA', (af[0] + .175, af[1], 2.215), (af[0] + .02, af[1], 1.55), 5, '#ffcf98', .32, .03, syns=False)

# ---------- Hyllan med rullar ----------
hb = (2.30, YF - .16, 0); HB, HH = .78, 1.86; hd = .28
def hylla():
    o = [lada(.028, hd, HH, (sx * (HB / 2 - .014), 0, HH / 2), valnz, .003) for sx in (-1, 1)] + [lada(HB, .012, HH, (0, hd / 2 - .006, HH / 2), valnz, .001), lada(HB + .05, hd + .03, .03, (0, -.008, HH + .012), valn, .008), lada(HB + .02, hd + .015, .10, (0, -.004, .05), valn, .006)]
    for i in range(5): o.append(lada(HB - .05, hd - .01, .022, (0, 0, .11 + .42 * i + (.0 if i < 4 else .03)), valn, .002))
    return samla(o, 'hylla')
lagg(hylla(), hb); BB, BH = .345, .118; ask = []
kart = [monster_ for monster_ in ()]; fa = ['#4b2a22', '#2f3d35', '#3a3040', '#5a4326', '#40221f', '#2b3646']
def aska(i, lock=True, oppen=False):
    m = M('kartong'); c = m.co(); n = m.brus(c, 16, 7, .7); L = lin(fa[i * 7 % 6]); m = m.ut(m.p(m.mix(m.ramp(n, (.6, 0.0), (.75, .7)), tuple(x * 1.1 for x in L), '#a08560'), .75, normal=m.bump(n, .25, .002))); o = []; D = .13
    if oppen: o += [lada(BB, D, .004, (0, 0, .002), m, 0), lada(BB, .004, BH * .8, (0, -D / 2, BH * .4), m, .001), lada(BB, .004, BH * .8, (0, D / 2, BH * .4), m, .001), lada(.004, D, BH * .8, (-BB / 2, 0, BH * .4), m, .001), lada(.004, D, BH * .8, (BB / 2, 0, BH * .4), m, .001)]; ins = enkel('#cbb88f', .9); o += [lada(BB - .008, D - .008, .002, (0, 0, .005), ins, 0)] + [lada(BB - .010, .0012, BH * .78, (0, s_ * (D / 2 - .003), BH * .4), ins, 0) for s_ in (-1, 1)] + [lada(.0012, D - .01, BH * .78, (s_ * (BB / 2 - .003), 0, BH * .4), ins, 0) for s_ in (-1, 1)]
    else: o += [lada(BB, D, BH - .006, (0, 0, (BH - .006) / 2), m, .003), lada(BB + .005, D + .005, BH * .30, (0, 0, BH * .85 - .004), m, .003)]
    if lock is not None: o.append(kort(.196, .1083 * .97, (0, -D / 2 - .0036, BH / 2 - .001), tryck(f'ask{i}', .75), (90, 0, 0), 0))
    return samla(o, f'ask{i}')
for i in range(24):
    hy = 3 - i // 6; k = i % 6; x = (-1 if k % 2 == 0 else 1) * .181; z = .122 + .42 * hy + (2 - k // 2) * (BH + .0015); o = aska(i); T(o, hb, 0, x + R.uniform(-.004, .004), -.045 + R.uniform(-.008, .008), z, (0, 0, R.uniform(-1.3, 1.3))); ask.append(o)
VAL = ask[14]; P['rullarna'] = (hb[0], hb[1] - .1, 1.02)
for i, (x, l) in enumerate(((-.2, .30), (.12, .28))): cyl(.030, l, (hb[0] + x, hb[1] - .02 + .05 * i, HH + .055), enkel('#d9c79c', .8), (0, 90, 12 * i), 40, .001); 

# ---------- Stolar under lakan ----------
SG = (-1.98, -1.98, 0); guldstol = []
def stol():
    o = [lada(.44, .42, .07, (0, 0, .46), grs, .03, seg=4), lada(.46, .44, .05, (0, 0, .41), gg, .012), ram(.34, .36, .035, .03, gg, (0, .215, .76)), lada(.35, .035, .37, (0, .205, .76), grs, .015, seg=3)]
    for sx in (-1, 1): o.append(ror([(sx * .20, -.19, .40), (sx * .205, -.20, .22), (sx * .195, -.21, 0)], lambda t: .018 - .007 * t, gg, 14, 6)); o.append(ror([(sx * .19, .24, .98), (sx * .195, .215, .70), (sx * .20, .20, .42), (sx * .205, .24, .0)], lambda t: .017 - .004 * t, gg, 14, 6)); o.append(klot(.02, (sx * .19, .24, 1.0), gg))
    return samla(o, 'stol')
s0 = stol(); st_ = [((-.52, .30), 8), ((.02, .36), -4), ((.55, .30), 3), ((-.50, -.34), 172), ((.04, -.30), 186), ((.56, -.36), 178)]; stl = [s0]
for i in range(5): stl.append(inst(s0, (0, 0, 0)))
for o, ((x, y), a) in zip(stl, st_): lagg(o, (SG[0] + x, SG[1] + y, 0), (0, 0, a))
fri = inst(s0, (-2.50, -.82, 0), (0, 0, 118)); inst(s0, (2.55, -2.55, 0), (0, 0, 140))
def lakan(mitt, b_, h, kroppar, namn, fro, nx=120, ny_=104, z=1.35):
    """Tygsimulering, sparas som npz i SCENTMP"""
    f = os.path.join(TMP, f'sal-lakan-{namn}.npz'); vs = [(mitt[0] + (i / nx - .5) * b_, mitt[1] + (j / ny_ - .5) * h, z + .02 * noise.noise((i * .06, j * .06, fro))) for j in range(ny_ + 1) for i in range(nx + 1)]; fs = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny_) for i in range(nx)]
    vit = tyg('#d8d0bd', 260, .92, .12); o = obj(vs, fs, vit)
    if os.path.exists(f): o.data.vertices.foreach_set('co', np.load(f)['v'].ravel())
    else:
        gv = samla([lada(8, 8, .1, (0, 0, -.05), None, 0), lada(.2, 8, 6, (-X + .02, 0, 0), None, 0), lada(8, .2, 6, (0, YB + .02, 0), None, 0)], 'kol'); kr = list(kroppar) + [gv]
        for k in kr:
            if k.data.users > 1: k2 = k
            m = k.modifiers.new('kol', 'COLLISION'); k.collision.thickness_outer = .02; k.collision.cloth_friction = 10
        c = o.modifiers.new('tyg', 'CLOTH'); cs = c.settings; cs.quality = 10; cs.mass = .25; cs.tension_stiffness = 12; cs.compression_stiffness = 12; cs.shear_stiffness = 4; cs.bending_stiffness = .12; cs.air_damping = 2; c.collision_settings.distance_min = .008; c.collision_settings.use_self_collision = True; c.collision_settings.self_distance_min = .006; c.point_cache.frame_end = 90
        for fr in range(1, 71): s.frame_set(fr)
        e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); q = np.array([v.co[:] for v in e.data.vertices], np.float32); np.savez(f, v=q); o.modifiers.remove(c); o.data.vertices.foreach_set('co', q.ravel()); s.frame_set(1)
        for k in kr: k.modifiers.remove(k.modifiers['kol'])
        bpy.data.objects.remove(gv)
    o.data.update(); mod(o, 'SUBSURF', levels=1, render_levels=1); mod(o, 'SOLIDIFY', thickness=.002); return o
prox = []
for (x, y), a in st_: q = samla([lada(.47, .09, .60, (0, .225, .735), None, .02), lada(.48, .46, .10, (0, 0, .45), None, .02)], 'prox'); prox.append(lagg(q, (SG[0] + x, SG[1] + y, 0), (0, 0, a)))
bpy.context.view_layer.update(); lakan((-1.81, -1.89), 2.62, 2.74, prox, 'c', 1, nx=140, ny_=148, z=1.12)
for q in prox: bpy.data.objects.remove(q); P['stolarna'] = (SG[0] + .1, SG[1] + .1, .85)

# ---------- Dörren till foajén ----------
def dorren():
    fg = M('dorrfarg'); c = fg.co(); n = fg.brus(c, 4, 7, .65); sl = fg.ramp(fg.brus(c, 12, 8, .75), (.64, 0.0), (.69, 1.0)); fg = fg.ut(fg.p(fg.mix(fg.math('MULTIPLY', sl, .7), fg.mix(n, '#b9a47c', '#e0cda4'), '#6a4c30'), .4, normal=fg.bump(fg.math('ADD', n, fg.math('MULTIPLY', sl, -.6)), .2, .004))); o = []
    for sx in (-1, 1):
        o.append(lada(.12, .12, 2.24, (sx * .57, -.01, 1.12), fg, .012)); o.append(lada(.495, .045, 2.16, (sx * .2495, .02, 1.085), fg, .004))
        for z, h in ((.42, .52), (1.02, .42), (1.70, .72)): o.append(ram(.28, h, .035, .014, fg, (sx * .25, -.002, z))); o.append(ram(.24, h - .04, .010, .008, gg, (sx * .25, -.003, z)))
        o.append(lada(.045, .008, .24, (sx * .045, -.006, 1.06), ms, .003)); o.append(klot(.026, (sx * .05, -.055, 1.10), ms)); o.append(cyl(.008, .05, (sx * .05, -.005, 1.10), ms, (90, 0, 0)))
    o += [lada(1.40, .14, .14, (0, -.02, 2.30), fg, .015), lada(1.46, .18, .035, (0, -.03, 2.385), gg, .01), lada(.004, .010, 2.14, (0, -.004, 1.085), enkel('#090705', .9), 0)]
    vs = []; uv = []; n_ = 40
    for i in range(n_ + 1):
        t = i / n_; x = .505 - .47 * min(1, t * 2.2) if 0 else 0
        a = .66 * t; vs += [(.50 - .012 * math.sin(a * 9) - .02 * t, -.074 - .05 * math.sin(pi * min(1, t * 1.1)) * t - .03 * t * t, 1.72 - a), (.580 - .012 * math.sin(a * 9 + .5) + .01 * t, -.074 - .03 * math.sin(pi * t) * t - .055 * t * t, 1.72 - a)]; uv += [(t, 0), (t, 1)]
    t_ = obj(vs, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n_)], tryck('tejp', .55)); l = t_.data.uv_layers.new()
    for li in range(len(t_.data.loops)): l.data[li].uv = uv[t_.data.loops[li].vertex_index]
    return samla(o, 'dorr'), t_
d1, d2 = dorren()
for o in (d1, d2): lagg(o, (0, YB + .0, 0), (0, 0, 180))
P['foajen'] = (0, YB, .95); P['dorren-s'] = (-.52, YB + .1, 1.45)

# ---------- Övrigt: palm, notställ, element ----------
kr = (2.62, -1.45, 0); 
def palm():
    gr = M('blad'); c = gr.co(); n = gr.brus(c, 8, 5); gr = gr.ut(gr.p(gr.mix(n, '#1d3a1c', '#5d6a2c'), .45, **{'Subsurface Weight': .05})); o = [lagg(svarv([(0, 0), (.13, 0), (.16, .02), (.19, .20), (.20, .30), (.215, .31), (.215, .34), (.19, .34), (.18, .30), (0, .29)], enkel('#1d3d58', .12, **{'Coat Weight': .6}), 48, 0)), cyl(.18, .02, (0, 0, .285), enkel('#20140c', .95), fas=.004)]
    for i in range(15):
        a = i * 2.4; l = R.uniform(.7, 1.15); h = R.uniform(.75, 1.35); bana = kurva([(.02 * math.cos(a), .02 * math.sin(a), .28), (l * .18 * math.cos(a), l * .18 * math.sin(a), .28 + h * .55), (l * .5 * math.cos(a), l * .5 * math.sin(a), .28 + h * .95), (l * .85 * math.cos(a), l * .85 * math.sin(a), .28 + h * .75)], 9); o.append(ror(bana, lambda t: .007 - .005 * t, gr, 6, 1)); vs = []; fs = []
        for k in range(9, len(bana) - 1):
            p = Vector(bana[k]); t = (Vector(bana[k + 1]) - Vector(bana[k - 1])).normalized(); sd = t.cross(Vector((0, 0, 1))).normalized(); lb = .26 * math.sin(pi * (k - 6) / (len(bana) - 4)) + .05
            for sg in (-1, 1): q = len(vs); e = p + sd * sg * lb + t * lb * .75 - Vector((0, 0, lb * .45)); m_ = (p + e) / 2 + Vector((0, 0, .02)); vs += [p, m_ + t * .011, e, m_ - t * .011]; fs.append((q, q + 1, q + 2, q + 3))
        o.append(obj(vs, fs, gr))
    return samla(o, 'palm')
lagg(palm(), (2.75, -1.95 + .75, 0)) if 0 else lagg(palm(), (2.72, -1.08, 0))
def notstall(h, a):
    o = [cyl(.009, h - .35, (0, 0, .35), jn, seg=14), cyl(.006, .4, (0, 0, h - .42), stal(.2), seg=12)] + [ror([(0, 0, .42), (.24 * math.cos(q), .24 * math.sin(q), .01)], .007, jn, 8, 1) for q in (0, 2.09, 4.19)]
    pl = lada(.46, .006, .30, (0, -.03, h), jn, .003, (-18, 0, 0)); o += [pl, lada(.46, .05, .006, (0, -.005, h - .145), jn, .002)]; return samla(o, 'notstall')
for x, y, h, a in ((1.72, -2.88, 1.20, 160), (2.02, -2.70, 1.08, 135), (2.05, -3.02, 1.28, 190)): lagg(notstall(h, a), (x, y, 0), (0, 0, a))
# smala golvlister av damm och en bortglömd konfetti
kf_ = [enkel(f, .6) for f in ('#c9a13a', '#a3263a', '#2d6b8f', '#d8d2c0')]
for i in range(46): cyl(.004, .0006, (R.uniform(-3, 3), R.uniform(-3.2, .4), .001), kf_[i % 4], (R.uniform(-4, 4), 0, 0), 8, 0)

# hustelefonen på en hylla intill dörren
lada(.27, .23, .022, (.772, YB + .118, 1.05), mahog, .005); 
for x in (.69, .855): ror([(x, YB + .004, .93), (x, YB + .05, .985), (x, YB + .17, 1.035)], .008, ms, 10, 6)
lagg(telefon(enkel('#0e0d0d', .14, **{'Coat Weight': .5}), 'telefonskiva2'), (.772, YB + .118, 1.061), (0, 0, 180), .98)
# ---------- Ljus ----------
kri = enkel('#efe9de', .04, .35, **{'Specular IOR Level': 1.0}); k0 = Vector((0, 0, 2.95)); lag = [lagg(svarv([(0, -.22), (.02, -.21), (.05, -.15), (.02, -.08), (.035, .05), (.018, .18), (.018, .55), (.06, .66), (.06, .72), (0, .72)], gg, 32, 5), k0)]
for rr, zz, nn in ((.44, -.02, 10), (.25, .20, 6)):
    for i in range(nn):
        a = 2 * pi * i / nn + rr; c_, s_ = math.cos(a), math.sin(a); lag.append(ror([k0 + Vector((.02 * c_, .02 * s_, zz + .06)), k0 + Vector((rr * .4 * c_, rr * .4 * s_, zz - .06)), k0 + Vector((rr * .85 * c_, rr * .85 * s_, zz - .07)), k0 + Vector((rr * c_, rr * s_, zz + .02))], .006, gg, 8, 7)); lag.append(cyl(.024, .008, k0 + Vector((rr * c_, rr * s_, zz + .02)), gg, seg=20)); lag.append(cyl(.008, .05, k0 + Vector((rr * c_, rr * s_, zz + .025)), enkel('#efe6d0', .5), seg=12))
        klot(.013, k0 + Vector((rr * c_, rr * s_, zz + .10)), glod('#ffcb8c', 34), (1, 1, 1.9), seg=16)
        for k in range(4): lag.append(klot(.009, k0 + Vector((rr * c_ * (1 - .20 * k), rr * s_ * (1 - .20 * k), zz - .045 - .028 * math.sin(pi * k / 4) - .02)), kri, (1, 1, 1.5), seg=6))
        b2 = 2 * pi * (i + .5) / nn + rr; lag.append(klot(.012, k0 + Vector((rr * .9 * math.cos(b2), rr * .9 * math.sin(b2), zz - .10)), kri, (1, 1, 2.0), seg=6))
        for k in range(7): t = (k + .5) / 7; q = a + 2 * pi / nn * t; lag.append(klot(.0065, k0 + Vector((rr * math.cos(q), rr * math.sin(q), zz + .015 - .07 * math.sin(pi * t))), kri, seg=6))
samla(lag, 'krona'); ljus('POINT', k0 + Vector((0, 0, -.32)), w=62, farg='#ffdcb4', stl=.22, syns=False); ljus('POINT', k0 + Vector((0, 0, .30)), w=8, farg='#ffdcb4', stl=.2, syns=False)
def lampett(p, a):
    p = Vector(p); o = [T(klot(.05, (0, 0, 0), gg, (.9, .5, 1.9)), p, a, 0, -.01, 0)]
    for sx in (-1, 1):
        o.append(ror([TP(p, a, 0, -.02, -.02), TP(p, a, sx * .06, -.07, -.06), TP(p, a, sx * .11, -.10, -.02), TP(p, a, sx * .11, -.10, .03)], .006, gg, 10, 7)); o.append(cyl(.022, .008, TP(p, a, sx * .11, -.10, .03), gg, seg=20)); o.append(cyl(.008, .055, TP(p, a, sx * .11, -.10, .035), enkel('#efe6d0', .5), seg=12)); klot(.012, TP(p, a, sx * .11, -.10, .112), glod('#ffc27e', 30), (1, 1, 1.9), seg=14)
    samla(o, 'lampett'); ljus('POINT', TP(p, a, 0, -.16, .12), w=6.5, farg='#ffd2a0', stl=.06, syns=False)
for p, a in (((X - .01, 1.32, 1.85), -90), ((X - .01, .12, 1.85), -90), ((X - .01, -2.28, 1.85), -90), ((-X + .01, .56 + .5, 1.85), 90), ((-X + .01, -.70, 1.85), 90), ((-X + .01, -1.90, 1.85), 90), ((-1.02, YF - .01, 1.85), 0), ((1.02, YF - .01, 1.85), 0), ((.772, YB + .01, 1.85), 180), ((-.78, YB + .01, 1.85), 180)): lampett(p, a)

for o in bpy.data.objects:
    if o.type == 'LIGHT' and o.data.type == 'POINT': o.visible_glossy = False
ljus('AREA', (0, 0, 3.6), (0, 0, 0), 46, '#e8ecff', 5, 5, syns=False); bpy.context.view_layer.objects  # svagt svalt himmelsljus så att skuggorna går att läsa
for o in bpy.data.objects:
    if o.type == 'LIGHT' and o.data.type == 'AREA': o.visible_glossy = False
# ---------- Bilder ----------
rum._pos = (0, 0, 1.6)
for k, v in P.items(): print('PUNKT', k, rum.riktning(v), flush=True)
ef = grad(.30, 1.05, .10)
def N(namn, pos_, mot, mm, **k):
    if vill(namn): rum.nara(namn, pos_, mot, mm, 24, efter=ef, **k)
if vill('pano'): bpy.context.scene.render.use_persistent_data = False; rum.pano('spegelsalongen', (0, 0, 1.6), 20, grad(.30, 1.05, .10, pan=True)); bpy.context.scene.render.use_persistent_data = True  # panoramat släpper sitt minne
N('pianot-1', (.75, .85, 1.42), (.02, 2.85, .82), 32)
N('affisch-88-1', (-1.80, 1.49, 1.62), (-X, 1.62, 1.615), 36)
N('glasen-s-1', (-1.10, 1.66, 1.18), (-1.52, 2.30, .76), 42)
N('stolarna-1', (-.55, -.35, 1.50), (-2.10, -1.78, .52), 25)
N('dorren-s-1', (-1.02, -2.02, 1.52), (-.36, YB, 1.38), 33)
N('pallen-1', (-.12, 1.30, .78), (.25, 2.02, .10), 34)
N('rullarna-1', (1.72, 1.55, 1.40), (2.30, 3.3, 1.0), 32)
q = TP(hb, 0, -.181, -.13, .122 + .42 * 1 + 1 * BH + BH / 2); N('rullarna-2', q + Vector((.02, -.62, .10)), q + Vector((.055, 0, 0)), 42)
N('spegeln-s-1', (1.55, .10, 1.62), (X, .74, 1.38), 27)
# asken framme på hyllkanten: ett litet bord av två notböcker
bo = Vector((1.18, .55, 0)); extra = [lagg(samla([lada(.86, .60, .03, (0, 0, .70), valn, .008), lada(.80, .54, .07, (0, 0, .65), valn, .004)] + [lada(.05, .05, .64, (a * .37, c * .24, .32), valnz, .006) for a in (-1, 1) for c in (-1, 1)], 'sidobord'), bo)]
for o in extra: o.hide_render = True
def visa(l, pa):
    for o in l: o.hide_render = not pa
def oppen_ask(i): o = aska(i, True, True); lk = aska(i, None); return o, lk
def scen_ask(i, vik):
    VAL_ = ask[i]; VAL_.hide_render = True; o, lk = oppen_ask(i); lagg(o, bo + Vector((-.13, .06, .716)), (0, 0, 8)); bpy.data.objects.remove(lk); m = o.material_slots[0].material; lk = samla([lada(BB + .008, .138, .004, (0, 0, .038), m, .001)] + [lada(BB + .008, .003, .038, (0, s_ * .068, .019), m, .001) for s_ in (-1, 1)] + [lada(.003, .138, .038, (s_ * (BB / 2 + .003), 0, .019), m, .001) for s_ in (-1, 1)], 'lock'); lagg(lk, bo + Vector((.20, .15, .757)), (180, 0, -24)); l = [o, lk]
    if vik == 'sida':
        # hopvikt papper i asken
        pm = tryck('sidan', .8); q = []
        for k in range(4): z = .010 + .006 * k; q.append(lagg(yta(-.075, .075, -.050, .050, 0, enkel('#e6dfc8', .85), 16, 10, lambda x, y, k=k: .0015 * k + (.010 + .004 * k) * ((y + .05) / .10) ** 2 * (k % 2) + .003 * noise.noise((x * 12, y * 12, k))), bo + Vector((-.13, .06, .722 + z)), (0, 0, 14)))
        l += q
    elif vik == 'rulle':
        q = samla([cyl(.036, .285, (-.1425, 0, .044), enkel('#d9c79c', .8), (0, 90, 0), 48, .001)] + [cyl(.043, .006, (s_ * .147 - .003, 0, .044), svartp, (0, 90, 0), 40, .001) for s_ in (-1, 1)] + [cyl(.009, .33, (-.165, 0, .044), svartp, (0, 90, 0), 20, .001)], 'rulle'); lagg(q, bo + Vector((-.13, .06, .720)), (0, 0, 8)); l.append(q); l.append(kort(.05, .07, bo + Vector((-.06, .035, .800)), enkel('#e6d6ac', .8), (30, 0, 8), 0)); 
    return l, VAL_
kamp = bo + Vector((-.05, -.44, 1.27)); kamm = bo + Vector((-.045, .075, .750))
if vill('rullarna-3'):
    visa(extra, 1); l, v_ = scen_ask(14, 'sida'); N('rullarna-3', kamp, kamm, 36); visa(l, 0); v_.hide_render = False; visa(extra, 0)
if vill('rullarna-5'):
    visa(extra, 1); l, v_ = scen_ask(23, 'rulle'); N('rullarna-5', kamp, kamm, 36); visa(l, 0); v_.hide_render = False; visa(extra, 0)
if vill('rullarna-4'):
    visa(extra, 1); l, v_ = scen_ask(14, None); lagg(l[0], bo + Vector((.03, .235, .716)), (0, 0, 4)); l[1].hide_render = True; pw, ph = .30, .372; vs = []; uv = []; fs = []; nx, ny_ = 40, 60
    for j in range(ny_ + 1):
        for i in range(nx + 1): u, v = i / nx, j / ny_; tz = lambda q: abs((q * 3) % 1 - .5) * 2; vs.append(((u - .5) * pw, (v - .5) * ph, .004 + .008 * (1 - abs(((v * 3) % 2) - 1)) + .004 * (1 - abs(((u * 2) % 2) - 1)) + .002 * noise.noise((u * 4, v * 5, 0)))); uv.append((u, v))
    for j in range(ny_):
        for i in range(nx): a = j * (nx + 1) + i; fs.append((a, a + 1, a + nx + 2, a + nx + 1))
    sd = obj(vs, fs, tryck('sidan', .8)); L_ = sd.data.uv_layers.new()
    for li in range(len(sd.data.loops)): L_.data[li].uv = uv[sd.data.loops[li].vertex_index]
    lagg(sd, bo + Vector((-.03, -.045, .717)), (0, 0, 1.5)); N('rullarna-4', bo + Vector((-.028, -.17, 1.135)), bo + Vector((-.028, -.026, .72)), 38); visa(l + [sd], 0); v_.hide_render = False; visa(extra, 0)
pi_(1); N('pianot-2', (.22, 1.72, 1.40), (.05, 2.95, .96), 34)
if vill('pianot-3'): pi_(2); vr.rotation_euler = (0, 0, rad(130)); N('pianot-3', (.0, 1.90, 1.28), (.0, 2.90, .885), 27)
if vill('pianot-3'):
    from bpy_extras.object_utils import world_to_camera_view as wcv
    for nm, q in (('vit vänster fram', (-.6032, 2.697, .672)), ('vit höger fram', (.6032, 2.697, .672)), ('vit vänster bak', (-.6032, 2.843, .672)), ('vit höger bak', (.6032, 2.843, .672)), ('rulle uppe', (0, 3.0, 1.13)), ('rulle nere', (0, 3.0, .93)), ('rulle vänster', (-.143, 3.0, 1.02)), ('rulle höger', (.143, 3.0, 1.02))): v = wcv(s, s.camera, Vector(q)); print('RUTA', nm, round(v.x * 1200), round((1 - v.y) * 900))
pi_(0)
if vill('spegeln-s-2'):  # spegeln svänger ut på gångjärn vid bortre kanten
    GANG.data.energy = 16; ljus('POINT', (X + 2.0, GY - .1, 1.15), w=7, farg='#ffb878', stl=.08, syns=False); A = Matrix.Translation((X, GY + .53, 0)) @ Matrix.Rotation(rad(-74), 4, 'Z') @ Matrix.Translation((-X, -(GY + .53), 0)); bpy.context.view_layer.update()
    for o in gs: o.matrix_world = A @ o.matrix_world
    N('spegeln-s-2', (1.72, .30, 1.66), (X + .35, .72, .92), 23)
