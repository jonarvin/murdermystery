"""Trycker affischerna och ramar in fotot. python folk-tryck.py a79 a88 foto   (kräver opencv, pillow, numpy och node)"""
import base64, os, subprocess, sys, io, importlib.util
import cv2, numpy as np
from PIL import Image, ImageFilter
HAR = os.path.dirname(os.path.abspath(__file__)); ROT = os.path.normpath(HAR + '/../../..'); IN = os.environ.get('FOLKUT', '/tmp/folkut'); TMP = os.environ.get('SCENTMP', '/tmp/scener'); UT = ROT + '/fall/site/plats/bild'
s_ = importlib.util.spec_from_file_location('mala', HAR + '/folk-mala.py'); mala = importlib.util.module_from_spec(s_); s_.loader.exec_module(mala)
FO = {'pf7': ('playfair-display', 700), 'pf9': ('playfair-display', 900), 'os6': ('oswald', 600), 'os4': ('oswald', 400), 'cv': ('caveat', 700), 'ss': ('source-serif-4', 600), 'ph': ('patrick-hand', 400)}
def snitt():
    u = ''
    for n, (f, w) in FO.items():
        p = f'{ROT}/node_modules/@fontsource/{f}/files/{f}-latin-{w}-normal.woff2'
        if os.path.exists(p): u += f"@font-face{{font-family:{n};src:url(data:font/woff2;base64,{base64.b64encode(open(p, 'rb').read()).decode()})}}"
    return u
def uri(im): b = io.BytesIO(); im.save(b, 'PNG'); return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
def svg(kropp, w, h, namn):
    p = f'{TMP}/{namn}.html'; open(p, 'w').write(f'<meta charset=utf-8><style>{snitt()}body{{margin:0;background:transparent}}</style><svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{kropp}</svg>')
    subprocess.run(['node', ROT + '/motor/skarmbild.mjs', p, f'{TMP}/{namn}.png', str(w), str(h)], check=True, cwd=ROT); return Image.open(f'{TMP}/{namn}.png').convert('RGB')
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32)
def farger(im, pal, raster=5.0, styrka=.55, rod=.50):
    """Få tryckfärger med raster i övergångarna. im RGBA, ger RGBA"""
    a = np.array(im); rgb = cv2.bilateralFilter(a[..., :3], 9, 38, 7); P = np.array([hx(p) for p in pal]); lab = lambda x: cv2.cvtColor(x.astype(np.uint8).reshape(-1, 1, 3), cv2.COLOR_RGB2LAB).astype(np.float32).reshape(-1, 3)
    h, w = rgb.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); c, s = .707, .707; r = (np.cos((xx * c + yy * s) * 2 * np.pi / raster) + np.cos((xx * s - yy * c) * 2 * np.pi / raster)) / 2
    L = lab(rgb).reshape(h, w, 3); L[..., 0] += r * 26 * styrka; Q = lab(P[None]); d = ((L[:, :, None] - Q[None, None]) ** 2 * [1.0, 1.15, 1.15]).sum(-1); ut = P[d.argmin(-1)]; f3 = rgb.astype(np.float32); mx = f3.max(-1); mi = f3.min(-1); ro = ((mx - mi) / np.maximum(mx, 1) > rod) & (f3[..., 0] > 135) & (f3[..., 1] < f3[..., 2] * 1.6); ut[ro] = hx('#b3261e'); return Image.fromarray(np.dstack([ut.astype(np.uint8), np.where(a[..., 3] > 120, 255, 0).astype(np.uint8)]))
def slitage(im, veck_x=(.5,), veck_y=(.333, .667), fro=3, gul=.10, kant=1.0, rep=26):
    a = np.array(im).astype(np.float32); h, w = a.shape[:2]; r = np.random.default_rng(fro); br = lambda s, f=1: (lambda z: (z - z.mean()) / z.std())(cv2.resize(cv2.GaussianBlur(r.normal(size=(h // f + 1, w // f + 1)).astype(np.float32), (0, 0), s), (w, h), interpolation=cv2.INTER_CUBIC))
    pap = np.array([236, 226, 201], np.float32); fin, mel, grov = br(.7), br(2.2), br(18, 4)
    a = a * (1 + .022 * fin[..., None] + .02 * mel[..., None]); a = a * .93 + pap * .07 # matt tryck på papper
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); nott = np.zeros((h, w), np.float32); sk = np.zeros((h, w), np.float32)
    for lod, l in ((True, veck_x), (False, veck_y)):
        for v in l:
            n, m = (h, w) if lod else (w, h); u = cv2.GaussianBlur(r.normal(size=(1, n)).astype(np.float32), (0, 0), 60)[0]; u = u / u.std() * 1.6 + v * m; d = (xx - u[:, None]) if lod else (yy - u[None])
            nott = np.maximum(nott, np.exp(-(d / 1.5) ** 2) * (.9 + .5 * mel) + np.exp(-(d / 7) ** 2) * (mel > 1.15) * .8); sk += np.where(d > 0, -1, 1) * np.exp(-np.abs(d) / 60) * 11 + np.exp(-(d / 3) ** 2) * -10
    ka = np.minimum.reduce([xx, yy, w - 1 - xx, h - 1 - yy]); ho = np.minimum.reduce([np.hypot(xx, yy), np.hypot(w - xx, yy), np.hypot(xx, h - yy), np.hypot(w - xx, h - yy)])
    nott = np.maximum(nott, np.exp(-ka / (9 * kant)) * (mel + grov * .8 > .3) + np.exp(-ho / (42 * kant)) * (.75 + .4 * mel)); nott = np.maximum(nott, (br(1.1) > 3.0) * .8)
    for _ in range(rep): x, y, an, L = r.random() * w, r.random() * h, r.random() * 3.14, r.uniform(20, 160); t = np.zeros((h, w), np.uint8); cv2.line(t, (int(x), int(y)), (int(x + np.cos(an) * L), int(y + np.sin(an) * L)), 255, 1, cv2.LINE_AA); nott = np.maximum(nott, t / 255 * r.uniform(.2, .6))
    k = np.clip(nott, 0, 1)[..., None]; a = a * (1 - k) + pap * k; a += sk[..., None] + (grov * 3.5)[..., None]; g = np.array([246, 226, 178], np.float32) / 255; m = gul * (1 + 1.4 * np.exp(-ka / 90))[..., None]; a = a * (1 - m + m * g * .9); return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def spara(im, namn, w, h, q=80, mapp=UT):
    im = im.resize((w, h), Image.LANCZOS); p = f'{mapp}/{namn}.webp'
    while True:
        im.save(p, quality=q, method=6)
        if os.path.getsize(p) < 118000: break
        q -= 4
    print(p, os.path.getsize(p) // 1024, 'kB q', q)

def a79():
    f = Image.open(IN + '/a79.png').convert('RGBA'); f = f.resize((int(f.width * 1.62), int(f.height * 1.62)), Image.LANCZOS); f = farger(f, ['#17110f', '#3d2a26', '#b3261e', '#d9a22b', '#a9623f', '#dfa677', '#f2dcb6', '#f7efda', '#2c4a63'], 7.5, .5); f.save(TMP + '/fig79.png')
    W, H = 1800, 2400; cx, cy = 1010, 1010; st = ''.join(f'<path d="M{cx} {cy}L{cx + 3200 * np.cos(a)} {cy + 3200 * np.sin(a)}L{cx + 3200 * np.cos(a + .0982)} {cy + 3200 * np.sin(a + .0982)}Z"/>' for a in np.arange(0, 6.28, .19635))
    k = f'''<rect width="{W}" height="{H}" fill="#efe3c4"/><g><clipPath id="r"><rect x="70" y="70" width="1660" height="2260"/></clipPath><g clip-path="url(#r)"><rect width="{W}" height="{H}" fill="#c9502a"/><g fill="#a8331f">{st}</g><circle cx="{cx}" cy="{cy}" r="560" fill="#dba63a"/><circle cx="{cx}" cy="{cy}" r="500" fill="none" stroke="#c9502a" stroke-width="14"/>
    <image href="{uri(f)}" x="20" y="480"/><rect y="2010" width="{W}" height="400" fill="#17110f"/></g></g>
    <path id="b" d="M130 545Q900 425 1670 545" fill="none"/><g font-family="pf9,pf7" font-size="330" text-anchor="middle" textLength="1540"><text fill="#17110f" transform="translate(10 14)"><textPath href="#b" startOffset="50%" textLength="1500" lengthAdjust="spacingAndGlyphs">MIRANDO</textPath></text><text fill="#f6ecd2" stroke="#17110f" stroke-width="5"><textPath href="#b" startOffset="50%" textLength="1500" lengthAdjust="spacingAndGlyphs">MIRANDO</textPath></text></g>
    <text x="900" y="175" font-family="os6" font-size="60" letter-spacing="20" text-anchor="middle" fill="#f6ecd2">LILLA FENIX PRESENTERAR</text>
    <text x="900" y="2150" font-family="pf9,pf7" font-size="112" letter-spacing="4" text-anchor="middle" fill="#dba63a">Kortkonst, duvor och eld</text><text x="900" y="2258" font-family="os4" font-size="60" letter-spacing="13" text-anchor="middle" fill="#f6ecd2">VARIETÉ · HAMNGATAN 8 · SKEPPSVIK · 1979</text>
    <rect x="70" y="70" width="1660" height="2260" fill="none" stroke="#17110f" stroke-width="10"/>'''
    im = svg(k, W, H, 'affisch79'); a = np.array(im); a[..., 0] = np.roll(a[..., 0], 2, 1); a[..., 2] = np.roll(a[..., 2], -1, 0); im = Image.fromarray(a).resize((900, 1200), Image.LANCZOS); spara(slitage(im, (), fro=5, gul=.12), 'affisch-79', 900, 1200, 80)
def a88(snabb=False):
    F = lambda n: np.array(Image.open(f'{IN}/{n}{"-s" if snabb else ""}.png').convert('RGB').resize((1800, 1800), Image.LANCZOS)).astype(np.float32)
    med, tom = F('a88'), F('a88tom'); im = med * .52 + tom * .48; d = np.abs(med - tom).max(-1); d = cv2.GaussianBlur(np.clip(d / 40, 0, 1), (0, 0), 3); kant = np.clip(cv2.GaussianBlur(d, (0, 0), 26) - d * .7, 0, 1)[..., None]; im = im + kant * np.array([70, 130, 230]) * .55
    im = 255 * np.clip(im / 255, 0, 1) ** .72; m = mala.mala(np.clip(im, 0, 255).astype(np.uint8), np.ones((1800, 1800)) * .8, radier=(26, 14, 8, 5, 3), relief=.15, duk=.1, behall=.5).astype(np.float32)
    L = m.mean(-1, keepdims=True); m = np.clip(L + (m - L) * 1.18, 0, 255); rr = np.random.default_rng(1); m += rr.normal(0, 7, m.shape[:2])[..., None]; bild = Image.fromarray(np.clip(m, 0, 255).astype(np.uint8)); W, H = 1800, 2400
    stj = ''.join(f'<path d="M{x} {y - r}Q{x} {y} {x + r} {y}Q{x} {y} {x} {y + r}Q{x} {y} {x - r} {y}Q{x} {y} {x} {y - r}Z"/>' for x, y, r in [(1290, 760, 60), (1480, 980, 34), (1210, 860, 22), (640, 900, 30), (1580, 760, 24), (420, 760, 20)])
    k = f"""<defs><linearGradient id="u" x2="0" y2="1"><stop offset="0" stop-color="#0b0a24"/><stop offset=".55" stop-color="#0b0a24" stop-opacity=".92"/><stop offset="1" stop-color="#0b0a24" stop-opacity="0"/></linearGradient><linearGradient id="n" x2="0" y2="1"><stop offset="0" stop-color="#0b0a24" stop-opacity="0"/><stop offset=".42" stop-color="#0b0a24" stop-opacity=".97"/><stop offset="1" stop-color="#0b0a24"/></linearGradient><linearGradient id="t" x2="0" y2="1"><stop offset="0" stop-color="#ffe9b8"/><stop offset=".5" stop-color="#ff8fb4"/><stop offset="1" stop-color="#e23a8e"/></linearGradient><filter id="gl" x="-.2" y="-.5" width="1.4" height="2"><feGaussianBlur stdDeviation="16"/></filter></defs>
    <rect width="{W}" height="{H}" fill="#0b0a24"/><image href="{uri(bild)}" x="0" y="430" width="1800" height="1800"/><rect y="380" width="{W}" height="620" fill="url(#u)"/><rect y="1690" width="{W}" height="720" fill="url(#n)"/><g fill="#fff3d6">{stj}</g>
    <text x="900" y="190" text-anchor="middle" font-family="os4" font-size="64" letter-spacing="16" fill="#cfd6ff">MIRANDO PRESENTERAR</text>
    <g font-family="os6" text-anchor="middle"><g fill="#e23a8e" opacity=".75" filter="url(#gl)"><text x="900" y="420" font-size="215" textLength="1420">DEN OSYNLIGE</text><text x="900" y="675" font-size="255" textLength="1420">PIANISTEN</text></g><g fill="url(#t)"><text x="900" y="420" font-size="215" textLength="1420">DEN OSYNLIGE</text><text x="900" y="675" font-size="255" textLength="1420">PIANISTEN</text></g></g>
    <text x="900" y="1990" text-anchor="middle" font-family="pf7" font-size="86" fill="#fff3d6"><tspan>”Han spelar – och är borta –</tspan><tspan x="900" dy="104">och spelar än!”</tspan></text>
    <text x="900" y="2215" text-anchor="middle" font-family="os6" font-size="66" letter-spacing="8" fill="#ff8fb4">VID PIANOT: GÖRAN PALM</text><text x="900" y="2300" text-anchor="middle" font-family="os4" font-size="50" letter-spacing="12" fill="#cfd6ff">LILLA FENIX · SKEPPSVIK · 1988</text>
    <rect x="22" y="22" width="1756" height="2356" fill="none" stroke="#efe6d2" stroke-width="44"/>"""
    im = svg(k, W, H, 'affisch88').resize((900, 1200), Image.LANCZOS); im = slitage(im, (), (.5,), fro=11, gul=.05, kant=.6, rep=7); spara(im, 'affisch-88', 900, 1200, 80, TMP if snabb else UT)
def foto():
    import json
    im = np.array(Image.open(IN + '/foto.png').convert('RGB')); h, w = im.shape[:2]; k = 1.93; im = np.array(Image.fromarray(im).resize((int(w * k), int(h * k)), Image.LANCZOS)); H, W = im.shape[:2]
    m = mala.mala(im, np.ones((H, W)) * .9, radier=(16, 9, 5, 3, 1.7), behall=.55, duk=.2, relief=.2).astype(np.float32)
    # kritan
    T = svg('<rect width="1830" height="585" fill="#000"/><text x="915" y="415" text-anchor="middle" font-family="cv" font-size="385" fill="#fff" stroke="#fff" stroke-width="7" textLength="1590" lengthAdjust="spacingAndGlyphs">3 8 14 19 22 27 35</text>', 1830, 585, 'krita'); t = np.array(T)[..., 0].astype(np.float32) / 255; r = np.random.default_rng(2); br = cv2.GaussianBlur(r.normal(size=t.shape).astype(np.float32), (0, 0), 2.2); br = br / br.std(); t *= np.clip(.97 + .12 * br, .6, 1); t = np.maximum(t, .10 * np.clip(cv2.GaussianBlur(r.normal(size=t.shape).astype(np.float32), (0, 0), 26, sigmaY=9) * 30, 0, 1))
    p = np.array(json.load(open(IN + '/foto-tavla.json')), np.float32) * [W, H]; M = cv2.getPerspectiveTransform(np.array([[0, 585], [1830, 585], [1830, 0], [0, 0]], np.float32), p.astype(np.float32)); q = cv2.warpPerspective(t, M, (W, H), flags=cv2.INTER_AREA)[..., None]; m = m * (1 - q) + np.array([240, 238, 228]) * q
    # utskrivet foto: lite svalare skuggor, varm mitt, korn
    m = m * [1.02, .99, .95] + 4; m += r.normal(0, 2.2, m.shape); F = Image.fromarray(np.clip(m, 0, 255).astype(np.uint8)).resize((980, 714), Image.LANCZOS)
    tra = '#3a2317'; k = f"""<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".20"/><stop offset=".22" stop-color="#fff" stop-opacity=".05"/><stop offset=".23" stop-color="#fff" stop-opacity="0"/><stop offset=".62" stop-color="#fff" stop-opacity="0"/><stop offset=".63" stop-color="#fff" stop-opacity=".07"/><stop offset=".74" stop-color="#fff" stop-opacity=".02"/><stop offset=".75" stop-color="#fff" stop-opacity="0"/></linearGradient>
    <filter id="v" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".006 .22" numOctaves="4" seed="5"/><feColorMatrix values="0 0 0 0 .10  0 0 0 0 .05  0 0 0 0 .02  1.5 0 0 0 -.45"/></filter><filter id="h" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".22 .006" numOctaves="4" seed="8"/><feColorMatrix values="0 0 0 0 .10  0 0 0 0 .05  0 0 0 0 .02  1.5 0 0 0 -.45"/></filter><filter id="s"><feGaussianBlur stdDeviation="5"/></filter></defs>
    <path d="M0 0H1200L1154 46H46Z" fill="#5b3822"/><path d="M0 900H1200L1154 854H46Z" fill="#2c1a10"/><path d="M0 0V900L46 854V46Z" fill="#4a2d1b"/><path d="M1200 0V900L1154 854V46Z" fill="#331e12"/><g opacity=".8"><rect width="1200" height="46" filter="url(#v)"/><rect y="854" width="1200" height="46" filter="url(#v)"/><rect y="46" width="46" height="808" filter="url(#h)"/><rect x="1154" y="46" width="46" height="808" filter="url(#h)"/></g>
    <path d="M0 0L46 46M1200 0L1154 46M0 900L46 854M1200 900L1154 854" stroke="#120a06" stroke-width="2"/><rect x="42" y="42" width="1116" height="816" fill="none" stroke="#b08a3e" stroke-width="7"/><rect x="38.500" y="38.500" width="1123" height="823" fill="none" stroke="#1d110a" stroke-width="1.500"/>
    <rect x="46" y="46" width="1108" height="808" fill="#e9e1cd"/><path d="M46 46H1154V64H46Z" fill="#000" opacity=".28" filter="url(#s)"/><path d="M46 46V854H62V46Z" fill="#000" opacity=".22" filter="url(#s)"/><rect x="105" y="77" width="990" height="724" fill="#fbf7ea"/><path d="M105 77H1095V82H110V801H105Z" fill="#a99f87"/><image href="{uri(F)}" x="110" y="82" width="980" height="714"/>
    <text x="600" y="843" text-anchor="middle" font-family="ph" font-size="42" fill="#3a342b">Folke 61 år</text><rect x="46" y="46" width="1108" height="808" fill="url(#g)"/><rect width="1200" height="900" fill="none" stroke="#0c0705" stroke-width="3"/>"""
    spara(svg(k, 1200, 900, 'fotoram'), 'fotot', 1200, 900, 82)
if __name__ == '__main__':
    os.makedirs(UT, exist_ok=True)
    for a in sys.argv[1:]: globals()[a]()
