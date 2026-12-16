# OSS maintainer programs - honest eligibility playbook

Checked 2026-12-16. Rule: apply only when the framing is truthful. A free paid plan you do not qualify for is not a benefit, it is a future revocation.

| Program | What you get | Real gate | Verdict for a solo MIT library maintainer |
|---|---|---|---|
| Sentry for Open Source | Business features, 5M errors, 1B spans, no term limit | Permissive licence (MIT/Apache) + a deployed app or SDK worth monitoring | Skip if your project is a library with nothing deployed - there is nothing to monitor |
| JetBrains OSS All Products | 1yr All Products Pack | OSI licence, 3+ months active, non-commercial project | Skip if the project has a paid/marketplace angle; do not reframe it as non-commercial |
| 1Password for Open Source | Free Teams while eligible | Teams trial + a real second owner + GitHub issue | Only with a genuine second owner, never an alt account |
| Codex for Open Source | 6mo ChatGPT Pro + possible API credits | Core maintainer of a widely used project | Cheap to apply, long shot at low star counts; form may block on Turnstile - retry, do not assume submitted |
| Claude for Open Source | Pro/Max for maintainers | GitHub account age 2 years is a hard gate | Check account creation date first; if under 2 years, wait - no workaround |
| GitHub Copilot Pro for maintainers | Free Copilot Pro | Maintainer of a popular repo, rechecked monthly | Zero-effort check in settings; popularity bar is the gate |

## Traps

- Headline startup credits ($200k+) need a VC/accelerator partner - not self-serve.
- Paid skip-the-queue directory listings: the free queue or nothing.
- Credit brokers and achievement unlockers asking for broad PATs: never.
- Free tiers that train on your data or are non-commercial only: read the licence before shipping output.

## Order of operations

1. Licence file + CODE_OF_CONDUCT.md in the repo (several programs check both).
2. Proof of maintainership: commit history, releases, MAINTAINERS file.
3. Apply from the account/org that will actually use the perk.
4. Log the application date and decision; never submit duplicates while one is pending.
