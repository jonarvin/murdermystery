"""Bygger en person i Blender utifrån folk-kropp.py. Enhet: 1 = 1 dm. Blenders z är upp, personen tittar mot -y."""
import importlib.util, os, sys, math
HAR = os.path.dirname(os.path.abspath(__file__))
def las(n):
    s = importlib.util.spec_from_file_location(n.replace('-', '_'), os.path.join(HAR, n + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
bas = las('scen-bas'); K = las('folk-kropp')
import bpy
import numpy as np
M = bas.M
T = K.A + 'textures/'

def b3(v): v = np.asarray(v, float); return np.stack([v[..., 0], -v[..., 2], v[..., 1]], -1)

def nat(namn, v, st, hv, uv, mat, sub=2, mask=None):
    """Nät ur platta listor. mask: hörn som ska bort"""
    s = np.r_[0, np.cumsum(st)]
    if mask is not None and len(mask):
        bort = np.zeros(len(v), bool); bort[mask] = True; beh = np.array([not bort[hv[a:b]].all() for a, b in zip(s, s[1:])])
        hk = np.repeat(beh, st); hv = hv[hk]; uv = uv[hk]; st = st[beh]; s = np.r_[0, np.cumsum(st)]
    anv, ny = np.unique(hv, return_inverse=True); me = bpy.data.meshes.new(namn); p = b3(v[anv])
    me.vertices.add(len(p)); me.vertices.foreach_set('co', p.ravel().astype(np.float32)); me.loops.add(len(ny)); me.loops.foreach_set('vertex_index', ny.astype(np.int32))
    me.polygons.add(len(st)); me.polygons.foreach_set('loop_start', s[:-1].astype(np.int32)); me.update(calc_edges=True); me.validate()
    l = me.uv_layers.new(name='uv'); l.data.foreach_set('uv', uv.ravel().astype(np.float32)); me.polygons.foreach_set('use_smooth', [True] * len(st))
    o = bpy.data.objects.new(namn, me); bpy.context.collection.objects.link(o); me.materials.append(mat)
    if sub: m = o.modifiers.new('s', 'SUBSURF'); m.levels = m.render_levels = sub
    o['anv'] = anv.tolist(); return o

def bild(p, farg=True):
    i = bpy.data.images.load(p, check_existing=True)
    if not farg: i.colorspace_settings.name = 'Non-Color'
    return i

def hudmat(tex, ton=(1, 1, 1), mattnad=1.0, ljus=1.0, rodnad=0, sss=.16, rynk=.95, por=.14, r=.5):
    m = M('hud'); t = m.n('TexImage', image=bild(tex)); uv = m.co('UV'); m.satt(t.inputs[0], uv)
    h = m.n('HueSaturation', i={'Saturation': mattnad, 'Value': ljus}); m.satt(h.inputs['Color'], t.outputs[0]); c = m.mix(1.0, h.outputs[0], ton, 'MULTIPLY')
    bw = m.n('RGBToBW'); m.satt(bw.inputs[0], t.outputs[0]); fl = m.brus(m.co('Object'), 3.5, 4, .6); c = m.mix(m.ramp(fl, (.35, 0.0), (.7, .22)), c, m.mix(1.0, c, (1.0, .72, .66), 'MULTIPLY'))
    p1 = m.n('TexVoronoi', i={'Scale': 42.0}); m.satt(p1.inputs['Vector'], m.co('Object')); n1 = m.bump(bw.outputs[0], rynk, .11); n2 = m.bump(p1.outputs[0], por, .01, n1); n3 = m.bump(m.brus(m.co('Object'), 16, 4, .6), por, .03, n2)
    ro = m.math('ADD', r - .06, m.math('MULTIPLY', m.brus(m.co('Object'), 9, 3), .14))
    b = m.n('BsdfPrincipled', i={'Base Color': c, 'Roughness': ro, 'Subsurface Weight': sss, 'Subsurface Radius': (1.0, .35, .18), 'Subsurface Scale': .12, 'Specular IOR Level': .42}); m.satt(b.inputs['Normal'], n3)
    return m.ut(b.outputs[0])

def kortmat(tex, farg=None, r=.6, alfa=1.0, ljus=1.0, mattnad=1.0):
    m = M('kort'); t = m.n('TexImage', image=bild(tex)); m.satt(t.inputs[0], m.co('UV')); c = t.outputs[0]
    h = m.n('HueSaturation', i={'Saturation': mattnad, 'Value': ljus}); m.satt(h.inputs['Color'], c); c = h.outputs[0]
    if farg: c = farg if isinstance(farg, str) else m.mix(1.0, c, farg, 'MULTIPLY')
    b = m.n('BsdfPrincipled', i={'Base Color': c, 'Roughness': r, 'Specular IOR Level': .3}); m.satt(b.inputs['Alpha'], m.math('MULTIPLY', t.outputs[1], alfa)); return m.ut(b.outputs[0])

def ogonmat(tex):
    m = M('oga'); t = m.n('TexImage', image=bild(tex)); m.satt(t.inputs[0], m.co('UV')); b = m.n('BsdfPrincipled', i={'Base Color': t.outputs[0], 'Roughness': .06, 'Specular IOR Level': .6, 'Coat Weight': .4, 'Coat Roughness': .02, 'Subsurface Weight': .05, 'Subsurface Scale': .05}); m.satt(b.inputs['Alpha'], t.outputs[1]); return m.ut(b.outputs[0])

def tillbehor(fil, v, mat, sub=1, blick=None, flytt=None, G=None):
    p = K.pack('proxies/' + fil + '.pack'); w = K.fora(p, v); st, hv, uv = K.ytor(p)
    if blick:
        w0 = w if G is None else (w - G[:3, 3]) @ G[:3, :3]
        for q in 'LR':
            s = ((w0[:, 0] > 0) == (q == 'L')); R = K.rot((0, 1, 0), blick[0]) @ K.rot((1, 0, 0), blick[1]); R = G[:3, :3] @ R @ G[:3, :3].T if G is not None else R; mitt = (w[s].min(0) + w[s].max(0)) / 2; w[s] = (w[s] - mitt) @ R.T + mitt
    if flytt: w = flytt(w)
    return nat(fil, w, st, hv, uv, mat, sub), w
def kropp(v, mat, sub=2, mask=None):
    st, hv, uv = K.ytor(K.BAS); return nat('kropp', v, st, hv, uv, mat, sub, mask)
