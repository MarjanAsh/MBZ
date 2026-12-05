"""Add binding margins to a finished A4 PDF by shrinking each page's content evenly and centring it.

Usage: python3 build/binding.py IN.pdf OUT.pdf [side_mm]
Default side margin is 15 mm on the left and right; top and bottom come out a little larger
(about 21 mm) because the A4 shape is kept. The same margins on both sides mean the file works for
single-sided or double-sided printing and for spiral, comb or glued binding. Bookmarks are kept."""
import sys
from pypdf import PdfReader, PdfWriter, Transformation

MM = 72 / 25.4


def add_margins(src, dst, side_mm=15.0):
    reader = PdfReader(src)
    w = PdfWriter(clone_from=reader)
    for page in w.pages:
        pw, ph = float(page.mediabox.width), float(page.mediabox.height)
        s = (pw - 2 * side_mm * MM) / pw
        tx = side_mm * MM
        ty = (ph - ph * s) / 2
        page.add_transformation(Transformation().scale(s, s).translate(tx, ty))
        page.mediabox.lower_left, page.mediabox.upper_right = (0, 0), (pw, ph)
        page.cropbox.lower_left, page.cropbox.upper_right = (0, 0), (pw, ph)
        page.compress_content_streams(level=9)
    w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
    with open(dst, "wb") as f:
        w.write(f)
    return len(w.pages), s, ty / MM


if __name__ == "__main__":
    n, s, tb = add_margins(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 15.0)
    print(f"{n} pages · content scaled to {s:.1%} · left/right margin {float(sys.argv[3]) if len(sys.argv) > 3 else 15.0:.0f} mm · top/bottom {tb:.1f} mm")
