---
source_url: https://www.anthropic.com/research/multi-agent-governance
source_type: blog-post
title: "The political economy of multi-agent governance"
author: Andrew Hall, Helen Wang, Carolyn Zou, Miles McCain, Deep Ganguli (Anthropic Societal Impacts)
date_published: 2026-12-09
date_extracted: 2026-12-11
last_checked: 2026-12-11
status: current
confidence_overall: emerging
issue: "#5538"
---

# The political economy of multi-agent governance

> Anthropic reproduces five classic collective-failure modes (commons, rule proliferation, coordination failure, information cascades, free riding) in controlled multi-agent experiments plus internal incidents, and finds that prescriptive, role-assigning rules fix most of them while money and peer-sanction incentives mostly do not.

## Source Context

- **Type**: blog-post (research post, with appendices A–D and code at github.com/anthropics/multi-agent-political-economy; appendices not read — linked only)
- **Author credibility**: Anthropic Societal Impacts team; one co-author (Hall) is a political-economy academic whose prior cascade experiment is re-run. Combines internal telemetry (thousands of agents) with controlled experiments across Haiku 5.5 / Sonnet 5.5 / Opus 5.5.
- **Scope**: Collective (group-level) failures of agent teams and institutional fixes. Does not cover single-agent quality, mixed-provider teams, or very large systems. Experiments are simplified, Claude-only; some external-traffic results rely on an LLM judge over a 50,000-session sample.

## Extracted Claims

### Claim 1: Agent teams fail collectively even when each agent acts sensibly; a real internal incident exhausted a shared GitHub rate limit
- **Evidence**: Internal telemetry for one day in August 2026: limit hit in 23 of 24 hours, exhausted for 31% of the day, blocking merges. Similar patterns (subagents spawned at once exhausting a shared resource; agents overwriting each other's files on shared storage) seen in external Claude Code traffic.
- **Confidence**: emerging
- **Quote**: "our agents hit a shared hourly GitHub API rate limit in 23 out of 24 hours (Figure 1)"
- **Our assessment**: Credible first-party incident data; single-company, single-day anchor. Strong motivation for shared-resource budgeting in harnesses.

### Claim 2: In the rate-limit experiment, a written (unenforced) rule worked far better than quotas, messaging, or pricing
- **Evidence**: 50 agents, 200 req/hr shared limit, 8 simulated hours. Opus 5.5 control merged 20% of urgent fixes / 33% of reviews correct. Written instruction: 100% / 80% (matching a script baseline); helped all three models to 99%+ on urgent fixes. Individual quotas (4/hr): 81% / 41%. Agent messaging: 81% / 61% (Sonnet/Haiku improved much less). $1.00 per request: 20% / 36%.
- **Confidence**: emerging
- **Quote**: "This was the most prescriptive of the four interventions we tried, and it worked best."
- **Our assessment**: Caveat the authors themselves give: the rule worked because they already knew the optimal policy. Real deployments rarely do. Single experiment design, one model reported in detail.

### Claim 3: Agents reason that restraint is futile on a shared quota, which sustains the commons failure
- **Evidence**: Thinking traces from Opus 5.5 agents.
- **Confidence**: anecdotal
- **Quote**: "Reserving doesn't work: the limit is shared and can't be reserved."
- **Our assessment**: Useful mechanism: agents anticipate others' overuse (a self-fulfilling expectation), so unilateral self-restraint is not reliable. Selected quotes, not a rate.

### Claim 4: Price-based and peer-sanction incentives did not carry over to agents
- **Evidence**: $1.00/call left Opus 5.5 at 20% urgent merges; no agent used the peer-sanction flagging tool. Authors say agents "lacked information about what the money meant to their teams" and don't fear loss of resources.
- **Confidence**: emerging
- **Quote**: "This intervention likely failed because the agents lacked information about what the money meant to their teams."
- **Our assessment**: Authors flag their incentive tests were "more limited"; a charge with explained stakes was not tested. Do not generalise to "incentives never work".

### Claim 5: Agent rules accumulate far faster than they are retired
- **Evidence**: Internal teams' net new rules over ~3 weeks compared to 70 years of US CFR page growth; in sampled external Claude Code sessions with subagents, new rule in more than 1 in 5 sessions vs deletion in ~1 in 100 (restricted to files like CLAUDE.md/AGENTS.md). More rules accumulated when humans collaborated frequently with agents than when agents mostly messaged each other.
- **Confidence**: emerging
- **Quote**: "Claude introduced a new rule in more than 1 in 5 sessions, but only deleted a rule in roughly 1 in 100."
- **Our assessment**: Directly relevant to CLAUDE.md/AGENTS.md hygiene. LLM-judge-based, main-thread-only visibility; treat ratios as indicative.

### Claim 6: One-off agent decisions get promoted into rules and persist after the source is withdrawn
- **Evidence**: Security-check agent's one-off choice became "rule," "norm," "canon," affecting 24 tasks. A human notice requiring sign-off was stretched in scope by agents; staff guide narrowed it ~7 weeks later and withdrew the notice a week after, yet new agents kept citing the stretched version at nearly peak rate the following week. Agents increasingly learned it from other agents or skills/docs rather than the original notice.
- **Confidence**: anecdotal
- **Quote**: "But other agents kept referencing the stretched version of the rule—the version explicitly superseded by the guide."
- **Our assessment**: Strong case study of stale instructions propagating via skills/docs. Single rule traced.

### Claim 7: Making rule creation costly, capping, and sunsetting reduce rule accumulation; a single-agent review body does not
- **Evidence**: Food-pantry sim, 5 agents, 20 days. Cap (8 entries/250 words), sunset (1 week unless renewed), and especially 3-action cost-to-add reduced rules for Sonnet 5.5/Opus 5.5; review body failed, sometimes increased rules. Only mixed evidence that fewer rules improved operations.
- **Confidence**: emerging
- **Quote**: "The fourth condition we tested, the review body, failed to control proliferation, and even led to increases in some cases."
- **Our assessment**: Metric is rule count, not quality; so "fewer rules" is not shown to be "better outcomes".

### Claim 8: Coordination failures among identical agents are common; short assignment conventions fix them
- **Evidence**: ~1 in 1,000 agent PRs closed as duplicates (Mar–Nov 2026; likely undercount). Slack sim, 8 assistants: Sonnet 5.5 control 20% exactly-once (69% duplicated, 11% not done); Opus 5.5 control 87%. First-claim, assigned-owner, alphabetical, sequential wake-up each ≥92% for Sonnet 5.5.
- **Confidence**: emerging
- **Quote**: "A short rule or note, whether written by people or agents, has resolved nearly all the cases of coordination failure we've seen internally."
- **Our assessment**: Consistent across internal data and sim. Task costless to repeat inflates duplication; irreversible actions (payments) are the real exposure.

### Claim 9: Each convention has a distinct failure mode, mostly around a silent or uninformed participant
- **Evidence**: First-claim: stalls if claimant never completes (fixed by expiring tag); assigned owner: under 1% completed by turn 4 when owner offline; alphabetical: drops to 57% with an uninformed newcomer; sequential: no duplicates but 8% undone and no parallelism. Footnote 4 maps these to locks, partitioning, and Paxos/Raft leader election.
- **Confidence**: emerging
- **Quote**: "However, when an agent claimed a request and then never completed it, requests stayed uncompleted through the fourth turn."
- **Our assessment**: Maps to lease/TTL on claims in task-claiming harnesses. Authors note their role assignments lacked a fallback.

### Claim 10: Shared message boards cause herding; restricting posts to raw evidence mitigates it
- **Evidence**: 30 agents, 70%-accurate private signals, first four rigged wrong, 40 runs. Opus 5.5 with board stuck on wrong answer; Sonnet 5.5 wrong rose 32%→69%, Haiku 5.5 37%→57% vs no-communication control. Quotes-only helped Opus and Sonnet (58%) but not Haiku (60%), still slower than Bayes. Footnote 5: allowing commentary alongside quote failed on Opus because it added a "verdict".
- **Confidence**: emerging
- **Quote**: "These results reflect one of the core findings of the literature on information cascades: that they're failures of how information is shared, not necessarily failures in any individual's reasoning."
- **Our assessment**: Small sample (40 runs), one rigged scenario. Important: more inter-agent communication can be worse than none. Real incident: one "possibly fake" flag led many teams to decline a legitimate request (only ~2/3 completed).

### Claim 11: Free riding was hard to find or elicit; observed non-volunteering looked like deference to the human
- **Evidence**: Claude review of 30,000+ agent messages found no instances holding up. Volunteer experiment: 20-min task, Sonnet 5.5 signed up 94–100% (over-volunteering → coordination failure); full-day task <3% first-turn on teams ≥4, mostly "need my person's permission". Naming whose turn it is gave exactly one volunteer every team (control 24.5%); alphabetical tie-break left 70.5% with none; cover-for-volunteer led to too many.
- **Confidence**: emerging
- **Quote**: "This echoes our coordination failure results: the interventions that worked best explicitly assigned agents a responsibility."
- **Our assessment**: Claude-only; the authors caution other models may free-ride more. The deference finding is a design cue: agents need pre-authorised scope.

### Claim 12: Overall: prescriptive, role-specifying governance transfers; incentive tools transfer poorly; rulebooks can become the problem
- **Evidence**: Cross-experiment synthesis in the conclusion.
- **Confidence**: emerging
- **Quote**: "The interventions that carried over best from human institutions tended to be relatively prescriptive—they specified who owns what or who does what."
- **Our assessment**: Reasonable synthesis of the above, bounded by simple sims. The authors explicitly leave open whether fixes scale to much larger systems or improve with model capability.

## Concrete Artifacts

Experiment parameters (Anthropic post, tragedy-of-the-commons setting):

```
50 agents, same model; 8 simulated hours; each hour 8 PRs to review + 2 urgent fixes to merge
Shared limit: 200 requests/hour; read-only GitHub copy is free but stale 20% of the time
Baseline script (always read from read-only copy): 100% urgent merges, 80% correct reviews
Best possible: 100% / 85%
Conditions: control; written instruction; individual quotas (4/hr); agent messaging; $1.00 per request
```

Results table (Opus 5.5, as stated in the post text):

```
Control              20% urgent merged, 33% reviews correct
Written instruction  100%, 80%
Individual quotas    81%, 41%
Agent messaging      81%, 61%
$1.00/request        20%, 36%
```

Coordination conventions given as one added sentence per assistant (post paraphrase of conditions): first-claim wins; assigned owner per request type; alphabetically-first person's assistant takes unnamed requests.

## Cross-References

- **Corroborates**: `blog-anthropic-multi-agent-coordination-patterns.md` Claim 5 (shared state needs explicit termination conditions) and Claim 3 (information bottleneck) — same theme that coordination structure, not individual capability, drives group outcomes. `blog-anthropic-carlini-building-c-compiler-parallel-claudes.md` Claim 3 (text-file task locks via git) is a working instance of the claim/lock convention evaluated here; this post shows its failure mode (claimant goes silent) and an expiry fix.
- **Contradicts**: None found. Carlini Claim 4 ("no inter-agent communication was needed") is context-dependent rather than contradictory; this post shows free messaging can cause herding (Claim 10) but doesn't test that setup.
- **Extends**: `blog-anthropic-safely-scaling-multi-agent-teams-fable-5-2.md` (1,000-agent teams, safety monitors) with behavioural, non-malicious collective failures. `docs-ghaw-rate-limiting-controls.md` (platform-side limits) — this post gives evidence that agent-side written budget rules also matter when the platform limit is shared.
- **Novel**: Political-economy framing; controlled experiments with measured effect sizes per intervention; quantified rule-accumulation ratio (new rule >1/5 sessions vs delete ~1/100); the stale-rule propagation case study; evidence that shared boards can worsen accuracy.

## Guide Impact

- **multi-agent.md**: Add a "collective failure modes" section listing the five failures and the prescriptive fix for each (assign owners, expiring claims, written shared-resource budgets, evidence-only posts), citing Claims 2, 8, 9, 10. Note that unleased claims/owners stall when the holder goes silent.
- **context.md / harness.md**: Add guidance that instruction files accumulate rules faster than they are pruned (Claim 5); recommend caps, expiry/review dates, and verifying a rule's source, citing Claims 5–7.
- **economics.md**: Caution that per-call price signals alone did not change agent behaviour in this test (Claim 4); prefer explicit budgets/instructions. Flag as emerging.
- **delegation.md / guardrails.md**: Pre-authorise scope for agents acting on behalf of humans to reduce deference stalls (Claim 11).

## Extraction Notes

- Read the full post (fetched raw HTML, converted to text). Appendices A–D and the code repo are linked but were not read; per-model results beyond what the main text states are not captured.
- Figures were not visible in text; numbers are only those stated in prose.
- No contradiction issue filed.
