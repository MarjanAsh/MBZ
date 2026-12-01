from lib import *
from p_fun_islamic import tiles


# ------------------------------------------------------------------ AI
def what_is_ai():
    sort_rows = "".join(f'<div style="display:flex;align-items:center;gap:2mm;margin:.5mm 0"><span class="em" style="font-size:20px">{e}</span><span style="font-size:10.5px;flex:1">{t}</span><span class="box"></span> <span style="font-size:9.5px">smart machine</span> <span class="box"></span> <span style="font-size:9.5px">not</span></div>' for e, t in [("🤖", "Robot vacuum"), ("📱", "Phone that talks back"), ("🥄", "Spoon"), ("🚗", "Self-driving car"), ("🧸", "Teddy bear"), ("🗣️", "Voice assistant")])
    html = f'''<div style="display:flex;gap:4mm;align-items:center"><div>{robot_svg(105)}</div>
<div class="speech" style="--c:#7c3aed;flex:1;font-size:13px;line-height:1.55">🤖 “Hi! I am a <b>smart machine</b>. People made me. I can <b>look for patterns</b>, follow <b>instructions</b> and answer some questions. This is called <b>AI</b> — <i>Artificial Intelligence</i> — it means a computer that has <b>learned</b> from lots and lots of examples.<br>But I have <b>no heart</b>, I don't feel, I don't pray, and I can make <b>mistakes</b>! <b>Allah</b> made people with real brains and hearts. 💜”</div></div>
<div class="g2" style="gap:3mm;margin-top:1.6mm"><div><div class="fred" style="font-size:12px;color:#6d28d9">Is it a smart machine? Tick ✔</div>{sort_rows}</div>
<div style="background:#f5f3ff;border-radius:3mm;padding:2mm;font-size:10.5px"><div class="fred" style="font-size:12px;color:#6d28d9">🧠 People vs 🤖 Machines</div>
<table style="font-size:10px;margin-top:1mm"><tr><th>People (Allah made)</th><th>Machines (people made)</th></tr><tr><td>Feel happy & sad 😊</td><td>No feelings</td></tr><tr><td>Pray to Allah 🤲</td><td>Cannot worship</td></tr><tr><td>Think & choose good</td><td>Follow instructions</td></tr><tr><td>Learn by living</td><td>Learn from examples</td></tr></table></div></div>'''
    return topic_page("ai", "What is AI? Smart Machines", "Introduce AI as ‘a computer that learns from examples’ — in a safe, playful way, with Allah as the true Creator.",
        ["AI = smart machines", "People make machines", "Machines learn from examples", "Machines can be wrong", "Allah made people special"],
        ["Use the words <b>‘smart machine’</b> and <b>‘helper’</b>; keep it 5 minutes.", "Point out AI in daily life: maps, voice assistant, photo face-unlock.", "Always add: ‘<b>Machines help, but we ask Ammi/Abbu first.</b>’", "Keep AI tools in the <b>parent's hands</b> — he watches with you."],
        ["<b>Robot dance:</b> move stiffly like a robot, then like a human.", "<b>Build a robot</b> from boxes, bottle caps and foil.", "<b>Teach the robot:</b> show 5 apples — ‘now the robot knows apples!’", "<b>Spot the smart machine</b> walk around the house."],
        html, "Colour the friendly robot · Tick smart machines vs normal things · Draw your own helper robot · Machines vs living things sort",
        ["Who made robots? Who made people?", "Can a robot make mistakes?", "Name one smart machine at home."],
        ["Says ‘AI is a smart machine’", "Knows people make machines", "Knows machines can be wrong", "Asks parent before using tech"],
        "Friendly purple robot with speech bubble", icon="🤖", practice_title="🤖 Meet the smart machine")


def thinking_games():
    grid = ""
    path = {(0, 0): "🤖", (3, 3): "🍎", (1, 2): "🪨", (2, 0): "🪨"}
    for r in range(4):
        for c in range(4):
            grid += f'<div style="width:11mm;height:11mm;border:1.5px solid #c4b5fd;display:grid;place-items:center;background:{"#f5f3ff" if (r+c)%2 else "#fff"}" class="em"><span style="font-size:20px">{path.get((r,c),"")}</span></div>'
    arrows = "".join(f'<span class="circ" style="width:8mm;height:8mm"></span>' for _ in range(6))
    seq = "".join(f'<div class="center" style="border:2px dashed #c4b5fd;border-radius:3mm;padding:1mm"><div class="em" style="font-size:24px">{e}</div><div style="font-size:9.5px">{t}</div><div class="circ" style="width:6mm;height:6mm;margin-top:.5mm"></div></div>' for e, t in [("🍞", "bread"), ("🧈", "butter"), ("🥪", "eat!"), ("🧼", "wash hands")])
    ifthen = "".join(f'<div style="font-size:10.5px;margin:.6mm 0;background:#f5f3ff;border-radius:2mm;padding:.6mm 2mm"><b>IF</b> {a} → <b>THEN</b> {b}</div>' for a, b in [("I show 🟢", "you jump!"), ("I show 🔴", "you freeze!"), ("it is raining 🌧️", "we take an umbrella ☂️"), ("someone sneezes 🤧", "we say Yarhamukallah")])
    html = f'''<div class="g3" style="grid-template-columns:auto 1fr 1fr;gap:4mm"><div><div class="fred" style="font-size:12px;color:#6d28d9">1. Robot path 🤖→🍎</div><div style="display:grid;grid-template-columns:repeat(4,11mm);margin-top:1mm">{grid}</div><div style="font-size:9.5px;margin-top:1mm">Draw arrows ⬆️⬇️⬅️➡️ (avoid the 🪨):</div><div style="display:flex;gap:1mm;flex-wrap:wrap">{arrows}</div></div>
<div><div class="fred" style="font-size:12px;color:#6d28d9">2. Put in order (1, 2, 3, 4)</div><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:1.2mm;margin-top:1mm">{seq}</div><div style="font-size:9.5px;margin-top:1mm">Hmm… which comes <b>first</b>? (Wash hands!) Computers need steps in the right order too.</div></div>
<div><div class="fred" style="font-size:12px;color:#6d28d9">3. IF… THEN… game</div>{ifthen}</div></div>'''
    return topic_page("ai", "Patterns, Logic & Thinking Games", "Grow the ‘computer-thinking’ skills behind AI: patterns, sequences, instructions and if-then rules — without screens.",
        ["Step-by-step instructions", "Sequencing (order)", "If–then rules", "Directions (up, down, left, right)", "Spotting patterns & mistakes"],
        ["These are <b>unplugged</b> (no-screen) coding games — perfect for age 4.", "Say: ‘A robot only does <b>exactly</b> what we say — let's give clear steps!’", "Let him <b>find the bug</b> (mistake) and fix it — celebrate fixing.", "Use real floor tiles or a tape grid as a big game board."],
        ["<b>Be the robot:</b> he says ‘2 steps forward, turn’ — you obey (be silly!).", "<b>Treasure map:</b> arrows on paper lead to a hidden treat.", "<b>Robot chef:</b> instructions for making a sandwich.", "<b>Pattern detective:</b> find patterns on clothes, tiles, rugs."],
        html, "Arrow mazes · Number the steps (getting dressed, wudu) · If–then picture match · Pattern bead strings · 'Find the mistake' in a sequence",
        ["What does a robot need? (clear steps!)", "What comes first: shoes or socks?", "If the light is red, then…?"],
        ["Follows 3 directions", "Orders 3–4 picture steps", "Plays if–then games", "Gives a simple instruction"],
        "Grid board with robot and apple; sequence cards", icon="🧠", practice_title="🧠 Unplugged coding games")


def safe_tech():
    rules = [("🙋", "Ask first", "I ask Ammi/Abbu before using any screen."), ("👨‍👩‍👦", "Watch together", "I watch with a grown-up, in the living room."), ("⏲️", "Timer rule", "When the timer rings, screen goes off — no fuss."),
             ("🙈", "Tell if scared", "If I see something bad or scary, I tell a grown-up."), ("🤫", "Keep private", "I never tell my name/address to a screen or stranger."), ("🌙", "No screen at bedtime", "Screens sleep before I sleep (1 hour before bed)."),
             ("🍽️", "No screens at meals", "Mealtime is family talk time."), ("🌳", "Play first", "Real play, books and outdoors come before screens.")]
    va = '<div style="background:#f5f3ff;border-radius:3mm;padding:1.6mm 2.4mm;font-size:10.5px;margin-top:1.6mm"><b class="fred" style="color:#6d28d9">🗣️ Voice assistant fun (with parent):</b> “What sound does a camel make?” · “Play Surah Al-Ikhlas” · “What\'s the weather today?” — Then talk: <i>“The assistant doesn\'t really know you; it finds answers from the internet. It can be wrong. We check with Ammi/Abbu or a book.”</i></div>'
    crea = '<div style="background:#fdf4ff;border-radius:3mm;padding:1.6mm 2.4mm;font-size:10.5px;margin-top:1.4mm"><b class="fred" style="color:#a21caf">🎨 Creativity with technology:</b> take photos of shapes on a walk · record him reciting a surah to send to Dada · together, use a kids\' drawing app for 10 min · ask an AI image tool (parent typing) to draw ‘a camel reading a book’ and then <b>he</b> draws his own version on paper.</div>'
    html = f'<div class="fred" style="font-size:12px;color:#6d28d9">🛡️ My 8 Screen Rules (stick on the fridge!)</div>{tiles(rules,4,"#f5f3ff","#6d28d9")}{va}{crea}'
    return topic_page("ai", "Voice Assistants, Safe Screens & Creative Tech", "Use technology safely and creatively — the child stays in charge of screens, not the other way round.",
        ["What voice assistants do", "Screen rules", "Online safety (simple)", "Tech for creating, not only watching", "Telling a grown-up"],
        ["Follow WHO guidance: <b>no more than 1 hour</b> of screen time a day at age 3–4 — <b>less is better</b>.", "Choose <b>slow, calm</b> content (Islamic nasheeds without music, nature, letter songs).", "<b>Co-view</b>: talk about what you watch together.", "No devices in the bedroom; use parental controls & kids profiles."],
        ["<b>Screen-time tokens:</b> 2 tokens = 2 × 15 min, he chooses when.", "<b>Ask the assistant</b> one question a day — then check in a book.", "<b>Photo hunt:</b> he photographs 5 circles at home.", "<b>Record & listen:</b> record his surah, he listens back proudly."],
        html, "Colour the screen-rules poster · Good choice / bad choice sorting (play outside vs. screen at dinner) · Draw the timer clock · My tech helper badge",
        ["Who do we ask before using the tablet?", "What do we do if we see something scary?", "When the timer rings, what happens?"],
        ["Asks before using screens", "Stops when timer rings", "Tells a parent if scared", "Uses tech to create something"],
        "Screen-rules poster with icons; child and parent co-viewing", icon="🛡️", practice_title="🛡️ Safe & smart with screens")


def ai_parent():
    blocks = [
        ("🎯 What to teach at 4", ["AI = a machine that learned from examples.", "Machines can help, and can be <b>wrong</b>.", "People (and Allah's creation) have hearts, feelings and choices.", "Ask a grown-up first, always."]),
        ("🚫 What NOT to do", ["No unsupervised AI chatbots, video apps or autoplay.", "No AI ‘friend’ or companion apps for children.", "Don't let a device answer every question — <b>you</b> are his first teacher.", "Avoid devices as a reward for calm, or to stop crying."]),
        ("✅ Safe ways to use AI together", ["Parent types; child gives ideas (‘a story about a kind camel’).", "Make a custom bedtime story with his name & Islamic values.", "Generate colouring pages to print (check images first).", "Ask for <b>activity ideas</b>, then do them offline."]),
        ("🧭 Islamic lens on tech", ["Tech is a <b>ni'mah</b> (blessing) — use it for good, thank Allah.", "Protect the eyes and heart from bad things.", "Real people & manners come first: Salam before screens.", "Teach <b>‘halal use’</b>: good content, good time, good amount."]),
        ("📏 Screen-time plan", ["<b>Weekdays:</b> 0–30 min, educational, co-viewed.", "<b>Weekend:</b> up to 1 hour total, split up.", "<b>Sunday:</b> screen-free family day (try it!).", "Parents model it: phones away during learning time."]),
        ("🌱 Skills that matter for an AI future", ["Curiosity & asking good questions.", "Creativity, drawing, building, storytelling.", "Kindness, honesty, teamwork — AI can't replace character.", "Logic & patterns through play (see p. Thinking Games)."]),
    ]
    html = '<div class="g3" style="gap:2.4mm;height:100%;grid-auto-rows:1fr">' + "".join(card(t, ul(i), "purple") for t, i in blocks) + "</div>"
    body = f'<div class="card soft"><b>Why teach AI at 4?</b> Your son is growing up with AI everywhere. The goal is <b>not</b> to use more screens — it is to give him the right <b>ideas</b> (machines are made by people, can be wrong, need clear instructions) and the right <b>habits</b> (ask, limit, create, tell). <span class="ru">Maqsad: zyada screen nahi, balkay sahi soch aur sahi aadatein.</span></div><div class="grow">{html}</div>' + \
        f'<div class="g2">{review(["Do we have family screen rules on the fridge?","Did he use any tech to <b>create</b> this week?","Did we play 2+ unplugged logic games?"], "🔁 Parent weekly check")}{progress_check(["Screen time within limit","Co-viewed all content","Played unplugged coding games","Used AI only with parent"], "✅ Family Progress Check")}</div>'
    return page("ai", "Parent Guide: Teaching AI Safely", "Clear guidance for parents on introducing AI and technology to a 4-year-old in a safe, Islamic and healthy way.", body,
                "Shield and lightbulb icons; parent & child at a table", "Intro note, six guidance cards (3×2), weekly check + progress check", "🧭")


# ------------------------------------------------------------------ REWARDS
def reward_chart():
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    tasks = [("🤲", "Islamic circle / dua"), ("🔤", "Letters & phonics"), ("🔢", "Numbers & maths"), ("🎨", "Art / hands-on"), ("🤸", "Movement & outdoor"), ("🧸", "Tidied up toys"), ("💛", "Kind & helpful"), ("😴", "Bedtime on time")]
    rows = "".join(f'<tr><td style="white-space:nowrap"><span class="em">{e}</span> <b>{t}</b></td>' + "".join('<td class="center" style="height:12.5mm;vertical-align:middle"><span class="em" style="font-size:26px;opacity:.13">⭐</span></td>' for _ in days) + "</tr>" for e, t in tasks)
    html = f'''<div style="display:flex;align-items:center;gap:3mm"><div style="flex:1;background:linear-gradient(90deg,#f59e0b,#fbbf24);border-radius:5mm;padding:3mm 5mm;color:#451a03"><div class="fred" style="font-size:22px">⭐ {CHILD}'s Star Chart</div><div class="fred" style="font-size:12px">Week of: ________________ · Letter: ____ · Number: ____</div></div>
<div class="center" style="border:3px dashed #f59e0b;border-radius:5mm;padding:2mm 4mm"><div class="fred" style="font-size:11px">Total stars</div><div style="width:20mm;height:12mm;border-bottom:2px solid #f59e0b"></div></div></div>
<table style="font-size:11.5px"><tr><th>Activity</th>{"".join(f"<th class='center'>{d}</th>" for d in days)}</tr>{rows}
<tr><td><b>😊 Smiley of the day</b></td>{"".join('<td class="center em" style="font-size:12px;color:#ccc">😊😐☹️</td>' for _ in days)}</tr></table>
<div class="g4">{"".join(f'<div class="center" style="border:2.5px dashed {c};border-radius:4mm;padding:2mm;min-height:30mm"><div class="em" style="font-size:24px">{e}</div><div class="fred" style="font-size:12px">{t}</div><div style="font-size:9.5px;color:#6b7280">{d}</div></div>' for e,t,d,c in [("🏅","Badge of the week","Stick the badge here","#f59e0b"),("🌟","Sticker box","Bonus stickers","#ec4899"),("🏆","Achievement","What I achieved","#16a34a"),("💬","Parent's words","Write praise here","#7c3aed")])}</div>
<div class="speech center" style="--c:#f59e0b">“Every star is a step. Keep shining, {CHILD.split()[0]}! — MashaAllah!” ✨</div>'''
    body = html
    return page("reward", "Weekly Reward Chart", "Celebrate effort every day with stars, smileys, stickers and badges — print a fresh one every week.", body,
                "Golden stars, trophy and medal icons", "Gold banner + total box, 8×7 star table, smiley row, 4 achievement boxes", "⭐")


def reward_ladder():
    ladder = [("5", "⭐ × 5", "Favourite bedtime story 📖", "#fde68a"), ("10", "⭐ × 10", "Small treat (ice-cream / sticker sheet) 🍦", "#fcd34d"), ("15", "⭐ × 15", "Outing or game time with Abbu/Ammi 🎡", "#fbbf24"), ("20", "⭐ × 20", "Choose the family weekend activity 🧺", "#f59e0b"), ("30", "⭐ × 30", "Special trip + certificate 🏆", "#d97706")]
    lad = "".join(f'<div style="display:flex;align-items:center;gap:3mm;background:{bg};border-radius:3.5mm;padding:1.6mm 3mm;margin-left:{i*6}mm"><span class="fred" style="font-size:20px;width:10mm">{n}</span><span style="font-size:13px;font-weight:800;width:20mm">{s}</span><span class="fred" style="font-size:12.5px">{r}</span></div>' for i, (n, s, r, bg) in enumerate(ladder))
    badges = [("🎧", "Best Listener", "#2563eb"), ("🧼", "Cleanliness Champion", "#0891b2"), ("🌙", "Little Muslim Star", "#16a34a"), ("🔤", "Alphabet Hero", "#7c3aed"),
              ("🔢", "Number Star", "#ea580c"), ("🤲", "Helping Hands Award", "#db2777"), ("📖", "Surah Superstar", "#15803d"), ("🎨", "Creative Artist", "#c026d3"),
              ("🤖", "Smart Thinker", "#6d28d9"), ("🦁", "Brave & Kind", "#b45309"), ("🧸", "Tidy-Up Hero", "#0d9488"), ("💬", "Polite Words Pro", "#be123c")]
    bg = '<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:7mm 2mm;margin-top:3mm">' + "".join(badge(e, t, c, 24) for e, t, c in badges) + '</div>'
    body = f'''<div class="card k-amber"><h3>🪜 Star Reward Ladder <span class="ru" style="font-weight:400">(Sitaare jama karo, inaam pao!)</span></h3><div style="display:flex;flex-direction:column;gap:1.4mm">{lad}</div>
<div class="note" style="margin-top:1.4mm">💡 Rewards should be <b>experiences & time together</b> more than sweets or screens. Never take stars away — just don't add one.</div></div>
<div class="card k-amber grow"><h3>🏅 Weekly Badges & Awards <span class="note" style="font-weight:400">— give 1–2 badges every Friday · cut out and pin on his shirt or the wall</span></h3>{bg}</div>
<div class="g2">{card("📣 How to give a reward", ul(["Give it <b>right away</b> and name the reason: ‘For listening so well!’","Hug + ‘MashaAllah’ + sticker = the best reward.","Let him choose from 2 rewards.","Say: ‘Allah loves it when you try your best.’"]), "teal")}{card("🌱 Intention (Niyyah) note", "We use rewards to <b>encourage</b> — slowly we teach him to do good for <b>Allah's pleasure</b> too: <i>‘You get a star, and Allah gives you hasanat (rewards) too!’</i>", "green")}</div>'''
    return page("reward", "Weekly Rewards & Badges", "Turn stars into exciting rewards and celebrate special qualities with badges.", body,
                "Ladder climbing to a trophy; round medal badges", "Stepped reward ladder, 12 cut-out badges, 2 tip cards", "🏅")


def habits():
    hb = [("🍽️", "Said Bismillah"), ("😋", "Said Alhamdulillah"), ("🕌", "Joined prayer awareness"), ("🤝", "Said Salam"), ("🧸", "Cleaned up toys"), ("✅", "Completed activity"),
          ("💬", "Used polite words"), ("🍪", "Shared with others"), ("👂", "Listened carefully"), ("📝", "Finished worksheet"), ("🧼", "Washed hands"), ("🪥", "Brushed teeth ×2"), ("🥦", "Ate healthy food"), ("😴", "Slept on time")]
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    rows = "".join(f'<tr><td style="white-space:nowrap"><span class="em">{e}</span> {t}</td>' + "".join('<td class="center" style="height:11.2mm;vertical-align:middle"><span class="circ" style="width:8mm;height:8mm"></span></td>' for _ in days) + '<td></td></tr>' for e, t in hb).replace('<td style="white-space:nowrap">','<td style="white-space:nowrap;vertical-align:middle;font-size:12px">')
    body = f'''<div class="card soft">Colour the circle or add a sticker each time he does the habit. <b>12+ circles in a row = Habit Hero!</b> <span class="ru">Roz achhi aadat — roz ek sitara.</span></div>
<table style="font-size:11.5px"><tr><th>Good habit</th>{"".join(f"<th class='center'>{d}</th>" for d in days)}<th class="center">Total</th></tr>{rows}</table>
<div class="g3">{card("🌟 Habit of the week", '<div class="line"></div><div class="note">Focus on just one new habit each week.</div>', "amber")}{card("📈 Best day this week", '<div class="line"></div><div class="note">What helped that day?</div>', "green")}{card("💬 Parent comment", '<div class="line"></div><div class="line"></div>', "purple")}</div>
{notes_card("🏆 Habit Hero moments this week — what did he do all by himself?", "amber")}'''
    return page("reward", "Good Habits Tracker", "Track daily Islamic and life habits so good actions become automatic.", body,
                "Habit icons in each row; small trophy at the bottom", "14-habit × 7-day circle grid, 3 reflection boxes", "✅")


def motivation():
    lines = [("Well done Muhammad bin Zarkhaiz!", "#f59e0b"), ("You are doing great!", "#16a34a"), ("MashaAllah!", "#15803d"), ("Keep learning!", "#2563eb"), ("Star of the day! ⭐", "#ea580c"),
             ("I'm so proud of you!", "#db2777"), ("BarakAllahu feek!", "#0d9488"), ("You tried so hard!", "#7c3aed"), ("SubhanAllah, look what you made!", "#0284c7"), ("You are a kind helper!", "#be123c"),
             ("Allah loves good learners!", "#15803d"), ("Mistakes help us grow!", "#b45309")]
    bub = '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:2.4mm">' + "".join(f'<div class="speech center fred" style="--c:{c};font-size:13px;padding:2.4mm 2mm;color:{c}">{t}</div>' for t, c in lines) + '</div>'
    cert = f'''<div style="border:4px double #b45309;border-radius:6mm;padding:4mm 6mm;background:linear-gradient(#fffbeb,#fef3c7);text-align:center;position:relative">
<div class="em" style="font-size:26px">🏆 ⭐ 🌙</div><div class="fred" style="font-size:24px;color:#92400e">Certificate of Achievement</div>
<div style="font-size:12px">This certificate is proudly given to</div><div class="fred" style="font-size:26px;color:#111;margin:1mm 0">{CHILD}</div>
<div style="font-size:12px">for being a <b>Star Learner</b> this week: <span style="display:inline-block;width:60mm;border-bottom:2px dotted #b45309"></span></div>
<div style="display:flex;justify-content:space-between;margin-top:5mm;font-size:11px"><span>Date: ____________</span><span class="fred" style="color:#15803d">MashaAllah! BarakAllahu feek!</span><span>Signed: Ammi / Abbu ____________</span></div></div>'''
    body = f'''<div class="card k-amber"><h3>💬 Words that make him shine <span class="note" style="font-weight:400">— say them often, cut them out, stick them up</span></h3>{bub}</div>
<div class="card k-pink"><h3>🌈 My “I can!” wall <span class="ru" style="font-weight:400">(Main kar sakta hoon!)</span></h3><div class="g4">{"".join(f'<div class="center" style="background:#fdf2f8;border-radius:3mm;padding:2mm"><div class="em" style="font-size:22px">{e}</div><div class="fred" style="font-size:11.5px">I can {t}</div><span class="box"></span></div>' for e,t in [("🔤","say my ABC"),("🔢","count to 20"),("👕","dress myself"),("🤲","say my duas"),("✂️","cut paper"),("🧸","tidy my toys"),("🤝","greet with Salam"),("📖","say a surah")])}</div></div>
{cert}
<div class="card k-pink grow" style="display:flex;flex-direction:column"><h3>📸 My proudest moment this month (draw or stick a photo)</h3><div class="filler" style="margin:0"><span></span></div></div>'''
    return page("reward", "Motivation & Star Certificate", "Encourage him with warm, positive words and celebrate big achievements with a certificate.", body,
                "Colourful speech bubbles; gold certificate border", "Praise bubbles grid, 'I can' wall, printable certificate", "🌈")
