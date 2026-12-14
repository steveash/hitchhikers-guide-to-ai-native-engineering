---
source_url: https://github.blog/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/
source_type: docs
title: "Decision models in GitHub Copilot"
author: GitHub (official changelog)
date_published: 2026-12-12
date_extracted: 2026-12-14
last_checked: 2026-12-14
status: current
confidence_overall: emerging
issue: "#5605"
---

# Decision models in GitHub Copilot (GitHub Changelog, December 12, 2026)

> GitHub ships decision models (structured yes-no / multiple-choice / scoring calls returning per-answer probabilities) as a public-preview programmatic surface in the Copilot SDK (`decisions.ask`) and headless CLI (`copilot -p --decision`), explicitly separated from interactive chat.

## Source Context

- **Type**: docs (vendor changelog entry, ~250 words, "1 minute read"). No linked sub-pages beyond the Copilot SDK documentation pointer were substantive enough to follow.
- **Author credibility**: GitHub's own product team; authoritative about API shape and availability, but offers no metrics, pricing, eval data or failure detail.
- **Scope**: API shape, model discovery, headless CLI invocation, availability. Does not cover quality, cost, calibration, latency, or the 32-question limit's rationale.

## Extracted Claims

### Claim 1: Agents need fast classification/routing calls that don't cost a full chat turn
- **Evidence**: Vendor motivation statement with example use cases; no data.
- **Confidence**: emerging
- **Quote**: "Agents and automation workflows often need fast classification or routing calls (e.g., checking whether an issue needs escalation, picking a tool or workflow, scoring an output) without spending a full chat turn."
- **Our assessment**: Plausible and consistent with other decision-model sources; the three examples (escalation, tool/workflow routing, output scoring) are a useful concrete taxonomy. Unquantified.

### Claim 2: Decision models answer structured questions with per-answer probabilities in a single pass
- **Evidence**: Product description only.
- **Confidence**: emerging
- **Quote**: "Decision models answer structured yes-no, multiple-choice, and scoring questions with probabilities for each answer in a single pass."
- **Our assessment**: Matches the Jev API shape. Whether the probabilities are calibrated is not addressed (see Hamel note on calibration).

### Claim 3: The SDK exposes a `decisions.ask` RPC taking up to 32 questions over shared context
- **Evidence**: API description.
- **Confidence**: settled (as a description of the preview API)
- **Quote**: "Use the `decisions.ask` RPC across any Copilot SDK to ask up to 32 structured questions over shared context in one request"
- **Our assessment**: Mirrors the "one state, many questions" design in the Jev note. The 32-question cap is a concrete batching limit to design around.

### Claim 4: Decision models are discoverable via `models.list`, with named models
- **Evidence**: Two model names given.
- **Confidence**: settled (for the preview)
- **Quote**: "discover available decision models (including `gpt-6-luna-decisions` and `microsoft-decision-1-1`) with `models.list`"
- **Our assessment**: Notable that decision models are exposed through the same model-listing mechanism as chat models, from multiple vendors (OpenAI-branded and Microsoft-branded).

### Claim 5: Headless CLI invocation with piped stdin as shared context, text or JSONL output
- **Evidence**: Interface description.
- **Confidence**: settled (for the preview)
- **Quote**: "Invoke decision models headlessly through `copilot -p` using the `--decision` option (boolean or multiple-choice) with piped standard input as shared context, returning concise text or JSONL output for scripts, skills, and workflows."
- **Our assessment**: Makes decision calls shell-composable (hooks, scripts, skills). Note the CLI supports only boolean and multiple-choice, whereas the SDK description mentions scoring too.

### Claim 6: Decision models are programmatic-only and hidden from interactive pickers
- **Evidence**: Availability statement.
- **Confidence**: settled (for the preview)
- **Quote**: "They do not appear in interactive model pickers."
- **Our assessment**: A design signal that these are a different tool class from chat models: a user cannot select one as their chat model. Also available "across all GitHub Copilot plans" in public preview.

## Concrete Artifacts

```
# Attributed to GitHub changelog 2026-12-12 (described, not shown as code in source)
SDK:  decisions.ask   -> up to 32 structured questions over shared context, one request
SDK:  models.list     -> discovers decision models (gpt-6-luna-decisions, microsoft-decision-1-1)
CLI:  <stdin as shared context> | copilot -p --decision ...   (boolean or multiple-choice; text or JSONL output)
```

(The exact CLI argument syntax is not given in the changelog; do not infer it.)

## Cross-References

- **Corroborates**: `blog-simonwillison-jev-decision-models.md` Claim 4 (one state, many questions in parallel) and Claim 5 (suited to classification tasks); `blog-hamel-decision-models-for-evals.md` Claim 11 (decision models for classification/routing at lower cost than LLMs).
- **Contradicts**: none found.
- **Extends**: `blog-simonwillison-jev-decision-models.md` and `blog-thoughtworks-mugrage-jev-decision-models-what-to-know.md` by showing a major agent-tooling vendor productizing the pattern in a CLI/SDK; `docs-github-copilot-cli-sdk-session-credit-limits.md` (same CLI/SDK surface, different feature).
- **Novel**: First vendor-integrated agent-harness surface for decision models (headless `--decision` flag, SDK RPC, exclusion from interactive pickers).

## Guide Impact

- **guide/evals.md**: Can cite this as an example of a harness-native, cheap non-chat call usable for judge/scoring steps, with the caveat that calibration and quality are unreported here (pair with the Hamel threshold/calibration guidance).
- **Agent routing/escalation guidance**: Add a one-line pointer that GitHub Copilot now offers a dedicated routing/escalation primitive (`decisions.ask`, `copilot -p --decision`) separate from chat turns; treat as preview.

## Extraction Notes

- Fetched the changelog page directly and read it fully; it is very short. Triage guidance followed: API shape and availability constraint extracted; no vendor quality claims exist to exclude. Page text mentions a "Copilot SDK documentation" link, which was not followed. Confidence is `emerging` because this is a public-preview, single vendor announcement with no evidence of performance.
