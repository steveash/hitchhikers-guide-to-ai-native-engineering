---
source_url: https://github.github.com/gh-aw/blog/2026-12-29-agent-of-the-day/
source_type: blog-post
title: "Agent of the Day – December 29, 2026: Blog Auditor (three of five scheduled runs failed with driver_exit)"
author: GitHub Agentic Workflows team (gh-aw), bylined "Copilot"
date_published: 2026-12-29
date_extracted: 2026-12-30
last_checked: 2026-12-30
status: current
confidence_overall: anecdotal
issue: "#5941"
---

# Agent of the Day – December 29, 2026: Blog Auditor

> A vendor-reported, checkable run table showing a weekly scheduled agent failing 3 of 5 runs in one `driver_exit` cluster, with candid disclosure that the logs name no root cause, the audit endpoint failed, trace and safe-output records disagree, and an A/B experiment cannot be judged.

## Source Context

- **Type**: blog-post (first-party gh-aw "Agent of the Day" spotlight, bylined "Copilot"). Submitted as `documentation`, but it is a dated blog post.
- **Author credibility**: Official gh-aw blog; run IDs and discussion numbers are given so figures are checkable in principle. The narrator ("Juniper Hale-Okafor") is explicitly fictional. The post is candid about what the logs do not show.
- **Scope**: One workflow (`blog-auditor`, weekly, Claude engine with `claude-sonnet-5-5`, read-only permissions), five weekly runs from Nov 25 to Dec 23, 2026. It does NOT give a root cause, the prompt, which experiment variant each run used, or what the audit found. The "Try it yourself" section only links to `github/gh-aw`; no sub-pages were followed.

## Extracted Claims

### Claim 1: Three of the last five scheduled Blog Auditor runs failed, all in the same failure cluster
- **Evidence**: Five-run list with run IDs, dates, durations and token counts (see Concrete Artifacts).
- **Confidence**: anecdotal (vendor-reported, n=5)
- **Quote**: "Three of its last five scheduled runs failed in the same place, and the two that finished each published a discussion."
- **Our assessment**: A 60% failure rate on a weekly job is much higher than the clean or one-in-five windows in the Oct 28 and Oct 30 notes. The three failures are the three most recent consecutive runs (Dec 9, 16, 23), so this looks like a persistent regression rather than a flaky one-off; the post does not say so explicitly and does not say whether anyone is fixing it.

### Claim 2: The failure is classified `driver_exit` and the signal comes from the "Handle agent failure" conclusion step, which records aftermath, not cause
- **Evidence**: Failure cluster ID `failure-e121990520ae929c`; classifier label.
- **Confidence**: anecdotal
- **Quote**: "That step records the aftermath, not the cause."
- **Our assessment**: Useful framing: the conclusion-job failure handler is evidence that a failure happened, not why. Consistent with the `driver_exit` rule documented in the 09-24 note (Claim 8: zero-turn failure). Unlike that rule's zero-turn signature, these runs still logged 592–669 tokens, so the post does not tell us the turn count; we should not assume `Turns == 0` here.

### Claim 3: The post explicitly declines to name a root cause
- **Evidence**: Authorial disclosure.
- **Confidence**: settled (as a statement about the post's own limits)
- **Quote**: "The logs don’t yet show what ended the agent job, so this post doesn’t name a root cause."
- **Our assessment**: Do not cite this post as a root-cause finding for `driver_exit`. It is a symptom report. The 20.2-minute failed run (vs. ~9 minutes for the other two) is unexplained.

### Claim 4: Failed runs differ measurably from successful ones (one error each, 592–669 tokens vs. 3,756 and 7,184), but causality is unknown
- **Evidence**: Per-run token counts.
- **Confidence**: anecdotal
- **Quote**: "The logs don’t show whether the failure caused the lower token use or the reverse."
- **Our assessment**: Honest handling of a correlation. Contrast with Oct 28 (10-28 note, Claim 3), where the `driver_exit` run recorded zero tokens; here failed runs still spent a few hundred tokens, so token count alone does not distinguish failure classes. Even the successful runs are tiny (≤7.2k tokens) versus the 60–115k per-run Issue Monster figures, reflecting a small auditing task.

### Claim 5: The structured audit endpoint failed on every attempt, so the post relies on run logs and summaries
- **Evidence**: Authorial disclosure.
- **Confidence**: settled (about the post's method)
- **Quote**: "The structured audit endpoint returned an internal checkpoint error on every attempt, so this post relies on run logs and their summaries."
- **Our assessment**: Second post in the series where the audit tooling itself failed (10-28 note, Claim 7: structured audit timed out during report generation). The observability layer is itself a failure surface; here the error is an internal checkpoint error rather than a timeout.

### Claim 6: Trace records and safe-output records disagree about whether the discussions were created; the post trusts safe-output records
- **Evidence**: Authorial disclosure; discussions #83364 and #81051 cited.
- **Confidence**: anecdotal
- **Quote**: "The trace records the create_discussion calls as incomplete, but the safe-output records show success with discussion links."
- **Our assessment**: A concrete example of two observability sources conflicting on a write action. The post picks one source without explaining why; the safe-output side is the more checkable (discussion links exist). Not a cross-note contradiction; an internal-data inconsistency worth noting for Ch03 trace-vs-output reconciliation.

### Claim 7: A green run can still hide a failure in the wrong step, so maintainers should check conclusion steps of scheduled workflows
- **Evidence**: Authorial advice drawn from this case.
- **Confidence**: anecdotal (opinion)
- **Quote**: "A green run can still hide a failure in the wrong step."
- **Our assessment**: The post's own data show failures, not a green run hiding one, so the claim is asserted more than demonstrated. The practical advice (inspect conclusion-job steps, not just overall status) is sensible for weekly jobs where failures can go unnoticed for weeks: three weekly failures means about three weeks of no audit output.

### Claim 8: Blog Auditor carries a `prompt_style` A/B experiment (detailed vs. concise) with a 20% token-cost hypothesis and a minimum of 20 samples, but the post cannot say which variant each run used and declines to judge it
- **Evidence**: Experiment description; planning issue #32603; PR #32630.
- **Confidence**: anecdotal
- **Quote**: "The hypothesis is that the concise variant cuts token cost by at least 20% without hurting validation accuracy."
- **Our assessment**: Second workflow in the corpus carrying `prompt_style` (Issue Arborist in the 08-20 note and weekly 08-17 note, Claim 11). With a weekly cadence, n≥20 needs about 20 weeks, and only five runs exist, so the experiment is far from conclusion; and three of the five are failures, which would corrupt cost comparison. The post notes the logs don't show variant assignment, i.e. the experiment is not observable from run logs.

## Concrete Artifacts

Run list, from the post (Blog Auditor, `blog-auditor`, Claude engine, `claude-sonnet-5-5`):

```
Run          Date    Outcome      Duration   Tokens  Notes
51320685982  Dec 23  failed       9.3 min    669
49785753782  Dec 16  failed       8.9 min    664
48292130782  Dec 9   failed       20.2 min   592
46872339549  Dec 2   completed    12.8 min   3,756   discussion #83364
45604514515  Nov 25  completed    9.8 min    7,184   discussion #81051
```

Aggregates stated in the post: "about 61 minutes of runtime, 12,865 tokens, and two published discussions"; firewall 217 requests, none blocked; failure cluster `failure-e121990520ae929c`; classifier kind `driver_exit`; failing step "Handle agent failure" (conclusion job). Experiment: `prompt_style` (detailed vs. concise), tracks AIC cost, n≥20, issue #32603, PR #32630.

## Cross-References

- **Corroborates**: `blog-ghaw-agent-of-the-day-2026-10-28.md` Claim 4 (failure should be visible and classified: here classified, though not explained) and Claim 7 (audit tooling failing, so figures come from logs alone); `blog-ghaw-agent-of-the-day-2026-09-24.md` Claim 8 (the `driver_exit` classification).
- **Contradicts:** None. The token contrast with the 10-28 note's zero-token `driver_exit` (Claim 3) is a difference in instances, not an opposing claim, so no issue was filed.
- **Extends**: `blog-ghaw-agent-of-the-day-2026-10-28.md` Claim 3 and `blog-ghaw-agent-of-the-day-2026-10-30.md` Claim 1 (a third distinct failure example; unlike Oct 30 Claim 2, where the next run was green, here three consecutive runs failed); `blog-ghaw-weekly-2026-08-17.md` Claim 11 and `blog-ghaw-agent-of-the-day-2026-08-20.md` (the `prompt_style` experiment, now on a second workflow).
- **Novel**: A repeating (3 consecutive weekly) `driver_exit` cluster with a named cluster ID; failed runs with nonzero tokens; trace vs. safe-output disagreement on `create_discussion`; the audit endpoint failing with an internal checkpoint error; an experiment whose variant assignment is not visible in logs.

## Guide Impact

- **Chapter 02**: If a scheduled-agent reliability example is wanted, cite this post as an n=1 case of a persistent (not self-recovering) failure cluster, in contrast to the self-recovering Oct 30 case. Do not attribute a root cause.
- **Chapter 03**: Add (a) "check conclusion-job steps, not only run status" for weekly agents (Claim 7), and (b) reconcile trace and safe-output records when they disagree, treating the write-action record as the checkable one (Claim 6). Also note that observability tooling (audit endpoints) can itself fail (Claim 5).
- **Chapter 04**: Where A/B prompt experiments are discussed, note that variant assignment must be recorded in run logs, otherwise results cannot be attributed (Claim 8); weekly cadence makes n≥20 take about 20 weeks.

## Extraction Notes

- Read the full post (short: five-run list, three short sections). The fetch tool returned only a summary, so text was re-fetched with curl and quotes copied from the page text; apostrophes in quotes are the source's typographic ’ characters.
- Triage said not to cite the post as a root-cause finding; the note follows that. Triage did not suggest merging; a standalone note was written because the failure cluster and disclosures are separable.
- Cross-reference claim numbers verified against headings: 10-28 Claims 3, 4, 7; 10-30 Claims 1, 2; 09-24 Claim 8; weekly-08-17 Claim 11. The 08-20 note references the experiment in its Cross-References, not as a numbered claim.
