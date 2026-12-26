from sal import *
W, H = 900, 1200
def kor():
    ny(W, H, 260, 20, clamp=12); varld('#0a0806', 1)
    golv(-4, 4, -3, 4.2); h = podium(); vagg = puts('#b9ae9c')
    yta(-6, 6, 0, 3.4, 0, vagg).matrix_world = Matrix.Translation((0, 3.6, 0)) @ Matrix.Rotation(rad(90), 4, 'X')
    ek = tra('#5a3d22', '#9a7146', 2, 'x', .5); j = enkel('#161514', .5, .8); S = samling(); hylla('A', S, -1.55, 2.7, 3.6, 1.72, ek, j); hylla('B', S, -1.55, 2.7, 3.6, 1.08, ek, j)
    lada(12, .2, .24, (0, 1.6, 2.75), tra('#2a1c12', '#5a3f28', 1, 'x', .7), .02)
    o = skalen(glas('#d9ebe4', .8)); lagg(o, (0, 0, h + .0012), (0, 0, 11)); o.cycles.is_caustics_caster = True
    for q in bpy.data.objects:
        if q.type == 'MESH' and q is not o: q.cycles.is_caustics_receiver = True
    for x, y, w, f, v in ((-.75, .9, 1050, '#ffe2bd', 36), (1.0, .5, 420, '#ffe8cc', 32), (.1, -.9, 160, '#ffeeda', 40)):
        l = ljus('SPOT', (x, y, 2.65), (0, 0, h + .1), w, f, .022, vinkel=v, mjuk=.5); l.data.cycles.is_caustics_light = True
        d = (Vector((x, y, 2.65)) - Vector((0, 0, h + .1))).normalized(); q = cyl(.036, .004, Vector((x, y, 2.65)) + d * .06, glod(f, 160)); q.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); q.visible_shadow = False; q.visible_diffuse = False
    for x in (-1.2, -.2, .8): ljus('SPOT', (x, 2.5, 2.65), (x, 3.5, 1.3), 62, '#ffd9a8', .04, vinkel=66, mjuk=.9)
    for i in range(9): q = cyl(.03, .02, (-2.4 + i * .6, -.2 - .5 * (i % 2), 2.66), glod('#ffe6c4', 90)); q.visible_diffuse = q.visible_shadow = False
    ljus('AREA', (-2.6, -1.6, 2.2), (0, 0, 1.1), 40, '#ffe9d2', 1.4, .5, syns=False)
    kamera((.10, -1.42, 1.60), (0.01, .05, h + .155), 52, (0, -.24, h + .16), 2.8)
    a = rendera('foto-skalen'); efter(a, 'foto-skalen', W, H, exp=1.7, vit=5, vb=(.88, 1, 1.38), kontrast=.18, glans=.10, vinj=.4, korn=.013)
