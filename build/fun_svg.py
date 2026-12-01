"""SVG illustrations for the Cars, Poems & Stories book (all original, simple line art)."""


def car_svg(w="100%", maxh="70mm", fills=None, numbered=False):
    f = fills or {}
    body, win, wheel, light = f.get("body", "#fff"), f.get("win", "#fff"), f.get("wheel", "#fff"), f.get("light", "#fff")
    nums = ""
    if numbered:
        nums = "".join(f'<text x="{x}" y="{y}" font-size="15" font-family="Fredoka" font-weight="600" fill="#dc2626" text-anchor="middle">{t}</text>'
                       for x, y, t in [(36, 74, 1), (175, 72, 1), (90, 43, 2), (130, 43, 2), (50, 91, 3), (158, 91, 3), (191, 50, 4)])
    return f'''<svg viewBox="0 0 206 106" style="width:{w};max-height:{maxh};display:block;margin:0 auto"><g stroke="#334155" stroke-width="2.6" stroke-linejoin="round">
<path d="M8 72 Q8 56 24 53 L58 48 L76 24 Q81 17 92 17 L136 17 Q146 17 152 25 L170 48 L188 52 Q198 55 198 70 L198 80 Q198 86 192 86 L14 86 Q8 86 8 80 Z" fill="{body}"/>
<path d="M82 26 L108 26 L108 48 L68 48 Z" fill="{win}"/><path d="M114 26 L138 26 Q143 26 146 31 L157 48 L114 48 Z" fill="{win}"/>
<line x1="111" y1="52" x2="111" y2="80" fill="none"/><rect x="186" y="57" width="10" height="9" rx="2" fill="{light}"/>
<circle cx="50" cy="86" r="16" fill="{wheel}"/><circle cx="50" cy="86" r="6" fill="#fff"/><circle cx="158" cy="86" r="16" fill="{wheel}"/><circle cx="158" cy="86" r="6" fill="#fff"/></g>{nums}</svg>'''


def traffic_light_svg(h="80mm"):
    return f'''<svg viewBox="0 0 80 190" style="height:{h};display:block;margin:0 auto"><g stroke="#334155" stroke-width="3">
<rect x="10" y="6" width="60" height="160" rx="14" fill="#e5e7eb"/><rect x="34" y="166" width="12" height="22" fill="#9ca3af"/>
<circle cx="40" cy="38" r="20" fill="#fff"/><circle cx="40" cy="86" r="20" fill="#fff"/><circle cx="40" cy="134" r="20" fill="#fff"/></g>
<g font-family="Fredoka" font-size="9" font-weight="600" text-anchor="middle" fill="#64748b"><text x="40" y="41">red</text><text x="40" y="89">yellow</text><text x="40" y="137">green</text></g></svg>'''


def fish_svg(w="100%", maxh="60mm"):
    return f'''<svg viewBox="0 0 220 130" style="width:{w};max-height:{maxh};display:block;margin:0 auto"><g fill="#fff" stroke="#334155" stroke-width="2.6" stroke-linejoin="round">
<path d="M20 65 Q60 15 130 30 Q165 40 180 65 Q165 90 130 100 Q60 115 20 65 Z"/><path d="M178 65 L212 35 L205 65 L212 95 Z"/>
<path d="M95 32 Q110 10 130 30" /><path d="M95 98 Q108 115 125 100"/><circle cx="55" cy="58" r="7"/><path d="M80 40 Q92 65 80 90" fill="none"/>
<path d="M110 50 q8 6 0 12 M128 56 q8 6 0 12 M110 72 q8 6 0 12" fill="none"/></g>
<g fill="none" stroke="#38bdf8" stroke-width="2.5"><circle cx="12" cy="30" r="5"/><circle cx="24" cy="14" r="7"/></g></svg>'''


def candle_svg(h="62mm"):
    return f'''<svg viewBox="0 0 120 180" style="height:{h};display:block;margin:0 auto"><g fill="#fff" stroke="#334155" stroke-width="2.6" stroke-linejoin="round">
<path d="M60 10 Q78 34 60 56 Q42 34 60 10 Z"/><line x1="60" y1="56" x2="60" y2="66"/><rect x="38" y="66" width="44" height="90" rx="4"/>
<path d="M20 156 H100 Q104 156 104 160 V166 H16 V160 Q16 156 20 156 Z"/></g>
<g stroke="#f59e0b" stroke-width="2" stroke-dasharray="3 4"><line x1="22" y1="30" x2="8" y2="24"/><line x1="98" y1="30" x2="112" y2="24"/><line x1="60" y1="2" x2="60" y2="-6"/></g></svg>'''


def sun_moon_svg(h="44mm"):
    rays = "".join(f'<line x1="{60 + 34 * c:.0f}" y1="{60 + 34 * s:.0f}" x2="{60 + 48 * c:.0f}" y2="{60 + 48 * s:.0f}"/>'
                   for c, s in [(1, 0), (.71, .71), (0, 1), (-.71, .71), (-1, 0), (-.71, -.71), (0, -1), (.71, -.71)])
    return f'''<svg viewBox="0 0 260 120" style="height:{h};display:block;margin:0 auto"><g fill="#fff" stroke="#334155" stroke-width="2.6">
<circle cx="60" cy="60" r="26"/>{rays}<path d="M200 14 A46 46 0 1 0 200 106 A36 36 0 1 1 200 14 Z"/></g></svg>'''


def hand_svg(n, w="22mm"):
    xs = [20, 34, 48, 62]
    fingers = ""
    for i, x in enumerate(xs):
        up = i < min(n, 4)
        fingers += f'<rect x="{x}" y="{4 + i * 4 if up else 47}" width="13" height="{60 - i * 4 if up else 14}" rx="6.5"/>'
    thumb = '<rect x="-4" y="62" width="32" height="13" rx="6.5" transform="rotate(-38 22 72)"/>' if n >= 5 else '<rect x="24" y="68" width="36" height="13" rx="6.5"/>'
    palm = '<rect x="18" y="50" width="60" height="62" rx="18"/>'
    order = fingers + palm + thumb
    return f'<svg viewBox="-10 0 100 120" style="width:{w};display:block"><g fill="#fde2c4" stroke="#92400e" stroke-width="2.4" stroke-linejoin="round">{order}</g></svg>'


def body_svg(h="100%"):
    return f'''<svg viewBox="0 0 200 270" style="width:100%;height:{h};display:block;margin:0 auto"><g stroke="#334155" stroke-width="2.4" stroke-linejoin="round">
<rect x="88" y="96" width="24" height="14" fill="#fde2c4"/>
<path d="M60 112 Q100 100 140 112 L146 175 L54 175 Z" fill="#dbeafe"/><path d="M58 132 H142 M56 152 H144" stroke="#60a5fa" stroke-width="7"/>
<path d="M60 114 L32 150" stroke-width="16" stroke-linecap="round" stroke="#fde2c4"/><path d="M140 114 L168 150" stroke-width="16" stroke-linecap="round" stroke="#fde2c4"/>
<rect x="66" y="175" width="68" height="34" rx="4" fill="#3b82f6"/><rect x="74" y="209" width="20" height="30" fill="#fde2c4"/><rect x="106" y="209" width="20" height="30" fill="#fde2c4"/>
<circle cx="100" cy="58" r="42" fill="#fde2c4"/><path d="M58 52 Q60 12 100 14 Q142 12 142 52 Q128 34 100 36 Q74 34 58 52 Z" fill="#92400e"/></g>
<g fill="#fff" stroke="#64748b" stroke-width="2" stroke-dasharray="5 4">
<ellipse cx="84" cy="56" rx="10" ry="8"/><ellipse cx="116" cy="56" rx="10" ry="8"/><ellipse cx="100" cy="72" rx="7" ry="8"/><ellipse cx="100" cy="88" rx="14" ry="7"/>
<ellipse cx="56" cy="62" rx="8" ry="12"/><ellipse cx="144" cy="62" rx="8" ry="12"/>
<circle cx="28" cy="160" r="15"/><circle cx="172" cy="160" r="15"/><ellipse cx="80" cy="250" rx="20" ry="11"/><ellipse cx="120" cy="250" rx="20" ry="11"/></g></svg>'''


def ghost(e, x, y, size):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="middle" font-family="Noto Color Emoji" style="filter:grayscale(1);opacity:.22">{e}</text>'


def plate_svg(h="100%"):
    return f'''<svg viewBox="0 0 320 230" style="width:100%;height:{h};display:block;margin:0 auto">
<rect x="40" y="25" width="230" height="200" rx="10" fill="#fee2e2" stroke="#fca5a5" stroke-width="2" transform="rotate(-6 155 125)"/>
<g stroke="#475569" stroke-width="3" fill="#e5e7eb"><rect x="22" y="70" width="10" height="110" rx="5"/><path d="M14 40 v30 q13 10 26 0 v-30" fill="none"/>
<rect x="292" y="80" width="10" height="100" rx="5"/><path d="M297 40 q14 20 0 45" fill="#e5e7eb"/></g>
<circle cx="155" cy="125" r="98" fill="#fff" stroke="#3b82f6" stroke-width="8"/><path d="M155 32 V218 M62 125 H248" stroke="#cbd5e1" stroke-width="4"/>
<g fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="6 5"><circle cx="110" cy="82" r="32"/><circle cx="200" cy="82" r="32"/><circle cx="110" cy="168" r="32"/><circle cx="200" cy="168" r="32"/>
<path d="M262 6 H312 L304 64 H270 Z"/></g>
{ghost("🍗", 110, 96, 38)}{ghost("🥦", 200, 96, 38)}{ghost("🍚", 110, 182, 38)}{ghost("🍎", 200, 182, 38)}{ghost("🥛", 287, 48, 30)}</svg>'''


def caterpillar_svg(h="100%"):
    pos = [(140, 70), (206, 70), (272, 70), (338, 70), (404, 70), (462, 132), (404, 196), (338, 196), (272, 196), (206, 196)]
    circles = "".join(f'<circle cx="{x}" cy="{y}" r="33" fill="#fff" stroke="#334155" stroke-width="3"/><text x="{x}" y="{y + 5}" font-size="13" font-family="Fredoka" text-anchor="middle" fill="#cbd5e1">{i}</text>' for i, (x, y) in enumerate(pos, 1))
    return f'''<svg viewBox="0 0 520 250" style="width:100%;height:{h};display:block;margin:0 auto">{circles}
<circle cx="150" cy="190" r="13" fill="#86efac" stroke="#334155" stroke-width="3"/>
<g stroke="#334155" stroke-width="3"><line x1="58" y1="38" x2="48" y2="12"/><line x1="86" y1="36" x2="96" y2="10"/><circle cx="48" cy="10" r="7" fill="#4ade80"/><circle cx="96" cy="8" r="7" fill="#4ade80"/>
<circle cx="72" cy="72" r="40" fill="#86efac"/><circle cx="58" cy="62" r="12" fill="#fff"/><circle cx="86" cy="62" r="12" fill="#fff"/></g>
<circle cx="60" cy="64" r="5" fill="#111"/><circle cx="88" cy="64" r="5" fill="#111"/><path d="M58 86 Q72 98 86 86" fill="none" stroke="#334155" stroke-width="3" stroke-linecap="round"/>
<circle cx="48" cy="80" r="5" fill="#f9a8d4"/><circle cx="96" cy="80" r="5" fill="#f9a8d4"/></svg>'''


def bus_svg(w="100%", maxh="55mm"):
    wins = "".join(f'<rect x="{30 + i * 34}" y="24" width="26" height="24" rx="3" fill="#fff"/>' for i in range(5))
    return f'''<svg viewBox="0 0 230 112" style="width:{w};max-height:{maxh};display:block;margin:0 auto"><g stroke="#334155" stroke-width="2.6" stroke-linejoin="round">
<rect x="14" y="12" width="206" height="76" rx="12" fill="#fff"/>{wins}<rect x="198" y="24" width="16" height="44" rx="3" fill="#fff"/>
<line x1="14" y1="60" x2="220" y2="60"/><circle cx="58" cy="88" r="15" fill="#fff"/><circle cx="178" cy="88" r="15" fill="#fff"/></g></svg>'''


# ---------- build-with-shapes puzzles: (svg element template with {f} for fill, bbox x,y,w,h, colour) ----------
HOUSE = [
    ('<path d="M58 72 L120 22 L182 72 Z" fill="{f}"/>', (58, 22, 124, 50), "#ef4444"),
    ('<rect x="70" y="72" width="100" height="80" fill="{f}"/>', (70, 72, 100, 80), "#fde68a"),
    ('<rect x="108" y="112" width="24" height="40" rx="2" fill="{f}"/>', (108, 112, 24, 40), "#92400e"),
    ('<rect x="80" y="86" width="20" height="20" fill="{f}"/>', (80, 86, 20, 20), "#7dd3fc"),
    ('<rect x="140" y="86" width="20" height="20" fill="{f}"/>', (140, 86, 20, 20), "#7dd3fc"),
    ('<circle cx="30" cy="28" r="16" fill="{f}"/>', (14, 12, 32, 32), "#facc15"),
    ('<circle cx="200" cy="96" r="20" fill="{f}"/>', (180, 76, 40, 40), "#22c55e"),
    ('<rect x="195" y="116" width="10" height="36" fill="{f}"/>', (195, 116, 10, 36), "#a16207"),
]
CAR = [
    ('<rect x="14" y="56" width="192" height="40" rx="8" fill="{f}"/>', (14, 56, 192, 40), "#ef4444"),
    ('<path d="M58 56 L82 20 L150 20 L172 56 Z" fill="{f}"/>', (58, 20, 114, 36), "#f87171"),
    ('<rect x="86" y="27" width="28" height="22" rx="2" fill="{f}"/>', (86, 27, 28, 22), "#7dd3fc"),
    ('<rect x="120" y="27" width="28" height="22" rx="2" fill="{f}"/>', (120, 27, 28, 22), "#7dd3fc"),
    ('<circle cx="58" cy="96" r="19" fill="{f}"/>', (39, 77, 38, 38), "#374151"),
    ('<circle cx="164" cy="96" r="19" fill="{f}"/>', (145, 77, 38, 38), "#374151"),
    ('<circle cx="198" cy="68" r="7" fill="{f}"/>', (191, 61, 14, 14), "#facc15"),
]


def puzzle_target(pieces, vb, w_mm, extra=""):
    els = "".join(p.format(f="#fff") for p, _, _ in pieces)
    return (f'<svg viewBox="{vb}" style="width:{w_mm}mm;display:block;margin:0 auto">{extra}'
            f'<g stroke="#475569" stroke-width="2" stroke-dasharray="6 4" stroke-linejoin="round">{els}</g></svg>')


def puzzle_pieces(pieces, scale):
    out = ""
    for p, (x, y, w, h), col in pieces:
        out += (f'<svg viewBox="{x - 3} {y - 3} {w + 6} {h + 6}" style="width:{(w + 6) * scale:.1f}mm;flex:none">'
                f'<g stroke="#334155" stroke-width="1.6" stroke-dasharray="4 3">{p.format(f=col)}</g></svg>')
    return f'<div style="display:flex;flex-wrap:wrap;gap:4mm 6mm;align-items:center;justify-content:center">{out}</div>'
