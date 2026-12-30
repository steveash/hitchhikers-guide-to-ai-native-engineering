---
source_url: https://openai.com/index/the-demand-for-frontier-intelligence
source_type: blog-post
title: "The demand for frontier intelligence"
author: Elliott Mokski, Suproteem Sarkar (OpenAI Economic Research)
date_published: 2026-12-02
date_extracted: 2026-12-30
last_checked: 2026-12-30
status: current
confidence_overall: emerging
issue: "#5942"
---

# The demand for frontier intelligence

> Vendor telemetry from ChatGPT Business/Enterprise shows frontier reasoning-model requests per user growing 2.5x faster than overall requests, concentrated in technical departments, with only a weak (0.34) link between benchmark gains and usage growth.

## Source Context

- **Type**: blog-post (OpenAI Economic Research report summary)
- **Author credibility**: OpenAI's in-house economic research team, with direct access to usage logs. No independent validation; the vendor has an interest in showing demand for its premium models.
- **Scope**: Business users (ChatGPT Business and Enterprise) around three 2026 releases: GPT‑5.5 (April), GPT‑5.6 (July), GPT‑6 (early September). Covers request growth, department/industry variation, and a benchmark-vs-usage correlation. Does not cover cost, API usage, or outcomes/productivity. The web post is a short summary; the full report is linked but was not available in the page text.

## Extracted Claims

### Claim 1: Frontier-model requests per active business user grew 3.5x while overall requests per user grew only 1.4x
- **Evidence**: OpenAI usage telemetry, weekly, 20 April to 22 November 2026; chart in the post.
- **Confidence**: emerging
- **Quote**: "weekly frontier-model requests per active business user increased 3.5x, while overall requests per active user increased 1.4x."
- **Our assessment**: Directional evidence that users shift mix toward the larger reasoning tier rather than just sending more requests. The window spans three model launches, so growth is confounded with releases, default-model changes and product rollouts. "Frontier" is defined by OpenAI (see Claim 4).

### Claim 2: Technical departments use frontier models more than administrative or sales ones
- **Evidence**: Share of messages sent to frontier models, by industry and department, relative to the average business user (matched subset of firms and users).
- **Confidence**: emerging
- **Quote**: "Users in technical fields, including engineering and IT, used large reasoning models more often than users in other fields such as administration and sales."
- **Our assessment**: Plausible and consistent with coding being the heaviest agentic use case. Only Research's figure is given in the text (1.18x); the rest is in a chart. Matching to departments covers only a subset of users.

### Claim 3: Research departments send 1.18x the average share of messages to frontier models
- **Evidence**: Single worked example from the department chart.
- **Confidence**: anecdotal
- **Quote**: "the share of messages sent to frontier models by the average user in a Research department is 1.18 times the share of messages sent to frontier models by the average business user."
- **Our assessment**: A modest effect size (18% above average). It is a ratio of shares, so it says nothing about absolute volume or spend.

### Claim 4: Benchmark gains only weakly predict usage growth (r = 0.34 across 19 departments)
- **Evidence**: GDPval task categories grouped by department, GPT‑5.6 vs GPT‑5.5 improvement, compared with change in each department's frontier usage share.
- **Confidence**: emerging
- **Quote**: "Across the 19 studied departments, the correlation between capability growth and usage growth was 0.34."
- **Our assessment**: The authors' own framing is cautious: "benchmarks may be useful tools for forecasting usage, but also that benchmarks do not fully account for all of the factors that influence usage." n=19, no confidence interval given, and GDPval is itself OpenAI's benchmark. Useful as a warning against picking models by benchmark delta alone.

### Claim 5: "Frontier" means large reasoning models, defined by tier, not by recency
- **Evidence**: Footnote 1 definition.
- **Confidence**: settled (as a definition)
- **Quote**: "We consider both Sol-class and Astra-class models to be “large.”"
- **Our assessment**: Footnote 1 counts GPT-5.5-Thinking and GPT-6-Astra as frontier, and GPT-5.5-Instant and GPT-6-Luna as not. This is a tier-selection signal: the study measures how much work moves from small/fast to large/reasoning models within a single vendor's lineup.

### Claim 6: Benchmark task suites may not reflect open-ended knowledge work
- **Evidence**: Footnote 3 caveat on GDPval.
- **Confidence**: settled
- **Quote**: "Although knowledge work in practice is often more open-ended, changes in performance across GDPval task categories may be informative of changes in model performance across corresponding categories of knowledge work."
- **Our assessment**: An honest limitation from the vendor itself; it weakens Claim 4 further.

### Claim 7: Reasoning models are described as the core driver of capability gains, and demand for capability is the economic question
- **Evidence**: Framing statement; no data.
- **Confidence**: anecdotal
- **Quote**: "Reasoning models, which are typically used to work on harder problems over longer time horizons, have been at the core of AI capability improvements for the last two years."
- **Our assessment**: Framing only. Worth noting that the sample is ChatGPT seats (chat/work surfaces), not API or Codex-style agent loops, so growth in "requests" is not directly token spend.

## Concrete Artifacts

```
Attributed to: OpenAI, "The demand for frontier intelligence" (2026-12-02)
Headline metrics:
  Window: Apr 20 – Nov 22, 2026
  Weekly frontier-model requests per active business user: 3.5x
  Overall requests per active user: 1.4x
  Research dept frontier-message share vs average business user: 1.18x
  Departments in GDPval correlation: 19; correlation: 0.34
Sample: ChatGPT Business (self-service) + ChatGPT Enterprise (contract)
Model releases covered: GPT-5.5 (Apr), GPT-5.6 (Jul), GPT-6 (early Sep)
```

## Cross-References

- **Corroborates**: `blog-openai-chatgpt-adoption-signals.md` — same lab, adoption telemetry (there Individual plans, Claim 7 explicitly excludes Enterprise/Team); this note covers the business-plan complement. `blog-openai-gpt56-ga-announcement.md` — Claim 11 reports internal output-token and agentic-token growth during the same period, a similar direction of travel inside OpenAI.
- **Contradicts**: none found.
- **Extends**: `blog-openai-gpt56-ga-announcement.md` Claim 1 (Sol/Terra/Luna tiers) and Claim 14 (tiered access): this adds usage evidence on how business users distribute work across tiers.
- **Novel**: Quantified per-user shift toward large reasoning models, and a published (weak) correlation between benchmark gains and usage-share growth by department.

## Guide Impact

- **economics.md (What Drives Spend)**: Can cite that vendor telemetry shows per-user frontier requests growing 3.5x vs 1.4x overall, as evidence that the mix shifts toward the expensive tier over time. Flag it as vendor-measured and as seat-based usage rather than spend.
- **economics.md (Choosing Models per Task Tier)**: Add the 0.34 correlation as a caution against choosing tiers purely from benchmark deltas; validate on your own tasks.
- **economics.md (What the Evidence Says About the Size of the Gain)**: Note that this source measures demand, not productivity outcomes, so it should not be cited as evidence of gain.
- **context.md**: No change; no task-tier pattern beyond department-level aggregates was found.

## Extraction Notes

- Read the full article text (fetched HTML, stripped) including footnotes. Chart data (department bars, scatter) is not in the text, so only the Research 1.18x figure is available.
- The post is a short summary of a longer OpenAI Economic Research report; the report itself was not read.
- No independent validation of the telemetry; sample limited to ChatGPT Business and Enterprise users.
