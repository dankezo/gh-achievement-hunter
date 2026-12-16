# MCP directory playbook (verified 2026-12-16)

How to get an MCP server listed everywhere for free, based on listing
anti-rea-mcp (io.github.dankezo/anti-rea-mcp) and re-checking every
directory on 2026-12-16. No paid skip-the-queue listings, ever.

## Order that works

1. **Official MCP Registry first** - https://registry.modelcontextprotocol.io
   Publish with the `mcp-publisher` CLI and GitHub login; keep the
   `server.json` description at or under 100 characters. Downstream
   directories index the registry, so this one publish propagates.
2. **punkpeye/awesome-mcp-servers PR** - free, but the entry must carry a
   Glama badge/backlink and the project README must link back to Glama.
   Expect a long maintainer queue: our PR #22347 (2026-12-09) was still
   open with green checks on 2026-12-16. Do not resubmit duplicates.
3. **Glama** - claim the listing with the GitHub account that owns the repo.
4. **Free directory forms**: mcpservers.org, LobeHub, cursor.directory,
   mcp.directory. Several auto-detect a prior submission ("already
   submitted") once the registry entry exists - check before re-filing.

## Traps found in the wild (2026-12-16)

- MCP Market submit is paid-only ($29 one-time) - no free queue. Skip.
- PulseMCP submissions were paused ("temporarily paused", page updated
  2026-09-03). Retry in a later month instead of forcing it.
- mcp.so and similar charge $39-69 to skip queues that do not need
  skipping; the free registry path reaches the same indexers.
- Archived awesome lists (e.g. dzharii/awesome-typescript, archived 2026)
  silently eat PR effort - check the repo is alive before writing an entry.

## Verification habit

Re-check each listing live before claiming it: registry name, Glama page,
awesome-list PR state (open/merged, checks, labels), and whether a
directory shows a stale version (LobeHub showed 2.8.2 while npm was newer).
Record the check date next to every claim.

## Directory dead-ends verified 2026-12-17

- wong2/awesome-mcp-servers: README says "We do not accept PRs";
  submissions go through mcpservers.org, where anti-rea-mcp is already
  listed. Do not PR there.
- appcypher/awesome-mcp-servers: archived and read-only since 2026-08-01.
  Do not PR there.
- OpenAlternative (openalternative.co/submit): a free queue exists, paid
  only skips the queue, no agent ban was seen, and the account is signed
  in via Google dannyphan190@gmail.com. But the guidelines require 50+
  GitHub stars (250+ if the repo is under 6 months old), a commit within
  the last 3 months, and an own-domain website; they do not list CLIs,
  libraries or SDKs, browser extensions or plugins, or standalone MCP
  servers or agent skills. antiRea (6 stars, TypeScript library) and
  Agent Inspecto (browser extension) are both ineligible as positioned.
  Do not submit until eligibility genuinely changes.
- Rechecked 2026-12-17: punkpeye PR #22347 is still open, clean, with
  checks passed and no reviews; mcp.directory still has no public
  listing; Galaxy Brain is still 1 of 2 accepted (Plasmo #1306), with
  8 answers awaiting acceptance.
