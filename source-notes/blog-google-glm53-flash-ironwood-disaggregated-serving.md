---
source_url: https://developers.googleblog.com/disaggregated-serving-for-hybrid-moe-models-scaling-glm-53-flash-on-ironwood-tpu-with-sglang-torchtpu/
source_type: blog-post
title: "Disaggregated Serving for Hybrid MoE Models: Scaling GLM-5.3-Flash on Ironwood TPU with SGLang-TorchTPU"
author: "Linkun Chen (Google), Qinghan Chen and Haolin Fu (RadixArk)"
date_published: 2026-12-22
date_extracted: 2026-12-23
last_checked: 2026-12-23
status: current
confidence_overall: emerging
issue: "#5850"
---

# Disaggregated Serving for Hybrid MoE Models: Scaling GLM-5.3-Flash on Ironwood TPU with SGLang-TorchTPU

> A vendor-authored serving-infrastructure report giving per-chip throughput numbers for disaggregated prefill/decode (P/D) serving of a hybrid KDA/DSA/MoE model on a 1M-context agentic coding workload, plus a capacity-matching rule for choosing the P/D ratio and evidence that horizontal replicas beat multi-host prefill engines.

## Source Context

- **Type**: blog-post (Google Developers Blog, Dec. 22, 2026; found via the trusted `google-developers` feed).
- **Author credibility**: One Google ML engineer plus two RadixArk (SGLang) engineers, with 20 named contributors. Dense, quantitative engineering report; not marketing copy. Still single-vendor, self-reported, and it was submitted to InferenceX but not independently reproduced here.
- **Scope**: Kernel heuristics, PP8 prefill, TP8/EP1+DCP decode, P/D ratios, and scaling prefill past one host, all on Ironwood TPU with one model and one workload. It does not cover GPUs, other models, cost in dollars, or short-context workloads. No sub-pages were followed (the post is self-contained).

## Extracted Claims

### Claim 1: Disaggregated P/D serving beat colocated TP8/EP1 on per-chip throughput across the interactivity range
- **Evidence**: 1-hour steady-state benchmarks, 11 operating points across five topologies, 1M-context agentic coding workload with real speculative decoding.
- **Confidence**: emerging
- **Quote**: "disaggregated serving on Ironwood TPU reaches 45,481 tok/s/chip at 71.6 p90 interactivity on 1P2D (12 chips)"
- **Our assessment**: Credible as a data point for this workload. The workload's ~97% prefix-cache hit rate is very favorable to disaggregation, so don't generalize to low-reuse traffic. The "+15% to +62%" range is the vendor's own comparison against its own colocated baseline.

### Claim 2: The benchmark conditions are cache-friendly and short
- **Evidence**: Stated in the headline results section.
- **Confidence**: settled (as a statement of method)
- **Quote**: "~97% theoretical prefix cache hit rate, real speculative decoding"
- **Our assessment**: This is the key caveat. Agentic coding loops re-send long shared prefixes, so prefill cost is dominated by the uncached tail. Results are strongest for that traffic shape. Each point is one hour on one workload.

### Claim 3: P/D ratio follows a simple capacity-matching rule
- **Evidence**: Measured single-host ceilings: one 4-chip PP8 prefill host at ~545K–603K total tok/s; one 4-chip TP8/EP1 decode host peaking ~333K tok/s at low interactivity. The authors tabulate layouts across interactivity regimes (table is an image/figure; only prose was extracted).
- **Confidence**: emerging
- **Quote**: "the ideal number of Decode hosts per Prefill host is simply 1P ceiling divided by 1D throughput at your target interactivity"
- **Our assessment**: A useful, portable sizing heuristic: measure the prefill ceiling and per-decode-host throughput at your SLO, then divide. Numbers are TPU-specific; the method transfers.

### Claim 4: Boundary layouts 1P1D and 1P4D are dominated; 2P5D bridges mid-high interactivity
- **Evidence**: 1P1D leaves ~40% of prefill idle (decode caps ~333K tok/s, 41.7K/chip); 1P4D saturates prefill (~24.3K/chip); 2P5D reaches 33.3K/chip at 159.3 interactivity.
- **Confidence**: emerging
- **Quote**: "1P1D leaves ~40% of prefill capacity idle because one decode host caps at ~333K tok/s"
- **Our assessment**: Consistent with Claim 3; shows over- and under-provisioning each cost per-chip throughput.

### Claim 5: PP8 beats TP8/EP8 for single-host prefill
- **Evidence**: Uncached ceiling ~48K tok/s for PP8 vs ~16K for TP8/EP8; hybrid splits (PP4xTP2, PP2xTP4) lose 23%–50%.
- **Confidence**: emerging
- **Quote**: "pipeline parallelism (PP8, TP1/EP1 per stage) is the clear winner over tensor/expert parallelism whenever prefill demand exceeds ~300K tok/s"
- **Our assessment**: Plausible: prefill is compute-bound and PP avoids per-layer collectives. The 3x claim depends on the model and ICI topology.

### Claim 6: Decode is bandwidth-bound, so TP8/EP1 with 8-way DCP wins; attention-DP fails at realistic batch sizes
- **Evidence**: Roofline analysis plus measurements. Live decode batches were 2–29 vs. a DP crossover at ~96–128. Attention-DP2 trailed by 26% throughput. DCP4 lost 4–7%; no-DCP lost 8.7% throughput; EP8 regressed 17% at low batch.
- **Confidence**: emerging
- **Quote**: "Unlike prefill, decode is HBM weight-read and KV-read bandwidth bound"
- **Our assessment**: Well-reasoned. Notably, agentic sessions spend much of their time in tool-call/think time, which keeps decode batches small — a workload-specific insight with cost implications.

### Claim 7: Agentic concurrency shapes the serving profile (Little's Law)
- **Evidence**: At high concurrency, 46%–81% of sessions are in client tool-call/think time and 30%–53% of in-flight requests are in prefill and KV transfer.
- **Confidence**: emerging
- **Quote**: "46% to 81% of active sessions sit in client tool-call or think time"
- **Our assessment**: Directly relevant to this guide: coding-agent traffic is bursty and prefix-heavy, and serving economics differ from chat.

### Claim 8: Scaling prefill past one host incurs a ~20% cache-split tax that routing cannot close
- **Evidence**: 2xPP8 + 3D (2P3D) at concurrency 210 reached 886K total tok/s (44,302 tok/s/chip at 69.0 interactivity), below 1P2D's 45,481. Four routing arms tested: native cache-aware (−55%), native min-load (89% of batches on one host), live sticky (−1.5%).
- **Confidence**: emerging
- **Quote**: "scaling past a single prefill host on 1M-context agentic workloads hits a ~20% cache-split tax that routing policy alone cannot close"
- **Our assessment**: A real, instructive failure: duplicated prefix caches across replicas cost hit rate. Mitigation (shared cross-host prefix cache) is listed as future work, not demonstrated.

### Claim 9: Horizontal independent replicas beat a single multi-host prefill engine
- **Evidence**: 1xPP16 + 3D: 22,023 tok/s/chip; 1xPP8xTP2 + 3D: 18,280 tok/s/chip (−53.4%); 2xPP8 + 3D: 39,264 tok/s/chip in matched 20-minute runs. Causes: lockstep stalls, a 16 GiB per-tensor HBM KV ceiling, and a single Python scheduler bottleneck.
- **Confidence**: emerging
- **Quote**: "scaling prefill horizontally with independent single-host PP8 replicas is strictly superior to spanning a single prefill engine across two hosts"
- **Our assessment**: Standalone raw-prefill speedup (~2.3x for PP16) did not survive end-to-end P/D — a caution against trusting microbenchmarks. Comparisons here are 20-minute runs, shorter than the 1-hour headline runs.

### Claim 10: Host-side stalls matter as much as kernels
- **Evidence**: Each batch change injected a 15.7–20.4 ms TPU idle bubble (~60% of decode idle time); fixing it cut p50/p90 TTFT by nearly 38% and raised interactivity 14% on 1P2D at concurrency 112.
- **Confidence**: emerging
- **Quote**: "every request arrival or completion injected a 15.7 to 20.4 ms TPU idle bubble"
- **Our assessment**: Credible profiling-driven finding; generic lesson that steady-state-only benchmarks hide arrival/completion overhead.

### Claim 11: Runtime cost-model heuristics replace manual kernel tuning
- **Evidence**: VMEM-budgeted MoE ring depth (1.8x–2.0x over gmm_v2; 454→240 µs at 64 tokens); cost-model-sized bounded page-table gather (2.13 ms → 0.49 ms per layer at 1M context).
- **Confidence**: emerging
- **Quote**: "Manual kernel tuning does not scale when a single model spans multiple parallelism layouts, hybrid attention types, and variable speculative decode depths."
- **Our assessment**: Interesting but low relevance to guide readers who consume APIs rather than write kernels.

### Claim 12: Several tuning attempts failed or were neutral
- **Evidence**: FP8 LM head neutral (~0.7 ms of a 27 ms step); chunk size 8192 collapsed raw prefill by 55%; HiCache level-3 checkpointing dropped hit rate from 91% to 62%; L3 flash/NVMe HiCache "did not yet pay off".
- **Confidence**: emerging
- **Quote**: "Converting the final LM head to FP8 with BF16 logit output preserved accuracy (97.50% GSM8K) but was neutral on latency"
- **Our assessment**: Good practice reporting negative results; supports the credibility of the positive ones.

## Concrete Artifacts

```
Source: Google Developers Blog, Dec. 22, 2026 (numbers as reported by the authors)
Model: GLM-5.3-Flash, 320B-A18B; 45 layers (34 KDA linear, 11 MLA/DSA sparse); 3 dense + 42 FP8 MoE; MTP head
Hardware: Ironwood TPU, 4 chips (8 TensorCores) per host
Recipe: 1 host PP8 prefill (async buffered P2P hand-off) + 1 host TP8/EP1 decode with 8-way DCP, scaled via independent replicas
1P ceiling: ~545K-603K total tok/s; 1D: up to ~333K tok/s at low interactivity
1P2D (12 chips): 45,481 tok/s/chip @ 71.6 p90 interactivity
2P3D (20 chips): 886K total tok/s = 44,302 tok/s/chip @ 69.0 interactivity
20-chip prefill comparison: 2xPP8 39,264 vs 1xPP16 22,023 vs 1xPP8xTP2 18,280 tok/s/chip
Decode running-request cap: >= 1.25x average concurrency per decode worker
```

## Cross-References

- **Corroborates**: `blog-google-qwen35-ironwood-moe-optimization.md` — both report that hybrid linear-attention MoE models on Ironwood need non-default parallelism (that note's Claim 5 replaces TP with DP+EP for attention) and kernel-level tuning, and both report per-chip tokens/s.
- **Contradicts**: None found. The Qwen note's Claim 5 favors attention DP while this note's Claim 6 finds attention-DP loses at small decode batches. That is a difference in model, concurrency regime and tier (the Qwen note benchmarks up to 512 concurrency), so it is a conditioning variable rather than a contradiction. No contradiction issue filed.
- **Extends**: `blog-google-torchtpu-torchtitan-tpu-optimization.md` and `blog-google-moe-training-ironwood-part2-peak-performance.md` (Ironwood training/framework work) with the serving side.
- **Novel**: Disaggregated P/D serving, the capacity-matching sizing rule, and the multi-host prefill cache-split tax have no prior coverage in the corpus.

## Guide Impact

- **economics.md**: Optional supporting evidence that serving cost for agentic coding is driven by prefix-cache hit rate and P/D sizing, and that per-chip throughput varies up to ~62% with serving topology. Attribute numbers to this vendor benchmark; do not present them as general.
- **economics.md**: The capacity-matching rule (prefill ceiling ÷ decode throughput at target interactivity) could be cited as a sizing heuristic for self-hosters.
- No change recommended to agent-workflow chapters; the content is infrastructure-level.

## Extraction Notes

- The WebFetch summarizer would not return verbatim text, so I pulled the page HTML with curl and stripped tags; all quotes were copied from that text.
- Figures and tables (including the P/D layout map) are images and were not readable; numbers come from prose only.
- Publication date taken from the page (Dec. 22, 2026). Relevance to this guide's scope is indirect; confidence is `emerging` because it is single-vendor, one workload, and one-hour runs.
