# Bismillah Learning Journey — Muhammad bin Zarkhaiz

## ⭐ Final combined book
**`output/MBZ_Complete_Homeschool_Book.pdf` — 279 pages** (master cover + 2 contents pages + all 4 books), with PDF bookmarks for every book, section and page, and a continuous page number in the top-right corner.
Rebuild it with `python3 build/merge.py` after rendering the four books.

| Part | Pages in final PDF | Own pages |
|---|---|---|
| Master cover & contents | 1–3 | 3 |
| Book 1 · Homeschool Roadmap Workbook | 4–54 | 51 |
| Book 2 · Worksheet Book | 55–210 | 156 |
| Book 3 · Cars, Poems & Stories | 211–257 | 47 |
| Book 4 · Talk, Ask & Help | 258–279 | 22 |

A 50-page, A4, pictorial Islamic homeschool roadmap & workbook for a 4-year-old.

- **Print-ready PDF:** `output/MBZ_Homeschool_Workbook.pdf`
- **HTML version:** `output/MBZ_Homeschool_Workbook.html` (open in a browser → Print → A4, margins none, background graphics on)

## Worksheet Book (companion)
- **Print-ready PDF:** `output/MBZ_Worksheet_Book.pdf` — 156 pages, **139 solvable worksheets**
- Every worksheet: clear instructions (English + Roman Urdu), action icons, name/date, and a **reward strip** (3 stars, feeling face, sticker, parent sign).
- Every section (8) ends with a **reward chart + cut-out badge**; the book ends with a grand badge chart, certificate and an **answer key** for parents.
- Sections: Pencil Power (5) · Alphabet Hero (29: name, A–Z, big/small, missing letters) · Urdu Alif Bay (40: chart, one sheet per letter ا آ … ی, hidden letters ڑ ں ھ ء ے, matching, dots, missing letters) · Number Star (17) ·
  Shapes, Patterns & Puzzles (10) · My World & Me (10) · Little Muslim Star (18, incl. Noorani Qaida Lesson 1) · Smart Thinker / AI (10).

## Cars, Poems & Stories Activity Book (companion)
- **Print-ready PDF:** `output/MBZ_Cars_Poems_Stories.pdf` — 47 pages, **34 activities**, reward strip after every task, reward chart + badge after every section, certificate and answer key.
- 🎵 Poems & Rhymes (8): My Little Red Car, Traffic Light Song, Five Little Cars, Wheels on the Car, Who Made It? — Allah!, Twinkle (Allah made you), Machhli Jal Ki Rani Hai, Lab Pe Aati Hai Dua (Iqbal)
- 📖 Car Stories (3 stories + 3 activities): Muhammad's Little Red Car, Make Way for the Ambulance, The Bus That Waited — with the travel dua (43:13–14)
- 🚗 Car Club (12): colour by number, vehicle words, road tracing, picture graph, land/water/air, car park counting, patterns, maze, size order, shadows, road safety, dream car
- ✂️ Cut, Paste & Match (11): match the same, similar vehicles, number caterpillar, healthy plate, build my body, shape sort, build a house, build a car, big & small, finger counting, super review

## Talk, Ask & Help Book (companion)
- **Print-ready PDF:** `output/MBZ_Talk_Ask_Help.pdf` — 22 pages
- ❓ 70 basic questions with answers in 7 groups: About me · Body & health · My world · Numbers & thinking · Islam · Safety & manners · Feelings & AI — plus a Question Champion chart
- 📖 Read-aloud story “Muhammad's Home School Adventure” (3 pages) + story questions & answers + “I CAN” confidence page
- 🤔 His likely questions about home school, and curious why/where/how questions — with answers
- 🧹 Little Helper: indoor jobs with Ammi, indoor play, outdoor activities, weekly helper plan & Helping Hands chart, certificate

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
python3 build/build_fun.py   # cars, poems & stories book
node build/render.js MBZ_Cars_Poems_Stories.html
python3 build/build_talk.py  # talk, ask & help book
node build/render.js MBZ_Talk_Ask_Help.html
```
Content lives in `build/p_*.py`; shared styles/illustrations in `build/lib.py`.
Fonts (Fredoka, Nunito, Amiri) are under the SIL Open Font License.

Please verify all Arabic text against a Mushaf / with a qualified teacher before memorising.
