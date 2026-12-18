---
source_url: https://claude.com/resources/articles/how-teams-evaluate-new-models
source_type: blog-post
title: "How to evaluate new models: four best practices from six teams"
author: Sara Mote (Anthropic / claude.com)
date_published: 2026-12-17
date_extracted: 2026-12-18
last_checked: 2026-12-18
status: current
confidence_overall: anecdotal
issue: "#5712"
---

# How to evaluate new models: four best practices from six teams

> Vendor-authored case studies from six teams on how to evaluate each new model release: build evals from real work, re-sweep every effort level, score beyond pass/fail, and maintain the eval itself.

## Source Context

- **Type**: blog-post (vendor-published customer case studies)
- **Author credibility**: Published by Anthropic on claude.com. The teams (Optiver, Rogo, Deloitte, Walleye Capital, Factory, Box) are real firms, but all figures are self-reported and concern Anthropic's own models (Opus 5.5 vs Opus 5). No methodology, run counts (beyond Optiver's five), or confidence intervals are published in the article.
- **Scope**: Evaluation practice on model upgrades, with emphasis on effort-level selection and token efficiency. Does not cover non-Anthropic models, nor how to build graders in detail.

## Extracted Claims

Note: the fetch tool returned only a summary of the article, not verbatim text, so no direct quotes could be verified. All Quote fields are therefore set to "no direct quote" per MINER.md §2a.

### Claim 1: Build the eval from real expert-written work rather than generic benchmarks
- **Evidence**: Rogo built BigFinance Bench: 928 open-ended finance research tasks written by finance professionals, averaging 17 weighted criteria each, assessing research process and not only the final answer. Walleye Capital tests agents in a real checkout of its code with real market data to learn where a model can be trusted and where a person must stay involved.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Consistent with the broader corpus. Process-level weighted rubrics (17 criteria/task) are a concrete design worth noting. Walleye's framing (eval as a trust map for human involvement) is useful. Evidence is descriptive, not comparative.

### Claim 2: Every new model release should trigger a re-test of every effort level, because the best default effort can move
- **Evidence**: Optiver ran an 88-question trading exam five times per effort level: Opus 5.5 at medium scored 75.7% vs Opus 5 at extra-high 75.0%, with 53% fewer output tokens.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Plausible and actionable; five repeats per level is a good practice given run variance. A 0.7-point gap on 88 questions is within noise, so the defensible reading is "parity at about half the tokens", not "better". Single firm, vendor-published.

### Claim 3: Lowest effort on the new model can beat higher effort on the previous model for code review
- **Evidence**: Deloitte: Opus 5.5 at its lowest effort caught 72% of known bugs vs 56% for Opus 5 at high.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Large gap, but the known-bug set size is not given. Treat as an illustration of why defaults should be re-derived, not as a general rate.

### Claim 4: Factory moved its default for this model to medium effort after finding parity with the prior model at high
- **Evidence**: Opus 5.5 at medium matched Opus 5 at high with 20–25% fewer output tokens; it became the first Anthropic model Factory defaults to at medium.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: A concrete operational decision (changing a product default) backed by an eval, which is more credible than a pure benchmark claim, though numbers are self-reported.

### Claim 5: Track cost, tokens, time, tool calls and run-to-run consistency, not just pass rate
- **Evidence**: Box tracks tokens, cost, time and tool calls and measures consistency across repeated runs; reports Opus 5.5 used about one-third of Opus 5's tokens for the same quality.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Strong on method (multi-metric, repeated runs). The one-third token figure is a vendor-featured customer claim with no detail on task mix.

### Claim 6: Score false positives and misses together, since measuring only one rewards the wrong behavior
- **Evidence**: Deloitte counts missed bugs and false alarms together in code review evals.
- **Confidence**: settled (standard precision/recall reasoning)
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Agree. Directly applicable to review-agent evals. Note Claim 3's 72% recall figure is incomplete without the false-alarm side, which the article summary does not report.

### Claim 7: Audit the eval itself; a model upgrade can expose eval bugs
- **Evidence**: Optiver found that rounding nanosecond timestamps to floating point distorted results. Opus 5.5 caught the issue, scoring 96.3% vs 93.2% for Opus 5 with 39% fewer output tokens. Optiver plans a harder eval in the same domain.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Novel and interesting failure mode: a stronger model disagreeing with the answer key is a signal to check the key. Caveat: the 96.3 vs 93.2 comparison appears to be on the issue-affected item(s), and the article summary is unclear on scope.

### Claim 8: Retire saturated tasks and add tasks for new capabilities
- **Evidence**: Rogo retires tasks every model now passes and adds tasks for new capabilities.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Matches the saturation concern in the Anthropic model-choice note and Hamel's "don't saturate evals". Eval maintenance as an explicit ongoing step is the novel framing.

## Concrete Artifacts

```
Four-point checklist (paraphrased from the article's closing checklist; not verbatim):
1. Start from the inputs and standards of real work.
2. Sweep every effort level, set a default, revisit it with each new model.
3. Score beyond task pass rate: latency, cost, variance.
4. Retire tasks and build harder ones as the eval nears saturation.
```

```
Reported numbers (self-reported, vendor-published, Opus 5.5 vs Opus 5):
Optiver  88-q exam, 5 runs/level: 75.7% (5.5 medium) vs 75.0% (5 xhigh); -53% output tokens
Optiver  timestamp-rounding item: 96.3% vs 93.2%; -39% output tokens
Deloitte code review known bugs: 72% (5.5 lowest effort) vs 56% (5 high)
Factory  5.5 medium ≈ 5 high; -20–25% output tokens
Box      ~1/3 the tokens at same quality
Rogo     BigFinance Bench: 928 tasks, ~17 weighted criteria each
```

## Cross-References

- **Corroborates**: `blog-anthropic-choosing-claude-model.md` Claim 1 (effort as first lever), Claim 7 (effort as an axis independent of model class), and Claim 9 (saturated standard benchmarks motivate custom evals). `blog-hamel-claude-auto-evals.md` Claim 9 (don't saturate evals).
- **Contradicts**: None found.
- **Extends**: `blog-anthropic-choosing-claude-model.md` Claim 5 (run evals first) with concrete practice of per-release effort sweeps. `blog-sourcegraph-jarmak-evaluate-on-your-codebase.md` (evaluate on your own codebase) with domain-expert-authored task examples. `blog-claude-dev-osmani-getting-the-most-out-of-opus-55.md` (effort/model guidance) with customer measurements.
- **Novel**: Re-sweeping all effort levels as a standing step on every release; eval-bug discovery via a stronger model; false-alarm plus miss scoring for review agents; explicit retirement of saturated tasks.

## Guide Impact

- **evals.md**: Add a "model-upgrade eval" practice: re-run the eval at every effort level, repeat runs (Optiver used 5), record tokens/cost/time/variance, and set a new default. Cite as vendor-reported, anecdotal. Also add eval maintenance (retire saturated tasks, check answer keys when a stronger model disagrees).
- **economics.md**: Add the observation that a newer model at lower effort can match the older model at higher effort with 20–50% fewer output tokens (Optiver, Factory, Box), flagged as self-reported vendor data; recommend measuring cost per quality point rather than assuming prior defaults hold.

## Extraction Notes

- The fetch tool returned a summary rather than verbatim text, so no quotes were verified; all Quote fields are marked as such. The Assayer should not expect verbatim quotes.
- No linked sub-pages were followed. The article's own caveats or methodology details, if any, may not be captured.
- All results favor Anthropic's newest model and are published by Anthropic; weight accordingly.
