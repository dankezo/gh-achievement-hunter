# Galaxy Brain playbook

Galaxy Brain tiers: 2 / 8 / 16 / 32 accepted answers in repository
Discussions (Q&A category). GitHub Community discussions do not count,
and self-asked / self-accepted answers do not count.

## What actually works

1. Pick repos in a stack you genuinely know (for us: browser extensions,
   Three.js, API security). A correct, specific answer beats volume.
2. Filter Discussions to the Q&A category and `is:unanswered`. Prefer
   questions with 0 comments - the asker is still waiting and there is
   no competing answer to be marked instead of yours.
3. Answer the exact question first, then show the smallest working
   snippet. Link the framework docs for the claim you make.
4. Name the trap explicitly. Example patterns that helped:
   - Plasmo: a static content script is already scoped by `matches`;
     a broad `host_permissions` entry is a separate, wider grant you
     can usually drop or move to `optional_host_permissions`.
   - WXT: the `browser` polyfill does not rename MV2/MV3 APIs, so
     feature-detect renamed APIs (`browser.action ?? browser.browserAction`)
     in one shared module instead of scattering checks.
5. No self-promotion, no badge mention, no follow-up begging for an
   accept. If the asker returns, the accept is theirs to give.
6. Track every answer you post (repo, discussion, date) and recheck
   weekly. Acceptance is often slow; posting 4-6 solid answers is a
   realistic path to the first tier (2 accepted), not a guarantee.

## Anti-patterns (will get you flagged, not badged)

- Answering your own question from an alt account.
- Copy-pasting generic AI answers into repos you do not use.
- Posting the same answer across many discussions.
- Asking the asker to mark your answer accepted.
