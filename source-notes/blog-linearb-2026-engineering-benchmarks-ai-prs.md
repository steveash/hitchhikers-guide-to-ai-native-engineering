---
source_url: https://linearb.io/engineering-benchmarks/
source_type: blog-post
title: "LinearB: 2026 Software Engineering Benchmarks Report (landing page)"
author: LinearB
date_published: 2026
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: anecdotal
issue: "#5267"
---

# LinearB: 2026 Software Engineering Benchmarks Report

> Vendor-reported headline numbers on AI-authored vs. manual PRs (longer pickup, faster review once picked up, 32.7% vs 84.4% acceptance) from an 8.1M-PR sample, plus a 20-metric benchmark table; definitions, dates and underlying hours are not on the page.

## Source Context

- **Type**: blog-post (vendor report landing page; the full report is a gated download and was NOT read)
- **Author credibility**: LinearB sells engineering-analytics / developer-productivity software, so it has real telemetry but also a commercial interest. Figures are vendor-reported and not independently audited.
- **Scope**: Landing page plus the companion `linearb.io/blog/engineering-benchmarks-report` summary. Covers sample size, a 20-metric benchmark table (Elite/Good/Fair/Needs focus) and three new AI headline findings. Does NOT give metric definitions, date range, per-population methodology, or the review-hours figures (reported elsewhere as 17.6 vs 3.4 hours at p75; **unverified**, they live in the PDF).

## Extracted Claims

### Claim 1: The sample is 8.1M+ PRs from about 4,800 teams in 42 countries
- **Evidence**: Stated on the page; no date range or selection method given. The companion blog page says "4,800 engineering teams across 42 countries" in the header but "4,800+ organizations worldwide" in the body (team vs. organization is inconsistent).
- **Confidence**: anecdotal
- **Quote**: "8.1+ M PRs from 4,800 engineering teams across 42 countries"
- **Our assessment**: Large sample, but it is LinearB's customer base (self-selected, instrumented teams), and the period is unspecified. Treat as directional.

### Claim 2: AI PRs wait longer before review but are reviewed faster once picked up
- **Evidence**: Headline finding; no chart values or definitions on the page. Search-result snippets cite 17.6 vs 3.4 hours at p75 (from the PDF, not verified by us).
- **Confidence**: anecdotal
- **Quote**: "AI PRs wait 4.6x longer before review – but are reviewed 2x faster once picked up."
- **Our assessment**: Consistent with a "review bottleneck" picture: reviewers deprioritize AI PRs (pickup) but spend less time on them (review time), which could mean shallower review. The page doesn't say whether "AI PRs" means all AI-assisted PRs or bot-authored ones, nor whether "faster" is review time or approve time.

### Claim 3: Agentic AI PRs have a 5.3x longer pickup time than unassisted PRs (a different figure from Claim 2)
- **Evidence**: Appears only as chart alt text, not body text.
- **Confidence**: anecdotal
- **Quote**: "Agentic AI PRs have a PR PIckup Time 5.3x longer than Unassisted ones."
- **Our assessment**: **Flag, do not merge with the 4.6x.** As written the two multipliers differ in label: 4.6x is "AI PRs" (population and baseline unnamed) and 5.3x is "Agentic AI PRs" vs "Unassisted". The most plausible reading is that the broader AI-PR group is 4.6x and the agentic subset is 5.3x, but the source does not say so. Cite them separately with their exact labels; not filed as a contradiction because it is an unstated-population ambiguity rather than opposed claims.

### Claim 4: AI-generated PRs are accepted far less often than manual PRs
- **Evidence**: Headline figure; acceptance is undefined on the page (presumably merged vs. opened/closed unmerged).
- **Confidence**: anecdotal
- **Quote**: "Acceptance Rates for AI-generated PRs are significantly lower than manual PRs (32.7% vs. 84.4%)."
- **Our assessment**: Large gap (~2.6x). Selection effects likely: agent PRs are often speculative/exploratory, and manual PRs are pre-filtered by the author's intent. Not evidence of lower quality per se, but it does indicate heavy review waste on AI PRs.

### Claim 5: Bot acceptance rates vary widely by tool and drift over time
- **Evidence**: Headline bullet; no numbers on the page.
- **Confidence**: anecdotal
- **Quote**: "Bot Acceptance Rates vary widely by tool, with Devin's rising since April and Copilot's slipping since May."
- **Our assessment**: Suggests tool-level and time-level variation matters; averages hide this. Per-tool values would be needed (PDF).

### Claim 6: LinearB publishes tiered benchmarks across 20 SDLC metrics
- **Evidence**: Benchmark table (see artifacts).
- **Confidence**: anecdotal
- **Quote**: "20 metrics spanning the full SDLC – plus all-new AI metrics."
- **Our assessment**: Useful as reference thresholds (e.g., elite pickup <1h, cycle time <25h), but the page's table rendering is inconsistent and definitions are missing, so units are partly inferred.

## Concrete Artifacts

```
Benchmark table as rendered on the page (Elite / Good / Fair / Needs focus);
units partly inferred because the rendered table was misaligned:
Pickup Time (hours):   <1 / 1–4 / 5–16 / >16
Review Time (hours):   <3 / 3–14 / 15–24 / >24
Approve Time (hours):  <10 / 10–22 / 23–42 / >42
Cycle Time (hours):    <25 / 25–72 / 73–161 / >161
PR Size (code changes): <100 / 100–155 / 156–228 / >228
Change Failure Rate:   <1% / 1–4% / 5–17% / >17%
Rework Rate:           <3% / 3–5% / 6–8% / >8%
Source: linearb.io/engineering-benchmarks/ (fetched 2026-12-07)
```

## Cross-References

- **Corroborates**: `blog-faros-claude-code-roi.md` (Claim 3: higher-adoption team merges more PRs but has 35% longer review times, same direction as review-wait growth); `blog-pragmaticengineer-orosz-code-review-approaches.md` (Claim 1: PR volume growth is putting pressure on review).
- **Contradicts**: None found. (The 4.6x vs 5.3x difference is internal to this source and is an ambiguity, not an opposed claim.)
- **Extends**: `docs-github-copilot-pr-review-metrics.md`, which provides Copilot-reviewed merge-time metrics; LinearB adds cross-vendor pickup/acceptance comparisons.
- **Novel**: Quantified, cross-tool AI-vs-manual pickup, review speed and acceptance rate at multi-million-PR scale; no prior note in the corpus has these.

## Guide Impact

- **Chapter verification (`guide/verification.md`)**: In the review-bottleneck section, cite the vendor-reported pattern that AI PRs wait longer for pickup yet get reviewed faster once picked up, labelled as LinearB-reported and anecdotal-grade; keep 4.6x ("AI PRs") and 5.3x ("agentic AI vs unassisted") separate. Note that faster review of AI PRs is a possible shallow-review warning, not proof of it.
- **Chapter economics (`guide/economics.md`)**: Use the 32.7% vs 84.4% acceptance figure as an indicator of wasted review/compute effort on AI PRs, with the selection-effect caveat.

## Extraction Notes

- Fetched the landing page and the companion blog page. Neither gives definitions, dates, or the hours figures; the gated PDF was not accessible, so the 17.6h vs 3.4h p75 numbers are unverified and not asserted here.
- Chart caption quote is from image alt text (including the source's "PIckup" typo).
- Vendor-authored; no independent replication.
