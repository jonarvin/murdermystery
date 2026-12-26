from bas import *
W, H = 900, 1200
def vas(mat, h0):
    """22 cm, rubinrött överfång på klart glas, slipat rutmönster genom det röda skiktet"""
    y = [(0, 0), (.030, 0), (.043, .003), (.046, .010), (.045, .020), (.050, .045), (.062, .075), (.0745, .105), (.079, .132), (.073, .156), (.057, .176), (.048, .188), (.0475, .198), (.053, .209), (.0625, .219), (.0625, .2212)]
    i = [(.060, .2222), (.0565, .2205), (.048, .209), (.0425, .198), (.0425, .188), (.051, .175), (.066, .155), (.072, .132), (.0675, .105), (.055, .076), (.041, .046), (.03, .026), (0, .022)]
    seg = 260 if SNABB else 1100; n = 10 if SNABB else 26; q = np.vstack([kurva(y, n)[:-1], kurva([y[-1]] + i, n)]); q[:, 0] = np.maximum(q[:, 0], 0); q[0, 0] = q[-1, 0] = 0; m = len(q); my = (len(y) - 1) * n
    a = np.arange(seg) / seg * 2 * pi; R, A = np.meshgrid(q[:, 0], a, indexing='ij'); Z = np.repeat(q[:, 1:], seg, 1); U = (np.arange(m) < my)[:, None] * np.ones_like(A)
    # Rutnät: två spiraler med konstant lutning mätt längs ytan
    sl = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))][:, None]; K = 16; tw = sl * 1.0 / .0098
    f = lambda v: np.abs((v / pi + .5) % 1 - .5) * pi / K * np.maximum(R, .02) * 2 * .70
    d = np.minimum(f(K * A / 2 * 1 + tw / 2 * .35 * 2), f(K * A / 2 - tw / 2 * .35 * 2)); inom = (Z > .034) & (Z < .168)
    w = .00175; dj = np.where(inom, np.clip(1 - d / w, 0, 1), 0) * .0019
    # Horisontella skurna ringar och facetter på halsen
    for z0, w2 in ((.030, .0022), (.171, .0022)): dj = np.maximum(dj, np.clip(1 - np.abs(Z - z0) / w2, 0, 1) * .0018)
    hals = (Z > .1735) & (Z < .2085); fl = np.abs((A * 16 / (2 * pi) + .5) % 1 - .5) * 2; dj = np.maximum(dj, np.where(hals, np.clip(.42 - fl, 0, 1) * .0030 * np.sin(np.clip((Z - .1735) / .035, 0, 1) * pi) ** .5, 0))
    dj = dj * U; R2 = R - dj; sk = np.where((U > 0) & (Z > .012) & (Z < .2175), 1 - ss(.00018, .00042, dj), 0.0)
    P = np.stack([R2 * np.cos(A), R2 * np.sin(A), Z], -1).reshape(-1, 3); I = np.arange(m * seg).reshape(m, seg); J = np.roll(I, -1, 1); F = np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4)
    me = bpy.data.meshes.new('vas'); me.vertices.add(len(P)); me.vertices.foreach_set('co', P.astype(np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, 4, dtype=np.int32)); me.update(calc_edges=True); me.validate()
    fa = 1 - sk[..., None] * (1 - np.array([.40, .0012, .006])); at = me.color_attributes.new('skikt', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.concatenate([fa, np.ones(fa.shape[:2] + (1,))], -1).astype(np.float32).ravel())
    o = bpy.data.objects.new('vas', me); bpy.context.collection.objects.link(o); me.materials.append(mat); b = bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b, verts=b.verts, dist=1e-5); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.set_sharp_from_angle(angle=rad(24)); o.location = (0, 0, h0 + .0004); return o
def tradgard(w=900, h=1100):
    """Oskarp sommarträdgård som ljuskälla utanför fönstret"""
    g = np.random.default_rng(6); yy, xx = np.mgrid[0:h, 0:w]; v = 1 - yy / h; a = np.zeros((h, w, 3)); himm = np.array([1.5, 1.75, 2.0]); gr = np.array([.16, .27, .055]); a[:] = np.where((v > .62)[..., None], himm, gr)
    for _ in range(1500):
        x, y, r = g.random() * w, g.normal(.66, .12), g.uniform(10, 48)
        if y < .4: continue
        c = np.array([.07, .14, .03]) * g.uniform(.2, 5.0) * (1, 1, g.uniform(.5, 1.2)) if g.random() > .16 else himm * g.uniform(.6, 1); m = np.hypot(xx - x, yy - (1 - y) * h) < r; a[m] = a[m] * .45 + c * .55
    for _ in range(330):
        x, y, r = g.random() * w, g.uniform(0, .5), g.uniform(14, 50); m = np.hypot((xx - x) * .6, yy - (1 - y) * h) < r * .5; c = np.array([.25, .40, .08]) * g.uniform(.5, 2.2) if g.random() > .12 else np.array([1.1, .9, .8]) * g.uniform(.4, 1); a[m] = a[m] * .5 + c * .5
    return oskarpa_snabb(a, 5)
def kor():
    ny(W, H, 300, 24, clamp=30); varld('#171614', 1)
    im = bpy.data.images.new('tr', 900, 1100, float_buffer=True); t = tradgard(); im.pixels.foreach_set(np.concatenate([t[::-1], np.ones((1100, 900, 1))], -1).astype(np.float32).ravel()); im.update(); im.pack(); m = M('ute'); x = m.n('TexImage', image=im); m.satt(x.inputs[0], m.co('UV')); q = kort(2.6, 3.0, (.1, 2.6, .95), m.ut(m.n('Emission', i={'Color': x.outputs[0], 'Strength': .5}).outputs[0]), (90, 0, 0), 0); q.visible_shadow = False
    vitt = M('farg'); c = vitt.co(); b = vitt.brus(vitt.skala(c, (3, 40, 40)), 1, 5); a2 = vitt.brus(c, 9, 5); fv = vitt.mix(vitt.ramp(a2, (.52, 0.0), (.75, .35)), '#d8d2c4', '#a89f8d'); vm = vitt.ut(vitt.p(fv, vitt.math('ADD', .28, vitt.math('MULTIPLY', a2, .22)), normal=vitt.bump(b, .10, .002)))
    lada(1.8, .30, .035, (0, .0, -.0175), vm, .006); lada(1.8, .05, .30, (0, .165, -.10), vm, .003)
    # Fönsterbåge med spröjs
    lada(1.8, .05, .06, (0, .19, .03), vm, .006); 
    for x_ in (-.235, .36): lada(.026, .035, 1.4, (x_, .19, .7), vm, .005)
    lada(1.8, .035, .026, (0, .19, .395), vm, .005)
    r = M('ruta'); gl = r.n('BsdfGlass', i={'IOR': 1.02, 'Roughness': 0.0}); tr = r.n('BsdfTransparent'); gs = r.n('BsdfGlossy', i={'Roughness': .0}); fr = r.n('Fresnel', i={'IOR': 1.45}); mx = r.n('MixShader'); r.satt(mx.inputs[0], fr.outputs[0]); r.satt(mx.inputs[1], tr.outputs[0]); r.satt(mx.inputs[2], gs.outputs[0]); ru = yta(-.9, .9, 0, 1.4, 0, r.ut(mx.outputs[0])); ru.matrix_world = Matrix.Translation((0, .19, 0)) @ Matrix.Rotation(rad(90), 4, 'X'); ru.visible_shadow = False
    # Linnegardin i vänsterkant
    lin_ = M('linne'); c = lin_.co(); vv = lin_.brus(lin_.skala(c, (900, 60, 60)), 1, 2); d = lin_.n('BsdfDiffuse', i={'Color': '#d9d0bd', 'Normal': lin_.bump(vv, .3, .001)}); tl = lin_.n('BsdfTranslucent', i={'Color': '#d8ccb2'}); mx = lin_.n('MixShader', i={0: .5}); lin_.satt(mx.inputs[1], d.outputs[0]); lin_.satt(mx.inputs[2], tl.outputs[0]); lm = lin_.ut(mx.outputs[0])
    N = 160; vs = []; fs = []
    for j in range(41):
        for i in range(N + 1): u = i / N; z = .012 + j / 40 * 1.3; vs.append((-.62 + u * .36 * (1 + .12 * z), .118 + .020 * math.sin(u * 46 + .5 * math.sin(z * 3)) + .008 * math.sin(u * 19 + z * 2), z))
    for j in range(40):
        for i in range(N): k = j * (N + 1) + i; fs.append((k, k + 1, k + N + 2, k + N + 1))
    obj(vs, fs, lm)
    g = M('rubin'); at = g.n('Attribute', attribute_name='skikt'); p = g.n('BsdfPrincipled', i={'Base Color': at.outputs[0], 'Roughness': 0.0, 'IOR': 1.54, 'Transmission Weight': 1.0, 'Transmission Dispersion Scale': 0.0}); gm = g.ut(p.outputs[0])
    v = vas(gm, 0); v.rotation_euler = (0, 0, .13); v.cycles.is_caustics_caster = True
    for q in bpy.data.objects:
        if q.type == 'MESH' and q is not v: q.cycles.is_caustics_receiver = True
    s = ljus('AREA', (-.95, 1.55, 1.25), (0, 0, .08), 46, '#ffe3b8', .085, spridning=40, syns=False); s.data.cycles.is_caustics_light = True
    ljus('AREA', (.9, -1.3, .9), (0, 0, .1), 2.2, '#ffeedd', 1.0, 1.0)
    kamera((.17, -.84, .30), (.016, 0, .104), 96, (0, -.055, .12), 7.0)
    a = rendera('foto-rubin'); efter(a, 'foto-rubin', W, H, exp=.95, vit=8, glans=.09, vinj=.3, korn=.010, kontrast=.05)
