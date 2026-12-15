"""Genetic Industry's CurseForge banner and icon: pixel art on a 256x80 grid with _toolkit/logokit/bannerkit.py, the
release-kit way (_toolkit/releasekit/STYLE.md).

One of the bee family's set (Complicated Bees Unofficial, Career Bees, Apiflux, Manacomb, Complicated Trees): the same
honey title, ink and layout. Genetic Industry is a machine mod, so its background is a lab wall of its own two machines,
the Genome Extractor and the Genetic Imprinter, seen front-on: the real block textures at exactly 2x (one texture pixel
= one title pixel; never isometric, never repainted, only darkened per tile, as Fieldframe's banner does). The wall is
dim behind the name and brighter towards the sides, where the machines run with their real "active" frames. The icon
is the approved mod-list badge (src/main/resources/genindustry_logo.png), whole-number scaled. Run from the repo root:
    python branding/make_banner.py   -> branding/banner_*.png, branding/icon_504x504.png
"""
import math
import os
import sys

sys.path.insert(0, "../_toolkit/logokit")
from bannerkit import *  # noqa: E402,F403
from PIL import Image  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "branding")
RES = os.path.join(ROOT, "src", "main", "resources")
TEX = os.path.join(RES, "assets", "genindustry_bees", "textures", "block")
LOGO = os.path.join(RES, "genindustry_logo.png")
W, H = 256, 80

# The family's honey (Complicated Bees' honey droplet, as on the other banners), lightest first, and its ink.
HONEY = [HEX("#fff08a"), HEX("#ffd34d"), HEX("#e8b04a"), HEX("#e59a1e"), HEX("#c5852e"), HEX("#a85e12")]
INK = HEX("#2a1406")
# The kit has no big Y and its small one steps diagonally (breaks up at banner size): arms joined by a solid bar.
GLYPHS["Y"] = ["#...#", "#...#", "#...#", ".###.", "..#..", "..#..", "..#.."]
GLYPHS["R"] = ["####.", "#..##", "#..##", "####.", "#.##.", "#..##", "#..##"]


def tex(name, frame=0):
    """One 16x16 frame of a real block texture (animated strips are 16 wide, frames stacked)."""
    im = Image.open(os.path.join(TEX, name + ".png")).convert("RGBA")
    return im.crop((0, frame * 16, 16, frame * 16 + 16))


# The lab's light: the badge's deep teal (#1d3236) as a cool cast on the wall, so the white panels read as a dim lab
# rather than flat grey. Per channel, darkening only.
CAST = (0.86, 0.95, 1.0)
# Per column: the machines behind the name are off and dark, the outer ones run in full light.
COL_K = [0.86, 0.56, 0.30, 0.25, 0.25, 0.30, 0.56, 0.86]


def tile(im, k):
    """The texture darkened flat by k (with the lab's cool cast), at 2x."""
    px = [(int(r * k * CAST[0]), int(g * k * CAST[1]), int(b * k * CAST[2]), a) for r, g, b, a in im.get_flattened_data()]
    out = Image.new("RGBA", im.size)
    out.putdata(px)
    return out.resize((32, 32), Image.NEAREST)


# The wall, 8 machines across and three rows (the top and bottom rows cut by the frame). Fronts of both machines with
# their side panels between; the outermost columns run (the extractor's and imprinter's real active frames).
FRONT_E, FRONT_I = ("genome_extractor_inactive", 0), ("genetic_imprinter_inactive", 0)
SIDE_E, SIDE_L, SIDE_R = ("genome_extractor_sides", 0), ("genetic_imprinter_side_l", 0), ("genetic_imprinter_side_r", 0)
RUN_E, RUN_I = ("genome_extractor_active", 3), ("genetic_imprinter_active", 0)
WALL = [
    [RUN_I, SIDE_E, SIDE_R, FRONT_E, SIDE_E, FRONT_I, SIDE_E, RUN_E],
    [RUN_E, FRONT_I, FRONT_E, SIDE_E, FRONT_I, SIDE_R, FRONT_E, RUN_I],
    [RUN_I, SIDE_E, SIDE_E, FRONT_I, SIDE_L, FRONT_E, SIDE_E, RUN_E],
]
ROWS = (-12, 20, 52)


def shade_behind(cv, cx, cy, rx, ry, depth):
    """Darken the wall round the name (a soft oval, the textures only multiplied, never repainted), so the
    honey letters don't sit on the same gold as the machines' frames."""
    for y in range(H):
        for x in range(W):
            e = math.hypot((x - cx) / rx, (y - cy) / ry)
            t = max(0.0, min(1.0, (1.35 - e) / 0.6))
            if t > 0:
                k = 1 - depth * t * t * (3 - 2 * t)
                r, g, b, a = cv.get(x, y)
                cv.put(x, y, (int(r * k), int(g * k), int(b * k), a))


def banner():
    cv = Canvas(W, H)
    im = cv.im
    for r, y0 in enumerate(ROWS):
        for c in range(8):
            k = COL_K[c] * (0.88 if r != 1 else 1.0)
            im.alpha_composite(tile(tex(*WALL[r][c]), k), (c * 32, y0)) if y0 >= 0 else \
                im.paste(tile(tex(*WALL[r][c]), k).crop((0, -y0, 32, 32)), (c * 32, 0))
    shade_behind(cv, W // 2, 38, 100, 28, 0.3)
    # The family's honey title in Inter Black (OFL, cut to pixels).
    m1, w1, h1, _ = ttf_mask_size("inter", "Genetic", 29, "Black", thresh=0.5, tracking=1)
    m2, w2, h2, _ = ttf_mask_size("inter", "Industry", 29, "Black", thresh=0.5, tracking=1)
    y1 = (H - (h1 + 4 + h2)) // 2 + 1
    y2 = y1 + h1 + 4
    mask_title(cv, m1, (W - w1) // 2, y1, HONEY, INK, shadow=INK)
    mask_title(cv, m2, (W - w2) // 2, y2, HONEY, INK, shadow=INK)
    return cv.im


def icon():
    """The approved mod-list badge: 240 px at x10 of its 24 px art, brought back to 24."""
    big = Image.open(LOGO).convert("RGBA")
    k = big.width // 24
    small = Image.new("RGBA", (24, 24))
    for y in range(24):
        for x in range(24):
            small.putpixel((x, y), big.getpixel((x * k + k // 2, y * k + k // 2)))
    return small


if __name__ == "__main__":
    b = banner()
    ic = icon()
    save_all(b, ic, OUT)
    up(ic, 21).save(os.path.join(OUT, "icon_504x504.png"))
    print("wrote", OUT)
