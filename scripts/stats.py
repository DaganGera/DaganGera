"""Press the last year of contributions into a record, and refresh the sentence under it.

Writes assets/record.svg and assets/record-m.svg (the phone version), and the
text of README.md between the stats markers. Runs daily in
.github/workflows/profile.yml. Standard library only.

Each day is a mark round the record, longer when more was done; time runs
clockwise and the needle rests on today. Commits to this repository are left
out, because most of them are this script keeping itself up to date.

    GITHUB_TOKEN=... python scripts/stats.py [user]
"""
import base64
import json
import math
import os
import re
import sys
import urllib.request
from collections import Counter
from datetime import date, datetime
from pathlib import Path

USER = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("GITHUB_REPOSITORY_OWNER", "DaganGera")
ROOT = Path(__file__).parent.parent
START, END = "<!-- stats:start -->", "<!-- stats:end -->"

QUERY = """
query($login: String!) {
  user(login: $login) {
    createdAt
    contributionsCollection { contributionCalendar { weeks { contributionDays { date contributionCount } } } }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      totalCount
      nodes { name url stargazerCount createdAt defaultBranchRef { target { ... on Commit { authoredDate } } } }
    }
  }
}"""

OWN = """
query($login: String!, $after: String) {
  user(login: $login) {
    contributionsCollection {
      commitContributionsByRepository(maxRepositories: 100) {
        repository { nameWithOwner }
        contributions(first: 100, after: $after) { nodes { occurredAt commitCount } pageInfo { hasNextPage endCursor } }
      }
    }
  }
}"""

GROUND, PLUM, CREAM, GLOW = "#EE7556", "#2A1023", "#FBEFDF", "#FFB59E"
VINYL, GROOVE = "#1F1922", "#342A39"


def ask(query, **variables):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": {"login": USER, **variables}}).encode(),
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-stats"},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        data = json.load(r)
    if "errors" in data:
        raise SystemExit(data["errors"])
    return data["data"]["user"]


def own_commits():
    """Commits to this repository, by day."""
    days, after = Counter(), None
    while True:
        repos = ask(OWN, after=after)["contributionsCollection"]["commitContributionsByRepository"]
        mine = next((r for r in repos if r["repository"]["nameWithOwner"].lower() == f"{USER}/{USER}".lower()), None)
        if not mine:
            return days
        page = mine["contributions"]
        for n in page["nodes"]:
            days[n["occurredAt"][:10]] += n["commitCount"]
        if not page["pageInfo"]["hasNextPage"]:
            return days
        after = page["pageInfo"]["endCursor"]


def last_year(user):
    own = own_commits()
    days = [d for w in user["contributionsCollection"]["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    return [(date.fromisoformat(d["date"]), max(0, d["contributionCount"] - own[d["date"]])) for d in days][-365:]


def font_css():
    face = "@font-face{{font-family:{};src:url(data:font/woff2;base64,{}) format('woff2')}}"
    read = lambda f: base64.b64encode((ROOT / "scripts/fonts" / f).read_bytes()).decode()
    return face.format("D", read("display.woff2")) + face.format("T", read("text.woff2"))


def record(days, phone=False):
    W, H = (640, 860) if phone else (846, 420)
    cx, cy, R = (300, 316, 236) if phone else (222, 214, 166)
    k = R / 166
    now = -38  # degrees: where the needle rests
    total = sum(n for _, n in days)
    top_day, top = max(days, key=lambda d: d[1])
    at = lambda deg, r: (cx + r * math.cos(math.radians(deg)), cy + r * math.sin(math.radians(deg)))
    step = 360 / len(days)
    out = [f'<rect width="{W}" height="{H}" fill="{GROUND}"/>',
           f'<circle cx="{cx + 5 * k}" cy="{cy + 8 * k}" r="{R + 2}" fill="{PLUM}" opacity=".22"/>',
           f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{VINYL}"/>']
    r = R - 5 * k
    while r > 50 * k:
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="none" stroke="{GROOVE}" stroke-width=".8"/>')
        r -= 5.4 * k
    # light lying across the grooves
    for a in (-62, 118):
        (x1, y1), (x2, y2) = at(a - 15, R - 2), at(a + 15, R - 2)
        out.append(f'<path d="M{cx},{cy}L{x1:.1f},{y1:.1f}A{R - 2},{R - 2} 0 0 1 {x2:.1f},{y2:.1f}Z" fill="#fff" opacity=".05"/>')
    mid, reach = 106 * k, 48 * k
    seen = set()
    for i, (d, n) in enumerate(days):
        a = now - (len(days) - 1 - i) * step
        if n:
            h = 3 * k + (reach - 3 * k) * math.sqrt(n / max(top, 1))
            (x1, y1), (x2, y2) = at(a, mid - h), at(a, mid + h)
            today = ' class="now"' if i == len(days) - 1 else ""
            out.append(f'<path{today} d="M{x1:.1f},{y1:.1f}L{x2:.1f},{y2:.1f}" stroke="{CREAM}" stroke-width="{2.1 * k:.1f}" stroke-linecap="round"/>')
        else:
            x, y = at(a, mid)
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{.75 * k:.2f}" fill="{GLOW}" opacity=".6"/>')
        if d.day == 1 and d.month not in seen:
            seen.add(d.month)
            if abs(a - now) < 9 or abs(a - now + 360) < 9:
                continue  # the arm is there
            x, y = at(a, R + 15 * k)
            out.append(f'<text x="{x:.1f}" y="{y + 4.5 * k:.1f}" class="t" font-size="{12.5 * k:.1f}" text-anchor="middle">{d:%b}</text>')
    # the label turns; the year stays put so that it can be read
    out.append(f'<g class="spin" style="transform-origin:{cx}px {cy}px"><circle cx="{cx}" cy="{cy}" r="{44 * k:.1f}" fill="{CREAM}"/>'
               f'<path d="M{cx - 44 * k:.1f},{cy}A{44 * k:.1f},{44 * k:.1f} 0 0 0 {cx + 44 * k:.1f},{cy}Z" fill="{GLOW}"/>'
               f'<text x="{cx}" y="{cy - 14 * k:.1f}" class="d" font-size="{15 * k:.1f}" text-anchor="middle">Marcben</text>'
               f'<circle cx="{cx}" cy="{cy}" r="{4 * k:.1f}" fill="{PLUM}"/></g>')
    # the arm, resting on today
    px, py = cx + R + (32 if phone else 48) * k, cy - R + (2 if phone else 6) * k
    nx, ny = at(now, mid + reach * .72)
    bx, by = at(now, R + 24 * k)
    out.append(f'<g stroke-linecap="round" fill="none"><path d="M{px:.1f},{py:.1f}L{bx:.1f},{by:.1f}L{nx:.1f},{ny:.1f}" stroke="{PLUM}" stroke-opacity=".25" stroke-width="{7 * k:.1f}" transform="translate(3 5)"/>'
               f'<path d="M{px:.1f},{py:.1f}L{bx:.1f},{by:.1f}L{nx:.1f},{ny:.1f}" stroke="{CREAM}" stroke-width="{6 * k:.1f}" stroke-linejoin="round"/></g>'
               f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{15 * k:.1f}" fill="{CREAM}"/><circle cx="{px:.1f}" cy="{py:.1f}" r="{7 * k:.1f}" fill="{PLUM}"/>'
               f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="{5.5 * k:.1f}" fill="{PLUM}"/>')
    say = lambda x, y, s, size, cls="t": out.append(f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}">{s}</text>')
    when = f"{top_day.day} {top_day:%B}"
    if phone:
        say(36, 706, f"{total:,}", 130, "d")
        for i, s in enumerate(["contributions in the last year.", f"Busiest day: {when}, with {top}."]):
            say(38, 762 + i * 46, s, 33)
    else:
        say(500, 226, f"{total:,}", 128, "d")
        for i, s in enumerate(["contributions in the last year.", f"Busiest day: {when}, with {top}.", "The needle is on today."]):
            say(503, 268 + i * 27, s, 18.5)
    label = f"The last year on GitHub drawn as a record: {total:,} contributions, the most on {when} with {top}"
    css = (font_css() + f".d{{font-family:D,Impact,sans-serif;fill:{PLUM}}}.t{{font-family:T,Arial,sans-serif;fill:{PLUM}}}"
           ".spin{animation:s 9s linear infinite}@keyframes s{to{transform:rotate(360deg)}}"
           ".now{animation:n 1.8s ease-in-out infinite}@keyframes n{50%{opacity:.35}}"
           "@media (prefers-reduced-motion:reduce){.spin,.now{animation:none}}")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{label}">'
            f"<title>{label}</title><style>{css}</style>{''.join(out)}</svg>\n")


def sentence(user):
    repos = [r for r in user["repositories"]["nodes"] if r["name"] != USER]
    stars = sum(r["stargazerCount"] for r in repos)
    joined = datetime.fromisoformat(user["createdAt"].replace("Z", "+00:00")).strftime("%B %Y")

    # The newest commit, not pushedAt: a force-push moves pushedAt without any new work.
    def last(r):
        return ((r.get("defaultBranchRef") or {}).get("target") or {}).get("authoredDate") or r["createdAt"]

    a, b, c = (f"[{r['name']}]({r['url']})" for r in sorted(repos, key=last, reverse=True)[:3])
    return "\n".join([
        START,
        f"I joined GitHub in {joined} and have made {len(repos)} public repositories since, with {stars} stars between them. "
        f"The latest work is in {a}, {b} and {c}.",
        "",
        "<sub>Redrawn every morning. Commits to this page are not counted.</sub>",
        END,
    ])


if __name__ == "__main__":
    user = ask(QUERY)
    days = last_year(user)
    (ROOT / "assets/record.svg").write_text(record(days))
    (ROOT / "assets/record-m.svg").write_text(record(days, phone=True))
    readme = ROOT / "README.md"
    text = readme.read_text()
    if START not in text or END not in text:
        raise SystemExit("README.md has lost its stats markers")
    block = sentence(user)
    readme.write_text(re.sub(re.escape(START) + ".*?" + re.escape(END), lambda _: block, text, flags=re.S))
    print("record pressed:", sum(n for _, n in days), "contributions")
