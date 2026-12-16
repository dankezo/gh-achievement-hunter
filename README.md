<div align="center">

<img src="banner.svg" alt="GH Achievement Hunter" width="100%"/>

[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=21&pause=900&color=FF6EC7&center=true&vCenter=true&width=760&lines=check+any+profile+in+one+command;see+exactly+how+far+the+next+tier+is;hunt+every+badge%2C+legitimately)](https://github.com/dankezo/gh-achievement-hunter)

![Python](https://img.shields.io/badge/python-3.9%2B-3776ab?style=for-the-badge&logo=python&logoColor=white)
![Deps](https://img.shields.io/badge/dependencies-zero-42d392?style=for-the-badge)
![License](https://img.shields.io/badge/license-MIT-ffd93d?style=for-the-badge)
![Badges](https://img.shields.io/badge/badges-7+earnable-ff6ec7?style=for-the-badge)
![i18n](https://img.shields.io/badge/docs-EN+ES+ZH+RU+FR+VI-7873f5?style=for-the-badge)

**English** · [Español](README.es.md) · [中文](README.zh-CN.md) · [Русский](README.ru.md) · [Français](README.fr.md) · [Tiếng Việt](README.vi.md)

</div>

Check any GitHub profile's achievements, see exactly how far the next tier
is, and get a legit hunt plan for the badges still missing. Built for humans
and for AI agents hunting on their owner's behalf.

```
$ python3 hunter.py plan dankezo
@dankezo
[x] Quickdraw
[x] YOLO
[x] Pull Shark (bronze)
[x] Pair Extraordinaire
[ ] Galaxy Brain
[ ] Starstruck
[x] Public Sponsor
Pull Shark progress: 36 merged PRs, 92 more merged PRs to 128
Starstruck progress: dankezo/antiRea at 6 stars, 10 more stars to 16
```

## Quick start

No dependencies, Python 3.9+ standard library only.

```bash
git clone https://github.com/dankezo/gh-achievement-hunter
cd gh-achievement-hunter
python3 hunter.py check <username>          # badges + progress
python3 hunter.py plan  <username>          # badges + progress + hunt plan
python3 hunter.py check <username> --json   # machine-readable
```

Set `GITHUB_TOKEN` in the environment to raise the GitHub API rate limit.
The token is only sent to `api.github.com` and is never stored.

## Every badge, every route

| Badge | Earn it | Tiers |
|---|---|---|
| ⚡ Quickdraw | Close an issue or PR within 5 minutes of opening it | one-time |
| 🤪 YOLO | Merge your own PR without a review | one-time |
| 🦈 Pull Shark | Authored PRs that get merged | 2 / 16 / 128 / 1024 |
| 👯 Pair Extraordinaire | Merged PRs with a co-authored commit | 1 / 10 / 24 / 48 |
| 🧠 Galaxy Brain | Accepted answers in repository Discussions | 2 / 8 / 16 / 32 |
| ⭐ Starstruck | Stars on one repository you created | 16 / 128 / 512 / 4096 |
| 💖 Public Sponsor | Sponsor someone publicly via GitHub Sponsors (from $1) | one-time |

Full catalog, including highlights (Pro, Developer Program, Security
Advisory Credit), retired badges, and the ones GitHub switched off:
[docs/CATALOG.md](docs/CATALOG.md). Step-by-step legit routes and agent
guardrails: [PLAYBOOK.md](PLAYBOOK.md).

## For agents

[SKILL.md](SKILL.md) is a drop-in agent skill: check the profile, pick the
cheapest legit badge, do the real work in repos the owner controls, verify
the badge landed, report with numbers. No spam PRs, no star rings, no fake
co-authors, no self-accepted answers. The badge is a side effect of real
work, never the other way around.

## Farm together

This repo is a community hub: open a real PR to progress Pull Shark, pair
with another contributor for Pair Extraordinaire, ask and answer real
questions in [Discussions](https://github.com/dankezo/gh-achievement-hunter/discussions)
for Galaxy Brain, and show your project there for honest stars. House
rules and good first PRs: [CONTRIBUTING.md](CONTRIBUTING.md).

## Support

If this saved you time, a coffee keeps the hunt going:
[ko-fi.com/dankezo](https://ko-fi.com/dankezo). In Vietnam, Techcombank
9119110119 works too. Thank you.

## License

MIT
