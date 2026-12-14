---
source_url: https://simonwillison.net/2026/Dec/9/running-local-llms/
source_type: blog-post
title: "Running local LLMs like Qwen inside Datasette to analyze data and build custom apps (Advent Day 9)"
author: Simon Willison
date_published: 2026-12-09
date_extracted: 2026-12-14
last_checked: 2026-12-14
status: current
confidence_overall: anecdotal
issue: "#5599"
---

# Running local LLMs like Qwen inside Datasette (Advent Day 9)

> A short link post announcing `datasette-llama-server`, a plugin that runs a llama.cpp `llama-server` subprocess so Datasette Agent can use local Qwen models offline; the quality claims live in a video that could not be read, so only the setup pattern and model-size tradeoff are extractable.

## Source Context

- **Type**: blog-post (link-blog entry; part of the "Datasette Advent 2026" series; main content is an embedded YouTube demo video).
- **Author credibility**: Simon Willison is the creator of Datasette and author of the plugins involved. First-party announcement; no independent verification.
- **Scope**: Covers the plugin's existence, two model sizes, the offline property, and one launch command. Does NOT cover: answer quality, latency, hardware requirements beyond model file sizes, failure modes, or permission handling for local models. The video was not readable as text, so any claims made only in the video are unverified.

## Extracted Claims

### Claim 1: datasette-llama-server serves local models through a managed llama-server subprocess, making them promptable via Datasette Agent
- **Evidence**: First-party plugin announcement; no code or benchmarks in the text.
- **Confidence**: anecdotal
- **Quote**: "datasette-llama-server is a brand new plugin for Datasette that uses a llama-server subprocess (from llama.cpp) to serve local models that can then be prompted through Datasette Agent."
- **Our assessment**: Plausible and low-risk to accept as a description. The pattern (the host application owns the inference-server lifecycle, so the agent layer stays backend-agnostic) is a reusable idea, but the post gives no architectural detail.

### Claim 2: The plugin was demonstrated with a small and a large local model, spanning a ~20x size difference
- **Evidence**: Model sizes stated in the post; demo outcomes only in the video.
- **Confidence**: anecdotal
- **Quote**: "In this video I demonstrate the new plugin running both Qwen 3.5 4B (2.7 GB) and Qwen 4 35B-A3B (58.8 GB) to explore data in Datasette, answer questions, and even build a custom dashboard using Datasette Apps."
- **Our assessment**: Useful as a data point on the footprint of agent-capable local models (2.7 GB vs 58.8 GB). Which model succeeded at which task (e.g. dashboard building) is not stated in text; treat as unverified.

### Claim 3: Once models are installed, the whole agent-over-data workflow can run offline
- **Evidence**: Architectural consequence of local inference; asserted, not demonstrated in text.
- **Confidence**: anecdotal
- **Quote**: "Since these are local models, all of this can run entirely offline once the models themselves have been installed."
- **Our assessment**: Follows directly from the design. Relevant for privacy/air-gapped data analysis. Caveat: the launch command uses `uvx`, which needs network on first run, so "offline" applies after setup.

### Claim 4: A single command launches Datasette with agent, apps and a bundled llama-server on macOS
- **Evidence**: Verbatim command in the post (see Concrete Artifacts).
- **Confidence**: anecdotal
- **Quote**: "Here's the command I ran on my Mac to start Datasette with the necessary plugins (and the bundled copy of llama-server):"
- **Our assessment**: Notable that the Mac plugin variant bundles the llama-server binary, lowering setup friction. The `--root` flag grants root-level permissions, which is fine for a local demo but is not a pattern to copy for shared deployments.

## Concrete Artifacts

From the post (Simon Willison, 2026-12-09):

```
uvx --with datasette-apps \
  --with datasette-llama-server-mac \
  --with datasette-agent \
  datasette content.db --root --internal internal.db

wget https://datasette.io/content.db
```

## Cross-References

- **Corroborates**: None directly.
- **Contradicts**: None.
- **Extends**: `blog-simonwillison-datasette-agent-charts.md` (same Datasette Agent plugin ecosystem; this adds a local-model backend rather than a new agent tool) and `blog-simonwillison-datasette-agent-micropython.md`. `blog-thoughtworks-lovin-gall-local-inference-boundary.md` discusses local-inference constraints (Claim 5: physical token budget, Claim 10: third-party weights such as Qwen); this post is a hands-on example of third-party Qwen weights running locally, though without any discussion of those constraints.
- **Novel**: A concrete example of wiring a llama.cpp server subprocess into an agent plugin system, with named local Qwen models and file sizes.

## Guide Impact

- **`guide/ref-other-harnesses.md`**: At most, a one-line mention that agent harnesses can use a locally managed llama.cpp backend (example: datasette-llama-server). Evidence is thin; do not make this a recommendation.
- **Other chapters**: No change recommended. No quality or reliability claims are verifiable from text.

## Extraction Notes

- The post is roughly 150 words plus a YouTube embed. The full text was read; the video content (demo outcomes, model comparison) was not accessible, so no claims about answer quality or dashboard-building reliability are recorded.
- No linked substantive pages were followed beyond the series index titles (Datasette Apps, LLM CLI, Datasette permissions), which are separate Advent posts.
- No contradictions found.
