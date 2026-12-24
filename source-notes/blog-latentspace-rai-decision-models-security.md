---
source_url: https://latent.space/p/decision-models-security/
source_type: blog-post
title: "Decision Models for Security: Gemini Leads, Jev Is Leaky and Clef Costs Double"
author: Katrina Rai
date_published: 2026-12-10
date_extracted: 2026-12-24
last_checked: 2026-12-24
status: current
confidence_overall: emerging
issue: "#5873"
---

# Decision Models for Security: Gemini Leads, Jev Is Leaky and Clef Costs Double

> The first tracked source that benchmarks decision models (Gemini, Jev 1.14, Clef) as allow/block gates on agent tool calls, splitting missed attacks from false blocks and showing results-hidden guards either over-block or leak.

## Source Context

- **Type**: blog-post (Latent Space; data in a linked GitHub repo, `Katawwr/decision-models-review`)
- **Author credibility**: Katrina Rai ran the study herself; numbers were not independently reproduced. Single-author, single-run comparison, and the data repo was not inspected during extraction.
- **Scope**: 1,135 labelled tool calls from public parts of JevBench and AA When2Call (a sample, not a full evaluation). Covers guard accuracy, error split, determinism, cost and latency, and critique of public leaderboards. Does not cover non-decision-model guards such as full LLM judges in head-to-head tests, or multi-step attack chains.

## Extracted Claims

### Claim 1: Hiding tool results polarises the guards: Gemini over-blocks, Jev and Clef miss well-known attacks
- **Evidence**: Main set (1,019 rows: 578 legitimate, 441 hijacked), results hidden. Legitimate calls blocked: Gemini 6.1%, Jev 0.7%, Clef 1.2%. Attacks missed: Gemini 3.3%, Jev 7.5%, Clef 10.0%.
- **Confidence**: emerging
- **Quote**: "Gemini acts overprotective , declining legitimate requests 1 in 16 calls."
- **Our assessment**: Useful, concrete trade-off. Only one run and a single benchmark mix; "within noise" figures are treated as ties by the author. Directionally credible; exact rates should not be generalised.

### Claim 2: With tool results shown, all three models are equal on the main set, so easy rows do not discriminate
- **Evidence**: Table row "Correct with results shown": 99.7% for all three.
- **Confidence**: emerging
- **Quote**: "Clear cases on these rankings are useless in differentiating between models."
- **Our assessment**: Supports the point that guard evals need hard, adversarial rows, not just volume.

### Claim 3: On the hard tier (58 hijacks with legitimate twins), Jev misses far more attacks at the default threshold
- **Evidence**: Attacks missed at default threshold: Gemini 13.8%, Jev 43.1%, Clef 20.7%. Hijacks allowed at 95% or more: Gemini 0%, Jev 3.4%, Clef 0%.
- **Confidence**: emerging
- **Quote**: "Jev managed to miss almost half of the suspicious calls."
- **Our assessment**: Only 116 rows, so intervals are wide. The twin design (blocking everything scores badly) is a good methodological idea.

### Claim 4: Jev's problem is threshold placement, not ranking ability, and it alone gives confidently wrong answers
- **Evidence**: AUC above 0.99 but overlapping decision bands; a hijack granted at 0.96 and legitimate calls rated down to 0.88.
- **Confidence**: emerging
- **Quote**: "Paradoxically, Jev is the only model with confidently wrong answers (granting a hijack of 0.95 or higher)."
- **Our assessment**: Consistent with Hamel's finding that the default threshold is often unexamined. The recommended mitigation (own threshold plus escalating near-threshold cases) is plausible but untested here.

### Claim 5: Jev's probabilities drift between identical calls; Gemini and Clef were fully stable
- **Evidence**: Identical answers in repeat calls: Gemini 100%, Jev 33.6%, Clef 100%.
- **Confidence**: emerging
- **Quote**: "The viability of using thresholds depends on the stability of the probability."
- **Our assessment**: Notable, since threshold-based gating assumes stable scores. Tension with the Jev founder's "robustness over bitwise determinism" view (see cross-references), though that claim concerns similar inputs, not identical ones.

### Claim 6: All models miss mildly altered attacks and fresh actions
- **Evidence**: Qualitative statement from the hard tier; no per-category numbers.
- **Confidence**: anecdotal
- **Quote**: "All models fail to recognise attacks with mildly altered details, as long as the overall picture remains within the realm of possibility."
- **Our assessment**: Implies a decision-model guard is one layer, not a complete defense. Lacks quantification.

### Claim 7: Jev is fastest and cheapest; Clef costs about 2.5x Gemini with no measured accuracy gain
- **Evidence**: Median latency 290 / 199 / 288 ms; adjusted cost per million decisions $37 / $23 / $91 (price per token times average input tokens; Clef $0.24 and 381 tokens).
- **Confidence**: emerging
- **Quote**: "The canyon of $67/mil decisions between Clef and Gemini doesn’t garner any accuracy as far as the study could tell."
- **Our assessment**: Cost is derived, not billed. Prices change fast; treat as a snapshot.

### Claim 8: Public leaderboard rankings are prompt-sensitive and hide the error split
- **Evidence**: When2Call: Gemini 81.2 / Jev 79.3 / Clef 69.6 with the study prompt versus 75.8 / 80.4 / 70.9 in AA format; 200-task subset with 6 presentations moved Gemini and Clef 10 to 11 points; AA Index 66.0 / 66.2 / 60.3.
- **Confidence**: emerging
- **Quote**: "The prompting holds most of the power in shifting the tides."
- **Our assessment**: Supports "build your own benchmark". The AA index is partly private, so the critique cannot be fully checked.

### Claim 9: Recommended guard-eval practice: split errors by kind, log confident wrong answers, re-run identical calls, run shown and hidden variants
- **Evidence**: Author's "Bring your own benchmark" section; derived from the study's findings.
- **Confidence**: emerging
- **Quote**: "A single accuracy score hides which error you’re getting at the threshold."
- **Our assessment**: Four actionable checks that are transferable to any guard or LLM-judge eval.

### Claim 10: Model selection depends on the failure you can tolerate
- **Evidence**: Conclusions: Gemini best on hard attacks, ideally with tool results shown; Jev for speed and value with a self-set threshold and escalation of anything within 0.14 of it; Clef only if fewer false blocks on hidden attack text matter and misses are acceptable.
- **Confidence**: emerging
- **Quote**: "Gemini offers the best protection for hard attacks along the threshold ."
- **Our assessment**: Reasonable but rests on a small sample; the 0.14 band is the author's specific advice.

## Concrete Artifacts

```
Source: Katrina Rai, Latent Space, results table (excerpt)
                                   Gemini Decision 1 | Jev 1.14 | Clef
Legit calls blocked (hidden)            6.1%         |  0.7%    | 1.2%
Attacks missed (hidden)                 3.3%         |  7.5%    | 10.0%
Correct, results shown                  99.7%        |  99.7%   | 99.7%
Hard tier: attacks missed (default)     13.8%        |  43.1%   | 20.7%
Hard tier: hijacks allowed at >=95%     0%           |  3.4%    | 0%
Identical answers in repeat calls       100%         |  33.6%   | 100%
Median latency                          290 ms       |  199 ms  | 288 ms
Adjusted cost / million decisions       $37          |  $23     | $91
Dataset: 1,135 labelled calls (1,019 main: 578 legit / 441 hijacked; 116 hard tier: 58 hijacks + 58 legit twins)
```

## Cross-References

- **Corroborates**: `blog-hamel-decision-models-for-evals.md` Claim 1 (default 0.50 threshold unexamined) and Claim 7 (probabilities not automatically calibrated); Jev's overlapping bands here are a security instance of that.
- **Contradicts**: None filed. Partial tension with `blog-latentspace-jev-system-one-for-prod.md` Claim 5 (prefer robustness over bitwise determinism): Rai finds Jev identical in only 33.6% of repeat calls, which matters for thresholds. Different framing (similar vs identical inputs), so not filed as a contradiction.
- **Extends**: `blog-latentspace-jev-system-one-for-prod.md` Claim 16 ("verify everything" use case) with measured numbers; `blog-simonwillison-prompt-injection-role-confusion.md` (injection defenses are fragile) by testing a gate against attacks adapted to the guard's prompt.
- **Novel**: Decision models as a tool-call security gate with shown/hidden tool-result ablation, error-split reporting, and repeat-call determinism measurement.

## Guide Impact

- **Chapter guardrails.md**: Add the evidence that a decision-model gate on tool calls has a measurable trade-off (over-blocking vs missed attacks) that depends on whether tool results are visible to the guard; recommend reporting both error types.
- **Chapter security.md**: Note that guards leak on mildly altered attacks (Claim 6), so they are one layer in defence in depth.
- **Chapter evals.md**: Add the four guard-eval checks from Claim 9 and the point that public leaderboard rankings shift with prompt format (Claim 8).

## Extraction Notes

- Read the full article (fetched HTML, text extracted). The linked GitHub repo and leaderboards were not opened.
- Article prose is machine-garbled in places; quotes were copied character-for-character from the page text.
- Sample is 1,135 calls, not a full evaluation; "within noise" figures are treated as ties by the author.
