"""Delade saker till rummen scenen och spegelsalongen: material, svärd, piano, draperier, stolar.
Kräver att rum-sal-tryck.mjs har körts först (trycken ligger i SCENTMP som sal-<namn>.png)."""
import bpy, bmesh, math, os, sys, random, importlib.util
import numpy as np
from mathutils import Vector, Matrix, noise
from PIL import Image, ImageFilter
HAR = os.path.dirname(os.path.abspath(__file__))
def las(fil, namn):
    if namn in sys.modules: return sys.modules[namn]
    s = importlib.util.spec_from_file_location(namn, os.path.join(HAR, fil)); m = importlib.util.module_from_spec(s); sys.modules[namn] = m; s.loader.exec_module(m); return m
b = las('scen-bas.py', 'bas'); rum = las('rum-bas.py', 'rum')
from bas import M, obj, lagg, lada, yta, kurva, svarv, ror, cyl, kopia, mod, tra, enkel, glod, glas, kort, lin, rgba, ljus, ny, varld, bokstav
rad = math.radians; pi = math.pi; TMP = b.TMP; SNABB = b.SNABB
_im = {}
def bild(namn, farg=True):
    p = namn if os.path.isabs(namn) else os.path.join(TMP, 'sal-' + namn + '.png')
    if (p, farg) not in _im or _im[(p, farg)].name not in bpy.data.images:
        i = bpy.data.images.load(p, check_existing=False)
        if not farg: i.colorspace_settings.name = 'Non-Color'
        _im[(p, farg)] = i
    return _im[(p, farg)]
_mat = {}
def en(f):
    """Varje material byggs en gång"""
    def g(*a, **k):
        n = f.__name__ + repr(a) + repr(sorted(k.items()))
        if n not in _mat: _mat[n] = f(*a, **k)
        return _mat[n]
    return g
def pos(m): return m.n('NewGeometry').outputs['Position']

# ---------- Material ----------
@en
def tryck(namn, r=.7, k=1.0, coat=0):
    m = M('tr-' + namn[-12:]); t = m.n('TexImage', image=bild(namn)); m.satt(t.inputs[0], m.co('UV')); f = t.outputs[0]
    if k != 1: f = m.mix(1.0, f, (k, k, k), 'MULTIPLY')
    return m.ut(m.p(f, r, normal=m.bump(m.brus(m.co(), 60, 3), .06, .002), **{'Coat Weight': coat, 'Coat Roughness': .15}))
@en
def guld(slit=.5, morkt='#3a2410', ljust=False):
    """Bladguld med patina i fördjupningarna"""
    m = M('guld'); c = m.co(); n = m.brus(c, 9, 7, .65, .4); n2 = m.brus(c, 60, 3)
    f = m.ramp(n, (.3, morkt), (.3 + .25 * slit, '#b98a3c' if ljust else '#8a5a1c'), (.62, '#efc56c' if ljust else '#d9a441'), (.8, '#fbe2a0' if ljust else '#f0c668')); mt = m.ramp(n, (.28, .2), (.5, .82 if ljust else 1.0))
    return m.ut(m.p(f, m.math('ADD', .24, m.math('MULTIPLY', n2, .3)), mt, normal=m.bump(m.math('ADD', n, m.math('MULTIPLY', n2, .4)), .25, .006)))
@en
def massing(r=.28, matt=.5):
    m = M('massing'); c = m.co(); n = m.brus(c, 14, 6, .6); f = m.ramp(n, (.3, '#5d3f17'), (.3 + .2 * matt, '#a87b35'), (.75, '#d8b063'))
    return m.ut(m.p(f, m.math('ADD', r - .1, m.math('MULTIPLY', n, .3)), 1.0, normal=m.bump(m.brus(c, 80, 3), .05, .002)))
@en
def stal(r=.2, farg='#c9ccd0'):
    m = M('stal'); c = m.co(); n = m.brus(m.skala(c, (3, 60, 60)), 1, 5, .6); n2 = m.brus(c, 22, 5)
    f = m.mix(m.ramp(n2, (.52, 0.0), (.75, .55)), farg, '#77706a'); return m.ut(m.p(f, m.math('ADD', r - .08, m.math('MULTIPLY', n, .28)), 1.0, normal=m.bump(n, .05, .002)))
@en
def jarn(farg='#1c1b1a', r=.55, met=.6):
    m = M('jarn'); c = m.co(); n = m.brus(c, 18, 6, .6); f = m.mix(m.ramp(n, (.58, 0.0), (.72, .8)), farg, '#5b4433'); return m.ut(m.p(f, m.math('ADD', r - .15, m.math('MULTIPLY', n, .35)), met, normal=m.bump(n, .2, .003)))
@en
def sammet(farg, mork=.25, ljus_=1.0, damm=.25):
    m = M('sammet'); c = m.co(); n = m.brus(c, 2.2, 5, .6); n2 = m.brus(c, 220, 2); L = lin(farg)
    f = m.mix(n, tuple(x * mork for x in L), tuple(x * ljus_ for x in L)); z = m.n('SeparateXYZ', i={0: pos(m)}).outputs[2]
    f = m.mix(m.math('MULTIPLY', m.ramp(m.brus(c, 5, 6, .7), (.5, 0.0), (.8, 1.0)), damm), f, '#6f6255')
    return m.ut(m.p(f, .85, normal=m.bump(n2, .25, .002), spec=.15, **{'Sheen Weight': .55, 'Sheen Roughness': .35, 'Sheen Tint': tuple(min(1, x * 2.2 + .08) for x in L) + (1,)}))
@en
def tyg(farg, grov=140, r=.9, veck=.15, sss=0):
    m = M('tyg'); c = m.co(); w = m.n('TexWave', i={'Vector': c, 'Scale': grov, 'Distortion': 1.5}).outputs[1]; n = m.brus(c, 3, 5); L = lin(farg)
    f = m.mix(n, tuple(x * .72 for x in L), tuple(min(1, x * 1.08) for x in L)); return m.ut(m.p(f, r, normal=m.bump(m.math('ADD', w, m.math('MULTIPLY', m.brus(c, 30, 4), 1.5)), veck, .002), spec=.2, **{'Sheen Weight': .15}))
@en
def lack(farg='#0b0a0a', r=.08, damm=.35):
    """Svart eller mörk pianolack med repor och damm på ovansidor"""
    m = M('lack'); c = m.co(); n = m.brus(c, 3, 6, .6); nz = m.n('SeparateXYZ', i={0: m.n('NewGeometry').outputs['Normal']}).outputs[2]
    d = m.math('MULTIPLY', m.math('MULTIPLY', m.ramp(nz, (.6, 0.0), (.95, 1.0)), damm), m.ramp(m.brus(c, 7, 7, .7), (.3, .35), (.7, 1.0)))
    f = m.mix(d, farg, '#8f7f6a'); return m.ut(m.p(f, m.math('ADD', m.math('ADD', r, m.math('MULTIPLY', d, .6)), m.math('MULTIPLY', m.ramp(m.brus(m.skala(c, (2, 40, 40)), 1, 5), (.55, 0.0), (.8, .25)), 1.0)), normal=m.bump(n, .03, .01), **{'Coat Weight': .4, 'Coat Roughness': .06}))
@en
def monster(namn, grund, guldig=True, r=.45, grundmat='lack', nott=.5, styrka=1.0):
    """Färg med påmålat guldmönster (vitt i trycket = guld), nött"""
    m = M('monster-' + namn); t = m.n('TexImage', image=bild(namn, False)); m.satt(t.inputs[0], m.co('UV')); c = m.co(); L = lin(grund)
    n = m.brus(c, 6, 7, .7); slit = m.ramp(m.brus(c, 24, 6, .7), (.3, 1 - nott), (.52, 1.0)); mask = m.math('MULTIPLY', m.math('MULTIPLY', t.outputs[0], slit), styrka)
    bot = m.mix(n, tuple(x * .55 for x in L), tuple(min(1, x * 1.2) for x in L)); flagor = m.ramp(m.brus(c, 13, 8, .75), (.66, 0.0), (.69, 1.0)); bot = m.mix(m.math('MULTIPLY', flagor, .85 * nott), bot, '#3b2415')
    g = m.mix(m.brus(c, 30, 4), '#a8741f', '#f1c765') if guldig else m.mix(n, '#b9b2a0', '#e8dfc8')
    return m.ut(m.p(m.mix(mask, bot, g), m.math('ADD', r - .1, m.math('MULTIPLY', n, .25)), m.math('MULTIPLY', mask, .9 if guldig else 0), normal=m.bump(m.math('ADD', m.math('MULTIPLY', mask, .6), m.math('MULTIPLY', flagor, -.5)), .35, .004), **{'Coat Weight': .25 if grundmat == 'lack' else 0, 'Coat Roughness': .2}))
@en
def puts(farg='#8a7a63', flack=.5, bump=.25):
    m = M('puts'); c = pos(m); n = m.brus(c, 1.3, 8, .62, .5); n2 = m.brus(c, 24, 6); L = lin(farg)
    f = m.mix(m.ramp(n, (.3, 1.0), (.62, 0.0)), farg, tuple(x * (1 - flack) for x in L)); f = m.mix(m.ramp(m.brus(m.skala(c, (6, 6, .7)), 1, 6, .6), (.6, 0.0), (.85, .5 * flack)), f, tuple(x * .3 for x in L))
    return m.ut(m.p(f, .85, normal=m.bump(m.math('ADD', n2, n), bump, .01), spec=.25))
@en
def tegel(farg1='#3b2a24', farg2='#241a17', fog='#15110f', axel='x', malad=0):
    m = M('tegel'); p = m.n('SeparateXYZ', i={0: pos(m)}).outputs; v = m.n('CombineXYZ', i={0: p[0 if axel == 'x' else 1], 1: p[2], 2: 0}).outputs[0]
    t = m.n('TexBrick', i={'Vector': v, 'Color1': farg1, 'Color2': farg2, 'Mortar': fog, 'Scale': 1.0, 'Mortar Size': .006, 'Mortar Smooth': .3, 'Bias': -.1, 'Brick Width': .25, 'Row Height': .075}); c = pos(m); n = m.brus(c, 7, 8, .65)
    f = m.mix(1.0, t.outputs[0], m.ramp(n, (.25, .45), (.75, 1.5)), 'MULTIPLY'); return m.ut(m.p(f, .88, normal=m.bump(m.math('ADD', m.math('MULTIPLY', t.outputs[1], -1.0), m.math('MULTIPLY', n, .5)), .7, .012), spec=.25))
@en
def scengolv():
    """Svartmålade plankor, nötta till trä där folk går"""
    m = M('golv'); c = m.co(); w = pos(m); oi = m.n('ObjectInfo').outputs['Random']; v = m.n('VectorMath', operation='SCALE', i={0: (17, 9, 3)}); m.satt(v.inputs['Scale'], oi); a = m.n('VectorMath', operation='ADD'); m.satt(a.inputs[0], c); m.satt(a.inputs[1], v.outputs[0]); c = a.outputs[0]
    adr = m.brus(m.skala(c, (18, 1.2, 18)), 1, 7, .62, .8); tr = m.ramp(adr, (.3, '#2a170c'), (.5, '#5c3a20'), (.72, '#8a6238')); tr = m.mix(1.0, tr, m.ramp(oi, (0, .6), (1, 1.15)), 'MULTIPLY')
    p = m.n('SeparateXYZ', i={0: w}).outputs; r2 = m.math('SQRT', m.math('ADD', m.math('POWER', p[0], 2.0), m.math('POWER', m.math('MULTIPLY', m.math('SUBTRACT', p[1], .4), .8), 2.0)))
    slit = m.math('ADD', m.ramp(m.math('DIVIDE', r2, 6.0), (.1, .30), (.75, 0.0)), m.math('MULTIPLY', m.brus(w, 1.7, 6, .65), .55)); slit = m.math('ADD', slit, m.math('MULTIPLY', adr, .3))
    mask = m.ramp(slit, (.5, 0.0), (.68, 1.0)); f = m.mix(mask, '#17120f', tr); f = m.mix(m.math('MULTIPLY', m.ramp(m.brus(w, 40, 6, .75), (.55, 0.0), (.8, 1.0)), .35), f, '#9b8a75')
    rep = m.ramp(m.brus(m.skala(w, (3, 40, 1), (0, 0, .5)), 1, 5, .6), (.66, 0.0), (.7, 1.0)); f = m.mix(m.math('MULTIPLY', rep, .3), f, '#a08a70')
    return m.ut(m.p(f, m.math('ADD', .32, m.math('MULTIPLY', m.brus(w, 5, 5), .4)), normal=m.bump(m.math('ADD', adr, m.math('MULTIPLY', rep, -.4)), .3, .004), spec=.4))
@en
def spegel(alder=.5):
    """Gammalt spegelglas: fläckar och svärta mot kanterna"""
    m = M('spegel'); c = m.co('Generated'); s = m.n('SeparateXYZ', i={0: c}).outputs; o = m.co()
    ex = m.math('MINIMUM', s[0], m.math('SUBTRACT', 1.0, s[0])); ez = m.math('MULTIPLY', m.math('MINIMUM', s[2], m.math('SUBTRACT', 1.0, s[2])), 2.2); e = m.math('MINIMUM', ex, ez)
    n = m.brus(o, 9, 8, .7, .6); k = m.math('ADD', e, m.math('MULTIPLY', m.math('SUBTRACT', n, .5), .35)); kant = m.ramp(k, (.0, 1.0), (.085, 0.0)); prick = m.ramp(m.brus(o, 46, 5, .7), (.70, 0.0), (.76, 1.0)); prick = m.math('MULTIPLY', prick, m.ramp(n, (.45, 0.0), (.6, 1.0)))
    f = m.math('MULTIPLY', m.math('MAXIMUM', kant, prick), alder, klamp=True); q = m.mix(f, '#dcd8cc', '#4a3a26'); return m.ut(m.p(q, m.math('ADD', .015, m.math('ADD', m.math('MULTIPLY', f, .5), m.math('MULTIPLY', m.ramp(m.brus(o, 2, 5), (.45, 0.0), (.8, .1)), .5))), 1.0))
@en
def lader(farg='#4a1c16', r=.42):
    m = M('lader'); c = m.co(); v = m.n('TexVoronoi', feature='DISTANCE_TO_EDGE', i={'Vector': c, 'Scale': 90}).outputs[0]; n = m.brus(c, 5, 6, .6); L = lin(farg)
    return m.ut(m.p(m.mix(n, tuple(x * .5 for x in L), tuple(min(1, x * 1.5) for x in L)), m.math('ADD', r - .1, m.math('MULTIPLY', n, .3)), normal=m.bump(m.math('ADD', m.ramp(v, (0, 0.0), (.15, 1.0)), n), .3, .002)))
@en
def plast(farg='#dfe6ea'):
    """Tunn klar påse"""
    m = M('plast'); n = m.brus(m.co(), 7, 6, .6, 1.2); nb = m.bump(n, .9, .02); g = m.n('BsdfGlossy', i={'Color': farg, 'Roughness': .07}); m.satt(g.inputs['Normal'], nb); t = m.n('BsdfTransparent', i={'Color': '#eef1f2'}); fr = m.n('Fresnel', i={'IOR': 1.45}); m.satt(fr.inputs['Normal'], nb)
    x = m.n('MixShader'); m.satt(x.inputs[0], m.math('ADD', m.math('MULTIPLY', fr.outputs[0], .8), .02)); m.satt(x.inputs[1], t.outputs[0]); m.satt(x.inputs[2], g.outputs[0]); return m.ut(x.outputs[0])

# ---------- Geometri ----------
def vald(os_):
    bpy.ops.object.select_all(action='DESELECT')
    for o in os_: o.select_set(True)
    bpy.context.view_layer.objects.active = os_[0]
def samla(os_, namn='grupp', origo=(0, 0, 0)):
    """Slår ihop objekt (med modifierare) till ett nät med origo i världens nollpunkt"""
    os_ = [o for o in os_ if o]; bpy.context.view_layer.update()
    for o in os_:
        if o.data.users > 1: o.data = o.data.copy()
    vald(os_); bpy.ops.object.convert(target='MESH'); vald(os_); bpy.ops.object.join(); o = bpy.context.view_layer.objects.active; o.name = namn
    if o.data.uv_layers: o.data.uv_layers.active_index = 0; o.data.uv_layers[0].active_render = True
    bpy.context.view_layer.update(); o.data.transform(Matrix.Translation(-Vector(origo)) @ o.matrix_world); o.matrix_world = Matrix.Translation(origo); return o
def inst(o, p, rot=(0, 0, 0), k=1):
    q = bpy.data.objects.new(o.name, o.data); bpy.context.collection.objects.link(q); return lagg(q, p, rot, k)
def skylt(b_, h, p, namn, rot=(0, 0, 0), tjock=.004, boj=0, mat=None, **k): return kort(b_, h, p, mat or tryck(namn, **k), rot, tjock, boj)
def drape(p0, p1, z0, z1, veck, amp, mat, nz=26, fro=1, golv=.0, samlad=None, tjock=0):
    """Hängande tyg från p0 till p1. samlad=(z, k) drar ihop tyget mot p0 vid höjden z"""
    r = random.Random(fro); p0, p1 = Vector((*p0, 0)), Vector((*p1, 0)); d = p1 - p0; L = d.length; t = d.normalized(); n = Vector((-t.y, t.x, 0)); nx = max(8, int(veck * 14)); f1, f2, f3 = r.random() * 9, r.random() * 9, r.random() * 9; vs = []; fs = []
    for j in range(nz + 1):
        w = j / nz; z = z1 + (z0 - z1) * w
        for i in range(nx + 1):
            u = i / nx; fas = 2 * pi * veck * u + .9 * noise.noise((u * 5 + f1, w * 1.3, f2)) * 2; A = amp * (.55 + .45 * w) * (.7 + .6 * noise.noise((u * 7 + f3, w * .8, 0)) + .3)
            o = A * (math.sin(fas) + .28 * math.sin(2.1 * fas + f2)); uu = u + .12 / veck * math.cos(fas) * w
            if samlad: zz, k = samlad; g = math.exp(-((z - zz) / 1.1) ** 2) if z > zz else math.exp(-((z - zz) / 2.2) ** 2); uu *= 1 - k * g; o *= 1 + .5 * g
            q = p0 + t * (uu * L) + n * (o + (golv * w ** 14 * r.uniform(.5, 1))); vs.append((q.x, q.y, z + .015 * noise.noise((u * 9, 0, f1)) * w))
    for j in range(nz):
        for i in range(nx): a = j * (nx + 1) + i; fs.append((a, a + 1, a + nx + 2, a + nx + 1))
    o = obj(vs, fs, mat)
    if tjock: mod(o, 'SOLIDIFY', thickness=tjock)
    return o
def list_(p0, p1, prof, mat):
    """Profillist mellan två punkter. prof = [(ut, upp)...], ut är åt vänster sett längs riktningen"""
    p0, p1 = Vector(p0), Vector(p1); t = (p1 - p0).normalized(); n = Vector((-t.y, t.x, 0)); vs = [p + n * a + Vector((0, 0, z)) for p in (p0, p1) for a, z in prof]; k = len(prof)
    return obj(vs, [(i, i + 1, k + i + 1, k + i) for i in range(k - 1)], mat, mjuk=False)
def ram(b_, h, br, dj, mat, p=(0, 0, 0), rot=(0, 0, 0), prof=None):
    """Ram med profil i xz-planet, framsidan mot -y"""
    prof = prof or [(0, 0), (.0, .7), (.12, 1), (.3, .82), (.42, .55), (.62, .62), (.78, .5), (.9, .62), (1, .35), (1, 0)]; vs = []; fs = []; k = len(prof)
    for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        for u, d in prof: q = 1 - u; vs.append((sx * (b_ / 2 + q * br), -d * dj, sz * (h / 2 + q * br)))
    for s in range(4):
        for i in range(k - 1): a = s * k + i; c = ((s + 1) % 4) * k + i; fs.append((a, c, c + 1, a + 1))
    return lagg(ratt_platt(obj(vs, fs, mat, mjuk=False)), p, rot)
def ratt_platt(o):
    q = bmesh.new(); q.from_mesh(o.data); bmesh.ops.recalc_face_normals(q, faces=q.faces); q.to_mesh(o.data); q.free(); return o
def klot(r, p, mat, k=(1, 1, 1), brusa=0, seg=24, rot=(0, 0, 0)):
    n = seg // 2; pr = [(r * math.sin(pi * i / n), -r * math.cos(pi * i / n)) for i in range(n + 1)]; pr[0] = (0, -r); pr[-1] = (0, r)
    f = (lambda x, y, z, a: tuple(c * (1 + brusa * noise.noise((x / r * 1.7 + p[0], y / r * 1.7, z / r * 1.7))) for c in (x, y, z))) if brusa else None
    return lagg(svarv(pr, mat, seg, 0, f), p, rot, k)

ROM = {1: 'I', 2: 'II', 3: 'III', 4: 'IV', 5: 'V', 6: 'VI', 7: 'VII'}
def svard(nr, L=.80, blodig=False):
    """Fenixsvärdet: klingan längs +x, fästet mot -x, sköldar med romersk siffra mot ±y"""
    g = guld(.35); st = stal(.16); vs = []; fs = []; N = 14
    for i in range(N + 1):
        t = i / N; w = .021 * (1 - .35 * t) if t < .9 else .021 * .685 * max(0, (1 - (t - .9) / .1)) ** .8; h = .0042 * (1 - .4 * t); x = .02 + L * t
        vs += [(x, 0, w), (x, h * .75, w * .35), (x, h * .55, 0), (x, h * .75, -w * .35), (x, 0, -w), (x, -h * .75, -w * .35), (x, -h * .55, 0), (x, -h * .75, w * .35)]
    for i in range(N):
        for k in range(8): fs.append((i * 8 + k, i * 8 + (k + 1) % 8, i * 8 + 8 + (k + 1) % 8, i * 8 + 8 + k))
    if blodig:
        m = M('klinga'); c = m.co(); n = m.brus(c, 24, 6, .6); x = m.n('SeparateXYZ', i={0: c}).outputs[0]; k = m.ramp(m.math('ADD', x, m.math('MULTIPLY', n, .10)), (.68, 0.0), (.70, 1.0)); fl = m.math('MULTIPLY', k, m.ramp(m.brus(m.skala(c, (6, 60, 60)), 1, 5), (.32, .25), (.5, 1.0)))
        st = m.ut(m.p(m.mix(fl, '#c9ccd0', '#2c0705'), m.math('ADD', .14, m.math('MULTIPLY', fl, .45)), m.math('SUBTRACT', 1.0, fl)))
    o = [obj(vs, fs, st, mjuk=False)]
    o.append(ror([(.035, 0, .115), (.012, 0, .095), (0, 0, .05), (0, 0, 0), (0, 0, -.05), (.012, 0, -.095), (.035, 0, -.115)], lambda t: .0075 - .002 * math.sin(pi * t), g, 14, 6))
    for z in (-1, 1): o.append(klot(.0135, (.038, 0, z * .121), g))
    o.append(ror([(-.044, 0, 0), (-.08, 0, 0), (-.13, 0, 0), (-.15, 0, 0)], lambda t: .0125 + .0035 * math.sin(pi * t), lader('#2a0f10'), 20, 6))
    tr = massing(.3); o.append(ror([(-.046 - .102 * i / 96, (.0142 + .0033 * math.sin(pi * i / 96)) * math.cos(i * .72), (.0142 + .0033 * math.sin(pi * i / 96)) * math.sin(i * .72)) for i in range(97)], .0011, tr, 6, 1))
    for x in (-.044, -.151): o.append(cyl(.0165, .007, (x - .0035, 0, 0), g, (0, 90, 0), 28, .002))
    o.append(klot(.021, (-.172, 0, 0), g, (.9, 1, 1))); o.append(klot(.007, (-.194, 0, 0), g))
    em = M('emalj'); em = em.ut(em.p('#f1e7cf', .28, **{'Coat Weight': .4})); sv = enkel('#160d0b', .4); F = b.snitt('playfair-display', 700)
    for s in (-1, 1):
        o.append(lagg(svarv([(0, 0), (.040, 0), (.043, .003), (.043, .011), (.040, .0145), (.0365, .0145), (.035, .0125), (0, .0125)], g, 48, 0), (0, 0, 0), (90 if s < 0 else -90, 0, 0)))
        o.append(cyl(.0350, .001, (0, s * .0123, 0), em, (90 if s < 0 else -90, 0, 0), 48, .0002))
        t = bokstav(ROM[nr], .058, .0008, F, sv); br = t.dimensions.x; q = min(1, .058 / max(br, 1e-3)); lagg(t, (0, s * .0137, 0), (90, 0, 0 if s < 0 else 180), (q, min(1, q * 1.12), 1)); o.append(t)
    return samla(o, 'svard-' + ROM[nr])

def tangentbord(vita=52, ner=(), slitna=True):
    """Tangenter, framkant vid y=0, mitt på x=0, ovansida z=0"""
    m = M('elfenben'); c = m.co(); oi = m.n('ObjectInfo').outputs['Random']; n = m.brus(c, 12, 5)
    v = m.ut(m.p(m.mix(n, '#d9cba6', '#f2e8cf'), .22, normal=m.bump(m.brus(m.skala(c, (30, 3, 3)), 1, 4), .06, .001), **{'Coat Weight': .3})); s = enkel('#0d0c0c', .22); bw = .0232; os_ = []
    for i in range(vita):
        x = (i - vita / 2 + .5) * bw; d = i in ner; o = lada(bw - .0011, .148, .020, (0, 0, 0), v, .0014); me = [o]; lagg(o, (x, .074, -.010 - (.005 if d else 0)), (-3.8 if d else 0, 0, 0)); os_.append(o)
        if i % 7 not in (1, 4) and i < vita - 1: d = -i - 1 in ner; os_.append(lagg(svart_tangent(s), (x + bw / 2, .100, .0005 - (.004 if d else 0)), (-3 if d else 0, 0, 0)))
    return samla(os_, 'tangenter')
def svart_tangent(mat):
    a, c, L, h = .0055, .0042, .048, .012; return ratt_platt(obj([(-a, -L, 0), (a, -L, 0), (a, L, 0), (-a, L, 0), (-c, -L + .007, h), (c, -L + .007, h), (c, L, h), (-c, L, h)], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mat, mjuk=False))

def piano(trae, lucka=None, ner=(), ljusstakar=True, notst=True, fall='oppen'):
    """Upprättstående piano, klaviatur mot -y, bredd 1,50. lucka=None vanligt, 0 stängd och 1 öppen skjutlucka till spelmekanismen."""
    o = []; B = 1.50; T = trae; g = massing(.25); sv = enkel('#0a0808', .7)
    for s in (-1, 1):
        o.append(lada(.045, .36, 1.26, (s * (B / 2 - .0225), .13, .63), T, .008)); o.append(lada(.045, .30, .16, (s * (B / 2 - .0225), -.18, .665), T, .012))
        o.append(lagg(svarv([(0, 0), (.040, 0), (.040, .03), (.022, .06), (.030, .10), (.036, .22), (.026, .36), (.020, .45), (.036, .49), (.038, .54), (0, .54)], T, 40, 5), (s * (B / 2 - .055), -.265, .045))); o.append(lada(.09, .62, .05, (s * (B / 2 - .045), -.02, .025), T, .01))
    o.append(lada(B, .02, 1.2, (0, .30, .62), T, .004)); o.append(lada(B - .09, .02, .46, (0, .02, .33), T, .004)); o.append(lada(B - .09, .33, .04, (0, .16, .02), T, .004))
    for x, w in ((-.36, .52), (.36, .52)): o.append(ram(w, .28, .025, .014, T, (x, .010, .33)))
    o.append(lada(B - .02, .40, .035, (0, -.15, .60), T, .008)); o.append(lada(B - .10, .025, .045, (0, -.300, .640), T, .006))
    for s in (-1, 1): o.append(lada(.095, .16, .045, (s * .6525, -.215, .650), T, .006))
    tb = tangentbord(52, ner); lagg(tb, (0, -.283, .672)); o.append(tb); o.append(lada(1.21, .006, .006, (0, -.137, .674), enkel('#7d1a1c', .95), .001))
    # klafflock, lutat bakåt, med märke
    lo = lada(B - .10, .014, .125, (0, -.092, .745), T, .005, (-14, 0, 0)); o.append(lo); m = M('marke'); t = m.n('TexImage', image=bild('pianomarke', False)); m.satt(t.inputs[0], m.co('UV')); tr = m.n('BsdfTransparent'); mx = m.n('MixShader'); m.satt(mx.inputs[0], t.outputs[0]); m.satt(mx.inputs[1], tr.outputs[0]); m.satt(mx.inputs[2], m.p('#d6a94c', .3, .9)); m.ut(mx.outputs[0])
    o.append(kort(.34, .062, (0, -.1005, .748), m.m, (90 - 14, 0, 0), 0)); o.append(ror([(-(B / 2 - .06), -.062, .815), (B / 2 - .06, -.062, .815)], .010, T, 12, 1)); o.append(ror([(-(B / 2 - .055), -.066, .806), (B / 2 - .055, -.066, .806)], .0035, g, 8, 1))
    # övre framstycke
    y0, z0, z1 = -.045, .82, 1.225
    if lucka is None:
        o.append(lada(B - .09, .018, z1 - z0, (0, y0, (z0 + z1) / 2), T, .004))
        for x, w in ((-.50, .30), (0, .56), (.50, .30)): o.append(ram(w, .27, .022, .013, T, (x, y0 - .009, 1.02)))
    else:
        for s in (-1, 1): o.append(lada(.375, .018, z1 - z0, (s * .5175, y0, (z0 + z1) / 2), T, .004)); o.append(ram(.25, .27, .022, .013, T, (s * .5175, y0 - .009, 1.02)))
        o.append(lada(.66, .018, .055, (0, y0, 1.198), T, .003)); o.append(lada(.66, .018, .045, (0, y0, .842), T, .003)); o.append(ram(.64, .29, .018, .012, g, (0, y0 - .008, 1.02)))
        for s in (-1, 1):
            q = lada(.325, .010, .285, (s * (.1625 + (.300 if lucka else 0)), y0 + (.012 if lucka else .001), 1.02), T, .003); o.append(q)
            if not lucka: o.append(ram(.24, .20, .014, .008, T, (s * .1625, y0 - .004, 1.02))); o.append(klot(.009, (s * .030, y0 - .014, 1.02), g))
        o += mekanism(g, y0)
    if notst: o.append(lada(.70, .012, .030, (0, y0 - .045, .868 if lucka is None else .815), T, .004)); o.append(lada(.70, .055, .010, (0, y0 - .028, .855 if lucka is None else .800), T, .003))
    o.append(lada(B + .05, .42, .022, (0, .115, 1.272), T, .009)); o.append(lada(B + .02, .39, .018, (0, .12, 1.252), T, .005))
    for x in (-.05, .05): o.append(ror([(x, .0, .10), (x, -.05, .098), (x, -.11, .085), (x, -.145, .075)], lambda t: .009 + .006 * t, g, 12, 6))
    o.append(lada(.24, .008, .09, (0, .006, .10), g, .003))
    if ljusstakar:
        for s in (-1, 1):
            o.append(lagg(svarv([(0, 0), (.03, 0), (.026, .008), (.010, .014), (0, .016)], g, 32, 4), (s * .50, y0 - .008, 1.02), (90, 0, 0))); o.append(ror([(s * .50, y0 - .015, 1.02), (s * .52, y0 - .06, .99), (s * .56, y0 - .085, 1.0), (s * .57, y0 - .09, 1.03)], .005, g, 10, 8))
            o.append(lagg(svarv([(0, 0), (.028, .004), (.030, .010), (.012, .010), (.012, .035), (0, .035)], g, 32, 0), (s * .57, y0 - .09, 1.03))); o.append(lagg(svarv([(0, 0), (.0100, 0), (.0102, .09), (.008, .094), (.004, .090), (0, .090)], enkel('#e9dcc0', .5, **{'Subsurface Weight': .3}), 24, 0), (s * .57, y0 - .09, 1.05)))
    return samla(o, 'piano')
def mekanism(g, y0):
    """Spelmekanismen bakom skjutluckan: två spolar, papper och en rad små hål i mässing"""
    o = []; mork = tra('#1b0e08', '#33200f', 1.2); y = y0 + .10; o.append(lada(.66, .012, .33, (0, y + .10, 1.02), mork, .002))
    for z in (1.17, .87): o.append(lada(.66, .15, .012, (0, y + .02, z), mork, .002))
    for s in (-1, 1): o.append(lada(.012, .15, .30, (s * .326, y + .02, 1.02), mork, .002))
    pm = M('rulle'); t = pm.n('TexImage', image=bild('pianorulle', False)); mp = pm.skala(pm.co('UV'), (1, .28, 1), flytt=(0, .3, 0)); pm.satt(t.inputs[0], mp); pp = pm.p(pm.mix(pm.brus(pm.co(), 6, 4), '#d8c79c', '#efe2c0'), .75); pm.ut(pm.p(pm.mix(t.outputs[0], '#0a0705', pm.mix(pm.brus(pm.co(), 6, 4), '#cdb988', '#efe2c0')), .75))
    papp = pm.m; sid = enkel('#d9c79c', .8)
    for z, r in ((1.115, .036), (.918, .020)):
        o.append(cyl(r, .29, (-.145, y + .02, z), sid, (0, 90, 0), 48, .001)); 
        for s in (-1, 1): o.append(cyl(.044, .004, (s * .150 - .002, y + .02, z), g, (0, 90, 0), 48, .001)); o.append(cyl(.008, .17, (s * .235 - .085, y + .02, z), stal(.25), (0, 90, 0), 20, .001))
    P = [(y + .02 - .030, 1.135), (y + .02 - .0365, 1.112), (y - .022, 1.08), (y - .026, 1.045), (y - .028, 1.018), (y - .024, .99), (y - .006, .945), (y + .0005, .925), (y + .004, .908)]; q = kurva(P, 6); n = len(q); vs = []; uv = []
    for i, (a, z) in enumerate(q):
        for u in (0, 1): vs.append(((u - .5) * .286, a, z)); uv.append((u, 1 - i / (n - 1)))
    pa = obj(vs, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], papp); L = pa.data.uv_layers.new()
    for p in pa.data.polygons:
        for li in p.loop_indices: L.data[li].uv = uv[pa.data.loops[li].vertex_index]
    o.append(pa); o.append(lada(.34, .022, .034, (0, y - .012, 1.018), g, .004)); hal = enkel('#080504', .8)
    o.append(lada(.325, .016, .010, (0, y - .021, 1.042), g, .002)); o.append(lada(.325, .016, .010, (0, y - .021, .994), g, .002))
    for i in range(22):  # slangar och bälgventiler på sidorna
        s = -1 if i < 11 else 1; k = i % 11; x = s * (.20 + .010 * k); o.append(ror([(x, y + .07, .885), (x, y + .03, .90 + .004 * k), (s * .185, y + .015, .96 + .004 * k), (s * .172, y + .01, 1.012)], .0034, enkel('#5b2a20', .6) if k % 3 else massing(.3), 8, 5))
    for s in (-1, 1): o.append(cyl(.026, .010, (s * .285, y - .035, 1.115), g, (90, 0, 0), 40, .002)); o.append(cyl(.012, .016, (s * .285, y - .035, 1.115), stal(.25), (90, 0, 0), 24, .002)); o.append(ror([(s * .285, y - .045, .90), (s * .285, y - .048, .95)], .005, g, 10, 1)); o.append(klot(.011, (s * .285, y - .048, .955), enkel('#141010', .25)))
    return o
def pall(sits, trae):
    """Rund skruvpall med stoppad sits"""
    o = [lagg(svarv([(0, .47), (.10, .47), (.165, .475), (.182, .495), (.178, .52), (.12, .545), (0, .55)], sits, 64, 6)), lagg(svarv([(0, .435), (.17, .435), (.178, .445), (.178, .468), (.168, .475), (0, .475)], trae, 64, 0)), cyl(.016, .17, (0, 0, .27), stal(.25), seg=28), lagg(svarv([(0, .20), (.045, .20), (.060, .22), (.050, .27), (.034, .31), (.030, .33), (0, .33)], trae, 40, 5)), klot(.012, (0, 0, .552), sits, (1, 1, .4))]
    for i in range(4): a = pi / 4 + i * pi / 2; c, s = math.cos(a), math.sin(a); o.append(ror([(c * .03, s * .03, .26), (c * .10, s * .10, .24), (c * .16, s * .16, .13), (c * .19, s * .19, .05), (c * .215, s * .215, .015)], lambda t: .019 - .006 * t, trae, 16, 8)); o.append(klot(.017, (c * .216, s * .216, .016), massing(.3)))
    for i in range(24): a = 2 * pi * i / 24; o.append(klot(.0045, (math.cos(a) * .180, math.sin(a) * .180, .490), massing(.3), seg=10))
    return samla(o, 'pall')

def telefon(mat, skiva='telefonskiva'):
    """Hustelefon i bakelit, front mot -y"""
    g = massing(.3); o = [ratt_platt(obj([(-.10, -.09, 0), (.10, -.09, 0), (.10, .08, 0), (-.10, .08, 0), (-.065, -.035, .10), (.065, -.035, .10), (.065, .06, .10), (-.065, .06, .10)], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mat, False))]; mod(o[0], 'BEVEL', width=.014, segments=4); v = math.degrees(math.atan2(.10, .055))
    o.append(lagg(cyl(.047, .008, seg=48, mat=stal(.2)), (0, -.0655, .050), (v, 0, 0))); q = kort(.080, .080, (0, -.0742, .0550), tryck(skiva, .4), (v, 0, 0), 0); o.append(q)
    for i in range(10): a = rad(-60 - i * 30); d = .0335; x, y_ = math.cos(a) * d, -math.sin(a) * d
    for s in (-1, 1): o.append(lada(.018, .05, .035, (s * .055, .012, .113), mat, .006))
    o.append(ror([(-.10, .012, .146), (-.05, .012, .160), (0, .012, .163), (.05, .012, .160), (.10, .012, .146)], .0125, mat, 18, 8))
    for s in (-1, 1): o.append(lagg(svarv([(0, 0), (.028, 0), (.031, .006), (.026, .024), (.014, .032), (0, .034)], mat, 36, 4), (s * .105, .012, .118), (0, s * 8, 0)))
    o.append(ror([(-.105 + .012 * math.cos(i * .9) - .0004 * i, .05 + .0016 * i, .10 * max(0, 1 - i / 30) + .008 + .008 * math.sin(i * .9)) for i in range(70)], .003, mat, 8, 2)); return samla(o, 'telefon')

# ---------- Efterarbete ----------
def grad(glans=.35, lyft=1.0, kontrast=.12, matt=1.06, pan=False, korn=1.0, varm=(1.02, 1.0, .97)):
    """Lätt glöd runt ljuskällor, kurva och filmkorn på färdig sRGB-bild"""
    def f(im):
        w, h = im.size; P = w // 8; q = im
        if pan: q = Image.new('RGB', (w + 2 * P, h)); q.paste(im, (P, 0)); q.paste(im.crop((w - P, 0, w, h)), (0, 0)); q.paste(im.crop((0, 0, P, h)), (w + P, 0))
        a = np.asarray(q, np.float32) / 255; hog = np.clip(a - .72, 0, 1) * 3.2; H = Image.fromarray((np.clip(hog, 0, 1) * 255).astype(np.uint8)); s = (w / 2 if pan else w) / 1000
        lj = sum(np.asarray(H.filter(ImageFilter.GaussianBlur(r * s)), np.float32) / 255 * v for r, v in ((5, .5), (16, .35), (45, .25)))
        a = 1 - (1 - a) * (1 - np.clip(lj * glans, 0, 1)); a = np.clip(a * np.array(varm, np.float32), 0, 1) ** (1 / lyft); a = a + kontrast * (a - .5) * 4 * a * (1 - a) * .5
        L = (a * [.2126, .7152, .0722]).sum(-1, keepdims=True); a = L + (a - L) * matt; r = np.random.default_rng(4); a = a + r.normal(size=(*a.shape[:2], 1)) * korn / 255 * (.4 + 1.2 * np.sqrt(np.clip(L, 0, 1)) * (1 - np.clip(L, 0, 1)))
        u = Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)); return u.crop((P, 0, P + w, h)) if pan else u
    return f
def valda():
    """--bara=pano,skapet-1 begränsar vilka bilder som görs"""
    v = next((a[7:] for a in sys.argv if a.startswith('--bara=')), None); return (lambda n: True) if v is None else (lambda n: n in v.split(','))
def dubbel(namn, v, h, mm=50, spp=160, efter=None, kvalitet=82):
    """Två stående halvor bredvid varandra i en bild (som ett uppslag i teknikerns pärm). v, h = (pos, mot)"""
    delar = []; W, H = (300, 450) if SNABB else (600, 900)
    for i, (p, m) in enumerate((v, h)):
        c, o = rum._kam(p); c.lens = mm; c.sensor_fit = 'HORIZONTAL'; o.rotation_euler = (Vector(m) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
        def f(im, i=i):
            if efter: im = efter(im)
            delar.append(im)
            if i == 0: return im
            u = Image.new('RGB', (W * 2, H), '#0c0a09'); u.paste(delar[0].crop((0, 0, W - 3, H)), (0, 0)); u.paste(delar[1].crop((3, 0, W, H)), (W + 3, 0)); return u
        rum._rendera(namn, W, H, 24 if SNABB else spp, kvalitet, f)
if '--skiss' in sys.argv and not getattr(rum, '_skiss', False):  # snabb koll av komposition, bara tillsammans med --snabb
    rum._skiss = True; _r = rum._rendera; rum._rendera = lambda n, w, h, spp, kv, ef: _r(n, int(w * .7), int(h * .7), 9, kv, ef)
