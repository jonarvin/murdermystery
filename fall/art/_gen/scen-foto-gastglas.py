from bas import *
from PIL import ImageDraw, ImageFont
W, H = 1400, 800
# (bokstav, höjd, radie, skevhet, vridning, band)
SKALAR = [
    ('I', .80, .455, .010, 0, []),
    ('S', .72, .47, .030, 40, []),
    ('C', .76, .44, .022, 80, []),
    ('M', .75, .46, .018, 200, [(-2.15, .075, 1, .9, .16), (-1.3, .08, 1, 1.0, .10), (-.45, .075, 1, .85, .2), (.15, .075, 1, .9, .12), (1.0, .075, 1, .8, .15), (2.0, .08, 1, .85, .12)]),
    ('F', .69, .475, .055, 20, [(-2.6, .19, 1, 1.0, .30), (-1.72, .25, 1, 1.15, .26), (-.72, .17, 1, .95, .34), (.1, .25, 1, 1.05, .25), (1.0, .22, 1, 1.0, .3), (2.1, .2, 1, 1.1, .22)]),
    ('O', .78, .45, .008, 130, []),
]
TON2 = np.array([.006, .035, .20])

def skalglas():
    m = M('skal'); a = m.n('Attribute', attribute_name='massa'); g = m.n('BsdfPrincipled', i={'Base Color': a.outputs[0], 'Roughness': 0.0, 'IOR': 1.52, 'Transmission Weight': 1.0}); m.ut(g.outputs[0])
    m.ut(m.n('VolumeAbsorption', i={'Color': '#d8ece4', 'Density': .10}).outputs[0], 'Volume'); return m.m

def skal(b, h, R, skev, vrid, band, x, mat, matt_):
    yttre = [(0, 0), (.24, 0), (.325, .012), (.345, .05), (.32, .10), (.22, .135), (.165, .165), (.20, .215), (R * .76, .33), (R * .95, .49), (R * .99, h * .8), (R, h - .035), (R * .975, h)]
    inre = [(R * .905, h - .02), (R * .875, h * .8), (R * .80, .54), (R * .58, .405), (R * .28, .35), (0, .34)]
    r0 = random.Random(ord(b)); f1, f2 = r0.random() * 6, r0.random() * 6
    def form(x_, y, z, a):
        t = max(0, z - .15) / h; k = 1 + skev * t * 1.3 * math.sin(2 * a + f1) + skev * .5 * t * math.sin(3 * a + f2)
        return (x_ * k + skev * t * t * 1.2 * math.cos(f2), y * k, z + skev * 1.6 * t * (x_ * math.cos(f1) + y * math.sin(f1)) / R * .6)
    o = svarv(yttre + inre, mat, 900 if not SNABB else 192, 14 if SNABB else 24, form)
    v = np.array([q.co[:] for q in o.data.vertices]); a = np.arctan2(v[:, 1], v[:, 0]); z = v[:, 2]; r = np.hypot(v[:, 0], v[:, 1]); f = np.zeros(len(v)); lager = ss(0, .10, np.minimum(r / R, 1))
    for i, (a0, br, st, tw, sv) in enumerate(band):
        c = a0 + tw * 2.0 * (z - .15) / h + sv * np.sin(z * 9 + i * 2.1) + .35 * sv * np.sin(z * 23 + i)
        d = np.abs((a - c + pi) % (2 * pi) - pi) * np.maximum(r, .16) / R
        b_ = br * (.75 + .45 * np.sin(z * 7 + i * 1.7)); f = np.maximum(f, st * (1 - ss(b_ * (.74 if br < .1 else .55), b_ * 1.12, d)))
        for s in (-1, 1): f = np.maximum(f, .55 * (1 - ss(.008, .03, np.abs(d - b_ * (1.75 + .3 * np.sin(z * 11 + s))))) * (br > .1))
    f = f * lager; f[z < .10] = f[z < .10] * .4
    k = 1 - f[:, None] * (1 - TON2); at = o.data.color_attributes.new('massa', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.hstack([k, np.ones((len(k), 1))]).astype(np.float32).ravel())
    lagg(o, (x, 0, 0), (0, 0, vrid if not band else 0))
    # Sigill: plattryckt droppe som sitter på fotens framkant och lutar mot betraktaren
    s = svarv([(0, 0), (.13, 0), (.20, .025), (.228, .075), (.222, .118), (.196, .135), (.175, .126), (.165, .108), (.15, .103), (0, .102)], None, 96, 8, lambda x_, y, z, a_: (x_ * (1 + .035 * math.sin(a_ * 2 + f1)), y * (1 + .03 * math.sin(a_ * 3 + f2)), z)); s.data.materials.append(matt_[0])
    M_ = Matrix.Translation((x, -.30, .10)) @ Matrix.Rotation(rad(44), 4, 'X') @ Matrix.Rotation(rad(r0.uniform(-5, 5)), 4, 'Z'); s.matrix_world = M_
    t = bokstav(b, .315, .05, snitt('source-serif-4', 700), matt_[1], .006); t.matrix_world = M_ @ Matrix.Translation((0, 0, .118))

def linjal():
    s = 60; L = 30; im = Image.new('RGB', (L * s + 80, 190), '#f3f3ee'); d = ImageDraw.Draw(im); f = ImageFont.truetype(snitt('inter', 700), 36)
    for i in range(L * 10 + 1): x = 40 + i * s / 10; d.rectangle([x - 1.4, 0, x + 1.4, 62 if i % 10 == 0 else 44 if i % 5 == 0 else 28], fill='#111')
    for i in range(L + 1): d.text((40 + i * s, 92), str(i), font=f, fill='#111', anchor='mm')
    for i in range(L): d.rectangle([40 + i * s, 140 if i % 2 else 158, 40 + (i + 1) * s, 158 if i % 2 else 176], fill='#111')
    d.rectangle([40, 140, 40 + L * s, 176], outline='#111', width=2); return im
def etikett():
    im = Image.new('RGB', (900, 420), '#f6f4ec'); d = ImageDraw.Draw(im); F = lambda n, w, s: ImageFont.truetype(snitt(n, w), s)
    d.rectangle([14, 14, 886, 406], outline='#20303c', width=5); d.rectangle([14, 14, 886, 104], fill='#20303c'); d.text((450, 60), 'SMÅLANDSPOLISEN', font=F('inter', 700), fill='#f6f4ec', anchor='mm', font_size=None) if False else d.text((450, 60), 'SMÅLANDSPOLISEN', font=F('inter', 700, 50), fill='#f6f4ec', anchor='mm')
    for i, (a, b) in enumerate([('Ärende', 'SP-2026-0815-03'), ('Plats', 'Kylugn B'), ('Datum', '2026-08-19   IW')]):
        y = 158 + i * 88; d.text((46, y), a, font=F('inter', 400, 38), fill='#44525c', anchor='lm'); d.text((235, y), b, font=F('courier-prime', 700, 60), fill='#14181c', anchor='lm')
        if i < 2: d.line([40, y + 44, 860, y + 44], fill='#8b959b', width=2)
    return im

def kor():
    ny(W, H, 260, 24, clamp=6)
    varld('#0c0e11', 1)
    m = M('ljusbord'); c = m.co(); n = m.ramp(m.brus(c, .35, 2), (.3, .93), (.7, 1.0)); e = m.n('Emission', i={'Color': m.mix(1.0, '#f4f8ff', n, 'MULTIPLY'), 'Strength': m.math('MULTIPLY', .62, m.ramp(m.n('Separate' 'XYZ', i={0: m.skala(m.co(), (.12, .22, 1), flytt=(.5, .5, 0))}).outputs[1], (.0, .8), (.45, 1.0), (.6, 1.0), (1, .7), lage='EASE'))}); d = m.n('BsdfPrincipled', i={'Base Color': '#dfe3e6', 'Roughness': .28}); a = m.n('AddShader'); m.satt(a.inputs[0], e.outputs[0]); m.satt(a.inputs[1], d.outputs[0]); bord = m.ut(a.outputs[0])
    yta(-5.1, 5.1, -2.45, 3.0, 0, bord)
    ram = enkel('#2a2d30', .38, .8)
    for y in (-2.58, 3.13): lada(10.7, .26, .16, (0, y, 0), ram, .03)
    for x in (-5.22, 5.22): lada(.26, 5.6, .16, (x, .27, 0), ram, .03)
    yta(-30, 30, -20, 20, -.5, enkel('#15171a', .5))
    mat = skalglas(); sig = glas(); fr = M('frost'); fr.ut(fr.p('#2b343a', .32)); mt = (sig, fr.m)
    for i, (b, h, R, sk, v, ba) in enumerate(SKALAR): skal(b, h, R, sk, v, ba, (i - 2.5) * 1.13, mat, mt)
    kort(3.13, .32, (-1.45, -1.2, .035), tryck(linjal(), 'linjal', .75), (0, 0, -.6), .03)
    kort(1.5, .70, (2.45, -1.15, .02), tryck(etikett(), 'etikett', .7), (0, 0, 2.2), .012, .015)
    ljus('AREA', (-6.5, 1.5, 7.5), (0, 0, .3), 230, '#fbfdff', .5, spridning=70); ljus('AREA', (5, -7, 7), (0, 0, .3), 110, '#fff6ea', 2.2, 1.2)
    kamera((0, -11.6, 11.0), (0, .02, .16), 80.5, (0, -.25, .35), 13)
    a = rendera('foto-gastglas'); efter(a, 'foto-gastglas', W, H, exp=.95, vit=3.2, glans=.03, vinj=.35, korn=.009)
