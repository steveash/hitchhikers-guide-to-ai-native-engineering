---
source_url: https://developers.googleblog.com/benchmarking-moe-training-on-ironwood-part-2-pursuing-peak-performance/
source_type: blog-post
title: "Benchmarking MoE Training on Ironwood, Part 2: Pursuing peak performance"
author: "Kevin Wang, Jesse Lu, Caitlin Stanton, Daniel Mandragona (Google)"
date_published: 2026-12-02
date_extracted: 2026-12-03
last_checked: 2026-12-03
status: current
confidence_overall: emerging
issue: "#5068"
---

# Benchmarking MoE Training on Ironwood, Part 2: Pursuing peak performance

> Part 2 of a first-party Google ML-systems series: a batch-split (two interleaved microbatches) schedule hides communication under compute at 8,192 chips; its value to this guide is a transferable "when one stream can't hide latency, interleave two independent ones" principle plus a bottleneck-ordered optimization sequence, not the TPU/JAX/XLA specifics.

## Source Context

- **Type**: blog-post (Google Developers Blog, Dec 2, 2026). Direct follow-on to `blog-google-moe-training-ironwood-8k-chips-part1.md`, which flagged this post as promised but unmined.
- **Author credibility**: Four named Google engineers (one Staff SWE) plus ~25 acknowledged contributors; code is released in MaxText. First-party, self-reported, no independent replication.
- **Scope**: Batch-split scheduling, final sharding scheme, JAX/XLA implementation (phase barriers, SparseCore pinning, pipelined scan, custom post-scheduler pass), and three post-communication bottlenecks (HBM capacity, HBM bandwidth, TensorCore time). Gaps: no global batch size, sequence length, EMFU formula, or per-optimization ablation numbers in this post (Part 1 holds the benchmark setup). Nothing about AI-assisted software engineering. TPU/XLA/SparseCore/Tokamax details are context only.

## Extracted Claims

### Claim 1: Headline results are 4,997 / 4,790 / 3,689 tokens/sec/chip and 57% / 55% / 45% EMFU at 2,048 / 4,096 / 8,192 chips
- **Evidence**: DeepSeek-V3 671B pretraining on Ironwood (TPU7x), every run within a single ICI domain; self-reported.
- **Confidence**: anecdotal (single vendor, no replication, EMFU formula not given)
- **Quote**: "achieving 4,997, 4,790, and 3,689 tokens/sec/chip and an effective model FLOPs utilization (EMFU) of 57%, 55%, and 45%, respectively."
- **Our assessment**: Credible as a data point. Note the Part 1 note records a 56% EMFU headline at 2,048 chips and 42.8% for FSDP+EP alone; this post's 57% reflects the added batch-split work. Baselines differ between posts, so compare carefully. Efficiency still falls to 45% at 8k chips, so the schedule reduces but does not remove scale loss.

### Claim 2: Strong scaling shrinks compute per device but not communication, so idle time appears at scale
- **Evidence**: Global batch fixed; at 8,192 chips PDBS is one sequence. Weight all-gather cost does not shrink with PDBS.
- **Confidence**: emerging
- **Quote**: "Each chip however still needs to do almost the same amount of communication, even though compute is decreasing."
- **Our assessment**: Explains the Part 1 finding (loss attributed to smaller per-device batch) mechanistically. A generally applicable Amdahl-style framing: fixed per-worker overhead dominates as work is divided more finely.

### Claim 3: Reducing one kind of communication raises the other, so no single parallelism setting hides both without restructuring the schedule
- **Evidence**: Higher EP lowers weight all-gather but increases multi-hop token traffic on the 3D torus; low EP leaves weight gather longer than layer compute; high EP exposes dispatch/combine.
- **Confidence**: emerging (argued, illustrated with non-to-scale figures, no measurements of the two failure modes)
- **Quote**: "This means that at 8,192 chips, there is no EP degree that hides both kinds of communication without batch-split scheduling (Figure 2)."
- **Our assessment**: A good example of a tuning knob with opposing costs, where the fix is a scheduling change rather than a better setting. The claim is argued from a model, not shown by sweep data in the post.

### Claim 4: Batch-split schedule: pipeline weight prefetch, split into two independent microbatches, interleave offset by one stage, then shift next layer's MB0 attention into the current layer's tail
- **Evidence**: Stepwise construction with Figures 3-8; claimed result is no TensorCore or SparseCore idle time. The post gives no before/after number for the schedule alone.
- **Confidence**: emerging
- **Quote**: "Splitting the batch into two interleaved microbatches lets us hide each microbatch's communication under the other's compute."
- **Our assessment**: The transferable core: a single dependency chain forces idle waits; two independent chains offset by one stage let each wait hide under the other's work. Applies by analogy to pipelined agent workflows (e.g., running independent tasks while another waits on slow I/O or CI), but the source makes no such claim and the gain for this method is not isolated numerically.

### Claim 5: Microbatches must be independent, which forced a design change in attention at PDBS 1
- **Evidence**: At PDBS 1, each device processes two half-sequences from different sequences; attention needs a whole sequence, so heads are sharded across the two chiplets (64 of 128 heads each) with latents all-gathered over the D2D link.
- **Confidence**: anecdotal
- **Quote**: "Because batch-split scheduling requires both microbatches to be independent, they must come from different sequences, so each device actually processes two half-sequences rather than one full sequence."
- **Our assessment**: Illustrates that an overlap trick has hard independence preconditions that ripple into other components.

### Claim 6: Keep different traffic classes on disjoint links and separate engines to avoid contention
- **Evidence**: Token traffic on X and D2D link, weights on Y and Z; token collectives pinned to SparseCore 0, weight collectives to SparseCore 1 because each SparseCore runs collectives one at a time.
- **Confidence**: emerging
- **Quote**: "Under batch-split scheduling, the token links are busy almost all the time, so keeping weight traffic off them avoids contention even with full overlap."
- **Our assessment**: Resource isolation of workloads with different latency profiles is a general principle; specifics are hardware-bound.

### Claim 7: The default compiler scheduler does not know about the intended interleaving, so the schedule had to be enforced explicitly
- **Evidence**: Eight phases separated by optimization barriers; a custom post-scheduler pass that starts collectives early, finishes them late, and keeps start order equal to need order per FIFO SparseCore; the pass only reorders so cannot change numerics.
- **Confidence**: emerging
- **Quote**: "XLA schedules a program for good general-case performance, but it has no notion of two microbatches that must interleave, so we had to enforce this schedule ourselves."
- **Our assessment**: A useful pattern: constrain order coarsely (barriers) and leave local freedom to the tool, plus a transform that is provably semantics-preserving. Authors also report XLA "often started them later than necessary and waited earlier than necessary", i.e., default automation left measurable performance on the table.

### Claim 8: Once communication was hidden, the bottleneck moved; the authors then tackled three new ones in order (HBM capacity, HBM bandwidth, TensorCore time)
- **Evidence**: Section structure; each is described with its mechanism and fix.
- **Confidence**: emerging
- **Quote**: "With communication hidden, step time was now determined by what each TensorCore does, and there were three primary remaining bottlenecks."
- **Our assessment**: Restates the bottleneck-shifts-after-each-fix loop from Part 1 (Claim 4). No per-optimization gains are quantified here, so we cannot rank their contributions.

### Claim 9: Dropless MoE does not require worst-case buffers; chunked processing and a shared activation bank cut ragged-buffer memory from 16x to 3x to about 1.2x
- **Evidence**: At EP=16 buffers sized 16x average load; iterative MoE tuned to 3x (never needed to loop in their runs); one bank shared across 58 MoE layers sized to 1.2x average load per layer, enabling saved activations instead of recomputation.
- **Confidence**: emerging
- **Quote**: "This brought the HBM usage for each ragged buffer from 16× to 3× the average number of tokens per device."
- **Our assessment**: Specific, checkable numbers; the "tuned so overflow never happened in practice" caveat means correctness relies on a fallback path (overflow rows go to scratch and are recomputed) that was not exercised. ML-systems specific.

### Claim 10: Data layout determines bandwidth: storing tokens as [B, D/128, 128] makes each token a single DMA, and shapes can force the layout the kernels expect
- **Evidence**: 2D [B, D] tile holds slices of eight tokens so moving one token needs strided ops and relayouts; compiler default tiling mismatched kernels, and layouts do not propagate through loop carries, so boundaries became relayout copies. No measured gain given.
- **Confidence**: anecdotal
- **Quote**: "Make the shape force the layout."
- **Our assessment**: Hardware-specific; recorded as context. The generalizable lesson is that invisible implicit conversions at boundaries can silently consume a bottleneck resource.

### Claim 11: Fusing gather/scatter/quantization into the matmul and attention kernels removes HBM round trips
- **Evidence**: First GMM gathers rows, applies SwiGLU, routing weight and FP8 quantization before writing; second does top-k scatter-add on output; attention extended with non-square-tile diagonal skipping and fused QKV up-projection kernels. No numbers.
- **Confidence**: anecdotal
- **Quote**: "The permuted token buffer never exists in HBM: token gather and scatter latency nearly disappears, and the matmuls barely slow down."
- **Our assessment**: Plausible, standard kernel-fusion practice; unquantified in this post.

### Claim 12: Authors' four takeaways
- **Evidence**: Summary section; they are restatements of the claims above.
- **Confidence**: emerging
- **Quote**: "When one stream cannot hide communication, interleave two."
- **Our assessment**: The other three (size ragged buffers for tokens that exist; align tokens to whole tiles; fuse data movement into compute) are TPU/MoE specific. Only the first generalizes.

## Concrete Artifacts

```
Source: Part 2 post, Overview and Summary
Throughput (tokens/sec/chip): 2,048 chips 4,997 | 4,096 chips 4,790 | 8,192 chips 3,689
EMFU:                         2,048 chips 57%    | 4,096 chips 55%    | 8,192 chips 45%

Batch-split schedule (Source: "4 steps to batch-split")
1. Pipeline weight communication (prefetch next layer's weights on SC1)
2. Microbatch (two half-size microbatches, run back to back)
3. Interleave (offset by one stage)
4. Shift (next layer's MB0 attention runs during current layer's MB1 combine)

Final sharding (Source: "Final sharding scheme")
EP=16 over X axis (8 chips) x 2 chiplets; 2D FSDP over Y and Z (1,024-way at 8,192 chips)
Token traffic: X + D2D link, SparseCore 0; weight traffic: Y and Z, SparseCore 1

Ragged buffer memory (Source: "HBM capacity"): 16x -> 3x (iterative MoE) -> ~1.2x per layer (shared bank, 58 MoE layers)
Token layout: [B, D] -> [B, D/128, 128]; carry buffers as [N/8, 8, D]
Code: MaxText repository (per post)
```

## Cross-References

- **Corroborates**: `blog-google-moe-training-ironwood-8k-chips-part1.md` Claim 6 (loss at 8,192 chips tied to small per-device batch): this post supplies the mechanism (fixed communication vs shrinking compute per device). Also its Claim 4 (find largest gap, fix, re-measure): here the bottleneck explicitly moves from communication to HBM and TensorCore time after the fix. `blog-google-tpu-microbenchmarks-roofline.md`: same hardware-bound reasoning about what can hide under what.
- **Contradicts**: none found. Minor numeric difference: Part 1 reports a 56% EMFU headline at 2,048 chips while this post reports 57%; this is a different/updated configuration, not a conceptual conflict, so no contradiction issue was filed.
- **Extends**: `blog-google-moe-training-ironwood-8k-chips-part1.md` Claim 11 (the exposed EP reduce-scatter left unsolved there): this post is the promised batch-split solution. Also `blog-google-torchtpu-torchtitan-tpu-optimization.md` for the TPU-side compute/communication overlap topic.
- **Novel**: The two-interleaved-microbatches schedule with a shifted attention phase, the observation that EP degree trades weight traffic against token traffic with no single hiding setting, and the shared-bank approach to ragged activation memory. The corpus has no other pre-training scheduling content.

## Guide Impact

- **Chapter 00 (principles)**: At most an optional analogy: "when a single dependency chain forces idle waits, interleave two independent chains." Must be labelled as an analogy; the source is not about agentic engineering. Low priority.
- **Chapter 03 (verification/measurement)**: Optional supporting example that bottlenecks move after each fix, and that gains must be re-measured; but this post lacks per-optimization numbers, so Part 1's FP8 ablation is the better citation.
- **No other chapter changes.** Do not add TPU/MoE specifics.

## Extraction Notes

- Fetched the raw HTML and read the full extracted text (about 28k characters); the web summarizer refused verbatim output, so quotes were copied from the raw text. Figures (1-15) are images; only prose is used. No sub-pages followed; Part 1 was already mined.
- Missing from the post: global batch size, sequence length, EMFU definition, per-technique before/after gains. Results are not presented as settled.
- Triage suggested extending the Part 1 note; a separate note was written because the Part 2 claims are distinct and numbered claims here can be cited independently.
