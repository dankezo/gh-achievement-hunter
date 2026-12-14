#!/usr/bin/env python3
"""gh-achievement-hunter: check GitHub profile achievements and plan the hunt.

Stdlib only. Reads public data: the profile page (badges + tiers) and the
GitHub REST API (merged PR count, top repo stars). Set GITHUB_TOKEN to raise
the API rate limit; never commit a token.

Usage:
    python3 hunter.py check <username> [--json]
    python3 hunter.py plan  <username>
"""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request

# slug -> (display name, tier thresholds or None for one-time badges)
ACHIEVEMENTS = {
    "quickdraw": ("Quickdraw", None),
    "yolo": ("YOLO", None),
    "pull-shark": ("Pull Shark", [2, 16, 128, 1024]),
    "pair-extraordinaire": ("Pair Extraordinaire", [1, 10, 24, 48]),
    "galaxy-brain": ("Galaxy Brain", [2, 8, 16, 32]),
    "starstruck": ("Starstruck", [16, 128, 512, 4096]),
    "public-sponsor": ("Public Sponsor", None),
    "finishing-touch": ("Finishing Touch", [1, 4, 16, 32]),
}
# Badges nobody can earn anymore; shown only when a profile already has them.
ARCHIVE = {
    "heart-on-your-sleeve": "Heart On Your Sleeve (switched off)",
    "open-sourcerer": "Open Sourcerer (switched off)",
    "arctic-code-vault-contributor": "Arctic Code Vault Contributor (retired)",
    "mars-2020-contributor": "Mars 2020 Contributor (retired)",
}
TIER_NAMES = ["default", "bronze", "silver", "gold"]


def tier_for(count, thresholds):
    """Highest tier index reached, or -1. thresholds sorted ascending."""
    tier = -1
    for i, t in enumerate(thresholds):
        if count >= t:
            tier = i
    return tier


def next_gap(count, thresholds):
    """(next threshold, remaining) or (None, 0) when maxed."""
    for t in thresholds:
        if count < t:
            return t, t - count
    return None, 0


def parse_badges(html):
    """Return {slug: tier_name or None} from a profile page's HTML.

    Badges appear as achievement=<slug> links; a tiered badge is followed by
    an achievement-tier-label--<tier> span. First occurrence wins (the
    sidebar comes before any hovercard duplicates).
    """
    badges = {}
    for m in re.finditer(r"achievement=([a-z0-9-]+)", html):
        slug = m.group(1)
        if slug in badges or (slug not in ACHIEVEMENTS and slug not in ARCHIVE):
            continue
        window = html[m.end():m.end() + 1200]
        # Only trust a tier label that belongs to this badge: it must appear
        # before the next badge link.
        nxt = window.find("achievement=")
        if nxt != -1:
            window = window[:nxt]
        t = re.search(r"achievement-tier-label--(bronze|silver|gold)", window)
        badges[slug] = t.group(1) if t else None
    return badges


def fetch(url, accept="text/html"):
    req = urllib.request.Request(url, headers={
        "User-Agent": "gh-achievement-hunter",
        "Accept": accept,
    })
    token = os.environ.get("GITHUB_TOKEN")
    if token and "api.github.com" in url:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", "replace")


def api_json(url):
    return json.loads(fetch(url, accept="application/vnd.github+json"))


def check(username):
    result = {"username": username, "badges": {}, "merged_prs": None,
              "top_repo": None, "top_stars": None, "warnings": []}
    html = fetch(f"https://github.com/{username}")
    result["badges"] = parse_badges(html)
    try:
        q = f"author:{username}+is:pr+is:merged"
        data = api_json(f"https://api.github.com/search/issues?q={q}&per_page=1")
        result["merged_prs"] = data["total_count"]
    except (urllib.error.URLError, KeyError, ValueError) as e:
        result["warnings"].append(f"merged PR count unavailable: {e}")
    try:
        repos = api_json(
            f"https://api.github.com/users/{username}/repos?per_page=100&type=owner")
        owned = [r for r in repos if not r.get("fork")]
        if owned:
            top = max(owned, key=lambda r: r["stargazers_count"])
            result["top_repo"] = top["full_name"]
            result["top_stars"] = top["stargazers_count"]
    except (urllib.error.URLError, KeyError, ValueError) as e:
        result["warnings"].append(f"repo stars unavailable: {e}")
    return result


def report(r):
    lines = [f"@{r['username']}"]
    for slug, (name, thresholds) in ACHIEVEMENTS.items():
        have = slug in r["badges"]
        tier = r["badges"].get(slug)
        mark = "x" if have else " "
        extra = f" ({tier})" if tier else ""
        lines.append(f"[{mark}] {name}{extra}")
    if r["merged_prs"] is not None:
        t, gap = next_gap(r["merged_prs"], ACHIEVEMENTS["pull-shark"][1])
        nxt = f", {gap} more merged PRs to {t}" if t else ", maxed"
        lines.append(f"Pull Shark progress: {r['merged_prs']} merged PRs{nxt}")
    if r["top_stars"] is not None:
        t, gap = next_gap(r["top_stars"], ACHIEVEMENTS["starstruck"][1])
        nxt = f", {gap} more stars to {t}" if t else ", maxed"
        lines.append(f"Starstruck progress: {r['top_repo']} at {r['top_stars']} stars{nxt}")
    archive = [name for slug, name in ARCHIVE.items() if slug in r["badges"]]
    if archive:
        lines.append("Archive badges: " + ", ".join(archive))
    for w in r["warnings"]:
        lines.append(f"warning: {w}")
    return "\n".join(lines)


PLAN = {
    "quickdraw": "Open a real issue in your own repo and close it within 5 minutes when it is done or duplicated.",
    "yolo": "Merge your own small, real PR in your own repo without a review. Only where branch protection allows and the change is safe.",
    "pull-shark": "Get real PRs merged. Contribute fixes/docs to projects you use; never spam empty PRs.",
    "pair-extraordinaire": "Pair with a real collaborator who agrees to be credited: add a Co-authored-by trailer to a commit in a PR that merges.",
    "galaxy-brain": "Answer questions in repository Discussions (not GitHub Community) where you actually know the answer; accepted answers count.",
    "starstruck": "Ship something useful and promote it honestly. No star farming, no fake accounts, no star-for-star.",
    "finishing-touch": "Practically staff-only: merged PRs GitHub classifies as improving its own UI. No honest external grind is known; do not plan around it.",
    "public-sponsor": "Sponsor an open-source maintainer publicly via GitHub Sponsors. This one costs real money; it is optional.",
}


def plan(r):
    lines = [f"Hunt plan for @{r['username']} (legit routes only):"]
    for slug, (name, _) in ACHIEVEMENTS.items():
        if slug in r["badges"]:
            continue
        lines.append(f"- {name}: {PLAN[slug]}")
    if len(lines) == 1:
        lines.append("- Nothing left: every earnable badge is already on the profile.")
    return "\n".join(lines)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("check", "plan"):
        s = sub.add_parser(name)
        s.add_argument("username")
        s.add_argument("--json", action="store_true")
    args = p.parse_args(argv)
    args.username = args.username.lstrip("@")
    if not re.fullmatch(r"[A-Za-z0-9-]{1,39}", args.username):
        print(f"error: invalid GitHub username: {args.username!r}", file=sys.stderr)
        return 2
    try:
        r = check(args.username)
    except urllib.error.HTTPError as e:
        print(f"error: GitHub returned {e.code} for @{args.username}", file=sys.stderr)
        return 1
    except urllib.error.URLError as e:
        print(f"error: network failure: {e}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(r, indent=2))
    elif args.cmd == "plan":
        print(report(r))
        print()
        print(plan(r))
    else:
        print(report(r))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
