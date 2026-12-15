"""Genetic Industry, round 6: a font picker. The name set in twelve clearly different real typefaces (all SIL Open
Font License 1.1, licences beside the fonts in _toolkit/logokit/fonts), each on its own strip cut from the real
banner's machine wall (make_banner.py's wall, unchanged, rows 13-64 behind the title, x5 = 1280x260).
White letters, a 1 px ink outline and a hard drop shadow; the font's name is not drawn on the picture.

Pixel faces are drawn at their own pixel size and grown by whole pixels, so their grid stays exact.

Run from the repo root:
    python branding/make_font_picker.py [OUT]   -> OUT/<L>_font.png + OUT/options.json; 1x copies in branding/r6/
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, "../_toolkit/logokit")
from bannerkit import *  # noqa: E402,F403
from PIL import Image  # noqa: E402
import make_font_options as mfo  # noqa: E402

FD = "../_toolkit/logokit/fonts/"
WHITE = [HEX("#ffffff"), HEX("#f4f1ea"), HEX("#e4ded2")]
INK = HEX("#1d1008")
SHADOW = HEX("#120802")
STRIP = (13, 65)            # wall rows kept: the band behind the title (x5 = 1280x260)
LINES = ("GENETIC", "INDUSTRY")
GAP = 4

# letter, name, file, variation, native pixel size (pixel faces) or None, feel
FACES = [
    ("A", "Silkscreen Bold", FD + "Silkscreen-Bold.ttf", None, 8,
     "Small square pixel capitals, chunky and blocky like an old handheld screen."),
    ("B", "Press Start 2P", FD + "PressStart2P-Regular.ttf", None, 8,
     "Wide heavy arcade letters, like a title screen from an old console game."),
    ("C", "VT323", FD + "VT323-Regular.ttf", None, 12.5,
     "Thin tall terminal letters, like text on a green-screen lab computer."),
    ("D", "Jersey 10", FD + "Jersey10-Regular.ttf", None, 1000 / 53.6,
     "Narrow sporty pixel letters with a bit of curve, like a scoreboard."),
    ("E", "Monocraft", FD + "Monocraft.ttf", None, 9,
     "Very close to Minecraft's own lettering, so it feels like part of the game."),
    ("F", "Black Ops One", FD + "BlackOpsOne-Regular.ttf", None, None,
     "Military stencil with cut corners, like paint sprayed on a crate."),
    ("G", "Anton", FD + "Anton-Regular.ttf", None, None,
     "Tall, tight and very bold, like a poster headline."),
    ("H", "Zilla Slab Bold", FD + "ZillaSlab-Bold.ttf", None, None,
     "Heavy slab serif with square feet, like the nameplate on an old machine."),
    ("I", "Fredoka Bold", FD + "Fredoka-Variable.ttf", "Bold", None,
     "Soft and rounded, friendly rather than serious."),
    ("J", "Russo One", FD + "RussoOne-Regular.ttf", None, None,
     "Thick squared letters with rounded corners, solid and industrial."),
    ("K", "Audiowide", FD + "Audiowide-Regular.ttf", None, None,
     "Wide smooth sci-fi letters, like a lab on a space station."),
    ("L", "Chakra Petch Bold", FD + "ChakraPetch-Bold.ttf", None, None,
     "Clipped technical letters with sharp corners, like labels on equipment."),
]


def grow(mask, k):
    return {(x * k + i, y * k + j) for x, y in mask for i in range(k) for j in range(k)}


def pixel_mask(path, text, size, ss=8):
    """A pixel face at its own pixel size (one font pixel = one canvas pixel): drawn ss times large at every sub-pixel
    offset, keeping the offset whose cells come out whole (no half-covered pixels). Returns (mask, w, h, top)."""
    from PIL import ImageDraw, ImageFont
    f = ImageFont.truetype(path, size * ss)
    asc, desc = f.getmetrics()
    W_, H_ = int(f.getlength(text)) // ss + 6, (asc + desc) // ss + 6
    best = None
    for oy in range(ss):
        for ox in range(ss):
            big = Image.new("L", (W_ * ss, H_ * ss), 0)
            ImageDraw.Draw(big).text((2 * ss + ox, 2 * ss + oy), text, font=f, fill=255)
            px = big.resize((W_, H_), Image.BOX).tobytes()
            mid = sum(1 for v in px if 24 < v < 232)
            if best is None or mid < best[0]:
                best = (mid, px)
    px = best[1]
    m = {(i % W_, i // W_) for i, v in enumerate(px) if v > 127}
    x0, y0 = min(p[0] for p in m), min(p[1] for p in m)
    m = {(x - x0, y - y0) for x, y in m}
    return m, max(p[0] for p in m) + 1, max(p[1] for p in m) + 1, y0 - 2


def lines_for(path, var, native, max_w=212, max_h=45):
    if native:
        base = [pixel_mask(path, t, native) for t in LINES]
        bw = max(l[1] for l in base)
        bh = base[0][2] + base[1][2]
        k = max(1, min(190 // bw, (max_h - 3) // bh))     # whole font pixels, kept clear of the side machines
        return [(grow(m, k), w * k, h * k, top * k) for m, w, h, top in base]
    for z in range(60, 6, -1):
        ls = [ttf_mask_size(path, t, z, var, thresh=0.5) for t in LINES]
        if max(l[1] for l in ls) <= max_w and ls[0][2] + ls[1][2] + GAP <= max_h:
            return ls
    raise ValueError(path)


def strip(path, var, native):
    cv = mfo.wall()
    ls = lines_for(path, var, native)
    gap = GAP if not native else 3
    total = ls[0][2] + gap + ls[1][2]
    cy = (STRIP[0] + STRIP[1]) // 2
    y = cy - (total + 2) // 2
    for m, w, h, top in ls:
        mask_title(cv, m, (cv.im.width - w) // 2, y, WHITE, INK, shadow=SHADOW, drop=(1, 2))
        y += h + gap
    return cv.im.crop((0, STRIP[0], cv.im.width, STRIP[1]))


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "C:/Users/MIles/Desktop/UPLOAD/25-Genetic-Industry/options"
    os.makedirs(out, exist_ok=True)
    r6 = os.path.join(HERE, "r6")
    os.makedirs(r6, exist_ok=True)
    opts = []
    for L, name, path, var, native, feel in FACES:
        s = strip(path, var, native)
        s.save(os.path.join(r6, L + "_font_1x.png"))
        up(s, 5).save(os.path.join(out, L + "_font.png"))
        opts.append({"id": L, "label": "%s: %s" % (L, name), "desc": feel})
    with open(os.path.join(out, "options.json"), "w", encoding="utf-8") as f:
        json.dump(opts, f, indent=2)
    print("wrote", out)
