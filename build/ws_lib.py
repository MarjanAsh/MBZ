"""Framework for the MBZ Worksheet Book: page template, reward strip, and drawing helpers."""
import random
from lib import CHILD

WSEC = {
    # key: (label, colour, soft, icon, badge name, badge emoji)
    "pre":   ("Pencil Power",               "#0369a1", "#e0f2fe", "✏️", "Pencil Power Pro",    "✏️"),
    "abc":   ("Alphabet Hero",              "#1d4ed8", "#dbeafe", "🔤", "Alphabet Hero",       "🔤"),
    "urdu":  ("Urdu Alif Bay",              "#a16207", "#fef9c3", "✍️", "Alif Bay Hero",       "✍️"),
    "num":   ("Number Star",                "#ea580c", "#ffedd5", "🔢", "Number Star",         "🔢"),
    "think": ("Shapes, Patterns & Puzzles", "#0d9488", "#ccfbf1", "🧩", "Puzzle Champion",     "🧩"),
    "world": ("My World & Me",              "#be185d", "#fce7f3", "🌍", "Helping Hands Award", "🤲"),
    "isl":   ("Little Muslim Star",         "#15803d", "#dcfce7", "🕌", "Little Muslim Star",  "🌙"),
    "poem":  ("Poems & Rhymes",             "#db2777", "#fce7f3", "🎵", "Poem Star",           "🎵"),
    "story": ("Car Stories",                "#0369a1", "#e0f2fe", "📖", "Story Listener",      "📖"),
    "car":   ("Car Club",                   "#dc2626", "#fee2e2", "🚗", "Car Champion",        "🏎️"),
    "cut":   ("Cut, Paste & Match",         "#7c3aed", "#ede9fe", "✂️", "Cut & Paste Pro",     "✂️"),
    "ai":    ("Smart Thinker",              "#6d28d9", "#ede9fe", "🤖", "Smart Thinker",       "🤖"),
    "gen":   ("Worksheet Book",             "#b45309", "#fef3c7", "⭐", "",                    "⭐"),
}

ACT = {
    "trace": ("✏️", "Trace", "Trace karo"), "colour": ("🖍️", "Colour", "Rang bharo"), "circle": ("⭕", "Circle", "Daira lagao"),
    "match": ("🔗", "Match", "Lakeer milao"), "cut": ("✂️", "Cut & paste", "Kaat kar chipkao"), "count": ("🔢", "Count", "Gino"),
    "say": ("🗣️", "Say", "Bolo"), "draw": ("🎨", "Draw", "Tasveer banao"), "write": ("📝", "Write", "Likho"),
    "tick": ("✅", "Tick", "Nishan lagao"), "order": ("🔢", "Order", "Tarteeb do"), "maze": ("🧭", "Find the way", "Rasta dhoondo"),
}

PRAISE = ["Well done Muhammad bin Zarkhaiz!", "MashaAllah! Great work!", "You are doing great!", "Star of the day! ⭐",
          "Keep learning!", "BarakAllahu feek!", "I'm so proud of you!", "You tried so hard!", "SubhanAllah, beautiful work!"]

REG = []  # every worksheet registers here: number, section, title, answer

WS_CSS = r"""
.ws{gap:2.6mm}
.wsh{display:flex;align-items:center;gap:3.5mm;background:var(--s);border-radius:6mm;padding:2.4mm 4mm}
.wsh .ic{font-size:30px;line-height:1;width:14mm;height:14mm;border-radius:50%;background:#fff;display:grid;place-items:center;flex:none;box-shadow:0 0 0 2.5px var(--c)}
.wsh .tag{font-family:Fredoka;font-weight:600;font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--c)}
.wsh h2{font-size:24px;color:#111827}
.namebox{margin-left:auto;background:#fff;border:2px solid var(--c);border-radius:4mm;padding:1.3mm 3mm;font-size:10.5px;flex:none}
.wsi{display:flex;gap:2.4mm;align-items:center;border:2.5px solid var(--c);border-radius:5mm;padding:1.8mm 3mm;background:#fff}
.act{display:flex;flex-direction:column;align-items:center;justify-content:center;width:16mm;height:14mm;background:var(--s);border-radius:3mm;flex:none}
.act .em{font-size:22px;line-height:1}.act b{font-family:Fredoka;font-size:9.5px;font-weight:600;margin-top:.6mm}
.wsi .en{font-family:Fredoka;font-weight:500;font-size:15px;line-height:1.25;color:#111827}
.wsi .ur{font-size:12px;color:#6b7280;font-style:italic;margin-top:.5mm;line-height:1.3}
.wsb{flex:1;min-height:0;display:flex;flex-direction:column;gap:2.2mm}
.part{font-family:Fredoka;font-weight:600;font-size:13.5px;color:var(--c);display:flex;align-items:center;gap:2mm}
.part .n{background:var(--c);color:#fff;border-radius:50%;width:6.5mm;height:6.5mm;display:grid;place-items:center;font-size:12px;flex:none}
.part .ru{font-weight:400;font-size:11px;font-family:Nunito}
.rw{display:flex;align-items:center;gap:4mm;background:linear-gradient(90deg,#fef3c7,#fffbeb);border:2.5px dashed #f59e0b;border-radius:5mm;padding:1.8mm 4mm}
.rwl{font-size:9.5px;color:#92400e;font-weight:700}
.stk{width:17mm;height:17mm;border:2.5px dashed #f59e0b;border-radius:50%;display:grid;place-items:center;text-align:center;font-size:8.5px;color:#b45309;line-height:1.1;background:#fff;flex:none}
.lab{font-size:11px;font-weight:800;color:#374151;margin-top:.6mm;font-family:Fredoka;line-height:1.1}
.mdot{width:4.5mm;height:4.5mm;border-radius:50%;background:var(--c);flex:none;box-shadow:0 0 0 2px #fff,0 0 0 3.5px var(--c)}
.tile{background:#fff;border:2.5px solid var(--s);border-radius:4mm;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:1.5mm}
.crow{display:flex;align-items:center;gap:3mm;background:#fff;border:2.5px solid var(--s);border-radius:4mm;padding:1.4mm 3mm}
.cp{width:46mm;font-family:Fredoka;font-weight:500;font-size:13px;flex:none;line-height:1.2}
.opt{flex:1;display:flex;flex-direction:column;align-items:center}
.nbox{width:11mm;height:11mm;border:2.5px solid var(--c);border-radius:2.5mm;background:#fff;flex:none}
.cuts{border-top:2.5px dashed #64748b;padding-top:1.4mm}
.cuti{flex:1;border:2px dashed #64748b;margin-left:-2px;display:flex;flex-direction:column;align-items:center;justify-content:center;background:#fff}
.paste{flex:1;border:3px dashed var(--c);border-radius:5mm;background:var(--s);display:flex;flex-direction:column;align-items:center;padding:2mm}
.yn{display:flex;gap:2mm;margin-top:1mm}
.yn span{width:12mm;height:9mm;border:2.5px solid #d1d5db;border-radius:2.5mm;display:grid;place-items:center;font-size:15px;font-weight:800;font-family:Fredoka}
.ws .ft{bottom:6mm}
"""

STAR_PATH = "M12 2.2l2.95 6.3 6.9.75-5.15 4.7 1.45 6.85L12 17.3l-6.15 3.5 1.45-6.85L2.15 9.25l6.9-.75z"


def star(w="10mm", stroke="#f59e0b", fill="#fff"):
    return f'<svg viewBox="0 0 24 24" width="{w}" height="{w}"><path d="{STAR_PATH}" fill="{fill}" stroke="{stroke}" stroke-width="1.5" stroke-linejoin="round"/></svg>'


def reward_strip(praise):
    return f'''<div class="rw">
<div class="fred" style="font-size:15px;color:#b45309;line-height:1.1">🌟 I did it!<div class="ru" style="font-size:10px;font-family:Nunito">Kaam mukammal!</div></div>
<div class="center"><div style="display:flex;gap:1mm">{star() * 3}</div><div class="rwl">Colour my stars</div></div>
<div class="center"><div class="em" style="font-size:20px;letter-spacing:2mm">😊🙂😐</div><div class="rwl">Circle my feeling</div></div>
<div class="stk">Sticker<br>here</div>
<div style="flex:1;text-align:center"><div class="fred" style="font-size:13.5px;color:#15803d">{praise}</div><div class="rwl" style="margin-top:1.6mm">Parent ✔ ____________________</div></div></div>'''


def ws(sec, title, actions, en, ur, body, skill, answer=None, tip=""):
    label, c, s, ic, _, _ = WSEC[sec]
    n = len(REG) + 1
    REG.append(dict(n=n, sec=sec, title=title, answer=answer))
    acts = "".join(f'<div class="act"><span class="em">{ACT[a][0]}</span><b>{ACT[a][1]}</b></div>' for a in actions)
    tipt = f" &nbsp;·&nbsp; 👩‍🏫 <b>Parent tip:</b> {tip}" if tip else ""
    return {"sec": sec, "html": f'''<section class="page ws" style="--c:{c};--s:{s}">
<div class="wsh"><div class="ic em">{ic}</div><div><div class="tag">Worksheet {n} · {label}</div><h2>{title}</h2></div>
<div class="namebox"><div><b>Name:</b> {CHILD}</div><div style="margin-top:1.4mm"><b>Date:</b> _______________</div></div></div>
<div class="wsi">{acts}<div><div class="en">{en}</div><div class="ur">{ur}</div></div></div>
<div class="wsb">{body}</div>
{reward_strip(PRAISE[n % len(PRAISE)])}
<div class="ft"><span class="il">🎯 <b>Skill:</b> {skill}{tipt}</span><span class="pn">{{PN}}</span></div></section>'''}


# ---------------------------------------------------------------- small helpers
def E(e, size=30, extra=""):
    return f'<span class="em" style="font-size:{size}px;line-height:1.05;{extra}">{e}</span>'


def part(n, text, ur=""):
    u = f' <span class="ru">({ur})</span>' if ur else ""
    return f'<div class="part"><span class="n">{n}</span><span>{text}{u}</span></div>'


def shuf(lst, seed):
    r = random.Random(seed)
    l = list(lst)
    r.shuffle(l)
    return l


def grow(html, extra=""):
    return f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;{extra}">{html}</div>'


def tiles(items, cols, size=44, h=None, label_size=11):
    hh = f"height:{h};" if h else ""
    return f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:2.4mm;flex:1">' + "".join(
        f'<div class="tile" style="{hh}">{E(e, size)}<div class="lab" style="font-size:{label_size}px">{l}</div></div>' for e, l in items) + "</div>"


def match_cols(left, right, size=40, gap="34mm", tw="30mm"):
    def col(items, side):
        rev = "flex-direction:row-reverse;" if side == "r" else ""
        return '<div style="display:flex;flex-direction:column;justify-content:space-around">' + "".join(
            f'<div style="display:flex;align-items:center;gap:4mm;{rev}"><div class="tile" style="width:{tw};min-height:20mm">{e if e.startswith("<") else E(e, size)}<div class="lab">{l}</div></div><span class="mdot"></span></div>'
            for e, l in items) + "</div>"
    return f'<div style="flex:1;display:grid;grid-template-columns:auto auto;justify-content:center;column-gap:{gap}">{col(left, "l")}{col(right, "r")}</div>'


def circle_rows(rows, size=38, cp="46mm"):
    out = ""
    for prompt, opts in rows:
        out += f'<div class="crow"><div class="cp" style="width:{cp}">{prompt}</div>' + "".join(
            f'<div class="opt">{e if str(e).startswith("<") else E(e, size)}<div class="lab">{l}</div></div>' for e, l in opts) + "</div>"
    return f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-around;gap:2mm">{out}</div>'


def yes_no(items, cols=2, size=42, yes="✔", no="✖"):
    return f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:2.6mm;flex:1">' + "".join(
        f'<div class="tile" style="flex-direction:row;gap:3mm;justify-content:flex-start;padding:2mm 3mm">{E(e, size)}<div style="flex:1"><div class="fred" style="font-size:13px;line-height:1.2">{t}</div>'
        f'<div class="yn"><span style="color:#16a34a">{yes}</span><span style="color:#dc2626">{no}</span></div></div></div>' for e, t in items) + "</div>"


def order_cards(items, cols=None, size=48):
    cols = cols or len(items)
    return f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:2.6mm">' + "".join(
        f'<div class="tile" style="padding:2mm">{E(e, size)}<div class="lab">{l}</div><div class="nbox" style="margin-top:1.4mm"></div></div>' for e, l in items) + "</div>"


def cut_strip(items, size=34, h="25mm"):
    return ('<div class="cuts"><div class="note" style="margin-bottom:1mm">✂️ <b>Cut out</b> these pictures along the dashed lines, then <b>paste</b> them in the right box. <span class="ru">(Dotted lakeer par kaato aur sahi dabbe mein chipkao.)</span></div>'
            f'<div style="display:flex;padding-left:2px">' + "".join(
                f'<div class="cuti" style="height:{h}">{E(e, size)}<div class="lab">{l}</div></div>' for e, l in items) + "</div></div>")


def paste_boxes(boxes):
    return '<div style="display:flex;gap:4mm;flex:1">' + "".join(
        f'<div class="paste"><div class="fred" style="font-size:17px;color:var(--c)">{E(e, 30)} {t}</div><div class="ru" style="font-size:10.5px">{u}</div></div>' for e, t, u in boxes) + "</div>"


def draw_box(label="", extra=""):
    return f'<div style="flex:1;min-height:20mm;border:3px dashed var(--c);border-radius:5mm;background:#fff;padding:2mm 3mm;{extra}"><span class="fred" style="font-size:12px;color:var(--c)">{label}</span></div>'


def write_line(w="40mm"):
    return f'<span style="display:inline-block;width:{w};border-bottom:2.5px dotted #64748b;height:7mm"></span>'


# ---------------------------------------------------------------- SVG drawing helpers
def trace_row(item, n=6, size=60, width=760, model=True, color="#93c5fd", font="Fredoka", weight=500, arabic=False):
    h = int(size * (1.55 if arabic else 1.2))
    base = h * (0.7 if arabic else 0.82)
    g = f'''<line x1="0" y1="{base:.0f}" x2="{width}" y2="{base:.0f}" stroke="#f87171" stroke-width="1.6"/>
<line x1="0" y1="{h*0.14:.0f}" x2="{width}" y2="{h*0.14:.0f}" stroke="#93c5fd" stroke-width="1.2"/>
<line x1="0" y1="{h*0.48:.0f}" x2="{width}" y2="{h*0.48:.0f}" stroke="#cbd5e1" stroke-width="1.2" stroke-dasharray="6 5"/>'''
    total = n + (1 if model else 0)
    step = width / total
    txt = ""
    for i in range(total):
        x = step * i + step / 2
        solid = model and i == 0
        if solid:
            style = 'fill="#475569"'
        elif arabic:
            style = 'fill="#dcfce7" stroke="#4ade80" stroke-width="1.4" stroke-dasharray="3 2"'
        else:
            style = f'fill="#eef2f7" stroke="{color}" stroke-width="{max(1.3, size / 34):.1f}" stroke-dasharray="{size / 15:.1f} {size / 24:.1f}"'
        dir_ = 'direction="rtl"' if arabic else ""
        txt += f'<text x="{x:.0f}" y="{base:.0f}" font-size="{size}" font-family="{font}" font-weight="{weight}" text-anchor="middle" {dir_} {style}>{item}</text>'
        if not solid and not arabic:
            pass
    return f'<svg viewBox="0 0 {width} {h}" width="100%" style="display:block;background:#fff;border-radius:3mm">{g}{txt}</svg>'


def outline_text(text, size=150, width=360, height=None, font="Fredoka", weight=600, stroke="#334155", arabic=False):
    height = height or int(size * 1.08)
    d = 'direction="rtl"' if arabic else ""
    return f'<svg viewBox="0 0 {width} {height}" width="100%" style="display:block"><text x="{width/2}" y="{height*0.82:.0f}" font-size="{size}" font-family="{font}" font-weight="{weight}" text-anchor="middle" {d} fill="#fff" stroke="{stroke}" stroke-width="3" stroke-linejoin="round">{text}</text></svg>'


def shape_svg(kind, w=60, dashed=True, fill="#fff", stroke="#475569", sw=3):
    p = {
        "circle": '<circle cx="50" cy="50" r="40"/>',
        "square": '<rect x="12" y="12" width="76" height="76" rx="3"/>',
        "triangle": '<path d="M50 8 L92 88 H8z"/>',
        "rectangle": '<rect x="4" y="26" width="92" height="50" rx="3"/>',
        "oval": '<ellipse cx="50" cy="50" rx="44" ry="28"/>',
        "star": '<path d="M50 6 L61 38 H95 L67 58 L78 92 L50 72 L22 92 L33 58 L5 38 H39z"/>',
        "heart": '<path d="M50 88 C10 60 6 30 26 18 C40 10 50 24 50 30 C50 24 60 10 74 18 C94 30 90 60 50 88z"/>',
        "diamond": '<path d="M50 6 L90 50 L50 94 L10 50z"/>',
        "crescent": '<path d="M62 8 A42 42 0 1 0 62 92 A34 34 0 1 1 62 8z"/>',
    }[kind]
    da = ' stroke-dasharray="7 6"' if dashed else ""
    return f'<svg viewBox="0 0 100 100" width="{w}" height="{w}"><g fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"{da}>{p}</g></svg>'


def balloon(w=40, num=None, fill="#fff"):
    t = f'<text x="25" y="35" font-size="20" font-family="Fredoka" font-weight="600" text-anchor="middle" fill="#334155">{num}</text>' if num is not None else ""
    return f'<svg viewBox="0 0 50 80" width="{w}"><ellipse cx="25" cy="28" rx="20" ry="24" fill="{fill}" stroke="#475569" stroke-width="2.5"/><path d="M21 52 L25 57 L29 52z" fill="#fff" stroke="#475569" stroke-width="2"/><path d="M25 57 Q20 66 26 72 Q31 77 25 80" fill="none" stroke="#475569" stroke-width="1.6"/>{t}</svg>'


def heart(w=34):
    return shape_svg("heart", w, dashed=False, sw=4)


def prayer_mat(w=40):
    return f'<svg viewBox="0 0 40 60" width="{w}"><rect x="3" y="3" width="34" height="54" rx="3" fill="#fff" stroke="#475569" stroke-width="2.5"/><path d="M10 22 Q20 6 30 22 V50 H10z" fill="none" stroke="#475569" stroke-width="2"/><path d="M3 8 H37 M3 52 H37" stroke="#475569" stroke-width="1.2" stroke-dasharray="2 2"/></svg>'


def masjid_outline(w=300):
    return f'''<svg viewBox="0 0 200 150" width="{w}" style="display:block;margin:0 auto"><g fill="#fff" stroke="#334155" stroke-width="2.6" stroke-linejoin="round">
<path d="M150 14a14 14 0 1 0 12 22 11 11 0 1 1-12-22z"/>
<rect x="16" y="44" width="16" height="92" rx="2"/><path d="M16 44l8-20 8 20z"/><circle cx="24" cy="20" r="3.5"/>
<rect x="168" y="44" width="16" height="92" rx="2"/><path d="M168 44l8-20 8 20z"/><circle cx="176" cy="20" r="3.5"/>
<path d="M60 84 Q60 36 100 28 Q140 36 140 84z"/><rect x="98.5" y="14" width="3" height="14"/>
<rect x="44" y="82" width="112" height="54" rx="3"/>
<path d="M88 136v-28a12 12 0 0 1 24 0v28z"/>
<path d="M56 116v-13a7 7 0 0 1 14 0v13z"/><path d="M130 116v-13a7 7 0 0 1 14 0v13z"/>
<rect x="6" y="136" width="188" height="7" rx="3"/></g>
<path d="M104 6a5 5 0 1 0 0 8 4 4 0 1 1 0-8z" fill="#fff" stroke="#334155" stroke-width="2"/></svg>'''


def whale_outline(w=330):
    return f'''<svg viewBox="0 0 240 140" width="{w}" style="display:block;margin:0 auto"><g fill="#fff" stroke="#334155" stroke-width="2.6" stroke-linejoin="round">
<path d="M20 80 Q24 36 90 34 Q160 32 186 70 Q196 50 222 40 Q214 66 224 92 Q198 86 186 84 Q166 118 96 118 Q30 118 20 80z"/>
<path d="M60 100 Q70 112 84 104" fill="none"/><circle cx="58" cy="66" r="5"/>
<path d="M30 92 Q60 98 100 96" fill="none" stroke-dasharray="5 4"/>
<path d="M96 30 Q92 14 84 8 M96 30 Q100 12 110 8 M96 30 Q96 16 97 4" fill="none"/></g>
<path d="M0 128 Q20 120 40 128 T80 128 T120 128 T160 128 T200 128 T240 128" fill="none" stroke="#38bdf8" stroke-width="3"/></svg>'''


def ark_outline(w=250):
    return f'''<svg viewBox="0 0 200 110" width="{w}" style="display:block;margin:0 auto"><g fill="#fff" stroke="#334155" stroke-width="2.6" stroke-linejoin="round">
<path d="M10 60 H190 L170 96 H30z"/><rect x="50" y="30" width="100" height="30"/><path d="M44 30 L100 8 L156 30z"/>
<rect x="64" y="38" width="14" height="12"/><rect x="93" y="38" width="14" height="12"/><rect x="122" y="38" width="14" height="12"/>
<path d="M30 72 H170" fill="none" stroke-dasharray="6 4"/></g>
<path d="M0 104 Q15 96 30 104 T60 104 T90 104 T120 104 T150 104 T180 104 T210 104" fill="none" stroke="#38bdf8" stroke-width="3"/></svg>'''


def robot_outline(w=150):
    return f'''<svg viewBox="0 0 120 130" width="{w}" style="display:block;margin:0 auto"><g fill="#fff" stroke="#334155" stroke-width="3" stroke-linejoin="round">
<line x1="60" y1="8" x2="60" y2="22"/><circle cx="60" cy="8" r="6"/><rect x="22" y="22" width="76" height="52" rx="16"/>
<circle cx="44" cy="46" r="8"/><circle cx="76" cy="46" r="8"/><path d="M46 60 Q60 70 74 60" fill="none"/>
<rect x="30" y="80" width="60" height="40" rx="10"/><circle cx="52" cy="98" r="5"/><circle cx="68" cy="98" r="5"/>
<rect x="8" y="84" width="16" height="8" rx="4"/><rect x="96" y="84" width="16" height="8" rx="4"/></g></svg>'''


def face_blank(w=34):
    return f'<svg viewBox="0 0 60 60" width="{w}mm" height="{w}mm"><circle cx="30" cy="30" r="27" fill="#fff" stroke="#475569" stroke-width="2.5"/></svg>'


def maze(seed, cols=6, rows=6, start="👦", end="🕌", cell=40):
    r = random.Random(seed)
    W, H = cols * cell, rows * cell
    walls = {(c, rr, d) for c in range(cols) for rr in range(rows) for d in "NESW"}
    seen = set()
    stack = [(0, 0)]
    seen.add((0, 0))
    D = {"N": (0, -1, "S"), "S": (0, 1, "N"), "E": (1, 0, "W"), "W": (-1, 0, "E")}
    while stack:
        c, rr = stack[-1]
        nb = [(d, c + dx, rr + dy, o) for d, (dx, dy, o) in D.items() if 0 <= c + dx < cols and 0 <= rr + dy < rows and (c + dx, rr + dy) not in seen]
        if not nb:
            stack.pop()
            continue
        d, nc, nr, o = r.choice(nb)
        walls.discard((c, rr, d))
        walls.discard((nc, nr, o))
        seen.add((nc, nr))
        stack.append((nc, nr))
    walls.discard((0, 0, "W"))
    walls.discard((cols - 1, rows - 1, "E"))
    lines = ""
    for (c, rr, d) in walls:
        x, y = c * cell, rr * cell
        seg = {"N": (x, y, x + cell, y), "S": (x, y + cell, x + cell, y + cell), "W": (x, y, x, y + cell), "E": (x + cell, y, x + cell, y + cell)}[d]
        lines += f'<line x1="{seg[0]}" y1="{seg[1]}" x2="{seg[2]}" y2="{seg[3]}"/>'
    pad = 34
    return f'''<svg viewBox="{-pad} -6 {W + 2*pad} {H + 12}" style="display:block;width:100%;height:100%">
<rect x="0" y="0" width="{W}" height="{H}" fill="#fff"/>
<g stroke="var(--c)" stroke-width="5" stroke-linecap="round">{lines}</g>
<text x="{-pad/2}" y="{cell*0.68}" font-size="{cell*0.62}" text-anchor="middle" font-family="Noto Color Emoji">{start}</text>
<text x="{W + pad/2}" y="{H - cell*0.32}" font-size="{cell*0.62}" text-anchor="middle" font-family="Noto Color Emoji">{end}</text></svg>'''


def dot_to_dot(points, w=200, h=200, size=4, extra=""):
    dots = ""
    for i, (x, y) in enumerate(points, 1):
        dots += f'<circle cx="{x}" cy="{y}" r="{size}" fill="#1f2937"/><text x="{x + 6}" y="{y - 6}" font-size="11" font-family="Fredoka" font-weight="600" fill="var(--c)">{i}</text>'
    sx, sy = points[0]
    return f'<svg viewBox="-10 -10 {w + 30} {h + 20}" style="display:block;width:100%;height:100%">{extra}{dots}<text x="{sx - 4}" y="{sy + 18}" font-size="9" font-family="Fredoka" fill="#16a34a">start</text></svg>'


def big_ten_frame(n=0, cell=13):
    dot = "<div style='width:70%;height:70%;border-radius:50%;background:#f97316'></div>"
    return f'<div style="display:inline-grid;grid-template-columns:repeat(5,{cell}mm);border:2.5px solid #475569;background:#fff">' + "".join(
        f'<div style="width:{cell}mm;height:{cell}mm;border:1.5px solid #94a3b8;display:grid;place-items:center">{dot if i < n else ""}</div>' for i in range(10)) + "</div>"


def robot_grid(size, start, goal, rocks=(), cell=19):
    cells = ""
    for r in range(size):
        for c in range(size):
            e = "🤖" if (r, c) == start else "🍎" if (r, c) == goal else "🪨" if (r, c) in rocks else ""
            bg = "#f5f3ff" if (r + c) % 2 else "#fff"
            cells += f'<div style="width:{cell}mm;height:{cell}mm;border:1.5px solid #c4b5fd;background:{bg};display:grid;place-items:center"><span class="em" style="font-size:34px">{e}</span></div>'
    return f'<div style="display:inline-grid;grid-template-columns:repeat({size},{cell}mm);border:3px solid var(--c);border-radius:2mm">{cells}</div>'
