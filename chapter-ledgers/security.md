# Chapter ledger: security

Decision log for [`guide/security.md`](../guide/security.md): changes to the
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
- **Removed**: `discussion-hn-autofix-hybrid-review`
- **Added**: `blog-cursor-rollouts-security-reviewer`
- **Why**: The removed note (status stale, published 2025-12) supplied one vendor-run recall figure for a model generation that is no longer current, as the argument for a dedicated security reviewer; the pointer that located it in the verification chapter was also broken. The point now rests on Cursor's 2026-09 description of its shipped security reviewer, with the text saying that neither Cursor source publishes a detection rate.
- **Prior decisions consulted**: none (first entry)
- **Review**: upheld 2026-12-13 by gardener — `discussion-hn-autofix-hybrid-review` is stale (2025-12) and gave one vendor-run recall figure for an outdated model generation; the shipped Cursor reviewer note (2026-09, current) supports the dedicated-reviewer point and the text states that no detection rate is published.

### 2026-12-08 · SWAP
- **By**: smith (run https://github.com/steveash/hitchhikers-guide-to-ai-native-engineering/actions/runs/48062890143)
- **Removed**: `failure-alex000kim-claudecode-source-leak` — the weakest citation in the chapter: the note has `status: stale`, its one use here was graded `[stale]`, and it described internal shell-checking code from a March 2026 source-map leak rather than a published behavior.
- **Added**: `failure-cursor-allowlist-env-var-bypass-cve-2026-22708` — a vendor advisory (CVE-2026-22708, `settled`) with reproducible proofs of concept showing a command allowlist bypassed through shell built-ins and environment variables, plus the vendor's fail-closed fix.
- **Why**: Both illustrate why a command allowlist is not a boundary in §Shell execution attack surface. The new source makes the point with a dated, patched, in-product failure, and it supports the Rule's added clause (approve anything the parser cannot classify). This PR also adds `failure-csa-instruction-file-poisoning`, `failure-tenable-miasma-developer-credential-economy` and `failure-wiz-black-october-ai-developer-platforms`; with the swap the chapter lands exactly on its cap of 50 (47 − 1 + 4) without a CAP change.
- **Prior decisions consulted**: the 2026-12-06 SWAP (maintainer), which replaced a stale single-figure source with a current first-party one. This swap follows the same rule: a stale citation gives way to newer, stronger evidence for the same point.
- **Review**: upheld 2026-12-13 by gardener — the removed note is stale and described leaked internal code; CVE-2026-22708 is a `settled`, dated vendor advisory making the same allowlist-is-not-a-boundary point, consistent with the 2026-12-06 SWAP's rule.

### 2026-12-20 · PRUNE
- **By**: gardener (run https://github.com/steveash/hitchhikers-guide-to-ai-native-engineering/actions/runs/50605374260)
- **Removed**: `blog-ghaw-weekly-2026-11-30` — one use, Claim 4, stating gh-aw's version-specific fork and `pull_request_target` defaults. `guide/ref-github-agentic-workflows.md` cites the same claim (with Claims 1, 5, 6) in §Security defaults and their limits, where tool-version facts belong per `agents/SMITH.md` → "Where material belongs". The sentence was replaced by a pointer to that section; the chapter's Rule rests on the GitHub changelog, not on this note.
- **Why**: The chapter was at its cap of 50 and had never been pruned. A tool-specific fact duplicated on the tool page is the most redundant citation in the chapter.
- **Prior decisions consulted**: the 2026-12-06 and 2026-12-08 SWAPs (both upheld), which removed stale notes for stronger ones. The chapter's two stale notes (`blog-cursor-security-agents`, `blog-anthropic-ai-accelerated-offense`) were kept for now: each is the only support for material the chapter relies on (the shadow → inform → gate rollout and the dated offense forecast that opens §Why offense got cheaper). Removing them would require restructuring, not minimal rewording.
- **Review**: n/a (gardener decision; Assayer-reviewed in PR)

### 2026-12-20 · PRUNE
- **By**: gardener (run https://github.com/steveash/hitchhikers-guide-to-ai-native-engineering/actions/runs/50605374260)
- **Removed**: `docs-ghaw-connector-specification` — one use, Claim 4, a draft-spec restatement for an experimental feature (as the text said). It sat after the Prakash example (`blog-fowler-prakash-long-horizon-agents-durable-execution`, Claim 12), which already supports "authority comes from who sent something, never from what the agent read". The same claim is cited on the gh-aw tool page under Connectors. The sentence was removed.
- **Why**: Redundant echo of a point already supported, duplicated on the tool page. The chapter now stands at 48 of 50.
- **Prior decisions consulted**: the PRUNE above (same run) and the two earlier SWAPs; consistent with them.
- **Review**: n/a (gardener decision; Assayer-reviewed in PR)
