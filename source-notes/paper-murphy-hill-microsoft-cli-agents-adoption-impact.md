---
source_url: https://arxiv.org/abs/2607.01418
source_type: paper
title: "Adoption and Impact of Command-Line AI Coding Agents: A Study of Microsoft's Early 2026 Rollout of Claude Code and GitHub Copilot CLI"
author: Emerson Murphy-Hill, Jenna Butler, Alexandra Savelieva (Microsoft)
date_published: 2026-07-01
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: emerging
issue: "#5190"
---

# Adoption and Impact of Command-Line AI Coding Agents (Microsoft rollout study)

> Agent-era telemetry from tens of thousands of Microsoft engineers: adoption spreads through peers and managers, and adopters merged ~24% more PRs with no fade over ~4 months, which directly counters the "velocity decays to zero" pattern from 2024-25 IDE data.

## Source Context

- **Type**: paper (arXiv preprint v1, cs.SE; cross-lists cs.AI, cs.HC; CC BY 4.0)
- **Author credibility**: Microsoft researchers with direct access to internal telemetry. Caveat: Microsoft owns GitHub and sells Copilot CLI; the paper itself notes this affects interpretation. Not yet peer reviewed.
- **Scope**: Two studies. Adoption (Copilot CLI only; who tries, who retains) and Outcomes (both Copilot CLI and Claude Code; merged-PR effect). Rollout date 2026-01-05; observation window closes 2026-04-29. Azure DevOps PRs only. Does not measure code quality, review cost, or delivered value.

## Extracted Claims

### Claim 1: Adopters merged roughly 24% more PRs than a synthetic counterfactual
- **Evidence**: CausalImpact (Bayesian structural time series) against a synthetic control of never-users; both groups limited to engineers with at least two merged PRs in a four-week pre-rollout window; adopters defined by tool activity Jan 5-11, 2026. Result: +24.0% PRs/engineer/day, 95% CI +14.5% to +33.7%, p<0.001. Placebo intervention at 2025-10-06 gave -1.1% [-10.6%, +8.6%].
- **Confidence**: emerging
- **Quote**: "CausalImpact estimates a +24.0% lift in PRs/engineer/day over the post-period [95% CI +14.5%, +33.7%]"
- **Our assessment**: Large-N, telemetry-based (not inferred from config files), with a passed placebo. Still self-selected adopters and a single, vendor-affiliated company. Credible as directional evidence, not a universal constant.

### Claim 2: The lift does not fade over the ~four-month window
- **Evidence**: Post-period split into four buckets. February lift +29.4% (CI +17.7% to +44.4%); March 1-April 29 lift +20.0% (CI +7.4% to +35.9%). Authors read the drop in the point estimate as within sampling noise (the two later monthly buckets are not statistically distinguishable).
- **Confidence**: emerging
- **Quote**: "within the resolution of these buckets, the productivity gain is sustained, not transient"
- **Our assessment**: Point estimate does fall from ~29% to ~20%, so "no statistically detectable fade" is more accurate than "constant". Only 16 weeks; says nothing about month 6+.

### Claim 3: This contrasts with the Cursor study, and the authors rule out "window too short"
- **Evidence**: He et al. (the Cursor open-source study; the guide's Miller note covers the same finding) found the lift faded at month two and was gone by month three. Authors offer two non-exclusive reasons: tool generation (2024-25 IDE tool vs 2026 agentic CLI) and unit of analysis (repo-level average drifts toward the mean as adoption spreads to marginal users; within-person design is immune to that compositional drift).
- **Confidence**: emerging
- **Quote**: "We read the contrast as genuine"
- **Our assessment**: The unit-of-analysis explanation is a real methodological point: repo-level averages can show decay purely from changing adopter mix. Both explanations are untested hypotheses. Note metric mismatch too: lines/commits (Cursor study) vs merged PRs (this study).

### Claim 4: Dose-response: more tool-use days per week associates with larger lift
- **Evidence**: Within-person fixed-effects Poisson (engineers as own controls). Lift rises from +15.0% at 3 tool-use days/week to +50.1% at 5+ days.
- **Confidence**: emerging
- **Quote**: "we read the dose-response as an association, not a cause"
- **Our assessment**: Authors themselves caution heavier-use weeks may carry lighter task mixes. Useful for adoption nudging, weak for ROI forecasting.

### Claim 5: Copilot CLI shows a larger merged-PR lift than Claude Code in this population
- **Evidence**: Single-tool users only. Any-use lift: Claude Code +11.4%, Copilot CLI +24.9% (~2.2x).
- **Confidence**: anecdotal
- **Quote**: "our data shows the opposite ordering on merged-PR throughput"
- **Our assessment**: Do not generalize as a tool ranking. Authors' hypotheses: different task mixes, and Microsoft owning GitHub aligning the Copilot CLI harness with internal workflows. Also Claude Code users here were a narrower, managed-program group.

### Claim 6: First use spreads through social networks; peers and managers are the strongest predictors
- **Evidence**: Discrete-time logistic hazard on engineer-week panel with week and division fixed effects. Skip-level peers >25% users: initial-use odds +216%, retention +66%. Reviewer peers >=25%: +54%. Direct manager using: +82% initial, +22% retention.
- **Confidence**: emerging
- **Quote**: "first use spread primarily through social networks"
- **Our assessment**: Strong signal, but cross-sectional: cannot separate influence from homophily (authors say so). Actionable regardless: make usage visible.

### Claim 7: Retention is tied to what engineers do, not who they are; prior IDE Copilot use predicts trying but not keeping
- **Evidence**: Retention = active at least 5 of 14 days from first use (robust to 3 and 7). Prior IDE Copilot use raises initial-use odds (+49% for 1-14 days to +83% for 60+) but retention is about -12% to -15%. Baseline PR activity: initial +19% to +34%, retention up to +31% at 2+ PRs/week. Career stage and tenure matter little (IC2/IC3 about -13%/-14% initial use; first-year +11%).
- **Confidence**: emerging
- **Quote**: "retention was associated more with engineers’ coding activity than with demographics"
- **Our assessment**: Interesting counter-intuitive finding about IDE-Copilot users. Engineers who already ship frequently adopt and stay; implication is the tool amplifies existing cadence.

### Claim 8: Merged PRs are an imperfect proxy and quality costs are unmeasured
- **Evidence**: Authors' threats-to-validity discussion.
- **Confidence**: settled
- **Quote**: "Merged PRs are an imperfect proxy for throughput and reward small, frequent PRs; we may also miss quality costs such as added complexity."
- **Our assessment**: Critical for reconciliation with Miller et al., who found persistent +41.6% cognitive complexity. A persistent PR lift and persistent complexity growth are not mutually exclusive. This paper cannot rule out quality debt.

### Claim 9: Benefits skew toward broader and parallel work in developer self-reports
- **Evidence**: 609 open-ended survey responses from an internal "Agentic Engineering Day"; used for interpretation only.
- **Confidence**: anecdotal
- **Quote**: "I can be working on multiple things at once"
- **Our assessment**: Self-reports from an enthusiast event (selection bias). Suggests the PR lift may partly come from parallelism and doc/test/tooling work, not only faster feature coding.

### Claim 10: Token costs motivate the study; organizational-scale spend can be extreme
- **Evidence**: Intro cites Fortune on Meta: 60 trillion tokens in 30 days; top user averaged 281 billion tokens; at $5/M tokens that one user could exceed $1.4M.
- **Confidence**: anecdotal
- **Quote**: "token spend can run into millions of dollars annually"
- **Our assessment**: Framing context, second-hand figure. The paper does not measure cost per merged PR, so the ROI question it raises is left open.

## Concrete Artifacts

```
Study design (arXiv:2607.01418, §4-§5):
- Adoption: Copilot CLI only; predictors from 2025-10-01..2026-01-04; outcomes 2026-01-05..2026-04-29
- Retention: active >=5 of 14 days from first use
- Outcome: merged PRs (merged within 28 days of creation)
- Part 1: CausalImpact synthetic control, +24.0% [14.5, 33.7]; placebo -1.1% [-10.6, 8.6]
- Part 2: within-person fixed-effects Poisson; dose 3 days/wk +15.0% -> 5+ days +50.1%
- Tool: Claude Code any-use +11.4%; Copilot CLI any-use +24.9%
- Survey: n=609 open-ended responses
```

## Cross-References

- **Corroborates**: none directly. Loosely consistent with the sustained gain in `blog-thoughtworks-malykhin-quantifying-ai-adoption.md` (story-throughput gain), different metric and setting.
- **Contradicts**: `paper-miller-speed-cost-quality.md` Claim 4 ("Velocity gains last only ~2 months, then disappear entirely"). Filed as contradiction issue #5278. No verdict is assigned here; the authors' tool-generation and unit-of-analysis explanations are conditioning hypotheses.
- **Extends**: `paper-miller-speed-cost-quality.md` Claim 1 and Claim 2 (spike and persistent complexity) by adding agent-era throughput data but no quality data. Relevant to its guide-impact point recommending a 6-month measurement window.
- **Novel**: Telemetry-based agentic-CLI rollout study; social-exposure adoption odds; within-person dose-response; Copilot CLI vs Claude Code comparison inside one company; unit-of-analysis argument for why repo-level studies show decay.

## Guide Impact

- **Chapter teams** (velocity-decay passages): Qualify "velocity decays to zero by month 3" as specific to 2024-25 IDE tooling measured at repo level; add this paper as agent-era counter-evidence (+24%, persisting ~16 weeks), and cite #5278.
- **Chapter economics** (measurement window): Keep the long-window advice, but note ~4 months of sustained lift in one org; recommend within-person or synthetic-control designs over repo-level averages, and pair merged-PR metrics with quality measures.
- **Chapter teams** (rollout): Add evidence that visible peer/manager use is the strongest adoption lever (Claim 6), and that prior IDE-assistant use does not predict retention.

## Extraction Notes

- Read the full arXiv HTML version (abstract, §1-§8) plus the abstract page. All quotes were checked against the HTML text. The 5-of-14-day retention, effect sizes and CIs are taken from the paper's text; I did not inspect figures.
- Microsoft-authored; single company, single window, v1 preprint. Treat effect sizes as emerging.
