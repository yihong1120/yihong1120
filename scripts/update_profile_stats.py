"""Refresh the profile's public repository statistics using GitHub CLI."""

import json
import re
import subprocess
from collections import Counter
from html import escape
from pathlib import Path

OWNER = "yihong1120"
OUTPUT = Path(__file__).resolve().parents[1] / "assets" / "profile-stats.svg"


def public_repositories():
    lines = subprocess.check_output(
        [
            "gh", "api", "--paginate", "--jq", ".[] | @json",
            f"users/{OWNER}/repos?type=owner&sort=full_name&per_page=100",
        ],
        text=True,
    )
    # Key by ID so a repository moving between pages is only counted once.
    repos = {
        repo["id"]: repo
        for repo in map(json.loads, lines.splitlines())
        if not repo["fork"] and not repo["private"] and repo["owner"]["login"].lower() == OWNER
    }
    return list(repos.values())


def render(repos, stars, forks):
    metrics = [
        ("Public repos", repos, "#236c64",
         '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0 0 4h13M4 5v16M8 7h6"/>'),
        ("Stars", stars, "#c95639",
         '<path d="m12 2 3.1 6.4 7 .9-5.1 5 1.2 7-6.2-3.3-6.2 3.3 1.2-7-5.1-5 7-.9Z"/>'),
        ("Forks", forks, "#236c64",
         '<circle cx="6" cy="4" r="2.5"/><circle cx="18" cy="4" r="2.5"/>'
         '<circle cx="12" cy="20" r="2.5"/><path d="M6 7v1q0 4 6 4t6-4V7m-6 5v5"/>'),
    ]
    columns = []
    for index, (label, value, color, icon) in enumerate(metrics):
        columns.append(f'''  <svg x="{index * 100 / 3:.4f}%" width="33.3333%" height="96">
    <svg x="8%" y="17" width="16" height="16" viewBox="0 0 26 26" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{icon}</svg>
    <text x="8%" dx="21" y="30" class="label">{label}</text>
    <text x="8%" y="76" class="value">{value:,}</text>
  </svg>''')
    cells = "\n".join(columns)
    # A percentage width with no root viewBox keeps type in CSS pixels as the README narrows.
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="96" role="img" aria-labelledby="title description">
  <title id="title">Public repository statistics for {OWNER}</title>
  <desc id="description">{repos:,} owned public repositories excluding forks, with {stars:,} stars and {forks:,} forks in total.</desc>
  <style>
    text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif }}
    .label {{ font-size: 14px; fill: #435752 }}
    .value {{ font-size: 38px; font-weight: 650; letter-spacing: -1px; fill: #192d2e }}
    @media (max-width: 550px) {{
      .label {{ font-size: 12px }}
      .value {{ font-size: 29px }}
    }}
    @media (max-width: 340px) {{
      .value {{ font-size: 26px }}
      .label {{ transform: translateX(-3px) }}
    }}
    @media (prefers-color-scheme: dark) {{
      .paper {{ fill: #293633 }}
      .rule {{ stroke: #4e6059 }}
      .value {{ fill: #f7f1df }}
      .label {{ fill: #c8d5cb }}
      svg[stroke] {{ stroke: #a1dac3 }}
      svg[stroke="#c95639"] {{ stroke: #f98e6a }}
    }}
  </style>
  <rect class="paper" width="100%" height="96" rx="8" fill="#f7f1df"/>
  <g class="rule" stroke="#c8c6b5">
    <line x1="33.3333%" x2="33.3333%" y1="16" y2="80"/>
    <line x1="66.6667%" x2="66.6667%" y1="16" y2="80"/>
  </g>
{cells}
</svg>
'''


def update_image_descriptions(repos, stars, forks, languages):
    editions = [
        ("README.md", f"{repos} public repositories · {stars} stars · {forks} forks",
         "Repositories by primary language", "Unclassified"),
        ("README-zh-tw.md", f"{repos} 個公開儲存庫 · {stars} 顆星 · {forks} 次 fork",
         "各主要語言的儲存庫數量", "未分類"),
        ("README-fr.md", f"{repos} dépôts publics · {stars} étoiles · {forks} forks",
         "Dépôts par langage principal", "Sans langage identifié"),
    ]
    for filename, totals, label, unclassified in editions:
        path = OUTPUT.parents[1] / filename
        content = path.read_text(encoding="utf-8")
        legend = ", ".join(f"{name or unclassified} ({count})" for name, count in languages)
        for image, alt in [("profile-stats", totals), ("language-mix", f"{label} · {legend}")]:
            pattern = rf'(<img src="\./assets/{image}\.svg" width="960" alt=")[^"]*(")'
            content, matches = re.subn(pattern, lambda m: m[1] + escape(alt, quote=True) + m[2], content)
            if matches != 1:
                raise ValueError(f"Expected one {image} in {filename}")
        path.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    from language_mix import write_language_mix

    repositories = public_repositories()
    stars = sum(repo["stargazers_count"] for repo in repositories)
    forks = sum(repo["forks_count"] for repo in repositories)
    languages = Counter(repo["language"] for repo in repositories)
    ordered = sorted(languages.items(), key=lambda item: (item[0] is None, -item[1], item[0]))
    OUTPUT.write_text(render(len(repositories), stars, forks), encoding="utf-8")
    write_language_mix(ordered)
    update_image_descriptions(len(repositories), stars, forks, ordered)
