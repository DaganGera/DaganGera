"""Build the animated SVGs used in the profile README.

    pip install fonttools brotli
    python scripts/build_assets.py

Every graphic is drawn at the size GitHub shows it (the README column is 846px
wide, a grid cell about 400px), so text is never scaled down. Every number comes
from the linked repository's README. Motion is CSS keyframes inside the SVG:
no JavaScript, and it stops for readers who ask their system for reduced motion.
"""
import math
import random
from pathlib import Path

from brand import MONO_ADV, WORLDS, ground, keyframes, pulse, svg, text

ASSETS = Path(__file__).parent.parent / "assets"
TW, TH = 400, 262  # grid tile


def cell_field(rnd, x0, y0, cols, rows, pitch, size, seeds, colours, cycle, keep=lambda i, j: True,
               prefix="c", buckets=30, spread=2.0, ring=1.1):
    """Cells that appear in rings spreading from seeds, hold, then fade, on a loop."""
    css, body = [], []
    for b in range(buckets):
        t = 2 + b * (60 / buckets)
        css.append(keyframes(f"{prefix}{b}", [(0, "opacity:0"), (t, "opacity:0"), (t + 3, "opacity:1"),
                                               (86 + b * .25, "opacity:1"), (min(99.9, 92 + b * .25), "opacity:0"), (100, "opacity:0")]))
        css.append(f".{prefix}{b}{{animation:{prefix}{b} {cycle}s infinite}}")
    for i in range(cols):
        for j in range(rows):
            if not keep(i, j):
                continue
            d = min(math.hypot(i - sx, j - sy) for sx, sy in seeds)
            r = math.sin(d * ring + rnd.random() * 1.3)
            if r < 0 or rnd.random() < 0.2:
                continue
            b = min(buckets - 1, int(d * spread / 2 + rnd.random() * 1.5))
            col = colours[0] if r > 0.7 else colours[2] if rnd.random() < 0.1 else colours[1]
            body.append(f'<rect class="{prefix}{b}" x="{x0 + i * pitch}" y="{y0 + j * pitch}" width="{size}" height="{size}" fill="{col}"/>')
    return "".join(css), "".join(body)


def typewriter(phrases, x, y, size, colour, cover, cycle_per=4.0):
    """Monospace typing: a block the colour of the strip slides right one character at a time."""
    adv = size * MONO_ADV
    n_ph = len(phrases)
    slot = 100 / n_ph
    cycle = cycle_per * n_ph
    css, body = [], []
    for i, p in enumerate(phrases):
        n = len(p)
        s0 = i * slot
        type_end, erase_s, erase_e = s0 + slot * .45, s0 + slot * .85, s0 + slot * .97
        stops = [(0, "transform:translateX(0)"), (s0, "transform:translateX(0)")]
        stops += [(s0 + (type_end - s0) * k / n, f"transform:translateX({k * adv:.1f}px)") for k in range(1, n + 1)]
        stops += [(erase_s + (erase_e - erase_s) * (n - k) / n, f"transform:translateX({k * adv:.1f}px)") for k in range(n, -1, -1)]
        stops.append((100, "transform:translateX(0)"))
        css.append(keyframes(f"tw{i}", stops) + f".tw{i}{{animation:tw{i} {cycle}s infinite steps(1,end)}}")
        css.append(keyframes(f"tv{i}", [(0, "opacity:0"), (s0, "opacity:0"), (s0 + .01, "opacity:1"), (erase_e, "opacity:1"),
                                         (erase_e + .01, "opacity:0"), (100, "opacity:0")]) + f".tv{i}{{animation:tv{i} {cycle}s infinite}}")
        body.append(f'<g class="tv{i}">' + text(x, y, p, "mm", size, colour)
                    + f'<g class="tw{i}"><rect x="{x}" y="{y - size}" width="{n * adv + 30:.0f}" height="{size * 1.5:.0f}" fill="{cover}"/>'
                    + f'<rect class="cur" x="{x + 1}" y="{y - size * .78:.1f}" width="{adv * .9:.1f}" height="{size * .95:.1f}" fill="{colour}" opacity=".85"/></g></g>')
    css.append(keyframes("blink", [(0, "opacity:1"), (50, "opacity:1"), (50.01, "opacity:0"), (100, "opacity:0")]) + ".cur{animation:blink 1s infinite}")
    return "".join(css), "".join(body)


# --------------------------------------------------------------------------
def header():
    c = WORLDS["skin"]
    W, H, band = 846, 300, 52
    rnd = random.Random(5)
    css, body = [], [ground(W, H, c)]
    body.append(
        '<defs><linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
        '<stop offset=".35" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff"/></linearGradient>'
        f'<mask id="m"><rect x="420" width="{W - 420}" height="{H}" fill="url(#fade)"/></mask></defs>'
    )
    cc, cb = cell_field(rnd, 420, 6, 36, 20, 12, 9, [(18, 7), (30, 15), (8, 16)],
                        [c["accent"], c["warm"], c["ink"]], 14.0, keep=lambda i, j: rnd.random() > .3, spread=2.4, ring=1.0)
    css.append(cc)
    body.append(f'<g mask="url(#m)" opacity=".7">{cb}</g>')
    body.append(text(36, 50, "DAGANGERA  /  CHENNAI, INDIA", "mm", 12, c["ink"], extra='opacity=".75" letter-spacing="1.6"'))
    body.append(text(30, 150, "Marcben", "fd", 98, c["accent"]))
    body.append(text(36, 214, "James Samuel", "fi", 58, c["ink"]))
    # status strip with the typewriter
    strip_c = "#3D0E2D"
    body.append(f'<rect y="{H - band}" width="{W}" height="{band}" fill="{strip_c}"/>')
    body.append(text(36, H - 20, "~/now $", "mr", 15, c["ink"], extra='opacity=".6"'))
    tc, tb = typewriter(["few-shot visual inspection", "fusing kernels in Triton", "counting joules per token",
                         "writing skills for coding agents"], 116, H - 20, 15, c["accent"], strip_c)
    css.append(tc)
    body.append(tb)
    body.append(text(W - 36, H - 20, "computer vision · ML systems", "mr", 13, c["ink"], "end", 'opacity=".55"'))
    out = svg(W, H, "Marcben James Samuel. Computer vision and ML systems. DaganGera, Chennai, India.", "".join(css), "".join(body))
    return out.replace("*{animation:none!important}}", "*{animation:none!important}.tw0,.tv1,.tv2,.tv3{opacity:0}}")


# --------------------------------------------------------------------------
def dish():
    """A culture dish, floated beside the intro. Transparent, so it sits on light and dark themes."""
    a = WORLDS["agar"]
    S, R = 300, 128
    cx = cy = S / 2
    rnd = random.Random(9)
    body = [
        '<defs><radialGradient id="agar" cx=".45" cy=".4" r=".65"><stop offset="0" stop-color="#F0BC55"/>'
        f'<stop offset=".8" stop-color="{a["ground"]}"/><stop offset="1" stop-color="{a["ground2"]}"/></radialGradient>'
        f'<clipPath id="in"><circle cx="{cx}" cy="{cy}" r="{R - 6}"/></clipPath></defs>',
        f'<circle cx="{cx}" cy="{cy}" r="{R + 8}" fill="none" stroke="#9AA0A6" stroke-opacity=".45" stroke-width="2"/>',
        f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#agar)"/>',
    ]
    pitch, size = 9, 7
    n = int(2 * R / pitch)
    x0 = cx - n * pitch / 2
    keep = lambda i, j: math.hypot(x0 + i * pitch + size / 2 - cx, x0 + j * pitch + size / 2 - cy) < R - 10
    css, cells = cell_field(rnd, x0, x0, n, n, pitch, size, [(9, 10), (20, 19), (21, 7)],
                            [a["accent"], "#3C6B4F", a["ink"]], 12.0, keep, spread=2.6, ring=0.9)
    body.append(f'<g clip-path="url(#in)">{cells}</g>')
    body.append(f'<ellipse cx="{cx - 52}" cy="{cy - 70}" rx="46" ry="18" fill="#fff" opacity=".18" transform="rotate(-32 {cx - 52} {cy - 70})"/>')
    return svg(S, S, "A culture dish where cell colonies grow from local rules, the idea behind Emergent Attention", css, "".join(body), families=())


# --------------------------------------------------------------------------
def triton():
    c = WORLDS["mask"]
    W, H = 846, 250
    css, body = [], [ground(W, H, c)]
    body.append(text(32, 46, "01 · TRITON KERNEL FUSION", "mm", 12, c["accent"], extra='letter-spacing="1.2"'))
    body.append(text(30, 104, "Fewer trips", "fd", 44, c["ink"]))
    body.append(text(32, 150, "to DRAM", "fi", 44, c["accent"]))
    body.append(text(32, 206, "RTX 4060 · FP16 · batch 64", "mr", 12.5, c["ink"], extra='opacity=".7"'))
    body.append(text(32, 226, "one fused NCA block, per image", "mr", 12.5, c["ink"], extra='opacity=".7"'))
    x0, bw = 372, 442
    body.append(f'<line x1="340" y1="30" x2="340" y2="{H - 30}" stroke="{c["soft"]}" opacity=".6"/>')
    rows = [("unfused", 10.89, 12, c["soft"]), ("fused", 0.81, 1, c["accent"])]
    for k, (name, mb, n_part, col) in enumerate(rows):
        y = 58 + k * 64
        w = bw * mb / 10.89
        body.append(text(x0, y, name, "mr", 13, c["ink"]))
        body.append(text(x0 + bw, y, f"{mb:.2f} MB", "mm", 13, c["accent"] if k else c["ink"], "end"))
        body.append(f'<rect x="{x0}" y="{y + 10}" width="{bw}" height="18" fill="{c["ink"]}" opacity=".07"/>')
        body.append(f'<clipPath id="bar{k}"><rect x="{x0}" y="{y + 10}" width="{w:.1f}" height="18"/></clipPath>')
        body.append(f'<rect x="{x0}" y="{y + 10}" width="{w:.1f}" height="18" fill="{col}" opacity="{.55 if k == 0 else 1}"/>')
        # memory traffic: packets streaming along the bar
        dur = 2.4
        css.append(keyframes(f"pk{k}", [(0, "transform:translateX(-20px)"), (100, f"transform:translateX({w + 20:.0f}px)")]))
        parts = "".join(
            f'<rect x="{x0}" y="{y + 14}" width="12" height="10" rx="2" fill="{c["ink"]}" opacity=".75" '
            f'style="animation:pk{k} {dur}s linear infinite;animation-delay:-{dur * p / n_part:.2f}s"/>'
            for p in range(n_part))
        body.append(f'<g clip-path="url(#bar{k})">{parts}</g>')
    y = 206
    body.append(text(x0, y - 18, "throughput, images / s", "mr", 13, c["ink"], extra='opacity=".75"'))
    body.append(text(x0, y + 22, "1,589", "fd", 34, c["ink"], extra='opacity=".55"'))
    body.append(text(x0 + 118, y + 18, "→", "mr", 24, c["ink"], extra='opacity=".7"'))
    css.append(pulse("up", 6.0, 20, 92, 6))
    body.append('<g class="up">' + text(x0 + 160, y + 22, "2,201", "fd", 34, c["accent"]) + "</g>")
    body.append(text(x0 + bw, y + 22, "same accuracy", "mr", 12.5, c["ink"], "end", 'opacity=".7"'))
    return svg(W, H, "Triton kernel fusion: DRAM traffic per image fell from 10.89 MB to 0.81 MB; throughput rose from 1,589 to 2,201 images per second on an RTX 4060",
               "".join(css), "".join(body))


# --------------------------------------------------------------------------
def tile_frame(c, label, number, caption, right_caption=""):
    out = [ground(TW, TH, c)]
    out.append(text(18, 30, label, "mm", 11.5, c["accent"], extra='letter-spacing="1.1"'))
    out.append(text(16, 224, number, "fd", 42, c["ink"] if c is WORLDS["agar"] else c["accent"]))
    out.append(text(18, 248, caption, "mr", 11.5, c["ink"], extra='opacity=".8"'))
    if right_caption:
        out.append(text(TW - 18, 248, right_caption, "mr", 11.5, c["ink"], "end", 'opacity=".6"'))
    return "".join(out)


def prga():
    c = WORLDS["skin"]
    cyc = 10.0
    css, body = [], [tile_frame(c, "02 · PRGA", "0.890", "macro-F1 · 4 photos per class", "1.1M params")]
    ox, oy, r = 78, 128, 40
    body.append(f'<path d="M{ox},{oy - r} C{ox - 2},{oy - r - 12} {ox + 4},{oy - r - 20} {ox + 9},{oy - r - 26}" stroke="{c["accent"]}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    body.append(f'<ellipse cx="{ox}" cy="{oy}" rx="{r}" ry="{r * .92:.1f}" fill="#8E2A60"/>')
    for k, rr in enumerate([.75, .5, .25]):
        body.append(f'<ellipse cx="{ox}" cy="{oy}" rx="{r * rr:.1f}" ry="{r * .92:.1f}" fill="none" stroke="#C65A97" stroke-opacity="{.5 - k * .1:.2f}" stroke-width="1.5"/>')
    spots = [(ox + 16, oy + 14, 8), (ox - 20, oy + 22, 6)]
    for sx, sy, sr in spots:
        body.append(f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="#1E0816"/>')
    regions = [("object", ox - r - 6, oy - r - 32, 2 * r + 12, 2 * r + 38, c["ink"]),
               ("part", ox - r + 2, oy - r + 2, 2 * r - 4, r - 4, c["ink"]),
               ("spot", spots[0][0] - 13, spots[0][1] - 13, 26, 26, c["accent"]),
               ("spot", spots[1][0] - 11, spots[1][1] - 11, 22, 22, c["accent"])]
    nx = 186
    ny = [62, 96, 130, 164]
    for k, (name, x, y, w, h, col) in enumerate(regions):
        per = 2 * (w + h)
        t0 = 4 + k * 6
        css.append(keyframes(f"r{k}", [(0, f"stroke-dashoffset:{per:.0f};opacity:1"), (t0, f"stroke-dashoffset:{per:.0f};opacity:1"),
                                        (t0 + 7, "stroke-dashoffset:0;opacity:1"), (90, "stroke-dashoffset:0;opacity:1"),
                                        (95, "stroke-dashoffset:0;opacity:0"), (100, "stroke-dashoffset:0;opacity:0")]))
        css.append(f".r{k}{{stroke-dasharray:{per:.0f};animation:r{k} {cyc}s infinite}}")
        body.append(f'<rect class="r{k}" x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" fill="none" stroke="{col}" stroke-width="1.6"/>')
        css.append(pulse(f"n{k}", cyc, t0 + 5, 90, 4))
        body.append(f'<g class="n{k}"><path d="M{x + w:.0f},{y + 6:.0f} C{x + w + 30:.0f},{y + 6:.0f} {nx - 30},{ny[k]} {nx - 5},{ny[k]}" stroke="{col}" stroke-opacity=".35" fill="none"/>'
                    f'<circle cx="{nx}" cy="{ny[k]}" r="5" fill="{col}"/></g>')
    classes = ["healthy red", "unhealthy red", "healthy white", "unhealthy white"]
    px, pw = 262, 122
    py = [62, 96, 130, 164]
    css.append(pulse("edges", cyc, 32, 90, 5))
    css.append(keyframes("flow", [(0, "stroke-dashoffset:40"), (100, "stroke-dashoffset:0")]) + ".flow{stroke-dasharray:4 6;animation:flow 1s linear infinite}")
    body.append('<g class="edges">')
    for y1 in ny:
        for k, y2 in enumerate(py):
            hot = k == 1
            body.append(f'<path class="{"flow" if hot else ""}" d="M{nx + 5},{y1} C{nx + 40},{y1} {px - 40},{y2} {px},{y2}" stroke="{c["accent"] if hot else c["soft"]}" '
                        f'stroke-opacity="{.9 if hot else .4}" stroke-width="{1.5 if hot else 1}" fill="none"/>')
    body.append("</g>")
    for k, (name, y) in enumerate(zip(classes, py)):
        body.append(f'<rect x="{px}" y="{y - 12}" width="{pw}" height="24" rx="12" fill="{c["ground"]}" stroke="{c["soft"]}"/>')
        body.append(text(px + pw / 2, y + 4, name, "mr", 11, c["ink"], "middle"))
    css.append(pulse("win", cyc, 54, 90, 4))
    body.append(f'<g class="win"><rect x="{px}" y="{py[1] - 12}" width="{pw}" height="24" rx="12" fill="{c["accent"]}"/>'
                + text(px + pw / 2, py[1] + 4, classes[1], "mm", 11, c["ground"], "middle") + "</g>")
    return svg(TW, TH, "PRGA: regions of an onion photo linked to four class descriptions; 0.890 macro-F1 at four photos per class", "".join(css), "".join(body))


def spot_tap():
    c = WORLDS["temper"]
    cyc = 9.0
    rnd = random.Random(7)
    css, body = [], [tile_frame(c, "03 · SPOT-TAP", "9K", "params in the patch head", "+11.2 pts vs training-free")]
    px, py, pw, ph = 18, 44, 364, 128
    cols, rows = 14, 5
    cw, chh = pw / cols, ph / rows
    body.append('<defs><linearGradient id="st" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7F95AE"/>'
                f'<stop offset="1" stop-color="#58708C"/></linearGradient><clipPath id="pl"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="4"/></clipPath></defs>')
    body.append(f'<g clip-path="url(#pl)"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="url(#st)"/>')
    for _ in range(40):
        y = py + rnd.random() * ph
        body.append(f'<line x1="{px}" y1="{y:.1f}" x2="{px + pw}" y2="{y:.1f}" stroke="#E8EEF5" stroke-width="{rnd.choice([.6, 1])}" opacity="{rnd.uniform(.05, .14):.2f}"/>')
    defects = [("scratches", (px + 40, py + 30, 90, 46)), ("inclusion", (px + 170, py + 70, 70, 38)), ("pitted", (px + 270, py + 26, 70, 56))]
    d = defects[0][1]
    body.append(f'<path d="M{d[0] + 6},{d[1] + 40} L{d[0] + 84},{d[1] + 8}" stroke="#DCE6F0" stroke-width="2.2" opacity=".85"/>')
    d = defects[1][1]
    body.append(f'<path d="M{d[0] + 6},{d[1] + 22} C{d[0] + 22},{d[1] + 8} {d[0] + 48},{d[1] + 12} {d[0] + 64},{d[1] + 16} C{d[0] + 48},{d[1] + 28} {d[0] + 24},{d[1] + 30} {d[0] + 6},{d[1] + 22}Z" fill="#26364C" opacity=".85"/>')
    d = defects[2][1]
    for _ in range(18):
        body.append(f'<circle cx="{d[0] + rnd.uniform(6, d[2] - 6):.1f}" cy="{d[1] + rnd.uniform(6, d[3] - 6):.1f}" r="{rnd.uniform(1.2, 3.2):.1f}" fill="#2A3B52" opacity=".8"/>')
    s0, s1 = 4.0, 44.0
    for i in range(cols):
        t = s0 + (s1 - s0) * (i + .5) / cols
        css.append(keyframes(f"k{i}", [(0, "opacity:0"), (t, "opacity:0"), (t + 2, "opacity:.6"), (90, "opacity:.6"), (95, "opacity:0"), (100, "opacity:0")]) + f".k{i}{{animation:k{i} {cyc}s infinite}}")
        for j in range(rows):
            x, y = px + i * cw, py + j * chh
            body.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw:.1f}" height="{chh:.1f}" fill="none" stroke="#E8EEF5" stroke-opacity=".12"/>')
            if any(x + cw > dx and x < dx + dw and y + chh > dy and y < dy + dh for _, (dx, dy, dw, dh) in defects):
                body.append(f'<rect class="k{i}" x="{x + 1.5:.1f}" y="{y + 1.5:.1f}" width="{cw - 3:.1f}" height="{chh - 3:.1f}" fill="{c["accent"]}"/>')
    css.append(keyframes("scan", [(0, "transform:translateX(0);opacity:0"), (s0, "transform:translateX(0);opacity:1"), (s1, f"transform:translateX({pw}px);opacity:1"),
                                  (s1 + 2, f"transform:translateX({pw}px);opacity:0"), (100, f"transform:translateX({pw}px);opacity:0")]) + f".scan{{animation:scan {cyc}s infinite linear}}")
    body.append(f'<g class="scan"><rect x="{px - 24}" y="{py}" width="24" height="{ph}" fill="{c["accent"]}" opacity=".2"/><rect x="{px - 1.5}" y="{py}" width="2" height="{ph}" fill="{c["accent"]}"/></g></g>')
    body.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="4" fill="none" stroke="{c["soft"]}"/>')
    for n, (name, (dx, dy, dw, dh)) in enumerate(defects):
        t0 = 48 + n * 6
        css.append(pulse(f"b{n}", cyc, t0, 90, 4))
        tw = len(name) * 11 * MONO_ADV + 10
        body.append(f'<g class="b{n}"><rect x="{dx - 3}" y="{dy - 3}" width="{dw + 6}" height="{dh + 6}" fill="none" stroke="{c["accent"]}" stroke-width="2"/>'
                    f'<rect x="{dx - 4}" y="{dy - 20}" width="{tw:.0f}" height="17" fill="{c["accent"]}"/>' + text(dx + 1, dy - 7.5, name, "mm", 11, c["ground"]) + "</g>")
    return svg(TW, TH, "SPOT-TAP: a scan over a steel strip boxes scratches, an inclusion and pitting; a 9K-parameter patch head, 11.2 points over its training-free counterpart",
               "".join(css), "".join(body))


def emergent():
    c = WORLDS["agar"]
    cyc = 10.0
    rnd = random.Random(3)
    css, body = [], [tile_frame(c, "04 · EMERGENT ATTENTION", "81.91%", "CIFAR-100 top-1 · neighbours only")]
    cc, cb = cell_field(rnd, 18, 42, 37, 8, 10, 8, [(6, 3), (19, 5), (31, 2)], [c["accent"], c["soft"], c["ink"]], cyc, prefix="e", spread=2.2)
    css.append(cc)
    body.append(cb)
    rows = [("ours", 6.46, c["accent"]), ("Swin-T", 27.60, c["soft"])]
    for k, (name, p, col) in enumerate(rows):
        y = 140 + k * 24
        w = 210 * p / 27.60
        body.append(text(18, y + 10, name, "mm" if k == 0 else "mr", 11.5, c["ink"]))
        css.append(keyframes(f"bar{k}", [(0, "transform:scaleX(0)"), (8 + k * 5, "transform:scaleX(0)"), (26 + k * 5, "transform:scaleX(1)"),
                                          (92, "transform:scaleX(1)"), (97, "transform:scaleX(0)"), (100, "transform:scaleX(0)")])
                   + f".bar{k}{{transform-box:fill-box;transform-origin:left;animation:bar{k} {cyc}s infinite cubic-bezier(.2,.8,.2,1)}}")
        body.append(f'<rect class="bar{k}" x="76" y="{y}" width="{w:.1f}" height="12" fill="{col}"/>')
        body.append(text(76 + w + 8, y + 10, f"{p:.2f}M params" if k == 0 else f"{p:.2f}M", "mr", 11.5, c["ink"]))
    body.append(text(TW - 18, 224, "Swin-T 81.56%", "mr", 11.5, c["ink"], "end", 'opacity=".75"'))
    return svg(TW, TH, "Emergent Attention: a cellular automaton in place of six attention blocks; 81.91% on CIFAR-100 with 6.46M parameters, against Swin-Tiny's 81.56% with 27.60M",
               "".join(css), "".join(body))


def tokenizer():
    c = WORLDS["scale"]
    cyc = 10.0
    css, body = [], [tile_frame(c, "05 · THE TOKENIZER TAX", "3.92×", "Odia vs English, joules per sentence", "Qwen3.5-4B · T4")]
    data = [("English", 1.00), ("Hindi", 2.05), ("Tamil", 2.58), ("Telugu", 2.85), ("Punjabi", 3.90), ("Odia", 3.92)]
    bx, bw = 96, 236
    for g in range(5):
        x = bx + bw * g / 4
        dash = 'stroke-dasharray="3 4"' if g else ""
        body.append(f'<line x1="{x:.1f}" y1="44" x2="{x:.1f}" y2="{44 + 20 * len(data)}" stroke="{c["soft"]}" stroke-opacity=".7" {dash}/>')
    for k, (name, v) in enumerate(data):
        y = 46 + k * 20
        w = bw * v / 4
        t0 = 4 + k * 5
        body.append(text(18, y + 11, name, "mr", 11.5, c["ink"]))
        css.append(keyframes(f"e{k}", [(0, "transform:scaleX(0)"), (t0, "transform:scaleX(0)"), (t0 + 10, "transform:scaleX(1)"),
                                        (92, "transform:scaleX(1)"), (97, "transform:scaleX(0)"), (100, "transform:scaleX(0)")])
                   + f".e{k}{{transform-box:fill-box;transform-origin:left;animation:e{k} {cyc}s infinite cubic-bezier(.2,.8,.2,1)}}")
        body.append(f'<rect class="e{k}" x="{bx}" y="{y + 1}" width="{w:.1f}" height="13" fill="{c["ink"] if k == 0 else c["accent"]}" fill-opacity="{1 if k in (0, 5) else .7}"/>')
        css.append(pulse(f"v{k}", cyc, t0 + 9, 92, 3))
        body.append(f'<g class="v{k}">' + text(bx + w + 6, y + 11.5, f"{v:.2f}×", "mm" if k == 5 else "mr", 11.5, c["accent"] if k == 5 else c["ink"]) + "</g>")
    return svg(TW, TH, "The tokenizer tax: energy per sentence relative to English on Qwen3.5-4B and an NVIDIA T4, from 2.05x for Hindi to 3.92x for Odia",
               "".join(css), "".join(body))


def strip():
    """A thin divider of cells for the bottom of the page."""
    c = WORLDS["skin"]
    W, H = 846, 22
    rnd = random.Random(2)
    css, body = [], []
    for b in range(10):
        css.append(keyframes(f"w{b}", [(0, "opacity:.15"), (b * 8, "opacity:.15"), (b * 8 + 6, "opacity:1"), (b * 8 + 22, "opacity:.3"), (100, "opacity:.15")]) + f".w{b}{{animation:w{b} 6s infinite}}")
    for i in range(W // 11):
        for j in range(2):
            if rnd.random() < .45:
                continue
            b = min(9, int(i / (W // 11) * 9 + rnd.random()))
            col = c["accent"] if rnd.random() < .4 else c["warm"]
            body.append(f'<rect class="w{b}" x="{i * 11}" y="{2 + j * 11}" width="8" height="8" fill="{col}"/>')
    return svg(W, H, "", "".join(css), "".join(body), families=())


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    for name, fn in [("header", header), ("dish", dish), ("triton", triton), ("tile-prga", prga), ("tile-spot-tap", spot_tap),
                     ("tile-emergent-attention", emergent), ("tile-tokenizer-tax", tokenizer), ("strip", strip)]:
        out = ASSETS / f"{name}.svg"
        out.write_text(fn())
        print(f"{out.name:24} {out.stat().st_size // 1024} KB")
