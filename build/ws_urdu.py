from ws_lib import *
from urdu_data import URDU, SPECIAL, ORDER, ALL, SIMILAR


def U(text, size=30, extra=""):
    return f'<span style="font-family:Amiri;font-weight:700;font-size:{size}px;line-height:1.6;direction:rtl;unicode-bidi:isolate;{extra}">{text}</span>'


def ar_outline(text, size=170, w=300, h=240, base=0.6):
    return (f'<svg viewBox="0 0 {w} {h}" width="100%" style="display:block;max-height:58mm"><text x="{w / 2}" y="{h * base:.0f}" font-size="{size}" font-family="Amiri" font-weight="700" '
            f'text-anchor="middle" direction="rtl" fill="#fff" stroke="#334155" stroke-width="3" stroke-linejoin="round">{text}</text></svg>')


def tl(ch, name):
    return f'Harf <span style="font-family:Amiri">{ch}</span> · {name}'


def find_row(ch, seed):
    sims = SIMILAR.get(ch, "").split() or [ch]
    others = [sims[i % len(sims)] for i in range(6)]
    row = shuf([ch] * 4 + others, seed)
    return '<div style="display:grid;grid-template-columns:repeat(10,1fr);gap:1.6mm;direction:rtl">' + "".join(
        f'<div class="tile" style="padding:0;height:19mm">{U(x, 38, "line-height:1.9")}</div>' for x in row) + "</div>"


def urdu_letter_ws(row, i):
    ch, name, word, roman, eng, emo = row
    body = f'''<div style="display:grid;grid-template-columns:1fr 1.2fr;gap:3mm">
<div class="tile" style="padding:1mm 2mm">{part(1, "Colour the big letter", "Bara harf rang karo")}{ar_outline(ch, 150, 300, 240, 0.76) if ch == "آ" else ar_outline(ch)}</div>
<div class="tile" style="background:var(--s);border-color:var(--c);gap:1mm">{E(emo, 70)}{U(word, 38)}
<div>{U(f"{ch} سے {word}", 26)}</div><div class="fred" style="font-size:15px">{name} se {roman} <span style="color:var(--c)">({eng})</span></div></div></div>
{part(2, "Trace the letter — start from the RIGHT side ⬅️", "Harf trace karo — daayen se shuru")}{trace_row(ch, 6, 72, 760, True, "#22c55e", "Amiri", 700, arabic=True)}
{part(3, f"Find and circle every {U(ch, 22)} — there are 4!", f"Har {name} par daira lagao")}{find_row(ch, i * 13 + 5)}
{part(4, f"Draw something else that starts with {name}", f"{name} se shuru hone wali koi aur cheez banao")}{draw_box("")}'''
    return ws("urdu", tl(ch, name), ["colour", "trace", "circle", "draw"],
              f"Say “{name} se {roman}”. Colour the big {name}, trace it from the right, then find all four {name} letters.",
              f"Bolo “{name} se {roman}”. Bara {name} rang karo, daayen se trace karo, phir chaaron {name} dhoondo.",
              body, f"Urdu letter {name}: shape, sound, word", answer=f"Circle 4 × {ch}",
              tip="Say the letter sound clearly; point to the dots — dots change the letter!")


def chart_ws():
    cells = ""
    for ch in ORDER:
        c, name, word, roman, eng, emo = ALL[ch]
        cells += (f'<div class="tile" style="padding:.4mm 0;gap:0;justify-content:space-between"><div style="display:flex;align-items:center;gap:1mm">{U(ch, 30, "line-height:1.5;color:#713f12")}{E(emo, 19)}</div>'
                  f'<div style="font-size:9px;font-weight:800;line-height:1.1">{name}</div><div style="display:flex;align-items:center;gap:1mm">{U(word, 13, "line-height:1.5")}'
                  f'<span style="width:3.6mm;height:3.6mm;border:2px solid var(--c);border-radius:50%;display:inline-block"></span></div></div>')
    for t in ["محمد", "⭐"]:
        inner = U(t, 30) + '<div class="fred" style="font-size:9.5px;direction:ltr">My name!</div>' if t == "محمد" else E(t, 30) + f'<div class="fred" style="font-size:9.5px;direction:ltr">{"40 letters" if t == "⭐" else "MashaAllah!"}</div>'
        cells += f'<div class="tile" style="background:var(--s);border-style:dashed;border-color:var(--c)">{inner}</div>'
    body = part(1, "Point to each letter, say its name and its word. Colour the circle when you know it", "Har harf aur lafz bolo — yaad ho to daira rang karo") + \
        f'<div style="flex:1;min-height:0;display:grid;grid-template-columns:repeat(7,1fr);grid-auto-rows:1fr;gap:1.4mm;direction:rtl">{cells}</div>'
    return ws("urdu", "Urdu Alif Bay Chart", ["say", "colour"], "This is the whole Urdu Alif Bay! Read it from the RIGHT. Say “Alif se Angoor, Alif Madd se Aam, Bay se Bakri…”.",
              "Yeh poori Urdu Alif Bay hai! Daayen se parho: “Alif se Angoor, Alif Madd se Aam, Bay se Bakri…”. Jo harf yaad ho us ka daira rang karo.",
              body, "Urdu alphabet recognition (40 letters)", tip="Stick this chart on the wall and say 5 letters every day.")


def special_ws():
    rows = ""
    for ch, name, word, roman, eng, emo in SPECIAL:
        rows += (f'<div class="crow" style="direction:rtl;gap:4mm"><div class="tile" style="width:22mm;height:20mm;background:var(--s);border-color:var(--c)">{U(ch, 42, "line-height:1.7")}</div>'
                 f'{E(emo, 46)}<div style="flex:1;direction:rtl">{U(word, 40)}</div>'
                 f'<div style="direction:ltr;text-align:left;width:52mm"><div class="fred" style="font-size:15px">{name}</div><div style="font-size:12px">{roman} = {eng}</div></div></div>')
    body = part(1, "These letters hide INSIDE words. Find the letter in each word and circle it", "Yeh harf lafz ke andar chhupe hain — dhoondo aur daira lagao") + \
        f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-around;gap:2mm">{rows}</div>' + \
        '<div class="note center">💡 No Urdu word <b>starts</b> with <span style="font-family:Amiri;unicode-bidi:isolate;direction:rtl">ڑ ں ھ ء ے</span> — we find them in the middle or at the end. <span class="ru">(Yeh harf lafz ke shuru mein nahi aate.)</span></div>'
    return ws("urdu", 'Hidden Letters <span style="font-family:Amiri;unicode-bidi:isolate;direction:rtl">ڑ ں ھ ء ے</span>', ["circle", "say"], "Ammi/Abbu reads each word. Look for the special letter inside the word and circle it.",
              "Ammi/Abbu lafz parhein. Lafz ke andar khaas harf dhoondo aur us par daira lagao.", body, "Urdu letters that come inside words",
              answer="ڑ in پہاڑ (end) · ں in ماں (end) · ھ in بھالو (after ب) · ء in چائے (middle, as ئ) · ے in پتے (end)")


def match_ws():
    picks = ["ب", "س", "ش", "م", "ک", "ہ"]
    left = [(U(ch, 46, "line-height:1.6"), ALL[ch][1]) for ch in picks]
    right = [(ALL[ch][5], f'{ALL[ch][3]}') for ch in shuf(picks, 17)]
    body = part(1, "Draw a line from each letter to the picture that starts with it", "Harf ko us ki tasveer se milao") + match_cols(left, right, 44, gap="40mm")
    return ws("urdu", "Match the Letter to the Picture", ["match", "say"], "Say each letter. Which picture starts with that letter? Draw a line to it.",
              "Har harf bolo. Kaunsi tasveer us harf se shuru hoti hai? Lakeer milao.", body, "Letter–sound matching in Urdu",
              answer="ب–Bakri, س–Saib, ش–Sher, م–Machhli, ک–Kela, ہ–Haathi")


def dots_ws():
    letters = [("ب", 1), ("ت", 2), ("ث", 3), ("ن", 1), ("ج", 1), ("خ", 1), ("ش", 3), ("ق", 2), ("ز", 1), ("ح", 0)]
    cells = "".join(f'<div class="tile" style="gap:1mm;padding:1.5mm">{U(ch, 54, "line-height:1.7")}<div style="display:flex;align-items:center;gap:1.5mm;direction:ltr"><span class="fred" style="font-size:12px">Dots:</span><div class="nbox" style="width:12mm;height:10mm"></div></div></div>' for ch, _ in letters)
    body = part(1, "Count the dots on each letter and write the number (0, 1, 2 or 3)", "Har harf ke nuqte gino aur number likho") + \
        f'<div style="flex:1;display:grid;grid-template-columns:repeat(5,1fr);gap:3mm;direction:rtl">{cells}</div>' + \
        part(2, "Now colour the dots with a red crayon 🔴", "Nuqton ko laal rang karo") + \
        '<div class="note center">💡 Dots make letters different: ب has 1 dot, ت has 2, ث has 3 — same shape, new letter!</div>'
    return ws("urdu", "Dots, Dots, Dots!", ["count", "write", "colour"], "Look at each letter. How many dots does it have? Count and write the number in the box.",
              "Har harf dekho. Is ke kitne nuqte hain? Gino aur dabbe mein number likho.", body, "Letter discrimination by dots, counting",
              answer=" · ".join(f"{ch}={n}" for ch, n in letters))


def missing_ws():
    rows = [("ا آ _ پ", "ب", ["ب", "س", "م"]), ("ج چ _ خ", "ح", ["ل", "ح", "و"]), ("د ڈ _ ر", "ذ", ["ذ", "ک", "ن"]),
            ("س ش _ ض", "ص", ["ع", "ب", "ص"]), ("ع _ ف ق", "غ", ["غ", "ی", "د"]), ("ک گ ل _", "م", ["ر", "م", "ت"])]
    rr = []
    for s, a, opts in rows:
        seq = " ".join(f'<span style="color:var(--c)">⬚</span>' if t == "_" else t for t in s.split())
        rr.append((f'<div style="direction:rtl;text-align:right">{U(seq, 34, "letter-spacing:4px")}</div>', [(U(o, 40), "") for o in opts]))
    body = part(1, "Read from the RIGHT. Which letter is missing in the box? Circle it", "Daayen se parho — ghaib harf par daira lagao") + circle_rows(rr, 40, "70mm") + \
        '<div class="note center">Sing the Alif Bay together first: “Alif, Alif Madd, Bay, Pay, Tay, Ttay, Say…” 🎵</div>'
    return ws("urdu", "Missing Letters (Alif Bay order)", ["circle", "say"], "Read each row from right to left. One letter is missing — circle the right one.",
              "Har qatar daayen se baayen parho. Aik harf ghaib hai — sahi harf par daira lagao.", body, "Alif Bay order",
              answer="ب · ح · ذ · ص · غ · م")


def urdu_sheets():
    chart = chart_ws()
    letters = [urdu_letter_ws(r, i) for i, r in enumerate(URDU)]
    return [chart] + letters + [special_ws(), match_ws(), dots_ws(), missing_ws()]
