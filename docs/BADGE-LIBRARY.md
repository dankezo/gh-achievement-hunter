# Badge library: what real profiles actually show

Built by scanning public profiles, not just reading catalogs. Method:
fetch `https://github.com/<user>`, extract every `achievement=<slug>` link
in the sidebar, aggregate across many profiles. Reproduce it with
`python3 tools/scan_profiles.py user1 user2 ...`.

## Scan of 2026-12-16

Sample: ~90 well-known profiles (torvalds, yyx990803, antfu, mrdoob,
sophiebits, isaacs, posva, shadcn, kentcdodds, and peers). 41 profiles
showed badges. Slugs found, with profile counts:

| Slug | Profiles | Meaning |
|---|---|---|
| arctic-code-vault-contributor | 38 | Code in the 2020 archive snapshot (retired) |
| pull-shark | 36 | Merged PRs authored |
| starstruck | 35 | Stars on one created repo |
| pair-extraordinaire | 33 | Co-authored merged PRs |
| yolo | 27 | Merged own PR without review |
| quickdraw | 26 | Closed issue/PR within 5 minutes |
| public-sponsor | 20 | Public GitHub Sponsors sponsorship |
| galaxy-brain | 14 | Accepted Discussion answers |
| mars-2020-contributor | 7 | Code used by NASA Ingenuity (retired) |

No slug outside the known catalog appeared in this sample. Finishing
Touch, Heart On Your Sleeve, Open Sourcerer and the Proxima badges did
not appear on any sampled public profile, which matches their
staff-only / switched-off status.

## Tier multipliers

Achievement pages (`github.com/users/<user>/achievements/<slug>`) show
multipliers such as Galaxy Brain x3 or Pull Shark x3. The multiplier is
the tier level: x2 bronze, x3 silver, x4 gold. Example from the scan:
yyx990803 shows Galaxy Brain x3, Pair Extraordinaire x4, Pull Shark x3,
Starstruck x4.

## How to extend this library

Run the scanner over new profile sets (your followers, org members,
conference speakers) and open a PR with any slug not in
[CATALOG.md](CATALOG.md), plus the profile URL that proves it exists.
