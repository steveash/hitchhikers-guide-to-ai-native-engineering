---
source_url: https://latent.space/p/ainews-template-substack-style-bd107cc9b44bc123/
source_type: blog-post
title: "[AINews] GPT-6.3 Unshreds Paper and Shreds Minds"
author: Latent Space / AINews (automated/editorial daily digest; no individual byline; aggregates tweets for 12/14/2026-12/15/2026)
date_published: 2026-12-16
date_extracted: 2026-12-29
last_checked: 2026-12-29
status: current
confidence_overall: anecdotal
issue: "#5933"
---

# [AINews] GPT-6.3 Unshreds Paper and Shreds Minds

> A daily AINews digest whose only guide-relevant content is a cluster of harness-and-eval-setup sensitivity numbers (30-point harness spread on identical tasks, a reasoning-effort spread larger than a model-generation gap, and a third-party vs. vendor Terminal-Bench gap attributed to context overflow in a minimal harness), all relayed secondhand from tweets.

## Source Context

- **Type**: blog-post (daily AINews aggregation digest; text read from the Latent Space RSS feed copy of the post)
- **Author credibility**: No byline. Per corpus convention for this publication, AINews-relayed numbers are attributed third-party or vendor claims, not Latent Space's own testing. Each item traces to a named X account (@ArtificialAnlys, @yb2698, @LangChain); none of the original tweets or leaderboards were opened.
- **Scope**: Only the "Independent Evals: DeepSeek V4.1-Flash-1214, GPT-6.3 Astra and Harness Effects" section is mined. Launch news, chips, quantization, math-proof and Minecraft items are out of scope per the triage comment. The Reddit recap was not mined.

## Extracted Claims

### Claim 1: The same 197 tasks scored 43% to 73% for one model depending on which of 20 harnesses ran it
- **Evidence**: Hugging Face harness leaderboard, relayed via @yb2698. Task count, harness count and model named; no per-harness breakdown given in the digest.
- **Confidence**: emerging
- **Quote**: "Hugging Face's harness leaderboard measured a 30-point spread (43% to 73%) on the same 197 tasks for DeepSeek V4.1 Flash across 20 harnesses"
- **Our assessment**: Strong headline for "harness dominates measured result", but secondhand. Consistent in direction with the controlled harness-vs-model variance in the Zhang paper. Need the leaderboard itself for harness identities before citing in the guide as more than a pointer.

### Claim 2: Artificial Analysis's Terminal-Bench-Science score for DeepSeek is far below DeepSeek's own figure, and ~41% of AA's mini-swe-agent runs overflowed the 1M context window because that harness has no compaction
- **Evidence**: AA numbers relayed via @ArtificialAnlys; the digest attributes the overflow to missing context compaction. Mechanism is stated, not shown.
- **Confidence**: emerging
- **Quote**: "Terminal-Bench-Science (13% to 30%, vs. DeepSeek's 46.5% in Claude Code—with ~41% of AA's mini-swe-agent runs overflowing the 1M window due to no context compaction)"
- **Our assessment**: A concrete mechanism (no compaction -> overflow -> lost runs) for a vendor/third-party score gap, rather than "harness differences" generically. Note the triage comment framed this as Terminal Bench generally; the digest specifically ties the 46.5% comparison to Terminal-Bench-Science.

### Claim 3: Reasoning-effort setting alone moves one model's Intelligence Index score by up to 29 points, more than the gap between two different models, changing rank for 8 of 10 models
- **Evidence**: Artificial Analysis, relayed via @ArtificialAnlys. Example: Claude Sonnet 5.5 26 to 55 across a 16x output-token increase vs. a 23-point Fable 5.2 vs GLM-5.4 spread.
- **Confidence**: emerging
- **Quote**: "Artificial Analysis showed reasoning-effort settings shift a single model's Intelligence Index score by up to 29 points"
- **Our assessment**: Eval-config sensitivity beyond the harness proper. Supports reporting effort/token budget alongside scores. Vendor-independent evaluator, but secondhand.

### Claim 4: LangChain reports its Deep Agents harness matches Codex, Claude Code and Pi at lower cost across four benchmarks
- **Evidence**: @LangChain, a harness vendor evaluating its own product; no figures in the digest.
- **Confidence**: anecdotal
- **Quote**: "LangChain reported Deep Agents matching Codex, Claude Code, and Pi at lower cost across four benchmarks"
- **Our assessment**: Self-interested, no numbers; the triage hoped for figures, and none are given. Do not cite beyond noting a vendor claim.

### Claim 5: Frontier models achieve only 0-10% full-sequence pass rates on a multi-day enterprise workflow benchmark despite 56% per-day pass for the leader
- **Evidence**: LlamaIndex BackOfficeBench, relayed via @jerryjliu0 / @llama_index; 20 simulated companies.
- **Confidence**: anecdotal
- **Quote**: "frontier models achieved only 0–10% full-sequence pass rates (2 of 20 companies)"
- **Our assessment**: Peripheral to harness; useful as a pointer on compounding error over long sequences. Marginal.

## Concrete Artifacts

```
Harness leaderboard (Hugging Face, via @yb2698, as relayed by AINews 2026-12-16):
  model: DeepSeek V4.1 Flash | tasks: 197 | harnesses: 20 | score range: 43% -> 73%

AA reasoning effort (via @ArtificialAnlys):
  Claude Sonnet 5.5: 26 -> 55 over 16x output tokens; 8 of 10 models change rank
```

## Cross-References

- **Corroborates**: `paper-zhang-stop-comparing-agents-without-disclosing-harness.md` Claim 2 (harness-induced variance 7.80x model-induced) and Claim 4 (scores jointly produced by model and harness, rarely disclosed): the 30-point same-task spread is independent observational support.
- **Contradicts**: None found.
- **Extends**: `blog-latentspace-ainews-harness-drift-quantization.md` (same digest family, harness-sensitivity theme; that note's claims concern stale agents.md and tracing, not leaderboard spreads, so no duplicate). `blog-latentspace-ainews-deepseek-v41-flash-encoder-decoder.md` (the model under test).
- **Novel**: The no-compaction overflow explanation (~41% of runs) for a third-party/vendor gap, and the reasoning-effort-vs-model-gap comparison.

## Guide Impact

- **harness.md**: Optionally add the 43%-73% same-task spread as a short supporting data point beside the Zhang paper's controlled result, flagged as a secondhand leaderboard figure.
- **evals.md**: Add the AA mini-swe-agent overflow example as an illustration of why eval harness needs compaction before comparing against vendor-reported numbers, and note reasoning-effort as a reportable eval parameter.
- Low priority overall: nothing here would change existing recommendations.

## Extraction Notes

- Read the post text from the Latent Space RSS feed entry (full-text portion of the Twitter recap, about 15 KB); the web page returned HTTP 200 but the feed copy was used for text. The Reddit recap was not read.
- Did not open the underlying tweets, the Hugging Face leaderboard, or AA pages. All figures are as quoted by AINews.
- Quotes were copied character-for-character from the feed text.
- Out of scope per triage: Google PS-Harness, GPT-6.3 Astra shredder anecdote, launches, chips.
