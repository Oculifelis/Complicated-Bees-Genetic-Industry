"""Page pictures for the CurseForge page: the mod's real textures, flat and front-on, at one whole-number scale on a dark
lab grey (texkit's `texsheet.page`). Gene samples are tinted the way the game tints them: layer 0 times the gene's
colour from util/geneColors.java (a blank sample is near-white, like lifespan, so it is left out). Animated strips use their first
frame (the extractor's running face uses a mid frame, as on the banner). Run from the repo root:
    python branding/make_sheets.py   -> branding/sheet_*.png
"""
import os
import sys
import tempfile

from PIL import Image

sys.path.insert(0, "../_toolkit/texkit")
from texsheet import page  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "branding")
TEX = os.path.join(ROOT, "src", "main", "resources", "assets", "genindustry_bees", "textures")
BG = "#24262a"
TMP = tempfile.mkdtemp(prefix="gi_sheets_")

# util/geneColors.java, in the order Complicated Bees lists its genes.
GENES = [("species", 0xFFAA00), ("lifespan", 0xFFFFFF), ("productivity", 0xB2F016), ("fertility", 0xFF03F2),
         ("temperature", 0xFF0000), ("humidity", 0xE05B22), ("flower", 0x00FF00), ("territory", 0x892ED9),
         ("effect", 0x05FCF4), ("active_time", 0xFFFF00), ("cave_dwelling", 0x555555), ("weatherproof", 0x0000FF)]


def frame(name, i=0, tint=None):
    im = Image.open(os.path.join(TEX, name + ".png")).convert("RGBA").crop((0, i * 16, 16, i * 16 + 16))
    if tint is not None:
        c = ((tint >> 16) & 255, (tint >> 8) & 255, tint & 255)
        im.putdata([(r * c[0] // 255, g * c[1] // 255, b * c[2] // 255, a) for r, g, b, a in im.get_flattened_data()])
    p = os.path.join(TMP, name.replace("/", "_") + "_%d_%s.png" % (i, tint))
    im.save(p)
    return p


def sheet(name, files, cols, scale):
    page(os.path.join(OUT, "sheet_" + name + ".png"), files, cols, scale, BG)
    print("sheet_" + name, len(files))


if __name__ == "__main__":
    sheet("machines", [frame("block/" + n, i) for n, i in (
        ("genome_extractor_inactive", 0), ("genome_extractor_active", 3), ("genome_extractor_sides", 0),
        ("genome_extractor_top", 0), ("genetic_imprinter_inactive", 0), ("genetic_imprinter_active", 0),
        ("genetic_imprinter_side_l", 0), ("genetic_imprinter_side_r", 0))], 8, 6)
    sheet("genes", [frame("item/gene_sample", 0, c) for _, c in GENES], 12, 5)
    sheet("items", [frame("item/" + n) for n in (
        "basic_labware", "improved_labware", "advanced_labware", "blank_genetic_template", "genetic_template_1",
        "genetic_template_2", "genetic_template_3", "genetic_template_complete", "honey_comb_ingot", "royal_ingot")],
        10, 6)
