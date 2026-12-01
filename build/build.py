"""Build the MBZ homeschool workbook: python3 build/build.py  → output/MBZ_Homeschool_Workbook.html"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import CSS, CHILD
import p_start as S, p_academic as A, p_fun_islamic as F, p_ai_reward as R, p_parent as P

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

groups = [
    ("routine", "Daily Routine", [S.routine_page(), S.morning_bedtime()]),
    ("week", "Day-Wise Weekly Homeschool Plan", [S.weekly_table(), S.weekly_table2()] + [S.day_page(d) for d in S.DAYS]),
    ("academic", "Academic Learning Pages", [A.alphabet(), A.urdu_alif_bay(), A.tracing(), A.prewriting(), A.numbers(), A.shapes(), A.match_sort(), A.vocab_gk()]),
    ("fun", "Fun Learning Pages", [F.sensory(), F.movement_story(), F.cut_paste(), F.life_skills()]),
    ("islamic", "Islamic Learning Pages", [F.who_is_allah(), F.prophet(), F.magic_words(), F.duas(), F.kalima_surahs(), F.salah_masjid(), F.manners(), F.stories(), F.identity()]),
    ("ai", "AI & Smart Thinking Pages", [R.what_is_ai(), R.thinking_games(), R.safe_tech(), R.ai_parent()]),
    ("reward", "Reward Chart & Motivation", [R.reward_chart(), R.reward_ladder(), R.habits(), R.motivation()]),
    ("parent", "Parent Guide & Materials", [P.parent_guide_1(), P.parent_guide_2(), P.materials()]),
    ("monthly", "Monthly Goals (12-Month Roadmap)", [P.monthly()]),
    ("progress", "Progress Tracker", [P.skill_checklist(), P.weekly_review(), P.monthly_progress()]),
    ("start", "Final Summary", [P.summary()]),
]

front = [S.cover(), S.intro()]
toc_entries, pn = [("start", "Introduction & About Me", 2)], 4  # cover=1, intro=2, toc=3
body_pages = []
for sec, title, pages in groups:
    toc_entries.append((sec, title, pn))
    body_pages += pages
    pn += len(pages)

all_pages = front + [S.toc(toc_entries)] + body_pages
html = []
for i, p in enumerate(all_pages, 1):
    html.append(p["html"].replace("{PN}", f"{i} / {len(all_pages)}"))

doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Bismillah Learning Journey — {CHILD}</title><style>{CSS}</style></head><body>
{''.join(html)}
<script>document.querySelectorAll('.filler').forEach(f=>{{if(f.getBoundingClientRect().height<56)f.remove()}})</script>
</body></html>"""
os.makedirs(os.path.join(ROOT, "output"), exist_ok=True)
out = os.path.join(ROOT, "output", "MBZ_Homeschool_Workbook.html")
open(out, "w", encoding="utf-8").write(doc)
print(out, len(all_pages), "pages")
