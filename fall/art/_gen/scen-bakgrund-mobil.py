from hyttan import *
W, H = 900, 1600
def kor():
    ny(W, H, 240, 8, clamp=10); varld('#04060a', 1); golv_hytta(); tegelvagg(3.0); ugn(24, sken=60); j = jarn()
    w = rad(-90 - 33); d = Vector((math.cos(w), math.sin(w), 0)); s = Vector((-d.y, d.x, 0)); P = d * R0 + Vector((0, 0, 1.02))
    for i in range(3): a = d * 1.30 + s * (.62 + i * .09); pipa(a + Vector((0, 0, .02)), d * 1.12 + s * (.52 + i * .075) + Vector((0, 0, 1.66 - .04 * i)))
    ljus('AREA', tuple(d * 2.6 + s * -2.4 + Vector((0, 0, 3.4))), tuple(P + Vector((0, 0, .5))), 60, '#86a8dc', 1.0, 1.4, syns=False)
    kamera(d * 3.35 + s * -.28 + Vector((0, 0, 1.50)), P + Vector((0, 0, .335)) + s * .02, 50, P, 2.8, stil='HORIZONTAL')
    a = rendera('bakgrund-mobil'); efter(a, 'bakgrund-mobil', W, H, exp=2.1, vit=9, glans=.11, glans_s=18, vinj=.5, korn=.012, nyans=.75)
