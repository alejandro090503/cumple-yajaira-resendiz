# Confeti premium: foil metálico lila, foil plata y lentejuela holográfica.
import numpy as np, random
from PIL import Image, ImageDraw, ImageFilter
random.seed(7)
def foil(w, h, c0, c1, c2, path):
    y, x = np.mgrid[0:h, 0:w].astype(float)
    t = (x / w * .55 + y / h * .45)
    band = .5 + .5 * np.sin(t * 9.0 + np.sin(y / h * 7) * 1.2)       # arrugas del foil
    hi = np.exp(-((t - .42) ** 2) / .004)                               # filo de luz
    c0, c1, c2 = [np.array(c, float) for c in (c0, c1, c2)]
    col = c0[None, None] * (1 - band[..., None]) + c1[None, None] * band[..., None]
    col = col * (1 - hi[..., None] * .85) + c2[None, None] * hi[..., None] * .85
    img = Image.fromarray(col.clip(0, 255).astype('uint8')).convert('RGBA')
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([1, 1, w - 2, h - 2], 5, fill=255)
    img.putalpha(m)
    # leve curvatura (cinta doblada)
    img = img.transform((w, h), Image.QUAD, (0, 0, int(w * .12), h, w, h, int(w * .88), 0), Image.BICUBIC)
    save(img, path)
def lentejuela(d, path):
    y, x = np.mgrid[0:d, 0:d].astype(float); cx = cy = d / 2
    r = np.hypot(x - cx, y - cy) / (d / 2); ang = np.arctan2(y - cy, x - cx)
    hue = (np.stack([np.sin(ang * 2 + 0), np.sin(ang * 2 + 2.1), np.sin(ang * 2 + 4.2)], -1) * .5 + .5)
    base = np.array([183, 148, 246.]); col = base * .55 + hue * np.array([255, 235, 255.]) * .45
    col = col * (1 - .25 * r[..., None]) + 255 * np.exp(-((x - cx * .7) ** 2 + (y - cy * .65) ** 2) / (d * 1.6))[..., None] * .8
    a = ((r < .96) & (np.hypot(x - cx, y - cy) > d * .09)) * 255.0
    img = Image.fromarray(np.dstack([col.clip(0, 255), a]).astype('uint8'), 'RGBA')
    save(img, path)
def save(img, path):
    img.save('assets/%s.webp' % path, 'WEBP', quality=90)
    b = Image.new('RGBA', (img.width + 40, img.height + 40), (0, 0, 0, 0)); b.paste(img, (20, 20), img)
    b.filter(ImageFilter.GaussianBlur(7)).save('assets/%s-blur.webp' % path, 'WEBP', quality=85)
foil(96, 200, (91, 63, 196), (198, 176, 255), (255, 255, 255), 'part-conf-a')
foil(96, 200, (122, 124, 140), (232, 233, 240), (255, 255, 255), 'part-conf-b')
lentejuela(150, 'part-conf-c')
print('ok')
