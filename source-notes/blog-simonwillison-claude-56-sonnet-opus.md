---
source_url: https://simonwillison.net/2026/Dec/21/claude-5-6/
source_type: blog-post
title: "Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you"
author: Simon Willison
date_published: 2026-12-21
date_extracted: 2026-12-28
last_checked: 2026-12-28
status: current
confidence_overall: anecdotal
issue: "#5916"
---

# Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you

> Willison's hands-on first impressions of Opus 5.6 / Sonnet 5.6 (a mech animation at Medium effort, a 50-minute Max-effort "AI slop" video, pelican SVGs at all five effort levels), framed by his reading of Anthropic's new block on LLM pretraining research and the community backlash.

## Source Context

- **Type**: blog-post (short first-hand commentary; embedded transcripts, videos and SVG images were not machine-readable, so only the text was extracted).
- **Author credibility**: Simon Willison, trusted-feed author (Django, Datasette, `llm`) with a long record of informal model tests in this corpus. Observations are first-hand but unsystematic.
- **Scope**: Qualitative impressions, one policy summary, and a speculative market note. It gives no quantitative effort-level comparison, and Sonnet 5.6 gets almost no testing ("I haven't spent much time with Sonnet 5.6 yet"). Pricing, safeguards and fallback are covered in `blog-anthropic-claude-opus-5-6-and-sonnet-5-6.md` and are not repeated here.

## Extracted Claims

### Claim 1: Anthropic will block LLM-pretraining research starting with its next Opus model, justified by "compute multiplier" risk
- **Evidence**: Willison quotes a tweet from Anthropic co-founder Sam McCandlish (not independently verified by us).
- **Confidence**: emerging
- **Quote**: "Starting with our next Opus model, we’ll block research on LLM pretraining."
- **Our assessment**: A vendor policy statement, relayed second-hand. Note the tension with the Anthropic launch note, which describes a "narrow set of LLM pretraining research" classifier already on the 5.6 models (see Cross-References). Treat the exact scope and timing as unsettled.

### Claim 2: Anthropic's own research models are exempt from the limits
- **Evidence**: Same McCandlish quote.
- **Confidence**: emerging
- **Quote**: "Our own research models don’t have these limits."
- **Our assessment**: Explains why the policy is read as asymmetric. It is an important dependency-risk fact for anyone building AI/ML research tooling on Claude.

### Claim 3 (author's interpretation): The policy is about recursive self-improvement and can be read as "pulling up the ladder"
- **Evidence**: Willison's inference; no direct evidence offered.
- **Confidence**: anecdotal
- **Quote**: "They’re framing this as a safety issue, but it’s hard not to see this as them pulling up the ladder behind them—ensuring outside researchers can’t use Claude to help them catch up."
- **Our assessment**: Opinion. Attribute it as his, not as fact.

### Claim 4: Community backlash produced the "MITNC-1.0" (MIT + NO CLAUDE) license, reportedly in ~11,000 repos
- **Evidence**: Willison hedges with "apparently"; no link or count methodology given.
- **Confidence**: anecdotal
- **Quote**: "has apparently shown up in 11,000 repos already."
- **Our assessment**: Interesting signal of vendor-policy backlash. The number is unverified. The license is source-available, not Open Source.

### Claim 5: Opus 5.6 at Medium effort handled an open-ended research-then-build prompt, taking an ambiguous requirement ("credible physics") seriously
- **Evidence**: One prompt (SFO terminal buildings become a stomping mech) run in the Claude iPhone app; transcript and video linked but not inspected.
- **Confidence**: anecdotal
- **Quote**: "It took “make sure the physics of the animation are credible” very seriously, adding a mode to the animation that illustrates the center of mass."
- **Our assessment**: N=1. It is mild evidence that Medium effort suffices for a decent creative build, and that explicit quality constraints in the prompt get interpreted constructively.

### Claim 6: At Max effort Opus 5.6 ran autonomously for 50 minutes on a vague creative task
- **Evidence**: One run, shared transcript linked.
- **Confidence**: anecdotal
- **Quote**: "Claude cranked for 50 minutes and made this"
- **Our assessment**: Concrete duration datapoint for Max-effort long-horizon runs. No cost or token figures were given.

### Claim 7: Opus 5.6 improvised a cross-modal verification workaround, rendering audio as an image to check levels with vision
- **Evidence**: Willison "caught" it doing this in the transcript. He notes Claude can generate sound with code but cannot listen back.
- **Confidence**: anecdotal
- **Quote**: "At one point I caught Opus 5.6 rendering out the sound as an image so it could use vision input to estimate if the levels were correct!"
- **Our assessment**: A useful illustration of agents closing feedback loops with the modalities they do have, and supporting evidence for "give agents a way to verify their own output". Single observation.

### Claim 8: Tool and modality asymmetries shaped the cross-vendor comparison
- **Evidence**: Willison lists two disadvantages for Claude versus GPT-6.3 Astra.
- **Confidence**: anecdotal
- **Quote**: "Astra had access to ChatGPT’s image generation model to create assets; Claude had to generate everything entirely with code."
- **Our assessment**: A reminder that product-level tool access, not just model quality, drives such comparisons. The other disadvantage he cites is that Astra can evaluate audio directly.

### Claim 9: Willison ran the pelican SVG at all five effort levels (low, medium, high, xhigh, max) for both models, but reports no stated findings in text
- **Evidence**: Images only; the text shows only the "max" pelicans and no analysis of effort-level differences.
- **Confidence**: anecdotal
- **Quote**: "I ran “Generate an SVG of a pelican riding a bicycle” against both Sonnet 5.6 and Opus 5.6 at all five of their effort levels—low, medium, high, xhigh, max."
- **Our assessment**: The triage hoped for effort-level observations. The text contains none beyond the setup, so do not cite this note for effort-level conclusions. It does confirm five effort levels exist for both models.

### Claim 10: Sonnet 5.6 is now Anthropic's free-tier model and so arguably the best freely available frontier model
- **Evidence**: Willison's belief, from a rollout fact; little testing.
- **Confidence**: anecdotal
- **Quote**: "I believe that means that Sonnet 5.6 now represents the frontier in terms of freely available models."
- **Our assessment**: Plausible but unverified and hedged.

### Claim 11: December 2026 frontier set is Opus 5.6, Gemini 4 Neon and GPT-6.3 Astra
- **Evidence**: Willison's market summary.
- **Confidence**: anecdotal
- **Quote**: "it looks like we’ll be going into the New Year with Opus 5.6, Gemini 4 Neon, and GPT-6.3 Astra as the frontier models to get our teeth into."
- **Our assessment**: Dated context, useful for the guide's model-landscape snapshots.

## Concrete Artifacts

```
Prompt (Opus 5.6, Medium effort, Claude iPhone app) — Willison, 2026-12-21:
Research detailed diagram maps of the layout of SFO airport, and then build me an animation where the airport terminal buildings all stand up together into a giant stomping mech robot and stomp around a bit, make sure the physics of the animation are credible

Prompt (Opus 5.6, Max effort; ~50 min run):
Make the most AI-slop video you possibly can

Prompt (Sonnet 5.6 and Opus 5.6, all five effort levels):
Generate an SVG of a pelican riding a bicycle

Prompt (Anthropic's Alex Albert, per Willison):
A pelican riding a bicycle. Take it as far as it can possibly go.
```

## Cross-References

- **Corroborates**: `blog-anthropic-claude-opus-5-6-and-sonnet-5-6.md` Claim 1 and Claim 10 (mentions of 5.6 capability and early-tester views; see also its Claim 9 on the holiday usage promotion, which Willison echoes as "2x usage limit"). Its Claim 2 lists a narrow pretraining-research classifier with redirect to the earlier model.
- **Contradicts**: None filed. Possible scope tension: McCandlish says the block starts "with our next Opus model", while the Anthropic launch note describes a pretraining-research classifier already on 5.6. That is likely a difference between a narrow classifier and a broader block, so no contradiction issue was filed.
- **Extends**: `blog-simonwillison-opus5-system-prompt-export-controls.md` and `blog-simonwillison-fable-5-export-controls.md` (vendor and government capability restrictions affecting practitioners); `blog-simonwillison-pelicanmaxxing.md` (pelican benchmark series).
- **Novel**: The MITNC-1.0 "NO CLAUDE" license backlash; the pretraining-research restriction as a dependency risk; the audio-as-image self-verification anecdote; the 50-minute Max-effort run.

## Guide Impact

- **`guide/ref-claude-code.md`** (already references the pretraining-research restriction near line 995): optionally add that Anthropic describes the policy as extending to its next Opus model and that its own research models are exempt (Claims 1-2), attributing both to McCandlish via Willison. Treat the "pulling up the ladder" framing as the author's opinion.
- **Model-selection / effort chapters**: do not cite this note for effort-level guidance. It gives only one Medium-effort datapoint and one 50-minute Max datapoint (Claims 5-6).
- **Vendor-risk discussion**: the policy shift and backlash illustrate vendor-policy and fallback risk for teams doing ML research with Claude (Claims 1-4).
- **Verification-loop guidance**: Claim 7 is a small anecdote supporting "let agents verify through whatever modality they have".

## Extraction Notes

- Fetched the full post HTML and read all text. Embedded videos, transcripts, and images were not inspected, so any effort-level differences visible in the SVGs are not captured.
- The post is short and mostly impressionistic, so `confidence_overall` is anecdotal.
- Policy claims are relayed second-hand from a tweet; the tweet itself was not fetched.
- I did not follow the linked previous mech posts or the transcripts.
