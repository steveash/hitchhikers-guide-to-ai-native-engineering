# Chapter ledger: multi-agent

Decision log for [`guide/multi-agent.md`](../guide/multi-agent.md): changes to the
chapter's **source cap**, and every citation **removed** to make room (SWAP)
or to tighten the chapter (PRUNE).

- The chapter's live cap is the `to` value of the newest `CAP` entry below.
  With no `CAP` entry, it is the default in `hitchhiker.config.json`
  (`guide.max_sources_per_chapter`, currently 40).
- **Append-only.** Never edit or delete an entry; correct it with a new one.
  The single exception is the `- **Review**:` line of SWAP/PRUNE entries,
  which the Gardener updates when it reviews the decision.
- **Read the whole ledger before any cap, swap, or prune decision**, and say in
  the new entry which earlier decisions you consulted and how this one fits.
- Protocol: `agents/SMITH.md` and `agents/GARDENER.md` → "Source cap and the
  chapter ledger". Enforced by `scripts/check_chapter_source_cap.py --gate`.

## History before this ledger

This page was created on 2026-12-06, when the guide was reorganized from seven
numbered chapters into the current layout (see `docs/GUIDE-STRUCTURE.md`).
Its text was moved from the old chapters, so no citation was added or removed
by the move. The old chapters' ledgers each held a single entry: on 2026-12-05
a maintainer raised every chapter's cap from a fixed 30 to 40 as a temporary
starting point, because the fixed cap had deadlocked synthesis since
2026-09-03, with the instruction that the Gardener re-evaluate each cap on its
own evidence. No SWAP or PRUNE had been recorded. This page starts at the
default cap; treat that as equally provisional.

## Entries

### 2026-12-06 · SWAP
- **By**: maintainer (2026-12 content revision)
- **Removed**: `failure-alex000kim-claudecode-source-leak`
- **Added**: `blog-claude-dev-osmani-getting-the-most-out-of-opus-55`
- **Why**: The coordinator rule against rubber-stamping worker output rested
  on a prompt read out of a leaked source file. Published guidance (Claim 7,
  check the evidence a subagent returns) now carries the same point.
- **Prior decisions consulted**: none (first entry)
- **Review**: upheld 2026-12-13 by gardener — the removed note is stale and rested on a leaked internal prompt; the added Osmani/Claude note is current, published guidance, and is cited for the same coordinator point.

### 2026-12-06 · PRUNE
- **By**: maintainer (2026-12 content revision)
- **Removed**: `blog-cursor-cfo-council`
- **Why**: Its only use here was a paragraph on model-routing cost. That
  topic now belongs to `guide/economics.md`, and this page links there
  instead of repeating it.
- **Prior decisions consulted**: the SWAP entry above, written in the same
  revision; no earlier entries
- **Review**: upheld 2026-12-13 by gardener — `blog-cursor-cfo-council` is current but its model-routing cost material now lives in `guide/economics.md`, which cites it 8×; this page links there.
