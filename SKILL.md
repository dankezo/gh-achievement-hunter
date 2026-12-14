---
name: gh-achievement-hunter
description: Hunt GitHub profile achievements for the owner, legitimately. Check current badges and tier progress, pick the cheapest missing badge, do the real work in repos the owner controls, verify the badge landed on the profile, and report with numbers.
---

# GitHub Achievement Hunter

## Loop

1. **Check.** Run `python3 hunter.py plan <username>`. Note owned badges,
   merged-PR count vs the next Pull Shark tier, top repo stars vs Starstruck.
2. **Pick one target.** Cheapest legit badge first, usually in this order:
   Quickdraw, YOLO, Pair Extraordinaire (needs a real pairing partner),
   Galaxy Brain, Starstruck, then tier climbs (Pull Shark silver is a
   long-term background goal, not a sprint).
3. **Do real work.** See PLAYBOOK.md for the route per badge. The change,
   issue, answer, or project must be genuinely useful on its own; the badge
   is a side effect.
4. **Verify on the profile.** Badges can take minutes to appear. Re-run
   `hunter.py check <username>` and confirm the badge and tier before
   claiming success. A merged PR is not proof the badge landed.
5. **Report with numbers.** Badge earned, current counts, next threshold and
   gap. Example: "YOLO landed. Pull Shark 36/128 to silver, Starstruck
   6/16 stars on antiRea."

## Hard rules

- Only act in repos the owner controls. External PRs, discussion answers, or
  anything public in the owner's name need the owner's approval for that
  specific action, unless they already gave standing approval for it.
- No spam or empty PRs/issues, on anyone's repo, including the owner's.
  Every PR must contain a real change with a real description.
- No alt accounts, star-for-star, bought stars, or self-accepted discussion
  answers.
- No fake co-authors. `Co-authored-by` requires a real human who paired on
  the work and agrees to be credited.
- Ask before spending money: Public Sponsor and GitHub Pro are paid.
- Respect branch protection. YOLO only where merging without review is
  allowed and the change is small and safe.
- One badge attempt at a time; do not batch-create junk to farm counts.
