"""Två foton: foto-svard-2105 och foto-teatern.
SCENTMP=… python fall/art/_gen/foto-verkstaden.py <namn> [--snabb]"""
import importlib.util, sys, os, math, random, fcntl
H = os.path.dirname(os.path.abspath(__file__))
s_ = importlib.util.spec_from_file_location('rv', os.path.join(H, 'rum-verkstaden.py')); rv = importlib.util.module_from_spec(s_); sys.modules['rv'] = rv; s_.loader.exec_module(rv)
from bas import *
from rv import plats, svard, mala, tyg, dekal, jarn, kort
from PIL import Image, ImageDraw, ImageFilter
import bpy
R = random.Random(12)

def svardet():
    ny(1200, 900, 64, bounces=8, guide=False); rv.material(); g = rv.__dict__
    golv = tra('#3a2a1c', '#7a5c3e', 3, 'x', .5, .4, .3); lack = mala('#a01518', .12, '#3a120c', .22, .1); guld = mala('#c9942e', .1, r=.25, damm=.1); inre = mala('#141a34', .1, '#22100c', .6, .1); platta = tra('#241a13', '#5b4431', 2.6, 'x', .55, .4, .4)
    # skåpets botten: x bredd, y djup. Framkant vid y=0, scengolvet framför
    for i in range(7): lada(1.1, .125, .03, (0, .07 + i * .128, .105), platta, .003)
    for x in (-.555, .555): lada(.9, .018, .012, (x, .45, .119), g['MASS'], .002, (0, 0, 90)); lada(.9, .03, .05, (x * 1.0, .45, .145), lack, .006, (0, 0, 90))
    lada(1.12, .03, .05, (0, .9, .145), lack, .006)
    for i in range(26): rv.stjarna(R.uniform(.008, .022), (R.uniform(-.55, .55), .909, R.uniform(.22, .8)), (90, R.uniform(0, 90), 0), guld, 4, .001, .3)
    for i in range(26): x = R.choice([-1, 1]); rv.stjarna(R.uniform(.008, .022), (x * .569, R.uniform(.05, .88), R.uniform(.22, .8)), (90, 0, -90 * x), guld, 4, .001, .3)
    lada(1.3, .07, .125, (0, -.036, .0625), lack, .006); lada(1.3, .078, .018, (0, -.036, .118), guld, .006); lada(1.3, .01, .02, (0, -.073, .03), guld, .004)
    for x in (-.6, .6): lada(.06, .95, .9, (x, .43, .5), inre, .004); lada(.07, .07, .9, (x, -.03, .5), guld, .012)
    lada(1.2, .04, .9, (0, .93, .5), inre, .004)
    for i in range(14): lada(R.uniform(2, 3), .11, .03, (R.uniform(-.3, .3), -.13 - i * .113, -.015), golv, .003)
    # rött som runnit ut
    im = np.zeros((900, 1200, 4)); q = np.random.default_rng(21); yy, xx = np.mgrid[0:900, 0:1200]
    def br(s): return np.array(Image.fromarray((q.random((900 // s + 2, 1200 // s + 2)) * 255).astype(np.uint8)).resize((1200, 900), Image.BICUBIC)) / 255.
    n = (br(260) - .5) * .7 + (br(90) - .5) * .25
    def pol(namn, fn, b, h, pos, res=240):
        vs = []; fs = []
        def z(x, y): d = fn(x, y) + .22 * noise.noise(Vector((x * 5, y * 5, 3))) + .06 * noise.noise(Vector((x * 17, y * 17, 3))); return .0045 * math.sqrt(max(0, min(1, (1 - d) * 6))) - .03 * min(1, max(0, d - 1) * 5)
        o = yta(-b / 2, b / 2, -h / 2, h / 2, 0, rott, res, res, z); return lagg(o, pos)
    m = M('rott'); nn = m.brus(m.co(), 7, 3); rott = m.ut(m.p(m.mix(nn, lin('#4e0305'), lin('#2c0102')), .06, 0, **{'Coat Weight': 1.0, 'Coat Roughness': .03}))
    pol('p1', lambda x, y: math.hypot(x / .13, y / .075), .6, .4, (.1, .24, .1205)); pol('p2', lambda x, y: math.hypot((x - .03 * math.sin(y * 11)) / (.055 + .02 * math.sin(y * 13)), y / .4), .4, 1.0, (.2, -.42, .0012))
    # svärdet
    with plats((-.14, .65, .138), rz=27):
        with plats(rx=-90): svard('IV', .72, rv.kladd(start=-.3))
    # kanten av ett frackskört
    mk = M('kl'); kl = mk.ut(mk.p('#070709', .95, spec=.15, normal=mk.bump(mk.brus(mk.co(), 700, 2), .3, .0006))); vs = []; n = 90
    for j in range(n + 1):
        for i in range(n + 1):
            u, t = i / n, j / n; fa = math.sin(u * 21 + 1.6 * math.sin(u * 5 + 1)); g_ = min(1, t / .62); l = max(0, (t - .62) / .38)
            x = .12 + .4 * u * (.8 + .3 * t) + .012 * fa * t; y = .9 - .1 * g_ - .15 * l * (1 + .25 * math.sin(u * 4 + 1)) - .022 * fa * (.3 + .7 * t); vs.append((x, y, .127 + .55 * (1 - g_) ** 1.15 + (.012 + .008 * fa) * (.35 + .65 * (1 - l)) + .012 * noise.noise(Vector((u * 5, t * 4, 7))) * (1 - l)))
    o = obj(vs, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], kl); ratt(o); mod(o, 'SOLIDIFY', thickness=.004)
    # mobilblixt och lite scenljus
    k = (-.1, -.38, .98); kamera(k, (.01, .375, .1), 49, roll=-5); ljus('AREA', (k[0] + .02, k[1], k[2] + .015), (.03, .3, .1), 36, '#f4f6ff', .012, vinkel=None, syns=False); ljus('AREA', (1.2, -1.4, 3), (0, 0, 0), 70, '#ffc58a', .5, syns=False); varld('#201a18', .25)
    return dict(exp=1.0, vit=5, vinj=.5, korn=.03, kontrast=.1, vb=(1, 1, 1.03), kvalitet=84)

def teatern():
    ny(1200, 800, 72, bounces=6, guide=False, clamp=4); s = bpy.context.scene
    def sten(a, b, k=1.0):
        m = M('sten'); c = m.co(); n = m.brus(c, 2.2 * k, 9, .65); n2 = m.brus(c, 30, 5, .7); br = m.n('TexBrick', i={'Vector': m.skala(c, 1, (pi / 2, 0, 0)), 'Color1': a, 'Color2': b, 'Mortar': '#5a5348', 'Scale': 1.0, 'Mortar Size': .012, 'Mortar Smooth': .4, 'Brick Width': .95, 'Row Height': .42, 'Bias': .1})
        return m.ut(m.p(m.mix(m.ramp(n, (.35, .0), (.75, .55)), br.outputs[0], lin('#6d6558')), .85, normal=m.bump(m.math('ADD', m.math('MULTIPLY', br.outputs[1], -1.0), m.math('MULTIPLY', n2, .35)), .7, .03)))
    ST = sten('#b7aa92', '#a3967f'); SL = enkel('#c2b69e', .85)
    m = M('sno'); c = m.co(); n1 = m.brus(c, 1.4, 6, .6); n2 = m.brus(c, 60, 4, .7); SNO = m.ut(m.p('#e9edf4', .75, normal=m.bump(m.math('ADD', n1, m.math('MULTIPLY', n2, .12)), .5, .08), **{'Subsurface Weight': .25, 'Subsurface Radius': (.05, .06, .08)}))
    PL = tra('#3c1c12', '#6a3520', .6, 'z', .4, .2, .2); VARM = glod('#ffb765', 5.5); VARM2 = glod('#ff9f4a', 2.2); JN = jarn('#23211f', .1); KOP = enkel('#3f7a68', .6, .3); MO = enkel('#1d1a18', .6)
    # huskropp med svängd gavel
    gav = [(-6, 0), (6, 0), (6, 6.3)] + [(6 - 1.6 * t, 6.3 + .25 * math.sin(t * pi / 2)) for t in (.3, .6, 1)] + [tuple(p) for p in kurva([(4.2, 6.6), (3.3, 7.0), (2.7, 7.9), (1.6, 8.9), (0, 9.25), (-1.6, 8.9), (-2.7, 7.9), (-3.3, 7.0), (-4.2, 6.6)], 8)] + [(-6 + 1.6 * t, 6.3 + .25 * math.sin(t * pi / 2)) for t in (1, .6, .3)] + [(-6, 6.3)]
    def skiva(p, y0, y1, mat, mjuk=False): k = len(p); o = obj([(x, y0, z) for x, z in p] + [(x, y1, z) for x, z in p], [tuple(range(k)), tuple(range(2 * k - 1, k - 1, -1))] + [(i, k + i, k + (i + 1) % k, (i + 1) % k) for i in range(k)], mat, mjuk); ratt(o); o.data.polygons.foreach_set('use_smooth', [False] * (k + 2)); return o
    skiva(gav, 0, 9, ST)
    kant = [(x, z) for x, z in gav[2:]]; ror([(x, -.02, z + .02) for x, z in kant], .13, SL, 10, 0); ror([(x, .12, z + .18) for x, z in kant], .15, SNO, 10, 0)
    lada(12.3, .35, .7, (0, -.1, .35), enkel('#6c665c', .9), .04); lada(12.2, .24, .16, (0, -.06, 4.55), SL, .03); lada(12.2, .3, .09, (0, -.09, 4.67), SNO, .04)
    for x in (-5.75, -2.35, 2.35, 5.75): lada(.5, .22, 6.1, (x, -.06, 3.4), SL, .05); lada(.66, .3, .22, (x, -.08, 6.45), SL, .05); lada(.62, .32, .1, (x, -.08, 6.6), SNO, .05)
    def bage(x, z0, b, h, n=16): r = b / 2; return [(x - r, z0), (x + r, z0)] + [(x + r * math.cos(t), z0 + h - r * .75 + r * .75 * math.sin(t)) for t in np.linspace(0, pi, n)]
    def fonster(x, z0, b, h, g=VARM, sp=(1, 2), sno=True):
        p = bage(x, z0, b, h); skiva(p, -.03, .02, g); ror([(q, -.06, z) for q, z in p[2:]], .07, SL, 8, 0); lada(.12, .16, h - b * .3, (x - b / 2, -.05, z0 + (h - b * .3) / 2), SL, .02); lada(.12, .16, h - b * .3, (x + b / 2, -.05, z0 + (h - b * .3) / 2), SL, .02)
        for i in range(sp[0]): q = x - b / 2 + b * (i + 1) / (sp[0] + 1); lada(.05, .05, h, (q, -.05, z0 + h / 2 - .02), MO, .005)
        for i in range(sp[1]): lada(b, .05, .05, (x, -.05, z0 + h * (i + 1) / (sp[1] + 1.2)), MO, .005)
        lada(b + .3, .26, .1, (x, -.1, z0 - .05), SL, .02)
        if sno: lada(b + .26, .26, .1, (x, -.12, z0 + .04), SNO, .05)
    for x in (-4.05, 4.05): fonster(x, 1.35, 1.7, 2.5, VARM2, (2, 2)); fonster(x, 5.0 - .05, 1.3, 1.25, VARM2, (1, 1))
    for x in (-1.35, 0, 1.35): fonster(x, 5.05, .95, 2.0 if x == 0 else 1.7, VARM, (1, 2))
    # fågel i relief högst upp
    def vinge(s): return [(0, 0), (s * .25, .35), (s * .55, .5), (s * .95, .52), (s * 1.3, .4), (s * 1.12, .3), (s * 1.2, .16), (s * .95, .14), (s * .98, 0), (s * .72, .02), (s * .7, -.14), (s * .42, -.06), (s * .3, -.24)]
    for s in (-1, 1): v = vinge(s); o = skiva([(x, 8.0 + z) for x, z in v], -.16, .02, SL)
    lagg(svarv([(0, -.45), (.1, -.3), (.17, 0), (.1, .25), (.09, .36), (.13, .46), (.08, .57), (0, .6)], SL, 32, 6), (0, -.04, 7.98)); [ror([(0, -.1, 7.6), (s * .1, -.12, 7.4), (s * .28, -.12, 7.32)], lambda t: .05 * (1.1 - t), SL, 10) for s in (-1, 0, 1)]
    # entré
    p = bage(0, .5, 2.5, 3.1, 24); skiva(p, -.04, .02, MO)
    ror([(q, -.12, z) for q, z in p[2:]], .16, SL, 12, 0)
    for s in (-1, 1):
        lada(.3, .3, 2.2, (s * 1.27, -.1, 1.6), SL, .04); lada(1.1, .1, 2.25, (s * .57, -.08, 1.63), PL, .02); lada(.72, .03, 1.15, (s * .57, -.135, 2.0), VARM, .0)
        for z in (1.8, 2.2): lada(.74, .03, .035, (s * .57, -.155, z), PL, .004)
        lada(.035, .03, 1.15, (s * .57, -.155, 2.0), PL, .004); lada(.05, .06, .4, (s * .1, -.17, 1.5), enkel('#c89a3c', .3, 1), .01)
    skiva(bage(0, 2.82, 2.1, .66, 24), -.09, -.05, VARM); [lada(.045, .04, .66, (x, -.1, 3.12), PL, .004, (0, a, 0)) for x, a in ((-.5, -20), (0, 0), (.5, 20))]
    for i in range(3): lada(3.4 + (2 - i) * .7, .4 * (3 - i), .17, (0, -.2 * (3 - i), .085 + i * .17), enkel('#8d877b', .9), .02); lada(3.3 + (2 - i) * .7, .3, .05, (0, -.4 * (3 - i) + .16, .19 + i * .17), SNO, .03)
    # skärmtak och skylt
    lada(4.3, 1.5, .1, (0, -.75, 3.95), JN, .02); lada(4.25, 1.45, .2, (0, -.74, 4.08), SNO, .09)
    for s in (-1, 1): ror([(s * 1.9, -1.4, 4.0), (s * 1.9, -.05, 5.0)], .02, JN, 8, 0)
    lada(4.5, .12, .84, (0, -1.52, 4.32), enkel('#5a1016', .4), .03); lada(4.62, .1, .96, (0, -1.49, 4.32), enkel('#b98a34', .35, .8), .04)
    q = bokstav('LILLA FENIX', .62, .03, snitt('playfair-display', 700), glod('#ffe2a8', 7)); lagg(q, (0, -1.61, 4.32), (90, 0, 0)); v = q.dimensions[0]; k = 3.95 / max(v, .1); q.scale = (k, min(k, 1.1), 1)
    for i in range(34):
        for z in (3.88, 4.76): lagg(svarv([(0, -.035), (.035, 0), (0, .035)], glod('#ffcf86', 18), 12, 5), (-2.22 + 4.44 * i / 33, -1.57, z))
    lada(4.5, .3, .09, (0, -1.45, 4.86), SNO, .04)
    # affischskåp
    for s in (-1, 1):
        im = rv.papper(500, 760, (214, 192, 146), .5, 5 + s); d = ImageDraw.Draw(im); f = rv.F
        rv.mitt(d, 250, 110, 'SISTA', f('playfair-display', 110, 700), (120, 24, 24)); rv.mitt(d, 250, 230, 'RIDÅN', f('playfair-display', 110, 700), (120, 24, 24)); rv.mitt(d, 250, 440, 'MIRANDO', f('oswald', 105, 700), (30, 24, 22)); rv.mitt(d, 250, 640, '5 JANUARI', f('oswald', 74, 400), (30, 24, 22)); d.line((60, 330, 440, 330), fill=(120, 24, 24), width=8)
        lada(.98, .1, 1.4, (s * 1.98 + s * .08 * 0, -.3, 1.62), PL, .02); kort(.84, 1.26, (s * 1.98, -.36, 1.62), tryck(im, f'sista{s}', .6), (90, 0, 0), 0); ljus('AREA', (s * 1.98, -.75, 2.5), (s * 1.98, -.35, 1.6), 5, '#ffcf96', .3, syns=False); lada(1.0, .16, .07, (s * 1.98, -.32, 2.35), SNO, .03)
    # grannhus
    for x, b, hh, f in ((-10.6, 7.6, 5.6, '#4c3a30'), (10.8, 7.8, 6.4, '#3d4047')):
        lada(b, 8, hh, (x, 4.6, hh / 2), enkel(f, .9), .03); skiva([(x - b / 2 - .2, hh), (x + b / 2 + .2, hh), (x + b / 2 - .4, hh + 2.1), (x - b / 2 + .4, hh + 2.1)], .5, 8, SNO)
        for i in range(3):
            for z in (1.3, 3.6): q = VARM2 if (i * 7 + int(z * 3) + (x > 0)) % 4 == 1 else enkel('#10131a', .15); lada(.95, .05, 1.35, (x - b / 2 + 1.4 + i * 2.35, .6, z + .5), q, 0); lada(1.15, .1, .1, (x - b / 2 + 1.4 + i * 2.35, .56, z - .2), SNO, .04); lada(.05, .06, 1.35, (x - b / 2 + 1.4 + i * 2.35, .57, z + .5), SL, 0)
    # mark, plogvallar, spår
    def mark(x, y):
        v = .55 * math.exp(-((y + 4.4 + .3 * math.sin(x * .5)) / .75) ** 2) * (1 - .97 * math.exp(-(x / 1.5) ** 2)) + .5 * math.exp(-((y + .1) / 1.0) ** 2) * (1 - math.exp(-(x / 2.6) ** 4)) ; g = .04 if y > -5.3 else 0
        spar = sum(-.05 * math.exp(-((y - sy - .15 * math.sin(x * .3)) / .16) ** 2) for sy in (-6.4, -8.0, -9.2, -10.8)); return g + v * (1 + .5 * noise.noise(Vector((x * 1.8, y * 1.8, 1)))) + spar + .05 * noise.noise(Vector((x * 1.1, y * 1.1, 4))) + .02 * noise.noise(Vector((x * 6, y * 6, 4)))
    yta(-17, 17, -17, 1, 0, SNO, 420, 230, mark)
    # lyktor
    for x, y in ((-4.7, -4.0), (5.0, -4.0)):
        lagg(svarv([(0, 0), (.16, 0), (.16, .1), (.09, .25), (.05, .5), (.045, 3.1), (.08, 3.15), (.05, 3.2), (0, 3.2)], JN, 24, 0), (x, y, .1)); lagg(svarv([(0, 0), (.1, 0), (.17, .42), (0, .42)], glod('#ffd59a', 22), 6, 0), (x, y, 3.3)); cyl(.23, .16, (x, y, 3.72), JN, seg=6, r2=.06); lagg(svarv([(0, .16), (.1, .15), (.2, .06), (.24, 0), (0, 0)], SNO, 24, 4), (x, y, 3.78)); o = ljus('POINT', (x, y, 3.5), w=230, farg='#ffc98a', stl=.18, syns=False)
    for o in bpy.data.objects:
        if o.active_material and o.active_material.name.startswith('m') and o.location.z == 3.3: o.visible_shadow = False
    ljus('AREA', (0, -2.4, 3.8), (0, -.4, 1.2), 90, '#ffbf78', 3.6, .3, syns=False); ljus('AREA', (0, -3.2, 3.5), (0, 0, 7), 150, '#ffb871', 5, .5, syns=False)
    for x in (-4.05, 4.05): ljus('AREA', (x, -.3, 2.4), (x, -4, .2), 22, '#ffb060', 1.4, 1.8, syns=False)
    # snöfall
    me = lagg(svarv([(0, -1), (.75, -.6), (1, 0), (.75, .6), (0, 1)], glod('#cfd6e6', .4), 10, 4), (0, 0, -50))
    for i in range(1500): y = R.uniform(-12.2, 0); w = 2 + (y + 15) * .72; r = R.uniform(.006, .014); kopia(me, (R.uniform(-w, w), y, R.uniform(.2, 9.5)), (0, R.uniform(10, 35), 0), (r, r, r * R.uniform(1.2, 2.4)))
    himmel(lambda az, el: np.array([.012, .018, .036]) * (1 + 1.4 * np.exp(-np.clip(el, 0, 2) * 3))[..., None] + np.array([.02, .012, .008]) * np.exp(-np.clip(el, 0, 2) * 6)[..., None], styrka=1.0)
    kamera((-2.1, -14.8, 1.75), (.12, 0, 4.0), 30)
    return dict(exp=1.15, vit=6, glans=.16, glans_s=12, vinj=.45, korn=.022, kvalitet=84, nyans=.5)

for namn, fn, b, h in (('foto-svard-2105', svardet, 1200, 900), ('foto-teatern', teatern, 1200, 800)):
    if namn in sys.argv:
        k = fn(); las = open(os.path.join(TMP, 'rendering.las'), 'w')
        if not SNABB: fcntl.flock(las, fcntl.LOCK_EX)
        a = rendera(namn); las.close(); efter(a, namn, b, h, **k); print('klar', namn)
