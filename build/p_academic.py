from lib import *

ABC = [("A", "🍎", "Apple"), ("B", "⚽", "Ball"), ("C", "🐱", "Cat"), ("D", "🦆", "Duck"), ("E", "🥚", "Egg"), ("F", "🐟", "Fish"),
       ("G", "🍇", "Grapes"), ("H", "🏠", "House"), ("I", "🐞", "Insect"), ("J", "🧃", "Juice"), ("K", "🪁", "Kite"), ("L", "🦁", "Lion"),
       ("M", "🌙", "Moon"), ("N", "👃", "Nose"), ("O", "🐙", "Octopus"), ("P", "✏️", "Pencil"), ("Q", "👑", "Queen"), ("R", "🌈", "Rainbow"),
       ("S", "☀️", "Sun"), ("T", "🌳", "Tree"), ("U", "☂️", "Umbrella"), ("V", "🚐", "Van"), ("W", "🍉", "Watermelon"), ("X", "📦", "Box"),
       ("Y", "🪀", "Yo-yo"), ("Z", "🦓", "Zebra")]
COLS = ["#fecaca", "#fed7aa", "#fde68a", "#bbf7d0", "#a5f3fc", "#bfdbfe", "#ddd6fe", "#fbcfe8"]


def alphabet():
    grid = '<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:1.6mm">' + "".join(
        f'<div class="center" style="background:{COLS[i % 8]};border-radius:3mm;padding:1.2mm 0"><div class="fred" style="font-size:22px;line-height:1">{L}{L.lower()}</div><div class="em" style="font-size:23px;margin:.3mm 0">{e}</div><div style="font-size:10px;font-weight:700">{w}</div></div>'
        for i, (L, e, w) in enumerate(ABC)) + '<div class="center" style="background:#fff;border:2px dashed #93c5fd;border-radius:3mm;display:grid;place-items:center;font-size:9px">Draw your<br>favourite!</div><div class="center" style="background:#fff;border:2px dashed #93c5fd;border-radius:3mm;display:grid;place-items:center;font-size:9px">My name<br>starts with<br><b style="font-size:16px">M</b></div></div>'
    return topic_page("academic", "English Alphabet & Phonics", "Recognise letters A–Z and their sounds through pictures, songs and play.",
        ["Letter names A–Z", "Letter sounds (phonics) /a/ /b/ /k/", "Capital & small letters", "First sound of a word", "Letters in his name"],
        ["Teach <b>sounds first</b> (/m/ for moon), names later. One letter per week.", "Use the order: <b>See it → Say it → Feel it → Find it → Trace it</b>.", "Start with his name letters: <b>M-U-H-A-M-M-A-D</b>.", "Use objects from home for each letter (apple, ball, cup)."],
        ["<b>Letter hunt:</b> hide letter cards; he finds & says the sound.", "<b>Sound basket:</b> collect 3 things starting with /b/.", "<b>Sand/salt tray:</b> write the letter with a finger.", "<b>Alphabet song</b> + jumping on letter mats."],
        grid, "Circle the picture that starts with the letter · Colour the letter of the week · Cut & paste pictures under the right letter · Dot-marker letters",
        ["What sound does <b>M</b> make?", "Find something that starts with /b/.", "Which letter does your name start with?"],
        ["Knows 10+ letter names", "Says 10+ letter sounds", "Finds first sound of a word", "Recognises his name"],
        "Alphabet picture grid A–Z (apple, ball, cat…)", icon="🔤", practice_title="🖼️ Picture Alphabet — point, say the sound, and say the word")


def tracing():
    rows = "".join(f'<div style="margin-bottom:.6mm">{trace_letters(t, 54, 700, 61)}</div>' for t in ["A a A a A a", "M m M m M m", "B b B b B b", "1 2 3 4 5"])
    name = trace_letters("Muhammad", 60, 700, 70, "#86efac")
    return topic_page("academic", "Letter Tracing & My Name", "Build pencil control and learn to form letters, numbers and his own name.",
        ["Hold a crayon/pencil correctly", "Trace from top to bottom", "Form capital & small letters", "Trace numbers", "Trace his name"],
        ["Use <b>thick crayons</b> or short pencils — they help a tripod grip.", "Always start at the <b>top</b> (green dot) and go down.", "Do <b>finger tracing</b> first, then crayon. 5–10 minutes only.", "Laminate or use a plastic sleeve + whiteboard marker to reuse."],
        ["<b>Rainbow writing:</b> trace one letter 3 times in 3 colours.", "<b>Play-dough letters:</b> roll snakes and shape the letter.", "<b>Back writing:</b> draw a letter on his back — he guesses!", "<b>Water painting</b> letters on a wall/floor outside."],
        rows + '<div class="fred" style="font-size:12px;color:#16a34a;margin-top:1mm">✨ My name:</div>' + name,
        "Dotted letters with start dots and arrows · Name tracing strip · Number tracing 1–10 · 'Trace & colour' (trace B, colour the ball)",
        ["Where do we start writing? (at the top!)", "Can you trace your name?", "Which letter did you like most?"],
        ["Holds crayon with tripod grip", "Traces on dotted lines", "Traces letters of the week", "Traces his name"],
        "Dotted letters on 3-line writing guides with a pencil mascot", icon="✏️", practice_title="✏️ Trace the dotted letters (start at the top)")


def prewriting():
    return topic_page("academic", "Pre-Writing & Pencil Control", "Strengthen little hands and eyes before formal writing — lines, curves and zigzags.",
        ["Straight lines", "Zigzags", "Waves & curves", "Loops / circles", "Left-to-right movement"],
        ["Pre-writing lines are the <b>building blocks</b> of all letters.", "Always move <b>left → right</b> like reading.", "Build hand strength: play-dough, tongs, pegs, tearing paper.", "Sit him at a table with feet flat; paper slightly tilted."],
        ["<b>Help the bee reach the flower</b> (see below).", "<b>Clothes-peg game:</b> clip pegs on a card (finger strength).", "<b>Tong transfer:</b> move pom-poms or chickpeas between bowls.", "<b>Tear & paste</b> paper bits on a big letter shape."],
        prewrite_rows(),
        "Path mazes (help the car reach home) · Dot-to-dot shapes · Colour inside big shapes · Cutting along straight and wavy lines with safe scissors",
        ["Which way do we go? (left to right ➡️)", "Can you draw a big circle in the air?", "Show me a zigzag with your finger."],
        ["Draws straight & zigzag lines", "Draws waves and circles", "Uses tongs/pegs well", "Cuts on a straight line"],
        "Animals following dotted paths to their goal (bee→flower, car→home, fish→sea)", icon="〰️", practice_title="🐝 Help each one reach its friend — trace the dotted path")


def numbers():
    rows = [("🍎", 1), ("🌙", 2), ("⭐", 3), ("🐟", 4), ("🌸", 5), ("🍌", 6), ("🎈", 7), ("🦆", 8), ("🍇", 9), ("🚗", 10)]
    left = "".join(f'<div style="display:flex;align-items:center;gap:2mm;border-bottom:1px dashed #e5e7eb;padding:.4mm 0"><span class="fred" style="font-size:20px;width:9mm;color:#ea580c">{n}</span><span class="em" style="font-size:14.5px;letter-spacing:1px">{e * n}</span></div>' for e, n in rows)
    right = "".join(f'<div style="display:flex;align-items:center;gap:2mm;margin:.5mm 0"><span class="fred" style="font-size:15px;width:9mm;color:#2563eb">{n}</span>{ten_frame(min(n,10), 4)}{ten_frame(n-10, 4) if n>10 else ""}</div>' for n in [11, 12, 13, 14, 15, 16, 17, 18, 19, 20][::1])
    html = f'<div class="g2" style="gap:5mm"><div><div class="fred" style="font-size:12px;color:#ea580c">Count & say 1–10</div>{left}</div><div><div class="fred" style="font-size:12px;color:#2563eb">Ten-frames 11–20 (10 and some more)</div>{right}</div></div>'
    return topic_page("academic", "Numbers 1–20 & Counting", "Understand what numbers mean — count real things, recognise numerals and compare amounts.",
        ["Rote counting 1–20", "Counting objects (one-to-one)", "Recognise numerals 1–10 (then 20)", "More / less / same", "Number order"],
        ["Always count <b>real objects</b> first (dates, spoons, blocks), then pictures, then numerals.", "Touch each object as you count — <b>one touch, one number</b>.", "Use daily life: count stairs, rotis, cars, rakats.", "One number of the week; revise old ones daily."],
        ["<b>Number hopscotch</b> with chalk 1–10.", "<b>Feed the monster:</b> put 4 balls in a box-mouth.", "<b>Dice game:</b> roll, count dots, jump that many times.", "<b>Counting dhikr:</b> SubhanAllah ×10 on fingers."],
        html, "Count & circle the right number · Match numeral to dots · Colour 5 balloons · Draw 3 apples on the tree · Dot-to-dot 1–10",
        ["How many fingers do you have?", "Which is more: 3 or 5?", "Count backwards from 5 (rocket blast-off!)."],
        ["Counts aloud to 20", "Counts 10 objects correctly", "Recognises numerals 1–10", "Understands more/less"],
        "Rows of fruit/stars for counting and orange ten-frames for 11–20", icon="🔢", practice_title="🔢 Count with me")


def shapes():
    colours = [("Red", "#ef4444", "Laal"), ("Blue", "#3b82f6", "Neela"), ("Yellow", "#facc15", "Peela"), ("Green", "#22c55e", "Hara"), ("Orange", "#f97316", "Narangi"), ("Purple", "#a855f7", "Jamni"), ("Pink", "#ec4899", "Gulaabi"), ("Brown", "#92400e", "Bhoora"), ("Black", "#111827", "Kaala"), ("White", "#ffffff", "Safaid")]
    sw = "".join(f'<div class="center"><div style="width:11mm;height:11mm;border-radius:50%;background:{h};border:2px solid #d1d5db;margin:0 auto"></div><div class="fred" style="font-size:10.5px">{n}</div><div class="ru" style="font-size:9px">{u}</div></div>' for n, h, u in colours)
    html = f'<div style="display:grid;grid-template-columns:repeat(9,1fr);gap:1mm">{shapes_svg()}</div><div class="note" style="margin:1mm 0">👉 Trace the dashed shapes, then colour them: circle <b>red</b>, square <b>blue</b>, triangle <b>yellow</b>, star <b>yellow</b>, crescent <b>green</b>…</div><div style="display:grid;grid-template-columns:repeat(10,1fr);gap:1mm">{sw}</div>'
    return topic_page("academic", "Shapes & Colours", "Name and find basic shapes and colours in the world Allah made and around the home.",
        ["Circle, square, triangle, rectangle", "Oval, star, heart, diamond, crescent", "10 colours", "Colour mixing", "Shapes in real life"],
        ["Teach <b>2 shapes and 1–2 colours per week</b>.", "Say the shape in English & Urdu: circle = gol.", "Point out shapes everywhere: roti (circle), door (rectangle).", "Let him <b>feel</b> shapes (cut from cardboard) with eyes closed."],
        ["<b>Shape hunt</b> around the house — tick a list.", "<b>Colour mixing</b>: red + yellow = orange (paint in a zip bag).", "<b>Colour sort</b> clothes pegs, blocks or Smarties.", "<b>Shape pictures:</b> make a masjid, car or house from paper shapes."],
        html, "Colour by shape (all circles red) · Draw lines to match same shapes · Shape tracing · 'Find & count' shapes in a busy picture",
        ["What shape is a roti?", "What colour is the sky / grass?", "Find 3 things that are round."],
        ["Names 4 basic shapes", "Names 6+ colours", "Finds shapes in real life", "Sorts by colour"],
        "Dashed shapes to trace + colour swatches with Urdu names", icon="🔷", practice_title="🔷 Trace, name and colour the shapes")


def match_sort():
    pairs = [("🐰", "🥕"), ("🐒", "🍌"), ("🐝", "🌸"), ("🐱", "🐟"), ("🐄", "🌾")]
    right = ["🍌", "🐟", "🥕", "🌾", "🌸"]
    match = '<div style="display:flex;justify-content:space-between;align-items:stretch;padding:0 4mm">' + \
        '<div>' + "".join(f'<div style="display:flex;align-items:center;gap:2mm;margin:.4mm 0"><span class="em" style="font-size:22px">{a}</span><span style="width:3mm;height:3mm;border-radius:50%;background:#2563eb"></span></div>' for a, _ in pairs) + '</div>' + \
        '<div class="note" style="align-self:center;text-align:center">Draw a line<br>from each animal<br>to its food ✏️</div>' + \
        '<div>' + "".join(f'<div style="display:flex;align-items:center;gap:2mm;margin:.4mm 0"><span style="width:3mm;height:3mm;border-radius:50%;background:#2563eb"></span><span class="em" style="font-size:22px">{b}</span></div>' for b in right) + '</div></div>'
    pats = [("🔴🔵🔴🔵🔴", "AB"), ("⭐🌙⭐🌙⭐", "AB"), ("🍎🍎🍌🍎🍎", "AAB"), ("🟥🟨🟦🟥🟨", "ABC")]
    pat = "".join(f'<div style="display:flex;align-items:center;gap:2mm;margin:.6mm 0"><span class="em" style="font-size:19px;letter-spacing:2px">{p}</span><span class="circ"></span><span class="circ"></span><span class="pill" style="--c:#7c3aed">{k}</span></div>' for p, k in pats)
    odd = "".join(f'<div style="display:flex;gap:2mm;margin:.6mm 0" class="em">{"".join(f"<span style=font-size:20px>{x}</span>" for x in r)}</div>' for r in ["🍎🍌🍇🚗", "🐄🐐🐑✈️", "🔺🔺🔵🔺"])
    html = f'''<div class="g3" style="gap:4mm"><div><div class="fred" style="color:#2563eb;font-size:12px">1. Matching</div>{match}</div>
<div><div class="fred" style="color:#7c3aed;font-size:12px">2. What comes next? Draw it!</div>{pat}</div>
<div><div class="fred" style="color:#db2777;font-size:12px">3. Circle the odd one out</div>{odd}
<div class="fred" style="color:#ea580c;font-size:12px;margin-top:1.5mm">4. Sort: Big or small?</div><div class="em" style="font-size:13px">🐘 🐜 🏠 🔑 🌳 🍃</div><div style="display:flex;gap:2mm;margin-top:1mm"><div style="flex:1;border:2px dashed #ea580c;border-radius:2mm;height:9mm;font-size:9px;padding:.5mm">BIG</div><div style="flex:1;border:2px dashed #ea580c;border-radius:2mm;height:9mm;font-size:9px;padding:.5mm">small</div></div></div></div>'''
    return topic_page("academic", "Matching, Sorting & Patterns", "Grow early logic and maths thinking: same & different, groups, and what comes next.",
        ["Match same pictures", "Match things that go together", "Sort by colour/size/type", "AB, AAB, ABC patterns", "Odd one out"],
        ["Use <b>real objects</b> first: socks, spoons, buttons, blocks.", "Ask him <b>why</b>: ‘Why does this go here?’ — the talking is the learning.", "Start with AB patterns; move to AAB and ABC later.", "Mistakes are fine — say ‘Let's check together’."],
        ["<b>Sock matching</b> from the laundry basket.", "<b>Bead/pasta necklaces</b> with colour patterns.", "<b>Clap-stomp</b> patterns: clap, stomp, clap, stomp…", "<b>Memory cards</b> (pairs) face down — find the twins."],
        html, "Match shadows to objects · Sort pictures into 2 baskets (fruits / vegetables) · Continue the bead pattern · Spot the difference (2 pictures)",
        ["Which one doesn't belong? Why?", "What comes next: 🔴🔵🔴🔵…?", "Sort your toys into cars and animals."],
        ["Matches pairs", "Sorts by one rule", "Copies & continues AB pattern", "Finds odd one out"],
        "Animal-to-food matching lines, pattern rows with empty circles", icon="🧩", practice_title="🧩 Think & solve")


def vocab_gk():
    groups = [
        ("👨‍👩‍👦 Family", "Ammi · Abbu · Dada · Dadi · Nana · Nani · bhai · behan"),
        ("🦁 Animals", "🐄 cow 🐐 goat 🐫 camel 🐴 horse 🐑 sheep 🐔 hen 🦁 lion 🐘 elephant"),
        ("🍎 Fruits", "🍎 apple 🍌 banana 🥭 mango 🍇 grapes 🍊 orange 🍉 watermelon"),
        ("🥕 Vegetables", "🥕 carrot 🥔 potato 🍅 tomato 🧅 onion 🥒 cucumber"),
        ("🚗 Transport", "🚗 car 🚌 bus 🚲 cycle 🚂 train ✈️ plane 🚢 ship 🛺 rickshaw"),
        ("☀️ Weather", "☀️ sunny 🌧️ rainy ☁️ cloudy 💨 windy ❄️ cold 🔥 hot"),
        ("👮 Helpers", "👨‍⚕️ doctor 👮 police 👨‍🚒 firefighter 👨‍🌾 farmer 👨‍🏫 teacher"),
        ("🗓️ Time", "Days of week · morning/night · today/tomorrow · 5 daily prayers"),
        ("🇵🇰 My country", "Pakistan · flag (green & white, crescent & star) · my city name"),
    ]
    g = '<div class="g3" style="gap:2mm">' + "".join(f'<div style="background:#eff6ff;border-radius:3mm;padding:1.6mm 2.4mm"><div class="fred" style="font-size:12px;color:#1d4ed8">{t}</div><div style="font-size:10.5px">{w}</div></div>' for t, w in groups) + '</div>'
    g += '<div class="g2" style="margin-top:2mm;gap:2mm"><div style="background:#fef3c7;border-radius:3mm;padding:1.6mm 2.4mm;font-size:10.5px"><b class="fred">🗣️ Speaking starters:</b> “My name is…” · “I am 4 years old.” · “I like…” · “Can I have…, please?” · “Thank you / JazakAllah.” · “I feel…”</div><div style="background:#fce7f3;border-radius:3mm;padding:1.6mm 2.4mm;font-size:10.5px"><b class="fred">👂 Listening games:</b> Follow 2-step instructions (“Pick the ball and put it in the box”) · Guess the sound (clap, bell, water) · ‘Stop & go’ music game.</div></div>'
    return topic_page("academic", "Vocabulary, Speaking, Listening & General Knowledge", "Grow a big word bank, clear speaking, careful listening and knowledge of the world around him.",
        ["10–15 new words a week", "Speak in full sentences", "Follow 2–3 step instructions", "Family, animals, food, transport", "Weather, helpers, my country"],
        ["Talk <b>all day</b>: name what you do (‘I'm cutting the cucumber’).", "Expand his sentences: he says ‘car’ → you say ‘Yes, a big red car!’", "Bilingual is a gift — use English & Urdu naturally; don't mix within one sentence too much.", "Ask open questions: ‘What happened next?’ ‘Why?’"],
        ["<b>Mystery bag:</b> feel an object and describe it.", "<b>Picture talk:</b> describe a picture for 1 minute.", "<b>Show & tell:</b> he presents a toy to the family.", "<b>Telephone game</b> (whisper chain)."],
        g, "Picture-word cards to cut out · Circle what lives on a farm · Draw today's weather · 'Who uses this?' (stethoscope → doctor) matching",
        ["Name 3 animals and their sounds.", "What do we wear when it is cold?", "Who helps us when we are sick?"],
        ["Speaks in 4–6 word sentences", "Follows 2-step instructions", "Names 5 items per category", "Answers ‘why/what’ questions"],
        "Category word boxes with emojis; speech bubbles for speaking starters", icon="🗣️", practice_title="📖 Word bank — say it, show it, use it in a sentence")


def urdu_alif_bay():
    from urdu_data import ORDER, ALL
    cells = "".join(
        f'<div class="center" style="background:{COLS[i % 8]};border-radius:2.5mm;padding:0"><div style="display:flex;justify-content:center;align-items:center;gap:1mm"><span style="font-family:Amiri;font-weight:700;font-size:23px;line-height:1.35">{ch}</span><span class="em" style="font-size:16px">{ALL[ch][5]}</span></div>'
        f'<div style="font-family:Amiri;font-size:12px;line-height:1.3;direction:rtl">{ALL[ch][2]}</div><div style="font-size:8.5px;font-weight:700">{ALL[ch][1]}</div></div>'
        for i, ch in enumerate(ORDER))
    grid = f'<div style="display:grid;grid-template-columns:repeat(8,1fr);gap:1.3mm;direction:rtl">{cells}<div class="center" style="background:#fff;border:2px dashed #93c5fd;border-radius:2.5mm;display:grid;place-items:center;font-size:9px;direction:ltr">39 letters<br>MashaAllah!</div></div>'
    return topic_page("academic", "Urdu Alif Bay (اردو حروفِ تہجی)", "Learn our national language’s letters with pictures — right to left, one harf a week, side by side with English.",
        ['39 Urdu letters <span style="font-family:Amiri;unicode-bidi:isolate">ا</span> to <span style="font-family:Amiri;unicode-bidi:isolate">ے</span>', "Bay se Bakri — letter + word", "Reading right ⬅️ left", 'Dots change letters: <span style="font-family:Amiri;unicode-bidi:isolate">ب</span> <span style="font-family:Amiri;unicode-bidi:isolate">ت</span> <span style="font-family:Amiri;unicode-bidi:isolate">ث</span>', 'Hidden letters <span style="font-family:Amiri;unicode-bidi:isolate">ڑ ں ھ ء ے</span>'],
        ["Teach <b>1 Urdu harf per week</b> beside the English letter of the week.", "Always say: <b>“Bay se Bakri”</b> — letter, sound, word, picture.", "Trace from the <b>right side</b>; point out the <b>dots</b> every time.", "Use the <b>Urdu Alif Bay</b> section of the Worksheet Book (chart + one sheet per letter)."],
        ["<b>Harf hunt:</b> find the letter on Urdu signs, newspapers, cereal boxes.", "<b>Play-dough letters</b> and finger-writing in a sand tray (right to left).", '<b>Dots game:</b> put buttons as dots — <span style="font-family:Amiri;unicode-bidi:isolate">ب</span> (1), then <span style="font-family:Amiri;unicode-bidi:isolate">ت</span> (2), then <span style="font-family:Amiri;unicode-bidi:isolate">ث</span> (3)!', "<b>Alif Bay song</b> and a picture walk: ‘Alif se Angoor…’"],
        grid, "Colour the big harf · trace from the right · circle the letter among look-alikes · match harf to picture · count the dots · missing letter in order",
        ["Bay se…? (Bakri!)", 'How many dots does <span style="font-family:Amiri;unicode-bidi:isolate">ت</span> have?', "Which side do we start Urdu writing?"],
        ["Says 10+ Urdu letter names", "Matches harf to picture", 'Tells <span style="font-family:Amiri;unicode-bidi:isolate">ب ت ث</span> apart by dots', "Traces from right to left"],
        "Urdu alphabet chart with a picture for every harf", icon="✍️", practice_title="✍️ Alif Bay chart — read from the RIGHT: “Alif se Angoor, Bay se Bakri…”")
