---
source_url: https://latent.space/p/apify/
source_type: blog-post
title: "The State of Agentic Commerce — Jan Čurn, CEO of Apify"
author: Latent Space (host interview of Jan Čurn, Apify)
date_published: 2026-12-08
date_extracted: 2026-12-21
last_checked: 2026-12-21
status: current
confidence_overall: anecdotal
issue: "#5806"
---

# The State of Agentic Commerce — Jan Čurn, CEO of Apify

> A tool-marketplace CEO reports that agent-initiated payments (x402, Stripe/Tempo MPP) are still near-zero in volume, that real agent spend flows through human-provisioned API keys with monthly aggregated billing, and that open-ended per-result tool pricing is what makes agent payment standards hard to adopt.

## Source Context

- **Type**: blog-post (podcast episode, ~24 min, recorded at AI Engineer CODE; show notes plus VTT transcript). The page text itself is only show notes and chapters; this note is extracted from the full transcript linked from the page (`rss.beehiiv.com/podcasts/transcriptions/...vtt`).
- **Author credibility**: Jan Čurn is co-founder and CEO of Apify, a ~10-year-old marketplace of ~100,000 web-data/automation tools ("Actors"). First-hand operator of a metered, variable-cost tool billing system. He is also a vendor with a strategic interest in agentic payments and in being "the" tool router, so forward-looking claims are vendor claims. Interviewer is the Latent Space host.
- **Scope**: Marketplace economics, current reality of agentic payments, billing-system war stories, router/marketplace moat, security incident remarks, agent-experience (AX) design. Does NOT give concrete budget-bounding mechanisms for unknown-cost jobs; the show-notes chapter on that topic is only a brief spoken discussion. Transcript transcribes x402 as "X for O2".

## Extracted Claims

### Claim 1: Agentic payment rails currently carry negligible volume; agents use fixed, human-provisioned API keys
- **Evidence**: Operator's own market observation; quoted figures (x402 ~$1.5M/month globally, MPP ~$1,500) are asserted from memory ("I think"), no citation.
- **Confidence**: anecdotal
- **Quote**: "the global monthly volume is like $1.5 million"
- **Our assessment**: Useful sober datapoint against agentic-commerce hype, but the figures are approximate and unsourced. Treat as directional.

### Claim 2: Stripe/Tempo's Machine Payments Protocol (MPP) is at prototype stage
- **Evidence**: Speaker's recollection of MPP volume; Apify announced MPP support days earlier, partnering with Stripe.
- **Confidence**: anecdotal
- **Quote**: "I think they have like $1,500 only, you know."
- **Our assessment**: The speaker has an incentive to be early on MPP yet still calls it nonexistent in volume, which makes the admission more credible. Number unverified.

### Claim 3: Real-world agent spend today is "agents with fixed API keys", not agents spending from wallets
- **Evidence**: Direct observation of Apify customers' behaviour.
- **Confidence**: anecdotal
- **Quote**: "people are using like, you know, agents to, to get things done on their behalf, but still like with fixed API keys."
- **Our assessment**: Consistent with the guide's current guardrail model (human issues scoped credential; agent consumes). Supports keeping spend control at the credential/plan level.

### Claim 4: Customers pay via a monthly subscription with aggregated billing, then embed the API key and never return to the UI
- **Evidence**: Description of Apify's actual billing flow (e.g., a $20/month plan with usage aggregated monthly); "what we hear quite often".
- **Confidence**: anecdotal
- **Quote**: "only come to our UI once to get the API key, copy-paste it into their code, and, and they never see us again"
- **Our assessment**: Concrete operational pattern: a one-time human payment/consent step, then unattended metered consumption. Spend bound = plan/prepaid credit, not per-call approval.

### Claim 5: Giving agents wallets/economic autonomy is, in the speaker's view, a necessary step for longer, more complex jobs
- **Evidence**: Argument by reasoning; no data. Host pushes back that "enough API keys" might suffice, and notes it benefits Apify to be the one key that unlocks many services.
- **Confidence**: anecdotal
- **Quote**: "if, if we want agents to, to, to complete ever longer jobs and more complicated ones, uh, at some point we'll have to give them money"
- **Our assessment**: A vendor-side prediction. The host's counterpoint (one aggregating API key covers it) is arguably what Apify itself practices, so the wallet case is unproven. Do not cite as established.

### Claim 6: Open-ended, variable-cost tool pricing is what makes agent payment standards hard; fixed-fee-per-call APIs are easy
- **Evidence**: First-hand: Apify bills for events or compute with unknown total cost, and mapping that to x402/MPP was "non-trivial", with work "still not" complete.
- **Confidence**: emerging
- **Quote**: "our tools, like, uh, they're sort of like a variable billing, you know? Like, it's open-ended. You don't know in advance."
- **Our assessment**: Directly answers the triage question on unknown-cost jobs, but only as a problem statement. No budgeting solution (max-charge caps, pre-authorization holds) is described. The guide can cite it as evidence that per-result agent tools need an explicit spend ceiling designed in by the caller.

### Claim 7: Fixed per-call APIs are easy to make agent-payable
- **Evidence**: Contrast with Claim 6, from the same speaker.
- **Confidence**: anecdotal
- **Quote**: "if you're selling a simple API, which is like sort of like fixed, fixed, uh, uh, fixed fee per, per API call, it's relatively easy to add agentic payments."
- **Our assessment**: Plausible and consistent with how x402-style per-request pricing works. Useful as a design heuristic: prefer fixed-price tool calls for agent consumption.

### Claim 8: Apify built its own billing system rather than bend its business model to a vendor's billing product
- **Evidence**: History: Braintree, then Stripe payments, with Stripe Billing then immature; the CEO built the system himself and decided not to migrate because "it works".
- **Confidence**: anecdotal
- **Quote**: "we don't really want to change our billing model, like, uh, change our business model to match the billing system."
- **Our assessment**: Datapoint on usage-based billing infrastructure maturity circa pre-2025. Dated; metering vendors have since matured. Low relevance to the guide.

### Claim 9: An invoice-numbering scheme capped output at 1,000 invoices/day and was hit in production; fixed to 10,000/day
- **Evidence**: Specific incident, "earlier this year". The cap came from a fixed-width variable suffix (the speaker says "three numbers"). Raised to 10,000.
- **Confidence**: anecdotal
- **Quote**: "So we could only support, like, 1,000 invoices per day"
- **Our assessment**: A concrete example of a legacy-system assumption ("there's no way we're ever gonna reach this number") failing under growth in high-volume metered usage. Relevant as an anecdote for agent-driven volume breaking human-scale limits; the speaker does not attribute this specific hit to agents.

### Claim 10: Apify positions itself as "OpenRouter for tools", and says its moat is the marketplace network, which cannot be generated by AI
- **Evidence**: Reasoning by analogy to OpenRouter (and Stripe's acquisition of it, mentioned by the host); Apify claims ~5,000 creators, ~100,000 tools, ~100,000 customers, near $100M ARR growing 3x year over year ("I think we're like at 80").
- **Confidence**: anecdotal
- **Quote**: "we want to be the largest marketplace of tools for AI, which is, like, something you can't just replace or generate"
- **Our assessment**: Vendor business claims; metrics are self-reported and approximate. Relevant to guide only as context for tool-routing/aggregator architectures.

### Claim 11: As code generation gets cheap, distribution (not building) becomes the bottleneck for software
- **Evidence**: Operator opinion; Apify pitches distribution to creators (some use "software factories" to build Actors in a day).
- **Confidence**: anecdotal
- **Quote**: "now that so much software being created, like, uh, the distribution is actually becoming the real bottleneck"
- **Our assessment**: Common thesis, unsupported by data here. Note only as a corroboration of the "cheap code" theme.

### Claim 12: Agent-experience (AX) design for tools = everything reachable via MCP, plain text without fluff, agent skills, and broad connector integrations
- **Evidence**: Apify's two years of AX work; example integration with Lovable; MCP described as a "really good distribution channel".
- **Confidence**: anecdotal
- **Quote**: "can be accessed through, through MCP in ta- plain text, you know, without fluff."
- **Our assessment**: Brief and unelaborated; no measurements. Mildly corroborates plain-text, low-noise tool outputs for context efficiency.

### Claim 13: Security posture: systems are effectively impossible to fully protect now, and Apify was mid-incident while recording
- **Evidence**: The speaker says an incident began two days earlier, was ongoing, entry points had been closed and infrastructure parts were being reworked; customers were notified immediately. Details not disclosed.
- **Confidence**: anecdotal
- **Quote**: "systems in general are, are impossible to protect now."
- **Our assessment**: An unverified, undetailed incident; do not infer a cause. The opinion is strongly worded and unsupported. Notable only as an operator's account of AI-lowered attack cost, and of incident communication ("we try to be transparent, so we contacted the customers immediately").

### Claim 14: Major chat products have wallets but they go unused; the unlock is native checkbox-style support in Claude/ChatGPT
- **Evidence**: Closing exchange; the speaker is not clearly identified in the transcript (appears to be the host).
- **Confidence**: anecdotal
- **Quote**: "ChatGPT has a wallet. Uh, Groq has a wallet. Um, it's just not being used."
- **Our assessment**: Speculative and attribution is uncertain ("Groq" is likely a transcription of Grok). Weak; low weight.

## Concrete Artifacts

```
Apify scale metrics as stated in the interview (self-reported, approximate):
- ~100,000 tools ("Actors"), ~5,000 creator developers, ~100,000 customers
- ~$2M/month paid to creators ("four times as much as last year")
- "almost like 100 million ARR now. I think we're like at 80", ~3x YoY
Agentic payment volume as stated by Čurn (from memory):
- x402: ~$1.5M/month global
- Stripe/Tempo MPP: ~$1,500
Billing flow described: $20/month plan -> API key copied once -> usage aggregated monthly.
Invoice incident: daily invoice numbers with a 3-digit variable suffix -> 1,000/day cap -> raised to 10,000/day.
(Source: latent.space/p/apify transcript.)
```

Note: the show-notes chapter list refers to "$2 million to developers in October"; the transcript says "$2 million per month".

## Cross-References

- **Corroborates**: `blog-thoughtworks-kamelman-agentic-payments-executable-authority.md` Claim 13 (start with narrow, observable machine purchases such as metered APIs within a fixed budget; "volume is not value"). Čurn's report of near-zero rail volume and API-key-based spend aligns with that cautious framing. Also loosely `blog-latentspace-sanchez-agentic-sites.md` Claim 11 (agentic commerce is not a single interaction pattern).
- **Contradicts**: None filed. Kamelman's Claim 9 (cumulative attacks defeat per-transaction limits) is not opposed here; Čurn does not discuss per-transaction limits. No contradiction issue needed.
- **Extends**: `blog-thoughtworks-kamelman-agentic-payments-executable-authority.md` Claim 8 and Claim 13 with an operator's view of the variable-cost metering problem (Claim 6 above) that the Thoughtworks piece, which is conceptual, does not address.
- **Novel**: First note covering Apify, x402 or MPP; first operator report on unknown-cost tool billing and a billing-system capacity bug; current-volume figures for agent payment rails.

## Guide Impact

- **Chapter economics (`guide/economics.md`)**: Optional low-confidence addition: per-result tools with open-ended cost ("You don't know in advance") need a caller-side spend ceiling; the observed practice is prepaid plan/credit plus a scoped API key rather than per-call payment. Single anecdotal source; do not make a recommendation from this alone.
- **Chapter guardrails (`guide/guardrails.md`)**: Could cite Claims 3-4 as evidence that current practice is human-issued, budget-bounded credentials, supporting the existing guidance on keeping side-effecting spend behind scoped credentials. Do not add guidance on agent wallets; Claim 5 is an unproven vendor prediction.
- **Chapter context (`guide/context.md`)**: Claim 12 ("plain text without fluff") is too thin to change anything.
- No change to `guide/no-longer-recommended.md`.

## Extraction Notes

- The page body is show notes only; the full transcript was fetched from the VTT link and read end to end. Quotes are copied from that transcript including its disfluencies ("uh", repeated words); the transcript is auto-generated and may mis-transcribe (e.g., "X for O2", "Groq").
- Figures are the speaker's recollection and unverified. Roughly a third of the episode (OpenRouter comparison, security incident, conference talk) is peripheral to the guide.
- Pricing/budget details the Prospector asked about were only partially answered: the problem is described, but no budgeting mechanism is given.
- No contradictions found with existing notes.
