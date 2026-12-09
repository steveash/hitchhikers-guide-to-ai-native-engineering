---
source_url: https://developers.googleblog.com/on-device-structured-decisions-in-google-ai-edge-gallery/
source_type: blog-post
title: "On-device structured decisions in Google AI Edge Gallery"
author: Google AI Edge Team; Android ML Team (Google)
date_published: 2026-12-08
date_extracted: 2026-12-09
last_checked: 2026-12-09
status: current
confidence_overall: anecdotal
issue: "#5486"
---

# On-device structured decisions in Google AI Edge Gallery

> Google presents single-pass "decision" scoring (Boolean / Choice / Score over predefined options, with calibrated probabilities and a confidence score) as a cheaper, faster control primitive than token-by-token generation, with confidence-gated fallback to a cloud model.

## Source Context

- **Type**: blog-post (vendor product announcement)
- **Author credibility**: Google's own AI Edge and Android ML teams; first-party for the APIs described (ML Kit GenAI Decisions API, MediaPipe Decision Maker). Vendor-authored, so performance claims are unvalidated by third parties.
- **Scope**: Announces Decision Lab in the Google AI Edge Gallery app (AI Dino Run, Photo Check, Video Moment Finder), the ML Kit and MediaPipe APIs behind it, and minor Gallery updates. It gives no accuracy or calibration numbers, no benchmark methodology, and no failure analysis. Fetched only the post; linked ML Kit blog and docs were not followed.

## Extracted Claims

### Claim 1: Single-pass scoring of predefined options replaces token-by-token decoding for decision tasks
- **Evidence**: Product announcement; demonstrated in a 60 FPS game and live camera checks. No independent measurement.
- **Confidence**: emerging
- **Quote**: "Rather than decoding free-form text or JSON token by token, single-pass decision models score predefined options in milliseconds, offline, and with zero per-token cloud cost."
- **Our assessment**: The control primitive is useful: when the action space is closed, scoring options beats generating and parsing text. It is limited to closed option sets and says nothing about open-ended agent steps.

### Claim 2: Single-pass scoring is 3.8x–5.5x faster and uses over 50% less energy than multi-token generation
- **Evidence**: Vendor-reported figures with no workload, device, model, or baseline given in the post.
- **Confidence**: anecdotal
- **Quote**: "Single-pass scoring runs 3.8x to 5.5x faster and uses over 50% less energy than multi-token text generation."
- **Our assessment**: Directionally plausible, since skipping decoding removes the per-token cost. Do not cite the numbers as general without the baseline. The post also says latency is "under several hundred milliseconds" for warm single-question decisions on most devices, which is vague.

### Claim 3: Every answer carries calibrated probabilities and a normalized confidence score usable for gating and cloud escalation
- **Evidence**: API description only. No calibration quality (e.g. reliability curves, ECE) is reported.
- **Confidence**: emerging
- **Quote**: "Every answer returns calibrated option probabilities, continuous expected rubric scores, and a normalized confidence score from 0 to 1, making it straightforward to gate UI actions, filter notifications, or route ambiguous low-confidence requests to the cloud Gemini Decisions API."
- **Our assessment**: The cascade pattern (cheap local model, escalate on low confidence) is the useful idea. "Calibrated" is asserted, not shown. Teams would need their own evals to confirm that the thresholds work on their distribution.

### Claim 4: Multiple typed questions can be evaluated against a shared context in one request with zero output tokens
- **Evidence**: API description (BooleanQuestion, ChoiceQuestion, ScoreQuestion in a DecisionRequest); Photo Check evaluates a checklist of plain-English rules in one pass.
- **Confidence**: emerging
- **Quote**: "You can evaluate multiple BooleanQuestion, ChoiceQuestion, and ScoreQuestion items against a shared context in a single DecisionRequest call with zero output tokens decoded."
- **Our assessment**: Batching a rubric into one pass is an efficient pattern for guardrail or checklist verification. Note the Google routing post advises atomic questions (see Cross-References); this API is built around per-question items, which is consistent.

### Claim 5: Deterministic guards complement the model, so model noise does not trigger actions
- **Evidence**: Photo Check design description.
- **Confidence**: anecdotal
- **Quote**: "Pairs single-pass multimodal evaluation with lightweight sharpness and motion checks so camera shake or mid-blink frames never trigger a premature capture."
- **Our assessment**: A small example of mixing a probabilistic scorer with cheap deterministic checks before acting. "Never" is marketing wording, and no failure rate is given.

### Claim 6: Prewarming option descriptions and caching KV prefixes keeps evaluation fast over large option sets; JSON schemas can be plugged in
- **Evidence**: MediaPipe Decision Maker API description.
- **Confidence**: emerging
- **Quote**: "Calling prewarm embeds and whitens option descriptions or caches KV prefixes up front so runtime evaluation stays fast across large option sets"
- **Our assessment**: A concrete engineering detail: the cost moves to a one-time setup, and per-call work shrinks to scoring. It matches embedding-based routing in the EmbeddingGemma 2 note.

### Claim 7: Model choice trades latency against reasoning depth: bi-encoders, single-prefill decoders, and cross-encoders
- **Evidence**: Model list in the post (EmbeddingGemma 2 at 270M/440M/740M, Gemma 4 E2B/E4B, compact cross-encoders). No per-model accuracy comparison.
- **Confidence**: emerging
- **Quote**: "single-prefill generative decoders (Gemma 4 E2B and E4B) for complex multi-rule logic"
- **Our assessment**: Offers a tiering heuristic (embedders for speed, decoders for multi-rule logic). No data shows where the crossover is.

### Claim 8: On Android the model is OS-managed (Gemini Nano via AICore), so there are no bundled weights and upgrades arrive over the air
- **Evidence**: Product description; the API is Alpha.
- **Confidence**: anecdotal
- **Quote**: "Model upgrades will be automatically delivered through Android AICore without republishing your APK or rewriting application code."
- **Our assessment**: Operationally attractive. It also means silent model changes can shift score calibration and thresholds without an app release, which makes regression evals matter more. The post does not mention this risk (our inference).

### Claim 9: Local decisions keep personal data on-device
- **Evidence**: Photo Check design; stated rationale.
- **Confidence**: anecdotal
- **Quote**: "or save custom plain-English rules locally while keeping photos on device."
- **Our assessment**: Privacy is a design driver, consistent with the Foresight rationale in the EmbeddingGemma 2 note. Escalation to the cloud for low-confidence cases would reintroduce data egress, and the post does not discuss it.

## Concrete Artifacts

```
API surface named in the post (no code samples given):
- ML Kit GenAI Decisions API (Alpha): DecisionRequest containing BooleanQuestion, ChoiceQuestion, ScoreQuestion items
- MediaPipe Decision Maker task: prewarm, evaluateJson (JSON payloads and OpenAI json_schema definitions)
- Model files: .litertlm (EmbeddingGemma 2, Gemma 4 E2B/E4B, Laya, GLiNER2.5-Decide)
- Output per answer: calibrated option probabilities, expected rubric score, confidence 0-1
```
(Attribution: Google Developers Blog, 2026-12-08, paraphrased list of named API elements.)

## Cross-References

- **Corroborates**: `blog-google-edge-embeddinggemma-2-multimodal-search.md` Claim 3 (zero-shot intent routing by matching input against label descriptions in milliseconds) and Claim 11 (on-device privacy and offline operation as the main deployment rationale); `blog-google-cost-per-task-classifier-routing.md` Claim 2 (atomic questions work better than broad meta-judgments) and Claim 7 (a cheap classifier-first cascade that escalates flagged cases).
- **Contradicts**: None found.
- **Extends**: `blog-google-cost-per-task-classifier-routing.md` by adding a calibrated confidence score as the escalation signal and a local-to-cloud cascade; `blog-google-gemma-4-12b-laptop-ai-edge.md` (same Gallery and LiteRT stack, different use case).
- **Novel**: The Boolean/Choice/Score decision primitive with zero decoded tokens, calibrated confidence gating, and deterministic frame guards for real-time control loops.

## Guide Impact

- **Chapter 04 (economics)**: Could add a short note that closed-option decisions (routing, gating, checklists) can use single-pass scoring rather than generation, with a local-to-cloud confidence cascade. Cite this as vendor-reported (3.8–5.5x, >50% energy), with the routing note as the stronger evidence.
- **Chapter 07 (evals)**: Calibrated confidence thresholds need their own validation. The post asserts calibration without data, and OTA model updates can shift scores, so thresholds should be regression-tested.

## Extraction Notes

- Read the full post from raw HTML (text extracted). Video demos were not viewable. The linked ML Kit blog, docs, and GitHub repo were not followed.
- The post has no code samples, benchmarks, or limitations section; confidence is therefore capped at anecdotal.
- No contradiction filed.
