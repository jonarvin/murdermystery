"""Rum i 360 grader. Bygger på scen-bas.py (bas). Används så här i ett rum-<id>.py:
    import importlib.util, os
    ...ladda scen-bas.py som bas och rum-bas.py som rum (se las() i scen-kor.py-mönstret)
    bas.ny(...); bygg rummet i meter, golvet på z=0
    rum.pano('scenen', (0, 0, 1.6))            -> fall/site/plats/bild/scenen.webp (4096x2048)
    rum.nara('skapet-1', pos, mot, mm=35)       -> fall/site/plats/bild/skapet-1.webp (1200x900)
    rum.riktning((x, y, z))                     -> {'yaw':…, 'pitch':…} från senaste pano-kameran
Bildens mitt är +Y, höger är +X. Slutrendering tar ett gemensamt lås så att bara en körs åt gången."""
import bpy, math, os, sys, fcntl
from PIL import Image
HAR = os.path.dirname(os.path.abspath(__file__)); UT = os.path.normpath(os.path.join(HAR, '../../site/plats/bild')); os.makedirs(UT, exist_ok=True)
TMP = os.environ.get('SCENTMP', '/tmp/scener'); os.makedirs(TMP, exist_ok=True)
SNABB = '--snabb' in sys.argv
_pos = (0, 0, 1.6)

def _rendera(namn, w, h, spp, kvalitet, efter):
    s = bpy.context.scene; r = s.render; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100
    s.cycles.samples = spp; r.image_settings.file_format = 'PNG'; r.filepath = os.path.join(TMP, namn + '.png')
    las = open(os.path.join(TMP, 'rendering.las'), 'w')
    if not SNABB: fcntl.flock(las, fcntl.LOCK_EX)
    try: bpy.ops.render.render(write_still=True)
    finally: las.close()
    im = Image.open(r.filepath).convert('RGB')
    if efter: im = efter(im)
    ut = os.path.join(TMP if SNABB else UT, namn + ('-snabb' if SNABB else '') + '.webp'); im.save(ut, quality=kvalitet, method=6); print('SPARAD', ut, os.path.getsize(ut) // 1024, 'kB', flush=True)

def _kam(pos):
    c = bpy.data.cameras.new('k'); o = bpy.data.objects.new('k', c); bpy.context.collection.objects.link(o); bpy.context.scene.camera = o; o.location = pos; c.clip_start = .01; return c, o

def pano(namn, pos=(0, 0, 1.6), spp=160, efter=None):
    global _pos; _pos = pos; c, o = _kam(pos); c.type = 'PANO'
    (c if hasattr(c, 'panorama_type') else c.cycles).panorama_type = 'EQUIRECTANGULAR'; o.rotation_euler = (math.pi / 2, 0, 0)
    _rendera(namn, *((1024, 512, 24) if SNABB else (4096, 2048, spp)), 80, efter)

def nara(namn, pos, mot, mm=35, spp=160, fokus=None, blandare=None, efter=None):
    from mathutils import Vector
    c, o = _kam(pos); c.lens = mm; o.rotation_euler = (Vector(mot) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
    if blandare: c.dof.use_dof = True; c.dof.aperture_fstop = blandare; c.dof.focus_distance = fokus or (Vector(mot) - Vector(pos)).length
    _rendera(namn, *((600, 450, 24) if SNABB else (1200, 900, spp)), 82, efter)

def riktning(p):
    d = [a - b for a, b in zip(p, _pos)]
    return {'yaw': round(math.degrees(math.atan2(d[0], d[1])), 1), 'pitch': round(math.degrees(math.atan2(d[2], math.hypot(d[0], d[1]))), 1)}
