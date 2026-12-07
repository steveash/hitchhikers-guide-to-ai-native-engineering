---
source_url: https://stackoverflow.blog/2026/11/20/dispatches-from-o-reilly-inside-a-software-factory/
source_type: blog-post
title: "Dispatches from O'Reilly: Inside a software factory"
author: Paul Iusztin (Decoding AI), republished from O'Reilly Radar
date_published: 2026-11-20
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: anecdotal
issue: "#5219"
---

# Dispatches from O'Reilly: Inside a software factory

> A solo practitioner's eight-stage software-factory model, a human/agent ownership split (humans at brainstorm, plan and final PR check), and a first-person failure account: his first factory, Squid, was an end-to-end monolith that could not be halted, debugged or redirected.

## Source Context

- **Type**: blog-post (also a first-person failure report for the "Don't overbuild the factory" section)
- **Author credibility**: Paul Iusztin, author of *LLM Engineer's Handbook* and lead instructor of an Agent Engineering course; says he has 7+ years of engineering experience before coding agents. Evidence is his own experience building and using Squid, mostly solo. No metrics, benchmarks or code are published in the article.
- **Scope**: Defines the factory stages, where humans belong, over-building, and build-vs-buy. It does not cover Squid's internals, quantitative results, or team-scale experience (the author says he has worked mostly solo). The article is dated July 2026 in its own text ("July 2026 as I write this") and republished 2026-11-20.

## Extracted Claims

### Claim 1: The author's first factory (Squid) was overbuilt and he stopped using it
- **Evidence**: First-person account; no metrics.
- **Confidence**: anecdotal
- **Quote**: "The first version was so overbuilt I stopped using it."
- **Our assessment**: Credible as a failure report; a single practitioner, mostly solo, so generalisation to teams is unproven. Useful as a counterweight to full-autonomy narratives.

### Claim 2: The over-built monolith failed when something went off script — it could not be debugged, halted or redirected without discarding the run
- **Evidence**: Author's own experience with Squid: "big remote workflows, parallel agents, and one grand pipeline running end to end."
- **Confidence**: anecdotal
- **Quote**: "I couldn’t debug it, couldn’t halt it mid-run, and couldn’t redirect it without throwing the run away."
- **Our assessment**: Concrete symptoms (debug, halt, redirect), but the root cause is asserted ("took me too far out of the loop") rather than diagnosed. Consistent with the general "granular control" design wisdom; we buy it as a real limitation of monolithic pipelines, not user error per se.

### Claim 3: Design rule — provide both granular per-step commands and an optional end-to-end command chaining them; planning stays a separate, human-driven command
- **Evidence**: Author's redesign of Squid. Example commands named: a big `/plan` and `/implement-review-all`. Terminology: each step is a "loop", the whole pipeline is the "graph".
- **Confidence**: anecdotal
- **Quote**: "Bottom line. You need to be able to step in, halt it, redirect it, and interrupt it, while still having the option to go fully autonomous."
- **Our assessment**: Halt/redirect as a first-class requirement is a clear, actionable rule. The split of planning from implementation is justified only by the author's belief that planning "is, and always will be, human-driven"; this is an opinion.

### Claim 4: Eight-stage factory in three buckets, plus an orthogonal context layer
- **Evidence**: Author's own model (diagram in the original). Stages: triage/intake, brainstorming, planning (what to build); implementing, review, review-CI, release (building and checking); monitor/incident response (self-improving, feeds triage).
- **Confidence**: anecdotal
- **Quote**: "The factory is made up of eight stages that can be divided into three buckets:"
- **Our assessment**: A tidy taxonomy but note that the body lists nine named items (triage, brainstorming, planning, implementing, review, review-CI, release, monitor) — eight if counted as listed; the count is the author's. Treat as one practitioner's mapping onto the SDLC, not a standard.

### Claim 5: Planning is the most important stage, with outputs of tickets plus an ADR log and glossary; the agent plans read-only and "grills" the human
- **Evidence**: Description of the author's process; worked ecommerce shopping-assistant example.
- **Confidence**: anecdotal
- **Quote**: "Planning, the most important stage, turns that research into a polished plan, refines it by letting the agent grill you, and tracks decisions in an ADR (Architecture Decision Record) log plus a glossary."
- **Our assessment**: Matches the broader spec-first/grilling pattern. The worked example is hypothetical, not a real run.

### Claim 6: Humans own brainstorm/plan and the final PR check; agents own everything in between
- **Evidence**: Author's framing, supported by citing OpenAI's "~1M lines and ~1,500 merged PRs over five months with zero hand-written lines" (secondary citation of OpenAI's report, not independently verified here).
- **Confidence**: emerging
- **Quote**: "You’re indispensable during brainstorming and planning, and you return for the final check. Agents own everything in between."
- **Our assessment**: Stage-by-stage ownership model is clear. The author concedes the human-reviewed PR is expected to be "ready to ship as-is" if planning is strong — an untested claim. Closely parallels Osmani's "lit factory moves judgment upstream".

### Claim 7: When loops keep failing, the root cause is almost always missing plumbing (one-command stack startup, layered feedback), not the agents
- **Evidence**: Assertion from experience; no data.
- **Confidence**: anecdotal
- **Quote**: "When the loop keeps failing, the root cause is almost always missing plumbing, not the agents."
- **Our assessment**: Plausible and consistent with harness-engineering literature; "almost always" is unquantified. Specifics: QA agent needs "one command that starts the whole stack reproducibly" and layered feedback (linting, unit, integration, end-to-end tests, ordered by cost).

### Claim 8: Separate the implementing agent from a QA agent because agents are biased toward their own work
- **Evidence**: Author's design plus a quoted Osmani line.
- **Confidence**: emerging
- **Quote**: "As agents tend to have a positive bias towards their own work, the split between the software engineer and QA agents matters."
- **Our assessment**: Widely repeated generator/evaluator split; no measurement given here.

### Claim 9: Spend the strongest model on brainstorming and planning; a weak plan makes cheaper executors cost more (tokens × price, not model tier)
- **Evidence**: One anecdote from the author's own observation (no numbers).
- **Confidence**: anecdotal
- **Quote**: "With a weak plan, I’ve watched Sonnet on high reasoning out-cost Opus on the same task: The smaller model needs more attempts to reach the same goal."
- **Our assessment**: Interesting cost claim but unquantified; the mechanism (retries erase price gap) is plausible. Model names in the article (Fable/Opus/Sonnet) reflect the author's tier mapping.

### Claim 10: Parallelism is limited because features usually build on one another; the author parallelizes only with local agents in worktrees and has never needed 24/7 remote agents
- **Evidence**: Author's solo experience.
- **Confidence**: anecdotal
- **Quote**: "I don’t understand who the people shipping 100 features in parallel are."
- **Our assessment**: Honest limit on generality (solo, project-dependent); contrasts with big-team/remote-swarm narratives rather than refuting them.

### Claim 11: Start small and automate the biggest bottleneck first; a big team can justify more automation but must earn it
- **Evidence**: Prescriptive advice following the Squid failure.
- **Confidence**: anecdotal
- **Quote**: "start small, start by automating the most time-consuming bottlenecks, and add complexity gradually as people get comfortable with the system."
- **Our assessment**: Sensible incremental-adoption rule; echoed by the Zach Lloyd advice to build "the smallest loop" for one annoying task.

### Claim 12: Build vs. buy follows a U-shape — small teams build on a harness with skills/agents; buy once unsupervised engineers run agents (observability, tracing, cost tracking); build again at very large scale
- **Evidence**: Author's reasoning; cites Warp's Oz, Factory.ai, and OpenAI's Codex-built product report.
- **Confidence**: anecdotal
- **Quote**: "You cross the buy line the moment engineers you don’t personally supervise run agents."
- **Our assessment**: Useful heuristic; vendors cited (Factory.ai, Warp) have commercial interest, though the author's reasoning is framed independently.

### Claim 13: The factory is mostly about processes, not tools; "loop engineering" and "graph engineering" labels are largely marketing
- **Evidence**: Author opinion.
- **Confidence**: anecdotal
- **Quote**: "the factory is mostly about processes, not tools: A factory that doesn’t fit how your team already works adds friction, never gets adopted, and ends up useless."
- **Our assessment**: Opinion, but notable because it disputes the "graph engineering" vocabulary while the author himself uses loop/graph for his command structure.

### Claim 14: Fully autonomous factories are not yet real; planning remains the persistent bottleneck
- **Evidence**: Author's observation after continually automating his own factory.
- **Confidence**: anecdotal
- **Quote**: "Usually, when someone claims they’ve cracked the software factory problem, they either haven’t tested the idea enough or are trying to sell it to you."
- **Our assessment**: Sober calibration; the planning-as-bottleneck observation ("I keep automating mine, and the bottleneck stubbornly stays at planning.") is a single-user result.

## Concrete Artifacts

```
Stages (Iusztin, "Inside a software factory"):
What to build:      triage/intake -> brainstorming -> planning (tickets + ADR log + glossary)
Building/checking:  implementing (SWE agent + QA agent loop) -> review -> review-CI -> release
Self-improving:     monitor/incident response -> back into triage
Orthogonal:         context layer (e.g., LLM Wiki)

Review (three steps, per article): (1) product/architecture vs ticket and ADR,
(2) code quality / AI slop, (3) CI/CD. "At every step, any failure auto-creates
a task picked up by the software agent."

Command design (Squid): granular commands (grill plan, implement one task,
review one step) + optional end-to-end chain (e.g., /plan, /implement-review-all)
```

## Cross-References

- **Corroborates**: `blog-latentspace-aiewf-loops-software-factories-dispatch.md` Claim 6 (Tížková's definition of a software factory, quoted by this article) and Claim 8 (Lloyd: choosing which stages and human-in-the-loop points to automate — matches the author's "start small" rule). `blog-addyosmani-software-factories-light-dark.md` Claim 6 (a lit factory moves human judgment upstream) and Claim 5 (autonomy limited by what can be cheaply verified — compatible with the "missing plumbing / feedback layers" claim). `blog-pragmaticengineer-orosz-openai-software-factory.md` Claim 14 (OpenAI's staged pipeline) — this article adopts "Humans steer. Agents execute." from OpenAI's harness-engineering report (see also `blog-openai-harness-engineering-codex-million-lines.md`).
- **Contradicts**: None filed. Mild tension only: the OpenAI note (Claim 11) describes pushing review further toward agents, while this article keeps a human final PR check; this is a scope/context difference (solo vs. large org), not a contradiction.
- **Extends**: `blog-addyosmani-software-factories-light-dark.md` Claim 9 (explicit control-flow graphs) — Iusztin supplies a concrete failure story motivating granular commands beneath an optional graph.
- **Novel**: A first-person failure report of an over-built factory with specific symptoms (cannot debug/halt/redirect); the dual-interface design rule (granular commands + optional end-to-end chain); the claim that weak plans make cheaper models more expensive overall; the U-shaped build/buy heuristic.

## Guide Impact

- **software-factories (guide/software-factories.md)**: Add a failure-mode paragraph: monolithic end-to-end pipelines that cannot be halted, debugged or redirected force whole-run discards; recommend granular commands plus an optional chained command, with halt/redirect as a requirement (anecdotal, single practitioner).
- **software-factories**: Add "missing plumbing" diagnosis — one-command stack startup and layered lint/unit/integration/e2e feedback before blaming agents.
- **software-factories**: Cite the stage ownership model (human at brainstorm/plan and final PR check; agents in implement/review/release) as one practitioner's framing, alongside OpenAI and Osmani, labelled anecdotal.

## Extraction Notes

- Read the full page (fetched raw HTML and stripped markup); quotes are copied from that text. The article is a Stack Overflow republication of an O'Reilly Radar piece; I did not follow the linked Decoding AI articles or X posts.
- The issue body's figures came from the review; none were relied upon. The article gives no numerical results of its own; the "~1M lines / ~1,500 PRs" figures are cited from OpenAI.
- Quotes with curly apostrophes keep the source's typography.
