"""Förhörsrummet: sex personer, fyra miner var. python folk-forhor.py goran-lugn [bodil-spand ...] [--snabb]
Skriver FOLKUT/min-<person>-<min>.png; folk-spara.py målar om dem och lägger dem i fall/art."""
import importlib.util, os, sys, math, time
HAR = os.path.dirname(os.path.abspath(__file__))
def las(n):
    s = importlib.util.spec_from_file_location(n.replace('-', '_'), os.path.join(HAR, n + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
ff = las('folk-figurer'); K, bas, bpy, np, M, b3, P = ff.K, ff.bas, ff.bpy, ff.np, ff.M, ff.b3, ff.P
UT = os.environ.get('FOLKUT', '/tmp/folkut'); os.makedirs(UT, exist_ok=True); SNABB = '--snabb' in sys.argv; TEST = '--test' in sys.argv
E = ff.E_
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
def lyft(p, g):
    """Lyfter eller sänker axlarna utan att händerna flyttar sig mycket"""
    p = {k: list(q) for k, q in p.items()}
    for q, s in (('L', 1), ('R', -1)): p['clavicle.' + q] = p.get('clavicle.' + q, []) + [(Z, s * g)]; p['shoulder01.' + q] = p.get('shoulder01.' + q, []) + [(Z, -s * g * .6)]
    return p
def armar(namn, v0):
    """Underarmarna i kors på bordet, höger hand över vänster. Sparas mellan körningar."""
    import json, hashlib; f = os.path.join(bas.TMP, f'arm-{namn}-{hashlib.md5(v0.round(3).tobytes()).hexdigest()[:8]}.json')
    if not os.path.exists(f):
        o = (K.led(v0, 'eye.L____head') + K.led(v0, 'eye.R____head')) / 2; p = {}; fr = 0 if ff.FIG[namn]['makro'][0] else -.1
        for q, s, hl in (('L', 1, [.62, -3.42, 1.95]), ('R', -1, [-.62, -3.30, 2.20])): p.update(K.arm_till(v0, q, o + np.array(hl) + [0, fr, 0], (0, -1, .1), (-s, -.12, .35), armbage=o + [s * 2.15, -3.9, .75])); p.update(K.fingrar(v0, q, 12, .85))
        json.dump({k: [[list(map(float, a)), float(g)] for a, g in q] for k, q in p.items()}, open(f, 'w'))
    return json.load(open(f))
def bada(n, w, v=None): return ff.sym(n, w, v)
def mina(namn):
    """Samma mått för alla: fyra lägen, med åt vilket håll personen vänder sig som enda skillnad och små egenheter."""
    s = {'goran': 1, 'harriet': -1, 'sixten': 1, 'bodil': -1, 'leo': -1, 'vendela': 1}[namn]; S = ff.slå
    return {
     'lugn': dict(form=S({E + 'mouth-corner-puller': .32, E + 'mouth-retraction': .05}, bada('eyebrows-*-up', .28)), huvud=[(Z, s * 2), (Y, -s * 2)], lyft=0),
     'spand': dict(form=S(bada('eyebrows-*-inner-up', .95), bada('eyebrows-*-down', .22), bada('eye-*-opened-up', .85), {E + 'mouth-compression': .5, E + 'mouth-depression': .15, E + 'nose-left-dilatation': .7, E + 'nose-right-dilatation': .7, E + 'neck-platysma': .8}), huvud=[(X, -4), (Y, s * 2)], lyft=13, kropp={'spine03': [(X, -4)]}),
     'sluten': dict(form=S(bada('eyebrows-*-down', .85), bada('eye-*-slit', .25), bada('eye-*-closure', .12), {E + 'mouth-compression': .4, E + 'mouth-depression': .40, E + 'mouth-elevation': .3}), huvud=[(X, 5), (Y, s * 20), (Z, -s * 2)], blick=(s * 12, 5), lyft=3, kropp={'spine03': [(X, -4), (Y, s * 6)]}),
     'bruten': dict(form=S(bada('eyebrows-*-inner-up', 1.2), bada('eyebrows-*-down', .2), bada('eye-*-closure', .24), {E + 'mouth-depression': .6, E + 'mouth-depression-retraction': .15, E + 'mouth-open': .12, E + 'mouth-parling': .12}), huvud=[(X, 9), (Z, s * 8), (Y, -s * 5)], blick=(-s * 4, 12), lyft=-9, kropp={'spine03': [(X, 6)], 'spine01': [(X, 4)]}),
    }

def vagg():
    m = M('vagg'); c = m.co('Object'); s = m.n('SeparateXYZ'); m.satt(s.inputs[0], c); fl = m.ramp(m.brus(c, .35, 6, .6), (.3, 0.0), (.7, 1.0)); ov = m.mix(fl, '#8b958d', '#7d8881'); un = m.mix(fl, '#4b5b57', '#42524f'); k = m.math('GREATER_THAN', s.outputs[2], 0.0); return m.ut(m.p(m.mix(k, un, ov), .9, normal=m.bump(m.brus(c, 5, 6), .15, .05)))
def rum(ey):
    """Vägg, bröstning, bord. ey = ögonhöjd"""
    bas.varld('#59636b', .30); v = bas.lada(60, .4, 40, (0, 9, ey - 3.0), vagg(), 0); bas.lada(60, .5, .22, (0, 8.75, ey - 3.0), bas.enkel('#38433f', .6), .03)
    b = bas.lada(26, 9.5, .35, (0, -5.6, ey - 3.88), bas.tra('#5b4a3a', '#7a6650', .25), .06); return b
def ljussatt(ey, styrka=1.0):
    bas.ljus('AREA', (-7.5, -7.5, ey + 4.6), (0, -.8, ey - .6), 1050 * styrka, '#ffdfb8', 3.4); bas.ljus('AREA', (7.5, 3.5, ey + 2.4), (0, -.4, ey - .8), 520 * styrka, '#a9c4ea', 2.4); bas.ljus('AREA', (5, -11, ey - 1), (0, -1, ey - 1), 120 * styrka, '#dfe6ee', 6); bas.ljus('AREA', (-6, 6.5, ey + 4), (-4, 9, ey), 260 * styrka, '#ffe3bd', 3)

def rita_ut(sc, W, H, ruta, fil, prov=20):
    """Hela bilden i halv storlek och ansiktet (x0, y0, x1, y1 i delar, uppifrån) i tre fjärdedels. Sparar tid och syns inte efter målningen."""
    from PIL import Image; r = sc.render; r.resolution_x, r.resolution_y, r.resolution_percentage = W, H, 50; sc.cycles.samples = 24; r.filepath = fil + '-hel.png'; bpy.ops.render.render(write_still=True)
    if SNABB: os.replace(fil + '-hel.png', fil + '-s.png'); return
    x0, y0, x1, y1 = ruta; r.resolution_percentage = 75; r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = x0, x1, 1 - y1, 1 - y0; sc.cycles.samples = prov; r.filepath = fil + '-ans.png'; bpy.ops.render.render(write_still=True)
    a = np.array(Image.open(fil + '-hel.png').convert('RGB').resize((W, H), Image.BICUBIC)).astype(float); b = Image.open(fil + '-ans.png').convert('RGB'); b = np.array(b.resize((round(b.width / .75), round(b.height / .75)), Image.LANCZOS)).astype(float); h, w = b.shape[:2]; X, Y_ = round(x0 * W), round(y0 * H); w = min(w, W - X); h = min(h, H - Y_); b = b[:h, :w]
    yy, xx = np.mgrid[0:h, 0:w]; k = np.clip(np.minimum.reduce([xx, yy, w - 1 - xx, h - 1 - yy]) / 26, 0, 1)[..., None]; a[Y_:Y_ + h, X:X + w] = a[Y_:Y_ + h, X:X + w] * (1 - k) + b * k
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(fil + '.png'); [os.remove(fil + q) for q in ('-hel.png', '-ans.png')]

# porträtten: (bakgrund ljus, mörk, hur kroppen är vänd, huvudet)
PORTR = {'goran': ('#78706a', '#443e3a', 9, -6), 'harriet': ('#6f7f8c', '#41505b', -9, 5), 'sixten': ('#8c8468', '#57523d', 8, -5), 'bodil': ('#8fa09a', '#5c6d68', -8, 6), 'leo': ('#807672', '#48403d', -9, 6), 'vendela': ('#7d7891', '#484458', 9, -6), 'folke': ('#7a7168', '#453e38', 7, -5)}
def portratt(namn):
    t = time.time(); sc = bas.ny(600, 750, 56, bounces=6, guide=False); sc.cycles.adaptive_threshold = .03
    if SNABB: sc.cycles.samples = 24
    F = ff.FIG[namn]; lj, mo, kr, hu = PORTR[namn]; v0 = K.grund(ff.slå(K.makro(*F['makro']), F['form'])); p = {f'{b}.{q}': [(Z, -s * g)] for q, s in (('L', 1), ('R', -1)) for b, g in (('shoulder01', 2 if namn == 'sixten' else 8), ('upperarm01', 32))}
    oga = lambda v: (K.led(v, 'eye.L____head') + K.led(v, 'eye.R____head')) / 2
    ff.bygg(namn, dict(form=ff.slå({E + 'mouth-corner-puller': .62 if namn == 'folke' else .34}, bada('eyebrows-*-up', .5 if namn == 'folke' else .28)), huvud=[(Y, hu), (Z, 2 if kr > 0 else -2)], blick=(-kr - hu, 0), kropp={'spine03': [(Y, kr)]}), pose=p); e = oga(K.posera(v0, {**p, 'spine03': [(Y, kr)]})); ey = e[1]
    m = M('fond'); c = m.co('Object'); fl = m.ramp(m.brus(c, .22, 7, .62), (.3, 0.0), (.72, 1.0)); bas.lada(60, .4, 40, (0, 8, ey), m.ut(m.p(m.mix(fl, mo, lj), .95)), 0); bas.varld('#6a6a68', .28); ljussatt(ey, .95)
    bas.ljus('AREA', (3.5, 3, ey + 1), (1.5, 8, ey - 1), 260, '#ffe6c4', 2.5); cx = e[0] * .6; bas.kamera((cx, -21 - e[2], ey), (cx, -e[2], ey - .62), 150, sensor=36, stil='VERTICAL')
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; rita_ut(sc, 600, 750, (.14, .08, .86, .80), f'{UT}/portratt-{namn}'); print('TID portratt', namn, round(time.time() - t), flush=True)

if __name__ == '__main__':
    for a in [a for a in sys.argv[1:] if not a.startswith('--')]:
        if a.startswith('portratt-'): portratt(a[9:]); continue
        namn, mi = a.split('-'); t = time.time(); sc = bas.ny(720, 880, 40, bounces=6, guide=False); sc.cycles.adaptive_threshold = .03
        if SNABB: sc.cycles.samples = 24
        if TEST: sc.cycles.samples = 10; sc.render.resolution_percentage = 34
        F = ff.FIG[namn]; m = mina(namn)[mi]; v0 = K.grund(ff.slå(K.makro(*F['makro']), F['form']))
        # samma plats för alla miner: ögonhöjden tas i lugnt läge
        ar = armar(namn, v0); vl = K.posera(v0, ar); oga = (K.led(vl, 'eye.L____head') + K.led(vl, 'eye.R____head')) / 2; ey = oga[1]; dz = oga[2] - 1.25
        v, G, h = ff.bygg(namn, m, pose=lyft(ar, m['lyft']), har=not TEST)
        rum(ey); ljussatt(ey); bas.kamera((0, -21 - dz, ey - .15), (0, -1.25 - dz, ey - .47), 109, sensor=36, stil='VERTICAL')
        sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; rita_ut(sc, 900, 1100, (.22, .14, .78, .68), f'{UT}/min-{namn}-{mi}'); print('TID', a, round(time.time() - t), flush=True)
