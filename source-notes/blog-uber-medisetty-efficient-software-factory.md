---
source_url: https://www.uber.com/blog/efficient-software-factory/
source_type: blog-post
title: "Running a Software Factory Efficiently at Uber Scale"
author: Uday Kiran Medisetty (Uber Engineering)
date_published: 2026-08-27
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: emerging
issue: "#5270"
---

# Running a Software Factory Efficiently at Uber Scale

> Uber's first-party account of how it grew agentic-tool usage roughly 7-9x while holding total AI spend flat, via a six-term cost model, token-reduction defaults (compaction, reasoning effort, cache TTL, code-mode MCP), and spend visibility.

## Source Context

- **Type**: blog-post (Uber Engineering blog, 2026-08-27; first-party, vendor-of-itself report).
- **Author credibility**: Uday Kiran Medisetty, VP and Distinguished Engineer at Uber, writing about Uber's own internal rollout. Strong access to real data; no independent verification, and self-reported results.
- **Scope**: Covers the cost decomposition, measured savings, operating defaults, context grounding (AI Context Graph), and cost visibility. Contains no code or config files; all figures are reported metrics, not verified configurations. The 32%-to-84% adoption figures are NOT in this article.

## Extracted Claims

### Claim 1: Agentic spend decomposes into six multiplying terms, and the middle three are where most optimization effort goes
- **Evidence**: Cost model presented in the article (users x sessions/user x turns/session x requests/turn x tokens/request x price/token); applied to Uber's own optimization work.
- **Confidence**: emerging
- **Quote**: "Total spend, decomposed into six terms that multiply."
- **Our assessment**: Useful, reusable framing. Per the article, the middle terms (turns, requests per turn, tokens per request) are the levers engineers control, versus user count and price which are business/market-driven. Plausible and consistent with the cost-per-task framing elsewhere in the corpus.

### Claim 2: More than 70% of Uber's pull requests are attributed to local or cloud agents
- **Evidence**: Uber internal attribution metric; no methodology given in the article.
- **Confidence**: anecdotal (single org, self-reported, attribution method undefined)
- **Quote**: "More than 70% of pull requests are attributed to local or cloud agents."
- **Our assessment**: Striking headline but "attributed" is undefined (agent-authored vs agent-assisted). Treat as an adoption signal, not a productivity measure.

### Claim 3: Usage grew sharply Feb-Aug 2026 while total AI spend flattened from April
- **Evidence**: Uber internal usage and spend data: weekly active users ~7x, weekly agentic requests ~9.4x; spend stable since April.
- **Confidence**: emerging
- **Quote**: "grew 7x, and weekly agentic requests grew 9.4x"
- **Our assessment**: Directly contrasts with the budget-overrun story in the Willison/Bloomberg note: the same company first hit caps, then reported flat spend via efficiency work. The flat-spend claim is relayed from the article summary; no absolute dollar figures are given.

### Claim 4: Holding the model constant, unit costs fell materially
- **Evidence**: Reported unit-cost metrics from Uber's dashboards.
- **Confidence**: emerging
- **Quote**: "cost per 1,000 model requests is down almost 34% from its peak"; also "cost per session is down 52% from its June peak."
- **Our assessment**: Credible magnitude for token-hygiene work. Peak-relative baselines flatter the result (a peak is a favorable reference point), and the contribution of each lever is not isolated.

### Claim 5: Automatic compaction at 400K tokens, even on 1M-context models, is a cost default
- **Evidence**: Stated operating default; no before/after measurement isolating its effect.
- **Confidence**: anecdotal
- **Quote**: "Automatic compaction is triggered at 400k tokens even for 1M context window models"
- **Our assessment**: Interesting because it inverts the "bigger window, use it all" instinct: per-request cost grows with context, so compaction is a cost lever, not just a quality one. Compare compaction-failure evidence in the corpus (failure-claudemd-ignored-compaction).

### Claim 6: Prompt-cache TTL for interactive sessions was moved from 5 minutes to 1 hour, trading a higher write multiplier for cheaper reads
- **Evidence**: Article states cache pricing multipliers (0.1x reads, 1.25x 5-minute writes, 2x 1-hour writes) and the TTL choice; triage comment notes subagents stay at 5 minutes.
- **Confidence**: emerging (multipliers match Anthropic's published pricing as reported)
- **Quote**: "5-minute cache entries cost 1.25x, while 1-hour entries cost 2x"; also "reducing subsequent reads to just 0.1x the standard input token rate."
- **Our assessment**: Sound economics for human-paced sessions where gaps exceed 5 minutes; less so for short-lived subagents, matching the split Uber describes.

### Claim 7: Pre-loading MCP tool schemas cost ~50K-70K tokens per session; searchable/CLI tools and "code-mode" cut this
- **Evidence**: Reported overhead figure; a SELECT 1 comparison table (903 vs 402 tokens for the standard vs code-mode path); article prose reports >50% reduction per SQL query and, per the summary, >90% for bulk workflows.
- **Confidence**: emerging
- **Quote**: "this pre-loading added approximately 50K-70K tokens of schema overhead to the initial prompt"
- **Our assessment**: Corroborates other MCP token-cost notes with an enterprise-scale number. The 903/402 figures appear only in a table, so there is no sentence to quote; the >50% claim is a quote-able paraphrase of the table.

### Claim 8: Subagents default to a cheaper model and reasoning effort defaults to Medium
- **Evidence**: Stated defaults; Uber says it benchmarks managed agents on their real work and picks Pareto-efficient models.
- **Confidence**: emerging
- **Quote**: "we default them to a weaker, more cost-effective model while still allowing manual overrides"
- **Our assessment**: Reasonable default-with-override policy. The Medium effort default is from the article summary/triage rather than a captured quote.

### Claim 9: Cost visibility is built into the workflow: live status-line counter, tiered alerts, anti-pattern dashboard
- **Evidence**: Described mechanisms: status-line cost counter, Slack alerts, session-analysis dashboard flagging 16 cost anti-patterns with suggested fixes.
- **Confidence**: emerging
- **Quote**: "Alerts at 50/80/100% of expected spend so engineers have time to plan."
- **Our assessment**: Feedback-at-the-point-of-work is the pattern worth keeping; contrasts with a hard per-tool cap approach.

### Claim 10: Grounding agents in a context graph (~24M nodes, 80M edges) avoids expensive and wrong exploration
- **Evidence**: One example: grounded agent answered in 38 seconds vs ~20 minutes (and wrong) ungrounded. Single anecdote.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: A single hand-picked example; directionally plausible that context quality reduces token burn, but not evidence of the average effect.

## Concrete Artifacts

```
Cost model (Uber Engineering blog, Medisetty, 2026-08-27):
users x sessions/user x turns/session x requests/turn x tokens/request x price/token

Reported operating defaults (no config files published):
- auto-compaction at 400K tokens (even on 1M-context models)
- reasoning effort: Medium
- interactive prompt cache TTL: 1 hour (subagents: 5 minutes)
- subagents: cheaper model by default, manual override allowed
- spend alerts at 50/80/100% of expected spend

Cache multipliers: read 0.1x; 5-min write 1.25x; 1-hour write 2x
Reported metrics: >70% PRs agent-attributed; WAU ~7x, requests ~9.4x (Feb-Aug 2026);
cost/1,000 requests down ~34% from peak; cost/session down 52% from June peak;
MCP schema overhead ~50K-70K tokens/session; 3,600+ agent skills built.
```

## Cross-References

- **Corroborates**: blog-simonwillison-uber-caps-usage (same company, cost pressure; this note shows the later efficiency response); blog-bswen-mcp-token-cost (MCP schema token overhead); docs-claude-code-prompt-caching and blog-anthropic-prompt-caching-everything (cache economics); blog-anthropic-cost-visibility-control (spend visibility).
- **Contradicts**: None filed. Tension, not contradiction: Willison/Bloomberg reports a hard $1,500/month per-tool cap, whereas this article emphasizes efficiency and soft alerts; these differ in policy and timing (June vs Aug), so they are complementary rather than opposed.
- **Extends**: blog-pragmaticengineer-orosz-ubers-ai-infra-from-the-inside (different Uber source, same infrastructure theme); software-factory notes (blog-pragmaticengineer-orosz-gill-software-factories-code-review, blog-addyosmani-software-factories-light-dark) by adding an operating-cost lens.
- **Novel**: The six-term cost decomposition; 400K compaction default on 1M-window models; split cache TTL (interactive 1h vs subagents 5m); measured unit-cost reductions at enterprise scale.

## Guide Impact

- **Economics/cost-control chapter(s)**: Add the six-term cost equation as a framework and cite the 34%/52% unit-cost reductions as reported (single-org) evidence; pair with the Willison cap note as "cap first, then optimize".
- **Context-management chapter(s)**: Cite 400K compaction on 1M windows as a cost-driven default; cite 50K-70K MCP schema overhead.
- **Software-factory / team-operating chapter(s)**: Cite status-line cost counter and 50/80/100% alerts as visibility patterns.

## Extraction Notes

- The page returned HTTP 406 to direct curl; it was read via the WebFetch tool, which returns a model-processed rendering rather than raw text. Quotes were obtained from that tool when asked for verbatim passages and **could not be independently checked against the raw page**; the Assayer should spot-check them. Claims 8's Medium-effort default and Claim 10 rely on the tool's summary, flagged above.
- Did not follow sub-pages. The 903 vs 402 token figures were stated only as table cells, so no verbatim sentence is quoted.
