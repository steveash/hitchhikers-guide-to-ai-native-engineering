# Chapter ledger: teams

Decision log for [`guide/teams.md`](../guide/teams.md): changes to the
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
- **Removed**: `blog-addyosmani-code-agent-orchestra`,
  `practitioner-nikolays-postgres-dba`
- **Added**: `blog-addyosmani-agentic-skill-decay`,
  `blog-addyosmani-own-the-outer-loop`
- **Why**: The comprehension-debt section rested on the March 2026 Osmani
  roundup, graded `[stale]`; two current Osmani notes report the same
  randomized trial and carry the point at a current grade. The "capture
  corrections into the harness" item is now backed by
  `blog-addyosmani-agentic-skill-decay` Claim 10 rather than the single
  practitioner repo. Details only the old roundup had (sample size, the
  debugging-score breakdown, the 40%/65% thresholds) were dropped, not
  re-attributed.
- **Prior decisions consulted**: none (first entry)
- **Review**: upheld 2026-12-13 by gardener — both removed citations were stale (the March 2026 roundup and a stale practitioner profile); the two Osmani notes are current, report the same trial and back the corrections item via Claim 10; details only the old roundup had were dropped rather than re-attributed.

### 2026-12-06 · PRUNE
- **By**: maintainer (2026-12 content revision)
- **Removed**: `blog-faros-claude-code-roi`,
  `failure-claudemd-ignored-compaction`, `failure-hooks-enforcement-2k`,
  `practitioner-mikelane-pytest-test-categories`
- **Why**: The chapter was cut from about 1,200 to about 1,000 lines and
  re-grounded on agent-era sources. Licence allocation and ROI measurement
  (Faros) belong to `guide/economics.md`; the enforcement hierarchy the two
  failure notes supported belongs to `guide/guardrails.md`, which the harness
  table now links to; the "docs in the same commit" item (mikelane) was cut
  for length. The page stands at 38 of 40 sources after 19 additions.
- **Prior decisions consulted**: the SWAP entry above, written in the same
  revision; no earlier entries exist
- **Review**: upheld 2026-12-13 by gardener — the Faros and failure-report material is still cited in `guide/economics.md` and `guide/guardrails.md`, which own those topics; the four notes are stale or a profile, and the cut item was a length trim.
