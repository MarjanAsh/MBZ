"""Talk, Ask & Help Book: basic Q&A for a 4-year-old, a home-school confidence story, his likely questions, and daily helper activities."""
from ws_lib import *
from lib import svg_masjid, robot_svg, badge

TSEC = {
    "start": ("Talk, Ask & Help", "#b45309", "#fef3c7", "⭐"),
    "qa":    ("Questions I Can Answer", "#0d9488", "#ccfbf1", "❓"),
    "story": ("My Home School Story", "#7c3aed", "#ede9fe", "📖"),
    "ask":   ("When Muhammad Asks…", "#2563eb", "#dbeafe", "🤔"),
    "help":  ("Little Helper & Daily Activities", "#ea580c", "#ffedd5", "🧹"),
}


def tpage(sec, title, sub, body, icon=None):
    label, c, s, ic = TSEC[sec]
    return {"sec": sec, "html": f'''<section class="page ws" style="--c:{c};--s:{s}">
<div class="wsh"><div class="ic em">{icon or ic}</div><div><div class="tag">{label}</div><h2>{title}</h2><div style="font-size:11.5px;color:#374151">{sub}</div></div>
<div class="namebox"><div><b>Name:</b> {CHILD}</div><div style="margin-top:1.4mm"><b>Date:</b> _______________</div></div></div>
{body}<div class="ft"><span class="il">⭐ Talk, Ask & Help Book for {CHILD}</span><span class="pn">{{PN}}</span></div></section>'''}


def mini_reward(text="MashaAllah! Great answering!"):
    return f'''<div class="rw" style="padding:1.4mm 4mm"><div class="fred" style="font-size:14px;color:#b45309">🌟 I did it!</div>
<div class="center"><div style="display:flex;gap:1mm">{star("9mm") * 3}</div><div class="rwl">Colour my stars</div></div><div class="stk" style="width:14mm;height:14mm">Sticker</div>
<div style="flex:1;text-align:center"><div class="fred" style="font-size:13.5px;color:#15803d">{text}</div><div class="rwl" style="margin-top:1mm">Parent ✔ ____________________</div></div></div>'''


# ================================================================ A. BASIC QUESTIONS
QA = [
    ("All About Me", "🧒", "Every child should know these — they also keep him safe if he is ever lost.", [
        ("👋", "What is your name?", "Aap ka naam kya hai?", f"My name is <b>{CHILD}</b>."),
        ("🎂", "How old are you?", "Aap kitne saal ke ho?", "I am <b>4 years</b> old. (show 4 fingers ✋)"),
        ("👨", "What is your Abbu's name?", "Abbu ka naam?", "My Abbu's name is <b>Zarkhaiz</b>."),
        ("👩", "What is your Ammi's name?", "Ammi ka naam?", f"My Ammi's name is {write_line('34mm')}."),
        ("🏙️", "Where do you live?", "Aap kahan rehte ho?", f"I live in {write_line('30mm')} (city), <b>Pakistan</b> 🇵🇰."),
        ("📞", "What is Abbu's / Ammi's phone number?", "Abbu ka phone number?", f"{write_line('52mm')} (practise as a song!)"),
        ("📅", "When is your birthday?", "Saalgirah kab hai?", f"My birthday is on {write_line('34mm')}."),
        ("👦", "Are you a boy or a girl?", "Larka ho ya larki?", "I am a <b>boy</b>."),
        ("👨‍👩‍👦", "Who is in your family?", "Ghar mein kaun kaun hai?", "Ammi, Abbu, me … (and brothers, sisters, Dada, Dadi …)"),
        ("❤️", "What is your favourite colour / food / toy?", "Pasandeeda rang / khana / khilona?", "His own answer — praise him for speaking in a full sentence!"),
    ]),
    ("My Body & Health", "💪", "", [
        ("✋", "How many fingers do you have?", "Kitni ungliyan hain?", "<b>10</b> fingers (5 on each hand)."),
        ("👀", "What do we see with?", "Hum kis se dekhte hain?", "With our <b>eyes</b>."),
        ("👂", "What do we hear with?", "Kis se sunte hain?", "With our <b>ears</b>."),
        ("👃", "What do we smell with?", "Kis se soonghte hain?", "With our <b>nose</b>."),
        ("👅", "What do we taste with?", "Kis se chakhte hain?", "With our <b>tongue</b>."),
        ("🧼", "When do we wash our hands?", "Haath kab dhote hain?", "Before eating, after the toilet, after playing, after sneezing."),
        ("🪥", "How many times do we brush our teeth?", "Din mein kitni baar brush?", "<b>2 times</b> — morning and night."),
        ("🥦", "What food makes us strong?", "Kaunsa khana taqat deta hai?", "Fruit, vegetables, milk, eggs, daal, roti — and water!"),
        ("😴", "When do we sleep?", "Kab sote hain?", "At night. Sleep helps us grow."),
        ("🤒", "What do you do when you feel sick or hurt?", "Bemaar hon to kya karte hain?", "Tell Ammi or Abbu straight away."),
    ]),
    ("My World", "🌍", "", [
        ("🌤️", "What colour is the sky? the grass? the sun?", "Aasmaan, ghaas, suraj ka rang?", "Sky <b>blue</b>, grass <b>green</b>, sun <b>yellow</b>."),
        ("🐄", "What does a cow say? What does it give us?", "Gaaye kya bolti hai, kya deti hai?", "<b>Moo!</b> It gives us <b>milk</b>."),
        ("🐔", "What does a hen give us?", "Murghi kya deti hai?", "<b>Eggs</b>."),
        ("🐝", "What does a bee make?", "Shehad ki makhi kya banati hai?", "<b>Honey</b> (shehad)."),
        ("🐘", "Which animal is very big? Which is very small?", "Bara janwar? Chhota janwar?", "Elephant is big 🐘, ant is small 🐜."),
        ("📅", "How many days are in a week? Name them.", "Hafte ke din?", "<b>7</b> — Monday, Tuesday, Wednesday, Thursday, Friday (Jumu'ah), Saturday, Sunday."),
        ("☀️", "When is it day? When is it night?", "Din aur raat?", "Day: the sun is up. Night: the moon and stars come out."),
        ("🌧️", "What do we use when it rains?", "Barish mein kya lete hain?", "An <b>umbrella</b> ☂️."),
        ("👨‍⚕️", "Who helps us when we are sick?", "Bemaar hon to kaun madad karta hai?", "The <b>doctor</b>."),
        ("🇵🇰", "What is the name of our country? Colour of our flag?", "Hamara mulk aur jhanda?", "<b>Pakistan</b> — green and white, with a crescent and star."),
    ]),
    ("Numbers, Shapes & Thinking", "🔢", "", [
        ("🔢", "Can you count to 10? (then to 20)", "10 tak gino", "1, 2, 3 … 10 (… 20)."),
        ("5️⃣", "What comes after 5? Before 3?", "5 ke baad? 3 se pehle?", "After 5 is <b>6</b>. Before 3 is <b>2</b>."),
        ("⚖️", "Which is more — 3 apples or 5 apples?", "Zyada kaunsa?", "<b>5</b> apples."),
        ("🚗", "How many wheels does a car have? A bicycle?", "Gaari aur cycle ke pahiye?", "Car <b>4</b>, bicycle <b>2</b>."),
        ("🐱", "How many legs does a cat have? A bird?", "Billi aur parinde ki tangein?", "Cat <b>4</b>, bird <b>2</b>."),
        ("⚪", "What shape is a roti? a door? a pizza slice?", "Roti, darwaza, pizza ki shakal?", "Roti <b>circle</b>, door <b>rectangle</b>, pizza slice <b>triangle</b>."),
        ("🎨", "Name 5 colours.", "5 rang batao", "Red, blue, yellow, green, orange … (purple, pink, black, white, brown)."),
        ("🔤", "What letter does your name start with?", "Naam kis harf se shuru?", "<b>M</b> for Muhammad — and <b>م</b> (Meem) in Urdu."),
        ("🧩", "What comes next: red, blue, red, blue, …?", "Agla kya?", "<b>Red</b>!"),
        ("🔺", "How many sides does a triangle have?", "Tikon ke kitne kinare?", "<b>3</b> sides."),
    ]),
    ("My Deen — Islam", "🕌", "Say the answers together like a happy chant: “Who is your Rabb?” — “ALLAH!”", [
        ("☝️", "Who made you? Who is your Rabb?", "Aap ko kis ne banaya?", "<b>Allah</b> made me. My Rabb is Allah."),
        ("💚", "Who is our Prophet?", "Hamare Nabi kaun hain?", "<b>Muhammad ﷺ</b>."),
        ("📖", "What is our holy book?", "Hamari kitaab?", "The <b>Qur'an</b>."),
        ("🌙", "What is our religion?", "Hamara deen?", "<b>Islam</b> — I am a Muslim."),
        ("🕐", "How many times do we pray? Name the prayers.", "Kitni namazein?", "<b>5</b>: Fajr, Zuhr, Asr, Maghrib, Isha."),
        ("🍽️", "What do we say before and after eating?", "Khane se pehle aur baad?", "Before: <b>Bismillah</b>. After: <b>Alhamdulillah</b>."),
        ("🤝", "What do we say when we meet someone?", "Milte waqt?", "<b>Assalamu Alaikum</b> — reply: Wa Alaikum Assalam."),
        ("🕋", "Where is the Ka'bah? Which way do we pray?", "Kaaba kahan hai?", "In <b>Makkah</b>. We face the Ka'bah (qiblah) when we pray."),
        ("📿", "Say the Kalima.", "Kalima sunao", "<b>La ilaha illallah, Muhammadur Rasulullah</b>."),
        ("🌙", "In which month do we fast? What are our Eids?", "Rozay kis maheene? Eidain?", "<b>Ramadan</b>. Eid-ul-Fitr and Eid-ul-Adha."),
        ("🏠", "Where do Muslims pray together?", "Mil kar kahan namaz?", "In the <b>masjid</b>."),
        ("🌟", "What does Allah love?", "Allah ko kya pasand hai?", "Good deeds: telling the truth, sharing, being kind, helping, praying."),
    ]),
    ("Safety & Good Manners", "🛡️", "Practise the safety answers often in role-play — calmly, without scaring him.", [
        ("😟", "What do you do if you get lost?", "Gum ho jao to?", "Stay where I am. Ask a <b>police officer</b> or a <b>shop uncle / a mother with children</b> for help. Say my name and Abbu's phone number."),
        ("🍬", "A stranger offers you sweets or a ride. What do you say?", "Ajnabi tofee de to?", "<b>“No, thank you!”</b> I walk away and tell Ammi or Abbu."),
        ("🙅", "Who can touch your private parts?", "Jism ki hifazat", "<b>No one</b> (except Ammi/Abbu or a doctor to keep me clean and healthy). If anyone tries, I say <b>NO</b>, go away and <b>tell Ammi</b>. It is never my fault."),
        ("🔥", "Can we touch the stove, iron or plug socket?", "Chulha, istri, socket?", "<b>No!</b> They can burn or hurt us."),
        ("🚸", "How do we cross the road?", "Sarak kaise paar karein?", "Hold a grown-up's hand, stop, look left and right, then walk."),
        ("📞", "Emergency numbers in Pakistan?", "Emergency number", "Police <b>15</b> · Rescue <b>1122</b> (and Abbu/Ammi's number)."),
        ("🙏", "What do you say when you want something?", "Kuch chahiye to?", "<b>“Please”</b> (“Meharbani se”)."),
        ("🎁", "What do you say when someone helps you?", "Koi madad kare to?", "<b>“Thank you / JazakAllahu khairan.”</b>"),
        ("😔", "What do you say when you make a mistake?", "Ghalti ho jaye to?", "<b>“Sorry”</b> — and we try to fix it."),
        ("🤧", "What do you say when you sneeze? When someone else sneezes?", "Cheenk aaye to?", "I say <b>Alhamdulillah</b>. To others: <b>Yarhamukallah</b>."),
    ]),
    ("Feelings & Smart Machines (AI)", "🤖", "", [
        ("😊", "How do you feel when you get a hug?", "Gale milne par kaisa lagta hai?", "Happy, loved 😊."),
        ("😠", "What do you do when you feel angry?", "Ghussa aaye to?", "Stop ✋, say <b>A'udhu billah</b>, take 3 big breaths, sit down, and tell Ammi with words."),
        ("😢", "What can you do when a friend is sad?", "Dost udaas ho to?", "Ask “Are you okay?”, share, give a hug, make dua for him."),
        ("🤖", "What is a robot / AI?", "Robot / AI kya hai?", "A <b>smart machine</b> made by people. It learned from lots of examples."),
        ("🧑‍🔧", "Who makes robots and computers?", "Robot kaun banata hai?", "<b>People</b> make machines. <b>Allah</b> made people!"),
        ("🫀", "Can a robot feel happy or pray?", "Kya robot khush ho sakta hai?", "<b>No.</b> Machines have no heart and cannot pray. Only Allah's creation can."),
        ("❌", "Can a phone or AI make mistakes?", "Kya phone ghalti karta hai?", "<b>Yes!</b> So we check with Ammi, Abbu or a book."),
        ("🙋", "Can you use the tablet or phone without asking?", "Bina pooche tablet?", "<b>No</b> — I always ask Ammi or Abbu first."),
        ("🙈", "What do you do if you see something scary on a screen?", "Screen par darawni cheez?", "Close it / turn away and <b>tell Ammi or Abbu</b> straight away."),
        ("⏲️", "What happens when the screen timer rings?", "Timer baje to?", "Screen <b>off</b> — time to play, read or help!"),
    ]),
]


def qa_page(i, title, icon, note, rows):
    trs = "".join(f'''<tr><td class="fred" style="color:var(--c);vertical-align:middle;text-align:center">{n}</td><td style="vertical-align:middle;text-align:center"><span class="em" style="font-size:21px">{e}</span></td>
<td style="vertical-align:middle"><b style="font-size:13.5px">{q}</b><div class="ru" style="font-size:10.5px">{u}</div></td><td style="vertical-align:middle;font-size:13px;color:#14532d">{a}</td>
<td class="center" style="vertical-align:middle"><span class="box" style="width:6mm;height:6mm"></span></td></tr>''' for n, (e, q, u, a) in enumerate(rows, 1))
    body = (f'<div class="wsi"><div class="act"><span class="em">🗣️</span><b>Ask</b></div><div><div class="en">Ask one question at a time. Let him answer in a full sentence. Tick ✔ when he answers by himself.</div>'
            f'<div class="ur">Aik waqt mein aik sawal poochein. Poore jumle mein jawab dilwayein. Khud jawab de to ✔ lagayein.{(" " + note) if note else ""}</div></div></div>'
            f'<div style="flex:1;min-height:0"><table style="font-size:12.5px;height:100%"><tr><th style="width:8mm">#</th><th style="width:10mm"></th><th style="width:66mm">Question <span style="font-weight:400">(Sawal)</span></th><th>Answer <span style="font-weight:400">(Jawab)</span></th><th class="center" style="width:13mm">Knows ✔</th></tr>{trs}</table></div>'
            + mini_reward())
    return tpage("qa", f"{i}. {title}", "Basic questions every 4-year-old should know — with answers for Ammi & Abbu.", body, icon)


def quiz_chart():
    rows = "".join(f'<tr><td style="vertical-align:middle"><span class="em" style="font-size:20px">{ic}</span> <b style="font-size:13px">{t}</b></td><td class="center" style="vertical-align:middle">{len(r)}</td>'
                   + "".join(f'<td class="center" style="vertical-align:middle;height:19mm">{star("11mm")}</td>' for _ in range(4)) + '</tr>' for t, ic, _, r in QA)
    body = f'''<div class="wsi"><div class="act"><span class="em">🏆</span><b>Reward</b></div><div><div class="en">Play “Question Time” 5 minutes a day — at breakfast, in the car or at bedtime. Colour a star each week he knows most answers in a group.</div>
<div class="ur">Roz 5 minute “Sawal Jawab” khelein — nashte par, gaari mein ya sone se pehle.</div></div></div>
<table><tr><th>Question group</th><th class="center" style="width:16mm">Qs</th><th class="center">Week 1</th><th class="center">Week 2</th><th class="center">Week 3</th><th class="center">Week 4</th></tr>{rows}</table>
<div class="g3">{"".join(f'<div class="tile" style="padding:2mm 3mm;align-items:flex-start"><div class="fred" style="color:var(--c)">{t}</div><div style="font-size:11.5px">{d}</div></div>' for t, d in [("🎲 Question dice", "Write 6 group names on a box — roll and ask from that group."), ("🎤 TV interview", "Use a spoon as a microphone: “Assalamu Alaikum, what is your name?”"), ("🔁 Swap!", "Let HIM ask YOU the questions — then he becomes the teacher.")])}</div>
<div style="display:grid;grid-template-columns:auto 1fr;gap:6mm;align-items:center;border:3px dashed var(--c);border-radius:6mm;padding:3mm 5mm;background:var(--s)">{badge("❓", "Question Champion", "#0d9488", 28)}
<div style="font-size:13px"><div class="fred" style="font-size:19px;color:var(--c)">🎉 I know my answers!</div><div style="margin-top:2mm">Date: {write_line("34mm")} &nbsp; Parent ✔ {write_line("40mm")}</div><div class="fred" style="color:#15803d;margin-top:2mm">MashaAllah, {CHILD}! ✂️ Cut out your badge!</div></div></div>'''
    return tpage("qa", "Question Champion Chart", "Track the question groups week by week.", body, "🏆")


# ================================================================ B. STORY
STORY = [
    ("🌅😊", "Every morning, when the sun came up, Muhammad stretched his arms and said, <b>“Alhamdulillah!”</b> Today was a special day. Ammi smiled: “Today we start your <b>Home School</b>!”"),
    ("🎒❓", "Muhammad looked surprised. “Home School? But my cousin Ali goes to a big school with a yellow bus. Where is <b>my</b> school?”"),
    ("🏠💚", "Ammi took his hand and showed him a cosy corner by the window: a little table, crayons, picture books, a Qur'an on its stand — and a sign that said <b>“Muhammad's School”</b>. “Your school is right here, in our home!”"),
    ("🚗🗺️", "“Learning is like a car trip,” said Ammi. “And <b>you are the driver!</b> Every day we visit Letter Land, Number Road, Shape Town, the Masjid Stop and Robot City.” Muhammad held his pretend steering wheel: <b>“Bismillah! Vroom!”</b>"),
    ("🔤🍎", "In Letter Land he met <b>A for Apple</b> and <b>Alif se Angoor</b>. He traced them slowly… but one A came out all wobbly. “Oh no!” he said, and his lip began to shake."),
    ("🌱🤗", "Ammi gave him a hug. “Wobbly is wonderful! Every big writer started with wobbly letters. <b>Mistakes are steps that help us climb.</b>” Muhammad tried again — and his A stood up tall and straight!"),
    ("🔢🐟", "On Number Road he counted 5 fish, 3 stars and the <b>4 wheels</b> on Abbu's car. At the Masjid Stop he learned a new dua: <b>“Rabbi zidni ‘ilma — My Lord, increase me in knowledge.”</b>"),
    ("🤖🧩", "In Robot City, Muhammad was the robot! Ammi gave instructions: “Two steps forward… turn around… JUMP!” They laughed so much that Muhammad fell on the cushions."),
    ("🌳🧺", "Then it was play time. Muhammad ran in the garden, watered the plants and helped Ammi fold the small towels. “Ammi,” he said, “<b>learning is everywhere!</b>”"),
    ("📞👦", "In the evening cousin Ali called. “What did you do today?” Muhammad said proudly, “I drove my learning car! I learned A and Alif, I counted wheels, I learned a dua — and I was a robot!” Ali said, “Wow! <b>Can I come to your school?</b>”"),
    ("👨⭐", "When Abbu came home, Muhammad showed him the shiny stars on his chart. Abbu lifted him up high: <b>“MashaAllah! I am so proud of you, my little learner!”</b>"),
    ("🌙🤲", "At bedtime Muhammad whispered, “Ya Allah, thank You for my home school. Please help me learn something new tomorrow.” And he fell asleep smiling — ready for the next adventure. <b>The End.</b>"),
]


def story_pages():
    out = []
    for k in range(3):
        cells = "".join(f'''<div class="tile" style="justify-content:flex-start;align-items:stretch;padding:3mm 4mm;gap:2mm">
<div style="display:flex;justify-content:space-between;align-items:center"><span class="part"><span class="n">{k * 4 + i}</span></span><span class="em" style="font-size:46px;letter-spacing:2px">{e}</span></div>
<div class="fred" style="font-size:{17.5 if k == 0 else 19}px;line-height:1.45;font-weight:500">{t}</div></div>''' for i, (e, t) in enumerate(STORY[k * 4:k * 4 + 4], 1))
        top = ('<div class="wsi"><div class="act"><span class="em">👂</span><b>Listen</b></div><div><div class="en">Read slowly with happy voices. Let Muhammad hold a toy car and “drive” at each stop. Pause and ask: “What do you think happens next?”</div>'
               '<div class="ur">Aahista aur khush awaaz mein parhein. Muhammad ke haath mein khilona gaari dein aur har stop par “chalayein”.</div></div></div>') if k == 0 else ""
        end = ""
        if k == 2:
            end = ('<div class="tile" style="flex-direction:row;gap:4mm;background:linear-gradient(90deg,#ede9fe,#fff);border-color:var(--c);padding:3mm 5mm">' + E("🌟", 40) +
                   '<div><div class="fred" style="font-size:16px;color:var(--c)">The message of the story</div><div class="fred" style="font-size:15px;font-weight:500">“My home is my school. Ammi and Abbu are my teachers. Allah helps me learn. Mistakes help me grow. <b>I can do it!</b>”</div></div></div>')
        body = top + f'<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:3mm">{cells}</div>' + end + (mini_reward("I listened to the whole story! ⭐") if k == 2 else "")
        out.append(tpage("story", f"Muhammad's Home School Adventure ({k + 1}/3)", "A read-aloud story to make Muhammad feel proud and confident about learning at home.", body, "📖"))
    return out


STORY_QA = [
    ("Where is Muhammad's school?", "At <b>home</b> — in his special corner by the window."),
    ("What did Ammi say learning is like?", "A <b>car trip</b> — and Muhammad is the driver!"),
    ("Which places did he visit?", "Letter Land, Number Road, Shape Town, the Masjid Stop and Robot City."),
    ("What happened when his A was wobbly?", "He felt sad, Ammi hugged him, he <b>tried again</b> and it was straight. Mistakes help us learn!"),
    ("How many wheels did Abbu's car have?", "<b>4</b> wheels."),
    ("What new dua did he learn?", "<b>Rabbi zidni ‘ilma</b> — My Lord, increase me in knowledge."),
    ("What did he do in Robot City?", "He was the robot and followed Ammi's instructions."),
    ("How did he help at home?", "He <b>watered the plants</b> and <b>folded the towels</b>."),
    ("What did cousin Ali say?", "“Wow! Can I come to your school?”"),
    ("How did Abbu feel?", "<b>Proud</b> — he said “MashaAllah!”"),
    ("What did Muhammad say to Allah at bedtime?", "Thank You for my home school; help me learn something new tomorrow."),
    ("What would YOU like to learn tomorrow?", "His own answer — write it here: " + write_line("40mm")),
]


def story_talk():
    trs = "".join(f'<tr><td class="fred" style="color:var(--c);text-align:center;vertical-align:middle">{i}</td><td style="vertical-align:middle"><b style="font-size:12.5px">{q}</b></td><td style="vertical-align:middle;font-size:12px;color:#14532d">{a}</td><td class="center" style="vertical-align:middle"><span class="box" style="width:6mm;height:6mm"></span></td></tr>' for i, (q, a) in enumerate(STORY_QA, 1))
    body = ('<div class="wsi"><div class="act"><span class="em">💬</span><b>Talk</b></div><div><div class="en">After the story, ask these questions. Accept any sensible answer — the goal is talking and remembering, not a test.</div>'
            '<div class="ur">Kahani ke baad yeh sawal poochein. Koi bhi samajhdaar jawab theek hai — maqsad baat cheet hai, imtihaan nahi.</div></div></div>'
            f'<table style="font-size:12.5px"><tr><th style="width:8mm">#</th><th style="width:72mm">Question</th><th>Answer</th><th class="center" style="width:13mm">✔</th></tr>{trs}</table>'
            + part(1, "Draw Muhammad's learning car — and what you want to learn tomorrow!", "Apni learning car banao") + draw_box("") + mini_reward("Super listener! MashaAllah!"))
    return tpage("story", "Story Talk: Questions & Answers", "Questions about the story — with answers.", body, "💬")


def i_can_page():
    aff = [("☝️", "Allah made me and Allah helps me learn."), ("🏠", "My home is my school."), ("💪", "I can try again."), ("🌱", "Mistakes help my brain grow."),
           ("🙋", "I can ask questions."), ("🤝", "I can help my family."), ("🚗", "I am the driver of my learning car!"), ("⭐", "I am a confident little learner — MashaAllah!")]
    cells = "".join(f'<div class="tile" style="flex-direction:row;gap:3mm;justify-content:flex-start;padding:2mm 4mm">{E(e, 30)}<div class="fred" style="font-size:15.5px;font-weight:500">“{t}”</div><span class="box" style="margin-left:auto;width:6mm;height:6mm"></span></div>' for e, t in aff)
    body = ('<div class="wsi"><div class="act"><span class="em">🪞</span><b>Say</b></div><div><div class="en">Mirror time! Stand in front of a mirror together each morning and say 3 “I can” sentences loudly and proudly.</div>'
            '<div class="ur">Har subah aaine ke saamne 3 “I can” jumle zor se aur fakhr se bolein.</div></div></div>'
            + part(1, "My “I CAN” sentences", "Mere “main kar sakta hoon” jumle") + f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:2.4mm">{cells}</div>'
            + part(2, "Draw yourself in your home-school corner", "Apne home-school kone mein apni tasveer banao") + draw_box("")
            + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm">'
            + '<div class="tile" style="align-items:flex-start;padding:2mm 4mm"><div class="fred" style="color:var(--c)">👩‍🏫 Parent tips for confidence</div><div style="font-size:11.5px">Praise <b>effort</b> (“You kept trying!”) · give him small choices · let him teach you something · show his work on a “gallery wall” · never compare with other children.</div></div>'
            + '<div class="tile" style="align-items:flex-start;padding:2mm 4mm"><div class="fred" style="color:var(--c)">🤲 Dua for learning</div><div class="ar" style="font-size:22px;align-self:center">رَبِّ زِدْنِي عِلْمًا</div><div style="font-size:11px;align-self:center"><i>Rabbi zidni ‘ilma</i> — My Lord, increase me in knowledge. (20:114)</div></div></div>'
            + mini_reward("I am a confident learner! ⭐"))
    return tpage("story", "I CAN! — Confidence Page", "Daily affirmations that grow a happy, confident home-schooler.", body, "🪞")


# ================================================================ C. HIS QUESTIONS
HS_FAQ = [
    ("🏫", "Why don't I go to school like Ali?", "Different children learn in different places. Ali learns at a big school; you learn at home with Ammi. Both are good — your school is made <b>just for you</b>!", "Keep it positive; never criticise other schools."),
    ("👩‍🏫", "Is Ammi a real teacher?", "Yes! Ammi was your <b>very first teacher</b> — she taught you to talk, to walk and to say Bismillah. Mothers are a child's first school.", ""),
    ("🧒🧒", "Will I have friends?", "Of course! Your cousins, friends at the park and the masjid, and play-dates. We will meet friends every week, InshaAllah.", "Plan at least one social outing a week."),
    ("📚", "Why do I have to learn?", "Learning makes your brain strong, just like food makes your body strong. Allah loves people who learn — the first word He sent to our Prophet ﷺ was <b>“Iqra” — Read!</b> (96:1)", ""),
    ("😟", "What if I get it wrong?", "That's okay! Mistakes help your brain grow. We just try again together — even Ammi and Abbu make mistakes.", "Model it: “Oops, I made a mistake — let me try again.”"),
    ("⚽", "Can I play too?", "Yes! Playing <b>is</b> learning. We have play time, outside time and fun time every day.", ""),
    ("🕌", "Why do we learn about Allah first?", "Because Allah made us and gave us everything. Knowing Allah makes our heart happy and strong.", ""),
    ("🏫", "When will I go to a big school?", "When you are a little bigger, InshaAllah, we will decide together. For now, home school is your school!", "Adjust this answer to your family's plan."),
    ("🎉", "Do I get holidays?", "Yes! Saturday is fun day, Sunday is family day — and we have Eid holidays too!", ""),
    ("📱", "Why can't I watch the tablet all day?", "Too much screen makes our eyes tired and our brain lazy. Real play, books and helping make you strong and smart.", ""),
    ("👨", "Can Abbu teach me too?", "Yes! Abbu can teach you stories, sports, salah and so much more. Our whole family is your school.", ""),
    ("🏆", "Do I get a report card?", "Yes — your star charts, badges and certificates! We look at them together every Friday.", ""),
]

CURIOUS = [
    ("☝️", "Where is Allah?", "Allah is above the seven skies, over His Throne. He sees us, hears us and knows everything — all the time, everywhere."),
    ("👀", "Can I see Allah?", "Not in this world. InshaAllah, good people will see Allah in Jannah — the most beautiful thing of all!"),
    ("🤲", "Why do we pray?", "Allah asked us to pray 5 times. Salah is our special meeting with Allah — it keeps our heart clean and happy."),
    ("😴", "Why do we sleep?", "Our body and brain rest and grow while we sleep. Allah made sleep for rest (Qur'an 78:9)."),
    ("👶", "Where do babies come from?", "Allah makes a tiny baby grow in a special place in the mother's tummy until it is ready to be born."),
    ("👴", "Why do people get old and die?", "Allah gives everyone a time in this world. When it ends, we go back to Allah. Good people go to Jannah, a beautiful place."),
    ("🌤️", "Why is the sky blue?", "Sunlight has all the rainbow colours inside it. The air spreads the blue light all over the sky, so we see blue."),
    ("🌧️", "Where does rain come from?", "The sun warms the sea. Tiny drops go up and make clouds. When clouds get heavy, Allah sends the rain down."),
    ("🌙", "Why does the moon change shape?", "The moon is a ball. The sun lights up a different part of it each night. Muslims use the new moon to start Ramadan and Eid!"),
    ("🚗", "How do cars move?", "The engine uses petrol (or electricity) to turn the wheels — vroom!"),
    ("✈️", "How does a plane fly?", "Its big wings push the air, and the air pushes the plane up into the sky."),
    ("🪥", "Why must I brush my teeth?", "To clean away germs and food so teeth stay strong. Our Prophet ﷺ loved using the miswak."),
    ("📱", "How does the phone talk back?", "People taught the computer with lots and lots of examples. It is a machine — it doesn't really think or feel like you, and it can be wrong."),
    ("🔥", "Why can't I touch the stove?", "It is very hot and can burn your skin. Hot things are for grown-ups."),
]


def faq_pages():
    def rows(items, parent=True):
        out = ""
        for e, q, a, *tip in items:
            t = f'<div class="ru" style="font-size:10px;margin-top:.4mm">👩‍🏫 {tip[0]}</div>' if tip and tip[0] else ""
            out += f'<div class="tile" style="flex-direction:row;gap:3mm;justify-content:flex-start;align-items:flex-start;padding:2mm 3.5mm">{E(e, 26)}<div><div class="fred" style="font-size:13.5px;color:var(--c)">“{q}”</div><div style="font-size:11.6px;line-height:1.35">{a}</div>{t}</div></div>'
        return out
    intro = ('<div class="wsi"><div class="act"><span class="em">🤔</span><b>Answer</b></div><div><div class="en">Children ask “why?” many times a day — that is a sign of a clever, curious brain! Kneel down, smile, and answer simply and honestly.</div>'
             '<div class="ur">Bachche din mein kai baar “kyun?” poochte hain — yeh zehaanat ki nishani hai. Pyaar se, aasaan aur sachchi baat batayein.</div></div></div>')
    p1 = tpage("ask", "His Questions about Home School", "What Muhammad might ask — and warm, simple answers you can give.", intro +
               f'<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:2.4mm">{rows(HS_FAQ)}</div>', "🏠")
    body = (f'<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:2.4mm">{rows([(e, q, a) for e, q, a in CURIOUS])}</div>'
            '<div class="tile" style="flex-direction:row;gap:3mm;padding:2mm 4mm;background:var(--s)">' + E("💡", 28) +
            '<div style="font-size:11.5px">Don\'t know an answer? Say: <b>“Great question! Let\'s find out together.”</b> Look in a book, ask Abbu — and say <b>“Allahu a‘lam”</b> (Allah knows best) for things only Allah knows.</div></div>')
    p2 = tpage("ask", "Why? Where? How? — Curious Questions", "Common big questions from 4-year-olds — with child-friendly answers.", body, "🔍")
    return [p1, p2]


# ================================================================ D. LITTLE HELPER & DAILY ACTIVITIES
INDOOR_HELP = [
    ("🥄", "Set the table", "Put spoons, plates (unbreakable) and glasses for each person — count them!", "Dastarkhwan lagana"),
    ("🧦", "Match the socks", "Find pairs in the clean laundry and fold them together.", "Jurabon ke jore"),
    ("🧺", "Laundry helper", "Put dirty clothes in the basket; sort whites and colours.", "Kapre tokri mein"),
    ("🧸", "Tidy-up time", "Put toys back in their boxes with the tidy-up song.", "Khilone samaitna"),
    ("🛏️", "Make my bed", "Straighten the pillow and pull up the sheet.", "Bistar theek karna"),
    ("🧽", "Wipe the table", "Wipe with a damp cloth after meals.", "Mez saaf karna"),
    ("🥬", "Wash vegetables", "Rinse potatoes, tomatoes and fruit in a bowl of water.", "Sabzi dhona"),
    ("🍌", "Peel & tear", "Peel bananas or boiled eggs; tear salad leaves.", "Chhilka utaarna"),
    ("🫓", "Roti dough fun", "Knead a small ball of dough beside Ammi; roll a mini roti.", "Aata goondhna"),
    ("🧹", "Little sweeper", "Use a small broom or dustpan for crumbs.", "Jharoo lagana"),
    ("👟", "Shoe rack", "Put everyone's shoes in pairs on the rack.", "Joote rack mein"),
    ("💧", "Water for guests & Dada", "Carry a plastic glass of water with both hands, say Bismillah.", "Paani pilana"),
    ("🛒", "Unpack groceries", "Put light items (fruit, packets) in the right place.", "Saudah rakhna"),
    ("🗑️", "Throw the rubbish", "Put wrappers and peels in the bin.", "Kachra dalna"),
]
INDOOR_PLAY = [("🧱", "Blocks & garages", "Build roads and a garage for toy cars."), ("🧩", "Puzzles", "12–24 piece puzzles, then bigger."), ("🫧", "Play-dough", "Make letters, numbers, rotis, cars."),
               ("🏕️", "Pillow fort", "Build a fort and read a story inside."), ("🙈", "Hide & seek", "Count to 10 aloud before seeking!"), ("🍳", "Pretend kitchen", "Cook, serve, say Bismillah."),
               ("🎨", "Art time", "Painting, colouring, sticking."), ("📖", "Reading corner", "Picture books; he ‘reads’ to his teddy."), ("🎵", "Nasheed & dance", "Freeze dance, action songs."),
               ("🏃", "Indoor obstacle course", "Crawl under the table, jump over pillows."), ("🫘", "Sensory tray", "Rice, lentils, water play."), ("🤖", "Robot game", "Give him step instructions to follow.")]
OUTDOOR = [("🌱", "Water the plants", "Use a small watering can — count to 5 for each pot."), ("🐦", "Feed the birds", "Put grains and a bowl of water for birds (sadaqah for creatures!)."),
           ("🌻", "Plant a seed", "Plant a bean or sunflower seed; water and watch daily."), ("🚗", "Wash the toy cars", "Bucket, soap and sponge — then help Abbu wash his car's wheels."),
           ("🍂", "Leaf & stone hunt", "Collect leaves, sort by size and colour, use them for art."), ("🧹", "Sweep the balcony", "With a small broom — make a big pile together."),
           ("🛍️", "Carry a small bag", "Carry a light shopping bag from the car."), ("🚶", "Nature walk", "Spot 5 things Allah made — say SubhanAllah!"),
           ("⚽", "Ball games", "Kick, throw, catch, roll."), ("🚲", "Cycle / scooter", "Always with a helmet ⛑️."), ("🖍️", "Chalk drawing", "Draw roads, letters and hopscotch."),
           ("🫧", "Bubbles", "Blow and chase bubbles — count them!"), ("🏖️", "Sand & water play", "Dig, pour, build."), ("🕌", "Walk to the masjid", "Hold Abbu's hand; right foot first.")]


def tile_list(items, cols=2, ur=True):
    out = ""
    for it in items:
        e, t, d = it[0], it[1], it[2]
        u = f' <span class="ru" style="font-size:10px">({it[3]})</span>' if ur and len(it) > 3 else ""
        out += f'<div class="tile" style="flex-direction:row;gap:2.5mm;justify-content:flex-start;padding:1.6mm 3mm">{E(e, 26)}<div style="flex:1"><div class="fred" style="font-size:13px;color:var(--c)">{t}{u}</div><div style="font-size:11px;line-height:1.3">{d}</div></div><span class="box"></span></div>'
    return f'<div style="flex:1;display:grid;grid-template-columns:repeat({cols},1fr);grid-auto-rows:1fr;gap:2mm">{out}</div>'


def helper_pages():
    p1 = tpage("help", "Little Helper with Ammi (Indoor)", "Real jobs a 4-year-old can do at home — they build confidence, independence and good manners.",
               '<div class="wsi"><div class="act"><span class="em">🤝</span><b>Help</b></div><div><div class="en">Pick 1–2 jobs a day. Show him once, do it together, then let him do it alone. Say “JazakAllah, my helper!”</div>'
               '<div class="ur">Roz 1–2 kaam. Pehle kar ke dikhayein, phir saath karein, phir khud karne dein. Shukriya zaroor kahein!</div></div></div>'
               + tile_list(INDOOR_HELP) +
               '<div class="tile" style="flex-direction:row;gap:3mm;padding:2mm 4mm;background:#fef2f2;border-color:#fca5a5">' + E("⚠️", 24) +
               '<div style="font-size:11.5px"><b>Safety:</b> no knives, stove, oven, iron, hot water, glass or cleaning chemicals. Use plastic plates and a step stool only with Ammi beside him.</div></div>'
               + mini_reward("JazakAllah, my little helper!"), "🧹")
    p2 = tpage("help", "Indoor Play & Learning Activities", "Fun things to do inside — great for hot afternoons and rainy days.",
               tile_list(INDOOR_PLAY, ur=False) + part(1, "Draw your favourite indoor game", "Apna pasandeeda andar ka khel banao") + draw_box("", "flex:0.5") + mini_reward("I played and learned! ⭐"), "🏠")
    p3 = tpage("help", "Outdoor Activities & Helping", "Fresh air, sunshine and movement every day — helping outside too!",
               '<div class="wsi"><div class="act"><span class="em">🌳</span><b>Go out</b></div><div><div class="en">Aim for at least 1 hour outside every day (morning or evening). Say the dua when leaving home: “Bismillahi tawakkaltu ‘alallah”.</div>'
               '<div class="ur">Roz kam az kam 1 ghanta bahar. Ghar se nikalte waqt dua parhein.</div></div></div>'
               + tile_list(OUTDOOR) + mini_reward("I helped and played outside! 🌞"), "🌳")
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    plan = [("Set the table", "Water the plants", "Blocks & garages"), ("Match the socks", "Feed the birds", "Play-dough letters"), ("Wash vegetables", "Ball games", "Puzzles"),
            ("Tidy-up time", "Wash the toy cars", "Pretend kitchen"), ("Shoe rack (Jumu'ah prep!)", "Walk to the masjid", "Reading corner"),
            ("Roti dough fun", "Park / cycle", "Pillow fort"), ("Make my bed", "Family nature walk", "Art time")]
    rows = "".join(f'<tr><td class="fred" style="color:var(--c)">{d}</td><td>🧹 {a}</td><td>🌳 {b}</td><td>🏠 {c}</td></tr>' for d, (a, b, c) in zip(days, plan))
    tasks = [("🥄", "Helped at meal time"), ("🧸", "Tidied my toys"), ("🛏️", "Made my bed"), ("👟", "Shoes on the rack"), ("🌱", "Helped outside"), ("🤝", "Helped without being asked")]
    chart = "".join(f'<tr><td style="white-space:nowrap;vertical-align:middle;font-size:13px"><span class="em">{e}</span> {t}</td>' + "".join('<td class="center" style="height:15mm;vertical-align:middle"><span class="circ" style="width:9mm;height:9mm"></span></td>' for _ in days) + "</tr>" for e, t in tasks)
    body = (part(1, "A simple weekly helper plan (swap jobs any time)", "Hafte ka plan") +
            f'<table style="font-size:12.5px"><tr><th style="width:14mm">Day</th><th>Indoor help</th><th>Outdoor</th><th>Indoor play</th></tr>{rows}</table>' +
            part(2, "Helping Hands chart — colour a circle for each job", "Har kaam par aik daira rang karo") +
            f'<table style="font-size:13px"><tr><th>Job</th>{"".join(f"<th class=center>{d}</th>" for d in days)}</tr>{chart}</table>' +
            f'<div style="display:grid;grid-template-columns:auto 1fr;gap:6mm;align-items:center;border:3px dashed var(--c);border-radius:6mm;padding:2.5mm 5mm;background:var(--s)">{badge("🤲", "Helping Hands", "#ea580c", 24)}'
            f'<div style="font-size:12.5px"><div class="fred" style="font-size:17px;color:var(--c)">20 circles = Helping Hands badge!</div><div style="margin-top:1.5mm">Total: {write_line("22mm")} &nbsp; Reward: {write_line("50mm")}</div>'
            '<div style="margin-top:1.5mm;font-size:11px">The Prophet ﷺ used to help his family at home (Bukhari) — helpers are loved by Allah! 💚</div></div></div>')
    p4 = tpage("help", "My Weekly Helper Plan & Chart", "One indoor job, one outdoor activity and one indoor game every day.", body, "📅")
    return [p1, p2, p3, p4]


# ================================================================ FRONT & END
def cover():
    tiles_ = "".join(f'<div class="center" style="background:{s};border-radius:5mm;padding:3mm 1mm"><div class="em" style="font-size:30px">{ic}</div><div class="fred" style="font-size:12.5px;margin-top:1mm">{lab}</div></div>'
                     for k, (lab, c, s, ic) in TSEC.items() if k != "start")
    return {"sec": "start", "html": f'''<section class="page" style="--c:#b45309;--s:#fef3c7;padding:0;background:linear-gradient(175deg,#4c1d95 0%,#7c3aed 42%,#ffffff 42.2%)">
<div style="position:absolute;inset:0;pointer-events:none">{"".join(f'<span class="em" style="position:absolute;left:{x}%;top:{y}%;font-size:{z}px">{e}</span>' for x, y, z, e in [(8, 6, 22, "⭐"), (88, 7, 20, "🌙"), (78, 24, 15, "✨"), (14, 28, 15, "✨")])}</div>
<div style="text-align:center;padding-top:15mm;color:#fff;position:relative"><div class="ar" style="font-size:26px;color:#fde68a">بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ</div>
<div class="fred" style="font-size:13px;letter-spacing:.3em;text-transform:uppercase;color:#ddd6fe">Bismillah Learning Journey</div>
<h1 style="font-size:46px;margin-top:2mm;line-height:1.05">Talk, Ask<br>&amp; Help</h1><div class="fred" style="font-size:16px;color:#ede9fe;margin-top:2mm">Questions & answers · a home-school story · daily helper activities</div></div>
<div style="display:flex;justify-content:center;gap:8mm;margin-top:6mm;position:relative;align-items:flex-end"><span class="em" style="font-size:70px">🧒</span><span class="em" style="font-size:56px">💬</span><span class="em" style="font-size:70px">🏠</span></div>
<div style="text-align:center;margin-top:8mm;position:relative"><div style="display:inline-block;background:#fff;border:3px solid #7c3aed;border-radius:10mm;padding:4mm 12mm;box-shadow:0 4px 0 #7c3aed">
<div class="fred" style="font-size:13px;color:#7c3aed;letter-spacing:.15em;text-transform:uppercase">This book belongs to</div><div class="fred" style="font-size:34px;color:#111827;margin-top:1mm">{CHILD}</div></div></div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;padding:9mm 16mm 0;position:relative">{tiles_}</div>
<div style="margin:8mm 16mm 0;background:#fff;border:2.5px dashed #7c3aed;border-radius:6mm;padding:4mm 6mm;position:relative;font-size:13px;line-height:1.7">
<div class="fred" style="font-size:15px;color:#7c3aed">Inside this book</div>
❓ 72 basic questions with answers · 📖 a read-aloud story about home school · 💬 story questions & answers<br>🤔 answers to “why?” questions · 🧹 indoor & outdoor helper jobs · 📅 weekly plan, charts & certificate</div>
<div class="center fred" style="position:absolute;bottom:12mm;left:0;right:0;font-size:15px;color:#7c3aed">“I can learn. I can ask. I can help. — MashaAllah!” ⭐</div></section>'''}


def contents(entries, ai_pn):
    rows = "".join(f'<div style="display:flex;align-items:center;gap:3mm;background:{s};border-radius:4mm;padding:2.4mm 4mm"><span class="em" style="font-size:24px">{ic}</span><div style="flex:1"><div class="fred" style="font-size:14.5px;color:{c}">{t}</div><div style="font-size:11px;color:#4b5563">{d}</div></div><span class="fred" style="background:{c};color:#fff;border-radius:99px;padding:.4mm 3mm;font-size:12px">p. {pn}</span></div>'
                   for (sec, t, d, pn) in entries for (lab, c, s, ic) in [TSEC[sec]])
    how = [("🗣️", "Question Time", "5 minutes a day — breakfast, car rides, bedtime. Tick what he knows."), ("📖", "Story", "Read the home-school story in the first week, then again whenever he feels unsure."),
           ("🤔", "His questions", "Keep the answer pages handy for the “why?” moments."), ("🧹", "Helper jobs", "1 indoor job + 1 outdoor activity + 1 indoor game every day.")]
    body = (f'<div style="display:flex;flex-direction:column;gap:2.4mm">{rows}</div>' + part(1, "How to use this book", "Yeh kitaab kaise istemal karein") +
            '<div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm">' + "".join(f'<div class="tile" style="flex-direction:row;gap:3mm;justify-content:flex-start;padding:3mm">{E(e, 30)}<div><div class="fred" style="font-size:14px;color:#b45309">{t}</div><div style="font-size:11.5px">{d}</div></div></div>' for e, t, d in how) + "</div>" +
            f'<div class="card soft" style="--c:#6d28d9;--s:#ede9fe">🤖 <b>AI learning</b> is already in your other books: <b>Workbook pages 36–39</b> (What is AI, thinking games, safe screens, parent AI guide) and <b>Worksheet Book pages 140–150</b> (10 “Smart Thinker” worksheets + reward chart). This book adds simple <b>AI questions & answers</b> on page {ai_pn}.</div>'
            '<div class="speech center" style="--c:#b45309;font-size:15px">“Questions make us clever. Helping makes us kind. Learning makes Allah happy!” 💚</div>')
    return tpage("start", "Contents & How to Use", "Four parts — each one is short, practical and fun.", body, "📚")


def certificate():
    body = f'''<div style="flex:1;border:6px double #7c3aed;border-radius:8mm;background:linear-gradient(#fff,#ede9fe);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:4mm;padding:8mm">
<div class="em" style="font-size:46px">🏆 🧒 ⭐</div><div class="fred" style="font-size:34px;color:#5b21b6">Confident Little Learner</div>
<div style="font-size:15px">This certificate is proudly presented to</div><div class="fred" style="font-size:40px;color:#111">{CHILD}</div>
<div style="font-size:15px;max-width:150mm">for answering questions bravely, listening to stories, asking great questions and being a <b>wonderful helper</b> at home!</div>
<div class="em" style="font-size:30px;letter-spacing:3mm">❓📖🤔🧹</div><div class="ar" style="font-size:26px;color:#15803d">مَا شَاءَ اللَّهُ · بَارَكَ اللَّهُ فِيكَ</div>
<div style="display:flex;justify-content:space-around;width:100%;margin-top:6mm;font-size:13px"><div>Date<br>{write_line("44mm")}</div><div>Ammi<br>{write_line("44mm")}</div><div>Abbu<br>{write_line("44mm")}</div></div></div>'''
    return tpage("start", "Certificate", "Print, sign and frame it!", body, "🎓")


# ================================================================ COMPACT LAYOUTS (2 things per page, used by the final collection)
def qa_block(i, title, icon, rows, note=""):
    trs = "".join(f'''<tr><td class="fred" style="color:var(--c);text-align:center;vertical-align:middle;padding:.9mm 1mm">{n}</td>
<td style="vertical-align:middle;padding:.7mm 2mm;line-height:1.25"><b style="font-size:12px">{e} {q}</b> <span class="ru" style="font-size:9.5px">· {u}</span></td>
<td style="vertical-align:middle;font-size:11px;color:#14532d;padding:.7mm 2mm;line-height:1.25">{a}</td><td class="center" style="vertical-align:middle;padding:.7mm 1mm"><span class="box"></span></td></tr>''' for n, (e, q, u, a) in enumerate(rows, 1))
    nt = f'<div class="note" style="margin:.6mm 0 0 1mm">💡 {note}</div>' if note else ""
    return f'''<div style="flex:{len(rows)} 1 0;min-height:0;display:flex;flex-direction:column">
<div class="fred" style="font-size:15px;color:var(--c);display:flex;align-items:center;gap:2mm;margin-bottom:1mm"><span class="em" style="font-size:22px">{icon}</span>{i}. {title}</div>
<table style="font-size:11.5px;flex:1"><tr><th style="width:7mm">#</th><th style="width:78mm">Question <span style="font-weight:400">(Sawal)</span></th><th>Answer <span style="font-weight:400">(Jawab)</span></th><th class="center" style="width:11mm">✔</th></tr>{trs}</table>{nt}</div>'''


def qa_pair_pages():
    g = [(i, t, ic, n, r) for i, (t, ic, n, r) in enumerate(QA, 1)]
    intro = ('<div class="wsi" style="padding:1.4mm 3mm"><div class="act" style="height:11mm"><span class="em">🗣️</span><b>Ask</b></div><div><div class="en" style="font-size:13.5px">Ask one question at a time; let him answer in a full sentence. Tick ✔ when he answers by himself.</div>'
             '<div class="ur" style="font-size:11px">Aik waqt mein aik sawal. Poore jumle mein jawab. Khud jawab de to ✔.</div></div></div>')
    pages = []
    for a, b in [(0, 1), (2, 3), (4, 5)]:
        A, B = g[a], g[b]
        body = (intro if a == 0 else "") + qa_block(A[0], A[1], A[2], A[4], A[3]) + qa_block(B[0], B[1], B[2], B[4], B[3]) + mini_reward()
        pages.append(tpage("qa", f"Questions {A[0]} & {B[0]}: {A[1]} · {B[1]}", "Basic questions every 4-year-old should know — with answers for Ammi & Abbu.", body, A[2]))
    last = g[6]
    rows = "".join(f'<tr><td style="vertical-align:middle;padding:.8mm 2mm"><span class="em" style="font-size:17px">{ic}</span> <b style="font-size:12px">{t}</b></td><td class="center" style="vertical-align:middle">{len(r)}</td>'
                   + "".join(f'<td class="center" style="vertical-align:middle;padding:.6mm">{star("7mm")}</td>' for _ in range(4)) + '</tr>' for t, ic, _, r in QA)
    chart = f'''<div style="border:2.5px solid var(--c);border-radius:5mm;background:var(--s);padding:2mm 3mm;display:flex;flex-direction:column;gap:1.5mm">
<div style="display:flex;align-items:center;gap:3mm"><div style="width:16mm;height:16mm;border-radius:50%;border:3px solid var(--c);outline:2px dashed #64748b;outline-offset:1.2mm;background:#fff;display:grid;place-items:center;flex:none;margin:1.5mm"><span class="em" style="font-size:26px">❓</span></div>
<div style="flex:1"><div class="fred" style="font-size:16px;color:var(--c)">🏆 Question Champion Chart</div><div style="font-size:11px">Play “Question Time” 5 minutes a day. Colour a star each week he knows most answers in a group. All stars = cut out the badge!</div></div></div>
<table style="font-size:11.5px"><tr><th>Question group</th><th class="center" style="width:12mm">Qs</th><th class="center">Week 1</th><th class="center">Week 2</th><th class="center">Week 3</th><th class="center">Week 4</th></tr>{rows}</table>
<div style="font-size:11px">🎲 <b>Question dice</b>: roll and ask from that group · 🎤 <b>TV interview</b> with a spoon microphone · 🔁 <b>Swap</b>: he asks YOU!</div></div>'''
    pages.append(tpage("qa", f"Questions {last[0]}: {last[1]} + Champion Chart", "AI & feelings questions, plus the weekly Question Champion chart.", qa_block(last[0], last[1], last[2], last[4], last[3]) + chart, last[2]))
    return pages


def story_pages_compact():
    out = []
    for k in range(2):
        cells = "".join(f'''<div class="tile" style="justify-content:flex-start;align-items:stretch;padding:2.4mm 3.5mm;gap:1.2mm">
<div style="display:flex;justify-content:space-between;align-items:center"><span class="part"><span class="n">{k * 6 + i}</span></span><span class="em" style="font-size:36px;letter-spacing:2px">{e}</span></div>
<div class="fred" style="font-size:15.5px;line-height:1.38;font-weight:500">{t}</div></div>''' for i, (e, t) in enumerate(STORY[k * 6:k * 6 + 6], 1))
        top = ('<div class="wsi" style="padding:1.4mm 3mm"><div class="act" style="height:11mm"><span class="em">👂</span><b>Listen</b></div><div><div class="en" style="font-size:13.5px">Read slowly with happy voices. Let Muhammad hold a toy car and “drive” at each stop. Pause and ask: “What happens next?”</div>'
               '<div class="ur" style="font-size:11px">Aahista aur khush awaaz mein parhein; har stop par gaari “chalayein”.</div></div></div>') if k == 0 else ""
        end = ""
        if k == 1:
            end = ('<div class="tile" style="flex-direction:row;gap:4mm;background:linear-gradient(90deg,#ede9fe,#fff);border-color:var(--c);padding:2mm 4mm">' + E("🌟", 34) +
                   '<div><div class="fred" style="font-size:14px;color:var(--c)">The message of the story</div><div class="fred" style="font-size:14px;font-weight:500">“My home is my school. Ammi and Abbu are my teachers. Allah helps me learn. Mistakes help me grow. <b>I can do it!</b>”</div></div></div>'
                   + mini_reward("I listened to the whole story! ⭐"))
        body = top + f'<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:2.6mm">{cells}</div>' + end
        out.append(tpage("story", f"Muhammad's Home School Adventure ({k + 1}/2)", "A read-aloud story to make Muhammad feel proud and confident about learning at home.", body, "📖"))
    return out


def talk_and_ican():
    trs = "".join(f'<tr><td class="fred" style="color:var(--c);text-align:center;vertical-align:middle;padding:.8mm">{i}</td><td style="vertical-align:middle;padding:.8mm 2mm"><b style="font-size:12px">{q}</b></td><td style="vertical-align:middle;font-size:11.4px;color:#14532d;padding:.8mm 2mm">{a}</td><td class="center" style="vertical-align:middle"><span class="box"></span></td></tr>' for i, (q, a) in enumerate(STORY_QA, 1))
    aff = [("☝️", "Allah made me and Allah helps me learn."), ("🏠", "My home is my school."), ("💪", "I can try again."), ("🌱", "Mistakes help my brain grow."),
           ("🙋", "I can ask questions."), ("🤝", "I can help my family."), ("🚗", "I am the driver of my learning car!"), ("⭐", "I am a confident little learner!")]
    cells = "".join(f'<div class="tile" style="flex-direction:row;gap:2.4mm;justify-content:flex-start;padding:1.4mm 3mm">{E(e, 24)}<div class="fred" style="font-size:13.5px;font-weight:500">“{t}”</div><span class="box" style="margin-left:auto"></span></div>' for e, t in aff)
    body = (part(1, "Story talk — ask after the story (any sensible answer is fine!)", "Kahani ke baad yeh sawal poochein") +
            f'<table style="font-size:11.5px"><tr><th style="width:7mm">#</th><th style="width:70mm">Question</th><th>Answer</th><th class="center" style="width:10mm">✔</th></tr>{trs}</table>' +
            part(2, "I CAN! — say 3 sentences in front of the mirror every morning", "Har subah aaine ke saamne 3 jumle") +
            f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:1.8mm">{cells}</div>' +
            '<div style="display:grid;grid-template-columns:1.4fr 1fr;gap:3mm">'
            '<div class="tile" style="align-items:flex-start;padding:1.6mm 3.5mm"><div class="fred" style="color:var(--c)">👩‍🏫 Confidence tips</div><div style="font-size:11px">Praise <b>effort</b> (“You kept trying!”) · give small choices · let him teach you · show his work on a “gallery wall” · never compare with other children.</div></div>'
            '<div class="tile" style="padding:1.6mm 3mm"><div class="fred" style="color:var(--c)">🤲 Dua for learning</div><div class="ar" style="font-size:21px">رَبِّ زِدْنِي عِلْمًا</div><div style="font-size:10.5px"><i>Rabbi zidni ‘ilma</i> (20:114)</div></div></div>'
            + mini_reward("Super listener & confident learner! ⭐"))
    return tpage("story", "Story Talk & “I CAN!” Confidence", "Questions about the story with answers, plus daily confidence sentences.", body, "💬")


def play_in_out_page():
    def tl(items, cols=3):
        return f'<div style="flex:1;display:grid;grid-template-columns:repeat({cols},1fr);grid-auto-rows:1fr;gap:1.8mm">' + "".join(
            f'<div class="tile" style="flex-direction:row;gap:2mm;justify-content:flex-start;align-items:center;padding:1.2mm 2.4mm">{E(e, 22)}<div style="flex:1"><div class="fred" style="font-size:12px;color:var(--c)">{t}</div><div style="font-size:10px;line-height:1.25">{d}</div></div><span class="box" style="width:4.5mm;height:4.5mm"></span></div>'
            for e, t, d in items) + "</div>"
    body = ('<div class="wsi" style="padding:1.4mm 3mm"><div class="act" style="height:11mm"><span class="em">🌳</span><b>Go out</b></div><div><div class="en" style="font-size:13.5px">Aim for at least 1 hour outside every day. Leaving home dua: “Bismillahi tawakkaltu ‘alallah”. On hot or rainy days, pick indoor games.</div>'
            '<div class="ur" style="font-size:11px">Roz kam az kam 1 ghanta bahar; garmi ya barish mein andar ke khel.</div></div></div>'
            + part(1, "Indoor play & learning", "Andar ke khel") + tl(INDOOR_PLAY)
            + part(2, "Outdoor activities & helping", "Bahar ki activities aur madad") + tl([(e, t, d) for e, t, d in OUTDOOR])
            + mini_reward("I played, helped and learned! 🌞"))
    return tpage("help", "Indoor Play & Outdoor Activities", "Fun things to do inside, and fresh-air activities and helping outside.", body, "🌳")


def certificates_page():
    def cert(color, bg, icons, title, name_line, text):
        return f'''<div style="flex:1;border:5px double {color};border-radius:7mm;background:{bg};display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:2mm;padding:4mm 8mm">
<div class="em" style="font-size:34px">{icons}</div><div class="fred" style="font-size:28px;color:{color}">{title}</div>
<div style="font-size:13px">This certificate is proudly presented to</div><div class="fred" style="font-size:32px;color:#111">{name_line}</div>
<div style="font-size:13px;max-width:150mm">{text}</div><div class="ar" style="font-size:22px;color:#15803d">مَا شَاءَ اللَّهُ · بَارَكَ اللَّهُ فِيكَ</div>
<div style="display:flex;justify-content:space-around;width:100%;font-size:12px"><div>Date {write_line("34mm")}</div><div>Ammi {write_line("34mm")}</div><div>Abbu {write_line("34mm")}</div></div></div>'''
    body = (cert("#b91c1c", "linear-gradient(#fff,#fee2e2)", "🏆 🚗 ⭐", "Super Driver Certificate", CHILD,
                 "for finishing the <b>Cars, Poems &amp; Stories</b> activities — poems sung, stories heard, cars counted and shapes pasted!") +
            cert("#5b21b6", "linear-gradient(#fff,#ede9fe)", "🏆 🧒 ⭐", "Confident Little Learner", CHILD,
                 "for answering questions bravely, listening to stories, asking great questions and being a <b>wonderful helper</b> at home!"))
    return tpage("start", "My Certificates", "Two certificates — print, sign and frame them!", body, "🎓")
