from ws_lib import *
from lib import badge, svg_masjid, robot_svg

# ================================================================ SMART THINKER (AI)


def smart_machine_ws():
    items = shuf([("🤖", "robot"), ("💻", "computer"), ("📱", "smart phone"), ("🧸", "teddy"), ("🥄", "spoon"), ("🪑", "chair"), ("⌚", "smart watch"), ("🎈", "balloon"), ("🗣️", "voice assistant")], 3)
    body = f'<div class="tile" style="flex-direction:row;gap:3mm;background:var(--s)">{robot_svg(70)}<div class="fred" style="font-size:14px">A <b>smart machine</b> (AI) can follow instructions, answer some questions and spot patterns. People made it. A spoon or teddy cannot think!</div></div>' + \
        part(1, "Circle the SMART machines", "Smart machines par daira lagao") + tiles(items, 3, 56, None, 13)
    return ws("ai", "Smart Machine or Not?", ["circle", "say"], "Which things are smart machines that can ‘think’ a little? Circle them.",
              "Kaunsi cheezein smart machines hain jo thora ‘soch’ sakti hain? Un par daira lagao.", body, "What is AI?",
              answer="robot, computer, smart phone, smart watch, voice assistant")


def alive_machine_ws():
    items = shuf([("🐱", "cat"), ("🌳", "tree"), ("👦", "boy"), ("🤖", "robot"), ("📱", "phone"), ("🚗", "car")], 2)
    body = part(1, "Sort: living things Allah made vs machines people made", "Allah ki banayi zinda cheezein ya insaanon ki machines") + \
        paste_boxes([("🌿", "Alive — Allah made", "Zinda — Allah ne banaya"), ("⚙️", "Machine — people made", "Machine — insaan ne banayi")]) + cut_strip(items)
    return ws("ai", "Alive or Machine? (Cut & Paste)", ["cut", "say"], "Cut out the pictures. Paste living things in the green box and machines in the other box.",
              "Tasveerein kaato. Zinda cheezein ek dabbe mein aur machines doosre dabbe mein chipkao.", body, "Living vs non-living; people make machines",
              answer="Alive: cat, tree, boy · Machine: robot, phone, car", tip="Ask: “Does it breathe? Does it eat? Can it make dua?”")


def arrows_row(n):
    return f'<div style="display:flex;gap:2mm;justify-content:center;flex-wrap:wrap">{"".join("<div class=nbox style=width:16mm;height:16mm;border-style:dashed></div>" for _ in range(n))}</div>'


def robot_l1_ws():
    body = part(1, "Help the robot reach the apple. Draw arrows in the boxes", "Robot ko seb tak le jao — teer banao") + \
        f'<div style="display:flex;gap:6mm;align-items:center;justify-content:center;flex:1">{robot_grid(5, (0, 0), (2, 3), (), 25)}' + \
        '<div class="tile" style="padding:3mm 4mm;gap:1.5mm"><div class="fred" style="font-size:14px">Arrow keys</div><div class="em" style="font-size:30px">➡️ ⬇️</div><div class="em" style="font-size:30px">⬅️ ⬆️</div><div class="lab">right · down · left · up</div></div></div>' + \
        part(2, "Write the steps (one arrow in each box)", "Har dabbe mein ek teer") + arrows_row(8) + \
        '<div class="note center">Now play it for real: be the robot on the floor tiles while Ammi reads your arrows! 🤖</div>'
    return ws("ai", "Robot Path · Level 1", ["maze", "draw"], "The robot can only move one square at a time. Draw the arrows that take it to the apple 🍎.",
              "Robot ek waqt mein sirf ek khana chal sakta hai. Teer banao jo usay seb tak le jayein.", body, "Step-by-step instructions (coding)",
              answer="➡️ ➡️ ➡️ ⬇️ ⬇️ (other correct paths are OK)")


def robot_l2_ws():
    body = part(1, "Avoid the rocks! Draw arrows to reach the apple", "Pathron se bacho!") + \
        f'<div style="display:flex;gap:6mm;align-items:center;justify-content:center;flex:1">{robot_grid(5, (0, 0), (4, 4), {(0, 2), (1, 2), (2, 0), (3, 1), (3, 3)}, 25)}' + \
        '<div class="tile" style="padding:3mm 4mm;gap:1.5mm"><div class="fred" style="font-size:14px">Rules</div><div style="font-size:11.5px">🪨 = cannot go<br>One arrow = one square<br>Find a bug? Fix it! 🐞</div></div></div>' + \
        part(2, "Write your steps", "Apne qadam likho") + arrows_row(10)
    return ws("ai", "Robot Path · Level 2", ["maze", "draw"], "The robot cannot go on rocks 🪨. Plan the path, then draw one arrow for each step.",
              "Robot pathron par nahi ja sakta. Rasta socho, phir har qadam ka ek teer banao.", body, "Planning, debugging",
              answer="➡️ ⬇️ ⬇️ ➡️ ➡️ ➡️ ⬇️ ⬇️")


def steps_order_ws():
    a = [("🧼", "wash hands"), ("🍞", "take bread"), ("🧈", "spread butter"), ("🥪", "Bismillah & eat")]
    b = [("🪥", "brush teeth"), ("📖", "story time"), ("😴", "sleep")]
    oa, ob = shuf(a, 5), shuf(b, 6)
    body = part(1, "Robot chef! Number the steps to make a sandwich", "Sandwich banane ki tarteeb") + order_cards(oa, 4, 56) + \
        part(2, "Number the bedtime steps", "Sone ki tarteeb") + order_cards(ob, 3, 56) + \
        part(3, "Draw your own 3 steps: how do you put on your shoes?", "Apne 3 qadam banao") + \
        f'<div style="flex:1;display:grid;grid-template-columns:repeat(3,1fr);gap:3mm">{draw_box("1. First")}{draw_box("2. Then")}{draw_box("3. Last")}</div>' + \
        '<div class="note center">🤖 Computers and robots need steps in the <b>right order</b>. If the order is wrong, the robot makes a mess! 😄</div>'
    return ws("ai", "Steps in the Right Order", ["order", "write"], "What comes first? Write 1, 2, 3… under the pictures to put the steps in order.",
              "Pehle kya aata hai? Tasveeron ke neeche 1, 2, 3… likho.", body, "Sequencing (algorithms)",
              answer="Sandwich: " + ", ".join(str(a.index(x) + 1) for x in oa) + " · Bedtime: " + ", ".join(str(b.index(x) + 1) for x in ob) + " (left to right)")


def if_then_ws():
    left = [("🟢", "IF the light is green"), ("🔴", "IF the light is red"), ("🌧️", "IF it rains"), ("🌙", "IF it is night"), ("🤧", "IF I sneeze")]
    right = shuf([("🦘", "THEN jump!"), ("🧍", "THEN freeze!"), ("☂️", "THEN take an umbrella"), ("😴", "THEN go to sleep"), ("💬", "THEN say Alhamdulillah")], 8)
    body = part(1, "Match each IF to its THEN", "Agar… to…") + match_cols(left, right, 40, tw="44mm", gap="26mm") + \
        '<div class="note center">Play it! Hold up a green or red paper — he jumps or freezes. This is how computers follow rules. 🟢🔴</div>'
    return ws("ai", "IF… THEN… Game", ["match", "say"], "Read each IF. What should happen? Draw a line to the right THEN.",
              "Har ‘agar’ parho. Kya hona chahiye? Sahi ‘to’ se lakeer milao.", body, "Rules & logic (if-then)",
              answer="green–jump, red–freeze, rain–umbrella, night–sleep, sneeze–Alhamdulillah")


def sort_colour_ws():
    shapes = shuf([("circle", "#ef4444"), ("square", "#3b82f6"), ("triangle", "#facc15"), ("star", "#ef4444"), ("heart", "#3b82f6"), ("circle", "#facc15"),
                   ("triangle", "#ef4444"), ("star", "#3b82f6"), ("square", "#facc15")], 14)
    top = '<div style="display:grid;grid-template-columns:repeat(9,1fr);gap:1mm;background:#fff;border-radius:4mm;padding:3mm 1mm">' + "".join(
        f'<div class="center">{shape_svg(k, 56, False, fill=c, sw=4)}<div class="mdot" style="margin:1mm auto 0"></div></div>' for k, c in shapes) + "</div>"
    boxes = '<div style="display:flex;gap:4mm;flex:1">' + "".join(
        f'<div class="paste" style="border-color:{c};background:{c}22;justify-content:flex-start"><div class="mdot" style="--c:{c};margin-bottom:2mm"></div><div class="fred" style="font-size:18px">{n} box</div></div>' for c, n in [("#ef4444", "Red"), ("#3b82f6", "Blue"), ("#facc15", "Yellow")]) + "</div>"
    body = part(1, "Sort like a computer! Draw a line from each shape to the box of the SAME colour", "Har shakal ko usi rang ke dabbe se milao") + top + \
        f'<div style="flex:1;min-height:30mm"></div>' + boxes + \
        part(2, "How many in each box? Red ___ Blue ___ Yellow ___", "Har dabbe mein kitni?")
    return ws("ai", "Sort Like a Computer", ["match", "count"], "Computers sort things using a rule. Our rule is COLOUR. Draw a line from each shape to its colour box.",
              "Computer ek usool se cheezein alag karta hai. Hamara usool RANG hai. Har shakal ko us ke rang ke dabbe se milao.", body, "Sorting by a rule, counting",
              answer="Red 3 · Blue 3 · Yellow 3")


def bug_ws():
    rows = [["1", "2", "3", "5", "4"], ["⭐", "🌙", "⭐", "🌙", "🌙"], ["A", "B", "C", "E", "D"], ["🔴", "🔵", "🔴", "🔴", "🔵"], ["🐄", "🐄", "🐄", "🐄", "🦁"]]
    hints = ["counting", "pattern", "ABC", "pattern", "same animals"]
    rr = []
    for i, r in enumerate(rows):
        opts = [(f'<span class="fred" style="font-size:38px">{x}</span>' if x.isalnum() else x, "") for x in r]
        rr.append((f'<span class="fred" style="font-size:15px;color:var(--c)">Row {i + 1}</span><div class="ru" style="font-size:10.5px">{hints[i]}</div>', opts))
    body = part(1, "Each row has ONE mistake (a ‘bug’ 🐞). Circle it!", "Har qatar mein aik ghalti hai — daira lagao") + circle_rows(rr, 42, "26mm") + \
        '<div class="note center">Programmers find and fix bugs every day. Finding mistakes makes you a smart thinker! 🧠</div>'
    return ws("ai", "Find the Bug!", ["circle", "say"], "Look carefully at each row. Something is wrong! Circle the mistake and say what it should be.",
              "Har qatar ghaur se dekho. Kuch ghalat hai! Ghalti par daira lagao aur sahi batao.", body, "Debugging, attention to detail",
              answer="5 (should be 4) · last 🌙 (should be ⭐) · E (should be D) · 4th 🔴 (should be 🔵) · 🦁 (not a cow)")


def my_robot_ws():
    body = part(1, "Colour this robot OR draw your own robot helper in the box", "Robot rang karo ya apna robot banao") + \
        f'<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;gap:3mm"><div class="tile">{robot_outline(230)}</div>{draw_box("My own robot ✏️")}</div>' + \
        part(2, "Tell Ammi/Abbu — they write your answers", "Ammi/Abbu likhein") + \
        f'<div class="tile" style="align-items:stretch;font-size:14px;gap:2mm;padding:3mm 5mm"><div>🤖 My robot\'s name is {write_line("70mm")}</div><div>🧹 My robot helps by {write_line("100mm")}</div><div>🚫 My robot must NOT {write_line("96mm")}</div></div>' + \
        '<div class="note center">Robots are helpers made by people. Only Allah creates living things with hearts! 💚</div>'
    return ws("ai", "Design My Robot Helper", ["colour", "draw", "say"], "Imagine a robot that helps your family. Colour or draw it, then tell how it helps.",
              "Aisa robot socho jo ghar walon ki madad kare. Rang karo ya banao, phir batao kaise madad karega.", body, "Creativity with technology")


def screen_ws():
    items = [("👨‍👦", "Watching with Abbu"), ("🍽️", "Tablet at dinner time"), ("🙋", "Asking before using the phone"), ("🛏️", "Screen in bed at night"),
             ("⏲️", "Stopping when the timer rings"), ("🙈", "Telling Ammi if I see something scary"), ("🌳", "Playing outside first"), ("🤐", "Telling my address to a stranger online")]
    body = part(1, "Good screen choice? Tick ✔ or ✖", "Screen ka achha faisla?") + yes_no(items, 2, 42)
    return ws("ai", "Safe Screen Choices", ["tick", "say"], "Is this a safe and good way to use screens? Tick ✔ for good choices and ✖ for not good.",
              "Kya yeh screen ka mehfooz aur achha istemal hai? Achhe ke liye ✔, bure ke liye ✖.", body, "Screen safety & healthy habits",
              answer="✔ with Abbu, ✖ dinner, ✔ ask first, ✖ bed, ✔ timer, ✔ tell Ammi, ✔ outside first, ✖ address")


def ai_sheets():
    return [smart_machine_ws(), alive_machine_ws(), robot_l1_ws(), robot_l2_ws(), steps_order_ws(), if_then_ws(), sort_colour_ws(), bug_ws(), my_robot_ws(), screen_ws()]


# ================================================================ BOOK PAGES (cover, guide, charts, key)
BOOK = {"name": "Worksheet Book"}
def _page(sec, title, sub, body, icon=None):
    label, c, s, ic, _, _ = WSEC[sec]
    return {"sec": sec, "html": f'''<section class="page ws" style="--c:{c};--s:{s}">
<div class="wsh"><div class="ic em">{icon or ic}</div><div><div class="tag">{label}</div><h2>{title}</h2><div style="font-size:11.5px;color:#374151">{sub}</div></div></div>
{body}<div class="ft"><span class="il">⭐ {BOOK["name"]} for {CHILD}</span><span class="pn">{{PN}}</span></div></section>'''}


def cover(sections):
    tiles_ = "".join(f'<div class="center" style="background:{s};border-radius:5mm;padding:2.5mm 1mm"><div class="em" style="font-size:28px">{ic}</div><div class="fred" style="font-size:12px;margin-top:1mm">{lab}</div><div style="font-size:10px;color:#4b5563">{n} worksheets</div></div>'
                     for (lab, c, s, ic, _, _), n in sections)
    total = sum(n for _, n in sections)
    return {"sec": "gen", "html": f'''<section class="page" style="--c:#b45309;--s:#fef3c7;padding:0;background:linear-gradient(170deg,#7c2d12 0%,#b45309 44%,#ffffff 44.2%)">
<div style="position:absolute;inset:0;pointer-events:none">{"".join(f'<span class="em" style="position:absolute;left:{x}%;top:{y}%;font-size:{z}px">{e}</span>' for x, y, z, e in [(8, 5, 22, "⭐"), (88, 8, 18, "✨"), (75, 24, 16, "⭐"), (12, 28, 15, "✨"), (92, 32, 18, "⭐")])}</div>
<div style="text-align:center;padding-top:15mm;color:#fff;position:relative">
<div class="ar" style="font-size:28px;color:#fde68a">بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ</div>
<div class="fred" style="font-size:13px;letter-spacing:.3em;text-transform:uppercase;color:#fed7aa;margin-top:2mm">Bismillah Learning Journey</div>
<h1 style="font-size:50px;margin-top:2mm;line-height:1.05">My Worksheet<br>Book</h1>
<div class="fred" style="font-size:16px;color:#ffedd5;margin-top:3mm">{total} fun worksheets · a reward after every task · age 4+</div></div>
<div style="display:flex;justify-content:center;gap:10mm;margin-top:7mm;position:relative;align-items:flex-end"><span class="em" style="font-size:64px">✏️</span>{svg_masjid(210, "#fdba74", "#fde68a")}<span class="em" style="font-size:64px">🖍️</span></div>
<div style="text-align:center;margin-top:7mm;position:relative"><div style="display:inline-block;background:#fff;border:3px solid #b45309;border-radius:10mm;padding:4mm 12mm;box-shadow:0 4px 0 #b45309">
<div class="fred" style="font-size:13px;color:#b45309;letter-spacing:.15em;text-transform:uppercase">This worksheet book belongs to</div><div class="fred" style="font-size:34px;color:#111827;margin-top:1mm">{CHILD}</div></div></div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;padding:8mm 16mm 0;position:relative">{tiles_}<div class="center" style="background:#fef3c7;border-radius:5mm;padding:2.5mm 1mm"><div class="em" style="font-size:28px">🏆</div><div class="fred" style="font-size:12px;margin-top:1mm">Reward Charts</div><div style="font-size:10px;color:#4b5563">after every section</div></div></div>
<div class="center fred" style="position:absolute;bottom:10mm;left:0;right:0;font-size:12px;color:#b45309">“Rabbi zidni ‘ilma — My Lord, increase me in knowledge.” (20:114)</div></section>'''}


def how_to(n_total):
    legend = "".join(f'<div style="display:flex;align-items:center;gap:2mm;background:#fff;border-radius:3mm;padding:1.2mm 2mm"><span class="em" style="font-size:22px">{e}</span><div><b class="fred">{t}</b><div class="ru" style="font-size:10px">{u}</div></div></div>' for e, t, u in ACT.values())
    steps = [("📅", "Pick 1–2 worksheets a day", "Ek din mein 1–2 worksheet — zyada nahi."), ("🤲", "Start with Bismillah", "Har kaam Bismillah se shuru karo."),
             ("🗣️", "Read the instruction aloud", "Parent pehle instruction parh kar sunayein (English ya Urdu)."), ("👆", "Do it together first", "Ungli se dikhaayein, phir bachcha khud kare."),
             ("⭐", "Colour the reward strip", "Har worksheet ke neeche sitare, chehra, sticker aur parent ka sign."), ("🏆", "Fill the section reward chart", "Section khatam? Chart mukammal karo aur badge do!")]
    st = "".join(f'<div style="display:flex;gap:3mm;align-items:center;background:#fff;border:2px solid #fde68a;border-radius:4mm;padding:2mm 3mm"><span class="fred" style="background:#b45309;color:#fff;border-radius:50%;width:8mm;height:8mm;display:grid;place-items:center;flex:none">{i}</span><span class="em" style="font-size:26px">{e}</span><div><div class="fred" style="font-size:14px">{t}</div><div class="ru" style="font-size:11px">{u}</div></div></div>'
                 for i, (e, t, u) in enumerate(steps, 1))
    stars = "".join(f'<div class="center" style="background:#fff;border-radius:4mm;padding:2mm"><div>{star("9mm", "#f59e0b", "#fde047") * k}{star("9mm") * (3 - k)}</div><div class="fred" style="font-size:12.5px">{t}</div><div class="ru" style="font-size:10px">{u}</div></div>'
                    for k, t, u in [(1, "I tried!", "Koshish ki"), (2, "Good job!", "Achha kiya"), (3, "Excellent!", "Zabardast!")])
    week = '<table style="font-size:11px"><tr><th>Day</th><th>Worksheets to use</th></tr>' + "".join(f"<tr><td><b>{d}</b></td><td>{w}</td></tr>" for d, w in [
        ("Mon", "Letter of the week (Alphabet Hero) + 1 Pencil Power sheet"), ("Tue", "Number of the week (Number Star) + Urdu harf of the week (Alif Bay)"), ("Wed", "Shapes, Patterns & Puzzles"),
        ("Thu", "My World & Me"), ("Fri", "Little Muslim Star + review the week's sheets"), ("Sat", "Smart Thinker (AI) — fun day!"), ("Sun", "Islamic story sheet (Nuh, Yunus, Sulaiman, thirsty dog) — light")]) + "</table>"
    body = f'''<div class="card" style="--c:#b45309"><h3>🧭 How to use this book <span class="ru" style="font-weight:400">(Yeh kitaab kaise istemal karein)</span></h3><div style="display:grid;grid-template-columns:1fr 1fr;gap:2mm">{st}</div></div>
<div class="g2"><div class="card" style="--c:#d97706"><h3>⭐ What the stars mean</h3><div style="display:flex;flex-direction:column;gap:2mm">{stars}</div><div class="note" style="margin-top:1.5mm">Always praise <b>effort</b>. Even 1 star is a win! Never take stars away.</div></div>
<div class="card" style="--c:#0369a1"><h3>📅 Which worksheet on which day?</h3>{week}<div class="note" style="margin-top:1mm">Matches the day pages in the main workbook.</div></div></div>
<div class="card" style="--c:#6d28d9"><h3>🔣 Action icons — what to do <span class="ru" style="font-weight:400">(Nishanon ka matlab)</span></h3><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:1.6mm">{legend}</div></div>
<div class="card soft" style="--c:#15803d;--s:#dcfce7">🖨️ <b>Printing:</b> print one copy for practice; reprint favourites (letters, numbers, mazes) as many times as you like. Put sheets in a plastic sleeve to reuse with a whiteboard marker.
<b>Answers</b> for parents are at the back of the book. <span class="ru">Jawabaat kitaab ke aakhir mein hain.</span></div>
<div class="g3">{"".join(f'<div class="card" style="--c:{c}"><h3>{t}</h3><div style="font-size:11px">{d}</div></div>' for t, d, c in [("⏱️ Keep it short", "10–15 minutes per worksheet. Stop while he is still enjoying it. <span class=ru>Thak jaye to ruk jayein.</span>", "#0369a1"), ("💬 Talk while working", "Ask: “What is this? What sound? How many?” Talking is half the learning.", "#be185d"), ("🌱 No pressure", "Wobbly lines and colouring outside the lines are perfect at age 4. Praise the try!", "#15803d")])}</div>'''
    return _page("gen", "How to Use the Worksheets", f"{n_total} worksheets — each one ends with a reward strip, and every section has its own reward chart and badge.", body, "🧭")


def contents(entries):
    rows = "".join(f'''<div style="display:flex;align-items:center;gap:3mm;background:{s};border-radius:4mm;padding:2.2mm 4mm"><span class="em" style="font-size:22px">{ic}</span>
<div style="flex:1"><div class="fred" style="font-size:14px;color:{c}">{lab}</div><div style="font-size:10.5px;color:#4b5563">{desc}</div></div>
<span class="fred" style="font-size:11px;color:#4b5563">{rng}</span><span class="fred" style="background:{c};color:#fff;border-radius:99px;padding:.4mm 3mm;font-size:12px">p. {pn}</span></div>'''
                   for (lab, c, s, ic), desc, rng, pn in entries)
    path = "".join(f'<div class="center"><div style="width:18mm;height:18mm;margin:0 auto;border-radius:50%;border:3px dashed {c};background:#fff;display:grid;place-items:center"><span class="em" style="font-size:30px">{ic}</span></div><div class="fred" style="font-size:10.5px;margin-top:1mm">{lab}</div></div>'
                   for (lab, c, s, ic), _, _, _ in entries[:-1])
    body = f'''<div style="display:flex;flex-direction:column;gap:2.2mm">{rows}</div>
<div class="card grow" style="--c:#b45309;display:flex;flex-direction:column"><h3>🗺️ My Learning Path — colour each circle when the section is finished!</h3>
<div style="flex:1;display:grid;grid-template-columns:repeat({len(entries) - 1},1fr);align-items:center;background:repeating-linear-gradient(90deg,transparent 0 6mm,#fde68a 6mm 9mm) center/100% 3px no-repeat">{path}</div>
<div class="center fred" style="font-size:14px;color:#15803d">🏁 Start → … → 🏆 Finish! &nbsp; You can do it, InshaAllah!</div></div>'''
    return _page("gen", "Contents", "Every section ends with its own reward chart and badge.", body, "📚")


def section_chart(sec, items):
    label, c, s, ic, bname, bem = WSEC[sec]
    if len(items) > 18:
        grid = f'<div style="display:grid;grid-template-columns:repeat({6 if len(items) > 30 else 5},1fr);gap:2mm;flex:1">' + "".join(
            f'<div class="tile" style="padding:1.2mm"><div class="fred" style="font-size:11px;color:var(--c)">WS {it["n"]}</div><div class="fred" style="font-size:13px;text-align:center;line-height:1.1">{it["title"].replace("Letter ", "")}</div><div>{star("6.5mm") * 3}</div></div>'
            for it in items) + "</div>"
    else:
        rh = min(20, 140 / len(items) - 3.4)
        sz = f"{max(5, min(9.5, rh * 0.7)):.1f}mm"
        grid = '<table style="font-size:13px"><tr><th style="width:14mm">WS</th><th>Task</th><th class="center" style="width:40mm">My stars</th><th class="center" style="width:18mm">Sticker</th><th class="center" style="width:16mm">Done ✔</th></tr>' + "".join(
            f'<tr><td class="fred" style="vertical-align:middle;color:var(--c)">{it["n"]}</td><td style="vertical-align:middle;font-size:14px"><b>{it["title"]}</b></td><td class="center" style="height:{rh:.1f}mm;vertical-align:middle;white-space:nowrap">{star(sz) * 3}</td><td class="center" style="vertical-align:middle"><span class="circ" style="width:{sz};height:{sz}"></span></td><td class="center" style="vertical-align:middle"><span class="box"></span></td></tr>'
            for it in items) + "</table>"
    body = f'''<div class="wsi"><div class="act"><span class="em">🏆</span><b>Reward</b></div><div><div class="en">After each worksheet, colour your stars here. When every task is done, you win the <b>{bname}</b> badge!</div>
<div class="ur">Har worksheet ke baad yahan sitare rang karo. Saare kaam mukammal hon to “{bname}” ka badge milega!</div></div></div>
<div style="flex:1;min-height:0;display:flex;flex-direction:column">{grid}</div>
<div style="display:grid;grid-template-columns:auto 1fr;gap:6mm;align-items:center;background:linear-gradient(90deg,{s},#fff);border:3px dashed {c};border-radius:6mm;padding:3mm 5mm">
{badge(bem, bname, c, 30)}
<div style="font-size:12.5px;display:flex;flex-direction:column;gap:2mm"><div class="fred" style="font-size:19px;color:{c}">🎉 {label} — complete!</div>
<div>Total stars: {write_line("26mm")} &nbsp; My reward: {write_line("52mm")}</div><div>Date: {write_line("34mm")} &nbsp; Parent ✔ {write_line("40mm")}</div>
<div class="fred" style="color:#15803d">MashaAllah, {CHILD}! ✂️ Cut out your badge and wear it proudly!</div></div></div>'''
    return _page(sec, f"{bname} — Reward Chart", f"Section reward chart for {label}: {len(items)} worksheets.", body, "🏆")


def chart_block(sec, items):
    """Half-page section reward chart (two of these share one page)."""
    label, c, s, ic, bname, bem = WSEC[sec]
    cols = 6 if len(items) > 10 else 5
    tiles = "".join(f'''<div style="background:#fff;border:2px solid {s};border-radius:3mm;padding:1mm .6mm;text-align:center;display:flex;flex-direction:column;justify-content:center">
<div class="fred" style="font-size:9.5px;color:{c}">WS {it["n"]}</div><div class="fred" style="font-size:11px;line-height:1.1">{it["title"].replace("Letter ", "")}</div><div style="white-space:nowrap">{star("5.6mm") * 3}</div></div>''' for it in items)
    return f'''<div style="flex:{max(2, -(-len(items) // cols))} 1 0;min-height:0;border:2.5px solid {c};border-radius:5mm;background:{s};padding:2.4mm 3mm;display:flex;flex-direction:column;gap:2mm">
<div style="display:flex;align-items:center;gap:3mm"><div style="width:17mm;height:17mm;border-radius:50%;border:3px solid {c};outline:2px dashed #64748b;outline-offset:1.2mm;background:#fff;display:grid;place-items:center;flex:none;margin:1.5mm"><span class="em" style="font-size:26px">{bem}</span></div>
<div style="flex:1"><div class="fred" style="font-size:16px;color:{c}">🏆 {bname} — Reward Chart</div><div style="font-size:11px">{label}: {len(items)} worksheets · colour 3 stars after each one</div></div>
<div style="font-size:10.5px;text-align:right;line-height:1.7">Total stars {write_line("18mm")}<br>Parent ✔ {write_line("24mm")}</div></div>
<div style="flex:1;display:grid;grid-template-columns:repeat({cols},1fr);grid-auto-rows:1fr;gap:1.6mm">{tiles}</div>
<div class="fred" style="font-size:12px;color:#15803d;text-align:center">🎉 Section complete? MashaAllah! Win the <b>{bname}</b> badge — ✂️ cut out the round badge (top-left) and wear it proudly!</div></div>'''


def pair_chart(a, items_a, b, items_b):
    body = f'''<div class="wsi"><div class="act"><span class="em">🏆</span><b>Reward</b></div><div><div class="en">After each worksheet, colour 3 stars for it here. A full section of stars wins that section's badge!</div>
<div class="ur">Har worksheet ke baad yahan 3 sitare rang karo. Poora section mukammal ho to badge milega!</div></div></div>
{chart_block(a, items_a)}{chart_block(b, items_b)}'''
    return _page(b, f"Reward Charts: {WSEC[a][4]} & {WSEC[b][4]}", "Two section reward charts on one page.", body, "🏆")


def grand_chart(secs):
    rows = "".join(f'<div style="display:grid;grid-template-columns:auto 1fr auto;gap:4mm;align-items:center;background:{s};border-radius:4mm;padding:1.6mm 4mm">'
                   f'<div style="width:15mm;height:15mm;border-radius:50%;border:3px dashed {c};display:grid;place-items:center;background:#fff"><span class="em" style="font-size:24px">{be}</span></div>'
                   f'<div><div class="fred" style="font-size:15px;color:{c}">{bn}</div><div style="font-size:10.5px">{lab} · {n} worksheets</div></div>'
                   f'<div style="font-size:11px">Badge won on: {write_line("30mm")}</div></div>' for (lab, c, s, ic, bn, be), n in secs)
    body = f'''<div class="wsi"><div class="act"><span class="em">🏅</span><b>Badges</b></div><div><div class="en">Every time you finish a section, stick or draw your badge here. Collect all 8!</div><div class="ur">Har section mukammal hone par yahan badge lagao. Saare 8 jama karo!</div></div></div>
<div style="display:flex;flex-direction:column;gap:2mm">{rows}</div>
<div class="card" style="--c:#b45309"><h3>🪜 My Reward Ladder <span class="ru" style="font-weight:400">(Inaam ki seerhi)</span></h3><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:2mm;font-size:11.5px">
{"".join(f'<div class="center" style="background:#fef3c7;border-radius:3mm;padding:2mm"><div class="fred" style="font-size:16px">{a}</div><div>{b}</div></div>' for a, b in [("1 badge", "Favourite story 📖"), ("3 badges", "Park / outing 🎡"), ("5 badges", "Special treat 🍦"), ("All 8 badges", "Big certificate + family celebration 🏆")])}</div></div>
<div class="speech center" style="--c:#b45309;font-size:15px">“Keep going, {CHILD}! Every worksheet makes your brain stronger. MashaAllah!” 🌟</div>'''
    return _page("gen", "My Badge Collection — Grand Reward Chart", "Collect all 8 section badges!", body, "🏅")


def certificate(total):
    body = f'''<div style="flex:1;border:6px double #b45309;border-radius:8mm;background:linear-gradient(#fffbeb,#fef3c7);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:4mm;padding:8mm">
<div class="em" style="font-size:46px">🏆 🌙 ⭐</div><div class="fred" style="font-size:36px;color:#92400e">Certificate of Completion</div>
<div style="font-size:15px">This certificate is proudly presented to</div><div class="fred" style="font-size:40px;color:#111">{CHILD}</div>
<div style="font-size:15px;max-width:150mm">for completing <b>all {total} worksheets</b> of the <b>Bismillah Learning Journey Worksheet Book</b> with effort, patience and a big smile!</div>
<div style="display:flex;gap:4mm;justify-content:center;flex-wrap:wrap">{"".join(f'<span class="em" style="font-size:28px">{WSEC[k][5]}</span>' for k in ["pre", "abc", "urdu", "num", "think", "world", "isl", "ai"])}</div>
<div class="ar" style="font-size:26px;color:#15803d">مَا شَاءَ اللَّهُ · بَارَكَ اللَّهُ فِيكَ</div><div class="fred" style="font-size:15px;color:#15803d">MashaAllah! BarakAllahu feek!</div>
<div style="display:flex;justify-content:space-around;width:100%;margin-top:6mm;font-size:13px"><div>Date<br>{write_line("44mm")}</div><div>Ammi<br>{write_line("44mm")}</div><div>Abbu<br>{write_line("44mm")}</div></div></div>'''
    return _page("gen", "Certificate of Completion", "Print, sign and frame it!", body, "🎓")


def answer_pages(reg, per=None):
    items = [r for r in reg if r["answer"]]
    per = per or -(-len(items) // 3)
    pages = []
    for i in range(0, len(items), per):
        chunk = items[i:i + per]
        rows = "".join(f'<tr><td class="fred" style="color:{WSEC[r["sec"]][1]}">{r["n"]}</td><td><b>{r["title"]}</b></td><td>{r["answer"]}</td></tr>' for r in chunk)
        body = f'<table style="font-size:9.3px;line-height:1.2"><tr><th style="width:11mm">WS</th><th style="width:52mm">Worksheet</th><th>Answer</th></tr>{rows}</table>' + \
            '<div class="note">Sheets not listed here (drawing, tracing, colouring) have no single right answer — every honest try is correct! ⭐</div>'
        pages.append(_page("gen", f"Answer Key for Parents ({len(pages) + 1})", "Check gently together — then praise the effort!", body, "🔑"))
    return pages
