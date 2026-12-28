"""Gemensamma material, möbler och trycksaker för foajén och logen. Laddar scen-bas.py (bas) och rum-bas.py (rum).
Alla föremål byggs i lokala koordinater där -Y vetter mot betraktaren: with plats(yaw, avstånd): ..."""
import importlib.util, sys, os, math, random
import numpy as np
import bpy
from mathutils import Vector, Matrix
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HAR = os.path.dirname(os.path.abspath(__file__))
def _las(f, n):
    s = importlib.util.spec_from_file_location(n, os.path.join(HAR, f)); m = importlib.util.module_from_spec(s); sys.modules[n] = m; s.loader.exec_module(m); return m
bas = _las('scen-bas.py', 'bas'); rum = _las('rum-bas.py', 'rum')
from bas import M, enkel, glod, lada, svarv, ror, cyl, kopia, kurva, obj, mod, yta, kort, bokstav, snitt, tra, lin, ljus, lagg, ratt, glas, rgba
pi = math.pi; rad = math.radians
EGET = os.path.join(bas.TMP, os.path.splitext(os.path.basename(sys.argv[0]))[0]); os.makedirs(EGET, exist_ok=True)
HIT = lambda *a: os.path.join(rum.UT, *a)


_brus = M.brus; M.brus = lambda s, sock, k=5, d=5, r=.55, dist=0: _brus(s, sock, k, min(d, 3), r, dist)  # färre oktaver ger klart snabbare rendering

# ---------- Placering ----------
class grupp:
    """Allt som skapas i blocket får en gemensam förälder i pos, vridet rot grader runt z (och valfritt lut runt x)"""
    stapel = []
    def __init__(s, pos=(0, 0, 0), rot=0, lut=0, k=1): s.pos, s.rot, s.lut, s.k = pos, rot, lut, k
    def __enter__(s): s.over = grupp.stapel[-1] if grupp.stapel else None; grupp.stapel.append(s); s.fore = {o.name for o in bpy.data.objects}; return s
    def __exit__(s, *a):
        grupp.stapel.pop()
        e = bpy.data.objects.new('g', None); bpy.context.collection.objects.link(e); s.e = e
        for o in list(bpy.data.objects):
            if o.name not in s.fore and o.parent is None and o is not e: o.parent = e
        e.location = s.pos; e.rotation_euler = (rad(s.lut), 0, rad(s.rot)); e.scale = (s.k,) * 3
    def v(s, *p):
        q = tuple(Matrix.Translation(s.pos) @ Matrix.Rotation(rad(s.rot), 4, 'Z') @ Matrix.Rotation(rad(s.lut), 4, 'X') @ (Vector(p) * s.k)); return s.over.v(*q) if s.over else q
def plats(yaw, r, z=0, vrid=0): return grupp((r * math.sin(rad(yaw)), r * math.cos(rad(yaw)), z), -yaw + vrid)


# ---------- Material ----------
def _smuts(m, farg, k=3.0, st=.35, mork=.45):
    f = m.ramp(m.brus(m.co(), k, 6, .65, .4), (.38, 1.0), (.7, 1 - st)); return m.mix(1.0, farg, f, 'MULTIPLY')
def massing(r=.26, farg='#b98a3c', patina=.55):
    m = M('massing'); c = m.co(); f = m.brus(c, 9, 6, .65, .5); p = m.ramp(f, (.42, 0.0), (.72, patina))
    return m.ut(m.p(m.mix(p, farg, '#3a2410'), m.math('ADD', r, m.math('MULTIPLY', f, .22)), 1, normal=m.bump(m.brus(c, 60, 3), .05, .004)))
def guld(): return massing(.38, '#c08a34', .75)
def krom(): return massing(.12, '#d8d8d4', .15)
def mahogny(langs='z', skala=1.6, r=.34, f1='#1e0a05', f2='#4e1f0f'): return tra(f1, f2, skala, langs, r, .35, .1)
def ek(langs='x', skala=1.4, r=.5): return tra('#3a2212', '#7d5230', skala, langs, r, .4, .2)
def malat(farg, r=.45, slit=.5):
    m = M('malat'); c = m.co(); f = m.brus(c, 2.2, 7, .7, .6); b = m.mix(m.ramp(f, (.45, 0.0), (.8, slit)), farg, tuple(x * .45 for x in lin(farg)))
    return m.ut(m.p(b, m.math('ADD', r, m.math('MULTIPLY', f, .2)), normal=m.bump(m.brus(c, 25, 4), .08, .006)))
def puts(farg, ljusare=None):
    m = M('puts'); c = m.co(); f = m.brus(c, 1.1, 8, .68, .8); v = m.n('TexVoronoi', feature='DISTANCE_TO_EDGE', i={'Scale': 1.3, 'Randomness': 1})
    n = m.brus(c, 3, 5); a = m.n('VectorMath', operation='ADD'); m.satt(a.inputs[0], c); s = m.n('VectorMath', operation='SCALE'); nn = m.n('TexNoise', i={'Vector': c, 'Scale': 4, 'Detail': 4}); m.satt(s.inputs[0], nn.outputs['Color']); m.satt(s.inputs['Scale'], .35); m.satt(a.inputs[1], s.outputs[0]); m.satt(v.inputs['Vector'], a.outputs[0])
    spr = m.math('MULTIPLY', m.ramp(v.outputs[0], (0, 1.0), (.009, 0.0)), m.ramp(n, (.5, 0.0), (.6, .55)))
    b = m.mix(m.ramp(f, (.42, 0.0), (.78, .55)), farg, tuple(x * .5 * y for x, y in zip(lin(farg), (1.05, .95, .75)))); b = m.mix(spr, b, '#2a2018')
    return m.ut(m.p(b, .8, normal=m.bump(m.math('SUBTRACT', m.brus(c, 40, 4), m.math('MULTIPLY', spr, 3)), .12, .006)))
def sammet(farg, dammig=.25):
    m = M('sammet'); c = m.co(); f = m.brus(c, 5, 6, .6, .4); lw = m.n('LayerWeight', i={'Blend': .35}).outputs[1]
    b = m.mix(m.ramp(f, (.35, .0), (.75, .55)), farg, tuple(x * .4 for x in lin(farg))); b = m.mix(m.math('MULTIPLY', lw, .55), b, tuple(min(1, x * 2.6 + .015) for x in lin(farg)))
    return m.ut(m.p(b, .85, normal=m.bump(m.brus(c, 140, 2), .12, .003), spec=.15, **{'Sheen Weight': .5 + dammig, 'Sheen Roughness': .4, 'Sheen Tint': rgba2(farg, 2.2)}))
def rgba2(h, k): return (*[min(1, x * k + .05) for x in lin(h)], 1)
def tyg(farg, vav=260, r=.88, sheen=.25, bump=.25):
    m = M('tyg'); c = m.co(); f = m.brus(c, 7, 5, .6); w = m.brus(m.skala(c, (vav, vav, vav * .35)), 1, 2)
    b = m.mix(m.ramp(f, (.35, .0), (.8, .45)), farg, tuple(x * .6 for x in lin(farg))); b = m.mix(m.ramp(w, (.35, .35), (.65, 0.0)), b, tuple(x * .5 for x in lin(farg)))
    return m.ut(m.p(b, r, normal=m.bump(w, bump, .002), spec=.2, **{'Sheen Weight': sheen, 'Sheen Roughness': .5}))
def rutigt(a, b, c, k=9):
    m = M('rutigt'); o = m.co(); s = m.n('SeparateXYZ', i={'Vector': o}); st = lambda q, f: m.math('GREATER_THAN', m.math('SINE', m.math('MULTIPLY', q, f * 2 * pi)), 0)
    x, z = st(s.outputs[0], k), st(s.outputs[2], k); f = m.mix(m.math('MULTIPLY', m.math('ADD', x, z), .5), a, b); f = m.mix(m.math('GREATER_THAN', m.math('SINE', m.math('MULTIPLY', s.outputs[2], k * 2 * pi)), .97), f, c)
    w = m.brus(o, 300, 2); return m.ut(m.p(f, .9, normal=m.bump(w, .3, .002), **{'Sheen Weight': .3}))
def lader(farg, r=.36, skrap=.5):
    m = M('lader'); c = m.co(); v = m.n('TexVoronoi', i={'Vector': c, 'Scale': 150}).outputs[0]; f = m.brus(c, 3, 8, .7, .5)
    b = m.mix(m.ramp(f, (.4, 0.0), (.78, skrap)), farg, tuple(min(1, x * 2.6 + .02) for x in lin(farg)))
    return m.ut(m.p(b, m.math('ADD', r, m.math('MULTIPLY', f, .25)), normal=m.bump(m.math('ADD', v, m.math('MULTIPLY', m.brus(c, 30, 4), .8)), .16, .003)))
def porslin(farg='#ece6d8'): return enkel(farg, .12, 0, **{'Coat Weight': .6, 'Coat Roughness': .05})
def rutglas(ton='#ffffff', r=0.0, styrka=1.0):
    """Tunt glas utan brytning: spegling i blänk, annars genomskinligt"""
    m = M('ruta'); f = m.n('Fresnel', i={'IOR': 1.45}).outputs[0]; t = m.n('BsdfTransparent', i={'Color': ton}); g = m.n('BsdfGlossy', i={'Roughness': r, 'Color': '#ffffff'}); x = m.n('MixShader'); lp = m.n('LightPath')
    m.satt(x.inputs[0], m.math('MULTIPLY', m.math('MULTIPLY', f, styrka), m.math('SUBTRACT', 1, lp.outputs['Is Shadow Ray']))); m.satt(x.inputs[1], t.outputs[0]); m.satt(x.inputs[2], g.outputs[0]); return m.ut(x.outputs[0])
def spegelglas():
    m = M('spegel'); f = m.brus(m.co(), 5, 7, .7, .5); return m.ut(m.p(m.mix(m.ramp(f, (.55, 0.0), (.85, .5)), '#d9dbd6', '#3a3a34'), m.ramp(f, (.5, .015), (.85, .18)), 1))
def bildmat(im, namn, r=.6, bump=.1, gulna=.0, metall=None, alfa=False, st=1.0):
    """Material av en PIL-bild via UV. metall: PIL-mask för guldtryck"""
    p = os.path.join(EGET, namn + '-tryck.png'); (im if isinstance(im, Image.Image) else Image.open(im).convert('RGB')).save(p); m = M(namn); t = m.n('TexImage', image=bpy.data.images.load(p)); m.satt(t.inputs[0], m.co('UV')); c = t.outputs[0]
    if gulna: c = m.mix(m.ramp(m.brus(m.co(), 6, 6, .65), (.4, 0.0), (.8, gulna)), c, '#b08a50', 'MULTIPLY')
    if st != 1: c = m.mix(1.0, c, (st, st, st), 'MULTIPLY')
    k = {}
    if alfa: k['Alpha'] = t.outputs[1]
    return m.ut(m.p(c, r, normal=m.bump(m.brus(m.co(), 90, 4), bump, .003), spec=.35, **k))


# ---------- Trycksaker ----------
def f(namn, stl, vikt=400): return ImageFont.truetype(snitt(namn, vikt), int(stl))
def papper(w, h, farg='#e9dfc6', brus=5, fro=1, kant=.18):
    r = np.random.default_rng(fro); c = np.array([int(farg[i:i + 2], 16) for i in (1, 3, 5)], float); a = np.ones((h, w, 3)) * c
    g = np.array(Image.fromarray(r.normal(size=(max(2, h // 60), max(2, w // 60))).astype(np.float32), 'F').resize((w, h), Image.BICUBIC)); a += (g * brus)[..., None] + r.normal(size=(h, w, 1)) * brus * .5
    y, x = np.mgrid[0:h, 0:w]; d = np.minimum(np.minimum(x, w - x) / w, np.minimum(y, h - y) / h); a *= (1 - kant * np.exp(-d / .035))[..., None] * np.array([1, .985, .95]) ** (kant * 2)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def skriv(d, xy, txt, fnt, fill='#1a1410', ank='mm', rad_=1.15, spar=0):
    """Text med radbrytning (\\n) och valfri spärr"""
    x, y = xy; rader = txt.split('\n'); h = fnt.size * rad_
    for i, t in enumerate(rader):
        yy = y + (i - (len(rader) - 1) / 2 if ank[1] == 'm' else i) * h
        if spar:
            b = sum(d.textlength(c, fnt) + spar for c in t) - spar; xx = x - (b / 2 if ank[0] == 'm' else 0)
            for c in t: d.text((xx, yy), c, fill, fnt, 'l' + ank[1]); xx += d.textlength(c, fnt) + spar
        else: d.text((x, yy), t, fill, fnt, ank)
def sudda(im, r): return im.filter(ImageFilter.GaussianBlur(r))
def fenix(d, x, y, s, farg):
    """Enkel fågel Fenix med lyfta vingar, ritad i en ruta av storleken s runt (x, y)"""
    P = lambda ps: [(x + a * s, y + b * s) for a, b in ps]
    for sg in (-1, 1):
        for i in range(8):
            a = rad(12 + i * 13); l = .5 - .028 * i; q = kurva([(sg * .04, .05 + i * .012), (sg * (.06 + math.cos(a) * l * .5), .04 - math.sin(a) * l * .42), (sg * math.cos(a) * l, .02 - math.sin(a) * l)], 8)
            n = len(q); up = [(px + .02 * math.sin(pi * k / (n - 1)) * math.sin(a), py + .034 * math.sin(pi * k / (n - 1)) * math.cos(a)) for k, (px, py) in enumerate(q)]; ne = [(px - .014 * math.sin(pi * k / (n - 1)) * math.sin(a), py - .012 * math.sin(pi * k / (n - 1)) * math.cos(a)) for k, (px, py) in enumerate(q)]
            d.polygon(P(up + ne[::-1]), farg)
    for i in range(-3, 4):
        q = kurva([(i * .008, .1), (i * .045, .28), (i * .075 + .02 * (i % 2), .46 - abs(i) * .035)], 8); n = len(q)
        d.polygon(P([(px + .017 * math.sin(pi * min(1, .15 + k / (n - 1) * .85)), py) for k, (px, py) in enumerate(q)] + [(px - .017 * math.sin(pi * min(1, .15 + k / (n - 1) * .85)), py) for k, (px, py) in enumerate(q)][::-1]), farg)
    d.polygon(P(kurva([(0, -.2), (.045, -.1), (.075, .02), (.04, .13), (0, .17), (-.04, .13), (-.075, .02), (-.045, -.1)], 6, True)), farg); d.ellipse([x - .045 * s, y - .27 * s, x + .04 * s, y - .185 * s], farg); d.polygon(P([(.03, -.25), (.095, -.222), (.03, -.205)]), farg)
    for i in (-1, 0, 1): d.line(P([(-.01, -.26), (-.02 + i * .03, -.33)]), farg, max(1, int(.012 * s)))
def tapetbild(bas1, monster, namn, s=1024):
    """Upprepande tapet: bladknippen i halvsteg. Ger färg- och maskbild"""
    k = 2; S = s * k; im = Image.new('L', (S, S), 0); d = ImageDraw.Draw(im)
    def blad(cx, cy, a, l, b, v=255):
        t = np.linspace(0, 1, 22); w = b * np.sin(pi * t ** .75); x = t * l; bo = .16 * l * np.sin(a) * t ** 2; xs = np.concatenate([x, x[::-1]]); ys = np.concatenate([w, -w[::-1]]); ca, sa = math.cos(a - pi / 2), math.sin(a - pi / 2); yb = np.concatenate([bo, bo[::-1]])
        for ox in (-S, 0, S):
            for oy in (-S, 0, S): d.polygon([(cx + ox + X * ca - (Y + B) * sa, cy + oy + X * sa + (Y + B) * ca) for X, Y, B in zip(xs, ys, yb)], v)
    for cx, cy in ((S * .5, S * .56), (0, S * .06)):
        for i, a in enumerate((-78, -54, -32, -12, 12, 32, 54, 78)): blad(cx, cy, rad(a), S * (.30 - abs(a) * .0012), S * .026)
        blad(cx, cy, 0, S * .36, S * .03)
        for i, a in enumerate((-66, -43, -22, 0, 22, 43, 66)): blad(cx, cy, rad(a), S * .16, S * .012, 0)
        for a in (150, 180, 210): blad(cx, cy, rad(a), S * .11, S * .018)
        for a in (120, 240): blad(cx, cy, rad(a), S * .16, S * .014)
        for ox in (-S, 0, S):
            for oy in (-S, 0, S): d.ellipse([cx + ox - S * .022, cy + oy - S * .022, cx + ox + S * .022, cy + oy + S * .022], 255)
        for q in range(9):
            for sg in (-1, 1):
                x = cx + sg * S * (.25 * math.sin(pi * q / 9) + .02); y = cy - S * .5 + q * S / 9 + S * .03; e = S * .008
                for ox in (-S, 0, S):
                    for oy in (-S, 0, S): d.ellipse([x + ox - e, y + oy - e, x + ox + e, y + oy + e], 210)
    im = im.resize((s, s), Image.LANCZOS); p = os.path.join(EGET, namn + '-mask.png'); im.save(p); m = M(namn); t = m.n('TexImage', image=bpy.data.images.load(p)); m.satt(t.inputs[0], m.co('UV')); mk = t.outputs[0]; t.image.colorspace_settings.name = 'Non-Color'
    c = m.co(); f_ = m.brus(c, 1.3, 8, .7, .7); slit = m.ramp(m.brus(c, 6, 6, .7), (.5, 1.0), (.72, .35)); mk = m.math('MULTIPLY', mk, slit)
    b = m.mix(mk, bas1, monster); b = m.mix(m.ramp(f_, (.4, 0.0), (.8, .6)), b, (.012, .010, .006)); ff = m.brus(m.skala(c, (30, 30, 1.2)), 1, 3); b = m.mix(m.ramp(ff, (.55, 0.0), (.8, .25)), b, (.02, .015, .01))
    return m.ut(m.p(b, m.math('SUBTRACT', .72, m.math('MULTIPLY', mk, .32)), m.math('MULTIPLY', mk, .55), normal=m.bump(m.math('ADD', mk, m.math('MULTIPLY', m.brus(c, 120, 3), .4)), .18, .003)))


# ---------- Geometri ----------
def uvobj(vs, fs, uv, mat, mjuk=True):
    o = obj(vs, fs, mat, mjuk=mjuk); l = o.data.uv_layers.new(); a = np.empty(len(o.data.loops), np.int32); o.data.loops.foreach_get('vertex_index', a); l.data.foreach_set('uv', np.array(uv, np.float32)[a].ravel()); return o
def svep(prof, a0, a1, mat, uvs=1.0, steg=1.0, mjuk=False, uvz=None):
    """Sveper en profil [(r, z)...] runt rummets mittaxel mellan vinklarna a0..a1 (yaw i grader). UV i meter/uvs"""
    n = max(1, int(abs(a1 - a0) / steg)); vs = []; fs = []; uv = []; m = len(prof); L = [0]
    for (r0, z0), (r1, z1) in zip(prof, prof[1:]): L.append(L[-1] + math.hypot(r1 - r0, z1 - z0))
    for i in range(n + 1):
        a = rad(a0 + (a1 - a0) * i / n)
        for j, (r, z) in enumerate(prof): vs.append((r * math.sin(a), r * math.cos(a), z)); uv.append((a * (uvz or prof[0][0]) / uvs, L[j] / uvs))
    for i in range(n):
        for j in range(m - 1): p = i * m + j; fs.append((p, p + m, p + m + 1, p + 1))
    return uvobj(vs, fs, uv, mat, mjuk)
def tavelram(b, h, bred, djup, mat, pos=(0, 0, 0), rot=(0, 0, 0), prof=None):
    """Ram med gering i XZ-planet, framsidan mot -Y. b, h är öppningens mått"""
    prof = prof or [(0, 0), (0, -djup * .45), (bred * .12, -djup * .6), (bred * .25, -djup * .5), (bred * .45, -djup * .75), (bred * .7, -djup), (bred * .88, -djup * .92), (bred, -djup * .6), (bred, 0)]
    vs = []; fs = []; m = len(prof)
    for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        for u, y in prof: vs.append((sx * (b / 2 + u), y, sz * (h / 2 + u)))
    for i in range(4):
        for j in range(m - 1): p, q = i * m + j, ((i + 1) % 4) * m + j; fs.append((p, q, q + 1, p + 1))
    o = obj(vs, fs, mat, mjuk=False); return lagg(o, pos, rot)
def tavla(b, h, bildm, ramm, pos, bred=.05, djup=.035, glas=True, rot=(0, 0, 0)):
    with grupp(pos, rot[2]) as g:
        kort(b, h, (0, -.006, 0), bildm, (90, 0, 0), 0); tavelram(b, h, bred, djup, ramm); lada(b + bred, .004, h + bred, (0, -.001, 0), enkel('#120c08', .9), 0)
        if glas: kort(b, h, (0, -.012, 0), rutglas(styrka=.5), (90, 0, 0), 0)
    if rot[1]: g.e.rotation_euler = (0, rad(rot[1]), rad(rot[2]))
    return g
def bricka(im, b, h, pos, namn, rot=(90, 0, 0), r=.3, tjock=.003, **k): return kort(b, h, pos, bildmat(im, namn, r, **k), rot, tjock)
def gardin(b, h, mat, veck=9, djup=.05, bind=None, sida=1, fro=0, nx=150, nz=50):
    """Draperi, överkant z=h. bind=(höjd, andel): samlas åt sidan vid en omtagshöjd"""
    r = random.Random(fro); ph = r.random() * 6; vs = []; fs = []
    for j in range(nz + 1):
        z = h * j / nz; k = 1.0; fl = 0
        if bind:
            zb, an = bind; q = (z - zb) / (h - zb) if z > zb else (zb - z) / zb * .32; k = an + (1 - an) * (q ** .75); fl = (1 - q) if z > zb else 0
        for i in range(nx + 1):
            u = i / nx; x = (u * k - (0 if sida > 0 else k - 1)) * b if bind else u * b
            a = u * veck * 2 * pi + ph + .5 * math.sin(u * 7 + ph); A = djup * (.55 + .45 * (1 - j / nz)) * (1.2 - .35 * k)
            y = -A * (math.sin(a) + .28 * math.sin(2.3 * a + z * 1.6 + ph) + .12 * math.sin(5 * a + 3 * z)); x += .012 * math.sin(a * 1.5 + z * 3)
            vs.append((x, y, z))
    for j in range(nz):
        for i in range(nx): p = j * (nx + 1) + i; fs.append((p, p + 1, p + nx + 2, p + nx + 1))
    return obj(vs, fs, mat)
def stoppning(b, h, mat, a=.16, djup=.035, tat=90, knapp=None, valv=0.0, kant=.03):
    """Djuphäftad yta i XZ-planet mot -Y, nederkant z=0. a är rutans bredd"""
    nx, nz = max(8, int(b * tat)), max(8, int(h * tat)); vs = []; fs = []; az = a * 1.25
    for j in range(nz + 1):
        for i in range(nx + 1):
            x, z = b * (i / nx - .5), h * j / nz; u, v = x / a + z / az, x / a - z / az; p = (abs(math.sin(pi * u)) * abs(math.sin(pi * v))) ** .42
            e = min(1, min(b / 2 - abs(x), z, h - z) / kant); e = math.sqrt(max(0, 1 - (1 - e) ** 2)); vs.append((x, -(djup * p + valv) * e, z))
    for j in range(nz):
        for i in range(nx): p = j * (nx + 1) + i; fs.append((p, p + 1, p + nx + 2, p + nx + 1))
    o = obj(vs, fs, mat)
    if knapp:
        q = svarv([(0, .006), (.007, .004), (.010, 0), (0, 0)], knapp, 12, 3); q.hide_render = True
        for m in range(-40, 41):
            for n in range(-40, 41):
                x, z = (m + n) * a / 2, (m - n) * az / 2
                if abs(x) < b / 2 - kant and kant < z < h - kant:
                    k = kopia(q, (x, -valv - .003, z), (90, 0, 0)); k.hide_render = False
    return o
def lampett(varm='#ffc48c', w=9, armar=1, mass=None):
    """Vägglampa med tulpanglas, fästpunkt i origo, armen mot -Y"""
    ms = mass or massing(); lagg(svarv([(0, 0), (.05, 0), (.055, .008), (.035, .016), (.022, .028), (0, .034)], ms, 32), (0, 0, 0), (90, 0, 0), (1, 1.9, 1))
    for i in range(armar):
        x = 0 if armar == 1 else (-.09 if i == 0 else .09)
        ror([(x * .1, -.01, -.03), (x * .5, -.06, -.085), (x * .9, -.12, -.06), (x, -.135, .0)], .007, ms, 10); cyl(.018, .03, (x, -.135, 0), ms, seg=20); lagg(svarv([(0, .0), (.028, .002), (.034, .008), (.02, .014), (0, .014)], ms, 24), (x, -.135, -.004))
        m = M('kupa'); g = m.n('TexGradient', i={'Vector': m.co()}); lw = m.n('LayerWeight', i={'Blend': .4}).outputs[1]; sz = m.n('SeparateXYZ', i={'Vector': m.co()}).outputs[2]
        e = m.n('Emission', i={'Color': m.ramp(sz, (.0, '#ffb070'), (.12, '#ffe6c4')), 'Strength': m.math('MULTIPLY', m.math('SUBTRACT', 1.15, m.math('MULTIPLY', lw, .6)), 5.5)}); gl = m.n('BsdfGlossy', i={'Roughness': .15}); mx = m.n('MixShader', i={0: .05}); m.satt(mx.inputs[1], e.outputs[0]); m.satt(mx.inputs[2], gl.outputs[0]); m.ut(mx.outputs[0])
        k = svarv([(.018, .012), (.03, .03), (.05, .06), (.052, .09), (.045, .115), (.058, .14), (.066, .146)], m.m, 48, 6, form=lambda X, Y, Z, a: (X * (1 + .05 * math.cos(6 * a) * max(0, Z - .09) / .055), Y * (1 + .05 * math.cos(6 * a) * max(0, Z - .09) / .055), Z)); lagg(k, (x, -.135, .008)); k.visible_diffuse = False; k.visible_shadow = False
        ljus('POINT', (x, -.16, .11), w=w, farg=varm, stl=.05, syns=False)
def snore(p, r, mat): return ror(p, r, mat, 8, 6)
def ark(b, h, pos, mat, rotz=0, boj=.004, fro=0, lut=0):
    """Ett papper som ligger löst på en yta"""
    r = random.Random(fro); n = 14; vs = []; fs = []; uv = []; p1, p2 = r.random() * 6, r.random() * 6
    for j in range(n + 1):
        for i in range(n + 1):
            u, v = i / n, j / n; vs.append(((u - .5) * b, (v - .5) * h, boj * (1 + math.sin(u * 3 + p1) + .7 * math.sin(v * 4 + p2 + u)) + boj * 3 * max(0, abs(u - .5) + abs(v - .5) - .75) ** 1.0 + lut * v)); uv.append((u, v))
    for j in range(n):
        for i in range(n): q = j * (n + 1) + i; fs.append((q, q + 1, q + n + 2, q + n + 1))
    o = uvobj(vs, fs, uv, mat); return lagg(o, pos, (0, 0, rotz))
def golvplankor(xs, ys, b, L, mat, villkor=lambda x, y: True, monster='rak', z=0, fro=1):
    r = random.Random(fro); mall = lada(L - .0015, b - .0015, .02, (0, 0, 0), mat, .0012, seg=1); mall.hide_render = True
    def en(x, y, a):
        if villkor(x, y): q = kopia(mall, (x, y, z - .01 + r.uniform(-.0006, .0004)), (r.uniform(-.12, .12), r.uniform(-.05, .05), a + (180 if r.random() < .5 else 0))); q.hide_render = False
    if monster == 'fisk':
        s = b * math.sqrt(2); per = L * math.sqrt(2)  # klassiskt fiskben
        for i in range(int((xs[1] - xs[0]) / per) + 2):
            for j in range(int((ys[1] - ys[0]) / s) + 2):
                x = xs[0] + i * per; y = ys[0] + j * s; en(x, y, 45); en(x + per / 2, y + s / 2, -45)
    else:
        n = int((ys[1] - ys[0]) / b) + 1
        for j in range(n):
            x = xs[0] - r.random() * L
            while x < xs[1] + L: en(x, ys[0] + (j + .5) * b, 0); x += L
def damm(b, d, pos, st=.5, hal=(), rot=(0, 0, 0), fro=0):
    """Tunt dammlager på en vågrät yta, hal = [(x0, x1, y0, y1)] rena fläckar i lokala mått"""
    W, H = 900, max(60, int(900 * d / b)); r = np.random.default_rng(fro); g = np.array(Image.fromarray(r.normal(size=(max(3, H // 40), 24)).astype(np.float32), 'F').resize((W, H), Image.BICUBIC)); a = st * (.75 + .18 * g) + r.normal(size=(H, W)) * .06
    for x0, x1, y0, y1 in hal:
        k = Image.new('L', (W, H), 0); ImageDraw.Draw(k).rectangle([(x0 / b + .5) * W, (.5 - y1 / d) * H, (x1 / b + .5) * W, (.5 - y0 / d) * H], 255); a *= 1 - .96 * np.array(sudda(k, 3)) / 255
    im = np.zeros((H, W, 4), np.uint8); im[..., :3] = (196, 184, 164); im[..., 3] = np.clip(a * 255, 0, 235); return kort(b, d, pos, bildmat(Image.fromarray(im, 'RGBA'), f'damm{fro}-{W}x{H}', .95, .1, alfa=True), rot, 0)


# ---------- Plagg ----------
def rock(mat, L=1.05, b=.46, d=.15, veck=6, fro=0, arml=.6, krage='slag', fram=True, knapp=None, foder=None, galge=None, krok=None, arm=.06, slag=None, skjorta=False, vid=1.12):
    """Plagg på galge. Nackpunkt i origo, hänger nedåt, framsidan mot -Y"""
    r = random.Random(fro); p1, p2, p3 = (r.random() * 6 for _ in range(3)); ax = b / 2
    W = lambda t: (.062 + (ax - .062) * min(1, (t / .085)) ** .62) * (1 + (vid - 1) * max(0, t - .25) / max(.1, L - .25) - .05 * math.exp(-((t - .42) / .16) ** 2))
    D = lambda t: (.05 + (d / 2 - .05) * min(1, t / .16)) * (1 + .12 * max(0, t - .3) / L); amp = lambda t: .0015 + .021 * (max(0, t - .12) / L) ** 1.15
    def V(x, t, sg):
        w = W(t); u = max(-1, min(1, x / w)); y = D(t) * (1 - abs(u) ** 2.5) ** .42; fo = amp(t) * (math.sin(x / b * veck * 2 * pi + p1 + sg + .8 * t) + .5 * math.sin(x / b * veck * 3.7 * pi + p2 - 1.3 * t + sg * 2)) * (1 - abs(u) ** 6 * .7); return sg * y + fo
    N, K = 64, 96; vs = []; fs = []
    for j in range(N + 1):
        t = L * (j / N) ** 1.15
        for i in range(K):
            a = 2 * pi * i / K; x = W(t) * (1 if math.cos(a) > 0 else -1) * abs(math.cos(a)) ** .8; vs.append((x, V(x, t, 1 if math.sin(a) >= 0 else -1), -t + .012 * math.sin(x * 14 + p3) * (j / N) ** 4))
    for j in range(N):
        for i in range(K): fs.append((j * K + i, j * K + (i + 1) % K, (j + 1) * K + (i + 1) % K, (j + 1) * K + i))
    kropp = obj(vs, fs, mat); tx = bpy.data.textures.new('v', 'CLOUDS'); tx.noise_scale = .14; mod(kropp, 'DISPLACE', texture=tx, strength=.022, mid_level=.5)
    def pa(ps, mt, lyft, nx=14, nz=26, tj=.004):  # flik som följer framsidan: ps(v)->(x0,x1,t)
        v_ = []; f_ = []
        for j in range(nz + 1):
            x0, x1, t = ps(j / nz)
            for i in range(nx + 1): x = x0 + (x1 - x0) * i / nx; v_.append((x, V(x, max(t, .001), -1) - lyft, -t))
        for j in range(nz):
            for i in range(nx): q = j * (nx + 1) + i; f_.append((q, q + 1, q + nx + 2, q + nx + 1))
        o = obj(v_, f_, mt); mod(o, 'DISPLACE', texture=tx, strength=.022, mid_level=.5); mod(o, 'SOLIDIFY', thickness=tj, offset=0); return o
    if fram:
        tb = .02 if skjorta else .36; pa(lambda v: (-.018 if skjorta else -.035, .018 if skjorta else ax * .55, tb + (L - tb - .012) * v), mat, .009, nz=50)
        if knapp:
            q = svarv([(0, .004), (.007, .004), (.010 if not skjorta else .006, .001), (0, 0)], knapp, 16, 3)
            for i in range(6 if skjorta else 4):
                t = (.07 + .115 * i) if skjorta else tb + .05 + .12 * i; o = q if i == 0 else kopia(q, (0, 0, 0)); lagg(o, (0 if skjorta else .0, V(0, t, -1) - .017, -t), (90, 0, 0))
    if krage == 'slag':
        sm = slag or mat
        for sg in (-1, 1): pa(lambda v, sg=sg: (sg * (.058 * (1 - v) + .002), sg * (.058 * (1 - v) + .004 + .075 * math.sin(pi * min(1, v * 1.15 + .12)) ** .7 * (1 - v * .45)), .012 + .36 * v), sm, .015, 8, 30, .006)
    ro = max(.055, .068); kr = [(ro * math.cos(a) * 1.05, ro * math.sin(a) * .82) for a in np.linspace(-pi / 2 + .35, 1.5 * pi - .35, 40)]
    if krage in ('slag', 'sta', 'skjorta', 'pals'):
        h = {'slag': .045, 'sta': .06, 'skjorta': .042, 'pals': .09}[krage]; tj = .05 if krage == 'pals' else .006; v_ = []; f_ = []
        for k, (x, y) in enumerate(kr):
            for q in range(7): z = q / 6; ut = 1 + (.32 if krage == 'pals' else .1) * z; v_.append((x * ut, y * ut + .01, -.03 + h * math.sin(z * pi / 2) + .012 * (y > 0)))
        for k in range(len(kr) - 1):
            for q in range(6): i = k * 7 + q; f_.append((i, i + 1, i + 8, i + 7))
        o = obj(v_, f_, slag or mat); mod(o, 'SOLIDIFY', thickness=tj, offset=1)
        if krage == 'skjorta':
            for sg in (-1, 1): obj([(sg * .004, -.066, .004), (sg * .05, -.052, .012), (sg * .058, -.082, -.055), (sg * .022, -.09, -.062)], [(0, 1, 2, 3)], mat, mjuk=False); mod(bpy.context.collection.objects[-1], 'SOLIDIFY', thickness=.003)
        if krage == 'pals':
            tq = bpy.data.textures.new('p', 'CLOUDS'); tq.noise_scale = .012; mod(o, 'SUBSURF', levels=2, render_levels=3); mod(o, 'DISPLACE', texture=tq, strength=.03)
    if krage == 'luva':
        o = svarv([(0, .02), (.06, .03), (.11, -.02), (.12, -.09), (.08, -.14), (.0, -.15)], mat, 48, 6); lagg(o, (0, .05, -.0), (20, 0, 0), (1.1, .8, 1.15)); mod(o, 'DISPLACE', texture=tx, strength=.05)
    for sg in (-1, 1):
        ps = [(sg * (ax - .055), .0, -.098), (sg * (ax + .002), .0, -.145), (sg * (ax + .042), -.008, -.13 - arml * .32), (sg * (ax + .05), -.022, -.13 - arml * .62), (sg * (ax + .036), -.05, -.1 - arml)]
        o = ror(ps, lambda t: arm * (.45 + .55 * min(1, (t + .02) / .16) ** .6) * (1.02 - .28 * t) * (1 + .035 * math.sin(t * 40 + p1) * (.3 + math.exp(-((t - .5) / .2) ** 2))), mat, 28, 12, lock=False); o2 = o; mod(o2, 'SOLIDIFY', thickness=.004); mod(o2, 'DISPLACE', texture=tx, strength=.03, mid_level=.5)
    if galge:
        ror([(-ax + .03, 0, -.07), (-.12, 0, -.03), (0, 0, .005), (.12, 0, -.03), (ax - .03, 0, -.07)], .011, galge, 10); km = krok or krom(); ror([(0, 0, 0), (0, 0, .09), (.0, 0, .115), (.022, 0, .145), (0, 0, .172), (-.022, 0, .155)], .0022, km, 8)
    return V

def stol(sits, tram, h=.46, b=.44):
    for x in (-1, 1): ror([(x * b * .45, -b * .43, 0), (x * b * .46, -b * .44, h * .5), (x * b * .43, -b * .42, h - .04)], lambda t: .013 + .009 * t, tram, 12); ror([(x * b * .42, b * .5, 0), (x * b * .42, b * .42, h), (x * b * .4, b * .5, h + .25), (x * b * .36, b * .58, h + .48)], .017, tram, 12)
    lada(b, b, .05, (0, 0, h - .03), tram, .012); o = lada(b * .97, b * .97, .09, (0, 0, h + .02), sits, .04, seg=6); o.data.polygons.foreach_set('use_smooth', [True] * 6)
    ror([(-b * .36, b * .58, h + .47), (0, b * .62, h + .52), (b * .36, b * .58, h + .47)], .02, tram, 12); ror([(-b * .39, b * .51, h + .27), (0, b * .55, h + .28), (b * .39, b * .51, h + .27)], .014, tram, 12)
def krukvaxt(gron='#24401f', fro=0, n=13, hojd=1.5, kruka=None):
    r = random.Random(fro); kr = kruka or massing(.35); svarv([(0, 0), (.13, 0), (.17, .1), (.19, .24), (.175, .31), (.2, .33), (.19, .345), (.17, .33), (.165, .3), (0, .29)], kr, 48, 5); m = M('blad'); c = m.co(); fg = m.ramp(m.brus(c, 5, 5), (.3, '#14260f'), (.6, gron), (.8, '#5d6b2c')); m.ut(m.p(fg, .42, spec=.5))
    for i in range(n):
        a = i * 2.4 + r.uniform(-.3, .3); l = r.uniform(.55, 1.0) * hojd * .62; lut = r.uniform(.25, .75); bas_ = Vector((.03 * math.cos(a), .03 * math.sin(a), .28)); st = [bas_ + Vector((math.cos(a) * lut * l * t ** 1.6 * .9, math.sin(a) * lut * l * t ** 1.6 * .9, l * (1.25 * t - .55 * lut * t ** 2.6))) for t in np.linspace(0, 1, 7)]
        ror(st, lambda t: .006 * (1 - .7 * t), m.m, 6, 4); q = kurva([tuple(s) for s in st], 6); vs = []; fs = []; N = 26
        for k in range(N):
            t = .28 + .72 * k / (N - 1); p = q[int(t * (len(q) - 1))]; p2 = q[min(len(q) - 1, int(t * (len(q) - 1)) + 1)]; rk = Vector(p2 - p); rk = rk.normalized() if rk.length > 1e-6 else Vector((0, 0, -1)); sid = rk.cross(Vector((0, 0, 1))).normalized(); bl = .3 * math.sin(pi * min(1, .12 + .88 * (k / (N - 1)) ** .8)) * (.6 + .4 * (1 - k / N))
            for sg in (-1, 1): s0 = Vector(p); e = s0 + sid * sg * bl + rk * bl * .55 + Vector((0, 0, -.35 * bl)); w = rk * .011; i0 = len(vs); mid = (s0 + e) / 2 + Vector((0, 0, .06 * bl)); vs += [s0 - w * .4, s0 + w * .4, mid + w, mid - w, e]; fs += [(i0, i0 + 1, i0 + 2, i0 + 3), (i0 + 3, i0 + 2, i0 + 4)]
        obj(vs, fs, m.m, mjuk=False)
    cyl(.16, .01, (0, 0, .285), enkel('#1a110a', .95), fas=.002)
def element(b=.8, h=.55, mat=None):
    """Gjutjärnselement"""
    mt = mat or malat('#8a8372', .4, .6); n = int(b / .06); s = lada(.045, .13, h, (0, 0, 0), mt, .02, seg=4); s.hide_render = True
    for i in range(n): q = kopia(s, ((i - (n - 1) / 2) * .06, 0, h / 2 + .09)); q.hide_render = False
    for z in (.14, h + .02): lagg(cyl(.02, b, (0, 0, 0), mt), (-b / 2, 0, z), (0, 90, 0))
    for x in (-1, 1): lada(.04, .1, .09, (x * (b / 2 - .06), 0, .045), mt, .01)
    ms = massing(); lagg(cyl(.022, .05, (0, 0, 0), ms), (b / 2, 0, h + .02), (0, 90, 0)); ror([(b / 2 + .04, 0, h + .02), (b / 2 + .07, 0, h), (b / 2 + .07, 0, .0)], .011, mt, 12)
def koppfat(por, kaffe=None, pos=(0, 0, 0), rot=0, rand=None, sked=None, fro=0, fyllt=.012):
    """Kopp med fat. fyllt = höjd på kaffet från botten (m)"""
    with grupp(pos, rot) as g:
        svarv([(0, .004), (.035, .004), (.045, .007), (.072, .016), (.074, .018), (.071, .019), (.045, .011), (.036, .009), (0, .009)], por, 64, 4); svarv([(0, .010), (.02, .010), (.022, .014), (.034, .03), (.041, .055), (.0425, .066), (.0405, .066), (.038, .054), (.031, .031), (.018, .017), (0, .016)], por, 64, 5)
        if rand:
            for rr, z in ((.0425, .0635), (.0725, .0182)): lagg(svarv([(rr, 0), (rr + .0007, .0012), (rr, .0024), (rr - .0006, .0012), (rr, 0)], rand, 64, 0), (0, 0, z - .001))
        ror([(.038, 0, .055), (.056, 0, .058), (.062, 0, .043), (.05, 0, .029), (.033, 0, .029)], .0032, por, 10)
        if kaffe: z = .017 + fyllt; rr = .0195 + (z - .017) * .52 if z < .05 else .0385; cyl(min(rr, .0385), .0008, (0, 0, z), kaffe, fas=.0001)
        if sked: ror([(-.02, -.055, .0205), (.03, -.05, .021), (.055, -.045, .022)], .0018, sked, 8); lagg(svarv([(0, -.002), (.009, .0), (.0, .002)], sked, 24, 4), (-.032, -.056, .0205), (0, 0, 5), (1.5, 1, 1))
    return g

def efterarbete(glans=.35, varm=1.0):
    """Mjuk glans runt lamporna och ett fint korn, samma i panorama och närbild"""
    def gor(im):
        a = np.asarray(im, np.float32) / 255; k = im.size[0] / (4096 if im.size[0] == 2 * im.size[1] else 2400); lj = np.clip(a - .78, 0, 1) * (a.max(-1, keepdims=True) > .85); lj = Image.fromarray((np.clip(lj * 3, 0, 1) * 255).astype(np.uint8))
        g = sum(np.asarray(sudda(lj, s * k), np.float32) / 255 * v for s, v in ((9, .5), (28, .35), (80, .25))); a = 1 - (1 - a) * (1 - np.clip(g * glans, 0, 1)); r = np.random.default_rng(4); L = a.mean(-1, keepdims=True); a = a + r.normal(size=a.shape[:2] + (1,)) * .010 * (1 - L); return Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8))
    return gor
def installning(exp=0.0, look='AgX - Medium High Contrast', spp=160):
    s = bas.ny(100, 100, spp, bounces=7, guide=False, clamp=4); s.view_settings.view_transform = 'AgX'
    try: s.view_settings.look = look
    except TypeError as e: print(e)
    s.view_settings.exposure = exp; s.cycles.diffuse_bounces = 3; s.cycles.glossy_bounces = 4; s.cycles.transmission_bounces = 7; s.cycles.caustics_reflective = False; s.cycles.caustics_refractive = False; s.cycles.adaptive_threshold = .03; s.render.use_persistent_data = True; s.cycles.use_light_tree = True
    s.render.threads_mode = 'FIXED'; s.render.threads = 4 if not rum.SNABB else 3
    return s
def valda():
    """--bara=a,b renderar bara de namnen"""
    v = next((a[7:] for a in sys.argv if a.startswith('--bara=')), None); return v.split(',') if v else None

# --mellan: snabb rendering i högre upplösning. --spp=N styr antalet strålar i slutrenderingen
_r0 = rum._rendera; _SPP = next((int(a[6:]) for a in sys.argv if a.startswith('--spp=')), None)
def _rendera(namn, w, h, spp, kvalitet, efter):
    if '--mellan' in sys.argv: w, h, spp = w * 2, h * 2, 16
    bpy.context.scene.cycles.adaptive_min_samples = 8
    import time; t = time.time(); _r0(namn, w, h, spp if rum.SNABB else (_SPP or (20 if w > 2000 else 24)), kvalitet, efter); print('TID', namn, round(time.time() - t), 's', flush=True)
rum._rendera = _rendera

def dolj_lampor():
    """Hjälpljusen ska inte synas som ljusa fläckar i speglar"""
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and (o.data.type == 'AREA' or o.data.shadow_soft_size >= .1): o.visible_glossy = False
