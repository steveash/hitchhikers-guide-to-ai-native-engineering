---
source_url: https://www.thoughtworks.com/insights/blog/generative-ai/recpt-itemized-receipt-for-carbon-cost-of-enterprise-ai
source_type: blog-post
title: "RECPT: An itemized receipt for the carbon cost of enterprise AI"
author: "Silvia Hernández and Lisa McNally (Thoughtworks)"
date_published: 2026-11-23
date_extracted: 2026-12-20
last_checked: 2026-12-20
status: current
confidence_overall: anecdotal
issue: "#5766"
---

# RECPT: An itemized receipt for the carbon cost of enterprise AI

> A concept-level hackathon writeup proposing per-request telemetry (tokens, model, region, live carbon intensity, cost) as the unit of AI environmental accounting; it reports no measurements, code, or schema.

## Source Context

- **Type**: blog-post (Thoughtworks Insights, Generative AI)
- **Author credibility**: Thoughtworks staff writing about an internal AI/works™ Innovation Hackathon project. They state "none of us were engineers". Thoughtworks originated the Cloud Carbon Footprint (CCF) methodology that RECPT builds on. The piece also promotes Thoughtworks' Agent/works™ platform, so it has a vendor-positioning element.
- **Scope**: Covers the problem framing, a three-layer design, two implementation hurdles, and next steps. It does NOT publish any RECPT measurements, code, field-level schema, benchmarks, or accuracy/latency figures. The only quantitative figure is the data-center electricity growth comparison.

## Extracted Claims

### Claim 1: Cloud invoices and FinOps/carbon tools cannot attribute energy, water, or carbon to individual AI inferences or workloads
- **Evidence**: Assertion by the authors; no data presented.
- **Confidence**: anecdotal
- **Quote**: "The cloud invoice shows what you paid, but not how much electricity, cooling water or carbon it took to produce each answer, or which workloads drove it."
- **Our assessment**: Plausible and consistent with the token-cost-accountability theme elsewhere in the corpus, but it is a generalization about "most enterprises" with no survey behind it.

### Claim 2: AI-focused data-center electricity use grew about 50% in 2025 versus 17% for all data centers
- **Evidence**: A single statistic; the article text does not cite its source inline (the issue triage attributes it to the IEA, which we did not verify in the article body).
- **Confidence**: emerging
- **Quote**: "Electricity use in AI-focused data centers grew about 50% in 2025, far outpacing the 17% growth across all data centers"
- **Our assessment**: Useful motivating context, but unsourced in the text; do not cite as a primary figure without tracing it.

### Claim 3: Existing tooling is split: FinOps tracks spend, cloud monitoring reports carbon at infrastructure level, and neither shows per-inference detail (model, tokens, region, environmental cost)
- **Evidence**: Authors' characterization of the tool landscape.
- **Confidence**: anecdotal
- **Quote**: "FinOps platforms track spend; cloud monitoring tools report carbon at the infrastructure level."
- **Our assessment**: Reasonable framing of the gap. The "itemized receipt" analogy (one record carrying both cost and emissions) is the article's main conceptual contribution.

### Claim 4: Emerging EU and APAC regulation is moving toward activity-based carbon reporting
- **Evidence**: Assertion; no specific regulation named.
- **Confidence**: anecdotal
- **Quote**: "emerging regulatory standards in the EU and APAC are moving toward activity-based carbon reporting"
- **Our assessment**: Unverifiable from this source. Treat as a hypothesis the guide would need a regulatory source to support.

### Claim 5: RECPT is built on two open foundations (CCF methodology and OpenTelemetry GenAI semantic conventions) in a three-layer design: observability, normalized telemetry, governance
- **Evidence**: Architecture description only; no diagrams, code, or numbers.
- **Confidence**: emerging
- **Quote**: "It builds on two foundations: the Cloud Carbon Footprint (CCF) methodology, which Thoughtworks originally created and open-sourced, and the OpenTelemetry semantic conventions for generative AI."
- **Our assessment**: Building on OTel GenAI conventions is a sound design choice and aligns with the corpus's OTel notes. Note a tension in the article: it lists "Aligning with open OpenTelemetry standards" as future work, even though the design layer claims to build on OTel conventions. The authors do not reconcile this.

### Claim 6: Per-request telemetry captures tokens, model, and region, then correlates them with activity-based carbon intensity factors, real-time cost, and energy use, in a provider-independent format
- **Evidence**: Description of the record's contents; no field names or example record.
- **Confidence**: anecdotal
- **Quote**: "For every request, RECPT captures usage metadata: tokens, model and region."
- **Our assessment**: This is the extractable "schema" at concept level (tokens, model, region, carbon intensity, cost, energy, water). It is not a published schema, so it cannot be adopted as-is.

### Claim 7: Provider usage reporting is inconsistent and must be normalized into a single schema for multi-cloud use
- **Evidence**: First-hand experience from the 48-hour build.
- **Confidence**: anecdotal
- **Quote**: "Every model provider and cloud platform reports usage differently."
- **Our assessment**: Credible and a recurring practical problem (cf. cache-inclusive vs exclusive token counting in the gh-aw OTel notes). The article gives no specifics on which providers differ or how.

### Claim 8: Grid carbon intensity varies by region and time of day, so a static emissions factor would be wrong and intensity should be a live variable
- **Evidence**: Design decision the team reports making ("We pivoted").
- **Confidence**: emerging
- **Quote**: "A static emissions factor would have been simpler, but it would also have been wrong."
- **Our assessment**: Technically sound (grid carbon intensity is known to vary). No data shows how much the live approach changed their estimates.

### Claim 9: Telemetry could drive governance policies, specifically carbon-aware routing and loop prevention, in a control plane such as Agent/works™
- **Evidence**: Explicitly speculative; the authors say "this needs further experimentation and validation". The demo "modelled" routing under "simulated peak traffic".
- **Confidence**: anecdotal
- **Quote**: "Potential policies include carbon-aware routing, which sends requests to lower-impact models or regions where appropriate, and loop prevention, which stops runaway agent behavior from silently burning compute."
- **Our assessment**: The loop-prevention framing (runaway agents burning compute) overlaps with budget-cap controls in other notes. The carbon-aware routing is untested, with no evidence of quality or cost trade-offs.

### Claim 10: The prototype was built in 48 hours by non-engineers using AI tools, and is explicitly a prototype, not enterprise-ready
- **Evidence**: Authors' account; the demo was a 10-minute live pitch.
- **Confidence**: anecdotal
- **Quote**: "At present, RECPT is a hackathon prototype that proved an idea."
- **Our assessment**: "Proved an idea" is not backed by any reported result. Enterprise-readiness gaps listed: collector latency, more providers, OTel alignment, audit-ready ESG reporting.

## Concrete Artifacts

No code, config, or measurements are published. The only structured content is the described per-request record and layers (our paraphrase of the article, not a quote):

```
RECPT per-request record (concept level; Thoughtworks, 2026-11-23):
  inputs:   tokens, model, region
  joined:   activity-based carbon intensity (live, region/time-varying),
            real-time cost, energy use (water also tracked)
  basis:    CCF methodology + OpenTelemetry GenAI semantic conventions
  planned:  carbon-aware routing, loop prevention, audit-ready ESG reports
```

Stated next steps (verbatim from the article): "Refining the telemetry collectors so measurement adds minimal latency to each request." / "Expanding support to more model providers." / "Aligning with open OpenTelemetry standards, so RECPT data travels with the rest of an organization's observability stack." / "Building in audit-ready compliance reporting for ESG disclosures."

## Cross-References

- **Corroborates**: `blog-thoughtworks-kamelman-token-crisis.md` (Claims 1 and 8) on token spend lacking ownership and attribution and on retry loops without hard boundaries; `blog-vercel-ai-gateway-api-key-budgets.md` (Claim 4) on runaway agent loops as a cost risk, which RECPT's "loop prevention" targets from an emissions angle.
- **Contradicts**: None found. No contradiction issue filed.
- **Extends**: `docs-ghaw-opentelemetry-genai-migration.md` and `blog-ghaw-v1-4-15-opentelemetry-genai-defaults.md` (OTel GenAI conventions as the telemetry substrate); RECPT proposes adding carbon/water/cost dimensions on top. `blog-thoughtworks-omahony-fugu-model-routing-critique.md` (Claim 5) is a counterweight: any carbon-aware routing would need the same own-task evals before trusting it.
- **Novel**: Carbon, water, and energy attribution per AI request (GreenOps) is not covered elsewhere in the corpus. Related but different: `blog-green-sandboxing-rogue-agents.md` (not about emissions telemetry, not verified as relevant).

## Guide Impact

- **Chapter economics.md**: Optional short mention that cost telemetry per request could carry an environmental dimension, citing this source as a concept only (anecdotal, no measurements). Do not present RECPT as a usable tool. Not enough evidence for a recommendation.
- **Chapters on observability/evals**: No change recommended. The article contributes nothing beyond pointing to OTel GenAI conventions.

## Extraction Notes

- Read the full article (fetched the page HTML and extracted text); it has no linked sub-pages worth following and no code or figures.
- The article is short and concept-level; the note is correspondingly thin, and `confidence_overall` is anecdotal for that reason.
- Cross-reference claim numbers were checked against the headings in the cited notes. Claim 9 and the artifacts paraphrase are the author's description, not quotes, except the verbatim next-step lines.
