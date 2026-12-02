from lib import *


def cover():
    return {"section": "start", "title": "Cover", "html": f"""
<section class="page" style="--c:#0f766e;--s:#ccfbf1;padding:0;background:linear-gradient(170deg,#0f3d3e 0%,#115e59 48%,#fffdf7 48.2%)">
  <div style="position:absolute;inset:0;pointer-events:none">
    {''.join(f'<span class="em" style="position:absolute;left:{x}%;top:{y}%;font-size:{s}px;opacity:.9">{e}</span>' for x,y,s,e in [(8,5,22,'⭐'),(86,7,18,'✨'),(70,18,14,'⭐'),(18,20,14,'✨'),(30,12,16,'⭐'),(92,30,16,'⭐'),(4,34,16,'✨')])}
  </div>
  <div style="text-align:center;padding-top:16mm;color:#fff;position:relative">
    <div class="ar" style="font-size:30px;color:#fde68a">بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ</div>
    <div class="fred" style="font-size:13px;letter-spacing:.3em;text-transform:uppercase;color:#99f6e4;margin-top:2mm">My Little Muslim Learner</div>
    <h1 style="font-size:46px;margin-top:3mm;line-height:1.05">Bismillah<br>Learning Journey</h1>
    <div class="fred" style="font-size:16px;color:#ccfbf1;margin-top:3mm">A Pictorial Homeschool Roadmap &amp; Workbook · Age 4+</div>
  </div>
  <div style="display:flex;justify-content:center;margin-top:8mm;position:relative">{svg_masjid(300,'#0d9488','#fbbf24')}</div>
  <div style="text-align:center;margin-top:6mm;position:relative">
    <div style="display:inline-block;background:#fff;border:3px solid #0f766e;border-radius:10mm;padding:5mm 12mm;box-shadow:0 4px 0 #0f766e">
      <div class="fred" style="font-size:13px;color:#0f766e;letter-spacing:.15em;text-transform:uppercase">This special book belongs to</div>
      <div class="fred" style="font-size:36px;color:#111827;margin-top:1mm">{CHILD}</div>
      <div class="em" style="font-size:24px;margin-top:1mm">🌙 ⭐ 📚 🖍️ 🤖 🕌</div>
    </div>
  </div>
  <div class="g4" style="padding:9mm 18mm 0;position:relative">
    {''.join(f'<div class="center" style="background:{b};border-radius:5mm;padding:3mm 1mm"><div class="em" style="font-size:28px">{e}</div><div class="fred" style="font-size:12px;margin-top:1mm">{t}</div></div>' for e,t,b in [('🕌','Islamic Values','#dcfce7'),('🔤','Letters & Numbers','#dbeafe'),('🎨','Play & Create','#fce7f3'),('🤖','Smart Thinking','#ede9fe')])}
  </div>
  <div style="display:flex;justify-content:center;gap:6mm;margin-top:9mm;position:relative">
    {''.join(f'<div style="border:2.5px dashed #0f766e;border-radius:5mm;padding:2.5mm 5mm;min-width:44mm"><div class="fred" style="font-size:11px;color:#0f766e">{k}</div><div style="height:7mm;border-bottom:2px dotted #94a3b8"></div></div>' for k in ['📅 We started on','🎂 My age','🏡 Our home school'])}
  </div>
  <div class="center" style="margin-top:7mm;position:relative"><span class="em" style="font-size:22px;letter-spacing:6px">🍎 ⚽ 🐱 🦆 🔢 🔷 🌈 🐫 🌙</span></div>
  <div class="center fred" style="position:absolute;bottom:10mm;left:0;right:0;font-size:12px;color:#0f766e">“Rabbi zidni ilma — My Lord, increase me in knowledge.” <span class="ru">(Surah Taha 20:114)</span></div>
</section>"""}


def intro():
    body = f"""
<div class="g2" style="grid-template-columns:1.35fr 1fr">
  {card("💌 Assalamu Alaikum, dear parents!", f'''<p>This workbook is a complete, gentle <b>homeschool roadmap</b> for <b>{CHILD}</b> at age 4. It tells you
  <b>what</b> to teach, <b>how</b> to teach it, <b>when</b> to teach it, and how to <b>celebrate</b> every small step.</p>
  <p style="margin-top:1.6mm">At this age children learn best through <b>play, talking, moving, stories and love</b> — not long desk work.
  So every page mixes a little learning with a lot of fun, and keeps <b>Allah</b> and good <b>akhlaq</b> (manners) at the centre.</p>
  <p style="margin-top:1.6mm" class="ru">Roman Urdu: Is kitaab ka maqsad hai ke bachcha khel khel mein seekhe — pyaar, kahaani aur Islami tarbiyat ke saath.</p>''', "teal")}
  <div class="card k-amber" style="display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
    <h3>📸 All About Me</h3>
    <div style="width:38mm;height:38mm;border:3px dashed #d97706;border-radius:50%;display:grid;place-items:center;color:#9ca3af;font-size:10px">Stick my photo here<br>(Apni tasveer lagayen)</div>
    <div class="fred" style="font-size:17px;margin-top:2mm">{CHILD}</div>
  </div>
</div>
<div class="card k-sky"><h3>🧒 My Profile <span class="ru" style="font-weight:400;font-size:10px">(Fill together with your child)</span></h3>
  <div class="g3" style="font-size:11.5px">
   {''.join(f'<div><b>{k}</b><div class="line"></div></div>' for k in ['My name','My age','My birthday','My favourite colour','My favourite food','My favourite animal','My best friend','My favourite surah','When I grow up I want to be'])}
  </div></div>
<div class="card k-green"><h3>🌱 Our 7 Golden Principles</h3>
<div class="g4" style="grid-template-columns:repeat(7,1fr);gap:2mm">
{''.join(f'<div class="center" style="background:#f0fdf4;border-radius:3mm;padding:2mm 1mm"><div class="em" style="font-size:22px">{e}</div><div class="fred" style="font-size:11px">{t}</div><div style="font-size:9.5px;color:#4b5563">{d}</div></div>' for e,t,d in [
 ('🤲','Allah first','Begin with Bismillah'),('🎈','Play = learning','Hands-on, not pressure'),('⏱️','Short & sweet','15–25 min sessions'),('🔁','Repeat often','Little and daily'),('🗣️','Talk a lot','Questions & stories'),('🌳','Move outside','Body & brain grow'),('💖','Praise effort','Not just results')])}
</div></div>
<div class="card k-purple"><h3>📖 How to use this book</h3>
<div class="g2" style="font-size:11px">
{ul(["<b>Daily Routine</b>: your timetable for every day + morning & bedtime charts.","<b>Weekly Plan</b>: a 1-page overview + one page for each day, Monday to Sunday.","<b>Learning pages</b>: Academic, Fun, Islamic and AI pages. Use them in the sessions the weekly plan points to.","Each learning page has: purpose · what he learns · parent steps · fun ideas · practice · worksheet ideas · review · progress check."])}
{ul(["<b>Rewards</b>: print the star chart and habit tracker every week and stick them on the fridge.","<b>Monthly Goals</b>: a 12-month roadmap — check it on the first day of every month.","<b>Progress Tracker</b>: fill once a week (5 minutes) and once a month.","Print pages you want to reuse (charts, trackers, tracing) several times. 🖨️"])}
</div></div>
<div class="speech center" style="--c:#0f766e">“Well done {CHILD}! Every day you learn something new — MashaAllah!” 🌟</div>
"""
    return page("start", "Introduction & Welcome", "Understand the goal of this book and get to know our little learner.", body,
                "Child's photo frame with stars; small icons for the 7 principles", "Two-column welcome + photo, profile form, principles strip, how-to-use box", "👋")


def toc(entries):
    rows = ""
    for num, (sec, title, pn) in enumerate(entries, 1):
        label, c, s, ic = SECTIONS[sec]
        rows += f'''<div style="display:flex;align-items:center;gap:3mm;background:{s};border-radius:4mm;padding:2mm 3.5mm">
<span class="em" style="font-size:20px">{ic}</span><span class="fred" style="font-size:13px;color:{c};width:7mm">{num}.</span>
<span class="fred" style="font-size:13.5px;flex:1">{title}</span><span style="flex:1;border-bottom:2px dotted {c};opacity:.5"></span>
<span class="fred" style="background:{c};color:#fff;border-radius:99px;padding:.4mm 3mm;font-size:12px">p. {pn}</span></div>'''
    body = f'<div style="display:flex;flex-direction:column;gap:2.1mm">{rows}</div>'
    return page("start", "Table of Contents", "Find any section quickly. Each section has its own colour so you (and he!) can spot it easily.", body,
                "Coloured icon per section, dotted leader lines", "Single column list of colour-coded sections with page pills", "📚")


# ------------------------------------------------------------------ ROUTINE
ROUTINE = [
    ("6:45–7:15", "🌅", "Wake up & fresh start", "Wake-up dua, toilet dua, wash face, brush teeth, get dressed by himself.", "Subah ki dua, mun haath dhona", "#fef3c7"),
    ("7:15–7:45", "🍳", "Breakfast together", "Bismillah before, Alhamdulillah after. Eat with right hand, sit nicely.", "Seedhe haath se khana", "#ffedd5"),
    ("7:45–8:00", "🕌", "Morning Islamic circle", "Salam, Kalima, one dua, one surah (listen & repeat), 'Who made…?' talk.", "Subah ka Islami halqa", "#dcfce7"),
    ("8:00–8:25", "🔤", "Learning Session 1", "English: letter of the week, phonics sound, tracing, vocabulary words.", "Pehla sabaq — ABC", "#dbeafe"),
    ("8:25–8:40", "🤸", "Movement break", "Jumping, animal walks, dance of the letter sound, water break.", "Uchhal kood", "#fce7f3"),
    ("8:40–9:00", "🔢", "Learning Session 2", "Numbers & maths: counting, shapes, patterns, sorting with real objects.", "Doosra sabaq — ginti", "#e0e7ff"),
    ("9:00–9:15", "🍎", "Healthy snack & water", "Fruit, milk or nuts. Talk about colours/shapes of the food.", "Phal aur paani", "#fef9c3"),
    ("9:15–10:15", "🧱", "Free play", "Blocks, puzzles, pretend play, toys. Parent nearby, child leads.", "Apni marzi ka khel", "#fae8ff"),
    ("10:15–10:45", "🎨", "Art / craft / sensory", "Colouring, cutting, pasting, play-dough, sand or water play.", "Rang aur craft", "#ffe4e6"),
    ("10:45–12:00", "🌳", "Outdoor play & helping", "Garden, balcony, walk; help with small chores; tidy-up song.", "Bahar khelna, madad", "#d1fae5"),
    ("12:00–1:00", "🍲", "Wudu practice, Zuhr awareness & lunch", "Watch/join parent in prayer quietly; lunch with family.", "Zuhr, dopehar ka khana", "#ccfbf1"),
    ("1:00–2:30", "😴", "Nap / quiet rest", "Ayat-ul-Kursi or 3 Quls recited by parent; quiet books if no nap.", "Aaraam ka waqt", "#e0f2fe"),
    ("2:30–3:30", "📖", "Story time + snack", "Islamic story or picture book; ask 'what happened?' questions.", "Kahaani ka waqt", "#fef3c7"),
    ("3:30–5:00", "🚲", "Outdoor movement / park", "Run, climb, ball, cycle, nature hunt. Asr awareness.", "Park, cycle, daur", "#dcfce7"),
    ("5:00–6:00", "🤖", "Thinking games & family time", "Puzzles, robot game, board game, call grandparents.", "Dimaghi khel", "#ede9fe"),
    ("6:00–6:20", "🔁", "Revision game (10–15 min)", "Quick fun recap of today: 'Show me…', 'Find…', 'Tell me…'.", "Dohrai — khel ke zariye", "#ffedd5"),
    ("6:20–7:30", "🍽️", "Maghrib awareness & dinner", "Help set the table, family talk: 'best part of my day'.", "Maghrib, raat ka khana", "#ffe4e6"),
    ("7:30–8:30", "🛏️", "Bedtime routine", "Bath, brush, pyjamas, 3 Quls, sleeping dua, hug, 'Today I was thankful for…'.", "Sone ki tayyari & dua", "#e0e7ff"),
]


def routine_page():
    items = ""
    for t, e, title, d, ru, bg in ROUTINE:
        items += f'''<div style="display:flex;gap:2.4mm;align-items:center;background:{bg};border-radius:3.5mm;padding:1.3mm 2.6mm">
<span class="fred" style="width:19mm;font-size:10.5px;color:#374151">{t}</span><span class="em" style="font-size:22px">{e}</span>
<div style="flex:1"><span class="fred" style="font-size:12.5px">{title}</span> <span class="ru" style="font-size:9.5px">· {ru}</span><div style="font-size:10.3px;color:#374151">{d}</div></div>
<span class="box"></span></div>'''
    body = f'''<div style="display:flex;flex-direction:column;gap:1.5mm">{items}</div>
<div class="g3">
{card("⏳ Focused learning", "Only about <b>60–75 minutes</b> of 'sit-down' learning a day, split into short sessions. The rest is play, life skills and love.", "blue")}
{card("🕰️ Flexible times", "Times are a guide. Move blocks around <b>salah times</b>, your family schedule and his energy. Keep the <b>order</b> the same daily.", "orange")}
{card("😴 Sleep matters", "A 4-year-old needs about <b>10–13 hours</b> of sleep in 24 hours (night + nap). Good sleep = good learning.", "purple")}
</div>'''
    return page("routine", "My Daily Routine", "A balanced, realistic day for a 4-year-old — Islamic habits, short lessons, lots of play and rest.", body,
                "Sun-to-moon timeline icons; clock faces", "Colour-banded timeline rows with a tick box each; 3 tip cards at the bottom", "⏰")


def morning_bedtime():
    def steps(lst, color):
        return '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:2mm">' + "".join(
            f'<div class="center" style="background:#fff;border:2px solid {color};border-radius:4mm;padding:2mm 1mm"><div class="fred" style="font-size:10px;color:{color}">STEP {i}</div><div class="em" style="font-size:30px">{e}</div><div class="fred" style="font-size:11.5px">{t}</div><div class="ru" style="font-size:9.5px">{r}</div></div>'
            for i, (e, t, r) in enumerate(lst, 1)) + "</div>"
    morning = [("🌅", "Wake-up dua", "Uthne ki dua"), ("🚽", "Toilet dua", "Bait-ul-khala"), ("🪥", "Brush teeth", "Daant saaf"), ("🧼", "Wash face & hands", "Mun haath"),
               ("👕", "Dress myself", "Khud kapre"), ("🛏️", "Fix my pillow", "Takiya theek"), ("🤝", "Salam to family", "Sab ko salam"), ("🍳", "Bismillah & eat", "Nashta")]
    night = [("🧸", "Tidy my toys", "Khilone samaito"), ("🛁", "Bath / wash", "Nahana"), ("🪥", "Brush teeth", "Daant saaf"), ("🩳", "Pyjamas on", "Raat ke kapre"),
             ("📖", "Story", "Kahaani"), ("🤲", "3 Quls & dua", "Teen Qul"), ("💭", "Thankful for…", "Shukar"), ("😴", "Sleep on right side", "Daain karwat")]
    body = f'''
<div class="card k-amber"><h3>☀️ Morning Routine Chart <span class="ru" style="font-weight:400">(Subah ka routine)</span></h3>{steps(morning, "#d97706")}</div>
<div class="g2">
{card("🌅 Waking-up dua", '<div class="ar center" style="font-size:20px">الْحَمْدُ لِلَّهِ الَّذِي أَحْيَانَا بَعْدَ مَا أَمَاتَنَا وَإِلَيْهِ النُّشُورُ</div><div class="note center"><i>Alhamdu lillahil-ladhi ahyana ba‘da ma amatana wa ilayhin-nushur</i><br>All praise is for Allah who gave us life after sleep, and to Him we return. <span class="ru">(Bukhari)</span></div>', "amber")}
{card("🌙 Sleeping dua", '<div class="ar center" style="font-size:22px">بِاسْمِكَ اللَّهُمَّ أَمُوتُ وَأَحْيَا</div><div class="note center"><i>Bismika Allahumma amutu wa ahya</i><br>In Your name, O Allah, I sleep and I wake. <span class="ru">(Bukhari) — Aye Allah, Tere naam se sota aur jaagta hoon.</span></div>', "purple")}
</div>
<div class="card k-purple"><h3>🌙 Bedtime Routine Chart <span class="ru" style="font-weight:400">(Raat ka routine)</span></h3>{steps(night, "#7c3aed")}</div>
<div class="g2">
{card("💡 Parent tips", ul(["Use the <b>same order every day</b> — routine makes children feel safe.","Let him <b>tick or sticker</b> each step himself.","Use a <b>timer song</b> for brushing (2 minutes).","At bedtime ask: <i>‘What good deed did you do today?’</i>"]), "teal")}
{card("🗨️ Gratitude talk (Shukr)", '<p>Every night, he finishes the sentence:</p><div class="speech" style="--c:#7c3aed;margin-top:2mm">“Alhamdulillah, today I am thankful for <span style="display:inline-block;width:40mm;border-bottom:2px dotted #7c3aed"></span>.”</div><p class="ru" style="margin-top:2mm">“Alhamdulillah, aaj main shukar guzaar hoon …”</p>', "pink")}
</div>
<div class="card k-amber grow" style="display:flex;flex-direction:column"><h3>🖍️ Draw yourself doing your favourite routine step!</h3><div class="filler" style="margin:0"><span></span></div></div>'''
    return page("routine", "Morning & Bedtime Routines", "Build independence and Islamic habits at the start and end of every day.", body,
                "Sunrise and moon scenes; step cards with big emojis", "Two picture step-strips (morning/bedtime) with duas in the middle", "🌅")


# ------------------------------------------------------------------ WEEK
DAYS = [
    dict(day="Monday", ur="Peer", e="🌱", theme="Allah Made Me!", color="#16a34a",
         goals=["Know that Allah made him and everything", "Say the sound of the letter of the week", "Count 1–5 objects"],
         topics="Body parts · Letter of the week (e.g. A /a/) · Numbers 1–5 · Circle",
         islamic="Who is Allah? Allah made my eyes, ears, hands. Say <b>SubhanAllah</b> when we see something beautiful.",
         language="'My body' words: eyes, nose, ears, hands, feet. Song: ‘Head, shoulders, knees and toes’. Letter A: apple, ant.",
         numbers="Count fingers, toes, eyes. Count 5 spoons. Find 'how many?' in the room.",
         fun="Mirror game: look in a mirror and name each body part Allah gave you.",
         movement="‘Simon says’ with body parts (touch your nose, wiggle your toes).",
         art="Hand-print art: paint his hand and write ‘Allah made my hands’.",
         sel="Feelings faces: happy & sad. ‘How do you feel today?’",
         ai="<b>Brains & machines:</b> Allah gave us a brain to think. People made machines; machines don't feel or pray.",
         rev="Point to 5 body parts; show letter A; count to 5.",
         note="Keep it light — this is the week starter. Introduce the new letter & number with excitement!"),
    dict(day="Tuesday", ur="Mangal", e="🌸", theme="Allah's Beautiful World", color="#0284c7",
         goals=["Name things in nature Allah made", "Match letter to a picture", "Sort by colour"],
         topics="Nature (sun, moon, trees, water) · Letter sound game · Colours · Sorting",
         islamic="Allah made the sun, moon, rain, trees and animals. Say <b>Alhamdulillah</b> for rain and food.",
         language="Nature words: sun, moon, tree, flower, rain, bird. ‘I spy something that starts with /s/’.",
         numbers="Sort leaves/blocks by colour. Count flowers or stones (1–10).",
         fun="Nature treasure hunt in the garden or balcony with a picture list.",
         movement="Grow like a seed: crouch small, then stretch tall like a tree; sway in the wind.",
         art="Leaf rubbing / leaf collage with glue.",
         sel="Taking turns during the treasure hunt. Saying ‘Your turn, my turn’.",
         ai="<b>Sorting like a computer:</b> computers sort things by rules (colour, size). He sorts too — just like a smart machine!",
         rev="What did Allah make? Name 3 colours. Sort 6 toys into 2 groups.",
         note="Learning outside counts! Let him touch, smell and observe."),
    dict(day="Wednesday", ur="Budh", e="🔷", theme="Shapes, Colours & Patterns", color="#7c3aed",
         goals=["Name 4 shapes", "Copy and continue an AB pattern", "Trace lines & the letter"],
         topics="Shapes (circle, square, triangle, rectangle) · Patterns · Pre-writing · Tracing",
         islamic="The <b>masjid</b> has shapes: dome (circle), door (rectangle), minaret (triangle top), crescent moon.",
         language="Shape words + describing words: big/small, long/short, round. Trace the letter of the week.",
         numbers="Shape hunt at home: count how many circles you find. AB patterns with blocks: red-blue-red-blue.",
         fun="Shape detective: find shapes in the kitchen (plate = circle, book = rectangle).",
         movement="Walk on a shape drawn with tape/chalk on the floor; hop from shape to shape.",
         art="Build a masjid picture from paper shapes (cut & paste).",
         sel="Patience: wait for glue to dry; finish one thing before starting another.",
         ai="<b>Patterns are clues:</b> smart machines learn by finding patterns. ‘What comes next?’ games train his brain the same way.",
         rev="Show me a circle/triangle. Finish the pattern ⭐🌙⭐🌙__.",
         note="Pre-writing lines (straight, zigzag, curves) matter more than perfect letters at age 4."),
    dict(day="Thursday", ur="Jumeraat", e="🤝", theme="Kind Hearts & Helping Hands", color="#db2777",
         goals=["Use kind words (please, thank you, JazakAllah)", "Help in one small chore", "Count to 10 and match quantity"],
         topics="Good manners · Family & community helpers · Numbers to 10 · Vocabulary",
         islamic="The Prophet ﷺ was the kindest. Respect parents, share, smile — <b>a smile is charity</b>.",
         language="Family words: Ammi, Abbu, Dada, Dadi, Nana, Nani, brother, sister. Role-play: shop, doctor.",
         numbers="Set the table: count plates and spoons for each family member (1-to-1 matching).",
         fun="Kindness jar: put a pom-pom/bean in a jar for each kind act today.",
         movement="‘Helper race’: carry soft toys to the toy basket — tidy-up song.",
         art="Make a ‘Thank you’ card for a family member or helper (guard, driver, maasi).",
         sel="Empathy: ‘How would you feel if…?’ Sharing a toy with a sibling/friend.",
         ai="<b>Helpful machines:</b> washing machine, fridge, phone helpers. Machines help us; we say JazakAllah to people.",
         rev="Say 3 polite words. Count 10 claps. Who are our helpers?",
         note="Praise the action, not just the child: ‘You helped Ammi carry bags — that was kind!’"),
    dict(day="Friday", ur="Jumu'ah", e="🕌", theme="Jumu'ah Joy & the Masjid", color="#0d9488",
         goals=["Know Friday is a special day (Jumu'ah)", "Practise wudu steps & salah positions", "Revise the week's letter & number"],
         topics="Jumu'ah · Masjid manners · Wudu & salah awareness · Weekly revision",
         islamic="Ghusl, clean clothes, attar/perfume, go to the masjid (or watch), Surah Al-Kahf listening, send salawat on the Prophet ﷺ.",
         language="Masjid words: imam, adhan, wudu, prayer mat, minaret, dome. Retell: ‘What did you see at the masjid?’",
         numbers="Count rakats with fingers (2 for Fajr). Count prayer mats/shoes in a row.",
         fun="Dress-up & prepare: lay his own prayer mat, wear topi, perfume — ‘Eid feeling every Friday’.",
         movement="Wudu action song and salah positions practice (stand, bow, sujood, sit) slowly & calmly.",
         art="Colour the masjid page; make a paper prayer mat with patterns.",
         sel="Calm & quiet: practise ‘masjid voice’ (whisper) and sitting still for 2 minutes.",
         ai="<b>Humans vs robots:</b> a robot can move, but only people and creation worship Allah. Robots have no heart or soul.",
         rev="Big weekly game: letter hunt, number hunt, shape hunt, dua quiz.",
         note="Award weekly badges today! Make Friday feel special and happy, never stressful."),
    dict(day="Saturday", ur="Hafta", e="🎉", theme="Fun & Revision Day (optional)", color="#ea580c",
         goals=["Revise the week through games", "Free creative play", "Physical activity outdoors"],
         topics="Games · Baking/cooking · Outdoor trip · Weekly star count",
         islamic="Dua when leaving home; Bismillah in the car; ‘Look what Allah made!’ outdoors.",
         language="Picture-book library visit or story-telling with puppets; let him ‘read’ the pictures to you.",
         numbers="Kitchen maths: count & pour (roti dough, fruit chaat — 3 bananas, 2 apples).",
         fun="Revision games: letter fishing, number hopscotch, memory card game.",
         movement="Park, swimming, cycling, obstacle course with pillows.",
         art="Free art — any colours, any picture. Display it on the ‘Gallery wall’.",
         sel="Winning & losing kindly in games: ‘Good game!’",
         ai="<b>Robot chef game:</b> he gives step-by-step instructions to make a sandwich — you do exactly what he says!",
         rev="Count the week's stars and choose a reward from the reward ladder.",
         note="No worksheets needed. Joy is the goal. Short trips = great learning."),
    dict(day="Sunday", ur="Itwaar", e="💚", theme="Family & Islamic Reflection (light)", color="#15803d",
         goals=["Family bonding", "Islamic story & reflection", "Prepare for the new week"],
         topics="Prophet story · Gratitude · Visiting family · Planning",
         islamic="One Prophet story (e.g. Prophet Nuh's ark). Family dhikr: SubhanAllah ×10. Pray for family.",
         language="Talk & listen: ‘Tell Dadi the story you heard today’. Video call grandparents.",
         numbers="Light only: count stars on the chart; count family members at lunch.",
         fun="Family picnic or visit relatives; help prepare a dish for a neighbour (sharing).",
         movement="Family walk; play catch; play-fight carefully with Abbu.",
         art="Draw the story you heard; add it to ‘My Story Book’ folder.",
         sel="‘Thank-you circle’: each family member says one thing they are thankful for.",
         ai="<b>Screen-free day</b> (or very little) — ‘our brains and hearts need rest from screens’.",
         rev="Look through this week's work together and say ‘MashaAllah!’",
         note="Rest is part of learning. Parents: prepare next week's letter & number cards."),
]


def _week_rows(days):
    rows = ""
    for d in days:
        rows += f'''<tr><td style="background:{d["color"]}18"><div class="fred" style="font-size:12px;color:{d["color"]}">{d["e"]} {d["day"]}</div><div class="ru" style="font-size:9px">{d["ur"]}</div></td>
<td><b>{d["theme"]}</b></td><td>{d["islamic"]}</td><td>{d["language"]}</td><td>{d["numbers"]}</td><td>{d["fun"]}<br><i>{d["art"]}</i></td><td>{d["movement"]}</td><td>{d["ai"]}</td></tr>'''
    return f'<table style="font-size:9.6px;line-height:1.32"><tr><th style="width:16mm">Day</th><th style="width:20mm">Theme</th><th>🕌 Islamic</th><th>🔤 Language</th><th>🔢 Numbers</th><th>🎨 Fun & Art</th><th>🤸 Movement</th><th>🤖 AI / Thinking</th></tr>{rows}</table>'


def weekly_table():
    body = f'''
<div class="card soft" style="padding:2mm 3mm"><b>How it works:</b> this is a <b>repeating weekly template</b>. Each week, pick a new <b>Letter of the Week</b>, <b>Number of the Week</b>, <b>Dua of the Week</b> and <b>Shape/Colour</b> from the Monthly Goals page and plug them into the same plan.
<span class="ru">Har hafte naya harf, naya number aur nayi dua — plan wahi rehta hai.</span>
<div class="g4" style="margin-top:2mm">{"".join(f'<div style="background:#fff;border:2px dashed #ea580c;border-radius:3mm;padding:1.5mm 2mm"><b>{k}</b><div class="line" style="height:5mm"></div></div>' for k in ["🔤 Letter of the week","🔢 Number of the week","🤲 Dua of the week","🔷 Shape / colour"])}</div></div>
{_week_rows(DAYS[:4])}
<div class="card k-orange grow" style="display:flex;flex-direction:column"><h3>📝 This week's notes, special events & visits</h3><div class="filler" style="margin:0"><span></span></div></div>'''
    return page("week", "Day-Wise Weekly Plan (1): Mon–Thu", "See the whole week at a glance — what to teach each day, in every learning area.", body,
                "Day colour tags with small emojis", "Fill-in 'of the week' boxes, then a plan table (one row per day)", "📅")


def weekly_table2():
    slots = [("Islamic circle", "🕌", ["Allah made me", "Allah's world", "Masjid shapes", "Kindness ﷺ", "Jumu'ah", "Dua outing", "Prophet story"]),
             ("Session 1 · English", "🔤", ["New letter", "Sound hunt", "Tracing", "Family words", "Revision", "Library", "—"]),
             ("Session 2 · Maths", "🔢", ["Count 1–5", "Sort colours", "Shapes", "Count to 10", "Revision", "Kitchen maths", "Count stars"]),
             ("Hands-on / Art", "🎨", ["Hand-print", "Leaf collage", "Shape masjid", "Thank-you card", "Prayer mat", "Free art", "Story drawing"]),
             ("Movement", "🤸", ["Simon says", "Grow like a tree", "Shape hop", "Helper race", "Salah positions", "Park", "Family walk"]),
             ("Thinking / AI", "🤖", ["Brains & machines", "Sort like a computer", "Patterns", "Helpful machines", "Humans vs robots", "Robot chef", "Screen-free"])]
    head = "".join(f"<th class='center'>{d['e']} {d['day'][:3]}</th>" for d in DAYS)
    rows = "".join(f"<tr><td><b>{e} {n}</b></td>" + "".join(f"<td class='center'>{x}</td>" for x in xs) + "</tr>" for n, e, xs in slots)
    body = f'''{_week_rows(DAYS[4:])}
<div class="card k-orange"><h3>🗓️ Weekly Timetable at a Glance <span class="note" style="font-weight:400">— stick this on the wall</span></h3><table style="font-size:10px"><tr><th>Block</th>{head}</tr>{rows}</table></div>
<div class="g3">{card("🔁 Revision rhythm", "Daily 10-min game · Friday weekly revision · Saturday fun review · last week of month = big review.", "green")}{card("🎒 Prepare on Sunday night", "Letter & number cards · dua card · story book · sensory tray · print day page & star chart.", "blue")}{card("😊 Flexible days", "Tired or unwell? Do Islamic circle + story + play only. Missed days are okay — just continue.", "pink")}</div>'''
    return page("week", "Day-Wise Weekly Plan (2): Fri–Sun & Timetable", "Finish the week with Jumu'ah joy, a fun revision day and a calm family day.", body,
                "Day colour tags; wall-timetable look", "Plan table for Fri–Sun, 6×7 timetable grid, 3 tip cards", "📅")


def weekly_overview():
    """One-page week overview (the full details for each day are on the 7 day pages that follow)."""
    slots = [("Islamic circle", "🕌", ["Allah made me", "Allah's world", "Masjid shapes", "Kindness ﷺ", "Jumu'ah", "Dua outing", "Prophet story"]),
             ("Session 1 · English", "🔤", ["New letter", "Sound hunt", "Tracing", "Family words", "Revision", "Library", "—"]),
             ("Session 2 · Maths", "🔢", ["Count 1–5", "Sort colours", "Shapes", "Count to 10", "Revision", "Kitchen maths", "Count stars"]),
             ("Hands-on / Art", "🎨", ["Hand-print", "Leaf collage", "Shape masjid", "Thank-you card", "Prayer mat", "Free art", "Story drawing"]),
             ("Movement", "🤸", ["Simon says", "Grow like a tree", "Shape hop", "Helper race", "Salah positions", "Park", "Family walk"]),
             ("Thinking / AI", "🤖", ["Brains & machines", "Sort like a computer", "Patterns", "Helpful machines", "Humans vs robots", "Robot chef", "Screen-free"])]
    head = "".join(f"<th class='center'>{d['e']} {d['day'][:3]}</th>" for d in DAYS)
    rows = "".join(f"<tr><td><b>{e} {n}</b></td>" + "".join(f"<td class='center' style='height:11mm;vertical-align:middle'>{x}</td>" for x in xs) + "</tr>" for n, e, xs in slots)
    themes = "".join(f'''<div style="background:{d["color"]}18;border:2px solid {d["color"]};border-radius:3.5mm;padding:1.6mm 1mm;text-align:center">
<div class="em" style="font-size:24px">{d["e"]}</div><div class="fred" style="font-size:12px;color:{d["color"]}">{d["day"]}</div><div class="ru" style="font-size:9px">{d["ur"]}</div>
<div style="font-size:10px;font-weight:700;margin-top:.8mm;line-height:1.2">{d["theme"]}</div></div>''' for d in DAYS)
    body = f'''
<div class="card soft" style="padding:2mm 3mm"><b>How it works:</b> this is a <b>repeating weekly template</b>. Each week, pick a new <b>Letter of the Week</b>, <b>Number of the Week</b>, <b>Dua of the Week</b> and <b>Shape/Colour</b> from the Monthly Goals page and plug them into the same plan. Full details for each day are on the <b>7 day pages</b> that follow.
<span class="ru">Har hafte naya harf, naya number aur nayi dua — plan wahi rehta hai.</span>
<div class="g4" style="margin-top:2mm">{"".join(f'<div style="background:#fff;border:2px dashed #ea580c;border-radius:3mm;padding:1.5mm 2mm"><b>{k}</b><div class="line" style="height:5mm"></div></div>' for k in ["🔤 Letter of the week","🔢 Number of the week","🤲 Dua of the week","🔷 Shape / colour"])}</div></div>
<div class="card k-orange"><h3>🌈 Themes of the week</h3><div style="display:grid;grid-template-columns:repeat(7,1fr);gap:1.6mm">{themes}</div></div>
<div class="card k-orange"><h3>🗓️ Weekly Timetable at a Glance <span class="note" style="font-weight:400">— stick this on the wall</span></h3><table style="font-size:10.5px"><tr><th>Block</th>{head}</tr>{rows}</table></div>
<div class="g3">{card("🔁 Revision rhythm", "Daily 10-min game · Friday weekly revision · Saturday fun review · last week of month = big review.", "green")}{card("🎒 Prepare on Sunday night", "Letter & number cards · dua card · story book · sensory tray · print day page & star chart.", "blue")}{card("😊 Flexible days", "Tired or unwell? Do Islamic circle + story + play only. Missed days are okay — just continue.", "pink")}</div>
<div class="card k-orange grow" style="display:flex;flex-direction:column"><h3>📝 This week's notes, special events & visits</h3><div class="filler" style="margin:0"><span></span></div></div>'''
    return page("week", "Day-Wise Weekly Plan (Overview)", "The whole week at a glance — themes, timetable and the 'of the week' choices. Each day has its own page next.", body,
                "Day colour tags with small emojis", "Of-the-week boxes, 7 theme tiles, 6×7 wall timetable, 3 tip cards, notes", "📅")


def day_page(d):
    c = d["color"]
    sched = [("🕌", "Islamic circle", "10 min"), ("🔤", "Session 1", "20 min"), ("🤸", "Move", "10 min"), ("🔢", "Session 2", "20 min"), ("🎨", "Art / hands-on", "25 min"), ("🔁", "Revision", "10 min")]
    if d["day"] in ("Saturday", "Sunday"):
        sched = [("🕌", "Islamic moment", "10 min"), ("🎲", "Games", "30 min"), ("🌳", "Outdoor", "60+ min"), ("🎨", "Free art", "30 min"), ("📖", "Story", "15 min"), ("⭐", "Star count", "5 min")]
    boxes = [
        ("🎯 Learning Goals", ul(d["goals"]), "green"),
        ("📚 Subjects / Topics", d["topics"], "blue"),
        ("🕌 Islamic Learning", d["islamic"], "teal"),
        ("🗣️ Language Practice", d["language"], "sky"),
        ("🔢 Numbers / Maths", d["numbers"], "orange"),
        ("🎉 Fun Activity", d["fun"], "pink"),
        ("🤸 Movement / Play", d["movement"], "red"),
        ("✂️ Art / Craft / Hands-on", d["art"], "amber"),
        ("💛 Social & Emotional", d["sel"], "pink"),
        ("🤖 AI / Smart-Tech Mini Idea", d["ai"], "purple"),
        ("🔁 Revision", d["rev"], "orange"),
        ("📝 Parent Note", d["note"], "teal"),
    ]
    grid = "".join(card(t, f'<div style="font-size:11.2px">{x}</div>', k) for t, x, k in boxes)
    body = f'''
<div style="display:flex;gap:3mm;align-items:stretch">
  <div style="flex:1;background:{c};color:#fff;border-radius:5mm;padding:3mm 5mm;display:flex;align-items:center;gap:4mm">
    <span class="em" style="font-size:44px">{d["e"]}</span>
    <div><div class="fred" style="font-size:12px;opacity:.85;letter-spacing:.1em;text-transform:uppercase">Today's theme</div><div class="fred" style="font-size:24px">{d["theme"]}</div></div>
  </div>
  <div style="width:46mm;border:2.5px dashed {c};border-radius:5mm;display:grid;place-items:center;text-align:center;font-size:10px;color:#6b7280;padding:2mm">
    <div><div class="em" style="font-size:24px">⭐ 😊 🏅</div>Today's sticker<br>(Aaj ka sticker)</div></div>
</div>
<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:2mm">{"".join(f'<div class="center" style="background:{c}14;border-radius:3mm;padding:1.4mm"><span class="em" style="font-size:18px">{e}</span><div class="fred" style="font-size:10.5px">{t}</div><div style="font-size:9px;color:#6b7280">{m}</div></div>' for e,t,m in sched)}</div>
<div class="g3" style="flex:1;grid-auto-rows:1fr">{grid}</div>
<div style="display:flex;gap:3mm;align-items:center;background:{c}14;border-radius:4mm;padding:2mm 4mm">
  <b class="fred" style="color:{c}">Done today?</b>
  {"".join(f'<span style="font-size:10.5px"><span class="box"></span> {x}</span>' for x in ["Islamic","Language","Numbers","Art","Movement","Revision"])}
  <span class="fred" style="margin-left:auto;color:{c}">MashaAllah! 🌟</span>
</div>'''
    return page("week", f'{d["day"]} <span class="ru" style="font-size:15px;font-weight:400">({d["ur"]})</span>', f'Day plan for {d["day"]} — theme: <b>{d["theme"]}</b>.', body,
                d["fun"].split(":")[0][:70], "Theme banner + sticker box, mini schedule strip, 12-box activity grid, done-today bar", d["e"])
