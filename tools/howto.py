"""Add HowTo structured data for each activity on moment pages. Run after moment_steps.py."""
import re, glob, json, html
def txt(x): return html.unescape(re.sub(r'<[^>]+>', ' ', x)).replace('  ', ' ').strip()
for f in glob.glob('moments/*.html'):
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'\n<script type="application/ld\+json" id="howto">.*?</script>', '', s, flags=re.S)
    items = []
    for art in re.findall(r'<article class="mp-act".*?</article>', s, re.S):
        name = txt(re.search(r'<h3>(.*?)</h3>', art).group(1))
        tag = re.search(r'<p class="mp-tag">(.*?)</p>', art)
        steps = [{"@type": "HowToStep", "name": txt(b), "text": txt(t)}
                 for b, t in re.findall(r'<li><b>(.*?)</b>(.*?)</li>', art, re.S)]
        if not steps: continue
        items.append({"@context": "https://schema.org", "@type": "HowTo", "name": name,
                      "description": txt(tag.group(1)) if tag else name, "step": steps})
    if items:
        block = '\n<script type="application/ld+json" id="howto">' + json.dumps(items, ensure_ascii=False) + '</script>'
        s = s.replace('</head>', block + '\n</head>', 1)
        open(f, 'w', encoding='utf-8').write(s); print(f, len(items))
