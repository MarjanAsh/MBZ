# Bismillah Learning Journey — Muhammad bin Zarkhaiz

A 50-page, A4, pictorial Islamic homeschool roadmap & workbook for a 4-year-old.

- **Print-ready PDF:** `output/MBZ_Homeschool_Workbook.pdf`
- **HTML version:** `output/MBZ_Homeschool_Workbook.html` (open in a browser → Print → A4, margins none, background graphics on)

## Contents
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
```
Content lives in `build/p_*.py`; shared styles/illustrations in `build/lib.py`.
Fonts (Fredoka, Nunito, Amiri) are under the SIL Open Font License.

Please verify all Arabic text against a Mushaf / with a qualified teacher before memorising.
