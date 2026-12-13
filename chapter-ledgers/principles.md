# Chapter ledger: principles

Decision log for [`guide/principles.md`](../guide/principles.md): changes to the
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
- **Removed**: `blog-addyosmani-code-agent-orchestra`, `research-anthropic-ai-transforming-work`, `blog-bvp-shopify-ai-playbook`
- **Added**: `blog-addyosmani-software-factories-light-dark`, `blog-addyosmani-agentic-code-review`, `blog-pragmaticengineer-orosz-code-review-approaches`, `blog-claude-dev-claude-code-team-code-review`, `blog-anthropic-getting-started-with-loops`, `blog-addyosmani-practical-loop-engineering`, `blog-addyosmani-audit-agent-files`, `blog-anthropic-context-engineering-claude-5`, `blog-addyosmani-own-the-outer-loop`, `blog-addyosmani-agentic-skill-decay`, `blog-anthropic-human-agent-teams`, `blog-simonwillison-cat-thariq-fireside-chat`
- **Why**: The March 2026 Osmani roundup (graded stale) carried every principle through second-hand "Linked Source" citations; each point is now cited to a current note from 2026-06 or later that states it directly. The autonomy-ladder evidence from 2025 Anthropic usage data and Shopify's April 2026 no-auto-merge policy was replaced by dated 2026-H2 accounts of risk-tiered review and earned autonomy. Other sources added in the same revision (sandbox, spend cap, failure reports) support new material and replace nothing.
- **Prior decisions consulted**: none (first entry)
- **Review**: upheld 2026-12-13 by gardener — all three removed notes are `status: stale` (2025-12 to 2026-04) and the roundup cited second-hand Linked Sources; all twelve added notes are current, dated 2026-06 or later, and cited in the chapter, and none of the removed slugs remains cited here.

### 2026-12-06 · PRUNE
- **By**: maintainer (2026-12 content revision)
- **Removed**: `practitioner-supabase-supabase-js`, `practitioner-nikolays-postgres-dba`, `practitioner-frankray78-netpace`, `blog-fowler-boeckeler-tdd-in-the-agent-loop`
- **Why**: Cut to keep the page short. The supabase-versus-postgres_dba length comparison was an editorial judgment rather than a sourced finding, and the postgres_dba example made the same point as the pytest-test-categories example, which stays. The NetPace TDD example and the Thoughtworks TDD-in-the-loop counter-evidence are a debate the Verification page owns, so this page now links there instead of repeating it.
- **Prior decisions consulted**: the SWAP entry above (same revision); no conflict, these four were not replaced by a newer source.
- **Review**: upheld 2026-12-13 by gardener — the four removals carried an editorial length comparison and a TDD debate that Verification owns; `blog-fowler-boeckeler-tdd-in-the-agent-loop` is still cited there (5×) and three of the four notes are stale; the pytest-test-categories example that makes the same point stays.
