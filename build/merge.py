"""Merge all books into one final PDF with a master cover, master contents, bookmarks and continuous page numbers.
Run after building/rendering all books:  python3 build/merge.py"""
import html as H, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import CSS, CHILD, svg_masjid
from ws_lib import WS_CSS
from pypdf import PdfReader, PdfWriter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output")
FRONT = 3  # master cover + 2 contents pages

BOOKS = [
    ("MBZ_Homeschool_Workbook", "Book 1 · Homeschool Roadmap Workbook", "The plan: routine, day-wise weekly plan, learning pages, rewards, parent guide, monthly goals & trackers", "#0f766e", "#ccfbf1", "🗺️", [
        ("Cover & Introduction", 1), ("Daily Routine", 3), ("Day-Wise Weekly Plan (overview + Mon–Sun)", 5), ("Academic Learning (ABC, Alif Bay, numbers, shapes…)", 13),
        ("Fun Learning", 21), ("Islamic Learning", 25), ("AI & Smart Thinking", 34), ("Rewards & Motivation", 38), ("Parent Guide & Materials", 42),
        ("Monthly Goals (12 months)", 45), ("Progress Tracker", 46), ("Final Summary", 49)]),
    ("MBZ_Worksheet_Book", "Book 2 · Worksheet Book", "131 solvable worksheets with a reward after every task", "#b45309", "#fef3c7", "✏️", [
        ("Cover & How to Use", 1), ("Pencil Power", 3), ("Alphabet Hero (A–Z) + reward charts", 8), ("Urdu Alif Bay (Alif to Bari Yay, 40 letters)", 38), ("Number Star", 79),
        ("Shapes, Patterns & Puzzles + reward charts", 94), ("My World & Me", 102), ("Little Muslim Star (incl. Noorani Qaida) + reward charts", 110), ("Smart Thinker (AI)", 128),
        ("Badges, Certificate & Answer Key", 139)]),
    ("MBZ_Cars_Poems_Stories", "Book 3 · Cars, Poems & Stories", "Car poems, Urdu nazmein, car stories and cut-paste-match activities", "#dc2626", "#fee2e2", "🚗", [
        ("Cover & How to Use", 1), ("Poems & Rhymes", 3), ("Car Stories + reward charts", 11), ("Car Club", 18), ("Cut, Paste & Match + reward charts", 29), ("Answer Key", 41)]),
    ("MBZ_Talk_Ask_Help", "Book 4 · Talk, Ask & Help", "72 basic questions, home-school story, his questions answered, helper activities", "#7c3aed", "#ede9fe", "💬", [
        ("Cover", 1), ("Questions I Can Answer (72 Q&A) + Champion chart", 2), ("Home School Story + Story Q&A + I CAN", 6), ("When Muhammad Asks… (answers)", 9),
        ("Little Helper & Daily Activities", 11), ("My Certificates", 14)]),
]


def page_titles(name):
    h = open(os.path.join(OUT, name + ".html"), encoding="utf-8").read()
    out = []
    for p in h.split('<section class="page')[1:]:
        m = re.search(r"<h2>(.*?)</h2>", p, re.S)
        t = H.unescape(re.sub(r"<.*?>", "", m.group(1))).strip() if m else "Cover"
        out.append(re.sub(r"\s+", " ", t))
    return out


def render(html_name):
    subprocess.run(["node", os.path.join(ROOT, "build", "render.js"), html_name], check=True, capture_output=True, timeout=600)


def main():
    counts = {b[0]: len(PdfReader(os.path.join(OUT, b[0] + ".pdf")).pages) for b in BOOKS}
    for b in BOOKS:
        assert counts[b[0]] == len(page_titles(b[0])), b[0]
    starts, pos = {}, FRONT + 1
    for b in BOOKS:
        starts[b[0]] = pos
        pos += counts[b[0]]
    total = pos - 1

    # ---------- master cover ----------
    cards = "".join(f'''<div style="background:#fff;border:3px solid {c};border-radius:6mm;padding:3mm 4mm;display:flex;gap:3mm;align-items:center">
<span class="em" style="font-size:34px">{ic}</span><div style="flex:1"><div class="fred" style="font-size:15px;color:{c}">{t}</div><div style="font-size:11px;color:#374151">{d}</div></div>
<div class="center"><div class="fred" style="font-size:22px;color:{c}">{counts[n]}</div><div style="font-size:9.5px">pages</div></div></div>''' for n, t, d, c, s, ic, _ in BOOKS)
    cover = f'''<section class="page" style="--c:#0f766e;--s:#ccfbf1;padding:0;background:linear-gradient(170deg,#0f3d3e 0%,#115e59 40%,#ffffff 40.2%)">
<div style="position:absolute;inset:0;pointer-events:none">{"".join(f'<span class="em" style="position:absolute;left:{x}%;top:{y}%;font-size:{z}px">{e}</span>' for x, y, z, e in [(8, 5, 22, "⭐"), (88, 7, 20, "🌙"), (76, 22, 15, "✨"), (14, 26, 15, "✨")])}</div>
<div style="text-align:center;padding-top:13mm;color:#fff;position:relative"><div class="ar" style="font-size:28px;color:#fde68a">بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ</div>
<div class="fred" style="font-size:13px;letter-spacing:.3em;text-transform:uppercase;color:#99f6e4">The Complete Home School Collection</div>
<h1 style="font-size:46px;margin-top:2mm;line-height:1.05">Bismillah<br>Learning Journey</h1>
<div class="fred" style="font-size:16px;color:#ccfbf1;margin-top:2mm">4 books in 1 · {total} pages · age 4+</div></div>
<div style="display:flex;justify-content:center;margin-top:3mm;position:relative">{svg_masjid(190, "#5eead4", "#fde68a")}</div>
<div style="text-align:center;margin-top:5mm;position:relative"><div style="display:inline-block;background:#fff;border:3px solid #0f766e;border-radius:10mm;padding:4mm 12mm;box-shadow:0 4px 0 #0f766e">
<div class="fred" style="font-size:13px;color:#0f766e;letter-spacing:.15em;text-transform:uppercase">Made with love for</div><div class="fred" style="font-size:34px;color:#111827;margin-top:1mm">{CHILD}</div></div></div>
<div style="display:flex;flex-direction:column;gap:3mm;padding:7mm 16mm 0;position:relative">{cards}</div>
<div class="center fred" style="position:absolute;bottom:10mm;left:0;right:0;font-size:12px;color:#0f766e">“Rabbi zidni ‘ilma — My Lord, increase me in knowledge.” (20:114)</div></section>'''

    # ---------- master contents (2 pages) ----------
    def book_block(b):
        n, t, d, c, s, ic, secs = b
        st, cnt = starts[n], counts[n]
        rows = ""
        for i, (sn, sp) in enumerate(secs):
            ep = (secs[i + 1][1] - 1) if i + 1 < len(secs) else cnt
            a, z = st + sp - 1, st + ep - 1
            rng = f"{a}" if a == z else f"{a}–{z}"
            rows += f'<tr><td style="padding:1.1mm 2mm">{sn}</td><td class="center" style="padding:1.1mm 2mm;color:#6b7280">{z - a + 1}</td><td class="center fred" style="padding:1.1mm 2mm;color:{c}">{rng}</td></tr>'
        return f'''<div style="border:2.5px solid {c};border-radius:5mm;overflow:hidden;background:#fff">
<div style="background:{s};padding:2mm 4mm;display:flex;align-items:center;gap:3mm"><span class="em" style="font-size:26px">{ic}</span>
<div style="flex:1"><div class="fred" style="font-size:15px;color:{c}">{t}</div><div style="font-size:10.5px;color:#374151">{d}</div></div>
<span class="fred" style="background:{c};color:#fff;border-radius:99px;padding:.6mm 3.5mm;font-size:12px">pages {st}–{st + cnt - 1}</span></div>
<table style="font-size:11.5px;--c:{c};--s:{s}"><tr><th>Section</th><th class="center" style="width:16mm">Pages</th><th class="center" style="width:26mm">Final page no.</th></tr>{rows}</table></div>'''

    def cpage(title, sub, body):
        return f'''<section class="page ws" style="--c:#0f766e;--s:#ccfbf1">
<div class="wsh"><div class="ic em">📚</div><div><div class="tag">The Complete Home School Collection</div><h2>{title}</h2><div style="font-size:11.5px;color:#374151">{sub}</div></div></div>
{body}<div class="ft"><span class="il">⭐ Bismillah Learning Journey — complete collection for {CHILD}</span><span class="pn">{{PN}}</span></div></section>'''

    guide = f'''<div class="card" style="--c:#0f766e"><h3>🧭 How the 4 books work together</h3><div style="font-size:12px;line-height:1.5">
<b>Book 1</b> tells you <b>what and when</b> to teach (daily routine + Monday–Sunday plan). <b>Book 2</b> gives the <b>worksheets</b> for each lesson.
<b>Book 3</b> adds <b>poems, stories and cut-paste fun</b>. <b>Book 4</b> is for <b>talking</b>: questions, the home-school story and helper jobs.
<div class="ru" style="margin-top:1mm">Roz: Book 1 ka din wala page dekhein → Book 2 se 1–2 worksheets → Book 3 se ek nazm/kahani → Book 4 se 5 minute sawal-jawab aur ek ghar ka kaam.</div></div></div>
<div class="card soft" style="--c:#0f766e;--s:#ccfbf1;font-size:11.5px">🔢 <b>Page numbers:</b> the small number at the <b>top-right corner</b> of every page is the page number of this complete book (1–{total}). The number at the bottom-right is the page number inside each individual book. PDF bookmarks also let you jump to any book, section or page.</div>'''
    c1 = cpage("Contents (1/2)", f"All 4 books in one — {total} pages.", guide + book_block(BOOKS[0]) + book_block(BOOKS[2]))
    b1, b2, b4 = starts[BOOKS[0][0]], starts[BOOKS[1][0]], starts[BOOKS[3][0]]
    extra = f'''<div class="g2"><div class="card" style="--c:#6d28d9"><h3>🤖 Where is the AI learning?</h3><div style="font-size:11.5px;line-height:1.5">
Parent & teaching pages: <b>pages {b1 + 33}–{b1 + 36}</b><br>10 “Smart Thinker” worksheets + chart: <b>pages {b2 + 127}–{b2 + 137}</b><br>AI questions & answers: <b>page {b4 + 4}</b></div></div>
<div class="card" style="--c:#7c3aed"><h3>🗣️ Using Book 4 every day</h3><div style="font-size:11.5px;line-height:1.5">5-minute <b>Question Time</b> at breakfast or in the car · read the <b>home-school story</b> in week 1 · keep the <b>“why?” answers</b> handy · <b>1 helper job + 1 outdoor activity</b> daily.</div></div></div>'''
    c2 = cpage("Contents (2/2)", "Worksheets and talk-time books.", book_block(BOOKS[1]) + book_block(BOOKS[3]) + extra +
               '<div class="speech center" style="--c:#0f766e;font-size:15px">“A little every day, with play and love, with Allah at the centre.” 💚</div>')
    front_pages = [cover, c1, c2]
    assert len(front_pages) == FRONT
    front_html = "".join(p.replace("{PN}", f"{i} / {total}") for i, p in enumerate(front_pages, 1))
    open(os.path.join(OUT, "MBZ_Final_Front.html"), "w", encoding="utf-8").write(
        f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Bismillah Learning Journey — Complete</title><style>{CSS}{WS_CSS}</style></head><body>{front_html}</body></html>')
    render("MBZ_Final_Front.html")

    # ---------- page-number overlay ----------
    ov = "".join(f'<div class="op"><span>{i} / {total}</span></div>' for i in range(1, total + 1))
    open(os.path.join(OUT, "MBZ_Final_Overlay.html"), "w", encoding="utf-8").write(f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Fredoka;font-weight:600;src:url(../assets/fonts/fredoka-latin-600-normal.woff2) format('woff2')}}
@page{{size:A4;margin:0}}*{{margin:0;padding:0}}html,body{{background:transparent}}
.op{{width:210mm;height:297mm;position:relative;break-after:page;page-break-after:always}}
.op span{{position:absolute;top:1.1mm;right:11mm;font-family:Fredoka;font-weight:600;font-size:8.5px;color:#0f766e;background:#fff;border:1.2px solid #0f766e;border-radius:99px;padding:.2mm 2.4mm}}
</style></head><body>{ov}</body></html>''')
    render("MBZ_Final_Overlay.html")

    # ---------- merge ----------
    w = PdfWriter()
    parts = [("MBZ_Final_Front", None)] + [(b[0], b) for b in BOOKS]
    for n, _ in parts:
        w.append(os.path.join(OUT, n + ".pdf"))
    overlay = PdfReader(os.path.join(OUT, "MBZ_Final_Overlay.pdf"))
    assert len(w.pages) == total == len(overlay.pages), (len(w.pages), total, len(overlay.pages))
    for i, pg in enumerate(w.pages):
        pg.merge_page(overlay.pages[i])
        pg.compress_content_streams(level=9)

    w.add_outline_item("Master cover & contents", 0)
    for n, t, d, c, s, ic, secs in BOOKS:
        st = starts[n] - 1
        bk = w.add_outline_item(f"{t} (pages {starts[n]}–{starts[n] + counts[n] - 1})", st)
        titles = page_titles(n)
        for i, (sn, sp) in enumerate(secs):
            ep = (secs[i + 1][1] - 1) if i + 1 < len(secs) else counts[n]
            sec = w.add_outline_item(sn, st + sp - 1, parent=bk)
            for p in range(sp, ep + 1):
                w.add_outline_item(f"p.{st + p} · {titles[p - 1]}", st + p - 1, parent=sec)
    w.add_metadata({"/Title": f"Bismillah Learning Journey — Complete Home School Collection for {CHILD}", "/Author": "Bismillah Learning Journey"})
    w.page_mode = "/UseOutlines"
    w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
    final = os.path.join(OUT, "MBZ_Complete_Homeschool_Book.pdf")
    with open(final, "wb") as f:
        w.write(f)
    for tmp in ["MBZ_Final_Overlay.html", "MBZ_Final_Overlay.pdf", "MBZ_Final_Front.html", "MBZ_Final_Front.pdf"]:
        os.remove(os.path.join(OUT, tmp))
    print("pages:", total, {b[0]: counts[b[0]] for b in BOOKS}, "size MB:", round(os.path.getsize(final) / 1e6, 1))


if __name__ == "__main__":
    main()
