---
source_url: https://github.github.com/gh-aw/blog/2026-12-02-agent-of-the-day/
source_type: blog-post
title: "Agent of the Day – December 2, 2026: Audit Workflows (1 turn, ~3M tokens, 3.08 AIC; green run flagged heavy profile)"
author: GitHub Agentic Workflows team (gh-aw), bylined "Copilot"
date_published: 2026-12-02
date_extracted: 2026-12-03
last_checked: 2026-12-03
status: current
confidence_overall: anecdotal
issue: "#5063"
---

# Agent of the Day – December 2, 2026: Audit Workflows

> A first-party single-run profile of gh-aw's own daily self-audit workflow, showing a green, single-turn, ~3M-token run that its own audit flags as heavy, plus an explicitly inconclusive single-agent vs phased-sub-agent experiment.

## Source Context

- **Type**: blog-post (first-party gh-aw "Agent of the Day", bylined "Copilot"; filed as `documentation`, triaged as text). The "Juniper Ashdown" ledger-clerk persona is framing, not evidence and is not extracted.
- **Author credibility**: Official gh-aw blog. Run IDs and discussion #83071 are cited; not independently verified here. All metrics are vendor-reported, from one run (n=1).
- **Scope**: One workflow (`.github/workflows/audit-workflows.md`), one successful run (46747159545), plus two failed runs in the window. Does NOT show the prompt, the shell commands, the per-turn breakdown, the blocked domain's name, or any applied fix. No conclusions about the `audit_decomposition` experiment.

## Extracted Claims

### Claim 1: Audit Workflows reviews the last 24 hours of runs for errors, missing tools and wasted effort
- **Evidence**: Post's description of the workflow's role; prompt not shown.
- **Confidence**: anecdotal
- **Quote**: "Audit Workflows looks back over the last 24 hours of runs, looks for errors, missing tools, and wasted effort, and writes up what it finds."
- **Our assessment**: A concrete fleet-level "auditor agent" pattern: one scheduled agent reads other agents' trails. Complements the per-run audit tooling in `docs-ghaw-audit-with-agents`.

### Claim 2: The auditor is constrained by read-only permissions, a ledger history and per-run/per-day credit caps
- **Evidence**: Workflow description in the post (config not shown).
- **Confidence**: anecdotal
- **Quote**: "Its permissions are read-only for contents, Actions, issues, and pull requests."
- **Our assessment**: Read-only scopes plus "it is capped at 1,500 AI credits per run and 10,000 per day" give two-layer containment (capability and spend). Note the observed run used 3.08 AIC, about 0.2% of the per-run cap, so the cap is a backstop rather than a tuned budget. That ratio is our arithmetic.

### Claim 3: One green scheduled run took 1 turn, 2,994,682 tokens, 3.08 AIC and 17 Action minutes with 0 errors/warnings
- **Evidence**: Run table for run 46747159545 (started 21:17 UTC, 1 Dec, scheduled, `main`, 16.0 minutes): Turns 1; Tokens 2,994,682; AIC 3.08; Action minutes 17; Errors / warnings 0 / 0; Write actions 4; created 1 discussion (#83071), 1 ledger append.
- **Confidence**: anecdotal (vendor-reported, single run)
- **Quote**: "It took 16.0 minutes and concluded successfully."
- **Our assessment**: A single "turn" carrying ~3M tokens means turn count alone is a poor cost proxy (contrast the 86-turn / 8.78M run in `blog-ghaw-agent-of-the-day-2026-11-25`, Claim 2). Tokens-per-AIC here is ~972k, versus ~35k for the 11-25 run (8,775,485 / 250.2); the gap is large enough that cached/discounted tokens probably dominate, but the post does not explain it. Our inference only; see `docs-ghaw-effective-tokens-specification`.

### Claim 4: The audit flagged its own successful run as a heavy profile, with shell-heavy tool use
- **Evidence**: Audit output as reported: one high-severity finding, two recommendations; top shell pattern repeated 10 times; largest output about 67 KB.
- **Confidence**: anecdotal
- **Quote**: "The finding was that a run of this kind consumed a heavy profile for its task."
- **Our assessment**: Another instance of "green but wasteful" (see 11-25 Claim 5, which also flagged a resource-heavy profile with 0 errors). The thresholds behind "heavy" are not given, so the finding is not reproducible from the post. Compare with the explicit numeric regression thresholds in `docs-ghaw-audit-with-agents` Claim 4.

### Claim 5: A run with 0 errors/warnings still hit a firewall block, and the audit recommended allow-listing or dropping it
- **Evidence**: "One of 100 network requests was blocked by the firewall." Domain not named.
- **Confidence**: anecdotal
- **Quote**: "One of 100 network requests was blocked by the firewall."
- **Our assessment**: Same pattern as 11-25 (blocked `clients2.google.com`): egress denials do not surface as errors in run status, so only an audit sees them. The recommendation is two-sided (add to allow-list OR confirm it can be dropped), which is the right default: do not auto-widen the allow-list.

### Claim 6: The audit recommended trimming unnecessary turns, tools and write actions
- **Evidence**: Recommendation list and "Next steps" in the post.
- **Confidence**: anecdotal
- **Quote**: "Trim unnecessary turns, tools, and writes, starting with the repeated shell commands."
- **Our assessment**: Notable that the single-turn run still has "unnecessary turns" to trim, and 4 write actions for 1 discussion plus 1 ledger append. The post does not say which writes are redundant.

### Claim 7: The workflow participates in a live decomposition experiment, and the post explicitly draws no conclusion
- **Evidence**: `audit_decomposition` setting compares single-agent analysis against phased sub-agents; primary metric is run success rate; needs at least 264 samples. The run recorded the `phased_sub_agents` variant.
- **Confidence**: anecdotal (design only; no results)
- **Quote**: "The experiment needs at least 264 samples before it can say anything, so this post draws no conclusions about either variant."
- **Our assessment**: Useful as a design example (A/B on harness structure with success rate as the metric and a stated minimum sample size). No result exists; do NOT cite this run's profile as evidence for or against phased sub-agents. One datapoint was in the `phased_sub_agents` arm and was a single-turn, ~3M-token run, which the post does not interpret.

### Claim 8: Two earlier scheduled runs in the window failed; only one was audited
- **Evidence**: Run 46514432674 failed 30 Nov after 1.7 min (one finding: workflow failure; review error logs). Run 46310825777 failed 29 Nov after 13.7 min, not audited.
- **Confidence**: anecdotal
- **Quote**: "We did not audit that run, so this post cannot say why it failed."
- **Our assessment**: Honest limit. Two of three runs failed in the window, so the "successful run" is the survivor; reading its profile as typical would be selection bias. Failure causes unknown.

### Claim 9: A run can succeed and still be expensive; read the numbers next to the output
- **Evidence**: The post's lesson, based on this single run.
- **Confidence**: anecdotal
- **Quote**: "a run can succeed and still be expensive for the work it does."
- **Our assessment**: Plausible and consistent with the series, but supported by n=1 and by a self-referential audit (the auditor auditing itself).

### Claim 10: Workflow spotlight selection requires runs in a short log window
- **Evidence**: Six never-featured workflows had no runs in the logs tool's three-day window, so Audit Workflows was chosen.
- **Confidence**: anecdotal
- **Quote**: "Audit Workflows had three runs in the same window, one of them successful, so it was the first candidate with real evidence."
- **Our assessment**: Matches the evidence-first selection in 11-25 Claim 8. Process detail, low guide value.

## Concrete Artifacts

```
Source: gh-aw blog, Agent of the Day – December 2, 2026 (run table)
Run 46747159545, scheduled, main, 21:17 UTC 1 Dec 2026, 16.0 min
Turns                 1
Tokens                2,994,682
AI credits (AIC)      3.08
Action minutes        17
Errors / warnings     0 / 0
Write actions         4
Created items         1 discussion (#83071), 1 ledger append

Audit: 1 high-severity finding (heavy profile), 2 recommendations
Top shell pattern x10; largest output ~67 KB; 1 of 100 network requests blocked
Guardrails: read-only contents/Actions/issues/PRs; 1,500 AIC/run, 10,000 AIC/day
Experiment: audit_decomposition (single-agent vs phased sub-agents), metric: run success rate, >=264 samples
Earlier runs: 46514432674 (failed 30 Nov, 1.7 min), 46310825777 (failed 29 Nov, 13.7 min, unaudited)
```

## Cross-References

- **Corroborates**: `blog-ghaw-agent-of-the-day-2026-11-25` Claim 5 (green run, resource-heavy profile, blocked-domain finding with 0 errors) and its Claim 2 (cost profile of a green run). `docs-ghaw-audit-with-agents` Claim 8 (each audit workflow gets only the write permission it needs) is consistent with the read-only grants here.
- **Contradicts**: None found. The high-tokens/1-turn profile differs from the 86-turn profile in 11-25, but that is a different workflow, not a conflicting claim.
- **Extends**: `docs-ghaw-audit-with-agents` (Claim 4 regression thresholds; this shows an auditor in production without stated thresholds). `docs-ghaw-effective-tokens-specification` and `docs-ghaw-measuring-impact` for AIC/token accounting. `blog-ghaw-agent-of-the-day-2026-09-10` references Audit Workflows (not re-read in detail for this note).
- **Novel**: A concrete single-turn high-token run profile (turn count is not a cost proxy); an auditor with per-run and per-day AIC caps; a pre-declared harness A/B (single-agent vs phased sub-agents) with a minimum sample size and no result yet.

## Guide Impact

- **Chapter 03 (verification)**: If the guide cites green status as evidence of success, add this run as a second example (with 11-25) that audits surface cost and egress findings status hides. Keep the n=1, vendor-reported caveat.
- **Chapter 02 (harness design)**: The `audit_decomposition` setup is an example of how to design a decomposition experiment (metric, minimum samples). Do not cite any outcome; none exists.
- **Cost/observability material**: Caution against using turn count as the cost metric; this run had 1 turn and ~3M tokens.

## Extraction Notes

- Fetched raw HTML of the post and read it fully (short post). Quotes copied from the page text. Did not follow linked sub-pages; the cross-referenced run pages are not part of the source.
- Existing-note claim numbers were checked against the headings in `blog-ghaw-agent-of-the-day-2026-11-25.md` and `docs-ghaw-audit-with-agents.md`. Claim 8 of the latter was cited from its heading; its content was not re-read in full.
- No contradiction issue filed.
