"""Cut small static subsets of Fraunces and IBM Plex Mono for embedding in SVGs.

Both fonts are under the SIL Open Font License. Sources are the TTFs in
github.com/google/fonts (ofl/fraunces, ofl/ibmplexmono).
Needs: pip install fonttools brotli

    python scripts/build_fonts.py Fraunces.ttf Fraunces-Italic.ttf IBMPlexMono-Regular.ttf IBMPlexMono-Medium.ttf
"""
import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

OUT = Path(__file__).parent / "fonts"
CHARS = "".join(chr(c) for c in range(0x20, 0x7F)) + "·×±→←—–’‘“”…•"

# name: (source index, variable axes to pin or None for a static font)
CUTS = {
    "fd.woff2": (0, {"opsz": 144, "wght": 560, "SOFT": 50, "WONK": 1}),  # display roman
    "fi.woff2": (1, {"opsz": 144, "wght": 380, "SOFT": 100, "WONK": 1}),  # display italic
    "mr.woff2": (2, None),  # Plex Mono Regular
    "mm.woff2": (3, None),  # Plex Mono Medium
}


def main(*srcs):
    OUT.mkdir(exist_ok=True)
    for name, (i, axes) in CUTS.items():
        font = TTFont(srcs[i])
        if axes:
            font = instantiateVariableFont(font, axes)
        opts = subset.Options()
        opts.flavor = "woff2"
        opts.layout_features = ["kern", "liga", "lnum", "tnum"]
        sub = subset.Subsetter(opts)
        sub.populate(text=CHARS)
        sub.subset(font)
        font.flavor = "woff2"
        font.save(OUT / name)
        print(name, (OUT / name).stat().st_size, "bytes")


if __name__ == "__main__":
    main(*sys.argv[1:5])
