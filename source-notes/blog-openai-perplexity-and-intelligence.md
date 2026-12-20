---
source_url: https://openai.com/index/perplexity-and-intelligence
source_type: blog-post
title: "Perplexity and Intelligence"
author: Jakub Pachocki (Chief Scientist, OpenAI)
date_published: 2026-11-22
date_extracted: 2026-12-20
last_checked: 2026-12-20
status: current
confidence_overall: anecdotal
issue: "#5780"
---

# Perplexity and Intelligence

> OpenAI's Chief Scientist proposes perplexity (cross-entropy loss) as a shared cross-lab metric for pacing frontier AI development, publishes OpenAI's internal log-perplexity figures, and links capability thresholds to those figures. This is policy context, not engineering guidance.

## Source Context

- **Type**: blog-post (first-party lab position essay with footnotes and a plot; plot not extracted).
- **Author credibility**: Pachocki is OpenAI's Chief Scientist and has direct access to the internal training data. The claims about capability thresholds are self-reported and cannot be independently checked. The post is also advocacy for industry "common limits".
- **Scope**: Covers the perplexity metric, OpenAI's reported figures, a prediction about AI-driven pretraining research, a proposal for shared limits, and four listed limitations of the metric. It does not cover coding-agent practice, harness design or developer workflows. Triage (Prospector) marked this low novelty and policy-only.

## Extracted Claims

### Claim 1: Perplexity (cross-entropy loss) should be established as a metric for comparing model developers and informing shared safety standards
- **Evidence**: Argument from the historical constancy of the metric; OpenAI publishes its internal measurements as a first step.
- **Confidence**: anecdotal
- **Quote**: "I argue for establishing perplexity (or, equivalently, cross-entropy loss) as a metric to compare between model developers and inform shared safety standards."
- **Our assessment**: A proposal, not a finding. Pachocki himself notes that labs use different datasets, so it only works if comparable evaluation sets are agreed.

### Claim 2: Reported OpenAI log-perplexity figures map to capability milestones
- **Evidence**: OpenAI-internal numbers on one held-out dataset (footnote 3 says it is sourced from OpenAI's internal codebase, for a fixed snapshot). The plot is not extracted. GPT-3.5 ~0.99, GPT-4 ~0.91, below 0.8 for the current frontier, ~0.76 for the model that solved open math problems.
- **Confidence**: anecdotal
- **Quote**: "GPT‑3.5, at a log-perplexity of ~0.99 on our current main evaluation dataset, was capable of fluent conversation and formed the basis for the original ChatGPT."
- **Our assessment**: Useful as a dated data point. It is unverifiable and the dataset is not public. Only a handful of numbers are given.

### Claim 3: Emergent capabilities appeared at perplexity thresholds that could not have been predicted in advance
- **Evidence**: Retrospective narrative across GPT-2, GPT-3, GPT-3.5, GPT-4 and recent models (cybersecurity and mathematics).
- **Confidence**: anecdotal
- **Quote**: "it was not at all clear a priori that these capabilities would appear once those precise perplexity thresholds are met"
- **Our assessment**: Consistent with the emergence literature but cuts against the proposal's own premise: if thresholds are not predictable, perplexity limits are a blunt tool for deciding what is safe.

### Claim 4: AI participation in algorithmic pretraining research could produce a sudden step change, possibly as soon as 2027
- **Evidence**: Analogy to an "avalanche" of math results after upgrading to a ~0.76 model; footnote 5 says recent models already made "meaningful design contributions" and that the 2026 steepening of the loss plot is mostly attributed to long-term research and compute, not automation.
- **Confidence**: anecdotal
- **Quote**: "as soon as 2027 we could conceivably see a similar avalanche of fundamental pretraining advancements"
- **Our assessment**: A forecast hedged with "conceivably". Relevant to the corpus's recursive-self-improvement thread, with the caveat that the author attributes most of the 2026 acceleration to non-automation causes.

### Claim 5: Frontier developers should agree on common limits (based on perplexity and other measures) that they will not cross until a concrete monitoring milestone is reached
- **Evidence**: Proposal only. The example milestone is "the development of a successor to CoT monitors". No mechanism for enforcement is given.
- **Confidence**: anecdotal
- **Quote**: "I’d like an industry standard that specifies a first limit on development, measured by some key metric we can track across labs, and what concretely we’d need to achieve before going beyond it."
- **Our assessment**: This is the pacing thread seen in the Pace letter note, now with a concrete metric proposed by a lab leader. It is advocacy, so treat it as position, not evidence.

### Claim 6: The next expected window is ~0.68–0.7 log-perplexity, with further transformative capabilities, and alignment auditing is expected to degrade
- **Evidence**: Extrapolation from recent progress; no data beyond the extrapolation.
- **Confidence**: anecdotal
- **Quote**: "we should expect further transformative capabilities as we enter the ~0.68-0.7 log-perplexity window."
- **Our assessment**: The same passage also expects "further degradation in currently dominant forms of alignment auditing and further increases in evaluation and training awareness", an admission relevant to eval-reliability discussions.

### Claim 7: Perplexity has four stated limitations as a shared metric
- **Evidence**: The author's own list: cross-lab dataset differences, detachment from actionable evaluations, no credit for chain-of-thought gains, and an unknown entropy floor.
- **Confidence**: anecdotal
- **Quote**: "chain-of-thought reasoning does not reduce perplexity achieved by the model, even though it leads to a drastic increase in capabilities."
- **Our assessment**: Honest and important: a pretraining-only metric misses the post-training and test-time compute gains that matter most to agent builders. The quote is a mid-sentence fragment; see Extraction Notes.

### Claim 8: Downstream benchmarks go stale quickly, while pretraining progress is expected to stay informative
- **Evidence**: Benchmarks used in the GPT-2/GPT-3 era were largely saturated around GPT-4.
- **Confidence**: anecdotal
- **Quote**: "the benchmarks used then were largely saturated around GPT‑4"
- **Our assessment**: Supports the general benchmark-saturation point. Self-serving to a degree, since the proposed alternative is a metric the lab controls.

## Concrete Artifacts

```
Reported log-perplexity (OpenAI internal main eval dataset, per footnote 3 sourced from
OpenAI's internal codebase; source: Pachocki, 2026-11-22):
  GPT-3.5  ~0.99  fluent conversation
  GPT-4    ~0.91  productive chain-of-thought reasoning
  (model)  ~0.76  open math problems resolved "one after another"
  frontier  <0.8  cybersecurity and mathematics capabilities
  next     ~0.68-0.70  expected window for further transformative capabilities
```

## Cross-References

- **Corroborates**: `blog-latentspace-ainews-fearing-rsi-pace-letter` (Claim 1: deliberately pacing frontier development; Pachocki gives the pacing idea a concrete metric). `blog-openai-ai-policy-window` (Claim 4: shared standards and transparency replacing private governance by labs).
- **Contradicts**: None found.
- **Extends**: `blog-simonwillison-jakub-pachocki-quote` (Claim 3: Pachocki's rejection of "racing forward at all costs", here operationalised as common limits). `blog-latentspace-ainews-openai-agi-bar-2026` (Claim 1: Pachocki's automated-research-intern framing; this post is his own account of the pretraining-research step change).
- **Novel**: The proposal of perplexity as a cross-lab pacing metric and the published OpenAI log-perplexity figures.

## Guide Impact

- **Chapter guide/economics.md or guide/context.md**: At most a one-line mention of lab-leader proposals for common development limits, citing this note, if the guide covers governance at all. No engineering practice changes follow from this source.
- No other chapter is affected. Per triage, not to be extracted as engineering guidance.

## Extraction Notes

- Read the full article text (fetched the page HTML and extracted the paragraphs, headings and footnotes). The plot was not viewable. The four limitations appear as a bullet list in the source.
- Claim 7's quote is a fragment of a longer sentence; the sentence in the source reads "Not accounting for advances outside of pretraining. Most notably, chain-of-thought reasoning does not reduce perplexity achieved by the model, even though it leads to a drastic increase in capabilities."
- Cross-reference claim numbers were verified against the cited notes' headings.
- No contradiction issue filed.
