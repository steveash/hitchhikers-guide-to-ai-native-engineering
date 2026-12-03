---
source_url: https://www.thoughtworks.com/insights/blog/generative-ai/when-will-the-best-model-stop-being-the-best-
source_type: blog-post
title: "When will the best model stop being the best? Why enterprise AI policy needs a continuous model–workload optimization"
author: Alexander Moore, John Singleton and Parag Mahajani (Thoughtworks)
date_published: 2026-12-02
date_extracted: 2026-12-03
last_checked: 2026-12-03
status: current
confidence_overall: anecdotal
issue: "#5069"
---

# When will the best model stop being the best?

> Proposes a nine-step, event-driven lifecycle for continuously re-selecting LLMs across a whole workload portfolio, governed by per-workload "tolerance manifolds"; it is a design proposal with no measured results from a deployed system.

## Source Context

- **Type**: blog-post (Thoughtworks Insights, Generative AI / AI and ML)
- **Author credibility**: Three Thoughtworks authors; the post cites the Thoughtworks Technology Radar and carries a disclaimer that views are the authors' own. No first-party deployment data is offered.
- **Scope**: Covers only the "operational layer" (how to re-evaluate and migrate workloads already in production). The "strategic-economic layer" (what to own, which providers, ROI) is deferred to later posts. Cost and research figures (Epoch AI, Gartner, RouteLLM, IPR, FrugalGPT, tinyBenchmarks) are second-hand and attributed here to their original sources.

## Extracted Claims

### Claim 1: Model choice is no longer a one-and-done decision, because price and capability shift under a workload that has not changed
- **Evidence**: Cited pricing moves (Opus 5.5 priced below Opus 5 two months earlier; Sonnet 5.5 claimed up to 30% cheaper per task than Sonnet 5, per Anthropic as relayed by the authors) and the Epoch AI figure below. No Thoughtworks measurements.
- **Confidence**: emerging
- **Quote**: "The model selected this quarter can become suboptimal the next quarter even though it still works"
- **Our assessment**: Directionally credible and consistent with other Thoughtworks notes. The pricing numbers are dated to September 2026 and will go stale; treat as illustration.

### Claim 2: The cost of a given level of AI performance has fallen about 13x per year, fastest right after a capability first appears (Epoch AI, second-hand)
- **Evidence**: Attributed to Epoch AI's September 2026 report: about 47% per quarter since 2023, 66% per quarter on average early on, slowing to 32% a quarter two years later.
- **Confidence**: emerging
- **Quote**: "Choices made close to launch age fastest."
- **Our assessment**: Attribute to Epoch AI, not Thoughtworks; not verified by us. The implication (newest-choice decisions expire fastest) is a reasonable inference, not a finding.

### Claim 3: Per-token deflation can still produce larger bills because agentic workflows consume far more tokens (Gartner forecast, second-hand)
- **Evidence**: Gartner (August 2026, via VentureBeat, Will Sommer): inference cost per agentic workflow to rise more than fivefold through 2028; agents use 5-30x more tokens per task than a chatbot. A forecast, not a measurement.
- **Confidence**: emerging
- **Quote**: "Older capabilities get cheaper while the newest get pricier, which is why where a workload runs matters as much as what a token costs."
- **Our assessment**: Useful framing for why cost governance needs a portfolio view. Flag as analyst forecast.

### Claim 4: Public benchmarks are a weak predictor of enterprise workload performance; the only reliable test is your own prompts and data
- **Evidence**: Argument: benchmarks do not test similar tasks, datasets are polluted, benchmarks are saturated. No data offered.
- **Confidence**: emerging
- **Quote**: "The only reliable way to evaluate a model is to test it against your own prompts and enterprise data."
- **Our assessment**: Matches common practitioner wisdom and Anthropic's custom-evals advice; "most enterprise workloads fail at least one of these criteria" is asserted, not shown.

### Claim 5: Architecture review boards and periodic governance are mismatched to the pace of model change; manual evaluation does not scale across dozens of workloads
- **Evidence**: Argument plus an illustrative scaling example (20% cost drift across 10 vs 500 workloads). Hypothetical, not measured.
- **Confidence**: anecdotal
- **Quote**: "Architecture review boards are designed for periodic, high-impact decisions, like choosing a database engine or a cloud provider."
- **Our assessment**: Plausible governance argument; the "financial crisis" framing is rhetorical.

### Claim 6: Existing research (RouteLLM, IPR, tinyBenchmarks, bandits) optimizes a single routing decision or single-model evaluation; none treats a 100+ workload portfolio as one coordinated problem
- **Evidence**: The authors' literature characterization. Underlying results are second-hand: IPR 43.9% cost reduction at quality parity; FrugalGPT up to 98%; RouteLLM >85% on MT Bench, 45% MMLU, 35% GSM8K vs GPT-4 alone while keeping 95% of GPT-4 performance; tinyBenchmarks ~100 examples approximate large benchmarks, but accuracy drops for new architectures; RouterBench 405,000+ results across 11 LLMs and 64 tasks.
- **Confidence**: anecdotal (the gap claim); emerging (the cited results, attributed to their papers)
- **Quote**: "None of them treat model selection across a portfolio of 100 or more heterogeneous, simultaneously running workloads as a single, coordinated optimization problem."
- **Our assessment**: The gap claim is a self-serving novelty claim, not verified by a literature review. The tinyBenchmarks caveat is the most actionable detail: small-sample evals suit incremental updates; full evals for new model families. Note the post gives two different RouteLLM summaries (85%/45%/35% vs "cutting costs in half while maintaining 90%").

### Claim 7: Each workload should declare a "tolerance manifold" (cost, latency, quality, plus safety/compliance/explainability constraints), and out-of-envelope candidates are dropped before evaluation
- **Evidence**: Conceptual proposal; contrasting examples (customer-service chatbot latency/cost sensitive; legal analysis accuracy/compliance sensitive). No implementation shown.
- **Confidence**: anecdotal
- **Quote**: "Each workload declares a tolerance manifold: the region of that space it will accept."
- **Our assessment**: A useful named abstraction (essentially per-workload SLOs for model choice). Step 6 calls it "mathematical governance" but no formalization is given.

### Claim 8: The unit of optimization should be the portfolio, split into an operational layer and a strategic-economic layer
- **Evidence**: Thoughtworks point of view; no evidence.
- **Confidence**: anecdotal
- **Quote**: "The logical conclusion is clear: the unit of optimization cannot be a single query, a prompt or a standalone use case. It must be the entire portfolio."
- **Our assessment**: Contrasts with per-query routing products (Cursor Router, Fugu). It is a framing claim; the post does not show a portfolio-level optimizer.

### Claim 9: Re-evaluation should be opportunistic and trigger-driven, starting with the smallest defensible test slice
- **Evidence**: Argument. Triggers listed: frontier model launch, provider price drop, production quality drift, shifting usage patterns, SLA breach.
- **Confidence**: emerging
- **Quote**: "We start with the smallest defensible test slice, escalating only if necessary."
- **Our assessment**: Sensible cost control on evaluation itself. Consistent with the Nolan trigger-based review (see cross-references).

### Claim 10: Candidates should never go straight to production; they run as shadow traffic scored by LLM-as-judge, with traffic shifting only at a pre-agreed confidence threshold
- **Evidence**: Cites LiteLLM and Datadog LLM Observability as tools that make the pattern practical (both on Technology Radar Vol. 33, per the authors). No results.
- **Confidence**: emerging
- **Quote**: "Traffic shifts only when a pre-agreed confidence threshold is met."
- **Our assessment**: Standard MLOps practice; the post itself says the components are established. LLM-as-judge reliability is not discussed, which is a gap.

### Claim 11: Three durable pillars: representative test slices from real traffic, explicit tolerance limits declared in advance, and controlled rebalancing protocols
- **Evidence**: Authors' synthesis.
- **Confidence**: anecdotal
- **Quote**: "Rather than relying on synthetic benchmarks, we must curate samples drawn from real production traffic."
- **Our assessment**: Reasonable checklist. Note the source text for the tolerance bullet is truncated ("without explicit tolerances.").

### Claim 12: The nine-step lifecycle composes known MLOps parts; novelty lies in the composition across the portfolio, with automatic rollback at a staged 5% → 25% → 50% rollout
- **Evidence**: Design proposal; no metrics, no deployment, no failure cases.
- **Confidence**: anecdotal
- **Quote**: "If any metric drifts beyond the workload's pre-agreed tolerance envelope, the system automatically rolls back the deployment without waiting for a manual review."
- **Our assessment**: Honest that components are not new ("The novelty lies in their composition"). Treat as a plan to evaluate, not a validated pattern. Unaddressed: judge bias, shadow-traffic cost (duplicating traffic doubles inference spend), stateful/agentic workloads where a shadow call has side effects, and prompt re-tuning per model.

### Claim 13: Operationalizing requires cross-functional ownership: EngOps, AI platform team, FinOps, quality/compliance, and product teams who own and update tolerance envelopes
- **Evidence**: Role mapping proposal; five example KPIs (cost per request, portfolio efficiency, evaluation frequency, migration latency, tolerance manifold compliance).
- **Confidence**: anecdotal
- **Quote**: "Product teams: Retain ownership of their specific workloads."
- **Our assessment**: Useful as a RACI starting point; no evidence it works organizationally.

### Claim 14: Advice to start with one workload
- **Evidence**: Given in the TL;DR only; the body does not elaborate on how to select the workload or how to compute a baseline.
- **Confidence**: anecdotal
- **Quote**: "Run the nine-step loop on a single high-spend workload and measure cost per outcome against your own baseline."
- **Our assessment**: Pragmatic and low-risk adoption path. Note "cost per outcome" appears in the TL;DR while the KPI list uses "cost per request".

## Concrete Artifacts

```
Nine-step lifecycle (Moore, Singleton & Mahajani, Thoughtworks, 2026-12-02):
1. Monitor parameters (latency, quality scores, error rates per model/workload)
2. Detect triggers (new frontier model, price cut, quality degradation, usage shift, SLA breach)
3. Identify candidate models (drop any outside the workload's tolerance manifold)
4. Evaluate representative samples (test pack from historical production traffic; tinyBenchmarks / Cer-Eval)
5. Run LLM-as-judge scoring (workload-specific criteria)
6. Compare against business tolerances (proceed only if equal/better at lower cost)
7. Initiate shadow deployment (duplicate live traffic; incumbent serves the user)
8. Execute controlled rollout (5% -> 25% -> 50%, auto-rollback outside envelope)
9. Close the loop (feed incumbent data back to monitoring)
```

```
Example portfolio KPIs (same source): cost per request; portfolio efficiency;
evaluation frequency; migration latency; tolerance manifold compliance.
```

## Cross-References

- **Corroborates**: `blog-thoughtworks-nolan-renting-the-frontier.md` Claim 12 (backing models behind fixed tiers are reviewed on triggers by replaying traffic) and Claim 10 (swap the backing model centrally). `blog-anthropic-choosing-claude-model.md` Claim 9 (custom evals over standard benchmarks) agrees with Claim 4 here. `blog-thoughtworks-gall-kimi-k3-multi-model-era.md` Claim 11 (era of defaulting to a single API may be over) agrees with Claim 1.
- **Contradicts**: None filed. Mild tension in framing only: `blog-thoughtworks-omahony-fugu-model-routing-critique.md` Claim 5 argues routing claims need evidence on your own evals; this post's proposal is consistent with that but frames the unit as portfolio, not query, which is a conditioning difference, not a contradiction.
- **Extends**: `blog-thoughtworks-omahony-fugu-model-routing-critique.md` (Claim 7, routing layer outside the application team's control, versus here, where product teams own the tolerance envelope); `blog-cursor-router-model-classifier.md` Claim 4 (router designed to be easy to update as models ship) and Claim 6 (online testing over offline evals); `blog-thoughtworks-gall-kimi-k3-multi-model-era.md` Claim 4 (multi-model routing pattern).
- **Novel**: The "tolerance manifold" vocabulary; the explicit nine-step portfolio-level re-selection loop including staged rollout percentages and auto-rollback; the role mapping (EngOps, AI platform, FinOps, compliance, product); portfolio-level KPIs including migration latency.

## Guide Impact

- **Chapter 05**: Add a short section (or sidebar) on model-selection governance as a standing, trigger-driven process rather than an architecture-review decision, citing this post's role mapping and KPIs. Label as a proposal.
- **Chapter 03**: Candidate example of shadow traffic plus LLM-as-judge plus threshold-gated rollout as a verification pattern for model swaps; pair with the caveat that the source does not address judge reliability.
- **Chapter 02**: Where model routing is discussed, note the per-workload tolerance envelope as a declarative input to routing, contrasted with per-query routers.
- Do not cite Epoch AI / Gartner figures from this note as established facts; go to primary sources first.

## Extraction Notes

- Read the full post via the fetched HTML (no paywall). The post mentions an image of the process flow, which is not captured as text. No sub-pages followed; cited papers and reports were not independently checked.
- Quotes are verbatim from the page; apostrophes avoided to dodge curly/straight mismatches.
- The post contains no metrics from a deployed system, so overall confidence is anecdotal.
