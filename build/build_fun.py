"""Build the Cars, Poems & Stories Activity Book: python3 build/build_fun.py → output/MBZ_Cars_Poems_Stories.html"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import CSS, CHILD
from ws_lib import WS_CSS, REG, WSEC
import fun_book as F, ws_ai_extra as X

X.BOOK["name"] = "Cars, Poems & Stories Book"
WSEC["gen"] = ("Cars, Poems & Stories",) + WSEC["gen"][1:]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDER = ["poem", "story", "car", "cut"]
DESC = {"poem": "Car rhymes, traffic-light song, Allah-made-it song, Urdu nazmein (Machhli, Lab pe aati hai dua)",
        "story": "3 car stories with pictures: Little Red Car, Ambulance, The Bus That Waited — each with an activity",
        "car": "Colour by number, vehicle words, roads, picture graph, land/water/air, car park, patterns, maze, safety, dream car",
        "cut": "Match the same, vehicles, number caterpillar, healthy plate, build my body, shape sort, build a house & car, fingers"}
sec_pages = {"poem": F.poem_sheets(), "story": F.story_sheets(), "car": F.car_sheets(), "cut": F.cut_sheets()}
total = len(REG)
counts = [(WSEC[k], len([r for r in REG if r["sec"] == k])) for k in ORDER]

front = [F.cover(counts, total), F.how_to(total)]
body, toc, pn = [], [], len(front) + 2
for k in ORDER:
    items = [r for r in REG if r["sec"] == k]
    lab, c, s, ic, _, _ = WSEC[k]
    toc.append(((lab, c, s, ic), DESC[k], f'WS {items[0]["n"]}–{items[-1]["n"]}', pn))
    body += sec_pages[k] + [X.section_chart(k, items)]
    pn += len(sec_pages[k]) + 1
end = [F.certificate(total)] + X.answer_pages(REG, 20)
toc.append((("Certificate & Answer Key", "#b45309", "#fef3c7", "🏆"), "Super Driver certificate and answers for parents", "", pn))
pages = front + [X.contents(toc)] + body + end
html = "".join(p["html"].replace("{PN}", f"{i} / {len(pages)}") for i, p in enumerate(pages, 1))
doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Cars, Poems & Stories — {CHILD}</title><style>{CSS}{WS_CSS}</style></head><body>{html}</body></html>"""
out = os.path.join(ROOT, "output", "MBZ_Cars_Poems_Stories.html")
open(out, "w", encoding="utf-8").write(doc)
print(out, len(pages), "pages,", total, "activities")
