---
source_url: https://simonwillison.net/2026/Dec/7/transcribe-2/
source_type: blog-post
title: "A web app for running live transcription through Cohere Transcribe 2"
author: Simon Willison
date_published: 2026-12-07
date_extracted: 2026-12-10
last_checked: 2026-12-10
status: current
confidence_overall: anecdotal
issue: "#5504"
---

# A web app for running live transcription through Cohere Transcribe 2

> A short practitioner anecdote: Claude Opus 5.5, driven from a phone via Claude Code Remote Control, built a web app that fakes live transcription on top of batch-only ASR models by repeatedly re-transcribing a growing, pause-delimited audio clip.

## Source Context

- **Type**: blog-post (short, ~300 words, one demo video, linked repo `simonw/cohere-transcribe-ui`)
- **Author credibility**: Simon Willison is a widely read practitioner-grade commentator on LLM tooling; first-person observation, not vendor marketing.
- **Scope**: Covers one app build and one technique. No metrics, no latency or word-error-rate numbers, no comparison with other approaches. The prompts and session transcript are not in the post.

## Extracted Claims

### Claim 1: Batch-only ASR models can be given pseudo-live transcription by cutting at pauses and re-transcribing a growing clip, capped at 20 seconds
- **Evidence**: Author's description of the app plus a video demo; code published in the repo.
- **Confidence**: anecdotal
- **Quote**: "Live transcription isn’t supported directly by the models, but Claude Opus 5.5 figured out we could detect small pauses in the audio and process everything from the starting point to that pause, then continually re-process the clip as it grows longer up to a cap of 20 seconds."
- **Our assessment**: Plausible and reusable. It trades compute (repeated re-inference over the same audio) for latency. The 20-second cap bounds the cost. The post gives no cost or latency figures.

### Claim 2: Re-transcription means earlier words can be revised, and the UI visibly corrects itself
- **Evidence**: The author's own caveat, shown in the demo.
- **Confidence**: anecdotal
- **Quote**: "The UI occasionally has to replace a word—“ocean” becoming “oceonography” for example—when the extended audio clip reveals that the original guess was incorrect."
- **Our assessment**: Honest disclosure of the tradeoff. Displayed text is unstable until the clip is finalised at a pause. Consumers that act on partial output would need to handle revisions.

### Claim 3: The agent, not the human, devised the chunking technique
- **Evidence**: Attribution in the post. There is no transcript of how it arrived at the approach.
- **Confidence**: anecdotal
- **Quote**: "Claude Opus 5.5 figured out we could detect small pauses in the audio"
- **Our assessment**: A small example of an agent solving a design problem (missing capability in the model) rather than just implementing a spec. Unverifiable beyond the author's account.

### Claim 4: A Claude Code Remote Control session started from a phone was enough to install a new model and build a working app, with iteration done almost entirely on the phone
- **Evidence**: Author's first-person account; resulting repo.
- **Confidence**: anecdotal
- **Quote**: "I read about the new models on my phone this morning, and since I have Claude Code Remote Control configured I kicked off a remote session on my MacBook Pro to have Claude install the model and figure out how to run it."
- **Our assessment**: A concrete example of the mobile-initiated, remote-host workflow. The author's prior setup (Remote Control configured, a capable MacBook) is a precondition, and the post does not say how many iterations or how long it took.

### Claim 5: Previewing the in-progress app over Tailscale closed the feedback loop from a phone
- **Evidence**: Single sentence in the post.
- **Confidence**: anecdotal
- **Quote**: "After some iteration—almost all of it through my phone, previewing the app via  Tailscale—I had something that worked really well."
- **Our assessment**: The useful pattern is the dev server on the host reachable from the phone over a private network, so the human can verify the agent's output without a laptop. Details (ports, auth, mic permissions over HTTPS) are not covered.

### Claim 6: The models are small and permissively licensed, so local use is practical
- **Evidence**: Sizes and licence stated in the post.
- **Confidence**: anecdotal
- **Quote**: "The full model is 4.32GB while the Nano model is just 933MB."
- **Our assessment**: Context, not a guide claim. It explains why a laptop-hosted agent could install and run the model.

### Claim 7: A follow-up shows the Nano model running in-browser via WebAssembly, enabling client-only live transcription
- **Evidence**: Update note crediting Robert Wittams; no detail given.
- **Confidence**: anecdotal
- **Quote**: "Robert Wittams got a quantized version of Nano working in WebAssembly, so now you can run live transcription directly in your browser."
- **Our assessment**: Third-party report, not independently checked. Peripheral to the guide.

## Concrete Artifacts

Workflow as described by the source (paraphrased summary, not a quotation):

```
1. Phone: read about new model -> start Claude Code Remote Control session
2. MacBook Pro (host): Claude installs the model, works out how to run it
3. Claude builds web app: upload, mic record, model A / B / both
4. Preview served from the host, viewed on phone over Tailscale
5. Iterate via phone until it works; code published at simonw/cohere-transcribe-ui
```

Live-transcription algorithm (summary of the source's description):

```
detect short pause -> transcribe [last cut point .. pause]
while clip grows (up to 20 s): re-transcribe whole clip, replace earlier words if changed
```

## Cross-References

- **Corroborates**: None directly. `blog-simonwillison-mlx-audio.md` also shows Willison running local speech models, but about a different mechanism.
- **Contradicts**: None found.
- **Extends**: `blog-simonwillison-mlx-audio.md` (local audio transcription on a laptop) now with a live/pseudo-streaming wrapper. `blog-simonwillison-datasette-tailscale.md` (Tailscale as access path) is the same private-network idea, applied to previewing agent-built apps. `docs-github-copilot-cli-remote-control-ga.md` covers a comparable remote-control capability on a different harness.
- **Novel**: Chunked re-transcription as a workaround for a non-streaming ASR model, with the revision caveat. The phone-initiated Remote Control session with Tailscale preview as a verification loop. `blog-vercel-ai-gateway-realtime-voice-speech.md` covers native realtime speech APIs, not this workaround.

## Guide Impact

- **`guide/interactive-sessions.md`**: Candidate anecdote for the remote/mobile-session material: start the session from a phone, run it on a capable host, and preview the output over a private network such as Tailscale. Single-source and anecdotal, so mark it as an example, not a recommendation.
- **`guide/delegation.md`**: Minor. An agent can fill a capability gap (no streaming support) by designing a workaround, not only following a spec. Too thin to change guidance.
- No dedicated speech chapter exists, so the transcription technique is at most a sidebar.

## Extraction Notes

- Read the full post (short). Fetched the page directly; no sub-pages followed. The repo and demo video were not inspected, so the technique's implementation details (pause thresholds, how the clip is finalised) are unknown.
- All quotes were copied from the page text. Dates in the post are 2026.
- Confidence stays anecdotal: one author, one demo, no measurements.
