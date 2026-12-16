#!/usr/bin/env python3
"""Scan public GitHub profiles for achievement slugs.

Usage: python3 tools/scan_profiles.py user1 user2 ...
Prints each profile's badges and a summary of every slug seen, so new or
rare badges surface when they appear in the wild. Public pages only.
"""
import re, sys, urllib.request

def slugs_for(user):
    req = urllib.request.Request(f"https://github.com/{user}",
                                 headers={"User-Agent": "gh-achievement-hunter"})
    html = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "replace")
    return sorted(set(re.findall(r"achievement=([a-z0-9-]+)", html)))

def main(argv):
    if not argv:
        print(__doc__); return 2
    seen = {}
    for user in argv:
        try:
            slugs = slugs_for(user)
        except Exception as e:
            print(user, "ERROR", e); continue
        print(user, slugs)
        for s in slugs:
            seen.setdefault(s, []).append(user)
    print("\nAll slugs seen:")
    for slug, users in sorted(seen.items()):
        print(f"{slug}: {len(users)} profiles, e.g. {', '.join(users[:5])}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
