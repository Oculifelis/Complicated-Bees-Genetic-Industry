"""Genetic Industry, round 7: six colour options for the title. Zilla Slab Bold was picked (round 6, option H) and
asked for a colour change, so every option is make_banner.py's real banner (the same machine wall, the same Zilla Slab
Bold title, 1 px ink outline, hard shadow) and they differ only in the title's colourway (make_banner.COLOURS).

Run from the repo root:
    python branding/make_colour_options.py [OUT]   -> OUT/<L>_banner.png (1280x400) + OUT/options.json; 1x in branding/r7/
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_banner as mb  # noqa: E402
from bannerkit import up  # noqa: E402

OPTIONS = [
    ("A", "A: Lab green", "Fresh lab green, like the green pair in the badge's helix."),
    ("B", "B: Gene-helix teal", "Cool teal taken from the badge's helix strand."),
    ("C", "C: Warm amber", "Warm amber gold, the family's honey colour in the new font."),
    ("D", "D: Signal red", "Bright warning red, like a lamp on a running machine."),
    ("E", "E: White on steel, teal shadow", "Cool white-steel letters with a teal drop shadow behind them."),
    ("F", "F: Magenta and teal two-tone", "Genetic in the helix's magenta and Industry in its teal, the two strands."),
]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/Desktop/UPLOAD/25-Genetic-Industry/options")
    os.makedirs(out, exist_ok=True)
    r7 = os.path.join(HERE, "r7")
    os.makedirs(r7, exist_ok=True)
    opts = []
    for L, label, desc in OPTIONS:
        b = mb.banner(L)
        b.save(os.path.join(r7, L + "_banner_1x.png"))
        up(b, 5).save(os.path.join(out, L + "_banner.png"))
        opts.append({"id": L, "label": label, "desc": desc})
    with open(os.path.join(out, "options.json"), "w", encoding="utf-8") as f:
        json.dump(opts, f, indent=2)
    print("wrote", out)
