---
source_url: https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6
source_type: blog-post
title: "Claude Opus 5.6 and Claude Sonnet 5.6"
author: Anthropic
date_published: 2026-12-21
date_extracted: 2026-12-23
last_checked: 2026-12-23
status: current
confidence_overall: emerging
issue: "#5844"
---

# Claude Opus 5.6 and Claude Sonnet 5.6

> Anthropic's launch post for Opus 5.6 / Sonnet 5.6: unchanged per-token prices, vendor-reported benchmark gains, and classifier safeguards that silently redirect flagged requests to the previous model generation, which engineers should treat as a model-fallback behavior to check for.

## Source Context

- **Type**: blog-post (vendor launch announcement, 2026-12-21)
- **Author credibility**: Anthropic first-party. Authoritative on pricing, availability, and safeguard design. Benchmarks and customer quotes are vendor-reported and not independently verified.
- **Scope**: Lineup, benchmarks, safeguards, pricing, availability, holiday usage promo, early-tester quotes. The system card and linked sub-pages were not read. The page text was retrieved through a summarizing fetch tool, so only fragments could be captured verbatim; numeric values came from that extraction and were not cross-checked against the raw page.

## Extracted Claims

### Claim 1: Both models are positioned as more intelligent for coding, analysis and design, with strong safeguards in high-risk areas
- **Evidence**: Vendor positioning statement.
- **Confidence**: emerging
- **Quote**: "two much more intelligent models for coding, analysis, and design, with strong safeguards in high-risk areas"
- **Our assessment**: Marketing framing. Notable only because safeguards are headlined alongside capability, which differs from earlier launches where they were a later section.

### Claim 2: Flagged requests are redirected to a less capable (earlier) model, with a user notice, rather than refused
- **Evidence**: Anthropic describes classifiers for biology, cryptography and advanced mathematics, a narrow set of LLM pretraining research, cybersecurity, and harmful images. Per the fetched summary, Opus 5.6 falls back to Opus 5.5 and Sonnet 5.6 to Sonnet 5.5; harmful-image blocks are not redirected.
- **Confidence**: settled (vendor-stated design)
- **Quote**: "will redirect a potentially harmful query to a less capable model and notify the user."
- **Our assessment**: Engineering-relevant. A security, cryptography or math-heavy workflow can quietly run on the prior model generation, changing quality and behavior mid-session. Teams should log the model that actually served each response.

### Claim 3: The redirect is automatic in Anthropic's apps but must be enabled by developers on the API
- **Evidence**: Vendor statement. The source does not say how it appears in Claude Code beyond a notice when Opus 5.5 takes over after a pretraining-research redirect (per fetched summary).
- **Confidence**: emerging
- **Quote**: "This happens automatically in our apps and can be enabled by developers using our API."
- **Our assessment**: The API opt-in implies that without it API callers get a different outcome for flagged requests (likely a block). The exact API parameter and response shape were not captured. This is the main open question for Chapter guidance and needs a docs follow-up.

### Claim 4: Safeguards are deliberately conservative and expected to narrow
- **Evidence**: Vendor statement of intent. No false-positive rates were captured.
- **Confidence**: anecdotal
- **Quote**: "We would rather start too strict, and narrow the safeguards as we reduce false positives over time"
- **Our assessment**: Expect false positives on legitimate security and crypto work now, and behavior drift as the classifiers are tuned. Do not hard-code assumptions about which requests trigger fallback.

### Claim 5: Opus 5.6's public release was delayed to meet a higher safeguard bar
- **Evidence**: Vendor statement.
- **Confidence**: emerging
- **Quote**: "we delayed the model's public deployment until these protections met a higher bar."
- **Our assessment**: Signals that safeguards now gate release timing. Consistent with the safeguard emphasis in the Fable 5.2 launch.

### Claim 6: Opus 5.6 improves on Opus 5.5 at unchanged price; Sonnet 5.6 is priced like Sonnet 5.5
- **Evidence**: Pricing per fetched summary: Opus 5.6 $4 / $20 per M input/output tokens; Sonnet 5.6 $2 / $10; model IDs `claude-opus-5-6`, `claude-sonnet-5-6`. Available on AWS, Google Cloud and Microsoft Foundry. Sonnet 5.6 is the default on the claude.ai Free plan.
- **Confidence**: settled (vendor pricing)
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Capability gains with flat prices lower cost per task. Verify the prices against the pricing page before citing, since they came through a summarizer.

### Claim 7: Opus 5.6 fast mode runs up to 2.5x faster at $8 / $40 per M tokens
- **Evidence**: Vendor statement.
- **Confidence**: emerging
- **Quote**: "It runs at up to 2.5x the speed and costs $8 per million input tokens and $40 per million output tokens."
- **Our assessment**: Fast mode costs 2x base, matching the multiplier pattern in the Fable 5.2 note (Claim 5 there: $16/$80 against $8/$40).

### Claim 8: Vendor benchmarks show gains for Opus 5.6 over 5.5, but Sonnet 5.6 is mixed against Sonnet 5.5
- **Evidence**: Vendor-reported table (values as returned by the fetch). Opus 5.6 / Sonnet 5.6: Terminal-Bench 4.1 73.0% / 67.9% (Opus 5.5 69.2%, Sonnet 5.5 68.8%); FrontierCode 2.0 Main (xhigh) 57.6% / 52.1% (Opus 5.5 47.3%); AA Intelligence Index v5.1 65 / 59 (Opus 5.5 55); Terminal-Bench-Science 0.1 79.3% / 74.9%; Harvey LAB 2.0 Elo 2219 / 2109; AutomationBench 1.5 63.0% / 50.0%; HealthBench Professional 76.7% / 76.1%; BenchCAD 2.1 91.4% / 82.0%; RoboDojo Sim 82.2% / 59.6%; CVE Rediscovery 91.2% / 85.6%.
- **Confidence**: anecdotal (vendor-reported, unreplicated)
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Treat as vendor claims. Notably Sonnet 5.6 scores slightly below Sonnet 5.5 on Terminal-Bench 4.1 (67.9% vs 68.8%), so "newer" is not uniformly "better" for agentic terminal work; re-evaluate on your own tasks.

### Claim 9: Holiday promotion raises usage limits on eligible paid plans
- **Evidence**: Vendor statement: up to 2x usage limits from December 21 to January 3.
- **Confidence**: settled (time-limited)
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Transient. Not guide-worthy beyond a note that Dec 2026 measurements of usage limits may not generalize.

### Claim 10: Early testers report Sonnet 5.6 as usable as a daily driver
- **Evidence**: Customer testimonial (Ramp).
- **Confidence**: anecdotal
- **Quote**: "Claude Sonnet 5.6 is the first Sonnet model I've found usable as a daily driver."
- **Our assessment**: Marketing testimonial; low evidential weight.

## Concrete Artifacts

```
Pricing (per M tokens, input/output), per fetched summary of the source:
  Opus 5.6        $4  / $20     id: claude-opus-5-6
  Opus 5.6 fast   $8  / $40     (up to 2.5x speed)
  Sonnet 5.6      $2  / $10     id: claude-sonnet-5-6

Safeguard categories (redirect to prior model, except harmful images):
  biology, cryptography and advanced mathematics, narrow LLM-pretraining
  research, cybersecurity; harmful images are blocked, not redirected
```

## Cross-References

- **Corroborates**: `blog-anthropic-claude-fable-and-mythos-5-2.md` Claim 8 (classifier blocks as a tracked, shrinking metric) and Claim 11 (fallbacks to Opus 5 on restricted capabilities); the redirect-to-earlier-model pattern is now extended to the 5.6 generation. Claim 5 there shows the same 2x fast-mode price multiplier.
- **Contradicts**: None found. No materially opposing claims in existing notes.
- **Extends**: `blog-anthropic-choosing-claude-model.md` (model selection guidance) and `blog-simonwillison-introducing-opus-5.md` Claim 3 (Opus pricing and fast mode); `docs-github-copilot-sonnet5-ga.md` for Sonnet availability.
- **Novel**: Silent model fallback as a first-class safeguard mechanism with an API opt-in, and a Sonnet point release that regresses slightly on a headline agentic benchmark.
- **Related, not duplicate**: `blog-claude-dev-osmani-getting-the-most-out-of-opus-56.md` covers the practitioner usage article for the same model.

## Guide Impact

- **Chapter guardrails**: Add that provider-side classifiers may redirect flagged requests to an earlier model; recommend recording the served model per response and alerting on unexpected fallback.
- **Chapter security**: Warn that security, cryptography and math workflows may hit fallback or blocks on 5.6; verify opt-in behavior before relying on it.
- **Chapter evals**: Cite the Sonnet 5.6 vs 5.5 Terminal-Bench difference as an example that point releases need task-level re-evaluation; label all figures vendor-reported.
- **Chapter economics**: Prices unchanged between generations; fast mode at 2x base.

## Extraction Notes

- The page was read via a summarizing fetch tool, which declined to reproduce the text in full. Quotes above are the verbatim fragments it returned; items without a quote are marked accordingly. Assayer should spot-check quotes and benchmark numbers against the live page.
- The API parameter for enabling redirects and Claude Code behavior were not found in the source text; a follow-up docs source is advisable.
- System card not read.
