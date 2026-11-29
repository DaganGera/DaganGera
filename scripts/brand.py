"""Shared colours, fonts and SVG helpers for the profile graphics.

Colour sets are the same "worlds" as the portfolio site: each one is taken from
the thing its project looks at.
"""
import base64
from pathlib import Path

HERE = Path(__file__).parent
FONTS = HERE / "fonts"

WORLDS = {
    # the papery outer skin of a red onion, with a green shoot
    "skin": dict(ground="#4A1237", ground2="#5A1844", ink="#F5DFEC", accent="#C6D63A", soft="#9B5A82"),
    # oxide colours on tempered steel: blue at 300 C, straw at 220 C
    "temper": dict(ground="#1D3657", ground2="#16294A", ink="#E8EEF5", accent="#EDCB6B", soft="#5C7BA3"),
    # nutrient agar and the colony growing on it
    "agar": dict(ground="#E3A534", ground2="#D99A2B", ink="#16201C", accent="#0E5A53", soft="#9C6D17"),
    # the pale inner scale of a red onion
    "scale": dict(ground="#EDE3EA", ground2="#E4D6E0", ink="#2A1023", accent="#8E2A60", soft="#BFA5B6"),
    # solder mask and bare copper pads
    "mask": dict(ground="#0E4536", ground2="#0B3A2D", ink="#E7F1EA", accent="#F0A23B", soft="#4F8A76"),
}

# family name in CSS -> subset file built by build_fonts.py
FONT_FILES = {"AD": "display.woff2", "AL": "label.woff2", "BR": "serif.woff2"}


def font_css(families=("AD", "AL", "BR")):
    out = []
    for fam in families:
        data = base64.b64encode((FONTS / FONT_FILES[fam]).read_bytes()).decode()
        out.append(
            f"@font-face{{font-family:{fam};src:url(data:font/woff2;base64,{data}) format('woff2')}}"
        )
    return "".join(out)


BASE_CSS = """
.ad{font-family:AD,'Arial Black',sans-serif}
.al{font-family:AL,'Helvetica Neue',Arial,sans-serif}
.br{font-family:BR,Georgia,serif}
.fb{transform-box:fill-box}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(w, h, label, css, body, families=("AD", "AL", "BR")):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{esc(label)}"><title>{esc(label)}</title>'
        f"<style>{font_css(families)}{BASE_CSS}{css}</style>{body}</svg>"
    )


def ground(w, h, c, rx=0):
    """Flat ground with a slight darkening toward the bottom right, like the cover."""
    return (
        f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{c["ground"]}"/><stop offset="1" stop-color="{c["ground2"]}"/>'
        f"</linearGradient></defs>"
        f'<rect width="{w}" height="{h}" rx="{rx}" fill="url(#g)"/>'
    )


def text(x, y, s, cls, size, fill, anchor="start", extra=""):
    return (
        f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" fill="{fill}" '
        f'text-anchor="{anchor}" {extra}>{esc(s)}</text>'
    )


def keyframes(name, stops):
    """stops: list of (percent, css) pairs."""
    body = "".join(f"{p:.3f}%{{{css}}}" for p, css in stops)
    return f"@keyframes {name}{{{body}}}"
