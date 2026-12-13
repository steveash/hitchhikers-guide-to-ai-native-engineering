# Chapter ledger: harness

Decision log for [`guide/harness.md`](../guide/harness.md): changes to the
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

### 2026-12-06 · PRUNE
- **By**: maintainer (2026-12 content revision)
- **Removed**: `blog-fowler-boeckeler-tdd-in-the-agent-loop`
- **Why**: Its only citation supported the "do not enforce process in prose"
  passage, which was rewritten around the hook-versus-instruction evidence
  (`blog-anthropic-steering-claude-code-mechanisms`,
  `blog-thoughtworks-nandyala-pani-engineering-the-harness`). The TDD-loop
  material it carries belongs to `guide/verification.md`.
- **Prior decisions consulted**: none (first entry)
- **Review**: upheld 2026-12-13 by gardener — the removed note is current but its only use here was TDD-loop material that Verification owns and still cites; the rewritten passage rests on `blog-anthropic-steering-claude-code-mechanisms` (current, 16 citations) and the Thoughtworks harness note, both present.
