---
source_url: https://arxiv.org/abs/2608.21382
source_type: paper
title: "There Is No Neutral Harness: Modern LLM Leaderboards Are Manufactured by Config-Fragile Items"
author: V.S. Raghu Parupudi
date_published: 2026-07-17
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: emerging
issue: "#5256"
---

# There Is No Neutral Harness: Modern LLM Leaderboards Are Manufactured by Config-Fragile Items

> A single-author arXiv paper showing that, for four-option multiple-choice benchmarks, 26 equally defensible harness configurations move one model's score from 31% to 89%, make adjacent-model orderings rest on config-fragile items, and let 4 of 12 models be crowned champion. It is about static-benchmark harnesses, not coding-agent scaffolds, and proposes no "Harness Card".

## Source Context

- **Type**: paper (arXiv 2608.21382v1, cs.AI, CC BY 4.0). Read in full via the arXiv HTML version (abstract, §1-7, appendix headings).
- **Author credibility**: V.S. Raghu Parupudi; sole author, no affiliation visible in the HTML. Not peer-reviewed as far as we can tell. Credibility rests on the design: matched comparison (fixed items, weights, greedy decoding), every number regenerable from released per-item records and an analysis script (github.com/NikolaTesla-007/fragility-grid), and an unusually candid Limitations section.
- **Scope**: 12 open-weight instruction-tuned models (3B-70B; Qwen, Llama, Gemma, Mistral) x 3,679 four-option items (ARC, HellaSwag, MMLU, TruthfulQA) x 26 harness configurations (option order, prompt format, scoring method). Greedy, zero-shot. It does NOT test open-ended generation, code, agentic tasks, few-shot, chain-of-thought, or frontier proprietary models.

## Extracted Claims

### Claim 1: With weights and items fixed, a model's benchmark score is a band, not a point (gemma4-31b: 31% to 89% on harness alone)
- **Evidence**: Table 1 (min/max single-configuration accuracy for all 12 models). gemma4-31b: reference 0.880, min 0.306, max 0.886. Figure 1 caption: robust-to-optimistic band for gemma4-31b is 0.04 to 0.98. Robust accuracy (correct under all 26 configurations) is at most 0.215 for any model.
- **Confidence**: emerging (clear, reproducible measurement; one paper, MCQ only)
- **Quote**: "gemma4-31b, with fixed weights and fixed items, scores between 31 and 89 percent depending only on the harness."
- **Our assessment**: Believable and well-controlled. Caveat: the 31% floor is produced by a likelihood-cloze configuration, and the author concedes "a single family of scorers produces much of the effect". The more conservative headline is the 0.85 mean config-lucky fraction (below).

### Claim 2: On average 85% of the answers a model gets credit for can be flipped to wrong by an equally valid configuration
- **Evidence**: "Config-lucky" fraction per model in Table 1 ranges 0.731 to 0.964; mean 0.85. Top-ranked gemma4-31b has the widest spread (0.580), so instability is not a weak-model symptom.
- **Confidence**: emerging
- **Quote**: "Across the roster, 85 percent of the answers a model gets credit for can be flipped to wrong by an equally valid configuration."
- **Our assessment**: Strong framing for evals chapter: a single score is "credited conditionally". Depends on the grid including generation-vs-likelihood scoring; a reader who excludes likelihood scoring would see a smaller effect (author says so).

### Claim 3: Adjacent models on the leaderboard are tied on the items both answer stably; config-fragile items carry 95.7% of a pair's gap on average
- **Evidence**: Table 2 decomposes the 11 adjacent pairs. 5 pairs answer identically on their jointly robust items (72-336 items), 4 differ on exactly one item, 2 disagree both ways and net to zero. 10 pairs have nonzero reference gaps, all ordered anyway. Pooled rather than averaged, the fragile share rises to 99.7%.
- **Confidence**: emerging
- **Quote**: "config-fragile items carry 95.7 percent of a pair's gap on average"
- **Our assessment**: Novel decomposition (author: "first decomposition of a leaderboard gap into robust and fragile mass"). The robust sets are small and the bootstrap interval is "consistent with the claim but is not independent evidence" per the author. Treat as "ordering is unidentified by stable items", not "models are equal"; the author explicitly disowns the latter.

### Claim 4: Choosing a harness is choosing a winner: 4 of 12 models reach rank one under some configuration, 8 reach the top three
- **Evidence**: §4.3, Appendix A.7. gemma4-31b tops 16 of 26 configs (median margin 181.5 items of 3,679), qwen3-14b tops 8 (median 98.5), llama3.3-70b and mixtral-8x7b top one each by 1 and 3 items. mixtral-8x7b is 11th of 12 under the reference harness and first under a likelihood config. Dropping TruthfulQA (construction artifact) cuts the champion count from 4 to 3.
- **Confidence**: emerging
- **Quote**: "Four of the 12 models reach rank one under some configuration and 8 reach the top three, so the choice of harness selects the winner."
- **Our assessment**: The "4" is soft (two champions win by coin-flip margins); the robust part is the two major champions split by prompt template. Concrete, memorable: letter labels vs digit labels flips the winner under all 6 option orders.

### Claim 5: A trivial label change (letters vs digits, same stem and orderings) flips which of two leading models wins
- **Evidence**: gemma4-31b wins all 6 plain-letter and all 6 parenthesized-letter configurations; qwen3-14b wins all 6 digit-labeled ones.
- **Confidence**: emerging
- **Quote**: "In the matched pair of templates that differ in their labels, letter against digit with the same question stem and the same orderings, the winner flips under every one of the 6 option orders."
- **Our assessment**: Directly usable as an illustration that prompt-surface choices are part of the measurement.

### Claim 6: The scoring method (generated text vs per-option likelihood) is the load-bearing axis, more than option order or prompt wording
- **Evidence**: Table 3. Mean axis-robust accuracy: ordering 0.60, format 0.40, scoring 0.31, joint 0.11. Scoring is the most destructive single axis for 9 of 12 models. The author notes scoring has the fewest configs (3 vs 6 and 4), so the ranking is conservative. Under likelihood scoring, the top pair becomes llama3.3-70b and mixtral-8x7b while gemma4-31b falls to 9th/10th.
- **Confidence**: emerging
- **Quote**: "The scoring choice, not the option order and not the prompt wording, is the load-bearing axis"
- **Our assessment**: Practical: when reading or running an eval, the first thing to disclose is scoring method. Limitation: the scoring axis is only two cloze stems vs generation, so one family of scorers drives it.

### Claim 7: Benchmark compression (keeping highly discriminative items) keeps the fragile items
- **Evidence**: Item discrimination correlates with fragility at 0.28 (95% CI 0.25-0.30); top-100 discriminative items have mean fragility 0.96 vs 0.85 overall. Cutting to 100 items raises champion count from 4 to 5.1 (random subset) and 5.7 (discrimination-selected, range 4-7). The author flags that 64 of 100 slots at the cutoff are set by tie-breaks, so rests the claim on the correlation and fragility gap, not the champion count.
- **Confidence**: emerging (modest correlation, tightly estimated; champion-count effect is "modest")
- **Quote**: "Compression does not remove harness sensitivity. It keeps the items that carry it"
- **Our assessment**: Relevant to anyone building a "small, cheap eval set" by picking the most discriminative items: stability across harness variants must be checked separately. Effect size (r=0.28) is modest; don't oversell.

### Claim 8: Four reporting changes follow
- **Evidence**: §4.6, derived from the measurements above; not itself tested.
- **Confidence**: emerging (recommendation, not an experiment)
- **Quote**: "A score should be reported as a band with its robust accuracy attached, since the band is what the data supports and the point is one draw from it."
- **Our assessment**: The other three: compare models on jointly robust items; disclose the harness in full, scoring method first; check a compressed benchmark for configuration stability. This is a disclosure recommendation in spirit, but the paper never uses the phrase "Harness Card" (see Extraction Notes).

### Claim 9: The paper's own explicit limits: MCQ-only, 12 open-weight models, greedy decoding, no agentic or code tasks
- **Evidence**: §5 Limitations.
- **Confidence**: settled (author's own scope statement)
- **Quote**: "We do not test open-ended generation, code, or agentic tasks, and we do not claim that a fragility grid would decompose their leaderboards the same way."
- **Our assessment**: Critical for the guide: this paper must not be cited as evidence about coding-agent scaffolds. It is evidence about the benchmark-harness layer beneath static evals.

### Claim 10: The author disclaims the strong reading
- **Evidence**: §2 and §7.
- **Confidence**: settled
- **Quote**: "We do not claim that these models are equally capable, and we do not claim that multiple-choice benchmarks carry no signal about capability."
- **Our assessment**: Guide prose should say "order of adjacent models is not identified", not "benchmarks are meaningless".

## Concrete Artifacts

```
Fragility grid (Parupudi, arXiv 2608.21382 §3.3)
- Option order: 6 orderings (original + 5 fixed shuffles)
- Prompt format: 4 generation formats (letters with periods, letters in parentheses,
  digit labels, explicit answer-letter instruction) + 2 likelihood cloze stems
- Scoring: generation (parsed) vs likelihood (length-normalized log-prob)
- 4 formats x 6 orderings = 24, + 2 cloze stems = 26 configurations
- Reference config: letter labels, original order, generation scoring
- Item classes: robust-correct (right under all 26), robust-wrong, config-fragile (flips)
- Decoding: greedy, temperature 0, zero-shot; vLLM
```

```
Table 3 (axis-robust accuracy, mean over 12 models; source Table 3)
Ordering 0.598 | Format 0.396 | Scoring 0.314 | Joint 0.108
```

```
Released: https://github.com/NikolaTesla-007/fragility-grid
48 per-item record files (26 correctness bits per item per model), analysis script
with unit tests, figure code; regenerates in ~10 s on CPU. MIT license.
```

## Cross-References

- **Corroborates**: `blog-danluu-agentic-test-processes-llm-benchmarks.md` Claim 9 (summary benchmark numbers and rankings are close to meaningless for model choice; swapping a few tasks flips the leaderboard) and Claim 7 (run-to-run variance too large for single runs). This paper supplies a controlled, item-level mechanism for the same conclusion on MCQ benchmarks. `blog-cursor-reward-hacking-benchmarks.md` Claim 6 (published scores drop sharply under strict harness conditions) is a coding-agent analogue of "the harness is part of the score".
- **Contradicts**: `source-notes/blog-latentspace-ainews-jalapeno-hotchips.md` Claim 7 attributes to a paper titled "There Is No Neutral Harness" findings about "swapping harnesses could move scores far more than swapping models, with model-pair rankings flipping across scaffolds" and "a structured Harness Card disclosure standard". This is a factual misattribution, not a position contradiction, so no contradiction issue was filed: the abstract and full text of 2608.21382 contain no "Harness Card" (zero matches in the HTML), and it studies MCQ benchmark harnesses, not agent scaffolds. The agent-harness claims match a different paper, arXiv 2605.23950 "Stop Comparing LLM Agents Without Disclosing the Harness" (position paper; "Binding Constraint Thesis", "harness-aware evaluation framework with a disclosure standard and a variance decomposition protocol", model ranking reversal cases), which we checked via the arXiv API abstract only. The AINews note appears to have conflated the two titles.
- **Extends**: `blog-latentspace-ainews-jalapeno-hotchips.md` (replaces secondhand summary with the actual paper); `blog-fowler-jain-are-harnesses-worth-the-cost.md` is about agent harnesses (different sense of "harness"); no overlap.
- **Novel**: Item-level decomposition of leaderboard gaps into robust vs fragile mass; the "champion set" statistic; evidence that discrimination-based benchmark compression selects fragile items; ranking of harness axes with scoring method first.

## Guide Impact

- **Chapter evals (`guide/evals.md` ~line 85, "The harness is part of the score")**: The paragraph currently says the digest's paper finding is "swapping harnesses could move scores far more than swapping models" and that the paper's identity was unchecked. Recommend: (a) cite this note for the actual finding (scores are bands; 31-89% for one model; 85% of credited answers config-lucky; 4/12 champions) and state it concerns MCQ benchmark harnesses; (b) drop the "Harness Card" attribution to this title; (c) if the agent-harness disclosure claim is wanted, source it from 2605.23950, which needs its own source note.
- **Chapter evals**: Add the practical rule from §4.6: report scoring method first when disclosing an eval harness; when compressing an eval set by discrimination, test stability across harness variants.
- **`guide/SOURCES.md` line 108 and `source-notes/blog-latentspace-ainews-jalapeno-hotchips.md` Claim 7/line ~378**: correct the attribution (Smith/maintainer action; this Miner does not edit either).
- **Chapter harness**: Do not cite this paper for coding-agent scaffold variance; limitation in Claim 9.

## Extraction Notes

- Read the full arXiv HTML version (main text, tables, figure captions, limitations); appendix A body was not read in detail beyond its headings, and Appendix A.7/A.9 figures are cited from the main text.
- Searched the page for "Harness Card": 0 matches. The paper's disclosure recommendation (§4.6) is generic.
- 2605.23950 was checked by abstract only via the arXiv API, not read in full.
- Issue-body figures (31-89%, 95.7%, 0.28 CI 0.25-0.30, 4 of 12) all confirmed against the paper.
