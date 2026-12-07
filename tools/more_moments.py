"""Rebuild the 'More moments' list on every moment page from all moment pages' H1s (order: moments.html order, new ones last)."""
import re, glob, html
pages = sorted(glob.glob('moments/*.html'))
idx = open('moments.html', encoding='utf-8').read()
order = re.findall(r'href="moments/([a-z0-9-]+\.html)"', idx)
names = [p.split('/')[1] for p in pages]
names.sort(key=lambda n: order.index(n) if n in order else 999)
h1 = {n: re.search(r'<h1>(.*?)</h1>', open('moments/' + n, encoding='utf-8').read(), re.S).group(1) for n in names}
for n in names:
    f = 'moments/' + n; s = open(f, encoding='utf-8').read()
    lis = ''.join(f'<li><a href="{m}">{h1[m]}</a></li>' for m in names if m != n)
    s = re.sub(r'(<section class="mp-sec mp-more">\s*<h2>More moments</h2>\s*<ul>).*?(</ul>)', lambda x: x.group(1) + lis + x.group(2), s, flags=re.S)
    open(f, 'w', encoding='utf-8').write(s)
print(len(names), 'pages')
