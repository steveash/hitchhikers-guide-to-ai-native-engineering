# Chapter ledger: delegation

Decision log for [`guide/delegation.md`](../guide/delegation.md): changes to the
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
- **Removed**: `blog-simonwillison-gpt55-codex-plugin`
- **Added**: `blog-openai-notion-codex-case-study`
- **Why**: Both backed the same point, that unfamiliar code can be handed over when the task has a check. The Notion note (2026-06) states the three inputs explicitly (codebase, description, a way to verify); the Willison note (2026-04) is a single-session anecdote about exploring one repository.
- **Prior decisions consulted**: none (first entry)
- **Review**: upheld 2026-12-13 by gardener — both notes are current, but the Notion case study (2026-06) states the codebase/description/verification inputs directly while the Willison note was a single-session anecdote; the replacement is cited here 3×.

### 2026-12-06 · PRUNE
- **By**: maintainer (2026-12 content revision)
- **Removed**: `practitioner-dadlerj-tin`
- **Why**: Its only use was a sentence saying none of six practitioner profiles used the Ralph Loop, with tin's auto-commit hook as a partial case. The Ralph Loop section was rewritten around native goal loops, and the note is graded stale and has no claim on delegation.
- **Prior decisions consulted**: the SWAP entry above, written in the same revision; no conflict
- **Review**: upheld 2026-12-13 by gardener — `practitioner-dadlerj-tin` is stale and its only use was a sentence about the Ralph Loop section that was rewritten; the note stays cited in Guardrails, which owns its hook material.
