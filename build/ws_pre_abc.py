from ws_lib import *

# ================================================================ PENCIL POWER (pre-writing)


def _lines_svg(paths, h=60, w=600, sw=3.5):
    return f'<svg viewBox="0 0 {w} {h}" style="display:block;width:100%;height:100%" preserveAspectRatio="none"><g fill="none" stroke="#94a3b8" stroke-width="{sw}" stroke-dasharray="8 7" stroke-linecap="round">' + "".join(f'<path d="{d}" vector-effect="non-scaling-stroke"/>' for d in paths) + "</g></svg>"


def path_rows(rows, h="20mm"):
    out = ""
    for a, b, d in rows:
        out += f'''<div style="display:flex;align-items:center;gap:2mm;flex:1;min-height:{h}">{E(a, 34)}
<div style="flex:1;height:100%;max-height:26mm">{_lines_svg([d])}</div>{E(b, 34)}</div>'''
    return f'<div style="display:flex;flex-direction:column;flex:1;background:#fff;border-radius:4mm;padding:1mm 3mm">{out}</div>'


def pre_sheets():
    out = []
    # 1 straight lines
    vert = "".join(f'<div class="center" style="display:flex;flex-direction:column;align-items:center;height:100%">{E("☁️", 30)}<div style="flex:1;border-left:4px dashed #94a3b8;margin:1mm 0"></div>{E(f, 28)}</div>' for f in ["🌷", "🌻", "🌱", "🌷", "🌻", "🌱", "🌷"])
    body = part(1, "Help the rain fall on the flowers — trace from top to bottom", "Upar se neeche") + \
        f'<div style="display:flex;justify-content:space-around;height:62mm;background:#fff;border-radius:4mm;padding:2mm">{vert}</div>' + \
        part(2, "Take each one to its friend — trace from left to right", "Baayen se daayen") + \
        path_rows([("🚗", "🕌", "M0 30 H600"), ("🐝", "🌸", "M0 30 H600"), ("🐭", "🧀", "M0 30 H600"), ("🧒", "🏠", "M0 30 H600")])
    out.append(ws("pre", "Straight Lines", ["trace"], "Trace the dotted lines with your pencil. Go slowly and stay on the dots!",
                  "Pencil se dotted lakeeron par chalo. Aahista aahista, dots par rehna hai!", body, "Vertical & horizontal lines, left-to-right movement",
                  tip="Show him first with your finger; then crayon, then pencil."))
    # 2 slanting & zigzag
    slides = "".join(f'<div style="flex:1;display:flex;flex-direction:column"><div style="display:flex;justify-content:space-between">{E("🧒", 26)}<span></span></div><div style="flex:1">{_lines_svg(["M5 5 L95 95"], 100, 100)}</div><div style="text-align:right">{E("🛝" if False else "⭐", 24)}</div></div>' for _ in range(4))
    zig = lambda n: "M0 50 " + " ".join(f"L{(i+1)*600/n:.0f} {10 if i % 2 == 0 else 50}" for i in range(n))
    body = part(1, "Slide down the slide to the star", "Tirchi lakeer") + \
        f'<div style="display:flex;gap:6mm;height:52mm;background:#fff;border-radius:4mm;padding:2mm 4mm">{slides}</div>' + \
        part(2, "Climb up and down the mountains", "Pahaar — zigzag") + \
        path_rows([("🐐", "⛰️", zig(8)), ("🐫", "🌴", zig(10)), ("🚙", "🏕️", zig(12))])
    out.append(ws("pre", "Slanting & Zigzag Lines", ["trace"], "Trace the slanting lines, then trace the zigzag mountain paths.",
                  "Tirchi lakeeron aur zigzag pahaari raston ko trace karo.", body, "Diagonal and zigzag strokes (used in A, K, M, N, V, W, X, Z)"))
    # 3 curves & rainbow
    wave = lambda n: "M0 40 " + " ".join(f"Q{(2*i+1)*300/n:.0f} {0 if i % 2 == 0 else 80} {(2*i+2)*300/n:.0f} 40" for i in range(n))
    arcs = "".join(f'<path d="M{20+i*22} 150 A{180-i*22} {130-i*22} 0 0 1 {380-i*22} 150"/>' for i in range(5))
    body = part(1, "Sail the boat over the waves", "Lehrein") + path_rows([("⛵", "🏝️", wave(6)), ("🐟", "🐚", wave(8)), ("🦆", "🌾", wave(10))]) + \
        part(2, "Trace the rainbow arches, then colour them", "Qaus-e-quzah — trace karo phir rang bharo") + \
        f'<div style="height:62mm;background:#fff;border-radius:4mm;display:flex;justify-content:center;align-items:flex-end;padding:2mm"><svg viewBox="0 0 400 160" style="height:100%"><g fill="none" stroke="#94a3b8" stroke-width="5" stroke-dasharray="9 7" stroke-linecap="round">{arcs}</g><text x="10" y="156" font-size="34" font-family="Noto Color Emoji">☁️</text><text x="350" y="156" font-size="34" font-family="Noto Color Emoji">☁️</text></svg></div>'
    out.append(ws("pre", "Curves, Waves & Rainbows", ["trace", "colour"], "Trace the wavy lines and the curved rainbow. Then colour the rainbow!",
                  "Lehron aur qaus-e-quzah ki lakeerein trace karo, phir rang bharo!", body, "Curved strokes (used in C, O, S, U, 2, 3, 5)",
                  tip="Red, orange, yellow, green, blue — say the colours together. SubhanAllah, Allah made the rainbow!"))
    # 4 circles & loops
    bub = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in [(120, 150, 30), (190, 95, 22), (240, 40, 16), (300, 130, 34), (380, 70, 26), (450, 140, 30), (520, 60, 20), (580, 120, 24)])
    loops = "M20 40 " + " ".join(f"c 0 -40 50 -40 40 0 s -30 30 -20 0" for _ in range(1))
    loop_path = "M10 50 " + "".join(f" C {x+25} 50 {x+38} 6 {x+22} 6 C {x+6} 6 {x+16} 50 {x+44} 50" for x in range(10, 560, 44))
    body = part(1, "The fish is blowing bubbles — trace every bubble", "Bulbulay — gol daire") + \
        f'<div style="height:66mm;background:#fff;border-radius:4mm;position:relative"><svg viewBox="0 0 640 190" style="width:100%;height:100%"><text x="10" y="180" font-size="70" font-family="Noto Color Emoji">🐠</text><g fill="none" stroke="#94a3b8" stroke-width="4" stroke-dasharray="8 6">{bub}</g></svg></div>' + \
        part(2, "Trace the loops like a spring", "Chakkar wali lakeer") + path_rows([("🐌", "🍃", loop_path), ("🐛", "🍎", loop_path)], "24mm") + \
        part(3, "Now draw 5 circles by yourself", "Khud 5 gol daire banao") + draw_box("", "min-height:24mm;flex:none;height:24mm")
    out.append(ws("pre", "Circles & Loops", ["trace", "draw"], "Trace the bubbles and loops. Start at the top and go round!",
                  "Bulbulay aur chakkar trace karo. Upar se shuru karo aur gol ghumao!", body, "Circles and loops (used in a, b, d, g, o, p, q, 6, 8, 9, 0)"))
    # 5 maze
    body = part(1, "Help Muhammad find the way to the masjid — draw a line along the path", "Masjid tak rasta dhoondo") + \
        f'<div style="flex:1;min-height:0;display:flex;justify-content:center;background:#fff;border-radius:4mm;padding:2mm">{maze(7, 6, 6, "👦", "🕌")}</div>' + \
        '<div class="note center">When you reach the masjid, say: <b>“Assalamu Alaikum!”</b> and walk in with your <b>right foot</b> first. 🦶</div>'
    out.append(ws("pre", "Maze: The Way to the Masjid", ["maze", "trace"], "Start at Muhammad 👦. Draw a line through the maze without touching the walls to reach the masjid 🕌.",
                  "Muhammad se shuru karo. Deewaron ko chhue baghair masjid tak lakeer banao.", body, "Pencil control, planning, eye-hand coordination",
                  tip="Let him trace with his finger first. Mistakes are fine — use a pencil and eraser."))
    return out


# ================================================================ ALPHABET HERO
WORDS = {
    "A": [("🍎", "apple"), ("🐜", "ant")], "B": [("⚽", "ball"), ("🍌", "banana"), ("🐝", "bee")], "C": [("🐱", "cat"), ("🚗", "car"), ("🐄", "cow")],
    "D": [("🦆", "duck"), ("🥁", "drum"), ("🚪", "door")], "E": [("🥚", "egg"), ("🐘", "elephant")], "F": [("🐟", "fish"), ("🐸", "frog"), ("🦊", "fox")],
    "G": [("🍇", "grapes"), ("🐐", "goat"), ("🎁", "gift")], "H": [("🏠", "house"), ("🐴", "horse"), ("🎩", "hat")], "I": [("🐞", "insect"), ("🤒", "ill")],
    "J": [("🧃", "juice"), ("🧥", "jacket")], "K": [("🪁", "kite"), ("🔑", "key"), ("🦘", "kangaroo")], "L": [("🦁", "lion"), ("🍋", "lemon"), ("🍃", "leaf")],
    "M": [("🌙", "moon"), ("🥭", "mango"), ("🕌", "masjid")], "N": [("👃", "nose"), ("🥜", "nuts")], "O": [("🐙", "octopus"), ("🍊", "orange")],
    "P": [("✏️", "pencil"), ("🦜", "parrot"), ("🍐", "pear")], "Q": [("👑", "queen"), ("❓", "question")], "R": [("🌈", "rainbow"), ("🚀", "rocket"), ("🐇", "rabbit")],
    "S": [("☀️", "sun"), ("⭐", "star"), ("🧦", "socks")], "T": [("🌳", "tree"), ("🍅", "tomato"), ("🐢", "turtle")], "U": [("☂️", "umbrella"), ("⬆️", "up")],
    "V": [("🚐", "van"), ("🎻", "violin"), ("🌋", "volcano")], "W": [("🍉", "watermelon"), ("🐋", "whale"), ("⌚", "watch")], "X": [("📦", "box"), ("🦊", "fox")],
    "Y": [("🪀", "yo-yo"), ("🧶", "yarn"), ("💛", "yellow")], "Z": [("🦓", "zebra"), ("0️⃣", "zero")],
}
SOUND = {L: f"/{L.lower()}/" for L in WORDS}
SOUND.update({"C": "/k/", "Q": "/kw/", "X": "/ks/", "Y": "/y/"})
URDU_HINT = {"A": "a jaise apple", "C": "k ki awaaz", "G": "g jaise goat", "Q": "kw ki awaaz", "X": "ks — lafz ke aakhir mein", "Y": "y jaise yo-yo"}


def letter_ws(L, idx):
    l = L.lower()
    goods = WORDS[L]
    key_e, key_w = goods[0]
    correct = goods[-2:]
    pool = [(e, w) for K, ws_ in WORDS.items() if K != L and K != "X" for e, w in ws_
            if w[0] != l and not (L in "CKQ" and w[0] in "ckq") and w not in [g[1] for g in goods]]
    distract = shuf(pool, ord(L))[:2]
    opts = shuf(correct + distract, ord(L) * 7)
    sound = SOUND[L]
    is_x = L == "X"
    find_t = f"Circle the 2 pictures that <b>end</b> with {sound} (like bo<b>x</b>)" if is_x else f"Circle the 2 pictures that <b>begin</b> with {sound}"
    find_u = "Jo lafz ks par khatam hon" if is_x else f"Jo lafz {sound} se shuru hon"
    opt_html = "".join(f'<div class="tile" style="flex:1;padding:2mm">{E(e, 66)}<div class="lab" style="font-size:12.5px">{w}</div></div>' for e, w in opts)
    key_line = f"{L} is in bo<b>x</b>!" if is_x else f"{L} is for <b>{key_w.capitalize()}</b>"
    body = f'''<div style="display:grid;grid-template-columns:1.25fr 1fr;gap:3mm">
<div class="tile" style="padding:1mm 2mm">{part(1, "Colour the big letters")}{outline_text(L + l, 150, 360)}</div>
<div class="tile" style="background:var(--s);border-color:var(--c)">{E(key_e, 74)}<div class="fred" style="font-size:20px;margin-top:1.5mm">{key_line}</div>
<div class="fred" style="font-size:14px;color:var(--c);margin-top:1mm">Say: {sound} {sound} {key_w}</div><div class="ru" style="font-size:10.5px">({URDU_HINT.get(L, f"awaaz {sound}")})</div></div></div>
{part(2, f"Trace capital {L}", f"Bara {L}")}{trace_row(L, 8, 58)}
{part(3, f"Trace small {l}", f"Chhota {l}")}{trace_row(l, 8, 58)}
{part(4, find_t, find_u)}<div style="display:flex;gap:3mm;flex:1;min-height:0">{opt_html}</div>'''
    names = ", ".join(w for _, w in correct)
    return ws("abc", f"Letter {L} {l}", ["colour", "trace", "circle"],
              f"Colour the big {L}{l}, trace the letters, and find the pictures with the {sound} sound.",
              f"Bara {L}{l} rang karo, harf trace karo, aur {sound} awaaz wali tasveeron par daira lagao.",
              body, f"Letter {L} recognition, sound {sound}, letter formation", answer=f"Circle: {names}",
              tip="Read every picture name aloud slowly, stretching the first sound.")


def name_ws():
    letters = "".join(f'<div class="tile" style="flex:1">{outline_text(ch, 64, 60, 64)}</div>' for ch in "Muhammad")
    body = part(1, "Colour each letter of your name", "Apne naam ke harf rang karo") + f'<div style="display:flex;gap:1.6mm">{letters}</div>' + \
        part(2, "Trace your name", "Apna naam trace karo") + trace_row("Muhammad", 1, 56, 760, True) + trace_row("Muhammad", 2, 56, 760, False) + trace_row("Muhammad", 2, 56, 760, False) + \
        part(3, "Count: how many letters are in “Muhammad”? Colour that many stars", "Kitne harf hain?") + \
        f'<div style="display:flex;gap:2mm;justify-content:center;background:#fff;border-radius:4mm;padding:2mm">{"".join(star("13mm", "#2563eb") for _ in range(10))}</div>' + \
        draw_box("🎨 Draw yourself here! (Apni tasveer banao)") + f'<div class="tile" style="flex-direction:row;gap:4mm;background:var(--s)">{E("🌟", 40)}<div class="fred" style="font-size:16px">My name is <span style="color:var(--c)">Muhammad bin Zarkhaiz</span>.<br>It is the name of our beloved Prophet ﷺ!</div></div>'
    return ws("abc", "My Name: Muhammad", ["colour", "trace", "count"], "Colour your name, trace it, and count its letters.",
              "Apna naam rang karo, trace karo aur iske harf gino.", body, "Name recognition and writing", answer="8 letters (M-u-h-a-m-m-a-d) → colour 8 stars",
              tip="Capital M first, then small letters. Praise every try!")


def big_small_ws():
    left = [(f'<span class="fred" style="font-size:46px;color:#1d4ed8">{L}</span>', "") for L in "ABDEGR"]
    right = [(f'<span class="fred" style="font-size:46px;color:#db2777">{l}</span>', "") for l in shuf("abdegr", 5)]
    body = part(1, "Draw a line from each BIG letter to its small letter", "Bare harf ko chhote harf se milao") + match_cols(left, right, gap="50mm")
    return ws("abc", "Big Letter, Small Letter", ["match"], "Match each capital letter to its small letter. Say the sound of each one!",
              "Har bare harf ko uske chhote harf se lakeer se milao, aur awaaz bolo!", body, "Upper & lower case matching",
              answer="A–a, B–b, D–d, E–e, G–g, R–r")


def missing_ws():
    rows = [("A B _ D", "C", ["C", "M", "Z"]), ("E _ G H", "F", ["S", "F", "B"]), ("_ J K L", "I", ["O", "Y", "I"]), ("M N O _", "P", ["P", "A", "T"]),
            ("R S _ U", "T", ["K", "T", "W"]), ("W X Y _", "Z", ["Z", "D", "L"])]
    rr = [(f'<span class="fred" style="font-size:30px;letter-spacing:4px">{s.replace("_", "<span style=color:var(--c)>_</span>")}</span>',
           [(f'<span class="fred" style="font-size:34px">{o}</span>', "") for o in opts]) for s, a, opts in rows]
    body = part(1, "Which letter is missing? Circle it, then write it on the line", "Ghaib harf dhoondo") + circle_rows(rr, cp="62mm") + \
        '<div class="note center">Sing the alphabet song together first! 🎵 A–B–C–D…</div>'
    return ws("abc", "Missing Letters", ["circle", "write", "say"], "Read the letters. Find the missing letter, circle it and write it in the gap.",
              "Harf parho. Ghaib harf dhoondo, us par daira lagao aur khali jagah mein likho.", body, "Alphabet order",
              answer="C, F, I, P, T, Z")


def abc_sheets():
    return [name_ws()] + [letter_ws(L, i) for i, L in enumerate(WORDS)] + [big_small_ws(), missing_ws()]
