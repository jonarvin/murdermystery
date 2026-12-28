"""Gemensamma hjälpare för miljö- och föremålsbilderna.
Bilderna är strålspårade med Blender (pip install bpy pillow) och bäddas in som webp i fall/art/<namn>.html,
så det vanliga bygget behöver varken Blender eller de här skripten.
Rita om en bild:  python fall/art/_gen/scen-kor.py <namn> [--snabb] [--spp=N]
"""
import bpy, bmesh, math, os, sys, base64, io, random
import numpy as np
from mathutils import Vector, Matrix, Euler, noise
from PIL import Image

HAR = os.path.dirname(os.path.abspath(__file__))
UT = os.path.dirname(HAR)
TMP = os.environ.get('SCENTMP', '/tmp/scener'); os.makedirs(TMP, exist_ok=True)
FLAGGOR = [a for a in sys.argv if a.startswith('--')]
SNABB = '--snabb' in FLAGGOR
SPP = next((int(a[6:]) for a in FLAGGOR if a.startswith('--spp=')), None)
pi = math.pi; rad = math.radians


def lin(h):
    if not isinstance(h, str): return tuple(h[:3])
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c)
def rgba(h): return (*lin(h), 1)
def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


# ---------- Scen ----------
def ny(w, h, spp, bounces=16, guide=True, clamp=8, volym=False):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles
    k = .5 if SNABB else 1
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = int(w * k), int(h * k), 100
    c.device = 'CPU'; c.samples = SPP or (max(24, spp // 5) if SNABB else spp); c.use_adaptive_sampling = True; c.adaptive_threshold = .018
    c.max_bounces = bounces; c.transmission_bounces = bounces; c.glossy_bounces = 8; c.diffuse_bounces = 4; c.transparent_max_bounces = 32; c.volume_bounces = 0
    c.sample_clamp_indirect = clamp; c.sample_clamp_direct = 0; c.blur_glossy = .3; c.caustics_reflective = True; c.caustics_refractive = True
    c.use_guiding = guide; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'ACCURATE'
    s.render.use_persistent_data = False; s.render.film_transparent = False
    s.world = bpy.data.worlds.new('v'); s.world.use_nodes = True
    return s

def varld(farg='#000000', styrka=1.0):
    n = bpy.context.scene.world.node_tree.nodes['Background'] if 'Background' in bpy.context.scene.world.node_tree.nodes else None
    if n is None:
        t = bpy.context.scene.world.node_tree; n = t.nodes.new('ShaderNodeBackground'); o = t.nodes.new('ShaderNodeOutputWorld'); t.links.new(n.outputs[0], o.inputs[0])
    n.inputs[0].default_value = rgba(farg); n.inputs[1].default_value = styrka
    return n

def himmel(fn, w=1024, h=512, styrka=1.0):
    """fn(azimut -pi..pi, höjd -pi/2..pi/2) -> linjär rgb-matris"""
    v, u = np.mgrid[0:h, 0:w]; az = (u + .5) / w * 2 * pi - pi; el = (v + .5) / h * pi - pi / 2
    px = np.ones((h, w, 4), np.float32); px[..., :3] = fn(az, el)
    im = bpy.data.images.new('himmel', w, h, float_buffer=True); im.pixels.foreach_set(px.ravel()); im.update(); im.pack()
    t = bpy.context.scene.world.node_tree; bg = varld('#ffffff', styrka); e = t.nodes.new('ShaderNodeTexEnvironment'); e.image = im; t.links.new(e.outputs[0], bg.inputs[0])

def kamera(pos, mot, mm=50, fokus=None, blandare=None, sensor=36, roll=0, stil='HORIZONTAL'):
    c = bpy.data.cameras.new('k'); o = bpy.data.objects.new('k', c); bpy.context.collection.objects.link(o); bpy.context.scene.camera = o
    p, m = Vector(pos), Vector(mot); q = (m - p).to_track_quat('-Z', 'Y'); o.location = p; o.rotation_euler = (q.to_matrix().to_4x4() @ Matrix.Rotation(rad(roll), 4, 'Z')).to_euler()
    c.lens = mm; c.sensor_width = sensor; c.sensor_height = sensor; c.sensor_fit = stil; c.clip_end = 5000; c.clip_start = .01
    if blandare: c.dof.use_dof = True; c.dof.focus_distance = (Vector(fokus) - p).length if fokus is not None else (m - p).length; c.dof.aperture_fstop = blandare
    return o

def ljus(typ, pos, mot=None, w=100, farg='#ffffff', stl=1, stl2=None, vinkel=None, mjuk=.3, syns=True, spridning=None, form=None):
    d = bpy.data.lights.new('l', typ); o = bpy.data.objects.new('l', d); bpy.context.collection.objects.link(o); o.location = pos; d.energy = w; d.color = lin(farg)
    if mot is not None: o.rotation_euler = (Vector(mot) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
    if typ == 'AREA':
        d.shape = form or ('RECTANGLE' if stl2 else 'DISK'); d.size = stl
        if stl2: d.size_y = stl2
        if spridning: d.spread = rad(spridning)
    elif typ == 'SUN': d.angle = rad(stl)
    else: d.shadow_soft_size = stl
    if typ == 'SPOT': d.spot_size = rad(vinkel or 45); d.spot_blend = mjuk
    o.visible_camera = syns
    return o


# ---------- Material ----------
class M:
    """Liten nodbyggare: m = M('namn'); m.p(...) ger Principled"""
    def __init__(s, namn='m'):
        s.m = bpy.data.materials.new(namn); s.m.use_nodes = True; s.t = s.m.node_tree; s.t.nodes.clear(); s.o = s.t.nodes.new('ShaderNodeOutputMaterial'); s._co = None
    def n(s, typ, **k):
        q = s.t.nodes.new('ShaderNode' + typ); ing = k.pop('i', {})
        for a, b in k.items(): setattr(q, a, b)
        for a, b in ing.items(): s.satt(q.inputs[a], b)
        return q
    def satt(s, sock, v):
        if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, sock)
        elif isinstance(v, str): sock.default_value = rgba(v)
        else: sock.default_value = v
    def ut(s, sock, vad='Surface'): s.t.links.new(sock, s.o.inputs[vad]); return s.m
    def co(s, vad='Object'):
        s._co = s._co or s.t.nodes.new('ShaderNodeTexCoord'); return s._co.outputs[vad]
    def skala(s, sock, k, rot=(0, 0, 0), flytt=(0, 0, 0)): return s.n('Mapping', i={'Vector': sock, 'Scale': k if hasattr(k, '__len__') else (k, k, k), 'Rotation': rot, 'Location': flytt}).outputs[0]
    def brus(s, sock, k=5, d=5, r=.55, dist=0): return s.n('TexNoise', i={'Vector': sock, 'Scale': k, 'Detail': d, 'Roughness': r, 'Distortion': dist}).outputs[0]
    def ramp(s, fac, *st, lage='LINEAR'):
        q = s.n('ValToRGB'); r = q.color_ramp; r.interpolation = lage
        while len(r.elements) < len(st): r.elements.new(.5)
        for e, (p, c) in zip(r.elements, st): e.position = p; e.color = rgba(c) if isinstance(c, str) else ((c, c, c, 1) if not hasattr(c, '__len__') else (*c[:3], 1))
        s.satt(q.inputs[0], fac); return q.outputs[0]
    def mix(s, f, a, b, typ='MIX'):
        q = s.n('Mix', data_type='RGBA', blend_type=typ); s.satt(q.inputs[0], f); s.satt(q.inputs[6], a if not isinstance(a, tuple) else (*a[:3], 1)); s.satt(q.inputs[7], b if not isinstance(b, tuple) else (*b[:3], 1)); return q.outputs[2]
    def math(s, op, a, b=0.0, c=0.0, klamp=False):
        q = s.n('Math', operation=op, use_clamp=klamp); s.satt(q.inputs[0], a); s.satt(q.inputs[1], b); s.satt(q.inputs[2], c); return q.outputs[0]
    def bump(s, h, styrka=.3, avst=.02, normal=None):
        q = s.n('Bump', i={'Height': h, 'Strength': styrka, 'Distance': avst});
        if normal: s.satt(q.inputs['Normal'], normal)
        return q.outputs[0]
    def p(s, farg='#888888', r=.5, metall=0, normal=None, spec=.5, **k):
        q = s.n('BsdfPrincipled', i={'Base Color': farg, 'Roughness': r, 'Metallic': metall, 'Specular IOR Level': spec, **k})
        if normal: s.satt(q.inputs['Normal'], normal)
        return q.outputs[0]

def enkel(farg, r=.5, metall=0, **k): m = M(); return m.ut(m.p(farg, r, metall, **k))
def glod(farg, styrka): m = M(); return m.ut(m.n('Emission', i={'Color': farg, 'Strength': styrka}).outputs[0])
def glas(farg=None, tathet=0, r=0, ior=1.52, yta='#ffffff', normal=None, disp=0, skugga=.0):
    """Klart glas, eventuellt med färg i massan. skugga>0 släpper igenom en del av direkta skuggstrålar (mjukare, mindre brus)."""
    m = M('glas'); g = m.n('BsdfPrincipled', i={'Base Color': yta, 'Roughness': r, 'IOR': ior, 'Transmission Weight': 1.0, 'Transmission Dispersion Scale': disp, 'Transmission Dispersion Abbe Number': 45})
    if normal: m.satt(g.inputs['Normal'], normal(m) if callable(normal) else normal)
    s = g.outputs[0]
    if skugga:
        lp = m.n('LightPath'); tr = m.n('BsdfTransparent', i={'Color': yta}); mx = m.n('MixShader'); m.satt(mx.inputs[0], m.math('MULTIPLY', lp.outputs['Is Shadow Ray'], skugga)); m.satt(mx.inputs[1], s); m.satt(mx.inputs[2], tr.outputs[0]); s = mx.outputs[0]
    m.ut(s)
    if farg: m.ut(m.n('VolumeAbsorption', i={'Color': farg, 'Density': tathet}).outputs[0], 'Volume')
    return m.m


# ---------- Geometri ----------
def obj(verts, faces, mat=None, mjuk=True, namn='o', uv=None):
    me = bpy.data.meshes.new(namn); me.from_pydata([tuple(map(float, v)) for v in verts], [], [tuple(map(int, f)) for f in faces]); me.update()
    if mjuk: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    o = bpy.data.objects.new(namn, me); bpy.context.collection.objects.link(o)
    if mat: me.materials.append(mat)
    return o
def lagg(o, pos=(0, 0, 0), rot=(0, 0, 0), k=1):
    o.location = pos; o.rotation_euler = tuple(rad(a) for a in rot); o.scale = (k, k, k) if not hasattr(k, '__len__') else k; return o
def mod(o, typ, **k):
    m = o.modifiers.new(typ, typ)
    for a, b in k.items(): setattr(m, a, b)
    return m
def lada(b, d, h, pos=(0, 0, 0), mat=None, fas=.02, rot=(0, 0, 0), seg=2):
    x, y, z = b / 2, d / 2, h / 2
    o = obj([(i * x, j * y, k * z) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], mat, mjuk=False)
    if fas: mod(o, 'BEVEL', width=min(fas, min(b, d, h) * .45), segments=seg)
    return lagg(o, pos, rot)
def yta(x0, x1, y0, y1, z=0, mat=None, nx=1, ny_=1, f=None):
    vs = []; fs = []
    for j in range(ny_ + 1):
        for i in range(nx + 1):
            x = x0 + (x1 - x0) * i / nx; y = y0 + (y1 - y0) * j / ny_; vs.append((x, y, f(x, y) if f else z))
    for j in range(ny_):
        for i in range(nx): a = j * (nx + 1) + i; fs.append((a, a + 1, a + nx + 2, a + nx + 1))
    return obj(vs, fs, mat, mjuk=bool(f))
def kurva(p, n=8, sluten=False):
    """Catmull-Rom genom punkter"""
    p = np.array(p, float); m = len(p); ut = []
    g = (lambda i: p[i % m]) if sluten else (lambda i: p[max(0, min(m - 1, i))])
    for i in range(m if sluten else m - 1):
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        for k in range(n): t = k / n; ut.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    if not sluten: ut.append(p[-1])
    return np.array(ut)
def svarv(prof, mat=None, seg=96, n=8, form=None, namn='s'):
    """Svarvad kropp. prof = [(r, z)...] sluten på axeln i båda ändar. n=0 ger raka linjer. form(x,y,z,a)->(x,y,z)"""
    q = kurva(prof, n) if n else np.array(prof, float); q[:, 0] = np.maximum(q[:, 0], 0); vs = []; fs = []; ring = []
    for r, z in q:
        if r < 1e-5: ring.append((len(vs),)); vs.append((0, 0, z)); continue
        ring.append(tuple(range(len(vs), len(vs) + seg))); vs += [(r * math.cos(2 * pi * i / seg), r * math.sin(2 * pi * i / seg), z) for i in range(seg)]
    for a, b in zip(ring, ring[1:]):
        for i in range(seg):
            j = (i + 1) % seg
            if len(a) == 1 and len(b) == 1: break
            if len(a) == 1: fs.append((a[0], b[j], b[i]))
            elif len(b) == 1: fs.append((a[i], a[j], b[0]))
            else: fs.append((a[i], a[j], b[j], b[i]))
    if form: vs = [form(x, y, z, math.atan2(y, x)) for x, y, z in vs]
    o = obj(vs, fs, mat, namn=namn); ratt(o); return o
def ratt(o):
    b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); return o
def ror(p, r, mat=None, seg=12, n=6, lock=True):
    q = kurva(p, n) if n else np.array(p, float); rr = r if callable(r) else (lambda t: r); vs = []; fs = []; N = len(q); up = None
    for i in range(N):
        t = Vector(q[min(i + 1, N - 1)] - q[max(i - 1, 0)]).normalized()
        if up is None: up = t.orthogonal().normalized()
        up = (up - t * up.dot(t)).normalized(); v = t.cross(up)
        for k in range(seg): a = 2 * pi * k / seg; vs.append(Vector(q[i]) + (up * math.cos(a) + v * math.sin(a)) * rr(i / (N - 1)))
    for i in range(N - 1):
        for k in range(seg): fs.append((i * seg + k, i * seg + (k + 1) % seg, (i + 1) * seg + (k + 1) % seg, (i + 1) * seg + k))
    if lock: fs += [tuple(range(seg))[::-1], tuple(range((N - 1) * seg, N * seg))]
    return obj(vs, fs, mat)
def cyl(r, h, pos=(0, 0, 0), mat=None, rot=(0, 0, 0), seg=48, fas=.01, r2=None):
    r2 = r if r2 is None else r2; f = min(fas, r * .4, h * .4)
    return lagg(svarv([(0, 0), (r - f, 0), (r, f), (r2, h - f), (r2 - f, h), (0, h)], mat, seg, 0), pos, rot)
def kopia(o, pos, rot=(0, 0, 0), k=1, mat=None):
    q = bpy.data.objects.new(o.name, o.data); bpy.context.collection.objects.link(q)
    for m in o.modifiers:
        z = q.modifiers.new(m.name, m.type)
        for pr in m.bl_rna.properties:
            if not pr.is_readonly:
                try: setattr(z, pr.identifier, getattr(m, pr.identifier))
                except Exception: pass
    if mat: q.material_slots[0].link = 'OBJECT'; q.material_slots[0].material = mat
    return lagg(q, pos, rot, k)
def planka(L, b, h, pos, mat, rot=(0, 0, 0), fas=.004): return lada(L, b, h, pos, mat, fas, rot)

def tra(farg1, farg2, skala=1.0, langs='x', r=.55, slit=.3, bump=.15, variation=True):
    """Trä med ådring längs vald axel, slumpvis förskjutet per objekt"""
    m = M('tra'); c = m.co(); k = {'x': (1, 14, 14), 'y': (14, 1, 14), 'z': (14, 14, 1)}[langs]
    if variation:
        oi = m.n('ObjectInfo'); v = m.n('VectorMath', operation='SCALE', i={0: (13.1, 7.7, 5.3)}); m.satt(v.inputs['Scale'], oi.outputs['Random']); a = m.n('VectorMath', operation='ADD'); m.satt(a.inputs[0], c); m.satt(a.inputs[1], v.outputs[0]); c = a.outputs[0]
    f = m.brus(m.skala(c, tuple(q * skala for q in k)), 1.0, 7, .62, .9); g_ = m.brus(m.skala(c, tuple(q * skala * (6 if q > 1 else 1.5) for q in k)), 1.0, 3, .6)
    b = m.ramp(f, (.28, farg1), (.5, tuple((x + y) / 2 for x, y in zip(lin(farg1), lin(farg2)))), (.7, farg2)); b = m.mix(m.ramp(g_, (.35, slit), (.55, 0.0)), b, tuple(x * .35 for x in lin(farg1)))
    if variation: b = m.mix(1.0, b, m.ramp(oi.outputs['Random'], (0, .72), (1, 1.15)), 'MULTIPLY')
    h = m.math('ADD', f, m.math('MULTIPLY', g_, .6)); return m.ut(m.p(b, m.math('ADD', r - .12, m.math('MULTIPLY', f, .25)), normal=m.bump(h, bump, .02 / skala)))


# ---------- Rendering och efterarbete ----------
def rendera(namn):
    s = bpy.context.scene; p = os.path.join(TMP, namn + '.exr'); s.render.image_settings.file_format = 'OPEN_EXR'; s.render.image_settings.color_depth = '32'; s.render.filepath = p
    if '--efter' not in FLAGGOR: bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(p); w, h = im.size; a = np.empty(w * h * im.channels, np.float32); im.pixels.foreach_get(a); return np.nan_to_num(a.reshape(h, w, im.channels)[::-1, :, :3].astype(np.float64), posinf=50)
def oskarpa(a, s):
    if s < .3: return a
    n = int(s * 3) + 1; k = np.exp(-(np.arange(-n, n + 1) ** 2) / (2 * s * s)); k /= k.sum()
    for ax in (0, 1): a = np.apply_along_axis(lambda v: np.convolve(np.pad(v, n, mode='edge'), k, 'valid'), ax, a)
    return a
def oskarpa_snabb(a, s):
    h, w = a.shape[:2]; f = max(1, int(s / 3)); im = [np.array(Image.fromarray(a[..., c].astype(np.float32), 'F').resize((max(2, w // f), max(2, h // f)), Image.BOX)) for c in range(3)]
    b = oskarpa(np.stack(im, -1).astype(np.float64), s / f); return np.stack([np.array(Image.fromarray(b[..., c].astype(np.float32), 'F').resize((w, h), Image.BICUBIC)) for c in range(3)], -1)
def ton(x, vit=6.0):
    """Filmkurva (Hable), normerad så att vit blir 1"""
    f = lambda q: (q * (.22 * q + .03) + .002) / (q * (.22 * q + .3) + .06) - .0333
    return np.clip(f(np.maximum(x, 0) * 2) / f(np.array(vit * 2)), 0, 1)
def efter(a, namn, w, h, exp=1.0, vit=6.0, glans=.06, glans_s=14, vinj=.35, korn=.018, matt=1.0, kontrast=0.0, lyft=(0, 0, 0), skarpa=.35, vb=(1, 1, 1), kvalitet=88, fro=3, rita=None, kromab=0.0, nyans=0.0):
    a = a * exp * np.array(vb); k = a.shape[1] / w
    if glans:
        lj = np.maximum(a - .9, 0); lj = lj * np.minimum(1, 12 / np.maximum(lj.max(-1, keepdims=True), 1e-6)); a = a + glans * (oskarpa_snabb(lj, glans_s * k) + .6 * oskarpa_snabb(lj, glans_s * 4.5 * k))
    hh, ww = a.shape[:2]; yy, xx = np.mgrid[0:hh, 0:ww]; d = np.hypot((xx / ww - .5) * 1.05, (yy / hh - .5) * 1.05 * hh / ww * 1.15) / .72; a = a * (1 - vinj * np.clip(d, 0, 1.2) ** 2.4)[..., None]
    if kromab:
        for c, z in ((0, 1 + kromab), (2, 1 - kromab)): im = Image.fromarray(a[..., c].astype(np.float32), 'F'); dx, dy = ww * (1 - 1 / z) / 2, hh * (1 - 1 / z) / 2; a[..., c] = np.array(im.transform((ww, hh), Image.AFFINE, (1 / z, 0, dx, 0, 1 / z, dy), Image.BICUBIC))
    if nyans:  # bevara kulören i starka högdagrar (glöd ska bli orange, inte gulgrön)
        mm = np.maximum(a.max(-1, keepdims=True), 1e-6); tm = ton(mm, vit); c = a / mm; bl = np.clip((mm - vit * .8) / (vit * 4), 0, .55); a = ton(a, vit) * (1 - nyans) + nyans * tm * (c + (np.array([1, .86, .62]) - c) * bl)
    else: a = ton(a, vit)
    L = (a * [.2126, .7152, .0722]).sum(-1, keepdims=True); a = np.clip(L + (a - L) * matt, 0, 1)
    a = np.where(a <= .0031308, a * 12.92, 1.055 * np.maximum(a, 1e-6) ** (1 / 2.4) - .055)
    if kontrast: a = a + kontrast * (a - .5) * 4 * a * (1 - a)
    a = np.array(lyft) + a * (1 - np.array(lyft))
    if a.shape[1] != w: a = np.stack([np.array(Image.fromarray(a[..., c].astype(np.float32), 'F').resize((w, h), Image.BICUBIC)) for c in range(3)], -1)
    if skarpa: a = a + skarpa * (a - oskarpa(a, 1.1))
    r = np.random.default_rng(fro); g = r.normal(size=(h, w)); g = .65 * g + .8 * oskarpa(r.normal(size=(h, w, 1)), .8)[..., 0] * 1.6; L = np.clip(a.mean(-1), 0, 1)
    a = a + (korn * g * (.45 + 1.1 * np.sqrt(L) * (1 - L)))[..., None] + r.normal(size=a.shape) * korn * .25
    im = Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)); im.save(os.path.join(TMP, namn + '.png'))
    if SNABB: return im
    b = io.BytesIO(); im.save(b, 'WEBP', quality=kvalitet, method=6)
    svg = f'<!-- size: {w}x{h} -->\n<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display:block"><image width="{w}" height="{h}" href="data:image/webp;base64,{base64.b64encode(b.getvalue()).decode()}"/>{rita or ""}</svg>\n'
    open(os.path.join(UT, namn + '.html'), 'w').write(svg); print(namn, len(svg) // 1024, 'kB'); return im

# ---------- Text och trycksaker ----------
def snitt(namn, vikt=400):
    """Typsnitt ur node_modules/@fontsource som ttf (pip install fonttools brotli)"""
    p = os.path.join(TMP, f'{namn}-{vikt}.ttf')
    if not os.path.exists(p):
        from fontTools.ttLib import TTFont
        t = TTFont(os.path.join(UT, '../../node_modules/@fontsource', namn, 'files', f'{namn}-latin-{vikt}-normal.woff2')); t.flavor = None; t.save(p)
    return p
def tryck(im, namn, r=.6, styrka=1, bump=0):
    """Material med en PIL-bild, läses via UV"""
    p = os.path.join(TMP, namn + '-tryck.png'); im.save(p); m = M(namn); t = m.n('TexImage', image=bpy.data.images.load(p)); m.satt(t.inputs[0], m.co('UV')); return m.ut(m.p(t.outputs[0], r))
def kort(b, h, pos, mat, rot=(0, 0, 0), tjock=.01, boj=0):
    n = 12 if boj else 1; vs = []; fs = []; uv = []
    for j in range(2):
        for i in range(n + 1): u = i / n; vs.append(((u - .5) * b, (j - .5) * h, boj * (2 * u - 1) ** 2)); uv.append((u, j))
    for i in range(n): fs.append((i, i + 1, i + n + 2, i + n + 1))
    o = obj(vs, fs, mat, mjuk=bool(boj)); l = o.data.uv_layers.new()
    for p in o.data.polygons:
        for li in p.loop_indices: l.data[li].uv = uv[o.data.loops[li].vertex_index]
    if tjock: mod(o, 'SOLIDIFY', thickness=tjock, offset=-1)
    return lagg(o, pos, rot)
def bokstav(txt, stl, djup, font, mat=None, fas=.0):
    c = bpy.data.curves.new('t', 'FONT'); c.body = txt; c.size = stl; c.extrude = djup / 2; c.bevel_depth = fas; c.bevel_resolution = 2; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.font = bpy.data.fonts.load(font); c.resolution_u = 8
    o = bpy.data.objects.new('t', c); bpy.context.collection.objects.link(o); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    v = np.array([x.co[:] for x in me.vertices]); mi, ma = v.min(0), v.max(0); me.transform(Matrix.Translation((-(mi[0] + ma[0]) / 2, -(mi[1] + ma[1]) / 2, 0))); q = bpy.data.objects.new('t', me); bpy.context.collection.objects.link(q)
    me.materials.clear()
    if mat: me.materials.append(mat)
    return q
