---
source_url: https://openai.com/business/customer-stories/shield
source_type: blog-post
title: "Shield helps technicians hand off legacy portal work with OpenAI"
author: OpenAI (customer story; quote from Mayank Jain, Head of Technology, Shield)
date_published: 2026-11-13
date_extracted: 2026-12-13
last_checked: 2026-12-13
status: current
confidence_overall: anecdotal
issue: "#5587"
---

# Shield helps technicians hand off legacy portal work with OpenAI

> Vendor-authored customer story describing computer use as a last-resort path for API-less legacy portals, with technician-configured per-action approval; all metrics are vendor-reported.

## Source Context

- **Type**: blog-post (OpenAI customer story, vendor-authored)
- **Author credibility**: OpenAI marketing content co-featuring Shield (builder of Forge, an AI platform for IT service providers). One customer executive quote; no engineering detail, no independent measurement.
- **Scope**: Covers why Shield's agents stalled at portals without APIs, the switch to GPT-6 Astra for browser tasks, the approval model, and headline numbers. Does not cover harness design, failure modes, security controls, or evaluation method.

## Extracted Claims

### Claim 1: Agents stalled at legacy portals lacking APIs, forcing a human technician to take over
- **Evidence**: Company description in the story; no data.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Shield's agents hit portals with no API and customers waited for a technician. This is a plausible, common real-world gap; it motivates computer use as a fallback to the API/tool path rather than a primary one.

### Claim 2: Earlier computer-use models were too slow and unreliable to use in production for this work
- **Evidence**: Story statement only; no failure rates given for the earlier models.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Paraphrased from the story: prior screen-reading/clicking models were too slow and unreliable. Consistent with the Ironclad post's admission that agents still fail on professional workflows, but unquantified here.

### Claim 3: Technicians configure which actions the agent may take alone and which need review
- **Evidence**: Architectural description; no config example or schema.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: The one reusable pattern: per-action autonomy tiers set by the human operator (auto vs. review), not a blanket approve-everything or approve-nothing gate. Implementation details are absent.

### Claim 4: Humans should be pulled in for judgment, not because the agent is blocked on access
- **Evidence**: Executive opinion.
- **Confidence**: anecdotal
- **Quote**: "The only time you should have to bring in a human technician is if you need their judgment, not because you're blocked on access."
- **Our assessment**: A crisp statement of the design principle behind computer-use fallback. Quote was taken from the page via a fetch tool that returns summaries, so verify wording if used in the guide.

### Claim 5: Browser workflows run thousands of times monthly; phone, on-site and remote-desktop work still involve people; remote desktop is next
- **Evidence**: Vendor-reported volume; no denominators.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Useful as a scope boundary (browser-only today), not as evidence of reliability. "Thousands" with no success rate says little.

### Claim 6: GPT-6 Astra was ~35–40% faster than Shield's previous computer-use models, with fewer failures/timeouts and higher CSAT on AI-assisted tickets
- **Evidence**: Vendor-reported averages; no method, sample size, or baseline definition.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Do not carry into the guide as fact. CSAT is confounded (ticket mix, AI-assisted selection) and the comparison is against Shield's own earlier models.

## Concrete Artifacts

```
No code, config, or transcripts in the source.
Reported figures (OpenAI/Shield, 2026-11-13; vendor-reported, unverified):
- ~35–40% faster on average vs Shield's previous computer-use models
- Browser workflows "thousands" of runs per month
- Still human: phone calls, on-site work, remote-desktop tasks (remote desktop being tested)
```

## Cross-References

- **Corroborates**: `blog-openai-ironclad-computer-use-contracting` — same vendor, same GPT-6 Astra model, computer use for enterprise software without an API path; both are first-party and unverified. Its Claim 6 (agent losing track of rules limits what can be delegated) is consistent with Shield's human-judgment boundary.
- **Contradicts**: None found.
- **Extends**: `blog-anthropic-computer-use-best-practices` gives implementation guidance (screenshot scaling, injection defense, behavioral practices in Claims 1, 7, 8); this adds only a deployment-level approval-tier pattern, with no technical overlap.
- **Novel**: Technician-configured per-action approval tiers for a computer-use agent in an IT-services context; explicit "fallback when no API" positioning.

## Guide Impact

- **harness.md**: At most a one-line example that computer use is positioned as a fallback for systems without APIs, citing this and the Ironclad note; do not cite the speed/CSAT numbers.
- **guardrails.md**: Optional illustration of operator-configured per-action review vs. autonomous tiers; the source gives no mechanism, so present as a pattern description only.

## Extraction Notes

- Direct page was read through a fetch tool that returns a condensed summary rather than raw text; only one quote (Claim 4) could be captured, and its verbatim accuracy is unconfirmed against raw HTML. Other claims therefore use the no-quote form.
- Source is short; no sub-pages followed. Confidence `anecdotal` because all evidence is vendor-reported.
- Model name (GPT-6 Astra) is as given in the source.
