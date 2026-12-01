from lib import *


def tiles(items, cols=4, bg="#fdf2f8", c="#be185d"):
    return f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:2mm">' + "".join(
        f'<div style="background:{bg};border-radius:3.5mm;padding:1.8mm 2.2mm"><div style="display:flex;gap:1.6mm;align-items:center"><span class="em" style="font-size:22px">{e}</span><span class="fred" style="font-size:12px;color:{c}">{t}</span></div><div style="font-size:10.3px;margin-top:.6mm">{d}</div></div>'
        for e, t, d in items) + "</div>"


# ------------------------------------------------------------------ FUN
def sensory():
    items = [("🫧", "Play-dough", "Make letters, numbers, fruits; roll, cut and count balls."), ("🏖️", "Sand / rice tray", "Write letters, hide & find small toys, scoop and pour."),
             ("💧", "Water play", "Pour, float/sink test, wash dolls' clothes, paint with water."), ("🫘", "Bean sorting", "Sort chickpeas, beans, lentils into a muffin tray."),
             ("🧊", "Ice rescue", "Freeze small toys in ice; free them with warm water & spoons."), ("🧴", "Squishy bags", "Hair gel/paint in a sealed zip bag — draw shapes with finger."),
             ("🌿", "Nature tray", "Leaves, stones, flowers — sort, count, feel, smell, describe."), ("👃", "Smell jars", "Mint, lemon, cinnamon, attar — guess the smell!")]
    return topic_page("fun", "Sensory & Hands-On Play", "Learn with all five senses — touching, pouring, squeezing and exploring build the brain.",
        ["Fine motor skills", "Describing words (soft, rough, cold)", "Curiosity & focus", "Early science", "Calm & concentration"],
        ["Put a <b>mat or old sheet</b> down — mess is part of it!", "Always <b>supervise</b> small items (choking risk).", "Name the senses: ‘You are <i>feeling</i>… <i>smelling</i>…’", "Connect to Allah: ‘Allah gave us 5 senses — Alhamdulillah!’"],
        ["Pick <b>one sensory tray a day</b> (10–20 min).", "Hide letter/number cards in rice to dig out.", "Mix colours in water bottles (rainbow bottles).", "Make home-made play-dough together (flour, salt, oil, water)."],
        tiles(items), "Draw what you felt in the mystery bag · '5 senses' matching (👀 → see) · Float or sink? tick sheet · Colour the rainbow bottles",
        ["Which sense do we use to smell?", "Was the ice hot or cold?", "What did you find in the rice?"],
        ["Uses fingers carefully (pinching)", "Uses describing words", "Stays focused 10 minutes", "Helps clean up"],
        "Five senses icons with hands-in-tray photos", icon="🫧", practice_title="🫧 Sensory activity menu (pick one a day)")


def movement_story():
    move = [("🐸", "Animal walks", "Frog jump, bear crawl, crab walk, camel walk."), ("🎵", "Freeze dance", "Nasheed/dhikr audio — move, then freeze!"),
            ("🏃", "Obstacle course", "Over pillows, under table, around chairs."), ("🎯", "Bean-bag throw", "Throw into a bucket; count hits."),
            ("🦩", "Balance", "Stand on one foot, walk a tape line."), ("⚽", "Ball skills", "Kick, catch, roll, bounce.")]
    story = [("🎲", "Story dice / cards", "Pick 3 pictures, make up a story together."), ("🧸", "Puppet show", "Sock puppets act out a Prophet's story or manners."),
             ("🔮", "What happens next?", "Pause a story; he guesses the ending."), ("🎭", "Act it out", "Be the ant, the ark animals, the whale!"),
             ("🖼️", "Picture reading", "He ‘reads’ a picture book to you."), ("📸", "My day story", "Retell his day: first, then, last.")]
    html = f'<div class="fred" style="color:#be185d;font-size:12px">🤸 Movement games (10 min each — between learning sessions)</div>{tiles(move,3)}<div class="fred" style="color:#7c3aed;font-size:12px;margin-top:1.5mm">📖 Storytelling games</div>{tiles(story,3,"#f5f3ff","#6d28d9")}'
    return topic_page("fun", "Movement Games & Storytelling", "Active bodies learn better! Plus storytelling builds language, imagination and memory.",
        ["Gross motor skills", "Balance & coordination", "Listening to rules", "Sequencing (first, then, last)", "Imagination & speaking"],
        ["Give a <b>movement break</b> after every sit-down session.", "Add learning: hop 3 times, jump to the letter M, crawl to the circle.", "In stories, ask <b>who, where, what happened</b>.", "Let him be the storyteller — you listen with full attention."],
        ["<b>Letter jump:</b> letter cards on the floor; jump to the sound you call.", "<b>Simon says</b> with good manners (‘Simon says say Salam!’).", "<b>Story basket</b> with 3 toys = a new story every night.", "<b>Bedtime story</b> where he is the hero helping someone."],
        html, "Sequence 3 story pictures (first-next-last) · Draw your favourite story part · Movement dice (cut & fold) · Colour the animal in the story",
        ["Can you hop on one foot 5 times?", "Tell me the story with 3 pictures.", "What happened first?"],
        ["Jumps with two feet & hops", "Throws and catches a ball", "Retells a story in order", "Makes up a short story"],
        "Kids doing frog jumps and a puppet stage", icon="🤸", practice_title="🎲 Game menu")


def cut_paste():
    colour_items = "".join(f'<div class="center" style="border:2px dashed #f9a8d4;border-radius:3mm;padding:1mm"><svg viewBox="0 0 100 100" width="56" height="50"><g fill="#fff" stroke="#334155" stroke-width="3">{p}</g></svg><div class="fred" style="font-size:10.5px">Colour {n}</div></div>' for p, n in [
        ('<circle cx="50" cy="55" r="34"/><path d="M50 22 q4 -14 16 -14" fill="none"/><path d="M52 18 q14 -6 20 4 q-12 6 -20 -4z"/>', "the apple red"),
        ('<path d="M50 10 L61 38 H95 L67 58 L78 92 L50 72 L22 92 L33 58 L5 38 H39z"/>', "the star yellow"),
        ('<path d="M10 90 V50 L50 18 L90 50 V90z"/><rect x="40" y="60" width="20" height="30"/>', "the house blue"),
        ('<path d="M62 8 A42 42 0 1 0 62 92 A34 34 0 1 1 62 8z"/>', "the moon green")])
    circle_rows = "".join(f'<div style="display:flex;align-items:center;gap:2.5mm;margin:.8mm 0"><span class="fred" style="font-size:11px;width:44mm">{q}</span><span class="em" style="font-size:21px;letter-spacing:5px">{o}</span></div>' for q, o in [
        ("Circle things that are <b>clean</b> ✨", "🧼🪥🗑️👕"), ("Circle the <b>fruits</b>", "🍎🚗🍌📘"), ("Circle what we use in <b>wudu</b>", "💧🍕🧴🎈"), ("Circle animals Allah made", "🐄🤖🐫🧸")])
    paste = '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:2mm">' + "".join(f'<div style="border:2px dashed #94a3b8;border-radius:3mm;height:17mm;display:flex;flex-direction:column;align-items:center;justify-content:center"><span class="em" style="font-size:18px">{e}</span><span style="font-size:9.5px">{t}</span></div>' for e, t in [("🍎", "paste fruits"), ("🥕", "paste vegetables"), ("🧺", "paste clothes")]) + '</div>'
    cut = '<svg viewBox="0 0 500 70" width="100%" height="20mm"><text x="0" y="14" font-size="12" font-family="Fredoka">✂️</text><path d="M20 15 H480" stroke="#475569" stroke-width="3" stroke-dasharray="8 6"/><path d="M20 40 L60 28 L100 52 L140 28 L180 52 L220 28 L260 52 L300 28 L340 52 L380 28 L420 52 L480 40" fill="none" stroke="#475569" stroke-width="3" stroke-dasharray="8 6"/><path d="M20 64 Q60 50 100 64 T180 64 T260 64 T340 64 T420 64 T480 64" fill="none" stroke="#475569" stroke-width="3" stroke-dasharray="8 6"/></svg>'
    html = f'<div class="g2" style="gap:4mm"><div><div class="fred" style="font-size:12px;color:#db2777">🖍️ Colour</div><div class="g2" style="gap:2mm">{colour_items}</div></div><div><div class="fred" style="font-size:12px;color:#2563eb">⭕ Circle</div>{circle_rows}<div class="fred" style="font-size:12px;color:#ea580c;margin-top:1mm">✂️ Cut on the lines</div>{cut}</div></div><div class="fred" style="font-size:12px;color:#16a34a;margin-top:1mm">🧴 Paste — cut pictures from old magazines and paste in the right box</div>{paste}'
    return topic_page("fun", "Colour · Circle · Cut · Paste", "Classic workbook skills that build hand control, focus and following instructions.",
        ["Colouring inside lines", "Circling the right answer", "Safe scissor use", "Gluing neatly", "Following 1–2 step instructions"],
        ["Use <b>child-safe scissors</b> and show ‘thumb on top’.", "Start cutting <b>straight strips</b> before curves.", "Glue sticks are easier than liquid glue.", "Don't correct colouring ‘outside the lines’ — praise effort!"],
        ["<b>Cut & paste collage</b> of things Allah made.", "<b>Magazine hunt:</b> find & cut a red thing.", "<b>Paper chain</b> for counting days to Eid/Ramadan.", "<b>Colour-by-number</b> simple pictures (1 = red, 2 = blue)."],
        html, "Colour by number · Cut and paste the missing piece · Circle the correct shadow · Paper-plate crafts (moon, sun, fish)",
        ["How do we hold scissors safely?", "Which pictures did you circle? Why?", "Show me your neat gluing."],
        ["Colours mostly inside lines", "Cuts a straight line", "Uses glue correctly", "Follows 2-step instruction"],
        "Mini worksheet blocks: apple, star, house, moon outlines", icon="✂️", practice_title="✂️ Mini worksheet")


def life_skills():
    feelings = "".join(f'<div class="center" style="background:#fff7ed;border-radius:3mm;padding:1.2mm"><div class="em" style="font-size:26px">{e}</div><div class="fred" style="font-size:11px">{t}</div><div class="ru" style="font-size:9px">{u}</div></div>' for e, t, u in [("😊", "Happy", "Khush"), ("😢", "Sad", "Udaas"), ("😠", "Angry", "Ghussa"), ("😨", "Scared", "Dar"), ("😲", "Surprised", "Hairaan"), ("😴", "Tired", "Thaka")])
    skills = [("🧼", "Cleanliness", "Wash hands (20 sec), flush, tissue, clean nails."), ("👕", "Independence", "Dress, shoes on, eat himself, pour water."),
              ("🧸", "Responsibility", "Tidy toys, put plate in sink, water a plant."), ("🥦", "Healthy habits", "Water not juice, fruits, sleep on time."),
              ("💬", "Confidence", "Say his name, greet guests, ask for help."), ("🤝", "Social manners", "Share, wait, say sorry, say please."),
              ("💡", "Creative thinking", "‘What else could this box be?’ (car, rocket)"), ("🦺", "Safety", "Hot = no touch, hold hands on road, his parents' names.")]
    calm = '<div style="background:#ecfeff;border-radius:3mm;padding:1.6mm 2.4mm;font-size:10.5px"><b class="fred">🌬️ Calm-down steps (when upset):</b> 1) Stop ✋ 2) Say <b>A‘udhu billahi minash-shaytanir-rajim</b> 3) Take 3 balloon breaths 🎈 4) Sit down / drink water 💧 5) Use words: “I feel ___ because ___.” <span class="ru">(Sunnah: when angry, sit down; make wudu.)</span></div>'
    html = f'<div class="fred" style="font-size:12px;color:#ea580c">How do you feel today? Point & say: “I feel…”</div><div style="display:grid;grid-template-columns:repeat(6,1fr);gap:2mm;margin-bottom:1.6mm">{feelings}</div>{calm}<div style="margin-top:1.6mm">{tiles(skills,4,"#f0fdf4","#15803d")}</div>'
    return topic_page("fun", "Feelings, Life Skills & Good Habits", "Non-curricular growth: emotions, confidence, independence, cleanliness, health and responsibility.",
        ["Name 6 feelings", "Calm down safely", "Self-care tasks", "Cleanliness & health", "Confidence & responsibility"],
        ["<b>Name the feeling</b> before fixing it: ‘You look angry because…’.", "Let him do it himself, even if slow — <b>independence grows by practice</b>.", "Give 1–2 small <b>daily jobs</b> (feed the bird, set spoons).", "Model it: children copy what they see."],
        ["<b>Feelings faces game:</b> make a face, he guesses.", "<b>Handwash song</b> (Alhamdulillah ×3 while scrubbing).", "<b>My job chart</b> with pictures.", "<b>Creative box:</b> empty boxes, tape, rolls — build anything!"],
        html, "Draw a face for how you feel · Healthy vs unhealthy food sort · Steps of handwashing in order · My jobs chart to colour",
        ["How do you feel right now?", "What do we do when we are angry?", "What is your job at home?"],
        ["Names feelings with words", "Washes hands properly", "Dresses with little help", "Does a daily job"],
        "Feelings faces row and self-care icons", icon="💛", practice_title="💛 Feelings & life-skills practice")


# ------------------------------------------------------------------ ISLAMIC
def who_is_allah():
    made = "".join(f'<div class="center" style="background:#f0fdf4;border-radius:3mm;padding:1mm"><div class="em" style="font-size:24px">{e}</div><div style="font-size:9.5px;font-weight:700">{t}</div></div>' for e, t in [("☀️", "Sun"), ("🌙", "Moon"), ("⭐", "Stars"), ("🌧️", "Rain"), ("🌳", "Trees"), ("🌸", "Flowers"), ("🐫", "Camel"), ("🐝", "Bee"), ("🐟", "Fish"), ("⛰️", "Mountains"), ("🌊", "Sea"), ("👦", "ME!")])
    html = f'''<div style="display:flex;gap:4mm;align-items:center">
<div class="speech" style="--c:#15803d;flex:1;font-size:13px;line-height:1.5">🌟 <b>Allah</b> is our Creator. He made <b>everything</b> — the sky, the sun, the animals, Ammi, Abbu and <b>me</b>!<br>
Allah is <b>One</b>. We cannot see Allah, but we can see everything He made. Allah <b>loves</b> us, <b>sees</b> us, <b>hears</b> us and <b>gives</b> us everything.<br>
<span class="ru">Allah ek hai. Allah ne sab kuch banaya. Allah hum se bohat pyaar karta hai.</span></div>
<div class="center"><div class="ar" style="font-size:44px;color:#15803d;line-height:1.2">اللَّه</div><div class="fred" style="font-size:12px">Allah</div></div></div>
<div class="fred" style="font-size:12px;color:#15803d;margin-top:1.6mm">Who made these? <span class="ru">Yeh sab kis ne banaya?</span> → “<b>ALLAH!</b>” Colour each one 🖍️</div>
<div style="display:grid;grid-template-columns:repeat(12,1fr);gap:1.2mm">{made}</div>
<div class="g3" style="margin-top:1.6mm;gap:2mm">{"".join(f'<div style="background:#ecfdf5;border-radius:3mm;padding:1.4mm 2mm;font-size:10.3px"><b class="fred" style="color:#15803d">{t}</b><br>{d}</div>' for t,d in [("💚 Loving Allah","We thank Allah: <b>Alhamdulillah</b>. We say <b>SubhanAllah</b> when we see beautiful things."),("👀 Allah sees me","Even when no one sees, Allah sees. So I do good things always."),("🤲 Ask Allah","When I need anything, I make dua: ‘Ya Allah, please help me.’")])}</div>'''
    return topic_page("islamic", "Who is Allah? Allah Made Everything", "Plant love of Allah in his heart in simple, warm, child-friendly words.",
        ["Allah is One (Ahad)", "Allah made everything", "Allah loves us & gives us", "We thank Allah", "We talk to Allah in dua"],
        ["Keep it <b>love-based</b>, not fear-based, at this age.", "Daily ‘<b>Who made it?</b>’ game when you see the sky, food, rain.", "Link blessings to Allah: ‘Allah gave us this mango — Alhamdulillah!’", "Answer questions simply and honestly; ‘Allah knows best’ is fine."],
        ["<b>Nature walk:</b> say SubhanAllah at each beautiful thing.", "<b>Blessings jar:</b> draw/write one blessing a day.", "<b>Dua time:</b> he makes his own small dua in his words.", "<b>Star-gazing</b> at night: ‘Allah made all these stars!’"],
        html, "Colour the things Allah made · 'Thank you Allah for…' drawing page · Cut & paste blessings collage · Allah's name tracing in Arabic (dotted)",
        ["Who made the sun and the moon?", "How many Allah? (One!)", "What do we say when we get something good?"],
        ["Says ‘Allah made it’", "Says Alhamdulillah for blessings", "Makes a small dua", "Knows Allah is One"],
        "Big green ‘Allah’ calligraphy, nature icons in a row", icon="💚", practice_title="💚 Allah is my Creator")


def prophet():
    facts = [("🕋", "Born in Makkah", "Our Prophet ﷺ was born in Makkah."), ("👨‍👩‍👦", "His family", "Father: Abdullah · Mother: Aminah · Grandfather: Abdul Muttalib."),
             ("🤝", "Al-Amin", "Everyone called him <b>Al-Amin</b> — the honest, trustworthy one."), ("😊", "Always smiling", "He smiled a lot and was gentle with children."),
             ("🐫", "Kind to animals", "He told us to be kind and gentle to animals."), ("🕌", "Masjid Nabawi", "He lived in Madinah and built his masjid there."),
             ("📖", "Last Messenger", "Allah sent him with the Qur'an to all people."), ("💚", "We love him", "We love him, follow his Sunnah and send salawat.")]
    sunnah = "".join(f'<span class="chip" style="--c:#15803d">{x}</span>' for x in ["😊 Smile", "🫱 Eat with right hand", "👟 Right shoe first", "🪥 Miswak / brush", "🤝 Salam first", "💧 Drink sitting, 3 sips", "😴 Sleep on right side", "🧹 Keep clean"])
    salawat = '<div class="center" style="background:#ecfdf5;border-radius:3mm;padding:1.2mm"><span class="ar" style="font-size:22px">صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ</span> <span class="note">— <i>Sallallahu ‘alayhi wa sallam</i>: say it whenever we hear his name ﷺ</span></div>'
    html = f'{salawat}<div style="margin:1.4mm 0">{tiles(facts,4,"#f0fdf4","#15803d")}</div><div class="fred" style="font-size:12px;color:#15803d">⭐ Easy Sunnahs I can do</div><div class="chips">{sunnah}</div>'
    return topic_page("islamic", "Our Beloved Prophet Muhammad ﷺ", "Build love and respect for Rasoolullah ﷺ and copy his beautiful habits (Sunnah).",
        ["His name & where he was born", "He was honest (Al-Amin)", "He was kind & smiling", "Saying ‘Sallallahu alayhi wa sallam’", "Simple Sunnahs"],
        ["Tell <b>one short seerah story</b> each week, using pictures.", "Praise Sunnah actions: ‘You ate with your right hand like our Prophet ﷺ!’", "Share that his son has the same name — <b>Muhammad</b> — a blessed name!", "Use stories, not lectures."],
        ["<b>Sunnah of the week</b> chart with stickers.", "<b>Colour</b> the green dome of Masjid Nabawi.", "<b>Map play:</b> find Makkah & Madinah on a globe/map.", "<b>Name pride:</b> ‘My name is Muhammad, like our Prophet ﷺ!’"],
        html, "Colour Masjid Nabawi's green dome · Match the Sunnah to the picture · Trace ‘Muhammad ﷺ’ · Sunnah sticker chart",
        ["What was our Prophet's name? ﷺ", "Where was he born?", "Show me one Sunnah you can do."],
        ["Says the Prophet's name with ﷺ", "Knows he was born in Makkah", "Does 3 Sunnahs daily", "Knows ‘Al-Amin’ = honest"],
        "Green dome, palm trees, smiling children doing sunnah actions", icon="🕌", practice_title="💚 Getting to know our Prophet ﷺ")


MAGIC = [("بِسْمِ اللَّهِ", "Bismillah", "In the name of Allah", "Before eating, starting anything", "🍽️"),
         ("الْحَمْدُ لِلَّهِ", "Alhamdulillah", "All praise to Allah", "After eating, sneezing, when happy", "😊"),
         ("السَّلَامُ عَلَيْكُمْ", "Assalamu Alaikum", "Peace be upon you", "Meeting people, entering home", "🤝"),
         ("وَعَلَيْكُمُ السَّلَامُ", "Wa Alaikum Assalam", "And peace be upon you", "Reply to Salam", "💬"),
         ("سُبْحَانَ اللَّهِ", "SubhanAllah", "Glory be to Allah", "Seeing something beautiful", "🌈"),
         ("مَا شَاءَ اللَّهُ", "MashaAllah", "As Allah willed", "Praising someone/something", "🌟"),
         ("إِنْ شَاءَ اللَّهُ", "InshaAllah", "If Allah wills", "Talking about the future", "🗓️"),
         ("جَزَاكَ اللَّهُ خَيْرًا", "JazakAllahu Khairan", "May Allah reward you", "Saying thank you", "🎁"),
         ("أَسْتَغْفِرُ اللَّهَ", "Astaghfirullah", "I ask Allah's forgiveness", "After a mistake", "🙏"),
         ("اللَّهُ أَكْبَرُ", "Allahu Akbar", "Allah is the Greatest", "Adhan, salah, amazing things", "🕌")]


def magic_words():
    html = '<div style="display:grid;grid-template-columns:1fr 1fr;gap:1.8mm">' + "".join(
        f'<div style="display:flex;gap:2mm;align-items:center;background:#f0fdf4;border-radius:3mm;padding:.8mm 2.2mm"><span class="em" style="font-size:22px">{e}</span><div style="flex:1"><div class="fred" style="font-size:12.5px">{t}</div><div style="font-size:9.8px">{m} · <span class="ru">{w}</span></div></div><span class="ar" style="font-size:19px;color:#15803d">{a}</span><span class="box"></span></div>'
        for a, t, m, w, e in MAGIC) + '</div>'
    return topic_page("islamic", "Islamic Magic Words", "Make beautiful Islamic phrases part of his everyday speech.",
        ["Bismillah", "Alhamdulillah", "Assalamu Alaikum & reply", "SubhanAllah, MashaAllah, InshaAllah", "JazakAllah, Astaghfirullah, Allahu Akbar"],
        ["Teach <b>one or two words per week</b> — use them yourself all day.", "Say the word <b>at the right moment</b> (before food → Bismillah).", "Give a sticker when he uses it <b>without reminding</b>.", "Correct gently by modelling, not scolding."],
        ["<b>Word wand:</b> point a ‘magic wand’ — he says the right word for the picture.", "<b>Salam game:</b> greet every family member with Salam & handshake.", "<b>What do we say when…?</b> quiz cards.", "<b>Sneeze game:</b> pretend sneeze → Alhamdulillah / Yarhamukallah."],
        html, "Match the phrase to the picture (🍽️ → Bismillah) · Tick when used today · Colour the speech bubble · Cut-out phrase cards for the fridge",
        ["What do we say before eating?", "What do we say when we see a rainbow?", "How do we reply to Salam?"],
        ["Says Bismillah by himself", "Says Alhamdulillah after food", "Greets with Salam", "Uses 5+ phrases correctly"],
        "Speech bubbles with Arabic phrases and matching moment icons", icon="✨", practice_title="✨ Say it, mean it, tick it")


DUAS = [("🍽️", "Before eating", "بِسْمِ اللَّهِ", "Bismillah", "In the name of Allah. (Forgot? <i>Bismillahi awwalahu wa akhirahu</i>)"),
        ("😋", "After eating", "الْحَمْدُ لِلَّهِ الَّذِي أَطْعَمَنَا وَسَقَانَا وَجَعَلَنَا مُسْلِمِينَ", "Alhamdu lillahil-ladhi at‘amana wa saqana wa ja‘alana muslimin", "Praise to Allah who fed us, gave us drink and made us Muslims."),
        ("🚪", "Entering the toilet", "بِسْمِ اللَّهِ، اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْخُبُثِ وَالْخَبَائِثِ", "Bismillah, Allahumma inni a‘udhu bika minal-khubuthi wal-khaba’ith", "O Allah, I seek Your protection from all bad and evil."),
        ("🚿", "Leaving the toilet", "غُفْرَانَكَ", "Ghufranak", "(O Allah) I ask Your forgiveness."),
        ("🏠", "Leaving home", "بِسْمِ اللَّهِ تَوَكَّلْتُ عَلَى اللَّهِ وَلَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِاللَّهِ", "Bismillahi tawakkaltu ‘alallah, wa la hawla wa la quwwata illa billah", "In Allah's name, I trust Allah; there is no power except with Allah."),
        ("👨‍👩‍👦", "For my parents", "رَبِّ ارْحَمْهُمَا كَمَا رَبَّيَانِي صَغِيرًا", "Rabbir-hamhuma kama rabbayani saghira", "My Lord, have mercy on them as they raised me when I was small. (17:24)"),
        ("📚", "For knowledge", "رَبِّ زِدْنِي عِلْمًا", "Rabbi zidni ‘ilma", "My Lord, increase me in knowledge. (20:114)"),
        ("🤧", "After sneezing", "الْحَمْدُ لِلَّهِ ← يَرْحَمُكَ اللَّهُ", "Alhamdulillah → reply: Yarhamukallah", "Praise Allah → ‘May Allah have mercy on you.’")]


def duas():
    html = '<div style="display:flex;flex-direction:column;gap:1mm">' + "".join(
        f'<div style="display:grid;grid-template-columns:9mm 30mm 1fr 6mm;gap:2mm;align-items:center;background:{"#f0fdf4" if i%2==0 else "#fff"};border:1.5px solid #bbf7d0;border-radius:3mm;padding:.2mm 2mm"><span class="em" style="font-size:20px">{e}</span><span class="fred" style="font-size:11.5px;color:#15803d">{t}</span><div><div class="ar" style="font-size:16.5px;line-height:1.35;text-align:right">{a}</div><div style="font-size:9.4px;line-height:1.25"><i>{tr}</i> — {m}</div></div><span class="box"></span></div>'
        for i, (e, t, a, tr, m) in enumerate(DUAS)) + '</div>'
    return topic_page("islamic", "My Daily Duas", "Learn short, authentic duas for everyday moments — by listening and repeating.",
        ["Before & after eating", "Toilet duas", "Leaving home", "Dua for parents", "Dua for knowledge"],
        ["<b>One dua per 1–2 weeks.</b> Say it aloud every time the moment comes.", "Break long duas into <b>small parts</b>; he repeats after you.", "Put dua picture cards at the place (dining table, toilet door).", "Verify pronunciation with a <b>qualified teacher/reciter</b>."],
        ["<b>Dua cards</b> on the fridge/doors.", "<b>Echo game:</b> you say a part, he echoes like a mountain.", "<b>Dua puppets:</b> a puppet ‘forgets’ — he reminds it!", "<b>Dua train:</b> each memorised dua = one train carriage on the wall."],
        html, "Match dua to picture · Colour the dua card · Sticker each dua learned · 'When do we say it?' cut & paste",
        ["What dua do we say before sleeping?", "What do we say when leaving the toilet?", "Make dua for Ammi & Abbu."],
        ["Knows eating duas", "Knows toilet duas", "Knows dua for parents", "Says dua for knowledge"],
        "Dua cards with an icon for each daily moment", icon="🤲", practice_title="🤲 Duas for my day (tick when memorised)")


def kalima_surahs():
    sur = [("Al-Fatiha (1)", "بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ ۝ الْحَمْدُ لِلَّهِ رَبِّ الْعَالَمِينَ ۝ الرَّحْمَٰنِ الرَّحِيمِ ۝ مَالِكِ يَوْمِ الدِّينِ ۝ إِيَّاكَ نَعْبُدُ وَإِيَّاكَ نَسْتَعِينُ ۝ اهْدِنَا الصِّرَاطَ الْمُسْتَقِيمَ ۝ صِرَاطَ الَّذِينَ أَنْعَمْتَ عَلَيْهِمْ غَيْرِ الْمَغْضُوبِ عَلَيْهِمْ وَلَا الضَّالِّينَ", "The Opening — we read it in every salah."),
           ("Al-Ikhlas (112)", "قُلْ هُوَ اللَّهُ أَحَدٌ ۝ اللَّهُ الصَّمَدُ ۝ لَمْ يَلِدْ وَلَمْ يُولَدْ ۝ وَلَمْ يَكُن لَّهُ كُفُوًا أَحَدٌ", "Say: Allah is One… — about Allah."),
           ("Al-Kawthar (108)", "إِنَّا أَعْطَيْنَاكَ الْكَوْثَرَ ۝ فَصَلِّ لِرَبِّكَ وَانْحَرْ ۝ إِنَّ شَانِئَكَ هُوَ الْأَبْتَرُ", "The shortest surah — a great first one!")]
    s = "".join(f'<div style="background:#f0fdf4;border-radius:3mm;padding:1mm 3mm;margin-top:1.4mm"><div style="display:flex;justify-content:space-between"><span class="fred" style="font-size:12px;color:#15803d">📖 {n}</span><span class="note">{d} <span class="box"></span></span></div><div class="ar" style="font-size:18px;text-align:center;line-height:1.75">{a}</div></div>' for n, a, d in sur)
    html = f'''<div style="background:linear-gradient(90deg,#14532d,#15803d);color:#fff;border-radius:4mm;padding:1.6mm 4mm;text-align:center">
<div class="fred" style="font-size:11px;color:#bbf7d0">☝️ KALIMA TAYYIBAH — The First Kalima</div>
<div class="ar" style="font-size:26px;line-height:1.5">لَا إِلَٰهَ إِلَّا اللَّهُ مُحَمَّدٌ رَسُولُ اللَّهِ</div>
<div style="font-size:10.5px"><i>La ilaha illallah, Muhammadur Rasulullah</i> — There is no god but Allah; Muhammad ﷺ is the Messenger of Allah. <span style="color:#bbf7d0">(Allah ke siwa koi mabood nahi, Muhammad ﷺ Allah ke Rasool hain.)</span></div></div>
{s}
<div class="note" style="margin-top:1.2mm">🎧 <b>Also listen daily:</b> Al-Falaq (113), An-Nas (114), An-Nasr (110), Al-‘Asr (103), Ayat-ul-Kursi (2:255) at bedtime. Learn from a <b>qualified reciter</b> — check the text with your Mushaf.</div>'''
    return topic_page("islamic", "Kalima & Short Surahs", "Gentle exposure to the Kalima and short surahs through daily listening and repeating.",
        ["Kalima Tayyibah", "Surah Al-Fatiha", "Surah Al-Ikhlas", "Surah Al-Kawthar", "Listening to Qur'an with love"],
        ["<b>Listen first</b>: play one surah daily (car, breakfast, bedtime) for 1–2 weeks before memorising.", "Teach <b>one ayah at a time</b>; repeat 5 times, 3 times a day.", "Recite it together in your salah so he hears it in context.", "Never force; make the Qur'an a <b>happy</b> time with hugs and praise."],
        ["<b>Qur'an corner</b> with a cushion, rehal & small Qur'an.", "<b>Ayah steps:</b> climb one stair per ayah he says.", "<b>Finger counting</b> the ayahs of Al-Ikhlas (4!).", "<b>Surah star:</b> a big badge for every surah memorised."],
        html, "Colour the Qur'an stand (rehal) · Count the ayahs · Sticker path: one sticker per ayah learned · Trace ‘Allah’ & ‘Muhammad ﷺ’",
        ["Say the Kalima with me.", "How many ayahs in Al-Ikhlas?", "Which surah do we read in every salah?"],
        ["Says the Kalima", "Recites Al-Kawthar", "Recites Al-Ikhlas", "Recites Al-Fatiha (with help)"],
        "Kalima banner in green; open Qur'an on a rehal", icon="📖", practice_title="📖 Kalima & surahs (tick when he can say it)")


def salah_masjid():
    wudu = [("🤲", "Intention & Bismillah"), ("👐", "Wash hands ×3"), ("👄", "Rinse mouth ×3"), ("👃", "Clean nose ×3"), ("😊", "Wash face ×3"), ("💪", "Arms to elbows ×3"), ("💆", "Wipe head"), ("👂", "Wipe ears"), ("🦶", "Wash feet ×3")]
    wu = '<div style="display:grid;grid-template-columns:repeat(9,1fr);gap:1.2mm">' + "".join(f'<div class="center" style="background:#ecfeff;border-radius:3mm;padding:1mm .5mm"><div class="fred" style="font-size:9px;color:#0e7490">{i}</div><div class="em" style="font-size:20px">{e}</div><div style="font-size:9px;font-weight:700;line-height:1.15">{t}</div></div>' for i, (e, t) in enumerate(wudu, 1)) + '</div>'
    poses = '<div style="display:flex;justify-content:space-around;align-items:flex-end">' + "".join(f'<div class="center">{stick(p, w=58)}<div class="fred" style="font-size:11px">{n}</div><div class="ru" style="font-size:9px">{u}</div></div>' for p, n, u in [("qiyam", "Standing (Qiyam)", "Allahu Akbar"), ("ruku", "Bowing (Ruku)", "Subhana Rabbiyal ‘Azim"), ("sajdah", "Sujood", "Subhana Rabbiyal A‘la"), ("jalsa", "Sitting", "then Salam ← →")]) + '</div>'
    prayers = "".join(f'<div class="center" style="background:#f0fdf4;border-radius:3mm;padding:1mm"><div class="em" style="font-size:18px">{e}</div><div class="fred" style="font-size:11px">{n}</div></div>' for e, n in [("🌄", "Fajr"), ("☀️", "Zuhr"), ("🌤️", "Asr"), ("🌇", "Maghrib"), ("🌙", "Isha")])
    masjid = f'<div style="display:flex;gap:2mm;align-items:center"><div>{svg_masjid(95)}</div><div style="font-size:10.2px"><b class="fred" style="color:#15803d">Masjid manners:</b> right foot in + dua · shoes in rack · quiet ‘masjid voice’ · no running · sit nicely · left foot out.</div></div>'
    html = f'<div class="fred" style="font-size:12px;color:#0e7490">💧 Wudu steps</div>{wu}<div class="g2" style="margin-top:1.4mm;gap:3mm"><div><div class="fred" style="font-size:12px;color:#15803d">🧎 Salah positions</div>{poses}</div><div><div class="fred" style="font-size:12px;color:#15803d">🕐 5 daily prayers</div><div style="display:grid;grid-template-columns:repeat(5,1fr);gap:1mm">{prayers}</div>{masjid}</div></div>'
    return topic_page("islamic", "Wudu, Salah & Masjid Awareness", "Make him familiar and comfortable with wudu, salah and the masjid — by watching and joining, not by pressure.",
        ["Wudu steps (in order)", "5 prayers' names", "Salah positions", "Adhan = time to pray", "Masjid manners"],
        ["At 4, salah is <b>awareness & imitation</b> — let him stand beside you on his own mat.", "Teach wudu as a <b>fun routine</b>; practise with a little water.", "When the adhan comes: <b>stop, listen, smile</b> — ‘Allah is calling us!’", "Take him to the masjid at quiet times first."],
        ["<b>Wudu song</b> with actions.", "<b>My own prayer mat & topi</b> — let him choose it.", "<b>Salah statues:</b> call a position, he does it calmly.", "<b>Masjid visit</b> + count the domes/minarets."],
        html, "Number the wudu pictures in order · Colour the masjid · Match prayer name to sun/moon picture · Paper prayer-mat design",
        ["What do we wash first in wudu?", "Name the 5 prayers.", "How do we behave in the masjid?"],
        ["Shows wudu steps", "Names 5 prayers", "Copies salah positions", "Knows masjid manners"],
        "Wudu icon strip, simple salah-position figures, masjid drawing", icon="💧", practice_title="💧 Wudu, salah & masjid")


def manners():
    tree = "".join(f'<div style="background:#fff;border:2px solid #86efac;border-radius:99px;padding:.8mm 2.6mm;font-size:10.5px;font-weight:700;display:flex;gap:1mm;align-items:center"><span class="em">🍏</span>{x}<span class="box" style="width:4mm;height:4mm;margin-left:auto"></span></div>' for x in ["Obeyed Ammi & Abbu", "Shared my toys", "Said sorry", "Helped at home", "Spoke the truth", "Was gentle with animals", "Smiled at someone", "Gave sadaqah", "Said kind words", "Didn't waste food"])
    html = f'''<div class="g2" style="grid-template-columns:1.1fr 1fr;gap:3mm"><div style="background:linear-gradient(#ecfdf5,#d1fae5);border-radius:4mm;padding:2mm;position:relative"><div class="fred center" style="color:#15803d;font-size:13px">🌳 My Good Deeds Tree</div><div style="display:grid;grid-template-columns:1fr 1fr;gap:1.2mm;margin-top:1mm">{tree}</div><div class="center em" style="font-size:22px;margin-top:1mm">🌳🌳🌳</div></div>
<div style="display:flex;flex-direction:column;gap:1.4mm">
{"".join(f'<div style="background:#f0fdf4;border-left:4px solid #15803d;border-radius:2mm;padding:1mm 2.4mm;font-size:10.2px"><b>{h}</b><br><span class="note">{s}</span></div>' for h,s in [("“The best of you are those with the best manners.”","Bukhari"),("“Smiling at your brother is charity (sadaqah).”","Tirmidhi"),("“Allah is kind and loves kindness.”","Muslim"),("“Cleanliness is half of faith.”","Muslim")])}
<div style="display:grid;grid-template-columns:1fr 1fr;gap:1.2mm;font-size:10px"><div style="background:#dcfce7;border-radius:2mm;padding:1mm 2mm"><b>✅ Halal / good</b><br>truth, sharing, clean, kind, halal food</div><div style="background:#fee2e2;border-radius:2mm;padding:1mm 2mm"><b>❌ Not good</b><br>lying, hitting, grabbing, wasting, bad words</div></div></div></div>'''
    return topic_page("islamic", "Good Manners, Kindness & Good Deeds", "Build Islamic character (akhlaq): respect for parents, honesty, sharing, kindness and cleanliness.",
        ["Respect & obey parents", "Sharing & kindness", "Truthfulness", "Halal vs not-good behaviour", "Cleanliness in Islam"],
        ["<b>Catch him being good</b> and name it: ‘You shared — Allah loves that!’", "Use ‘<b>Allah loves…</b>’ more than ‘Allah will be angry…’.", "Say sorry to him when you make a mistake — he learns by seeing.", "Keep simple rules: <b>kind hands, kind words, clean hands</b>."],
        ["<b>Good deeds tree:</b> add a paper apple for each good deed.", "<b>Sadaqah box:</b> he puts a coin in every Friday.", "<b>Role-play:</b> guests come — Salam, offer water, share toys.", "<b>Clean-up champion</b> race with a timer song."],
        html, "Sort pictures: good deed / not good · Colour the kind-hands poster · Draw how you helped today · Cut & paste apples on the tree",
        ["What do we do when Ammi calls us?", "Is lying good or not good?", "Tell me one good deed you did today."],
        ["Obeys first time (mostly)", "Shares with others", "Says sorry & thank you", "Keeps hands & things clean"],
        "Good-deeds tree with apple tick boxes; hadith cards", icon="🌳", practice_title="🌳 Good deeds & beautiful manners")


def stories():
    st = [("🚢", "Prophet Nuh عليه السلام & the Ark", "Nuh built a big ship as Allah told him. The animals came in pairs. The believers were saved from the flood.", "Obey Allah, be patient."),
          ("🐋", "Prophet Yunus عليه السلام & the Whale", "A big fish swallowed Yunus. In the dark he made dua: <i>La ilaha illa anta subhanaka inni kuntu minaz-zalimin</i>. Allah saved him.", "Always make dua; say sorry to Allah."),
          ("🐜", "Prophet Sulaiman عليه السلام & the Ant", "An ant told the other ants to hide so the army wouldn't step on them. Sulaiman smiled and thanked Allah. (Surah An-Naml)", "Care for small creatures; be thankful."),
          ("🐕", "The Thirsty Dog", "A man saw a thirsty dog, filled his shoe with water from a well and gave it a drink. Allah forgave him. (Bukhari)", "Kindness to animals is loved by Allah."),
          ("🤝", "Al-Amin — The Honest One", "Before he was a Prophet, people trusted Muhammad ﷺ to keep their things safe, because he never lied.", "Always tell the truth."),
          ("🔥", "Prophet Ibrahim عليه السلام", "Ibrahim loved Allah more than anything. When thrown into the fire, Allah made it cool and safe.", "Trust Allah; Allah protects.")]
    html = '<div style="display:grid;grid-template-columns:1fr 1fr;gap:2mm">' + "".join(
        f'<div style="background:#f0fdf4;border-radius:3.5mm;padding:1.6mm 2.6mm;display:flex;gap:2mm"><span class="em" style="font-size:30px">{e}</span><div><div class="fred" style="font-size:12px;color:#15803d">{t}</div><div style="font-size:10.2px">{s}</div><div style="font-size:10px;margin-top:.6mm"><span class="pill" style="--c:#15803d">Lesson</span> {l}</div></div></div>'
        for e, t, s, l in st) + '</div>'
    return topic_page("islamic", "Islamic Stories for Little Hearts", "Teach faith and values through short Qur'an & Prophet stories — told with voices, toys and pictures.",
        ["Stories of Prophets (Nuh, Yunus, Sulaiman, Ibrahim)", "Our Prophet ﷺ was honest", "Kindness to animals", "Dua & trust in Allah", "One lesson per story"],
        ["One story a week; <b>retell it daily</b> in different ways.", "Use <b>toys and actions</b>: a bowl becomes the ark!", "Ask: ‘<b>What did we learn?</b>’ — keep the lesson to one line.", "Add ‘<b>عليه السلام</b> (alayhis-salam)’ after Prophets' names."],
        ["<b>Ark play:</b> line up toy animals in pairs.", "<b>Whale tent:</b> under a blanket, say Yunus's dua.", "<b>Ant walk:</b> watch ants outside — never step on them!", "<b>Story drawing:</b> he draws, you write his words."],
        html, "Sequence 3 story pictures · Colour the ark & animals · Count the animal pairs · Draw the lesson you learned",
        ["Who built the big ship?", "What dua did Prophet Yunus say?", "What did the ant say to the others?"],
        ["Listens to a whole story", "Retells the main part", "Says the lesson", "Names 3 Prophets"],
        "Story cards with ark, whale, ant, well and fire icons", icon="📚", practice_title="📚 Story time cards (one a week)")


def identity():
    html = f'''<div style="display:flex;gap:4mm;align-items:center"><div style="flex:1">
<div class="speech" style="--c:#15803d;font-size:14px;line-height:1.5">“My name is <b>{CHILD}</b>.<br>I am a <b>Muslim</b>. ☝️ My Rabb is <b>Allah</b>.<br>My Prophet is <b>Muhammad ﷺ</b>. My book is the <b>Qur'an</b>.<br>My religion is <b>Islam</b>. My qiblah is the <b>Ka'bah</b>. 🕋”</div></div>
<div class="center">{svg_masjid(120)}</div></div>
<div class="g3" style="gap:2mm;margin-top:2mm">{"".join(f'<div class="center" style="background:#f0fdf4;border-radius:3mm;padding:1.6mm"><div class="em" style="font-size:26px">{e}</div><div class="fred" style="font-size:12px">{t}</div><div style="font-size:10px">{d}</div></div>' for e,t,d in [("☝️","Iman","I believe in Allah, angels, books, prophets, the Last Day."),("🕌","5 Pillars","Shahadah · Salah · Fasting · Zakat · Hajj"),("🌙","Special days","Ramadan, Eid-ul-Fitr, Eid-ul-Adha, Jumu'ah"),("👕","I look neat","Clean clothes, topi for salah, nice smell"),("🗣️","I speak kindly","Salam, please, JazakAllah, sorry"),("🌍","Muslim family","Muslims all over the world are our brothers & sisters")])}</div>
<div style="margin-top:2mm;background:#ecfdf5;border-radius:3mm;padding:2mm;text-align:center"><span class="fred" style="font-size:12.5px;color:#15803d">🎨 Draw yourself as a proud little Muslim:</span><div style="height:12mm;border:2px dashed #86efac;border-radius:3mm;margin-top:1mm"></div></div>'''
    return topic_page("islamic", "I Am a Little Muslim", "Give him a happy, confident Muslim identity and simple answers about his faith.",
        ["Who am I?", "My Rabb, Prophet, Book, Deen", "5 pillars (names only)", "Ramadan & Eid", "Muslims are one family"],
        ["Practise the <b>‘Who am I?’ chant</b> daily like a fun call & response.", "Celebrate Islamic days with <b>decorations & joy</b>.", "Show pictures of the Ka'bah and Muslims from many countries.", "Keep answers short, warm and positive."],
        ["<b>Call & response:</b> ‘Who is your Rabb?’ — ‘ALLAH!’", "<b>Ramadan/Eid crafts:</b> lanterns, moon garland, Eid cards.", "<b>Pillars hand:</b> 5 fingers = 5 pillars.", "<b>Ka'bah model</b> from a black box and gold tape."],
        html, "Draw yourself at the masjid · Colour the Ka'bah · Match the pillar to the picture · My Eid card",
        ["Who is your Rabb?", "What is your religion?", "How many pillars of Islam?"],
        ["Answers ‘Who am I?’ questions", "Names the Qur'an & Ka'bah", "Counts 5 pillars", "Shows Muslim pride & manners"],
        "Proud child with topi in front of a masjid; Ka'bah icon", icon="☝️", practice_title="☝️ My Muslim identity")
