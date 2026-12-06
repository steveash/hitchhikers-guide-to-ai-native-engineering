---
source_url: https://arxiv.org/abs/2611.24216
source_type: paper
title: "The Comprehension Gap in LLM-Assisted Software Development: An Experiment"
author: Julian Oertel, Jil Klünder, Regina Hebig
date_published: 2026-11-18
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: emerging
issue: "#5185"
---

# The Comprehension Gap in LLM-Assisted Software Development: An Experiment

> A primary crossover experiment (n=35) showing developers understand LLM-generated code worse than self-written code (but better than unseen code), while LLM use nearly halves programming time; the gap is real but modest on small tasks.

## Source Context

- **Type**: paper (arXiv cs.SE, v1, submitted 18 Nov 2026; not shown to be peer-reviewed)
- **Author credibility**: Oertel, Klünder, Hebig — software-engineering researchers; empirical design with mixed-effects models, Holm correction, and thematic interview analysis.
- **Scope**: Single-method Java tasks, one locally hosted chat LLM (Qwen3-32B Q8_0 via Llama.cpp, thinking disabled). Does not cover agentic tools, autocomplete, large systems, or longitudinal effects beyond one session.

## Extracted Claims

### Claim 1: Self-written code is understood faster and more reliably than LLM-generated code
- **Evidence**: Crossover experiment, modes *self*, *llm*, *unseen*. Mutations found (descriptive): 88.5% self, 80% llm, 66.9% unseen. Marginal mean seconds per mutation (LMEM): 32.5 s self, 41.6 s llm, 87.2 s unseen. Self vs. llm: 21.7% reduction, p = .043. All Holm-adjusted pairwise comparisons significant.
- **Confidence**: emerging
- **Quote**: "On average, participants solved the comprehension task 20% faster for self-written code than for generated code and found 11% more mutations."
- **Our assessment**: Matches the issue submitter's figures. Note the 20%/11% are relative differences; the self-vs-llm time effect is only p = .043 with n=35. Real but modest; the headline is not a dramatic gap.

### Claim 2: Generated code is still understood better than code never seen
- **Evidence**: llm 41.6 s vs. unseen 87.2 s per mutation (52.3% reduction, p < .001); incorrect markings 2.4% self, 3.4% llm, 12.7% unseen.
- **Confidence**: emerging
- **Quote**: "generated code was understood significantly better than unseen code, indicating that prompting, judging, and integrating the output builds at least a partial understanding."
- **Our assessment**: Important counterweight to "AI code = unknown code" rhetoric. Prompting and reviewing builds partial comprehension.

### Claim 3: LLM use nearly halved programming time, so the debt was "small and promptly repaid" in this setting
- **Evidence**: About 24 min 41 s without LLM vs. 14 min 31 s with; LMEM estimates 91.3% more time without LLM (p < .001).
- **Confidence**: emerging
- **Quote**: "The programming time was nearly halved and the debt in our setting was small and promptly repaid, as described by [ 11 ] ."
- **Our assessment**: Authors immediately caveat that mutations were missed more in llm mode ("Cognitive debt, therefore, may be paid not only in time but also in the quality of work"). Small single-method tasks; do not extrapolate to large systems.

### Claim 4: High LLM reliance combined with low task engagement predicts significantly worse comprehension (exploratory)
- **Evidence**: Exploratory regression in llm mode: generated-code reuse β = 0.81 (p < .05); copying from task description (desc_containment) β = 0.73, p = .002; interaction β = 2.49, p = .002. The abstract gives no effect size; these are model coefficients on the seconds-per-mutation outcome (higher = slower), not a standalone effect-size measure.
- **Confidence**: anecdotal (exploratory, small n)
- **Quote**: "However, participants with high reliance on the LLM chat and low task engagement showed significantly decreased comprehension."
- **Our assessment**: The finding the guide most wants, but it is exploratory and operationalized through proxy variables (code reuse, prompt copying). Cite as indicative, not as a quantified effect.

### Claim 5: Self-reported comprehension is aligned with, but only partly predictive of, measured comprehension
- **Evidence**: Solution-comprehension ratings predicted seconds/mutation (β = -0.218, p = .041, ~19.6% per rating step); description ratings did not (p = .805). Ratings: 18 ties, 12 self higher, 3 llm higher (the "36%" figure = 12/33, self-report).
- **Confidence**: emerging
- **Quote**: "36% of participants report a better understanding of self-written code compared to their generated code."
- **Our assessment**: The 36% is self-report of a *difference*; 55% reported no difference. Do not cite as "36% understand less" without this framing.

### Claim 6: Developers know the gap exists and adapt strategies by task criticality
- **Evidence**: Interviews (n=33 analyzable): 11 accept gap for simple/non-critical/verifiable tasks; 7 avoid LLMs for learning/hobby; 6 invest more time understanding; 7 request smaller generated chunks; 6 use LLMs to explain code.
- **Confidence**: anecdotal
- **Quote**: "I have moved more towards only having small nuggets generated."
- **Our assessment**: Self-reported strategies, single-coder thematic analysis. Useful as practitioner-behaviour evidence supporting small-diff delegation.

### Claim 7: Superficial verification is common and creates future cost
- **Evidence**: Ten participants said they checked generated code only superficially; six described unproductive feedback loops. Screen recordings showed no obvious differences in verification activities between modes.
- **Confidence**: anecdotal
- **Quote**: "For the second one, I just said: tests pass, zap, done. That’s a problem for my future self."
- **Our assessment**: Reinforces "passing tests ≠ comprehension"; note that the observed behaviour did not differ across modes, so it is self-diagnosis not a measured effect.

### Claim 8: Writing builds a mental model as a by-product; errors made along the way help
- **Evidence**: Interviews: eight (mostly novices) attributed the gap to expectation/generation mismatch; two stressed the writing process; five said mistakes in the exposure task helped them anticipate pitfalls. Recall of mutations from memory: 59.3% self vs. 34.3% llm.
- **Confidence**: anecdotal
- **Quote**: "if I don’t do things myself, I don’t learn them properly."
- **Our assessment**: Consistent with the "errors prompt reflection" mechanism in the skill-decay note. Memory recall difference also hints the metric partly measures memory (an author-acknowledged threat).

## Concrete Artifacts

```
Design (Oertel, Klünder, Hebig, arXiv:2611.24216v1, HTML version):
- Modes: self (no LLM), llm (chat LLM), unseen (task description + pre-written solution)
- Tasks (Java, one method each): (1) based on Apache Commons Lang chomp(); (2) grade calculator; (3) invoice calculator across multiple classes
- Assignment: biased-coin method balancing six mode-task pairings (36 possible flows)
- Mutations: inserted manually, 5 operators inspired by MuJava (off-by-one, condition-altering, arithmetic-altering, enumeration-value-exchange, control-flow-altering); compile-clean, semantic/runtime errors only
- 4 mutations per self/llm solution; 5 in unseen code
- Participants: 38 recruited, 3 dropped, 35 analyzed (33 for RQ2 and interviews); convenience sample, students/academics/professionals
```

```
Results table (paper, RQ1):
Metric                         Self    LLM    Unseen
Mutations found (descriptive)  88.5%   80%    66.9%
Marginal mean s/mutation       32.5    41.6   87.2
```

## Cross-References

- **Corroborates**: `blog-addyosmani-own-the-outer-loop.md` Claim 7 (Anthropic RCT, 50% vs. 67% comprehension quiz) — an independent study reaching a directionally similar conclusion with a different method (mutation-finding vs. quiz); `blog-addyosmani-agentic-skill-decay.md` (verification ≠ learning; error-driven reflection) — Claim 8 here is consistent.
- **Contradicts**: None filed. Mild tension: Addy Osmani framing in `blog-addyosmani-code-agent-orchestra.md` Linked Source 6 ("Comprehension Debt") reads as a large gap; this paper finds a modest gap in small tasks ("small and promptly repaid"). That is a magnitude/context difference, not a contradiction, so no C-NNN issue.
- **Extends**: `blog-addyosmani-code-agent-orchestra.md` Linked Source 6 (non-numbered section) — supplies a primary source for the comprehension-debt concept; `blog-simonwillison-litt-understand-to-participate.md` (cognitive-debt framing) — adds measurement.
- **Novel**: Measured mutation-finding paradigm for comprehension; three-way self/llm/unseen comparison; quantified time-versus-comprehension trade-off; interview-derived developer strategies.

## Guide Impact

- **guide/teams.md ("Comprehension Debt")**: Replace/augment the second-hand citation via `blog-addyosmani-code-agent-orchestra` with this primary study, stating magnitude honestly: ~20% slower, ~11% fewer mutations on small tasks, n=35.
- **guide/principles.md / guide/verification.md**: Add that generated code is understood better than unseen code but worse than self-written code; passing tests is not comprehension (Claim 7).
- **guide/delegation.md**: Interview strategy of requesting smaller chunks (Claim 6) supports small-diff delegation; flag that the engagement/reliance finding (Claim 4) is exploratory.
- Caveat for any citation: single chat LLM, Java single-method tasks, convenience sample; agentic tools not studied.

## Extraction Notes

- Read the arXiv abstract page and full HTML version (v1); PDF not text-extractable here. Quoted strings were checked against the HTML text.
- Triage question on effect sizes: the paper gives LMEM coefficients/p-values, not standardized effect sizes; the reliance/engagement result is exploratory.
- 20%/11% are relative differences between modes ("on average"), per abstract; 36% is a self-report count (12 of 33 solution ratings).
- Limits stated by authors: construct validity (mutation finding may measure memory), Rosenthal effect, unseen mode had 5 vs. 4 mutations, convenience sample, one locally hosted model, thematic coding by one author.
