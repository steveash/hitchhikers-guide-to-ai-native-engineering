---
source_url: https://simonwillison.net/2026/Dec/11/gpt-63-astra/
source_type: blog-post
title: "GPT-6.3 Astra"
author: Simon Willison
date_published: 2026-12-11
date_extracted: 2026-12-16
last_checked: 2026-12-16
status: current
confidence_overall: anecdotal
issue: "#5649"
---

# GPT-6.3 Astra

> A short link-blog post relaying OpenAI's GPT-6.3 Astra launch, notable for the API-level `persistent` reasoning deadline option, a client-executed video tool contract, and a per-task output-token cost comparison against Claude Fable 5.2.

## Source Context

- **Type**: blog-post (link blog, ~1 screen; quotes OpenAI's announcement and Artificial Analysis)
- **Author credibility**: Simon Willison is a widely read LLM tooling commentator who runs hands-on experiments. Here, however, he reports vendor and third-party numbers and a pelican-SVG test, not his own measurements.
- **Scope**: Covers benchmark and cost claims, a 3x usage increase, multimodal/Responses API features, and a pelican test. It does not cover pricing, real coding-task trials, or any evaluation of persistent reasoning in practice. The post links out to OpenAI's announcement and model page, which were not followed (only the post itself was read).

## Extracted Claims

### Claim 1: OpenAI self-reports GPT-6.3 Astra beating Gemini 4 Neon and Claude Fable 5.2 on Terminal-Bench 4.1 at one-tenth of Fable's cost per task
- **Evidence**: OpenAI self-reported benchmark, relayed by Willison.
- **Confidence**: anecdotal (vendor-reported)
- **Quote**: "On Terminal-Bench 4.1, GPT‑6.3 Astra scores higher than both Gemini 4 Neon and Claude Fable 5.2, at one-tenth of Fable’s cost per task."
- **Our assessment**: Vendor benchmark; treat as marketing until independently replicated. Useful as an example of cost-per-task being used as a headline metric.

### Claim 2: Artificial Analysis still ranks Fable 5.2 Max one point ahead, but Fable spends ~230k more output tokens per task
- **Evidence**: Third-party (Artificial Analysis) note quoted by Willison.
- **Confidence**: emerging (independent evaluator, but single data point)
- **Quote**: "GPT-6.3 Astra's 2-point gain over GPT-6.2 Astra costs only ~4k extra output tokens per task. Claude Fable 5.2 spends ~230k more output tokens per task than GPT-6.3 Astra for its 1-point lead"
- **Our assessment**: Strong illustration that marginal benchmark points can cost orders of magnitude more tokens. Supports reporting cost per task alongside score. Note output tokens are not dollars; prices differ by model.

### Claim 3: OpenAI is raising Astra usage limits 3x for paid ChatGPT tiers and speeding up API serving by 25%
- **Evidence**: OpenAI announcement quoted by Willison.
- **Confidence**: anecdotal (vendor statement)
- **Quote**: "We’re increasing GPT-6.3 Astra usage by 3x compared to GPT-6.2 Astra for ChatGPT Plus, Pro, and Business users to put our frontier model within reach of more people, for more of their work."
- **Our assessment**: Subscription limits are a cost lever separate from API pricing; relevant to economics of agent usage under flat-rate plans. Willison's reaction: "A 3x usage boost is a really big deal."

### Claim 4: Persistent reasoning lets the model work toward a goal across multiple tool calls, with a deadline of up to 24 hours
- **Evidence**: Responses API parameter shown by Willison; sourced from OpenAI's model page. No run or result shown.
- **Confidence**: emerging (documented API option, labeled `experimental`, unvalidated)
- **Quote**: "That persistent reasoning mode lets you run really long prompts - you can send the following JSON to the Responses API to give the model up to 24 hours to come to a conclusion:"
- **Our assessment**: A concrete API-level primitive for long-running agents, moving the loop server-side rather than into a client harness. The `experimental` key signals instability. No evidence on reliability, cost, or interruption handling.

### Claim 5: Video understanding is tool-based, with a client-side execution contract
- **Evidence**: Willison's description of the model page's `video_read_call` tool.
- **Confidence**: emerging
- **Quote**: "Video understanding is tool-based: you either upload the video to OpenAI first, or you implement your own client-side execution of their new video_read_call tool which then requests e.g. 2fps 768x432 frames from 1-3s and expects you to return four base64-encoded frame images plus the encoded audio/wav audio data."
- **Our assessment**: An example of a model-driven, pull-style tool where the client serves media segments on demand, so the model decides what to look at rather than ingesting a whole video. Fits the general "tools as retrieval" pattern.

### Claim 6: The model also accepts audio directly in the Responses API
- **Evidence**: Quoted from OpenAI's model page.
- **Confidence**: anecdotal
- **Quote**: "In the Responses API, you can send audio directly, use the video understanding tool to inspect a recording, or use persistent reasoning to let Astra work toward a goal across multiple tool calls."
- **Our assessment**: Minor; confirms the three capabilities are presented together as agent-oriented features.

### Claim 7: The pelican test across five reasoning levels showed a minor layering error at max
- **Evidence**: Willison's informal SVG test; he shows only xhigh and max.
- **Confidence**: anecdotal
- **Quote**: "The max pelican messed up the layers a tiny bit - the rear leg and pedal appear in front of the back wheel."
- **Our assessment**: Not a rigorous eval. Mildly interesting that the highest reasoning level did not produce a strictly better result, but n=1.

## Concrete Artifacts

```python
# From Simon Willison, "GPT-6.3 Astra" (2026-12-11): Responses API option
reasoning={"experimental": {"persistent": {"deadline": "24h"}}}
```

Video tool contract (Willison's description of OpenAI's `video_read_call`): the model requests e.g. 2fps 768x432 frames for a 1-3s segment; the client returns four base64-encoded frame images plus encoded audio/wav data.

Reported figures (vendor / Artificial Analysis, not Willison's): ~4k extra output tokens per task for GPT-6.3 vs 6.2 (+2 points); Fable 5.2 ~230k more output tokens than GPT-6.3 for a 1-point lead; 3x ChatGPT usage; 25% faster API serving.

## Cross-References

- **Corroborates**: `blog-simonwillison-gpt6-astra-launch.md` Claim 5 (per-task cost of Astra well under Fable's at similar score) — the same cost-per-task framing recurs in the 6.3 launch. Its Claim 7 (Provider Adapter harness preserving reasoning state across requests) is a related server-side/stateful-reasoning theme.
- **Contradicts**: None found. (Claim 1 here, that Astra beats Fable 5.2 on Terminal-Bench, differs from the Nov note's "Astra 6.2 scores a little below Fable 5.2" (`blog-simonwillison-gpt62-astra-and-sol.md` Claim 5), but that is a different model version and benchmark, so no contradiction was filed.)
- **Extends**: `blog-simonwillison-gpt62-astra-and-sol.md` (Astra line continues to 6.3) and `blog-simonwillison-astra-pelican-comparison-grid.md` (pelican testing). Its Claim 6 (Astra 6.2 stalls to ask internal questions on long tasks) is a natural contrast to the persistent-reasoning goal-pursuit feature.
- **Novel**: The `persistent` reasoning deadline option, the `video_read_call` client-side tool contract, and the output-token-gap framing (4k vs 230k) are new to the corpus.

## Guide Impact

- **harness.md**: Add the Responses API `persistent` deadline option as an example of vendor-side long-running agent loops that replace client-managed harness loops; flag as experimental and unevaluated.
- **economics.md**: Cite the Artificial Analysis note (~230k output tokens for one benchmark point) as evidence for reporting cost per task, not score alone; note the 3x subscription usage increase as a plan-limit lever.

## Extraction Notes

- Read the full post (short link blog). Did not follow the linked OpenAI announcement/model page or the Artificial Analysis page, so API details are second-hand via Willison.
- All benchmark figures are vendor- or Artificial Analysis-reported. Cross-reference claim numbers verified against the cited notes' headings.
