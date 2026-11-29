---
source_url: https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/
source_type: blog-post
title: "Code-driven AI illustrations are more useful than images from dedicated image models"
author: Simon Willison
date_published: 2026-11-28
date_extracted: 2026-11-29
last_checked: 2026-11-29
status: current
confidence_overall: anecdotal
issue: "#5003"
---

# Code-driven AI illustrations are more useful than images from dedicated image models

> Willison argues that having a text-output LLM write code (SVG, HTML/CSS, Canvas, Blender scripts, shaders) to produce images beats bitmap image models for editable artifacts, backed by one Gemini 4 Neon SVG poster session.

## Source Context

- **Type**: blog-post
- **Author credibility**: Simon Willison, prolific LLM-tooling commentator who has long experimented with SVG generation; claims here are explicitly personal preference ("feel to me"), not measured.
- **Scope**: Covers the editability argument, one worked SVG poster example (Kākāpō recovery project, AI Studio), a list of code-driven image targets, and a comparison with bitmap image models. Does not include benchmarks, multiple examples, or any quantitative comparison.

## Extracted Claims

### Claim 1: Frontier LLMs released in H2 2026 are much better at visual reasoning/design, and code-defined output stays cleanly editable
- **Evidence**: Author's general observation; supported by the single poster example.
- **Confidence**: anecdotal
- **Quote**: "Most importantly, because these images are defined using code you (or the model) can make further edits to them without any of the weirdness that comes from iterating with a text-input, image-output model."
- **Our assessment**: Plausible and consistent with other Willison notes, but no controlled comparison against an image model on the same brief.

### Claim 2: The concrete workflow was a single research-first prompt followed by short visual-fix turns, because the environment could not render SVG
- **Evidence**: Transcript linked by the author (exported from AI Studio as Markdown). Prompt and follow-ups are quoted in the post.
- **Confidence**: anecdotal
- **Quote**: "It took some iteration, partly because AI Studio doesn’t render SVGs, so the models there can’t spot visual mistakes without assistance."
- **Our assessment**: The useful engineering detail: a model writing visual code without a render step is blind, so the human supplied screenshots ("[IMAGE] The text here doesn't fit the pill, fix it"). This is the same render-and-look feedback-loop gap that coding agents with a browser/Playwright close. We did not open the linked transcript.

### Claim 3: The key property of the result is that everything is editable, by hand or in vector tools
- **Evidence**: The finished SVG poster; author notes it can be edited as text or opened in Inkscape, Illustrator or Boxy SVG.
- **Confidence**: anecdotal
- **Quote**: "Whether or not you like the poster, the key thing about it is that everything is editable."
- **Our assessment**: Solid, near-definitional property of code/vector output. The strongest transferable point in the post.

### Claim 4: Research-first prompting grounded the poster's facts, which the author verified
- **Evidence**: Prompt says "research details first"; AI Studio ran Google searches; author checked the numbers.
- **Confidence**: anecdotal
- **Quote**: "AI Studio ran Google searches to find those numbers—I’ve checked and they are all correct."
- **Our assessment**: Single spot-check by the author; fine as an anecdote, not evidence of reliability.

### Claim 5: A coding-agent environment generalizes this to any image mechanism representable as a file or script output
- **Evidence**: Enumerated list (generated image files, HTML/CSS, Canvas, Blender scripts, WebGPU shaders, PDF); no examples shown beyond a pointer to prior posts.
- **Confidence**: anecdotal
- **Quote**: "any image mechanism that can be represented by a file on disk or the output of a script can be targeted by a model with a coding agent."
- **Our assessment**: Reasonable framing; asserted rather than demonstrated in this post.

### Claim 6: Code-driven asset creation is a driver of the vibe-game-development surge, and tweaks are just more code
- **Evidence**: Assertion, naming Claude Opus 5.5, GPT-6 Astra and Gemini 4 Neon.
- **Confidence**: anecdotal
- **Quote**: "Building them with code means that tweaking, reusing, and remixing them is a case of the model writing even more code."
- **Our assessment**: Links to the author's earlier game-development note; causal claim ("one of the reasons") is unmeasured.

### Claim 7: Bitmap image models have residual limits: glitches, non-font text shapes, and flatness (no per-element/layer control)
- **Evidence**: Author's characterization; an appended update concedes Ideogram 4.0 claims "bounding-box layout control" via structured JSON prompting, so the "flat" limit is partly eroding.
- **Confidence**: anecdotal
- **Quote**: "They output text shapes directly from the model, which means you don’t get the same guaranteed consistency that you would have with a real font-based typography system."
- **Our assessment**: The text-consistency point is mechanistically sound; the "flat" claim is already softened by the author's own update, so treat as time-sensitive.

### Claim 8: Scope boundary — dedicated image models remain better for photorealism; code-driven wins for diagrams, posters, UI, visualizations, game assets
- **Evidence**: Author's stated preference.
- **Confidence**: anecdotal
- **Quote**: "If you are generating photorealistic images then dedicated image models still have their place."
- **Our assessment**: Honest scoping; the "better bet" claim is an opinion ("feel to me"), not a finding.

### Claim 9: "Bitter lesson" framing — general text LLMs became capable enough at design via code that a specialist image model was not required
- **Evidence**: Author's reversal of his own earlier view that Anthropic had a product gap; cites Claude presentations/website designs and Claude Design.
- **Confidence**: anecdotal
- **Quote**: "It turns out the text-output LLMs just kept getting more capable until they could handle visual design by writing code."
- **Our assessment**: Commentary on vendor positioning; low value for the guide beyond context.

## Concrete Artifacts

Prompt sequence from the post (Gemini 4 Neon in AI Studio; image placeholders as shown in the post):

```
Create an SVG poster promoting the Kakapo recovery project, research details first, make the poster look really cool and give it a 1970s graphic design

Make the kakapo a bit more realistic, especially the face (image search for references)

[IMAGE] The text here doesn't fit the pill, fix it

[IMAGE 2], [IMAGE 3] Also these
```
(Source: simonwillison.net post, "Poster design with Gemini 4 Neon" section.)

## Cross-References

- **Corroborates**: `blog-simonwillison-html-effectiveness.md` (Claim 1: richer visual output such as SVG diagrams by asking for code/HTML rather than plain text); `blog-simonwillison-vibe-game-development.md` (Claim 1 describes the game-design inflection this post cites as a driver of code-built assets).
- **Contradicts**: None found. No contradiction issue filed.
- **Extends**: `blog-simonwillison-kakapo-party.md` (Claim 1: Opus 5.5 produced a pixel-art canvas animation from one prompt, an earlier code-driven visual artifact on the same subject); `blog-simonwillison-pedalican-sprite-pipeline.md` offers the contrasting hybrid approach: its Claim 1 grounds generations on a canonical bitmap base image via an image-edit endpoint, and its Claim 7 shows alpha/despill problems with bitmap sprite output, which code-driven output sidesteps. Together they show code-driven vs. bitmap as a design choice, not a settled winner.
- **Novel**: The explicit head-to-head framing of code-driven images vs. bitmap image models, the editability/typography argument, and the rendering-blind iteration problem in a non-agentic chat UI.

## Guide Impact

- **Chapter 04 (context engineering)**: Optionally cite as a minor example that structured/code artifacts (SVG) are directly editable by both human and model, alongside the existing HTML-output material from `blog-simonwillison-html-effectiveness.md`. Low priority; the evidence is one anecdote and should be labelled anecdotal.
- **Feedback loops (any chapter covering verification)**: The "AI Studio doesn’t render SVGs" detail is a small illustration that generating visual code without a render/screenshot step requires human-supplied images; supports recommending render-capable environments.
- No change recommended to any recommendation currently in the guide.

## Extraction Notes

- Read the full post (fetched raw HTML, extracted text). Did not open the linked AI Studio transcript or the prior posts (3D models, SVG). Triage comments disagreed on novelty (low vs. medium) and chapter mapping; I kept the confidence at anecdotal as the post is a single-example opinion piece.
- All quotes were copied verbatim from the page text.
