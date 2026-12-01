from ws_lib import *
from fun_svg import *
from lib import svg_masjid

PAL = [("#ec4899", "#fdf2f8"), ("#eab308", "#fefce8"), ("#3b82f6", "#eff6ff"), ("#a855f7", "#faf5ff"), ("#ef4444", "#fef2f2"), ("#22c55e", "#f0fdf4"),
       ("#06b6d4", "#ecfeff"), ("#f97316", "#fff7ed")]


def U(text, size=30, extra=""):
    return f'<span style="font-family:Amiri;font-weight:700;font-size:{size}px;line-height:1.7;direction:rtl;unicode-bidi:isolate;{extra}">{text}</span>'


def color_match(left, right, size=48, h="21mm", gap="46mm"):
    """Colourful match rows like the 'Match the Same Object' sheet: left[i] and right[i] are html/emoji; colours by row."""
    rows = ""
    for i, (l, r) in enumerate(zip(left, right)):
        c, s = PAL[i % len(PAL)]
        c2, s2 = PAL[(i * 3 + 2) % len(PAL)]
        cell = lambda x, cc, ss: f'<div style="height:{h};border:2.5px solid {cc};background:{ss};border-radius:4mm;display:grid;place-items:center">{x if str(x).startswith("<") else E(x, size)}</div>'
        rows += (f'<div style="display:grid;grid-template-columns:1fr auto {gap} auto 1fr;align-items:center;gap:3mm">{cell(l, c, s)}'
                 f'<span class="mdot" style="--c:{c}"></span><span></span><span class="mdot" style="--c:{c2}"></span>{cell(r, c2, s2)}</div>')
    return f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-between;gap:2mm">{rows}</div>'


# ================================================================ POEMS
def poem_card(lines, tune="", urdu=False):
    if urdu:
        ls = "".join(f'<div style="display:flex;align-items:center;gap:3mm;justify-content:space-between"><span class="em" style="font-size:26px">{e}</span>'
                     f'<span class="fred" style="font-size:13.5px;color:#475569;flex:1">{r}</span>{U(t, 30)}</div>' for e, t, r in lines)
    else:
        ls = "".join(f'<div style="display:flex;align-items:center;gap:3mm"><span class="em" style="font-size:24px;width:9mm">{e}</span><span class="fred" style="font-size:17.5px;line-height:1.3">{t}</span></div>'
                     if t else '<div style="height:2mm"></div>' for e, t in lines)
    t = f'<div class="note" style="margin-bottom:1mm">🎶 {tune}</div>' if tune else ""
    return f'<div class="tile" style="align-items:stretch;background:var(--s);border-color:var(--c);padding:3mm 6mm;gap:.6mm">{t}{ls}</div>'


def actions(items):
    return '<div class="chips" style="justify-content:center">' + "".join(f'<span class="chip" style="font-size:12px">{a}</span>' for a in items) + "</div>"


def poem_sheets():
    out = []
    # 1 My Little Red Car
    lines = [("🚗", "Beep, beep! My little red car,"), ("🤲", "“Bismillah!” — we are going far."), ("⭕", "Round and round the four wheels go,"),
             ("🛣️", "Fast on the road… at the corner, slow!"), ("🚦", "Red light — STOP! Green light — GO!"), ("🏠", "Alhamdulillah, home we go!")]
    act = part(2, "Colour the car RED. How many wheels can you SEE? Circle the number", "Gaari laal rang karo — kitne pahiye nazar aa rahe hain?") + \
        f'<div style="flex:1;min-height:0;display:flex;align-items:center">{car_svg("100%", "62mm")}</div>' + \
        f'<div style="display:flex;justify-content:center;gap:8mm">{"".join(f"<div class=tile style=width:20mm;height:16mm><span class=fred style=font-size:30px>{n}</span></div>" for n in (1, 2, 3, 4))}</div>'
    out.append(ws("poem", "My Little Red Car", ["say", "colour", "circle"], "Read the poem together and do the actions. Then colour the car and circle how many wheels you can see.",
                  "Nazm mil kar parho aur actions karo. Phir gaari rang karo aur dekho kitne pahiye nazar aate hain.",
                  part(1, "Read & act it out", "Parho aur kar ke dikhao") + poem_card(lines, "Clap the rhythm: beep-beep, beep-beep!") +
                  actions(["🖐️ Steering wheel hands", "👃 Press nose: beep beep!", "🙌 Roll arms: wheels", "✋ Hand up: STOP", "👉 Point: GO"]) + act,
                  "Rhythm, rhyme, travel dua habit", answer="2 wheels can be seen (a real car has 4!)"))
    # 2 Traffic light
    lines = [("🔴", "Red says STOP — don't go, don't go!"), ("🟡", "Yellow says WAIT — slow, slow, slow."), ("🟢", "Green says GO — off we zoom,"), ("🚗", "Vroom, vroom, vroom… zoom, zoom, ZOOM!")]
    rows = circle_rows([("At <b style='color:#dc2626'>RED</b> we…", [("🛑", "stop"), ("🏃", "run")]), ("At <b style='color:#16a34a'>GREEN</b> we…", [("🧍", "stand"), ("🚗", "go")]),
                        ("At <b style='color:#ca8a04'>YELLOW</b> we…", [("🐢", "slow down"), ("🚀", "go fast")])], 34, "38mm")
    act = part(2, "Colour the lights: top RED, middle YELLOW, bottom GREEN. Then circle the right answer", "Batiyan rang karo, phir sahi jawab par daira") + \
        f'<div style="flex:1;min-height:0;display:grid;grid-template-columns:auto 1fr;gap:5mm;align-items:stretch"><div style="display:flex;align-items:center">{traffic_light_svg("72mm")}</div>{rows}</div>'
    out.append(ws("poem", "The Traffic Light Song", ["say", "colour", "circle"], "Sing the traffic light song. Hold up red, yellow or green paper and play “stop and go”!",
                  "Traffic light ka gaana gao. Laal, peela ya hara kaghaz dikha kar “ruko aur chalo” khelo!",
                  part(1, "Sing & play", "Gaao aur khelo") + poem_card(lines, "Say it faster and faster on the last line!") + act,
                  "Colours, road safety, following rules", answer="red–stop, green–go, yellow–slow down"))
    # 3 Five little cars
    lines = [("🚗", "Five little cars go zoom, zoom, zoom,"), ("🏠", "One drives home to its garage room."), ("🔢", "Four little cars go zoom, zoom, zoom…"),
             ("", ""), ("➖", "(…three, two, one…)"), ("🌙", "No little cars go zoom — all home! Goodnight, vroom!")]
    rws = "".join(f'<div class="crow" style="flex:1"><div style="flex:1;display:flex;gap:2mm">{"".join(E("🚗", 30) for _ in range(k))}</div><span class="fred" style="font-size:14px">How many?</span><div class="nbox" style="width:16mm;height:13mm"></div></div>' for k in (5, 4, 3, 2, 1))
    act = part(2, "Count the cars in each row and write the number", "Har qatar ki gaariyan gino aur number likho") + f'<div style="flex:1;display:flex;flex-direction:column;gap:2mm">{rws}</div>'
    out.append(ws("poem", "Five Little Cars", ["say", "count", "write"], "Say the counting poem with 5 toy cars. Take one car away each time. Then count and write.",
                  "5 khilona gaariyon ke saath nazm parho. Har baar aik gaari hatao. Phir gino aur likho.",
                  part(1, "Count down with toy cars", "Khilona gaariyon ke saath ulti ginti") + poem_card(lines, "Use 5 toy cars or 5 fingers!") + act,
                  "Counting backwards 5 → 1", answer="5, 4, 3, 2, 1"))
    # 4 Wheels on the car
    lines = [("⭕", "The wheels on the car go round and round,"), ("🏙️", "round and round, all through the town!"), ("🌧️", "The wipers on the car go swish, swish, swish…"),
             ("🔊", "The horn on the car goes beep, beep, beep…"), ("💡", "The lights on the car go blink, blink, blink…"), ("👨‍👩‍👦", "The family in the car says “Bismillah!”…")]
    wheel = '<svg viewBox="0 0 40 40" width="44"><circle cx="20" cy="20" r="17" fill="#374151"/><circle cx="20" cy="20" r="7" fill="#e5e7eb"/></svg>'
    left = [(wheel, "wheels"), ("🌧️", "wipers"), ("🔊", "horn"), ("💡", "lights")]
    right = [(f'<span class="fred" style="font-size:16px;color:var(--c)">{t}</span>', "") for t in shuf(["round & round", "swish swish", "beep beep", "blink blink"], 4)]
    act = part(2, "Match each car part to its sound", "Gaari ke hisse ko us ki awaaz se milao") + match_cols(left, right, 40, gap="40mm", tw="36mm")
    out.append(ws("poem", "The Wheels on the Car", ["say", "match"], "Sing to the tune of “The Wheels on the Bus” with actions. Then match each part to its sound.",
                  "“Wheels on the Bus” ki dhun par actions ke saath gaao. Phir har hisse ko us ki awaaz se milao.",
                  part(1, "Sing with actions", "Actions ke saath gaao") + poem_card(lines, "Tune: The Wheels on the Bus · add your own verse!") + act,
                  "Vocabulary, sounds, memory", answer="wheels–round & round, wipers–swish swish, horn–beep beep, lights–blink blink"))
    # 5 Allah made everything
    lines = [("☀️", "Who made the sun so big and bright?  Allah! Allah!"), ("🌙", "Who made the moon that shines at night?  Allah! Allah!"),
             ("🐦", "Who made the birds that fly so high?  Allah! Allah!"), ("☁️", "Who made the clouds up in the sky?  Allah! Allah!"),
             ("🧒", "Who made me and who made you?  Allah! Allah! — Yes, it's true!"), ("🤲", "SubhanAllah! Alhamdulillah!")]
    act = part(2, "Colour the sun and the moon. Then draw a bird and a cloud Allah made", "Suraj aur chaand rang karo, phir parinda aur badal banao") + \
        f'<div class="tile">{sun_moon_svg("40mm")}</div>' + draw_box("🎨 Draw a bird and a cloud here")
    out.append(ws("poem", "Who Made It? — Allah!", ["say", "colour", "draw"], "Ammi/Abbu asks each question. You shout the answer: “Allah! Allah!”",
                  "Ammi/Abbu sawal poochein, aap zor se jawab do: “Allah! Allah!”",
                  part(1, "Call & answer", "Sawal aur jawab") + poem_card(lines, "Parent sings the question, child sings the answer.") + act,
                  "Love for Allah the Creator, call-and-response"))
    # 6 Twinkle star
    lines = [("⭐", "Twinkle, twinkle, little star,"), ("🤲", "Allah made you — there you are!"), ("🌌", "Up above the world so high,"),
             ("✨", "Shining in the night-time sky."), ("⭐", "Twinkle, twinkle, little star,"), ("💚", "SubhanAllah! There you are!")]
    stars = "".join(star("21mm", "#ca8a04") for _ in range(10))
    act = part(2, "Colour exactly 5 stars yellow. Draw a moon in the sky", "Theek 5 sitare peele karo, aur chaand banao") + \
        f'<div style="flex:1;min-height:0;background:#1e3a8a;border-radius:4mm;display:grid;grid-template-columns:repeat(5,1fr);place-items:center;padding:3mm">{stars}</div>'
    out.append(ws("poem", "Twinkle, Little Star (Allah Made You)", ["say", "colour", "count"], "Sing softly at bedtime. Then colour 5 stars and draw a moon.",
                  "Sone se pehle aahista gaao. Phir 5 sitare rang karo aur chaand banao.",
                  part(1, "Sing at bedtime", "Sone se pehle gaao") + poem_card(lines, "Tune: Twinkle Twinkle Little Star") + act,
                  "Counting to 5, wonder at creation", answer="Any 5 stars coloured"))
    # 7 Machli jal ki rani (Urdu folk rhyme)
    lines = [("🐟", "مچھلی جل کی رانی ہے", "Machhli jal ki rani hai"), ("💧", "جیون اس کا پانی ہے", "Jeevan us ka paani hai"),
             ("✋", "ہاتھ لگاؤ ڈر جائے گی", "Haath lagao, dar jaye gi"), ("🫗", "باہر نکالو مر جائے گی", "Bahar nikalo, mar jaye gi")]
    fishes = "".join(E("🐟", 26) for _ in range(7))
    act = part(2, "Colour the big fish. Count the little fish and write the number", "Bari machhli rang karo; chhoti machhliyan gino") + \
        f'<div style="flex:1;min-height:0;display:flex;align-items:center">{fish_svg("100%", "62mm")}</div>' + \
        f'<div class="crow"><div style="flex:1;display:flex;gap:2mm;justify-content:center">{fishes}</div><div class="nbox" style="width:16mm;height:13mm"></div></div>'
    out.append(ws("poem", "Machhli Jal Ki Rani Hai (Urdu)", ["say", "colour", "count"], "Say this favourite Urdu rhyme with fish actions (swim with your hand!). Then colour and count.",
                  "Yeh mashhoor Urdu nazm haath se machhli tairate hue parho. Phir rang karo aur gino.",
                  part(1, "Urdu rhyme", "Urdu nazm") + poem_card(lines, urdu=True) + act,
                  "Urdu rhyme, counting to 7", answer="7 little fish · Lesson: Allah made water the home of fish — be kind to animals"))
    # 8 Lab pe aati hai dua (Allama Iqbal)
    lines = [("🤲", "لب پہ آتی ہے دعا بن کے تمنا میری", "Lab pe aati hai dua ban ke tamanna meri"),
             ("🕯️", "زندگی شمع کی صورت ہو خدایا میری", "Zindagi shama ki soorat ho Khudaya meri"),
             ("🌍", "دور دنیا کا مرے دم سے اندھیرا ہو جائے", "Door dunya ka mere dam se andhera ho jaye"),
             ("✨", "ہر جگہ میرے چمکنے سے اجالا ہو جائے", "Har jagah mere chamakne se ujala ho jaye"),
             ("💚", "میرے اللہ برائی سے بچانا مجھ کو", "Mere Allah! burai se bachana mujh ko"),
             ("🛤️", "نیک جو راہ ہو اس رہ پہ چلانا مجھ کو", "Naik jo raah ho, us rah pe chalana mujh ko")]
    act = part(2, "Colour the candle and its light. Tell Ammi your own dua — she writes it", "Shama rang karo; apni dua batao") + \
        f'<div style="flex:1;min-height:0;display:grid;grid-template-columns:auto 1fr;gap:5mm;align-items:center"><div>{candle_svg("56mm")}</div>' + \
        f'<div class="tile" style="align-items:stretch;padding:3mm 4mm;gap:2.5mm;font-size:13px"><b class="fred" style="color:var(--c)">My dua 🤲</b><div>Ya Allah, {write_line("70mm")}</div><div>{write_line("88mm")}</div><div>{write_line("88mm")}</div></div></div>'
    out.append(ws("poem", "Lab Pe Aati Hai Dua (Allama Iqbal)", ["say", "colour", "draw"], "Listen to this famous children's prayer-poem by Allama Iqbal. Say one line a day with Ammi.",
                  "Allama Iqbal ki mashhoor “Bachche ki Dua” suno. Roz Ammi ke saath aik misra parho.",
                  part(1, "Bachche ki Dua (selected lines)", "Chuni hui misray") + poem_card(lines, urdu=True) + act,
                  "Urdu poetry, making dua", tip="Many schools in Pakistan sing this in assembly — play a recording and sing along."))
    return out


# ================================================================ STORIES
def _fpage(sec, title, sub, body, icon=None):
    label, c, s, ic, _, _ = WSEC[sec]
    return {"sec": sec, "html": f'''<section class="page ws" style="--c:{c};--s:{s}">
<div class="wsh"><div class="ic em">{icon or ic}</div><div><div class="tag">{label}</div><h2>{title}</h2><div style="font-size:11.5px;color:#374151">{sub}</div></div></div>
{body}<div class="ft"><span class="il">⭐ Cars, Poems & Stories Book for {CHILD}</span><span class="pn">{{PN}}</span></div></section>'''}


def story_page(title, panels, lesson, extra=""):
    cells = "".join(f'''<div class="tile" style="justify-content:flex-start;align-items:stretch;padding:2.5mm 3.5mm;gap:1.5mm">
<div style="display:flex;justify-content:space-between;align-items:center"><span class="part"><span class="n">{i}</span></span><span class="em" style="font-size:40px;letter-spacing:2px">{e}</span></div>
<div class="fred" style="font-size:15px;line-height:1.35;font-weight:500">{t}</div></div>''' for i, (e, t) in enumerate(panels, 1))
    body = f'''<div class="wsi"><div class="act"><span class="em">👂</span><b>Listen</b></div><div><div class="en">Ammi/Abbu reads the story with fun voices. Point to the pictures. Stop and ask: “What happens next?”</div>
<div class="ur">Ammi/Abbu mazedar awaazon mein kahani sunayein, tasveeron par ungli rakhein aur poochein: “Ab kya hoga?”</div></div></div>
<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:3mm">{cells}</div>
<div class="tile" style="flex-direction:row;gap:4mm;background:linear-gradient(90deg,#dcfce7,#fff);border-color:#16a34a;padding:2.5mm 4mm">{E("🌟", 34)}<div><div class="fred" style="font-size:15px;color:#15803d">Lesson</div><div style="font-size:13px">{lesson}</div></div></div>{extra}'''
    return _fpage("story", title, "A story to read together — the activity is on the next page.", body, "📖")


TRAVEL_DUA = ('<div class="tile" style="background:var(--s);border-color:var(--c);padding:2mm 4mm"><div class="fred" style="font-size:13px;color:var(--c)">🚗 Dua when we sit in the car / ride</div>'
              f'<div>{U("سُبْحَانَ الَّذِي سَخَّرَ لَنَا هَٰذَا وَمَا كُنَّا لَهُ مُقْرِنِينَ وَإِنَّا إِلَىٰ رَبِّنَا لَمُنْقَلِبُونَ", 21)}</div>'
              '<div style="font-size:10.5px;font-style:italic;text-align:center">Subhanalladhi sakhkhara lana hadha wa ma kunna lahu muqrinin, wa inna ila Rabbina lamunqalibun — Glory to Allah who made this ride easy for us… (Az-Zukhruf 43:13–14)</div></div>')


def story_sheets():
    out = []
    # Story 1
    out.append(story_page("Muhammad's Little Red Car", [
        ("🧒🚗", "Muhammad had a shiny little <b>red car</b>. Every morning he said <b>“Bismillah!”</b> and drove it along the carpet road. Vroom!"),
        ("🚦🛑", "At the corner there was a traffic light. <b>Red</b> — Muhammad stopped. <b>Green</b> — vroom, he went!"),
        ("🚙😢", "One day his friend <b>Ahmed’s blue car</b> got stuck in the sand box. Ahmed was very sad."),
        ("🤝💪", "Muhammad pushed and Ahmed pulled… one, two, THREE! The car came out! “<b>JazakAllah!</b>” said Ahmed."),
        ("🏁😊", "They drove to the park together and <b>took turns</b> to be first. Sharing is fun!"),
        ("🌙🏠", "At night Muhammad parked his car and said, “<b>Alhamdulillah</b> for a happy day!”")],
        "Allah loves people who help others. Say Bismillah before you start, take turns, and thank Allah at the end of the day.", TRAVEL_DUA))
    seq = shuf([("🚗", "Bismillah, drive"), ("🚦", "stop at red"), ("🤝", "help Ahmed"), ("🌙", "Alhamdulillah")], 7)
    body = part(1, "Put the story in order: write 1, 2, 3, 4", "Kahani ki tarteeb do") + order_cards(seq, 4, 52) + \
        part(2, "Circle the right answer", "Sahi jawab par daira") + circle_rows([
            ("What colour was Muhammad's car?", [("🚗", "red"), ("🚙", "blue"), ("🚕", "yellow")]),
            ("What did he say before driving?", [("🤲", "Bismillah"), ("😴", "Goodnight"), ("👋", "Bye-bye")]),
            ("Whose car got stuck?", [("👦", "Ahmed's"), ("👵", "Nani's"), ("👮", "police")])], 40, "56mm") + \
        part(3, "Draw your own car and give it a name", "Apni gaari banao aur naam rakho") + draw_box("My car's name: ____________")
    out.append(ws("story", "Story Fun: Little Red Car", ["order", "circle", "draw"], "Remember the story? Number the pictures in order, answer the questions, then draw your own car.",
                  "Kahani yaad hai? Tasveeron par tarteeb ke number likho, sawalon ke jawab do, phir apni gaari banao.", body, "Listening, sequencing, recall",
                  answer="Order: " + ", ".join(str(["🚗", "🚦", "🤝", "🌙"].index(x[0]) + 1) for x in seq) + " (left→right) · red · Bismillah · Ahmed's"))
    # Story 2
    out.append(story_page("Make Way for the Ambulance!", [
        ("👨‍👦🚗", "Abbu and Muhammad were driving to <b>Nani’s house</b>. They read the dua for travelling together."),
        ("🚑🔊", "Suddenly — <b>wee-woo! wee-woo!</b> — a white ambulance was coming fast with flashing lights."),
        ("❓🧒", "“Why is it so fast, Abbu?” “Someone is <b>sick</b>. The ambulance is taking them to the <b>hospital</b>.”"),
        ("🚗➡️", "All the cars <b>moved to the side</b> to make way. Abbu moved too. The ambulance zoomed past."),
        ("🤲💚", "Muhammad made dua: “<b>Ya Allah, make the sick person well.</b>” Abbu smiled: “MashaAllah!”"),
        ("👵🏡", "At Nani’s house Muhammad said: “We helped the ambulance today!” Nani gave him a big hug.")],
        "Always make way for helpers like ambulances and fire trucks. When someone is sick, make dua for them."))
    left = [("🚑", "ambulance"), ("🚒", "fire truck"), ("🚌", "school bus"), ("🚜", "tractor")]
    right = shuf([("🏥", "hospital"), ("🔥", "fire"), ("🏫", "school"), ("🌾", "farm")], 3)
    body = part(1, "Where does each helper go? Draw a line", "Har madadgar kahan jata hai?") + match_cols(left, right, 44, gap="44mm") + \
        part(2, "What did Muhammad do for the sick person? Circle it", "Muhammad ne bemaar ke liye kya kiya?") + \
        circle_rows([("He…", [("🤲", "made dua"), ("📺", "watched TV"), ("😴", "slept")])], 42, "20mm") + \
        part(3, "Draw an ambulance with its flashing lights", "Ambulance banao") + draw_box("🚑 wee-woo!")
    out.append(ws("story", "Story Fun: Ambulance Helpers", ["match", "circle"], "Match each helper vehicle to where it goes. Then circle what Muhammad did.",
                  "Har madadgar gaari ko us ki jagah se milao. Phir batao Muhammad ne kya kiya.", body, "Community helpers, empathy, dua",
                  answer="ambulance–hospital, fire truck–fire, school bus–school, tractor–farm · made dua"))
    # Story 3
    out.append(story_page("The Bus That Waited", [
        ("🚌☀️", "Every morning a big <b>yellow bus</b> came to the bus stop near Muhammad’s house."),
        ("🧒🧒🧒", "The children stood in a <b>line</b>. Muhammad waited for his turn — no pushing!"),
        ("🎒👧", "A little girl dropped her bag. Muhammad <b>picked it up</b> and gave it back. She smiled."),
        ("👨‍✈️🤝", "The driver, Uncle Hamid, said “<b>Assalamu Alaikum!</b>” Muhammad answered, “Wa Alaikum Assalam!”"),
        ("👴⏳", "An old Dada climbed the steps very slowly. The bus <b>waited</b>. Everyone was patient."),
        ("💚😊", "Muhammad said: “<b>Sabr</b> (patience) is beautiful!” and the bus went off — beep beep!")],
        "Wait for your turn, help others, greet with Salam and be patient — Allah is with those who are patient."))
    items = [("🧍", "Waiting in line"), ("🤜", "Pushing to be first"), ("🎒", "Helping pick up a bag"), ("🤝", "Saying Salam to the driver"), ("😤", "Shouting at Dada to hurry"), ("💺", "Sitting nicely in my seat")]
    body = part(1, "Good bus manners? Tick ✔ or ✖", "Bus ke achhe adaab?") + yes_no(items, 2, 40) + \
        part(2, "Colour the bus yellow and count its windows", "Bus peeli karo aur khirkiyan gino") + \
        f'<div class="crow" style="background:#fff"><div style="flex:1">{bus_svg("100%", "40mm")}</div><span class="fred">Windows:</span><div class="nbox" style="width:16mm;height:13mm"></div></div>'
    out.append(ws("story", "Story Fun: Bus Manners", ["tick", "colour", "count"], "Which are good manners on the bus? Tick or cross. Then colour the bus and count the windows.",
                  "Bus mein kaunse adaab achhe hain? ✔ ya ✖. Phir bus rang karo aur khirkiyan gino.", body, "Manners, patience, counting",
                  answer="✔ line, ✖ pushing, ✔ helping, ✔ Salam, ✖ shouting, ✔ sitting nicely · 6 windows (5 side + 1 front)"))
    return out


# ================================================================ CAR CLUB
def car_sheets():
    out = []
    key = "".join(f'<div style="display:flex;align-items:center;gap:2mm"><span class="fred" style="font-size:22px;color:#dc2626">{n}</span>{E("➡️", 15)}<div style="width:11mm;height:11mm;border-radius:50%;background:{c};border:2px solid #475569"></div><span class="fred">{t}</span></div>'
                  for n, c, t in [(1, "#ef4444", "red"), (2, "#38bdf8", "blue"), (3, "#111827", "black"), (4, "#facc15", "yellow")])
    body = part(1, "Colour key", "Rangon ki chaabi") + f'<div style="display:flex;justify-content:space-around;background:#fff;border-radius:4mm;padding:2mm">{key}</div>' + \
        part(2, "Colour each part by its number", "Number ke mutabiq rang karo") + f'<div style="flex:1;min-height:0;display:flex;align-items:center;background:#fff;border-radius:4mm;padding:2mm">{car_svg("100%", "110mm", numbered=True)}</div>' + \
        part(3, "Draw a road under the car and a sun in the sky ☀️", "Gaari ke neeche sarak aur upar suraj banao")
    out.append(ws("car", "Colour My Car by Number", ["colour", "count"], "Find each number on the car. Use the colour from the key: 1 red, 2 blue, 3 black, 4 yellow.",
                  "Gaari par har number dhoondo aur chaabi wala rang bharo: 1 laal, 2 neela, 3 kaala, 4 peela.", body, "Number recognition, following a key"))
    # vehicle words
    rows = ""
    for e, w in [("🚗", "car"), ("🚌", "bus"), ("🚐", "van"), ("🚕", "taxi")]:
        rows += f'<div style="display:flex;align-items:center;gap:3mm">{E(e, 40)}<div style="flex:1">{trace_row(w, 3, 54)}</div></div>'
    body = part(1, "Say the word, then trace it 3 times", "Lafz bolo aur 3 baar trace karo") + f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-around">{rows}</div>' + \
        part(2, "Which word starts with C? Circle it", "Kaunsa lafz C se shuru hota hai?") + \
        circle_rows([("Starts with <b>c</b>…", [("🚗", "car"), ("🚌", "bus"), ("🚐", "van")])], 40, "40mm") + \
        part(3, "Draw your favourite vehicle and write its first letter", "Pasandeeda gaari banao") + draw_box("")
    out.append(ws("car", "Vehicle Words", ["trace", "say", "circle"], "Read each vehicle word with Ammi. Trace the words carefully on the lines.",
                  "Ammi ke saath har gaari ka naam parho. Lakeeron par aahista trace karo.", body, "Early writing, phonics c/b/v/t", answer="car"))
    # roads
    def road(d, a, b):
        return (f'<div style="display:flex;align-items:center;gap:2mm;flex:1">{E(a, 36)}<svg viewBox="0 0 600 90" style="flex:1;height:100%" preserveAspectRatio="none">'
                f'<path d="{d}" fill="none" stroke="#9ca3af" stroke-width="34" stroke-linecap="round" vector-effect="non-scaling-stroke"/>'
                f'<path d="{d}" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="10 9" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>{E(b, 36)}</div>')
    body = part(1, "Drive each car to its place — trace the white dashed line in the middle of the road", "Sarak ke beech ki safaid lakeer par chalo") + \
        f'<div style="flex:1;display:flex;flex-direction:column;gap:2mm;background:#f0fdf4;border-radius:4mm;padding:2mm 3mm">' + \
        road("M10 45 H590", "🚗", "🏠") + road("M10 45 Q85 0 160 45 T310 45 T460 45 T590 45", "🚌", "🏫") + \
        road("M10 70 L80 20 L150 70 L220 20 L290 70 L360 20 L430 70 L500 20 L590 45", "🚕", "🕌") + \
        road("M10 45 C60 -10 110 100 160 45 S260 -10 310 45 S410 100 460 45 S560 -10 590 45", "🚑", "🏥") + "</div>"
    out.append(ws("car", "Drive on the Road", ["trace", "maze"], "Each car needs to reach its place. Trace the dashed line down the middle of each road without leaving the road!",
                  "Har gaari ko us ki jagah pohnchao. Sarak se bahar nikle baghair beech ki lakeer trace karo!", body, "Pencil control: straight, wavy, zigzag, curvy lines"))
    # graph
    r = random.Random(4)
    scene_items = ["🚗"] * 5 + ["🚌"] * 3 + ["🚲"] * 4 + ["🚕"] * 2
    r.shuffle(scene_items)
    scene = "".join(f'<span class="em" style="position:absolute;left:{6 + (i % 7) * 13 + r.randint(-2, 2)}%;top:{8 + (i // 7) * 46 + r.randint(0, 10)}%;font-size:40px">{e}</span>' for i, e in enumerate(scene_items))
    graph = "".join(f'<div class="crow" style="gap:2mm">{E(e, 30)}{"".join('<div style="width:13mm;height:11mm;border:2px solid #fca5a5;border-radius:2mm;background:#fff"></div>' for _ in range(6))}<span class="fred" style="margin-left:auto">=</span><div class="nbox" style="width:14mm;height:11mm"></div></div>' for e in ["🚗", "🚌", "🚲", "🚕"])
    body = part(1, "Look at the busy road. Count each vehicle", "Masroof sarak dekho aur har gaari gino") + \
        f'<div style="position:relative;height:52mm;background:repeating-linear-gradient(0deg,#e5e7eb 0 22mm,#fff 22mm 26mm);border-radius:4mm;border:2.5px solid #9ca3af">{scene}</div>' + \
        part(2, "Colour one box for each one you count, then write the number", "Har gaari ke liye aik dabba rang karo") + f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-around;gap:2mm">{graph}</div>'
    out.append(ws("car", "Count the Traffic (Picture Graph)", ["count", "colour", "write"], "Count the cars, buses, bicycles and taxis. Colour one box for each, like a tower!",
                  "Cars, buses, cycles aur taxis gino. Har aik ke liye aik dabba rang karo — minar ki tarah!", body, "Counting, first picture graph",
                  answer="cars 5 · buses 3 · bicycles 4 · taxis 2 (most = cars)"))
    # land water air
    items = shuf([("🚗", "car"), ("🚌", "bus"), ("🚲", "bicycle"), ("⛵", "sailboat"), ("🚢", "ship"), ("🚤", "speedboat"), ("✈️", "plane"), ("🚁", "helicopter"), ("🚀", "rocket")], 9)
    body = part(1, "Cut out the vehicles. Where do they go — land, water or air?", "Zameen, paani ya hawa?") + \
        paste_boxes([("🛣️", "Land", "Zameen"), ("🌊", "Water", "Paani"), ("☁️", "Air", "Hawa")]) + cut_strip(items, 32, "24mm")
    out.append(ws("car", "Land, Water or Air? (Cut & Paste)", ["cut", "say"], "Cut out each picture. Does it go on land, on water or in the air? Paste it in the right box.",
                  "Har tasveer kaato. Zameen par chalti hai, paani mein ya hawa mein? Sahi dabbe mein chipkao.", body, "Sorting transport",
                  answer="Land: car, bus, bicycle · Water: sailboat, ship, speedboat · Air: plane, helicopter, rocket"))
    # car park
    bays = "".join(f'<div style="border:3px dashed #64748b;border-top:none;border-radius:0 0 4mm 4mm;background:#f1f5f9;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:2mm"><div class="pill" style="font-size:16px;padding:.5mm 4mm">P {n}</div><div class="ru" style="font-size:10px">paste here</div></div>' for n in range(1, 7))
    cars = shuf(list(range(1, 7)), 11)
    cut = '<div class="cuts"><div class="note" style="margin-bottom:1mm">✂️ <b>Cut out</b> the cars. Count the dots on each car and park it in the bay with the same number.</div><div style="display:flex;padding-left:2px">' + \
        "".join(f'<div class="cuti" style="height:30mm">{E("🚗", 40)}<div style="font-size:16px;letter-spacing:1px;color:#dc2626">{"●" * k}</div></div>' for k in cars) + "</div></div>"
    body = part(1, "Park each car in the right bay", "Har gaari ko sahi jagah park karo") + \
        f'<div style="flex:1;display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:1fr;gap:4mm 3mm;background:#d1d5db;border-radius:4mm;padding:4mm">{bays}</div>' + cut
    out.append(ws("car", "Car Park: Count & Park", ["count", "cut"], "Each car has dots. Count them! Cut out the car and paste it in the parking bay with that number.",
                  "Har gaari par dots hain. Gino! Gaari kaat kar usi number wali parking mein chipkao.", body, "Counting 1–6, number matching",
                  answer="Cars with " + ", ".join(f"{k} dots → P{k}" for k in sorted(cars))))
    # patterns
    pats = [("🚗🚌🚗🚌🚗🚌", "🚗🚌", "AB"), ("🚲🚲🚕🚲🚲🚕", "🚲🚲", "AAB"), ("🚑🚒🚓🚑🚒🚓", "🚑🚒", "ABC"), ("🔴🟢🔴🟢🔴🟢", "🔴🟢", "AB")]
    rows = "".join(f'<div class="crow" style="flex:1"><span class="pill">{k}</span>{E(p, 32, "letter-spacing:3px")}<span style="flex:1"></span><div class="nbox" style="width:18mm;height:18mm;border-style:dashed"></div><div class="nbox" style="width:18mm;height:18mm;border-style:dashed"></div></div>' for p, a, k in pats)
    body = part(1, "Say the pattern: “car, bus, car, bus…”. Draw what comes next", "Pattern bolo aur agla banao") + f'<div style="flex:1;display:flex;flex-direction:column;gap:3mm">{rows}</div>'
    out.append(ws("car", "Vehicle Patterns", ["say", "draw"], "Read each traffic pattern aloud. What comes next? Draw (or write the first letter of) the next two.",
                  "Har pattern zor se parho. Agla kya aayega? Agli do cheezein banao.", body, "Patterns AB, AAB, ABC", answer=" · ".join(a for _, a, _ in pats)))
    # maze
    body = part(1, "Drive to Nani's house! Draw a line along the road", "Nani ke ghar tak rasta banao") + \
        f'<div style="flex:1;min-height:0;display:flex;justify-content:center;background:#fff;border-radius:4mm;padding:2mm">{maze(77, 7, 7, "🚗", "🏡")}</div>' + \
        '<div class="note center">Before driving say the travel dua 🤲 — and when you arrive: <b>“Assalamu Alaikum, Nani!”</b> 👵</div>'
    out.append(ws("car", "Maze: Drive to Nani's House", ["maze", "trace"], "Start at the car. Find the way through the streets to Nani's house without crossing a wall.",
                  "Gaari se shuru karo. Deewar paar kiye baghair Nani ke ghar ka rasta dhoondo.", body, "Planning, pencil control"))
    # sizes
    def size_row(e, seed):
        order = shuf([1, 2, 3], seed)
        cells = "".join(f'<div class="tile" style="flex:1;justify-content:flex-end;padding:2mm">{E(e, [34, 58, 84][k - 1])}<div class="nbox" style="margin-top:2mm"></div></div>' for k in order)
        return f'<div style="flex:1;display:flex;gap:3mm">{cells}</div>', ", ".join(str(k) for k in order)
    rs = [size_row(e, i + 3) for i, e in enumerate(["🚗", "🚌", "🚚"])]
    body = part(1, "Write 1 under the SMALL one, 2 under the MIDDLE one, 3 under the BIG one", "Chhota = 1, darmiyana = 2, bara = 3") + \
        f'<div style="flex:1;display:flex;flex-direction:column;gap:3mm">{"".join(r[0] for r in rs)}</div>'
    out.append(ws("car", "Small, Bigger, Biggest", ["order", "write"], "Look at the size of each vehicle. Number them from smallest (1) to biggest (3).",
                  "Har gaari ka size dekho. Sab se chhoti 1, darmiyani 2, sab se bari 3.", body, "Comparing size, ordering",
                  answer=" | ".join(f"row {i + 1}: {r[1]}" for i, r in enumerate(rs))))
    # shadows
    items = [("🚗", "car"), ("🚌", "bus"), ("🚲", "bicycle"), ("🚁", "helicopter"), ("🚜", "tractor"), ("🚀", "rocket")]
    left = items
    right = [(f'<span class="em" style="font-size:42px;filter:brightness(0);opacity:.85">{e}</span>', "?") for e, _ in shuf(items, 21)]
    body = part(1, "Draw a line from each vehicle to its shadow", "Har gaari ko us ke saaye se milao") + match_cols(left, right, 42)
    out.append(ws("car", "Vehicle Shadows", ["match"], "Look carefully at each shape. Which shadow belongs to which vehicle?",
                  "Ghaur se dekho. Kaunsa saaya kis gaari ka hai?", body, "Visual matching", answer="Each vehicle to its own shadow"))
    # road safety
    items = [("💺", "Wearing my seat belt"), ("🙋", "Head out of the car window"), ("🤝", "Holding hands to cross the road"), ("⚽", "Playing football on the road"),
             ("👀", "Looking left and right before crossing"), ("🏃", "Running across when a car is coming"), ("🚦", "Waiting for the green man"), ("⛑️", "Wearing a helmet on my bike")]
    body = part(1, "Is it SAFE? Tick ✔ or ✖", "Mehfooz hai ya nahi?") + yes_no(items, 2, 40)
    out.append(ws("car", "Road Safety Star", ["tick", "say"], "Listen to each one. Is it a safe thing to do on the road or in the car? Tick ✔ or ✖.",
                  "Har aik suno. Sarak par ya gaari mein yeh mehfooz hai? ✔ ya ✖ lagao.", body, "Road safety",
                  answer="✔ seat belt, ✖ head out, ✔ hold hands, ✖ football on road, ✔ look left-right, ✖ running, ✔ wait, ✔ helmet"))
    # dream car
    body = part(1, "Design your dream car! Colour it, add stripes, stars, a driver and a name", "Apni khwabon ki gaari banao!") + \
        f'<div style="flex:1;min-height:0;display:flex;align-items:center;background:#fff;border-radius:4mm;padding:3mm">{car_svg("100%", "105mm")}</div>' + \
        f'<div class="tile" style="align-items:stretch;padding:3mm 5mm;gap:2.5mm;font-size:14px"><div>🚗 My car is called {write_line("70mm")}</div><div>🎨 Its colour is {write_line("76mm")}</div><div>🧭 I will drive it to {write_line("72mm")}</div></div>'
    out.append(ws("car", "My Dream Car", ["colour", "draw", "say"], "Make this car yours! Decorate it any way you like. Tell Ammi about it — she writes your answers.",
                  "Yeh gaari apni banao! Jaise chaho sajao. Ammi ko batao — woh jawab likhein.", body, "Creativity, speaking"))
    return out


# ================================================================ CUT, PASTE & MATCH (from the parent's sample sheets)
def cut_sheets():
    out = []
    objs = ["🚗", "🦆", "☕", "🧸", "🍎", "⚽", "⭐", "🌸"]
    right = shuf(objs, 5)
    out.append(ws("cut", "Match the Same Object", ["match"], "Look at the pictures on the left and right. Draw a line to match the same object.",
                  "Baayen aur daayen tasveerein dekho. Ek jaisi cheezon ko lakeer se milao.",
                  part(1, "Draw a line between the twins", "Ek jaisi tasveerein milao") + color_match(objs, right, 44, "19.5mm"), "Visual matching",
                  answer="car–car, duck–duck, cup–cup, teddy–teddy, apple–apple, ball–ball, star–star, flower–flower"))
    veh = ["🚲", "🚑", "🚁", "🚌", "🚗"]
    out.append(ws("cut", "Match the Similar Vehicles", ["match", "say"], "Say each vehicle's name. Then draw a line to the same vehicle on the other side.",
                  "Har gaari ka naam bolo. Phir doosri taraf wali usi gaari se lakeer milao.",
                  part(1, "Match the vehicles", "Gaariyan milao") + color_match(veh, shuf(veh, 8), 58, "30mm"), "Vehicle names, matching",
                  answer="bicycle, ambulance, helicopter, bus, car — each to its twin"))
    nums = shuf(list(range(1, 11)), 13)
    cut = '<div class="cuts"><div class="note" style="margin-bottom:1.5mm">✂️ Cut out the number circles and paste them in order on the caterpillar: 1 next to the head, then 2, 3… up to 10!</div>' + \
        '<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:3mm;justify-items:center">' + "".join(
            f'<div style="width:24mm;height:24mm;border-radius:50%;border:2.5px dashed #475569;background:{PAL[n % 8][1]};display:grid;place-items:center"><span class="fred" style="font-size:34px;color:{PAL[n % 8][0]}">{n}</span></div>' for n in nums) + "</div></div>"
    out.append(ws("cut", "Number Caterpillar 1–10", ["cut", "count", "order"], "Help the caterpillar grow! Cut out the numbers and paste them on its body from 1 to 10.",
                  "Sundi ko bara karo! Number kaat kar us ke jism par 1 se 10 tak tarteeb se chipkao.",
                  part(1, "Paste 1 to 10 in order", "1 se 10 tak tarteeb se chipkao") + f'<div style="flex:1;min-height:0;background:#fff;border-radius:4mm;padding:2mm">{caterpillar_svg()}</div>' + cut,
                  "Number order 1–10", answer="1 next to the head, then 2…10 along the body (tiny grey numbers show the place)"))
    food = shuf([("🍗", "chicken"), ("🥦", "broccoli"), ("🍚", "rice"), ("🍎", "apple"), ("🥛", "milk")], 6)
    out.append(ws("cut", "My Healthy Plate", ["cut", "say"], "Cut out the food and paste each one on its matching dashed shape on the plate. Say Bismillah before eating!",
                  "Khana kaat kar plate par usi shakal par chipkao. Khane se pehle Bismillah kehna na bhoolna!",
                  part(1, "Fill the plate", "Plate bharo") + f'<div style="flex:1;min-height:0;background:#fff;border-radius:4mm;padding:2mm">{plate_svg()}</div>' + cut_strip(food, 44, "32mm"),
                  "Healthy food, matching shapes", answer="chicken, broccoli, rice, apple on the plate · milk in the glass"))
    parts = shuf([("👀", "eyes"), ("👂", "ear"), ("👂", "ear"), ("👃", "nose"), ("👄", "mouth"), ("✋", "hand"), ("✋", "hand"), ("🦶", "foot"), ("🦶", "foot")], 2)
    out.append(ws("cut", "Build My Body", ["cut", "say"], "Cut out the body parts. Paste them on the dashed places. Name each part as you paste it!",
                  "Jism ke hisse kaat kar dotted jagah par chipkao. Chipkate hue naam bolo!",
                  part(1, "Who is this? Finish the boy!", "Bachche ko mukammal karo") + f'<div style="flex:1;min-height:0;background:#fff;border-radius:4mm;padding:2mm">{body_svg()}</div>' + cut_strip(parts, 30, "22mm"),
                  "Body parts vocabulary", answer="eyes, nose, mouth on the face · ears on the sides · hands on the arms · feet under the legs"))
    cols = [("circle", "#ec4899", "CIRCLE"), ("square", "#eab308", "SQUARE"), ("triangle", "#22c55e", "TRIANGLE"), ("rectangle", "#3b82f6", "RECTANGLE")]
    head = '<div style="flex:1;display:grid;grid-template-columns:repeat(4,1fr);gap:3mm">' + "".join(
        f'<div style="border:2.5px solid {c};border-radius:4mm;background:#fff;display:flex;flex-direction:column;align-items:center;padding:2mm">{shape_svg(k, 46, False, fill=c, stroke=c)}<div class="fred" style="color:{c};font-size:14px">{n}</div></div>' for k, c, n in cols) + "</div>"
    items = [("⚽", "ball"), ("🍊", "orange"), ("🍪", "cookie"), ("🕐", "clock"), ("🍩", "donut"), ("🎁", "gift"), ("🪟", "window"), ("🎲", "dice"), ("🧇", "waffle"),
             ("🍕", "pizza"), ("⚠️", "sign"), ("🍉", "melon slice"), ("🧀", "cheese"), ("📺", "TV"), ("🚪", "door"), ("📗", "book"), ("📱", "phone"), ("🍫", "chocolate")]
    grid = '<div class="cuts"><div class="note" style="margin-bottom:1mm">✂️ Cut along the dashed lines and paste each picture under its shape.</div><div style="display:grid;grid-template-columns:repeat(6,1fr);border-top:2px dashed #64748b;border-left:2px dashed #64748b">' + \
        "".join(f'<div style="border-right:2px dashed #64748b;border-bottom:2px dashed #64748b;height:21mm;display:flex;flex-direction:column;align-items:center;justify-content:center;background:#fff">{E(e, 30)}<div class="lab" style="font-size:10px">{l}</div></div>' for e, l in shuf(items, 9)) + "</div></div>"
    out.append(ws("cut", "Cut, Sort & Paste Shapes", ["cut", "say"], "What shape is each thing? Cut the pictures and paste them in the correct shape column.",
                  "Har cheez ki shakal kya hai? Tasveerein kaat kar sahi column mein chipkao.", part(1, "Sort by shape", "Shakal ke mutabiq alag karo") + head + grid,
                  "Shapes in real life", answer="Circle: ball, orange, cookie, clock, donut · Square: gift, window, dice, waffle · Triangle: pizza, sign, melon slice, cheese · Rectangle: TV, door, book, phone, chocolate"))
    tgt = puzzle_target(HOUSE, "0 0 225 160", 128, '<rect x="0" y="152" width="225" height="8" fill="#86efac"/>')
    out.append(ws("cut", "Build a House with Shapes", ["cut", "say"], "Cut out the coloured shapes. Paste each one on the dashed shape that is the same size. Name the shapes!",
                  "Rangeen shaklein kaato aur usi size ki dotted shakal par chipkao. Shaklon ke naam bolo!",
                  part(1, "Paste here", "Yahan chipkao") + f'<div class="tile" style="padding:2mm">{tgt}</div>' + part(2, "✂️ Cut out these shapes", "Yeh shaklein kaato") +
                  f'<div class="tile cuts" style="flex:1;border-top:2.5px dashed #64748b">{puzzle_pieces(HOUSE, 0.57)}</div>',
                  "Shapes: triangle, square, rectangle, circle", answer="roof = triangle, house = square, door = rectangle, windows = squares, sun & tree top = circles, trunk = rectangle"))
    tgt = puzzle_target(CAR, "0 0 220 120", 132, '<rect x="0" y="113" width="220" height="7" fill="#9ca3af"/>')
    out.append(ws("cut", "Build a Car with Shapes", ["cut", "say"], "Cut out the shapes and build a car! Match each shape to its dashed outline. Beep beep!",
                  "Shaklein kaat kar gaari banao! Har shakal ko us ki dotted lakeer par chipkao. Beep beep!",
                  part(1, "Paste here", "Yahan chipkao") + f'<div class="tile" style="padding:2mm">{tgt}</div>' + part(2, "✂️ Cut out these shapes", "Yeh shaklein kaato") +
                  f'<div class="tile cuts" style="flex:1;border-top:2.5px dashed #64748b">{puzzle_pieces(CAR, 0.6)}</div>',
                  "Shapes: rectangle, trapezoid, square, circle", answer="body = long rectangle, top = trapezoid, windows = 2 squares, wheels = 2 big circles, light = small circle"))
    things = ["🎒", "✏️", "📏", "🖍️", "📚"]
    left = [E(e, 66) for e in things]
    right = [E(e, 28) for e in shuf(things, 3)]
    out.append(ws("cut", "Big & Small Matching", ["match", "say"], "Each school thing has a BIG picture and a small picture. Draw a line to match big with small.",
                  "Har cheez ki aik bari aur aik chhoti tasveer hai. Bari ko chhoti se milao.",
                  part(1, "Match big to small", "Bari ko chhoti se milao") + color_match(left, right, 40, "29mm"), "Size and object matching",
                  answer="bag–bag, pencil–pencil, ruler–ruler, crayon–crayon, books–books"))
    order = shuf([1, 2, 3, 4, 5], 6)
    left = [hand_svg(n, "21mm") for n in order]
    right = [f'<span class="fred" style="font-size:54px;color:{PAL[n][0]}">{n}</span>' for n in range(1, 6)]
    out.append(ws("cut", "Finger Counting", ["count", "match"], "Count the fingers that are standing up. Draw a line to the matching number. Now show it with YOUR hand!",
                  "Khari ungliyan gino aur sahi number se milao. Ab apne haath se dikhao!",
                  part(1, "How many fingers?", "Kitni ungliyan?") + color_match(left, right, 40, "31mm"), "Counting 1–5, number matching",
                  answer="Hands (top to bottom): " + ", ".join(str(n) for n in order)))
    # super review
    abc = '<div style="display:grid;grid-template-columns:auto auto 1fr auto auto;gap:1.5mm 2mm;align-items:center;margin-top:1mm">' + "".join(
        f'<span class="fred" style="font-size:22px">{L}</span><span class="mdot"></span><span></span><span class="mdot"></span><span class="fred" style="font-size:22px">{l}</span>' for L, l in zip("ABCD", "cadb")) + "</div>"
    numo = "".join(f'<div style="display:flex;gap:1.5mm;justify-content:center">{"".join((f"<div class=tile style=width:12mm;height:12mm;padding:0><span class=fred style=font-size:16px>{k}</span></div>" if k not in miss else "<div class=nbox style=width:12mm;height:12mm></div>") for k in rng)}</div>'
                   for rng, miss in [(range(1, 6), {2, 4}), (range(6, 11), {7, 9})]).replace("width:12mm;height:12mm", "width:9mm;height:10mm")
    cnt = "".join(f'<div style="display:flex;align-items:center;gap:2mm;margin:.8mm 0"><div style="flex:1">{E(e * k, 15)}</div><div class="nbox" style="width:10mm;height:9mm"></div></div>' for e, k in [("⭐", 4), ("🍎", 3), ("🦋", 5), ("🚗", 2)])
    add = "".join(f'<div style="display:flex;align-items:center;gap:1.5mm;justify-content:center;margin:.8mm 0">{E(a, 18)}<b>+</b>{E(b, 18)}<b>=</b><div class="nbox" style="width:10mm;height:9mm"></div></div>' for a, b in [("🍎", "🍎🍎"), ("🚗🚗", "🚗"), ("⭐⭐", "⭐⭐")])
    colo = "".join(f'<div class="center">{shape_svg(k, 34, False, sw=4)}<div class="lab" style="color:{c}">{n}</div></div>' for k, n, c in [("circle", "red", "#dc2626"), ("heart", "pink", "#db2777"), ("star", "yellow", "#ca8a04"), ("square", "blue", "#2563eb")])
    boxes = [("1. Alphabet Match", abc), ("2. Number Order", f'<div style="display:flex;flex-direction:column;gap:2mm;justify-content:center;height:100%">{numo}</div>'), ("3. Count & Write", cnt),
             ("4. Add with Pictures", add), ("5. Colours", f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:2mm">{colo}</div>'), ("6. Drawing Time", '<div class="note">Draw your favourite vehicle!</div>')]
    grid = '<div style="flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr 1fr;grid-template-rows:1fr 1fr;gap:3mm">' + "".join(
        f'<div style="border:2.5px dashed {PAL[i * 2 % 8][0]};border-radius:4mm;background:#fff;padding:2mm 3mm;display:flex;flex-direction:column"><div class="pill" style="--c:{PAL[i * 2 % 8][0]};align-self:flex-start;font-size:12px">{t}</div><div style="flex:1">{h}</div></div>' for i, (t, h) in enumerate(boxes)) + "</div>"
    out.append(ws("cut", "Super Review Page", ["match", "write", "count", "colour", "draw"], "Six little tasks on one page! Do one box at a time — take a break whenever you want.",
                  "Aik page par chhe chhote kaam! Aik waqt mein aik dabba karo — jab chaho aaram karo.", grid, "Mixed review: letters, numbers, counting, adding, colours, drawing",
                  answer="A–a, B–b, C–c, D–d · 2, 4, 7, 9 · 4, 3, 5, 2 · 1+2=3, 2+1=3, 2+2=4 · circle red, heart pink, star yellow, square blue"))
    return out


# ================================================================ BOOK PAGES
def cover(counts, total):
    tiles_ = "".join(f'<div class="center" style="background:{s};border-radius:5mm;padding:3mm 1mm"><div class="em" style="font-size:30px">{ic}</div><div class="fred" style="font-size:13px;margin-top:1mm">{lab}</div><div style="font-size:10px;color:#4b5563">{n} activities</div></div>'
                     for (lab, c, s, ic, _, _), n in counts)
    return {"sec": "car", "html": f'''<section class="page" style="--c:#dc2626;--s:#fee2e2;padding:0;background:linear-gradient(175deg,#1e3a8a 0%,#2563eb 40%,#fffdf7 40.2%)">
<div style="position:absolute;inset:0;pointer-events:none">{"".join(f'<span class="em" style="position:absolute;left:{x}%;top:{y}%;font-size:{z}px">{e}</span>' for x, y, z, e in [(8, 6, 22, "⭐"), (88, 7, 20, "🌙"), (78, 22, 15, "✨"), (14, 26, 15, "✨")])}</div>
<div style="text-align:center;padding-top:14mm;color:#fff;position:relative"><div class="ar" style="font-size:26px;color:#fde68a">بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ</div>
<div class="fred" style="font-size:13px;letter-spacing:.3em;text-transform:uppercase;color:#bfdbfe">Bismillah Learning Journey</div>
<h1 style="font-size:46px;margin-top:2mm;line-height:1.05">Cars, Poems<br>&amp; Stories</h1><div class="fred" style="font-size:16px;color:#dbeafe;margin-top:2mm">Activity Book · {total} activities · a reward after every task</div></div>
<div style="position:relative;margin:4mm auto 0;width:150mm">{car_svg("100%", "70mm", {"body": "#ef4444", "win": "#bae6fd", "wheel": "#1f2937", "light": "#fde047"})}<div style="height:5mm;background:#6b7280;border-radius:2mm;margin-top:-2mm"></div></div>
<div style="text-align:center;margin-top:6mm;position:relative"><div style="display:inline-block;background:#fff;border:3px solid #dc2626;border-radius:10mm;padding:4mm 12mm;box-shadow:0 4px 0 #dc2626">
<div class="fred" style="font-size:13px;color:#dc2626;letter-spacing:.15em;text-transform:uppercase">This book belongs to</div><div class="fred" style="font-size:34px;color:#111827;margin-top:1mm">{CHILD}</div></div></div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;padding:8mm 16mm 0;position:relative">{tiles_}</div>
<div class="center em" style="font-size:30px;margin-top:6mm;letter-spacing:4mm">🚗🚌🚑🚒🚲🚁</div>
<div class="center fred" style="position:absolute;bottom:10mm;left:0;right:0;font-size:12px;color:#dc2626">“Subhanalladhi sakhkhara lana hadha…” — Glory to Allah who made our rides easy for us (43:13)</div></section>'''}


def how_to(total):
    tips = [("🎵", "Poems", "Say a poem every day (car rides are perfect!). Do the actions — then the activity below it."), ("📖", "Stories", "Read the story page first with funny voices, then do the activity on the next page."),
            ("🚗", "Car Club", "Use toy cars for counting, sorting and patterns before the worksheet."), ("✂️", "Cut & paste", "Use child-safe scissors and a glue stick. Pre-cut tricky pieces for him."),
            ("⭐", "Rewards", "Colour the stars after every task and fill the section chart. Give the badge when a section is done."), ("🤲", "Islamic touch", "Teach the travel dua in the car and the Bismillah habit before every activity.")]
    cards = "".join(f'<div style="display:flex;gap:3mm;align-items:center;background:#fff;border:2px solid #fecaca;border-radius:4mm;padding:3mm"><span class="em" style="font-size:32px">{e}</span><div><div class="fred" style="font-size:15px;color:#dc2626">{t}</div><div style="font-size:12px">{d}</div></div></div>' for e, t, d in tips)
    body = f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm">{cards}</div>{TRAVEL_DUA.replace("var(--s)", "#e0f2fe").replace("var(--c)", "#0369a1")}
<div class="card" style="--c:#7c3aed"><h3>🗓️ Fit it into the week</h3><table style="font-size:12px"><tr><th>Day</th><th>From this book</th></tr>{"".join(f"<tr><td><b>{d}</b></td><td>{w}</td></tr>" for d, w in [("Mon", "1 poem + its activity"), ("Tue", "1 Car Club sheet"), ("Wed", "1 Cut, Paste & Match sheet"), ("Thu", "1 poem + its activity"), ("Fri", "1 story + story activity"), ("Sat", "Car Club fun sheet (maze, dream car)"), ("Sun", "Re-read a favourite story · no worksheet needed")])}</table></div>
<div class="speech center" style="--c:#dc2626;font-size:15px">“Beep beep! Let’s go learning, {CHILD}! Bismillah!” 🚗💨</div>'''
    return _fpage("car", "How to Use This Book", f"{total} activities — every one ends with a reward strip; every section ends with a reward chart and badge.", body, "🧭")


def certificate(total):
    body = f'''<div style="flex:1;border:6px double #dc2626;border-radius:8mm;background:linear-gradient(#fff,#fee2e2);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:4mm;padding:8mm">
<div class="em" style="font-size:46px">🏆 🚗 ⭐</div><div class="fred" style="font-size:34px;color:#b91c1c">Super Driver Certificate</div>
<div style="font-size:15px">This certificate is proudly presented to</div><div class="fred" style="font-size:40px;color:#111">{CHILD}</div>
<div style="font-size:15px;max-width:150mm">for finishing <b>all {total} activities</b> in the <b>Cars, Poems &amp; Stories Book</b> — poems sung, stories heard, cars counted and shapes pasted!</div>
<div class="em" style="font-size:30px;letter-spacing:3mm">🎵📖🏎️✂️</div><div class="ar" style="font-size:26px;color:#15803d">مَا شَاءَ اللَّهُ · بَارَكَ اللَّهُ فِيكَ</div>
<div style="display:flex;justify-content:space-around;width:100%;margin-top:6mm;font-size:13px"><div>Date<br>{write_line("44mm")}</div><div>Ammi<br>{write_line("44mm")}</div><div>Abbu<br>{write_line("44mm")}</div></div></div>'''
    return _fpage("car", "Certificate", "Print, sign and frame it!", body, "🎓")
