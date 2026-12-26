from hyttan import *
from sal import _ihalig, _karaff
W, H = 900, 1200
def kor():
    ny(W, H, 260, 8, clamp=10); varld('#05070b', 1); golv_hytta(); tegelvagg(3.0); tegelvagg(-1, 9, 5.2, -3.6, 90); ugn(26, sken=95)
    j = jarn()
    for y in (1.2, -1.4): lada(9, .22, .30, (0, y, 3.45), tra('#1f1610', '#443023', 1, 'x', .7), .02)
    for i in range(5): pipa((-1.75 + i * .08, -.50 + i * .05, .02), (-1.56 + i * .06, .16 + i * .05, 1.42 + .03 * (i % 2)))
    ror([(-1.75, .20, 1.36), (-1.15, .52, 1.36)], .014, j, 10, 0)
    d = Vector((math.sin(rad(31)), -math.cos(rad(31)), 0)); s_ = Vector((d.y, -d.x, 0)) * -.12; pipa(d * 2.35 + s_ * 2.2 + Vector((0, 0, .70)), d * 1.09 + s_ + Vector((0, 0, .835))); st = d * 1.95 + s_ * 1.8; ror([st, st + Vector((0, 0, .69))], .018, j, 10, 0); lada(.30, .30, .02, st + Vector((0, 0, .01)), j, .004); lada(.13, .03, .05, st + Vector((0, 0, .70)), j, .004, (0, 0, 31))
    hink((-.35, -1.72, 0)); bank((1.86, -1.42, 0), -34)
    # Bord med stålskiva och några färdiga klara glas
    tr = tra('#3a2416', '#6d4a2c', 2, 'x', .6); X, Y = -1.12, -2.05; lada(.86, .56, .03, (X, Y, .80), enkel('#5c5d5f', .22, .95), .003); lada(.80, .50, .10, (X, Y, .73), tr, .004)
    for a_ in (-1, 1):
        for b_ in (-1, 1): lada(.07, .07, .70, (X + a_ * .36, Y + b_ * .21, .35), tr, .004)
    kl = glas('#d9ebe4', 1.5, skugga=.5); q = svarv(_ihalig([(.05, 0), (.062, .006), (.08, .07), (.075, .15), (.045, .21), (.042, .24), (.062, .29)], .006), kl, 96, 8); q.location = (X + .22, Y - .02, .8162)
    q = _karaff(.30, kl)[0]; q.location = (X - .06, Y + .10, .8162); q = svarv(_ihalig([(.04, 0), (.05, .006), (.095, .045), (.115, .09), (.118, .11)], .007), kl, 96, 8); q.location = (X - .22, Y - .10, .8162)
    # Hängande emaljlampa
    lx = Vector((1.75, 1.3, 2.62)); q = svarv([(.03, .16), (.05, .15), (.07, .10), (.19, .0), (.195, .002), (.075, .108), (.055, .158), (.03, .17)], enkel('#23362f', .25), 48, 0); q.location = lx; ror([lx + Vector((0, 0, .16)), lx + Vector((0, 0, 2))], .006, j, 6, 0); svarv([(0, 0), (.03, .02), (.034, .05), (.018, .10), (0, .10)], glod('#ffc070', 120), 24, 4).location = lx + Vector((0, 0, .005)); ljus('SPOT', lx, lx - Vector((0, 0, 1)), 210, '#ffbe78', .05, vinkel=120, mjuk=.6)
    ljus('AREA', (-3.0, .2, 3.1), (.2, -.8, .8), 85, '#8fb2e4', .9, 1.5, syns=False); ljus('AREA', (2.6, -4.2, 3.2), (0, -.2, 1), 26, '#9db8de', 1.6, 1.6, syns=False)
    kamera((.10, -4.55, 1.62), (-.02, 0, 1.16), 36.5, (0, -1, 1.1), 3.6)
    a = rendera('foto-ugnen'); efter(a, 'foto-ugnen', W, H, exp=1.75, vit=9, glans=.10, glans_s=16, vinj=.45, korn=.014, nyans=.75)
