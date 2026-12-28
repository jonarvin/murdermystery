"""Verkstaden under scenen: panorama, närbilder och gången.
SCENTMP=… python fall/art/_gen/rum-verkstaden.py [--snabb] [--bara=pano,hissen-1,…]"""
import importlib.util, sys, os, math, random, io, contextlib
import numpy as np
H = os.path.dirname(os.path.abspath(__file__))
def las(f, n):
    if n in sys.modules: return sys.modules[n]
    s = importlib.util.spec_from_file_location(n, os.path.join(H, f)); m = importlib.util.module_from_spec(s); sys.modules[n] = m; s.loader.exec_module(m); return m
bas = las('scen-bas.py', 'bas'); rum = las('rum-bas.py', 'rum')
from bas import *
import bpy
from mathutils import Matrix, Vector
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = random.Random(43); NR = np.random.default_rng(7)
X0, X1, Y0, Y1, TAK = -3.0, 3.1, -2.7, 2.7, 2.62   # väggar, underkant takbräder

# ---------- Gruppering ----------
GR = {}
@contextlib.contextmanager
def plats(pos=(0, 0, 0), rz=0, namn=None, rx=0, ry=0, k=1):
    fore = set(o.name for o in bpy.data.objects); yield
    T = Matrix.Translation(pos) @ Euler((rad(rx), rad(ry), rad(rz))).to_matrix().to_4x4() @ Matrix.Scale(k, 4); nya = [o for o in bpy.data.objects if o.name not in fore]
    for o in nya: o.matrix_basis = T @ o.matrix_basis
    if namn: GR.setdefault(namn, []).extend(nya)
def visa(namn, pa=True):
    for o in GR.get(namn, []): o.hide_render = not pa
VAGG = {'fram': 0, 'hoger': -90, 'bak': 180, 'vanster': 90}   # lokalt: x höger, y in i väggen, betraktaren på -y

# ---------- Bilder ----------
def F(namn, stl, vikt=400): return ImageFont.truetype(snitt(namn, vikt), stl)
def papper(w, h, farg=(226, 214, 186), smuts=.5, fro=1):
    r = np.random.default_rng(fro); a = np.ones((h, w, 3)) * farg
    for s, k in ((6, 10), (24, 12), (90, 6)):
        n = np.array(Image.fromarray((r.random((max(2, h // s), max(2, w // s))) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)) / 255. - .5; a += (n * k * 2 * smuts)[..., None]
    y, x = np.mgrid[0:h, 0:w]; e = np.minimum(np.minimum(x, w - x) / w, np.minimum(y, h - y) / h); a -= (np.clip(.06 - e, 0, 1) * 500 * smuts)[..., None] * [1, 1.1, 1.4]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def mitt(d, x, y, t, f, fyll, **k): d.text((x, y), t, font=f, fill=fyll, anchor='mm', **k)
def dekal(im, namn, r=.7, styrka=1):
    """Bild med alfa, läggs strax ovanför en yta"""
    p = os.path.join(TMP, namn + '-dekal.png'); im.save(p); m = M(namn); t = m.n('TexImage', image=bpy.data.images.load(p)); m.satt(t.inputs[0], m.co('UV'))
    mx = m.n('MixShader'); m.satt(mx.inputs[0], m.math('MULTIPLY', t.outputs[1], styrka)); m.satt(mx.inputs[1], m.n('BsdfTransparent').outputs[0]); m.satt(mx.inputs[2], m.p(t.outputs[0], r)); return m.ut(mx.outputs[0])
_n = [0]
def lapp(txt, b, h, pos, rot=(90, 0, 0), font='permanent-marker', stl=60, farg=(30, 28, 26), bg=(232, 224, 200), px=900, boj=0, r=.8, tjock=.0006, radavst=1.25, vikt=400, ram=False):
    """Papperslapp eller skylt med rader av text"""
    _n[0] += 1; ph = int(px * h / b); im = papper(px, ph, bg, .5, _n[0]); d = ImageDraw.Draw(im); f = F(font, stl, vikt); rad_ = txt.split('\n'); y = ph / 2 - (len(rad_) - 1) * stl * radavst / 2
    if ram: d.rectangle((px * .02, px * .02, px * .98, ph - px * .02), outline=farg, width=max(3, px // 150))
    for t in rad_: mitt(d, px / 2, y, t, f, farg); y += stl * radavst
    return kort(b, h, pos, tryck(im, f'lapp{_n[0]}', r), rot, tjock, boj)

# ---------- Material ----------
def mala(farg, slit=.45, tr='#5b4330', r=.45, damm=.5):
    """Målat, slitet trä med lite damm ovanpå"""
    m = M('malat'); c = m.co(); oi = m.n('ObjectInfo'); a = m.n('VectorMath', operation='ADD'); m.satt(a.inputs[0], c); v = m.n('VectorMath', operation='SCALE', i={0: (9.1, 4.7, 6.3)}); m.satt(v.inputs['Scale'], oi.outputs['Random']); m.satt(a.inputs[1], v.outputs[0]); c = a.outputs[0]
    n = m.brus(c, 14, 8, .7); n2 = m.brus(c, 3, 4, .6); f = m.ramp(m.math('ADD', m.math('MULTIPLY', n, .75), m.math('MULTIPLY', n2, .25)), (.3 + slit * .3, 1.0), (.33 + slit * .3, 0.0))
    fr = m.mix(n2, lin(farg), tuple(x * .55 for x in lin(farg))); b = m.mix(f, fr, lin(tr))
    g = m.n('NewGeometry'); z = m.n('SeparateXYZ'); m.satt(z.inputs[0], g.outputs['Normal']); dm = m.math('MULTIPLY', m.math('MULTIPLY', m.math('MAXIMUM', z.outputs[2], 0.0), damm), m.ramp(n2, (.3, .4), (.6, 1.0))); b = m.mix(dm, b, lin('#8d8272'))
    return m.ut(m.p(b, m.math('ADD', r, m.math('MULTIPLY', n, .35)), normal=m.bump(n, .25, .002)))
def jarn(farg='#4a4642', rost=.5, r=.45):
    m = M('jarn'); c = m.co(); n = m.brus(c, 22, 8, .7); f = m.ramp(n, (.62 - rost * .25, 0.0), (.72 - rost * .2, 1.0)); b = m.mix(f, lin(farg), lin('#5e3420'))
    return m.ut(m.p(b, m.math('ADD', r, m.math('MULTIPLY', f, .4)), m.math('SUBTRACT', .9, m.math('MULTIPLY', f, .8)), normal=m.bump(n, .3, .001)))
def massing(farg='#b8893a', r=.28, flack=.5):
    m = M('massing'); n = m.brus(m.co(), 18, 6, .65); f = m.ramp(n, (.4, 0.0), (.75, flack)); return m.ut(m.p(m.mix(f, lin(farg), lin('#4d3515')), m.math('ADD', r, m.math('MULTIPLY', f, .4)), 1.0, normal=m.bump(n, .12, .0008)))
def tyg(farg, farg2=None, sk=900, r=.9, sheen=.4):
    m = M('tyg'); c = m.co(); w = m.n('TexWave', i={'Vector': c, 'Scale': sk / 6}, bands_direction='X').outputs[0]; w2 = m.n('TexWave', i={'Vector': c, 'Scale': sk / 6}, bands_direction='Z').outputs[0]; n = m.brus(c, 7, 5)
    return m.ut(m.p(m.mix(n, lin(farg), lin(farg2) if farg2 else tuple(x * .5 for x in lin(farg))), r, normal=m.bump(m.math('ADD', m.math('MULTIPLY', w, w2), n), .25, .001), spec=.25, **{'Sheen Weight': sheen * .1, 'Sheen Roughness': .5}))
def tegel():
    m = M('tegel'); c = m.co(); w = m.n('VectorMath', operation='ADD'); m.satt(w.inputs[0], c); nn = m.n('TexNoise', i={'Vector': c, 'Scale': 9}); q = m.n('VectorMath', operation='SCALE', i={'Scale': .012}); m.satt(q.inputs[0], nn.outputs[1]); m.satt(w.inputs[1], q.outputs[0])
    b = m.n('TexBrick', i={'Vector': w.outputs[0], 'Color1': '#7d3b28', 'Color2': '#5c2a1e', 'Mortar': '#8c8272', 'Scale': 1.0, 'Mortar Size': .008, 'Mortar Smooth': .3, 'Brick Width': .25, 'Row Height': .078})
    n = m.brus(c, 5, 9, .68); n2 = m.brus(c, 1.1, 4, .6); fl = m.ramp(m.math('ADD', m.math('MULTIPLY', n, .6), m.math('MULTIPLY', n2, .4)), (.56, 1.0), (.6, 0.0))
    kalk = m.mix(m.ramp(n2, (.35, 0.0), (.7, 1.0)), lin('#a89f8a'), lin('#756a58')); f = m.mix(fl, b.outputs[0], kalk); s = m.n('SeparateXYZ'); m.satt(s.inputs[0], c); f = m.mix(m.ramp(m.math('ADD', s.outputs[1], m.math('MULTIPLY', n2, .5)), (-1.2 / 1, .75), (-.55, 0.0)), f, lin('#2a231b')) if False else f
    h = m.math('ADD', m.math('MULTIPLY', b.outputs[1], -1.0), m.math('ADD', m.math('MULTIPLY', n, .7), m.math('MULTIPLY', fl, .35))); return m.ut(m.p(f, .9, normal=m.bump(h, .8, .006)))

def material():
    g = globals()
    g['GOLV'] = tra('#40352b', '#8a7560', 3.2, 'y', .66, .6, .5); g['BJ'] = tra('#322820', '#66543f', 2.6, 'x', .72, .5, .5); g['TAKB'] = tra('#3a3027', '#77644f', 3, 'y', .78, .5, .4)
    g['PANEL'] = tra('#55483a', '#93806a', 3.2, 'z', .74, .5, .35); g['STOLPE'] = tra('#392e24', '#705d47', 2.6, 'z', .72, .5, .45); g['FURU'] = tra('#b07f48', '#d9b27a', 3.2, 'x', .55, .2, .15); g['FURUZ'] = tra('#b07f48', '#d9b27a', 3.2, 'z', .55, .2, .15)
    g['BRUN'] = tra('#4b2f1c', '#83583a', 3.2, 'x', .5, .3, .2); g['BRUNZ'] = tra('#4b2f1c', '#83583a', 3.2, 'z', .5, .3, .2); g['BORD'] = tra('#6b4b2d', '#a37c50', 3, 'x', .55, .6, .4); g['MORK'] = tra('#1d120c', '#3d281b', 3.2, 'z', .4, .2, .2)
    g['JARN'] = jarn(); g['ROST'] = jarn('#5a4438', .9, .55); g['STAL'] = jarn('#a5a5a2', .12, .25); g['SVART'] = jarn('#201f1e', .2, .5); g['MASS'] = massing(); g['REP'] = tyg('#9a7f56', '#5f4b30', 2500); g['WIRE'] = jarn('#6a6864', .3, .35)
    g['BLA'] = mala('#1e4a74'); g['ROD'] = mala('#9c1c1a'); g['GULD'] = mala('#c08a24', .35, r=.35); g['GRON'] = mala('#24573f'); g['VIT'] = mala('#cfc4a8'); g['SVM'] = mala('#24211f'); g['LILA'] = mala('#4a2a55'); g['TURK'] = mala('#2f7f7c')
    g['GLASM'] = glas(skugga=.8); g['BRUNG'] = glas(yta='#a86a28', skugga=.8); g['KART'] = enkel('#8d6b46', .9); g['PORSL'] = enkel('#d8d2c4', .25); g['GUMMI'] = enkel('#1a1817', .6); g['BAKELIT'] = enkel('#0f0d0c', .22)

# ---------- Rummet ----------
def stomme():
    lada(6.8, 6.2, .02, (0, 0, -.06), enkel('#0b0806', .9), 0)
    x = X0; b = .155
    while x < X1:
        y = Y0
        while y < Y1:
            L = min(R.uniform(1.6, 3.4), Y1 - y); L = Y1 - y if Y1 - y - L < .5 else L
            lada(b - .006, L - .004, .04, (x + b / 2, y + L / 2, -.02 + R.uniform(-.002, .001)), GOLV, .003, (R.uniform(-.1, .1), R.uniform(-.35, .35), 0)); 
            for sy in (y + .05, y + L - .05):
                for sx in (.35, .75): cyl(.004, .002, (x + b * sx, sy, -.0005), JARN, seg=8, fas=.0005)
            y += L
        x += b
    # tak: scengolvets undersida, bjälkar, balk
    x = X0; b = .19
    hx0, hx1, hy0, hy1 = -.62, .62, 1.5, 2.45
    while x < X1:
        if x + b > hx0 and x < hx1:
            lada(b - .005, hy0 - Y0, .03, (x + b / 2, (hy0 + Y0) / 2, TAK + .015), TAKB, .002); lada(b - .005, Y1 - hy1, .03, (x + b / 2, (hy1 + Y1) / 2, TAK + .015), TAKB, .002)
        else: lada(b - .005, Y1 - Y0, .03, (x + b / 2, 0, TAK + .015 + R.uniform(0, .004)), TAKB, .002)
        x += b
    lada(7, 6, .02, (0, 0, TAK + .22), enkel('#020202', 1), 0)
    for y in (-2.45, -1.92, -1.38, -.86, -.36, .36, .88, 1.38, 2.57): lada(X1 - X0, .085, .2, ((X0 + X1) / 2, y, TAK - .1), BJ, .006, (0, 0, R.uniform(-.3, .3)))
    for x in (hx0 - .05, hx1 + .05): lada(1.15, .09, .2, (x, 1.98, TAK - .1), BJ, .006, (0, 0, 90))
    lada(5.4, .17, .2, (-1.12, 0, TAK - .3), BJ, .01, (0, 0, 90))          # huvudbalk längs rummet
    lada(.16, .16, TAK - .4, (-1.12, -2.52, (TAK - .4) / 2), STOLPE, .012); lada(.16, .16, TAK - .4, (-1.12, 2.62, (TAK - .4) / 2), STOLPE, .012)
    lada(.65, .1, .1, (-1.12, -2.22, TAK - .62), BJ, .006, (0, 50, 90))
    # väggar
    t = tegel(); kort(6, 2.9, (X0, 0, 1.4), t, (90, 0, 90), 0); kort(6.4, 2.9, (0, Y0, 1.4), t, (90, 0, 180), 0)
    x = X0
    while x < X1:
        b = R.uniform(.12, .17); lada(b - .003, .022, TAK, (x + b / 2, Y1 + R.uniform(0, .004), TAK / 2), PANEL, .003); x += b
    y = Y1
    while y > Y0:
        b = R.uniform(.12, .16)
        if y - b < -.72 and y > -1.62: h0 = 1.86; lada(.022, b - .003, TAK - h0, (X1 + R.uniform(0, .004), y - b / 2, (TAK + h0) / 2), PANEL, .003)
        else: lada(.022, b - .003, TAK, (X1 + R.uniform(0, .004), y - b / 2, TAK / 2), PANEL, .003)
        y -= b
    lada(.3, 6, .5, (X1 + .3, 0, TAK + .1), enkel('#020202', 1), 0); lada(.02, 6, .5, (X1 + .25, 0, TAK), enkel('#020202', 1), 0)
    for y0, y1 in ((-.74, Y1), (Y0, -1.62)): lada(.01, y1 - y0, TAK, (X1 + .03, (y0 + y1) / 2, TAK / 2), enkel('#020202', 1), 0)
    lada(X1 - X0, .01, TAK, (0, Y1 + .04, TAK / 2), enkel('#020202', 1), 0)
    for a in ('fram', 'hoger'):
        if a == 'fram': lada(6.1, .02, .12, (.05, Y1 - .02, .06), BJ, .004)
    lada(1.2, .03, .1, (X1 - .02, -2.2, .05), BJ, .004, (0, 0, 90)); lada(3.35, .03, .1, (X1 - .02, 1.0, .05), BJ, .004, (0, 0, 90))
    # rör och ledningar
    ror([(X0 + .06, -2.6, 2.28), (X0 + .06, 2.6, 2.33)], .028, ROST, 16, 0); ror([(X0 + .06, -.05, 2.3), (X0 + .06, -.05, 0)], .02, ROST, 16, 0)
    ror([(X0 + .1, -2.62, 2.18), (2.8, -2.62, 2.14)], .035, jarn('#6d675e', .6), 16, 0)
    ror([(-.35, .4, TAK - .02), (-.4, 1.0, TAK - .24), (-.95, 1.1, TAK - .27), (-1.0, 1.3, TAK - .25), (-1.0, 2.68, TAK - .3), (-.9, 2.68, 1.4)], .005, GUMMI, 8)

# ---------- Rekvisita ----------
def burk(r, h, pos, mat, lock=True, dropp=None):
    cyl(r, h, pos, jarn('#8a8880', .3, .35), seg=32, fas=.002); cyl(r * 1.005, h * .72, (pos[0], pos[1], pos[2] + h * .13), mat, seg=32, fas=.001); cyl(r * 1.04, .006, (pos[0], pos[1], pos[2] + h - .006), STAL, seg=32, fas=.001)
    if dropp: ror([(pos[0] - r * .4, pos[1] - r * .95, pos[2] + h), (pos[0] - r * .42, pos[1] - r * 1.03, pos[2] + h * .8), (pos[0] - r * .4, pos[1] - r * 1.03, pos[2] + h * .45)], .005, dropp, 8)
def flaska(r, h, pos, mat, innehall=None):
    lagg(svarv([(0, 0), (r * .95, 0), (r, .004), (r, h * .6), (r * .85, h * .7), (r * .35, h * .8), (r * .33, h * .97), (r * .4, h), (0, h)], mat, 24, 0), pos); cyl(r * .32, h * .12, (pos[0], pos[1], pos[2] + h * .95), KART, seg=16, fas=.002)
def glasburk(r, h, pos, innehall):
    lagg(svarv([(0, 0), (r, 0), (r, h * .86), (r * .85, h * .92), (r * .85, h), (0, h)], GLASM, 28, 0), pos); cyl(r * .93, h * R.uniform(.4, .75), (pos[0], pos[1], pos[2] + .004), innehall, seg=24, fas=.003); cyl(r * .92, .016, (pos[0], pos[1], pos[2] + h - .004), JARN, seg=28, fas=.002)
def lar(b, d, h, pos, mat, rz=0, txt=None, oppen=False):
    with plats(pos, rz):
        n = max(2, round(h / .13)); s = h / n
        for i in range(n):
            z = s * (i + .5)
            for y in (-d / 2, d / 2): lada(b, .016, s - .008, (0, y, z), mat, .003)
            for x in (-b / 2 + .01, b / 2 - .01): lada(d - .02, .016, s - .008, (x, 0, z), mat, .003, (0, 0, 90))
        for x in (-b / 2 + .035, b / 2 - .035):
            for y in (-d / 2 - .012, d / 2 + .012): lada(h, .014, .05, (x, y, h / 2), mat, .003, (0, 90, 0))
        if not oppen:
            k = max(2, round(d / .12))
            for i in range(k): lada(b, d / k - .006, .016, (0, -d / 2 + d / k * (i + .5), h + .008), mat, .003)
        lada(b - .03, d - .03, .01, (0, 0, .01), mat, 0)
        if txt: 
            q = bokstav(txt, min(.11, b / len(txt) * 1.3), .001, snitt('oswald', 700), SVM); lagg(q, (0, -d / 2 - .0095, h * .5), (90, 0, 0))
def koffert(b, d, h, pos, farg, rz=0, stj=None):
    with plats(pos, rz):
        lada(b, d, h * .68, (0, 0, h * .34), farg, .01); lada(b, d, h * .31, (0, 0, h * .845), farg, .015)
        for x in (-b * .32, 0, b * .32): lada(.045, d + .012, h + .01, (x, 0, h / 2), BRUNZ, .004)
        for x in (-1, 1):
            for z in (.03, h - .03):
                for y in (-1, 1): lada(.06, .06, .06, (x * (b / 2 - .024), y * (d / 2 - .024), z), MASS, .008)
            ror([(x * (b / 2 + .005), -.07, h * .55), (x * (b / 2 + .035), -.05, h * .5), (x * (b / 2 + .035), .05, h * .5), (x * (b / 2 + .005), .07, h * .55)], .009, enkel('#3a2415', .6), 10)
        lada(.08, .012, .09, (0, -d / 2 - .01, h * .68), MASS, .004)
        if stj:
            q = bokstav(stj, h * .24, .001, snitt('playfair-display', 700), GULD); lagg(q, (-b * .0, -d / 2 - .012, h * .3), (90, 0, 0))
def stjarna(r, pos, rot, mat, ud=5, tj=.004, k=.42):
    v = [(math.sin(pi * i / ud) * (r if i % 2 == 0 else r * k), math.cos(pi * i / ud) * (r if i % 2 == 0 else r * k)) for i in range(2 * ud)]; n = len(v)
    o = obj([(x, y, tj) for x, y in v] + [(x, y, 0) for x, y in v], [tuple(range(n))[::-1]] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], mat, False); return lagg(o, pos, rot)
def replov(pos, r=.13, varv=6, rot=(0, 0, 0), mat=None):
    p = []
    for i in range(varv * 16): a = i / 16 * 2 * pi; q = r + .012 * math.sin(i * 1.7) + .01 * math.cos(i * .37); p.append((q * math.cos(a), q * math.sin(a), .012 * (i / 16) * .6 + .006 * math.sin(i * .9)))
    lagg(ror(p, .008, mat or REP, 8, 0), pos, rot)
def cylinderhatt(pos, rot=(0, 0, 0), k=1): 
    m = tyg('#121113', '#1c1b1f', 1500, .55, .8); lagg(svarv([(0, .15), (.092, .15), (.096, .146), (.082, .02), (.085, .006), (.13, .012), (.142, .02), (.143, .016), (.13, .006), (.085, 0), (0, 0)], m, 48, 0), pos, rot, k)
    lagg(svarv([(.0845, .012), (.086, .012), (.0855, .04), (.084, .04)], enkel('#5c1518', .4), 48, 0), pos, rot, k)
def trissa(pos, r=.07, rot=(90, 0, 0)):
    with plats(pos, rot[2], rx=rot[0], ry=rot[1]):
        lagg(svarv([(0, -.015), (r, -.018), (r * .85, 0), (r, .018), (0, .015)], JARN, 32, 0)); 
        for s in (-1, 1): lada(.035, r * 2.6, .006, (0, r * .25, s * .026), JARN, .002)
        cyl(.012, .07, (0, 0, -.035), STAL, seg=16)
def stol(pos, rz=0, mat=None):
    m = mat or BRUNZ
    with plats(pos, rz):
        for x in (-.19, .19): ror([(x, -.19, 0), (x * .98, -.185, .45)], .017, m, 12, 0); ror([(x * 1.02, .2, 0), (x, .185, .45), (x, .2, .7), (x * .97, .26, .98)], .017, m, 12)
        lada(.44, .42, .028, (0, 0, .46), BRUN, .012)
        for z in (.62, .76, .9): lada(.37, .014, .055, (0, .195 + (z - .6) * .17, z), BRUN, .005, (-10, 0, 0))
        for y in (-.17, .17): ror([(-.19, y, .2), (.19, y, .2)], .01, m, 10, 0)
        for x in (-.19, .19): ror([(x, -.19, .15), (x, .19, .15)], .01, m, 10, 0)
def pall(pos, h=.62, r=.17):
    with plats(pos, R.uniform(0, 90)):
        cyl(r, .035, (0, 0, h - .035), BORD, seg=40, fas=.008)
        for a in (0, 90, 180, 270): c, s = math.cos(rad(a)), math.sin(rad(a)); ror([(c * r * .65, s * r * .65, h - .03), (c * r * 1.05, s * r * 1.05, 0)], .016, STOLPE, 12, 0)
        ror([(r * .87 * math.cos(t), r * .87 * math.sin(t), h * .33) for t in np.linspace(0, 2 * pi, 25)], .008, JARN, 8, 0)
def flingor(n, fn, mats, stl=.004):
    """Lösa spån, ett nät per färg"""
    for m in mats:
        vs = []; fs = []
        for i in range(n // len(mats)):
            x, y, z = fn(); a = R.uniform(0, 6.28); t = R.uniform(-.6, .6); s = stl * R.uniform(.4, 1.3); w = s * R.uniform(.3, .8); c, q = math.cos(a), math.sin(a); k = len(vs)
            for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1)): vs.append((x + c * u * s - q * v * w, y + q * u * s + c * v * w, z + abs(t) * s + t * u * s * .8))
            fs.append((k, k + 1, k + 2, k + 3))
        obj(vs, fs, m, False)
def hyvelspan(n, fn, mat):
    vs = []; fs = []
    for i in range(n):
        x, y, z = fn(); r = R.uniform(.008, .018); w = R.uniform(.008, .02); a = R.uniform(0, 6.28); c, q = math.cos(a), math.sin(a); k = len(vs); v0 = R.uniform(0, 6); L = R.uniform(4, 9)
        for j in range(13):
            t = v0 + L * j / 12; rr = r * (1 + j * .03); px = rr * math.cos(t) + j * .0012; pz = rr * math.sin(t) + r * 1.4
            for s in (-w / 2, w / 2): vs.append((x + c * px - q * s, y + q * px + c * s, z + pz))
        fs += [(k + 2 * j, k + 2 * j + 1, k + 2 * j + 3, k + 2 * j + 2) for j in range(12)]
    obj(vs, fs, mat)

# ---------- Verktyg (hänger på vägg: lokalt x höger, z upp, -y ut) ----------
def hammare(k=1, mat=None): ror([(0, -.02, 0), (0, -.02, -.28 * k)], lambda t: .010 + .004 * t, FURUZ, 12, 0); lada(.11 * k, .028, .03, (0, -.02, 0), STAL, .004)
def fogsvans(L=.5):
    obj([(0, -.012, .06), (L, -.012, .045), (L, -.012, .0), (0, -.012, -.05), (0, -.0105, .06), (L, -.0105, .045), (L, -.0105, 0), (0, -.0105, -.05)], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6)], STAL, False)
    ror([(-.01, -.012, .065), (-.07, -.012, .075), (-.115, -.012, .04), (-.12, -.012, -.02), (-.09, -.012, -.06), (-.03, -.012, -.055), (.01, -.012, -.05)], .014, BRUN, 10); lada(.05, .024, .12, (0, -.012, .005), BRUN, .008)
def bagsag(L=.55):
    ror([(0, -.03, -.0), (0, -.03, .28)], .011, FURUZ, 10, 0); ror([(L, -.03, 0), (L, -.03, .28)], .011, FURUZ, 10, 0); ror([(0, -.03, .16), (L, -.03, .16)], .010, FURU, 10, 0); ror([(0, -.03, .27), (L, -.03, .27)], .004, REP, 8, 0); lada(L, .002, .025, (L / 2, -.03, .01), STAL, 0)
def mejsel(L=.2, h=None): ror([(0, -.02, 0), (0, -.02, -.1)], lambda t: .013 - .003 * abs(t - .5), h or BRUNZ, 12, 0); lada(.012, .005, L, (0, -.02, -.1 - L / 2), STAL, .001)
def tving(L=.4): lada(.022, .008, L, (0, -.02, -L / 2), JARN, .002); lada(.1, .014, .022, (.045, -.02, -.012), JARN, .004); lada(.1, .014, .022, (.045, -.02, -L * .65), JARN, .004); ror([(.085, -.02, -L * .65 - .1), (.085, -.02, -L * .65 + .06)], .006, STAL, 10, 0); ror([(.085, -.02, -L * .65 - .19), (.085, -.02, -L * .65 - .09)], .014, FURUZ, 12, 0)
def vinkelhake(): lada(.02, .003, .35, (0, -.012, -.17), STAL, 0); lada(.2, .014, .03, (.09, -.012, 0), BRUN, .003)
def passare(): ror([(0, -.015, 0), (-.05, -.015, -.24)], .004, STAL, 8, 0); ror([(0, -.015, 0), (.05, -.015, -.24)], .004, STAL, 8, 0); cyl(.012, .014, (0, -.022, 0), STAL, (-90, 0, 0), 16)
def skiftnyckel(L=.22): lada(.02, .008, L, (0, -.012, -L / 2), STAL, .002); cyl(.024, .01, (0, -.007, 0), STAL, (90, 0, 0), 20, .002); cyl(.019, .01, (0, -.007, -L), STAL, (90, 0, 0), 20, .002)

# ---------- Svärd: origo vid parerstången, klingan nedåt (-z), framsidan mot -y ----------
def svard(nr, L=.72, kl=None):
    kl = kl or STAL; b = .021; vs = []; n = 24
    for i in range(n + 1):
        t = i / n; w = b * (1 - .25 * t) * (1 if t < .86 else max(.02, 1 - ((t - .86) / .14) ** 1.5)); z = -.015 - L * t
        vs += [(-w, 0, z), (0, -.0034, z), (w, 0, z), (0, .0034, z)]
    fs = [(4 * i + j, 4 * i + (j + 1) % 4, 4 * i + 4 + (j + 1) % 4, 4 * i + 4 + j) for i in range(n) for j in range(4)]; o = obj(vs, fs, kl, False); ratt(o); o.data.polygons.foreach_set('use_smooth', [False] * len(o.data.polygons))
    ror([(-.082, 0, .018), (-.072, 0, .006), (-.04, 0, -.002), (0, 0, 0), (.04, 0, -.002), (.072, 0, .006), (.082, 0, .018)], lambda t: .0065 + .003 * abs(2 * t - 1), MASS, 14)
    for s in (-1, 1): lagg(svarv([(0, -.012), (.009, -.007), (.012, 0), (.009, .007), (0, .012)], MASS, 20, 4), (s * .083, 0, .022))
    lagg(svarv([(0, 0), (.012, 0), (.0145, .03), (.0135, .06), (.0115, .1), (.0125, .112), (0, .112)], enkel('#3b0f10', .55), 24, 4), (0, 0, .012))
    ror([(.0148 * math.cos(a) * (1 - .1 * a / 60), .0148 * math.sin(a) * (1 - .1 * a / 60), .016 + .1 * a / 60) for a in np.linspace(0, 60, 240)], .0009, MASS, 6, 0)
    lagg(svarv([(0, 0), (.012, 0), (.02, .009), (.021, .02), (.014, .032), (.006, .037), (0, .038)], MASS, 28, 4), (0, 0, .122))
    # emaljskylt med siffra
    o = cyl(.041, .008, (0, -.006, 0), MASS, (90, 0, 0), 48, .002); o.scale = (1.0, .86, 1); o = cyl(.036, .002, (0, -.0135, 0), enkel('#e6dcc2', .3), (90, 0, 0), 48, .0005); o.scale = (1.0, .86, 1)
    q = bokstav(nr, .052 if len(nr) < 3 else .044, .0012, snitt('playfair-display', 700), enkel('#120d0a', .5)); lagg(q, (0, -.0158, 0), (90, 0, 0))
    if nr == 'VII' : q.scale = (.92, 1, 1)
def kladd(ren=None, start=-.3, farg='#5e0609'):
    """Stål med en klibbig röd hinna längst ner"""
    m = M('kladd'); c = m.co(); s = m.n('SeparateXYZ'); m.satt(s.inputs[0], c); n = m.brus(c, 30, 5, .6, .5); f = m.ramp(m.math('ADD', m.math('MULTIPLY', s.outputs[2], -1.0), m.math('MULTIPLY', n, .25)), (-start + .1, 0.0), (-start + .15, .92)); mx = m.n('MixShader'); m.satt(mx.inputs[0], f)
    m.satt(mx.inputs[1], m.p('#a5a5a2', .25, .95)); m.satt(mx.inputs[2], m.p(m.mix(n, lin(farg), lin('#260203')), .12, 0, normal=m.bump(n, .3, .002), **{'Coat Weight': .6})); return m.ut(mx.outputs[0])

# ---------- Punkterna ----------
HISS = (0, 1.98)
def hissen():
    hx, hy = HISS; b, d = 1.16, .9
    # plattformen uppe
    for i in range(6): lada(d, b / 6 - .004, .035, (hx - b / 2 + b / 6 * (i + .5), hy, TAK + .0), BJ, .003, (0, 0, 90))
    for y in (-.36, .36): lada(b + .02, .06, .05, (hx, hy + y, TAK - .045), JARN, .004)
    for x in (-.5, .5): lada(d, .06, .05, (hx + x, hy, TAK - .045), JARN, .004, (0, 0, 90))
    lada(1.15, .05, .012, (hx, hy, TAK - .03), JARN, .002, (0, 0, 36)); lada(1.15, .05, .012, (hx, hy, TAK - .03), JARN, .002, (0, 0, -36))
    for x in (-.5, .5):
        for y in (-.36, .36): cyl(.012, .012, (hx + x, hy + y, TAK - .08), STAL, seg=6, fas=.002)
    # styrstolpar med skenor
    for sx in (-1, 1):
        for sy in (-1, 1):
            lada(.085, .085, TAK, (hx + sx * .655, hy + sy * .5, TAK / 2), STOLPE, .008); lada(.012, .03, TAK, (hx + sx * .605, hy + sy * .5, TAK / 2), STAL, .002)
        lada(1.0, .035, .09, (hx + sx * .66, hy, .75), BJ, .005, (0, 0, 90)); lada(1.0, .035, .09, (hx + sx * .66, hy, 1.95), BJ, .005, (0, 0, 90))
    lada(1.35, .035, .09, (hx, hy + .52, 1.95), BJ, .005); lada(1.35, .035, .09, (hx, hy + .52, .75), BJ, .005)
    # där den landar: ram i golvet med gummiklotsar
    for y in (-.46, .46): lada(1.22, .05, .03, (hx, hy + y, .012), JARN, .004)
    for x in (-.59, .59): lada(.92, .05, .03, (hx + x, hy, .012), JARN, .004, (0, 0, 90))
    for x in (-.45, .45):
        for y in (-.32, .32): cyl(.05, .05, (hx + x, hy + y, 0), GUMMI, seg=24, fas=.01)
    for x in (-.52, .52):
        for i in range(5): stjarna(.0, (0, 0, -5), (0, 0, 0), GUMMI) if False else None
    # linor över trissor till motvikten
    vx, vy = .93, 2.56
    for y in (1.62, 2.34):
        trissa((.71, y, TAK - .26), .075, (90, 0, 0)); ror([(.55, y, TAK - .06), (.56, y, TAK - .19), (.71, y, TAK - .178), (.79, y, TAK - .27), (vx - .02, vy - .05 + (y - 2) * .05, 1.05)], .005, WIRE, 8, 0)
    for s in (-1, 1): lada(.03, .05, TAK, (vx + s * .13, vy + .05, TAK / 2), JARN, .004)
    for i in range(7): lada(.22, .13, .068, (vx, vy, .075 + i * .072), ROST if i % 3 else JARN, .008, (0, 0, R.uniform(-2, 2)))
    lada(.03, .03, .85, (vx, vy, .6), STAL, .004); ror([(vx + .035 * math.cos(a), vy, 1.03 + .035 * math.sin(a)) for a in np.linspace(0, 6.28, 20)], .008, JARN, 8, 0)
    lagg(bokstav('58 KG' if False else 'MOTVIKT', .042, .001, snitt('oswald', 700), VIT), (vx, vy - .067, .29), (90, 0, 0))
    # vinschen på väggen
    with plats((1.47, Y1 - .012, 1.12)):
        lada(.42, .05, .62, (0, -.03, 0), BRUNZ, .008)
        for z in (-.27, .27):
            for x in (-.17, .17): cyl(.013, .014, (x, -.055, z), JARN, (90, 0, 0), 6, .003)
        for x in (-.13, .09): lada(.02, .19, .3, (x, -.14, 0), JARN, .005)
        cyl(.055, .2, (-.12, -.15, 0), STAL, (0, 90, 0), 32, .004); ror([(-.11 + .19 * t / 60, -.15 + .06 * math.sin(t), .06 * math.cos(t)) for t in np.linspace(0, 60, 400)], .0045, WIRE, 6, 0)
        ror([(-.1, -.09, 0), (-.27, -.07, .42), (-.275, -.07, 1.38)], .0045, WIRE, 8, 0); trissa((-.27, -.055, .42), .03, (90, 0, 0))
        # kuggar
        for x, y, z, r, t in ((.115, -.15, 0, .105, 36), (.115, -.15, .148, .042, 14)):
            v = []; n = t * 4
            for i in range(n): a = 2 * pi * i / n; q = r if i % 4 < 2 else r * (1 - .14 * min(1, .1 / r)); v.append((q * math.cos(a), q * math.sin(a)))
            o = obj([(p, q, s) for s in (0, .018) for p, q in v], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], JARN, False); lagg(o, (x, y, z), (0, 90, 0))
        cyl(.014, .17, (.08, -.15, .148), STAL, (0, 90, 0), 20, .002)
        # vev
        with plats((.235, -.15, .148), rx=-35): lada(.018, .036, .3, (0, 0, -.13), JARN, .005); cyl(.024, .03, (-.015, 0, 0), JARN, (0, 90, 0), 24, .003); cyl(.008, .15, (0, 0, -.265), STAL, (0, 90, 0), 16); lagg(svarv([(0, 0), (.013, 0), (.019, .03), (.02, .06), (.015, .1), (.012, .11), (0, .112)], BRUN, 24, 4), (.022, 0, -.265), (0, 90, 0))
        lada(.012, .02, .12, (.115, -.24, .07), JARN, .003, (35, 0, 0))   # spärrhake
        # skylten
        px, ph = 1400, 760; im = papper(px, ph, (225, 214, 182), .7, 5); dr = ImageDraw.Draw(im); dr.rectangle((22, 22, px - 22, ph - 22), outline=(120, 30, 25), width=14); f = F('permanent-marker', 150)
        dr.text((80, 95), 'NED går den själv.', font=F('permanent-marker', 136), fill=(28, 25, 24)); dr.text((80, 300), 'UPP får du veva.', font=F('permanent-marker', 136), fill=(28, 25, 24)); dr.text((960, 540), '/S.R.', font=F('permanent-marker', 120), fill=(28, 25, 24))
        lada(.46, .014, .25, (.0, -.012, .5), BRUN, .004); kort(.44, .239, (0, -.0205, .5), tryck(im, 'skylt-vev', .55), (90, 0, 0), .001)
        for x in (-.205, .205): cyl(.006, .006, (x, -.021, .605), STAL, (90, 0, 0), 12, .001)

STALL = (X1 - .02, 1.0, 1.72)
def stallet():
    with plats(STALL, -90):
        filt = tyg('#4a1217', '#2b090c', 2500, .95, .9)
        lada(1.36, .03, .5, (0, -.02, -.02), MORK, .006); kort(1.28, .42, (0, -.0365, -.02), filt, (90, 0, 0), .001)
        for z in (-.265, .235): lada(1.44, .06, .05 if z < 0 else .075, (0, -.035, z), MORK, .012)
        for i, nr in enumerate(['I', 'II', 'III', 'IV', 'V', 'VI', 'VII']):
            x = -.54 + .18 * i
            for s in (-.022, .022): ror([(x + s, -.035, .0), (x + s, -.055, -.004), (x + s, -.068, -.002), (x + s, -.07, .004)], .0045, JARN, 10)
            lada(.085, .006, .056, (x, -.068, .237), MASS, .003); q = bokstav(nr, .044, .001, snitt('playfair-display', 700), enkel('#120d0a', .5)); lagg(q, (x, -.0718, .237), (90, 0, 0))
        nr = ['I', 'II', 'III', 'IV', 'V', None, 'VII']
        for i, q in enumerate(nr):
            if q:
                with plats((-.54 + .18 * i, -.078, .012), ry=R.uniform(-1.2, 1.2)): svard(q)
        with plats((-.54 + .18 * 5, -.078, .012), ry=1.0, namn='sexan-hanger'): svard('IV', kl=kladd())
        lapp('1911. Äkta. Vassa.\nFingrarna i styr. /S.R.', .34, .11, (-.38, -.052, .345), font='permanent-marker', stl=74)
    with plats((STALL[0], STALL[1], 0), -90):
        # lår med duk under stället
        lar(.95, .5, .5, (0.05, -.33, 0), BORD, 0, 'REKVISITA')
        duk = tyg('#7d7a70', '#5d5a52', 2200, .95, .2)
        def f(x, y): return .529 + .004 * math.sin(x * 23 + y * 9) + .003 * math.sin(y * 41 - x * 11) + .006 * noise.noise(Vector((x * 6, y * 6, 3)))
        vs = []; fs = []; n = 70; w, h = .44, .33
        for j in range(n + 1):
            for i in range(n + 1):
                x, y = (2 * i / n - 1) * w, (2 * j / n - 1) * h; z = f(x, y); yy = y
                if y < -.255: q = -.255 - y; z = z - q * .98; yy = -.262 - .006 * math.sin(x * 30)
                vs.append((x, yy, z))
        fs = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)]; o = obj(vs, fs, duk); lagg(o, (.06, -.33, 0), (0, 0, 2)); mod(o, 'SOLIDIFY', thickness=.0015)
        # sexan utdragen: ligger på duken, siffran uppåt. Sedan med klingan intryckt
        for namn, L in (('sexan-duk', .72), ('sexan-in', .24)):
            with plats((-.24, -.215, .555), rz=0, namn=namn):
                with plats((0, 0, 0), rz=50, rx=0):
                    with plats(rx=-90): svard('IV', L, kladd(start=-.12 if L > .5 else -.02))
        q = np.random.default_rng(4); xx = np.linspace(0, 1, 900)[None]; yy = np.linspace(-1, 1, 200)[:, None]; nn = np.array(Image.fromarray((q.random((24, 60)) * 255).astype(np.uint8)).resize((900, 200), Image.BICUBIC)) / 255.; n2 = np.array(Image.fromarray((q.random((60, 24)) * 255).astype(np.uint8)).resize((900, 200), Image.BICUBIC)) / 255.
        a = np.zeros((200, 900, 4)); a[..., :3] = [74, 8, 10]; a[..., 3] = 225 * ss(.42, .6, nn * .5 + n2 * .5 + .22 - .5 * np.abs(yy) ** 2 - .5 * (2 * xx - 1) ** 6 - .12 * xx) * (1 - ss(.35, .6, np.abs(yy))); im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA')
        with plats(namn='sexan-in'):
            k_ = kort(.36, .07, (.115, -.45, 0), dekal(im, 'kladd-duk', .3), (0, 0, -40), 0)
            me = k_.data; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=30, use_grid_fill=True); bm.to_mesh(me); bm.free(); T = Matrix.Rotation(rad(-40), 4, 'Z')
            for v in me.vertices: w_ = T @ v.co; v.co.z = f(w_.x + .055, w_.y - .12) + .0032

RODM = {}
def sagspanet():
    def spm(a, b):
        m = M('rspan'); c = m.co(); n = m.n('TexVoronoi', i={'Vector': c, 'Scale': 260}); q = m.brus(c, 9, 6, .6); k = m.mix(n.outputs[1], lin(a), lin(b), 'MIX'); k = m.mix(m.ramp(q, (.35, .35), (.65, 0.0)), k, lin('#3d0a08')); f = m.brus(c, 210, 3, .7)
        return m.ut(m.p(k, .95, normal=m.bump(m.math('ADD', f, m.math('MULTIPLY', n.outputs[0], .8)), .9, .004)))
    base = spm('#5c1411', '#85271e'); RODM['b'] = base; fl = [enkel('#7c2119', .95), enkel('#561310', .95), enkel('#95412f', .95)]
    # stor hög mot hörnet
    def hog(cx, cy, r, h, fro):
        def f(x, y):
            d = math.hypot((x - cx), (y - cy)) / r; n = noise.noise(Vector((x * 3.2, y * 3.2, fro))) * .16 + noise.noise(Vector((x * 11, y * 11, fro))) * .05 + noise.noise(Vector((x * 45, y * 45, fro))) * .016
            d = d * (1 + n * 1.3); return h * max(0, 1 - d) ** .9 * (1 + .3 * n) + (n * .05 if d < 1 else 0) - (.006 if d >= 1 else 0)
        g = 110; a = yta(cx - r * 1.25, min(X1 - .02, cx + r * 1.25), cy - r * 1.25, min(Y1 - .03, cy + r * 1.25), 0, base, g, g, f)
        def p():
            while True:
                a_ = R.uniform(0, 6.28); q = r * R.uniform(0, 1.2) ** .8; x, y = cx + q * math.cos(a_), cy + q * math.sin(a_)
                if x < X1 - .03 and y < Y1 - .04: return x, y, max(f(x, y), 0) + .002
        flingor(14000, p, fl, .0035)
    hog(2.45, 2.2, .62, .46, 1); hog(1.78, 2.38, .33, .2, 5)
    # säck och skyffel
    sm = tyg('#8a744f', '#5c4a30', 1500, .95, .2)
    def sf(x, y, z, a): n = noise.noise(Vector((x * 9, y * 9, z * 7))); k = 1 + .1 * n + .05 * math.sin(a * 3 + z * 9); return x * k, y * k * .8, z
    lagg(svarv([(0, 0), (.19, .01), (.215, .1), (.2, .3), (.17, .42), (.18, .47), (.165, .475), (.15, .42), (.14, .38), (0, .37)], sm, 72, 6, sf), (2.86, 1.93, 0), (0, 0, 60)); cyl(.13, .02, (2.86, 1.93, .37), base, seg=32); 
    with plats((2.2, 1.98, .24), rz=205, rx=-32):
        lagg(svarv([(0, 0), (.055, 0), (.075, .02), (.08, .2), (.078, .2), (.073, .022), (0, .004)], STAL, 32, 0), (0, .1, 0), (90, 0, 0)); ror([(0, .1, 0), (0, .28, .01)], .016, FURUZ, 12, 0)
    # den nyströdda fläcken
    CX, CY = 1.62, 1.42; globals()['FLACK'] = (CX, CY, 0)
    def fk(x, y): 
        a = math.atan2(y - CY, x - CX); return math.hypot((x - CX) / .5, (y - CY) / .38) * (1 + .22 * noise.noise(Vector((math.cos(a) * 1.4, math.sin(a) * 1.4, 2))) + .1 * noise.noise(Vector((x * 14, y * 14, 1))))
    def lager(x, y): d = fk(x, y); return .016 * ss(1.0, .72, d) * (1 + .7 * noise.noise(Vector((x * 26, y * 26, 5)))) + .003 * noise.noise(Vector((x * 90, y * 90, 8))) - (.006 if d > 1.0 else 0)
    with plats(namn='fran-stroet'):
        yta(CX - .72, CX + .72, CY - .58, CY + .58, 0, base, 190, 160, lambda x, y: float(lager(x, y)))
        def p():
            while True:
                x, y = R.gauss(CX, .3), R.gauss(CY, .23)
                if fk(x, y) < 1.5: return x, y, max(float(lager(x, y)), 0) + .002
        flingor(15000, p, fl, .0034)
    # samma fläck, sopad
    im = np.zeros((900, 1100, 4)); yy, xx = np.mgrid[0:900, 0:1100]; q = np.random.default_rng(3)
    def br(s): return np.array(Image.fromarray((q.random((900 // s + 2, 1100 // s + 2)) * 255).astype(np.uint8)).resize((1100, 900), Image.BICUBIC)) / 255.
    d = np.hypot((xx - 520) / 390, (yy - 460) / 270) + (br(220) - .5) * .55 + (br(70) - .5) * .18 + (br(16) - .5) * .06; a = ss(1.02, .87, d); kant = ss(.8, .97, d); im[..., 0] = 60 + br(30) * 16; im[..., 1] = 15 + br(30) * 7; im[..., 2] = 10 + br(40) * 5
    im[..., 3] = 255 * a * (.78 + .14 * kant) * (.86 + .14 * br(12))
    with plats(namn='fran-sopat'):
        kort(.86, .7, (CX, CY, .0022), dekal(Image.fromarray(np.clip(im, 0, 255).astype(np.uint8), 'RGBA'), 'golvflack', .55), (0, 0, 12), 0)
        def v(x, y): d = abs((x - CX - .52) * .9 + (y - CY) * .25 + .05 * math.sin(y * 9)); return .05 * max(0, 1 - d / .13) * max(0, 1 - (abs(y - CY) / .5) ** 3) * (1 + .6 * noise.noise(Vector((x * 18, y * 18, 5)))) + .004 * noise.noise(Vector((x * 70, y * 70, 8))) - .003
        yta(CX + .28, CX + .8, CY - .52, CY + .52, 0, base, 90, 160, v)
        def p2():
            x, y = R.uniform(CX - .6, CX + .5), R.gauss(CY, .3); return x, y, .003
        flingor(1500, p2, fl, .004)
        def p3(): y = R.uniform(CY - .5, CY + .5); x = CX + .52 - (y - CY) * .28 + R.gauss(0, .07); return x, y, max(v(x, y), 0) + .003
        flingor(4000, p3, fl, .0045)
        kvast((CX + .34, CY - .32, .0), 62)
    # strö lite överallt i närheten
    def p4():
        while True:
            x, y = R.gauss(2.0, .5), R.gauss(1.85, .45)
            if x < X1 - .05 and y < Y1 - .05: return x, y, .002
    flingor(2600, p4, fl, .004)
def kvast(pos, rz):
    """Handsopkvast"""
    with plats(pos, rz):
        lada(.26, .045, .026, (0, 0, .075), BRUN, .008); ror([(-.12, 0, .085), (-.22, 0, .12), (-.33, 0, .125)], lambda t: .013 + .004 * math.sin(t * 3), BRUN, 14)
        vs = []; fs = []
        for i in range(2600): x, y = R.uniform(-.122, .122), R.uniform(-.018, .018); k = len(vs); dx, dy = R.gauss(0, .006), R.gauss(0, .006); vs += [(x, y, .065), (x + .0011, y, .065), (x + dx + .0008, y + dy, .003), (x + dx, y + dy, .003)]; fs.append((k, k + 1, k + 2, k + 3))
        obj(vs, fs, enkel('#231a13', .7), False)

HYL = (-2.0, Y0 + .015)
def parmarna():
    with plats((HYL[0], HYL[1], 0), 180):
        # skåp nedtill
        lada(1.5, .56, .86, (0, -.28, .43), GRON, .006); lada(1.56, .6, .035, (0, -.29, .885), BORD, .006)
        for s in (-1, 1): lada(.68, .02, .74, (s * .36, -.57, .44), GRON, .008); lada(.52, .012, .56, (s * .36, -.583, .44), GRON, .006); cyl(.016, .025, (s * .06, -.58, .5), MASS, (90, 0, 0), 20, .004)
        # hylla
        for x in (-.74, .74): lada(.025, .29, 1.42, (x, -.145, 1.61), BRUNZ, .004)
        for z in (1.3, 1.74, 2.1): lada(1.47, .29, .024, (0, -.145, z), BRUN, .003)
        lada(1.47, .01, 1.42, (0, -.006, 1.61), BRUNZ, 0)
        # tipspärmarna, hyllplanet i ögonhöjd
        ryggf = [enkel('#23252b', .6), enkel('#26305a', .6), enkel('#5a1f20', .6), enkel('#2c4a38', .6)]
        for i in range(14):
            ar = 2003 + i; x = -.62 + i * .0745; h = .315; lut = 0 if i < 13 else 0
            im = papper(200, 760, (228, 219, 194), .8, ar); d = ImageDraw.Draw(im); t = Image.new('L', (560, 200), 0); td = ImageDraw.Draw(t); td.text((280, 96), str(ar), font=F('courier-prime', 190, 700), fill=255, anchor='mm', stroke_width=3); t = t.rotate(90, expand=True); im.paste((25, 22, 20), (0, 180), t); mitt(d, 100, 90, 'TIPS', F('courier-prime', 66, 700), (130, 30, 25)); d.line((14, 160, 186, 160), fill=(130, 30, 25), width=5)
            with plats((x, -.15 + R.uniform(-.006, .008), 1.312), namn='parm2011' if ar == 2011 else None):
                m = ryggf[[0, 0, 1, 0, 2, 0, 1, 1, 0, 3, 0, 2, 0, 1][i]]; lada(.068, .245, h, (0, 0, h / 2), m, .006); kort(.054, .205, (0, -.1232, .19), tryck(im, f'rygg{ar}', .7), (90, 0, 0), .0004); lagg(svarv([(.011, 0), (.014, 0), (.014, .003), (.011, .003), (.011, 0)], STAL, 24, 0), (0, -.1225, .05), (90, 0, 0)); cyl(.0105, .001, (0, -.1222, .05), GUMMI, (90, 0, 0), 20, 0)
        lada(.03, .1, .2, (.45, -.12, 1.41), ROST, .004); cylinderhatt((.6, -.15, 1.312), (0, 0, 20), .85)
        lapp('RIKSRADEN', .3, .032, (-.12, -.293, 1.3), font='courier-prime', stl=70, vikt=700, px=800)
        # övriga plan
        f = [ROD, BLA, GRON, VIT, GULD, TURK, LILA, SVM]; x = -.66
        while x < .62: r = R.uniform(.045, .07); h = r * R.uniform(1.7, 2.4); burk(r, h, (x + r, -.15 + R.uniform(-.03, .03), .922 if False else 1.752), R.choice(f), dropp=enkel(R.choice(['#9c1c1a', '#c9b98f', '#1e4a74', '#c08a24']), .4)); x += 2 * r + R.uniform(.008, .03)
        x = -.64
        while x < .6:
            r = R.uniform(.03, .05); (flaska if R.random() < .5 else glasburk)(r, r * R.uniform(3.4, 5) if False else R.uniform(.12, .2), (x + r, -.13, 2.112), *( (R.choice([BRUNG, GLASM]),) if False else (R.choice([KART, ROD, GULD, BLA]),))); x += 2 * r + .014
        # på skåpet
        with plats(namn='skapskiva'):
            for i in range(4): cyl(.045, .02, (.5 + .0 * i, -.2, .905 + i * .021), R.choice([JARN, MASS]), seg=30, fas=.003)
            glasburk(.045, .13, (.32, -.16, .904), JARN); glasburk(.05, .11, (.2, -.2, .904), FURU); lar(.3, .2, .12, (-.5, -.2, .903), FURU, 4, oppen=True); replov((-.5, -.2, 1.0), .07, 5); lada(.28, .2, .03, (-.12, -.2, .918), BRUN, .003, (0, 0, 14)); lada(.25, .18, .025, (-.11, -.2, .945), enkel('#31415c', .7), .003, (0, 0, -6))
        # 2011 uppslagen
        with plats((-.02, -.36, .905), 0, 'parm-oppen'):
            m = enkel('#23252b', .6)
            for s in (-1, 1): lada(.262, .33, .006, (s * .17, 0, .004), m, .002)
            lada(.075, .33, .006, (0, 0, .003), m, .002); lada(.03, .28, .005, (0, 0, .008), STAL, .002)
            def sida(namn, veckor, topp, fro):
                W, Hh = 1240, 1560; im = papper(W, Hh, (233, 226, 204), .5, fro); d = ImageDraw.Draw(im); d.text((90, 60), topp, font=F('courier-prime', 74, 700), fill=(60, 50, 45)); d.line((70, 175, W - 60, 175), fill=(150, 40, 35), width=6)
                for i, (v, n, tt, fn, stl) in enumerate(veckor):
                    y = 215 + i * 262; d.line((70, y + 230, W - 60, y + 230), fill=(140, 160, 185), width=4); d.text((78, y + 78), f'v {v}', font=F('courier-prime', 104, 700), fill=(60, 50, 45)); d.text((372, y + 150), n, font=F(fn, stl), fill=(24, 30, 72), anchor='ls'); d.text((W - 80, y + 212), tt, font=F(fn, int(stl * .55)), fill=(24, 30, 72), anchor='rs')
                return tryck(im, namn, .8)
            hs = [('Folke', 'dancing-script', 170), ('Harriet', 'homemade-apple', 118), ('Sixten', 'permanent-marker', 140), ('Bodil', 'patrick-hand', 165), ('Göran', 'caveat', 185)]
            ra = ['1 rätt, 0 kr', '0 rätt, 0 kr', '2 rätt, 0 kr', '1 rätt, 0 kr', '1 rätt, 0 kr']; rb = ['0 rätt, 0 kr', '1 rätt, 0 kr', '1 rätt, 0 kr', '2 rätt, 0 kr', '0 rätt, 0 kr']
            for s, t, r, v0, f_ in ((-1, '2011   v 36–40', ra, 36, 1), (1, '2011   v 46–50', rb, 46, 2)):
                for k in range(3): lada(.235, .3, .0012, (s * .142 + R.uniform(-.002, .002), R.uniform(-.002, .002), .0085 + k * .0014), enkel('#d9cfb4', .85), 0, (0, 0, R.uniform(-.6, .6)))
                kort(.238, .3, (s * .142, 0, .0145), sida(f'sida{v0}', [(v0 + i, n, r[i], fn, st) for i, (n, fn, st) in enumerate(hs)], t, f_ + 50), (0, 0, s * .3), .0005, .004)
            for y in (-.09, .09): ror([(.03 * math.cos(a), y, .012 + .026 * math.sin(a)) for a in np.linspace(-.2, pi + .2, 24)], .0022, STAL, 10, 0)
            # remsan som sitter kvar i ringarna
            rr = random.Random(11); vs = []; n = 60
            for i in range(n + 1): y = -.15 + .3 * i / n; w = .021 + .006 * math.sin(i * .5) + rr.uniform(-.0035, .0035); vs += [(-.004, y, .0285 + .001 * math.sin(i * .3)), (w * .6, y, .0265), (w + .006, y, .0195 + rr.uniform(-.001, .002))]
            fs = []
            for i in range(n): a = 3 * i; fs += [(a, a + 1, a + 4, a + 3), (a + 1, a + 2, a + 5, a + 4)]
            o = obj(vs, fs, enkel('#ece4cc', .85)); mod(o, 'SOLIDIFY', thickness=.0004)

STOL = (-2.3, 2.0)
TALET = ['Vänner. Vecka fyrtiotre, tvåtusenelva. Raden gick in. Trettioen miljoner och fyrahundra tusen. Vi satt runt min tårta och hittade på den tillsammans, alla fem, och en av er har vetat det i femton år.', 'Pärmen står i verkstaden, under era fötter. I morgon klockan nio kommer advokaten och hämtar den. Den som vill säga något till mig först vet var jag finns.', '[Paus. Titta inte på någon.]', 'Och nu: svärden.']
def talbild():
    W, Hh = 1600, 1200; im = papper(W, Hh, (222, 212, 186), .7, 77); d = ImageDraw.Draw(im); f = F('dancing-script', 80, 700); y = 38
    for a, st in enumerate(TALET):
        rad_ = ''; 
        def ut(r):
            nonlocal y; d.text((80, y), r, font=f, fill=(24, 26, 50)); y += 89
        for o in st.split():
            if d.textlength(rad_ + ' ' + o, font=f) > W - 150: ut(rad_); rad_ = o
            else: rad_ = (rad_ + ' ' + o).strip()
        ut(rad_); y += 8
    assert y < Hh + 8, y
    return im
def draperi(x0, x1, z0, z1, y, mat, veck, amp=.05, fro=0):
    nx = 420; nz = 40; vs = []; fs = []
    for j in range(nz + 1):
        t = j / nz; z = z0 + (z1 - z0) * t
        for i in range(nx + 1):
            u = i / nx; a = u * veck * 2 * pi + 1.5 * math.sin(u * 9 + fro) + .9 * math.sin(u * 23 + fro) + .5 * math.sin(t * 2.5 + u * 5); k = amp * (1 - .55 * t ** 3) * (.75 + .45 * math.sin(u * 17 + 2 * fro)); vs.append((x0 + (x1 - x0) * u + (.25 * k * math.sin(2 * a)), y + k * math.sin(a) + .02 * noise.noise(Vector((u * 7, t * 2.2, fro))) + .01 * noise.noise(Vector((u * 22, t * 5, fro))), z + .008 * math.sin(a) * (1 - t)))
    fs = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(nz) for i in range(nx)]; o = obj(vs, fs, mat); mod(o, 'SOLIDIFY', thickness=.003); return o
def draperiet():
    sam = tyg('#1f4a3c', '#0f2a22', 2200, .85, .9); y = 1.32; ror([(X0, y, 2.12), (-1.05, y, 2.1)], .016, BRUN, 14, 0)
    with plats(namn='draperi-for'): draperi(X0 + .06, -1.21, .1, 2.09, y, sam, 11, .045, 1)
    with plats(namn='draperi-undan'): draperi(X0 + .05, X0 + .42, .1, 2.09, y, sam, 11, .06, 2)
    for n, a, b in (('draperi-for', X0 + .1, -1.23), ('draperi-undan', X0 + .06, X0 + .42)):
        with plats(namn=n):
            for i in range(11): lagg(svarv([(.022, -.003), (.027, 0), (.022, .003), (.022, -.003)], MASS, 24, 0), (a + (b - a) * i / 10, y, 2.105), (0, 90, R.uniform(-15, 15)))
    sx, sy = STOL; rz = 34   # stolens framsida mot rummet
    stol((sx, sy, 0), rz)
    with plats((sx, sy, 0), rz):
        # filt över sitsen
        ft = M('filt'); c = ft.co(); w1 = ft.n('TexWave', i={'Vector': c, 'Scale': 3.4}, bands_direction='X').outputs[0]; w2 = ft.n('TexWave', i={'Vector': c, 'Scale': 3.4}, bands_direction='Y').outputs[0]; b_ = ft.mix(ft.ramp(w1, (.55, 0.0), (.62, .75)), lin('#7a2420'), lin('#1d1a22')); b_ = ft.mix(ft.ramp(w2, (.55, 0.0), (.62, .55)), b_, lin('#1d1a22')); b_ = ft.mix(ft.ramp(ft.math('MULTIPLY', w1, w2), (.86, 0.0), (.9, .8)), b_, lin('#c9a24a')); FILT = ft.ut(ft.p(b_, .95, normal=ft.bump(ft.brus(c, 260, 3), .5, .002), **{'Sheen Weight': .06}))
        vs = []; n = 80
        for j in range(n + 1):
            for i in range(n + 1):
                x, yy = (i / n - .5) * .62, (j / n - .5) * .82 - .12; q = .008 * noise.noise(Vector((x * 7, yy * 7, 1))) + .004 * math.sin(x * 30 + yy * 12); z = .482 + q; X, Y = x, yy
                dy = -.215 - yy; dx = abs(x) - .222
                if dy > 0: z -= dy * .97; Y = -.222 - .02 * math.sin(x * 26) * min(1, dy * 6)
                if dx > 0: z -= dx * .95; X = math.copysign(.23 + .012 * math.sin(yy * 25), x)
                vs.append((X, min(Y, .165), z))
        o = obj(vs, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], FILT); mod(o, 'SOLIDIFY', thickness=.006)
        frack()
        ti = talbild()
        with plats((.02, -.06, .496), 6, 'talet'):
            for k in range(3): kort(.292, .219, (R.uniform(-.004, .004), R.uniform(-.004, .004), .002 + k * .0012), enkel('#cfc4a4', .9), (0, 0, R.uniform(-3, 3)), .0005)
            kort(.292, .219, (0, 0, .0065), tryck(ti, 'talet', .85), (0, 0, 0), .0004, .003)
    # termos och mugg på en låda bredvid
    lar(.27, .24, .24, (-1.9, 1.69, 0), BORD, 14); tx, ty, tz = -1.95, 1.71, .258
    lagg(svarv([(0, 0), (.044, 0), (.046, .004), (.046, .2), (.04, .218), (.036, .222), (.036, .226), (0, .226)], mala('#2e5a4a', .2, '#9a9a94', .35), 48, 0), (tx, ty, tz)); lagg(svarv([(0, 0), (.037, 0), (.039, .004), (.038, .055), (.034, .062), (0, .062)], enkel('#c9bfa6', .35), 40, 0), (tx, ty, tz + .226)); lagg(svarv([(.0462, .02), (.0475, .022), (.0475, .032), (.0462, .034)], STAL, 48, 0), (tx, ty, tz))
    lagg(svarv([(0, 0), (.032, 0), (.036, .05), (.034, .05), (.030, .004), (0, .004)], enkel('#c9bfa6', .35), 40, 0), (tx + .13, ty - .06, tz)); cyl(.0325, .002, (tx + .13, ty - .06, tz + .026), enkel('#1a0f08', .1), seg=30, fas=0)
def frack():
    """Frackrock hängd över ryggstödet, framsidan bakåt, slagen synliga mot sitsen"""
    kl = tyg('#17161b', '#0b0b0e', 2600, .75, .5); sid = enkel('#0a0a0d', .22)
    # ryggstödet: x ±.19, y .185–.26, z .45–1.0. En tubformad jacka runt det
    n, mz = 72, 40; vs = []; fs = []
    for j in range(mz + 1):
        t = j / mz; z = .42 + .62 * t; by = .19 + max(0, z - .6) * .17
        w = (.225 + .02 * math.sin(t * 5)) * (1 if t < .8 else 1 - ((t - .8) / .2) ** 2 * .55) ; dj = .036 + .016 * (1 - t)
        if t > .97: w *= .75
        for i in range(n):
            a = 2 * pi * i / n; ca, sa = math.cos(a), math.sin(a); x = w * math.copysign(abs(ca) ** .8, ca); y = by + dj * math.copysign(abs(sa) ** .8, sa); q = .014 * noise.noise(Vector((x * 9, y * 9, z * 4))) + .006 * math.sin(x * 40 + z * 6) * (1 - t); vs.append((x + q * .5, y + q, z + .01 * math.sin(a * 2)))
    for j in range(mz): fs += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
    fs.append(tuple(mz * n + i for i in range(n))); obj(vs, fs, kl)
    # skört bakom stolen
    for s in (-1, 1):
        vs = []; m = 24
        for j in range(m + 1):
            t = j / m; z = .5 - .42 * t; w = .2 * (1 - .45 * t)
            for i in range(9): u = i / 8; vs.append((s * (.012 + w * u), .235 + .02 * math.sin(u * 5 + t * 2) + .03 * t, z + .02 * u))
        o = obj(vs, [(j * 9 + i, j * 9 + i + 1, j * 9 + i + 10, j * 9 + i + 9) for j in range(m) for i in range(8)], kl); mod(o, 'SOLIDIFY', thickness=.004)
        # ärm som hänger
        ror([(s * .13, .255, 1.0), (s * .19, .25, .965), (s * .232, .235, .86), (s * .245, .2, .68), (s * .238, .16, .5), (s * .225, .13, .38)], lambda t: .052 - .016 * t + .003 * math.sin(t * 34), kl, 20); ror([(s * .225, .131, .385), (s * .224, .129, .355)], .031, enkel('#d8d5cc', .7), 20, 0)
        # sidenslag
        f = lambda z: .19 + max(0, z - .6) * .17 - .067
        p = [(s * .055, f(1.0) + .02, 1.02), (s * .13, f(.93), .93), (s * .115, f(.88), .885), (s * .15, f(.86), .87), (s * .02, f(.6) - .004, .6), (s * .012, f(.75) - .002, .75)]
        o = obj(p + [(x, y + .004, z) for x, y, z in p], [tuple(range(6)), tuple(range(6, 12))], sid, False); mod(o, 'SOLIDIFY', thickness=.003, offset=0)

KULX, KULY0, KULY1 = X1 - .13, -.42, -2.0
def slott():
    W, Hh = 1500, 2100; q = np.random.default_rng(9)
    def br(s, w=W, h=Hh): return np.array(Image.fromarray((q.random((h // s + 2, w // s + 2)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)) / 255.
    y = np.linspace(0, 1, Hh)[:, None, None]; himm = np.array([44, 58, 110]) * (1 - y) + np.array([226, 150, 104]) * y; himm = np.where(y > .55, np.array([226, 150, 104]) * (1 - (y - .55) / .45) + np.array([240, 205, 140]) * (y - .55) / .45, np.array([44, 58, 110]) * (1 - y / .55) + np.array([214, 138, 110]) * y / .55); a = np.ones((Hh, W, 3)) * himm; a += ((br(120) + br(40) * .6 - .8) * 46)[..., None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); d.ellipse((1080, 200, 1300, 420), fill=(244, 232, 190)); d.ellipse((1035, 180, 1235, 390), fill=(70, 78, 124))
    for i in range(26): x, y_ = q.integers(40, 1460), q.integers(40, 620); r = q.integers(3, 8); d.polygon([(x, y_ - 2 * r), (x + r * .5, y_ - r * .5), (x + 2 * r, y_), (x + r * .5, y_ + r * .5), (x, y_ + 2 * r), (x - r * .5, y_ + r * .5), (x - 2 * r, y_), (x - r * .5, y_ - r * .5)], fill=(248, 232, 180))
    for k, (f, by, am) in enumerate((((92, 96, 130), 1330, 90), ((70, 84, 96), 1480, 70))): d.polygon([(0, Hh)] + [(x, by + am * math.sin(x * .006 + k * 2) + am * .5 * math.sin(x * .017 + k)) for x in range(0, W + 20, 20)] + [(W, Hh)], fill=f)
    ljus_, morkm, tak_, gul = (206, 188, 160), (150, 132, 122), (132, 44, 46), (250, 214, 120)
    def torn(x, w, y0, y1, tk=1.6):
        d.rectangle((x, y0, x + w, y1), fill=ljus_, outline=(66, 52, 52), width=5); d.rectangle((x + w * .66, y0, x + w, y1), fill=morkm); d.rectangle((x - w * .1, y0 - 26, x + w * 1.1, y0 + 14), fill=ljus_, outline=(66, 52, 52), width=5); d.polygon([(x - w * .16, y0 - 26), (x + w / 2, y0 - 26 - w * tk), (x + w * 1.16, y0 - 26)], fill=tak_, outline=(60, 24, 28)); d.polygon([(x + w / 2, y0 - 26 - w * tk), (x + w * 1.16, y0 - 26), (x + w * .7, y0 - 26)], fill=(96, 30, 36)); t = y0 - 26 - w * tk; d.line((x + w / 2, t, x + w / 2, t - 70), fill=(60, 40, 40), width=5); d.polygon([(x + w / 2, t - 70), (x + w / 2 + 62, t - 52), (x + w / 2, t - 34)], fill=(226, 176, 60))
        for yy in range(int(y0 + 60), int(y1 - 80), 190): d.rounded_rectangle((x + w * .32, yy, x + w * .56, yy + 86), 22, fill=gul, outline=(66, 52, 52), width=4)
    torn(600, 300, 640, 1500, 1.5); torn(300, 190, 860, 1560, 1.7); torn(1010, 200, 800, 1560, 1.6)
    d.rectangle((210, 1180, 1300, 1640), fill=(192, 172, 146), outline=(66, 52, 52), width=5)
    for x in range(210, 1300, 104): d.rectangle((x, 1130, x + 60, 1190), fill=(192, 172, 146), outline=(66, 52, 52), width=4)
    torn(120, 210, 1080, 1700, 1.4); torn(1190, 220, 1060, 1700, 1.4)
    d.pieslice((610, 1330, 890, 1650), 180, 360, fill=(58, 38, 34)); d.rectangle((610, 1488, 890, 1640), fill=(58, 38, 34))
    for x in range(640, 890, 42): d.line((x, 1350, x, 1640), fill=(120, 92, 66), width=8)
    for yy in range(1200, 1640, 44):
        for x in range(230, 1290, 90):
            if q.random() < .4 and not 600 < x < 860: d.line((x + (yy // 44 % 2) * 40, yy, x + 60 + (yy // 44 % 2) * 40, yy), fill=(158, 138, 118), width=4)
    d.polygon([(610, 1640), (890, 1640), (1130, Hh), (380, Hh)], fill=(196, 164, 116)); d.polygon([(0, 1650), (610, 1640), (380, Hh), (0, Hh)], fill=(62, 84, 58)); d.polygon([(W, 1650), (890, 1640), (1130, Hh), (W, Hh)], fill=(54, 76, 54))
    for i in range(34): x = int(q.choice([q.integers(0, 520), q.integers(980, 1500)])); y_ = int(q.integers(1660, 2100)); r = int(q.integers(40, 95)); d.ellipse((x - r, y_ - r, x + r, y_ + r * .7), fill=tuple(int(v) for v in np.array([46, 72, 48]) + q.integers(-12, 26)))
    a = np.array(im.filter(ImageFilter.GaussianBlur(1.6))).astype(float); a = a * (.86 + .24 * br(14)[..., None]) + ((br(60) - .5) * 24)[..., None]; fl = br(26) * .5 + br(90) * .5; a = np.where((fl > .79)[..., None], a * .55 + np.array([170, 150, 116]) * .45, a); return Image.fromarray(np.clip(a * .92, 0, 255).astype(np.uint8))
def kulisserna():
    H_ = 2.24; w = KULY0 - KULY1
    def flat(mat, w, h):   # lokalt: hängd i x=0, fri kant x=w, framsidan -y
        kort(w, h, (w / 2, -.012, h / 2 + .03), mat, (90, 0, 0), .002)
        for x in (.03, w / 2, w - .03): lada(.055, .024, h, (x, .004, h / 2 + .03), FURUZ, .003)
        for z in (.06, h * .5, h): lada(w, .024, .055, (w / 2, .004, z), FURU, .003)
    sl = tryck(slott(), 'slott', .8)
    # lokal x ska peka från fri kant till gångjärn sett från rummet: höger på bilden = -Y. Gångjärnet sitter till höger.
    def kul(vinkel, namn):
        with plats((KULX, KULY1, 0), vinkel, namn):
            with plats((-w, 0, 0)): flat(sl, w, H_)
            for z in (.35, 1.2, 1.95): cyl(.014, .1, (0, .02, z), JARN, seg=16, fas=.002)
            lada(.012, .05, .03, (-w + .03, 0, .014), JARN, .002)
    kul(-90, 'kuliss-stangd'); kul(-90 + 86, 'kuliss-oppen') if False else kul(-4, 'kuliss-oppen')
    lada(.09, .09, 2.3, (KULX + .03, KULY1 - .05, 1.15), STOLPE, .006)
    # repor i golvet: kvartscirkel kring gångjärnet
    P = 1700; ext = 1.72; im = np.zeros((P, P, 4)); q = np.random.default_rng(5); yy, xx = np.mgrid[0:P, 0:P]; rx, ry = (P - xx) / P * ext, (P - yy) / P * ext; r = np.hypot(rx, ry); th = np.arctan2(ry, rx)   # hörnet nere till höger = gångjärnet
    al = np.zeros((P, P)); jit = np.interp(th, np.linspace(0, pi / 2, 60), q.normal(0, .002, 60))
    for r0, br_, st, n in ((w - .035, .013, 1, 34), (w - .1, .024, .75, 22), (w * .52, .012, .6, 11)):
        for i in range(n):
            c = r0 + q.normal(0, br_); b = q.uniform(.001, .0032); m0 = q.uniform(0, 1.5); le = q.uniform(.12, .75) if i > 2 else 2; a0, a1 = m0 - le / 2, m0 + le / 2; s = st * q.uniform(.5, 1); vag = np.interp(th, np.linspace(0, pi / 2, 90), q.uniform(.25, 1, 90)); mask = np.exp(-((r - c - jit) / (b * (.6 + .6 * vag))) ** 2) * s * vag * ss(a0, a0 + .08, th) * (1 - ss(a1 - .08, a1, th)); al = np.maximum(al, mask)
    al *= .8 + .3 * np.array(Image.fromarray((q.random((P // 7 + 1, P // 7 + 1)) * 255).astype(np.uint8)).resize((P, P), Image.BICUBIC)) / 255.; im[..., :3] = [222, 188, 142]; im[..., 3] = np.clip(al, 0, 1) * 255
    # bildens höger = +X, bildens ned = -Y
    kort(ext, ext, (KULX - ext / 2, KULY1 + ext / 2, .003), dekal(Image.fromarray(im.astype(np.uint8), 'RGBA'), 'repor', 1), (0, 0, 0), 0)
    # fler kulisser i hörnet
    for i, (f, dx) in enumerate(((mala('#4c6b86', .3), .0), (mala('#7c5a34', .3), .07), (mala('#39543c', .3), .14))):
        with plats((X1 - .1 - dx * 1.4, -2.08, 0), -90, rx=0): lada(.5, .025, 2.1 - i * .22, (.29, 0, 1.06 - i * .11), f, .003, (0, 0, 0))
    lucka()
def fargform(typ, s, mat, dj=.002):
    """Kortfärg som platt figur i xy, höjd ungefär s"""
    v = []
    if typ == 'ruter': v = [(0, .52), (.38, 0), (0, -.52), (-.38, 0)]
    elif typ in ('hjarter', 'spader'):
        for t in np.linspace(0, 2 * pi, 60, endpoint=False): x = 16 * math.sin(t) ** 3; y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t); v.append((x / 34, (y + 2) / 31))
        if typ == 'spader': v = [(x, -y + .08) for x, y in v][::-1]
    delar = [v] if v else [[(cx + .235 * math.cos(t), cy + .235 * math.sin(t)) for t in np.linspace(0, 2 * pi, 30, endpoint=False)] for cx, cy in ((0, .27), (-.25, -.08), (.25, -.08), (0, 0))]
    if typ in ('spader', 'klover'): delar.append([(-.16, -.52), (.16, -.52), (.04, -.1), (-.04, -.1)])
    for p in delar:
        n = len(p); obj([(x * s, y * s, dj) for x, y in p] + [(x * s, y * s, 0) for x, y in p], [tuple(range(n)), ] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], mat, False)
LUCKA_Y = -1.17
def lucka():
    """Luckan i panelen med kortlåset, och gången bakom"""
    yc = LUCKA_Y; b, h = .84, 1.84
    for namn, v in (('lucka-stangd', 0), ('lucka-oppen', -96)):
        with plats((X1, yc - b / 2, 0), v, namn):     # gångjärn vid -y-kanten
            n = 6
            for i in range(n): lada(.022, b / n - .003, h, (0, b / n * (i + .5), h / 2 + .01), PANEL, .003)
            with plats((-.012, b / 2, 1.22), -90):
                lada(.62, .016, .2, (0, -.008, 0), MASS, .006); lada(.58, .004, .16, (0, -.017, 0), massing('#8f6526', .4, .7), .003)
                for i in range(4):
                    x = -.216 + .144 * i; lagg(svarv([(0, 0), (.06, 0), (.062, .004), (.058, .012), (.05, .014), (0, .014)], massing('#c79a4a', .25, .3), 64, 0), (x, -.018, 0), (90, 0, 0)); lagg(svarv([(0, 0), (.047, 0), (.047, .002), (0, .002)], enkel('#e6dcc2', .35), 48, 0), (x, -.032, 0), (90, 0, 0))
                    for a in range(24): t = a / 24 * 2 * pi; lada(.004, .009, .007, (x + .0605 * math.cos(t), -.026, .0605 * math.sin(t)), MASS, .001, (0, -math.degrees(t), 0))
                    with plats((x, -.0342, 0), rx=90): fargform('klover', .058, enkel('#15110f', .5), .001)
                    stjarna(.012, (x, -.0165, .087), (90, 180, 0), SVART, 3, .002, .5)
                for x in (-.3, .3):
                    for z in (-.088, .088): cyl(.006, .004, (x, -.016, z), STAL, (90, 0, 0), 12, .001)
    for y in (-.605, -.705, -1.638, -1.738): lada(.02, .097, 1.91, (X1 - .012, y, .955), PANEL, .003)
    lada(.02, .84, .06, (X1 - .012, yc, 1.88), PANEL, .003)
    # gången: åtta meter korridor och trappa
    x0 = X1 + .02; gb = tra('#3a2c1f', '#75593d', 3.0, 'x', .75, .55, .5); bv = .92
    for s in (-1, 1):
        z = 0
        while z < 3.4:
            d_ = R.uniform(.15, .19); x = x0
            while x < 9: L = R.uniform(1.6, 2.6); lada(L - .004, .022, d_ - .004, (x + L / 2, yc + s * (bv / 2 + .011) + R.uniform(-.003, .003), z + d_ / 2), gb, .003); x += L
            z += d_
        for x in (x0 + 1.9, x0 + 3.4): lada(.07, .06, 2.1, (x, yc + s * (bv / 2 - .025), 1.05), STOLPE, .006)
    for x in np.arange(x0 + .1, 5.4, .2): lada(.194, bv, .03, (x, yc, -.015 + R.uniform(-.002, .002)), GOLV, .003)
    trx = x0 + 2.2
    for i in range(11):
        z = .185 * (i + 1); x = trx + .27 * i; lada(.31, bv, .035, (x + .13, yc, z - .017), GOLV, .004); lada(.02, bv, .16, (x + .015, yc, z - .11), BJ, .002)
    for i in range(24): x = x0 + .2 * i; zt = 2.12 + max(0, x - trx + .3) * .685; lada(.21, bv + .05, .03, (x + .1, yc, zt), gb, .003, (0, -34 if x > trx - .3 else 0, 0))
    for x in (x0 + 1.9, x0 + 3.4): zt = 2.06 + max(0, x - trx + .3) * .685; lada(.07, bv, .08, (x, yc, zt), STOLPE, .006)
    lada(.02, 2, 5, (trx + 3.1, yc, 2.5), enkel('#0a0807', 1), 0); lada(8, .02, 6, (x0 + 4, yc - .6, 2), enkel('#020202', 1), 0); lada(8, .02, 6, (x0 + 4, yc + .6, 2), enkel('#020202', 1), 0); lada(8, 2, .02, (x0 + 4, yc, 4.6), enkel('#020202', 1), 0)
    ror([(trx + .1, yc - .4, 1.0), (trx + 2.8, yc - .4, 2.86)], .02, BRUN, 14, 0)
    # texten på väggen precis innanför, vänster vägg sedd från verkstaden
    W, Hh = 2000, 1400; im = Image.new('RGBA', (W, Hh), (232, 222, 196, 0)); d = ImageDraw.Draw(im); y = 40
    for t in ('Lösenordet är', 'simsalabim.', 'Abrakadabra är', 'för amatörer.'): f = F('dancing-script', 270, 700); d.text((60, y), t, font=f, fill=(240, 231, 206, 255), stroke_width=3, stroke_fill=(240, 231, 206, 255)); y += 236
    d.text((W - 260, Hh - 130), 'F.M. 1988', font=F('dancing-script', 230, 700), fill=(240, 231, 206, 255), anchor='rm', stroke_width=3, stroke_fill=(240, 231, 206, 255))
    a = np.array(im).astype(float); q = np.random.default_rng(8); n_ = np.array(Image.fromarray((q.random((Hh // 5, W // 5)) * 255).astype(np.uint8)).resize((W, Hh), Image.BICUBIC)) / 255.; a[..., 3] *= np.clip(.62 + n_ * .55, 0, 1)
    kort(1.72, 1.204, (x0 + .98, yc + bv / 2 - .006, 1.34), dekal(Image.fromarray(a.astype(np.uint8), 'RGBA'), 'gangtext', .8), (90, 0, 0), 0)
    ljus('AREA', (trx + 1.2, yc, 2.6), (trx + .6, yc, .3), 5, '#ffe2b8', .3, syns=False)

def telefonen():
    with plats((X0 + .012, .35, 1.42), 90):
        lada(.3, .03, .52, (0, -.015, -.03), BRUNZ, .01); lada(.2, .1, .26, (0, -.08, -.03), MORK, .012)
        for s in (-1, 1): lagg(svarv([(0, 0), (.035, .004), (.045, .018), (.046, .022), (0, .012)], MASS, 32, 4), (s * .052, -.05, .16), (90, 0, 0)); cyl(.006, .035, (s * .052, -.03, .16), STAL, (90, 0, 0), 12)
        # klyka
        for s in (-1, 1): ror([(s * .035, -.13, .04), (s * .04, -.165, .035), (s * .045, -.185, .05), (s * .045, -.19, .075)], .006, MASS, 12)
        lada(.12, .03, .03, (0, -.135, .035), MASS, .006)
        # luren, på sned: hänger i ena klykan
        with plats((-.012, -.178, .062), ry=31):
            ror([(-.095, 0, .012), (-.05, 0, .026), (.05, 0, .026), (.095, 0, .012)], .0125, BAKELIT, 18)
            for s in (-1, 1): lagg(svarv([(0, 0), (.024, 0), (.031, .008), (.032, .02), (.018, .036), (0, .04)], BAKELIT, 32, 4), (s * .1, 0, -.024), (0, s * 8, 0))
        ror([(-.088, -.178, -.0), (-.1, -.16, -.12), (-.05, -.13, -.27), (.06, -.1, -.33), (.125, -.06, -.26), (.12, -.045, -.17)], .0045, tyg('#3a2a20', '#1d140e', 3000), 10)
        # ringknapp och skylt
        cyl(.022, .012, (0, -.13, -.055), MASS, (90, 0, 0), 32, .003); cyl(.012, .01, (0, -.14, -.055), PORSL, (90, 0, 0), 24, .003)
        lapp('FOAJÉN', .075, .02, (0, -.1312, -.1), font='oswald', stl=170, vikt=700); lapp('VERKSTADEN', .2, .042, (0, -.032, -.235), font='oswald', stl=125, vikt=700, farg=(235, 225, 200), bg=(22, 30, 60))
        lada(.24, .02, .016, (0, -.04, .222), MORK, .004)
        ror([(.0, -.01, .23), (0, -.01, .87)], .006, GUMMI, 10, 0)
        lapp('Ring kort.\nTala högt.\nJag har\nhörselkåpor.\n/S.R.', .15, .185, (.27, -.004, .02), (90, -3, 0), stl=120, bg=(236, 220, 150)); cyl(.005, .004, (.27, -.005, .1), ROD, (90, 0, 0), 12, .001)

DORR = (X0, -.95)
def dorren():
    with plats((X0 + .02, DORR[1], 0), 90):
        b, h = .9, 1.94
        lada(b + .3, .05, .13, (0, -.02, h + .07), STOLPE, .008)
        for s in (-1, 1): lada(.12, .06, h + .02, (s * (b / 2 + .065), -.02, h / 2), STOLPE, .008)
        for i in range(6): lada(b / 6 - .003, .04, h - .02, (-b / 2 + b / 6 * (i + .5), -.012, h / 2 + .012), mala('#3d5a56', .5, '#6a4e36', .5, .1) if i == 0 else bpy.data.objects[-1].active_material if False else DMAT, .004)
        for z in (.3, 1.62): lada(b - .1, .012, .055, (-.03, -.038, z), SVART, .003); [cyl(.011, .008, (x, -.043, z), SVART, (90, 0, 0), 14, .003) for x in (-.4, -.25, -.1, .05, .2, .35)]; cyl(.016, .09, (-b / 2, -.045, z - .045), SVART, seg=16, fas=.002)
        # låskista, nyckelhål, handtag på högersidan
        lada(.17, .035, .24, (.34, -.052, .98), SVART, .006); lagg(svarv([(0, 0), (.024, 0), (.024, .003), (0, .003)], MASS, 32, 0), (.335, -.0695, .92), (90, 0, 0), (1, 1.5, 1)); cyl(.0085, .002, (.335, -.0722, .93), GUMMI, (90, 0, 0), 20, 0); lada(.008, .002, .03, (.335, -.0732, .912), GUMMI, 0)
        for x in (.27, .41):
            for z in (.88, 1.08): cyl(.007, .004, (x, -.069, z), STAL, (90, 0, 0), 12, .001)
        ror([(.375, -.05, 1.04), (.375, -.11, 1.04), (.36, -.115, 1.04), (.27, -.115, 1.03), (.255, -.108, 1.028)], .009, MASS, 14); lagg(svarv([(0, 0), (.026, 0), (.022, .006), (0, .008)], MASS, 32, 0), (.375, -.069, 1.04), (90, 0, 0))
        lada(b, .12, .03, (0, -.04, .015), BORD, .006)
        lapp('Trappan upp:\nhuka dig. /S.R.', .3, .13, (0, -.036, 1.42), stl=100, bg=(214, 200, 164))
        ror([(-.28, -.04, 1.78), (-.28, -.075, 1.77), (-.28, -.085, 1.8)], .006, MASS, 10)

BANK = (.45, Y0)
def banken():
    with plats((BANK[0], BANK[1] + .02, 0), 180):
        # bänken
        for i in range(4): lada(2.0, .162, .075, (0, -.09 - i * .166, .855), BORD, .005)
        lada(2.0, .02, .12, (0, -.665, .83), BORD, .004)
        for x in (-.88, .88):
            for y in (-.08, -.6): lada(.09, .09, .82, (x, y, .41), STOLPE, .006)
        lada(1.9, .55, .03, (0, -.34, .2), BORD, .004)
        # verktygstavla
        lada(2.0, .016, .92, (0, -.01, 1.5), mala('#5d6d62', .25, r=.7), .003)
        def h(x, z, fn, *a, ry=0, **k):
            with plats((x, -.018, z), ry=ry): fn(*a, **k)
            cyl(.003, .03, (x, -.018, z + .01), STAL, (90, 0, 0), 8, .0005)
        h(-.86, 1.82, fogsvans, .48); h(-.86, 1.63, fogsvans, .4, ry=3); h(-.05, 1.6, bagsag, .5)
        for i in range(6): h(-.9 + i * .06, 1.47, mejsel, .1 + i * .015, h=[BRUNZ, ROD, FURUZ, GULD, BRUNZ, BLA][i])
        for i, k in enumerate((1, .8, 1.15)): h(.6 + i * .13, 1.86, hammare, k)
        for i in range(3): h(.53 + i * .16, 1.48, tving, .32 + i * .05)
        h(-.42, 1.47, vinkelhake); h(-.1, 1.5, passare)
        for i in range(5): h(.12 + i * .055, 1.5, skiftnyckel, .13 + i * .02)
        h(.93, 1.86, passare)
        # skruvstycke
        with plats((.8, -.7, .89)): lada(.13, .2, .04, (0, .08, .02), JARN, .008); lada(.12, .05, .09, (0, .03, .08), JARN, .008); lada(.12, .04, .09, (0, -.06, .08), JARN, .008); cyl(.012, .2, (0, -.05, .05), STAL, (90, 0, 0), 16); ror([(-.09, -.24, .05), (.09, -.24, .05)], .006, STAL, 10, 0)
        duvslag()
        # hyvel, stämjärn, tumstock, burk med pennor, mugg
        with plats((.45, -.5, .893), 158):
            lada(.27, .062, .05, (0, 0, .028), BRUN, .006); lada(.05, .05, .1, (-.02, 0, .08), STAL, .002, (0, -40, 0)); ror([(-.1, 0, .05), (-.115, 0, .1), (-.09, 0, .13)], .013, BRUN, 12); cyl(.018, .035, (.09, 0, .05), BRUN, seg=20, fas=.008)
        with plats((-.62, -.55, .893), 24, rx=0):
            lada(.022, .005, .14, (0, 0, .006), STAL, .001, (0, 90, 0)); ror([(-.07, 0, .012), (-.19, 0, .013)], lambda t: .013 + .003 * math.sin(3 * t), FURU, 14, 0)
        for i in range(4): lada(.24, .016, .004, (-.42 + .0 * i, -.62, .896 + i * .0), enkel('#d9b63e', .5), .001, (0, 0, -14)) if i == 0 else None
        glasburk(.04, .11, (.62, -.16, .893), JARN); glasburk(.045, .1, (.72, -.14, .893), MASS); lagg(svarv([(0, 0), (.036, 0), (.038, .09), (.036, .09), (.033, .004), (0, .004)], enkel('#a33528', .3), 40, 0), (-.8, -.35, .893)); ror([(-.764, -.35, .965), (-.738, -.35, .955), (-.742, -.35, .92), (-.766, -.35, .912)], .005, enkel('#a33528', .3), 10)
        lagg(svarv([(0, 0), (.04, 0), (.04, .1), (.038, .1), (.036, .004), (0, .004)], STAL, 32, 0), (-.68, -.14, .893))
        for i in range(8): a = R.uniform(0, 6.28); ror([(-.68, -.14, .9), (-.68 + .03 * math.cos(a), -.14 + .03 * math.sin(a), 1.07 + R.uniform(-.02, .02))], .0037, R.choice([ROD, GULD, BLA, FURUZ, SVM]), 6, 0)
        lagg(svarv([(0, 0), (.05, 0), (.06, .05), (.055, .1), (.05, .1), (.054, .05), (.045, .004), (0, .004)], JARN, 32, 4), (.93, -.3, .893)); ror([(.93, -.3, .9), (.97, -.27, 1.08)], .006, FURUZ, 8, 0)
        # under bänken
        lar(.45, .4, .26, (-.6, -.34, .215), BORD, 3, 'SPIK'); koffert(.6, .38, .3, (.05, -.32, .215), BLA, 0); lar(.4, .36, .22, (.62, -.34, .215), FURU, -4, oppen=True)
        for i in range(7): lada(R.uniform(.3, .7), .06, .022, (.62 + R.uniform(-.05, .05), -.34 + R.uniform(-.12, .12), .36 + i * .016), FURU, .003, (R.uniform(-9, 9), R.uniform(-24, 6), R.uniform(-30, 30)))
        lagg(svarv([(0, 0), (.12, 0), (.15, .24), (.155, .245), (.146, .24), (.118, .008), (0, .008)], STAL, 48, 0), (-.72, -.55, 0)); 
        # arkitektlampa
        L = [(-.55, -.06, .9), (-.62, -.08, 1.32), (-.36, -.3, 1.5)]
        cyl(.045, .03, (L[0][0], L[0][1], .893), SVART, seg=32); ror([L[0], L[1]], .007, STAL, 10, 0); ror([(L[0][0] + .02, L[0][1], .9), (L[1][0] + .02, L[1][1], L[1][2])], .004, STAL, 10, 0); ror([L[1], L[2]], .007, STAL, 10, 0); cyl(.014, .05, (L[1][0], L[1][1] + .025, L[1][2]), SVART, (90, 0, 0), 16)
        with plats(L[2], rz=0, rx=22, ry=-38):
            lagg(svarv([(.02, .06), (.03, .055), (.045, .02), (.085, -.05), (.083, -.05), (.043, .018), (.028, .05), (.02, .055)], mala('#1f5b57', .1, '#999', .3, .2) if False else enkel('#1c5a52', .3), 48, 4)); cyl(.022, .04, (0, 0, .055), SVART, seg=24); lagg(svarv([(0, -.045), (.02, -.035), (.026, -.015), (.02, .01), (0, .02)], glod('#ffd9a0', 26), 24, 4))
    hyvelspan(70, lambda: (BANK[0] + R.gauss(0, .45), Y0 + .85 + R.gauss(0, .17), 0), enkel('#d3ab72', .7)); hyvelspan(34, lambda: (BANK[0] - R.uniform(-.55, .5), Y0 + .02 + R.uniform(.4, .64), .893), enkel('#d8b27c', .7))
    flingor(5000, lambda: (BANK[0] + R.gauss(0, .55), Y0 + .85 + R.gauss(0, .25), .002), [enkel('#c9a36c', .9), enkel('#a9824e', .9)], .004)
def duvslag():
    with plats((-.04, -.33, .893), -14, k=1.0):
        b, d, h = .4, .26, .27; f = FURU
        lada(b + .06, d + .1, .016, (0, -.02, .008), f, .002)
        # fram med tre hål, byggd av gavel med hål
        P = 48
        def skiva(w, hh, hal, tj, top=0):
            """platta med runda hål via boolean"""
            o = obj([(-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, 0, hh), (0, 0, hh + top), (-w / 2, 0, hh)] + [(-w / 2, tj, 0), (w / 2, tj, 0), (w / 2, tj, hh), (0, tj, hh + top), (-w / 2, tj, hh)], [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5), (0, 5, 6, 1), (1, 6, 7, 2), (2, 7, 8, 3), (3, 8, 9, 4), (4, 9, 5, 0)], f, False); ratt(o); o.data.polygons.foreach_set('use_smooth', [False] * 7)
            for x, z, r in hal:
                c = cyl(r, .1, (x, .05, z), f, (90, 0, 0), P, 0); c.hide_render = True; c.hide_viewport = True; m = mod(o, 'BOOLEAN', object=c, operation='DIFFERENCE', solver='EXACT')
            return o
        skiva(b, h - .016, [(-.12, .13, .034), (0, .13, .034), (.12, .13, .034)], .012, .1); [o for o in [bpy.context.collection.objects[-1]]]
        for o in list(bpy.data.objects)[-8:]: pass
        lada(b, .012, h - .016, (0, d - .03, (h) / 2), f, .001) ; lada(d - .04, .012, h - .02, (-b / 2 + .006, d / 2 - .015, h / 2), f, .001, (0, 0, 90))
        # höger sida saknar bräda: reglar syns
        for y in (.02, d - .045): lada(.02, .02, h - .02, (b / 2 - .012, y, h / 2), FURUZ, .001)
        for z in (.05,): lada(.07, .012, .06, (b / 2, d / 2, z), f, .001, (0, 0, 90)) if False else None
        with plats((-.105, d / 2 - .02, .305), ry=-27):
            for i in range(4): lada(.26, .064, .01, (-.01, -.12 + i * .066, .012), f, .002)
        for x, y in ((-.12, -.024), (0, -.024), (.12, -.024)): ror([(x, 0, .08), (x, -.06, .08)], .005, FURU, 10, 0); lada(.07, .035, .006, (x, -.028, .068), f, .001)
        lada(.26, .064, .01, (.36, .12, .005), f, .002, (0, 0, 30)); lada(.26, .064, .01, (.35, .1, .015), f, .002, (0, 0, 14))
        lapp('till Berit', .15, .062, (.0, -.0045, .262), stl=250, bg=(238, 230, 205), px=1200); cyl(.004, .003, (0, -.0055, .283), ROD, (90, 0, 0), 12, .001)

# ---------- Fyllning ----------
def affisch(rader, bg, pos, rot, b=.42, h=.6, stj=True, fro=1):
    W, Hh = 700, int(700 * h / b); im = papper(W, Hh, bg, .9, fro); d = ImageDraw.Draw(im); ink = (40, 24, 22); d.rectangle((22, 22, W - 22, Hh - 22), outline=ink, width=8); d.rectangle((38, 38, W - 38, Hh - 38), outline=ink, width=3)
    if stj:
        c = (W / 2, Hh * .47); d.polygon([(c[0] + (210 if i % 2 == 0 else 120) * math.cos(pi * i / 16), c[1] + (210 if i % 2 == 0 else 120) * math.sin(pi * i / 16)) for i in range(32)], fill=(158, 34, 30)); d.ellipse((c[0] - 105, c[1] - 105, c[0] + 105, c[1] + 105), fill=bg); d.rectangle((c[0] - 48, c[1] - 62, c[0] + 48, c[1] + 24), fill=ink); d.ellipse((c[0] - 84, c[1] + 10, c[0] + 84, c[1] + 40), fill=ink); d.rectangle((c[0] - 48, c[1] - 4, c[0] + 48, c[1] + 8), fill=(158, 34, 30))
    for t, y, s, f, v in rader:
        q = s
        while d.textlength(t, font=F(f, q, v)) > W - 110: q -= 4
        mitt(d, W / 2, Hh * y, t, F(f, q, v), ink)
    kort(b, h, pos, tryck(im, f'aff{fro}', .8), rot, .0005, .003)
def illusioner():
    # hopsågningslådan mellan draperiet och hissen
    with plats((-1.0, 2.2, 0), 8):
        for i, z in enumerate((.32, .86, 1.4)):
            m = [ROD, GULD, ROD][i]; dx = [0, .09, -.03][i]; lada(.42, .42, .5, (dx, 0, z), m, .01)
            for s in (-1, 1): lada(.03, .43, .51, (dx + s * .2, 0, z), GULD if i % 2 == 0 else ROD, .004)
            stjarna(.12, (dx, -.212, z), (90, 0, 0), GULD if i % 2 == 0 else ROD, 5, .006)
            for x in (-.17, .17): cyl(.012, .012, (dx + x, -.21, z + .2), MASS, (90, 0, 0), 16, .003)
        lada(.46, .46, .05, (0, 0, .03), SVM, .008); lada(.6, .4, .004, (.04, 0, .588), STAL, 0); lada(.6, .4, .004, (.04, 0, 1.128), STAL, 0)
    koffert(.62, .4, .4, (-.98, 1.06, 0), LILA, 14, 'MIRANDO'); cylinderhatt((-1.03, 1.06, .405), (0, 0, 0)); 
    # affischer bakom hissen
    affisch([('LILLA FENIX', .12, 110, 'oswald', 700), ('MIRANDO', .79, 130, 'playfair-display', 700), ('Den svävande kofferten', .9, 60, 'playfair-display', 400)], (214, 190, 140), (.0, Y1 - .03, 1.42), (90, 1, 0), .46, .66, fro=1)
    affisch([('VARIETÉ', .1, 120, 'oswald', 700), ('Lördag', .84, 80, 'playfair-display', 700), ('två föreställningar', .91, 50, 'playfair-display', 400)], (196, 206, 180), (-.42, Y1 - .025, 1.3), (90, -2, 0), .3, .44, fro=2)
    # hylla över sågspånet, framväggen till höger
    for z in (1.12, 1.52, 1.92):
        lada(1.08, .24, .026, (2.52, Y1 - .14, z), BORD, .003)
        for x in (2.05, 2.95): lada(.02, .2, .14, (x, Y1 - .12, z - .08), JARN, .003)
    fl = [ROD, BLA, GRON, VIT, GULD, TURK, LILA]
    for z in (1.133, 1.533, 1.933):
        x = 2.0
        while x < 2.95:
            t = R.random()
            if t < .4: r = R.uniform(.045, .065); burk(r, r * R.uniform(1.7, 2.5), (x + r, Y1 - .13, z), R.choice(fl), dropp=ROD if z < 1.2 else None)
            elif t < .62: r = R.uniform(.035, .05); glasburk(r, R.uniform(.11, .17), (x + r, Y1 - .13, z), R.choice([RODM['b'], RODM['b'], KART, GULD, JARN]) if z < 1.6 else R.choice([KART, JARN, MASS, FURU]))
            elif t < .85: r = R.uniform(.03, .042); flaska(r, R.uniform(.18, .26), (x + r, Y1 - .13, z), R.choice([BRUNG, GLASM, BRUNG]))
            else: r = R.uniform(.07, .09); lada(2 * r, .16, r * 1.3, (x + r, Y1 - .13, z + r * .65), R.choice([KART, BRUN, BLA]), .003)
            x += 2 * r + R.uniform(.008, .03)
    lapp('RÖD KARAMELLFÄRG\nEJ TILL BAK. /S.R.', .26, .075, (2.42, Y1 - .262, 1.12), stl=74) if False else lapp('MANEGERÖTT', .24, .04, (2.4, Y1 - .262, 1.12), stl=100)
    # bakre högra hörnet: hjul, ringar, käppar i tunna, jättetärning
    with plats((2.05, -2.44, 1.0), 180 + 14, rx=-6):
        ls = [ROD, VIT, BLA, GULD] * 3; n = 12
        for i in range(n):
            a = [2 * pi * (i + k / 6) / n for k in range(7)]; v = [(0, 0)] + [(.47 * math.cos(t), .47 * math.sin(t)) for t in a]; m = len(v); o = obj([(x, y, .0) for x, y in v] + [(x, y, .025) for x, y in v], [tuple(range(m))[::-1], tuple(range(m, 2 * m))] + [(i_, (i_ + 1) % m, m + (i_ + 1) % m, m + i_) for i_ in range(m)], ls[i], False); lagg(o, (0, 0, 0), (90, 0, 0))
        lagg(svarv([(.45, -.01), (.5, -.01), (.505, .035), (.45, .035), (.45, -.01)], GULD, 96, 0), (0, 0, 0), (90, 0, 0)); lagg(svarv([(0, .02), (.07, .025), (.06, .05), (0, .06)], MASS, 40, 4), (0, 0, 0), (90, 0, 0))
        for i in range(12): a = 2 * pi * i / 12; lagg(svarv([(0, .03), (.014, .034), (0, .046)], glod('#5a4020', .2) if False else PORSL, 12, 4), (.478 * math.cos(a), 0, .478 * math.sin(a)), (90, 0, 0))
        for s in (-1, 1): lada(.06, .05, 1.1, (s * .28, .06, -.5), STOLPE, .005, (0, s * 12, 0))
    with plats((2.62, -2.3, 0), 20):
        for i in range(10): pass
        lagg(svarv([(0, 0), (.17, 0), (.2, .1), (.21, .25), (.2, .4), (.17, .5), (.16, .5), (.185, .3), (.16, .02), (0, .02)], BRUNZ, 48, 5)); 
        for z in (.09, .25, .41): lagg(svarv([(.2, z - .015), (.213, z - .012), (.213, z + .012), (.2, z + .015)], ROST, 48, 0))
        for i in range(9): a = R.uniform(0, 6.28); ror([(.05 * math.cos(a), .05 * math.sin(a), .03), (.15 * math.cos(a), .15 * math.sin(a), R.uniform(.85, 1.15))], .011, R.choice([SVM, BRUNZ, ROD, GULD, VIT]), 12, 0)
    # tärning och mjölkkanna intill bänken
    with plats((2.42, -.06, .16), 25):
        lada(.32, .32, .32, (0, 0, 0), VIT, .035, seg=4); 
        for x, z in ((-.08, -.08), (.08, .08), (-.08, .08), (.08, -.08), (0, 0)): cyl(.028, .004, (x, -.158, z), SVM, (90, 0, 0), 24, .001)
        for x, y in ((-.07, -.07), (.07, .07)): cyl(.028, .004, (x, y, .157), SVM, seg=24, fas=.001)
    lagg(svarv([(0, 0), (.15, 0), (.16, .02), (.16, .42), (.14, .5), (.09, .56), (.085, .66), (.1, .68), (.1, .69), (.085, .69), (0, .67)], jarn('#9a9a94', .25, .3), 64, 5), (-.82, -2.3, 0)); lagg(bokstav('MIRANDO', .075, .001, snitt('playfair-display', 700), ROD), (-.82, -2.3 + .162, .28), (90, 0, 180))
    # vänster: hink, stege, moppar vid telefonen; pall mitt på golvet
    lagg(svarv([(0, 0), (.11, 0), (.14, .22), (.145, .225), (.137, .22), (.107, .008), (0, .008)], STAL, 48, 0), (-2.72, .22, 0)); ror([(-2.86, .22, .22), (-2.84, .12, .13), (-2.72, .07, .09), (-2.6, .12, .13), (-2.58, .22, .22)], .004, STAL, 8)
    with plats((-2.78, 1.0, 0), 90, rx=0):
        for s in (-1, 1): ror([(s * .17, .05 - .32, 0), (s * .15, .13, 1.95)], .02, FURUZ, 12, 0)
        for i in range(6): z = .28 + i * .3; ror([(-.17, -.27 + z * .205, z), (.17, -.27 + z * .205, z)], .013, FURU, 10, 0)
    pall((-1.02, -1.62, 0), .55); lada(.2, .14, .035, (-1.02, -1.64, .57), enkel('#3a4a63', .7), .003, (0, 0, 24)); lagg(svarv([(0, 0), (.034, 0), (.037, .075), (.035, .075), (.031, .004), (0, .004)], PORSL, 40, 0), (-.94, -1.56, .55))
    # i taket: rep, trissor, måne, ringar, bur, tygrullar
    with plats((1.75, -.15, 2.12), 60):
        v = [(math.cos(t), math.sin(t)) for t in np.linspace(.85, 2 * pi - .85, 40)]; w = [(.32 + .72 * math.cos(t), .79 * math.sin(t)) for t in np.linspace(2 * pi - 1.32, 1.32, 40)]; p = [(x * .3, y * .3) for x, y in v + w]; n = len(p)
        ob = obj([(x, -.02, y) for x, y in p] + [(x, .02, y) for x, y in p], [(i, i + 1, n - 2 - i, n - 1 - i) for i in range(39)] + [(n + i, 2 * n - 1 - i, 2 * n - 2 - i, n + i + 1) for i in range(39)] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], GULD, False); ratt(ob); ob.data.polygons.foreach_set('use_smooth', [False] * len(ob.data.polygons)); ror([(-.1, 0, .28), (-.1, 0, .5)], .003, REP, 6, 0)
    for i, (x, y, r) in enumerate(((.95, -1.0, .19), (1.02, -1.03, .16), (.98, -.96, .21))): lagg(svarv([(r - .006, 0), (r, .006), (r + .006, 0), (r, -.006), (r - .006, 0)], STAL, 64, 0), (x, y, 2.42 - r), (90, 0, 20 + i * 25))
    for x, y, z in ((-.55, -1.15, 2.28), (1.5, 1.42, 2.3), (.3, -.52, 2.3)): replov((x, y, z), .12, 6, (90, 0, R.uniform(-20, 40))); ror([(x, y, z + .13), (x, y, 2.45)], .004, JARN, 8, 0)
    # fågelbur i kedja
    with plats((-.55, -1.75, 1.62)):
        cyl(.16, .02, (0, 0, 0), MASS, seg=48, fas=.004)
        for i in range(22): a = 2 * pi * i / 22; c, s = math.cos(a), math.sin(a); ror([(.15 * c, .15 * s, .01), (.15 * c, .15 * s, .25), (.12 * c, .12 * s, .34), (.05 * c, .05 * s, .4), (0, 0, .41)], .0018, MASS, 6, 5)
        for z in (.13, .25): lagg(svarv([(.149, -.003), (.153, 0), (.149, .003), (.149, -.003)], MASS, 48, 0), (0, 0, z))
        ror([(0, 0, .41), (0, 0, .9)], .003, JARN, 6, 0); ror([(-.1, 0, .12), (.1, 0, .12)], .005, FURU, 8, 0)
    # tyg och virke uppstoppat mellan bjälkarna
    for i in range(6): lada(R.uniform(1.8, 2.6), .1, .025, (.9 + R.uniform(-.2, .2), -.86 + i * .02 - .1, 2.35 + .027 * i), FURU if i % 2 else BORD, .003, (0, 0, R.uniform(-2, 2)))
    for y in (-1.0, -.8): lada(.04, .02, .34, (1.9, y, 2.47), JARN, .002); lada(.04, .02, .34, (0, y, 2.47), JARN, .002)
    for x, y in ((1.9, -.9), (0, -.9)): lada(.04, .24, .012, (x, y, 2.31), JARN, .002)
    ror([(-2.75, 1.0, 2.36), (-1.45, .9, 2.36)], .055, tyg('#6c1f22', '#3d1012', 1800), 24, 0); ror([(-2.75, .85, 2.36), (-1.45, .78, 2.36)], .045, tyg('#c7b27a', '#8a7747', 1800), 24, 0)
    for i in range(4): x = [-2.6, -1.6][i % 2]; ror([(x, .74, TAK - .02), (x, .74, 2.3), (x, .9, 2.27), (x, 1.07, 2.3), (x, 1.07, TAK - .02)], .004, REP, 6, 0) if i < 2 else None
    # rep och sladd på stolpen, tavla med nycklar? nej: krokar med handskar och förkläde
    ror([(-1.12, -2.45, 1.86), (-1.12, -2.38, 1.88)], .006, JARN, 8, 0); replov((-1.12, -2.38, 1.76), .12, 7, (90, 0, 4))
    with plats((-1.12, -2.43, 1.6), 180):
        vs = []
        for j in range(31):
            for i in range(31): u, t = i / 30 - .5, j / 30; w = .12 + .42 * min(1, t * 1.6); vs.append((u * w, -.02 - .03 * math.sin(u * 14) * t - .01 * noise.noise(Vector((u * 5, t * 4, 2))), -t * .85))
        o = obj(vs, [(j * 31 + i, j * 31 + i + 1, j * 31 + i + 32, j * 31 + i + 31) for j in range(30) for i in range(30)], tyg('#6b5333', '#4a3821', 1800)); mod(o, 'SOLIDIFY', thickness=.003)
    # almanacka vid bänken
    lapp('JANUARI\n2027', .2, .24, (1.62, Y0 + .012, 1.62), (90, 0, 180), 'oswald', 210, (120, 24, 22), vikt=700)
    # lösa saker på golvet
    lada(.9, .09, .022, (.42, 1.0, .011), FURU, .003, (0, 0, -14)); lada(.7, .07, .022, (.5, 1.05, .034), BORD, .003, (0, 0, -31)); replov((-2.35, -.15, .012), .14, 6); replov((.72, -1.05, .012), .12, 5, mat=GUMMI)
    flingor(3500, lambda: (R.uniform(X0 + .1, 2.2), R.uniform(Y0 + .5, 1.2), .002), [enkel('#a98a5c', .9), enkel('#5c4a36', .9)], .0032)

def mer():
    """Trängsel: bockar med virke, hylla över telefonen, lösa ting"""
    # sågbockar med skiva och såg
    for y in (-.62, .32):
        with plats((-1.78, y, 0), 0):
            lada(.62, .06, .08, (0, 0, .66), BORD, .004)
            for x in (-.24, .24):
                for s in (-1, 1): ror([(x, s * .02, .66), (x * 1.18, s * .17, 0)], .022, FURUZ, 8, 0)
                lada(.022, .2, .05, (x * 1.1, 0, .3), FURU, .002)
    for i, (x, L, m) in enumerate(((-2.0, 1.5, FURU), (-1.86, 1.35, BORD), (-1.72, 1.6, FURU), (-1.56, 1.1, TURK))): lada(L, .12, .024, (x, -.16 + R.uniform(-.1, .1), .713), m, .003, (0, 0, 90 + R.uniform(-1.5, 1.5)))
    with plats((-1.8, -.42, .735), 74, rx=-90): fogsvans(.5)
    lagg(svarv([(0, 0), (.04, 0), (.045, .06), (.043, .06), (.036, .004), (0, .004)], STAL, 32, 0), (-1.6, .16, .726)); kvast((-1.98, .2, .726), 115); hyvelspan(16, lambda: (-1.8 + R.gauss(0, .12), -.1 + R.gauss(0, .25), .727), enkel('#d8b27c', .7)); hyvelspan(26, lambda: (-1.75 + R.gauss(0, .3), -.15 + R.gauss(0, .4), 0), enkel('#d3ab72', .7))
    # hylla högt över telefonen och dörren
    lada(2.5, .28, .028, (X0 + .15, .5, 2.02), BORD, .003, (0, 0, 90))
    for y in (-.6, .1, .8, 1.25): lada(.2, .02, .16, (X0 + .11, y, 1.93), JARN, .003)
    y = -.68
    while y < 1.1:
        w = R.uniform(.16, .34); h = R.uniform(.13, .22); t = R.random()
        if t < .55: lada(.22, w, h, (X0 + .15, y + w / 2, 2.036 + h / 2), R.choice([KART, BLA, ROD, BRUN, GRON]), .004, (0, 0, R.uniform(-4, 4)))
        elif t < .8: lagg(svarv([(0, 0), (.1, 0), (.105, .15), (.108, .15), (.108, .18), (0, .18)], R.choice([LILA, GULD, TURK]), 40, 0), (X0 + .15, y + w / 2, 2.036))
        else: replov((X0 + .15, y + w / 2, 2.045), .09, 5)
        y += w + .03
    # pelare av målad papp och ihopfällt parasoll mellan stället och kulissen
    lagg(svarv([(0, 0), (.13, 0), (.13, .05), (.1, .07), (.095, .12), (.085, 1.4), (.1, 1.45), (.13, 1.5), (.13, 1.55), (0, 1.55)], mala('#b9ad97', .2, '#7d6d58'), 48, 0), (2.93, -.12, 0)); 
    with plats((2.7, .1, 0), 0, ry=9): ror([(0, 0, .0), (0, 0, .95)], .008, STAL, 10, 0); lagg(svarv([(0, .18), (.02, .2), (.045, .5), (.05, .8), (.02, .88), (0, .88)], ROD, 16, 3), (0, 0, 0)); ror([(0, 0, .94), (0, 0, 1.0), (.03, 0, 1.03), (.06, 0, 1.0), (.055, 0, .97)], .009, BRUN, 10)
    # verktygslåda, färghink, tidningar, lister
    with plats((1.0, -1.45, 0), 24):
        lada(.5, .22, .02, (0, 0, .012), GRON, .002)
        for s in (-1, 1): lada(.5, .014, .14, (0, s * .11, .08), GRON, .002); lada(.014, .22, .24, (s * .25, 0, .13), GRON, .002)
        ror([(-.25, 0, .23), (.25, 0, .23)], .013, FURU, 12, 0)
        with plats((-.1, .03, .27), 0, rx=0, ry=60): hammare(.9)
        for i in range(4): lada(.32, .02, .012, (R.uniform(-.05, .05), R.uniform(-.07, .07), .1 + i * .02), [STAL, FURU, JARN, BRUN][i], .002, (0, R.uniform(-12, 12), R.uniform(-9, 9)))
    burk(.11, .24, (1.16, -1.93, 0), VIT, dropp=enkel('#cfc4a8', .4)); burk(.075, .15, (.95, -1.97, 0), BLA, dropp=enkel('#1e4a74', .4)); ror([(1.1, -1.95, .25), (1.27, -1.85, .27)], .01, FURU, 10, 0)
    for i in range(3): lada(.34, .24, .002, (-.55 + i * .12, -1.0 + i * .06, .002 + i * .002), enkel(['#cfc6b0', '#c4baa2', '#d6cdb8'][i], .9), 0, (0, 0, R.uniform(-40, 40)))
    burk(.06, .12, (-.45, -.98, .008), ROD, dropp=enkel('#7c1a18', .4))
    for i in range(6): ror([(-.93 + i * .035, -2.62, R.uniform(1.9, 2.3)), (-.85 + i * .04, -2.5 + R.uniform(-.1, .1), .0)], R.uniform(.012, .02), [FURUZ, GULD, FURUZ, ROD, STOLPE, VIT][i], 8, 0)
    # upprullade fonder lutade i hörnet vid pärmhyllan
    for i in range(3): ror([(-2.84 + i * .1, -2.58 + (i % 2) * .1, 0), (-2.9 + i * .07, -2.62, 2.2 - i * .12)], .05, [tyg('#b9a983', '#8d7c59', 1500, .95, .2), tyg('#6d7f8a', '#46545e', 1500, .95, .2), tyg('#a08a62', '#6e5b3d', 1500, .95, .2)][i], 20, 0)
    # hängande ting i taket
    with plats((-.85, 1.05, 2.36), 20):
        for i in range(5): ror([(i * .05 - .1, 0, .06), (i * .06 - .12, .02, -.25 - .05 * (i % 3))], .012, [ROD, GULD, BLA, VIT, GRON][i], 10, 0)
    for x, y, r in ((1.35, .62, .1), (1.62, .7, .075)): lagg(svarv([(0, -1), (.55, -.83), (.95, -.3), (.95, .3), (.55, .83), (.2, 1), (0, 1)], enkel(['#b9472c', '#d0a64a'][r < .08], .8), 36, 5), (x, y, 2.22), k=r); ror([(x, y, 2.22 + r), (x, y, 2.5)], .003, REP, 6, 0)
    ror([(X0 + .05, 1.9, 2.1), (-1.6, 1.95, 1.99), (-.75, 2.05, 2.1)], .004, REP, 6)
    for i in range(5): x = -2.7 + i * .38; lada(.2, .004, .26, (x, 1.93, 1.87), enkel(['#8a2a22', '#c9a24a', '#2b4f6b', '#7d7568', '#4b3560'][i], .9), 0, (R.uniform(-4, 4), 0, R.uniform(-9, 9)))
def ljussattning():
    # naken glödlampa
    x, y, z = -.38, .42, 2.02; ror([(x, y, TAK), (x, y, z + .13)], .0035, GUMMI, 8, 0); cyl(.018, .06, (x, y, z + .075), BAKELIT, seg=24, fas=.004)
    lagg(svarv([(0, -.04), (.018, -.036), (.03, -.012), (.029, .012), (.017, .045), (.013, .07), (0, .07)], glod('#ffdfb0', 60) , 32, 5), (x, y, z)); 
    for o in bpy.context.collection.objects[-1:]: o.visible_shadow = False; o.visible_diffuse = False; o.visible_glossy = True
    ljus('POINT', (x, y, z), w=70, farg='#ffdfbd', stl=.035, syns=False)
    # arbetslampan över bänken
    ljus('SPOT', (BANK[0] + .33, Y0 + .36, 1.44), (BANK[0] - .02, Y0 + .4, .9), 44, '#ffe6c8', .03, vinkel=118, mjuk=.5, syns=False)
    # handlampa i bur, hänger vid hissen
    hx, hy, hz = -.55, 1.4, 1.84
    ror([(hx, hy, hz + .3), (hx, hy + .1, hz + .15), (hx - .02, hy, hz + .1)], .006, GUMMI, 8); ror([(hx, hy, hz + .3), (-.6, 1.4, TAK - .1), (-.42, .9, TAK - .22)], .005, GUMMI, 8); ror([(hx - .02, hy, hz + .13), (hx - .02, hy, hz + .02)], .018, mala('#c8741c', .1, r=.5), 16, 0)
    for i in range(8): a = 2 * pi * i / 8; c, s = math.cos(a), math.sin(a); ror([(hx - .02 + .02 * c, hy + .02 * s, hz + .02), (hx - .02 + .045 * c, hy + .045 * s, hz - .05), (hx - .02 + .04 * c, hy + .04 * s, hz - .12), (hx - .02, hy, hz - .15)], .0018, STAL, 6)
    lagg(svarv([(0, -.05), (.02, -.04), (.025, -.015), (.014, .02), (0, .03)], glod('#fff0d8', 45), 24, 5), (hx - .02, hy, hz - .05)); o = bpy.context.collection.objects[-1]; o.visible_shadow = False; o.visible_diffuse = False
    ljus('POINT', (hx - .02, hy, hz - .05), w=30, farg='#fff0dc', stl=.03, syns=False)
    # springljus från scenen genom golvet och runt plattformen, samt svag uppljusning
    ljus('AREA', (0, 1.98, TAK + .19), (0, 1.98, 0), 22, '#b9cdf0', 1.2, 1.0, syns=False)
    ljus('AREA', (0, 0, 2.3), (0, 0, 0), 9, '#ffeedd', 4.6, 4.2, syns=False); ljus('AREA', (0, 0, .25), (0, 0, 3), 6, '#f4e4d0', 4.4, 4, syns=False)
    varld('#1a1410', .05)

START = dict(**{k: True for k in ('sexan-hanger', 'parm2011', 'draperi-for', 'fran-stroet', 'kuliss-stangd', 'lucka-stangd', 'talet', 'skapskiva')}, **{k: False for k in ('sexan-duk', 'sexan-in', 'parm-oppen', 'draperi-undan', 'fran-sopat', 'kuliss-oppen', 'lucka-oppen')})
def lage(**k):
    for a, b in START.items(): visa(a, b)
    for a, b in k.items(): visa(a.replace('_', '-'), b)
_t = []
def hjalpljus(pos, mot, w, stl=.35, farg='#fff3e4'):
    for o in _t: bpy.data.objects.remove(o)
    _t.clear()
    if w: _t.append(ljus('AREA', pos, mot, w, farg, stl, syns=False))

def bygg(spp=160):
    ny(100, 100, spp, bounces=5, guide=False, clamp=6); s = bpy.context.scene; s.cycles.diffuse_bounces = 2; s.cycles.glossy_bounces = 3; s.cycles.transparent_max_bounces = 8; s.cycles.use_light_tree = True; s.cycles.adaptive_threshold = .02; s.cycles.caustics_reflective = s.cycles.caustics_refractive = False; s.render.use_persistent_data = True
    s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = EXP
    material(); globals()['DMAT'] = mala('#3d5a56', .4, '#6a4e36', .5, .1)
    stomme(); hissen(); stallet(); sagspanet(); parmarna(); draperiet(); kulisserna(); telefonen(); dorren(); banken(); illusioner(); mer(); ljussattning(); lage()
    for m in bpy.data.materials:
        for n in m.node_tree.nodes:
            if n.type == 'TEX_NOISE' and n.inputs['Detail'].default_value > 4: n.inputs['Detail'].default_value = 4
EXP, SPN, SPP_PANO = 1.0, 22, 18
OGA = (0, 0, 1.55)
W_ = STALL
BILDER = {   # namn: (läge, pos, mot, mm, (hjälpljus pos, mot, W, storlek))
    'hissen-1': ({}, (1.1, 1.5, 1.42), (1.48, 2.68, 1.36), 26, ((1.0, 1.0, 1.9), 7)),
    'hissen-2': ({}, (-.12, .95, 1.25), (.12, 2.12, 2.1), 19, ((0, .9, .8), 7)),
    'stallet-1': ({}, (1.9, 1.0, 1.78), (3.1, 1.0, 1.77), 30, ((1.7, .7, 2.2), 7)),
    'stallet-2': (dict(sexan_hanger=False, sexan_duk=True), (2.18, 1.0, 1.24), (2.74, 1.0, .5), 27, ((2.0, .6, 1.8), 7)),
    'stallet-3': (dict(sexan_hanger=False, sexan_in=True), (2.33, 1.06, 1.02), (2.76, 1.08, .52), 32, ((2.0, .6, 1.8), 6)),
    'sagspanet-1': ({}, (1.05, .55, 1.25), (1.98, 1.84, .1), 24, ((.9, 1.4, 1.7), 6)),
    'sagspanet-2': (dict(fran_stroet=False, fran_sopat=True), (1.17, .72, .98), (1.68, 1.42, 0), 27, ((.9, 1.4, 1.7), 6)),
    'parmarna-1': ({}, (-1.86, -1.46, 1.5), (-1.87, -2.7, 1.465), 30.5, ((-1.6, -1.3, 1.9), 6)),
    'parmarna-2': (dict(parm2011=False, parm_oppen=True, skapskiva=False), (-1.98, -2.12, 1.36), (-1.98, -2.31, .9), 28, ((-1.5, -1.9, 1.8), 6)),
    'draperiet-1': ({}, (-1.0, -.15, 1.4), (-2.2, 1.4, 1.05), 22, ((-1.0, .1, 2.0), 7)),
    'draperiet-2': (dict(draperi_for=False, draperi_undan=True), (-1.62, .82, 1.32), (-2.12, 2.0, .62), 24, ((-1.2, .9, 1.9), 9)),
    'draperiet-3': (dict(draperi_for=False, draperi_undan=True), (0, 0, 0), (0, 0, 0), 40, ((-1.6, 1.3, 1.8), 6)),
    'kulisserna-1': ({}, (.35, -.3, 1.62), (2.55, -1.18, .78), 21, ((.9, -.2, 2.1), 13)),
    'kulisserna-2': (dict(kuliss_stangd=False, kuliss_oppen=True), (1.8, -.84, 1.46), (3.1, -1.27, 1.16), 25, ((1.7, -.4, 2.0), 9)),
    'hustelefonen-1': ({}, (-2.22, .32, 1.5), (-3, .4, 1.41), 34, ((-1.9, .8, 1.9), 5)),
    'banken-1': ({}, (.5, -1.42, 1.5), (.46, -2.5, 1.06), 24, ((.2, -1.2, 2.0), 5)),
    'trappdorren-1': ({}, (-1.95, -.7, 1.4), (-3, -.88, 1.13), 25, ((-1.7, -.2, 1.9), 7)),
}
PUNKT = {'hissen': (1.55, 2.5, 1.25), 'stallet': (3.03, 1.0, 1.55), 'sagspanet': (1.72, 1.55, .02), 'parmarna': (-1.87, -2.5, 1.46), 'draperiet': (-2.1, 1.32, 1.2), 'kulisserna': (2.9, -1.2, 1.25), 'hustelefonen-v': (-2.9, .35, 1.42), 'banken': (.5, -2.4, 1.0), 'trappdorren': (-2.95, -.61, .98), 'foajen': (-2.95, -.98, 1.78), 'repor': (2.0, -.9, 0)}
if __name__ == '__main__':
    bara = next((a[7:].split(',') for a in sys.argv if a.startswith('--bara=')), None); EXP = next((float(a[6:]) for a in sys.argv if a.startswith('--exp=')), EXP)
    import time, json; t0 = time.time(); bygg(); print('byggt', round(time.time() - t0), 's', len(bpy.data.objects), 'objekt', flush=True)
    vill = lambda n: not bara or n in bara or any(b.endswith('*') and n.startswith(b[:-1]) for b in bara)
    rum._pos = OGA; json.dump({k: rum.riktning(v) for k, v in PUNKT.items()}, open(os.path.join(TMP, 'verkstaden-riktning.json'), 'w'))
    for n, (l, p, m, mm, (lp, lw)) in BILDER.items():
        if not vill(n): continue
        lage(**l); hjalpljus(lp, m, lw)
        if n == 'draperiet-3':
            T = Matrix.Translation((*STOL, 0)) @ Matrix.Rotation(rad(34), 4, 'Z'); c = T @ Vector((.02, -.06, .5)); p = T @ Vector((.02, -.06 - .1, .5 + .345)); m = c; hjalpljus(lp, c, lw)
        t = time.time(); rum.nara(n, tuple(p), tuple(m), mm, SPN); print(n, round(time.time() - t), 's', flush=True)
    if vill('gangen'):
        lage(kuliss_stangd=False, kuliss_oppen=True, lucka_stangd=False, lucka_oppen=True); hjalpljus((2.5, -1.3, 1.75), (4.6, -.9, 1.35), 9, .12); rum.nara('gangen', (2.72, -1.46, 1.5), (4.2, -.98, 1.34), 21, SPN)
    if vill('pano'):
        lage(); hjalpljus(None, None, 0); bpy.context.scene.view_settings.exposure = EXP + .35; bpy.context.scene.render.use_persistent_data = False; t = time.time(); rum.pano('verkstaden', OGA, SPP_PANO); print('pano', round(time.time() - t), 's')
