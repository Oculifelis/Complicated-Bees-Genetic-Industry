"""Genetic Industry, round 5: three banner options (A, B, C) on the same machine wall as make_banner.py, each with the
name in a clearly different real typeface (SIL Open Font License 1.1, licences beside the fonts in
_toolkit/logokit/fonts). The wall is make_banner.py's, unchanged; only the title face and its colours differ.
Each title is the font cut to a pixel mask, two lines at one size, a 1 px ink outline and a hard drop shadow.

  A  Archivo Black                      heavy industrial grotesque, honey
  B  Big Shoulders Stencil Display Black  tall stencil, like lettering sprayed on a machine casing, honey
  C  Tektur Black                       squared technical face, honey

Run from the repo root:
    python branding/make_font_options.py [OUT]   -> OUT/<L>_banner.png (1280x400); 1x copies in branding/r5/
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, "../_toolkit/logokit")
from bannerkit import *  # noqa: E402,F403
from PIL import Image  # noqa: E402
import make_banner as mb  # noqa: E402

FONTS_DIR = "../_toolkit/logokit/fonts/"
W, H = mb.W, mb.H
HONEY, INK = mb.HONEY, mb.INK
SHADOW = HEX("#1a0c03")

OPTIONS = [
    # letter, face, variation, tracking, widest line, both lines' height
    ("A", FONTS_DIR + "ArchivoBlack-Regular.ttf", None, 0, 186, 60),      # kept clear of the side machines
    ("B", FONTS_DIR + "BigShouldersStencilDisplay-Variable.ttf", "Black", 2, 200, 66),   # tall face: more height
    ("C", FONTS_DIR + "Tektur-Variable.ttf", "Black", 0, 196, 60),
]


def wall():
    """make_banner.py's machine wall, drawn exactly as there."""
    cv = Canvas(W, H)
    im = cv.im
    for r, y0 in enumerate(mb.ROWS):
        for c in range(8):
            k = mb.COL_K[c] * (0.88 if r != 1 else 1.0)
            t = mb.tile(mb.tex(*mb.WALL[r][c]), k)
            im.alpha_composite(t, (c * 32, y0)) if y0 >= 0 else im.paste(t.crop((0, -y0, 32, 32)), (c * 32, 0))
    mb.shade_behind(cv, W // 2, 39, 104, 30, 0.45)
    return cv


def banner(face, variation, tracking, max_w=200, max_h=60):
    cv = wall()
    lines_t = ("GENETIC", "INDUSTRY")
    size = next(z for z in range(60, 8, -1)
                if max(ttf_mask_size(face, t, z, variation, tracking=tracking)[1] for t in lines_t) <= max_w
                and sum(ttf_mask_size(face, t, z, variation, tracking=tracking)[2] for t in lines_t) + 6 <= max_h)
    lines = [ttf_mask_size(face, t, size, variation, thresh=0.5, tracking=tracking) for t in lines_t]
    gap = 6
    total = lines[0][2] + gap + lines[1][2]
    y = (H - total) // 2 - 1
    for m, w, h, top in lines:
        mask_title(cv, m, (W - w) // 2, y, HONEY, INK, shadow=SHADOW, drop=(1, 2))
        y += h + gap
    return cv.im


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "C:/Users/MIles/Desktop/UPLOAD/25-Genetic-Industry/options"
    os.makedirs(out, exist_ok=True)
    os.makedirs(os.path.join(HERE, "r5"), exist_ok=True)
    for L, face, var, tr, mw, mh in OPTIONS:
        b = banner(face, var, tr, mw, mh)
        b.save(os.path.join(HERE, "r5", L + "_banner_1x.png"))
        up(b, 5).save(os.path.join(out, L + "_banner.png"))
    print("wrote", out)
