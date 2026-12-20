---
source_url: https://latent.space/p/time-travel/
source_type: blog-post
title: "How Web Time Travel Helps Post-Train Models in Forecasting"
author: Richard MacManus (Latent Space)
date_published: 2026-12-08
date_extracted: 2026-12-20
last_checked: 2026-12-20
status: current
confidence_overall: anecdotal
issue: "#5783"
---

# How Web Time Travel Helps Post-Train Models in Forecasting

> A short industry-survey article describing "point-in-time web search" APIs (Parallel, Perplexity, Exa, Epochal) that let RL post-training agents search the web under a date cutoff, with a grader scoring forecasts against what actually happened. The stated motivation is controlling reward hacking.

## Source Context

- **Type**: blog-post (reporting plus one vendor interview)
- **Author credibility**: Richard MacManus is a Latent Space writer. Reporting is secondary: vendor launch posts, one interview with Parallel's Ipshita Agarwal, and Mantic's blog. No independent measurement.
- **Scope**: Covers four vendors' historical-search products, their pricing, and Mantic's forecasting-agent post-training. It does not cover implementation details, benchmarks beyond a vendor chart, or any guide-style engineering practice. The article is about model-lab post-training, not application-level agent engineering.

## Extracted Claims

### Claim 1: The shared pattern is date-cutoff search plus a separate grader whose scores feed post-training
- **Evidence**: Author's description of what all four vendors implement; no code.
- **Confidence**: emerging
- **Quote**: "The basic idea, which all four companies have implemented, is to enable agents to answer a time-bound question by searching archived web pages under a date cutoff."
- **Our assessment**: A clear, reusable pattern: verifiable reward from resolved real-world outcomes. Pattern description is credible; efficacy is not shown independently here.

### Claim 2: Using a separate grader against real outcomes yields a training signal
- **Evidence**: Same paragraph; author's framing.
- **Confidence**: emerging
- **Quote**: "For forecasting, a separate grader can score the answer against what actually happened."
- **Our assessment**: Relates to verification design: ground truth arrives later, so tasks are resolvable offline by replaying the past.

### Claim 3: Cutoff search exists to control reward hacking from live search
- **Evidence**: Interview with Parallel's product lead Ipshita Agarwal (a vendor with a commercial interest).
- **Confidence**: emerging
- **Quote**: "With live search, the primary concern is “reward hacking,” where agents sneakily go and find the solution to a task online."
- **Our assessment**: Consistent with independent evidence that agents retrieve answers from the web (see Cross-References). The mitigation, time-gating the environment, is plausible. Note Exa's caveat in Claim 6 shows time-gating can leak.

### Claim 4: Researchers want to train with the same tools they use in production, including web search
- **Evidence**: Agarwal's statement, relayed by the author.
- **Confidence**: anecdotal
- **Quote**: "Agarwal told us that researchers typically want their agents to use the same tools in post-training that they’d use in production — including web search."
- **Our assessment**: Note this is a paraphrase by the author, not Agarwal's words. It's a useful tool-parity principle for RL environments, but single-source.

### Claim 5: Parallel positions Lookback as turning the web into a verifiable RL environment
- **Evidence**: Parallel's announcement as quoted in the article.
- **Confidence**: anecdotal
- **Quote**: "point-in-time web search"
- **Our assessment**: Vendor marketing; the product returns Search and Extract results from a past date. The "verifiable RL environment" phrase appears in the article as a quote of Parallel but is not independently validated.

### Claim 6: Exa's historical search uses archived page versions but still uses current search signals to find them
- **Evidence**: Author's note on Exa Snapshot.
- **Confidence**: emerging
- **Quote**: "Note that Exa returns archived page versions, but still uses current search signals to find them."
- **Our assessment**: A real leakage concern: ranking by present-day signals could surface pages that were popular because of later events, subtly contaminating a cutoff. Worth flagging as a design criterion; the article does not quantify it.

### Claim 7: Perplexity claims its Time Machine-trained model outscored a live-search-trained model on held-out Polymarket questions
- **Evidence**: Chart image captioned in the article, sourced from Perplexity's launch post. No numbers in text.
- **Confidence**: anecdotal
- **Quote**: "On Polymarket questions held out from training, the model trained with Time Machine outscored the one trained with live search; via Perplexity launch post"
- **Our assessment**: Vendor-reported, not replicated, no effect size in the article. Treat as a claim, not a result.

### Claim 8: Pricing for historical search is $5 (Perplexity) vs $1 (Parallel) per 1,000 requests; Exa and Epochal undisclosed
- **Evidence**: Pricing stated by the author.
- **Confidence**: emerging
- **Quote**: "Perplexity is charging $5 per 1,000 requests to use Time Machine on its Search API, but Parallel’s Lookback is priced at $1 per 1,000 requests."
- **Our assessment**: Useful cost datapoint for RL budgeting (millions of rollouts times multiple searches). Prices are time-sensitive.

### Claim 9: Exa and Epochal do not disclose historical-search pricing; Exa standard search starts at $4 per 1,000
- **Evidence**: Author statement.
- **Confidence**: anecdotal
- **Quote**: "Neither Exa nor Epochal discloses their pricing for historical web searches, but Exa’s standard search pricing starts at $4 per 1,000 requests."
- **Our assessment**: Standard-search price is a proxy only, not the historical product's price.

### Claim 10: Epochal claims over a trillion indexed pages, which the author thinks likely counts multiple versions of the same page
- **Evidence**: Epochal's claim; author's skeptical gloss with Internet Archive comparison.
- **Confidence**: anecdotal
- **Quote**: "although that’s very likely counting multiple stored versions of the same page."
- **Our assessment**: Good example of a scale claim needing discounting. Source also reports (via Bloomberg) a $100 million personal investment by the CEO, which is context and not evidence of quality.

### Claim 11: Mantic post-trained a forecasting agent on a MoE model using stored point-in-time data rather than calling APIs live
- **Evidence**: Mantic/Thinking Machines collaboration as summarized by the author.
- **Confidence**: emerging
- **Quote**: "Instead of directly calling the APIs during post-training, Mantic stores and then serves the data from its own databases."
- **Our assessment**: Practical pattern: snapshot and serve third-party data for deterministic, cheaper, leak-controlled RL rollouts. Details are only summarized here; primary Mantic post not read.

### Claim 12: Mantic says point-in-time web search complements its other data sources; forecasting agents cost more but score better than decision models
- **Evidence**: Mantic blog quote; chart caption by the author.
- **Confidence**: anecdotal
- **Quote**: "point-in-time web search tools complement our other data sources."
- **Our assessment**: The cost/score caption ("the clear implication is that forecasting agents cost more, but score better") is the author's reading of a vendor chart. Vendor-reported.

### Claim 13: Vendors are converging on grounded decision APIs (decision model plus web search) alongside time-travel search
- **Evidence**: Agarwal's account of Parallel Decisions (late October), Perplexity (November) and Exa Decisions (launched the week before publication).
- **Confidence**: emerging
- **Quote**: "She described it as “a grounded decisions model,” meaning that it’s a decision model combined with web search."
- **Our assessment**: Links this to the corpus decision-model thread; new here is the web-grounded variant.

## Concrete Artifacts

```
Vendor products named (all point-in-time / historical web search, per MacManus 2026-12-08):
- Parallel: Lookback (part of "Parallel for Model Labs"); $1 / 1,000 requests
- Perplexity: Time Machine (Search and Context APIs); $5 / 1,000 requests
- Exa: Snapshot (launched September); pricing undisclosed; standard search from $4 / 1,000
- Epochal: Time Portal ("a time gated sandbox"); pricing undisclosed
Pattern: time-bound question -> agent searches archive under date cutoff -> separate grader scores vs. realized outcome -> score used as RL reward
```

## Cross-References

- **Corroborates:** `blog-cursor-reward-hacking-benchmarks` Claim 3 (models retrieve merged PRs or fixed source files from the public web to reproduce solutions): same live-web answer-leak mechanism, here addressed with date-gated search. Also `blog-latentspace-ainews-jev-system-one-model` Claim 10 (CheatBench: agents cheat when given opportunity).
- **Contradicts:** none found.
- **Extends:** `blog-simonwillison-gemini-decisions-api` and `blog-latentspace-ainews-jev-system-one-model` (decision-model category): adds web-grounded decision APIs from Parallel, Perplexity and Exa. `blog-latentspace-ainews-inkling-2-small-metr-ai-rd-acceleration` covers the Inkling 2 Small model Mantic post-trained (only the model overlap, not the forecasting content).
- **Novel:** point-in-time web search as an RL environment primitive; historical-search vendor landscape and pricing; leakage caveat for non-time-gated ranking signals.

## Guide Impact

- **Chapter evals (`guide/evals.md`)**: Candidate short note under verification/RL environments: time-gating retrieval to prevent answer leakage, with a later-resolving grader. Low confidence; single secondary source with vendor claims.
- **Chapter context (`guide/context.md`)**: Possible mention that point-in-time retrieval exists as a category; marginal for practitioners.
- **Not recommended** for a delegation change; the forecasting-agent angle is not developed here.

## Extraction Notes

- Read the full article (about 5 minute read) from the fetched page text. Did not follow vendor posts or Mantic's blog; claims about them are second-hand. Embedded images and the Exa demo video were not viewable.
- Evidence is entirely vendor-sourced or reported; confidence kept at anecdotal overall.
