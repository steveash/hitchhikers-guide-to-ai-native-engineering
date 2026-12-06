---
source_url: https://arxiv.org/abs/2605.30208
source_type: paper
title: "Automating Low-Risk Code Review at Meta: RADAR, Risk Calibration, and Review Efficiency"
author: Chris Adams et al. (31 authors, Meta; incl. Audris Mockus, Peter Rigby, Nachiappan Nagappan)
date_published: 2026-05-28
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: emerging
issue: "#5186"
---

# Automating Low-Risk Code Review at Meta: RADAR

> Meta describes a production funnel (RADAR) that uses authorship/source gates, an ML Diff Risk Score, an LLM review agent and deterministic checks to auto-land low-risk diffs without human review, reporting 535K+ reviewed diffs and (non-causal, vendor-reported) lower revert and incident rates than non-RADAR diffs.

## Source Context

- **Type**: paper (arXiv cs.SE preprint; v1 2026-05-28, v2 2026-06-12; read via the arXiv HTML v2 rendering)
- **Author credibility**: Meta engineers plus academic software-engineering researchers (Mockus, Rigby, Nagappan). First-hand production telemetry, but the data is not released and all numbers are Meta's own.
- **Scope**: Covers the pipeline design, eligibility model by authorship/source, DRS and LLM review roles, one threshold change (p25 to p50), and observational safety/efficiency outcomes. Does not describe DRS model internals, the RADAR Approval "stricter criteria", or any defined "medium-risk" tier. It is not peer-reviewed as far as the page shows.
- **Framing note**: The abstract and body say "low to medium complexity" diffs (complexity, not risk). The paper never defines a medium-risk tier; routing is by DRS percentile cutoffs. The title says "Low-Risk".
- **Rendering caveat**: In the HTML, fractions render as `\frac{1}{3}` and `\frac{1}{50}`; read as one-third and one-fiftieth of the non-RADAR rate. "over 330%" reduction in time to close is the paper's wording and is mathematically impossible as a percent reduction (see Claim 8).

## Extracted Claims

### Claim 1: Review capacity, not code generation, is the bottleneck motivating automated review at Meta
- **Evidence**: Meta internal metrics: lines per human-landed diff +105.9% YoY, diffs per developer per month +51%, 80%+ of the increase attributed to agentic AI; share of diffs reviewed within 24h dropping; "thousands of pending diff reviews" in some groups.
- **Confidence**: emerging
- **Quote**: "a workflow that relies on humans reading most diffs does not scale"
- **Our assessment**: Strong industrial corroboration of the review-bottleneck thesis, though figures are Meta-internal and unreleased.

### Claim 2: Eligibility is layered and classifies by authorship and automation source first; the eligibility model itself encodes the risk strategy
- **Evidence**: Figure 2 classification tree: human vs bot diffs; bot diffs split into deterministic codemods, AI-generated codemods, and RACER runbooks, each with different gates.
- **Confidence**: emerging
- **Quote**: "the eligibility determination itself encodes the risk management strategy and explains the scope of automation"
- **Our assessment**: Tiering is by provenance and track record, not just diff content. Useful complement to blast-radius tiering.

### Claim 3: Deterministic, vetted transformations can bypass per-diff AI review; LLM-generated ones cannot
- **Evidence**: Blanket AutoAccept for deterministic codemods vs per-diff ACE evaluation for AI-generated codemods.
- **Confidence**: emerging
- **Quote**: "Diffs from these codemods bypass per-diff AI review entirely because the transformation itself has been vetted at the codemod level rather than at the diff level."
- **Our assessment**: Verification effort moves to the generator when output is fully specified. Does not generalize to LLM-authored changes, which the paper explicitly keeps under per-diff scrutiny.

### Claim 4: Per-source track record gates automation, with caps, a denylist, and a delay window
- **Evidence**: 60-day lookback requiring zero PIs, low revert and rejection rates, minimum landed diffs; daily caps of 10 to 2000 diffs per runbook; denylist (including runbooks whose names contain "test"); approved bot diffs land after a configurable delay during which a human can reject.
- **Confidence**: emerging
- **Quote**: "two RACER runbooks may have identical code transformations, but if one has a history of reverts, it will be blocked while the other proceeds."
- **Our assessment**: Concrete, copyable earned-autonomy mechanism (history-based, revocable).

### Claim 5: A machine-learned Diff Risk Score, expressed as a percentile, gates the funnel with different cutoffs per source
- **Evidence**: DRS predicts negative outcome, primarily production incident; defaults P50 allowlisted RACER runbooks, P20 non-allowlisted bots/AI, P5 human diffs; orgs configure thresholds. Model features/training not described.
- **Confidence**: emerging
- **Quote**: "P5 means only the safest 5% of diffs pass, while P50 means the safest 50% pass."
- **Our assessment**: Shows that human-authored diffs got the strictest threshold. Not reproducible outside Meta without an equivalent risk model.

### Claim 6: The LLM review agent is a binary safe-to-land classifier, deliberately conservative, with any risk signal disqualifying
- **Evidence**: Safe signals (refactor, dead-code removal, logging, tests, formatting, docs) vs risk signals (complexity score 4+, bugs, security issues); confidence at least 8/10 across all changes.
- **Confidence**: emerging
- **Quote**: "If any risk signal is detected, the diff is automatically disqualified from auto-acceptance."
- **Our assessment**: Clear design: the LLM is one gate among several, and failure routes to a human rather than a retry.

### Claim 7: Relaxing the DRS threshold from p25 to p50 raised approve rate to 60.31% without observed safety degradation
- **Evidence**: Observational before/after on a policy change; no pre-change approve rate given; reported approve rate (L7) 60.31% and Verification pass rate 26.31%; no statistical tests for this table. The p25 baseline is not reconciled with the P20 default stated elsewhere.
- **Confidence**: anecdotal
- **Quote**: "initial conservative thresholds can be relaxed incrementally as operational confidence grows"
- **Our assessment**: Supports start-strict-then-loosen, but "no degradation" is uncontrolled and concurrent changes are acknowledged by the authors.

### Claim 8: RADAR-reviewed diffs had one-third the revert rate and one-fiftieth the incident rate of non-RADAR diffs; time-to-close and review time fell
- **Evidence**: 535K+ reviewed, 331,720 landed, 25K+/day peak. Reverts p<1e16 (as printed) by Fisher's exact test; all PIs manually reviewed and none deemed detectable by a human reviewer. Efficiency: "over 330%" lower median time to close and 35% lower median review wall time vs human-reviewed (DiD).
- **Confidence**: anecdotal
- **Quote**: "While this is not a causal estimate, it is an important operational indicator that widening the approval envelope has not been associated with safety degradation at scale."
- **Our assessment**: Heavy selection effect: RADAR only takes pre-filtered low-risk diffs, so comparison to non-RADAR diffs is expected to favor RADAR. The "330%" figure is internally inconsistent and should not be cited. Vendor-reported.

### Claim 9: Authors keep control and review can be deferred before it is waived (two-step human-diff pipeline)
- **Evidence**: RADAR Verification (three groups: metadata/safety, content blocklists, review agent + DRS) allows ship with deferred post-land review; RADAR Approval with stricter criteria (unspecified) waives review.
- **Confidence**: emerging
- **Quote**: "The author always retains full control: they can ship with RADAR Approval, wait for a human reviewer, or return the diff to “Needs Review” status."
- **Our assessment**: A three-level outcome (human review / deferred review / none), analogous to Ship/Show/Ask.

### Claim 10: Results are limited to Meta's context and the authors flag confounding
- **Evidence**: Limitations section: single company, monorepo, no data release, non-random assignment, gradual rollout, parallel-trends assumption, no full DiD specification, proxies (reverts, time to close).
- **Confidence**: settled
- **Quote**: "The selection criteria for eligible diffs may not match other codebases or other domains, especially where changes are larger, testing is less reliable, or release practices are less incremental."
- **Our assessment**: Honest; the guide should treat this as an existence proof, not a benchmark.

## Concrete Artifacts

```
RADAR funnel (paper sections 2.7-2.9, paraphrased structure, not verbatim):
Human diffs: Verification (metadata/safety -> content blocklists -> Review Agent + DRS P5)
             -> ship with deferred review -> Approval (stricter, unspecified) -> no review
Bot diffs (ACE): static heuristics (not open source, no extra reviews needed, not SOX-scoped,
             onboarded source) -> DRS (P50 allowlisted runbooks / P20 others) -> Review Agent
             -> land after configurable delay; reject -> human review
Deterministic codemods: Blanket AutoAccept
```

```
Table 4/5 values reported in the paper (Meta telemetry):
RADAR reviewed 535K+; landed 331,720; peak 25K+ diffs/day
Approve rate after p25->p50: 60.31% (L7); Verification pass rate 26.31% (L7)
Reverts: 1/3 of non-RADAR rate; PIs: 1/50 of non-RADAR rate
```

## Cross-References

- **Corroborates**: `blog-sourcegraph-ship-show-ask-pr-routing.md` Claim 5 (hard overrides for sensitive categories; RADAR excludes SOX-scoped code and applies blocklists) and Claim 6 (staged rollout; RADAR "incremental rollouts" with pause controls); `blog-cursor-agent-autonomy-auto-review.md` Claim 1 (autonomy as "dial rather than a switch"; RADAR's percentile thresholds are a literal dial).
- **Contradicts**: None filed. Tension with a "review every AI change at full rigor" rule is a guide-level matter, not a source-note contradiction; scope (Meta-scale, pre-filtered low-risk diffs) conditions it.
- **Extends**: `blog-sourcegraph-ship-show-ask-pr-routing.md`, which mentioned a Meta RADAR preprint but did not mine it; this note supplies the primary source. Adds ML risk scoring and per-source track record as routing inputs beyond author familiarity (its Claim 4).
- **Novel**: Large-scale production numbers for auto-landing without human review; provenance-based eligibility tree; threshold-relaxation case study; history-gated per-runbook autonomy.

## Guide Impact

- **Principles / verification chapters**: Where the guide says to review every AI change at full rigor, add that industrial practice (Meta) tiers review by risk and provenance, with a documented funnel, citing this note as vendor-reported evidence. Recommend wording: tier by blast radius, keep a human path for every rejection, start with strict thresholds and loosen with data. Do not cite the 1/3 revert or 1/50 PI figures as effect sizes (selection bias, non-causal); do not cite the "330%" figure.
- **Verification chapter**: Add per-source earned-autonomy (history window, caps, denylist, delayed landing with veto) as a concrete pattern.
- Chapter numbers were not verified against the guide here.

## Extraction Notes

- Read the full arXiv HTML v2 text (abstract, intro, sections 2-6). The arXiv abstract page is only a summary; the PDF was not machine-readable in my tooling.
- No v1/v2 changelog is given; I could not identify what changed in v2.
- Prospector asked about "low-to-medium": the paper's wording is "low to medium complexity diffs" while routing is by DRS cutoffs; there is no medium-risk tier.
- The paper's reverts p-value prints as "<1e^{16}", likely a typo; the PI p-value as "<1e^{6}".
- Quotes were copied from the HTML text; the curly quotes in Claim 9 are rendered as plain escape text above and appear as typographic quotes in the source.
