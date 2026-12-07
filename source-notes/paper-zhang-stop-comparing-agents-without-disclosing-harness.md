---
source_url: https://arxiv.org/abs/2605.23950
source_type: paper
title: "Stop Comparing LLM Agents Without Disclosing the Harness"
author: Yunbei Zhang, Janet Wang, Yingqiang Ge, Weijie Xu, Jihun Hamm, Chandan K. Reddy (Tulane, Rutgers, Virginia Tech, independent)
date_published: 2026-05-07
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: emerging
issue: "#5258"
---

# Stop Comparing LLM Agents Without Disclosing the Harness

> A position paper with a small controlled 3 models × 3 harnesses grid on SWE-bench Verified, showing harness variance 7.80× model variance and 6 ranking reversals in 9 comparisons, and proposing a "Harness Card" disclosure standard (seven-layer ETCSOVG taxonomy).

## Source Context

- **Type**: paper (arXiv cs.AI, v1, position paper; read from the arXiv HTML full text including appendices)
- **Author credibility**: Academic authors; not a peer-reviewed venue as far as we can tell (arXiv preprint). Empirical base is a deliberately small demonstration grid; the rest of the evidence is secondary citation of public leaderboards.
- **Scope**: Long-horizon LLM agent benchmarking (SWE-bench-style). Argues attribution of scores to "model" vs "harness". Does not cover cost, human-in-the-loop use, or non-coding agents. Trajectory-level metrics and a perturbation stress test are proposed but not run.

## Extracted Claims

### Claim 1: The execution harness is the binding constraint on long-horizon agent performance (the "Binding Constraint Thesis")
- **Evidence**: Position argument backed by the 3×3 grid (Claims 2-3) and public leaderboard comparisons (Claim 5); scoped to comparable frontier models on long-horizon tasks where leaderboards drive decisions.
- **Confidence**: emerging
- **Quote**: "The execution harness is the binding constraint on long-horizon LLM-agent performance in the regime where benchmark leaderboards drive research and product decisions."
- **Our assessment**: Plausible and consistent with practitioner reports, but "binding constraint" is a strong framing from one small grid; the paper itself scopes it to a regime. Treat as a well-argued hypothesis with one controlled demonstration.

### Claim 2: In the controlled grid, harness-induced variance was 7.80× model-induced variance
- **Evidence**: 3 models (GPT-5.4, Kimi K2.6, GLM-5.1; chosen as tightly clustered on a coding leaderboard) × 3 harnesses (H1 minimal, H2 improved, H3 full) on a 100-task difficulty-stratified SWE-bench Verified subset, two independent runs per cell, pass@1, 50-step budget. Mean HV 18.48 pp² vs mean MV 2.37 pp²; per-run ratios 8.72× and 6.76× (Appx. B, Table 7). Harness change moved GLM-5.1 by 13.0 pp and GPT-5.4/Kimi by 8.5 pp; model change within a harness moved scores 3.0/2.5/5.0 pp.
- **Confidence**: emerging
- **Quote**: "Average HV is 18.48 pp 2 versus average MV of 2.37 pp 2"
- **Our assessment**: Real controlled data, but small (n=100 tasks, 2 runs, 9 cells) and the authors explicitly disclaim universality ("We do not claim that the 7.80× ratio is universal"; they say the grid shows harness variance "can dominate"). H1→H3 changes many things at once (context, tools, retries, verification), so it measures "a lot of harness engineering", not any single lever. Do not cite 7.80× as a general constant.

### Claim 3: Model rankings reversed in 6 of 9 model-pair / harness-pair comparisons
- **Evidence**: Orderings by harness: H1 GPT-5.4 > GLM-5.1 > Kimi; H2 Kimi > GPT-5.4 > GLM-5.1; H3 GLM-5.1 > GPT-5.4 > Kimi (from Table 2 means: GLM 52.5/56.5/65.5, GPT 55.0/58.5/63.5, Kimi 52.0/59.0/60.5).
- **Confidence**: emerging
- **Quote**: "Ranking reversal pairs: 6 out of 9 model-pair/harness-pair comparisons."
- **Our assessment**: The headline for eval practice: the "best" model among near-peers depended on the harness. Differences between near-tied cells (1-3 pp on 100 tasks) are within plausible sampling noise, so some reversals may be noise; the paper's point stands directionally, but the exact count is fragile.

### Claim 4: Benchmark scores are jointly produced by model and harness, but the harness is rarely disclosed or held constant
- **Evidence**: Argument from current leaderboard practice (one score per model-benchmark pair).
- **Confidence**: settled (as a description of practice)
- **Quote**: "Every benchmark score is jointly produced by a model and a harness, but the harness is rarely disclosed and almost never held constant across comparisons."
- **Our assessment**: Agree. This is the core, low-controversy claim; the guide's eval chapter can state it without hedging.

### Claim 5: Public evidence shows large scaffold-only effects (observational)
- **Evidence**: Terminal-Bench 2 pass@1 69.7%→77.0% with model fixed; SWE-bench Pro Claude Opus 4.5 45.9% under SEAL vs 55.4% under Claude Code; adding one search subagent flipped MiniMax 2.5 vs Claude Opus 4.6 ordering; HAL on SWE-bench Verified Mini cross-scaffold gaps of 34 pts (Sonnet 4.5, 68%→34%), 34 pts (GPT-5 Medium), nearly 48 pts (o4-mini); third-party monitoring up to 11-15 pp scaffold-only variation on SWE-bench Verified.
- **Confidence**: emerging (secondhand citations the paper does not independently reproduce; paper concedes public-harness differences span many dimensions)
- **Quote**: "Under the standardized SEAL scaffold on SWE-bench Pro, Claude Opus 4.5 reaches 45.9%, while under Claude Code the same model reaches 55.4%."
- **Our assessment**: Useful concrete examples for the guide, but cite them as "reported by Zhang et al." not as verified here.

### Claim 6: Model = open-loop policy, harness = controller; reliability is a controller property
- **Evidence**: Conceptual framework with three controller-side quantities (stability as a Lyapunov-like measure, context drift, control lag); qualitative only, not estimated on the grid.
- **Confidence**: anecdotal (theoretical framing, untested mechanisms)
- **Quote**: "The model is an open-loop policy and the harness is the controller that closes the loop, so reliability over a horizon is a controller property."
- **Our assessment**: A helpful mental model for why verification/retry/rollback in the harness matter, but the control-theory formalism is decoration relative to the evidence; the H1→H3 gain cannot be attributed to specific mechanisms because changes were bundled.

### Claim 7: Every benchmark submission should include a Harness Card using the seven-layer ETCSOVG taxonomy
- **Evidence**: Proposal. Layers: Execution (runtime, sandboxing, budgets), Tool (list, schemas, error contract), Context (window cap, compression/retrieval, memory), Scheduling (loop, retry, escalation), Observability (logs, traces), Verification (validation, self-checks, anomaly detection), Governance (permissions, side-effect boundaries, human approval points). Field-level requirements in Appx. A Table 3; Table 8 gives an instantiated card for the experiment.
- **Confidence**: emerging (a proposal; no adoption evidence)
- **Quote**: "intended as an attention checklist rather than a design constraint"
- **Our assessment**: The taxonomy is a handy checklist for comparing harnesses in the guide's harness reference. Note the paper's own goal: "to make configuration visible, not to standardize it".

### Claim 8: Valid comparisons need either a locked-harness or a factorial protocol; locking alone is insufficient
- **Evidence**: Argument; cites HAL, SWE-bench Pro unified scaffold, and Epoch's mini-SWE-agent recommendation as locked-harness examples.
- **Confidence**: emerging
- **Quote**: "any standardized harness embeds design choices that interact with model properties and forecloses the harness-side gains current evidence shows are large."
- **Our assessment**: Reasonable. For practitioners the actionable version: when choosing a model for your workflow, evaluate under your own harness, since a locked public harness may not be yours.

### Claim 9: Variance-decomposition reporting protocol, with caveats on the statistics
- **Evidence**: Recommends reporting HV per model, MV per harness, HV/MV ratio, reversal counts, and partial η² with ω² or bootstrap intervals; notes η²p is a fixed-effects quantity.
- **Confidence**: emerging
- **Quote**: "it is positively biased in small grids and should be reported alongside ω 2 or a bootstrap interval"
- **Our assessment**: Statistically sensible; for guide purposes the lightweight takeaway is "report reversals, not just ranks".

### Claim 10: The paper's own acknowledged limitations
- **Evidence**: Model "comparability" is informal; H1 vs H2/H3 context caps differ (200k vs 32k token estimate, Appx. Table 8); trajectory metrics and perturbation test not run.
- **Confidence**: settled (author-stated)
- **Quote**: "the operational definition of comparable frontier models is currently informal and anchored to leaderboard proximity that is itself harness-confounded"
- **Our assessment**: These caveats should travel with any citation of the 7.80× figure.

## Concrete Artifacts

```
Table 2 (mean pass@1 %, 100-task SWE-bench Verified subset, 2 runs) — Zhang et al.
Model        H1    H2    H3    HV (pp^2)
GLM-5.1      52.5  56.5  65.5  29.56
GPT-5.4      55.0  58.5  63.5  12.17
Kimi K2.6    52.0  59.0  60.5  13.72
MV (pp^2)    1.72  1.17  4.22
Aggregate HV/MV ratio: 7.80x  (run 1: 8.72x; run 2: 6.76x)
```

```
Harness configurations (paper, Sec. 3 / Appx. B):
H1 Minimal: no context compression, verbose tool schema, no retry, no verification, no anomaly recovery (200k context cap)
H2 Improved: compressed retrieval context (BM25 top-5 over older steps), minimal schema, structured retry w/ backoff (32k cap)
H3 Full: H2 + per-step self-checks, drift checks every 5 steps, anomaly detection, output validation, checkpoint rollback
Shared: Docker env, SWE-bench pipeline, 50-step budget, 120 s per-step timeout
```

## Cross-References

- **Corroborates**: `blog-fowler-jain-are-harnesses-worth-the-cost.md` (Claims 1-3: harness effect depends on model tier; Zhang's interaction/reversal result likewise says harness effects are model-dependent); `blog-cursor-reward-hacking-benchmarks.md` (Claim 6: published SWE-bench Pro scores change sharply under strict harness conditions, an independent instance of harness-conditioned benchmark scores); `blog-latentspace-ainews-jalapeno-hotchips.md` (Claim 7 relays the same ranking-flip and Harness Card findings secondhand).
- **Contradicts**: None filed. Note a possible tension with `blog-fowler-jain-are-harnesses-worth-the-cost.md` Claim 1 (harness gave no observable improvement for the frontier model on one task) vs. Zhang's gains for all three models; this is a conditioning difference (one task n=10 vs 100-task grid; sensors vs bundled controls), not a direct contradiction.
- **Extends**: `blog-latentspace-ainews-jalapeno-hotchips.md` Claim 7, by supplying the primary source. **Attribution problem**: that note attributes the ranking-flip/Harness Card result to a paper titled "There Is No Neutral Harness"; the figures and Harness Card proposal match *this* paper (arXiv 2605.23950, "Stop Comparing LLM Agents Without Disclosing the Harness"). Issue #5256 (arXiv 2608.21382, "There Is No Neutral Harness") may be the paper that note meant; the note should be corrected or annotated by a maintainer.
- **Novel**: The controlled variance decomposition (HV/MV), the reversal-count metric, the ETCSOVG Harness Card taxonomy, and the locked-vs-factorial protocol framing.

## Guide Impact

- **Chapter evals (`guide/evals.md`)**: Add the point that a benchmark number is a (model, harness) pair; recommend recording a Harness Card-style checklist (ETCSOVG) alongside any internal model comparison, and report ranking reversals across harnesses. Cite with the caveat that 7.80× is from a small grid and not universal.
- **Harness reference (`guide/ref-other-harnesses.md`)**: Use ETCSOVG as a comparison axis for harnesses (execution, tool, context, scheduling, observability, verification, governance).
- **`guide/principles.md` (benchmark-comparison material)**: Add the Terminal-Bench 2 (69.7%→77.0%) and SWE-bench Pro (45.9% vs 55.4%) examples as secondhand illustrations, attributed to Zhang et al.
- **Maintenance**: Fix the title attribution in `blog-latentspace-ainews-jalapeno-hotchips.md` Claim 7.

## Extraction Notes

- Read the full arXiv HTML (abstract, Sections 1-5, Appx. A-D); key quotes verified character-for-character against the HTML text (math markup in the source renders numbers twice, so quotes avoid or reproduce that artifact as extracted).
- Figures were taken from the paper, not the issue submission; all matched (7.80×, 18.48/2.37, 6 of 9).
- "6 of 9" is the paper's stated count; the paper does not spell out the counting rule in the text we read.
- Secondary figures (Claim 5) are the paper's citations; not independently checked.
