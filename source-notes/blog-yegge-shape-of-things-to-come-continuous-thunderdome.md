---
source_url: https://yegge.ai/essays/the-shape-of-things-to-come/
source_type: blog-post
title: "The Shape of Things to Come, Part 1: The Continuous Thunderdome"
author: Steve Yegge
date_published: 2026-08
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: anecdotal
issue: "#5232"
---

# The Shape of Things to Come, Part 1: The Continuous Thunderdome

> Yegge's primary-source account of why Gas Town died, why he now builds only bespoke "chemically bonded" harnesses (Wheelhouse), and how a >100-deep bisecting merge queue forced him to replace CI/CD with "Land Rush" megabatches plus swarm diagnosis.

## Source Context

- **Type**: blog-post (long-form essay, dated "August 2026" on the page; one inline update dated Aug 5th)
- **Author credibility**: Steve Yegge, long-time engineer, author of Beads and Gas Town, now consulting for enterprises on agent orchestration. Runs a solo, very high-volume agentic workflow on his 30-year-old MMO, Wyvern. All figures are self-reported; no logs or dashboards are shown (screenshots only).
- **Scope**: Single-practitioner experience (one developer, one application, a game). Covers loops/graphs with Beads, the Wheelhouse harness (crew/fleet/role agents), production role agents, project "brain" organization, human code review, CI/CD merge-queue collapse, and "Wish Factory". Part 2 (model welfare) is a separate essay and not covered. The essay is explicitly predictive ("I'm operating about 12 months in the future") — predictions are opinion, not measured results.

## Extracted Claims

### Claim 1: Reusable harnesses are a dead end; harnesses must be bespoke and "chemically bonded" into the application
- **Evidence**: Author's own experience: Gas Town was meant to be reusable but was only used to build itself; Wheelhouse is closed-source and built for one application. No comparative data.
- **Confidence**: anecdotal
- **Quote**: "Harnesses need to be part of your application, chemically bonded in. You won't have any luck with someone else's "reusable" harness framework. You don't need it."
- **Our assessment**: A strong claim from one builder who also sells consulting; it conflicts in spirit with harness-framework and shared-orchestrator advice, but is partly self-undermined: he reports Wheelhouse converging on the same shape as Gas Town and teaches the pattern to companies who then build their own. Better read as "adopt the pattern, own the code" than "frameworks are useless". Treat as a contested position, not settled.

### Claim 2: Gas Town was only ever used to build itself
- **Evidence**: Author's first-person statement.
- **Confidence**: anecdotal
- **Quote**: "Gas Town was intended to be reusable, but I only ever wound up using it to build itself."
- **Our assessment**: Credible as a first-person admission and a cautionary signal for orchestrator-as-product projects (the tool absorbs the effort meant for the product). Corroborates the AINews summary, now with the primary text.

### Claim 3: Gas Town collapsed with Opus 4.7 because of the "just two more things" tic; it also had other, unspecified problems
- **Evidence**: Author observation of model-version change (4.6 good, 4.7 bad). No transcripts, rates or controls; "other problems" not enumerated.
- **Confidence**: anecdotal
- **Quote**: "With 4.7 we saw the introduction of the "just two more things" tic, which prevented Opus from ever converging on being ready to do real work—it always wanted to fiddle with Gas Town itself."
- **Our assessment**: Useful as a failure pattern (model never converges to "ready"; keeps self-modifying orchestration code), but single-source and model-version specific. The essay's own caveat — "It had other problems, too, but 4.7 was the final straw." — means the model tic is not the sole root cause. Note also he says Gas Town "wasn't really a 'loop'... It was more like a chariot, with you driving" and "took too much elbow grease to keep it running."

### Claim 4: A bisecting batched merge queue collapses at agentic commit rates (queue >100, bisection loops, no forward progress)
- **Evidence**: Concrete numbers from his own fleet: ~175 "real" commits/day (up to 250), ~30 min build gate, 40+ agents around the clock, MQ passing 100 MRs after a couple of days. Arithmetic example: 100 commits/day × 30-min builds = 50 hours serial; batches of 10 give 10x savings but bisection adds hours.
- **Confidence**: anecdotal (numbers) / settled (the underlying queueing arithmetic)
- **Quote**: "So with 40+ agents around the clock, my MQ was growing without bound, shooting right past 100 MRs in the queue after a couple of days of crew dumping beads on the fleet. We would get caught up in bisection loops and nothing would make forward progress."
- **Our assessment**: The arithmetic is sound and the failure mode is plausible. The Marshal agent "kept tinkering with batch sizes and bisection methods" while the human intuited the approach was wrong — an example of agents optimizing within a bad frame. Numbers are self-reported.

### Claim 5: "Land Rush" — when the MQ hits 100, abandon bisection, land a megabatch, then fix red main by swarm diagnosis
- **Evidence**: ~1 week of daily use; "several very large batches of 120 to 150 commits" cleared; a 166-deep MQ observed at time of writing. Fable ran experiments over a couple of days showing agents diagnose red-main faster than bisection resolves it (data not shown).
- **Confidence**: emerging
- **Quote**: "whenever the MQ hits 100, we abandon the bisection and just smash it all in with a megabatch. And then we do swarm diagnosis (not bisection) to fix it."
- **Our assessment**: A concrete, testable policy (threshold 100, megabatch 120–150, swarm diagnosis). Evidence is one week and one codebase, with no data on red-main duration, defect escape, or cost of swarm diagnosis. Safe only where main-is-red is tolerable (game with a release branch, per Claim 6); not evidence for regulated or always-deployable trunks.

### Claim 6: The game industry's "Game DevOps" already works this way (blast to main, cut a release branch, fix on branch, propagate to main)
- **Evidence**: Second-hand anecdote from one senior dev at a London SaaS client who previously worked in games; a reference to Perforce game-dev material claiming HEAD is never stable at AAA scale.
- **Confidence**: anecdotal
- **Quote**: "Game DevOps is exactly the Land Rush solution that Fable and I designed."
- **Our assessment**: Interesting external analogue, but one anecdote and unlinked literature. Also shows the pattern's precondition: a release-branch stabilization step, which Land Rush as described does not detail.

### Claim 7: CI/CD falls to the pigeonhole principle once agents multiply commit rate while build time stays fixed
- **Evidence**: Argument by arithmetic; no measurements beyond Yegge's own fleet.
- **Confidence**: emerging
- **Quote**: "Once your commit rate outruns your build slots, one commit per green build becomes mathematically impossible."
- **Our assessment**: True as stated for a single serial lane; he concedes "You can play tricks with more lanes". The leap to "the only real choice" is a prediction, not shown.

### Claim 8: Human code review is "not yet" dead but will be by next year; replace with many rounds of agentic review
- **Evidence**: Opinion plus SOC 2 reasoning (human approval is baked into audited change-management controls); claims Fable is "the only reasonably trustworthy model in existence today" and expensive.
- **Confidence**: anecdotal
- **Quote**: "in the short term, yes, keep reviewing agent code."
- **Our assessment**: Note the hedge — he advises keeping human review now. The prediction (gone within a year) is unsupported by data and contradicts cautionary notes in the corpus (see Cross-References). His own pipeline relies on a model-review gate: "Fable design, Opus implementation, Fable review."

### Claim 9: Wheelhouse's core is a producer/consumer split (crew produces designed beads, fleet consumes), with model tiering and mandatory strong-model review
- **Evidence**: Described setup: 18 named crew agents (Fable), a fleet of Opus 5 agents managed by "the Marshal", a "Seneschal" concierge; 700+ bead backlog deliberately kept so work runs all night; claimed that 18 crew is an equilibrium where more "overwhelms the fleet".
- **Confidence**: anecdotal
- **Quote**: "Every implementation bead goes through this lifecycle: Fable design, Opus implementation, Fable review."
- **Our assessment**: A clear, reproducible pattern (strong model plans and reviews, cheaper model implements; keep producer/consumer balanced and a deep backlog). Throughput and quality claims are unmeasured.

### Claim 10: Harness maintenance is a roughly constant ~20–25% of project effort
- **Evidence**: Author's estimate after ~6 weeks; he guesses it is constant over a harness's life.
- **Confidence**: anecdotal
- **Quote**: "working on Wheelhouse itself occupies about 20-25% of all my Wyvern work."
- **Our assessment**: Rare quantified "harness tax" figure, but a single data point over six weeks with a self-described guess about constancy. Relevant counterweight to the "bespoke is cheap" framing in Claim 1.

### Claim 11: Unattended role agents need heavy non-model wiring: "crons watch, models act"
- **Evidence**: About 45 launchd/systemd units across a Mac mini and a GCP VM wake agents when judgment is needed; roles include SRE, deploy monitor, abuse monitor, intake, QA, patch notes.
- **Confidence**: anecdotal
- **Quote**: "The rule is: crons watch, models act."
- **Our assessment**: Sound, cheap design rule (deterministic detection, model only for judgment). Most role agents are Sonnet/Opus, with Fable reserved for building — a cost-tiering datapoint.

### Claim 12: Token economics — ~$87k/month API-equivalent (~69B tokens in July, 96% cache hits) funded by rotating across Max accounts
- **Evidence**: Self-reported: ~30x list-price multiple on $200 Max accounts, ~$2,800/month out of pocket, 13 accounts in rotation, Codex workers as fallback. He cautions that this is likely a violation for a multi-person company and recommends API billing there.
- **Confidence**: anecdotal
- **Quote**: "my Wyvern development has been burning the equivalent of $87k/month of API token burn, or about 69 billion tokens in July (96% cache hits, fortunately)."
- **Our assessment**: Useful scale reference for a heavy solo user, but the economics depend on subscription arbitrage that vendors may restrict; not generalizable to teams. Also see Claim 13's "Beads overhead".

### Claim 13: Beads is the key primitive for long-running orchestration but carries real operational overhead
- **Evidence**: Beads DB on shared Dolt (GCS-backed) strained at ~12,000 git commits/day; agents burn tokens invisibly keeping beads synced, repaired and backed up. Author is a Beads creator/co-maintainer (conflict of interest).
- **Confidence**: anecdotal
- **Quote**: "So Beads comes with some operational overhead: agents burn tokens invisibly, keeping your beads synced, repaired, backed up, etc."
- **Our assessment**: Strong promotion ("There is nothing else like it") from the tool's author; treat endorsement skeptically, but the overhead admission is a credible cost signal.

### Claim 14: Knowledge should be stratified across stores with different lifetimes and load paths
- **Evidence**: A table in the essay (brain/, doc/, Beads issues, `bd remember`, `.claude/skills/`); ~100 markdown brain files and ~30 skills accrued in six weeks; he asks Fable to write a skill whenever it did lots of research before a task.
- **Confidence**: anecdotal
- **Quote**: "But you can't usually boot from beads; that's what the brain is for."
- **Our assessment**: Practical taxonomy. His claim that public skills "enter the training data for new models and become irrelevant over time" is unsupported speculation.

### Claim 15: Wish Factory — agents that accept issues (not PRs) from admins and eventually players and implement them automatically
- **Evidence**: His Sage agent takes admin reports in-game and records beads; player-facing version has "more guardrails, reviews, and triage"; limited to quality-of-life items that do not affect balance. Credits Guy Podjarny / Tessl for the idea.
- **Confidence**: anecdotal
- **Quote**: "It doesn't accept PRs, only GHIs. It then implements them for you."
- **Our assessment**: Notable scoping control (only non-balance-affecting fixes auto-granted). No incident or quality data.

### Claim 16: He runs without sandboxing or MCP, betting on "structural trust" over sandboxes
- **Evidence**: Self-description; hedged ("Maybe I'm wrong on this one, though.").
- **Confidence**: anecdotal
- **Quote**: "I don't use any sandboxing. I don't use MCP."
- **Our assessment**: A solo developer on his own game; not transferable to enterprise risk models. Include only as a stated dissent.

## Concrete Artifacts

```
Wheelhouse roles (Yegge, "Wheelhouse: Gas Town Redux" / "Role Agents" sections)
- crew (18 named agents, all Fable): work producers; designs -> beads plans
  - special: the Marshal (runs the fleet; "the new Witness"),
             the Seneschal (concierge; "the new Mayor")
- fleet (Opus 5 agents, named for authors): work consumers, own repo clones,
  managed by the Marshal
- role agents with standing orders: Gargoyle (SRE), Drawbridge (deploy-red monitor),
  Warden (abuse), Scryer (intake), Sheriff, Envoy, Sage, Wanderer (QA), Herald, ...
- bead lifecycle: Fable design -> Opus implementation -> Fable review
- ~45 launchd/systemd units: "crons watch, models act"
```

```
Land Rush merge policy (Yegge, "The Thunderdome")
  trigger: merge queue depth reaches 100
  action:  abandon bisection; land the whole queue as a megabatch onto main
  repair:  swarm diagnosis of red main (not bisection); fix and roll forward
  reported: batches of 120-150 commits cleared; 166-deep MQ at time of writing
  context: ~175 real commits/day (up to 250), ~30 min build gate, 40+ agents
```

```
Knowledge stores (Yegge's table, condensed)
brain/            strategy, decisions-and-why, playbooks, post-mortems; pulled on demand
doc/              how system X works; pulled by whoever works on X
Beads issues      units of work; loaded only by the claimant
bd remember       <=1-paragraph operational facts; pushed into every session via bd prime
.claude/skills/   recurring-task procedures; auto-loaded on task match
```

## Cross-References

- **Corroborates**:
  - `blog-simonwillison-yegge-gastown-opus47.md` Claims 1, 2, 7, 8, 9, 11 — that note quotes the same essay; this note is the primary source and adds the full context (the "other problems" caveat, the bisection numbers, the 20–25% harness tax).
  - `blog-latentspace-ainews-reality-checks-gas-town-astra-cost.md` Claim 1 (Yegge shut down Gas Town after only ever building Gas Town itself) — the essay's own wording confirms the substance, though the essay says Gas Town "effectively burned down" after Opus 4.7 rather than describing a deliberate shutdown.
- **Contradicts**:
  - `blog-latentspace-ainews-reality-checks-gas-town-astra-cost.md` Claim 7 (a commenter warns that removing human code review is risky) opposes Yegge's prediction in Claim 8 above. This is an opinion-vs-opinion disagreement without measured evidence on either side, and Yegge himself hedges for the short term, so no contradiction issue was filed.
  - Mild tension with `blog-latentspace-ainews-reality-checks-gas-town-astra-cost.md` Claim 6 (deep multi-agent trees mostly unjustified today) versus Yegge's 18 crew + fleet + ~15 role agents; Yegge reports success only anecdotally.
- **Extends**: `blog-maggieappleton-gastown-agent-patterns.md` (Gas Town patterns) — shows what happened to those patterns afterward and the rebuilt equivalents (crew/fleet/Marshal/Seneschal vs Mayor/Witness/polecats).
- **Novel**: (a) the "chemically bonded", no-reusable-harness thesis in the author's own words; (b) the ~100-deep bisecting-MQ failure with concrete commit rates and the Land Rush megabatch + swarm-diagnosis policy; (c) the ~20–25% harness-maintenance share; (d) the "Game DevOps" analogue; (e) the knowledge-store lifecycle table.

## Guide Impact

- **harness chapter** (`guide/harness.md`): Add Yegge as a dissenting voice on reusable harnesses (Claim 1), paired with the Claim 2/3 failure account (Gas Town self-absorption, model tic) and the 20–25% maintenance figure (Claim 10); flag as single-practitioner anecdote.
- **multi-agent chapter** (`guide/multi-agent.md`): Add the producer/consumer crew-fleet pattern, model tiering (strong model designs and reviews, cheaper implements), and the "crons watch, models act" rule (Claims 9, 11); cite the "just two more things" failure as a convergence failure mode of agents that self-modify the orchestrator.
- **software-factories chapter** (`guide/software-factories.md`): Add the merge-queue failure and Land Rush policy (Claims 4–7) with its preconditions (main may be red; release-branch stabilization) and the caveat of no defect-escape data; add the Wish Factory scoping rule (Claim 15).

## Extraction Notes

- Fetched the full page (HTML saved and converted to text; read end to end). No sub-pages followed; Part 2 (model welfare) is not yet part of the corpus and was not read.
- Figures in the issue body were re-verified against the essay: $87k/month, 69B tokens, 96% cache hits, ~$2,800/month, 12 extra Max accounts, MQ >100 and 166-deep, megabatches of 120–150 commits all appear in the source.
- The Willison note (#2616) already covers a portion of this essay via a quoted excerpt; claim numbers cited above were checked against that note's headings.
- All numbers are self-reported by a vendor-adjacent author (Beads maintainer, consultant); confidence is capped at anecdotal.
