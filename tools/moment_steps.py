"""Copy each activity's steps from its world page into the moment pages (inside a 'Show the steps' toggle).
Run from the site root: python3 tools/moment_steps.py"""
import re, glob

def balanced(s, start, tag='div'):
    # return end index of the element starting at s[start] (an opening <tag ...>)
    depth = 0; i = start
    pat = re.compile(r'<(/?)%s\b[^>]*>' % tag)
    for m in pat.finditer(s, start):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m.end()
    raise ValueError

def steps_html(page, aid):
    s = open(page, encoding='utf-8').read()
    i = s.index(f'id="{aid}"'); a = s.rfind('<article', 0, i); b = s.index('</article>', i)
    art = s[a:b]
    lb = art.index('<div class="l-body">')
    body = art[lb:balanced(art, lb)]
    f = body.index('<div class="facts">'); fe = balanced(body, f)
    rest = body[fe:-len('</div>')]
    # drop interactive widgets and decorative images
    for cls in ['spin', 'hunt-count', 'l-doodle', 'ingr-art', 'credit']:
        while True:
            m = re.search(r'<(div|p|output|span)\b[^>]*class="[^"]*\b%s\b[^"]*"[^>]*>' % cls, rest)
            if not m: break
            e = balanced(rest, m.start(), m.group(1)); rest = rest[:m.start()] + rest[e:]
    rest = re.sub(r'<h4 class="l-h">(?:(?!</h4>).)*</h4>\s*(?=<h4|<div class="science"|<div class="further"|$)', '', rest, flags=re.S)
    rest = re.sub(r'<details class="l-more"><summary>.*?</summary>', '', rest, flags=re.S).replace('</details><!--/l-more-->', '')
    rest = re.sub(r'<img\b[^>]*>', '', rest)
    rest = re.sub(r'<input\b[^>]*>', '', rest)
    rest = re.sub(r'\sid="[^"]*"', '', rest)
    rest = rest.replace('href="', 'href="../').replace('href="../http', 'href="http').replace('href="../#', 'href="../' + page + '#')
    return rest.strip()

for f in sorted(glob.glob('moments/*.html')):
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'\s*<details class="mp-steps">.*?</details><!--/mp-steps-->', '', s, flags=re.S)
    def rep(m):
        page, aid = m.group(1), m.group(2)
        world = page.split('-')[0].capitalize()
        inner = steps_html(page, aid)
        return (f'<details class="mp-steps"><summary>Show me how <span aria-hidden="true">+</span></summary>'
                f'<div class="mp-steps-body">{inner}</div></details><!--/mp-steps-->\n        '
                f'<a class="mp-go" href="../{page}#{aid}">See it in the {world} World <span aria-hidden="true">→</span></a>')
    s2 = re.sub(r'<a class="mp-go" href="\.\./([a-z-]+\.html)#(act-[a-z0-9-]+)">[^<]*<span aria-hidden="true">→</span></a>', rep, s)
    if s2 != s:
        open(f, 'w', encoding='utf-8').write(s2); print('updated', f)
