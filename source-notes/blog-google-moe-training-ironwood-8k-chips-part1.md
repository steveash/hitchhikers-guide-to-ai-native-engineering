---
source_url: https://developers.googleblog.com/benchmarking-moe-training-on-ironwood-part-1-scaling-to-8k-chips/
source_type: blog-post
title: "Benchmarking MoE Training on Ironwood, Part 1: Scaling to 8K Chips"
author: "Ran Ran, Vaibhav Singh, Matt Davidow, et al. (Google Cloud / Google for Developers performance engineering)"
date_published: 2026-11-30
date_extracted: 2026-12-01
last_checked: 2026-12-01
status: current
confidence_overall: emerging
issue: "#5028"
---

# Benchmarking MoE Training on Ironwood, Part 1: Scaling to 8K Chips

> A first-party Google ML-systems report on pre-training DeepSeek-V3 671B on up to 8,192 Ironwood TPUs; its value to this guide is the measurement methodology (fixed model/data/batch/target loss, time-to-train as the metric, roofline-then-profile loop, bottleneck attribution), not the TPU/JAX/Pallas specifics, which are out of scope.

## Source Context

- **Type**: blog-post (Google Developers Blog, Nov 30, 2026; Part 1 of a series, Part 2 on a "batch-split schedule" is promised but not yet published/mined). Discovered via the trusted `google-developers` feed.
- **Author credibility**: Nine named Google engineers (Staff/Senior Staff-level lead authors) plus ~25 acknowledged contributors; reproducible recipes are published in the MaxText repo. First-party, so results are self-reported and favorable to Ironwood; no independent replication.
- **Scope**: Covers the "FSDP + EP track" (fully sharded data parallelism + expert parallelism) in MaxText/JAX: results, strong-scaling analysis, five optimization categories (kernels, FP8, chunking, tuning, warm-up) and five carry-over lessons. It does not cover the batch-split schedule (Part 2), and it has nothing about AI-assisted software engineering. Per triage guidance, TPU/Pallas kernel details are recorded as context only.

## Extracted Claims

### Claim 1: Benchmark design: hold everything fixed except chip count and measure wall-clock time-to-target, not raw throughput
- **Evidence**: DeepSeek-V3 671B; global batch 16,384 sequences x 4,096 tokens at every scale; each run stops at the first eval at or below log perplexity 3.6; measured at 2,048 / 4,096 / 8,192 chips. Headline: 1.70 minutes on 8,192 chips.
- **Confidence**: settled (as methodology); the specific numbers are anecdotal/first-party
- **Quote**: "Holding the model, dataset, global batch size, and target validation loss fixed, we measured time to train—the wall-clock time to reach that target—at 2,048, 4,096, and 8,192 chips."
- **Our assessment**: A clean example of defining a stopping criterion so a benchmark measures outcome, not activity. Transferable analogy for evaluating AI-assisted workflows (time-to-accepted-result vs. tokens/s or lines generated), but it is an analogy; the source does not make that claim.

### Claim 2: Scaling efficiency is 96% (2k to 4k) and 74% (2k to 8k) on convergence, with 56% EMFU at 2,048 chips
- **Evidence**: Headline results paragraph; "effective" MFU accounts for the convergence-based metric. Internal runs showed near 100% efficiency 512 to 2,048 chips via gradient accumulation.
- **Confidence**: anecdotal (single-vendor, self-reported)
- **Quote**: "Convergence scaling efficiency was 96% from 2,048 to 4,096 chips and 74% from 2,048 to 8,192 chips."
- **Our assessment**: Credible as a data point, but note the post itself reports other, different efficiency figures (81% at 4,096 and 66% at 8,192 relative to 512 chips for the fastest configuration; 56% EMFU headline vs 42.8% EMFU in the Results section for the FSDP+EP track alone). The baselines and tracks differ (headline numbers include the Part 2 batch-split schedule); readers must track the baseline when comparing.

### Claim 3: One week of profile-driven optimization raised per-chip throughput 1.56-1.82x
- **Evidence**: Results list: 2,048 chips 2,057 to 3,736 tokens/s/chip (+82%, EMFU 42.8%); 4,096 chips 1,971 to 3,084 (+56%, 34.9%); 8,192 chips 1,568 to 2,501 (+60%, 28.9%).
- **Confidence**: anecdotal
- **Quote**: "In one week of optimization, from September 28 to October 5, the FSDP + EP track raised throughput per chip by 1.56–1.82× at all three scales while keeping the model, dataset, global batch size, and target loss unchanged."
- **Our assessment**: The "keeping ... unchanged" clause is the important discipline: gains are claimed only under invariant quality targets.

### Claim 4: Optimization loop is roofline bound first, then profile, fix the largest gap, re-measure
- **Evidence**: Described in the Optimization section; each optimization is documented as bottleneck, mechanism, gain.
- **Confidence**: settled (general performance-engineering practice), emerging as evidence here
- **Quote**: "Then we profiled the step, picked the largest gap between measured and achievable time, optimized it, and measured again."
- **Our assessment**: Standard but well-stated. The pairing of a theoretical bound with measured profile is what prevents optimizing the wrong thing; this mirrors the roofline approach in the existing TPU microbenchmark note.

### Claim 5: FP8's biggest win came from quantized collectives, not faster matmuls
- **Evidence**: 512 chips, PBS=1: step time 4.375 s to 3.015 s (-31%). Switching matmuls to FP8 saved only 4.7%; compute accounts for 19% of total saving; 68% came from quantized-collective features; static scaling and weight layout 13%.
- **Confidence**: emerging (single ablation on one configuration; the post warns the split is config-dependent)
- **Quote**: "About two-thirds (68%) came from quantized-collective features."
- **Our assessment**: The most transferable "profile before you optimize" case study in the post: the intuitive explanation (faster math) explained under 5% of the gain. We accept it for this configuration; the authors themselves caveat that the split shifts with batch size and sharding.

### Claim 6: Most of the 8,192-chip efficiency loss is from shrinking per-device batch, not from adding chips
- **Evidence**: Fastest configuration scaling efficiency falls to 81% at 4,096 and 66% at 8,192 vs 512 chips; but PBS 1 at 8,192 chips is still 89% of linear relative to PBS 1 at 512 chips. PBS 2 runs 6-9% slower than PBS 4, PBS 1 runs 33-35% slower.
- **Confidence**: emerging
- **Quote**: "Most of the loss at 8,192 chips comes from the smaller PBS, not from the extra chips: compared with PBS 1 at 512 chips, the PBS 1 run at 8,192 chips still reaches 89% of linear scaling."
- **Our assessment**: A good example of attribution by controlled comparison (holding one variable, PBS, constant). Confounder-separation technique generalizes.

### Claim 7: At fixed per-device batch, run time is linear in gradient-accumulation steps with a small fixed overhead
- **Evidence**: Linear fit with R^2 > 0.999; fixed 15-30 s per run of once-per-step work; 1.93-2.07x speedup per chip doubling up to 2,048 chips.
- **Confidence**: emerging
- **Quote**: "At a fixed PBS, end-to-end time is a straight line in GA (R² > 0.999)."
- **Our assessment**: Uses a simple cost model fitted to data to explain scaling behavior and predict where it breaks; good practice.

### Claim 8: Time-to-train benchmarks must count startup cost (first step 55 s vs 4 s steady state)
- **Evidence**: At 8,192 chips the first step took about 55 s vs about 4 s steady state, mostly waiting on data (TFDS file assignment, dataset resharded 2,048 to 16,384 files) and post-clock compilation (now pre-compiled on synthetic data).
- **Confidence**: anecdotal
- **Quote**: "We measure time to train from the start of training, so a slow first step counts directly toward it."
- **Our assessment**: Illustrates that the metric definition changes what gets optimized. At a 1.70-minute total, a 55 s first step would be a large fraction of the result.

### Claim 9: Sharding choice (heavy FSDP + modest EP; no TP/PP) was driven by arithmetic intensity and communication costs
- **Evidence**: Pure FSDP at 8,192 chips would all-gather all 256 experts' weights per layer and make expert matmuls HBM-bound; EP pools tokens. TP rejected for lower arithmetic intensity; PP because bubbles outweighed savings.
- **Confidence**: emerging
- **Quote**: "We ruled out tensor parallelism (TP), which lowers arithmetic intensity on the small expert dimension (see the"
- **Our assessment**: Hardware/model-specific; out of scope for the guide. Recorded as context only.

### Claim 10: Make dropless MoE routing cheap via a capped buffer plus fallback
- **Evidence**: `ragged_buffer_factor` sizes the buffer between balanced and worst-case (EP times balanced); two fallback modes via `moe_dropless_fallback`.
- **Confidence**: emerging
- **Quote**: "Choose the fallback by how often overflows happen: replaying the whole step is cheapest when they're rare, and a per-layer dropless path is better when they're frequent."
- **Our assessment**: ML-systems specific. The general principle (choose the fallback by measured failure frequency) is mildly transferable.

### Claim 11: The remaining bottleneck (exposed EP reduce-scatter at 8,192 chips) is explicitly left unsolved in this post
- **Evidence**: Authors state the FSDP+EP track cannot hide every collective; Part 2's batch-split schedule claimed to hide nearly all.
- **Confidence**: anecdotal (claim about Part 2 is unverified here)
- **Quote**: "This track could not hide every collective."
- **Our assessment**: Credit for reporting the residual limit up front. Part 2 claims remain untested by this note.

## Concrete Artifacts

```
Per-chip throughput, FSDP + EP track alone (Results, source post):
2,048 chips: about 2,057 -> 3,736 tokens/s/chip (+82%), EMFU 42.8%
4,096 chips: about 1,971 -> 3,084 tokens/s/chip (+56%), EMFU 34.9%
8,192 chips: about 1,568 -> 2,501 tokens/s/chip (+60%), EMFU 28.9%

Batch identity (Scaling section): chips x 2 x PBS x GA = 16,384
FP8 ablation, 512 chips, PBS=1: step time 4.375 s -> 3.015 s (-31%)
  matmul-to-FP8 only: 4.7%; compute total 19%; quantized collectives 68%; static scaling/layout 13%
Warm-up: first step ~55 s vs ~4 s steady state at 8,192 chips
Reproduction recipes: MaxText repo, benchmarks/deepseek3_671b_tpu7x
```

## Cross-References

- **Corroborates**: `blog-google-tpu-microbenchmarks-roofline.md`: both advocate bounding achievable performance from hardware limits and then measuring against it. `blog-google-qwen35-ironwood-moe-optimization.md`: same platform (Ironwood) and the same pattern of documenting each optimization as bottleneck, mechanism, gain; this note is training-side, that one is inference-side.
- **Contradicts**: none found.
- **Extends**: `blog-google-tpu-model-design-codesign-guide.md` (TPU hardware/model co-design background) with a large-scale training case.
- **Novel**: The corpus has no pre-training-scale systems content. New here: time-to-target benchmark design with explicit stopping criterion, startup cost counted in the metric, and attribution of scaling loss to per-device batch rather than chip count.

## Guide Impact

- **Chapter 00 (principles)**: At most a supporting example for "identify the bottleneck before optimizing": the FP8 ablation, where matmul speed was only 4.7% of a 31% gain. Low priority, optional.
- **Chapter 03 (verification)**: Optional analogy: define a fixed stopping criterion and measure time-to-target (including startup) rather than throughput. Should be labelled as an analogy by the guide, since the source is not about agentic engineering.
- **No other chapter changes.** No chapter covers large-scale pre-training; do not add TPU/MoE specifics.

## Extraction Notes

- Read the full post (fetched raw HTML and read extracted text); figures/tables (Figures 1-5, Tables 1-2) are images or not in the text, so only numbers stated in prose are used. Linked "arithmetic intensity guide" not followed.
- Claim 9's quote is a truncated fragment of one sentence because a link interrupts it in the source.
- Triage rated chapter fit as weak; this note is intentionally scoped to methodology plus headline numbers.
- Part 2 not yet available; claims about the batch-split schedule are unverified.
