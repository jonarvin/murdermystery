"""Figurerna till affischerna och fotot. python folk-affischer.py a79 | a88 | a88tom | foto [--snabb]. Trycket görs av folk-tryck.py."""
import importlib.util, os, sys, math, time
HAR = os.path.dirname(os.path.abspath(__file__))
def las(n):
    s = importlib.util.spec_from_file_location(n.replace('-', '_'), os.path.join(HAR, n + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
fo = las('folk-forhor'); ff, K, bas, bpy, np, M, b3, P, UT = fo.ff, fo.K, fo.bas, fo.bpy, fo.np, fo.M, fo.b3, fo.P, fo.UT
E, X, Y, Z = fo.E, fo.X, fo.Y, fo.Z; SNABB = fo.SNABB
def kropp0(n): F = ff.FIG[n]; return K.grund(ff.slå(K.makro(*F['makro']), F['form']))
def oga(v): return (K.led(v, 'eye.L____head') + K.led(v, 'eye.R____head')) / 2
def klart(namn, w=None):
    s = bpy.context.scene; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.render.filepath = f'{UT}/{namn}{"-s" if SNABB else ""}.png'; t = time.time(); bpy.ops.render.render(write_still=True); print('TID', namn, round(time.time() - t), flush=True)
def krok(sida, g, tumme=0):
    p = {}; s = 1 if sida == 'L' else -1
    for f in (2, 3, 4, 5):
        for l in (1, 2, 3): p[f'finger{f}-{l}.{sida}'] = [((-.7, -.7 * s, 0), g[l - 1] if hasattr(g, '__len__') else g)]
    return p
def bildmat(fil):
    m = M('bild'); t = m.n('TexImage', image=bpy.data.images.load(fil)); m.satt(t.inputs[0], m.co('UV')); b = m.n('BsdfPrincipled', i={'Base Color': t.outputs[0], 'Roughness': .5}); m.satt(b.inputs['Alpha'], t.outputs[1]); return m.ut(b.outputs[0])
def plan(hornen, mat, namn='kort'):
    o = bas.obj(b3(np.array(hornen)), [(0, 1, 2, 3)], mat, mjuk=False, namn=namn); l = o.data.uv_layers.new()
    for i, uv in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): l.data[i].uv = uv
    return o

def a79():
    sc = bas.ny(1000, 1150, 64, bounces=5, guide=False); sc.render.film_transparent = True; v0 = kropp0('folke79'); o0 = oga(v0)
    p = K.arm_till(v0, 'R', o0 + [-2.15, -3.75, 1.9], (.1, -.1, 1), (.05, 1, .1), armbage=o0 + [-2.7, -5.0, .2]); p.update(krok('R', 9)); p['finger1-1.R'] = [((-.2, 1, -.3), 28)]; p['upperarm01.L'] = [(Z, -36)]; p['shoulder01.L'] = [(Z, -8)]
    mi = dict(form=ff.slå(fo.bada('eyebrows-*-up', .25, .55), {E + 'mouth-corner-puller': .35, E + 'mouth-retraction': .2}), huvud=[(Y, 8), (Z, -3), (X, -2)], blick=(-8, 1))
    v, G, h = ff.bygg('folke79', mi, pose=p); hl, f3, f2, f5 = (K.led(v, b + '____head') for b in ('wrist.R', 'finger3-1.R', 'finger2-1.R', 'finger5-1.R')); u = P.norm(f3 - hl); w = P.norm(f2 - f5); nn = -np.cross(u, w); nn /= np.linalg.norm(nn); print('hand', hl - oga(v), u, w, nn)
    w = -np.cross(nn, u) * -1; e = np.array([0, 1, 0.]); hx = np.array([1, 0, 0.]); fz = np.array([.06, -.08, 1.]); fz /= np.linalg.norm(fz); up = P.norm(e - fz * (e @ fz)); hx = np.cross(up, fz)
    piv = hl + u * .1 + fz * .62; b, hj = 1.30, 1.82
    for i, a in enumerate((-34, -12, 10, 32)):
        a = math.radians(a); r = up * math.cos(a) + hx * math.sin(a); s = hx * math.cos(a) - up * math.sin(a); c = piv + r * 1.15 + fz * (.018 * i); plan([c - s * b / 2, c + s * b / 2, c + s * b / 2 + r * hj, c - s * b / 2 + r * hj], bildmat(f'{bas.TMP}/kort-{i + 1}.png'))
    ey = oga(v)[1]; bas.varld('#707070', .35); bas.ljus('AREA', (-6, -8, ey + 5), (0, 0, ey - 1), 1500, '#ffffff', 2.4); bas.ljus('AREA', (0, -14, ey - 1), (0, 0, ey - 2.5), 700, '#ffffff', 5); bas.ljus('AREA', (6, 4, ey + 3), (0, 0, ey - .5), 700, '#ffffff', 2); bas.kamera((-1.25, -24, ey - 1.3), (-1.25, -1, ey - 2.05), 92, stil='VERTICAL'); klart('a79')

def ridaer(ey, farg='#16264f', y=9, sida=False):
    n = 260; xs = np.linspace(-26, 26, n); f = lambda x: .55 * math.sin(x * 2.1 + .8 * math.sin(x * .7)) + .22 * math.sin(x * 5.3 + 1); vs = [(y + f(x), x, z) if sida else (x, y + f(x), z) for z in (ey - 13, ey + 14) for x in xs]; m = M('rida'); return bas.obj(vs, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], m.ut(m.p(farg, .8, **{'Sheen Weight': .8, 'Sheen Roughness': .4})))
def piano(ey):
    """Stående piano framför den som sitter vid origo. Klaviaturen längs x."""
    lack = bas.enkel('#1a0f0b', .16, 0, **{'Coat Weight': .6}); svart = bas.enkel('#070707', .2); vit = bas.enkel('#efe6d2', .3); mas = bas.enkel('#b98a35', .25, 1.0); L = lambda b, d, h, x, y, z, m, f=.05: bas.lada(b, d, h, (x, -z, ey + y), m, f)
    L(14.6, 2.6, 12.0, 0, -6.4, 6.0, lack); L(15.2, 3.0, .35, 0, -.3, 5.95, lack); L(14.6, 2.6, .5, 0, -5.55, 3.9, lack); L(14.0, .25, 1.0, 0, -4.35, 4.85, lack)
    for q in (-1, 1): L(.45, 2.4, 1.0, q * 7.1, -4.9, 3.9, lack); L(.5, .5, 7.4, q * 6.8, -9.2, 3.1, lack)
    for i in range(52): L(.252, 1.45, .24, -6.6 + i * .2588, -5.08, 3.72, vit, .03)
    for i in range(51):
        if (i + 5) % 7 not in (1, 4): L(.135, .92, .26, -6.47 + i * .2588, -4.90, 4.05, svart, .03)
    L(5.2, .12, 3.0, 0, -1.9, 4.62, lack); [L(1.9, .03, 2.5, q * 1.0, -1.85, 4.52, bas.enkel('#efe7d3', .8), 0) for q in (-1, 1)]
    for q in (-1, 1): L(.18, 1.0, .18, q * 5.0, -2.0, 4.4, mas); bas.cyl(.16, 1.5, (q * 5.0, -3.95, ey - 1.85), bas.enkel('#efe7d3', .5))
def a88(gubbe=True):
    sc = bas.ny(1000, 1000, 64, bounces=6, guide=False); v0 = kropp0('goran88'); o0 = oga(v0); p = {}
    for q, s, x in (('L', 1, 1.9), ('R', -1, -1.5)): p.update(K.arm_till(v0, q, o0 + [x, -4.45, 1.85], (0, -1, .05), (-.05 * s, -.18, 1), armbage=o0 + [s * 2.5, -4.6, -.6])); p.update(K.fingrar(v0, q, 24, .2))
    for q in 'LR': p[f'upperleg01.{q}'] = [(X, -84)]; p[f'lowerleg01.{q}'] = [(X, 84)]
    ey = oga(K.posera(v0, p))[1]
    if gubbe: ff.bygg('goran88', dict(form=ff.slå(fo.bada('eyebrows-*-up', .5), {E + 'mouth-corner-puller': .9, E + 'mouth-upward-retraction': .15}), huvud=[(Y, 62), (X, 2), (Z, -4)], blick=(16, 0), kropp={'spine03': [(Y, 12)]}), pose=p)
    piano(ey); ridaer(ey, '#1d2f6e', -11, True); bas.lada(60, 60, .3, (0, 0, ey - 12.6), bas.tra('#2a1a12', '#4a3020', .3), 0); bas.lada(4.6, 3.2, .8, (0, .3, ey - 7.7), bas.enkel('#7a1a26', .7), .3)
    for x in (-1.8, 1.8):
        for y in (-.8, 1.4): bas.lada(.35, .35, 4.6, (x, y, ey - 10.2), bas.enkel('#1a0f0b', .2), .05)
    bas.varld('#22306a', .6); bas.ljus('SPOT', (15, -7, ey + 15), (.5, -2, ey - 2.5), 19000, '#ffe9c4', .5, vinkel=36, mjuk=.5); bas.ljus('AREA', (-7, 9, ey + 6), (0, -1, ey - 1), 3600, '#e0489c', 3); bas.ljus('AREA', (17, 10, ey - 2), (0, -2, ey - 3), 2600, '#8fa6ff', 5); bas.ljus('AREA', (20, -9, ey + 1), (3, -5, ey - 5), 2400, '#ff9a5a', 3); bas.ljus('AREA', (6, 2, ey - 3), (-11, 0, ey - 2), 1500, '#6a5cff', 3)
    bas.kamera((26, 9.5, ey + 1.2), (0, -2.1, ey - 3.6), 60, stil='VERTICAL'); klart('a88' if gubbe else 'a88tom')
def a88tom(): a88(False)

def flytta(fore, pos, yaw, k=1):
    from mathutils import Matrix, Vector
    T = Matrix.Translation(Vector(pos)) @ Matrix.Rotation(math.radians(yaw), 4, 'Z') @ Matrix.Scale(k, 4)
    for o in bpy.data.objects:
        if o.name not in fore and o.parent is None: o.matrix_world = T @ o.matrix_world
def tarta(x, y, z):
    gr = bas.enkel('#f6ead6', .5, 0, **{'Subsurface Weight': .3, 'Subsurface Scale': .1}); jo = bas.enkel('#b3121c', .25); bas.svarv([(0, 0), (2.0, 0), (2.05, .08), (1.9, .12), (0, .12)], bas.enkel('#d9dde0', .2), 64, 0).location = (x, y, z)
    bas.svarv([(0, 0), (1.45, 0), (1.5, .1), (1.5, .95), (1.42, 1.08), (1.2, 1.1), (0, 1.1)], gr, 64, 0).location = (x, y, z + .12)
    for i in range(16): a = i / 16 * 6.283; bas.lagg(bas.svarv([(0, 0), (.17, .03), (.20, .12), (.10, .26), (0, .30)], jo if i % 2 else gr, 20, 4), (x + 1.2 * math.cos(a), y + 1.2 * math.sin(a), z + 1.2))
    for i in range(22): a = i / 22 * 6.283; bas.lagg(bas.svarv([(0, -.12), (.13, 0), (0, .12)], gr, 16, 4), (x + 1.5 * math.cos(a), y + 1.5 * math.sin(a), z + .18))
    for i, t in enumerate('61'): o = bas.bokstav(t, 1.35, .16, bas.snitt('playfair-display', 900) if False else P.fs.bas.snitt('oswald', 600), bas.enkel('#2f6ea8' if i else '#d8a02a', .4), .03); bas.lagg(o, (x - .36 + i * .74, y, z + 1.72), (90, 0, 0)); bas.lagg(bas.svarv([(0, 0), (.055, .1), (.03, .24), (0, .34)], bas.glod('#ffb347', 14), 12, 4), (x - .36 + i * .74, y, z + 2.32))
def foto():
    import json; from bpy_extras.object_utils import world_to_camera_view; from mathutils import Vector
    sc = bas.ny(980, 714, 44, bounces=5, guide=False); ff.FIG['goran11']['klader'] = lambda F, v, v1, G: P.plagg('outfit_male_casualsuit03', v, P.tyg('#a9b7c6', r=.9, struktur=40, bump=.15, farg2='#93a3b5')); ff.FIG['sixten11']['klader'] = lambda F, v, v1, G: P.plagg('outfit_male_casualsuit03', v, P.tyg(None, tex=P.sparatex(P.flanell('#27405e', '#1a1f26', '#b9b39d'), 'flanell11'), r=.95, sheen=.4, struktur=26, bump=.35)); ff.FIG['harriet11']['klader'] = ff.kl_polo('#6d2433'); ff.FIG['bodil11']['klader'] = lambda F, v, v1, G: P.plagg('outfit_female_elegantsuit01', v, P.tyg(None, tex=P.sparatex(P.blommor('#5a7a72', pal=('#f0dcc0', '#e7b36a', '#d8785e', '#f7f0e0')), 'blommor11'), r=.8)); [ff.FIG[q].pop('extra', None) for q in ('bodil11', 'sixten11')]
    le = lambda a, b=.2, o=0: {E + 'mouth-corner-puller': a, E + 'mouth-upward-retraction': b, E + 'mouth-parling': o}; gl = lambda w: ff.slå(fo.bada('eye-*-slit', w), fo.bada('eyebrows-*-up', w * .8))
    lista = [('sixten11', (-2.15, 2.3, .75), 8, le(.7), .35, [(Z, 3), (Y, 3)]), ('goran11', (2.35, 2.3, .55), -9, le(.75), .35, [(Z, -3), (Y, -4)]), ('bodil11', (-4.35, .4, -.75), 16, le(1.0, .35), .5, [(Z, -7), (Y, -4)]), ('harriet11', (4.4, .4, -.7), -15, le(.55), .3, [(Z, 5), (Y, 3)]), ('folke11', (.05, 0, -.95), 0, ff.slå(le(1.0, .40, .2), fo.bada('eyebrows-*-up', .5)), .6, [(Z, 3), (X, -3)])]
    for n, pos, yaw, mu, og, hu in lista:
        fore = {o.name for o in bpy.data.objects}; v0 = kropp0(n); p = {f'{b}.{q}': [(Z, -s * g)] for q, s in (('L', 1), ('R', -1)) for b, g in (('shoulder01', 8), ('upperarm01', 34))}; e = oga(v0); ff.bygg(n, dict(form=ff.slå(mu, gl(og)), huvud=hu), pose=p); be = b3(e); flytta(fore, (pos[0] - be[0], pos[1] - be[1] * math.cos(math.radians(yaw)), pos[2] - be[2]), yaw)
    v = M('tapet'); c = v.co('Object'); w = v.n('TexWave', bands_direction='X', i={'Scale': .75, 'Distortion': 0}); v.satt(w.inputs[0], c); bas.lada(60, .3, 40, (0, 6.5, 0), v.ut(v.p(v.mix(w.outputs[1], '#5d1a1c', '#6f2422'), .8)), 0)
    r = np.random.default_rng(4); fl = [bas.enkel(q, .7) for q in ('#d8a02a', '#e9dfc8', '#2f6ea8', '#b3382e')]
    for k in range(2):
        a, b = ((-9, 4.2), (.6, 3.3)) if k == 0 else ((.6, 3.3), (9.5, 4.3)); t = np.linspace(0, 1, 12); xs = a[0] + (b[0] - a[0]) * t; zs = a[1] + (b[1] - a[1]) * t - 1.0 * np.sin(t * np.pi); P._ror(np.stack([xs, zs, np.full(12, -6.0)], 1), .02, fl[1], 2, 6)
        for i in range(11): x, z = (xs[i] + xs[i + 1]) / 2, (zs[i] + zs[i + 1]) / 2; bas.obj([(x - .36, 5.98, z + .02), (x + .36, 5.98, z + .02), (x, 5.9 - .1 * r.random(), z - .75)], [(0, 1, 2)], fl[(i + k) % 4], mjuk=False)
    bz = -4.75; bas.lada(24, 7, .3, (0, -4.2, bz - .15), bas.enkel('#efe8da', .85), .05); tarta(-3.25, -2.9, bz)
    # griffeltavlan: ramen ritas här, skriften läggs på i tryck-skriptet
    sx, sy, sz, b, h_, lut = 1.62, -4.6, bz, 5.6, 1.79, .30; tr = bas.tra('#8a5a30', '#b27c46', .6); sk = bas.enkel('#23292b', .8); H4 = [(-b / 2, 0), (b / 2, 0), (b / 2, h_), (-b / 2, h_)]; pt = lambda u, w, d=0: (sx + u, sy + w * lut - d, sz + w * .955 + .02)
    bas.obj([pt(*q) for q in H4], [(0, 1, 2, 3)], sk, mjuk=False)
    for (u0, w0), (u1, w1) in zip(H4, H4[1:] + H4[:1]): bas.ror([pt(u0, w0, .03), pt(u1, w1, .03)], .11, tr, 12, 0)
    bas.varld('#6b5648', .5); bas.ljus('AREA', (1.2, -22, 2.4), (0, 0, -1.5), 1900, '#fff6ea', 1.2); bas.ljus('AREA', (-9, -13, 7), (0, 0, -1), 3000, '#ffd9ab', 2.5); bas.ljus('AREA', (7, 0, 9), (0, 0, -1), 700, '#ffcf94', 5); cam = bas.kamera((0, -26, .5), (0, -1, -1.60), 82)
    bpy.context.view_layer.update(); json.dump([[(lambda q: [q.x, 1 - q.y])(world_to_camera_view(sc, cam, Vector(pt(*q))))][0] for q in H4], open(UT + '/foto-tavla.json', 'w')); klart('foto')

if __name__ == '__main__':
    for a in [a for a in sys.argv[1:] if not a.startswith('--')]: globals()[a]()
