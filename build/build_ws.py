"""Build the MBZ Worksheet Book: python3 build/build_ws.py → output/MBZ_Worksheet_Book.html"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import CSS, CHILD
from ws_lib import WS_CSS, REG, WSEC
import ws_pre_abc as A, ws_num_think as N, ws_world_isl as W, ws_ai_extra as X, ws_urdu as UR

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DESC = {"pre": "Lines, curves, circles and a masjid maze", "abc": "My name, letters A–Z with phonics, big & small, missing letters", "urdu": "Alif Bay chart, every Urdu letter ا–ی, hidden letters, dots, matching",
        "num": "Numbers 1–10, teens 11–20, number line, more/less, dot-to-dot", "think": "Shapes, colour by code, patterns, shadows, odd one out, sorting",
        "world": "Senses, family, food, helpers, weather, feelings, hygiene, safety", "isl": "Allah the Creator, Noorani Qaida, duas, wudu, salah, masjid, good deeds, Prophet stories",
        "ai": "Smart machines, robot paths, steps, if-then, sorting, debugging, screen safety"}
ORDER = ["pre", "abc", "urdu", "num", "think", "world", "isl", "ai"]

section_pages = {"pre": A.pre_sheets(), "abc": A.abc_sheets(), "urdu": UR.urdu_sheets(), "num": N.num_sheets(), "think": N.think_sheets(),
                 "world": W.world_sheets(), "isl": W.isl_sheets(), "ai": X.ai_sheets()}
total = len(REG)
counts = [(WSEC[k], len(section_pages[k])) for k in ORDER]

front = [X.cover(counts), X.how_to(total)]
body, toc, pn = [], [], len(front) + 2  # +1 contents page, then first body page
for k in ORDER:
    items = [r for r in REG if r["sec"] == k]
    lab, c, s, ic, _, _ = WSEC[k]
    toc.append(((lab, c, s, ic), DESC[k], f'WS {items[0]["n"]}–{items[-1]["n"]}', pn))
    body += section_pages[k] + [X.section_chart(k, items)]
    pn += len(section_pages[k]) + 1
end = [X.grand_chart(counts), X.certificate(total)] + X.answer_pages(REG)
toc.append((("Badges, Certificate & Answer Key", "#b45309", "#fef3c7", "🏆"), "Grand reward chart, certificate of completion, answers for parents", "", pn))

pages = front + [X.contents(toc)] + body + end
html = "".join(p["html"].replace("{PN}", f"{i} / {len(pages)}") for i, p in enumerate(pages, 1))
doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Worksheet Book — {CHILD}</title><style>{CSS}{WS_CSS}</style></head><body>{html}</body></html>"""
out = os.path.join(ROOT, "output", "MBZ_Worksheet_Book.html")
open(out, "w", encoding="utf-8").write(doc)
print(out, len(pages), "pages,", total, "worksheets")
