---
source_url: https://openai.com/business/customer-stories/holidays-extras-codex
source_type: blog-post
title: "Holiday Extras is rethinking what it can build with Codex"
author: OpenAI (customer case study featuring Liam Thompson, Matthew Pack, David Lee of Holiday Extras)
date_published: 2026-11-12
date_extracted: 2026-12-12
last_checked: 2026-12-12
status: current
confidence_overall: anecdotal
issue: "#5559"
---

# Holiday Extras is rethinking what it can build with Codex

> An OpenAI-authored customer story in which a non-engineer VP of AI Innovation rebuilds a travel company's main app with Codex in about two weeks while engineers own architecture, APIs, security and workflows; all metrics are vendor-reported and unverified.

## Source Context

- **Type**: blog-post (OpenAI customer story; metadata: Mid-market, Europe & UK, Travel, products ChatGPT and Codex).
- **Author credibility**: Published by OpenAI as promotional content with a commercial incentive. Named speakers are Holiday Extras' CEO (Matthew Pack), VP of AI Innovation (Liam Thompson) and Director of Innovation and Growth (David Lee). No code, config or methodology is shown.
- **Scope**: Covers the app rebuild, role split between domain experts and engineers, release cadence, and an airport-transfer chat automation. Does not cover tooling details, review/testing process, cost, or how metrics were measured.

## Extracted Claims

### Claim 1: A non-engineer domain leader built working software with Codex while engineers kept ownership of the deep technical layer
- **Evidence**: Role description of Liam Thompson (VP of AI Innovation) and the engineering team; no artifacts.
- **Confidence**: anecdotal
- **Quote**: "focused on architecture, APIs, security and development workflows"
- **Our assessment**: Plausible and consistent with the loveholidays story, but the split is asserted, not demonstrated. No detail on review gates or what Thompson shipped unreviewed.

### Claim 2: "Small, documented packages" served as reusable foundations for the rebuild
- **Evidence**: Single sentence in the story; no examples of what a package contains.
- **Confidence**: anecdotal
- **Quote**: "Small, documented packages created reusable foundations"
- **Our assessment**: The most interesting detail for the guide (small documented modules as the interface between domain experts and agents), but too thin to treat as a pattern. Unclear whether "packages" are code libraries, templates or both.

### Claim 3: The main app rebuild took about two weeks versus six months previously
- **Evidence**: Headline stat, vendor-reported.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Page headline reports a working rebuild in 2 weeks vs 6 months. No scope comparison (feature parity, quality bar), so not comparable.

### Claim 4: Release cadence moved from annual to weekly, and the Countdown feature from one addition per ~6 months to several per week
- **Evidence**: Self-reported cadence figures.
- **Confidence**: anecdotal
- **Quote**: "from an annual major release to weekly releases in the first month after the rebuild"
- **Our assessment**: Release cadence is a throughput measure only; says nothing about defect escape or maintainability. Note the cadence change may owe as much to the rebuild's new architecture as to Codex.

### Claim 5: Open-to-book conversion rose 32.5% and error rate fell from 19% to 9% after the rebuild
- **Evidence**: Vendor-reported business metrics, no methodology, no A/B description.
- **Confidence**: anecdotal
- **Quote**: "open-to-book conversion on the main app increased 32.5% following the rebuild"
- **Our assessment**: Confounded: a rebuild itself (new UX, fixed bugs) would plausibly improve both metrics regardless of tooling. Do not cite as evidence of Codex productivity.

### Claim 6: Staff with operational expertise can build tools directly, including an automation turning airport-transfer chats into tickets
- **Evidence**: Example described by David Lee; no technical details.
- **Confidence**: anecdotal
- **Quote**: "an automated system that turns airport-transfer customer chats into actionable tickets"
- **Our assessment**: A typical internal-tool use case. Corroborates the "everyone is a builder" theme; no governance details.

### Claim 7: Adoption began with company-wide ChatGPT Enterprise access before Codex, and the CEO builds with Codex personally
- **Evidence**: Narrative in the story (rollout sequence; CEO Matthew Pack's own usage).
- **Confidence**: anecdotal
- **Quote**: "This isn't about one or two people anymore. It's about taking the entire team on the journey."
- **Our assessment**: Leadership-modeling and broad-access-first rollout are common adoption advice; evidence here is only executive testimony.

### Claim 8: The question shifts from "can I build it" to "how would I build it"
- **Evidence**: Executive quote.
- **Confidence**: anecdotal
- **Quote**: "It's not a question of can I build it anymore. It's how I would build it."
- **Our assessment**: Rhetorical; echoes loveholidays' "what used to be too hard is now ordinary".

## Concrete Artifacts

```
Headline stats (OpenAI customer story, vendor-reported):
- Open-to-book conversion on the main app: +32.5% after rebuild
- App error rate: 19% -> 9%
- Rebuild: ~2 weeks vs 6 months
- Release cadence: annual major release -> weekly
- Countdown feature: ~1 addition / 6 months -> multiple / week
```

## Cross-References

- **Corroborates**: `blog-openai-loveholidays-codex-case-study` (same travel-sector template; non-engineers building with engineer-owned guardrails; see its Claim 2 on "everybody is a builder" and Claim 5 on engineers encoding practices into Codex-guided workflows).
- **Contradicts**: None found.
- **Extends**: `blog-openai-loveholidays-codex-case-study` Claim 5 — here the encoded foundation is "small, documented packages" rather than workflows.
- **Novel**: The "package" framing and a mid-market (not enterprise) example; otherwise little new. Metrics are weaker than loveholidays' (no success rates or cost figures).

## Guide Impact

- **Chapter 04 (teams.md)**: At most, add this as a further anecdotal data point alongside loveholidays for domain-expert builders with engineer-owned architecture/security. Do not add a new pattern.
- **Chapter 02**: No change; metrics are confounded by a full rebuild.

## Extraction Notes

- WebFetch returned a summarized version of the page, not raw text; quotes were obtained via targeted excerpt requests and the three speaker quotes (Claims 7-8) were returned as "selected quotes". The Assayer should spot-check them against the live page.
- The "packages" workflow described in triage is only one sentence in the source; no further detail exists. No linked sub-pages were followed.
- Low priority per triage; kept short deliberately.
