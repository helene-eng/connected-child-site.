"""Age ranges per activity (world-page anchor id) and moment filter tags.
Run from site root: python3 tools/ages.py  (idempotent)"""
import re, glob, json
AGES = {
 'inner-world.html#act-senses': (3, 10), 'inner-world.html#act-weather': (4, 10),
 'inner-world.html#act-flavor': (4, 12), 'inner-world.html#act-spice': (5, 12),
 'living-world.html#act-bigworlds': (4, 12), 'living-world.html#act-tiny': (3, 10),
 'living-world.html#act-weather': (2, 10), 'living-world.html#act-museum': (4, 10),
 'living-world.html#act-care': (3, 12),
 'moving-world.html#act-quest': (4, 10), 'moving-world.html#act-walks': (2, 8),
 'moving-world.html#act-skills': (4, 10), 'moving-world.html#act-delivery': (3, 8),
 'imagined-world.html#act-clue': (4, 10), 'imagined-world.html#act-objects': (3, 8),
 'imagined-world.html#act-world': (5, 12), 'imagined-world.html#act-character': (5, 12),
 'imagined-world.html#act-story': (4, 12), 'imagined-world.html#act-words': (5, 12),
 'social-world.html#act-beat': (2, 8), 'social-world.html#act-story': (4, 12),
 'social-world.html#act-team': (5, 12), 'social-world.html#act-everyone': (3, 12),
 'social-world.html#act-strange': (4, 12),
 'wondering-world.html#act-visitor': (4, 12),
 'wondering-world.html#act-street': (6, 12),
 'wondering-world.html#act-auction': (5, 12),
 'wondering-world.html#act-family': (5, 12),
 'wondering-world.html#act-dinner': (3, 12),
 'wondering-world.html#act-ice': (3, 10),
 'wondering-world.html#act-cinema': (5, 12),
}
# place: in = indoors, out = outdoors, go = on the go; time: quick = about 10 minutes, long = an hour or more
MOMENT_TAGS = {
 'fun-things-to-do-with-kids-at-home': (['in', 'out'], ['quick']),
 'fun-ways-to-surprise-your-kids': (['in'], ['long']),
 'rainy-day-activities-for-bored-kids': (['in', 'out'], ['quick', 'long']),
 'what-to-do-when-your-child-has-a-meltdown': (['in', 'out', 'go'], ['quick']),
 'child-wont-try-new-foods': (['in'], ['quick', 'long']),
 'siblings-fighting-what-to-do': (['in'], ['long']),
 'screen-free-car-ride-games-for-kids': (['go'], ['quick']),
 'how-to-help-a-shy-child-join-in': (['in', 'out'], ['quick']),
 'fun-ways-to-get-kids-moving-indoors': (['in'], ['quick']),
 'things-to-do-on-a-walk-with-kids': (['out'], ['long']),
 'when-your-child-says-i-cant-do-it': (['in'], ['long']),
 'things-to-do-with-kids-on-a-weekend-afternoon': (['in', 'out'], ['long']),
 'activities-for-grandparents-and-grandkids': (['in'], ['long']),
 'family-dinner-conversation-with-kids': (['in'], ['quick']),
 'screen-time-for-kids-ideas-that-compete': (['in', 'out'], ['quick', 'long']),
 'outdoor-activities-for-kids-by-age': (['out'], ['quick', 'long']),
 'sensory-play-ideas-from-your-kitchen': (['in'], ['quick']),
}
def label(a): return f'{a[0]} to {a[1]}'

# 1) world pages: add an Ages fact as the first item of each activity's facts box
for f in glob.glob('*-world.html'):
    s = open(f, encoding='utf-8').read()
    def art(m):
        aid = m.group(1); body = m.group(0)
        a = AGES.get(f + '#' + aid)
        if not a or 'class="age-fact"' in body: return body
        return re.sub(r'(<div class="facts">\s*)', r'\1<div class="age-fact"><span>Ages</span>' + label(a) + '</div>', body, count=1)
    s2 = re.sub(r'<article class="lesson[^"]*" id="([^"]+)">.*?</article>', art, s, flags=re.S)
    if s2 != s: open(f, 'w', encoding='utf-8').write(s2); print('ages ->', f)

# 2) moment pages: activity cards link to world#act; add Ages to their facts box
for f in glob.glob('moments/*.html'):
    s = open(f, encoding='utf-8').read()
    def card(m):
        body = m.group(0)
        if 'class="age-fact"' in body: return body
        lk = re.search(r'href="\.\./([a-z]+-world\.html#act-[a-z]+)"', body)
        if not lk or lk.group(1) not in AGES: return body
        return re.sub(r'(<div class="mp-facts">)', r'\1<div class="age-fact"><span>Ages</span>' + label(AGES[lk.group(1)]) + '</div>', body, count=1)
    s2 = re.sub(r'<article class="mp-act".*?</article>', card, s, flags=re.S)
    if s2 != s: open(f, 'w', encoding='utf-8').write(s2); print('ages ->', f)

# 3) moments index: data attributes for filtering
s = open('moments.html', encoding='utf-8').read()
def mom(m):
    body = m.group(0)
    slug = re.search(r'href="moments/([^"]+)\.html"', body).group(1)
    acts = re.findall(r'class="m-try" href="([^"]+)"', body)
    rng = [AGES[a] for a in acts if a in AGES]
    lo, hi = min(r[0] for r in rng), max(r[1] for r in rng)
    place, time = MOMENT_TAGS[slug]
    tag = f'<article class="moment" data-min="{lo}" data-max="{hi}" data-place="{" ".join(place)}" data-time="{" ".join(time)}">'
    body = re.sub(r'<article class="moment"[^>]*>', tag, body, count=1)
    body = re.sub(r'<p class="m-age">.*?</p>\s*', '', body)
    return re.sub(r'(</h3>)', r'\1\n        <p class="m-age">Ages ' + f'{lo} to {hi}' + '</p>', body, count=1)
s2 = re.sub(r'<article class="moment"[^>]*>.*?</article>', mom, s, flags=re.S)
if s2 != s: open('moments.html', 'w', encoding='utf-8').write(s2); print('filters data -> moments.html')
