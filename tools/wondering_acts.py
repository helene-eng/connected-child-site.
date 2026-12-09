"""Build the Wondering World activities section (no illustrations yet). Run from site root."""
import re

ACTS = [
dict(id='act-visitor', title='The Case of the Midnight Visitor',
 tag='Something happens in your garden while you’re asleep. But who comes out when nobody is watching?',
 intro='Tonight, you set up a secret investigation. By tomorrow morning, you might have evidence of a visitor you’ve never met.',
 ages='4 to 12', facts=[('You’ll need','A patch of soft soil or a shallow tray of damp sand, a small rake or spatula, a ruler, a notebook and pencil, an animal footprint guide or the internet'),
  ('Where','The garden, a terrace, or near a hedge'),('Time','Ten minutes at bedtime, fifteen in the morning')],
 short='After a rainy day, look for tracks in the mud on your walk. Who passed here, and which way were they going?',
 steps_h='How to play', steps=[
  ('Pick a spot','Find a quiet place where animals might pass during the night.'),
  ('Smooth the ground','Prepare a smooth patch of damp sand or soil. Make sure there are no footprints yet.'),
  ('Make predictions','Before bed, guess. Who might visit tonight?'),
  ('Check at sunrise','Go back first thing in the morning. Look for footprints, marks or other clues.'),
  ('Measure the tracks','Photograph and measure them. How many toes can you see? Which way was the visitor going?'),
  ('Find a match','Compare the tracks with a footprint guide. Who could it be?'),
  ('Try again','Repeat over several nights in different spots. If nobody visits, what could you change about your investigation?')],
 note='Don’t leave food out to attract wildlife.',
 wonder='Do different animals visit at different times? Do they always follow the same path? Where do they go during the day?',
 science='Children ask questions to fill the gaps in how they understand the world (<a href="#f1">finding 1</a>). Finding a clue, making a guess and looking for more evidence lets them practice exactly that.'),
dict(id='act-street', title='The Archaeology of Our Street',
 tag='You walk down this street all the time. But have you ever walked down it a hundred years ago?',
 intro='Every neighborhood holds pieces of its past, hidden in buildings, street names, old trees and forgotten details. Become an archaeologist of the place you call home.',
 ages='6 to 12', facts=[('You’ll need','An old photo or postcard of your neighborhood, an old map if you can find one, a camera, a notebook, comfortable shoes'),
  ('Where','Your neighborhood, the town center, or an old part of your city'),('Time','An afternoon')],
 short='Pick one old building on your street. Guess how old it is, then look for clues: a date above the door, an old sign, worn steps.',
 steps_h='How to play', steps=[
  ('Find an old photo','Your local library, historical society or an online archive is a good place to start.'),
  ('Study it together','Before you leave, look closely. What looks familiar? What looks completely different?'),
  ('Find the spot','Set off to find exactly where the photo was taken.'),
  ('Recreate it','Take the same photo from the same position.'),
  ('Compare','What has survived, and what has disappeared?'),
  ('Look for more clues','Dates carved into buildings, unusual doors, old signs, old railway tracks.'),
  ('Ask an expert','Bring your best questions to a librarian, the local historical society, or a longtime neighbor you know.')],
 note='Make a little exhibition at home with your before-and-after photos.',
 wonder='Why did people build things differently? What might this street look like in another hundred years? What clues about our lives will people find?',
 science='Children can’t see the past, but they can piece it together from clues and from what other people tell them, and they ask questions to get real information (<a href="#f1">finding 1</a>). Asking “How do we know?” helps them sort what they know from what they guess.'),
dict(id='act-auction', title='The Mystery Object Auction',
 tag='Somewhere among the forgotten treasures is an object whose purpose you can’t possibly guess.',
 intro='Today’s mission: find the object that raises the most interesting question.',
 ages='5 to 12', facts=[('You’ll need','A small budget for each person ($5 to $10), a bag, a magnifying glass, a notebook, a camera'),
  ('Where','A flea market, antique shop, garage sale or thrift store'),('Time','A morning out, and an evening at home')],
 short='No flea market nearby? Raid a grandparent’s drawer, the garage or the back of a kitchen cupboard. Each person picks the strangest object they can find, and everyone else guesses what it’s for.',
 steps_h='How to play', steps=[
  ('Same budget for all','Give each family member the same small amount.'),
  ('Set the mission','Everyone looks for the most mysterious object they can find.'),
  ('Choose with care','Pick something whose purpose isn’t obvious. Skip anything sharp, fragile or hazardous.'),
  ('No asking yet','Don’t ask the seller what it does!'),
  ('Hold the auction','Back home, each person presents their object, and everyone else tries to work out what it’s for.'),
  ('Look for clues','What is it made of? Does it move? Is it worn in certain places? How might someone have held it?'),
  ('Solve it','Find its real identity with photos, books, or someone who knows.')],
 note='Give out awards for the strangest object, the cleverest explanation and the most surprising discovery.',
 wonder='Who invented it? What problem did it solve? Why don’t we use it anymore? What object in our house might puzzle someone a hundred years from now?',
 science='Even young children use what they already know about the world to choose sharper questions (<a href="#f2">finding 2</a>). An unfamiliar object invites them to connect clues with what they know and refine their explanation.'),
dict(id='act-family', title='The Great Family Mystery',
 tag='Every family has stories that have almost been forgotten. Can you bring one back to life?',
 intro='An unfamiliar face in an old photo. A strange object in Grandma’s cupboard. A postcard from somewhere nobody remembers visiting. Choose a mystery and become your family’s official investigator.',
 ages='5 to 12', facts=[('You’ll need','Old family photos, postcards or objects, a notebook, a large sheet of paper, string and sticky notes for an investigation board, a phone to interview relatives'),
  ('Where','At home, at a grandparent’s house, or at a family gathering'),('Time','An afternoon, or a few calls over a week')],
 short='At dinner, pick one old photo. Who is in it? Where was it taken? Call a grandparent to find out.',
 steps_h='How to play', steps=[
  ('Open the box','Look through an old family album or a box of keepsakes.'),
  ('Let them choose','Your child picks the thing that makes them most curious.'),
  ('Build the board','Put the photo or object in the middle of a big sheet of paper.'),
  ('Known and unknown','Around it, write everything you already know and everything you want to find out.'),
  ('Find the witnesses','Decide who might have the missing pieces.'),
  ('Interview','Talk to family members, with their permission. Follow up on unexpected answers.'),
  ('Tell the story','Put it all together in a little story, an illustrated newspaper or a family detective report.')],
 note='If two people remember the same event differently, write down both versions. You don’t have to solve every mystery.',
 wonder='Why do people remember things differently? What was childhood like for our grandparents? Which of our stories would we like future generations to find?',
 science='Children’s questions are mostly real requests for information, and when an answer doesn’t settle things, they keep asking (<a href="#f1">finding 1</a>). A real family mystery gives those questions somewhere to go.'),
dict(id='act-dinner', title='The Impossible Dinner',
 tag='Tonight, the food is behaving very strangely.',
 intro='Drinks change color. Raisins dance. Oranges refuse to follow the rules. Something unusual is happening in the kitchen, and nobody has explained why.',
 ages='3 to 12', facts=[('You’ll need','Red cabbage, a lemon, sparkling water, raisins, two oranges, clear glasses, a large bowl of water. Small handmade menus are a fun extra'),
  ('Where','The kitchen or the dinner table'),('Time','Fifteen minutes to prepare, half an hour of mysteries')],
 short='Just do the dancing raisins: drop a few into a glass of sparkling water and watch.',
 steps_h='Three mysterious courses', steps=[
  ('The color-changing potion','An adult steeps chopped red cabbage in hot water, then lets it cool. Pour the purple water into clear glasses. Squeeze in some lemon and watch the color change. What happens with more lemon? Would another ingredient change it too?'),
  ('The dancing raisins','Drop a few raisins into a glass of sparkling water. Watch them rise and fall. Why do they come back down? Would they dance in plain water? What else might dance?'),
  ('The impossible orange','Put an unpeeled orange in a bowl of water. Then try a peeled one. The unpeeled orange usually floats, and the peeled one often sinks. How can taking something away make it sink?')],
 note='Let everyone predict before each test, and hold back the explanations until the family has had time to investigate.',
 wonder='What other strange things could we make happen with ordinary food? Could the kids plan their own impossible dinner next weekend?',
 science='When the evidence surprises children, they tend to explore more and test more possibilities (<a href="#f2">finding 2</a>). A surprise at the table becomes an invitation to experiment.'),
dict(id='act-ice', title='The Ice Rescue Mission',
 tag='Disaster! An expedition is trapped beneath the ice.',
 intro='The rescue team has arrived, but nobody knows the best way to free the explorers. You have equipment, a few theories and a very frozen problem.',
 ages='3 to 10', facts=[('You’ll need','Small waterproof toy animals or figures, a large freezer-safe container, salt, spoons, droppers or squeeze bottles, cold and lukewarm water, a timer, a large tray'),
  ('Where','The kitchen, the bathtub, or outside on a warm day'),('Time','Freeze overnight, then 30 to 45 minutes of rescue')],
 short='Freeze one small toy in a cup or an ice cube tray, and give your rescuer a spoon of salt and a cup of warm water.',
 steps_h='How to play', steps=[
  ('Freeze the explorers','The night before, freeze a few toy figures in a container of water. Freeze it in layers to trap them at different depths.'),
  ('Set the scene','Pop the block of ice out onto a large tray.'),
  ('Lay out the gear','Introduce the mission and set out the equipment without explaining how to use it.'),
  ('Predict','Which rescue method will work best?'),
  ('Rescue!','Let the team experiment with salt, water, sunlight or combinations.'),
  ('Compare','Which method makes tunnels? Which melts the biggest area? Which reaches an explorer first?'),
  ('Go further','Freeze several identical small blocks and test one method at a time.')],
 note='No sharp tools or boiling water. For little ones, use figures too big to fit in their mouth.',
 wonder='Why do people put salt on icy roads? Why does ice melt faster in some places? How do animals survive in very cold places?',
 science='Children learn by predicting, testing, watching and adjusting, and they explore more when the result surprises them (<a href="#f2">finding 2</a>). A real challenge gives them a reason to compare methods and rethink their first idea.'),
dict(id='act-cinema', title='The Upside-Down Cinema',
 tag='Turn your bedroom into a giant camera and watch the outside world appear on your wall. Upside down.',
 intro='No projector. No screen. No electricity. Just a tiny hole and a surprising property of light.',
 ages='5 to 12', facts=[('You’ll need','A window facing a bright outdoor scene, thick black paper or cardboard, removable tape, aluminum foil, a pin, a white wall, sheet or large white paper, scissors (for an adult)'),
  ('Where','A room you can make very dark'),('Time','About 30 minutes to set up, on a bright day')],
 short='Poke a pinhole in a piece of card and hold it above white paper in the sunshine. The little circle of light is a tiny picture of the sun. Look at the paper, never at the sun.',
 steps_h='How to play', steps=[
  ('Choose a window','Pick one that looks out on trees, buildings or a garden.'),
  ('Block the light','Cover the window completely with dark paper or cardboard.'),
  ('Leave a little window','Cut a small opening and cover it with aluminum foil.'),
  ('Make the pinhole','Poke a tiny hole in the foil with a pin.'),
  ('Wait in the dark','Turn off the lights. Give your eyes 10 to 15 minutes to adjust. The picture is faint at first.'),
  ('Find the picture','Look at the wall across from the hole. If you can’t see it, hold white paper closer to the hole. Everything is upside down, and flipped left to right!'),
  ('Experiment','Try a bigger or smaller hole. Is the picture brighter? Sharper? Blurrier?'),
  ('Invite an audience','Bring in another family member without telling them what they’re about to see.')],
 note='An adult handles the setup. Never look directly at the sun.',
 wonder='Why is the picture upside down? How did people take photos before digital cameras? Does something similar happen inside our eyes?',
 science='A surprise like an upside-down world pushes children to rethink how something works, and they explore more when the evidence surprises them (<a href="#f2">finding 2</a>). Changing the hole and watching what happens lets them connect what they do with what they see.'),
]
CLS = ['l1', 'l2', 'l3', 'l4', 'l1', 'l2', 'l3']

def article(i, a):
    facts = f'<div class="age-fact"><span>Ages</span>{a["ages"]}</div>' + ''.join(f'<div><span>{k}</span>{v}</div>' for k, v in a['facts'])
    steps = ''.join(f'<li><b>{b}</b>{t}</li>' for b, t in a['steps'])
    return f'''      <article class="lesson {CLS[i]} no-art" id="{a["id"]}">
        <div class="l-body"><div class="l-num">Adventure {i+1}</div>
          <h3>{a["title"]}</h3>
          <p class="l-tag">{a["tag"]}</p>
          <p>{a["intro"]}</p>
          <div class="facts">{facts}</div><div class="l-short"><b>Short on time?</b> {a["short"]}</div><details class="l-more"><summary>Show me how <span aria-hidden="true">+</span></summary><h4 class="l-h">{a["steps_h"]}</h4><ol class="steps4">{steps}</ol><p class="l-note">{a["note"]}</p><h4 class="l-h">Keep wondering</h4><p>{a["wonder"]}</p></details><!--/l-more--><div class="science"><b>The science bit</b> {a["science"]}</div></div>
      </article>'''

if __name__ == '__main__':
    f = 'wondering-world.html'; s = open(f, encoding='utf-8').read()
    menu = '<nav class="ex-menu" aria-label="Activities on this page" style="--cols:4">' + ''.join(
        f'<a href="#{a["id"]}" class="m{(i % 4) + 1}"><b>{i+1}</b>{a["title"]}</a>' for i, a in enumerate(ACTS)) + '</nav>'
    body = menu + '\n' + '\n'.join(article(i, a) for i, a in enumerate(ACTS))
    s = s.replace('<h2>Ideas to feed their curiosity</h2>',
                  '<h2>Seven adventures for curious minds.</h2>\n          <p class="ex-sub">Each one starts with a mystery. Make a guess, follow the clues, and see where your questions lead.</p>')
    a = s.index('      <div class="ex-soon">'); b = s.index('</div>', a) + 6
    s = s[:a] + body + s[b:]
    open(f, 'w', encoding='utf-8').write(s)
    print('built', len(ACTS))
