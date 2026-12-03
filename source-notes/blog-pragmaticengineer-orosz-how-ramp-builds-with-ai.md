---
source_url: https://newsletter.pragmaticengineer.com/p/how-ramp-builds-with-ai
source_type: blog-post
title: "How Ramp builds with AI"
author: Gergely Orosz (The Pragmatic Engineer Podcast; guests Rahul Sengottuvelu and Veeral Patel)
date_published: 2026-12-02
date_extracted: 2026-12-03
last_checked: 2026-12-03
status: current
confidence_overall: anecdotal
issue: "#5066"
---

# How Ramp builds with AI

> Podcast companion page with 12 takeaways from Ramp's CTO and Head of Applied AI; adds Ramp's reasons for abandoning fine-tuning, flex-tier and long-tail cost control, the review-thoroughness-vs-tokens trade-off, and org-model claims not in the Dec 1 deepdive. All figures are self-reported.

## Source Context

- **Type**: blog-post (podcast companion page; ~1h34m episode)
- **Author credibility**: Gergely Orosz interviewed Rahul Sengottuvelu (CTO, Ramp) and Veeral Patel (founding engineer, Head of Applied AI). First-hand statements from insiders, relayed by a well-regarded reporter; none independently verified. Ramp sells Inspect, Router and Glass, a commercial interest.
- **Scope**: Only the page's takeaways, description, timestamps and links were read. The audio and transcript were not available (page links to YouTube/Apple/Spotify), so nothing beyond the 12 takeaways is inferred. Takeaways are written in Orosz's voice, not direct guest quotes, except where quotation marks appear.

## Extracted Claims

### Claim 1: Ramp stopped fine-tuning because it is effectively a bet against model-scaling improvements
- **Evidence**: Three stated reasons: repeat work with each new model version, loss of provenance across hundreds of features' fine-tunes, and out-of-distribution behaviour when tuning against a specific error class. Still done rarely for high-volume cases with a durable edge. Testimony only.
- **Confidence**: anecdotal
- **Quote**: "Ramp used to fine-tune models, but has stopped this."
- **Our assessment**: Specific and well-reasoned, and the reasons are checkable by any team. It is a single company's decision and depends on frontier models improving fast; the claim's own heading frames it as a bet. Useful counterweight to "fine-tune for your domain" advice.

### Claim 2: Fine-tuning against a specific error can push the model out of distribution so it misreads the "fix"
- **Evidence**: Described mechanism only; no example or measurement.
- **Confidence**: anecdotal
- **Quote**: "it may go out of distribution, and can start acting on the “fix” prompt in unexpected ways."
- **Our assessment**: Plausible but unquantified; treat as a hypothesis.

### Claim 3: Off-peak "flex" tiers from OpenAI and Anthropic are roughly half price, and Ramp routes to them automatically
- **Evidence**: Per Veeral Patel as relayed by Orosz: the tier has no guaranteed time-to-first-token and matches standard performance about half the time outside peak load. Not checked against vendor pricing pages.
- **Confidence**: anecdotal
- **Quote**: "AI tokens are practically half price at night and on weekends, due to the flex tiers of OpenAI and Anthropic."
- **Our assessment**: Actionable for latency-tolerant workloads (automations, batch review). The "half price" figure and the "half the time" performance parity are unverified vendor-behaviour claims; pricing should be checked before the guide states it.

### Claim 4: AI spend has a long tail, so a few targeted interventions beat many small tweaks
- **Evidence**: Rahul Sengottuvelu's statement plus an example: one OpenAI model (Luna) is ~50x cheaper at task level than another (Astra), so hundreds of cheap-model users cost less than a handful of expensive-model users. Vendor-model comparison, not an independent measurement.
- **Confidence**: anecdotal
- **Quote**: "A small percentage of people or features or models contribute to the vast majority of the spend. And so, a small set of interventions will cut down your costs a lot!"
- **Our assessment**: Intuitive and consistent with Pareto-shaped usage; the practical lesson is to instrument spend per user/feature/model first (Ramp's Router, see Claim 2 of the deepdive note) then cut at the head.

### Claim 5: Review thoroughness is explicitly traded against token spend
- **Evidence**: Illustrative extreme: agents debating each other on one PR can cost tens of thousands of dollars. Presented as an illustration, not a practice.
- **Confidence**: anecdotal
- **Quote**: "It’s possible to spend tens of thousands of dollars on doing a thorough code review of a single PR, by having agents debate each other."
- **Our assessment**: Frames review depth as a tunable budget rather than a fixed gate. The page's description also says a reviewer agent "can debate a change with the agent that wrote it".

### Claim 6: Review Buddy and Stamp Buddy are the same Inspect agent with different setups, in independent sessions
- **Evidence**: Description only.
- **Confidence**: anecdotal
- **Quote**: "Both are Inspect sessions, just with different setups and running in independent sessions."
- **Our assessment**: Simplifies the deepdive's picture of two bespoke systems: one general harness, specialised by configuration. Independence of sessions matters for avoiding author/reviewer context contamination.

### Claim 7: Ramp is experimenting with sending guaranteed-low-risk PRs to production with no human involvement; not live
- **Evidence**: Stated as an experiment; "So far, these are not live".
- **Confidence**: anecdotal
- **Quote**: "So far, these are not live, but the idea is that as Ramp becomes adept with Review Buddy and Stamp Buddy, they will allow certain code changes that are guaranteed low-risks to go to production without any human interaction."
- **Our assessment**: Record as aspiration only. It sits in some tension with the deepdive's "Accountability stays with engineers" (human clicks deploy), though not a contradiction while it is unreleased.

### Claim 8: New joiners no longer set up local dev environments; Inspect is the dev environment
- **Evidence**: Description; access via web, CLI or Slack.
- **Confidence**: anecdotal
- **Quote**: "The dev environment used by new joiners is Inspect, Ramp’s cloud-based dev environment."
- **Our assessment**: Concrete onboarding change that follows from the remote-sandbox design. Removes setup toil but couples new hires to the platform.

### Claim 9: New API abstractions improved productivity about as much as smarter models
- **Evidence**: Rahul's examples: chat completions, MCP, agent skills, and a low-latency, cheap "decision API" (Jev AI). Anecdotal.
- **Confidence**: anecdotal
- **Quote**: "Rahul gives examples where new abstractions and primitives provided as much of a boost to productivity as new, more capable models:"
- **Our assessment**: Supports investing in harness/primitives, not only model upgrades. No measurement.

### Claim 10: Ramp has never had an engineering manager role; leaders must code ("player/coach")
- **Evidence**: Veeral Patel's explanation, relayed. Orosz notes surprise.
- **Confidence**: anecdotal
- **Quote**: "Ramp has no engineering manager role, and never has."
- **Our assessment**: A company-culture claim, not AI-caused; relevant to Ch05 only as context for why leads still code. Not generalisable evidence.

### Claim 11: Performance reviews weight business and customer impact over PR count
- **Evidence**: Description; PR count "not ignored", just not primary.
- **Confidence**: anecdotal
- **Quote**: "Ramp focuses on business and customer impacts, not on the number of pull requests."
- **Our assessment**: Sensible guard against Goodhart effects when PR volume is inflated by agents; consistent with the flat-releases-vs-6x-commits report in the deepdive.

### Claim 12: The CTO merges 100–300 PRs per month, many from Inspect automations
- **Evidence**: Rahul's self-report; remainder are tasks he would previously have delegated.
- **Confidence**: anecdotal
- **Quote**: "Ramp’s CTO merges 100-300 PRs per month."
- **Our assessment**: Illustrates delegation-cost collapse for leaders; PR count is a weak productivity measure (cf. Claim 11 and the ROI note).

### Claim 13: Ramp mixes purchased tokens with self-hosted inference for small models
- **Evidence**: Buys from major labs and open-source providers; self-serves embedding models, re-rankers and small LLMs via SGLang or vLLM on managed GPU providers and cloud capacity.
- **Confidence**: anecdotal
- **Quote**: "Ramp buys tokens from all the big labs and several open-source providers."
- **Our assessment**: Reasonable hybrid; no cost data.

## Concrete Artifacts

```
Source: page, "Takeaways" #10 (fine-tuning retreat)
Repeat work: redo tuning for each new model version
Too many changes: hundreds of features, hard to tell what data went into the model
Models acting weirdly: tuning against an error class can go out of distribution
Kept for: high-volume use cases with a durable "edge"
```

```
Source: page, "Takeaways" #3 and #5 (cost levers, self-reported)
Flex tier (no guaranteed TTFT): ~half price off-peak; ~matches standard performance ~half the time; auto-switched
Long tail: few users/features/models dominate spend; OpenAI Luna ~50x cheaper per task than Astra
```

## Cross-References

- **Corroborates**: `blog-pragmaticengineer-orosz-inside-ramps-ai-transformation.md` (Claim 6, Review Buddy/Stamp Buddy pipeline; Claim 2, Router as cost chokepoint, which is what makes the long-tail analysis possible); `blog-pragmaticengineer-orosz-roi-of-ai-spend.md` (Claim 5, spending caps and cost-control mechanisms; Claim 10, PR volume without velocity, consistent with not weighting PR count in reviews); `blog-pragmaticengineer-orosz-openai-software-factory.md` (Claim 12, risk-classified auto-approval, parallels Stamp Buddy and the experimental auto-to-production idea).
- **Contradicts:** None filed. The auto-to-production experiment differs from the deepdive's "Accountability stays with engineers" (inside-ramps note, Claim 6), but it is explicitly unreleased, so no contradiction issue was opened.
- **Extends**: `blog-pragmaticengineer-orosz-ramp-inspect.md` (Claim 5, remote environments; this adds that Inspect is the onboarding dev environment). The deepdive note's paywalled Decisions #4–#7 are not filled in by this page.
- **Novel**: Fine-tuning retreat with three reasons; flex-tier routing for off-peak tokens; the review-depth-as-token-budget framing; Review/Stamp Buddy as one harness with different configurations; no-EM and impact-over-PR-count review norms.

## Guide Impact

- **Chapter 02 (harness)**: Add Ramp's fine-tuning retreat as a practitioner counterpoint to fine-tuning-for-domain advice (Claim 1), labelled single-company and self-reported. Mention flex tiers as a cost lever only after checking vendor pricing (Claim 3).
- **Chapter 03 (verification)**: Note that review depth is a cost knob and that one harness can serve both reviewer and approver roles (Claims 5, 6). Record auto-to-production as an unreleased aspiration (Claim 7).
- **Chapter 05 (team adoption)**: Cloud-environment onboarding (Claim 8) and impact-over-PR-count performance reviews (Claim 11) as Ramp practices; the no-manager model (Claim 10) as context only.

## Extraction Notes

- Fetched the page HTML and read the full intro, 12 takeaways, timestamps and link list. No transcript or audio was available, so nothing beyond the takeaways is inferred. Quotes were copied from the page text; Orosz's takeaways are paraphrase of the guests, except Claim 4's quoted Rahul line.
- Model names "Luna" and "Astra" are as stated on the page and were not verified.
- Cross-reference claim numbers were checked against headings in the cited notes.
- No linked pages were followed.
