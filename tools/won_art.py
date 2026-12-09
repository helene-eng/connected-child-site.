"""Add an illustration to a Wondering World adventure (and its moment-page cards).
python3 tools/won_art.py <act-id> <src.png> <out-name> "<alt>" """
import sys, re, glob
import numpy as np
from PIL import Image
from scipy import ndimage
aid, src, name, alt = sys.argv[1:5]
im = Image.open(src).convert('RGBA'); a = np.array(im); rgb = a[..., :3]
SOFT = '--soft' in sys.argv
mn = rgb.min(axis=2)
mask = mn > (200 if SOFT else 238)
lab, _ = ndimage.label(mask)
edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
reg = np.isin(lab, list(edge))
if SOFT:
    al = np.clip((255 - mn.astype(float)) * 255 / 55, 0, 255).astype(np.uint8)
    a[..., 3] = np.where(reg, np.minimum(a[..., 3], al), a[..., 3])
else:
    a[reg, 3] = 0
if SOFT:
    h, w = a.shape[:2]; f = 0.07
    ry = np.clip(np.minimum(np.arange(h), h - 1 - np.arange(h)) / (h * f), 0, 1)
    rx = np.clip(np.minimum(np.arange(w), w - 1 - np.arange(w)) / (w * f), 0, 1)
    ramp = np.sqrt(np.outer(ry, rx))
    a[..., 3] = (a[..., 3] * ramp).astype(np.uint8)
out = Image.fromarray(a); out = out.crop(out.getbbox()); out.thumbnail((1000, 1000), Image.LANCZOS)
out.save(f'img/{name}.webp', quality=80); W, H = out.size
f = 'wondering-world.html'; s = open(f, encoding='utf-8').read()
m = re.search(r'<article class="lesson (l\d)( flip)? no-art" id="%s">' % aid, s)
ids = re.findall(r'<article class="lesson[^"]*" id="(act-[a-z]+)"', s)
n = ids.index(aid) + 1
flip = ' flip' if n % 2 == 0 else ''
art = f'\n        <div class="l-art"><img src="img/{name}.webp" width="{W}" height="{H}" alt="{alt}" loading="lazy" decoding="async"></div>'
s = s[:m.start()] + f'<article class="lesson {m.group(1)}{flip}" id="{aid}">' + art + s[m.end():]
open(f, 'w', encoding='utf-8').write(s)
for p in glob.glob('moments/*.html'):
    t = open(p, encoding='utf-8').read()
    def fix(mm):
        c = mm.group(0)
        if f'wondering-world.html#{aid}"' not in c or 'data-art="none"' not in c: return c
        c = c.replace(' data-art="none"', '')
        return c.replace('\n      <div>', f'\n      <img src="../img/{name}.webp" alt="{alt}" loading="lazy">\n      <div>', 1)
    t2 = re.sub(r'<article class="mp-act".*?</article>', fix, t, flags=re.S)
    if t2 != t: open(p, 'w', encoding='utf-8').write(t2); print('card ->', p)
print('done', W, H, 'flip' if flip else '')
