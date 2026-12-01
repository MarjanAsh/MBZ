# Bismillah Learning Journey — Muhammad bin Zarkhaiz

A 50-page, A4, pictorial Islamic homeschool roadmap & workbook for a 4-year-old.

- **Print-ready PDF:** `output/MBZ_Homeschool_Workbook.pdf`
- **HTML version:** `output/MBZ_Homeschool_Workbook.html` (open in a browser → Print → A4, margins none, background graphics on)

## Worksheet Book (companion)
- **Print-ready PDF:** `output/MBZ_Worksheet_Book.pdf` — 156 pages, **139 solvable worksheets**
- Every worksheet: clear instructions (English + Roman Urdu), action icons, name/date, and a **reward strip** (3 stars, feeling face, sticker, parent sign).
- Every section (8) ends with a **reward chart + cut-out badge**; the book ends with a grand badge chart, certificate and an **answer key** for parents.
- Sections: Pencil Power (5) · Alphabet Hero (29: name, A–Z, big/small, missing letters) · Urdu Alif Bay (40: chart, one sheet per letter ا آ … ی, hidden letters ڑ ں ھ ء ے, matching, dots, missing letters) · Number Star (17) ·
  Shapes, Patterns & Puzzles (10) · My World & Me (10) · Little Muslim Star (18, incl. Noorani Qaida Lesson 1) · Smart Thinker / AI (10).

## Workbook contents
Cover · Introduction & profile · Table of contents · Daily routine · Morning & bedtime charts ·
Weekly plan (2 pages) · Monday–Sunday day pages · Academic pages (alphabet, tracing, pre-writing, numbers, shapes,
matching/patterns, vocabulary & GK) · Fun pages (sensory, movement & stories, colour-circle-cut-paste, feelings & life skills) ·
Islamic pages (Allah, the Prophet ﷺ, magic words, duas, Kalima & surahs, wudu/salah/masjid, manners, stories, identity) ·
AI pages (what is AI, unplugged logic games, safe screens, parent AI guide) · Rewards (star chart, ladder & badges,
habit tracker, motivation & certificate) · Parent guide (2 pages) · Materials list · 12-month roadmap ·
Progress tracker (skill checklist, weekly review, monthly sheet) · Final summary.

## Rebuild
```bash
python3 build/build.py      # writes output/MBZ_Homeschool_Workbook.html
node build/render.js        # writes the PDF (needs Playwright + Chromium) and reports any page overflow
python3 build/build_ws.py   # worksheet book HTML
node build/render.js MBZ_Worksheet_Book.html
```
Content lives in `build/p_*.py`; shared styles/illustrations in `build/lib.py`.
Fonts (Fredoka, Nunito, Amiri) are under the SIL Open Font License.

Please verify all Arabic text against a Mushaf / with a qualified teacher before memorising.
