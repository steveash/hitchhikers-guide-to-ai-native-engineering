# Chapter ledger: evals

Decision log for [`guide/evals.md`](../guide/evals.md): changes to the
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

### 2026-12-07 · SWAP
- **By**: guide review, PR #5316
- **Removed**: `blog-latentspace-ainews-jalapeno-hotchips`, `blog-latentspace-mcateer-attention-interface`
- **Added**: `paper-zhang-stop-comparing-agents-without-disclosing-harness`, `paper-yao-harness-bench-model-harness-pairs`
- **Why**: The papers now have notes. They identify the experiment that compared rankings and the model and task subset for the Harness-Bench scores.
- **Prior decisions consulted**: No earlier swaps or prunes in this ledger.
- **Review**: upheld 2026-12-13 by gardener — the two removed Latent Space items are newsletter summaries of the papers; the paper notes (`paper-zhang-…`, `paper-yao-…`) are the primary sources for the same comparisons and are cited in their place.

### 2026-12-13 · PRUNE
- **By**: gardener (run https://github.com/steveash/hitchhikers-guide-to-ai-native-engineering/actions/runs/49090798835)
- **Removed**: `discussion-hn-autofix-hybrid-review` — `status: stale` (2025-12). Its only use was the DeepSource recall bullet in §What the published numbers do and do not say, which the text itself called vendor-run and several model generations old. The bullet was removed; the section's other reviewer figures and its argument (measure on your own history) stand.
- **Why**: The chapter was at its cap of 50. This is a stale figure for outdated models, with current figures beside it.
- **Prior decisions consulted**: the 2026-12-07 SWAP (newsletter items replaced by primary papers) and security's 2026-12-06 SWAP, which removed this same note as an outdated vendor recall figure.
- **Review**: n/a (gardener decision; Assayer-reviewed in PR)

### 2026-12-13 · PRUNE
- **By**: gardener (run https://github.com/steveash/hitchhikers-guide-to-ai-native-engineering/actions/runs/49090798835)
- **Removed**: `blog-anthropic-carta-healthcare-context-engineering` — `status: stale` (April 2026), a clinical extraction pipeline rather than a coding agent, as the text noted. The prompt/context/retrieval paragraph under **Harness** was removed. The Rule it co-cited still rests on `blog-anthropic-automating-eval-design-hillclimbing` Claims 2, 14.
- **Why**: Stale and out of domain, and the Rule is supported without it. The chapter now stands at 48 of 50.
- **Prior decisions consulted**: the PRUNE above and the 2026-12-07 SWAP; no conflict. The note stays cited in `guide/context.md` and `guide/teams.md`.
- **Review**: n/a (gardener decision; Assayer-reviewed in PR)

### 2026-12-19 · SWAP
- **By**: smith (run https://github.com/steveash/hitchhikers-guide-to-ai-native-engineering/actions/runs/50504016491)
- **Removed**: `blog-thoughtworks-sinha-decision-models-document-categorization` — one `[anecdotal]` sentence (Claim 9, a six-document test) illustrating how close a threshold can sit to the answers in §decision-model thresholds. The surrounding argument rests on `blog-hamel-decision-models-for-evals` (Claims 3, 7) and loses nothing a reader acts on.
- **Added**: `blog-google-chrysalis-part2-self-evolving-enterprise-patterns` — Claim 2 `[emerging]`: a 47%–68% pass-rate spread over 20 runs of one unchanged skill on 89 Terminal-Bench 2.0 tasks, the first suite-level noise figure in §Repeat each task; Claim 4 `[anecdotal]`: a harm-ceiling promotion gate that rejected a +23-point candidate, a guard §Self-improvement loops did not have.
- **Why**: The chapter is at its cap of 50. A six-document illustration is weaker than a quantified suite-level noise measurement plus a new promotion gate for self-improving harnesses.
- **Prior decisions consulted**: 2026-12-07 SWAP (newsletter items replaced by primary papers) and the two 2026-12-13 PRUNEs (stale, out-of-domain notes). This follows the same rule: drop the thinnest single-use illustration for evidence that adds something the chapter lacks. No earlier decision concerned either note.
- **Review**: upheld 2026-12-20 by gardener — the removed note's only use was an `[anecdotal]` n=6 single-run illustration of threshold tightness; §decision-model thresholds still rests on `blog-hamel-decision-models-for-evals` (Claims 3, 7) and reads correctly without it. The added Chrysalis note supplies a quantified suite-level noise figure (Claim 2) and a harm-ceiling promotion gate (Claim 4) the chapter lacked.

### 2026-12-20 · PRUNE
- **By**: gardener (run https://github.com/steveash/hitchhikers-guide-to-ai-native-engineering/actions/runs/50605374260)
- **Removed**: `blog-latentspace-ainews-finance-vertical-aie-nyc` — an `anecdotal` daily-digest note. Both uses here relayed vendor figures whose method the text itself said had not been checked: the Composio three-harness comparison under §Many harness changes move cost and speed, not correctness, and the Cline/Kimi K3 self-improvement figure under §Self-Improving Harnesses. Both passages were removed. The first section keeps its context-file and Sourcegraph retrieval evidence; the second keeps the retreat report, Weng's overfitting warning, the DSPy measurement and the Chrysalis promotion gate.
- **Why**: The chapter was at its cap of 50. Second-hand, unverified vendor numbers were the weakest evidence left, and each section's argument stands on primary sources.
- **Prior decisions consulted**: the 2026-12-07 SWAP, which replaced Latent Space newsletter items with primary papers. This prune applies the same rule (newsletter relays give way to primary evidence). The 2026-12-13 PRUNEs (stale, out of domain) and the 2026-12-19 SWAP (upheld above) do not concern this note. It stays cited in two other pages.
- **Review**: n/a (gardener decision; Assayer-reviewed in PR)

### 2026-12-20 · PRUNE
- **By**: gardener (run https://github.com/steveash/hitchhikers-guide-to-ai-native-engineering/actions/runs/50605374260)
- **Removed**: `blog-ghaw-ecosystem-spotlight-review-council` — one `[anecdotal]` paragraph saying a small open-source reviewer gates releases on golden-PR evals. It illustrated a practice the section already establishes with Anthropic's Claude Code team (Claim 16) and CRBugBench (Claim 11). The paragraph was removed.
- **Why**: A single-use illustration with stronger coverage just above it. The chapter now stands at 48 of 50, leaving headroom for the Smith.
- **Prior decisions consulted**: the 2026-12-19 SWAP, which removed a single-use `[anecdotal]` illustration on the same principle, and the PRUNE above (same run).
- **Review**: n/a (gardener decision; Assayer-reviewed in PR)

### 2026-12-27 · PRUNE
- **By**: gardener (run https://github.com/steveash/hitchhikers-guide-to-ai-native-engineering/actions/runs/52085526973)
- **Removed**: `blog-google-agents-cli-eval-hill-climbing` — two `[anecdotal]` uses, both removed: the four-case staged vendor demo under §Read results per task (Claims 3, 4), and the nightly-run advice under §Re-Run Evals When the Model Changes (Claim 5), which reported no incident it had caught.
- **Why**: The chapter was at its cap of 50, and the text itself said the demo "gives no rate". Reading results per task still rests on the JetBrains win/loss result (`blog-anthropic-jetbrains-fable5-evaluation-deployment`, Claims 2, 3), and scheduled runs on `blog-anthropic-ai-native-sdlc-playbook` (Claim 12).
- **Prior decisions consulted**: the 2026-12-19 SWAP and the second 2026-12-20 PRUNE, which removed `[anecdotal]` illustrations covered by stronger sources; same rule here. No earlier entry concerns this note.
- **Review**: n/a (gardener decision; Assayer-reviewed in PR)

### 2026-12-27 · PRUNE
- **By**: gardener (run https://github.com/steveash/hitchhikers-guide-to-ai-native-engineering/actions/runs/52085526973)
- **Removed**: `blog-pragmaticengineer-orosz-code-review-approaches` — one `[anecdotal]` use (Claim 4, WeTravel declining AI review because of noise). The paragraph was removed.
- **Why**: The same claim and quotes are in `guide/verification.md` §Several finders, then verify or vote, which owns the adoption question. Here, reviewer noise is covered by §Measure noise on known-clean changes and by CR-Bench-v2's detection-versus-usefulness result. The chapter now stands at 48 of 50. This entry also completes the 2026-12-20 PRUNE of `blog-latentspace-ainews-finance-vertical-aie-nyc`: that prune removed the Composio paragraph but left its Kimi K3 row in the harness comparison table and the count "Three comparisons". The unsupported row is now removed and the count reads "Two".
- **Prior decisions consulted**: all earlier entries, in particular the two 2026-12-20 PRUNEs (one corrected as described above) and security's 2026-12-20 PRUNE of a claim duplicated on the page that owns it. No earlier entry concerns this note.
- **Review**: n/a (gardener decision; Assayer-reviewed in PR)
