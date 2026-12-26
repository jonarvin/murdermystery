from sal import *
from PIL import ImageDraw, ImageFont
W, H = 1200, 800
def vinkelskala():
    """L-formad mätskala, 10 cm per ben"""
    s = 90; n = 10; b = 200; T = n * s + b + 40; im = Image.new('RGB', (T, T), '#f3f3ee'); d = ImageDraw.Draw(im); f = ImageFont.truetype(snitt('inter', 700), 58)
    for i in range(n * 10 + 1):
        x = b + i * s / 10; l = 56 if i % 10 == 0 else 40 if i % 5 == 0 else 25; d.rectangle([x - 1.5, b - l, x + 1.5, b], fill='#111'); d.rectangle([b - l, x - 1.5, b, x + 1.5], fill='#111')
    for i in range(1, n + 1): d.text((b + i * s, b - 92), str(i), font=f, fill='#111', anchor='mm'); d.text((b - 100, b + i * s), str(i), font=f, fill='#111', anchor='mm')
    for i in range(n):
        c = '#111' if i % 2 == 0 else '#f3f3ee'; d.rectangle([b + i * s, 10, b + (i + 1) * s, 44], fill=c, outline='#111'); d.rectangle([10, b + i * s, 44, b + (i + 1) * s], fill=c, outline='#111')
    d.text((60, 78), 'cm', font=ImageFont.truetype(snitt('inter', 400), 44), fill='#111', anchor='lm'); k = .10 / (n * s); return im, T * k, b * k
def kor():
    ny(W, H, 280, 22, clamp=40); varld('#141210', 1); random.seed(2); golv(-1.6, 1.6, -1.4, 2.6); np.random.seed(4)
    m = glas('#d6e8e0', 1.6); g = np.random.default_rng(12); lagda = []; B = bitar(m, 150, 21, .2) + bitar(m, 420, 22, .2)
    B.sort(key=lambda o: -max(o.dimensions)); im, T, bb = vinkelskala(); mt = tryck(im, 'vinkel', 1.0); LX, LY = -.215, .035
    # L-form ur en kvadrat
    o = obj([(0, 0, 0), (T, 0, 0), (T, bb, 0), (bb, bb, 0), (bb, T, 0), (0, T, 0)], [(0, 1, 2, 3), (0, 3, 4, 5)], mt, mjuk=False); l = o.data.uv_layers.new()
    for li, lo in enumerate(o.data.loops): v = o.data.vertices[lo.vertex_index].co; l.data[li].uv = (v.x / T, 1 - v.y / T)
    o.data.flip_normals(); lagg(o, (LX, LY, .0022), (180, 0, 8)); mod(o, 'SOLIDIFY', thickness=.0015, offset=0)
    n = 0
    fasta = [(.055, .02), (-.11, .155), (.20, .14), (.02, .25), (-.30, .27), (.33, .33), (.16, -.105), (-.10, -.135), (.36, -.03)]
    for i, o in enumerate(B):
        Q = np.array([v.co[:] for v in o.data.vertices]); s = np.linalg.norm(Q, axis=1).max(); o.cycles.is_caustics_caster = True
        for t in range(300):
            if i < len(fasta): x, y = fasta[i][0] + g.normal() * .012 * (t > 0), fasta[i][1] + g.normal() * .012 * (t > 0)
            else: y = g.uniform(-.28, 1.5); x = g.uniform(-.42, .42) * (1 + .5 * max(0, y))
            ut_ = Matrix.Rotation(rad(-8), 2) @ Vector((x - LX, y - LY)); inl = -s < ut_.x < T + s * .4 and -bb - s * .8 < ut_.y < s * .8 or -s * .8 < ut_.x < bb + s * .8 and -T - s * .4 < ut_.y < 0
            if not inl and all(math.hypot(x - u, y - v) > (s + r) * (1.0 if i < len(fasta) else .95) for u, v, r in lagda): break
        else: o.location = (0, 0, -50); continue
        lagda.append((x, y, s)); lagg_ner(o, x, y, 0, uppat=i % 3 == 1); n += 1
        if n > 150: break
    for o in B:
        if o.location.length == 0: o.location = (0, 0, -50)
    sm = smul(m, 18, 5)
    for _ in range(1500):
        y = g.uniform(-.3, 1.3); x = g.uniform(-.45, .45) * (1 + .5 * max(0, y)); k = min(.011, .0007 + g.exponential(.0017)); kopia(sm[g.integers(18)], (x, y, k * .3), (g.uniform(-25, 25), g.uniform(-25, 25), g.uniform(0, 360)), k)
    for q in bpy.data.objects:
        if q.type == 'MESH' and q.name.startswith('o'): q.cycles.is_caustics_receiver = True
    l = ljus('AREA', (-.95, .15, .95), (0, .15, 0), 24, '#f3f6ff', .035, spridning=110); l.data.cycles.is_caustics_light = True
    ljus('AREA', (.6, -.5, 1.1), (0, .1, 0), 5, '#ffe4c0', .4, .3); ljus('AREA', (0, 1.9, .8), (0, .2, 0), 9, '#e8efff', 1.0, .3)
    kamera((.02, -.60, .50), (.02, .085, 0), 50, (.03, .05, .01), 7.1)
    a = rendera('foto-skarvor'); efter(a, 'foto-skarvor', W, H, exp=1.0, vit=5, glans=.07, glans_s=7, vinj=.4, korn=.012, kontrast=.12)
