# Chapter ledger: verification

Decision log for [`guide/verification.md`](../guide/verification.md): changes to the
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
- **Removed**: `blog-addyosmani-code-agent-orchestra`, `blog-faros-claude-code-roi`, `paper-miller-speed-cost-quality`, `blog-bvp-shopify-ai-playbook`, `research-anthropic-ai-transforming-work`, `blog-pauldix-end-of-programming`, `blog-cursor-coinbase-agent-first-adoption`
- **Added**: `blog-claude-dev-claude-code-team-code-review`, `blog-addyosmani-agentic-code-review`, `blog-addyosmani-agentic-code-quality`, `blog-fowler-fragments-2026-08-24`, `blog-pragmaticengineer-orosz-gill-software-factories-code-review`, `blog-pragmaticengineer-kakkar-two-eras-of-shipping`, `blog-pragmaticengineer-orosz-inside-ramps-ai-transformation`, `blog-pragmaticengineer-orosz-state-of-tech-industry-2026`, `blog-pragmaticengineer-orosz-essay-challenge-category-winners-part1`, `blog-anthropic-introducing-claude-ship`, `blog-ghaw-ecosystem-spotlight-factory`, `blog-thoughtworks-nandyala-pani-bounded-context-bounded-attention`
- **Why**: The review-is-the-bottleneck thesis and the review sections rested on IDE-era and early-2026 evidence (Miller's 2025 Cursor study, the Faros two-team comparison, the stale Osmani roundup, Shopify's April 2026 no-autonomous-merge policy, 2025 Anthropic usage data, and two single-author accounts). They are replaced by dated 2026-H2 accounts of the same points: review volume under agent output, multi-finder review with a verify step, approval tiered by risk, and a cap on review-and-fix rounds. The Shopify and Anthropic-usage citations supported advice this revision reverses (hold per-PR review depth for every change), so they were not kept as counter-evidence under a stale grade; the tier section carries its own counter-evidence from current notes.
- **Prior decisions consulted**: none (first entry)
- **Review**: upheld 2026-12-13 by gardener — five of the seven removed notes are stale or pre-2026-H2; the two current ones (`blog-pauldix-end-of-programming`, Coinbase) were single-author or anecdotal accounts, and Coinbase stays cited in Economics and Teams. All twelve added notes are current and cited in the chapter.

### 2026-12-06 · SWAP
- **By**: maintainer (2026-12 content revision)
- **Removed**: `blog-latentspace-ainews-jalapeno-hotchips`, `practitioner-dadlerj-tin`
- **Added**: `blog-anthropic-steering-claude-code-mechanisms`
- **Why**: "The compaction failure mode" claimed that instruction-file rules are summarized away on compaction and prescribed a session-start re-injection recipe, citing a newsletter item and one practitioner repo (stale). The vendor's own description of which instructions survive compaction contradicts the blanket claim, so the subsection now cites that note and states only the durable point: enforce a rule with a blocking hook, not with the agent's memory of the rule. The tin hook configuration is already cited in Guardrails, which owns hook mechanisms.
- **Prior decisions consulted**: the SWAP entry above (same revision); no conflict, different section and different sources.
- **Review**: upheld 2026-12-13 by gardener — the removed newsletter item and stale repo backed a blanket claim that the vendor's own description contradicts; `blog-anthropic-steering-claude-code-mechanisms` is current and cited, and tin's hook configuration remains in Guardrails.

### 2026-12-06 · PRUNE
- **By**: maintainer (2026-12 content revision)
- **Removed**: `paper-gloaguen-agentsmd-effectiveness`, `practitioner-supabase-supabase-js`, `discussion-hn-airun-executable-markdown`, `blog-ghaw-agent-of-the-day-2026-08-28`
- **Why**: Cut with the material they supported, not replaced. The "Quality Gates Framework" section (Gloaguen) repeated what Harness and Guardrails own. The supabase-js citation backed only a count of repos with CI checks that was dropped when the two CI sections were merged. The trust-degradation failure mode (airun, stale) and the memory-currency case (gh-aw 2026-08-28) are not about verifying a change, so they were removed when "Known Verification Failure Modes" was cut from eight to five; both are offered to other pages in the revision report.
- **Prior decisions consulted**: the two SWAP entries above (same revision); no conflict. Net effect of the three entries plus additions for new material (`blog-fowler-vaccari-tests-as-data`, `blog-ghaw-agent-of-the-day-2026-08-25`, `blog-ghaw-agent-of-the-day-2026-11-24`): 34 distinct sources before by the gate's count, 38 after, cap 40.
- **Review**: upheld 2026-12-13 by gardener — each removal went with the material it supported; three of the four notes are stale, and the material is covered by Harness and Guardrails or was outside this page's scope.

### 2026-12-13 · PRUNE
- **By**: gardener (run https://github.com/steveash/hitchhikers-guide-to-ai-native-engineering/actions/runs/49090798835)
- **Removed**: `failure-claudemd-ignored-compaction` — `status: stale`. In Layer 2 the practitioner quote ("Claude occasionally still ignores hooks") was dropped; the block-versus-advise distinction is carried by `blog-anthropic-steering-claude-code-mechanisms` Claim 8, cited in the next sentence. In §The compaction failure mode, `failure-hooks-enforcement-2k` Lesson 2 (three independent reports) still supports the sentence, now dated "March 2026".
- **Why**: The chapter was at its cap of 50, and this note's two uses were both redundant with sources that remain.
- **Prior decisions consulted**: the 2026-12-06 SWAP that rewrote the compaction subsection around the vendor's description; this prune finishes that move. Same note pruned from Guardrails in this run.
- **Review**: n/a (gardener decision; Assayer-reviewed in PR)

### 2026-12-13 · PRUNE
- **By**: gardener (run https://github.com/steveash/hitchhikers-guide-to-ai-native-engineering/actions/runs/49090798835)
- **Removed**: `discussion-hn-autofix-hybrid-review` — `status: stale` (2025-12), one vendor-run recall figure on models several generations old. The "run static analysis first" bullet it alone supported was removed, and "five ways" became "four ways".
- **Why**: Stale single-source advice with no current corroboration in this chapter.
- **Prior decisions consulted**: security's 2026-12-06 SWAP removed this note for the same reason (outdated vendor-run recall figure); this entry applies the same judgment here. Pruned from Evals in this run as well.
- **Review**: n/a (gardener decision; Assayer-reviewed in PR)

### 2026-12-13 · PRUNE
- **By**: gardener (run https://github.com/steveash/hitchhikers-guide-to-ai-native-engineering/actions/runs/49090798835)
- **Removed**: `failure-htdt-godogen-game-generation` — `status: stale` March 2026 single-pipeline anecdote illustrating a judge that sees running output. Ramp's current account (`blog-pragmaticengineer-orosz-inside-ramps-ai-transformation`, Claim 5) makes the same point in the same bullet, which now leads with it.
- **Why**: Redundant with a current source. The chapter now stands at 47 of 50.
- **Prior decisions consulted**: the two PRUNEs above (same run) and the 2026-12-06 entries. The stale practitioner profiles in Layer 3 and the Sentry review-skepticism example were kept because no other citation covers them.
- **Review**: n/a (gardener decision; Assayer-reviewed in PR)

### 2026-12-27 · PRUNE
- **By**: gardener (run https://github.com/steveash/hitchhikers-guide-to-ai-native-engineering/actions/runs/52085526973)
- **Removed**: `practitioner-mikelane-pytest-test-categories` — its one use here was graded `[stale]`: an example of pre-commit linting in an ~8-star repository, under Layer 1. The example was dropped; the general sentence it illustrated stays, now marked `[editorial]`.
- **Why**: The chapter was at its cap of 50. The layer's Rule rests on `blog-anthropic-steering-claude-code-mechanisms` (Claim 14), and its account of a working gate on Ramp's (`blog-pragmaticengineer-orosz-inside-ramps-ai-transformation`, Claim 4), so a stale small-repository example adds nothing a reader acts on. The note stays cited in other pages.
- **Prior decisions consulted**: all 2026-12-06 entries and the three 2026-12-13 PRUNEs. The last of those kept the stale profiles in Layer 3 and the Sentry example for lack of other coverage; it did not mention this Layer 1 profile.
- **Review**: n/a (gardener decision; Assayer-reviewed in PR)

### 2026-12-27 · PRUNE
- **By**: gardener (run https://github.com/steveash/hitchhikers-guide-to-ai-native-engineering/actions/runs/52085526973)
- **Removed**: `practitioner-frankray78-netpace` — `status: stale`, one use: a weekly CodeQL scan in a ~10-star repository, under Layer 3. The sentence was removed, and "security scans" came out of the CI row of the summary table because nothing else in the chapter supported it.
- **Why**: The next-weakest stale citation. The Layer 3 argument (CI runs more than local hooks do) keeps the `postgres_dba` version matrix as its example. The chapter now stands at 48 of 50.
- **Prior decisions consulted**: the 2026-12-13 PRUNE that kept the Layer 3 profiles "because no other citation covers them". This entry departs from it for NetPace only: the chapter is back at its cap, and the claim was an aside, so it was dropped rather than left unsupported. `practitioner-nikolays-postgres-dba` and `practitioner-getsentry-sentry` stay for the reason given then.
- **Review**: n/a (gardener decision; Assayer-reviewed in PR)
