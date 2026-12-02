"""Build the Talk, Ask & Help Book: python3 build/build_talk.py → output/MBZ_Talk_Ask_Help.html"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import CSS, CHILD
from ws_lib import WS_CSS
import talk_book as T

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
qa = T.qa_pair_pages()
story = T.story_pages_compact() + [T.talk_and_ican()]
ask = T.faq_pages()
helpp = [T.helper_pages()[0], T.play_in_out_page(), T.helper_pages()[3]]
pages = [T.cover()] + qa + story + ask + helpp + [T.certificates_page()]
html = "".join(p["html"].replace("{PN}", f"{i} / {len(pages)}") for i, p in enumerate(pages, 1))
doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Talk, Ask & Help — {CHILD}</title><style>{CSS}{WS_CSS}</style></head><body>{html}</body></html>"""
out = os.path.join(ROOT, "output", "MBZ_Talk_Ask_Help.html")
open(out, "w", encoding="utf-8").write(doc)
print(out, len(pages), "pages")
