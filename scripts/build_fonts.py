"""Cut two small static fonts for the record in assets/record*.svg.

Both are under the SIL Open Font License: Anybody (display) and Host Grotesk
(text), the pair used on marcben.vercel.app. Sources are the variable fonts.
Needs: pip install fonttools brotli

    python scripts/build_fonts.py Anybody[wdth,wght].woff2 HostGrotesk[wght].woff2
"""
import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

OUT = Path(__file__).parent / "fonts"
CHARS = "".join(chr(c) for c in range(0x20, 0x7F)) + "’"
CUTS = {"display.woff2": {"wdth": 74, "wght": 800}, "text.woff2": {"wght": 500}}


def main(*srcs):
    OUT.mkdir(exist_ok=True)
    for (name, axes), src in zip(CUTS.items(), srcs, strict=True):
        font = instantiateVariableFont(TTFont(src), axes)
        opts = subset.Options()
        opts.flavor = "woff2"
        sub = subset.Subsetter(opts)
        sub.populate(text=CHARS)
        sub.subset(font)
        font.flavor = "woff2"
        font.save(OUT / name)
        print(name, (OUT / name).stat().st_size, "bytes")


if __name__ == "__main__":
    main(*sys.argv[1:3])
