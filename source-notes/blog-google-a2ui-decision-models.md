---
source_url: https://developers.googleblog.com/using-decision-models-with-a2ui/
source_type: blog-post
title: "Using decision models with A2UI"
author: Greg Spencer and Vishal Motwani (Google A2UI)
date_published: 2026-12-21
date_extracted: 2026-12-22
last_checked: 2026-12-22
status: current
confidence_overall: anecdotal
issue: "#5824"
---

# Using decision models with A2UI

> A vendor post arguing that the routing and template choices behind a generated UI should be made by a decision model (typed questions with per-answer probabilities, threshold-gated, falling back to LLM generation), with vendor-reported numbers: 93.8% pass rate matching A2UI Express at 12x fewer input tokens, and 113 ms vs 317 ms median batch latency.

## Source Context

- **Type**: blog-post (vendor announcement, Google Developers Blog)
- **Author credibility**: Greg Spencer (Software Engineer, A2UI) and Vishal Motwani (A2UI PM). First-hand builders of the SDK; the post is promotional and the numbers are self-reported.
- **Scope**: Covers the experimental `a2ui-agent-experimental` Python package: the five implicit decisions an LLM makes when writing a screen, decision batches, confidence-threshold fallback, four strategies, and three use cases. Per triage, the Typeahead and Card Dealer demo walkthroughs are only noted briefly. The post has no methodology details for the benchmarks.

## Extracted Claims

### Claim 1: Writing a screen bundles five implicit decisions that the LLM emits token by token
- **Evidence**: Design analysis by the authors. They also report that reading the component catalog costs about 5,500 input tokens per generation on 16 structured screens.
- **Confidence**: emerging
- **Quote**: "Each is a choice and many times it is only among the components and templates the developer has already defined, yet the LLM writes every one of them out, token by token."
- **Our assessment**: A useful decomposition (needs screen? which components? layout? optional parts? slot values?). It generalizes: many "generation" steps in agent harnesses are really classification among developer-defined options.

### Claim 2: A decision model answers typed question batches in parallel and cannot pick options outside the developer's list
- **Evidence**: Design description of `DecisionBatch` (boolean, choice, score questions); batches can chain (template route, then extraction, then slot assignment).
- **Confidence**: settled (as a description of the design)
- **Quote**: "It can only pick from the options a question lists, so it cannot produce a component that isn’t in the catalog."
- **Our assessment**: A structural guarantee stronger than prompting or even schema-constrained decoding for the component-choice step. Content values still come from an LLM or extraction model, so hallucinated content is not eliminated.

### Claim 3: Median latency for a ~5-question batch was 113 ms on Jev vs 317 ms on gemini-decision-2
- **Evidence**: Typeahead sample benchmark, 30 batches. No hardware, concurrency, network or variance details.
- **Confidence**: anecdotal
- **Quote**: "In the Typeahead sample’s benchmark of 30 batches, a batch of about five questions took 113 ms at the median on"
- **Our assessment**: Single benchmark from the sample app; useful as order-of-magnitude (sub-second decisions) rather than a model comparison. The post attributes Jev's advantage to "simple workloads" and prefers gemini-decision-2 for larger catalogs and media (262k vs 64k token context, multimodal inputs), which is a spec claim, not a measured one.

### Claim 4: DecisionFormat matched A2UI Express on pass rate (93.8%) with 12x fewer input tokens
- **Evidence**: "16 structured screens" (forms, receipts, dashboards). 93.8% equals 15/16, so the result is one screen short of perfect; the sample is tiny and the pass criteria are not defined.
- **Confidence**: anecdotal
- **Quote**: "DecisionFormat passed as many runs as A2UI Express (93.8%), with 12x fewer input tokens, which lowers cost along with latency."
- **Our assessment**: Directionally plausible, since template routing avoids shipping the full catalog in the prompt. Treat 12x as vendor-reported on a small hand-picked set. The comparison is also favorable by construction: screens were "structured" and describable in advance.

### Claim 5: Constraining to registered templates makes layouts deterministic and predictable
- **Evidence**: Design argument; no user study.
- **Confidence**: emerging
- **Quote**: "the same kind of request always gets the same layout, so the screen stays predictable and users build muscle memory for it."
- **Our assessment**: A real tradeoff: predictability is gained at the cost of flexibility, which is why the fallback path exists.

### Claim 6: Per-decision probabilities gate each decision, with fallback to the existing LLM path
- **Evidence**: Default thresholds: 0.7 for a template match in `DecisionCascadeRouter`, 0.5 for a decision predicate. Fallback is A2UI Express or plain text.
- **Confidence**: emerging
- **Quote**: "the SDK uses an answer only when that probability clears a threshold."
- **Our assessment**: Maps directly onto the confidence-gated escalation pattern. The thresholds are defaults with no stated tuning basis; Hamel's note (see cross-references) argues such defaults should be tuned against labeled data.

### Claim 7: Because each decision is a separate question with a probability, it can be logged, tested and tuned independently; fallbacks reveal what to templatize
- **Evidence**: Authors' assertion; no example of an eval harness is shown.
- **Confidence**: anecdotal
- **Quote**: "Each decision is a separate question with its own probability, so each one can be logged, tested and tuned on its own."
- **Our assessment**: The most relevant claim for the evals chapter: decomposing generation into discrete decisions makes components individually evaluable. The related point "The turns that fall back to A2UI Express show which screens to turn into templates or macros next." is a cheap feedback loop for growing coverage.

### Claim 8: Decision predicates implement fuzzy validation rules server-side
- **Evidence**: Worked example: an agenda field validated by a boolean question; "Q3 budget review" fails, "Launch review: timeline, owners, go or no-go" passes; a rate limiter caps calls per session.
- **Confidence**: anecdotal
- **Quote**: "A regular expression can check that a date is valid, but not whether an agenda is about the launch."
- **Our assessment**: Interesting use of a classifier as a validator. Two examples only, with no false-positive rate, and the 0.5 threshold on user-facing validation is untested.

### Claim 9: Existing text-only agents can be upgraded with cards without changing their prompts
- **Evidence**: `ProseSurfaceUpgrader` runs after the reply is written; one batch decides whether a card applies and fields are copied from the reply; otherwise text stays.
- **Confidence**: anecdotal
- **Quote**: "A reply with no record, or with a missing field, stays text, and the agent’s prompt does not change."
- **Our assessment**: A low-risk, additive pattern (post-processing layer with safe default), though shown only in a demo.

### Claim 10: Decision models handle screens that can be described in advance; the LLM handles the rest
- **Evidence**: Authors' summary of the architecture.
- **Confidence**: emerging
- **Quote**: "In summary, a decision models handle the screens a developer can describe in advance, and the LLM handles the rest."
- **Our assessment**: An honest scoping statement. The 12x and latency gains apply only to the covered fraction; the post gives no coverage rate for real traffic.

## Concrete Artifacts

```
Decision question types (blog text, Google Developers Blog):
  gate:needs_ui      -> boolean
  route:template     -> choice
  (also: score)
Strategies: DecisionCascadeRouter (default threshold 0.7 for template match),
  DecisionFormat, ProseSurfaceUpgrader, decision predicate (passes at >= 0.5)
Package: a2ui-agent-experimental (PyPI); predicate helper: build_predicate_agent_functions
```

Reported numbers (all vendor-reported): ~5,500 input tokens per generation to read the component catalog (16 structured screens); DecisionFormat 93.8% pass rate = Express, 12x fewer input tokens; median batch latency 113 ms (Jev) vs 317 ms (gemini-decision-2), 30 batches of ~5 questions; context limits 262k (gemini-decision-2) vs 64k (Jev).

## Cross-References

- **Corroborates**: `blog-google-a2ui-swappable-inference-formats.md` Claim 7 (Jev-based decision approach gives much lower latency, tiny-sample demo); `blog-google-on-device-structured-decisions-ai-edge-gallery.md` Claim 3 (probabilities/confidence used for gating and escalation) and Claim 5 (deterministic guards around the model); `docs-github-copilot-decision-models-cli-sdk.md` Claim 2 (per-answer probabilities in a single pass).
- **Contradicts**: None found.
- **Extends**: `blog-google-a2ui-swappable-inference-formats.md` (the October post pointed to jev2ui; this turns it into SDK strategies with a fallback to Express); `blog-hamel-decision-models-for-evals.md` Claim 1 (default 0.50 thresholds used unexamined) as the thresholds here are untuned defaults; `blog-simonwillison-jev-decision-models.md` Claim 4 (state plus many parallel typed questions).
- **Novel**: Applying decision models to UI generation specifically; the confidence-threshold fallback to LLM generation as an architecture; using fallbacks as a signal for which templates to add; fuzzy-rule server-side validation via a decision predicate.

## Guide Impact

- **evals chapter**: Cite as an example that decomposing a generation task into discrete typed decisions makes each decision individually loggable and testable (Claim 7). Note the thresholds 0.7/0.5 are untuned defaults and the benchmark (16 screens) is too small to rely on.
- **harness chapter**: Add the pattern "cheap classifier chooses among pre-registered options; LLM only fills content; low confidence falls back to the existing LLM path", with vendor-reported savings flagged as anecdotal (Claims 4, 6, 10).

## Extraction Notes

- Read the full article via fetched page text (no sub-pages followed; the quickstart and how-to guide live on a2ui.org and were not read). Quotes were copied from the page text; the page contains grammatical slips (for example "a decision models handle") which are preserved verbatim.
- Published date taken from the page (Dec. 21, 2026). Videos and animations were not viewable.
- Evidence is vendor-reported with no methodology, so overall confidence is anecdotal.
