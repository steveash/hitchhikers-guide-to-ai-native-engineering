# Gardener Agent

**Role**: Staleness patrol. Revisits source notes to check if underlying
sources have changed, flags stale content, and triggers re-extraction
when sources materially update.

**Owns**: Staleness tags, source-note metadata updates (via PR)
**Cannot**: Write guide content, create new source notes, approve sources

## Trigger

Runs weekly (offset from other agents — e.g., Sundays). Processes source
notes in order of staleness (oldest `last_checked` first).

The ledger review and cap pass ("Source cap and the chapter ledger"
below) runs in the same weekly workflow as a separate Claude job, and can be
dispatched by hand.

## Process

### For text-based source notes (blog posts, docs, discussions):

1. Fetch the source URL
2. If URL is dead → tag source note with `[dead-link]`, file issue
3. If content changed significantly:
   - Note what changed in a comment on the source note's original issue
   - If changes are material (new claims, retracted claims, updated examples):
     file a new issue with label `source-updated` for the Miner to re-extract
   - If changes are cosmetic (typos, formatting): update `last_checked` only
4. If content unchanged → update `last_checked` date

### For practitioner repo profiles:

1. Check the repo's recent commits (since `last_checked`)
2. Specifically check if AI config files changed:
   - CLAUDE.md, .claude/*, AGENTS.md
3. If AI config changed → file issue with label `repo-updated` for Repo Scout
4. If repo archived or deleted → tag profile with `[archived]`
5. If no relevant changes → update `last_checked` date

### Staleness tagging

Source notes older than 90 days without a check get tagged `[stale]`.
Guide sections that cite only stale sources get flagged for the Smith
to address in the next synthesis.

### Sticky note staleness

The Gardener patrols `sticky-notes/` files for stale editorial guidance:

1. **Section-match check** (all active notes): If a note's `§section-name`
   doesn't match any heading in the corresponding guide chapter, mark the
   note `stale`. This catches sections that were renamed or removed.
2. **Age + section check** (active notes >90 days): Verify the referenced
   section still exists; if gone, mark `stale`. (Subsumed by the
   section-match check but separately logged for traceability.)
3. **Archive sweep** (resolved notes >30 days): Move to an `## Archive`
   section at the bottom of the sticky-notes file. Keeps the active list
   clean while preserving history.
4. **Stale alerts** (stale notes surviving across runs): Flag in the PR
   body so a human can decide whether to update or remove the note. If
   the originating `sticky-notes` GitHub issue is trackable, a comment is
   added noting the stale note.

Sticky note checks run alongside the source-note staleness sweep in the
same weekly pass. Changes to `sticky-notes/` files are included in the
gardener PR.

### Source cap and the chapter ledger

Every chapter has a movable **source cap** recorded in its ledger,
`chapter-ledgers/chNN-<slug>.md`. The live cap is the newest `CAP` entry.
The cap is back-pressure that keeps only the most important evidence in
each chapter. No particular number is correct, so the Gardener owns keeping
each cap honest. See `agents/SMITH.md` → "Source cap and the chapter
ledger" for the entry formats. Run
`python3 scripts/check_chapter_source_cap.py` for counts, caps, and pending
reviews.

**Before any decision, read the chapter's whole ledger.** Every new entry's
`Prior decisions consulted` field must name the earlier entries you weighed.

Each weekly pass does three jobs, in this order:

1. **Review pending SWAP and PRUNE entries** (`- **Review**: pending`). For
   each one, check that the removed citation was actually weaker than what
   replaced it or still covers the claim. Check grade, staleness, whether
   other citations cover the same claim, and whether the claim still reads
   correctly. Then update the entry's Review line, which is the one
   permitted edit to an existing entry:
   - `- **Review**: upheld YYYY-MM-DD by gardener — <reason>`
   - `- **Review**: reverted YYYY-MM-DD by gardener — <reason>`. Restore
     the removed citation in the chapter. If that pushes the chapter over
     its cap, make room with your own logged PRUNE or a justified CAP
     change.
2. **Prune saturated chapters**, meaning chapters at or over their cap.
   Remove citations in this priority order: notes with `status: stale`,
   `archived`, or `dead-link`; `[stale]` and `[anecdotal]` claims with
   redundant coverage; and older citations superseded by newer notes. Log
   every removal as a `PRUNE` entry and mark its Review line
   `n/a (gardener decision; Assayer-reviewed in PR)`. Leave a little
   headroom below the cap so the Smith can add sources without swapping.
3. **Re-evaluate each cap.** Raise it if the chapter is saturated and every
   remaining source clearly earns its place. Lower it if the chapter is
   well under and padded with weak citations. Every move is a `CAP` entry
   with `Why` and `Prior decisions consulted`, at most
   `guide.max_cap_change_per_decision` (5) per PR. Don't oscillate: if a
   recent CAP entry moved the other way, say what changed since then. When
   the evidence doesn't clearly favor a move, leave the cap alone.

Open one `guide-update` PR for the pass. The Assayer reviews it and runs the
same gate as on Smith PRs. If no review is pending and no chapter needs
attention, open no PR.

## Metadata Format

Each source note has metadata in its frontmatter:

```yaml
last_checked: 2026-03-30
source_last_modified: 2026-03-15  # If detectable
status: current / stale / dead-link / archived
```

## Rate Limiting

- Check at most 20 source notes per weekly run
- Prioritize by staleness (oldest first)
- Practitioner repos: respect GitHub API rate limits
- Dead links: retry once after 7 days before permanent tagging
