from sal import *
from sal import _g, _ihalig
from PIL import ImageDraw, ImageFont
W, H = 1200, 800
def skylt(n, pos, v):
    """Teknikerns gula sifferskylt"""
    im = Image.new('RGB', (300, 360), '#f2c314'); d = ImageDraw.Draw(im); d.text((150, 185), str(n), font=ImageFont.truetype(snitt('inter', 700), 270), fill='#111', anchor='mm'); m = tryck(im, f'skylt{n}', .45)
    R = Matrix.Translation(pos) @ Matrix.Rotation(rad(v), 4, 'Z')
    for s in (0, 180): q = kort(.09, .11, (0, 0, 0), m, tjock=.0015); q.matrix_world = R @ Matrix.Rotation(rad(s), 4, 'Z') @ Matrix.Translation((0, -.022, .053)) @ Matrix.Rotation(rad(74), 4, 'X')
def fritt(x, y):
    """Glesare zon i spridningen"""
    a, b = Vector((.62, -.62)), Vector((1.72, -1.02)); p = Vector((x, y)); t = max(0, min(1, (p - a).dot(b - a) / (b - a).length_squared)); return (p - (a + (b - a) * t)).length < .25
def stro(mat, n=230, kross=5200, fro=3, inom=None):
    g = np.random.default_rng(fro); random.seed(fro); lagda = []
    B = bitar(mat, n, fro)
    for o in sorted(B, key=lambda o: -max(o.dimensions)):
        Q = np.array([v.co[:] for v in o.data.vertices]); s = np.hypot(*Q.T[:2]).max(); s = np.linalg.norm(Q, axis=1).max()
        for _ in range(400):
            a = g.uniform(0, 2 * pi); d = .36 + g.exponential(.55) + g.random() * .25; x, y = d * math.cos(a), d * math.sin(a)
            if d < 4.2 and not (abs(x) < .28 + s and abs(y) < .28 + s) and not fritt(x, y) and all(math.hypot(x - u, y - v) > (s + r) * .82 for u, v, r in lagda): break
        else: o.location = (0, 0, -50); continue
        lagda.append((x, y, s)); lagg_ner(o, x, y, 0, uppat=g.random() < .4)
    S = smul(mat, 16, fro)
    for _ in range(kross):
        a = g.uniform(0, 2 * pi); d = .3 + g.exponential(.75); x, y = d * math.cos(a), d * math.sin(a); k = min(.028, .002 + g.exponential(.0042))
        if (abs(x) < .3 and abs(y) < .3) or fritt(x, y) or d > 4.5: continue
        kopia(S[g.integers(len(S))], (x, y, k * .3), (g.uniform(-25, 25), g.uniform(-25, 25), g.uniform(0, 360)), k)
    return S
def pa_podiet(mat, h, S, fro=8):
    g = np.random.default_rng(fro); random.seed(fro); B = bitar(mat, 170, fro); B.sort(key=lambda o: max(o.dimensions)); n = 0
    lagda = []
    for o in B:
        s = max(o.dimensions) / 2
        if n < 9 and s > .018:
            for _ in range(60):
                a = g.uniform(0, 2 * pi); d = .165 + s + g.random() * .06; x, y = d * math.cos(a), d * math.sin(a)
                if max(abs(x), abs(y)) < .25 and all(math.hypot(x - u, y - v) > s + r for u, v, r in lagda): lagda.append((x, y, s)); lagg_ner(o, x, y, h); n += 1; break
            else: o.location = (0, 0, -50)
        else: o.location = (0, 0, -50)
    for _ in range(130):
        a = g.uniform(0, 2 * pi); d = .13 + g.random() * .13; k = min(.012, .002 + g.exponential(.0022)); x, y = d * math.cos(a), d * math.sin(a)
        if max(abs(x), abs(y)) < .255: kopia(S[g.integers(len(S))], (x, y, h + k * .3), (g.uniform(-25, 25), g.uniform(-25, 25), g.uniform(0, 360)), k)
def vitrin(x, z, b=.86, h=1.02, d=.24):
    """Litet låst vitrinskåp på väggen: fyra hyllor, sju glas på varje"""
    tr = tra('#2b1a10', '#4f321f', 3, 'z', .35); y = 3.6; bak = enkel('#3a3128', .8); g = random.Random(7)
    lada(b, .02, h, (x, y - .01, z + h / 2), bak, .001)
    for s in (-1, 1): lada(.03, d, h, (x + s * (b / 2 - .015), y - d / 2, z + h / 2), tr, .003)
    for q in (0, h): lada(b + .05, d + .03, .035, (x, y - d / 2, z + q), tr, .006)
    for s in (-1, 1):
        for u in (.02, b / 2 - .02): lada(.035, .02, h - .04, (x + s * u, y - d - .008, z + h / 2), tr, .003)
        for q in (.03, h - .03): lada(b / 2, .02, .045, (x + s * b / 4, y - d - .008, z + q), tr, .003)
    cyl(.012, .006, (x + .02, y - d - .018, z + h * .5), enkel('#b08d4a', .3, 1), (90, 0, 0), 24)
    fa = [_g(c, k) for c, k in (('#d9ebe4', 4), ('#c9dcb0', 60), ('#d3e0c4', 40))]
    pr = [[(.018, 0), (.022, .004), (.024, .05), (.03, .1)], [(.02, 0), (.022, .006), (.04, .03), (.045, .05)], [(.02, 0), (.03, .02), (.034, .06), (.016, .1), (.022, .13)], [(.026, 0), (.034, .03), (.012, .1), (.018, .14)]]
    for i in range(4):
        zz = z + .03 + i * (h - .04) / 4
        if i: lada(b - .06, d - .04, .012, (x, y - d / 2, zz), tr, .002)
        for k in range(7): o = svarv(_ihalig(g.choice(pr), .003), g.choice(fa), 32, 4); o.location = (x - b / 2 + .08 + k * (b - .16) / 6, y - d / 2 + g.uniform(-.02, .03), zz + .0075)
    r = M('skiva'); t = r.n('BsdfTransparent', i={'Color': '#e8f0ec'}); gs = r.n('BsdfGlossy', i={'Roughness': .0}); fr = r.n('Fresnel', i={'IOR': 1.5}); mx = r.n('MixShader'); r.satt(mx.inputs[0], fr.outputs[0]); r.satt(mx.inputs[1], t.outputs[0]); r.satt(mx.inputs[2], gs.outputs[0]); q = yta(-b / 2, b / 2, 0, h, 0, r.ut(mx.outputs[0])); q.matrix_world = Matrix.Translation((x, y - d - .006, z)) @ Matrix.Rotation(rad(90), 4, 'X')
def salen(ljusstyrka=1):
    golv(-5, 5, -4, 3.7); h = podium(); yta(-6, 6, 0, 3.4, 0, puts('#b9ae9c')).matrix_world = Matrix.Translation((0, 3.6, 0)) @ Matrix.Rotation(rad(90), 4, 'X'); lada(12, .03, .14, (0, 3.585, .07), enkel('#3b342c', .6), .004)
    ek = tra('#5a3d22', '#9a7146', 2, 'x', .5); j = enkel('#161514', .5, .8); S = samling()
    for n, z in (('A', 1.72), ('B', 1.02)): hylla(n, S, -2.15, 3.0, 3.6, z, ek, j)
    vitrin(1.95, 1.0)
    lada(12, .2, .24, (0, 1.4, 2.95), tra('#2a1c12', '#5a3f28', 1, 'x', .7), .02); return h
def kor():
    ny(W, H, 220, 18, clamp=60); varld('#0b0a09', 1); h = salen()
    m = glas('#d0e8de', 2, skugga=.45); lagg(bottenplatta(m), (0, 0, h + .0012), (0, 0, 30)); S = stro(m); pa_podiet(m, h, S)
    skylt(1, (-.82, .06, 0), -14); skylt(2, (1.02, .1, 0), 8); skylt(3, (-1.25, .8, 0), -6); skylt(4, (.19, .19, h), 6)
    for x in (-1.9, -.4, 1.1, 2.4): ljus('SPOT', (x, 2.5, 2.8), (x, 3.5, 1.3), 12, '#ffd2a0', .04, vinkel=66, mjuk=.9)
    ljus('SPOT', (-.6, .8, 2.8), (0, 0, h), 60, '#ffd9ae', .04, vinkel=44, mjuk=.6)
    for x in (-1.2, 0, 1.2): ljus('AREA', (x, -.3, 2.9), (x, -.3, 0), 5, '#f4f0ff', .1, 3.4, syns=False)
    k = Vector((-.5, -2.5, 1.66)); ljus('AREA', k + Vector((.12, .02, .2)), (.15, .3, .62), 150, '#eef3ff', .10, syns=False, spridning=110)
    kamera(k, (.03, .4, .80), 32, (0, -.1, h), 6.3, roll=.6)
    a = rendera('foto-kristallsalen'); efter(a, 'foto-kristallsalen', W, H, exp=1.25, vit=5, glans=.06, glans_s=9, vinj=.55, korn=.013, kontrast=.16)
