# Chapter ledger: economics

Decision log for [`guide/economics.md`](../guide/economics.md): changes to the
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
- **Removed**: `survey-pragmaticengineer-ai-tooling-2026`
- **Added**: `blog-pragmaticengineer-orosz-roi-of-ai-spend`
- **Why**: The survey (Jan–Feb 2026, stale) was cited only for the staff+ adoption gap behind "allocate licenses by verification capacity". The section now frames allocation as budget tiers instead of seats, and the October 2026 27-company spend data (spend by seniority, caps, PR volume against velocity) supports the same point with current evidence.
- **Prior decisions consulted**: none (first entry)
- **Review**: upheld 2026-12-13 by gardener — the survey is `status: stale` (Jan–Feb 2026); `blog-pragmaticengineer-orosz-roi-of-ai-spend` (October 2026, current) is cited 19× and supports the budget-tier framing with newer data.

### 2026-12-06 · PRUNE
- **By**: maintainer (2026-12 content revision)
- **Removed**: `practitioner-getsentry-sentry`, `docs-github-copilot-pr-review-metrics`
- **Why**: The Sentry skill was a passing example in the quality-metrics layer, cited without a claim number, and was cut when that list was compressed. The Copilot PR-review metric fields (April 2026, stale) are tool-version facts that belong in a tool-notes page, and the subsection was removed from the chapter; the earlier text is in git history (`guide/economics.md` before this revision, "Available measurement primitives (enterprise GitHub)").
- **Prior decisions consulted**: the SWAP entry above (same revision; no earlier entries)
- **Review**: upheld 2026-12-13 by gardener — both removed notes are stale; the Copilot PR-review metric fields stay cited in `guide/ref-other-harnesses.md`, the tool-notes page for version-specific facts.
