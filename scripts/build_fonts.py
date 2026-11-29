"""Cut small static subsets of the portfolio's variable fonts for embedding in SVGs.

Anybody and Brygada 1918 are both under the SIL Open Font License.
Needs: pip install fonttools brotli

    python scripts/build_fonts.py /path/to/anybody.woff2 /path/to/brygada.woff2
"""
import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

OUT = Path(__file__).parent / "fonts"
CHARS = "".join(chr(c) for c in range(0x20, 0x7F)) + "·×±→←—–’‘“”…•▍█▌"

CUTS = {
    "display.woff2": (0, {"wdth": 150, "wght": 850}),
    "label.woff2": (0, {"wdth": 100, "wght": 560}),
    "serif.woff2": (1, {"wght": 400}),
}


def main(anybody, brygada):
    OUT.mkdir(exist_ok=True)
    srcs = [anybody, brygada]
    for name, (i, axes) in CUTS.items():
        font = instantiateVariableFont(TTFont(srcs[i]), axes)
        opts = subset.Options()
        opts.flavor = "woff2"
        opts.layout_features = ["kern", "liga", "tnum", "lnum"]
        sub = subset.Subsetter(opts)
        sub.populate(text=CHARS)
        sub.subset(font)
        font.flavor = "woff2"
        font.save(OUT / name)
        print(name, (OUT / name).stat().st_size, "bytes")


if __name__ == "__main__":
    main(*sys.argv[1:3])
