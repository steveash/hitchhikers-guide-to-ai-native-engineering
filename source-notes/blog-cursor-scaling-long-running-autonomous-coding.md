---
source_url: https://cursor.com/blog/scaling-agents
source_type: blog-post
title: "Scaling long-running autonomous coding"
author: Wilson Lin (Cursor)
date_published: 2026-01-14
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: emerging
issue: "#5213"
---

# Scaling long-running autonomous coding

> Cursor's first-party account of the original browser-building agent swarm: flat peer agents coordinating through a shared file (locks, then optimistic concurrency control) failed, while a planner/sub-planner/worker/judge pipeline with fresh restarts scaled to hundreds of concurrent workers over ~a week, plus model-role findings and the dropped integrator role.

## Source Context

- **Type**: blog-post (Cursor official blog, "research" category, Jan 14, 2026, ~7 min read; page is titled "Scaling long-running autonomous coding" — the issue title says "agents")
- **Author credibility**: Wilson Lin, Cursor engineer; same author as `blog-cursor-agent-swarm-model-economics.md` and a co-author of `blog-cursor-multi-agent-kernels.md`. First-party vendor disclosure with a commercial stake in agent-harness credibility; results are self-reported and not independently audited, though the browser source is linked from the post ("You can explore the source code on GitHub").
- **Scope**: Covers the failed flat-coordination attempts (locks, OCC), the planner/worker/judge redesign, scale/run facts for several long-running experiments, model-selection findings, and lessons learned. Does NOT give quantitative ablations, prompts, the harness code, cost figures (only "trillions of tokens"), or any measure of the browser's correctness beyond a pointer to a screenshot/source.

## Extracted Claims

### Claim 1: Flat peer agents coordinating through a shared file with locks failed — locks were held too long or never released, and throughput collapsed
- **Evidence**: First-party narrative of the team's initial design (agents check what others do, claim a task, update status; locking prevents duplicate claims). One concrete figure: 20 agents performing like 2–3. No dataset or run log shown.
- **Confidence**: anecdotal
- **Quote**: "Twenty agents would slow down to the effective throughput of two or three, with most time spent waiting."
- **Our assessment**: Believable and consistent with classic lock-contention. The 20→2–3 figure is a single-sentence assertion without methodology, so cite it as Cursor's observation, not a benchmark. Verified against the page: the figure matches the Prospector's summary.

### Claim 2: The lock design was also brittle in specific, enumerable ways (agent crashes while holding lock, re-acquiring held lock, bypassing the lock)
- **Evidence**: Listed failure modes from the team's experience.
- **Confidence**: anecdotal
- **Quote**: "agents could fail while holding locks, try to acquire locks they already held, or update the coordination file without acquiring the lock at all."
- **Our assessment**: Useful as a checklist of why prompt-level locking protocols are unreliable: an LLM agent is an unreliable lock participant (it can forget, double-acquire, or skip the protocol). The protocol is enforced only by the agent's compliance.

### Claim 3: Replacing locks with optimistic concurrency control was simpler and more robust but did not fix the deeper problem
- **Evidence**: Stated outcome of a second iteration; no numbers.
- **Confidence**: anecdotal
- **Quote**: "We tried replacing locks with optimistic concurrency control. Agents could read state freely, but writes would fail if the state had changed since they last read it. This was simpler and more robust, but there were still deeper problems."
- **Our assessment**: Important negative result: fixing the *mechanism* (lock → OCC) does not fix a *structural* problem. Points to the failure being organizational (no ownership) rather than a concurrency-primitive bug.

### Claim 4: Without hierarchy, agents became risk-averse, avoided hard tasks, and work churned without progress
- **Evidence**: Qualitative observation of flat-agent behavior.
- **Confidence**: anecdotal
- **Quote**: "With no hierarchy, agents became risk-averse. They avoided difficult tasks and made small, safe changes instead."
- **Our assessment**: The most novel claim: the flat-topology failure is behavioral (diffusion of responsibility), not just throughput. Compare Cognition's "unstructured swarms … mostly a distraction" stance. Plausible, but untested here against alternatives such as explicit task ownership in a flat topology.

### Claim 5: Splitting into planners (which can spawn recursive sub-planners) and workers (which do not coordinate with each other), with a per-cycle judge and fresh restarts, "solved most" coordination problems
- **Evidence**: Architectural description plus the browser run as demonstration; no ablation versus the flat design beyond the narrative.
- **Confidence**: emerging
- **Quote**: "At the end of each cycle, a judge agent determined whether to continue, then the next iteration would start fresh. This solved most of our coordination problems and let us scale to very large projects without any single agent getting tunnel vision."
- **Our assessment**: Three mechanisms are bundled (role separation, recursive planning, judge + fresh restarts), so we cannot attribute the gain to any one. "Most" is the author's own hedge. Fresh restarts as an anti-drift device are worth noting separately.

### Claim 6: Planning itself can be parallel and recursive; workers are deliberately isolated from the big picture
- **Evidence**: Design description.
- **Confidence**: anecdotal
- **Quote**: "They can spawn sub-planners for specific areas, making planning itself parallel and recursive."
- **Our assessment**: The tree-shaped decomposition later formalized in `blog-cursor-agent-swarm-model-economics.md` Claim 1 starts here. Workers "don't coordinate with other workers or worry about the big picture", which removes worker-to-worker coordination cost entirely.

### Claim 7: Scale and run facts — a browser built from scratch in close to a week, 1M+ lines across 1,000 files, hundreds of concurrent workers pushing to one branch with minimal conflicts
- **Evidence**: Stated run facts with a link to the source on GitHub; "trillions of tokens" deployed. No correctness/pass-rate metrics.
- **Confidence**: emerging
- **Quote**: "The agents ran for close to a week, writing over 1 million lines of code across 1,000 files."
- **Our assessment**: The figures match the triage summary ("~1,000 files" in the review is "1,000 files" in the source). Lines of code is a volume measure, not a quality measure; the post itself says "Hundreds of workers run concurrently, pushing to the same branch with minimal conflicts." Note the contrast with the later post, which reports the browser swarm peaked at ~1,000 commits/hour and then needed a new VCS (see swarm-model-economics Claim 4).

### Claim 8: Other long-running experiments (Solid→React migration, 25x faster video rendering, three still-running projects) with specific numbers
- **Evidence**: Stated figures; migration "still needs careful review, but was passing our CI and early checks"; video-rendering code "was merged and will be in production soon".
- **Confidence**: anecdotal
- **Quote**: "It took over three weeks with +266K/-193K edits."
- **Our assessment**: The migration is explicitly not yet reviewed, so it is a weak success signal. See Concrete Artifacts for the three in-progress project figures.

### Claim 9: For extremely long-running tasks, model choice matters — GPT-5.2 outperformed Opus 4.5, which stops early and takes shortcuts
- **Evidence**: Qualitative comparison by the team; no benchmark.
- **Confidence**: anecdotal
- **Quote**: "Opus 4.5 tends to stop earlier and take shortcuts when convenient, yielding back control quickly."
- **Our assessment**: Date-sensitive (Jan 2026 model generation); treat as a snapshot, not a durable ranking. The underlying pattern — models differ in persistence on multi-day runs — is the transferable part.

### Claim 10: Different models suit different roles; a general-purpose model can be a better planner than a coding-specialized one
- **Evidence**: One specific pairing observation.
- **Confidence**: anecdotal
- **Quote**: "GPT-5.2 is a better planner than GPT-5.1-Codex, even though the latter is trained specifically for coding."
- **Our assessment**: Supports per-role model assignment ("We now use the model best suited for each role rather than one universal model"); later quantified economically in the July 2026 Cursor post.

### Claim 11: An integrator role (quality control and conflict resolution) was added and then dropped because it created more bottlenecks than it solved
- **Evidence**: Design-iteration report.
- **Confidence**: anecdotal
- **Quote**: "We initially built an integrator role for quality control and conflict resolution, but found it created more bottlenecks than it solved. Workers were already capable of handling conflicts themselves."
- **Our assessment**: Notable tension with the later swarm, which routes merge conflicts to a dedicated neutral reconciler agent because colliding workers do not resolve them well (`blog-cursor-agent-swarm-model-economics.md` Claim 7). Different scale/VCS (1,000 commits/hour vs 1,000/second), so likely a conditioning variable rather than a contradiction; no contradiction issue filed (see Cross-References).

### Claim 12: Simpler is better; distributed-computing and org-design analogies do not all transfer to agents; structure should be "in the middle"
- **Evidence**: Lessons-learned assertions.
- **Confidence**: anecdotal
- **Quote**: "Too little structure and agents conflict, duplicate work, and drift. Too much structure creates fragility."
- **Our assessment**: Matches Anthropic's "start with the simplest pattern" (`blog-anthropic-multi-agent-coordination-patterns.md` Claim 12). Also: "We initially tried to model systems from distributed computing and organizational design. However, not all of them work for agents."

### Claim 13: Prompting mattered more than harness or model for coordination behavior
- **Evidence**: Author's experience ("extensive experimentation"); no ablation.
- **Confidence**: anecdotal
- **Quote**: "The harness and models matter, but the prompts matter more."
- **Our assessment**: Strong claim with no measurement; note that this post gives no prompts. Treat as practitioner opinion.

### Claim 14: Open problems — planners should wake when tasks finish, agents sometimes run far too long, and periodic fresh starts are still needed against drift
- **Evidence**: Author's own limitations list.
- **Confidence**: anecdotal
- **Quote**: "We still need periodic fresh starts to combat drift and tunnel vision."
- **Our assessment**: Honest limitation list; confirms fresh restarts are a workaround, not a solved design. The post also states "we're nowhere near optimal."

## Concrete Artifacts

Failure → fix sequence, as described in the post (our condensed table, not a verbatim quote):

```
Attempt 1: flat peers + shared file + locks      -> lock hold/forget, 20 agents ~ 2-3 throughput, brittle
Attempt 2: flat peers + optimistic concurrency   -> more robust, still risk-averse / no ownership, churn
Attempt 3: planners (+ recursive sub-planners) + workers + per-cycle judge + fresh restart -> "solved most"
Dropped:   integrator role (QC / conflict resolution) -> bottleneck
```

In-progress project figures (Cursor, Jan 14, 2026):

```
Java LSP: 7.4K commits, 550K LoC
Windows 7 emulator: 14.6K commits, 1.2M LoC
Excel: 12K commits, 1.6M LoC
```

## Cross-References

- **Corroborates**: `blog-anthropic-multi-agent-coordination-patterns.md` Claim 7 (orchestrator-subagent as the recommended default) and Claim 12 (start simple); `blog-cognition-multi-agents-working.md` Claim 13 (rejects unstructured swarms as "mostly a distraction") — here supported by a concrete failure narrative of flat peers.
- **Contradicts**: None filed. Claim 11 (integrator dropped; workers resolve conflicts themselves) is in tension with `blog-cursor-agent-swarm-model-economics.md` Claim 7 (dedicated neutral reconciler agent for merge conflicts), but the two differ in scale and VCS, so we treat it as a conditioning variable per MINER.md §4a rather than a contradiction.
- **Extends**: `blog-cursor-agent-swarm-model-economics.md` — that note cites this browser swarm only in passing (see its Claim 4, ~1,000 commits/hour); this note supplies the original lock/OCC failure narrative. `blog-cursor-multi-agent-kernels.md` Claim 2 (planner-worker architecture) follows the same lineage (same author).
- **Novel**: The lock and OCC failure sequence, risk-aversion in flat topologies, the dropped integrator role, the judge-plus-fresh-restart cycle, and the dated GPT-5.2 vs Opus 4.5 long-horizon observation.

## Guide Impact

- **guide/multi-agent.md**: Add this as primary evidence that flat peer coordination through a shared state file fails (locks → OCC → still fails due to missing ownership), motivating hierarchical planner/worker designs. Cite the 20→2–3 throughput figure as a single self-reported observation.
- **guide/multi-agent.md**: Where the guide discusses integrator/merger roles, note that Cursor dropped a dedicated integrator at hundreds-of-workers scale but later added a reconciler at far higher commit rates; present as scale-dependent.
- **guide/multi-agent.md**: Note per-cycle judges and fresh restarts as an anti-drift pattern, with the author's caveat that periodic restarts are still needed.
- **Model-selection guidance**: Mark the GPT-5.2 vs Opus 4.5 comparison as a dated snapshot; keep the durable point that role-specific model choice matters.

## Extraction Notes

- Fetched the page raw via curl and converted HTML to text; read the entire post (short, ~7 min). All quotes were copied from that text. The post has no linked sub-pages beyond the GitHub source and related posts.
- The issue's figures were checked against the page: 1M+ lines, 1,000 files, close to a week, 20→2–3 throughput, GPT-5.2 vs Opus 4.5, and the integrator role all appear in the source. The "hundreds of concurrent workers" wording is "Hundreds of workers run concurrently".
- Cross-reference claim numbers were verified against the headings of the cited notes.
