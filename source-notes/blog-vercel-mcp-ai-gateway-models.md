---
source_url: https://vercel.com/changelog/vercel-mcp-can-now-run-ai-gateway-models
source_type: blog-post
title: "Vercel MCP can now run AI Gateway models"
author: Josh Souphanthong (Vercel)
date_published: 2026-12-02
date_extracted: 2026-12-25
last_checked: 2026-12-25
status: current
confidence_overall: emerging
issue: "#5888"
---

# Vercel MCP can now run AI Gateway models

> Vercel changelog announcing four Vercel MCP tools (`generate_ai_gateway_text`, `_image`, `_decision`, `_extraction`) that let an agent call text, image, decision, and extraction models on AI Gateway from inside its own session, authenticated by the existing MCP sign-in and billed to team AI Gateway credits.

## Source Context

- **Type**: blog-post (Vercel product changelog, "1 min read", 2 Dec 2026). Short: four tool bullets, one example prompt, one install command. Followed the linked docs reference: the four per-tool pages under `vercel.com/docs/agent-resources/vercel-mcp/tools/ai-gateway/` (lastUpdated 2026-12-16), which hold the parameter tables, defaults, and limits.
- **Author credibility**: Vercel engineer writing a first-party vendor announcement; the tool surface is the vendor's own, so facts about names and parameters are authoritative. Claims about usefulness are not independently evidenced.
- **Scope**: Covers the existence, purpose, auth, and billing of the tools. Does not give benchmarks, latency, or evidence the chained pattern works well. The docs pages add concrete limits but no usage data.

## Extracted Claims

### Claim 1: Vercel MCP now exposes four AI Gateway model calls as agent-callable tools
- **Evidence**: Tool names listed in changelog; each has a docs reference page with parameters (`teamId`, `model`, etc.).
- **Confidence**: settled (first-party product fact)
- **Quote**: "Vercel MCP adds four tools:"
- **Our assessment**: Straightforward. The new thing is the surface: model inference is offered as an MCP tool rather than only through an SDK or HTTP API.

### Claim 2: Decision models are exposed as a tool for classification, routing, verification, and scoring, returning choices, scores, and boolean probabilities
- **Evidence**: Changelog description; docs page specifies three question types (`predicate`, `choice`, `score`), 1 to 20 questions per call, up to 4 images, 200,000 character cap, default model `openai/gpt-6-luna-decisions`, and `typesafe-ai/jev` as an example model ID.
- **Confidence**: settled (as a description of the tool); emerging (as a pattern)
- **Quote**: "asks a decision model typed questions about one input and returns choices, scores, and boolean probabilities, for classification, routing, verification, and scoring."
- **Our assessment**: Lets an agent get calibrated-style probabilities for a check instead of free-text judgment. Docs advise "Ask every question about the same input in one call." Whether the probabilities are actually calibrated is not shown; see Hamel's calibration claims.

### Claim 3: Decision calls support a confidence fallback that reruns uncertain answers on another model, billed in full
- **Evidence**: Docs page, Fallback object: `confidenceBelow` (choice/score) or `probabilityBetween` (predicate, e.g. `[0.4, 0.6]`); "fallback answers carry no confidence".
- **Confidence**: settled (tool feature); anecdotal (no evidence it improves accuracy)
- **Quote**: "Reruns the decision with another model when an answer is uncertain. A rerun is billed too, and fallback answers carry no confidence."
- **Our assessment**: A built-in cheap-model-then-escalate cascade keyed on uncertainty. This is a concrete mechanism for cost-aware verification. The quote is from the docs page, not the changelog.

### Claim 4: An extraction model tool pulls typed field values from text, PDFs, and images
- **Evidence**: Docs page: 1 to 20 fields, `text` or `list` type, up to 4 files as base64 data URLs (no external URLs), returns `value`, `confidence` (0 to 1), `null` when absent; default model `scaledown/extract-1`.
- **Confidence**: settled (tool feature)
- **Quote**: "uses an extraction model to pull typed field values from text, PDFs, and images."
- **Our assessment**: Gives agents a structured-extraction primitive that returns null plus confidence rather than a hallucinated value. Useful for ingestion steps; effectiveness unmeasured here.

### Claim 5: Agents can chain the tools inside one session; the only concrete composition given is generate images, then score with a decision call, keep the best
- **Evidence**: One example prompt in the changelog. No other composition is shown (answers the Prospector's question 3: it is the only one in the changelog).
- **Confidence**: anecdotal
- **Quote**: "Your agent can chain the tools in one session, such as generating images and then scoring them with a decision call."
- **Our assessment**: A generate-then-verify (best-of-N with a model judge) loop. The pattern is plausible and cheap to try, but it is one illustrative prompt, not a result. Note it is best-of-4 and each image is billed.

### Claim 6: Auth reuses the Vercel MCP sign-in (no separate API key) and billing draws from the team's AI Gateway credits
- **Evidence**: Changelog; docs add that `teamId` is a required parameter naming whose credits pay, and that "A connection bound to a team is billed to that team."
- **Confidence**: settled
- **Quote**: "The tools authenticate with your existing Vercel MCP sign-in, so you don't need a separate API key. Usage comes out of your team's AI Gateway credits."
- **Our assessment**: Removes key distribution to the agent, which is a security benefit, but spend is no longer bounded by a per-key budget. Docs say the MCP catalog "does not create AI Gateway API keys", so the per-key budget feature (see cross-refs) does not obviously apply to MCP calls; this is our inference, not stated by the source.

### Claim 7: The text tool is positioned for second opinions and cross-model comparison, with explicit non-retry guidance on partial failures
- **Evidence**: Docs page for `generate_ai_gateway_text`: text-only (no files, images, tool calls), `maxOutputTokens` default 8,000 (max 32,000), 100-second time limit, `finishReason` of `timeout`, `interrupted`, or `error` with `incomplete: true`.
- **Confidence**: settled (tool behavior)
- **Quote**: "The call may still be billed in full, so don't retry it unchanged."
- **Our assessment**: Notable that billing is per-call regardless of completion, and the tool tells the calling agent not to blindly retry. This is agent-facing error design. Quote is from the docs page.

### Claim 8: The image tool is capped at 4 images per call and 4.4 MB per response, with up-front refusal of oversize requests
- **Evidence**: Docs page: `n` up to 4, default `openai/gpt-image-2`, default `jpeg` "which keeps responses small", image-only models (multimodal chat image models unsupported).
- **Confidence**: settled (tool limits)
- **Quote**: "Results return in one response capped at 4.4 MB."
- **Our assessment**: Shows that MCP response-size limits constrain what a model tool can return, which shapes the chaining pattern (only a few images can be generated and scored per round). Quote is from the docs page.

## Concrete Artifacts

```
# Changelog example prompt (vercel.com/changelog/vercel-mcp-can-now-run-ai-gateway-models)
Use AI Gateway to generate four product thumbnails of a matte black ceramic coffee mug on a plain white background. Then score each image with a decision model for how closely it matches that description, and keep the highest-scoring one.
```

```
# Install command (same changelog)
npx -y add-mcp https://mcp.vercel.com -g
```

```
# Docs sample prompts (vercel.com/docs/agent-resources/vercel-mcp/tools/ai-gateway/*)
decision:   Does this support ticket ask for a refund, and how urgent is it?
extraction: Extract the invoice number and contact names from this invoice PDF.
text:       Ask openai/gpt-5 for a second opinion on this error message.
image:      Generate a 1024x1024 icon of a rocket in flat design.
```

```
# Decision tool question types (docs, generate_ai_gateway_decision)
predicate -> yes probability
choice    -> chosen option with probabilities (1 to 255 options)
score     -> ordered scale (2 to 10 levels)
fallback: { model, question?, confidenceBelow | probabilityBetween: [0.4, 0.6] }
```

## Cross-References

- **Corroborates**: `blog-simonwillison-jev-decision-models.md`, Claim 4 (one input, many typed questions, three question types) matches the MCP tool's `questions` array of `predicate`/`choice`/`score`. `blog-simonwillison-jev-decision-models.md` Claim 1 (typed probabilistic output) matches the tool's return shape.
- **Contradicts**: None found.
- **Extends**: `blog-hamel-decision-models-for-evals.md`, Claim 1 and Claim 7 (threshold tuning, unverified calibration): the tool's `fallback` with `confidenceBelow`/`probabilityBetween` is a built-in thresholding mechanism, but the source gives no calibration evidence. `blog-vercel-agent-runs-mcp-cli.md` (Claim 2, MCP tools for observability): same MCP server, now also exposing inference rather than only read-only observability. `blog-vercel-ai-gateway-api-key-budgets.md` (Claim 1, Claim 4): per-key budgets guard agent spend; MCP-sign-in calls bill to team credits and the source does not say budgets apply.
- **Novel**: Decision and extraction models as agent-callable MCP tools (not an SDK call); MCP sign-in as the auth path to gateway inference; the one-call-bills-even-on-timeout behavior and "don't retry unchanged" guidance; `fallback` cascade parameters.

## Guide Impact

- **Chapter evals**: Add as an example of a decision model reachable as an agent tool for in-session verification (generate-then-score), citing this source, while flagging that the source provides no accuracy or calibration evidence (pair with Hamel's calibration claims).
- **Chapter harness**: Add as an example of model inference exposed as MCP tools (second-opinion text, extraction, decision), noting the tool-design choices: typed outputs, confidence fields, size caps, and explicit retry guidance.
- **Chapter economics**: Note that MCP-exposed inference bills to team credits per call (every image, every fallback rerun, and even incomplete text calls), so an agent loop of best-of-N plus judge multiplies cost; the source does not describe a spend cap for this path.

## Extraction Notes

- The changelog is very short; most concrete detail comes from the four linked docs reference pages, which were fetched as markdown. Quotes marked as from the docs page are verbatim from those pages; all others are verbatim from the changelog.
- The changelog's own page text was read via raw HTML; the "Vercel MCP AI Gateway tools reference" link points to the docs section above.
- Source is vendor marketing-adjacent but names concrete parameters. No benchmarks or user reports. Confidence kept at emerging.
- The inference about per-key budgets not applying to MCP calls is ours, flagged in Claim 6.
