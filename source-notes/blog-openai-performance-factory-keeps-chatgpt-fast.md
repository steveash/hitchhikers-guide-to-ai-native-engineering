---
source_url: https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast
source_type: blog-post
title: "How OpenAI’s Performance Factory keeps ChatGPT fast"
author: Okay Zed and Cyrus Forbes (OpenAI, Members of Technical Staff)
date_published: 2026-11-19
date_extracted: 2026-12-19
last_checked: 2026-12-19
status: current
confidence_overall: emerging
issue: "#5752"
---

# How OpenAI’s Performance Factory keeps ChatGPT fast

> A first-party OpenAI account of a running "agent factory" (task states, dispatch loop, event subscriptions, adversarial reviewer sessions) for performance regressions, with usage numbers, a 70% manually graded accuracy figure, and an eval method based on backtesting past incidents.

## Source Context

- **Type**: blog-post (OpenAI Engineering)
- **Author credibility**: Two OpenAI engineers who built and run the system; contributors thanked include Brendan Gregg. First-party, but promotional in tone and no independent measurement.
- **Scope**: Evolution from manual investigation to a factory, the four system components, the Regression Workflow, adversarial review, and lessons on attention, evals and self-repair. It gives no cost, latency, false-positive or fix-acceptance numbers. Only the 100-case manual review is a quality measurement.

## Extracted Claims

### Claim 1: The factory is four parts: a task service with Markdown-configured workflows, a dispatch loop, cloud-run Codex turns, and event subscriptions
- **Evidence**: Architecture description and a sample `code-change/` workflow layout (config.toml plus per-state Markdown prompts).
- **Confidence**: emerging
- **Quote**: "The configuration lists the states a task can move through, the allowed transitions, and which steps need an engineer."
- **Our assessment**: A concrete, reusable design: workflow = states + transitions + human-gate flags + per-state prompts. Matches the guide's factory framing but with real implementation detail. Single-org evidence.

### Claim 2: State lives on the task, outside any agent's context, so work can pass between agents and engineers and resume after review or deployment
- **Evidence**: Design description; the dispatch loop starts a fresh Codex turn with the instructions for the task's current state.
- **Confidence**: emerging
- **Quote**: "The task records its status and key findings outside of any one agent’s context so that other agents or engineers can pick up the work."
- **Our assessment**: Strong, practical pattern (external durable state plus short-lived turns). It is asserted, not compared against a long-running single-agent alternative.

### Claim 3: Subscriptions let a waiting task sleep and be woken by events (PR review comments, failed CI, deployments) instead of an agent staying alive
- **Evidence**: Design description; PR comments from engineers wake an agent to address them; deployment wakes the recovery-verification agent.
- **Confidence**: emerging
- **Quote**: "Some work has to wait for a person or a deployment; an agent shouldn’t have to keep running in the meantime."
- **Our assessment**: Event-driven wake-up is a clean answer to the human-in-the-loop latency problem.

### Claim 4: Agents run in the cloud under a service identity so permissions can be scoped and agent actions attributed
- **Evidence**: Design description.
- **Confidence**: emerging
- **Quote**: "The agent runs under a service identity, so we can scope its permissions and see which actions came from our performance agents."
- **Our assessment**: Useful for the guardrails/security material. No detail on the scope actually granted.

### Claim 5: Reported throughput: 1,700+ investigations and 600+ root-caused cases in just over three months
- **Evidence**: Authors' own counts, with no breakdown by severity or outcome.
- **Confidence**: anecdotal
- **Quote**: "In just over three months, the Regression Workflow tracked more than 1,700 investigations and root caused over 600 cases."
- **Our assessment**: The 17/day is volume, not value. About 35% of investigations reach a root cause, and the post does not say what happened to the rest. Do not cite it as an accuracy or ROI figure.

### Claim 6: Agents stop at the first plausible explanation, so a separate Codex session tries to disprove the diagnosis using counterfactual checks
- **Evidence**: Described pattern plus an anecdote: the reviewer reopened a diagnosis of image-download errors because the file-locating service had already recovered while image requests kept failing.
- **Confidence**: emerging
- **Quote**: "Early on, agents sometimes stopped at the first plausible explanation they found, and some of those diagnoses turned out to be wrong."
- **Our assessment**: The most valuable pattern here. It is one anecdote, with no measured before/after effect of adding the reviewer.

### Claim 7: Quality number: in a manual review of 100 root-cause suggestions, 70% were graded accurate and 30% needed refinement or did not establish causality
- **Evidence**: Manual review of 100 suggestions. The post does not say whether this was before or after adversarial review, who graded, or by what rubric.
- **Confidence**: anecdotal
- **Quote**: "In a manual review of 100 root cause suggestions, we graded 70% as accurate, with 30% needing further refinement or not fully establishing causality."
- **Our assessment**: A rare disclosed failure rate, and a good counterweight to hype. The sentence says the multi-turn design is meant to raise accuracy, but the post gives no post-change number.

### Claim 8: Fixing is harder than diagnosing; agent fixes can be over-complicated or introduce issues, so fixes also get adversarial review and an engineer decides what merges
- **Evidence**: Authors' experience. A cache example shows a performance gain trading against stale data, which needs an engineer's architectural judgment.
- **Confidence**: emerging
- **Quote**: "Getting fixes right has been harder than finding the cause."
- **Our assessment**: Credible and consistent with the human-gate patterns elsewhere in the corpus. The post lists as future work (not done): comparing proposed vs merged fixes, synthetic perf tests, and shipping low-risk fixes without a human.

### Claim 9: Closed-loop verification: after deploy, an agent checks recovery against baseline and handles full, partial and no recovery differently
- **Evidence**: Workflow description. Partial recovery resolves the original task and opens a new one; no improvement sends it back to investigation.
- **Confidence**: emerging
- **Quote**: "If there’s no improvement, the agent records what happened and sends the regression back for investigation."
- **Our assessment**: Verifying the outcome in production, not only that CI passed, is a good model for the verification chapter.

### Claim 10: Engineer attention is the scarce resource: raw agent output is a wall of text, so the system links related incidents, groups and ranks by impact, and writes scannable reports with evidence attached
- **Evidence**: Authors' account of the first UI iteration failing (a UI full of findings) and the redesign.
- **Confidence**: emerging
- **Quote**: "We want engineers to spend their attention on decisions rather than reconstructing the agent's work."
- **Our assessment**: Names the downstream bottleneck of high-volume agent output (review burden, not generation). The post gives no data on the redesign's effect.

### Claim 11: Investigations are evaluated by backtesting past incidents with a fresh investigator, spoiler-stripped inputs, transcript audits, and separate scoring of timing, size, affected requests and cause ranking
- **Evidence**: Method description. Constraints: no saved memories, no incident writeup, no prior-run results; telemetry expires, so test validity depends on what evidence remains visible.
- **Confidence**: emerging
- **Quote**: "An agent can get the timing right and still blame the wrong deployment, so we score those separately."
- **Our assessment**: A detailed, transferable eval design with leakage controls. No scores are reported.

### Claim 12: Handoff summaries are evaluated separately, on saved task snapshots, by a grader who checks whether an unfamiliar engineer could understand the result
- **Evidence**: Method description. Snapshots avoid dependence on expiring telemetry.
- **Confidence**: emerging
- **Quote**: "A separate grader checks whether an engineer unfamiliar with the system can understand what happened and why it matters, whether useful charts were kept, and whether the proposed next step is supported by the evidence."
- **Our assessment**: Separating "investigates well" from "communicates well" is a useful eval-design lesson.

### Claim 13: A daily agent audits recent agent runs for tool failures and access errors, and the factory files tasks to repair them, then evals confirm the blocked step now passes
- **Evidence**: Description; fixes still go through engineer review.
- **Confidence**: emerging
- **Quote**: "Those failures can be hard to spot in the final report, so we run an agent every day to look through messages and logs from recent runs for tool failures and access errors."
- **Our assessment**: Good answer to silent degradation (e.g. a missing permission yields a plausible but weaker report). No numbers on how often it fires.

### Claim 14: Workflows compose: an agent in one workflow can open a task in another, and known patterns (e.g. service rightsizing) can become scheduled workflows
- **Evidence**: Stated as the direction, with one regression-related example of proactive detection. It is mostly roadmap.
- **Confidence**: anecdotal
- **Quote**: "A workflow that spots a potential optimization can open a task in another workflow to test and implement it."
- **Our assessment**: Plausible; treat as aspiration, not demonstrated.

## Concrete Artifacts

```
Plain text (workflow layout, from the post’s "Task service with configurable workflows" section)
code-change/
├── config.toml
└── work/
    ├── implementing.md
    └── reviewing.md
```

```
Regression Workflow stages named in the post (source: "The first workflow: from alert to recovery")
needs investigation -> root caused -> fix proposed -> resolved
(diagram: Detected [System] -> Find root cause [Agent] -> Propose fix [Agent]
 -> Review & deploy [Engineer] -> Verify recovery [Agent] -> Resolved;
 "Still regressed? Back to investigation.")
```

```
perf-forensics skill: three angles listed in the post
- Find when the slowdown began
- Identify the affected requests
- Investigate whether deployments or configuration changes could explain it
```

Metrics: 1,700+ investigations; 600+ root-caused; 70/30 manual grade over 100 suggestions; 30+ performance tools accumulated pre-Codex.

## Cross-References

- **Corroborates**: `blog-pragmaticengineer-orosz-openai-software-factory.md` Claim 14 names "Perf Factory" as the continuous performance-regression feedback step of OpenAI's software factory. This post is the concrete implementation. Same note Claim 11 (multi-agent review) and Claim 12 (risk-tiered human gates) are consistent with the human-engineer-merges design here. `blog-openai-harness-engineering-codex-million-lines.md` Claim 5 (review mostly agent-to-agent) and Claim 9 (legible telemetry lets agents validate fixes) are consistent. `blog-openai-jiostar-ai-discovery-evals-maker-checker.md` Claim 3 (separate checker model) parallels the adversarial reviewer.
- **Contradicts**: None filed. Tension to note: the harness-engineering note's Claim 5 says human PR review is not required, while here every fix is engineer-reviewed and auto-shipping is only being explored. This is a difference of context (a greenfield product vs production performance fixes), not a contradiction.
- **Extends**: `blog-pragmaticengineer-orosz-openai-software-factory.md` Claim 14 and Claim 15 (Sevbot also proposes but does not execute mitigations).
- **Novel**: The state-on-task and event-subscription architecture; the adversarial-reviewer counterfactual example; the disclosed 70% accuracy figure; backtest eval design with spoiler controls; the daily self-audit of agent tool/access failures.

## Guide Impact

- **Software-factories chapter**: Add this as a worked example of the explicit-state task machine (states, transitions, human-gate flags, state stored on the task, event wake-ups). Cite Claims 1-3, 9.
- **Verification chapter**: Add the adversarial-reviewer pattern with counterfactual checks, citing Claims 6 and 8. Pair it with the caveat that no before/after accuracy is reported.
- **Evals chapter**: Add backtesting from past incidents (fresh agent, spoiler stripping, transcript audit, separate scoring dimensions) and separate evaluation of handoff summaries (Claims 11-12).
- **Guardrails/security chapter**: Cite service-identity scoping (Claim 4) and the daily self-audit loop (Claim 13).
- **Human-in-the-loop material**: Use Claims 7, 8 and 10 as evidence that review attention, not generation, is the bottleneck and that a 30% shortfall persisted in diagnoses.

## Extraction Notes

- The article was read in full from the page HTML (WebFetch only returned a summary, so quotes were copied from the raw extracted text). Figure/diagram text was captured only where it appeared in the HTML. No linked sub-pages were followed.
- All quoted passages were copied verbatim from the article text.
- The post is self-reported and promotional. Numbers (Claims 5, 7) are not independently verified, and the 70% grade lacks methodology detail.
- Prospector's item 3 asked for caveats on the numbers; these are in Claims 5 and 7.
