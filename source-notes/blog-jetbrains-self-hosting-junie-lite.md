---
source_url: https://blog.jetbrains.com/ai/2026/12/bridging-the-frontier-with-efficiency-self-hosting-junie-lite/
source_type: blog-post
title: "Bridging the Frontier With Efficiency: Self-Hosting Junie Lite"
author: "Dmitry Temnov, Madeeswaran Kannan, Mikhail Podvitskii (JetBrains)"
date_published: 2026-12-21
date_extracted: 2026-12-22
last_checked: 2026-12-22
status: current
confidence_overall: emerging
issue: "#5823"
---

# Bridging the Frontier With Efficiency: Self-Hosting Junie Lite

> JetBrains reports how it self-hosts Qwen3.6-27B (vLLM + llm-d, 48×H200) for the free Junie Lite agent tier, with concrete SLO sizing, routing, admission-control and speculative-decoding measurements.

## Source Context

- **Type**: blog-post (vendor engineering account)
- **Author credibility**: Three JetBrains engineers who ran the deployment; the AIR Core ML Agentic Models team did the model evaluation. First-hand operational data, but it is the vendor's own account of its own product, with no independent validation.
- **Scope**: Serving-side economics and infrastructure for an agent model: workload shape, model choice, cache-aware routing, flow control, engine tweaks, speculative decoding, production numbers. It does not cover agent quality or benchmark scores for Junie Lite, pricing, or how tasks are routed between Junie Lite and frontier models.

## Extracted Claims

### Claim 1: Agent workloads are input-heavy and cost grows faster than step count, because each step re-sends the accumulated conversation
- **Evidence**: Explanatory argument from the authors; no measurements in this section.
- **Confidence**: settled
- **Quote**: "As the agentic loop executes over time, this state accumulates steadily, causing total input tokens across a run to grow much faster than the number of steps."
- **Our assessment**: Consistent with common understanding. The useful part is the framing that self-hosting also gives control over which server handles each request, and so over cache warmth. Even discounted cached tokens are billed on every step.

### Claim 2: Routine implementation steps do not need a frontier model; a tiered setup (frontier for planning, small model for routine work) is JetBrains' product thesis
- **Evidence**: Product design stated by the authors (Junie Lite launched in November); no quality comparison is given in this post.
- **Confidence**: emerging
- **Quote**: "Hard problems like planning a sprawling migration or architectural redesign still go to frontier models, while routine, implementation-related tasks are handled by a smaller model available to every JetBrains Account at no cost."
- **Our assessment**: Plausible and in line with model-routing advice. Not evidenced here: no data on which tasks go where or on the quality loss.

### Claim 3: The deployment was sized against an explicit workload SLO derived from harness usage analysis
- **Evidence**: Specified parameters: ~40,000 input and ~500 output tokens per step, p50 end-to-end latency of 5 s per step, at least 900 requests/min at peak, which the authors say resolves to a floor of 100 tokens/s per user.
- **Confidence**: emerging
- **Quote**: "settled on a representative workload shape: ~40,000 input tokens and ~500 output tokens per step."
- **Our assessment**: Rare published example of an agent-serving SLO. The ~80:1 input-to-output ratio is a useful reference number. It comes from one vendor's harness (Junie), so treat it as one data point.

### Claim 4: Dense Qwen3.6-27B met the latency SLO on H200s where the MoE DeepSeek V4 Flash did not
- **Evidence**: Two finalists were chosen from a candidate list (Qwen3.5-35B, Gemma4-26B-A4B, Qwen3-Coder-Next, Gemma4-31B, GLM family) and tested in parallel on H200s. No numbers are published for the failed model. The authors give reasons: no expert-routing overhead, matrix multiplications spanning the whole batch, a more mature kernel ecosystem for dense models, and linear-attention layers with fixed-size state.
- **Confidence**: anecdotal
- **Quote**: "DeepSeek V4 Flash was very capable for its size, but we couldn’t get it to meet our production latency targets."
- **Our assessment**: A hardware- and software-stack-specific result, not a general claim that dense beats MoE. The footnote also says Qwen3.8-27B was rejected for verbosity, which affected its "intelligence-per-token" metric.

### Claim 5: Pure cache-affinity routing (pinning a conversation to its replica) collapses under load
- **Evidence**: The first configuration pinned conversations regardless of load. The authors report the busiest replica collapsing at 5–6 RPS, with p90 going from 10 s to 45 s. The default llm-d load-aware router gave a 7.5 RPS baseline at the 5 s target on 16 GPUs.
- **Confidence**: emerging
- **Quote**: "our first configuration pinned each conversation to its replica regardless of load, which caused the busiest replica to collapse between five and six requests per second (RPS), sending p90 latency from 10 to 45 seconds."
- **Our assessment**: Credible and mechanistically clear. Cache affinity should be a score term, not a hard constraint.

### Claim 6: A predicted-latency router improved tail latency and capacity over the default router
- **Evidence**: The router uses an online model trained on live traffic, cache hits and load statistics. Reported: p90 cut by 9–17%, capacity at the 5 s target up 10%.
- **Confidence**: emerging
- **Quote**: "cutting p90 latency by 9% to 17% and raising capacity at our five-second target by 10%."
- **Our assessment**: Modest gain, single vendor measurement, no workload traces released.

### Claim 7: Pool-wide admission control (HTTP 429) keeps latency bounded under overload, and should be pool-wide rather than per replica to preserve cache affinity
- **Evidence**: With no limit on the dev stack, median latency reached 77 s at the highest tested load. With a pool-wide in-flight cap set from staging measurements (median ~9 s admitted), a queue-full or over-5 s wait returns 429. At roughly 2.5× pool capacity admitted requests held p50 under 10 s and p90 under 16 s.
- **Confidence**: emerging
- **Quote**: "We apply this cap across the entire pool on purpose. A hard per-replica cap would push requests away from the replica holding their cache, undoing the gains of cache-aware routing."
- **Our assessment**: A useful design lesson. It shifts the failure to a retryable 429, so the agent client must handle retries; the post does not describe client behaviour. These measurements predate speculative decoding.

### Claim 8: Finer prefix-cache granularity and bfloat16 linear-attention state together raised capacity 15%, with no measured quality loss
- **Evidence**: vLLM's default for hybrid-attention models is 784-token blocks; the change lets a match end on any 16-token boundary. Linear-attention state moved from float32 to bfloat16. The evaluation team ran the agent benchmark on both versions and found bf16 "scored just as well" (no scores published).
- **Confidence**: emerging
- **Quote**: "Together, these two tweaks increased capacity by 15%."
- **Our assessment**: The quality-neutrality claim rests on an unpublished benchmark. Still, it shows that agent-workload serving gains come from cache details.

### Claim 9: Speculative decoding's benefit at high load depends on the engine version, and a single version upgrade reversed it
- **Evidence**: On vLLM 0.26, SD with the model's multi-token-prediction head improved median latency 39% at 5 RPS but degraded it 204% at 12 RPS. vLLM 0.31 (new default model runner, draft passes in a single CUDA graph, fused linear-attention kernel) reduced median latency from 4–6 s to 1.5–2 s with acceptance rates unchanged (about four of six candidate tokens accepted). Capacity at the 5 s target went from 9.6 to 25.2 RPS.
- **Confidence**: emerging
- **Quote**: "vLLM 0.31 shipped optimizations that inverted the picture entirely by cutting per-step overhead"
- **Our assessment**: The strongest takeaway: serving configuration conclusions are version-bound and should be re-benchmarked on upgrade. The 2.6× figure is a before/after on one stack and workload.

### Claim 10: Serving optimizations alone took the same model from 7.5 to ~25 RPS, which is what makes a free tier practical; production reached 45 RPS within SLO
- **Evidence**: Dev stack (16 GPUs) 7.5 → 25 RPS. Production (48 H200s) reports peaks to 45 RPS within SLO with headroom to 75 RPS, and p50 end-to-end latency "under one second". Staging (44 GPUs) reproduced dev per-replica throughput (1.93 vs 1.87–2.05 RPS per replica). The TL;DR claims ~3.3× throughput.
- **Confidence**: anecdotal
- **Quote**: "serving optimizations alone took the exact same model from 7.5 to 25 RPS within our latency target"
- **Our assessment**: Vendor-reported with no independent validation, and no cost per token or per task is given, so economic conclusions can't be drawn from it. Note that production p50 "under one second" is far below the 5 s SLO, so production requests may differ from the benchmark shape. The 3.3× figure is in the TL;DR but not derived step by step in the body (7.5 → 25 is ~3.3×).

## Concrete Artifacts

```
Source: JetBrains blog, "Self-Hosting Junie Lite" (2026-12-21) — deployment facts
Model:           Qwen3.6-27B (dense, hybrid linear attention)
Engine:          vLLM, 4×H200 per replica, tensor parallel
Router/control:  llm-d (default router -> predicted-latency router; flow control with 429)
Dev stack:       4 replicas / 16 GPUs
Staging:         11 replicas / 44 GPUs
Production:      12 replicas / 48 H200 GPUs
SLO:             ~40k in / ~500 out tokens per step; p50 5 s; >=900 req/min peak; ~100 tok/s/user
```

```
Source: same post — reported measurements
Cache-affinity-only routing:   busiest replica collapses at 5-6 RPS, p90 10 s -> 45 s
Default load-aware router:     7.5 RPS @ 5 s target (16 GPUs)
Predicted-latency router:      p90 -9% to -17%, capacity +10%
No admission limit:            median latency 77 s at highest tested load
Flow control at ~2.5x load:    admitted p50 < 10 s, p90 < 16 s
Prefix granularity + bf16:     +15% capacity
SD on vLLM 0.26:               +39% better median at 5 RPS; 204% worse at 12 RPS
SD on vLLM 0.31:               9.6 -> 25.2 RPS at 5 s target
Production:                    45 RPS within SLO, headroom to 75 RPS
```

## Cross-References

- **Corroborates**: `blog-google-qwen35-ironwood-moe-optimization.md` — Claim 7 (KV page/block size tuning gives large decode-latency gains) and Claim 3 (Qwen 3.5 hybrid linear-attention layout) corroborate that block size and hybrid-attention state handling are the levers on Qwen-family serving. Different hardware (TPU vs H200) and opposite direction: Google coarsened blocks from 16 to 256 tokens, while JetBrains made prefix-match granularity finer, from 784 to 16 tokens. These apply to different mechanisms (decode page size vs prefix-cache match granularity), so this is not filed as a contradiction.
- **Contradicts**: None found. Claim 9 (SD helps at low load but degrades at high load on vLLM 0.26) is a conditioning result rather than a conflict with any existing note.
- **Extends**: `blog-simonwillison-qwen38-27b-overthinking.md` — Claim 9 (local throughput of 27B dense models is the main practical barrier) and Claim 10 (MTP serving gave ~72% speed-up) are echoed on the datacenter side here, where MTP-based speculative decoding gave a 2.6× capacity gain. The Qwen3.8 verbosity footnote here is consistent with that note's Claim 2 (over-thinking by default). `blog-jetbrains-air-acp-local-models.md` — Claim 5 (Air supports local models via Ollama/LM Studio) covers the client-side local direction; this note covers the server-side hosted direction.
- **Novel**: Published agent-serving SLO (40k/500 token shape); evidence that hard cache-affinity routing fails under load; pool-wide admission control with 429 for agent traffic; a version-dependent speculative-decoding reversal (vLLM 0.26 vs 0.31); a self-hosted open model as a free agent tier.

## Guide Impact

- **`guide/economics.md`**: Add a short section or sidebar on self-hosting an open model for routine agent steps, citing this source for the input-heavy workload shape (~40k in / ~500 out) and the point that cache warmth is controllable only when you control routing. Mark the throughput numbers as vendor-reported. No cost-per-token figure is given, so don't claim savings.
- **`guide/ref-other-harnesses.md`**: Add Junie Lite (free tier backed by a self-hosted Qwen3.6-27B, frontier models retained for hard tasks) to the Junie entry.
- **`guide/harness.md`**: Optionally note that harness clients should expect and retry HTTP 429 from self-hosted pools using admission control, and that cache-affinity routing is a harness-adjacent serving concern.

## Extraction Notes

- Read the full article (fetched HTML and extracted text, so quotes were copied from the page text). The post has charts that don't appear in the extracted text (for example the before/after SD latency figure), so only numbers stated in the prose are recorded. No sub-pages were followed; the post links to the earlier Mellum2 release and the llm-d project but they were not needed.
- Quotes use the page's typographic apostrophes (’).
- The post is a vendor account. No benchmark scores, cost figures or independent validation were found. Confidence is set to `emerging` overall; individual claims are graded separately.
