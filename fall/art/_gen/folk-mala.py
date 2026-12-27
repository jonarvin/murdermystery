"""Målar om en bild med penseldrag som följer formerna. Kräver opencv-python-headless, numpy.
mala(rgb uint8, detalj=mask 0..1 där dragen ska vara fina) -> rgb uint8"""
import cv2, numpy as np

def riktning(g, s=3.0):
    gx = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3)
    a, b, c = (cv2.GaussianBlur(x, (0, 0), s) for x in (gx * gx, gx * gy, gy * gy)); t = .5 * np.arctan2(2 * b, a - c) + np.pi / 2
    l = np.sqrt((a - c) ** 2 + 4 * b * b); return t, np.where(a + c > 1e-9, l / (a + c + 1e-6), 0), np.sqrt(a + c)

def mala(im, detalj=None, radier=(16, 9, 5, 2.8, 1.5), tr=(0, 9, 8, 7, 6), fro=1, duk=.45, relief=.4, behall=.35, jitter=3.2, langd=(3, 8)):
    h, w = im.shape[:2]; I = im.astype(np.float32); r = np.random.default_rng(fro); g = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    th, an, mag = riktning(g, 3.5); th2, _, _ = riktning(g, 14); svag = np.clip(1 - mag / .05, 0, 1) * np.clip(1.2 - an, 0, 1); C = np.full_like(I, 0); C[:] = cv2.GaussianBlur(I, (0, 0), 30); Hj = np.zeros((h, w), np.float32); D = np.ones((h, w), np.float32) if detalj is None else detalj.astype(np.float32)
    lab = lambda x: cv2.cvtColor(np.clip(x, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
    for li, (R, T) in enumerate(zip(radier, tr)):
        ref = cv2.GaussianBlur(I, (0, 0), max(.45, R * .42)); fel = np.linalg.norm((lab(C) - lab(ref)) * [1, 1.2, 1.2], axis=2).astype(np.float32); fel = cv2.boxFilter(fel, -1, (int(R * 1.5) | 1,) * 2); st = max(1.6, R * (.8 if li else .55))
        ys, xs = np.mgrid[st / 2:h:st, st / 2:w:st]; p = np.stack([xs.ravel(), ys.ravel()], 1) + r.uniform(-st * .5, st * .5, (xs.size, 2)); xi = np.clip(p[:, 0].astype(int), 0, w - 1); yi = np.clip(p[:, 1].astype(int), 0, h - 1)
        gr = T * (1 + 1.6 * (1 - D[yi, xi])) if li else np.full(len(p), -1); k = fel[yi, xi] > gr
        if R < 4: k &= D[yi, xi] > (.15 if R > 2 else .45)
        # slumpen är knuten till platsen, så att orörda delar av två bilder får exakt samma drag
        sl = r.random((len(p), 6)); nr = r.normal(size=(len(p), 7)); va = r.normal(0, .12, (len(p), 7)); hs = r.uniform(.2, 1, (len(p), 5)); o_ = np.flatnonzero(k); o_ = o_[np.argsort(sl[o_, 0])]; p = p[o_]; sl, nr, va, hs = sl[o_], nr[o_], va[o_], hs[o_]
        # banor: följ riktningsfältet åt båda håll
        n = 7; steg = R * (langd[0] + (langd[1] - langd[0]) * sl[:, 1]) / n * (1 if R > 3 else 1.5); bana = np.zeros((len(p), n, 2), np.float32); x = p.copy(); d0 = None; f0 = ref[np.clip(p[:, 1].astype(int), 0, h - 1), np.clip(p[:, 0].astype(int), 0, w - 1)]; stopp = np.zeros(len(p), bool)
        for i in range(n):
            bana[:, i] = x; xi = np.clip(x[:, 0].astype(int), 0, w - 1); yi = np.clip(x[:, 1].astype(int), 0, h - 1); s = svag[yi, xi]; a = np.where(s > .5, th2[yi, xi], th[yi, xi]) + va[:, i]; d = np.stack([np.cos(a), np.sin(a)], 1)
            if d0 is not None: d *= np.where((d * d0).sum(1, keepdims=True) < 0, -1, 1); d = d * .65 + d0 * .35
            stopp |= np.abs(ref[yi, xi] - f0).sum(1) > (26 + 2.0 * R); d0 = d; x = x + d * np.where(stopp, 0, steg)[:, None]
        lju = .35 + .9 * f0.mean(1, keepdims=True) / 255; kol = f0 + (nr[:, :1] * jitter * (.6 + R / 14) + nr[:, 1:4] * jitter * .35) * lju; hj = .3 + .7 * sl[:, 2]; q = (bana * 8).astype(np.int32); tj = max(1, int(round(R * 1.55)))
        for j in range(len(p)):
            c = tuple(float(z) for z in kol[j]); cv2.polylines(C, [q[j]], False, c, tj, cv2.LINE_AA if False else cv2.LINE_8, 3)
        lager = np.zeros((h, w), np.float32); ton = np.zeros((h, w), np.float32); mk = np.zeros((h, w), np.uint8)
        if R >= 3:  # borststrån: tunna linjer med egen höjd och ton
            nb = 5 if R > 8 else 3
            for j in range(len(p)):
                b = bana[j]; v = b[-1] - b[0]; L = np.hypot(*v) + 1e-6; nn = np.array([-v[1], v[0]]) / L
                for bi, o in enumerate(np.linspace(-.8, .8, nb)): cv2.polylines(lager, [((b + nn * o * R * .75) * 8).astype(np.int32)], False, float(hj[j] * hs[j, bi]), max(1, int(R * .22)), cv2.LINE_8, 3)
            Hj = np.where(lager > 0, lager * min(1, R / 10) + Hj * .3, Hj)
        C = cv2.bilateralFilter(C, 5, 18, 2) if R < 4 else cv2.GaussianBlur(C, (0, 0), 1.1)
    kv = cv2.edgePreservingFilter(im, flags=1, sigma_s=9, sigma_r=.22).astype(np.float32); b = behall * (.4 + .6 * D[..., None]); C = C * (1 - b) + kv * b
    Hj = cv2.GaussianBlur(Hj, (0, 0), .8); lj = cv2.Sobel(Hj, cv2.CV_32F, 1, 0, ksize=3) * .7 + cv2.Sobel(Hj, cv2.CV_32F, 0, 1, ksize=3); L = cv2.cvtColor(C.clip(0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    vav = (np.sin(np.arange(w) * 2 * np.pi / 3.3)[None] * np.sin(np.arange(h) * 2 * np.pi / 3.3)[:, None]).astype(np.float32) * .6 + cv2.GaussianBlur(r.normal(size=(h, w)).astype(np.float32), (0, 0), .9)
    m = relief * 9 * lj * (.25 + L) * (1 - .55 * D) + duk * 2.2 * vav; return np.clip(C + m[..., None], 0, 255).astype(np.uint8)
