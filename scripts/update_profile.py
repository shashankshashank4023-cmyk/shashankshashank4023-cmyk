#!/usr/bin/env python3
"""Generate adaptive GitHub-Primer telemetry SVGs and recent commit log.

Zero external dependencies (Python 3 stdlib only). Run locally with --snapshot
or automatically in GitHub Actions with GITHUB_TOKEN.
"""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.request

OWNER = "shashankshashank4023-cmyk"
PROFILE_REPO = OWNER
ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"
README_PATH = ROOT / "README.md"

LANG_COLORS = {
    "JavaScript": "#f1e05a",
    "Java": "#b07219",
    "Python": "#3572A5",
    "TypeScript": "#3178c6",
    "PLpgSQL": "#336791",
    "HTML": "#e34c26",
    "CSS": "#563d7c",
    "Dockerfile": "#384d54",
}

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "panel": "#161b22",
        "border": "#30363d",
        "divider": "#21262d",
        "text": "#e6edf3",
        "muted": "#8b949e",
        "subtle": "#6e7681",
        "green": "#3fb950",
        "red": "#f85149",
        "gray": "#6e7681",
        "track": "#21262d",
        "accent": "#2f81f7",
    },
    "light": {
        "bg": "#ffffff",
        "panel": "#f6f8fa",
        "border": "#d0d7de",
        "divider": "#d8dee4",
        "text": "#1f2328",
        "muted": "#57606a",
        "subtle": "#6e7781",
        "green": "#1a7f37",
        "red": "#cf222e",
        "gray": "#8c959f",
        "track": "#eaeef2",
        "accent": "#0969da",
    },
}

# Verified baseline snapshot used only when --snapshot is passed offline.
SNAPSHOT = {
    "generated_at": "2026-12-30",
    "live_deployments": 5,
    "repos": [
        {"name": "vexor-ai", "language": "Java", "stars": 6, "pushed_at": "2026-12-04", "ci": "success", "languages": {"Java": 194950, "TypeScript": 85473, "PLpgSQL": 7104, "Dockerfile": 954, "HTML": 425, "JavaScript": 265, "CSS": 59}},
        {"name": "technova-ai", "language": "Java", "stars": 5, "pushed_at": "2026-12-05", "ci": "success", "languages": {"Java": 136162, "JavaScript": 63196, "HTML": 9587, "Dockerfile": 580}},
        {"name": "a3-overhead-book-scanner-software", "language": "Python", "stars": 5, "pushed_at": "2026-12-10", "ci": "none", "languages": {"Python": 163147}},
        {"name": "sp-tech-mart", "language": "Java", "stars": 6, "pushed_at": "2026-12-05", "ci": "success", "languages": {"Java": 60249, "JavaScript": 57087, "HTML": 572, "Dockerfile": 335}},
        {"name": "infinity-universe", "language": "JavaScript", "stars": 6, "pushed_at": "2026-12-04", "ci": "success", "languages": {"JavaScript": 520896, "CSS": 1938, "HTML": 1171}},
        {"name": "mudra-clothing", "language": "JavaScript", "stars": 6, "pushed_at": "2026-12-04", "ci": "success", "languages": {"JavaScript": 285092, "CSS": 6302, "HTML": 1336}},
    ],
    "commits": [
        {"date": "2026-12-10", "repo": "a3-overhead-book-scanner-software", "sha": "83f8a97", "url": "https://github.com/shashankshashank4023-cmyk/a3-overhead-book-scanner-software/commit/83f8a979ec1910f7ea87ba77d0051a2c51890d9c", "msg": "docs: add step-by-step pipeline walkthrough to README"},
        {"date": "2026-12-05", "repo": "sp-tech-mart", "sha": "8991dbe", "url": "https://github.com/shashankshashank4023-cmyk/sp-tech-mart/commit/8991dbeb658fb6513207e6ac696d9c2d071d3674", "msg": "chore: add GitHub Actions CI, MIT license, and developer showcase README"},
        {"date": "2026-12-05", "repo": "technova-ai", "sha": "b2b2452", "url": "https://github.com/shashankshashank4023-cmyk/technova-ai/commit/b2b24524c6107d45c444e09e9b0ae19f6403e02c", "msg": "feat: add graceful Live Data Demo Mode fallback when ANTHROPIC_API_KEY is unset"},
        {"date": "2026-12-04", "repo": "infinity-universe", "sha": "d29bb52", "url": "https://github.com/shashankshashank4023-cmyk/infinity-universe/commit/d29bb52642c98204912892015d7546ac402dfa23", "msg": "docs(oss): add CI workflow, MIT license, and architecture showcase README"},
        {"date": "2026-12-04", "repo": "mudra-clothing", "sha": "b91707b", "url": "https://github.com/shashankshashank4023-cmyk/mudra-clothing/commit/b91707bb87200085134d24fe2b37944f7d7ddb18", "msg": "chore: add GitHub Actions CI and developer showcase README"},
        {"date": "2026-12-04", "repo": "vexor-ai", "sha": "0b3fe0a", "url": "https://github.com/shashankshashank4023-cmyk/vexor-ai/commit/0b3fe0a9e708ecb2021d259f4b613a81912179c5", "msg": "style(ui): unify entire inside workbench and diff viewer in pure black and white monochrome"},
    ],
}

# Flagship repos pinned to the top and secondary repos placed last in the dashboard matrix.
PINNED_ORDER = ["vexor-ai", "technova-ai"]
LAST_ORDER = ["a3-overhead-book-scanner-software"]


def sort_repos_for_dashboard(repos: list[dict]) -> list[dict]:
    def key(r: dict) -> tuple[int, int, str]:
        name = r["name"]
        if name in PINNED_ORDER:
            rank = PINNED_ORDER.index(name)
        elif name in LAST_ORDER:
            rank = len(PINNED_ORDER) + 1 + LAST_ORDER.index(name)
        else:
            rank = len(PINNED_ORDER)
        return (rank, -int(r["pushed_at"].replace("-", "") or "0"), name)
    return sorted(repos, key=key)


# Known live production deployments across project repositories.
LIVE_DEPLOYED_REPOS = {
    "vexor-ai",
    "technova-ai",
    "sp-tech-mart",
    "infinity-universe",
    "mudra-clothing",
}


def api_get(path: str) -> object:
    url = f"https://api.github.com/{path.lstrip('/')}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{OWNER}-profile-updater",
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_live_data() -> dict:
    raw_repos = api_get(f"users/{OWNER}/repos?type=owner&per_page=100&sort=pushed")
    repos = []
    commits = []

    for r in raw_repos:
        if r.get("private") or r.get("fork") or r["name"] == PROFILE_REPO:
            continue
        name = r["name"]
        try:
            langs = api_get(f"repos/{OWNER}/{name}/languages")
        except urllib.error.HTTPError:
            langs = {}

        ci = "none"
        try:
            runs = api_get(f"repos/{OWNER}/{name}/actions/runs?per_page=1")
            workflow_runs = runs.get("workflow_runs") or []
            if workflow_runs:
                ci = workflow_runs[0].get("conclusion") or workflow_runs[0].get("status") or "none"
        except urllib.error.HTTPError:
            ci = "none"

        repos.append({
            "name": name,
            "language": r.get("language") or "Other",
            "stars": int(r.get("stargazers_count", 0)),
            "pushed_at": (r.get("pushed_at") or "")[:10],
            "ci": ci,
            "languages": langs,
        })

        try:
            repo_commits = api_get(f"repos/{OWNER}/{name}/commits?per_page=2")
            for c in repo_commits:
                msg = (c["commit"]["message"].splitlines() or [""])[0].strip()
                if len(msg) > 88:
                    msg = msg[:85].rstrip() + "..."
                commits.append({
                    "date": (c["commit"]["committer"]["date"] or "")[:10],
                    "repo": name,
                    "sha": c["sha"][:7],
                    "url": c["html_url"],
                    "msg": msg,
                })
        except urllib.error.HTTPError:
            pass

    repos.sort(key=lambda x: (-x["stars"], x["pushed_at"]), reverse=False)
    commits.sort(key=lambda x: x["date"], reverse=True)
    # Deduplicate to keep broad repo coverage (up to 6 latest commits, 1 per repo first)
    seen = set()
    picked = []
    for c in commits:
        if c["repo"] not in seen:
            picked.append(c)
            seen.add(c["repo"])
    for c in commits:
        if len(picked) >= 6:
            break
        if c not in picked:
            picked.append(c)
    picked.sort(key=lambda x: x["date"], reverse=True)

    return {
        "generated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"),
        "live_deployments": sum(1 for r in repos if r["name"] in LIVE_DEPLOYED_REPOS),
        "repos": sort_repos_for_dashboard(repos),
        "commits": picked[:6],
    }


def render_telemetry_svg(data: dict, theme_name: str) -> str:
    t = THEMES[theme_name]
    repos = data["repos"]
    total_repos = len(repos)
    total_stars = sum(r["stars"] for r in repos)
    ci_configured = [r for r in repos if r["ci"] != "none"]
    ci_passing = sum(1 for r in ci_configured if r["ci"] == "success")
    live_count = data["live_deployments"]

    # Aggregate language bytes across all project repos
    lang_totals: dict[str, int] = {}
    for r in repos:
        for lang, b in r["languages"].items():
            lang_totals[lang] = lang_totals.get(lang, 0) + int(b)
    total_bytes = sum(lang_totals.values()) or 1
    ranked_langs = sorted(lang_totals.items(), key=lambda x: x[1], reverse=True)

    # Display top 5 languages explicitly + group remainder into "Other" if tiny
    top_langs = ranked_langs[:5]
    other_bytes = sum(b for _, b in ranked_langs[5:])
    if other_bytes > 0:
        top_langs.append(("Other", other_bytes))

    row_count = min(len(repos), 6)
    height = 236 + row_count * 30 + 38
    bar_x, bar_y, bar_w, bar_h = 36, 152, 888, 10

    # Build stacked bar segments with clipPath for crisp rounded ends
    segments = []
    cx = float(bar_x)
    for lang, b in top_langs:
        seg_w = (b / total_bytes) * bar_w
        color = LANG_COLORS.get(lang, t["subtle"])
        segments.append(f'<rect x="{cx:.2f}" y="{bar_y}" width="{max(seg_w, 1.5):.2f}" height="{bar_h}" fill="{color}"/>')
        cx += seg_w

    # Build compact language legend
    legend_items = []
    lx = 36
    for lang, b in top_langs:
        pct = (b / total_bytes) * 100
        color = LANG_COLORS.get(lang, t["subtle"])
        label = f"{lang} {pct:.1f}%"
        legend_items.append(
            f'<circle cx="{lx + 4}" cy="182" r="4" fill="{color}"/>'
            f'<text x="{lx + 14}" y="186" fill="{t["muted"]}">{html.escape(label)}</text>'
        )
        lx += max(len(label) * 7.6 + 30, 108)

    # Build repository health matrix rows
    rows_svg = []
    ry = 246
    for i, r in enumerate(repos[:6]):
        if i > 0:
            rows_svg.append(f'<line x1="36" y1="{ry - 18}" x2="924" y2="{ry - 18}" stroke="{t["divider"]}" stroke-width="1"/>')
        name = html.escape(r["name"])
        lang = r["language"]
        lcolor = LANG_COLORS.get(lang, t["subtle"])
        stars = r["stars"]
        pushed = html.escape(r["pushed_at"])
        if r["ci"] == "success":
            ci_color, ci_text = t["green"], "passing"
        elif r["ci"] == "failure":
            ci_color, ci_text = t["red"], "failing"
        else:
            ci_color, ci_text = t["gray"], "not configured"

        rows_svg.append(
            f'<text x="36" y="{ry}" fill="{t["text"]}" font-weight="500">{name}</text>'
            f'<circle cx="430" cy="{ry - 4}" r="3.8" fill="{lcolor}"/>'
            f'<text x="441" y="{ry}" fill="{t["muted"]}">{html.escape(lang)}</text>'
            f'<circle cx="600" cy="{ry - 4}" r="3.8" fill="{ci_color}"/>'
            f'<text x="611" y="{ry}" fill="{t["muted"]}">{ci_text}</text>'
            f'<text x="795" y="{ry}" fill="{t["muted"]}" text-anchor="end">★ {stars}</text>'
            f'<text x="924" y="{ry}" fill="{t["subtle"]}" text-anchor="end">{pushed}</text>'
        )
        ry += 30

    kpi_cards = [
        ("PUBLIC SYSTEMS", str(total_repos), "shipped repos"),
        ("TOTAL STARS", str(total_stars), "across portfolio"),
        ("CI WORKFLOWS", f"{ci_passing}/{len(ci_configured)}", "actions passing"),
        ("LIVE DEPLOYMENTS", str(live_count), "in production"),
    ]
    kpi_svg = []
    card_w = 213
    gap = 12
    for idx, (label, val, sub) in enumerate(kpi_cards):
        kx = 36 + idx * (card_w + gap)
        kpi_svg.append(
            f'<rect x="{kx}" y="52" width="{card_w}" height="68" rx="6" fill="{t["panel"]}" stroke="{t["divider"]}" stroke-width="1"/>'
            f'<text x="{kx + 16}" y="73" fill="{t["subtle"]}" font-size="10.5" letter-spacing="0.8">{label}</text>'
            f'<text x="{kx + 16}" y="102" fill="{t["text"]}" font-size="23" font-weight="600" font-family="-apple-system,BlinkMacSystemFont,\'Segoe UI\',Helvetica,Arial,sans-serif">{val}</text>'
            f'<text x="{kx + card_w - 14}" y="102" fill="{t["muted"]}" font-size="10.5" text-anchor="end">{sub}</text>'
        )

    total_mb = total_bytes / (1024 * 1024)
    ci_summary = f"{total_mb:.2f} MB source across {total_repos} repos"
    footer_y = height - 16

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{height}" viewBox="0 0 960 {height}" role="img" aria-label="Live GitHub engineering telemetry for {OWNER}">
  <defs>
    <clipPath id="bar-clip-{theme_name}">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="5"/>
    </clipPath>
  </defs>

  <rect x="0.75" y="0.75" width="958.5" height="{height - 1.5}" rx="8" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.5"/>

  <g font-family="ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace">
    <!-- Header -->
    <text x="36" y="34" fill="{t["subtle"]}" font-size="11.5" letter-spacing="0.9">TELEMETRY  ·  LIVE REPOSITORY SNAPSHOT</text>
    <text x="924" y="34" fill="{t["muted"]}" font-size="11.5" text-anchor="end">{html.escape(ci_summary)}</text>

    <!-- KPI strip -->
    {"".join(kpi_svg)}

    <!-- Language composition -->
    <text x="36" y="142" fill="{t["subtle"]}" font-size="10.5" letter-spacing="0.8">LANGUAGE COMPOSITION (EXACT BYTES)</text>
    <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="5" fill="{t["track"]}"/>
    <g clip-path="url(#bar-clip-{theme_name})">
      {"".join(segments)}
    </g>
    <g font-size="11.5">
      {"".join(legend_items)}
    </g>

    <!-- Repo matrix header -->
    <g font-size="10.5" fill="{t["subtle"]}" letter-spacing="0.8">
      <text x="36" y="216">REPOSITORY</text>
      <text x="430" y="216">PRIMARY</text>
      <text x="600" y="216">CI STATUS</text>
      <text x="795" y="216" text-anchor="end">STARS</text>
      <text x="924" y="216" text-anchor="end">LAST PUSH</text>
    </g>
    <line x1="36" y1="224" x2="924" y2="224" stroke="{t["border"]}" stroke-width="1"/>

    <!-- Repo rows -->
    <g font-size="12">
      {"".join(rows_svg)}
    </g>

    <!-- Footer -->
    <line x1="36" y1="{footer_y - 20}" x2="924" y2="{footer_y - 20}" stroke="{t["divider"]}" stroke-width="1"/>
    <text x="36" y="{footer_y}" fill="{t["subtle"]}" font-size="10.5">auto-generated by scripts/update_profile.py · github actions · zero third-party card proxies</text>
    <text x="924" y="{footer_y}" fill="{t["subtle"]}" font-size="10.5" text-anchor="end">updated {html.escape(data["generated_at"])} utc</text>
  </g>
</svg>
'''


def update_readme_activity(data: dict) -> None:
    if not README_PATH.exists():
        return
    content = README_PATH.read_text(encoding="utf-8")
    start_marker = "<!-- ACTIVITY:START -->"
    end_marker = "<!-- ACTIVITY:END -->"
    if start_marker not in content or end_marker not in content:
        return

    lines = [
        "| Date | Repository | Commit | Summary |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for c in data["commits"][:6]:
        msg = c["msg"].replace("|", "\\|")
        repo_url = f"https://github.com/{OWNER}/{c['repo']}"
        lines.append(
            f"| `{c['date']}` | [`{c['repo']}`]({repo_url}) | [`{c['sha']}`]({c['url']}) | {msg} |"
        )
    block = f"{start_marker}\n" + "\n".join(lines) + f"\n{end_marker}"
    updated = re.sub(
        rf"{re.escape(start_marker)}.*?{re.escape(end_marker)}",
        block,
        content,
        flags=re.DOTALL,
    )
    README_PATH.write_text(updated, encoding="utf-8")


def main() -> int:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    if "--snapshot" in sys.argv:
        data = dict(SNAPSHOT)
        data["repos"] = sort_repos_for_dashboard(list(SNAPSHOT["repos"]))
    else:
        data = fetch_live_data()

    for theme_name in ("dark", "light"):
        svg = render_telemetry_svg(data, theme_name)
        (ASSETS_DIR / f"telemetry-{theme_name}.svg").write_text(svg, encoding="utf-8")

    update_readme_activity(data)
    print(f"Updated telemetry SVGs and README activity ({data['generated_at']}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
