"""Shared helpers, CSS and SVG illustrations for the MBZ homeschool workbook."""

CHILD = "Muhammad bin Zarkhaiz"

SECTIONS = {
    # key: (label, main colour, soft colour, icon)
    "start":    ("Welcome",            "#0f766e", "#ccfbf1", "🌙"),
    "routine":  ("Daily Routine",      "#0369a1", "#e0f2fe", "⏰"),
    "week":     ("Weekly Plan",        "#c2410c", "#ffedd5", "📅"),
    "academic": ("Academic Learning",  "#1d4ed8", "#dbeafe", "🔤"),
    "fun":      ("Fun Learning",       "#be185d", "#fce7f3", "🎨"),
    "islamic":  ("Islamic Learning",   "#15803d", "#dcfce7", "🕌"),
    "ai":       ("AI & Smart Thinking", "#6d28d9", "#ede9fe", "🤖"),
    "reward":   ("Rewards & Motivation", "#b45309", "#fef3c7", "⭐"),
    "parent":   ("Parent Guide",       "#0e7490", "#cffafe", "👨‍👩‍👦"),
    "monthly":  ("Monthly Goals",      "#7c2d12", "#fed7aa", "🗓️"),
    "progress": ("Progress Tracker",   "#9d174d", "#fbcfe8", "📈"),
}

CSS = r"""
@font-face{font-family:Fredoka;font-weight:400;src:url(../assets/fonts/fredoka-latin-400-normal.woff2) format('woff2')}
@font-face{font-family:Fredoka;font-weight:500;src:url(../assets/fonts/fredoka-latin-500-normal.woff2) format('woff2')}
@font-face{font-family:Fredoka;font-weight:600;src:url(../assets/fonts/fredoka-latin-600-normal.woff2) format('woff2')}
@font-face{font-family:Fredoka;font-weight:700;src:url(../assets/fonts/fredoka-latin-700-normal.woff2) format('woff2')}
@font-face{font-family:Nunito;font-weight:400;src:url(../assets/fonts/nunito-latin-400-normal.woff2) format('woff2')}
@font-face{font-family:Nunito;font-weight:600;src:url(../assets/fonts/nunito-latin-600-normal.woff2) format('woff2')}
@font-face{font-family:Nunito;font-weight:700;src:url(../assets/fonts/nunito-latin-700-normal.woff2) format('woff2')}
@font-face{font-family:Nunito;font-weight:800;src:url(../assets/fonts/nunito-latin-800-normal.woff2) format('woff2')}
@font-face{font-family:Amiri;font-weight:400;src:url(../assets/fonts/amiri-arabic-400-normal.woff2) format('woff2')}
@font-face{font-family:Amiri;font-weight:700;src:url(../assets/fonts/amiri-arabic-700-normal.woff2) format('woff2')}

@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{background:#d6d3d1;font-family:Nunito,'Noto Color Emoji',sans-serif;color:#1f2937;font-size:11.5px;line-height:1.38}
.page{width:210mm;height:297mm;margin:10mm auto;background:#fffdf7;position:relative;overflow:hidden;
  padding:11mm 11mm 13mm;display:flex;flex-direction:column;gap:3.2mm;box-shadow:0 2px 14px rgba(0,0,0,.18)}
@media print{body{background:none}.page{margin:0;box-shadow:none;page-break-after:always;break-after:page}}
.page::before{content:"";position:absolute;inset:4.5mm;border:2px dashed var(--c);border-radius:7mm;opacity:.35;pointer-events:none}
h1,h2,h3,h4,.fred{font-family:Fredoka,'Noto Color Emoji',sans-serif;font-weight:600;line-height:1.15}
.ar{font-family:Amiri,serif;direction:rtl;unicode-bidi:isolate;line-height:1.9}
.em{font-family:'Noto Color Emoji',sans-serif}
b,strong{font-weight:800}
ul{padding-left:4.2mm}li{margin:.4mm 0}
.ru{color:#6b7280;font-style:italic}

/* page header */
.ph{display:flex;align-items:center;gap:4mm;background:var(--s);border-radius:6mm;padding:3.2mm 5mm;position:relative}
.ph .ic{font-size:34px;line-height:1;width:15mm;height:15mm;border-radius:50%;background:#fff;display:grid;place-items:center;flex:none;box-shadow:0 0 0 2.5px var(--c)}
.ph .tag{font-family:Fredoka;font-weight:600;font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:var(--c)}
.ph h2{font-size:24px;color:#111827}
.ph .pur{font-size:11px;color:#374151;margin-top:.6mm}
.ph .pur b{color:var(--c)}
/* cards */
.card{border:2px solid var(--c);border-radius:4.5mm;background:#fff;padding:2.4mm 3.2mm;position:relative}
.card>h3{font-size:13px;color:var(--c);margin-bottom:1.2mm;display:flex;align-items:center;gap:1.6mm}
.card.soft{background:var(--s);border-color:transparent}
.card.k-blue{--c:#2563eb}.card.k-green{--c:#16a34a}.card.k-pink{--c:#db2777}.card.k-orange{--c:#ea580c}
.card.k-purple{--c:#7c3aed}.card.k-teal{--c:#0d9488}.card.k-amber{--c:#d97706}.card.k-red{--c:#dc2626}.card.k-sky{--c:#0284c7}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:3mm}
.g3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:3mm}
.g4{display:grid;grid-template-columns:repeat(4,1fr);gap:2.6mm}
.grow{flex:1;min-height:0}
.chips{display:flex;flex-wrap:wrap;gap:1.6mm}
.chip{background:#fff;border:1.5px solid var(--c);color:#111;border-radius:99px;padding:.6mm 2.6mm;font-size:11px;font-weight:700}
.note{font-size:10.5px;color:#4b5563}
/* footer */
.ft{position:absolute;left:11mm;right:11mm;bottom:6.5mm;display:flex;justify-content:space-between;align-items:center;font-size:9px;color:#6b7280;gap:4mm}
.ft .pn{font-family:Fredoka;font-weight:600;color:#fff;background:var(--c);border-radius:99px;padding:.6mm 3mm;font-size:10px;flex:none}
.ft .il{flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
/* tables */
table{width:100%;border-collapse:separate;border-spacing:0;font-size:10.5px}
th{background:var(--c);color:#fff;font-family:Fredoka;font-weight:600;padding:1.4mm 1.6mm;text-align:left;font-size:11px}
th:first-child{border-top-left-radius:3mm}th:last-child{border-top-right-radius:3mm}
td{border-bottom:1px solid #e5e7eb;border-right:1px solid #f1f5f9;padding:1.3mm 1.6mm;vertical-align:top;background:#fff}
tr:nth-child(even) td{background:var(--s)}
.tc td,.tc th{text-align:center}
.box{display:inline-block;width:5mm;height:5mm;border:1.6px solid #9ca3af;border-radius:1.3mm;vertical-align:middle;background:#fff}
.circ{display:inline-block;width:7.5mm;height:7.5mm;border:2px dashed #d1d5db;border-radius:50%;vertical-align:middle}
.line{border-bottom:1.5px dotted #9ca3af;height:6.5mm}
/* progress */
.pc table td{padding:1mm 1.6mm}
.compact td{padding:.55mm 1.4mm}
.pc .lvl{font-size:13px;text-align:center;width:11mm}
.rv li{list-style:none;margin:.8mm 0}
.rv li::before{content:"❓ ";font-family:'Noto Color Emoji'}
.big-emoji{font-family:'Noto Color Emoji';font-size:30px;line-height:1}
.pill{display:inline-block;background:var(--c);color:#fff;border-radius:99px;padding:.3mm 2.4mm;font-size:10px;font-weight:800;font-family:Fredoka}
.center{text-align:center}
.speech{background:#fff;border:2px solid var(--c);border-radius:5mm;padding:2mm 4mm;position:relative;font-family:Fredoka;font-weight:500;font-size:13px}
.filler{flex:1;min-height:0;margin-top:2mm;border:2px dashed #cbd5e1;border-radius:3mm;padding:1.5mm 3mm;font-size:10px;color:#94a3b8;font-family:Fredoka;background:repeating-linear-gradient(transparent 0 8mm,#e2e8f0 8mm calc(8mm + 1px))}
.trace text{font-family:Fredoka;font-weight:500}
"""


def esc(s):
    return s


def page(section, title, purpose, body, illus, layout="", icon=None):
    label, c, s, ic = SECTIONS[section]
    return {
        "section": section,
        "title": title,
        "html": f"""
<section class="page" style="--c:{c};--s:{s}">
  <div class="ph"><div class="ic em">{icon or ic}</div>
    <div><div class="tag">{label}</div><h2>{title}</h2><div class="pur"><b>Purpose:</b> {purpose}</div></div>
  </div>
  {body}
  <div class="ft"><span class="il">🎨 <b>Layout:</b> {layout} &nbsp;·&nbsp; <b>Illustration:</b> {illus}</span><span class="pn">{{PN}}</span></div>
</section>""",
    }


def card(title, content, kind="", extra=""):
    k = f" k-{kind}" if kind else ""
    return f'<div class="card{k}{(" " + extra) if extra else ""}"><h3>{title}</h3>{content}</div>'


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def progress_check(items, title="✅ Progress Check"):
    rows = "".join(
        f'<tr><td>{i}</td><td class="lvl"><span class="box"></span></td><td class="lvl"><span class="box"></span></td><td class="lvl"><span class="box"></span></td></tr>'
        for i in items)
    return f"""<div class="card pc k-green"><h3>{title}</h3><table class="tc2"><tr><th>Skill</th><th class="lvl">⭐</th><th class="lvl">🙂</th><th class="lvl">🌱</th></tr>{rows}</table>
<div class="note" style="margin-top:1mm">⭐ Can do it alone · 🙂 With a little help · 🌱 Still practising <span class="ru">(abhi seekh raha hai)</span></div></div>"""


def review(qs, title="🔁 Quick Review"):
    return f'<div class="card rv k-orange"><h3>{title}</h3><ul>{"".join(f"<li>{q}</li>" for q in qs)}</ul></div>'


def topic_page(section, title, purpose, learn, parent, fun, practice_html, worksheet, rev, checks, illus, layout=None, icon=None, practice_title="✏️ Practice Section"):
    """Standard topic page with all 10 required elements."""
    body = f"""
<div class="card soft"><h3>🎯 What {CHILD.split()[0]} will learn</h3><div class="chips">{"".join(f'<span class="chip">{l}</span>' for l in learn)}</div></div>
<div class="g2">
  {card("👩‍🏫 Parent Instructions", ul(parent), "teal")}
  {card("🎉 Fun Activities", ul(fun), "pink")}
</div>
<div class="card grow" style="display:flex;flex-direction:column"><h3>{practice_title}</h3><div style="flex:1;min-height:0;display:flex;flex-direction:column"><div>{practice_html}</div><div class="filler"><span>✏️ My drawing &amp; practice space <span class="ru">(Yahan banao ya likho)</span></span></div></div></div>
<div class="card k-purple" style="padding:1.6mm 3.2mm"><h3 style="margin:0;display:inline">📝 Worksheet ideas:</h3> <span style="font-size:11px">{worksheet}</span></div>
<div class="g2">{review(rev)}{progress_check(checks)}</div>
"""
    return page(section, title, purpose, body, illus, layout or "Header band → learning chips → parent/fun columns → big practice area → review + progress check", icon)


# ---------------- SVG illustrations ----------------

def svg_masjid(w=180, color="#15803d", moon="#f59e0b"):
    return f"""<svg viewBox="0 0 200 140" width="{w}" xmlns="http://www.w3.org/2000/svg">
<path d="M150 14a14 14 0 1 0 12 22 11 11 0 1 1-12-22z" fill="{moon}"/>
<rect x="18" y="40" width="14" height="90" rx="3" fill="{color}"/><path d="M18 40l7-18 7 18z" fill="{color}"/><circle cx="25" cy="18" r="3" fill="{moon}"/>
<rect x="168" y="40" width="14" height="90" rx="3" fill="{color}"/><path d="M168 40l7-18 7 18z" fill="{color}"/><circle cx="175" cy="18" r="3" fill="{moon}"/>
<path d="M60 80 Q60 34 100 26 Q140 34 140 80z" fill="{color}" opacity=".85"/><rect x="98.5" y="12" width="3" height="14" fill="{color}"/><path d="M104 8a5 5 0 1 0 0 8 4 4 0 1 1 0-8z" fill="{moon}"/>
<rect x="45" y="78" width="110" height="52" rx="4" fill="{color}"/>
<path d="M88 130v-26a12 12 0 0 1 24 0v26z" fill="#fff"/>
<path d="M58 112v-12a6 6 0 0 1 12 0v12z" fill="#fff" opacity=".8"/><path d="M130 112v-12a6 6 0 0 1 12 0v12z" fill="#fff" opacity=".8"/>
<rect x="10" y="128" width="180" height="6" rx="3" fill="{color}" opacity=".5"/></svg>"""


def trace_letters(text, size=64, w=700, h=None, color="#93c5fd", start_dots=True):
    h = h or int(size * 1.15)
    return f"""<svg class="trace" viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">
<line x1="0" y1="{h*0.86:.0f}" x2="{w}" y2="{h*0.86:.0f}" stroke="#f87171" stroke-width="1.5"/>
<line x1="0" y1="{h*0.15:.0f}" x2="{w}" y2="{h*0.15:.0f}" stroke="#93c5fd" stroke-width="1"/>
<line x1="0" y1="{h*0.5:.0f}" x2="{w}" y2="{h*0.5:.0f}" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="6 5"/>
<text x="6" y="{h*0.86:.0f}" font-size="{size}" fill="none" stroke="{color}" stroke-width="2.2" stroke-dasharray="4 4" letter-spacing="{size*0.28:.0f}">{text}</text></svg>"""


def prewrite_rows():
    rows = [
        ("🐝", "🌸", "M30 20 H470"),
        ("🚗", "🏠", "M30 20 L70 5 L110 35 L150 5 L190 35 L230 5 L270 35 L310 5 L350 35 L390 5 L430 35 L470 20"),
        ("🐟", "🌊", "M30 20 Q55 -5 80 20 T130 20 T180 20 T230 20 T280 20 T330 20 T380 20 T430 20 T470 20"),
        ("🐌", "🍃", " ".join([f"M{x} 32 a14 14 0 1 1 1 0" for x in range(40, 470, 50)])),
        ("🦘", "🥕", "M30 35 Q55 0 80 35 Q105 0 130 35 Q155 0 180 35 Q205 0 230 35 Q255 0 280 35 Q305 0 330 35 Q355 0 380 35 Q405 0 430 35 Q455 0 470 35"),
    ]
    out = ""
    for a, b, d in rows:
        out += f"""<div style="display:flex;align-items:center;gap:2mm;margin:1.2mm 0"><span class="big-emoji" style="font-size:24px">{a}</span>
<svg viewBox="0 0 500 40" style="flex:1;height:12mm"><path d="{d}" fill="none" stroke="#94a3b8" stroke-width="3" stroke-dasharray="7 6" stroke-linecap="round"/></svg>
<span class="big-emoji" style="font-size:24px">{b}</span></div>"""
    return out


def stick(pose, color="#15803d", w=70):
    """Simple friendly figures for salah positions."""
    g = {
        "qiyam": '<circle cx="50" cy="18" r="11"/><path d="M50 30v42M50 40l-12 14 14 2M50 40l12 14-14 2M50 72l-10 34M50 72l10 34"/>',
        "ruku": '<circle cx="24" cy="44" r="11"/><path d="M34 46h38M72 46l-4 60M72 46l6 60M40 46l2 30M56 46l2 30"/>',
        "sajdah": '<circle cx="18" cy="96" r="10"/><path d="M28 92 L60 64 L82 98M60 64 L52 100M82 98 h12M40 80 l-8 20"/>',
        "jalsa": '<circle cx="46" cy="30" r="11"/><path d="M46 42v34M46 76h30v26M46 76l-6 26h40M46 52l14 22M46 52l12 22"/>',
    }[pose]
    return f'<svg viewBox="0 0 100 112" width="{w}" xmlns="http://www.w3.org/2000/svg"><rect x="4" y="104" width="92" height="6" rx="3" fill="#bbf7d0"/><g fill="none" stroke="{color}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">{g}</g></svg>'


def shapes_svg():
    items = [
        ('<circle cx="50" cy="50" r="38"/>', "Circle", "Gol"),
        ('<rect x="14" y="14" width="72" height="72" rx="4"/>', "Square", "Chokor"),
        ('<path d="M50 10 L90 86 H10z"/>', "Triangle", "Tikon"),
        ('<rect x="6" y="26" width="88" height="50" rx="4"/>', "Rectangle", "Mustateel"),
        ('<ellipse cx="50" cy="50" rx="42" ry="28"/>', "Oval", "Anda shape"),
        ('<path d="M50 6 L61 38 H95 L67 58 L78 92 L50 72 L22 92 L33 58 L5 38 H39z"/>', "Star", "Sitara"),
        ('<path d="M50 88 C10 60 6 30 26 18 C40 10 50 24 50 30 C50 24 60 10 74 18 C94 30 90 60 50 88z"/>', "Heart", "Dil"),
        ('<path d="M50 6 L90 50 L50 94 L10 50z"/>', "Diamond", "Heera"),
        ('<path d="M62 8 A42 42 0 1 0 62 92 A34 34 0 1 1 62 8z"/>', "Crescent", "Chand"),
    ]
    out = ""
    for p, n, u in items:
        out += f'''<div class="center"><svg viewBox="0 0 100 100" width="66" height="60"><g fill="#fff" stroke="#475569" stroke-width="3" stroke-dasharray="6 5">{p}</g></svg>
<div class="fred" style="font-size:12px">{n}</div><div class="ru" style="font-size:9.5px">{u}</div></div>'''
    return out


def ten_frame(n, mm=5.2):
    dot = f"<div style='width:{mm*0.72:.1f}mm;height:{mm*0.72:.1f}mm;border-radius:50%;background:#f97316'></div>"
    cells = "".join(
        f'<div style="width:{mm}mm;height:{mm}mm;border:1px solid #cbd5e1;display:grid;place-items:center">{dot if i < n else ""}</div>'
        for i in range(10))
    return f'<div style="display:grid;grid-template-columns:repeat(5,{mm}mm);background:#fff;border:1.5px solid #64748b">{cells}</div>'


def robot_svg(w=120):
    return f"""<svg viewBox="0 0 120 130" width="{w}" xmlns="http://www.w3.org/2000/svg">
<line x1="60" y1="8" x2="60" y2="22" stroke="#7c3aed" stroke-width="4"/><circle cx="60" cy="8" r="6" fill="#f59e0b"/>
<rect x="22" y="22" width="76" height="52" rx="16" fill="#ddd6fe" stroke="#7c3aed" stroke-width="4"/>
<circle cx="44" cy="46" r="8" fill="#fff" stroke="#7c3aed" stroke-width="3"/><circle cx="76" cy="46" r="8" fill="#fff" stroke="#7c3aed" stroke-width="3"/>
<circle cx="45" cy="47" r="3.5" fill="#1e1b4b"/><circle cx="77" cy="47" r="3.5" fill="#1e1b4b"/>
<path d="M46 60 Q60 70 74 60" fill="none" stroke="#7c3aed" stroke-width="3.5" stroke-linecap="round"/>
<rect x="30" y="80" width="60" height="40" rx="10" fill="#ede9fe" stroke="#7c3aed" stroke-width="4"/>
<circle cx="52" cy="98" r="5" fill="#22c55e"/><circle cx="68" cy="98" r="5" fill="#f43f5e"/>
<rect x="8" y="84" width="16" height="8" rx="4" fill="#7c3aed"/><rect x="96" y="84" width="16" height="8" rx="4" fill="#7c3aed"/>
<circle cx="20" cy="30" r="2" fill="#f59e0b"/><circle cx="104" cy="16" r="2.5" fill="#f59e0b"/></svg>"""


def badge(emoji, label, color="#f59e0b", size=26):
    return f"""<div class="center"><div style="width:{size}mm;height:{size}mm;margin:0 auto;border-radius:50%;background:radial-gradient(circle,#fff 55%,{color}22 56%);border:3px solid {color};box-shadow:0 0 0 2.2mm {color}33;display:grid;place-items:center">
<span class="em" style="font-size:{size*1.25:.0f}px">{emoji}</span></div><div class="fred" style="font-size:11.5px;margin-top:2.6mm;color:#111">{label}</div></div>"""


def notes_card(title, kind="teal"):
    return f'<div class="card k-{kind} grow" style="display:flex;flex-direction:column;min-height:20mm"><h3>{title}</h3><div class="filler" style="margin:0"><span></span></div></div>'
