from ws_lib import *
from lib import stick

# ================================================================ MY WORLD & ME


def senses_ws():
    left = [("👀", "eyes"), ("👂", "ears"), ("👃", "nose"), ("👅", "tongue"), ("✋", "hands")]
    right = shuf([("🌈", "see a rainbow"), ("🎵", "hear the adhan"), ("🌸", "smell a flower"), ("🍦", "taste ice-cream"), ("🧸", "touch a soft teddy")], 3)
    body = part(1, "Match each body part to what it helps you do", "Jism ke hisse ko us ke kaam se milao") + match_cols(left, right, 44, tw="38mm") + \
        '<div class="note center">Allah gave us <b>5 senses</b>. Let\'s say <b>Alhamdulillah!</b> 🤲</div>'
    return ws("world", "My Five Senses", ["match", "say"], "Point to your eyes, ears, nose, tongue and hands. Draw a line to what each one helps you do.",
              "Apni aankhein, kaan, naak, zabaan aur haath dikhao. Har ek ko us ke kaam se milao.", body, "Body parts and senses",
              answer="eyes–rainbow, ears–adhan, nose–flower, tongue–ice-cream, hands–teddy")


def family_ws():
    frames = "".join(f'<div style="border:3px dashed var(--c);border-radius:5mm;background:#fff;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;padding:1.5mm"><div class="fred" style="font-size:14px;color:var(--c)">{n}</div></div>' for n in ["Ammi", "Abbu", "Me", "", "", ""])
    hearts = "".join(heart(46) for _ in range(10))
    body = part(1, "Draw your family. Write (or ask Ammi to write) the names in the empty frames", "Apne ghar walon ki tasveer banao") + \
        f'<div style="flex:1;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr;gap:3mm">{frames}</div>' + \
        part(2, "How many people are in your family? Colour that many hearts", "Kitne log hain? Utne dil rang karo") + \
        f'<div style="display:flex;justify-content:space-around;background:#fff;border-radius:4mm;padding:2mm">{hearts}</div>' + \
        '<div class="note center">Make dua: <b>Rabbir-hamhuma kama rabbayani saghira</b> — “My Lord, have mercy on my parents.” 💚</div>'
    return ws("world", "My Family", ["draw", "count", "colour"], "Draw each person in your family in a frame. Then count them and colour that many hearts.",
              "Har frame mein ghar ke ek fard ki tasveer banao. Phir gino aur utne dil rang karo.", body, "Family vocabulary, counting, love & respect")


def fruit_veg_ws():
    items = shuf([("🍎", "apple"), ("🥕", "carrot"), ("🍌", "banana"), ("🥦", "broccoli"), ("🍇", "grapes"), ("🥔", "potato"), ("🥭", "mango"), ("🍅", "tomato")], 8)
    body = part(1, "Fruits go in one basket, vegetables in the other", "Phal aur sabziyan alag karo") + \
        paste_boxes([("🧺", "Fruits", "Phal"), ("🧺", "Vegetables", "Sabziyan")]) + cut_strip(items, 30, "23mm")
    return ws("world", "Fruits & Vegetables (Cut & Paste)", ["cut", "say"], "Cut out each picture. Is it a fruit or a vegetable? Paste it in the right basket.",
              "Har tasveer kaato. Phal hai ya sabzi? Sahi tokri mein chipkao.", body, "Sorting food groups, vocabulary",
              answer="Fruits: apple, banana, grapes, mango · Vegetables: carrot, broccoli, potato, tomato (tomato can be either — both answers OK!)")


def helpers_ws():
    left = [("👨‍⚕️", "doctor"), ("👨‍🚒", "firefighter"), ("👨‍🌾", "farmer"), ("👨‍🍳", "cook"), ("👮", "police officer"), ("👨‍🏫", "teacher")]
    right = shuf([("🩺", "stethoscope"), ("🧯", "fire extinguisher"), ("🚜", "tractor"), ("🍳", "pan"), ("🚓", "police car"), ("📚", "books")], 8)
    body = part(1, "Draw a line from each helper to the thing they use", "Madadgar ko us ki cheez se milao") + match_cols(left, right, 40, tw="38mm") + \
        '<div class="note center">When someone helps us we say: <b>JazakAllahu khairan!</b> 🎁</div>'
    return ws("world", "Our Helpers", ["match", "say"], "Who uses what? Say each helper's name, then match them to their tool.",
              "Kaun kya istemal karta hai? Naam bolo aur sahi cheez se milao.", body, "Community helpers",
              answer="doctor–stethoscope, firefighter–extinguisher, farmer–tractor, cook–pan, police–police car, teacher–books")


def weather_ws():
    left = [("☀️", "sunny"), ("🌧️", "rainy"), ("❄️", "cold"), ("💨", "windy")]
    right = shuf([("🧢", "cap"), ("☂️", "umbrella"), ("🧤", "gloves"), ("🧥", "jacket")], 5)
    body = part(1, "What do we wear? Match the weather to the right thing", "Mausam ke mutabiq kya pehnein?") + match_cols(left, right, 44) + \
        part(2, "Look outside! Draw today's weather", "Aaj ka mausam banao") + draw_box("Today the weather is: ______________") + \
        '<div class="note center">When it rains, the Prophet ﷺ would say: <b>“Allahumma sayyiban nafi‘a”</b> — O Allah, make it a useful rain. 🌧️</div>'
    return ws("world", "Weather & What We Wear", ["match", "draw"], "Match each weather to what we wear. Then look out of the window and draw today's weather.",
              "Mausam ko kapron se milao. Phir khirki se dekho aur aaj ka mausam banao.", body, "Weather vocabulary, observation",
              answer="sunny–cap, rainy–umbrella, cold–gloves, windy–jacket")


def feelings_ws():
    sits = [("🎁", "Dada gave me a gift."), ("🧸", "I lost my teddy."), ("😤", "Someone grabbed my toy."), ("🤗", "Ammi gave me a big hug.")]
    cells = "".join(f'<div class="tile" style="gap:1.5mm">{E(e, 34)}<div class="fred" style="font-size:13.5px;text-align:center">{t}</div>{face_blank(36)}<div class="lab">I feel ________</div></div>' for e, t in sits)
    body = part(1, "How would you feel? Draw the face (eyes + mouth)", "Kaisa mehsoos karoge? Chehra banao") + \
        f'<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;gap:3mm">{cells}</div>' + \
        '<div class="note center">Feeling words: <b>happy 😊 · sad 😢 · angry 😠 · scared 😨 · surprised 😲</b>. When angry: stop, say <b>A‘udhu billah</b>, breathe 🎈</div>'
    return ws("world", "How Do I Feel?", ["draw", "say"], "Listen to each little story. Draw a face showing how you would feel, and say the feeling word.",
              "Har chhoti kahani suno. Chehra banao ke tum kaisa mehsoos karoge, aur lafz bolo.", body, "Emotional vocabulary, empathy",
              answer="happy · sad · angry (then calm down) · happy/loved — any honest answer is right")


def healthy_ws():
    items = shuf([("🍎", "apple"), ("🍭", "lollipop"), ("🥦", "broccoli"), ("🍩", "donut"), ("🥛", "milk"), ("🍟", "chips"), ("🍌", "banana"), ("🥤", "fizzy drink"), ("🥕", "carrot"), ("💧", "water"), ("🍬", "candy"), ("🥚", "egg")], 12)
    body = part(1, "Circle the healthy foods 🟢 and put a cross ✖ on the ‘sometimes’ foods", "Sehatmand khane par daira, baaqi par cross") + tiles(items, 4, 54, None, 12.5) + \
        '<div class="note center">“Eat, drink, but do not waste.” — Qur\'an (7:31) · Healthy food makes us strong to learn and pray! 💪</div>'
    return ws("world", "Healthy Food Choices", ["circle", "tick"], "Which foods make your body strong? Circle them. Cross out the foods we should only eat sometimes.",
              "Kaunse khane jism ko mazboot banate hain? Un par daira lagao. Kabhi kabhi wale khano par cross lagao.", body, "Healthy habits",
              answer="Healthy: apple, broccoli, milk, banana, carrot, water, egg · Sometimes: lollipop, donut, chips, fizzy drink, candy")


def handwash_ws():
    steps = [("💧", "Wet hands"), ("🧼", "Soap"), ("👐", "Scrub 20 sec"), ("🚿", "Rinse"), ("🧻", "Dry")]
    order = shuf(steps, 12)
    body = part(1, "Write 1, 2, 3, 4, 5 to show the right order", "Sahi tarteeb mein number likho") + order_cards(order, 5, 56) + \
        part(2, "Colour the soap bubbles while you sing “Alhamdulillah” 3 times", "Bulbulay rang karo") + \
        f'<div style="flex:1;background:#fff;border-radius:4mm;display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 400 140" style="height:100%;max-height:60mm"><g fill="#fff" stroke="#475569" stroke-width="3">{"".join(f"<circle cx={x} cy={y} r={r} />" for x, y, r in [(60, 80, 34), (130, 50, 24), (180, 100, 30), (250, 60, 38), (320, 95, 28), (370, 40, 18), (100, 120, 14)])}</g></svg></div>' + \
        '<div class="note center">Cleanliness is half of faith (Muslim). Wash hands before eating, after the toilet and after playing! 🧼</div>'
    return ws("world", "Washing My Hands", ["order", "write", "colour"], "Look at the pictures. What do we do first? Write the numbers 1 to 5 in the boxes.",
              "Tasveerein dekho. Pehle kya karte hain? Dabbon mein 1 se 5 tak number likho.", body, "Sequencing, hygiene",
              answer=" → ".join(t for _, t in steps) + "  (boxes: " + ", ".join(str(steps.index(s) + 1) for s in order) + " left-to-right)")


def first_then_ws():
    seqs = [[("🌰", "seed"), ("🌱", "sprout"), ("🌻", "flower")], [("🥚", "egg"), ("🐣", "chick"), ("🐔", "hen")], [("🛏️", "wake up"), ("🪥", "brush teeth"), ("🍳", "breakfast")]]
    rows = ""
    ans = []
    for i, sq in enumerate(seqs):
        o = shuf(sq, i + 21)
        ans.append(", ".join(str(sq.index(x) + 1) for x in o))
        rows += f'<div style="flex:1">{order_cards(o, 3, 52)}</div>'
    body = part(1, "Write 1 (first), 2 (then), 3 (last) under each picture", "Pehle, phir, aakhir mein") + f'<div style="flex:1;display:flex;flex-direction:column;gap:3mm">{rows}</div>' + \
        '<div class="note center">Now tell the story: <b>“First… then… last…”</b> 🗣️</div>'
    return ws("world", "First, Then, Last", ["order", "write", "say"], "What happens first? Number the pictures in each row 1, 2, 3. Then tell the story.",
              "Pehle kya hota hai? Har qatar ki tasveeron par 1, 2, 3 likho. Phir kahani sunao.", body, "Sequencing, storytelling",
              answer=" | ".join(f"row {i+1}: {a}" for i, a in enumerate(ans)))


def order_ws():
    """Washing hands + life sequences on one page (was two pages)."""
    steps = [("💧", "Wet hands"), ("🧼", "Soap"), ("👐", "Scrub 20 sec"), ("🚿", "Rinse"), ("🧻", "Dry")]
    order = shuf(steps, 12)
    seqs = [[("🌰", "seed"), ("🌱", "sprout"), ("🌻", "flower")], [("🥚", "egg"), ("🐣", "chick"), ("🐔", "hen")]]
    rows, ans = "", []
    for i, sq in enumerate(seqs):
        o = shuf(sq, i + 21)
        ans.append(", ".join(str(sq.index(x) + 1) for x in o))
        rows += f'<div style="flex:1">{order_cards(o, 3, 50)}</div>'
    body = part(1, "Washing my hands: write 1 to 5 in the right order", "Haath dhone ki tarteeb — 1 se 5") + order_cards(order, 5, 50) + \
        '<div class="note center">🧼 Cleanliness is half of faith (Muslim). Wash before eating, after the toilet and after playing — sing “Alhamdulillah” 3 times while you scrub!</div>' + \
        part(2, "What happens first? Write 1 (first), 2 (then), 3 (last)", "Pehle, phir, aakhir mein") + f'<div style="flex:1;display:flex;flex-direction:column;gap:3mm">{rows}</div>' + \
        '<div class="note center">Now tell the story: <b>“First… then… last…”</b> 🗣️ SubhanAllah — Allah makes seeds grow and chicks hatch!</div>'
    return ws("world", "First, Then, Last", ["order", "write", "say"], "Put each row in order. Write the numbers in the boxes, then tell the story with “first, then, last”.",
              "Har qatar ko tarteeb do. Dabbon mein number likho, phir “pehle, phir, aakhir” se kahani sunao.", body, "Sequencing, hygiene, life cycles",
              answer="Hands: " + ", ".join(str(steps.index(s) + 1) for s in order) + " (left→right) | seed row: " + ans[0] + " | egg row: " + ans[1])


def safety_ws():
    items = [("🔥", "Touching the hot stove"), ("🚸", "Holding hands to cross the road"), ("🔪", "Playing with a knife"), ("🚲", "Wearing a helmet on my cycle"),
             ("💊", "Eating medicine like sweets"), ("📞", "Knowing Ammi & Abbu's names"), ("🏊", "Swimming only with a grown-up"), ("🔌", "Poking the plug socket")]
    body = part(1, "Is it SAFE? Tick ✔ for safe and ✖ for not safe", "Mehfooz hai ya nahi?") + yes_no(items, 2, 44)
    return ws("world", "Safe or Not Safe?", ["tick", "say"], "Listen to each one. Is it safe? Tick the green ✔ for safe or the red ✖ for not safe.",
              "Har ek suno. Kya yeh mehfooz hai? Mehfooz ke liye ✔ aur ghair-mehfooz ke liye ✖.", body, "Personal safety",
              answer="✖ stove, ✔ hold hands, ✖ knife, ✔ helmet, ✖ medicine, ✔ names, ✔ swim with adult, ✖ socket")


def world_sheets():
    return [senses_ws(), family_ws(), fruit_veg_ws(), helpers_ws(), weather_ws(), feelings_ws(), healthy_ws(), order_ws()]


# ================================================================ LITTLE MUSLIM STAR


def allah_made_ws():
    items = shuf([("☀️", "sun"), ("🚗", "car"), ("🌳", "tree"), ("🪑", "chair"), ("🐫", "camel"), ("📱", "phone"), ("🌧️", "rain"), ("⛰️", "mountain"), ("🚲", "cycle"), ("🌸", "flower"), ("🐟", "fish"), ("🏠", "house")], 1)
    body = part(1, "Circle everything that ALLAH made", "Jo Allah ne banaya us par daira lagao") + tiles(items, 4, 54, None, 12.5) + \
        '<div class="tile" style="flex-direction:row;gap:3mm;background:var(--s)">' + E("🤲", 34) + '<div class="fred" style="font-size:14px">Allah made the sun, rain, trees and animals. People made cars and chairs — but Allah gave people their hands and brains! <span style="color:var(--c)">SubhanAllah!</span></div></div>'
    return ws("isl", "Allah Made It!", ["circle", "say"], "Look at each picture. Did Allah make it, or did people make it? Circle the things Allah made.",
              "Har tasveer dekho. Allah ne banaya ya insaanon ne? Allah ki banayi cheezon par daira lagao.", body, "Allah the Creator",
              answer="Allah made: sun, tree, camel, rain, mountain, flower, fish · People made: car, chair, phone, cycle, house")


def thankful_ws():
    frames = "".join(draw_box(f"{i}.") for i in (1, 2, 3))
    body = part(1, "Draw 3 things you are thankful to Allah for", "3 cheezein banao jin par shukar karte ho") + f'<div style="flex:1;display:grid;grid-template-columns:repeat(3,1fr);gap:3mm">{frames}</div>' + \
        part(2, "Trace: Alhamdulillah (All praise is for Allah)", "Alhamdulillah trace karo") + trace_row("Alhamdulillah", 1, 50, 760, True) + trace_row("Alhamdulillah", 1, 50, 760, False) + \
        f'<div class="tile" style="background:var(--s)"><div class="ar" style="font-size:34px;color:var(--c)">الْحَمْدُ لِلَّهِ</div></div>'
    return ws("isl", "Thank You, Allah!", ["draw", "trace", "say"], "Think of 3 blessings (ni'mah) Allah gave you. Draw them, then trace “Alhamdulillah”.",
              "Allah ki 3 ne'matein socho, unki tasveer banao, phir “Alhamdulillah” trace karo.", body, "Gratitude (shukr)")


def arabic_trace_ws():
    body = part(1, "Trace the name of ALLAH", "Allah ka naam trace karo") + \
        trace_row("اللَّه", 2, 84, 760, True, "#22c55e", "Amiri", 700, arabic=True) + \
        part(2, "Trace the name of our Prophet MUHAMMAD ﷺ", "Nabi ﷺ ka naam trace karo") + \
        trace_row("مُحَمَّد", 2, 78, 760, True, "#22c55e", "Amiri", 700, arabic=True) + \
        part(3, "Colour the big names", "Bare naam rang karo") + \
        f'<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;gap:3mm"><div class="tile">{outline_text("اللَّه", 120, 300, 150, "Amiri", 700, arabic=True)}<div class="fred">Allah</div></div><div class="tile">{outline_text("مُحَمَّد", 110, 300, 150, "Amiri", 700, arabic=True)}<div class="fred">Muhammad ﷺ</div></div></div>' + \
        '<div class="note center">✍️ Arabic is written from <b>right to left</b> ⬅️. Your name is Muhammad too — what a blessed name!</div>'
    return ws("isl", "Allah & Muhammad ﷺ in Arabic", ["trace", "colour", "say"], "Trace the Arabic names starting from the RIGHT side. Then colour the big names.",
              "Arabi naam daayen taraf se shuru kar ke trace karo. Phir bare naam rang karo.", body, "Arabic letter shapes, love for Allah & the Prophet ﷺ",
              tip="The first word in each row is solid — he copies it. Check with your Qaida teacher.")


def magic_words_ws():
    left = [("🍽️", "before eating"), ("🤧", "after sneezing"), ("🤝", "meeting someone"), ("🌈", "seeing a rainbow"), ("🎁", "getting a gift")]
    right = shuf([("💬", "Bismillah"), ("💬", "Alhamdulillah"), ("💬", "Assalamu Alaikum"), ("💬", "SubhanAllah"), ("💬", "JazakAllahu khairan")], 6)
    right = [(f'<span class="fred" style="font-size:15px;color:var(--c)">{w}</span>', "") for _, w in right]
    body = part(1, "What do we say? Draw a line to the right magic word", "Kya kehte hain? Sahi lafz se milao") + match_cols(left, right, 42, tw="40mm")
    return ws("isl", "Islamic Magic Words", ["match", "say"], "Ammi/Abbu reads the words. Match each moment to the word we say, and say it out loud!",
              "Ammi/Abbu alfaaz parhein. Har moqe ko sahi lafz se milao aur zor se bolo!", body, "Islamic phrases",
              answer="eating–Bismillah, sneezing–Alhamdulillah, meeting–Assalamu Alaikum, rainbow–SubhanAllah, gift–JazakAllahu khairan")


def dua_cards_ws():
    cards = [("🍽️", "Before eating", "بِسْمِ اللَّهِ", "Bismillah"), ("😋", "After eating", "الْحَمْدُ لِلَّهِ", "Alhamdulillah"), ("😴", "Before sleeping", "بِاسْمِكَ اللَّهُمَّ أَمُوتُ وَأَحْيَا", "Bismika Allahumma amutu wa ahya"),
             ("🌅", "Waking up", "الْحَمْدُ لِلَّهِ الَّذِي أَحْيَانَا", "Alhamdu lillahil-ladhi ahyana…"), ("🚿", "Leaving the toilet", "غُفْرَانَكَ", "Ghufranak"), ("📚", "Before learning", "رَبِّ زِدْنِي عِلْمًا", "Rabbi zidni ‘ilma")]
    html = '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;border-top:2px dashed #64748b;border-left:2px dashed #64748b">' + "".join(
        f'<div style="border-right:2px dashed #64748b;border-bottom:2px dashed #64748b;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:2mm;background:#fff">'
        f'<span class="em" style="font-size:52px;filter:grayscale(1);opacity:.55">{e}</span><div class="fred" style="font-size:16px;color:var(--c)">{t}</div><div class="ar" style="font-size:25px">{a}</div><div style="font-size:11.5px;font-style:italic">{tr}</div></div>'
        for e, t, a, tr in cards) + "</div>"
    body = part(1, "Colour the cards, cut along the dashed lines and stick them where you use each dua", "Card rang karo, kaato aur sahi jagah chipkao") + html
    return ws("isl", "My Dua Cards (Colour & Cut)", ["colour", "cut", "say"], "Colour each dua card. Cut them out and stick them on the dining table, bed and door.",
              "Har dua card rang karo. Kaat kar dining table, bistar aur darwaze par chipkao.", body, "Daily duas", tip="Say the dua together every time you pass the card.")


def wudu_ws():
    steps = [("👐", "Wash hands"), ("👄", "Rinse mouth"), ("😊", "Wash face"), ("💪", "Wash arms"), ("💆", "Wipe head"), ("🦶", "Wash feet")]
    order = shuf(steps, 31)
    body = part(1, "Write 1 to 6 to show the order of wudu", "Wudu ki tarteeb mein number likho") + order_cards(order, 3, 58) + \
        part(2, "Before wudu we say…", "Wudu se pehle kehte hain") + f'<div class="tile" style="background:var(--s)"><div class="fred" style="font-size:22px">Bismillah <span class="ar" style="font-size:26px">بِسْمِ اللَّهِ</span></div></div>' + \
        part(3, "Colour 3 drops — we wash most parts 3 times!", "3 qatray rang karo") + \
        f'<div style="display:flex;justify-content:center;gap:8mm">{"".join(E("💧", 52, "filter:grayscale(1);opacity:.5") for _ in range(3))}</div>' + \
        part(4, "Draw yourself making wudu", "Wudu karte hue apni tasveer banao") + draw_box("")
    return ws("isl", "Wudu Steps in Order", ["order", "write", "colour"], "Look at the wudu pictures. Which comes first? Write the numbers 1 to 6.",
              "Wudu ki tasveerein dekho. Pehle kya aata hai? 1 se 6 tak number likho.", body, "Wudu sequence",
              answer=" → ".join(t for _, t in steps) + " (boxes: " + ", ".join(str(steps.index(s) + 1) for s in order) + ")")


def salah_pos_ws():
    left = [(stick(p, w=70), "") for p in ["qiyam", "ruku", "sajdah", "jalsa"]]
    right = [(f'<span class="fred" style="font-size:15px;color:var(--c)">{n}</span>', u) for n, u in shuf([("Standing", "Qiyam"), ("Bowing", "Ruku"), ("Prostrating", "Sujood"), ("Sitting", "Jalsa")], 4)]
    body = part(1, "Match each position to its name", "Har halat ko naam se milao") + match_cols(left, right, gap="40mm", tw="40mm") + \
        part(2, "Now stand up and show Ammi each position, slowly and calmly 🧎")
    return ws("isl", "Salah Positions", ["match", "say"], "Look at each picture of salah. Draw a line to its name. Then show the position yourself!",
              "Namaz ki har tasveer dekho, naam se milao. Phir khud kar ke dikhao!", body, "Salah awareness",
              answer="1 standing (qiyam), 2 bowing (ruku), 3 sujood, 4 sitting (jalsa)")


def rakats_ws():
    prayers = [("🌄", "Fajr", 2), ("☀️", "Zuhr", 4), ("🌤️", "Asr", 4), ("🌇", "Maghrib", 3), ("🌙", "Isha", 4)]
    rows = "".join(f'<div class="crow"><div class="cp" style="width:42mm;display:flex;align-items:center;gap:2mm">{E(e, 34)}<span class="fred" style="font-size:20px">{n}</span></div><div style="flex:1;display:flex;justify-content:space-around">{"".join(prayer_mat(40) for _ in range(4))}</div><span class="pill" style="font-size:14px">{k} rakats</span></div>' for e, n, k in prayers)
    body = part(1, "Read the number of fard rakats. Colour that many prayer mats", "Utni jaye-namaz rang karo") + f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-around;gap:2mm">{rows}</div>' + \
        '<div class="note center">2 + 4 + 4 + 3 + 4 = <b>17</b> fard rakats every day. Count them with Abbu! 🔢</div>'
    return ws("isl", "5 Prayers & Their Rakats", ["count", "colour", "say"], "Say the name of each prayer. Colour the same number of prayer mats as its rakats.",
              "Har namaz ka naam bolo. Jitni rakatein utni jaye-namaz rang karo.", body, "Names of 5 prayers, counting",
              answer="Fajr 2 · Zuhr 4 · Asr 4 · Maghrib 3 · Isha 4")


def masjid_colour_ws():
    cnt = "".join(f'<div style="display:flex;align-items:center;gap:2mm">{E(e, 24)}<span class="fred" style="font-size:14px">{n}</span><div class="nbox" style="width:13mm;height:10mm"></div></div>' for e, n in [("🔵", "Domes"), ("🗼", "Minarets"), ("🚪", "Doors"), ("🪟", "Windows"), ("🌙", "Moons")])
    body = part(1, "Colour the masjid beautifully", "Masjid ko khoobsurat rang do") + f'<div style="flex:1;min-height:0;background:#fff;border-radius:4mm;padding:2mm;display:flex;align-items:center">{masjid_outline(560)}</div>' + \
        part(2, "Count and write", "Gino aur likho") + f'<div style="display:flex;justify-content:space-around;flex-wrap:wrap;gap:2mm">{cnt}</div>'
    return ws("isl", "Colour the Masjid", ["colour", "count", "write"], "Colour the masjid, then count its domes, minarets, doors, windows and moons.",
              "Masjid rang karo, phir gumbad, minar, darwaze, khirkiyan aur chaand gino.", body, "Masjid awareness, counting",
              answer="Domes 1 · Minarets 2 · Doors 1 · Windows 2 · Moons 2")


def masjid_manners_ws():
    items = [("🤫", "Using a quiet ‘masjid voice’"), ("🏃", "Running around during salah"), ("👟", "Putting shoes on the rack"), ("📢", "Shouting and playing loudly"),
             ("🦶", "Entering with the right foot"), ("🍬", "Throwing wrappers on the floor"), ("🧎", "Sitting nicely and listening"), ("🤝", "Saying Salam to people")]
    body = part(1, "Good manners in the masjid? Tick ✔ or ✖", "Masjid ke adaab — ✔ ya ✖") + yes_no(items, 2, 44)
    return ws("isl", "Masjid Manners", ["tick", "say"], "Is it a good thing to do in the masjid? Tick ✔ for good or ✖ for not good.",
              "Kya masjid mein yeh karna achha hai? Achhe ke liye ✔, bure ke liye ✖.", body, "Masjid etiquette",
              answer="✔ quiet, ✖ running, ✔ shoes on rack, ✖ shouting, ✔ right foot, ✖ wrappers, ✔ sitting nicely, ✔ Salam")


def good_deeds_ws():
    items = [("🧸", "Sharing my toys"), ("👊", "Hitting my brother"), ("🧺", "Helping Ammi"), ("🤥", "Telling a lie"), ("😊", "Smiling at people"),
             ("🗑️", "Wasting food"), ("🐦", "Giving water to birds"), ("🙏", "Saying sorry")]
    body = part(1, "Good deed or not? Tick ✔ or ✖", "Achha kaam ya nahi?") + yes_no(items, 2, 44) + \
        '<div class="note center">Every good deed is a <b>hasanah</b> 🌟 — Allah loves people who do good!</div>'
    return ws("isl", "Good Deed or Not?", ["tick", "say"], "Is this a good deed that Allah loves? Tick ✔ for good deeds and ✖ for not good.",
              "Kya yeh achha kaam hai jo Allah ko pasand hai? Achhe ke liye ✔, bure ke liye ✖.", body, "Akhlaq — good character",
              answer="✔ sharing, ✖ hitting, ✔ helping, ✖ lying, ✔ smiling, ✖ wasting, ✔ water for birds, ✔ sorry")


def ark_ws():
    animals = [("🦁", "lion"), ("🐘", "elephant"), ("🦒", "giraffe"), ("🐫", "camel"), ("🐑", "sheep")]
    left = animals
    right = shuf(animals, 12)
    body = f'<div class="tile" style="background:var(--s)">{ark_outline(240)}<div class="fred" style="font-size:13px">Prophet Nuh عليه السلام built a big ark. The animals came in <b>pairs</b> (twos)!</div></div>' + \
        part(1, "Join each animal to its partner", "Har janwar ko us ke jore se milao") + match_cols(left, right, 40, gap="40mm") + \
        f'<div style="display:flex;align-items:center;gap:3mm;justify-content:center">{part(2, "How many pairs?", "Kitne jore?")}<div class="nbox" style="width:16mm;height:12mm"></div><span class="note">…then colour the ark!</span></div>'
    return ws("isl", "Prophet Nuh's Ark", ["match", "count", "colour"], "Draw a line between the two animals that are the same. Count the pairs and colour the ark.",
              "Ek jaise do janwaron ko lakeer se milao. Jore gino aur kashti rang karo.", body, "Story recall, matching, counting", answer="5 pairs")


def yunus_ws():
    body = part(1, "Colour the big whale and the sea", "Whale aur samandar rang karo") + \
        f'<div style="flex:1;min-height:0;background:#fff;border-radius:4mm;display:flex;align-items:center">{whale_outline(600)}</div>' + \
        part(2, "Say the dua of Prophet Yunus عليه السلام with Ammi", "Dua Ammi ke saath parho") + \
        '<div class="tile" style="background:var(--s)"><div class="ar" style="font-size:22px">لَا إِلَٰهَ إِلَّا أَنْتَ سُبْحَانَكَ إِنِّي كُنْتُ مِنَ الظَّالِمِينَ</div><div style="font-size:11px;font-style:italic">La ilaha illa anta, subhanaka inni kuntu minaz-zalimin (Al-Anbiya 21:87)</div></div>' + \
        part(3, "Draw 5 little fish swimming around the whale 🐟", "5 chhoti machhliyan banao")
    return ws("isl", "Prophet Yunus & the Whale", ["colour", "say", "draw"], "Remember the story? In the dark, Prophet Yunus made dua and Allah saved him. Colour the whale and say his dua.",
              "Kahani yaad hai? Andhere mein Nabi Yunus ne dua ki aur Allah ne bacha liya. Whale rang karo aur dua parho.", body, "Story recall, dua")


def ant_maze_ws():
    body = '<div class="tile" style="background:var(--s);flex-direction:row;gap:3mm">' + E("🐜", 36) + '<div class="fred" style="font-size:13px">The little ant said: “Ants, go into your homes so the army of Sulaiman does not step on you!” Prophet Sulaiman عليه السلام smiled and thanked Allah. (Surah An-Naml)</div></div>' + \
        part(1, "Help the ant get home safely", "Cheonti ko ghar pohnchao") + f'<div style="flex:1;min-height:0;display:flex;justify-content:center;background:#fff;border-radius:4mm;padding:2mm">{maze(23, 6, 6, "🐜", "🕳️")}</div>' + \
        '<div class="note center">Lesson: be kind to even the smallest creatures. Never step on ants! 🐜💚</div>'
    return ws("isl", "Prophet Sulaiman & the Ant", ["maze", "trace"], "Start at the ant. Draw a line through the maze to the ant's home (the hole).",
              "Cheonti se shuru karo. Bhool bhulaiyan se guzar kar us ke ghar (sooraakh) tak lakeer banao.", body, "Story recall, pencil control")


def dog_maze_ws():
    body = '<div class="tile" style="background:var(--s);flex-direction:row;gap:3mm">' + E("🐕", 36) + '<div class="fred" style="font-size:13px">A man saw a very thirsty dog. He filled his shoe with water from the well and gave the dog a drink. Allah loved his kindness and forgave him. (Bukhari)</div></div>' + \
        part(1, "Take the water to the thirsty dog", "Pyase kuttay tak paani le jao") + f'<div style="flex:1;min-height:0;display:flex;justify-content:center;background:#fff;border-radius:4mm;padding:2mm">{maze(41, 6, 6, "💧", "🐕")}</div>' + \
        '<div class="note center">Lesson: kindness to animals is loved by Allah. Fill a water bowl for birds today! 🐦</div>'
    return ws("isl", "The Thirsty Dog", ["maze", "trace"], "Start at the water drop. Find the path through the maze to the thirsty dog.",
              "Paani ke qatray se shuru karo. Pyase kuttay tak rasta dhoondo.", body, "Story recall, kindness, pencil control")


def identity_ws():
    rows = [("My Rabb is…", [("☝️", "Allah"), ("🌞", "the sun"), ("🤖", "a robot")]), ("My book is the…", [("📺", "TV"), ("📖", "Qur'an"), ("🧸", "teddy")]),
            ("My Prophet is…", [("👑", "a king"), ("💚", "Muhammad ﷺ"), ("🦸", "a superhero")]), ("We face the…", [("🗼", "tower"), ("🏰", "castle"), ("🕋", "Ka'bah")]),
            ("Muslims greet with…", [("👋", "Bye-bye"), ("🤝", "Assalamu Alaikum"), ("🙈", "Nothing")])]
    body = part(1, "Circle the right answer", "Sahi jawab par daira lagao") + circle_rows(rows, 42, "44mm") + \
        '<div class="note center">Say it proudly: <b>“I am a Muslim! My Rabb is Allah, my Prophet is Muhammad ﷺ, my book is the Qur\'an.”</b> ☝️</div>'
    return ws("isl", "I Am a Little Muslim", ["circle", "say"], "Ammi/Abbu reads each sentence. Circle the picture that finishes it correctly.",
              "Ammi/Abbu jumla parhein. Jo tasveer sahi mukammal kare us par daira lagao.", body, "Muslim identity",
              answer="Allah · Qur'an · Muhammad ﷺ · Ka'bah · Assalamu Alaikum")


def ikhlas_ws():
    ayahs = ["قُلْ هُوَ اللَّهُ أَحَدٌ", "اللَّهُ الصَّمَدُ", "لَمْ يَلِدْ وَلَمْ يُولَدْ", "وَلَمْ يَكُن لَّهُ كُفُوًا أَحَدٌ"]
    cells = "".join(f'<div class="tile" style="gap:2mm"><div class="fred" style="color:var(--c);font-size:16px">Ayah {i}</div>{star("30mm", "#16a34a")}<div class="ar" style="font-size:25px;line-height:1.5;text-align:center">{a}</div></div>' for i, a in enumerate(ayahs, 1))
    beads = "".join(f'<circle cx="{30 + i*58}" cy="40" r="20" fill="#fff" stroke="#475569" stroke-width="3"/>' for i in range(10))
    body = part(1, "Surah Al-Ikhlas: say each ayah, then colour its star", "Har ayat parho, phir sitara rang karo") + \
        f'<div style="flex:1;display:grid;grid-template-columns:repeat(4,1fr);gap:2.5mm;direction:rtl">{cells}</div>' + \
        part(2, "Say the Kalima. Colour one bead each time you say it", "Kalima parho, har baar ek moti rang karo") + \
        '<div class="tile" style="background:var(--s)"><div class="ar" style="font-size:26px">لَا إِلَٰهَ إِلَّا اللَّهُ مُحَمَّدٌ رَسُولُ اللَّهِ</div><div style="font-size:11px;font-style:italic">La ilaha illallah, Muhammadur Rasulullah</div></div>' + \
        f'<div class="tile"><svg viewBox="0 0 590 80" width="100%"><path d="M0 40 H590" stroke="#15803d" stroke-width="3"/>{beads}</svg></div>'
    return ws("isl", "Surah Al-Ikhlas & Kalima", ["say", "colour", "count"], "Recite with Ammi/Abbu. Colour a star for each ayah you say, and a bead for each Kalima.",
              "Ammi/Abbu ke saath parho. Har ayat par ek sitara aur har Kalima par ek moti rang karo.", body, "Qur'an & Kalima memorisation",
              answer="Al-Ikhlas has 4 ayahs → 4 stars", tip="Listen to a qualified reciter first; check the text with your Mushaf.")


QAIDA = [("ا", "Alif"), ("ب", "Baa"), ("ت", "Taa"), ("ث", "Saa"), ("ج", "Jeem"), ("ح", "Haa"), ("خ", "Khaa"), ("د", "Daal"), ("ذ", "Zaal"), ("ر", "Raa"),
         ("ز", "Zaa"), ("س", "Seen"), ("ش", "Sheen"), ("ص", "Suaad"), ("ض", "Zuaad"), ("ط", "Toa"), ("ظ", "Zoa"), ("ع", "Ain"), ("غ", "Ghain"), ("ف", "Faa"),
         ("ق", "Qaaf"), ("ک", "Kaaf"), ("ل", "Laam"), ("م", "Meem"), ("ن", "Noon"), ("و", "Waao"), ("ہ", "Haa"), ("ء", "Hamza"), ("ی", "Yaa")]
HEAVY = set("خصضغطقظ")


def qaida_ws():
    cells = ""
    for ch, name in QAIDA:
        heavy = ch in HEAVY
        bg, bd = ("#bbf7d0", "#15803d") if heavy else ("#fff", "#86efac")
        cells += (f'<div style="background:{bg};border:2.5px solid {bd};border-radius:3mm;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:0 0 1mm">'
                  f'<div class="ar" style="font-size:38px;line-height:1.85;height:15mm;color:#14532d;font-weight:700;overflow:visible">{ch}</div>'
                  f'<div style="display:flex;align-items:center;gap:1.2mm;direction:ltr"><span class="fred" style="font-size:11.5px">{name}</span>'
                  f'<span style="width:4.2mm;height:4.2mm;border:2px solid #15803d;border-radius:50%;background:#fff;display:inline-block"></span></div></div>')
    cells += ('<div style="background:var(--s);border:2.5px dashed #15803d;border-radius:3mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">'
              '<span class="em" style="font-size:26px">🌟</span><div class="fred" style="font-size:11px;direction:ltr">29 letters<br>MashaAllah!</div></div>')
    families = "".join(f'<span style="background:#fff;border:2px solid #86efac;border-radius:2.5mm;padding:0 2.4mm" class="ar">{g}</span>'
                       for g in ["ب ت ث", "ج ح خ", "د ذ", "ر ز", "س ش", "ص ض", "ط ظ", "ع غ", "ف ق"])
    body = (f'<div class="tile" style="background:linear-gradient(90deg,#14532d,#15803d);border:none;flex-direction:row;justify-content:space-between;padding:1.6mm 5mm">'
            f'<div class="fred" style="color:#fff;font-size:15px">📖 Lesson 1 · Single letters<div style="font-size:11px;color:#bbf7d0;font-family:Nunito">Huroof-e-Mufradat — read from RIGHT ⬅️ to left</div></div>'
            f'<div class="ar" style="color:#fde68a;font-size:26px;line-height:1.5">نورانی قاعدہ · حروفِ مفردات</div></div>'
            + part(1, "Point, listen and say each letter. Colour its circle when you know it", "Ungli rakho, suno, parho — yaad ho to daira rang karo")
            + f'<div style="flex:1;min-height:0;display:grid;grid-template-columns:repeat(6,1fr);grid-auto-rows:1fr;gap:1.8mm;direction:rtl">{cells}</div>'
            + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:2.5mm">'
            + f'<div class="tile" style="align-items:flex-start;padding:1.6mm 3mm"><div class="fred" style="font-size:12.5px;color:var(--c)">💪 Heavy letters (dark boxes)</div><div class="ar" style="font-size:30px;line-height:1.6;align-self:center">خ ص ض غ ط ق ظ</div><div style="font-size:10.5px">Say them with a <b>full, round mouth</b>. <span class="ru">(Moti awaaz se parhein)</span></div></div>'
            + f'<div class="tile" style="align-items:flex-start;padding:1.6mm 3mm"><div class="fred" style="font-size:12.5px;color:var(--c)">👨‍👩‍👦 Letter families — same shape, different dots</div><div style="display:flex;flex-wrap:wrap;gap:1.2mm;direction:rtl;font-size:20px;line-height:1.5">{families}</div></div></div>')
    return ws("isl", "Noorani Qaida · Lesson 1", ["say", "colour"],
              "Qaida time! Point to each letter. Listen to Ammi/Abbu, then say it yourself. Colour the small circle when you know the letter.",
              "Qaida ka waqt! Har harf par ungli rakho. Ammi/Abbu se suno, phir khud parho. Jab harf yaad ho jaye to chhota daira rang karo.",
              body, "Arabic letters (Huroof-e-Mufradat) — the first step to reading the Qur'an",
              tip="2–3 new letters a day + revise the old ones. Learn correct makhraj from a qualified Qari or Qaida audio.")


def isl_sheets():
    return [allah_made_ws(), thankful_ws(), arabic_trace_ws(), qaida_ws(), magic_words_ws(), dua_cards_ws(), wudu_ws(), salah_pos_ws(), rakats_ws(),
            masjid_manners_ws(), good_deeds_ws(), ark_ws(), yunus_ws(), ant_maze_ws(), dog_maze_ws(), identity_ws(), ikhlas_ws()]
