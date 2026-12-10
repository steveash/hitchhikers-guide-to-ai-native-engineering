---
source_url: https://developers.googleblog.com/optimizing-splash-attention-with-jax-and-xla-on-ironwood-tpu-v7x/
source_type: blog-post
title: "Optimizing Splash Attention with JAX and XLA on Ironwood (TPU v7x)"
author: "Ignacio Cano, Farzin Houshmand, Kumud Bhandari, Emma Sevastian, Karthik S. Murthy, Amit Sabne (Google)"
date_published: 2026-12-08
date_extracted: 2026-12-10
last_checked: 2026-12-10
status: current
confidence_overall: emerging
issue: "#5516"
---

# Optimizing Splash Attention with JAX and XLA on Ironwood (TPU v7x)

> A Google Developers Blog compiler/kernel-engineering case study in which an idiomatic-JAX Splash Attention went from 0.36x to 1.10x of a hand-written custom kernel on one TPU v7x chip (1.15x geomean over 20 configs) via five profile-driven steps; relevant to this guide only as a marginal "productivity vs. custom kernel" tradeoff example.

## Source Context

- **Type**: blog-post (Google Developers Blog, 2026-12-08; found via the trusted `google-developers` feed).
- **Author credibility**: Six Google staff/senior engineers working on JAX/XLA/TPU. First-party measurements with Xprof-driven diagnosis, but no independent reproduction; the "custom kernel" baseline is Google's own "best-known specialized Splash Attention kernel", and no code repository is linked beyond a note that many optimizations were upstreamed to MaxText.
- **Scope**: Single-chip Splash *forward* attention, causal masks, BF16-style workloads on Ironwood. One anchor config (MHA, 128 heads, qk_head_dim=192, v_head_dim=128, seq 4096) tuned in five steps, then 20 configs. Does NOT cover backward pass, multi-chip, non-causal/sliding-window masks, or any AI-assisted development practice. Charts are images and were not readable; numbers come from body text.

## Extracted Claims

### Claim 1: Expressing attention in plain JAX plus declarative compiler knobs can be a high-productivity alternative to hand-written Pallas kernels
- **Evidence**: Headline result: 2,691 µs (JAX) vs 2,954 µs (custom kernel) on the anchor config, i.e. 1.10x.
- **Confidence**: emerging
- **Quote**: "As an alternative, a non-kernel, idiomatic JAX approach combined with targeted compiler codesign offers high productivity while delivering competitive performance."
- **Our assessment**: Credible for this one op on this hardware, but "productivity" is asserted, not measured (no engineer-time figures), and the compiler features used (`must_fuse_call`, `buffering_level`, relaxed layout propagation) were built by the same team as part of the effort, so the result depends on privileged access to XLA internals.

### Claim 2: The initial naive JAX version was 2.8x slower than the custom kernel because dynamic slices were not fused
- **Evidence**: 8,196 µs vs 2,954 µs (0.36x). Xprof showed standalone copy ops: slices of K/V/Q materialized to HBM before the matmul re-read them, plus full-tensor layout copies. Sinking `dynamic_slice_in_dim` into `compute_attention_block` (plus an XLA change to entry-parameter layout propagation) gave 4,090 µs (0.72x).
- **Confidence**: emerging
- **Quote**: "Because the jax.lax.dynamic_slice_in_dim calls for Kj and Vj were placed in the outer loop and Qi was sliced outside the inner attention compute function (which was guarded by a conditional mask check), XLA could not fuse the slices into the consumer jnp.einsum contractions across loop and conditional boundaries."
- **Our assessment**: A concrete, checkable diagnosis. Note this step required both a user-code change and a compiler change, so it is not purely a user-level fix.

### Claim 3: A single layout constraint that removes cross-lane (XLU) transposes yields a 1.15x speedup
- **Evidence**: Constraining the P·V output to `major_to_minor=(0, 1, 2, 4, 3)` (query dim most-minor) cut latency 4,090 → 3,565 µs (0.83x), confirmed by reduced XLU usage in Xprof.
- **Confidence**: emerging
- **Quote**: "When two operations disagree on which dimension is most-minor, the compiler must insert cross-lane transposes, which execute on the Cross Lane Unit (XLU) and can become a major bottleneck."
- **Our assessment**: Good example of a one-line, trace-justified fix. The right layout is hardware-specific knowledge, so it does not transfer generically.

### Claim 4: Deeper async buffering and window (tile) tuning on user-guided fusions give incremental gains
- **Evidence**: `buffering_level=3` : 3,565 → 3,424 µs (0.86x). Sweeping `output_window_bounds`/`kernel_window_bounds` on three fusions: 3,424 → 3,263 µs (0.91x).
- **Confidence**: emerging
- **Quote**: "While XLA's cost model uses advanced heuristics to select default window sizes and buffering levels for every fusion, those heuristics can sometimes fall short on complex attention shapes."
- **Our assessment**: Admission that compiler defaults leave ~10% on the table for this op, recovered by manual sweeps. Per-config tuning is implied; gains are tuned on "the configuration we tuned for".

### Claim 5: Algorithmic restructuring, easy in high-level JAX, is what pushed the implementation past the custom kernel
- **Evidence**: Single-pass QK (removing a duplicated Qi·KjT matmul), causal-diagonal specialization (unmasked fast path), and hoisting scalar rescaling to enable `buffering_level=5` took 3,263 → 2,691 µs (0.91x → 1.10x; 3.05x cumulative over baseline).
- **Confidence**: emerging
- **Quote**: "Because the implementation is written in standard high-level JAX, we could rapidly iterate on non-trivial mathematical and fusion transformations:"
- **Our assessment**: The strongest argument for the high-level approach: cheap iteration on algorithms. The 0.91x → 1.10x jump is the largest late gain and is not a compiler-only effect; a custom kernel could in principle adopt the same restructurings, so the comparison is partly against an un-updated baseline.

### Claim 6: The approach generalizes across 20 causal configurations, but out-of-the-box performance is roughly at parity and needs tuning to win
- **Evidence**: Suite spans batch 1–512, seq 512–16k, h ∈ {8,16,32} incl. GQA (32/8), head dim 64–256. Up to 2.43x on short/medium sequences; 0.98x geomean out of the box; 1.15x geomean with tuned buffering/window knobs. Per-config values are in a chart (image) not extracted.
- **Confidence**: emerging
- **Quote**: "achieving up to 2.43x speedup on short/medium sequence lengths, a 0.98x geometric mean out-of-the-box, and a 1.15x geometric mean speedup with tuned knobs (buffering levels and windows) relative to the custom kernel baseline."
- **Our assessment**: The 0.98x untuned vs 1.15x tuned split is the honest headline; "tuned knobs" are chosen per benchmark, so 1.15x is best-case. The post also says it eliminated "bottlenecks on longer sequences", implying weaker results there; no per-config numbers are in text.

### Claim 7: Custom kernels remain valuable, and the burden is maintenance as attention variants proliferate
- **Evidence**: Argued in the executive summary (asymmetric head dims, GQA, sliding-window/block-sparse masks, logit soft capping); no maintenance-cost measurements.
- **Confidence**: anecdotal
- **Quote**: "However, writing and maintaining low-level specialized kernels requires significant domain expertise and ongoing engineering effort as attention variants proliferate"
- **Our assessment**: Plausible framing; unquantified. Echoes a general build-vs-maintain tradeoff.

## Concrete Artifacts

```python
# Source: Google Developers Blog post, Step 2 (layout constraint)
from jax.experimental import layout
DLL = layout.Layout
pv = jnp.einsum(
    "bxhqk,bxkc->bxhqc",
    p_i_j,
    v_j_slice,
    preferred_element_type=data_type,
)
pv = layout.with_layout_constraint(
    pv, DLL(major_to_minor=(0, 1, 2, 4, 3))
)
```

```
# Source: same post. Anchor config: batch=1, q/kv seq=4096, block_q=block_kv=1024,
# 128 q/kv heads, qk_head_dim=192, v_head_dim=128, causal. Custom kernel = 2,954 us.
Step                                         JAX time   Ratio vs custom
Initial non-kernel JAX                       8,196 us   0.36x
1 Sink dynamic_slice into inner fn           4,090 us   0.72x
2 Layout constraint (q most-minor)           3,565 us   0.83x
3 buffering_level=3                          3,424 us   0.86x
4 Tuned window bounds (3 fusions)            3,263 us   0.91x
5 Single-pass QK, diag specialization,
  buffering_level=5                          2,691 us   1.10x
20-config suite: 0.98x geomean untuned, 1.15x tuned, up to 2.43x peak
```

## Cross-References

- **Corroborates**: `blog-google-svg-splash-attention-video-diffusion-tpu.md` Claim 3 and Claim 10 — both show that hardware-level measurement, not algorithmic operation counts, decides outcomes, and that avoiding mask work on fully-valid tiles is a major lever (here: causal diagonal specialization; there: full/boundary tile specialization).
- **Contradicts**: None found.
- **Extends**: `blog-google-svg-splash-attention-video-diffusion-tpu.md` (same Splash Attention kernel family, on v6e/Pallas rather than v7x/plain JAX); `blog-google-tpu-model-design-codesign-guide.md`, `blog-google-tpu-microbenchmarks-roofline.md`, and `blog-google-moe-training-ironwood-part2-peak-performance.md` (other Ironwood/TPU performance posts from the same blog).
- **Novel**: Plain-JAX-vs-Pallas-kernel comparison with a step-by-step Xprof-driven progression; `must_fuse_call` / `buffering_level` / window-bound controls; untuned vs tuned geomean split.

## Guide Impact

- **guide/economics.md**: Marginal. At most a one-line example that inference cost/performance can be recovered via compiler co-design rather than bespoke kernels (Claims 1, 6), with the caveat that tuned results are best-case. Reference-only treatment, consistent with the other TPU kernel notes.
- No change recommended to chapters on AI-assisted engineering workflow; the source says nothing about AI coding tools.

## Extraction Notes

- Read the full post text from the page HTML (converted to text); equations and the two bar charts (image/SVG) were not extractable. No linked sub-pages followed.
- Quotes verified verbatim against the extracted page text.
- Cross-reference claim numbers (SVG note Claims 3 and 10) verified against that note.
- Prospector flagged low relevance; the note is kept compact accordingly.
