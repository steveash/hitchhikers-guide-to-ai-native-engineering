---
source_url: https://www.thoughtworks.com/insights/blog/technology-strategy/x-act-relevant-search-a-tool-for-understanding-technical-maturity
source_type: blog-post
title: "X-Act Relevant Search: A tool for understanding technical maturity"
author: Samantha Molina (Thoughtworks)
date_published: 2026-12-11
date_extracted: 2026-12-12
last_checked: 2026-12-12
status: current
confidence_overall: anecdotal
issue: "#5563"
---

# X-Act Relevant Search: A tool for understanding technical maturity

> A hackathon-prototype recap showing that turning a hierarchical assessment framework into a RAG taxonomy required normalizing irregularities (undefined levels, mixed-level scoring, inconsistent scales) before retrieval could be trusted.

## Source Context

- **Type**: blog-post (hackathon project recap)
- **Author credibility**: Thoughtworks consultant describing their own prototype from a first advisory engagement. First-hand, but a single practitioner with no published metrics.
- **Scope**: Covers motivation, the taxonomy-building challenges, and brief reflections. It does not cover the RAG architecture, embedding/index choices, prompts, scoring method, code, or any evaluation of accuracy. The post is short and has no code, config, or metrics.

## Extracted Claims

### Claim 1: A natural-language search over a multilevel assessment framework (modules, sub-modules, parameters, questions) helps consultants under tight engagement timelines
- **Evidence**: Anecdote from the author's own advisory engagement; no measurements.
- **Confidence**: anecdotal
- **Quote**: "As those categories have a multilevel hierarchy (modules, sub-modules, parameters and questions) it can be overwhelming to understand the framework given the tight times for this kind of engagement"
- **Our assessment**: Plausible use case (RAG as a navigation aid over a large internal framework), but unvalidated. The tool also proposes a score for evidence, which is more consequential and is not evaluated.

### Claim 2: The main prototyping challenge was translating the framework into a structured taxonomy, because of irregularities that had to be corrected
- **Evidence**: Author's account of the build.
- **Confidence**: anecdotal
- **Quote**: "Perhaps the biggest challenge was translating the X-Act framework to a structured taxonomy; there were some irregularities that needed to be corrected."
- **Our assessment**: Consistent with the common view that data/knowledge preparation, not the model, dominates RAG effort. Cheap to believe, though stated without effort estimates.

### Claim 3: Undefined maturity levels must be marked explicitly so the RAG system does not infer over undefined criteria
- **Evidence**: Design decision reported by the author; no test of what the system did without the marking.
- **Confidence**: anecdotal
- **Quote**: "In some cases, maturity levels weren't defined for either module or sub-module; this needed to be marked explicitly to ensure the RAG system wouldn't infer over undefined criterias."
- **Our assessment**: The useful, generalizable point: represent absence explicitly in the retrieval corpus ("undefined") rather than leaving gaps the model will fill by inference. Unmeasured, but the mechanism is credible.

### Claim 4: Levels defined at differing hierarchy levels (module vs sub-module) required an extra taxonomy for scores
- **Evidence**: Author's description of a structural irregularity.
- **Confidence**: anecdotal
- **Quote**: "In other cases, the maturity level was defined at module level and other were defined at sub-module level making necessary to have a extra taxonomy for scores where this scenario was handled by any particular case."
- **Our assessment**: Shows that score/rubric attachment points vary across a hierarchy, so a separate score taxonomy was needed. Details of the extra taxonomy are not given.

### Claim 5: Inconsistent level scales (odd-only numbering, levels stopping at four) had to be reconciled
- **Evidence**: Examples given by the author.
- **Confidence**: anecdotal
- **Quote**: "Finally, there were discrepancies with the maturity levels exposed: for example, some were defined from one to five, but in some cases some levels were missed, like only having odd numbers and in other cases only going to the fourth level."
- **Our assessment**: Concrete failure-symptom list for source-data normalization. How they were reconciled is not stated.

### Claim 6: The tool has only been used in one client engagement
- **Evidence**: Author's explicit caveat.
- **Confidence**: anecdotal
- **Quote**: "I haven't yet used the tool outside of my current client engagement"
- **Our assessment**: Important limit on weight; treat as a prototype report, not validated practice.

### Claim 7: The tool let the author focus on evidence rather than navigating the framework, and breaking frameworks into taxonomies simplifies implementation
- **Evidence**: Self-reported benefit, no measurement.
- **Confidence**: anecdotal
- **Quote**: "Having this as a tool was a great help to me and allowed me to focus on the evidence rather than navigating over the complex X-Act structure."
- **Our assessment**: Self-assessed benefit; weak evidence.

## Concrete Artifacts

None. The post contains no code, configuration, metrics, or transcripts. The only structured detail is the list of taxonomy irregularities in Claims 3-5.

## Cross-References

- **Corroborates**: `blog-thoughtworks-asthagiri-ontology-failure-modes.md` Claim 9 (drafting taxonomies from existing structures and scoping to a concrete use case) and Claim 4 (retrieval benefit depends on cleanly structured, populated knowledge, not the schema alone) — loosely: both treat structure preparation as the hard part.
- **Contradicts**: None found.
- **Extends**: `blog-thoughtworks-xiong-ontology-llm-data-modernization.md` Claim 6 (reconciling conflicting definitions across sources surfaces gaps needing resolution) — this is a small-scale instance where one framework's own inconsistencies needed reconciliation.
- **Novel**: Only the narrow point that undefined levels in a rubric should be marked explicitly so RAG does not infer over them. Related but not overlapping: `blog-thoughtworks-penumarthi-jev-rag-pipelines.md` (RAG decision stages) and `blog-thoughtworks-code-argus-hackathon-agentic-devsecops.md` (same hackathon, different project).

## Guide Impact

- **Context chapter**: At most a one-line example under structuring domain knowledge for retrieval: encode missing/undefined entries explicitly in the taxonomy, and normalize inconsistent scales before indexing. Anecdotal, single-source; do not present as established practice.
- **Evals chapter**: No change; the post gives no evaluation of the proposed scoring.

## Extraction Notes

- Fetched the page directly and read the full article text; it is short. No sub-pages followed (none substantive).
- Low novelty, as the Prospector expected. Claim quotes copied verbatim from the page (including original typos such as "criterias").
- Cross-reference claim numbers verified against the cited notes' headings.
