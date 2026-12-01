import math
from ws_lib import *

# ================================================================ NUMBER STAR
NUMW = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
OBJ = {1: "🍎", 2: "🌙", 3: "⭐", 4: "🐟", 5: "🌸", 6: "🍌", 7: "🎈", 8: "🦆", 9: "🍇", 10: "🚗"}
OBJN = {1: "apple", 2: "moons", 3: "stars", 4: "fish", 5: "flowers", 6: "bananas", 7: "balloons", 8: "ducks", 9: "grapes", 10: "cars"}
FACT = {1: "☝️ Allah is <b>One</b>. <span class='ru'>(Allah ek hai)</span>", 2: "🌄 Fajr prayer has <b>2</b> rakats.", 3: "🌙 We read the <b>3</b> Quls at bedtime.",
        4: "📖 Surah Al-Ikhlas has <b>4</b> ayahs.", 5: "🕌 We pray <b>5</b> times a day.", 6: "🐞 An insect has <b>6</b> legs.",
        7: "📅 There are <b>7</b> days in a week.", 8: "🐙 An octopus has <b>8</b> arms.", 9: "🌴 Share <b>9</b> dates with the family at iftar!",
        10: "✋✋ <b>10</b> fingers to count SubhanAllah."}


def group_tile(e, k, size=28):
    return f'<div class="tile" style="flex:1;padding:2mm;flex-direction:row;flex-wrap:wrap;gap:1mm;align-content:center">{"".join(E(e, size) for _ in range(k))}</div>'


def number_ws(n):
    r = random.Random(n * 11)
    cands = [k for k in range(max(1, n - 3), min(10, n + 3) + 1) if k != n]
    others = r.sample(cands, 2)
    groups = shuf([n] + others, n)
    pos = groups.index(n)
    count = "".join(E(OBJ[n], 42 if n <= 3 else 33 if n <= 6 else 27) for _ in range(n))
    body = f'''<div style="display:grid;grid-template-columns:1fr 1.3fr;gap:3mm">
<div class="tile" style="padding:1mm">{part(1, "Colour the big number")}{outline_text(str(n), 150, 260, 150)}</div>
<div class="tile" style="background:var(--s);border-color:var(--c);gap:1.5mm"><div style="display:flex;flex-wrap:wrap;justify-content:center;gap:1mm;max-width:80mm">{count}</div>
<div class="fred" style="font-size:20px">{n} {OBJN[n]} · <span style="color:var(--c)">{NUMW[n]}</span></div><div style="font-size:12px;text-align:center">{FACT[n]}</div></div></div>
{part(2, f"Trace the number {n}", f"{n} trace karo")}{trace_row(str(n), 8 if n < 10 else 6, 56)}
{part(3, f"Trace the word “{NUMW[n]}”", "Lafz trace karo")}{trace_row(NUMW[n], 3, 46)}
{part(4, f"Colour {n} balloon{'s' if n > 1 else ''}", f"{n} ghubaare rang karo")}<div style="display:flex;justify-content:space-around;background:#fff;border-radius:4mm;padding:1.5mm">{"".join(balloon(44) for _ in range(10))}</div>
{part(5, f"Circle the group that has {n}", f"Jis group mein {n} hon us par daira")}<div style="display:flex;gap:3mm;flex:1;min-height:20mm">{"".join(group_tile(OBJ[n], k) for k in groups)}</div>'''
    return ws("num", f"Number {n} · {NUMW[n].capitalize()}", ["colour", "trace", "count", "circle"],
              f"Count, colour and trace the number {n}. Then find the group with {n}.",
              f"{n} ko gino, rang karo aur trace karo. Phir woh group dhoondo jis mein {n} cheezein hon.",
              body, f"Number {n}: counting, numeral, word, one-to-one", answer=f"Colour {n} balloons; circle group {pos + 1} (from left)",
              tip="Touch each object as you count it aloud.")


def teens_ws(start):
    rows = ""
    for k in range(start, start + 5):
        rows += f'<div class="crow" style="justify-content:center;gap:4mm">{big_ten_frame(10, 7.5)}{E("➕", 20)}{big_ten_frame(k - 10, 7.5)}<span class="fred" style="font-size:26px">=</span><div class="nbox" style="width:20mm;height:16mm"></div></div>'
    body = part(1, "Count all the dots. Write the number in the box", "Saare dots gino aur number likho") + \
        f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-around">{rows}</div>' + \
        f'<div class="note center">💡 A full ten-frame is <b>10</b>. Then count on: 11, 12, 13… <span class="ru">(Poora frame = 10, phir aage gino)</span></div>'
    return ws("num", f"Count & Write {start}–{start + 4}", ["count", "write"], "Each full frame is 10. Count the extra dots and write the total number.",
              "Har poora frame 10 hai. Baqi dots gino aur kul number likho.", body, "Numbers 11–20 with ten-frames",
              answer=", ".join(str(k) for k in range(start, start + 5)), tip="Point: “Ten… eleven, twelve!”")


def number_line_ws():
    missing = {3, 7, 10, 12, 15, 18, 20}
    rows = ""
    for r0 in (1, 6, 11, 16):
        cells = "".join((f'<div class="nbox" style="width:24mm;height:18mm;border-style:dashed"></div>' if k in missing else
                         f'<div style="width:24mm;height:18mm;border:2.5px solid #fdba74;border-radius:2.5mm;display:grid;place-items:center;background:#fff7ed" class="fred"><span style="font-size:28px">{k}</span></div>')
                        for k in range(r0, r0 + 5))
        rows += f'<div style="display:flex;justify-content:center;gap:3mm;align-items:center">{E("🐸", 26)}{cells}</div>'
    body = part(1, "Help the frog hop from 1 to 20! Write the missing numbers", "Ghaib number likho") + \
        f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-around;background:#fff;border-radius:4mm;padding:3mm">{rows}</div>' + \
        part(2, "Now count to 20 out loud and clap for each number 👏")
    return ws("num", "Number Line 1–20", ["write", "count", "say"], "Read the numbers in order. Write the numbers that are missing in the dashed boxes.",
              "Numbers tarteeb se parho. Khali dabbon mein ghaib numbers likho.", body, "Number order 1–20", answer="3, 7, 10, 12, 15, 18, 20")


def more_less_ws():
    rows = [("🍎", 3, 6, "more"), ("🐟", 7, 4, "more"), ("⭐", 2, 5, "more"), ("🎈", 8, 3, "less"), ("🌸", 4, 9, "less")]
    out = ""
    for e, a, b, q in rows:
        col = "#16a34a" if q == "more" else "#dc2626"
        out += f'<div class="crow"><div class="cp" style="width:30mm"><span class="pill" style="--c:{col};font-size:13px">{q.upper()}</span></div>{group_tile(e, a, 24)}<span class="fred" style="font-size:18px;color:#94a3b8">or</span>{group_tile(e, b, 24)}</div>'
    body = part(1, "Circle the group with MORE (green) or LESS (red)", "Zyada ya kam — daira lagao") + f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-around;gap:2mm">{out}</div>'
    ans = "; ".join(("left" if (a > b) == (q == "more") else "right") for _, a, b, q in rows)
    return ws("num", "More or Less?", ["count", "circle"], "Count both groups. Circle the group that has MORE — or LESS when the label is red.",
              "Dono group gino. Jis mein zyada (ya kam) hain us par daira lagao.", body, "Comparing quantities", answer="Circle: " + ans)


def count_match_ws():
    counts = [3, 6, 8, 5, 10]
    left = [(f'<div style="display:flex;flex-wrap:wrap;gap:.6mm;justify-content:center">{"".join(E(e, 19) for _ in range(k))}</div>', "")
            for e, k in zip(["🐥", "🍓", "🚗", "⚽", "🌟"], counts)]
    right = [(f'<span class="fred" style="font-size:44px;color:var(--c)">{k}</span>', "") for k in shuf(counts, 3)]
    body = part(1, "Count each group and draw a line to the right number", "Gino aur sahi number se milao") + match_cols(left, right, gap="36mm", tw="48mm")
    return ws("num", "Count & Match", ["count", "match"], "Count the pictures in each box. Draw a line to the matching number.",
              "Har dabbe ki tasveerein gino aur sahi number se lakeer milao.", body, "Counting to 10 and numeral matching",
              answer="chicks–3, strawberries–6, cars–8, balls–5, stars–10")


def dot_star_ws():
    pts = []
    for i in range(10):
        a = math.radians(-90 + 36 * i)
        rr = 95 if i % 2 == 0 else 40
        pts.append((round(100 + rr * math.cos(a)), round(105 + rr * math.sin(a))))
    body = part(1, "Join the dots from 1 to 10 (then back to 1). What did you make?", "1 se 10 tak dots milao") + \
        f'<div style="flex:1;min-height:0;background:#fff;border-radius:4mm;padding:3mm">{dot_to_dot(pts, 200, 210, 4)}</div>' + \
        part(2, "Colour it yellow and draw a moon 🌙 next to it", "Peela rang karo aur saath chaand banao")
    return ws("num", "Dot-to-Dot 1–10", ["count", "trace", "colour"], "Start at 1. Draw a line to 2, then 3… all the way to 10, then back to 1.",
              "1 se shuru karo. 2, phir 3… 10 tak lakeer banao, phir wapas 1 par.", body, "Number order, pencil control", answer="A star ⭐")


def dot_masjid_ws():
    pts = [(20, 200), (20, 100), (30, 70), (40, 100), (40, 130), (60, 130), (66, 102), (80, 84), (100, 76), (120, 84), (134, 102), (140, 130),
           (160, 130), (160, 100), (170, 70), (180, 100), (180, 200), (140, 200), (100, 200), (60, 200)]
    extra = '<path d="M104 52a8 8 0 1 0 0 14 6 6 0 1 1 0-14z" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="3 2"/>'
    body = part(1, "Join the dots from 1 to 20 (then back to 1)", "1 se 20 tak dots milao") + \
        f'<div style="flex:1;min-height:0;background:#fff;border-radius:4mm;padding:3mm">{dot_to_dot(pts, 200, 210, 3.5, extra)}</div>' + \
        part(2, "Trace the moon, draw a door and windows, then colour your picture!", "Darwaza aur khirkiyan banao, phir rang karo")
    return ws("num", "Dot-to-Dot 1–20", ["count", "trace", "draw", "colour"], "Count from 1 to 20 as you join the dots. A special building will appear!",
              "1 se 20 tak gintay hue dots milao. Ek khaas imarat banegi!", body, "Number order to 20", answer="A masjid 🕌")


def num_sheets():
    return [number_ws(n) for n in range(1, 11)] + [teens_ws(11), teens_ws(16), number_line_ws(), count_match_ws(), more_less_ws(), dot_star_ws(), dot_masjid_ws()]


# ================================================================ SHAPES, PATTERNS & PUZZLES
def trace_shapes_ws():
    items = [("circle", "Circle", "Gol"), ("square", "Square", "Chokor"), ("triangle", "Triangle", "Tikon"), ("rectangle", "Rectangle", "Mustateel"), ("star", "Star", "Sitara"), ("heart", "Heart", "Dil")]
    t = '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;flex:1">' + "".join(
        f'<div class="tile">{shape_svg(k, 150, True, sw=3.5)}<div class="fred" style="font-size:18px">{n}</div><div class="ru" style="font-size:11px">{u}</div></div>' for k, n, u in items) + "</div>"
    body = part(1, "Trace each shape with your finger, then with a crayon. Say its name!", "Shakal trace karo aur naam bolo") + t
    return ws("think", "Trace the Shapes", ["trace", "say", "colour"], "Trace the dotted shapes and say their names. Then colour them in your favourite colours.",
              "Dotted shaklon ko trace karo, naam bolo, phir pasandeeda rang bharo.", body, "Shape names and drawing")


def masjid_shapes_svg():
    return '''<svg viewBox="0 0 200 180" style="height:100%;display:block;margin:0 auto"><g fill="#fff" stroke="#334155" stroke-width="2.4" stroke-linejoin="round">
<rect x="15" y="70" width="18" height="100"/><rect x="167" y="70" width="18" height="100"/>
<path d="M15 70 L24 44 L33 70z"/><path d="M167 70 L176 44 L185 70z"/>
<path d="M58 100 A42 42 0 0 1 142 100z"/><rect x="40" y="100" width="120" height="70"/>
<circle cx="68" cy="128" r="10"/><circle cx="132" cy="128" r="10"/><rect x="86" y="128" width="28" height="42"/>
<path d="M106 36 A12 12 0 1 0 106 58 A9 9 0 1 1 106 36z"/></g></svg>'''


def colour_by_shape_ws():
    key = "".join(f'<div style="display:flex;align-items:center;gap:1.5mm">{shape_svg(k, 34, False, fill=c, sw=4)}<span class="fred" style="font-size:12.5px">{n}</span></div>'
                  for k, c, n in [("circle", "#fde047", "yellow"), ("rectangle", "#86efac", "green"), ("triangle", "#93c5fd", "blue"), ("crescent", "#fdba74", "orange")])
    key += '<div style="display:flex;align-items:center;gap:1.5mm"><svg viewBox="0 0 100 60" width="34"><path d="M8 54 A42 42 0 0 1 92 54z" fill="#f9a8d4" stroke="#475569" stroke-width="4"/></svg><span class="fred" style="font-size:12.5px">half-circle = pink</span></div>'
    cnt = "".join(f'<div style="display:flex;align-items:center;gap:2mm">{shape_svg(k, 30, False, sw=4)}<span class="fred">{n}:</span><div class="nbox" style="width:13mm;height:10mm"></div></div>' for k, n in [("triangle", "Triangles"), ("circle", "Circles"), ("rectangle", "Rectangles")])
    body = part(1, "Colour key", "Rangon ki chaabi") + f'<div style="display:flex;justify-content:space-around;background:#fff;border-radius:4mm;padding:2mm">{key}</div>' + \
        part(2, "Colour the masjid using the key", "Chaabi ke mutabiq masjid rang karo") + f'<div style="flex:1;min-height:0;background:#fff;border-radius:4mm;padding:2mm">{masjid_shapes_svg()}</div>' + \
        part(3, "Count the shapes and write the number", "Shaklein gino") + f'<div style="display:flex;justify-content:space-around">{cnt}</div>'
    return ws("think", "Colour by Shape: The Masjid", ["colour", "count", "write"], "Look at each shape in the masjid. Colour it using the key, then count the shapes.",
              "Masjid ki har shakal dekho. Chaabi ke mutabiq rang bharo, phir shaklein gino.", body, "Shape recognition, following a key, counting",
              answer="Triangles 2 · Circles 2 · Rectangles 4 (2 minarets, building, door)")


def colour_code_ws():
    nums = [1, 3, 2, 4, 2, 1, 4, 3, 1, 2]
    key = "".join(f'<div style="display:flex;align-items:center;gap:2mm"><span class="fred" style="font-size:22px">{k}</span>{E("➡️", 16)}<div style="width:12mm;height:12mm;border-radius:50%;background:{c};border:2px solid #475569"></div><span class="fred">{n}</span></div>'
                  for k, c, n in [(1, "#ef4444", "red"), (2, "#3b82f6", "blue"), (3, "#facc15", "yellow"), (4, "#22c55e", "green")])
    bal = "".join(f'<div class="center">{balloon(92, k)}</div>' for k in nums)
    body = part(1, "Read the colour key", "Rangon ki chaabi parho") + f'<div style="display:flex;justify-content:space-around;background:#fff;border-radius:4mm;padding:2.5mm">{key}</div>' + \
        part(2, "Colour each balloon by its number", "Har ghubaare ko uske number wala rang do") + \
        f'<div style="flex:1;display:grid;grid-template-columns:repeat(5,1fr);align-items:center;background:#fff;border-radius:4mm;padding:2mm">{bal}</div>'
    return ws("think", "Colour by Number", ["colour", "count"], "Look at the number on each balloon. Find that number in the key and use that colour.",
              "Har ghubaare ka number dekho. Chaabi mein wahi number dhoondo aur wahi rang bharo.", body, "Number recognition, colours, following a code",
              answer="1 red · 2 blue · 3 yellow · 4 green")


def shapes_real_ws():
    left = [("🍕", "pizza slice"), ("🍪", "cookie"), ("🚪", "door"), ("🎲", "dice"), ("🥚", "egg")]
    right = [(shape_svg(k, 56, False, sw=4), n) for k, n in shuf([("triangle", "triangle"), ("circle", "circle"), ("rectangle", "rectangle"), ("square", "square"), ("oval", "oval")], 9)]
    body = part(1, "Draw a line from each thing to its shape", "Har cheez ko uski shakal se milao") + match_cols(left, right, 44)
    return ws("think", "Shapes All Around Us", ["match", "say"], "What shape is each thing? Draw a line to the matching shape.",
              "Har cheez ki shakal kya hai? Sahi shakal se lakeer milao.", body, "Shapes in real life",
              answer="pizza–triangle, cookie–circle, door–rectangle, dice–square, egg–oval")


def patterns_ws():
    rows = [("🔴🔵🔴🔵🔴🔵", "🔴🔵", "AB"), ("⭐🌙⭐🌙⭐🌙", "⭐🌙", "AB"), ("🍎🍎🍌🍎🍎🍌", "🍎🍎", "AAB"), ("🐱🐟🐱🐟🐱🐟", "🐱🐟", "AB"), ("🟥🟨🟦🟥🟨🟦", "🟥🟨", "ABC")]
    out = "".join(f'<div class="crow" style="flex:1"><span class="pill" style="font-size:13px">{k}</span>{E(p, 30, "letter-spacing:3px")}<span style="flex:1"></span><div class="nbox" style="width:17mm;height:17mm;border-style:dashed"></div><div class="nbox" style="width:17mm;height:17mm;border-style:dashed"></div></div>' for p, a, k in rows)
    body = part(1, "Say the pattern out loud. Draw (or colour) what comes next in the 2 boxes", "Agay kya aayega? Banao") + f'<div style="flex:1;display:flex;flex-direction:column;gap:2.5mm">{out}</div>'
    return ws("think", "What Comes Next?", ["say", "draw"], "Read each pattern like a song: “red, blue, red, blue…”. Draw the next two pictures.",
              "Har pattern gaane ki tarah parho. Agli do tasveerein banao.", body, "Repeating patterns (AB, AAB, ABC)",
              answer=" · ".join(a for _, a, _ in rows))


def beads_ws():
    pats = [["#ef4444", "#3b82f6"], ["#facc15", "#facc15", "#22c55e"], ["#ef4444", "#facc15", "#3b82f6"], ["#22c55e", "#f97316"]]
    names = {"#ef4444": "red", "#3b82f6": "blue", "#facc15": "yellow", "#22c55e": "green", "#f97316": "orange"}
    rows = ""
    ans = []
    for p in pats:
        beads = ""
        for i in range(10):
            col = p[i % len(p)] if i < 6 else "#fff"
            beads += f'<circle cx="{40 + i*56}" cy="40" r="22" fill="{col}" stroke="#475569" stroke-width="3" {"stroke-dasharray=\"6 4\"" if i >= 6 else ""}/>'
        ans.append("-".join(names[p[i % len(p)]] for i in range(6, 10)))
        rows += f'<div class="tile" style="flex:1"><svg viewBox="0 0 600 80" width="100%"><path d="M0 40 H600" stroke="#92400e" stroke-width="3"/>{beads}</svg></div>'
    body = part(1, "Colour the empty beads to continue each pattern", "Khali moti rang karo") + f'<div style="flex:1;display:flex;flex-direction:column;gap:3mm">{rows}</div>'
    return ws("think", "Bead Necklace Patterns", ["colour"], "Look at the coloured beads. What colour comes next? Colour the dashed beads to finish the necklace.",
              "Rangeen moti dekho. Agla rang kaunsa hai? Khali moti rang kar ke haar mukammal karo.", body, "Colour patterns", answer=" | ".join(ans))


def shadows_ws():
    items = [("🐘", "elephant"), ("🦒", "giraffe"), ("🍎", "apple"), ("✈️", "plane"), ("🐫", "camel")]
    left = list(items)
    right = [(f'<span class="em" style="font-size:44px;filter:brightness(0);opacity:.85">{e}</span>', "?") for e, _ in shuf(items, 4)]
    body = part(1, "Draw a line from each picture to its shadow", "Tasveer ko uske saaye se milao") + match_cols(left, right, 44)
    return ws("think", "Match the Shadows", ["match"], "Look carefully at the shapes. Which shadow belongs to which picture?",
              "Ghaur se dekho. Kaunsa saaya kis tasveer ka hai?", body, "Visual discrimination", answer="Each picture to its own black shadow")


def animal_food_ws():
    left = [("🐰", "rabbit"), ("🐒", "monkey"), ("🐄", "cow"), ("🐱", "cat"), ("🐝", "bee")]
    right = shuf([("🥕", "carrot"), ("🍌", "banana"), ("🌾", "grass"), ("🐟", "fish"), ("🌸", "flower")], 2)
    body = part(1, "Who eats what? Draw a line from each animal to its food", "Kaun kya khata hai?") + match_cols(left, right, 44) + \
        '<div class="note center">Allah gives food to every animal — <b>SubhanAllah!</b> 🤲</div>'
    return ws("think", "Animals & Their Food", ["match", "say"], "Say each animal's name. Draw a line to the food it likes to eat.",
              "Har janwar ka naam bolo. Usay us ke khane se milao.", body, "Matching things that go together",
              answer="rabbit–carrot, monkey–banana, cow–grass, cat–fish, bee–flower")


def odd_one_ws():
    rows = [["🍎", "🍌", "🍇", "🚗"], ["🐄", "🐐", "🐑", "✈️"], ["🔺", "🔺", "🔵", "🔺"], ["☀️", "🌙", "⭐", "🧦"], ["✏️", "🖍️", "🖊️", "🍕"]]
    ans = ["car", "plane", "blue circle", "socks", "pizza"]
    rr = [(f'<span class="fred" style="font-size:20px;color:var(--c)">Row {i + 1}</span>', [(e, "") for e in shuf(r, i)]) for i, r in enumerate(rows)]
    body = part(1, "In each row, circle the one that does NOT belong", "Jo alag hai us par daira") + circle_rows(rr, 46, "24mm")
    return ws("think", "Odd One Out", ["circle", "say"], "Look at each row. Three things go together. Circle the one that is different and say why!",
              "Har qatar mein teen cheezein milti hain. Jo alag hai us par daira lagao aur wajah batao!", body, "Classification and reasoning",
              answer=", ".join(ans))


def big_small_sort_ws():
    items = shuf([("🐘", "elephant"), ("🐜", "ant"), ("🌳", "tree"), ("🍃", "leaf"), ("🏠", "house"), ("🔑", "key")], 6)
    body = part(1, "Paste the BIG things here and the small things there", "Bari cheezein aur chhoti cheezein") + \
        paste_boxes([("🦣", "BIG", "Bari cheezein"), ("🐭", "small", "Chhoti cheezein")]) + cut_strip(items)
    return ws("think", "Big or Small? (Cut & Paste)", ["cut", "say"], "Cut out the pictures at the bottom. Is it big or small? Paste it in the right box.",
              "Neeche ki tasveerein kaato. Bari hai ya chhoti? Sahi dabbe mein chipkao.", body, "Sorting by size",
              answer="BIG: elephant, tree, house · small: ant, leaf, key", tip="Use child-safe scissors; you can pre-cut for him.")


def think_sheets():
    return [trace_shapes_ws(), colour_by_shape_ws(), colour_code_ws(), shapes_real_ws(), patterns_ws(), beads_ws(), shadows_ws(), animal_food_ws(), odd_one_ws(), big_small_sort_ws()]
