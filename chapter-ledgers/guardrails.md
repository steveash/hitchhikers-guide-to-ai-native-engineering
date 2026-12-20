# Chapter ledger: guardrails

Decision log for [`guide/guardrails.md`](../guide/guardrails.md): changes to the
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

_None yet._

### 2026-12-13 · PRUNE
- **By**: gardener (run https://github.com/steveash/hitchhikers-guide-to-ai-native-engineering/actions/runs/49090798835)
- **Removed**: `failure-claudemd-ignored-compaction` — `status: stale`, community reports from 2025-09 to 2026-03; each of its five uses was graded `[stale]`. The layer table and the prose-versus-enforcement passages already rest on `blog-anthropic-enterprise-guide-securing-coding-agents` and `blog-anthropic-steering-claude-code-mechanisms` (current, first-party), and `failure-hooks-enforcement-2k` still carries the practitioner evidence. The "hooks that block vs hooks that advise" sentence in §Hooks was dropped; the closing anti-pattern Rule now cites steering Claim 13, which this chapter already quotes for the same point.
- **Why**: The chapter was at its cap of 50. This was the stale citation with the most redundant coverage.
- **Prior decisions consulted**: none in this ledger. Consistent with the context and teams PRUNEs (2026-12-06), which moved this note's enforcement material here; Guardrails keeps `failure-hooks-enforcement-2k` as the practitioner source for it.
- **Review**: n/a (gardener decision; Assayer-reviewed in PR)

### 2026-12-13 · PRUNE
- **By**: gardener (run https://github.com/steveash/hitchhikers-guide-to-ai-native-engineering/actions/runs/49090798835)
- **Removed**: `blog-addyosmani-code-agent-orchestra` — `status: stale` March 2026 roundup cited through a second-hand "Linked Source" for the always/ask-first/never tiers. The attribution sentence ("GitHub's analysis of more than 2,500 agent configuration files") was dropped. The third-tier sentence is now marked `[editorial]`; the ask tier itself is backed by the allow/ask/deny section and the enterprise guide's Claim 8 test in the next paragraph.
- **Why**: Stale and second-hand, with the substance covered by current first-party sources in the same section.
- **Prior decisions consulted**: the 2026-12-06 SWAPs in principles, interactive-sessions, teams and verification each removed this roundup for the same reason (stale, second-hand). This prune applies that precedent here.
- **Review**: n/a (gardener decision; Assayer-reviewed in PR)

### 2026-12-13 · PRUNE
- **By**: gardener (run https://github.com/steveash/hitchhikers-guide-to-ai-native-engineering/actions/runs/49090798835)
- **Removed**: `blog-anthropic-claude-code-auto-mode` — `status: stale`, March 2026 launch post. Its only use was the launch-time 17% miss figure on 52 actions. It is superseded by the August 2026 controlled-study figures (enterprise guide, Claim 7) in the same paragraph, and by the independent break the text already points to (`blog-simonwillison-breaking-auto-mode`).
- **Why**: Stale numbers for an earlier version of the same classifier, with current and independent evidence alongside. The chapter now stands at 47 of 50, leaving headroom for the Smith.
- **Prior decisions consulted**: the two PRUNEs above (same run).
- **Review**: n/a (gardener decision; Assayer-reviewed in PR)

### 2026-12-20 · PRUNE
- **By**: gardener (run https://github.com/steveash/hitchhikers-guide-to-ai-native-engineering/actions/runs/50605374260)
- **Removed**: `blog-ghuntley-answer-to-ai-is-engineering` — one `[anecdotal]` quote ("remove its ability to do it") opening §Least Agency. It made the same point as the Thoughtworks quote that follows (`blog-thoughtworks-nandyala-pani-engineering-the-harness`, Claim 5), which now supports the section's opening sentence alone.
- **Why**: The chapter was at its cap of 50 again. This was an anecdotal duplicate of a stronger citation in the next sentence.
- **Prior decisions consulted**: the three 2026-12-13 PRUNEs (stale notes with redundant coverage). That run kept `failure-hooks-enforcement-2k` as the practitioner source for enforcement, and it is kept again: it carries the only measured compliance figure (about 60% to over 90%). The stale March 2026 practitioner profiles (Sentry, tin, NetPace and others) were also left in place. They are the only support for §Three permission setups from real repos, which already flags their age, and removing them would mean restructuring, not minimal rewording.
- **Review**: n/a (gardener decision; Assayer-reviewed in PR)

### 2026-12-20 · PRUNE
- **By**: gardener (run https://github.com/steveash/hitchhikers-guide-to-ai-native-engineering/actions/runs/50605374260)
- **Removed**: `blog-anthropic-llms-secure-source-code` — one `[anecdotal]` use (Claim 3), a cross-reference paragraph pointing to the same incident in `guide/security.md`, which cites this note nine times. The finding it echoed is already carried here by the Meta Muse Spark report and Anthropic's own assessment of its four evaluation incidents, cited in the adjacent sentences. The paragraph was removed.
- **Why**: A duplicate of evidence another chapter owns, with the point covered here. The chapter now stands at 48 of 50, leaving headroom for the Smith.
- **Prior decisions consulted**: the PRUNE above (same run) and the 2026-12-13 PRUNEs; consistent with them.
- **Review**: n/a (gardener decision; Assayer-reviewed in PR)
