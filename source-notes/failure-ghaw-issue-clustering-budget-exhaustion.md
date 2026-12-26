---
source_url: https://github.github.com/gh-aw/blog/2026-12-25-agent-of-the-day/
source_type: failure-report
title: "Agent of the Day – December 25, 2026: AW Essential Issue Clustering (three failed scheduled runs, two at the 500-invocation budget)"
author: GitHub Agentic Workflows team (gh-aw), bylined "Copilot"
date_published: 2026-12-25
date_extracted: 2026-12-26
last_checked: 2026-12-26
status: current
confidence_overall: anecdotal
issue: "#5894"
---

# Agent of the Day – December 25, 2026: AW Essential Issue Clustering

> A first-party log-based failure sample: a scheduled gh-aw clustering workflow failed three runs in a row (two by exhausting a 500 LLM-invocation budget, one by an agent API error), with zero safe outputs and a reported rebuild factor of ~19.4, and the post asks whether the budget still fits the workload.

## Source Context

- **Type**: failure-report (official gh-aw blog, "Agent of the Day" series).
- **Author credibility**: Official gh-aw blog; run IDs and counts are checkable in principle but not independently verified here. The post admits the structured audit endpoint failed, so evidence is run logs and summaries only.
- **Scope**: One workflow (`aw-issue-clustering`), three runs (Dec 23-25). No prompt, transcripts, error text, or audit report. Root cause of the Dec 23 API error is not given.

## Extracted Claims

### Claim 1: Three consecutive scheduled runs failed, none cleanly
- **Evidence**: Run list with turns, duration, tokens (Dec 23: 9 turns/8.0 min/~26k tokens; Dec 24: 34 turns/31.3 min/~1.44M tokens; Dec 25: 37 turns/34.5 min/~1.50M tokens).
- **Confidence**: anecdotal (vendor logs, n=3)
- **Quote**: "Three scheduled runs landed in the last three days, and none finished cleanly:"
- **Our assessment**: Two runs consumed ~1.5M tokens each and produced nothing, a cost-with-no-output failure pattern. Failure on three consecutive days suggests a systemic fit problem rather than transient noise, though the Dec 23 failure is a different mode.

### Claim 2: Two runs exceeded or hit the LLM invocation budget of 500
- **Evidence**: Invocation counts reported for Dec 24 and Dec 25 runs.
- **Confidence**: anecdotal
- **Quote**: "It exceeded the limit with 506 LLM invocations against a budget of 500."
- **Our assessment**: A hard invocation cap works as a runaway guardrail, but here it fires on a workload that routinely reaches it. Note 506 > 500: the cap is enforced approximately (overshoot by a few calls), not exactly. The Dec 25 run "stopped at 504 of 500 allowed LLM invocations" per the post.

### Claim 3: The Dec 23 run ended on an agent API error after 9 turns
- **Evidence**: Run summary.
- **Confidence**: anecdotal
- **Quote**: "Run 51268536777 on December 23 used 9 turns over 8.0 minutes and about 26k tokens before an agent API error stopped it."
- **Our assessment**: A distinct failure mode (infrastructure/API) from budget exhaustion. The post gives no error message or cause, so we cannot judge whether it is related. Do not merge into the budget story.

### Claim 4: Zero safe outputs across the three runs; aggregate 80 turns, ~2.97M tokens, 6 errors
- **Evidence**: Log summary.
- **Confidence**: anecdotal
- **Quote**: "Across the three runs, the logs record 80 turns, about 2.97M tokens, and 6 errors, with zero safe outputs."
- **Our assessment**: Turn sum checks (9+34+37=80); token sum approx (0.026+1.44+1.50 ≈ 2.97M). The "6 errors" are not broken down.

### Claim 5: Rebuild factor ~19.4 on the Dec 25 run suggests most spend went to rebuilding context
- **Evidence**: Working-set metrics for the run. "Rebuild factor" is undefined in the post.
- **Confidence**: anecdotal (author's inference from an undefined metric)
- **Quote**: "report a rebuild factor of about 19.4 across 504 invocations, which suggests most of the spend went into rebuilding context."
- **Our assessment**: Interesting, ~10x the ~2.0 reported for the Auditor in the 12-24 note, but the metric is unexplained, so treat the interpretation as hypothesis. ~1.5M tokens over 504 calls is ~3k tokens/call average, which fits many small calls rather than a few huge contexts; this is our arithmetic, not the post's.

### Claim 6: The failure boundary is the "Execute GitHub Copilot CLI" step; the conclusion job records the aftermath
- **Evidence**: Step-level log observation.
- **Confidence**: anecdotal
- **Quote**: "The failure boundary is the “Execute GitHub Copilot CLI” step in the agent job."
- **Our assessment**: Useful for debugging: the budget stop is inside the agent step, handled afterwards by the "Handle agent failure" step. Contained blast radius, since downstream write jobs did not run.

### Claim 7: Write permissions existed downstream, but they were not exercised on failure
- **Evidence**: Permission description plus observed job outcomes.
- **Confidence**: anecdotal
- **Quote**: "The agent’s GitHub proxy is read-only, but the cleanup job has issue write permission and the publishing job has issue and discussion write permissions; scheduled runs are not staged."
- **Our assessment**: Separating a read-only agent from write-capable later jobs is the pattern; on failure the post says cleanup closed no sources and publishing was skipped, so failure fails safe. The point to note is that scheduled runs are not staged, so a successful run would write live.

### Claim 8: Clustering needs enough turn headroom; a mid-stream budget stop leaves no output
- **Evidence**: Author's analysis (opinion).
- **Confidence**: anecdotal
- **Quote**: "When the budget runs out midstream, the ranked list never gets written, and the operator is left with the same pile they started with."
- **Our assessment**: All-or-nothing output is the real design flaw: ~3M tokens spent with nothing persisted.

### Claim 9: Open question: does the budget still match volume; would a partial-queue checkpoint help?
- **Evidence**: Posed as a question to maintainers, not a finding.
- **Confidence**: anecdotal
- **Quote**: "A checkpoint that saves a partial queue before the final ranking would also protect the work already done."
- **Our assessment**: Reasonable mitigation (incremental/partial safe outputs), untested here. Alternatives not discussed in the post: raising the cap, batching/sharding the input, or reading less per run.

### Claim 10: The structured audit endpoint failed on every attempt, so the post rests on logs
- **Evidence**: Author's statement.
- **Confidence**: anecdotal
- **Quote**: "The structured audit endpoint returned an internal checkpoint error on every attempt, so this post relies on the run logs and their summaries."
- **Our assessment**: Continues the audit-tool failure noted in the 12-24 note (Claim 7). Consequently the cause of the high call count (loop, many issues, retries) is not established.

### Claim 11: A staged manual-dispatch input previews output without changing issues, labels, or discussions
- **Evidence**: Usage note.
- **Confidence**: anecdotal
- **Quote**: "This workflow accepts a staged input on manual dispatch."
- **Our assessment**: A good dry-run pattern for testing budget changes safely.

## Concrete Artifacts

```
Source: gh-aw blog 2026-12-25 (vendor-reported)
Workflow: aw-issue-clustering (Copilot engine, claude-haiku-5.5, read-only GitHub proxy)
Run 51268536777  Dec 23  9 turns   8.0 min   ~26k tokens   agent API error
Run 51529029881  Dec 24  34 turns  31.3 min  ~1.44M tokens 506/500 LLM invocations
Run 51741632724  Dec 25  37 turns  34.5 min  ~1.50M tokens 504/500, rebuild factor ~19.4
Totals: 80 turns, ~2.97M tokens, 6 errors, 0 safe outputs
Failure step: "Execute GitHub Copilot CLI" (agent job); "Handle agent failure" (conclusion job)
```

Failure-report fields:
- **Attempted**: scheduled issue/discussion clustering producing a ranked assignment queue.
- **Went wrong**: invocation budget exhausted twice; one API error; nothing published.
- **Root cause (author)**: not established; the post suggests the budget may no longer match issue volume and context is rebuilt heavily.
- **Recovery**: none yet; checkpointing proposed.
- **Our take**: a real design limitation (unbounded input vs fixed budget, all-or-nothing output), not user error; the Dec 23 error is unexplained.

## Cross-References

- **Corroborates**: `blog-ghaw-agent-of-the-day-2026-12-24.md` Claim 7 (audit tool failing, post rests on logs) and Claim 5 (logs show cost, not outcome); zero safe outputs matches its Claim 4.
- **Contradicts**: none filed.
- **Extends**: `blog-ghaw-agent-of-the-day-2026-12-24.md` Claim 6 (rebuild factor ~2.0) with a ~19.4 data point; `blog-ghaw-agent-of-the-day-2026-12-22.md` (sweeper cost and permissions) with a failing, budget-capped workflow instead of a cheap successful one.
- **Novel**: Concrete invocation-cap exhaustion (506/500, 504/500) with cap overshoot, a failure with ~1.5M tokens of wasted spend, and the partial-checkpoint proposal.

## Guide Impact

- **`guide/economics.md`**: Anecdotal example of a capped workflow burning ~1.5M tokens per run with no output; supports pairing budget caps with partial-result persistence.
- **`guide/guardrails.md`**: Invocation limit as a stop boundary that fails safe (downstream writers skipped) but is approximate (overshoot by 4-6).
- **`guide/context.md`**: Rebuild factor ~19.4 as a hypothesis for context rebuild cost; flag that the metric is undefined in the source.
- **`guide/ref-github-agentic-workflows.md`**: Read-only agent plus write-capable downstream jobs, staged dry-run input, scheduled runs not staged.

## Extraction Notes

- Fetched raw HTML with curl and stripped tags; quotes copied from the stripped text (curly quotes around "Execute GitHub Copilot CLI" preserved). Claim 11's quote is a fragment of a longer sentence.
- No sub-pages followed (links lead to the repo and neighbouring posts). Cross-reference claim numbers verified against the 12-24 note headings; the 12-22 note is cited at note level only.
- Short, log-only source; confidence anecdotal.
