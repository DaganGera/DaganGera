"""Draw the GitHub stats card from live API data.

Runs daily in .github/workflows/profile.yml and writes dist/stats.svg, which is
pushed to the `output` branch. Uses only the standard library, so the workflow
needs no pip install.

    GITHUB_TOKEN=... python scripts/stats.py [user] [out_path]
"""
import json
import os
import sys
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from brand import WORLDS, ground, keyframes, svg, text  # noqa: E402

USER = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("GITHUB_REPOSITORY_OWNER", "DaganGera")
OUT = Path(sys.argv[2] if len(sys.argv) > 2 else "dist/stats.svg")

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection { contributionCalendar { totalContributions } }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      totalCount
      nodes { stargazerCount primaryLanguage { name } }
    }
  }
}"""


def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-stats"},
    )
    with urllib.request.urlopen(req) as r:
        data = json.load(r)
    if "errors" in data:
        raise SystemExit(data["errors"])
    return data["data"]["user"]


def draw(u):
    c = WORLDS["skin"]
    repos = u["repositories"]
    # Count each repository once, by its main language. Byte counts let one
    # bundled JavaScript site outweigh a dozen Python research repositories.
    langs = Counter(n["primaryLanguage"]["name"] for n in repos["nodes"] if n["primaryLanguage"])
    total = sum(langs.values()) or 1
    top = langs.most_common(5)
    other = total - sum(v for _, v in top)
    parts = [(k, v / total) for k, v in top] + ([("Other", other / total)] if other > 0 else [])

    numbers = [
        (repos["totalCount"], "public repositories"),
        (sum(n["stargazerCount"] for n in repos["nodes"]), "stars earned"),
        (u["contributionsCollection"]["contributionCalendar"]["totalContributions"], "contributions in the last year"),
    ]
    W, h = 1440, 330
    cycle = 9.0
    css, body = [], [ground(W, h, c)]
    for k, (n, label) in enumerate(numbers):
        x = 60 + k * 470
        t0 = 2 + k * 5
        css.append(keyframes(f"n{k}", [(0, "opacity:0;transform:translateY(18px)"), (t0, "opacity:0;transform:translateY(18px)"),
                                        (t0 + 8, "opacity:1;transform:translateY(0)"), (92, "opacity:1;transform:translateY(0)"),
                                        (98, "opacity:0;transform:translateY(0)"), (100, "opacity:0;transform:translateY(18px)")]))
        css.append(f".n{k}{{animation:n{k} {cycle}s infinite cubic-bezier(.2,.8,.2,1)}}")
        body.append(f'<g class="n{k}">' + text(x, 120, f"{n:,}", "ad", 64, c["accent"])
                    + text(x, 156, label, "br", 24, c["ink"]) + "</g>")
    # language bar
    shades = [c["accent"], "#E07AB8", "#B9468E", "#F5DFEC", "#8F6A86", "#6E2A57"]
    bx, by, bw, bh = 60, 214, W - 120, 22
    body.append(text(bx, by - 16, "Main language of each public repository", "al", 19, c["ink"], extra='opacity=".7"'))
    x = bx
    for k, (name, f) in enumerate(parts):
        w = bw * f
        t0 = 22 + k * 5
        css.append(keyframes(f"s{k}", [(0, "transform:scaleX(0)"), (t0, "transform:scaleX(0)"), (t0 + 10, "transform:scaleX(1)"),
                                        (92, "transform:scaleX(1)"), (98, "transform:scaleX(0)"), (100, "transform:scaleX(0)")]))
        css.append(f".s{k}{{transform-box:fill-box;transform-origin:left;animation:s{k} {cycle}s infinite cubic-bezier(.2,.8,.2,1)}}")
        body.append(f'<rect class="s{k}" x="{x:.1f}" y="{by}" width="{max(w - 3, 1):.1f}" height="{bh}" fill="{shades[k]}"/>')
        x += w
    lx = bx
    for k, (name, f) in enumerate(parts):
        body.append(f'<rect x="{lx}" y="{by + 46}" width="14" height="14" fill="{shades[k]}"/>')
        label = f"{name} {round(f * total)}"
        body.append(text(lx + 22, by + 59, label, "al", 19, c["ink"]))
        lx += 34 + len(label) * 10.5
    stamp = datetime.now(timezone.utc).strftime("%-d %b %Y")
    body.append(text(W - 60, by + 59, f"Updated {stamp}", "br", 19, c["ink"], "end", 'opacity=".6"'))
    label = ", ".join(f"{n} {l}" for n, l in numbers)
    return svg(W, h, f"GitHub stats for {USER}: {label}", "".join(css), "".join(body))


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(draw(fetch()))
    print("wrote", OUT)
