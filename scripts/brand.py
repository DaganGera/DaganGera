"""Shared colours, fonts and SVG helpers for the profile graphics.

Colour sets are the same "worlds" as the portfolio site: each one is taken from
the thing its project looks at. Type is Fraunces for display and IBM Plex Mono
for labels and data.
"""
import base64
from pathlib import Path

HERE = Path(__file__).parent
FONTS = HERE / "fonts"

WORLDS = {
    # the papery outer skin of a red onion, with a green shoot
    "skin": dict(ground="#4A1237", ground2="#5A1844", ink="#F5DFEC", accent="#C6D63A", soft="#9B5A82", warm="#C65A97"),
    # oxide colours on tempered steel: blue at 300 C, straw at 220 C
    "temper": dict(ground="#1D3657", ground2="#16294A", ink="#E8EEF5", accent="#EDCB6B", soft="#5C7BA3"),
    # nutrient agar and the colony growing on it
    "agar": dict(ground="#E3A534", ground2="#D99A2B", ink="#16201C", accent="#0E5A53", soft="#9C6D17"),
    # the pale inner scale of a red onion
    "scale": dict(ground="#EDE3EA", ground2="#E2D3DD", ink="#2A1023", accent="#8E2A60", soft="#BFA5B6"),
    # solder mask and bare copper pads
    "mask": dict(ground="#0E4536", ground2="#0B3A2D", ink="#E7F1EA", accent="#F0A23B", soft="#4F8A76"),
}

FONT_FILES = {"FD": "fd.woff2", "FI": "fi.woff2", "MR": "mr.woff2", "MM": "mm.woff2"}
MONO_ADV = 0.6  # IBM Plex Mono advance width, in em


def font_css(families):
    out = []
    for fam in families:
        data = base64.b64encode((FONTS / FONT_FILES[fam]).read_bytes()).decode()
        out.append(f"@font-face{{font-family:{fam};src:url(data:font/woff2;base64,{data}) format('woff2')}}")
    return "".join(out)


BASE_CSS = """
.fd{font-family:FD,Georgia,serif}
.fi{font-family:FI,Georgia,serif;font-style:italic}
.mr{font-family:MR,Menlo,monospace}
.mm{font-family:MM,Menlo,monospace}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(w, h, label, css, body, families=("FD", "FI", "MR", "MM")):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{esc(label)}"><title>{esc(label)}</title>'
        f"<style>{font_css(families)}{BASE_CSS}{css}</style>{body}</svg>"
    )


def ground(w, h, c, rx=0, gid="g"):
    return (
        f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{c["ground"]}"/><stop offset="1" stop-color="{c["ground2"]}"/>'
        f"</linearGradient></defs>"
        f'<rect width="{w}" height="{h}" rx="{rx}" fill="url(#{gid})"/>'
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


def pulse(name, cycle, t_in, t_out=90.0, fade=5.0, prop="opacity", hidden="0", shown="1", ease=""):
    """Hidden until t_in, shown by t_in+fade, held to t_out, hidden again by t_out+fade."""
    k = keyframes(name, [(0, f"{prop}:{hidden}"), (t_in, f"{prop}:{hidden}"), (t_in + fade, f"{prop}:{shown}"),
                         (t_out, f"{prop}:{shown}"), (min(t_out + fade, 99.99), f"{prop}:{hidden}"), (100, f"{prop}:{hidden}")])
    return k + f".{name}{{animation:{name} {cycle}s infinite {ease}}}"
