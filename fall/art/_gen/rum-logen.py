"""Logen i 360 grader. Kör: python fall/art/_gen/rum-logen.py [--snabb] [--bara=logen,spegeln-1,...]"""
import importlib.util, sys, os, json
H = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location('teater', os.path.join(H, 'rum-teater.py')); T = importlib.util.module_from_spec(s); sys.modules['teater'] = T; s.loader.exec_module(T)
from teater import *
VILL = valda(); PK = []; EFT = efterarbete()
installning(exp=.55)
bas.varld('#0a0d16', .3)
X, Y, HT = 2.1, 1.95, 2.7
MAH, MAHX = mahogny('z'), mahogny('x'); EK, EKX = ek('z'), ek('x'); MS, GU, KR = massing(), guld(), krom(); TR = ek('x'); KN = enkel('#1a120c', .3); MORK = enkel('#070505', .9)
TAP = tapetbild('#4a2229', '#a5764e', 'tapet-loge'); PUTS = puts('#b7a583'); VIT = malat('#a99c80', .5, .75); GOLV = tra('#2e1a0e', '#74492a', 1.4, 'x', .5, .5, .25)
fram = lambda *p: grupp((0, Y, 0), 0); hoger = lambda: grupp((X, 0, 0), -90); bak = lambda: grupp((0, -Y, 0), 180); vanst = lambda: grupp((-X, 0, 0), 90)

# ---------- Skalet ----------
golvplankor((-X - .2, X + .2), (-Y - .1, Y + .1), .135, 1.9, GOLV, fro=4); lada(5, 5, .02, (0, 0, -.045), MORK, 0)
def vagg(b, hal=()):
    """Vägg i lokala koordinater, hal = [(x0, x1, z0, z1)]"""
    xs = sorted({-b / 2, b / 2, *[q for h in hal for q in h[:2]]}); zs = sorted({.95, HT, *[q for h in hal for q in h[2:] if q > .95]})
    for x0, x1 in zip(xs, xs[1:]):
        mx = (x0 + x1) / 2
        for z0, z1 in zip(zs, zs[1:]):
            if any(h[0] < mx < h[1] and h[2] < (z0 + z1) / 2 < h[3] for h in hal): continue
            uvobj([(x0, 0, z0), (x1, 0, z0), (x1, 0, z1), (x0, 0, z1)], [(0, 1, 2, 3)], [(x0 / .5, z0 / .5), (x1 / .5, z0 / .5), (x1 / .5, z1 / .5), (x0 / .5, z1 / .5)], TAP, False)
        if any(h[0] < mx < h[1] and h[2] < .5 for h in hal): continue
        lada(x1 - x0, .02, .95, (mx, .008, .475), VIT, 0); lada(x1 - x0, .035, .04, (mx, -.012, .955), VIT, .01); lada(x1 - x0, .024, .13, (mx, -.008, .065), VIT, .008)
        for i in range(int((x1 - x0) / .1)): lada(.006, .006, .80, (x0 + .05 + i * .1, -.004, .53), VIT, .002)
    lada(b, .05, .05, (0, -.02, HT - .03), VIT, .015)
FX0, FX1, FZ0, FZ1 = .12, 1.0, 1.12, 2.15  # fönstret, vänster vägg (lokalt x = rummets y)
with fram(): vagg(2 * X)
with hoger(): vagg(2 * Y)
with bak(): vagg(2 * X, [(-.43, .43, 0, 2.06)])
with vanst(): vagg(2 * Y, [(FX0, FX1, FZ0, FZ1)])
lada(2 * X + .2, 2 * Y + .2, .04, (0, 0, HT + .02), PUTS, 0); [lada(.12, 2 * Y, .13, (x, 0, HT - .06), VIT, .012) for x in (-1.35, 0, 1.35)]
ror([(-X + .08, -Y, 2.5), (-X + .08, 0, 2.505), (-X + .08, Y, 2.5)], .024, VIT, 12); ror([(-X + .15, -Y, 2.52), (-X + .15, Y - .3, 2.52), (-X + .15, Y - .08, 2.50), (-X + .15, Y - .07, 2.3), (-X + .15, Y - .07, .0)], .013, massing(.4, '#8a4a28', .8), 10); [lada(.10, .02, .03, (-X + .1, y, 2.545), MS, .004) for y in (-1.2, 0, 1.2)]
def matta():
    W, Hh = 2000, 1400; im = Image.new('RGB', (W, Hh), '#54131a'); d = ImageDraw.Draw(im)
    for m, c in ((0, '#1c1a26'), (36, '#b08a4c'), (48, '#22283c'), (170, '#b08a4c'), (182, '#5a141b'), (230, '#c4a566'), (238, '#5a141b')): d.rectangle([m, m, W - m, Hh - m], c)
    n1, n2 = 17, 11
    for i in range(n1 + 1):
        for y in (109, Hh - 109): x = 109 + i * (W - 218) / n1; d.regular_polygon((x, y, 44), 8, 0, '#7e2a24'); d.regular_polygon((x, y, 30), 4, 0, '#c4a566'); d.regular_polygon((x, y, 14), 4, 0, '#22283c')
    for j in range(1, n2):
        for x in (109, W - 109): y = 109 + j * (Hh - 218) / n2; d.regular_polygon((x, y, 44), 8, 0, '#7e2a24'); d.regular_polygon((x, y, 30), 4, 0, '#c4a566'); d.regular_polygon((x, y, 14), 4, 0, '#22283c')
    r = random.Random(5)
    for x in range(330, W - 300, 118):
        for y in range(330, Hh - 300, 104):
            if ((x - W / 2) / 560) ** 2 + ((y - Hh / 2) / 400) ** 2 > 1.05: c = r.choice(['#22283c', '#9a6a3c', '#3a4a3c']); d.regular_polygon((x + (y // 104 % 2) * 50, y, 24), 6, 0, c); d.regular_polygon((x + (y // 104 % 2) * 50, y, 10), 6, 0, '#c4a566')
    for k, c in ((1, '#c4a566'), (.96, '#22283c'), (.78, '#b08a4c'), (.74, '#6a1a1e'), (.42, '#c4a566'), (.38, '#22283c')): d.polygon([(W / 2 + 560 * k * math.cos(a) * (1 + .06 * math.cos(16 * a)), Hh / 2 + 400 * k * math.sin(a) * (1 + .06 * math.cos(16 * a))) for a in np.linspace(0, 2 * pi, 200)], c)
    for i in range(16): a = i * pi / 8; d.regular_polygon((W / 2 + 330 * math.cos(a), Hh / 2 + 235 * math.sin(a), 30), 6, 0, '#c4a566' if i % 2 else '#3a4a3c')
    fenix(d, W / 2, Hh / 2 + 12, 230, '#c4a566'); a = np.asarray(im, np.float32); q = np.random.default_rng(3); g = np.array(Image.fromarray(q.normal(size=(14, 20)).astype(np.float32), 'F').resize((W, Hh), Image.BICUBIC)); sl = np.clip(.18 + .14 * g, 0, .5)[..., None]; a = a * (1 - sl) + np.array([110, 88, 70]) * sl; a *= 1 + .10 * q.normal(size=(Hh, W, 1)); a *= 1 + .05 * np.repeat(q.normal(size=(Hh, 1, 1)), W, 1); return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
o = ark(2.5, 1.75, (.05, -.05, .006), bildmat(matta(), 'matta-loge', .95, .8), 4, .0025, 2); fr_ = tyg('#cbb78e', 60)
with grupp((.05, -.05, .004), 4):
    r_ = random.Random(1)
    for i in range(110):
        for sg in (-1, 1): y = -.87 + i * 1.74 / 109; ror([(sg * 1.245, y, .004), (sg * (1.275 + r_.uniform(0, .02)), y + r_.uniform(-.008, .008), .003)], .0022, fr_, 5, 1)

def ram_(x0, x1, z0, z1, bb, dj, m, y=0): [lada(bb, dj, z1 - z0 + 2 * bb, (x, y, (z0 + z1) / 2), m, .008) for x in (x0 - bb / 2, x1 + bb / 2)]; [lada(x1 - x0, dj, bb, ((x0 + x1) / 2, y, z), m, .008) for z in (z0 - bb / 2, z1 + bb / 2)]

# ---------- Sminkbordet ----------
AS = {}
def lampa(pos, tand=True):
    lagg(svarv([(0, 0), (.022, 0), (.024, .006), (.016, .012), (0, .012)], KR, 24, 0), pos, (90, 0, 0)); o = lagg(svarv([(0, .072), (.018, .066), (.027, .048), (.024, .03), (.013, .016), (.012, .01), (0, .01)], glod('#ffdcae', 11) if tand else enkel('#8a8276', .15, 0, **{'Coat Weight': 1.0}), 28, 5), pos, (90, 0, 0))
    if tand: o.visible_diffuse = False; o.visible_shadow = False; ljus('POINT', (pos[0], pos[1] - .06, pos[2]), w=3.1, farg='#ffd2a0', stl=.028, syns=False)
with fram() as gf:
    bz = .76; lada(1.62, .5, .035, (0, -.27, bz - .017), MAHX, .012); lada(1.54, .44, .14, (0, -.26, bz - .105), MAH, .006)
    for x in (-.5, 0, .5): lada(.46, .014, .105, (x, -.485, bz - .105), MAHX, .006); lagg(svarv([(0, .024), (.011, .021), (.014, .014), (.007, .007), (.008, 0), (0, 0)], MS, 24, 4), (x, -.49, bz - .105), (90, 0, 0))
    for x in (-.72, .72): ror([(x, -.47, bz - .17), (x, -.47, .4), (x * .985, -.46, 0)], lambda t: .026 - .010 * t, MAH, 14); ror([(x, -.07, bz - .17), (x, -.07, 0)], .02, MAH, 12)
    # spegeln
    mb, mh, mz = 1.16, .86, 1.44; kort(mb, mh, (0, -.075, mz), spegelglas(), (90, 0, 0), 0); lada(mb + .24, .05, mh + .24, (0, -.035, mz), MAH, .012)
    bb = .115; [lada(bb, .05, mh + .23, (x * (mb / 2 + bb / 2), -.07, mz), MAH, .012) for x in (-1, 1)]; [lada(mb, .05, bb, (0, -.07, mz + z * (mh / 2 + bb / 2)), MAHX, .012) for z in (-1, 1)]; tavelram(mb, mh, .010, .008, MS, (0, -.092, mz))
    [lampa((x * .29, -.096, mz + mh / 2 + bb / 2)) for x in (-2, -1, 0, 1, 2)]; [lampa((sg * (mb / 2 + bb / 2), -.096, mz - .32 + .215 * i), not (sg < 0 and i == 1)) for sg in (-1, 1) for i in range(4)]
    [lada(.03, .05, .10, (x, -.10, bz + .04), MS, .006) for x in (-.4, .4)]
    # klippet
    im = papper(1000, 1320, '#ddd2b4', 6, 101, .10); d = ImageDraw.Draw(im); skriv(d, (500, 52), 'Skeppsviks Allehanda', f('playfair-display', 44, 700), '#1a1612'); skriv(d, (500, 104), 'Torsdag 29 oktober 2026', f('source-serif-4', 28), '#3a342a'); d.line([50, 134, 950, 134], '#1a1612', 4); skriv(d, (500, 300), 'Femton år sedan:\nVem vann\n31 miljoner?', f('playfair-display', 112, 800), '#120e0a', rad_=.98); d.rectangle([60, 512, 940, 690], '#cfc19c', '#1a1612', 4); skriv(d, (500, 603), '3  8  14  19  22  27  35', f('oswald', 88, 600), '#120e0a')
    tx = ['Lördagen den 29 oktober', '2011 drogs den. En enda', 'rad i hela landet var rätt,', 'och den var inlämnad i', 'Skeppsvik. Sedan blev det', 'tyst. Ingen köpte båt.', 'Ingen köpte ens ny cykel.', '', '– Man tittade ju på folk', 'i kön, minns en dåvarande', 'butiksbiträde. Efter ett tag', 'tittade alla på alla.']
    tx2 = ['Teorierna har varit många.', 'Prästen, som bytte bil.', 'Hamnkaptenen, som slutade', 'hälsa. Ett par på Ankar-', 'gatan som målade om huset', 'i en färg ingen har råd', 'med två gånger.', '', 'Riksraden svarar som de', 'alltid har gjort: vinnaren', 'har rätt att vara ifred.', 'Läsarnas tips tas emot.']
    for c_, tt in ((62, tx), (518, tx2)): [d.text((c_, 730 + i * 45), t, '#1f1a14', f('source-serif-4', 36), 'la') for i, t in enumerate(tt)]
    d.line([500, 730, 500, 1270], '#6a6250', 2); a_ = np.zeros((1320, 1000, 4), np.uint8); a_[..., :3] = np.asarray(im); mk = Image.new('L', (1000, 1320), 0); r_ = random.Random(3); ImageDraw.Draw(mk).polygon([(6 + r_.uniform(0, 7), y) for y in range(8, 1312, 60)] + [(x, 1311 - r_.uniform(0, 6)) for x in range(10, 990, 60)] + [(992 - r_.uniform(0, 6), y) for y in range(1308, 8, -60)] + [(x, 7 + r_.uniform(0, 6)) for x in range(990, 10, -60)], 255); a_[..., 3] = np.asarray(mk); KM = bildmat(Image.fromarray(a_, 'RGBA'), 'klipp', .85, .15, alfa=True)
    with grupp((.455, -.083, 1.175), 0) as gkl: o = kort(.17, .2244, (0, 0, 0), KM, (90, 3, 0), 0, .004); lada(.034, .004, .010, (.088, -.012, .085), MS, .002)
    im = papper(700, 460, '#e6cfa0', 4, 103, .12); d = ImageDraw.Draw(im); d.rectangle([20, 20, 680, 440], outline='#7a4a20', width=4); skriv(d, (350, 72), 'TELEGRAM', f('oswald', 58, 600), '#7a4a20', spar=10); skriv(d, (350, 260), 'BRYT ETT BEN STOPP\nINTE DUVANS STOPP\nKUSIN ALGOT', f('courier-prime', 50, 700), '#1a1410', rad_=1.3); kort(.15, .0986, (-.47, -.084, 1.79), bildmat(im, 'telegram', .8), (90, -5, 0), .0005)
    im = papper(500, 340, '#d8d0b8', 4, 104, .1); d = ImageDraw.Draw(im); d.rectangle([22, 22, 478, 318], '#7f9fa8'); d.polygon([(22, 220), (478, 190), (478, 318), (22, 318)], '#3f6470'); d.polygon([(200, 215), (300, 210), (285, 235), (215, 238)], '#3a2418'); d.polygon([(250, 100), (252, 205), (310, 200)], '#efe8d8'); d.polygon([(244, 110), (244, 205), (200, 205)], '#e2d8c4'); skriv(d, (250, 60), 'Hälsningar från Skeppsvik', f('dancing-script', 36, 600), '#fff8e8'); kort(.13, .088, (-.50, -.084, 1.10), bildmat(im, 'vykort', .5), (90, 4, 0), .0005)
    # bordet
    b0 = bz + .001; PL = enkel('#d9c9b2', .5); ROSA = sammet('#b86a72', .5)
    for x, y, r_, h_, m, l in ((-.62, -.18, .05, .045, malat('#c9a9a0', .3), GU), (-.50, -.15, .032, .06, enkel('#1a3a3a', .1, 0, **{'Coat Weight': 1.0}), MS), (-.57, -.29, .036, .025, malat('#2a2622', .3), malat('#7a1c16', .3)), (-.44, -.30, .028, .02, MS, MS)): cyl(r_, h_, (x, y, b0), m, fas=.003); cyl(r_ * 1.03, .012, (x, y, b0 + h_), l, fas=.004)
    q = svarv([(0, 0), (.045, .004), (.05, .015), (.035, .035), (0, .04)], ROSA, 40, 5); lagg(q, (-.30, -.34, b0))
    with grupp((-.36, -.17, b0)):
        svarv([(0, 0), (.036, 0), (.04, .01), (.038, .09), (.042, .1), (.036, .1), (.033, .012), (0, .01)], porslin('#d8d0bc'), 40, 4); rr = random.Random(2)
        for i in range(8): a = i * .8; p0 = (.012 * math.cos(a), .012 * math.sin(a), .02); L_ = rr.uniform(.14, .21); p1 = (.04 * math.cos(a), .04 * math.sin(a), L_); m = rr.choice([MAH, KN, enkel('#7a1c16', .3), EK]); ror([p0, p1], .0028, m, 8, 1); e = Vector(p1); dv = (e - Vector(p0)).normalized(); ror([tuple(e), tuple(e + dv * .012)], .0045, KR, 10, 1); ror([tuple(e + dv * .012), tuple(e + dv * .028), tuple(e + dv * .05)], lambda t: .0055 + .006 * math.sin(pi * min(1, t * 1.1 + .1)), tyg(rr.choice(['#2a1a12', '#d8c0a0', '#5a3a28']), 400), 12, 4)
    with grupp((.62, -.27, b0), -20):  # hög hatt
        HM = sammet('#0b0b0e', .7); svarv([(0, .15), (.09, .152), (.096, .146), (.088, .08), (.088, .012), (.095, .006), (.14, .010), (.152, .020), (.150, .012), (.13, .0), (0, .0)], HM, 72, 5, form=lambda x, y, z, a: (x, y * 1.12, z + (.012 * (x / .14) ** 2 * (1 if abs(x) > .09 else 0)))); svarv([(.0895, .012), (.091, .013), (.091, .044), (.0895, .045)], enkel('#101015', .3), 72, 0, form=lambda x, y, z, a: (x, y * 1.12, z))
    HV_ = tyg('#e9e4d8', 300, .9, .3)
    for k_, (x, y, vr) in enumerate(((.26, -.36, 20), (.30, -.33, 42))):  # handskar
        with grupp((x, y, b0 + .004 + .008 * k_), vr):
            lada(.075, .10, .012, (0, 0, .006), HV_, .006, seg=4); lada(.066, .06, .010, (0, -.075, .005), HV_, .005, seg=4); [ror([(-.028 + .019 * i, .045, .006), (-.031 + .021 * i, .085, .008), (-.032 + .022 * i, .115 + (.012 if i in (1, 2) else 0), .005)], .0085, HV_, 10) for i in range(4)]; ror([(.035, -.02, .006), (.058, .01, .008), (.062, .045, .005)], .009, HV_, 10)
    im = Image.new('RGB', (350, 500), '#f0ebdc'); d = ImageDraw.Draw(im); d.rectangle([22, 22, 328, 478], '#1f3560'); [d.regular_polygon((40 + 34 * i, 40 + 35 * j, 15), 4, 45, '#8aa2cc') for i in range(9) for j in range(13)]; fenix(d, 175, 260, 170, '#f0ebdc'); BA = bildmat(im, 'kortbaksida', .4); lada(.063, .088, .016, (.10, -.36, b0 + .009), enkel('#efe9da', .7), .001, (0, 0, 12)); kort(.063, .088, (.10, -.36, b0 + .0176), BA, (0, 0, 12), 0); [kort(.063, .088, (.155 + .022 * i, -.375 + .006 * i, b0 + .001 + .0006 * i), BA, (0, 0, -8 - 14 * i), .0003) for i in range(3)]
    ror([(-.16, -.43, b0 + .007), (.12, -.455, b0 + .007)], .0065, KN, 14, 1); [ror([(a, -.43 - .025 * (a + .16) / .28, b0 + .007), (a + .03, -.43 - .025 * (a + .19) / .28, b0 + .007)], .0068, enkel('#ece6d8', .3), 14, 1) for a in (-.16, .09)]
    with grupp((-.10, -.24, b0)): koppfat(porslin(), enkel('#2b1a10', .3), (0, 0, 0), 40, MS, fyllt=.02)
    with grupp((.12, -.20, b0), 0):  # glasögon och mustaschkam
        for x in (-.027, .027): lagg(svarv([(.021, -.001), (.0225, 0), (.021, .001), (.0205, 0), (.021, -.001)], GU, 40, 0), (x, 0, .021), (80, 0, 0))
        ror([(-.006, 0, .026), (0, -.002, .029), (.006, 0, .026)], .001, GU, 8); [ror([(sg * .05, 0, .024), (sg * .052, .05, .016), (sg * .05, .11, .002)], .001, GU, 8) for sg in (-1, 1)]; lada(.09, .014, .003, (.13, -.02, .003), enkel('#5a3416', .2), .001, (0, 0, 15))
    kort(1.0, .30, (.0, -.36, b0 + .0006), bildmat(papper(1000, 300, '#c9b796', 10, 105, .15), 'duk-smink', .95, .4), (0, 0, 0), .0008)
with grupp((.12, 1.02, 0), 170): stol(sammet('#7a1c22', .4), MAH, .46, .42)
PK += [('spegeln', gf.v(0, -.07, 1.44))]

# ---------- Byrån med lådan ----------
SYM = ['agg', 'fagel', 'eld', 'aska', 'mane', 'hand', 'oga', 'nyckel']
def symbol(d, n, x, y, s, c):
    if n == 'agg': d.polygon([(x + s * .30 * math.sin(a) * (1 - .16 * math.cos(a)), y + s * .02 - s * .42 * math.cos(a)) for a in np.linspace(0, 2 * pi, 60)], c)
    if n == 'fagel':
        d.polygon([(x + s * a, y + s * b) for a, b in kurva([(-.42, .10), (-.15, -.02), (.02, -.05), (.18, -.22), (.30, -.24), (.36, -.14), (.30, .02), (.12, .20), (-.12, .22), (-.28, .16)], 6, True)], c); d.polygon([(x + s * a, y + s * b) for a, b in ((.35, -.2), (.5, -.13), (.35, -.1))], c); d.polygon([(x + s * a, y + s * b) for a, b in kurva([(.05, .02), (-.05, -.30), (-.32, -.42), (-.22, -.12), (-.16, .06)], 6, True)], c); [d.line([x + s * q, y + s * .2, x + s * (q + .03), y + s * .4], c, int(s * .035)) for q in (-.02, .08)]
    if n == 'eld':
        d.polygon([(x + s * a, y + s * b) for a, b in kurva([(0, -.48), (.12, -.22), (.26, -.02), (.28, .22), (.12, .40), (-.12, .40), (-.28, .22), (-.24, -.02), (-.13, -.12), (-.08, -.28)], 6, True)], c); d.polygon([(x + s * a, y + s * b) for a, b in kurva([(.02, -.05), (.12, .16), (.06, .34), (-.07, .34), (-.13, .18), (-.04, .06)], 6, True)], '#e9dfc4')
    if n == 'aska': d.polygon([(x + s * a, y + s * b) for a, b in kurva([(-.44, .30), (-.24, .08), (-.08, -.06), (.06, -.08), (.2, .06), (.44, .30)], 6)] + [(x + s * .44, y + s * .34), (x - s * .44, y + s * .34)], c); [d.line([(x + s * (o + .05 * math.sin(t * 6)), y + s * (-.14 - t * .3)) for t in np.linspace(0, 1, 14)], c, int(s * .045)) for o in (-.1, .1)]
    if n == 'mane': d.ellipse([x - s * .38, y - s * .4, x + s * .34, y + s * .32 + s * .08], c); d.ellipse([x - s * .16, y - s * .42, x + s * .5, y + s * .26], '#e9dfc4')
    if n == 'hand': d.rounded_rectangle([x - s * .2, y - s * .05, x + s * .2, y + s * .36], int(s * .1), c); [d.rounded_rectangle([x - s * .2 + q * s * .103, y - s * (.36 + (.08 if q in (1, 2) else 0)), x - s * .2 + q * s * .103 + s * .088, y + s * .1], int(s * .04), c) for q in range(4)]; d.line([x + s * .16, y + s * .2, x + s * .36, y - s * .02], c, int(s * .1))
    if n == 'oga': d.polygon([(x + s * a, y + s * b) for a, b in kurva([(-.46, 0), (-.2, -.2), (0, -.25), (.2, -.2), (.46, 0), (.2, .2), (0, .25), (-.2, .2)], 5, True)], c); d.ellipse([x - s * .16, y - s * .16, x + s * .16, y + s * .16], '#e9dfc4'); d.ellipse([x - s * .08, y - s * .08, x + s * .08, y + s * .08], c)
    if n == 'nyckel': d.ellipse([x - s * .17, y - s * .46, x + s * .17, y - s * .12], c); d.ellipse([x - s * .08, y - s * .37, x + s * .08, y - s * .21], '#e9dfc4'); d.rectangle([x - s * .04, y - s * .14, x + s * .04, y + s * .42], c); d.rectangle([x, y + s * .22, x + s * .18, y + s * .29], c); d.rectangle([x, y + s * .34, x + s * .15, y + s * .42], c)
LK = M('lack'); c_ = LK.co(); LK.ut(LK.p(LK.mix(LK.ramp(LK.brus(c_, 7, 6, .7), (.5, 0.0), (.8, .5)), '#0d0706', '#2a0c08'), LK.math('ADD', .10, LK.math('MULTIPLY', LK.brus(c_, 12, 6, .7), .18)), 0, **{'Coat Weight': 1.0, 'Coat Roughness': .06}))
LX, LB, LD, LH, LT = 1.44, .40, .26, .135, .045
with grupp((LX, Y, 0), -8) as gby:
    bh = .88; BY = mahogny('x', 1.3); lada(.84, .42, bh - .14, (0, -.235, bh / 2 + .05), MAH, .008); lada(.90, .47, .035, (0, -.235, bh - .017), BY, .012); [lada(.07, .07, .1, (x, y, .05), MAH, .012) for x in (-.36, .36) for y in (-.08, -.40)]
    for z in (.22, .44, .66): lada(.76, .016, .195, (0, -.445, z + .03), BY, .006); [(lagg(svarv([(0, .004), (.02, .003), (.022, 0), (0, 0)], MS, 24, 0), (x, -.452, z + .035), (90, 0, 0)), ror([(x - .03, -.458, z + .035), (x - .03, -.475, z + .02), (x, -.48, z + .008), (x + .03, -.475, z + .02), (x + .03, -.458, z + .035)], .0035, MS, 10)) for x in (-.22, .22)]; lada(.014, .003, .022, (0, -.454, z + .045), MS, .001)
    kort(.62, .36, (0, -.24, bh + .001), bildmat(papper(900, 520, '#b9a684', 9, 111, .2), 'duk-byra', .95, .4), (0, 0, 2), .001)
    with grupp((0, -.245, bh + .003), 0) as gla:
        w = .008
        lada(LB, w, LH, (0, LD / 2 - w / 2, LH / 2), LK.m, .003); [lada(w, LD, LH, (x * (LB / 2 - w / 2), 0, LH / 2), LK.m, .003) for x in (-1, 1)]; lada(LB, LD, w, (0, 0, w / 2), LK.m, .003)
        lada(LB, w, .022, (0, -LD / 2 + w / 2, .011), LK.m, .003); lada(LB, w, .026, (0, -LD / 2 + w / 2, LH - .013), LK.m, .003); xs = [-.129, -.043, .043, .129]; ed = [-LB / 2] + [q for x in xs for q in (x - .036, x + .036)] + [LB / 2]
        for i in range(0, 10, 2): lada(ed[i + 1] - ed[i], w, LH - .04, ((ed[i] + ed[i + 1]) / 2, -LD / 2 + w / 2, LH / 2), LK.m, .001)
        lada(LB - .02, .004, LH - .02, (0, -LD / 2 + .085, LH / 2), MORK, 0)
        for x in xs: tavelram(.072, LH - .048, .006, .005, MS, (x, -LD / 2, LH / 2 - .002))
        im = Image.new('RGB', (8 * 300, 380), '#e9dfc4'); a_ = np.asarray(papper(2400, 380, '#e9dfc4', 5, 113, 0)); im = Image.fromarray(a_); d = ImageDraw.Draw(im); [(lambda q: (symbol(ImageDraw.Draw(q), n, 150, 150, 250, '#1c1410'), im.paste(q.rotate(90), (300 * i, 40)), d.line([300 * i, 0, 300 * i, 380], '#a08a5a', 5)))(Image.new('RGB', (300, 300), '#e9dfc4')) for i, n in enumerate(SYM)]; RM = bildmat(im, 'ringar', .3, .03); RING = []
        for x in xs:
            with grupp((x, -LD / 2 + .038, LH / 2 - .002)) as gr:
                R_ = .046; vs = []; uv = []; n = 64
                for i in range(n + 1): a = 2 * pi * i / n; vs += [(-.024, -R_ * math.cos(a), R_ * math.sin(a)), (.024, -R_ * math.cos(a), R_ * math.sin(a))]; uv += [(1 - i / n + 1 / 16, 0), (1 - i / n + 1 / 16, 1)]
                # bilden ligger liggande i texturen: vrid så att symbolerna står upp på framsidan
                me = uvobj(vs, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], uv, RM); ratt(me)
                for sx in (-1, 1): sv = svarv([(0, -.004), (R_ + .002, -.004), (R_ + .004, 0), (R_ + .002, .004), (0, .004)], MS, 96, 0, form=lambda X_, Y_, Z, a: (X_ * (1 + .012 * math.sin(32 * a)), Y_ * (1 + .012 * math.sin(32 * a)), Z)); lagg(sv, (sx * .028, 0, 0), (0, 90, 0))
            RING.append(gr.e)
        [(lada(.004, .003, .010, (x + s_ * .0335, -LD / 2 - .005, LH / 2 - .002), enkel('#8a1a14', .3), .001)) for x in xs for s_ in (-1, 1)]
        for sx in (-1, 1):
            for sz in (.016, LH - .016): lada(.03, .002, .026, (sx * (LB / 2 - .015), -LD / 2 - .001, sz), MS, .001)
        SR = sammet('#7a1218', .3); lada(LB - 2 * w, LD - .1, .02, (0, .04, w + .012), SR, .006); lada(LB - 2 * w, .003, LH - w, (0, LD / 2 - w - .002, LH / 2), SR, 0); [lada(.003, LD - .1, LH - w, (x * (LB / 2 - w - .002), .04, LH / 2), SR, 0) for x in (-1, 1)]; lada(LB - 2 * w, .003, LH - w - .002, (0, -LD / 2 + .088, LH / 2), SR, 0)
        with grupp((0, LD / 2, LH)) as glo:  # locket, gångjärn i origo
            lada(LB + .008, LD + .008, .012, (0, -LD / 2, LT - .006), LK.m, .005, seg=4); [lada(LB + .006, .010, LT - .006, (0, y, (LT - .006) / 2 + .001), LK.m, .003) for y in (-.004, -LD + .004)]; [lada(.010, LD + .006, LT - .006, (x * (LB / 2 - .002), -LD / 2, (LT - .006) / 2 + .001), LK.m, .003) for x in (-1, 1)]; lada(LB - .02, LD - .02, .004, (0, -LD / 2, LT - .015), SR, 0)
            im = Image.new('RGBA', (1600, 1040), (0, 0, 0, 0)); d = ImageDraw.Draw(im); g_ = (222, 172, 84, 255); d.rounded_rectangle([50, 50, 1550, 990], 60, outline=g_, width=9); d.rounded_rectangle([78, 78, 1522, 962], 44, outline=g_, width=3); skriv(d, (800, 760), 'Börja med ägget.', f('dancing-script', 218, 700), g_); fenix(d, 800, 390, 470, g_); [fenix(d, x, 170, 110, g_) for x in (190, 1410)]; GT = bildmat(im, 'locktext', .3, .02, alfa=True); GT.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = .75; kort(LB - .01, LD - .006, (0, -LD / 2, LT + .0006), GT, (0, 0, 0), 0)
        LM = bildmat(papper(900, 700, '#f1ebdc', 4, 115, .10), 'lappen', .85, .25)  # en hopvikt lapp mot den bakre sammetsväggen
        with grupp((-.01, .012, .040), -7, 34) as gno:
            ark(.20, .125, (0, .0625, 0), LM, 0, .0010, 3); ror([(-.10, .125, .001), (0, .127, .0012), (.10, .125, .001)], .0012, LM, 8)
            fl = ark(.20, .108, (0, 0, 0), LM, .6, .0018, 8); fl.data.transform(Matrix.Translation((0, -.054, 0))); fl.location = (0, .125, .001); fl.rotation_euler = (rad(-24), 0, rad(.6))
    with grupp((-.33, -.13, bh)): svarv([(0, 0), (.05, 0), (.055, .01), (.02, .02), (.012, .05), (.016, .1), (.03, .13), (.028, .135), (.012, .13), (0, .13)], MS, 40, 4); cyl(.011, .11, (0, 0, .13), enkel('#e6dcc4', .5), fas=.003); ror([(0, 0, .24), (.002, 0, .252)], .001, KN, 6, 1)
    ljus('AREA', (-.25, -1.0, 1.7), (0, -.25, bh), 5.5, '#ffd6a8', .35, syns=False)
LADA_V = lambda *p: gby.v(p[0], p[1] - .245, p[2] + .883)
PK += [('ladan', LADA_V(0, 0, .09))]

# ---------- Klockan ----------
with grupp((LX, Y, 2.12), -6) as gkc:
    im = papper(1200, 1200, '#ece3cc', 3, 121, .02); d = ImageDraw.Draw(im); c = 600
    for i in range(60): a = i * pi / 30; r0 = 500 if i % 5 else 470; d.line([c + r0 * math.sin(a), c - r0 * math.cos(a), c + 535 * math.sin(a), c - 535 * math.cos(a)], '#1a1410', 5 if i % 5 else 14)
    [skriv(d, (c + 385 * math.sin(i * pi / 6), c - 385 * math.cos(i * pi / 6) - 8), str(i or 12), f('playfair-display', 128, 600), '#1a1410') for i in range(12)]; fenix(d, c, 420, 130, '#8a2a1c'); skriv(d, (c, 790), 'LILLA FENIX', f('playfair-display', 48, 600), '#1a1410', spar=5)
    n = 96; o = uvobj([(0, 0, 0)] + [(.15 * math.sin(2 * pi * i / n), 0, .15 * math.cos(2 * pi * i / n)) for i in range(n)], [(0, i + 1, (i + 1) % n + 1) for i in range(n)], [(.5, .5)] + [(.5 + .5 * math.sin(2 * pi * i / n), .5 + .5 * math.cos(2 * pi * i / n)) for i in range(n)], bildmat(im, 'urtavla', .5, .02)); lagg(o, (0, -.03, 0))
    lagg(svarv([(.148, .03), (.150, .042), (.158, .05), (.17, .046), (.182, .03), (.186, .0), (.0, .0)], MAH, 96, 4), (0, 0, 0), (90, 0, 0)); lagg(svarv([(.146, .031), (.147, .04), (.152, .044), (.154, .038)], MS, 96, 0), (0, 0, 0), (90, 0, 0))
    for a, l, b_, y in ((8 * 30 + 5, .078, .010, -.036), (60, .118, .007, -.040)): q = lada(b_, .002, l + .022, (0, 0, 0), KN, .0008); q.location = ((l / 2 - .011) * math.sin(rad(a)), y, (l / 2 - .011) * math.cos(rad(a))); q.rotation_euler = (0, rad(a), 0)
    lagg(cyl(.008, .012, (0, 0, 0), MS), (0, -.034, 0), (90, 0, 0)); o = svarv([(0, .012), (.08, .010), (.148, 0)], rutglas(styrka=.7), 64, 4); lagg(o, (0, -.042, 0), (90, 0, 0))
    ljus('AREA', (-.2, -.9, .1), (0, 0, 0), 2.5, '#ffd6a8', .3, syns=False)
PK += [('klockan', gkc.v(0, 0, 0))]

# ---------- Bokhyllan ----------
with hoger() as gh:  # lokalt x = -rummets y
    HB, HH, HD = 1.28, 2.2, .29; hx = .02
    [lada(.03, HD, HH, (hx + s_ * HB / 2, -HD / 2, HH / 2), EK, .004) for s_ in (-1, 1)]; lada(HB, .012, HH, (hx, -.008, HH / 2), EK, 0); lada(HB + .08, HD + .04, .035, (hx, -HD / 2, HH + .015), EKX, .01); lada(HB, HD - .02, .10, (hx, -HD / 2, .05), EK, .004)
    ZS = [.11, .55, .93, 1.32, 1.72]; [lada(HB - .03, HD - .006, .024, (hx, -HD / 2, z - .012), EKX, .003) for z in ZS]
    SVART = [lader(q, r_, .35) for q, r_ in (('#0c0b0b', .42), ('#100e0d', .5), ('#0a0a0c', .36))]; rg = random.Random(12)
    def parm(x, z, w_, h_, d_=.205, titel=None, m=None, i=0, lut=0):
        with grupp((x + w_ / 2, -HD + .062 + d_ / 2, z), 0) as g:
            mm_ = m or rg.choice(SVART); lada(w_ - .002, d_, h_, (0, 0, h_ / 2), mm_, .005); [lada(w_, .004, .003, (0, -d_ / 2 - .0005, q * h_), mm_, .001) for q in (.12, .16, .84, .88)]
            if titel:
                im = Image.new('RGB', (400, 150), '#14100e') if True else None; im = papper(420, 150, '#d9cba6', 5, 130 + i, .15); skriv(ImageDraw.Draw(im), (210, 74), titel, f('dancing-script', 78 if len(titel) < 9 else 60 if len(titel) < 13 else 48, 700), '#1a1410'); kort(h_ * .46, w_ * .74, (0, -d_ / 2 - .0008, h_ * .54), bildmat(im, f'rygg{i}', .8), (90, 0, 0), 0).rotation_euler = (rad(90), rad(-90), 0)
        if lut: g.e.rotation_euler = (0, rad(lut), 0)
    # hyllan med luckan
    z = ZS[3]; x = hx - HB / 2 + .03; TI = ['Mynt', 'Kort I', 'Kort II', 'Silke', 'Rep', None, 'Rök', 'Duvor', 'Ringar', 'Bollar', None, 'Tankar', 'Lås', 'Eld', 'Kanin', 'Hattar', 'Ballonger', 'Mat']
    LG = None
    for i, t in enumerate(TI):
        w_ = rg.uniform(.050, .066); h_ = .285 + rg.uniform(-.006, .006)
        if i == 9: LG = (x + .002, x + .066); x += .068
        if x + w_ > hx + HB / 2 - .02: break
        parm(x, z, w_, h_, titel=t, i=i); x += w_ + .001
    damm(HB - .04, HD - .02, (hx, -HD / 2, z + .0012), .62, [(LG[0] - hx, LG[1] - hx, -.06 - .09, .14)], fro=1)
    im = papper(700, 170, '#efe4c2', 3, 160, .1); skriv(ImageDraw.Draw(im), (350, 78), 'RÖR INTE', f('dancing-script', 132, 700), '#1a1410'); kort(.135, .0328, ((LG[0] + LG[1]) / 2 - .01, -HD - .0045, z - .016), bildmat(im, 'ror-inte', .7), (90, -1.2, 0), .0008); [lagg(svarv([(0, .003), (.003, .002), (.004, 0), (0, 0)], MS, 12, 0), ((LG[0] + LG[1]) / 2 - .01 + q * .062, -HD - .006, z - .016), (90, 0, 0)) for q in (-1, 1)]
    # övriga hyllor
    z = ZS[2]; x = hx - HB / 2 + .03
    for i in range(12):
        w_ = rg.uniform(.05, .066)
        if i == 7: x += .015
        parm(x, z, w_, .285 + rg.uniform(-.008, .005), titel=[None, 'Kvitton', 'Turné', 'Turné', 'Turné', None, 'Brev', 'Affischer', 'Noter', 'Djur', 'Skisser', None][i], i=40 + i); x += w_ + .001
    damm(HB - .04, HD - .02, (hx, -HD / 2, z + .0012), .5, fro=2)
    with grupp((hx + .44, -.17, z)): svarv([(0, 0), (.06, 0), (.065, .012), (.04, .03), (.035, .04), (.05, .05), (0, .05)], MAH, 48, 3); lagg(bas.svarv([(0, 0), (.045, .012), (.062, .04), (.07, .07), (.062, .10), (.045, .125), (0, .14)], glas(skugga=.8), 64, 8), (0, 0, .045))
    z = ZS[4]; x = hx - HB / 2 + .03; BOK = [malat(q, .5) for q in ('#4a1a16', '#1f3a34', '#6a5228', '#2a2c44', '#3a2618', '#7a6a4a')]
    for i in range(16): w_ = rg.uniform(.02, .048); h_ = rg.uniform(.19, .27); lada(w_ - .001, .16, h_, (x + w_ / 2, -HD + .15, z + h_ / 2), BOK[i % 6], .003); [lada(w_, .002, .004, (x + w_ / 2, -HD + .0695, z + h_ * q), GU, 0) for q in (.2, .8)]; x += w_
    with grupp((hx + .16, -.17, z)): [svarv([(0, .075), (.022, .074), (.024, .07), (.033, .01), (.037, .004), (.035, 0), (0, .0)], MS, 40, 0).__setattr__('location', (q * .085, .03 * (q % 2), 0)) for q in range(3)]; [lagg(svarv([(0, -.012), (.0085, -.0085), (.012, 0), (.0085, .0085), (0, .012)], enkel('#a51a18', .5), 24, 4), (-.02 + .04 * q, -.07, .013)) for q in range(3)]
    with grupp((hx + .52, -.16, z), -12): lada(.17, .17, .2, (0, 0, .1), malat('#7a1c16', .4), .004); [lada(.172, .172, .012, (0, 0, q), GU, .003) for q in (.02, .18)]; im = Image.new('RGBA', (400, 400), (0, 0, 0, 0)); symbol(ImageDraw.Draw(im), 'mane', 200, 200, 330, (222, 172, 84, 255)); 
    z = ZS[1]; [lada(b_, .22, h_, (x_, -.16, z + h_ / 2), m, .005) for x_, b_, h_, m in ((-.44, .32, .17, enkel('#6b4a2a', .85)), (-.45, .26, .1, enkel('#54606a', .85)), (.08, .3, .24, enkel('#7a6a4a', .85)))][:0]
    for x_, b_, h_, c, t, i in ((-.43, .34, .19, '#6b4a2a', 'Näsdukar, röda', 0), (-.04, .36, .25, '#5a5f58', 'Lösa skägg', 1), (.40, .36, .16, '#7a6a4a', 'Fjädrar', 2), (.40, .30, .12, '#6e3a2a', 'Glober', 3)):
        zz = z + (.162 if i == 3 else 0); lada(b_, .23, h_, (hx + x_, -.155, zz + h_ / 2), enkel(c, .85), .004); lada(b_ + .008, .238, .045, (hx + x_, -.155, zz + h_ - .02), enkel(c, .85), .004); im = papper(500, 170, '#efe6cf', 4, 170 + i, .12); skriv(ImageDraw.Draw(im), (250, 82), t, f('dancing-script', 74, 600), '#1a1410'); kort(.15, .051, (hx + x_, -.274, zz + h_ * .42), bildmat(im, f'kartong{i}', .8), (90, 0, [-1, 2, 0, -2][i]), 0)
    z = ZS[0]; [lada(.30, .25, .035, (hx - .42, -.15, z + .018 + .036 * i), BOK[(i * 3) % 6], .004, (0, 0, rg.uniform(-6, 6))) for i in range(7)]
    with grupp((hx + .05, -.15, z)): [lagg(svarv([(.075, -.004), (.079, 0), (.075, .004), (.071, 0), (.075, -.004)], KR, 64, 4), (.035 * i - .05, 0, .08), (80, 0, 70 - 8 * i)) for i in range(5)]
    with grupp((hx + .43, -.15, z)): lada(.34, .24, .22, (0, 0, .11), lader('#3a2012', .4), .012); [lada(.03, .245, .225, (q, 0, .111), lader('#1a0f08', .4), .004) for q in (-.1, .1)]; ror([(-.05, -.125, .13), (-.05, -.15, .12), (.05, -.15, .12), (.05, -.125, .13)], .007, lader('#1a0f08', .4), 10)
    # ovanpå hyllan
    with grupp((hx - .3, -.15, HH + .033)): lada(.42, .24, .13, (0, 0, .065), lader('#5a3a1c', .5), .012); [lada(.03, .245, .134, (q, 0, .066), lader('#2a180c', .4), .004) for q in (-.13, .13)]
    with grupp((hx + .3, -.15, HH + .033)): svarv([(0, 0), (.07, 0), (.10, .05), (.105, .12), (.07, .19), (.05, .22), (.062, .25), (.055, .25), (.04, .22), (0, .2)], malat('#2a4a48', .25), 48, 6)
    ljus('AREA', (0, -1.4, 2.3), (0, -.1, 1.3), 8, '#ffd6a8', .5, syns=False)
PK += [('hyllan', gh.v(.02, -.29, 1.42))]

# ---------- Fönstret ----------
with vanst() as gw:
    ram_(FX0, FX1, FZ0, FZ1, .09, .05, VIT, -.01); lada(FX1 - FX0 + .26, .17, .03, ((FX0 + FX1) / 2, -.05, FZ0 - .1), VIT, .008); mx = (FX0 + FX1) / 2; mz_ = (FZ0 + FZ1) / 2
    [lada(FX1 - FX0, .16, .02, (mx, .08, z), VIT, 0) for z in (FZ0, FZ1)]; [lada(.02, .16, FZ1 - FZ0, (x, .08, mz_), VIT, 0) for x in (FX0, FX1)]
    [lada(.045, .04, FZ1 - FZ0, (x, .1, mz_), VIT, .006) for x in (FX0 + .02, mx, FX1 - .02)]; [lada(FX1 - FX0, .04, .045, (mx, .1, z), VIT, .006) for z in (FZ0 + .02, FZ1 - .02)]; lada(FX1 - FX0, .03, .025, (mx, .1, FZ0 + .68), VIT, .005)
    FR = M('frost'); c = FR.co(); v = FR.n('TexVoronoi', feature='DISTANCE_TO_EDGE', i={'Vector': c, 'Scale': 11}).outputs[0]; kf = FR.math('ADD', FR.brus(c, 7, 8, .7, 1.5), FR.math('MULTIPLY', v, .6)); em = FR.n('Emission', i={'Color': FR.ramp(kf, (.35, '#1c3a68'), (.6, '#5b8ac4'), (.82, '#c8dcf4')), 'Strength': 1.2}); g_ = FR.n('BsdfGlossy', i={'Roughness': .12}); x_ = FR.n('MixShader', i={0: .1}); FR.satt(x_.inputs[1], em.outputs[0]); FR.satt(x_.inputs[2], g_.outputs[0]); FR.ut(x_.outputs[0]); kort(FX1 - FX0, FZ1 - FZ0, (mx, .11, mz_), FR.m, (90, 0, 0), 0)
    SN = enkel('#dfe8f5', .7, 0, **{'Subsurface Weight': .3, 'Subsurface Radius': (.05, .06, .08)}); [svarv([(0, .04), (.10, .03), (.2, .008), (.21, 0), (0, 0)], SN, 40, 5, form=lambda x, y, z, a: (x, y * .10, z)).__setattr__('location', (mx + q, .09, FZ0 + .035)) for q in (-.24, .2)]
    ljus('AREA', (mx, .02, mz_), (mx, -2, .6), 9, '#8fb4ea', .8, .95, syns=False)
    lagg(cyl(.012, 1.35, (0, 0, 0), MS), (mx - .675, -.09, 2.33), (0, 90, 0)); GA = sammet('#5a3b1e', .35)
    for sg in (-1, 1): o = gardin(.42, 1.62, GA, 6, .035, (.75, .5), 1, 11 + sg); lagg(o, (mx + sg * .64, -.09, .70), (0, 0, 0), (-sg, 1, 1)); ror([(mx + sg * .66, -.02, 1.45), (mx + sg * .6, -.14, 1.42), (mx + sg * .45, -.14, 1.43), (mx + sg * .42, -.02, 1.46)], .008, GU, 10)

# ---------- Bordet med champagnen ----------
with grupp((-1.52, .56, 0), 68) as gc:
    BH = .74; svarv([(0, 0), (.02, .0), (.028, .08), (.02, .2), (.035, .4), (.02, .6), (.05, BH - .04), (0, BH - .035)], MAH, 40, 5); [ror([(0, 0, .16), (.12 * math.cos(a), .12 * math.sin(a), .13), (.24 * math.cos(a), .24 * math.sin(a), .015)], lambda t: .022 - .008 * t, MAH, 12) for a in (.5, 2.6, 4.7)]; cyl(.36, .025, (0, 0, BH - .025), MAHX, seg=96)
    DU = tyg('#d9d0bc', 260, .92, .2, .3); N, K = 40, 144; vs = [(0, 0, BH + .002)]; fs = []
    for j in range(1, N + 1):
        t = j / N * .56; 
        for i in range(K):
            a = 2 * pi * i / K
            if t < .365: r_, z = t, BH + .002
            else: q = t - .365; r_ = .368 + q * (.10 + .16 * math.sin(9 * a + .6 * math.sin(2 * a)) * min(1, q * 6)); z = BH + .002 - q * .97 - .012 * math.sin(3 * a + 1) * q * 5
            vs.append((r_ * math.cos(a), r_ * math.sin(a), z))
    fs = [(0, 1 + i, 1 + (i + 1) % K) for i in range(K)] + [(1 + (j - 1) * K + i, 1 + j * K + i, 1 + j * K + (i + 1) % K, 1 + (j - 1) * K + (i + 1) % K) for j in range(1, N) for i in range(K)]; ratt(obj(vs, fs, DU))
    T0 = BH + .003; GLS = glas(skugga=.75); SI = krom()
    with grupp((-.13, .10, T0)):  # ishinken
        svarv([(0, .0), (.062, 0), (.066, .008), (.074, .02), (.09, .1), (.10, .185), (.106, .192), (.104, .198), (.097, .192), (.087, .1), (.07, .025), (0, .02)], SI, 96, 5); [(ror([(sg * .098, -.02, .165), (sg * .125, -.018, .17), (sg * .13, 0, .15), (sg * .125, .018, .17), (sg * .098, .02, .165)], .005, SI, 12)) for sg in (-1, 1)]
        cyl(.094, .002, (0, 0, .150), glas(ior=1.33, skugga=.8), fas=.0005)
        with grupp((.012, .01, .03), 20, 14):
            GR = enkel('#0a2414', .08, 0, **{'Coat Weight': 1.0, 'Transmission Weight': .25}); svarv([(0, 0), (.04, 0), (.043, .01), (.043, .17), (.036, .21), (.017, .26), (.0145, .30), (0, .3)], GR, 64, 5); svarv([(.0175, .25), (.0165, .285), (.0165, .325), (.012, .338), (0, .34)], massing(.3, '#c9983c', .2), 48, 3); svarv([(.0168, .302), (.0185, .306), (.0168, .31)], massing(.25, '#c9983c', .2), 48, 2)
            im = papper(700, 420, '#efe6c8', 3, 181, .06); d = ImageDraw.Draw(im); d.rectangle([20, 20, 680, 400], outline='#a8803a', width=6); fenix(d, 350, 130, 150, '#a8803a'); skriv(d, (350, 260), 'Veuve Mirage', f('playfair-display', 82, 600), '#1a1410'); skriv(d, (350, 345), 'BRUT', f('playfair-display', 44, 500), '#1a1410', spar=10); v_ = []; u_ = []; [(v_.extend([(.0436 * math.sin(a), -.0436 * math.cos(a), .06), (.0436 * math.sin(a), -.0436 * math.cos(a), .135)]), u_.extend([((a + 1.35) / 2.7, 0), ((a + 1.35) / 2.7, 1)])) for a in np.linspace(-1.35, 1.35, 25)]; uvobj(v_, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(24)], u_, bildmat(im, 'flaska', .5))
        o = svarv([(.1, 0), (.108, .004), (.104, .02), (.09, .02)], DU, 64, 3); lagg(o, (0, 0, .188), (0, 0, 0), (1.02, .5, 2.2)).hide_render = True
    kp = svarv([(0, .0), (.030, .0), (.032, .0015), (.012, .005), (.0042, .012), (.0035, .055), (.0045, .082), (.012, .088), (.034, .1), (.045, .122), (.0465, .134), (.0455, .1345), (.044, .123), (.033, .1022), (.012, .0905), (0, .0895)], GLS, 72, 6); kp.hide_render = True
    PO = [(.12, .155), (.215, .06), (.10, .045), (.225, -.055), (.125, -.065), (.035, -.115), (.14, -.175)]
    for i, (x, y) in enumerate(PO): q = kopia(kp, (x, y, T0), (0, 0, i * 40)); q.hide_render = False
    im = papper(1100, 800, '#f4eedd', 2, 182, .05); d = ImageDraw.Draw(im); d.rectangle([26, 26, 1074, 774], outline='#b08a3c', width=5); skriv(d, (550, 345), 'Till er alla,\nnär ni har\nlugnat er.', f('dancing-script', 176, 600), '#1a1a2a', rad_=1.05); skriv(d, (930, 680), 'F.', f('dancing-script', 170, 700), '#1a1a2a')
    with grupp((-.13, -.15, T0 + .001), -8) as gko: kort(.165, .12, (0, 0, .058), bildmat(im, 'kort-f', .7, .05), (72, 0, 0), .0008); kort(.165, .12, (0, .038, .058), enkel('#efe8d6', .7), (108, 0, 0), .0008)
    with grupp((.0, .235, T0), 15): lada(.24, .16, .022, (0, 0, .011), DU, .008, seg=4); lada(.24, .08, .018, (0, -.04, .03), DU, .008, seg=4)
    ljus('AREA', (-.25, -.7, 1.75), (0, 0, BH), 3.0, '#ffd6a8', .3, syns=False)
PK += [('glasen', gc.v(0, 0, BH + .09))]

# ---------- Fåtöljen och golvlampan ----------
with grupp((-1.62, -.42, 0), 78) as gfa:
    SO = sammet('#27443c', .4); lada(.66, .62, .2, (0, 0, .26), SO, .05, seg=6); o = lada(.52, .58, .16, (0, -.05, .41), SO, .06, seg=8); o.data.polygons.foreach_set('use_smooth', [True] * 6); [ror([(sg * .3, -.27, .1), (sg * .31, -.28, .0)], lambda t: .024 - .01 * t, MAH, 12, 2) for sg in (-1, 1)]
    for sg in (-1, 1): lada(.13, .60, .30, (sg * .32, -.01, .46), SO, .05, seg=6); lagg(cyl(.07, .6, (0, 0, 0), SO, fas=.02), (sg * .335, .29, .60), (90, 0, 0))
    o = stoppning(.62, .66, SO, .15, .03, 80, enkel('#1d3830', .7), .02); lagg(o, (0, .20, .42), (-10, 0, 0)); lada(.68, .12, .68, (0, .32, .74), SO, .055, (-10, 0, 0), 6)
    PL = rutigt('#7a2a22', '#3a1a1c', '#c8a878', 10); v_ = []; f_ = []; nx, nz = 40, 60  # pläd över ryggen
    for j in range(nz + 1):
        for i in range(nx + 1): u, s_ = i / nx - .5, j / nz * .95; y, z = (.225 - .0 - (.40 - s_) * .10, 1.08 - (.40 - s_)) if s_ < .40 else ((.225 + (s_ - .40) / .16 * .17, 1.095 + .02 * math.sin(pi * (s_ - .4) / .16)) if s_ < .56 else (.40 - (s_ - .56) * -.10, 1.09 - (s_ - .56))); v_.append((u * .42 + .10 + .02 * math.sin(s_ * 6), y - (.022 if s_ < .4 else 0) + .008 * math.sin(u * 30 + s_ * 4), z + .008 * math.sin(u * 18)))
    f_ = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(nz) for i in range(nx)]; o = obj(v_, f_, PL); mod(o, 'SOLIDIFY', thickness=.008)
    im = papper(900, 640, '#d9cfb4', 6, 191, .1); d = ImageDraw.Draw(im); skriv(d, (450, 70), 'Skeppsviks Allehanda', f('playfair-display', 64, 700), '#1a1612'); d.line([30, 115, 870, 115], '#1a1612', 4); skriv(d, (450, 190), 'Mer snö väntas', f('playfair-display', 84, 700), '#120e0a'); [d.line([40 + 215 * c_, 280 + 26 * i, 225 + 215 * c_ - (60 if i == 12 else 0), 280 + 26 * i], '#8a8270', 7) for c_ in range(4) for i in range(13)]; ark(.32, .23, (.0, -.10, .494), bildmat(im, 'tidning', .9, .2), 14, .003, 4)
with grupp((-1.86, .02, 0)):
    svarv([(0, 0), (.13, 0), (.14, .015), (.06, .03), (.014, .05), (.011, 1.35), (0, 1.36)], MS, 48, 0); sk = M('skarm'); sz = sk.n('SeparateXYZ', i={'Vector': sk.co()}).outputs[2]; e = sk.n('Emission', i={'Color': sk.ramp(sz, (0, '#ffc27a'), (.2, '#e08a4a')), 'Strength': 1.7}); d_ = sk.n('BsdfDiffuse', i={'Color': '#b8784a'}); a_ = sk.n('AddShader'); sk.satt(a_.inputs[0], e.outputs[0]); sk.satt(a_.inputs[1], d_.outputs[0]); sk.ut(a_.outputs[0]); o = svarv([(.17, 0), (.16, .05), (.13, .13), (.075, .21)], sk.m, 64, 5, form=lambda x, y, z, a: (x * (1 + .02 * abs(math.cos(6 * a))), y * (1 + .02 * abs(math.cos(6 * a))), z)); lagg(o, (0, 0, 1.30)); o.visible_shadow = False; o.visible_diffuse = False
    fr_ = tyg('#b88a4a', 100); [ror([(.17 * math.cos(a), .17 * math.sin(a), 1.302), (.171 * math.cos(a), .171 * math.sin(a), 1.262)], .0014, fr_, 5, 1) for a in np.linspace(0, 2 * pi, 90, endpoint=False)]; ljus('POINT', (0, 0, 1.40), w=9, farg='#ffbf80', stl=.06, syns=False)

# ---------- Klädstången ----------
with grupp((-1.30, -1.50, 0), 180 + 4) as gr_:
    RL = 1.12; RZ = 1.72; [ror([(sg * RL / 2, 0, .08), (sg * RL / 2, 0, RZ)], .013, KR, 12, 1) for sg in (-1, 1)]; ror([(-RL / 2 - .05, 0, RZ), (RL / 2 + .05, 0, RZ)], .014, KR, 14, 1); [ror([(sg * RL / 2, -.24, .08), (sg * RL / 2, .24, .08)], .013, KR, 12, 1) for sg in (-1, 1)]; ror([(-RL / 2, 0, .12), (RL / 2, 0, .12)], .010, KR, 12, 1); [lagg(cyl(.03, .02, (0, 0, 0), KN), (sg * RL / 2 - .01, y, .032), (0, 90, 0)) for sg in (-1, 1) for y in (-.23, .23)]
    PLG = [(-.44, 58, tyg('#0d0d11', 320, .65, .4), dict(L=1.02, b=.42, krage='slag', knapp=KN, slag=enkel('#121217', .28), fro=21)), (-.33, 60, sammet('#5a1016', .5), dict(L=1.18, b=.44, krage='sta', knapp=MS, fro=22, vid=1.3)), (-.21, 56, sammet('#1c2350', .5), dict(L=.98, b=.43, krage='slag', knapp=MS, slag=GU, fro=23)), (-.09, 60, tyg('#2c2622', 220), dict(L=.95, b=.42, krage='slag', knapp=KN, fro=24))]
    for x, vr, m, k_ in PLG:
        with grupp((x, 0, RZ - .165), vr): rock(m, galge=TR, krok=KR, **k_)
    with grupp((.26, -.03, RZ - .165), -6) as gsk:
        SKJ = tyg('#e6e4dc', 420, .75, .15, .12); V = rock(SKJ, L=.80, b=.44, d=.12, veck=3, krage='skjorta', skjorta=True, knapp=enkel('#efece2', .15), fro=31, arml=.58, arm=.052, galge=TR, krok=KR, vid=1.05)
        im = papper(700, 420, '#efe2bd', 3, 192, .1); d = ImageDraw.Draw(im); d.ellipse([38, 185, 82, 229], '#2a2018'); skriv(d, (375, 205), 'efteråt', f('dancing-script', 200, 700), '#1a1a2a'); ror([(0, -.075, .0), (.015, -.10, -.06), (.01, -.112, -.115)], .0008, tyg('#c9b58a', 100), 6); kort(.125, .075, (.062, V(.02, .16, -1) - .034, -.135), bildmat(im, 'efterat', .75), (86, 5, 4), .0008)
    with grupp((.02, -.02, .14)): [lada(.09, .25, .05, (q * .12 - .06, 0, .03), enkel('#0a0a0c', .1, 0, **{'Coat Weight': 1.0}), .022, (0, 0, q * 5), 5) for q in range(2)]; [lada(.075, .1, .05, (q * .12 - .06, .07, .07), enkel('#0a0a0c', .1, 0, **{'Coat Weight': 1.0}), .022, (0, 0, q * 5), 5) for q in range(2)]
    ljus('AREA', (.5, -1.3, 2.1), (.2, 0, 1.2), 5, '#ffdcb4', .4, syns=False)
PK += [('skjortan', gsk.v(0, -.05, -.32))]

# ---------- Dörren ----------
with bak() as gdo:
    b, h = .86, 2.06; lada(b, .04, h, (0, .10, h / 2), VIT, .004)
    for z, hh in ((.42, .56), (1.02, .34), (1.60, .56)): tavelram(b - .34, hh, .035, .02, VIT, (0, .082, z))
    ram_(-b / 2, b / 2, -.12, h, .11, .06, VIT, -.01); [lada(.02, .12, h, (x * b / 2, .05, h / 2), VIT, 0) for x in (-1, 1)]; lada(b, .12, .02, (0, .05, h), VIT, 0); lada(b, .16, .02, (0, .03, .006), EKX, .004)
    x = b / 2 - .07; lada(.045, .006, .19, (x, .077, 1.02), MS, .003); ror([(x, .077, 1.05), (x, .03, 1.05), (x - .02, .024, 1.05), (x - .115, .026, 1.047)], .0085, MS, 14)
    [ror([(x_, .078, 1.80), (x_, .03, 1.79), (x_, .02, 1.82)], .005, MS, 10) for x_ in (-.12,)]
    with grupp((-.12, -.02, 1.76), 6): rock(sammet('#6a2430', .5), L=1.18, b=.40, d=.15, krage='slag', fro=41, veck=5, slag=enkel('#b08a3c', .35)); ror([(-.17, -.09, -.47), (0, -.115, -.49), (.05, -.12, -.5), (.06, -.125, -.9)], .008, GU, 10)
    im = Image.new('RGB', (900, 200), '#160d08'); d = ImageDraw.Draw(im); d.rectangle([12, 12, 888, 188], outline='#e0b566', width=5); skriv(d, (450, 97), 'TILL FOAJÉN', f('playfair-display', 96, 700), '#e0b566', spar=8); kort(.46, .102, (0, -.045, 2.20), bildmat(im, 'till-foajen', .4), (90, 0, 0), .004)
    aff = []
    for i, (w_, h_, bg, t1, t2, sym) in enumerate(((800, 1130, '#7a1f18', 'MIRANDO', 'Duvor, silke och\nett visst mått av allvar', 'fagel'), (800, 1130, '#1c3a40', 'STOR\nVARIETÉ', 'Lilla Fenix\nLördag och söndag', 'fenix'), (800, 1130, '#c08a34', 'MIRANDO', 'på turné i\nHälsingland', 'oga'))):
        im = papper(w_, h_, bg, 8, 200 + i, .25); d = ImageDraw.Draw(im); g_ = '#ecd9a6' if i < 2 else '#2a1410'; d.rectangle([28, 28, w_ - 28, h_ - 28], outline=g_, width=8); d.ellipse([160, 400, 640, 880], fill='#e9dfc4' if sym != 'fenix' else '#d8792a'); (fenix(d, 400, 660, 470, '#1c1410') if sym == 'fenix' else symbol(d, sym, 400, 640, 380, '#1c1410')); skriv(d, (400, 215), t1, f('playfair-display', 142 if i != 1 else 128, 800), g_, rad_=1.0); skriv(d, (400, 990), t2, f('playfair-display', 52, 600), g_); aff.append(bildmat(im, f'aff-loge{i}', .6, .1, .2))
    tavla(.44, .62, aff[0], MAH, (-.92, -.02, 1.62), .03, .025)
with vanst(): tavla(.42, .593, aff[1], MAH, (-.50, -.02, 1.72), .03, .025); tavla(.36, .508, aff[2], GU, (-1.35, -.02, 1.98), .03, .025, True)
with fram(): kort(.36, .508, (-1.42, -.006, 1.72), aff[2], (90, 1.5, 0), .001); [lagg(svarv([(0, .004), (.005, .003), (.006, 0), (0, 0)], MS, 12, 2), (-1.42 + x * .165, -.009, 1.72 + z * .235), (90, 0, 0)) for x in (-1, 1) for z in (-1, 1)]

# ---------- Buren ----------
BX, BY_, BZ = 1.42, -1.28, 1.22
with grupp((BX, BY_, 0), 180 + 48) as gbu:
    [ror([(0, 0, .55), (.10 * math.cos(a), .10 * math.sin(a), .3), (.25 * math.cos(a), .25 * math.sin(a), .0)], .011, MS, 12) for a in (.3, 2.4, 4.5)]; ror([(0, 0, .5), (0, 0, BZ)], .014, MS, 14, 1); svarv([(0, BZ - .03), (.05, BZ - .025), (.03, BZ - .005), (0, BZ)], MS, 32, 3)
    R_, HC = .20, .30; GM = massing(.25, '#c0913e', .35); cyl(R_ + .012, .035, (0, 0, BZ), GM, seg=96, fas=.006); cyl(R_ - .004, .004, (0, 0, BZ + .034), enkel('#c4ab7a', .95), fas=.001)
    st = ror([(R_, 0, BZ + .03), (R_, 0, BZ + HC * .5), (R_, 0, BZ + HC)] + [(R_ * math.cos(a), 0, BZ + HC + R_ * .95 * math.sin(a)) for a in np.linspace(.12, pi / 2 - .06, 9)], .0017, GM, 8, 3); st.hide_render = True
    for i in range(40):
        q = kopia(st, (0, 0, 0), (0, 0, i * 9)); q.hide_render = False
    [lagg(svarv([(r_, -.002), (r_ + .003, 0), (r_, .002), (r_ - .002, 0), (r_, -.002)], GM, 96, 0), (0, 0, z)) for r_, z in ((R_, BZ + .10), (R_, BZ + HC), (R_ * .80, BZ + HC + R_ * .57))]; svarv([(0, 0), (.02, .0), (.012, .015), (.016, .03), (0, .045)], GM, 32, 4).location = (0, 0, BZ + HC + R_ * .94); lagg(svarv([(.025, -.003), (.028, 0), (.025, .003), (.022, 0), (.025, -.003)], GM, 40, 0), (0, 0, BZ + HC + R_ * .94 + .07), (90, 0, 0))
    ror([(-R_ + .01, .02, BZ + .15), (R_ - .01, .02, BZ + .15)], .006, EK, 12, 1); ror([(-.06, .04, BZ + .47), (-.06, .04, BZ + .33), (.06, .04, BZ + .33), (.06, .04, BZ + .47)], .0025, GM, 8, 1)
    for x, m in ((-.13, enkel('#c9a86a', .9)), (.13, enkel('#9fb8c0', .05, 0, **{'Coat Weight': 1.0}))): lagg(svarv([(0, 0), (.028, 0), (.034, .03), (.032, .03), (.026, .004), (0, .004)], porslin(), 32, 3), (x, -.12, BZ + .04)); cyl(.030, .002, (x, -.12, BZ + .06), m)
    rr = random.Random(5); [lagg(svarv([(0, -.002), (.0022, 0), (0, .002)], enkel('#b8965a', .9), 8, 2), (rr.uniform(-.14, .14), rr.uniform(-.14, .14), BZ + .04)) for _ in range(60)]
    with grupp((.0, .02, BZ + .156 + .055), -28) as gdu:  # duvan
        VF = M('fjader'); c = VF.co(); w_ = VF.n('TexWave', i={'Vector': VF.skala(c, (1, 1, 1)), 'Scale': 9, 'Distortion': 6, 'Detail': 4}).outputs[0]; VF.ut(VF.p('#efece6', .75, normal=VF.bump(VF.math('ADD', w_, VF.brus(c, 120, 4)), .16, .003), spec=.25, **{'Sheen Weight': .5, 'Subsurface Weight': .15, 'Subsurface Radius': (.01, .008, .007)}))
        pr_ = [(0, .004), (.10, .020), (.25, .040), (.42, .053), (.58, .050), (.70, .037), (.79, .025), (.86, .0225), (.92, .0225), (.965, .017), (1, .002)]; rf = lambda t: float(np.interp(t, [a for a, _ in pr_], [b for _, b in pr_])); o = ror([(-.15, 0, -.045), (-.09, 0, -.02), (-.02, 0, -.002), (.045, 0, .022), (.07, 0, .062), (.080, 0, .098), (.090, 0, .118), (.108, 0, .124)], rf, VF.m, 40, 12); mod(o, 'SMOOTH', factor=.5, iterations=8)
        for sg in (-1, 1):  # vingar
            for la in range(3):
                for i in range(6 - la):
                    x0 = .038 - la * .012 - i * .006; z0 = .012 - la * .004 - i * .010 + la * .012; L_ = .10 + .012 * i + .02 * (2 - la) * (1 - i * .1); n = 12; v_ = []; f_ = []; ya = sg * (.052 - .003 * abs(i - 2) + (.004 * (2 - la)) * -1 + .008)
                    for q in range(n + 1): t = q / n; b_ = .014 * math.sin(pi * min(1, .15 + .85 * t) ** .8) ** .7 if t < 1 else 0; cx, cz = x0 - L_ * t, z0 - .030 * t - .02 * t * t; y_ = ya * (1 - .55 * t ** 1.6); v_ += [(cx, y_, cz - b_), (cx, y_ + sg * .003, cz), (cx, y_, cz + b_)]
                    for q in range(n): f_ += [(3 * q, 3 * q + 1, 3 * q + 4, 3 * q + 3), (3 * q + 1, 3 * q + 2, 3 * q + 5, 3 * q + 4)]
                    obj(v_, f_, VF.m)
        for i in range(7): a = (i - 3) * .07; q = lada(.12, .020, .0015, (0, 0, 0), VF.m, .0007); q.location = (-.185, (i - 3) * .009, -.062 + .001 * abs(i - 3)); q.rotation_euler = (0, rad(-19), a)
        ror([(.105, 0, .121), (.118, 0, .119), (.127, 0, .113)], lambda t: .0048 * (1 - .8 * t), enkel('#4a3634', .4), 10, 4); lagg(svarv([(0, .004), (.005, .002), (.004, 0), (0, 0)], enkel('#e8dcd4', .7), 12, 3), (.108, 0, .124), (0, 40, 0))
        for sg in (-1, 1): lagg(svarv([(0, -.004), (.0042, 0), (0, .004)], enkel('#140606', .03, 0, **{'Coat Weight': 1.0}), 16, 4), (.0945, sg * .0195, .121)); lagg(svarv([(.0044, 0), (.0056, .0006), (.0056, -.0006), (.0044, 0)], enkel('#a03a34', .5), 16, 0), (.0945, sg * .0200, .121), (90, 0, 0)); ror([(.0, sg * .018, -.035), (.004, sg * .018, -.052)], .0035, enkel('#c0504a', .5), 8, 1); [ror([(.004, sg * .018, -.05), (.02, sg * .018 + q, -.045), (.026, sg * .018 + q * 1.2, -.056)], .0024, enkel('#c0504a', .5), 8, 3) for q in (-.006, 0, .006)]
    im = papper(600, 260, '#efe4c2', 3, 220, .1); skriv(ImageDraw.Draw(im), (300, 122), 'Berit', f('dancing-script', 190, 700), '#1a1a2a'); kort(.11, .0477, (0, -R_ - .014, BZ + .018), bildmat(im, 'berit', .7), (90, 0, 0), .0008)
    ljus('AREA', (-.5, -1.1, 1.95), (0, 0, BZ + .2), 9, '#ffe2bf', .3, syns=False)
PK += [('buren', gbu.v(0, 0, BZ + .22))]

# ---------- Papperskorgen ----------
KX, KY = -1.12, 1.36
AV = papper(1240, 1500, '#f3f0e8', 2, 230, .03); d = ImageDraw.Draw(AV); d.rectangle([0, 0, 1240, 190], '#17324f'); skriv(d, (80, 95), 'NORDHOTELL', f('oswald', 112, 600), '#f3f0e8', 'lm', spar=14); skriv(d, (1160, 95), 'Nära. Skönt.', f('source-serif-4', 44), '#c9d6e4', 'rm'); skriv(d, (80, 300), 'Förköpsavtal', f('source-serif-4', 118, 700), '#141414', 'lm'); fs_ = f('source-serif-4', 50)
skriv(d, (80, 400), 'Fastighet: Lilla Fenix, Hamngatan 8, Skeppsvik.\nNordhotell får köpa fastigheten före alla andra\nden dag den övergår till undertecknad ägare.\nAvtalet gäller i två år.', fs_, '#1a1a1a', 'la', 1.42); skriv(d, (80, 850), 'Skeppsvik den 3 december 2026', f('source-serif-4', 54, 600), '#1a1a1a', 'lm'); d.line([80, 1120, 590, 1120], '#333', 3); d.line([660, 1120, 1170, 1120], '#333', 3); skriv(d, (80, 1160), 'V. Mirander', fs_, '#1a1a1a', 'lm'); skriv(d, (660, 1160), 'H. Boije, Nordhotell', fs_, '#1a1a1a', 'lm'); skriv(d, (330, 1045), 'V. Mirander', f('kalam', 104, 400), '#1b2a6a'); d.line([(690 + 430 * t, 1045 + 45 * math.sin(t * 26) * (1 - t * .6)) for t in np.linspace(0, 1, 120)], '#141414', 7); d.line([80, 1290, 1160, 1290], '#b9b9b2', 2); skriv(d, (80, 1350), 'Bilaga 1: Skiss, spa i salongen. 48 rum. Reception i foajén.', f('source-serif-4', 38), '#4a4a4a', 'lm')
def rivbitar(im, nx, ny, fro):
    r = random.Random(fro); W, H_ = im.size; P = {(i, j): (W * i / nx + (r.uniform(-.2, .2) * W / nx if 0 < i < nx else 0), H_ * j / ny + (r.uniform(-.2, .2) * H_ / ny if 0 < j < ny else 0)) for i in range(nx + 1) for j in range(ny + 1)}; E = {}
    def kant(a, b):
        k = (min(a, b), max(a, b))
        if k not in E:
            p, q = np.array(P[k[0]]), np.array(P[k[1]]); n = 34; nv = np.array([-(q - p)[1], (q - p)[0]]) / np.hypot(*(q - p)); yt = (k[0][0] == k[1][0] and k[0][0] in (0, nx)) or (k[0][1] == k[1][1] and k[0][1] in (0, ny)); y = 0; ps = []
            for t in np.linspace(0, 1, n): y = y * .85 + r.uniform(-5, 5); ps.append(p + (q - p) * t + (0 if yt else 1) * nv * (y * math.sin(pi * t) + 16 * math.sin(t * 5 + hash(k) % 6) * math.sin(pi * t)))
            E[k] = ps
        return E[k] if a <= b else E[k][::-1]
    for j in range(ny):
        for i in range(nx):
            pg = kant((i, j), (i + 1, j)) + kant((i + 1, j), (i + 1, j + 1)) + kant((i + 1, j + 1), (i, j + 1)) + kant((i, j + 1), (i, j)); pg = [tuple(p) for p in pg]; x0, y0 = max(0, int(min(p[0] for p in pg)) - 4), max(0, int(min(p[1] for p in pg)) - 4); x1, y1 = min(W, int(max(p[0] for p in pg)) + 5), min(H_, int(max(p[1] for p in pg)) + 5); mk = Image.new('L', im.size, 0); ImageDraw.Draw(mk).polygon(pg, 255); inr = mk.filter(ImageFilter.MinFilter(9)); q = Image.new('RGB', im.size, '#fbf9f4'); q.paste(im, (0, 0), inr); q = q.convert('RGBA'); q.putalpha(mk); yield q.crop((x0, y0, x1, y1)), ((x0 + x1) / 2 / W - .5, .5 - (y0 + y1) / 2 / H_, (x1 - x0) / W, (y1 - y0) / H_)
BIT = [(bildmat(b_, f'bit{i}', .85, .05, alfa=True), g_) for i, (b_, g_) in enumerate(rivbitar(AV, 3, 4, 7))]
AW, AH = .21, .254; ljus('AREA', (KX + .25, KY - .45, 1.5), (KX, KY, .2), 5, '#ffd6a8', .3, syns=False)
def bit(i, pos, rot, k=1): m, (cx, cy, w_, h_) = BIT[i]; return kort(AW * w_ * k, AH * h_ * k, pos, m, rot, 0, .004)
with grupp((KX, KY, 0), 38) as gp_:
    KM = massing(.35, '#8a6a34', .6); RT, RB, HK = .145, .105, .30; cyl(RB, .006, (0, 0, 0), KM)
    for i in range(28):
        a = 2 * pi * i / 28
        for sg in (-1, 1): b_ = a + sg * .55; ror([(RB * math.cos(a), RB * math.sin(a), .004), ((RB + RT) / 2 * math.cos((a + b_) / 2) * 1.01, (RB + RT) / 2 * math.sin((a + b_) / 2) * 1.01, HK / 2), (RT * math.cos(b_), RT * math.sin(b_), HK)], .0016, KM, 6, 3)
    [lagg(svarv([(r_, -.005), (r_ + .005, 0), (r_, .005), (r_ - .004, 0), (r_, -.005)], KM, 64, 3), (0, 0, z)) for r_, z in ((RT, HK), (RB, .006), ((RT + RB) / 2 + .002, HK / 2))]
    rr = random.Random(14); SKR = bildmat(papper(300, 300, '#e6dfcc', 6, 240, .1), 'skrynk', .9, .4)
    for i in range(7):  # hopknycklade papper
        rs = rr.uniform(.035, .05); o = svarv([(0, -rs), (rs * .8, -rs * .6), (rs, 0), (rs * .8, rs * .6), (0, rs)], enkel(rr.choice(['#e6dfcc', '#d9c9a6', '#e9e4da']), .9), 40, 5); tx = bpy.data.textures.new('k', 'VORONOI'); tx.noise_scale = .03; mod(o, 'DISPLACE', texture=tx, strength=.05); lagg(o, (rr.uniform(-.05, .05), rr.uniform(-.05, .05), .05 + .028 * i), (rr.uniform(0, 360),) * 3)
    for i in range(11): a = rr.uniform(0, 6.28); r_ = rr.uniform(.0, .075); bit(i, (r_ * math.cos(a), r_ * math.sin(a), .262 + .005 * i), (rr.uniform(-24, 24), rr.uniform(-24, 24), rr.uniform(-60, 60)))
    bit(11, (.21, -.13, .012), (0, 6, 40))
PK += [('papperskorgen', gp_.v(0, 0, .27))]
with grupp((-.78, .62, .0095), 0) as gpu:  # brevet hoplagt på golvet
    rr = random.Random(3); lada(.34, .40, .004, (0, 0, .004), lader('#2a1a12', .5), .001)
    for i, (m, (cx, cy, w_, h_)) in enumerate(BIT): kort(AW * 1.15 * w_, AH * 1.15 * h_, (cx * AW * 1.21 + rr.uniform(-.0015, .0015), cy * AH * 1.21 + rr.uniform(-.0015, .0015), .0075 + .0004 * i), m, (0, 0, rr.uniform(-2.2, 2.2)), 0, .0015)

# ---------- Taklampan ----------
with grupp((.25, -.55, 0)):
    ror([(0, 0, HT), (.004, 0, 2.52), (0, 0, 2.42)], .004, KN, 8); svarv([(0, HT), (.05, HT), (.045, HT - .02), (0, HT - .03)], MS, 32, 3); o = svarv([(.03, .09), (.08, .075), (.17, .0), (.172, -.004), (.165, 0), (.075, .068), (.03, .082)], malat('#c9bd9c', .35), 64, 0); lagg(o, (0, 0, 2.34)); q = lagg(svarv([(0, -.05), (.03, -.025), (.028, .01), (.014, .04), (0, .05)], glod('#ffdcae', 10), 28, 5), (0, 0, 2.335)); q.visible_diffuse = False; q.visible_shadow = False; ljus('POINT', (0, 0, 2.27), w=26, farg='#ffd2a0', stl=.05, syns=False)
with grupp((-.0, 1.86, 0)): pass

# ---------- Rendering ----------
dolj_lampor()
rum._pos = (0, 0, 1.6); RI = {n: rum.riktning(p) for n, p in PK}; RI['dorr-foajen'] = rum.riktning(gdo.v(0, 0, 1.15)); json.dump(RI, open(os.path.join(bas.TMP, 'logen-riktning.json'), 'w'), indent=1); print(RI)
MALL = {o.name for o in bpy.data.objects if o.hide_render}
def visa(e, v):
    for o in e.children_recursive:
        if o.name not in MALL: o.hide_render = not v
def ringar(k):
    """Vilken symbol varje ring visar"""
    for e, n in zip(RING, k): e.rotation_euler = (rad(-45 * SYM.index(n) - 12), 0, 0)
def lock(oppet): glo.e.rotation_euler = (rad(-104 if oppet else 0), 0, 0); visa(gno.e, oppet)
STANGD = ('mane',) * 4; ringar(STANGD); lock(False); visa(gpu.e, False)
KAM = {
    'spegeln-1': (gf.v(.16, -1.55, 1.56), gf.v(0, -.05, 1.33), 30),
    'spegeln-2': (gf.v(.42, -.50, 1.20), gf.v(.455, -.08, 1.178), 44),
    'ladan-1': (LADA_V(-.10, -.60, .52), LADA_V(0, -.02, .075), 42),
    'hyllan-1': (gh.v(-.10, -1.45, 1.62), gh.v(.02, -.2, 1.33), 32),
    'hyllan-2': (gh.v((LG[0] + LG[1]) / 2 - .04, -.80, 1.60), gh.v((LG[0] + LG[1]) / 2, -.2, 1.40), 46),
    'glasen-1': (gc.v(-.10, -.80, 1.30), gc.v(.03, 0, BH + .085), 40),
    'skjortan-1': (gsk.v(-.08, -1.30, -.12), gsk.v(-.02, 0, -.27), 38),
    'papperskorgen-1': (gp_.v(-.05, -.62, .92), gp_.v(0, 0, .19), 42),
    'buren-1': (gbu.v(-.08, -1.04, BZ + .32), gbu.v(0, 0, BZ + .215), 43),
    'klockan-1': (gkc.v(-.10, -.95, -.08), gkc.v(0, 0, 0), 50),
}
ska = lambda n: VILL is None or n in VILL
if ska('logen'): rum.pano('logen', (0, 0, 1.6), 150, EFT)
for n, k in KAM.items():
    if ska(n): rum.nara(n, k[0], k[1], k[2], 150, efter=EFT)
if ska('ladan-oppen'): ringar(('agg', 'fagel', 'eld', 'aska')); lock(True); rum.nara('ladan-oppen', LADA_V(-.06, -.50, .56), LADA_V(0, .03, .115), 42, 150, efter=EFT); lock(False); ringar(STANGD)
if ska('papperskorgen-2'): visa(gpu.e, True); rum.nara('papperskorgen-2', gpu.v(0, -.10, .56), gpu.v(0, 0, 0), 46, 150, efter=EFT); visa(gpu.e, False)
