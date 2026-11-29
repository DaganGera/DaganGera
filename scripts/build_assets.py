"""Build the animated SVG cards used in the profile README.

    pip install fonttools brotli
    python scripts/build_assets.py

Every number drawn here comes from the linked repository's README.
All motion is CSS keyframes inside the SVG, so GitHub renders it with no
JavaScript, and it stops for readers who ask their system for reduced motion.
"""
import math
import random
from pathlib import Path

from fontTools.ttLib import TTFont

from brand import FONTS, WORLDS, esc, ground, keyframes, svg, text

ASSETS = Path(__file__).parent.parent / "assets"
W = 1440


def measurer(fname):
    f = TTFont(FONTS / fname)
    cmap, hmtx, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm

    def advances(s, size):
        return [hmtx[cmap[ord(ch)]][0] * size / upm if ord(ch) in cmap else size * 0.5 for ch in s]

    return advances


def title_block(c, kicker, title_lines, line, meta, x=60, y=74, size=64):
    """Left column shared by the project cards, matching the Triton card."""
    adv = measurer("display.woff2")
    widest = max(sum(adv(t, size)) for t in title_lines)
    size = min(size, int(size * 452 / widest))
    out = [text(x, y, kicker, "br", 27, c["accent"])]
    ty = y + size + 6
    for t in title_lines:
        out.append(text(x, ty, t, "ad", size, c["accent"]))
        ty += size * 0.98
    ty += 26
    for ln in line:
        out.append(text(x, ty, ln, "br", 26, c["ink"]))
        ty += 34
    ty += 6
    for m in meta:
        out.append(text(x, ty, m, "al", 21, c["ink"], extra='opacity=".72"'))
        ty += 29
    return "".join(out)


# --------------------------------------------------------------------------
# Typewriter line under the cover
# --------------------------------------------------------------------------
def tagline():
    c = WORLDS["skin"]
    h = 132
    adv = measurer("display.woff2")
    phrases = [
        "few-shot visual inspection",
        "fused Triton kernels",
        "what tokens cost in joules",
        "skills for coding agents",
    ]
    size = 46
    x0 = 268
    base_y = 84
    slot = 100 / len(phrases)
    cycle = 4.2 * len(phrases)
    css, body = [], []
    body.append(f'<rect width="{W}" height="{h}" fill="{c["ground"]}"/>')  # flat, so the cover block has no seam
    body.append(text(60, base_y, "I work on", "br", 42, c["ink"]))
    for i, p in enumerate(phrases):
        a = adv(p, size)
        cum = [0]
        for v in a:
            cum.append(cum[-1] + v)
        total = cum[-1]
        start, end = i * slot, (i + 1) * slot
        type_end = start + slot * 0.42
        erase_start = start + slot * 0.86
        erase_end = start + slot * 0.97
        # cover: a ground-coloured block that slides right, uncovering one glyph at a time
        stops = [(0, "transform:translateX(0)"), (start, "transform:translateX(0)")]
        n = len(p)
        for k in range(1, n + 1):
            stops.append((start + (type_end - start) * k / n, f"transform:translateX({cum[k]:.1f}px)"))
        for k in range(n, -1, -1):  # backspace, faster than typing
            stops.append((erase_start + (erase_end - erase_start) * (n - k) / n, f"transform:translateX({cum[k]:.1f}px)"))
        stops.append((100, "transform:translateX(0)"))
        css.append(keyframes(f"t{i}", stops))
        css.append(f".c{i}{{animation:t{i} {cycle}s infinite steps(1,end)}}")
        css.append(keyframes(f"v{i}", [(0, "opacity:0"), (start, "opacity:0"), (start + 0.01, "opacity:1"),
                                        (erase_end, "opacity:1"), (erase_end + 0.01, "opacity:0"), (100, "opacity:0")]))
        css.append(f".p{i}{{animation:v{i} {cycle}s infinite}}")
        body.append(
            f'<g class="p{i}">'
            + text(x0, base_y, p, "ad", size, c["accent"])
            + f'<g class="c{i}"><rect x="{x0 - 2}" y="{base_y - 52}" width="{total + 40}" height="70" fill="{c["ground"]}"/>'
            + f'<rect class="cur" x="{x0 + 3}" y="{base_y - 40}" width="5" height="48" fill="{c["accent"]}"/></g></g>'
        )
    css.append(keyframes("blink", [(0, "opacity:1"), (50, "opacity:1"), (50.01, "opacity:0"), (100, "opacity:0")]))
    css.append(".cur{animation:blink 1s infinite}")
    body.append(f'<line x1="60" y1="{h - 1}" x2="{W - 60}" y2="{h - 1}" stroke="{c["soft"]}" stroke-width="1" opacity=".6"/>')
    label = "I work on " + ", ".join(phrases)
    out = svg(W, h, label, "".join(css), "".join(body))
    # reduced motion: show the first phrase in full and hide the cover
    out = out.replace(
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}}",
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}.c0{opacity:0}.p1,.p2,.p3{opacity:0}}",
    )
    return out


# --------------------------------------------------------------------------
# SPOT-TAP: a patch head scanning a steel strip
# --------------------------------------------------------------------------
def spot_tap():
    c = WORLDS["temper"]
    h = 420
    rnd = random.Random(7)
    px, py, pw, ph = 600, 56, 780, 216
    cols, rows = 24, 6
    cw, chh = pw / cols, ph / rows
    cycle = 9.0
    scan_s, scan_e = 4.0, 42.0  # percent of cycle
    css, body = [], [ground(W, h, c)]
    body.append(title_block(
        c, "SPOT-TAP · joint first author", ["Defects", "from boxes"],
        ["A few boxed examples teach", "a new defect type."],
        ["Frozen CLIP and DINOv2", "Manuscript under review"],
    ))
    body.append(f'<line x1="548" y1="44" x2="548" y2="{h - 44}" stroke="{c["soft"]}" opacity=".55"/>')
    # steel plate
    body.append(
        f'<defs><linearGradient id="steel" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="#7F95AE"/><stop offset=".5" stop-color="#6A819C"/><stop offset="1" stop-color="#58708C"/></linearGradient>'
        f'<clipPath id="plate"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="6"/></clipPath></defs>'
    )
    body.append(f'<g clip-path="url(#plate)"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="url(#steel)"/>')
    for _ in range(70):  # rolling marks
        y = py + rnd.random() * ph
        body.append(f'<line x1="{px}" y1="{y:.1f}" x2="{px + pw}" y2="{y:.1f}" stroke="#E8EEF5" stroke-width="{rnd.choice([.6, 1, 1.4])}" opacity="{rnd.uniform(.04, .14):.2f}"/>')
    # three defect types from NEU-DET
    defects = [
        ("scratches", (px + 120, py + 40, 150, 70)),
        ("inclusion", (px + 400, py + 120, 110, 60)),
        ("pitted surface", (px + 610, py + 36, 120, 90)),
    ]
    d1 = defects[0][1]
    body.append(f'<path d="M{d1[0] + 10},{d1[1] + 58} L{d1[0] + 140},{d1[1] + 12}" stroke="#DCE6F0" stroke-width="3" opacity=".85"/>')
    body.append(f'<path d="M{d1[0] + 30},{d1[1] + 62} L{d1[0] + 128},{d1[1] + 28}" stroke="#DCE6F0" stroke-width="1.5" opacity=".6"/>')
    d2 = defects[1][1]
    body.append(f'<path d="M{d2[0] + 8},{d2[1] + 34} C{d2[0] + 30},{d2[1] + 14} {d2[0] + 70},{d2[1] + 18} {d2[0] + 102},{d2[1] + 26} C{d2[0] + 80},{d2[1] + 40} {d2[0] + 40},{d2[1] + 46} {d2[0] + 8},{d2[1] + 34}Z" fill="#26364C" opacity=".85"/>')
    d3 = defects[2][1]
    for _ in range(26):
        cx, cy = d3[0] + rnd.uniform(10, d3[2] - 10), d3[1] + rnd.uniform(10, d3[3] - 10)
        body.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rnd.uniform(1.5, 4.5):.1f}" fill="#2A3B52" opacity="{rnd.uniform(.5, .9):.2f}"/>')
    # patch grid; patches under a defect light up when the scan line passes
    for i in range(cols):
        t = scan_s + (scan_e - scan_s) * (i + 0.5) / cols
        hit_cls = f"h{i}"
        css.append(keyframes(f"k{i}", [(0, "opacity:0"), (t, "opacity:0"), (t + 1.5, "opacity:.62"),
                                        (90, "opacity:.62"), (96, "opacity:0"), (100, "opacity:0")]))
        css.append(f".{hit_cls}{{animation:k{i} {cycle}s infinite}}")
        for j in range(rows):
            x, y = px + i * cw, py + j * chh
            body.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw:.1f}" height="{chh:.1f}" fill="none" stroke="#E8EEF5" stroke-opacity=".13"/>')
            for _, (dx, dy, dw, dh) in defects:
                if x + cw > dx and x < dx + dw and y + chh > dy and y < dy + dh:
                    body.append(f'<rect class="{hit_cls}" x="{x + 2:.1f}" y="{y + 2:.1f}" width="{cw - 4:.1f}" height="{chh - 4:.1f}" fill="{c["accent"]}"/>')
                    break
    # scan line
    css.append(keyframes("scan", [(0, "transform:translateX(0);opacity:0"), (scan_s, "transform:translateX(0);opacity:1"),
                                  (scan_e, f"transform:translateX({pw}px);opacity:1"), (scan_e + 2, f"transform:translateX({pw}px);opacity:0"),
                                  (100, f"transform:translateX({pw}px);opacity:0")]))
    css.append(f".scan{{animation:scan {cycle}s infinite linear}}")
    body.append(f'<g class="scan" opacity="0"><rect x="{px - 40}" y="{py}" width="40" height="{ph}" fill="{c["accent"]}" opacity=".18"/>'
                f'<rect x="{px - 2}" y="{py}" width="3" height="{ph}" fill="{c["accent"]}"/></g>')
    body.append("</g>")
    body.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="6" fill="none" stroke="{c["soft"]}"/>')
    # boxes draw in after the scan, with class tags
    for n, (name, (dx, dy, dw, dh)) in enumerate(defects):
        per = 2 * (dw + dh) + 8
        t0 = 46 + n * 6
        css.append(keyframes(f"b{n}", [(0, f"stroke-dashoffset:{per}"), (t0, f"stroke-dashoffset:{per}"),
                                        (t0 + 7, "stroke-dashoffset:0"), (90, "stroke-dashoffset:0;opacity:1"),
                                        (96, f"stroke-dashoffset:0;opacity:0"), (100, f"stroke-dashoffset:{per};opacity:0")]))
        css.append(keyframes(f"l{n}", [(0, "opacity:0"), (t0 + 5, "opacity:0"), (t0 + 8, "opacity:1"), (90, "opacity:1"), (96, "opacity:0"), (100, "opacity:0")]))
        css.append(f".bx{n}{{stroke-dasharray:{per};animation:b{n} {cycle}s infinite}}.lb{n}{{animation:l{n} {cycle}s infinite}}")
        body.append(f'<rect class="bx{n}" x="{dx - 4}" y="{dy - 4}" width="{dw + 8}" height="{dh + 8}" fill="none" stroke="{c["accent"]}" stroke-width="3"/>')
        tw = len(name) * 11.5 + 22
        body.append(f'<g class="lb{n}"><rect x="{dx - 5.5}" y="{dy - 34}" width="{tw:.0f}" height="30" fill="{c["accent"]}"/>'
                    + text(dx + 6, dy - 12, name, "al", 19, c["ground"]) + "</g>")
    # stats
    stats = [("+11.2", "points over training-free"),
             ("9K", "parameters in the patch head"),
             ("4", "held-out benchmarks")]
    for k, (big, small) in enumerate(stats):
        x = px + [0, 300, 600][k]
        body.append(text(x, 340, big, "ad", 40, c["accent"]))
        body.append(text(x, 368, small, "br", 21, c["ink"], extra='opacity=".85"'))
    return svg(W, h, "SPOT-TAP: a 9K-parameter patch head on frozen CLIP and DINOv2 names defect types from a few boxed examples; +11.2 points over its training-free counterpart",
               "".join(css), "".join(body))


# --------------------------------------------------------------------------
# Emergent Attention: local rules growing on agar, plus the parameter gap
# --------------------------------------------------------------------------
def emergent():
    c = WORLDS["agar"]
    h = 420
    rnd = random.Random(3)
    fx, fy, cell, pitch, cols, rows = 600, 52, 13, 16, 49, 9
    seeds = [(8, 4), (27, 2), (41, 6)]
    cycle = 10.0
    css, body = [], [ground(W, h, c)]
    body.append(title_block(
        c, "Emergent Attention", ["Local", "rules"],
        ["A cellular automaton stands in", "for six attention blocks."],
        ["CIFAR-100 · ViT hybrid · neighbours only"],
    ))
    body.append(f'<line x1="548" y1="44" x2="548" y2="{h - 44}" stroke="{c["soft"]}" opacity=".6"/>')
    buckets = 40
    for b in range(buckets):
        t = 2 + b * 1.15
        css.append(keyframes(f"g{b}", [(0, "opacity:0;transform:scale(.2)"), (t, "opacity:0;transform:scale(.2)"),
                                        (t + 4, "opacity:1;transform:scale(1)"), (84 + b * .2, "opacity:1;transform:scale(1)"),
                                        (min(99.9, 90 + b * .2), "opacity:0;transform:scale(.4)"), (100, "opacity:0;transform:scale(.2)")]))
        css.append(f".g{b}{{animation:g{b} {cycle}s infinite}}")
    css.append(".cl{transform-box:fill-box;transform-origin:center}")
    for i in range(cols):
        for j in range(rows):
            d = min(math.hypot((i - sx) * 0.8, j - sy) for sx, sy in seeds)
            ring = math.sin(d * 1.25 + rnd.random() * 1.2)
            if ring < -0.05 or rnd.random() < 0.18:
                continue
            b = min(buckets - 1, int(d * 2.2 + rnd.random() * 2))
            fill = c["accent"] if ring > 0.55 else c["ink"] if rnd.random() < 0.12 else c["soft"]
            op = 1 if fill != c["soft"] else 0.75
            body.append(f'<rect class="cl g{b}" x="{fx + i * pitch}" y="{fy + j * pitch}" width="{cell}" height="{cell}" fill="{fill}" fill-opacity="{op}"/>')
    # parameter bars
    by = 252
    body.append(text(600, by - 22, "Parameters", "al", 19, c["ink"], extra='opacity=".7"'))
    body.append(text(1380, by - 22, "CIFAR-100 top-1", "al", 19, c["ink"], "end", 'opacity=".7"'))
    rows_ = [("Hybrid (ours)", 6.46, "81.91%", c["accent"], True), ("Swin-Tiny", 27.60, "81.56%", c["soft"], False)]
    maxw = 300
    for k, (name, p, acc, col, ours) in enumerate(rows_):
        y = by + k * 66
        wbar = maxw * p / 27.60
        body.append(text(600, y + 24, name, "br", 25, c["ink"]))
        css.append(keyframes(f"bar{k}", [(0, "transform:scaleX(0)"), (4 + k * 4, "transform:scaleX(0)"), (22 + k * 4, "transform:scaleX(1)"),
                                          (92, "transform:scaleX(1)"), (98, "transform:scaleX(0)"), (100, "transform:scaleX(0)")]))
        css.append(f".bar{k}{{transform-box:fill-box;transform-origin:left;animation:bar{k} {cycle}s infinite cubic-bezier(.2,.8,.2,1)}}")
        body.append(f'<rect class="bar{k}" x="790" y="{y + 4}" width="{wbar:.1f}" height="26" fill="{col}"/>')
        body.append(text(790 + wbar + 12, y + 25, f"{p:.2f}M", "al", 21, c["ink"]))
        body.append(text(1380, y + 30, acc, "ad", 32 if ours else 28, c["ink"] if ours else c["soft"], "end"))
    body.append(text(600, 392, "Edges past Swin-Tiny with under a quarter of the parameters.", "br", 23, c["ink"], extra='opacity=".85"'))
    return svg(W, h, "Emergent Attention: hybrid NCA-ViT reaches 81.91% top-1 on CIFAR-100 with 6.46M parameters; Swin-Tiny reaches 81.56% with 27.60M",
               "".join(css), "".join(body))


# --------------------------------------------------------------------------
# PRGA: regions of an onion photo linked to written class descriptions
# --------------------------------------------------------------------------
def prga():
    c = WORLDS["skin"]
    h = 440
    cycle = 10.0
    css, body = [], [ground(W, h, c)]
    body.append(title_block(
        c, "PRGA · few-shot inspection", ["Region", "graph"],
        ["Photo regions meet written", "descriptions of each class."],
        ["1.1M-parameter graph adapter",
         "Frozen CLIP, DINOv2 and OWLv2",
         "584 leaked near-copies removed"],
    ))
    body.append(f'<line x1="548" y1="44" x2="548" y2="{h - 44}" stroke="{c["soft"]}" opacity=".55"/>')
    # the photo and the onion in it
    ox, oy, r = 735, 240, 84
    body.append('<rect x="610" y="70" width="250" height="300" rx="4" fill="#3A0D2B"/>')
    body.append(f'<path d="M{ox},{oy - r - 8} C{ox - 4},{oy - r - 40} {ox + 6},{oy - r - 58} {ox + 14},{oy - r - 70}" stroke="{c["accent"]}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    body.append(f'<path d="M{ox},{oy - r - 8} C{ox - 10},{oy - r - 30} {ox - 22},{oy - r - 44} {ox - 30},{oy - r - 50}" stroke="{c["accent"]}" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8"/>')
    body.append(f'<ellipse cx="{ox}" cy="{oy}" rx="{r}" ry="{r * .92}" fill="#8E2A60"/>')
    for k, rr in enumerate([.78, .56, .34, .12]):
        body.append(f'<ellipse cx="{ox}" cy="{oy}" rx="{r * rr:.1f}" ry="{r * .92:.1f}" fill="none" stroke="#C65A97" stroke-opacity="{.55 - k * .08:.2f}" stroke-width="2"/>')
    body.append(f'<ellipse cx="{ox - 30}" cy="{oy - 34}" rx="22" ry="34" fill="#F5DFEC" opacity=".12" transform="rotate(-20 {ox - 30} {oy - 34})"/>')
    spots = [(ox + 34, oy + 30, 16), (ox - 44, oy + 46, 11)]
    for sx, sy, sr in spots:
        body.append(f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="#1E0816" opacity=".9"/><circle cx="{sx + 5}" cy="{sy - 3}" r="{sr * .5:.1f}" fill="#1E0816"/>')
    regions = [
        ("photo", 610, 70, 250, 300),
        ("object", ox - r - 10, oy - r - 74, 2 * r + 20, 2 * r + 80),
        ("part", ox - r + 4, oy - r + 2, 2 * r - 8, r - 6),
        ("part", ox - r + 4, oy + 4, 2 * r - 8, r - 8),
        ("spot", spots[0][0] - 24, spots[0][1] - 24, 48, 48),
        ("spot", spots[1][0] - 19, spots[1][1] - 19, 38, 38),
    ]
    nodes_x, text_x = 1000, 1170
    node_y = [100 + k * 50 for k in range(6)]
    classes = ["healthy red", "unhealthy red", "healthy white", "unhealthy white"]
    class_y = [120 + k * 66 for k in range(4)]
    win = 1  # the photo shows mould spots on a red onion
    # region boxes and their node
    for k, (name, x, y, w, hh) in enumerate(regions):
        per = 2 * (w + hh)
        t0 = 3 + k * 4
        css.append(keyframes(f"r{k}", [(0, f"stroke-dashoffset:{per:.0f};opacity:1"), (t0, f"stroke-dashoffset:{per:.0f};opacity:1"),
                                        (t0 + 6, "stroke-dashoffset:0;opacity:1"), (90, "stroke-dashoffset:0;opacity:1"),
                                        (96, "stroke-dashoffset:0;opacity:0"), (100, "stroke-dashoffset:0;opacity:0")]))
        dash = f"stroke-dasharray:{per:.0f}" if k else "stroke-dasharray:6 6"
        css.append(f".r{k}{{{dash};animation:r{k} {cycle}s infinite}}" if k else f".r{k}{{animation:n{k} {cycle}s infinite}}")
        col = c["accent"] if name == "spot" else c["ink"]
        body.append(f'<rect class="r{k}" x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{hh:.0f}" fill="none" stroke="{col}" stroke-width="2.2" stroke-opacity=".9"/>')
        # node
        css.append(keyframes(f"n{k}", [(0, "opacity:0"), (t0 + 4, "opacity:0"), (t0 + 7, "opacity:1"), (90, "opacity:1"), (96, "opacity:0"), (100, "opacity:0")]))
        css.append(f".n{k}{{animation:n{k} {cycle}s infinite}}")
        ny = node_y[k]
        body.append(f'<g class="n{k}"><path d="M{x + w:.0f},{y + 8:.0f} C{x + w + 60:.0f},{y + 8:.0f} {nodes_x - 80},{ny} {nodes_x - 10},{ny}" stroke="{col}" stroke-opacity=".35" stroke-width="1.5" fill="none"/>'
                    f'<circle cx="{nodes_x}" cy="{ny}" r="9" fill="{col}"/>' + text(nodes_x - 18, ny - 14, name, "al", 17, c["ink"], "end", 'opacity=".75"') + "</g>")
    # graph edges node -> class, then message pulses
    css.append(keyframes("edge", [(0, "opacity:0"), (30, "opacity:0"), (36, "opacity:1"), (90, "opacity:1"), (96, "opacity:0"), (100, "opacity:0")]))
    css.append(keyframes("flow", [(0, "stroke-dashoffset:60"), (100, "stroke-dashoffset:0")]))
    css.append(f".edge{{animation:edge {cycle}s infinite}}.flow{{stroke-dasharray:6 14;animation:flow 1.2s linear infinite}}")
    body.append('<g class="edge">')
    for ny in node_y:
        for k, cy in enumerate(class_y):
            hot = k == win
            body.append(f'<path class="{"flow" if hot else ""}" d="M{nodes_x + 9},{ny} C{nodes_x + 70},{ny} {text_x - 70},{cy} {text_x},{cy}" '
                        f'stroke="{c["accent"] if hot else c["soft"]}" stroke-width="{2 if hot else 1}" stroke-opacity="{.85 if hot else .45}" fill="none"/>')
    body.append("</g>")
    # class description pills; the predicted one lights up
    for k, (name, cy) in enumerate(zip(classes, class_y)):
        hot = k == win
        body.append(f'<rect x="{text_x}" y="{cy - 22}" width="206" height="44" rx="22" fill="none" stroke="{c["soft"]}" stroke-width="1.5"/>')
        body.append(text(text_x + 103, cy + 7, name, "al", 19, c["ink"], "middle"))
        if hot:
            css.append(keyframes("win", [(0, "opacity:0"), (52, "opacity:0"), (56, "opacity:1"), (90, "opacity:1"), (96, "opacity:0"), (100, "opacity:0")]))
            css.append(f".win{{animation:win {cycle}s infinite}}")
            body.append(f'<g class="win"><rect x="{text_x}" y="{cy - 22}" width="206" height="44" rx="22" fill="{c["accent"]}"/>'
                        + text(text_x + 103, cy + 7, name, "al", 19, c["ground"], "middle") + "</g>")
    body.append(text(text_x + 103, 64, "class descriptions", "al", 17, c["ink"], "middle", 'opacity=".75"'))
    body.append(text(nodes_x, 64, "regions", "al", 17, c["ink"], "middle", 'opacity=".75"'))
    # headline number
    body.append(text(1170, 400, "0.890", "ad", 40, c["accent"]))
    body.append(text(1170, 424, "macro-F1 at 4 photos per class", "br", 19, c["ink"], extra='opacity=".85"'))
    return svg(W, h, "PRGA: a 1.1M-parameter graph adapter links onion photo regions to written class descriptions; 0.890 macro-F1 at four photos per class",
               "".join(css), "".join(body))


# --------------------------------------------------------------------------
# Tokenizer tax: energy per sentence relative to English, Qwen3.5-4B on a T4
# --------------------------------------------------------------------------
def tokenizer_tax():
    c = WORLDS["scale"]
    data = [("English", 1.00), ("Hindi", 2.05), ("Bengali", 2.20), ("Marathi", 2.33), ("Tamil", 2.58),
            ("Telugu", 2.85), ("Gujarati", 3.08), ("Kannada", 3.09), ("Malayalam", 3.13),
            ("Punjabi", 3.90), ("Odia", 3.92)]
    rh, top = 29, 58
    h = top + rh * len(data) + 56
    cycle = 10.0
    lx, bx, maxv, bw = 600, 760, 4.0, 400
    css, body = [], [ground(W, h, c)]
    body.append(title_block(
        c, "The tokenizer tax", ["Joules", "per sentence"],
        ["Same sentence, ten Indian", "languages, measured on a GPU."],
        ["Qwen3.5-4B on an NVIDIA T4, batch 1",
         "Energy tracks tokens within 1.2%"],
    ))
    body.append(f'<line x1="548" y1="44" x2="548" y2="{h - 44}" stroke="{c["soft"]}"/>')
    for g in range(5):
        x = bx + bw * g / maxv
        body.append(f'<line x1="{x:.1f}" y1="{top - 14}" x2="{x:.1f}" y2="{top + rh * len(data)}" stroke="{c["soft"]}" stroke-opacity=".6" {"stroke-dasharray=\"4 5\"" if g else ""}/>')
        body.append(text(x, top + rh * len(data) + 26, f"{g}x", "al", 18, c["ink"], "middle", 'opacity=".6"'))
    for k, (name, v) in enumerate(data):
        y = top + k * rh
        en = k == 0
        t0 = 3 + k * 3.2
        css.append(keyframes(f"e{k}", [(0, "transform:scaleX(0)"), (t0, "transform:scaleX(0)"), (t0 + 9, "transform:scaleX(1)"),
                                        (90, "transform:scaleX(1)"), (97, "transform:scaleX(0)"), (100, "transform:scaleX(0)")]))
        css.append(keyframes(f"f{k}", [(0, "opacity:0"), (t0 + 7, "opacity:0"), (t0 + 10, "opacity:1"), (90, "opacity:1"), (95, "opacity:0"), (100, "opacity:0")]))
        css.append(f".e{k}{{transform-box:fill-box;transform-origin:left;animation:e{k} {cycle}s infinite cubic-bezier(.2,.8,.2,1)}}.f{k}{{animation:f{k} {cycle}s infinite}}")
        body.append(text(bx - 18, y + 17, name, "br", 21, c["ink"], "end"))
        w = bw * v / maxv
        col = c["ink"] if en else c["accent"]
        body.append(f'<rect class="e{k}" x="{bx}" y="{y + 2}" width="{w:.1f}" height="{rh - 9}" fill="{col}" fill-opacity="{1 if en or v > 3.5 else .78}"/>')
        hi = name == "Odia"
        body.append(f'<g class="f{k}">' + text(bx + w + 10, y + 19, f"{v:.2f}x" + ("  the energy of English" if hi else ""), "al", 19, c["accent"] if hi else c["ink"]) + "</g>")
    return svg(W, h, "The tokenizer tax: energy per sentence relative to English on Qwen3.5-4B and an NVIDIA T4, from 2.05x for Hindi to 3.92x for Odia",
               "".join(css), "".join(body))


# --------------------------------------------------------------------------
# Footer: a strip of cells, the same automaton look as the cover
# --------------------------------------------------------------------------
def footer():
    c = WORLDS["skin"]
    h = 120
    rnd = random.Random(11)
    css, body = [], [ground(W, h, c)]
    pitch, cell = 14, 10
    cols, rows = W // pitch, 5
    cycle = 7.0
    for b in range(12):
        css.append(keyframes(f"w{b}", [(0, "opacity:.08"), (b * 6, "opacity:.08"), (b * 6 + 8, "opacity:1"), (b * 6 + 24, "opacity:.25"), (100, "opacity:.08")]))
        css.append(f".w{b}{{animation:w{b} {cycle}s infinite}}")
    for i in range(cols):
        for j in range(rows):
            dens = 0.5 + 0.5 * math.sin(i / 9 + j * .8)
            if rnd.random() > dens * .7:
                continue
            col = c["accent"] if rnd.random() < .35 else "#C65A97"
            b = min(11, int(i / cols * 10 + rnd.random() * 2))
            body.append(f'<rect class="w{b}" x="{i * pitch + 4}" y="{14 + j * pitch}" width="{cell}" height="{cell}" fill="{col}"/>')
    body.append(text(60, h - 16, "DAGANGERA  /  CHENNAI, INDIA", "al", 18, c["ink"], extra='opacity=".8" letter-spacing="2"'))
    body.append(text(W - 60, h - 16, "Built from code in this repository", "br", 19, c["ink"], "end", 'opacity=".7"'))
    return svg(W, h, "Footer: a strip of cellular-automaton cells", "".join(css), "".join(body))


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    for name, fn in [("tagline", tagline), ("spot-tap", spot_tap), ("emergent-attention", emergent),
                     ("prga", prga), ("tokenizer-tax", tokenizer_tax), ("footer", footer)]:
        out = ASSETS / f"{name}.svg"
        out.write_text(fn())
        print(out.name, out.stat().st_size // 1024, "KB")
