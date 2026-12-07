---
source_url: https://metr.org/blog/2026-02-24-uplift-update/
source_type: blog-post
title: "We are Changing our Developer Productivity Experiment Design"
author: Joel Becker, Nate Rush, Tom Cunningham, David Rein, Khalid Mahamud (METR)
date_published: 2026-02-24
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: settled
issue: "#5222"
---

# We are Changing our Developer Productivity Experiment Design

> METR's own statement that its follow-up (Aug 2025+) developer-productivity RCT yields an "unreliable signal" because of selection effects, so its raw speedup numbers are a likely lower bound and only "very weak evidence", and that the early-2025 19%/20% slowdown result should not be extrapolated to early 2026.

## Source Context

- **Type**: blog-post (METR primary source, 2026-02-24; the URL slug is `uplift-update`, the page title is "We are Changing our Developer Productivity Experiment Design")
- **Author credibility**: METR is the nonprofit that ran the original early-2025 RCT on experienced open-source developers. This is the authors' self-assessment of their own follow-up study, which is high credibility on the study's limits. It is a candid negative result about their own design, not a vendor claim.
- **Scope**: Covers the second study (Aug 2025 onward; 10 returning + 47 new developers), why its data is unreliable, the raw estimates, secondary problems, and planned alternative methods. It does NOT report a trustworthy current speedup number. It does not mention the 24% figure (see Extraction Notes).

## Extracted Claims

### Claim 1: METR's late-2025 follow-up experiment gives an unreliable signal of the current productivity effect of AI tools
- **Evidence**: Participant feedback and surveys from the study itself (study details: 57 developers, 143 repos, 800+ tasks, $50/hr).
- **Confidence**: settled (authors' own assessment of their own data)
- **Quote**: "Unfortunately, given participant feedback and surveys, we believe that the data from our new experiment gives us an unreliable signal of the current productivity effect of AI tools."
- **Our assessment**: Strong. Any guide passage that cites METR numbers as a current measurement should carry this caveat.

### Claim 2: The primary bias is developers refusing to participate because they will not work without AI, which likely biases the speedup estimate downward
- **Evidence**: Observed participation changes; surveys.
- **Confidence**: settled
- **Quote**: "The primary reason is that we have observed a significant increase in developers choosing not to participate in the study because they do not wish to work without AI, which likely biases downwards our estimate of AI-assisted speedup."
- **Our assessment**: Credible, and it is a structural problem for any RCT that requires withholding AI as AI becomes the default.

### Claim 3: Pay rate and multi-agent time tracking are additional sources of error
- **Evidence**: Pay cut from $150/hr to $50/hr between studies; developer reports about waiting on agents.
- **Confidence**: emerging (authors say "believe"/"likely")
- **Quote**: "We additionally believe there have been selection effects due to a lower pay rate (we reduced the pay from $150/hr to $50/hr), and that our measurements of time-spent on each task are unreliable for the fraction of developers who use multiple AI agents concurrently."
- **Our assessment**: Wall-clock task time is a poor productivity metric once developers parallelize agents. This matters for any ROI measurement in the guide, not only METR's.

### Claim 4: METR believes developers are likely more sped up in early 2026 than in early 2025, but its data is only very weak evidence for the size of the increase
- **Evidence**: Conversations with study participants (qualitative).
- **Confidence**: anecdotal/emerging
- **Quote**: "Based on conversations with study participants, we believe it is likely that developers are more sped up from AI tools now — in early 2026 — compared to our estimates from early 2025. However, because of the selection effects in our experiment, our data is only very weak evidence for the size of this increase."
- **Our assessment**: Direction stated, magnitude explicitly not. The guide should not turn this into a number.

### Claim 5: Raw estimates: early-2025 study = tasks took 19% longer (CI +2% to +39%); returning developers now -18% (CI -38% to +9%); new developers -4% (CI -15% to +9%)
- **Evidence**: Randomized task-level AI-allowed/disallowed design; datasets published.
- **Confidence**: emerging (raw numbers, flagged by authors as biased; late CIs include zero)
- **Quote**: "Our early 2025 study found the use of AI causes tasks to take 19% longer, with a confidence interval between +2% and +39%. For the subset of the original developers who participated in the later study, we now estimate a speedup of -18% with a confidence interval between -38% and +9%. Among newly-recruited developers the estimated speedup is -4%, with a confidence interval between -15% and +9%."
- **Our assessment**: Note the page's sign convention is confusing: "speedup of -18%" appears to follow the "% change in task time" convention (negative = faster), consistent with "+19% longer" for the slowdown. Both late CIs span zero, so neither is a significant effect. The headline number in the early study per this page is 19% (the paper abstract/headline is the "20% slowdown").

### Claim 6: Participants increasingly refuse to work without AI, and 30-50% of developers withheld tasks they did not want to do without AI, so the study is missing the highest-uplift tasks and the most optimistic developers
- **Evidence**: Developer survey.
- **Confidence**: settled for the reported survey proportion; the inference is the authors'.
- **Quote**: "When surveyed, 30% to 50% of developers told us that they were choosing not to submit some tasks because they did not want to do them without AI."
- **Our assessment**: Concrete and quantified. A second quote: "An increased share of developers say they would not want to do 50% of their work without AI, even though our study pays them $50/hour to work on tasks of their own choosing."

### Claim 7: Together these effects make the reported estimate likely a lower bound, though the bias is limited because it affects a minority of developers and tasks
- **Evidence**: Authors' reasoning from the selection effects.
- **Confidence**: emerging
- **Quote**: "Together, these effects make it likely that our estimate reported above is a lower-bound on the true productivity effects of AI on these developers."
- **Our assessment**: Also see their hedge: "The selection effects seem to affect a minority share of developers and of tasks, which limits the degree of bias." The central estimate is also called "likely a bad proxy for the real productivity impact of AI tools on these developers."

### Claim 8: The design will get worse as AI improves, because selection effects grow with capability and expectations
- **Evidence**: Authors' extrapolation.
- **Confidence**: emerging
- **Quote**: "As AI capabilities continue to increase and developers’ expectations grow as well, these effects will only get more dramatic, further limiting the validity of this study design."
- **Our assessment**: Implies task-level randomized withholding of AI has a shrinking window of validity; expect fewer clean RCTs, more observational and survey evidence.

### Claim 9: Less severe problems: task-type substitution, quality differences between conditions, differential completion, and untracked agent-wait time
- **Evidence**: Developer reports. One developer completed none of their AI-disallowed tasks.
- **Confidence**: anecdotal
- **Quote**: "Some developers told us the types of tasks they attempted were different with agentic AI, leaning on the strengths of AI."
- **Our assessment**: Time-to-complete ignores quality, tests, and documentation differences, so "faster" and "more valuable" can diverge.

### Claim 10: Self-reported speedups remain unreliable even when they are very high
- **Evidence**: METR's earlier study (not re-demonstrated here).
- **Confidence**: emerging
- **Quote**: "Some developers self-report very high speedups, though as we documented in our earlier study those estimates can be quite unreliable."
- **Our assessment**: Pairs with METR's later survey (linked in the page footer, not read for this note).

### Claim 11: METR is moving to other measurement approaches (shorter intense experiments, observational data, questionnaires, fixed-task experiments, evals, developer-level randomization)
- **Evidence**: Stated plans with tradeoffs.
- **Confidence**: emerging (plans, not results)
- **Quote**: "Due to the severity of these selection effects, we are working on changes to the design of our study."
- **Our assessment**: Notably, developer-level randomization "alleviates some of the task-level selection problems, however it makes the developer-level selection problems worse, and has lower power". It also cites "approximately 4% of GitHub commits are authored by Claude Code" as an example of observational data.

## Concrete Artifacts

```
Second-study design (METR, "Details of the productivity study"):
- Paid $50/hour (original: $150/hour); existing open-source projects; issues randomized AI-allowed / AI-disallowed
- 57 developers, 143 repos, 800+ tasks; median 10 years experience
- 10 developers from original study + 47 new (more diverse, smaller, more greenfield repos)

Raw estimates (METR's sign convention):
  Early 2025 study:       tasks 19% longer, CI +2% to +39%
  Original-dev subset:    -18%, CI -38% to +9%
  Newly recruited devs:   -4%,  CI -15% to +9%
```

Developer quote (METR, selection effect): "I found I am actually heavily biased sampling the issues … I avoid issues like AI can finish things in just 2 hours, but I have to spend 20 hours. I will feel so painful if the task is decided as AI-disallowed."

## Cross-References

- **Corroborates**: `blog-cognition-devin-productivity-estimation.md` (the same difficulty measuring productivity, with self-report/wall-clock caveats; it benchmarks against a different METR item, the 2026 LLM-estimator study, cited in its Claim 11).
- **Contradicts**: None filed. It qualifies, rather than opposes, the early-2025 19%/20% slowdown finding for current use; no existing source note was found that cites that study.
- **Extends**: `blog-cognition-devin-productivity-estimation.md` Claim 12 (threats to validity from voluntary self-report) with a randomized-trial version of the same selection problem. Adjacent but distinct: `blog-latentspace-ainews-inkling-2-small-metr-ai-rd-acceleration.md` (a different METR item).
- **Novel**: Primary-source METR statement that its flagship RCT design is breaking down; the 30-50% task-withholding figure; pay-rate and multi-agent timing confounds.

## Guide Impact

- **Ch05 (teams, objections)**: Where the guide cites the 2025 METR study, state the finding as "19% longer (CI +2% to +39%), Feb-Jun 2025", and add that METR's own 2026 follow-up calls its newer data unreliable and likely a lower bound; do not present the slowdown as a current result.
- **Economics chapter**: Do not cite any single speedup percentage as settled. Cite this post for why task-time RCTs under-measure uplift and why wall-clock time breaks with concurrent agents.
- **Guide-wide check**: The issue reports a "24%" figure described as a measured result. This page does not contain 24%; verify against the guide and the original paper (a forecast, per the submitter) before correcting.

## Extraction Notes

- Fetched the full page HTML and read it in full (no paywall). Quotes were copied from the page text.
- Linked items not followed: the datasets, the "4% of GitHub commits" link, Sarkar (2025), and the footer "Self-Reported Impact of Early-2026 AI on Technical Worker Productivity" survey (349 workers, median 1.4-2x self-reported; seen only as a teaser). It may merit its own issue.
- The "24%" claim from the issue could not be checked against this source; it belongs to the 2025 paper.
