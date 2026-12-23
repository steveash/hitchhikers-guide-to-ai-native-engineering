---
source_url: https://github.github.com/gh-aw/blog/2026-12-22-agent-of-the-day/
source_type: blog-post
title: "Agent of the Day – December 22, 2026: aw-failure-investigator (steady ~8.5k tokens/run, zero write actions in sampled runs)"
author: GitHub Agentic Workflows team (gh-aw), bylined "Copilot"
date_published: 2026-12-22
date_extracted: 2026-12-23
last_checked: 2026-12-23
status: current
confidence_overall: anecdotal
issue: "#5845"
---

# Agent of the Day – December 22, 2026: aw-failure-investigator

> A first-party cost sample of a duplicate-sweeping triage workflow (five runs, ~8.5k tokens each, all green) whose own logs show no write-capable safe output executing, so the "cheap and predictable" verdict measures what checking costs, not what it accomplished.

## Source Context

- **Type**: blog-post (first-party gh-aw "Agent of the Day"; filed as `documentation`). Narrated by a fictional hospital-lab-technician persona ("Marisol Quint"), which is framing, not evidence.
- **Author credibility**: Official gh-aw blog. Run numbers, token counts and issue numbers are given and checkable in principle; not independently verified here.
- **Scope**: One workflow (`.github/workflows/aw-failure-investigator.md`), five executed runs over ~3 days plus a four-run list. It does NOT show the prompt, transcripts, issues created/closed, or any audit report.

## Extracted Claims

### Claim 1: The workflow is a narrowly-scoped duplicate sweeper with tightly capped safe outputs
- **Evidence**: Frontmatter-derived description in the post.
- **Confidence**: anecdotal (vendor-described configuration)
- **Quote**: "it can create at most two issues per run, close up to 100 duplicates (only issues carrying the"
- **Our assessment**: The post splits the rest of the sentence across inline code elements (`agentic-workflows` label, `[aw]` title prefix, update up to 10 issues, link up to 10 sub-issues). Notable design: close permissions are restricted by label and title prefix, while creation is limited to two. A useful example of asymmetric limits (many closes, few creates). The quote is the contiguous plain-text fragment.

### Claim 2: The workflow runs every 30 minutes with a 6-hour cooldown, Claude engine, and a 10,000 daily AI-credit cap
- **Evidence**: Configuration description.
- **Confidence**: anecdotal
- **Quote**: "uses the Claude engine, and is capped at 10,000 daily AI credits."
- **Our assessment**: Schedule is `every 30m`. The post does not explain how a 30-minute schedule interacts with a 6-hour cooldown (the run list shows ~30-minute spacing, so the cooldown is evidently not blocking executions). Compared with the June weekly note (6-hour schedule), the cadence appears to have changed.

### Claim 3: Five sampled runs were uniform: ~9-10 minutes, ~8.3-8.6k tokens, ~11.7-12.5 AIC, all successful
- **Evidence**: Run table (#5846, #5859, #5872, #5885, #5898).
- **Confidence**: anecdotal (log-derived, small n)
- **Quote**: "The logs returned five, and every one of them succeeded:"
- **Our assessment**: Variance is tiny (tokens 8,347-8,644). Consistent with a workflow that does the same bounded check each time. n=5 over three days is too small to call "predictable" in general, but the tightness is real in this sample.

### Claim 4: Aggregate cost of the sample is 48.4 min, 42,501 tokens, ~60.8 AIC
- **Evidence**: Summed from the table; I re-added the table values (tokens: 8,435+8,644+8,347+8,491+8,584 = 42,501).
- **Confidence**: anecdotal
- **Quote**: "Across those five runs the logs total 48.4 minutes of execution, 42,501 tokens, and about 60.8 AIC."
- **Our assessment**: Arithmetic checks out. At ~48 runs/day, ~12 AIC each implies ~580 AIC/day, well under the 10,000 daily cap; that extrapolation is ours, not the post's.

### Claim 5: No write-capable safe outputs executed in any sampled run
- **Evidence**: Observability summary, per the post.
- **Confidence**: anecdotal
- **Quote**: "The observability summary found no write-capable safe outputs executed in any of them."
- **Our assessment**: Central finding. The runs "succeeded" without closing, creating, updating or linking anything. That may be correct (nothing to dedupe) or a sign of an ineffective sweeper; the post cannot distinguish them. Run success is not outcome.

### Claim 6: Working-set measurement for the newest run: 7 model calls, 7,385 cumulative input tokens, 2,580 peak input per call
- **Evidence**: Working-set measurement for run 5898.
- **Confidence**: anecdotal
- **Quote**: "the working-set measurement shows seven model invocations, 7,385 cumulative input tokens, and a peak of 2,580 input tokens per call."
- **Our assessment**: Small, bounded context: a concrete data point for sweeper-style workflows keeping context small. Only one run measured.

### Claim 7: A later run (#5902) failed, and the post explicitly does not investigate it
- **Evidence**: Run list #5901-#5904 at ~30-minute intervals; three of four succeeded.
- **Confidence**: anecdotal
- **Quote**: "The failed run (#5902) is listed here for completeness. This post does not investigate its cause."
- **Our assessment**: The post's own subject is a failure investigator, yet it leaves a failure in its own runs uninvestigated. Because that failure is outside the five-run cost sample, the "all succeeded" figure and the "cheap and predictable" verdict apply to a selected subset (3 of 4 later runs succeeded; overall success rate across the nine listed runs is 8/9).

### Claim 8: The structured audit failed again with the OBOM checkpoint error
- **Evidence**: Author's statement of two attempts.
- **Confidence**: anecdotal
- **Quote**: "The evidence in this post comes from the run logs and the GitHub run pages, not from an audit report."
- **Our assessment**: Third consecutive Agent of the Day (12-18, 12-21, 12-22) with the same audit-tool failure, suggesting a persistent tooling fault, not per-run noise.

### Claim 9: The post's verdict is that the workflow is "cheap and predictable", while conceding the logs cannot show what it changed
- **Evidence**: Concluding section.
- **Confidence**: anecdotal (opinion)
- **Quote**: "The five logged runs executed no write-capable safe outputs, so their logs show what checking costs, not which issues it closed or opened."
- **Our assessment**: The post's candid caveat is the most useful sentence. Its verdict ("cheap and predictable, which is what a triage job should be") is supported on cost only. Do not cite as evidence of effectiveness.

### Claim 10: The workflow has an in-repo A/B experiment on report tone
- **Evidence**: References to `tone_variant` experiment, tracking issue #36105 (closed as completed), prompt change in #36108.
- **Confidence**: anecdotal
- **Quote**: "compares clinical, assertive, and narrative report tones on output efficiency and engineer engagement."
- **Our assessment**: No results are given, only that it closed. An example of tracking prompt experiments as issues; outcome not disclosed.

## Concrete Artifacts

Run table (vendor-reported, from the post):

```
Run    Created (UTC)     Duration  Tokens  AIC
#5898  2026-12-22 11:01  9.9m      8,435   12.13
#5885  2026-12-22 04:31  9.1m      8,644   12.47
#5872  2026-12-21 22:01  10.2m     8,347   11.65
#5859  2026-12-21 15:31  9.7m      8,491   12.19
#5846  2026-12-21 09:02  9.5m      8,584   12.33
Later runs: #5901 12:33 success; #5902 12:59 failure (not investigated); #5903 13:28 success; #5904 13:58 success
```

Configuration as described: `.github/workflows/aw-failure-investigator.md`; `every 30m` schedule, 6-hour cooldown; Claude engine; 10,000 daily AIC cap; safe outputs: create-issue max 2, close max 100 (label `agentic-workflows` + `[aw]` title prefix only), update max 10, link sub-issue max 10.

## Cross-References

- **Corroborates**: `blog-ghaw-agent-of-the-day-2026-12-18.md` (Claim 1: green runs without the declared deliverable; Claim 5: the audit tool failing, "inspect OBOM session checkpoint"). `blog-ghaw-agent-of-the-day-2026-12-21.md` (Claim 7: audit tool failed on all three runs).
- **Contradicts**: none filed. Not a position conflict, but a large quantitative difference with `blog-ghaw-weekly-2026-06-15.md` Claim 13, which reports ~1.57M tokens/run (4.7M/week over three runs, 16.6 minutes, 3 issues filed) for the same workflow, versus ~8.5k tokens/run here. Plausibly this reflects idle sweeps with no failures to investigate vs a busy investigation day, or workflow redesign; the sources do not say. Both are single snapshots, so no contradiction issue.
- **Extends**: `blog-ghaw-weekly-2026-06-15.md` Claim 13 (aw-failure-investigator as Agent of the Week) with a December sample showing the cheap/no-op end of its cost range, and a changed schedule (30m + cooldown vs 6h).
- **Novel**: Cost per "nothing to do" sweep for a triage agent (~8.5k tokens, ~12 AIC, ~10 min); per-call working-set numbers for it; the asymmetric safe-output limits (100 closes gated by label+prefix vs 2 creates).

## Guide Impact

- **`guide/economics.md`**: Cite as an anecdotal data point that a no-op sweep costs ~8.5k tokens/run while a busy investigation cost ~1.5M (June note), a ~180x spread for the same workflow; "predictable" holds only within a regime. Label anecdotal.
- **`guide/ref-github-agentic-workflows.md`**: Example of safe-output limits (2 creates, 100 closes scoped by label and title prefix, 10 updates, 10 sub-issues) in a sweeper.
- **`guide/verification.md` / `guide/evals.md`**: Example that run success plus cost telemetry is not outcome evidence: five green runs, zero write actions, no audit report. Pair cost dashboards with action counts.

## Extraction Notes

- Fetched raw HTML with curl and stripped tags; quotes copied from the stripped text (inline code elements split some sentences, hence the fragment quotes in Claims 1-2). No sub-pages followed; the post links only to the repo and neighbouring posts.
- Summed token column re-verified (Claim 4). Cross-reference claim numbers verified against headings: 12-18 Claims 1 and 5; weekly-2026-06-15 Claim 13 (whose own quote field is a paraphrase, so no quotes were taken from it); 12-21 Claim 7.
- Short, log-only source; confidence anecdotal.
