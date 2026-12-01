"""Build the Talk, Ask & Help Book: python3 build/build_talk.py → output/MBZ_Talk_Ask_Help.html"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import CSS, CHILD
from ws_lib import WS_CSS
import talk_book as T

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
qa = [T.qa_page(i, t, ic, n, r) for i, (t, ic, n, r) in enumerate(T.QA, 1)] + [T.quiz_chart()]
story = T.story_pages() + [T.story_talk(), T.i_can_page()]
ask = T.faq_pages()
helpp = T.helper_pages()
start = 3
entries = [("qa", "Questions I Can Answer", "70 basic questions in 7 groups (About me, Body, World, Numbers, Islam, Safety & manners, Feelings & AI) — with answers", start)]
entries.append(("story", "My Home School Story", "“Muhammad's Home School Adventure” (read-aloud) + story questions & answers + I CAN confidence page", start + len(qa)))
entries.append(("ask", "When Muhammad Asks…", "His likely questions about home school + curious why/where/how questions — with answers", start + len(qa) + len(story)))
entries.append(("help", "Little Helper & Daily Activities", "Indoor jobs with Ammi, indoor play, outdoor activities, weekly helper plan & chart", start + len(qa) + len(story) + len(ask)))
ai_pn = start + 6
pages = [T.cover(), T.contents(entries, ai_pn)] + qa + story + ask + helpp + [T.certificate()]
html = "".join(p["html"].replace("{PN}", f"{i} / {len(pages)}") for i, p in enumerate(pages, 1))
doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Talk, Ask & Help — {CHILD}</title><style>{CSS}{WS_CSS}</style></head><body>{html}</body></html>"""
out = os.path.join(ROOT, "output", "MBZ_Talk_Ask_Help.html")
open(out, "w", encoding="utf-8").write(doc)
print(out, len(pages), "pages")
