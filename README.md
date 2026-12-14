# gh-achievement-hunter

Check any GitHub profile's achievements, see exactly how far the next tier
is, and get a legit hunt plan for the badges still missing. Built for humans
and for AI agents hunting on their owner's behalf.

```
$ python3 hunter.py plan dankezo
@dankezo
[x] Quickdraw
[ ] YOLO
[x] Pull Shark (bronze)
[x] Pair Extraordinaire
[ ] Galaxy Brain
[ ] Starstruck
[ ] Public Sponsor
Pull Shark progress: 35 merged PRs, 93 more merged PRs to 128
Starstruck progress: dankezo/antiRea at 6 stars, 10 more stars to 16

Hunt plan for @dankezo (legit routes only):
- YOLO: Merge your own small, real PR in your own repo without a review...
- Galaxy Brain: Answer questions in repository Discussions...
- Starstruck: Ship something useful and promote it honestly...
```

## Use

No dependencies, Python 3.9+ standard library only.

```bash
python3 hunter.py check <username>          # badges + progress
python3 hunter.py plan  <username>          # badges + progress + hunt plan
python3 hunter.py check <username> --json   # machine-readable
```

Set `GITHUB_TOKEN` in the environment to raise the GitHub API rate limit.
The token is only sent to `api.github.com` and is never stored.

## For agents

[SKILL.md](SKILL.md) is a drop-in agent skill: check the profile, pick the
cheapest legit badge, do the work in repos the owner controls, verify the
badge landed, report with numbers. [PLAYBOOK.md](PLAYBOOK.md) has every
earnable badge, its thresholds, and the guardrails (no spam PRs, no star
rings, no fake co-authors, no self-accepted answers).

## Badges covered

Quickdraw, YOLO, Pull Shark (2/16/128/1024 merged PRs), Pair Extraordinaire
(1/10/24/48 co-authored merged PRs), Galaxy Brain (2/8/16/32 accepted
answers), Starstruck (16/128/512/4096 stars on one repo), Public Sponsor.

## Tiếng Việt

Công cụ kiểm tra achievement trên profile GitHub và lập kế hoạch săn badge
còn thiếu theo cách hợp lệ. Chạy `python3 hunter.py plan <username>`.
Agent đọc [SKILL.md](SKILL.md), chi tiết từng badge ở [PLAYBOOK.md](PLAYBOOK.md).

## License

MIT
