# Chapter ledger: no-longer-recommended

Decision log for [`guide/no-longer-recommended.md`](../guide/no-longer-recommended.md): changes to the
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

This page was created on 2026-12-06, in the content revision that followed the
guide's reorganization from seven numbered chapters into the current layout
(see `docs/GUIDE-STRUCTURE.md`). It is a log of withdrawn advice and had no
earlier text, so no citation existed to add or remove before this ledger. The
page starts at the default cap; treat that as provisional. Entries on the page
are never deleted, so a SWAP or PRUNE recorded here changes which source an
entry cites and does not remove the entry.

## Entries

_None yet._
