"""Build the four parent-question pages (3 new + meltdown rewrite). Run from site root, then run
tools/moment_steps.py, tools/howto.py and tools/more_moments.py."""
import re, glob, json, html
TPL = open('moments/rainy-day-activities-for-bored-kids.html', encoding='utf-8').read()
HEAD_END = TPL.index('</head>')
BODY_FOOT = TPL[TPL.index('<footer class="site-foot">'):]
HEADER = TPL[TPL.index('<body>'):TPL.index('<main')]

def card(page, aid):
    for f in glob.glob('moments/*.html'):
        s = open(f, encoding='utf-8').read()
        for art in re.findall(r'<article class="mp-act".*?</article>', s, re.S):
            if f'href="../{page}#{aid}"' in art:
                art = re.sub(r'<details class="mp-steps">.*?<!--/mp-steps-->\s*', '', art, flags=re.S)
                return art
    raise KeyError(aid)

WORLD = {'inner': 'Inner', 'living': 'Living', 'moving': 'Moving', 'imagined': 'Imagined', 'social': 'Social'}
def chips(ws): return ''.join(f'<a class="chip" href="../{w}-world.html" style="--c:var(--{w})">{WORLD[w]} World</a>' for w in ws)

def head(slug, title, h1, desc, img, worlds, answer):
    url = f'https://theconnectedchildfieldnotes.com/moments/{slug}'
    h = TPL[:HEAD_END]
    h = re.sub(r'<title>.*?</title>', f'<title>{title} · The Connected Child Field Notes</title>', h)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', h)
    h = re.sub(r'(<link rel="canonical" href=")[^"]*', r'\g<1>' + url, h)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + h1.replace('"', '&quot;'), h)
    h = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + desc, h)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*', r'\g<1>' + url, h)
    h = re.sub(r'(<meta property="og:image" content="https://theconnectedchildfieldnotes.com/img/)[^"]*', r'\g<1>' + img, h)
    h = re.sub(r'<script type="application/ld\+json" id="howto">.*?</script>', '', h, flags=re.S)
    ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S).group(1))
    ld.update({"headline": h1, "description": desc, "url": url, "datePublished": "2026-12-07", "dateModified": "2026-12-07",
               "about": [f"The {WORLD[w]} World" for w in worlds]})
    ld["mainEntity"] = {"@type": "Question", "name": h1, "acceptedAnswer": {"@type": "Answer", "text": answer}}
    h = re.sub(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', h, flags=re.S)
    return h

def faq_ld(qs):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub('<[^>]+>', '', a))}} for q, a in qs]}, ensure_ascii=False) + '</script>\n'

def page(slug, title, h1, line, quick, desc, img, worlds, cards, sections, why, tip, sources, faqs=None, answer=None):
    h = head(slug, title, h1, desc, img, worlds, answer or re.sub('<[^>]+>', '', quick))
    if faqs: h += faq_ld(faqs)
    body = [h, '</head>\n', HEADER, '<main class="wrap mp">\n  <a class="mp-crumb" href="../moments.html">← All the moments</a>\n',
            f'  <div class="mp-chips">{chips(worlds)}</div>\n  <h1>{h1}</h1>\n  <p class="mp-line">{line}</p>\n',
            f'  <p class="mp-quick"><b>In short:</b> {quick}</p>\n']
    body.append('\n  <section class="mp-sec">\n    <h2>Try this</h2>\n    ' + '\n    '.join(card(p, a) for p, a in cards) + '\n  </section>\n')
    for s in sections: body.append(s)
    c = worlds[0]
    body.append(f'\n  <section class="mp-sec mp-why" style="--c:var(--{c})">\n    <h2>Why it works</h2>\n{why}\n    <p class="mp-tip"><b>In the moment</b>{tip}</p>\n  </section>\n')
    if faqs:
        body.append('\n  <section class="mp-sec mp-faq">\n    <h2>Questions parents ask</h2>\n' + ''.join(f'    <details><summary>{q}</summary><p>{a}</p></details>\n' for q, a in faqs) + '  </section>\n')
    body.append('\n  <section class="mp-sec mp-srcs">\n    <h2>Sources</h2>\n    <ul>' + ''.join(f'<li>{s}</li>' for s in sources) + '</ul>\n  </section>\n')
    body.append('\n  <section class="mp-sec mp-more">\n    <h2>More moments</h2>\n    <ul></ul>\n    <p class="mp-join">A new idea every week, and a free activity pack for each world: <a href="../index.html#signup">join the Collective</a>.</p>\n  </section>\n</main>\n\n')
    body.append(BODY_FOOT)
    open('moments/' + slug, 'w', encoding='utf-8').write(''.join(body))
    print('built', slug)

def sec(title, inner, cls=''):
    return f'\n  <section class="mp-sec {cls}">\n    <h2>{title}</h2>\n{inner}\n  </section>\n'
def ul(items): return '    <ul class="mp-list">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def a(href, text): return f'<a href="{href}">{text}</a>'

# 1. Screen time
page('screen-time-for-kids-ideas-that-compete.html',
     'Screen time for kids: what pediatricians say, and screen-free ideas that compete',
     'Too much screen time? Ideas that can actually compete',
     'Cutting screens is hard. Offering something better is easier.',
     'The newest guidance from pediatricians focuses less on counting minutes and more on what screens push out: sleep, movement, play and time together. The easiest win is filling that time with something your kids want to do. Start with one screen-free moment a day, like meals.',
     'Pediatricians now focus less on minutes and more on what screens replace. What that means, plus fun, easy screen-free ideas kids actually choose.',
     'im-clothespin.webp', ['moving', 'imagined', 'living'],
     [('moving-world.html', 'act-quest'), ('imagined-world.html', 'act-objects'), ('imagined-world.html', 'act-clue')],
     [sec('What the guidelines say',
          '    <p>The American Academy of Pediatrics replaced its old screen time rules in February 2026. Its new policy moves beyond simple time limits to focus on quality, context and conversation. It asks families to look at what screen time crowds out, like sleep, physical activity and outdoor play, and suggests a family media plan, device-free meals and adults modeling the habits they want to see.</p>\n'
          '    <p>For young children, the age guidance is still clear. The World Health Organization recommends no screen time for babies under 1, and no more than one hour of sitting screen time a day for ages 2 to 4, with less being better. Pediatricians say babies under 18 months learn best from real-world interactions.</p>\n'
          '    <p class="mp-ev"><b>How strong is the evidence?</b> Studies consistently link heavy screen use with less healthy outcomes, but most can’t prove that screens are the cause. That’s one reason pediatricians moved away from strict limits and toward what screens replace.</p>')],
     '    <h3>Something better beats “screens off”</h3>\n    <p>Children are drawn to screens because they’re easy and endlessly new. A real adventure, a silly game or a story only your family knows gives them the same pull, plus movement, imagination and time with you.</p>',
     'Before you say “screens off,” say what comes next. “Screens off” ends something; “Who wants to hide the treasure?” starts something.',
     ['American Academy of Pediatrics (2026). <a href="https://www.aap.org/en/news-room/news-releases/aap/2026/american-academy-of-pediatrics-calls-for-creating-a-child-friendly-digital-world/" target="_blank" rel="noopener">Digital Ecosystems, Children, and Adolescents</a>. Policy statement, <em>Pediatrics</em>, February 2026.',
      'Munzer, T. (2026). <a href="https://www.healthychildren.org/English/family-life/Media/Pages/helping-kids-thrive-in-a-digital-world-AAP-policy-explained.aspx" target="_blank" rel="noopener">Helping kids thrive in a digital world: AAP policy explained</a>. HealthyChildren.org.',
      'World Health Organization (2019). <a href="https://www.ncbi.nlm.nih.gov/books/NBK541173/" target="_blank" rel="noopener">Guidelines on physical activity, sedentary behaviour and sleep for children under 5 years of age</a>.'],
     faqs=[('How much screen time is okay for a 3-year-old?', 'The World Health Organization says no more than one hour a day of sitting screen time for ages 2 to 4, and less is better.'),
           ('Do video calls with grandparents count?', 'Pediatric guidance has long treated video chat with family as an exception for young children, because it’s a real two-way conversation.'),
           ('Is all screen time bad?', 'No. Pediatricians now say quality, context and watching together matter more than a single number.')])

# 2. Outdoor by age
rows = [('2 to 10', 'living-world.html#act-weather', 'Catch the weather', 'Living', 'Boots, ribbons or a pinwheel'),
        ('2 to 8', 'moving-world.html#act-walks', 'The silly walk challenge', 'Moving', 'Logs, curbs, roots, hills'),
        ('3 to 10', 'living-world.html#act-tiny', 'Explore a tiny world', 'Living', 'A container or magnifying glass'),
        ('3 to 12', 'living-world.html#act-care', 'Care for something alive', 'Living', 'A seed and a pot, or a garden patch'),
        ('4 to 10', 'living-world.html#act-museum', 'Create a museum of ordinary wonders', 'Living', 'A box, small paper labels'),
        ('4 to 10', 'moving-world.html#act-quest', 'The quest', 'Moving', 'A hand-drawn map, a few clues'),
        ('4 to 12', 'living-world.html#act-bigworlds', 'Explore big worlds across time and space', 'Living', 'A clear night, or a museum visit')]
table = ('    <div class="mp-table-wrap"><table class="mp-table"><thead><tr><th>Ages</th><th>Try this</th><th>World</th><th>What you need</th></tr></thead><tbody>'
         + ''.join(f'<tr><td>{ag}</td><td><a href="../{hr}">{t}</a></td><td>{w}</td><td>{n}</td></tr>' for ag, hr, t, w, n in rows) + '</tbody></table></div>')
page('outdoor-activities-for-kids-by-age.html',
     'Easy outdoor activities for kids, by age (2 to 12)',
     'Easy outdoor activities for kids, by age',
     'No special gear. Just a door, and a little curiosity.',
     'Kids don’t need a big outing to get the benefits of being outside. A backyard, a sidewalk or a city park is enough. Pick one idea for your child’s age, and let them lead once you’re out there.',
     'Simple outdoor activities for toddlers, young kids and big kids, with what you need and how much active time kids need. No special gear required.',
     'liv-rain-boots.webp', ['living', 'moving'],
     [('living-world.html', 'act-weather'), ('living-world.html', 'act-tiny')],
     [sec('Pick by age', table),
      sec('How much active time do kids need?', ul(['<b>Ages 3 to 4:</b> at least 3 hours a day of any kind of active play, including at least 1 hour of energetic play like running or climbing (World Health Organization).',
                                                   '<b>Ages 6 to 17:</b> at least 1 hour a day of moderate-to-vigorous activity (CDC).'])
          + '\n    <p>Outdoor play is one of the easiest ways to get there, because kids naturally run, climb and explore when they have room to.</p>')],
     '    <h3>Outside, children move, feel, imagine and play together</h3>\n    <p>Nature has no instructions. A stick can be a bridge, a puddle an ocean. Children invent their own rules, test ideas and change their minds, all while moving their bodies.</p>\n    <a class="mp-go" href="../living-world.html#research">Read the research and the sources <span aria-hidden="true">→</span></a>',
     'Once you’re outside, try saying less. Follow what catches their eye, and ask “What do you notice?” instead of pointing things out.',
     ['World Health Organization (2019). <a href="https://www.ncbi.nlm.nih.gov/books/NBK541173/" target="_blank" rel="noopener">Guidelines on physical activity, sedentary behaviour and sleep for children under 5 years of age</a>.',
      'Centers for Disease Control and Prevention. <a href="https://www.cdc.gov/physical-activity-basics/guidelines/children.html" target="_blank" rel="noopener">Child activity: an overview</a>.',
      'More on nature and learning: <a href="../living-world.html#research">the Living World sources</a>.'])

# 3. Sensory play
page('sensory-play-ideas-from-your-kitchen.html',
     'Sensory play ideas from your kitchen (toddlers to big kids)',
     'Sensory play with what’s already in your kitchen',
     'Smell it, squish it, shake it. Tasting can come later.',
     'You don’t need special kits for sensory play. Spices, fruit, oats and a few jars are plenty. And there’s a bonus: young children who get to touch, smell and play with vegetables are more willing to taste them later.',
     'Easy sensory activities using food and kitchen basics. Kids who explore foods with their hands, nose and ears are more willing to taste them.',
     'act-senses.webp', ['inner', 'living'],
     [('inner-world.html', 'act-senses'), ('inner-world.html', 'act-spice')],
     [sec('Five-minute ideas', ul(['<b>Smell jars:</b> a pinch of cinnamon, cumin, mint or orange peel in small jars. Eyes closed, what does it remind them of?',
                                   '<b>Mystery bag:</b> a lemon, a potato, a mushroom in a cloth bag. Guess by touch alone.',
                                   '<b>Sound shakers:</b> rice, dry beans or pasta in jars with the lids on tight. Which one sounds like rain?',
                                   '<b>Color hunt:</b> line up everything red in the fridge, then everything green.'])),
      sec('Safety first', '    <p class="mp-safe">For children under 4, skip or prepare choking hazards like whole grapes, nuts, popcorn and raw carrot sticks (cut, grate or cook them), and keep small dry items like beans and rice sealed in jars. Check for food allergies before any tasting.</p>')],
     '    <h3>Familiar foods feel safer to taste</h3>\n    <p>In a study of 92 children aged 1 to 3 in nurseries, toddlers who spent four weeks looking at, feeling and smelling unfamiliar fruits and vegetables later touched and tasted more of those foods at mealtime than foods they hadn’t played with.</p>\n    <p class="mp-ev"><b>How strong is the evidence?</b> Early and encouraging: a few well-designed studies, mostly in nurseries with young children. It’s a low-cost, low-risk thing to try.</p>',
     'Let them explore without asking them to eat. In studies, pressuring children to eat tends to backfire, so “you don’t have to taste it” takes the stakes away.',
     ['Dazeley, P. &amp; Houston-Price, C. (2015). <a href="https://pubmed.ncbi.nlm.nih.gov/25218879/" target="_blank" rel="noopener">Exposure to foods’ non-taste sensory properties: a nursery intervention to increase children’s willingness to try fruit and vegetables</a>. <em>Appetite</em>, 84, 1–6.',
      'Dazeley, P., Houston-Price, C. &amp; Hill, C. (2012). <a href="https://www.cambridge.org/core/journals/british-journal-of-nutrition/article/should-healthy-eating-programmes-incorporate-interaction-with-foods-in-different-sensory-modalities-a-review-of-the-evidence/00FF18C16103215F8BECC72DAC3E532C" target="_blank" rel="noopener">Should healthy eating programmes incorporate interaction with foods in different sensory modalities? A review of the evidence</a>. <em>British Journal of Nutrition</em>.',
      'Galloway, A. T., Fiorito, L. M., Francis, L. A. &amp; Birch, L. L. (2006). “Finish your soup”: counterproductive effects of pressuring children to eat on intake and affect. <em>Appetite</em>, 46(3), 318–323.',
      'American Academy of Pediatrics. <a href="https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Choking-Prevention.aspx" target="_blank" rel="noopener">Choking prevention for babies and children</a>. HealthyChildren.org.'])

# 4. Meltdown / tantrums (rewrite same address)
old = open('moments/what-to-do-when-your-child-has-a-meltdown.html', encoding='utf-8').read()
why_old = re.search(r'<section class="mp-sec mp-why".*?<h2>Why it works</h2>\n(.*?)\n    <p class="mp-tip">', old, re.S).group(1)
why_old = re.sub(r'\s*<a class="mp-go"[^\n]*', '', why_old)
page('what-to-do-when-your-child-has-a-meltdown.html',
     'Toddler tantrums and meltdowns: what’s normal and what helps',
     'Toddler tantrums and meltdowns: what’s normal, and what helps',
     'When a feeling gets too big, they need our calm before they can find their own.',
     'Tantrums are a normal part of growing up. They’re most common between ages 2 and 3, and most are over within a few minutes. Children learn to calm down with us before they can do it alone, so next time, move closer and lower your voice before you say anything.',
     'Tantrums peak between ages 2 and 3 and most are over in minutes. What’s normal, what helps in the moment, and when to talk to your pediatrician.',
     'act-weather.webp', ['social', 'inner'],
     [('social-world.html', 'act-beat'), ('inner-world.html', 'act-weather')],
     [sec('What’s normal', ul(['Tantrums usually show up between about 15 months and 5 years, and are most common between 2 and 3.',
                               'Most are short: the typical one lasts about 3 minutes, and three in four are over within 5 minutes.',
                               'In a study of nearly 1,500 preschoolers, 84% had a tantrum in the past month, but fewer than 1 in 10 had them every day.'])),
      sec('What helps in the moment', ul(['Stay calm, keep them safe, and use fewer words. A firm, quiet voice works better than reasoning mid-storm.',
                                          'Once it passes, name the feeling: “That was a big mad.” As children learn to name their feelings, tantrums tend to become less frequent.',
                                          'Prevent the next one: many tantrums come with hunger, tiredness or a sudden change. Snacks, naps and a heads-up before transitions help.',
                                          'Offer small, real choices (“red cup or blue cup?”) and keep your limits the same each time.'])),
      sec('When to talk to your pediatrician', '    <p>Check in if tantrums often last more than 15 minutes, happen more than 5 times a day, include hurting themselves or others, keep going regularly after age 5, or come with sleep problems, a low mood between episodes, or losing skills they had.</p>', 'mp-flag')],
     why_old + '\n    <a class="mp-go" href="../social-world.html#f3">Read the research and the sources <span aria-hidden="true">→</span></a>',
     'Next meltdown, move closer and lower your voice before you say anything.',
     ['Sisterhen, L. L. &amp; Daley, S. F. (2026). <a href="https://www.ncbi.nlm.nih.gov/books/NBK544286/" target="_blank" rel="noopener">Temper tantrums</a>. StatPearls, NCBI Bookshelf.',
      'Wakschlag, L. S. et al. (2012). <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3633202/" target="_blank" rel="noopener">Defining the developmental parameters of temper loss in early childhood</a>. <em>Journal of Child Psychology and Psychiatry</em>, 53(11), 1099–1108.',
      'More on co-regulation: <a href="../social-world.html#research">the Social World sources</a>.'])
