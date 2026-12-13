# Chapter ledger: interactive-sessions

Decision log for [`guide/interactive-sessions.md`](../guide/interactive-sessions.md): changes to the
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
- **Removed**: `blog-addyosmani-code-agent-orchestra`, `practitioner-frankray78-netpace`
- **Added**: `blog-anthropic-getting-started-with-loops`, `blog-addyosmani-practical-loop-engineering`, `blog-thoughtworks-sonawane-context-rot-in-ai-agents`, `blog-pragmaticengineer-orosz-horthy-context-engineering`
- **Why**: The stale March 2026 Osmani roundup backed the loop definition, the "same error three times" restart signal and the carry-over list; the loop is now cited to Anthropic's June 2026 loops article and the restart signal to Osmani's August 2026 post. The NetPace citation backed the "agent ignores a rule it followed earlier" signal on a note graded stale; the Thoughtworks context-rot symptom list (November 2026) and Horthy's session-poisoning tell now cover restart signals. Other sources added in the same revision support new sections (closing a session, where attended sessions stop) and replace nothing.
- **Prior decisions consulted**: none (first entry)
- **Review**: upheld 2026-12-13 by gardener — both removed notes are `status: stale` (March 2026); the four added notes are current (2026-06 to 2026-11) and each is cited in the chapter for the loop definition and restart signals the old citations backed.
