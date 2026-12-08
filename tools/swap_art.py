"""Usage: python3 tools/swap_art.py <page.html> <act-id> <upload.png> <new-name> "<alt>"
Replaces an activity's illustration(s) on its world page and on moment-page cards."""
import sys, re, glob
from PIL import Image
import numpy as np
page, aid, src, name, alt = sys.argv[1:6]
im = Image.open(src).convert('RGBA'); a = np.asarray(im).astype(np.float32)
mn = a[..., :3].min(axis=2); al = np.minimum(a[..., 3], np.clip((255 - mn) / (255 - 234), 0, 1) * 255)
out = Image.fromarray(np.dstack([a[..., :3].astype(np.uint8), al.astype(np.uint8)]), 'RGBA')
out = out.crop(out.getbbox()); out.thumbnail((900, 900), Image.LANCZOS)
out.save(f'img/{name}.webp', quality=84, method=6); W, H = out.size
s = open(page, encoding='utf-8').read()
m = re.search(r'(<article class="lesson[^"]*" id="%s">\s*<div class="l-art[^"]*">)(.*?)(</div>)(?=\s*<div class="l-body">)' % aid, s, re.S)
old_imgs = re.findall(r'src="img/([\w-]+)\.webp', m.group(2))
keep = re.findall(r'<p class="hand-note">.*?</p>', m.group(2), re.S)
new = f'<img src="img/{name}.webp" width="{W}" height="{H}" alt="{alt}" style="width:min(400px,100%)" loading="lazy" decoding="async">' + ''.join(keep)
s = s.replace(m.group(0), m.group(1) + new + m.group(3)); open(page, 'w', encoding='utf-8').write(s)
for f in glob.glob('moments/*.html'):
    t = open(f, encoding='utf-8').read()
    def rep(x):
        art = x.group(0)
        if f'{page}#{aid}"' not in art: return art
        return re.sub(r'<img src="\.\./img/[\w-]+\.webp"[^>]*>', f'<img src="../img/{name}.webp" alt="{alt}" loading="lazy">', art, count=1)
    t2 = re.sub(r'<article class="mp-act".*?</article>', rep, t, flags=re.S)
    if t2 != t: open(f, 'w', encoding='utf-8').write(t2); print('updated', f)
print('replaced', old_imgs, '->', name, W, H)
