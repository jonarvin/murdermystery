"""Målar om de renderade ansiktena och lägger dem i fall/art. python folk-spara.py goran-lugn portratt-leo ... [--snabb]   (kräver opencv, pillow, numpy)"""
import base64, importlib.util, io, os, sys
import cv2, numpy as np
from PIL import Image
HAR = os.path.dirname(os.path.abspath(__file__)); UT = os.path.normpath(HAR + '/..'); IN = os.environ.get('FOLKUT', '/tmp/folkut')
s_ = importlib.util.spec_from_file_location('mala', HAR + '/folk-mala.py'); mala = importlib.util.module_from_spec(s_); s_.loader.exec_module(mala)
def mjuk(h, w, cx, cy, rx, ry): yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); return np.clip(1.6 - np.hypot((xx - cx) / rx, (yy - cy) / ry) * 1.1, 0, 1)
LAGA = {'portratt-sixten': (72, 444, 131, 474, 18)}  # skjortan täcker inte axeln helt: hämta tyg strax nedanför (x0, y0, x1, y1, steg)
def laga(I, x0, y0, x1, y1, d):
    r = I[y0:y1, x0:x1].astype(int); hud = ((r[..., 0] > 105) & (r[..., 1] > 58) & (r[..., 0] > r[..., 1] * 1.22)).astype(np.uint8); hud = cv2.morphologyEx(hud, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); k = cv2.GaussianBlur(cv2.dilate(hud, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), .8)[..., None]
    I = I.copy(); I[y0:y1, x0:x1] = (r * (1 - k) + I[y0 + d:y1 + d, x0:x1] * k).astype(np.uint8); return I
def en(a, snabb):
    p = a.startswith('portratt-'); W, H = (600, 750) if p else (900, 1100); namn = a if p else 'min-' + a
    im = Image.open(f'{IN}/{namn}{"-s" if snabb else ""}.png').convert('RGB').resize((W, H), Image.LANCZOS); I = np.array(im)
    if namn in LAGA: I = laga(I, *LAGA[namn])
    # ansiktet får fina drag, kläder och vägg breda. Samma mask för alla miner så att bakgrunden står still.
    D = mjuk(H, W, 300, 330, 190, 240) if p else np.maximum(mjuk(H, W, 450, 545, 215, 235), .55 * mjuk(H, W, 450, 1000, 330, 160))
    g = mala.mala(I, D, **(dict(radier=(12, 7, 4, 2.3, 1.3)) if p else {})).astype(np.float32)
    # lite av originalet tillbaka just i ansiktet så att blicken håller i liten storlek
    e = (D ** 1.5 * .22)[..., None]; g = g * (1 - e) + I * e
    # lugna väggen (billigare fil, stillare byte)
    b = np.clip(1 - D * 1.6, 0, 1)[..., None] * .35; g = g * (1 - b) + cv2.GaussianBlur(g, (0, 0), 1.3) * b
    L = g.mean(-1, keepdims=True); g = L + (g - L) * 1.06; g = 255 * np.clip(g / 255, 0, 1) ** .92
    im = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)); im.save(f'{IN}/{namn}-malad.png')
    if snabb: return
    b = io.BytesIO(); im.save(b, 'WEBP', quality=88, method=6); ut = f'<!-- size: {W}x{H} -->\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="display:block"><image width="{W}" height="{H}" href="data:image/webp;base64,{base64.b64encode(b.getvalue()).decode()}"/></svg>\n'
    open(f'{UT}/{namn}.html', 'w').write(ut); j = io.BytesIO(); im.save(j, 'JPEG', quality=80); print(namn, len(ut) // 1024, 'kB html', len(j.getvalue()) // 1024, 'kB jpg', flush=True)
if __name__ == '__main__':
    for a in [a for a in sys.argv[1:] if not a.startswith('--')]: en(a, '--snabb' in sys.argv)
