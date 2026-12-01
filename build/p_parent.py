from lib import *


def parent_guide_1():
    blocks = [
        ("🏡 How to homeschool a 4-year-old", "teal", ["Think <b>‘learning through living’</b>: cooking, shopping, gardening and salah are all lessons.", "Follow the <b>same routine</b> daily; children feel safe with predictable days.", "Set up a small <b>learning corner</b>: low table, tray of materials, books, Qur'an corner.", "Observe what he loves (cars, animals) and teach through it."]),
        ("⏱️ How long should sessions be?", "blue", ["Attention span ≈ <b>age × 2–5 minutes</b> → 10–20 min per activity.", "Total focused ‘table time’: <b>45–75 min a day</b>, broken into 2–3 sessions.", "Stop <b>while he still enjoys it</b> — end on a happy note.", "Best time: morning after breakfast when he's fresh."]),
        ("🕊️ How to avoid pressure", "green", ["Compare him only to <b>himself last month</b>, never to other children.", "If he's tired, cranky or sick — switch to a story or play. That's okay!", "Don't force writing; build hand strength first.", "Remove ‘wrong!’ — say ‘Let's try together’ or ‘Almost!’"]),
        ("😄 Keep learning joyful", "pink", ["Use <b>games, songs, puppets, movement</b> and real objects.", "Give choices: ‘Do you want to trace with blue or green?’", "Laugh, be silly, celebrate. Your energy = his energy.", "Display his work proudly on a ‘Gallery wall’."]),
        ("🔁 How to revise", "orange", ["<b>Daily 10-min</b> revision game in the evening.", "<b>Friday</b> = weekly revision; <b>last week of the month</b> = monthly review.", "Mix old with new: 2 old letters + 1 new letter.", "Revise through life: ‘Find the letter M on the cereal box!’"]),
        ("📵 Manage screen time", "purple", ["WHO: under <b>1 hour/day</b> for ages 3–4; less is better.", "No screens during meals, learning and 1 hour before bed.", "Co-view and talk about it; prefer slow, calm content.", "Use a visual timer; give a 5-minute warning before ‘off’."]),
    ]
    body = '<div class="g2 grow" style="grid-auto-rows:1fr">' + "".join(card(t, ul(i), k) for t, k, i in blocks) + '</div>'
    body += '<div class="card soft center fred" style="font-size:13px">“A child learns more from <b>what you do</b> than from what you say.” — Be the Muslim you want him to become. 💚</div>'
    return page("parent", "Parent Guide (1): Teaching the Right Way", "Practical guidance on how, how long and how gently to homeschool a 4-year-old.", body,
                "Parent and child reading together; small clock & smiling sun icons", "Six guidance cards in a 2×3 grid, quote strip at the bottom", "👨‍👩‍👦")


def parent_guide_2():
    blocks = [
        ("🌙 Building Islamic character alongside academics", "green", ["Start every session with <b>Bismillah</b>; end with <b>Alhamdulillah</b>.", "Connect every subject to Allah: counting → ‘Allah made 5 fingers’; shapes → masjid.", "Teach manners <b>in the moment</b> (sharing, Salam, sorry).", "Make dua for him <b>out loud</b> so he hears it: ‘Ya Allah, make Muhammad a good Muslim.’", "Tell a Prophet story every week."]),
        ("🧠 How young children learn best", "blue", ["<b>Concrete → picture → symbol</b>: 3 real apples → picture of 3 → numeral 3.", "<b>Repetition</b> in many ways (song, game, art, movement).", "<b>Talking</b>: describe, ask, wait for answers (count to 5 silently!).", "<b>Sleep, food & play</b> are learning too."]),
        ("🚩 When to seek advice", "red", ["Not speaking in short sentences by 4, or hard to understand by family.", "Not responding to his name / poor eye contact.", "Very strong difficulty with movement or hand use.", "→ Talk to your paediatrician. Early help is a blessing, not a label."]),
        ("👨‍👩‍👦 Teamwork at home", "orange", ["Abbu takes one area (e.g. outdoor + story).", "Grandparents can do Qur'an listening, stories, duas.", "Older siblings can be ‘teachers’ for a game.", "Parents rest too — a calm parent is the best teacher."]),
    ]
    week = '<table style="font-size:10.5px"><tr><th>When</th><th>What to do (5–20 min)</th></tr>' + "".join(f"<tr><td><b>{a}</b></td><td>{b}</td></tr>" for a, b in [("Sunday night", "Choose letter, number, dua, shape, story of the week. Print pages, prepare a tray."), ("Each day", "Follow the day page; tick ‘Done today?’; give stars."), ("Friday", "Weekly revision game + badges + reward ladder."), ("End of month", "Fill the monthly progress sheet; adjust next month's plan.")]) + '</table>'
    body = '<div class="g2" style="grid-auto-rows:auto">' + "".join(card(t, ul(i), k) for t, k, i in blocks) + '</div>' + card("🗓️ Your planning rhythm", week, "teal") + \
        '<div class="card k-amber"><h3>🤲 A dua for parents</h3><div class="ar center" style="font-size:20px">رَبَّنَا هَبْ لَنَا مِنْ أَزْوَاجِنَا وَذُرِّيَّاتِنَا قُرَّةَ أَعْيُنٍ وَاجْعَلْنَا لِلْمُتَّقِينَ إِمَامًا</div><div class="note center"><i>Rabbana hab lana min azwajina wa dhurriyyatina qurrata a‘yunin waj‘alna lil-muttaqina imama</i> — Our Lord, grant us from our spouses and children comfort to our eyes, and make us leaders of the righteous. (Al-Furqan 25:74)</div></div>' + notes_card("📝 Our family's own homeschool notes & ideas", "teal")
    return page("parent", "Parent Guide (2): Islamic Character & Planning", "Raise a good Muslim and a happy learner together — plus a simple weekly planning rhythm.", body,
                "Family making dua; calendar icon", "Four guidance cards, planning table, parents' dua banner", "🌙")


def materials():
    mats = [("🖍️", "Crayons (thick)", "Must"), ("✏️", "Pencils (short/triangular)", "Must"), ("🖊️", "Washable markers", "Must"), ("🧴", "Glue sticks", "Must"),
            ("📜", "Chart paper", "Must"), ("🃏", "Flashcards (ABC, 123, duas)", "Must"), ("🫧", "Clay / play-dough", "Must"), ("🧱", "Building blocks", "Must"),
            ("📚", "Picture books (Islamic + English)", "Must"), ("✂️", "Child-safe scissors", "Must"), ("🔴", "Counters / buttons / beads", "Must"), ("⭐", "Reward stickers", "Must"),
            ("⬜", "Small whiteboard + markers", "Must"), ("🎨", "Paint & brushes", "Nice"), ("🧩", "Puzzles (12–24 pcs)", "Nice"), ("🎲", "Dice & simple board games", "Nice"),
            ("📏", "Tongs, pegs, tweezers", "Nice"), ("🗂️", "Plastic sleeves (reuse worksheets)", "Nice"), ("🧺", "Trays & baskets", "Nice"), ("🧸", "Puppets / soft toys", "Nice"),
            ("🕌", "Small prayer mat & topi", "Must"), ("📖", "Qaida / Qur'an + rehal", "Must"), ("📿", "Counting tasbeeh (kids)", "Nice"), ("⏲️", "Visual timer", "Nice")]
    grid = '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:2mm">' + "".join(f'<div style="display:flex;gap:2mm;align-items:center;background:{"#ecfeff" if p=="Must" else "#fff"};border:1.5px solid #a5f3fc;border-radius:3mm;padding:1.4mm 2mm"><span class="em" style="font-size:24px">{e}</span><div style="flex:1;font-size:10.8px;font-weight:700;line-height:1.2">{t}<div class="pill" style="--c:{"#0e7490" if p=="Must" else "#94a3b8"};font-size:8.5px;margin-top:.4mm">{"MUST-HAVE" if p=="Must" else "NICE-TO-HAVE"}</div></div><span class="box"></span></div>' for e, t, p in mats) + '</div>'
    free = ["Empty boxes & toilet rolls (robots, rockets)", "Bottle caps (counting, colour sorting)", "Old magazines (cut & paste)", "Rice, lentils, chickpeas (sensory trays)", "Leaves, stones, sticks (nature maths)", "Spoons, bowls, cups (pouring, measuring)", "Socks (matching)", "Old calendars (numbers)"]
    body = f'<div class="card k-teal"><h3>🛒 Shopping checklist</h3>{grid}</div><div class="g2">{card("♻️ Free materials at home", ul(free), "green")}{card("🧰 Set up a learning corner", ul(["Low table & chair, good light, near a window.","Open shelves with <b>3–4 trays only</b>; rotate weekly.","Wall: alphabet chart, number line, star chart, ‘Gallery wall’.","A soft <b>Qur\'an & story corner</b> with cushions.","Keep scissors, glue and small items in a parent box."]), "sky")}</div>' + \
        '<div class="card soft"><b>💰 Budget tip:</b> you don\'t need expensive kits. A tray, crayons, paper, play-dough, a few good books and <b>your time</b> are enough. <span class="ru">Mehngi cheezon ki zaroorat nahi — waqt aur pyaar sab se zaroori hai.</span></div>' + notes_card("🛍️ Other things to buy / borrow / make", "teal")
    return page("parent", "Materials List", "Simple, affordable materials for a full year of homeschooling — tick what you have.", body,
                "Flat-lay of crayons, scissors, blocks, books", "4-column checklist with must/nice tags, free-materials and learning-corner cards", "🧰")


MONTHS = [
    ("1", "Settling In 🌱", "Allah made me · Bismillah · Salam", "A, M, S, T + his name", "1–5 · circle, square · red, blue", "Routine, handwashing, tidy-up"),
    ("2", "My Family ❤️", "Respect parents · dua for parents · Alhamdulillah", "P, I, N, D", "Count to 10 · triangle · yellow, green", "Dressing, saying please/thank you"),
    ("3", "Allah's World 🌳", "Who made it? SubhanAllah · Kalima", "O, C, G, H", "Numerals 1–10 · sorting by colour", "Sharing & turn-taking"),
    ("4", "Animals 🐫", "Prophet Nuh's ark · kind to animals · Al-Kawthar", "E, U, R, L", "More/less · AB patterns · rectangle", "Feelings words, calming down"),
    ("5", "My Body & Health 🧼", "Wudu steps · toilet duas · cleanliness", "F, B, K, J", "1–15 · oval, star · measuring big/small", "Healthy food, brushing alone"),
    ("6", "Masjid & Salah 🕌", "5 prayers · salah positions · Al-Ikhlas", "W, V, Y, Z, Q, X — all 26!", "1–20 rote · ten-frames · heart, diamond", "Following 2-step instructions"),
    ("7", "Our Prophet ﷺ 💚", "Seerah stories · Sunnahs · salawat", "Revise A–Z sounds; first-sound games", "Count 20 objects · AAB patterns", "Independence: pour, serve"),
    ("8", "Helpers & Community 👮", "Kindness, smiling = sadaqah", "Rhyming words (cat-hat) · blending 2 sounds", "Number order 1–20 · shape pictures", "Polite talk with guests"),
    ("9", "Food & Farming 🌾", "Food duas · don't waste · Alhamdulillah", "Blending CVC: c-a-t, s-u-n", "Adding 1 more with objects · sorting by 2 rules", "Helping in kitchen safely"),
    ("10", "Weather & Seasons ☀️", "Rain dua awareness · Allah sends rain", "CVC words + 5 sight words (I, a, the, is, my)", "Taking away 1 · measuring with hands", "Responsibility: daily job"),
    ("11", "Ramadan / Eid Spirit 🌙", "Fasting awareness · sadaqah · Al-Fatiha (with help)", "Writing his name · 10 sight words", "Simple graphs (count & colour) · calendar days", "Generosity, patience"),
    ("12", "Celebrate & Review 🏆", "My Muslim identity · all duas review", "Read simple CVC words · picture-book ‘reading’", "Revise 1–20 · patterns · shapes", "Confidence: show & tell"),
]


def monthly():
    rows = "".join(f'<tr><td class="center"><span class="pill" style="--c:#c2410c;font-size:11px">M{m}</span></td><td><b class="fred" style="font-size:11.5px">{t}</b></td><td>{i}</td><td>{e}</td><td>{n}</td><td>{l}</td><td class="center"><span class="box"></span></td></tr>' for m, t, i, e, n, l in MONTHS)
    body = f'''<div class="card soft">A <b>12-month roadmap</b>. About <b>1 letter per week</b> (4 per month) with lots of revision. Don't rush — if he needs more time, <b>repeat the month</b>. Each month has a theme that links Islamic, academic and life skills. <span class="ru">Har maheene ka aik theme — zaroorat ho to dobara karein.</span></div>
<table style="font-size:10.2px"><tr><th>#</th><th>Theme</th><th>🕌 Islamic</th><th>🔤 Letters / phonics</th><th>🔢 Numbers / maths</th><th>💛 Life skills</th><th>Done</th></tr>{rows}</table>
<div class="g3">{card("🏁 By 6 months he can…", ul(["Recognise most letters & many sounds","Count to 20, recognise 1–10","Know 6 duas & 2 surahs","Do wudu steps with help"]), "green")}{card("🏆 By 12 months he can…", ul(["Blend simple CVC words","Write his name (with help)","Add/take away 1 with objects","Recite 3–4 surahs & 8 duas"]), "blue")}{card("❤️ Always", ul(["Loves Allah & the Prophet ﷺ","Uses Islamic manners","Enjoys learning & books","Feels confident & safe"]), "pink")}</div>
{notes_card("✏️ Our adjustments (months repeated, extra topics, his interests to add)", "orange")}'''
    return page("monthly", "Monthly Learning Goals (12-Month Roadmap)", "Clear monthly milestones and targets so you always know what comes next.", body,
                "Month badges M1–M12 on a winding road", "Intro note, 12-row roadmap table, 6- and 12-month milestone cards", "🗓️")


SKILLS = {
    "🔤 Language & Literacy": ["Recognises letters A–Z", "Says letter sounds", "Hears first sound in words", "Recognises his name", "Speaks in full sentences", "Retells a short story", "Follows 2–3 step instructions", "Knows 100+ words"],
    "🔢 Numbers & Thinking": ["Counts to 20", "Counts 10 objects (1-to-1)", "Recognises numerals 1–10", "Names 6 shapes", "Names 8 colours", "Continues AB pattern", "Sorts by 2 rules", "Understands more/less"],
    "✏️ Fine & Gross Motor": ["Tripod pencil grip", "Traces lines & letters", "Cuts with scissors", "Colours inside lines (mostly)", "Hops on one foot", "Catches a ball", "Climbs stairs alternating feet", "Builds tower of 10 blocks"],
    "🕌 Islamic": ["Says Kalima", "Knows 6+ duas", "Recites 2+ surahs", "Names 5 prayers", "Knows wudu steps", "Uses Islamic phrases", "Knows our Prophet ﷺ", "Shows good manners"],
    "💛 Social, Emotional & Life": ["Names feelings", "Shares & takes turns", "Dresses himself", "Uses toilet independently", "Tidies up", "Plays with others", "Separates calmly", "Tries new things"],
    "🤖 AI & Smart Thinking": ["Knows machines are made by people", "Follows/gives step instructions", "Plays if-then games", "Asks before screens", "Stops screen when timer rings", "Creates with tech (with parent)", "", ""],
}


def skill_checklist():
    blocks = ""
    for title, items in SKILLS.items():
        rows = "".join(f'<tr><td>{i}</td><td class="center"><span class="box"></span></td><td class="center"><span class="box"></span></td><td class="center"><span class="box"></span></td><td class="center"><span class="box"></span></td></tr>' for i in items if i)
        blocks += f'<div class="card" style="padding:1.6mm 2.4mm"><h3 style="font-size:12px">{title}</h3><table class="compact" style="font-size:9.8px"><tr><th>Skill</th><th class="center">M3</th><th class="center">M6</th><th class="center">M9</th><th class="center">M12</th></tr>{rows}</table></div>'
    body = f'<div class="card soft" style="padding:2mm 3mm">Tick at <b>month 3, 6, 9 and 12</b>. Use ⭐ (can do alone), 🙂 (with help) or 🌱 (still practising). Every child grows at his own pace — this shows <b>progress</b>, not a pass/fail. <span class="ru">Yeh imtihaan nahi — sirf taraqqi dekhne ke liye.</span></div><div class="g2 grow" style="gap:2.4mm">{blocks}</div>'
    return page("progress", "Skill Checklist (Whole Year)", "One page to see growth in every area across the year.", body,
                "Small growth-chart plant icons per area", "Six skill tables (2×3) with quarterly tick columns", "📋")


def weekly_review():
    def wk(n):
        return f'''<div class="card" style="padding:1.8mm 2.6mm"><h3 style="font-size:12.5px">📅 Week {n} <span class="note" style="font-weight:400">· Dates: __________ · Letter: ___ · Number: ___ · Dua: ________</span></h3>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:2mm;font-size:10.3px">
<div><b>⭐ Stars earned</b><div class="line"></div></div><div><b>🏅 Badge won</b><div class="line"></div></div><div><b>😊 He loved…</b><div class="line"></div></div><div><b>🌱 Practise more…</b><div class="line"></div></div></div>
<div style="font-size:10.3px;margin-top:1mm">Mood this week: <span class="em">😄 🙂 😐 😟</span> &nbsp; Energy: <span class="em">🔋🔋🔋</span> &nbsp; Routine kept? <span class="box"></span> yes <span class="box"></span> partly</div></div>'''
    body = f'<div class="card soft" style="padding:2mm 3mm">Fill every <b>Friday</b> in 5 minutes. Look back after 4 weeks — you will be amazed, MashaAllah! ✨</div>' + "".join(wk(n) for n in range(1, 6)) + notes_card("🌟 Month reflection: biggest win · what to change next month", "pink")
    return page("progress", "Weekly Review", "A 5-minute Friday reflection: what went well, what to practise, how he felt.", body,
                "Calendar pages with a smiley sticker", "Five stacked weekly review cards", "🗒️")


def monthly_progress():
    areas = ["🔤 Letters & phonics", "🗣️ Speaking & listening", "🔢 Numbers & maths", "🔷 Shapes, colours, patterns", "✏️ Pencil control & art", "🤸 Physical movement", "🕌 Duas, surahs & manners", "💛 Feelings & social", "🧼 Independence & habits", "🤖 Thinking & tech habits"]
    rows = "".join(f'<tr><td>{a}</td><td class="center" style="font-size:20px;color:#f59e0b;letter-spacing:2px;padding:.6mm">☆☆☆☆☆</td><td></td></tr>' for a in areas)
    body = f'''<div class="card k-teal" style="padding:2mm 3mm"><b>Month:</b> ____________ &nbsp; <b>Theme:</b> ________________ &nbsp; <b>Age:</b> ____ years ____ months &nbsp; <b>Height / weight:</b> ________</div>
<table style="font-size:10.8px"><tr><th>Area</th><th class="center" style="width:34mm">Colour the stars</th><th>Notes / examples</th></tr>{rows}</table>
<div class="g2">{card("💪 Strengths (MashaAllah!)", '<div class="line"></div><div class="line"></div><div class="line"></div><div class="line"></div>', "green")}{card("🌱 Areas to improve (gently)", '<div class="line"></div><div class="line"></div><div class="line"></div><div class="line"></div>', "orange")}</div>
{card("👀 Parent observation section", '<div class="g2" style="font-size:10.5px"><div><b>New words / sentences he said:</b><div class="line"></div><div class="line"></div><b>What made him curious:</b><div class="line"></div></div><div><b>Behaviour & manners I noticed:</b><div class="line"></div><div class="line"></div><b>Plan for next month:</b><div class="line"></div></div></div>', "purple")}
{notes_card("📸 Stick a photo / drawing from this month", "amber")}'''
    return page("progress", "Monthly Progress Sheet", "Monthly snapshot of growth in every area, with strengths, improvement notes and parent observations.", body,
                "Star rating rows; photo frame", "Info bar, 10-area star-rating table, strengths/improve cards, observation box, photo box", "📈")


def summary():
    pts = [("🤲", "Allah first", "Begin with Bismillah, link every lesson to Allah, build love not fear."), ("⏰", "Routine", "Same daily flow; 60–75 min focused learning; lots of play and rest."),
           ("📅", "Weekly template", "Mon–Fri themes, Saturday fun revision, Sunday family & reflection."), ("🔤", "Academics", "1 letter & 1 number a week; concrete → picture → symbol."),
           ("🎨", "Fun & senses", "Sensory trays, movement breaks, stories, cut-and-paste."), ("🕌", "Islamic tarbiyah", "Duas, surahs, Sunnah, manners, masjid — by example and joy."),
           ("🤖", "AI awareness", "Machines are made by people, can be wrong; unplugged logic; safe screens."), ("⭐", "Rewards", "Stars, badges and time together; praise effort."),
           ("📈", "Track", "Weekly 5-min review, monthly sheet, quarterly checklist.")]
    grid = '<div class="g3" style="gap:2.4mm">' + "".join(f'<div style="background:#ccfbf1;border-radius:4mm;padding:2mm 3mm"><div style="display:flex;gap:2mm;align-items:center"><span class="em" style="font-size:24px">{e}</span><span class="fred" style="font-size:13px;color:#0f766e">{t}</span></div><div style="font-size:10.5px">{d}</div></div>' for e, t, d in pts) + '</div>'
    body = f'''<div class="card soft"><b>In one sentence:</b> Teach {CHILD} a little every day, through play and love, with Allah at the centre — and celebrate every step. <span class="ru">Thora thora roz, khel aur pyaar ke saath, Allah ko markaz bana kar.</span></div>
{grid}
<div class="card k-green center" style="padding:3mm"><div class="ar" style="font-size:22px">رَبِّ زِدْنِي عِلْمًا</div><div class="fred" style="font-size:14px">Rabbi zidni ‘ilma — “My Lord, increase me in knowledge.”</div></div>
<div class="g2">{card("📝 Our family promise", '<div style="font-size:11px">We will learn together with patience, kindness and joy. We will make dua for each other, and we will be proud of every small step.</div><div style="display:flex;justify-content:space-between;margin-top:5mm;font-size:10.5px"><span>Ammi: ________</span><span>Abbu: ________</span><span>Muhammad: ✋</span></div><div class="note">(Muhammad puts his handprint!)</div>', "teal")}
<div class="center" style="display:flex;flex-direction:column;align-items:center;justify-content:center">{svg_masjid(150)}<div class="fred" style="font-size:15px;color:#0f766e">May Allah bless your journey, {CHILD}! 🌙⭐</div></div></div>
{notes_card("🤲 Our family duas for Muhammad's learning journey", "green")}'''
    return page("start", "Final Summary", "The whole roadmap on one page — come back to it whenever you need direction.", body,
                "Masjid with moon; handprint area", "One-line mission, 9 summary tiles, dua banner, family promise", "🌟")
