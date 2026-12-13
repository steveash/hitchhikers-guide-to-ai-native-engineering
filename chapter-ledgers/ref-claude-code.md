# Chapter ledger: ref-claude-code

Decision log for [`guide/ref-claude-code.md`](../guide/ref-claude-code.md): changes to the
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
- **Removed**: `blog-ccunpacked-claude-code-architecture`
- **Added**: `blog-anthropic-enterprise-guide-securing-coding-agents`, `blog-anthropic-ai-native-sdlc-playbook`
- **Why**: The removed note was a third-party reading of Claude Code's source from early 2026 and was the only basis for the "deny / check / prompt" permission levels and the "outer overrides inner" hierarchy. That model does not match Anthropic's own description and was withdrawn. The permission section now rests on Anthropic's enterprise security guide (2026-11-23) for rule types, evaluation order and managed settings, and on the SDLC playbook's managed-settings sample (2026-08-21) for example rules and keys.
- **Prior decisions consulted**: none (first entry)
- **Review**: upheld 2026-12-13 by gardener — the removed note is archived (site returning 403) and its permission model contradicted Anthropic's own description; the enterprise security guide (2026-11-23) and SDLC playbook (2026-08-21) are current first-party sources and are cited 13× and 6×.
