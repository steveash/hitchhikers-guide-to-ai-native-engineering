---
source_url: https://latent.space/p/inside_artificial_analysis_v5_how_the_ai_leaderboard_got_rebuilt/
source_type: blog-post
title: "Inside Artificial Analysis v5: How the AI Leaderboard Got Rebuilt"
author: swyx / Latent Space, with Micah Hill-Smith and George Cameron (Artificial Analysis cofounders)
date_published: 2026-12-04
date_extracted: 2026-12-17
last_checked: 2026-12-17
status: current
confidence_overall: emerging
issue: "#5693"
---

# Inside Artificial Analysis v5: How the AI Leaderboard Got Rebuilt

> The Artificial Analysis cofounders explain why Intelligence Index v5 is about 60% private or held-out evals, how labs "benchmaxx" in four distinct ways, why effort level and cost per task matter, and why they think harness choice moves task completion less than model choice (self-reported, unpublished data).

## Source Context

- **Type**: blog-post (Latent Space podcast episode, 124 min; show notes plus VTT transcript at `https://rss.beehiiv.com/podcasts/transcriptions/01a2424a-6492-76c5-b5fc-5cea81117a88.vtt`, linked from the page). Claims below come from both.
- **Author credibility**: Guests run Artificial Analysis (AA), the benchmarking site whose metrics labs cite at model launch. They have firsthand data, but AA has commercial interests (private pre-release testing for 100+ customers, Optima custom evals, a gateway). The numbers cited in conversation are self-reported and mostly not independently checkable here.
- **Scope**: Index v5 design, private test sets, benchmark gaming, effort levels, reference harnesses (Stirrup), AA-Briefcase, evaluator independence, gateway/cost management. Later chapters (progress index, decision models, robotics, custom evals) were only skimmed for relevance.

## Extracted Claims

### Claim 1: Intelligence Index v5 puts 60% of weight on private or held-out evals, with four equal categories
- **Evidence**: Show notes describe the weighting; in the transcript the guests say the quarter-each split was chosen to avoid weight-fiddling, and that re-weighting does not change results dramatically. AA says ~35% is its own private benchmarks.
- **Confidence**: emerging
- **Quote**: "In Intelligence Index v5, 60% of the weight comes from evaluations with private test sets or held-out answers. Coding, science, knowledge work, and general capability each get an equal share." (show notes)
- **Our assessment**: The design is documented, but the weighting itself is a judgement call, and the guests admit it was limited by "what can be tested reliably". The "robust to re-weighting" claim is asserted without data in the episode. Useful as a concrete example of how a major leaderboard responds to contamination.

### Claim 2: Labs observably overfit to public test sets, but making everything secret is also unsatisfactory
- **Evidence**: First-hand observation by AA across many lab releases. Their compromise: private sets for scored metrics, with public example splits (10% public split for one eval; old public questions fully retired in the upgraded version; one public example scenario for Briefcase).
- **Confidence**: emerging
- **Quote**: "whether intentionally or inadvertently, we observe a lot of labs doing reasonably significant overfitting on public test sets."
- **Our assessment**: Credible from an observer with unusually broad data, though no per-lab numbers are given. The "private scoring plus public examples" trade-off is a practical pattern for any team building internal evals.

### Claim 3: There are four types of "training to the test", and AA treats them differently
- **Evidence**: Taxonomy given verbally by Cameron: (1) training directly on the test set; (2) building RL tasks that too closely mimic the test set (called the most common and most influential); (3) building RL environments for a capability generally (e.g. 3D), which AA considers fine; (4) accidental leakage such as SWE-bench models looking up Git history. For (4) AA scans trajectories and fails tasks where the model looked up Git history.
- **Confidence**: emerging
- **Quote**: "We don't see labs training on the test data directly too much. We see more creating, um, RL tasks that follow the data set too closely in a way that's not going to improve the generalist capabilities in that area."
- **Our assessment**: The taxonomy is the most reusable output, and "fail the run if the trajectory shows leak-lookup" is an actionable eval-harness practice. The assertion that direct test-set training is rare is unverified.

### Claim 4: Private evals depend on contractual trust, and every dataset has a limited life cycle
- **Evidence**: AA requires integrity terms from companies it benchmarks, since API providers could see private tasks in traffic. A host pushes back ("How are you gonna know?"); the guests say they think about detection thresholds but give no mechanism. They argue the only durable defence is continuously shipping new evals.
- **Confidence**: anecdotal
- **Quote**: "we require contractually all the companies we're benchmarking to sign integrity terms to make sure that they're not monitoring the traffic"
- **Our assessment**: Honest about the limit: private evals run through closed APIs are an honour system plus contract. Relevant for any team running private evals against third-party model APIs.

### Claim 5: Effort level is now a first-class comparison variable, and cost can differ more than 10x on the same model
- **Evidence**: AA charts intelligence vs cost per task across effort levels per model. The guests say that older reasoning-effort curves tapered ("pay 10X more, get five percent better") but now scale much more linearly for long-running tasks. They also note prompting can substitute for effort setting, and that "Ultra" modes are multi-agent harness features rather than effort levels.
- **Confidence**: emerging
- **Quote**: "you can be spending more than 10X more for a max task than for a low task on the same model."
- **Our assessment**: Strong, practical point: a model name without an effort setting is an under-specified comparison. The "no longer tapers" observation is a single-vendor chart claim and should be marked as such. The prompt-can-override-effort caveat is anecdotal.

### Claim 6: Cost per task, not price per token, is the metric that matters for agents
- **Evidence**: Show notes use AA-Briefcase (one run: roughly two hours, hundreds of steps) to argue turns and context reuse drive cost. In the transcript, the guests report that finance customers' biggest topic is cost, and cite >10x spread across effort levels of one model and >100x between two model families. Note that the show-note sentence "You can price the tokens up front" is the editorial framing; the guests in transcript emphasise time and cost per task averaged across the index.
- **Confidence**: emerging
- **Quote**: "The number of turns, how much context gets reused, and whether the resulting deck is any good are what make it a useful comparison." (show notes)
- **Our assessment**: Corroborates existing cost-per-task material. The specific 2-hour/hundreds-of-steps figure is a single illustrative run, not an average.

### Claim 7: In AA's own test, harness choice moved task completion by only a couple of points, but moved cost and speed more
- **Evidence**: Cameron previews an unpublished comparison of "half a dozen or more" harnesses on the same model for coding agents; no table is shown. They note this covers only a narrow application-layer view and excludes UX such as interrupting the model.
- **Confidence**: anecdotal
- **Quote**: "I think the preview is that harness matters less than models for completing tasks"
- **Our assessment**: This is in tension with the harness-disclosure paper (see Cross-References). The contexts differ (a coding-agent index on mostly capable harnesses vs a controlled grid designed to expose variance), and the AA result is an unpublished preview, so we record it as a conditioning difference and not a filed contradiction. Revisit if AA publishes the data.

### Claim 8: AA built Stirrup as a deliberately unopinionated reference harness, but does not run everything on it
- **Evidence**: Stirrup is open source and used for several (not all) evals in the index; AA monitors whether conventions like context compaction diverge from production agents; MiniSWE-style agents are used for others. They deliberately avoid a single harness because a bug or bias in one standard harness could advantage or disadvantage some models.
- **Confidence**: emerging
- **Quote**: "we aimed for it to be the least opinionated that we could possibly be across, um, all the decisions that we needed to create it."
- **Our assessment**: A useful design stance: diversify harnesses across evals to hedge reference-harness bugs. Image-handling is a good example of a hidden harness decision that can silently penalise providers.

### Claim 9: Small, expert-built, multi-week-project eval sets are preferred over large sets, and Briefcase scenarios contain hundreds to thousands of files
- **Evidence**: AA-Briefcase V1 was built in-house; V2 will use outside experts and "many dozens" of tasks. Graded on rubric correctness plus presentation quality, which the guests say diverge. They argue fewer than 100 high-quality tasks can be acceptable and that they have studied confidence intervals, but show no numbers.
- **Confidence**: anecdotal
- **Quote**: "we've had very good results with doing small numbers of very high-quality tasks."
- **Our assessment**: Plausible for agentic work, but confidence-interval handling is asserted. The host himself raises the concern about small benchmarks.

### Claim 10: An independent evaluator should not sell training data or environments to labs
- **Evidence**: AA says it declines a large market because of the incentive conflict and has been asked by labs.
- **Confidence**: settled (as AA's stated policy; the principle is widely accepted)
- **Quote**: "We are, we are trying to run our lane of being the absolute best independent AI benchmarking company in the world."
- **Our assessment**: Notable that revenue is still from labs paying for private pre-release testing, a different but real conflict that the episode only partly addresses. Readers should weigh AA's metrics knowing this.

### Claim 11: Rubric-based LLM judging can use a cheap model when validated, avoiding self-preference
- **Evidence**: AA says many evals are judged by a cheap mid-tier model; they validated that rubric-criterion grading needs little intelligence, unlike pairwise preference judging which shows self-reference effects.
- **Confidence**: anecdotal
- **Quote**: "most of the time we're looking at this, we're looking at for rubric criteria, getting the model to grade whether or not the rubric criteria was met."
- **Our assessment**: Consistent with common LLM-as-judge advice (prefer criteria checks over preference ranking); validation evidence is not shown.

### Claim 12: Optimizing a single public metric (e.g. 3D benchmarks) does not generalise to software engineering or knowledge work
- **Evidence**: Cited as a danger of one-number thinking; AA says RL data coverage for a category largely explains scores. They add that a general index is "just the start" and workload-specific evals give a different shape.
- **Confidence**: emerging
- **Quote**: "we published the whole website because you don't only need one number."
- **Our assessment**: Supports the guide's advice to build workload-specific evals rather than relying on leaderboard rank.

## Concrete Artifacts

```
Intelligence Index v5 (per show notes + transcript, Latent Space, 2026-12-04)
- ~60% of weight: evals with private test sets / held-out answers
- Four categories, equal share (25% each): coding, science, knowledge work, general capability
- Public side: example splits only (e.g. 10% public split on one eval; one public Briefcase scenario)
- Companion metrics recommended: time per task, cost per task, AA-Briefcase rubric + presentation scores
```

```
Four kinds of "training to the test" (Cameron, transcript, paraphrased taxonomy):
1. Train directly on the test set                         -> definitely a problem
2. Build RL tasks that closely mimic the test set          -> most common, most worrying
3. Build RL environments for the capability, not the tasks -> fine
4. Accidental leakage (e.g. SWE-bench Git history lookup)  -> AA scans trajectories and fails the task
```

## Cross-References

- **Corroborates**: `paper-zhang-stop-comparing-agents-without-disclosing-harness.md` (Claim 4: scores are jointly produced by model and harness; AA's practice of naming a reference harness and varying harnesses by eval fits that framing). `blog-latentspace-ainews-kimi-k31-pro-cost-per-task.md` (Claim 1: lower per-token prices did not make completed work uniformly cheaper; cost per task depends on token consumption).
- **Contradicts**: None filed. AA's unpublished preview (harness matters less than model, Claim 7 above) is in tension with `paper-zhang-stop-comparing-agents-without-disclosing-harness.md` Claim 2 (harness-induced variance 7.80x model-induced variance in a controlled grid) and Claim 3 (rankings reversed in 6 of 9 comparisons). I judged this a difference of context (index-style coding-agent comparison across competent harnesses vs a grid designed to expose variance) and of evidence (unpublished preview vs a paper), so no `contradiction` issue was filed. Revisit if AA publishes the harness comparison.
- **Extends**: `blog-latentspace-ainews-kimi-k31-pro-cost-per-task.md` Claim 5 (AA's Intelligence Index ranking cited there) by documenting how the index is constructed in v5. `blog-latentspace-ainews-kimi-k31-pro-cost-per-task.md` Claim 10 (vendor tables are not independent replication) via AA's private-set rationale.
- **Novel**: The four-type training-to-the-test taxonomy; "fail the run on leak-lookup trajectories"; private-scoring-plus-public-examples policy; effort level as a comparison variable with >10x cost spread; deliberate harness diversification across evals.

## Guide Impact

- **Chapter evals.md**: Add a short section on benchmark integrity citing Claims 1-4: prefer private held-out scoring with a public example split, scan trajectories for leak-lookups, and plan to retire eval sets. Flag that private evals via closed APIs rely on contractual trust.
- **Chapter harness.md**: When discussing harness disclosure, add AA's reference-harness practice (Claim 8) and its preliminary finding (Claim 7) as a counterweight to the Zhang paper, explicitly labelled unpublished and coding-agent-specific.
- **Chapter economics.md**: Cite Claims 5-6: report effort level and cost per task with any model comparison; same-model effort spread exceeds 10x per AA charts.

## Extraction Notes

- Read the full show-notes page and the full VTT transcript's opening chapters through the index-composition/judging discussion (roughly the first 60% of the episode). Later chapters (progress over time, decision models, custom evals, robotics) were searched by keyword only, not read in full.
- The transcript is auto-generated with disfluencies, and speaker labels are absent, so attributions to Hill-Smith vs Cameron are inferred in places; claims are attributed to "the guests" where unsure. Quotes were selected as contiguous fragments and keep the transcript's filler words where included.
- Model names in the transcript (e.g. "Opus 5.5", "Luna", "Astra") are as transcribed.
- Triage asked about "reference harness materially changes model comparisons": the source actually says the opposite for coding-agent completion (Claim 7), so the note reports that.
