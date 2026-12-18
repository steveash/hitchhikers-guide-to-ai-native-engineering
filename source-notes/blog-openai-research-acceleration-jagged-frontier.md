---
source_url: https://openai.com/index/research-acceleration-jagged-frontier
source_type: blog-post
title: "Research acceleration: The jagged frontier"
author: OpenAI
date_published: 2026-11-18
date_extracted: 2026-12-18
last_checked: 2026-12-18
status: current
confidence_overall: emerging
issue: "#5718"
---

# Research acceleration: The jagged frontier

> OpenAI's November 2026 follow-up to its September internal-telemetry report: autonomous agent success on multi-hour research tasks roughly doubled in seven months, but uplift is sharply uneven by task type, and agent spend per researcher now rivals human compensation.

## Source Context

- **Type**: blog-post (first-party corporate research report).
- **Author credibility**: OpenAI's own research org reporting on its internal usage. Unique access to telemetry no outsider has; but it is self-interested, unaudited, and partly self-reported.
- **Scope**: Inputs (agent usage, spend relative to labor, time allocation), process (research activity, researcher survey), outputs (lines of code, experiments, internal ECI capability index). Does not provide raw data, methodology for task-length estimates, or independent verification.

## Extracted Claims

### Claim 1: Zero-intervention success on multi-hour tasks roughly doubled or tripled between March and October 2026
- **Evidence**: Internal telemetry; estimated success for 2–4h human-equivalent tasks 23%→46%, and 4–8h tasks 13%→35% (Mar→Oct 2026).
- **Confidence**: emerging
- **Quote**: "estimated success rose from 23% to 46%"
- **Our assessment**: Strong directional signal, but "human-equivalent task length" and "success" are OpenAI-defined estimates; treat absolute numbers as OpenAI-specific (frontier internal models, bespoke harness).

### Claim 2: Agent uplift is "jagged": success varies hugely by task type
- **Evidence**: Autonomous success 79% monitoring training runs, 35% launching runs, 25% inference/serving-stack code, ~29% eval/RL-environment building (the last figure is from the Prospector triage; not independently re-verified against the page text).
- **Confidence**: emerging
- **Quote**: "the autonomous agent success rate was 79% for monitoring training runs"
- **Our assessment**: Useful for guide advice on routing: delegate observation/monitoring-style work first; keep humans on novel, systems-heavy or environment-design work.

### Claim 3: Median researcher agent spend is ~$2,400/day at API list prices; 90th percentile ~$23,000/day
- **Evidence**: Telemetry; median up 62% vs September, p90 up 105%. Average agent workdays per researcher rose 0.5→5.7; >2/3 of researchers average a daily peak of ≥4 concurrent agents by mid-October.
- **Confidence**: emerging
- **Quote**: "the median researcher now uses around $2,400 USD per day on agentic AI tools"
- **Our assessment**: List-price equivalent, not actual cost, and OpenAI pays marginal compute cost. Not transferable to external teams' budgets, but shows the order of magnitude of intensive use. A harness efficiency change (Aug 21, partly reverted from Sep 10) depressed recorded spend in the window, a measurement caveat.

### Claim 4: Agent spend is about twice researchers' non-equity compensation
- **Evidence**: September API-equivalent value vs. compensation; excludes equity. Internal deployment ~2% of total research compute.
- **Confidence**: anecdotal
- **Quote**: "about twice its non-equity compensation"
- **Our assessment**: Interesting economic framing (agent spend vs. headcount cost) but a partial comparison; excludes equity and uses list price.

### Claim 5: Researchers would trade substantial headcount or compute to keep agents
- **Evidence**: Survey: median researcher would give up 30% of team compute or 40% of headcount to keep frontier coding agents for three months.
- **Confidence**: anecdotal
- **Quote**: "40% of team headcount"
- **Our assessment**: Stated preference, self-reported, from an organisation with strong incentive; weak evidence of real value.

### Claim 6: Humans remain central: agents lack research taste and need close oversight
- **Evidence**: Researcher interviews.
- **Confidence**: emerging
- **Quote**: "Workflows require close human involvement to avoid low-quality outputs and wasted cycles"
- **Our assessment**: Consistent with the jagged-frontier finding; tempers the headline numbers.

### Claim 7: Output proxies rose but are imperfect
- **Evidence**: Logged experiments per active experimenter averaged 1.68× the 2025 baseline (four weeks ending Oct 18); Safety & Alignment saw the largest absolute rise in documented researcher workweeks (+77% Jan→Sep); internal ECI frontier rose 16.4 points/yr vs Epoch's 14.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Experiment count is an activity metric, not an outcome metric; the report itself acknowledges only a partial picture.

### Claim 8: The authors flag self-report, metric-definition and partial-picture caveats
- **Evidence**: Stated in report.
- **Confidence**: settled (that the caveats are stated)
- **Quote**: "we believe this update provides a broader, though still partial, picture"
- **Our assessment**: Honest caveats; guide should cite this as first-party, not independent, evidence.

## Concrete Artifacts

```
Metrics reported (OpenAI, Nov 18 2026), per the fetched page summary:
- 2–4h tasks zero-intervention success: 23% (Mar) -> 46% (Oct)
- 4–8h tasks: 13% -> 35%
- Median researcher agent spend: ~$2,400/day; p90 ~$23,000/day
- Agent workdays per researcher: 0.5 -> 5.7
- Experiments per active experimenter: 1.68x 2025 baseline
```

## Cross-References

- **Corroborates**: `blog-simonwillison-research-acceleration-view-inside-openai.md` (same telemetry series; its September figures — median spend above $600/day, 3.1 agent-workdays per human workday — are the baseline this report grows from).
- **Contradicts**: none found.
- **Extends**: `blog-simonwillison-research-acceleration-view-inside-openai.md` with a later data point (Mar→Oct success rates, task-level spread, spend-to-compensation ratio).
- **Novel**: Task-type breakdown of autonomous success rates ("jagged" uplift); agent spend vs. non-equity compensation ratio; survey of compute/headcount trade-offs.

## Guide Impact

- **guide/economics.md**: Add OpenAI's ~$2,400/day median and ~2x spend-to-compensation ratio as an upper-bound data point, flagged as list-price, first-party.
- **guide/evals.md**: Cite the task-level success-rate spread as an example of why aggregate success rates mislead; measure per task class.
- **guide/software-factories.md**: Cite 4+ concurrent agents per researcher and rising agent workdays as a data point on concurrency, alongside the persistent need for human oversight.

## Extraction Notes

- The page was read through the WebFetch tool, which returns model-processed summaries rather than raw text. Quotes are the short fragments the tool returned as verbatim; the Assayer should spot-check them against the live page. The eval/RL-environment 29% figure comes from the triage comment and was not confirmed in the fetched output. Linked sub-pages were not followed.
