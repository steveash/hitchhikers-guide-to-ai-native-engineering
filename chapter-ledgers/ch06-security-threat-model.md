# Chapter ledger: 06-security-threat-model

Decision log for [`guide/06-security-threat-model.md`](../guide/06-security-threat-model.md): changes to the
chapter's **source cap**, and every citation **removed** to make room (SWAP)
or to tighten the chapter (PRUNE).

- The chapter's live cap is the `to` value of the newest `CAP` entry below.
- **Append-only.** Never edit or delete an entry; correct it with a new one.
  The single exception is the `- **Review**:` line of SWAP/PRUNE entries,
  which the Gardener updates when it reviews the decision.
- **Read the whole ledger before any cap, swap, or prune decision**, and say in
  the new entry which earlier decisions you consulted and how this one fits.
- Protocol: `agents/SMITH.md` and `agents/GARDENER.md` → "Source cap and the
  chapter ledger". Enforced by `scripts/check_chapter_source_cap.py --gate`.

## Entries

### 2026-12-05 · CAP 30 → 40
- **By**: maintainer
- **Why**: The fixed 30-source cap deadlocked synthesis: the Smith's chapter
  updates were rejected on every run from 2026-09-03 onward, and nothing
  pruned. Raised to 40 for every chapter as a temporary starting point; the
  Gardener should re-evaluate this chapter's cap on its own evidence and move
  it up or down with justification. There is no magic to any one number;
  the cap exists to apply back-pressure so the chapter keeps only its most
  important sources.
- **Prior decisions consulted**: none (first entry; the earlier 30 cap was a
  repo-wide default with no per-chapter rationale).
