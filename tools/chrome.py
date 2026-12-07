"""Regenerate the shared header (nav) and footer on every page.
Run from the site root:  python3 tools/chrome.py"""
import glob, re

IG = 'https://www.instagram.com/connectedchildfieldnotes/'

def header(p, page):
    home = '' if page == 'index.html' else p + 'index.html'
    def cur(target):
        return ' aria-current="page"' if page == target else ''
    return f'''<header class="wrap top">
  <a class="mark" href="{home or '#'}"><img src="{p}img/logo.webp" width="84" height="84" alt="The Connected Child Field Notes"></a>
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="main-nav" onclick="var n=document.getElementById('main-nav'),o=n.classList.toggle('open');this.setAttribute('aria-expanded',o);this.textContent=o?'Close':'Menu'">Menu</button>
  <nav aria-label="Main" id="main-nav">
    <a href="{p}moments.html"{cur('moments.html')}>Start with your moment</a>
    <a href="{home}#worlds">The six worlds</a>
    <a href="{p}paper.html"{cur('paper.html')}>The white paper</a>
    <a href="{p}sources.html"{cur('sources.html')}>Sources</a>
    <a href="{home}#why">About</a>
    <a class="pill" href="{home}#signup">Free activity pack</a>
  </nav>
</header>'''

def footer(p, page):
    home = '' if page == 'index.html' else p + 'index.html'
    worlds = [('inner', 'Inner'), ('living', 'Living'), ('moving', 'Moving'),
              ('imagined', 'Imagined'), ('wondering', 'Wondering'), ('social', 'Social')]
    wl = '\n'.join(f'          <li><a href="{p}{k + "-world.html" if k != "wondering" else "index.html#worlds"}">The {n} World</a></li>' for k, n in worlds)
    return f'''<footer class="site-foot">
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <img src="{p}img/logo.webp" width="64" height="64" alt="">
      <p class="hand">A field journal about science, wonder, and everyday adventures that shape childhood.</p>
      <p><a href="{IG}" target="_blank" rel="noopener">Instagram · @connectedchildfieldnotes</a></p>
    </div>
    <div>
      <h4>Explore</h4>
      <ul>
        <li><a href="{p}moments.html">Start with your moment</a></li>
{wl}
      </ul>
    </div>
    <div>
      <h4>Read</h4>
      <ul>
        <li><a href="{p}paper.html">The white paper</a></li>
        <li><a href="{p}the-connected-child-white-paper.pdf" download>Download the PDF</a></li>
        <li><a href="{p}sources.html">Sources and resources</a></li>
      </ul>
    </div>
    <div>
      <h4>About</h4>
      <ul>
        <li><a href="{home}#why">Why I made this</a></li>
        <li><a href="{home}#signup">Join the Collective (free activity pack)</a></li>
        <li><a href="{p}contact.html">Contact and contributions</a></li>
        <li><a href="{p}privacy.html">Privacy</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap foot-base">© 2026 The Connected Child Field Notes. All rights reserved.</div>
</footer>'''

for f in glob.glob('*.html') + glob.glob('moments/*.html'):
    p = '../' if f.startswith('moments/') else ''
    page = f.split('/')[-1] if not f.startswith('moments/') else 'moment'
    s = open(f, encoding='utf-8').read()
    s2 = re.sub(r'<header class="wrap top">.*?</header>', lambda m: header(p, page), s, count=1, flags=re.S)
    s2 = re.sub(r'<footer[^>]*>.*?</footer>', lambda m: footer(p, page), s2, count=1, flags=re.S)
    if s2 != s:
        open(f, 'w', encoding='utf-8').write(s2)
        print('updated', f)
