"""Rewrite the live section of README.md (between the stats markers) from the GitHub API.

Runs daily in .github/workflows/profile.yml. Standard library only.

    GITHUB_TOKEN=... python scripts/stats.py [user] [readme_path]
"""
import json
import os
import re
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

USER = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("GITHUB_REPOSITORY_OWNER", "DaganGera")
README = Path(sys.argv[2] if len(sys.argv) > 2 else "README.md")
START, END = "<!-- stats:start -->", "<!-- stats:end -->"

QUERY = """
query($login: String!) {
  user(login: $login) {
    createdAt
    contributionsCollection { contributionCalendar { totalContributions } }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      totalCount
      nodes { name url description stargazerCount pushedAt createdAt }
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


def day(iso):
    return datetime.fromisoformat(iso.replace("Z", "+00:00")).strftime("%-d %b %Y")


def render(u):
    repos = [r for r in u["repositories"]["nodes"] if r["name"] != USER]
    stars = sum(r["stargazerCount"] for r in repos)
    contrib = u["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    joined = datetime.fromisoformat(u["createdAt"].replace("Z", "+00:00")).strftime("%B %Y")
    recent = sorted(repos, key=lambda r: r["pushedAt"], reverse=True)[:5]
    shown = {r["name"] for r in recent}
    started = sorted((r for r in repos if r["name"] not in shown), key=lambda r: r["createdAt"], reverse=True)[:5]

    def item(r, note):
        return f'<li><a href="{r["url"]}"><b>{r["name"]}</b></a> <sub>{note}</sub></li>'

    lines = [
        START,
        f"I joined GitHub in {joined}. Since then I have made {u['repositories']['totalCount']} public repositories "
        f"with {stars} stars between them, and {contrib} contributions in the last year.",
        "",
        "<table><tr>",
        '<td valign="top" width="50%"><sub>RECENTLY PUSHED</sub><ul>',
        *[item(r, day(r["pushedAt"])) for r in recent],
        "</ul></td>",
        '<td valign="top" width="50%"><sub>RECENTLY STARTED</sub><ul>',
        *[item(r, "started " + day(r["createdAt"])) for r in started],
        "</ul></td>",
        "</tr></table>",
        "<sub>Updated daily by a workflow in this repository.</sub>",
        END,
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    text = README.read_text()
    block = render(fetch())
    new = re.sub(re.escape(START) + ".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    if new == text:
        print("no change")
    else:
        README.write_text(new)
        print("updated", README)
