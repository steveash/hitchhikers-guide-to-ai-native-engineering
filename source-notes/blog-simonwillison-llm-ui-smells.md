---
source_url: https://simonwillison.net/2026/Dec/7/llm-ui-smells/
source_type: blog-post
title: "LLM UI Smells & How to Avoid Them"
author: Simon Willison (link post); Taylor Finley (linked gist)
date_published: 2026-12-07
date_extracted: 2026-12-09
last_checked: 2026-12-09
status: current
confidence_overall: anecdotal
issue: "#5475"
---

# LLM UI Smells & How to Avoid Them

> Willison's link post points to Taylor Finley's gist cataloguing recurring "tells" in LLM-generated UI, a checklist designed to be pasted into an agent for a self-audit pass; the most guide-relevant items are the audit-pass pattern and "context leakage" of prompt/instruction content into user-facing copy.

## Source Context

- **Type**: blog-post (short link post) plus the linked gist, https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb. Both were read in full.
- **Author credibility**: Willison is a high-volume practitioner reporting first-hand use of Claude for UI work. Finley's background is not stated in either source. Neither source gives measurements.
- **Scope**: Visual and copy "smells" in generated UI, with a fix for each and a seven-row audit table. It does not cover measured outcomes, other models' tendencies or accessibility. The gist's "Why LLMs Emit Slop" causes (distributional convergence, RLHF "flamboyance") are unsupported speculation. The triage comment says to treat them that way, and so do we.

## Extracted Claims

### Claim 1: The gist is designed to be pasted into an agent to run an audit pass over its own UI output, and the audit caught something Willison had missed
- **Evidence**: Willison's first-hand report of one trial on one of his own projects.
- **Confidence**: anecdotal
- **Quote**: "The Gist is designed to be pasted into an agent to have it run an audit pass. I tried it on one of my own projects and it spotted something I hadn't yet stamped out."
- **Our assessment**: This is the only verification-relevant evidence in the source, and it is n=1 with the finding unspecified. The pattern is a written rubric used as a review prompt. That is cheap and plausible, but it is unmeasured: no false-positive rate and no comparison with an unprompted review.

### Claim 2: LLM-generated UI has recognisable tells, analogous to the known tells of LLM-generated text
- **Evidence**: Willison's own experience across experiments.
- **Confidence**: anecdotal
- **Quote**: "The more you lean into tools like Claude to help with UI design the more you start to notice the tells that show up in that context as well."
- **Our assessment**: Credible and consistent with the gist, but there is no frequency data. Willison explicitly endorses four of the eight smells as ones he has encountered himself: eyebrows, context leakage, fingernail cards and performative copy.

### Claim 3: Context leakage: the model cannot separate instructions given to it from what the user needs to read, so prompt or implementation details appear in user-facing copy
- **Evidence**: Examples in the gist ("Built with Hugo. Written from Neovim.", "One campus. One app." leaking a client brief, a database field `relation: known` turned into a button label). Willison independently reports the "All files processed locally in your browser" case.
- **Confidence**: anecdotal
- **Quote**: "The model cannot separate *instructions given to it* from *what the user needs to read*."
- **Our assessment**: The strongest item for the guide. It is a concrete, easily recognised failure mode of prompt content bleeding into output, and the gist's own example (an instruction like "make this run client-side" becoming a header) shows how the leak happens. The causal explanation is the author's interpretation and untested. The fix, "Audit every string through the user's eyes", is a human-review step that can also be delegated to an agent.

### Claim 4: Unconstrained, models converge on a statistical-mean aesthetic (purple/indigo gradients, rounded cards, Inter, 3-column grids)
- **Evidence**: Assertion only. The gist names `#6366f1` / `#8b5cf6` and similar defaults but cites no sampling or measurement.
- **Confidence**: anecdotal
- **Quote**: "LLMs generate the most probable next token. Unconstrained, an LLM's visual choices converge on the statistical average of every generic Tailwind/Dribbble/tutorial page scraped between 2019 and 2024"
- **Our assessment**: The observation (default aesthetic convergence) is plausible and commonly reported. The training-data explanation is speculation. The practical implication, that unconstrained design prompts yield defaults and need explicit constraints, is the usable part.

### Claim 5: Overcorrecting away from one default produces a second predictable default ("Tasteful AI" trap)
- **Evidence**: The gist describes the cream background, editorial serif, mono and terracotta combination. No data.
- **Confidence**: anecdotal
- **Quote**: "The counter-trend to slop has itself become a statistical average."
- **Our assessment**: Interesting for rule-writing: a negative rule ("no purple") can shift the model to a different default instead of producing a considered design. The note recommends matching the design language to the medium and problem domain, which is a positive constraint.

### Claim 6: Decorative status elements should be removed unless they signal an exceptional state
- **Evidence**: Design opinion with examples (always-on "ACTIVE" pill, "VERIFIED" on an internal logo).
- **Confidence**: anecdotal
- **Quote**: "Badges are for **exceptional state changes**"
- **Our assessment**: A taste rule rather than an AI-engineering finding. It matters here only as an example of an explicit, checkable standing rule.

### Claim 7: Each smell can be turned into a pass/fail check with a stated red flag
- **Evidence**: The gist's section 4 audit table. Its seven rows are Motivation, Eyebrows, Telemetry, Leakage, Copy Voice, Containers and Iconography.
- **Confidence**: anecdotal
- **Quote**: "Before shipping any UI screen or component, run it through this audit:"
- **Our assessment**: The table format of check, pass condition and red flag is a reusable shape for agent-readable review rubrics. Several rows are subjective ("Motivation") and depend on the agent's judgment. Note that the gist has eight numbered smells but seven checklist rows, because the "Tasteful AI" trap has no row.

## Concrete Artifacts

Audit checklist from the gist (Taylor Finley), abridged to row names and red flags:

```
| Check       | Red Flag |
| Motivation  | "It looked too plain without it." |
| Eyebrows    | `01 // OVERVIEW - ACTIVE` above an H2. |
| Telemetry   | Pulsing green dots on static things; `Verified` badges on internal apps. |
| Leakage     | "Processed client-side in browser" or "Built with modern React hooks". |
| Copy Voice  | Elevate, Unleash, Supercharge, Seamless, Intuitive, Empower. |
| Containers  | 12 identical rounded bordered cards on a rigid grid. |
| Iconography | Emojis decorating headers and buttons. |
```

## Cross-References

- **Corroborates**: None directly. `blog-ghuntley-engineer-away-slop.md` also treats "slop" as something to be engineered away, but its Claim 10 concerns code and verification cost, not UI output, so the match is thematic only.
- **Contradicts**: None found.
- **Extends**: `blog-addyosmani-earning-taste-judgment.md` Claim 9, which lists building a "rubric-based eval against real AI-generated pull requests" as a taste-building practice. This gist is a concrete, domain-specific rubric of that kind.
- **Novel**: (a) Context leakage as a named failure mode of prompt content bleeding into user-visible output. (b) A third-party rubric deliberately written to be pasted into an agent as an audit prompt. (c) The "overcorrection becomes the new default" observation.

## Guide Impact

- **Chapter verification** (`guide/verification.md`): A small optional example could mention a written rubric pasted into an agent as a review pass, citing Claim 1 as anecdotal (n=1, unquantified).
- **Chapter guardrails** (`guide/guardrails.md`): The "Tasteful AI" trap (Claim 5) is a cautionary note that purely negative style rules can shift defaults, so positive constraints are preferable.
- **Chapter context** (`guide/context.md`): Context leakage (Claim 3) is a short, concrete illustration of instructions bleeding into outputs. It needs better evidence before it is stated as a general finding.
- Overall: a low-priority, small extension at most, as the triage noted.

## Extraction Notes

- Read Willison's post in full (short link post) and the full gist raw text. The gist has eight numbered smells, while the triage comment says seven. The audit table has seven rows.
- No sub-pages were followed beyond the gist. Gist quotes were copied from the raw file.
- No contradictions were found, so no contradiction issue was filed.
- Speculative "why LLMs emit slop" claims (RLHF "flamboyance") are deliberately not extracted as claims.
