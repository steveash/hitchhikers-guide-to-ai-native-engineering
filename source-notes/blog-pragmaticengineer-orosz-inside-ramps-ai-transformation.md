---
source_url: https://newsletter.pragmaticengineer.com/p/inside-ramps-ai-transformation
source_type: blog-post
title: "Inside Ramp's AI Transformation"
author: Gergely Orosz (The Pragmatic Engineer newsletter)
date_published: 2026-12-01
date_extracted: 2026-12-02
last_checked: 2026-12-02
status: current
confidence_overall: emerging
issue: "#5045"
---

# Inside Ramp's AI Transformation

> Ramp's in-house AI stack (Router, Laminar, Testo, Review Buddy, Stamp Buddy) is described as sitting on top of pre-AI quality gates; the visible text gives concrete architecture, but all metrics are self-reported.

## Source Context

- **Type**: blog-post (paid newsletter; partially paywalled)
- **Author credibility**: Gergely Orosz, author of The Pragmatic Engineer, visited Ramp's New York HQ and interviewed the CTO, Head of Applied AI, platform engineers and others (named in the article). First-hand reporting, but figures come from Ramp staff and are not independently verified.
- **Scope**: Seven decisions that made Ramp (~2,000 people, ~300 engineers) "AI-native". **Only the free preview was readable**: intro, the one-line summary of all seven decisions, full text of Decisions #1–#3, and the first sentence of Decision #4. The detailed text of Decisions #4–#7 and the "things that did not work" section is NOT read; for those only the one-line overview in the intro is recorded and nothing is inferred beyond it.

## Extracted Claims

### Claim 1: Ramp chose to build all of its AI infrastructure in-house and reports no regrets, helped by an 18-month head start from an acqui-hire
- **Evidence**: Ramp acqui-hired Cohere.io in 2023 (CTO Rahul Sengottuvelu was its cofounder), seeding the Applied AI team. Self-reported.
- **Confidence**: anecdotal
- **Quote**: "For the “build vs. buy” question, Ramp chose to build all its AI infra, and has no regrets."
- **Our assessment**: A real decision, but the head start and strong team are major conditioning variables; the author himself says "a strong engineering team is a prerequisite" and warns against blind copying. Not generalizable to teams without prior LLM-engineering practice.

### Claim 2: A routing layer that sat in front of every LLM call gave per-request observability and enabled cost control; Ramp reports a 30% AI bill reduction
- **Evidence**: Router began in 2023 as a waterfall fallback across providers; Inspect routes all calls through it, enabling tracking by model, provider, cost and team. Smart routing prefers the cheapest provider/model/tier expected to hit a request's deadline, and keeps per-route failure rate and a latency model. 30% figure from CTO, no methodology or baseline given.
- **Confidence**: anecdotal
- **Quote**: "Ramp cut its own AI bill by 30% thanks to this router, smart routing, and cost controls."
- **Our assessment**: The architectural pattern (single gateway for observability, then optimize) is credible and checkable; the 30% number is unaudited and bundles three levers together. Ramp now sells the router (router.com), a commercial interest.

### Claim 3: Ramp built its own managed agent harness (Laminar) in May 2026 with three engineers, citing speed, lock-in avoidance and owning traces
- **Evidence**: Requirements list: durable execution, sandboxed code execution, subagents, multiplayer, lifecycle hooks, internal integrations, observability (cost, latency, TTFT, cache hit ratio), steering/compaction controls. Three stated reasons for building. Inspect and Testo now run on Laminar.
- **Confidence**: emerging
- **Quote**: "Off-the-shelf agent harnesses do not expose traces, but Ramp’s team wanted to have all traces in order to optimize the harness."
- **Our assessment**: The requirements list is a useful checklist for evaluating any managed harness. The "no traces" claim is a point-in-time assertion about vendors (Anthropic's managed agents are covered elsewhere in the corpus) and may be stale. Note the article distinguishes simple harness ("fork something like Pi") from a reliable managed platform.

### Claim 4: Quality gates built before AI (static analysis, unit tests, a ~3,500-test E2E suite) are the foundation the agents run on top of
- **Evidence**: E2E investment began ~2022; the suite runs in about five minutes at ~0.1% flakiness, achieved via recording HTTP requests against a real environment and replaying them, inspired by Ruby's VCR. Self-reported.
- **Confidence**: emerging
- **Quote**: "All 3,500 tests run in around five minutes (!!) with a circa 0.1% flakiness rate – which was hard to achieve!"
- **Our assessment**: Strong, specific, and consistent with the guide's verification theme: fast, low-flake deterministic checks are what make agent output trustworthy. The causal claim "quality gates first, then agents" is the author's framing of Ramp's sequence, not tested against alternatives.

### Claim 5: Testo, an adversarial AI testing agent, writes throwaway tests per PR as a non-deterministic layer after three deterministic layers
- **Evidence**: Process: read diff + PR description, build a test plan, execute against staging with a deliberately adversarial system prompt, report with screenshots/videos. Tests are discarded to avoid overlap/overfitting and false positives.
- **Confidence**: emerging
- **Quote**: "Its system prompt is deliberately adversarial and does not take the developer’s word about what should work."
- **Our assessment**: Novel pattern for the corpus: generated tests as disposable verification rather than permanent suite additions. No detection-rate or false-positive data given.

### Claim 6: A multi-agent review/merge pipeline (Review Buddy, Stamp Buddy) keeps human accountability at the deploy button
- **Evidence**: Review Buddy waits for deterministic checks, then runs a "custom-tuned Codex instance" with PR context and historical app context; authoring agent (Inspect) responds to its comments. Stamp Buddy decides whether a PR needs human approval, otherwise routes to the best-fit human reviewer. A human still clicks deploy; postmortems ask which guardrail was missing. Post-deploy monitoring agent and user-signal agents (support tickets/chat) reproduce bugs and propose fixes with before/after screenshots.
- **Confidence**: emerging
- **Quote**: "Accountability stays with engineers."
- **Our assessment**: Concrete description of risk-tiered auto-approval plus an accountability rule. No numbers on how many PRs skip human review.

### Claim 7: Feature flags by default plus staged rollout underpin the fast release flow
- **Evidence**: Description of practice; historical rationale of moving fast and fixing fast.
- **Confidence**: anecdotal
- **Quote**: "At Ramp, feature flags are the default when shipping to production: any new feature or fix is guarded by one."
- **Our assessment**: Not AI-specific, but it is the mitigation that makes agent-authored changes cheap to reverse.

### Claim 8: Engineers now own systems whose code they have not read, so output validation matters more than code knowledge
- **Evidence**: Interview with Pranjal Vachaspati (platform engineer); testimony only.
- **Confidence**: anecdotal
- **Quote**: "Engineers own systems of which they have not read the code."
- **Our assessment**: Honest and important, but it raises a tension with guide advice that stresses human understanding of agent output; worth presenting as a practitioner report, conditioned on strong gates (Claim 4).

### Claim 9: Cheap delegation makes low-value work worth doing, and rewrites are "underpriced" but risky
- **Evidence**: Quotes from Brian Schroeder (platform engineer) about kicking off tech-debt and small-bug work he would previously skip, and cautioning that cheap rewrites forget accumulated edge cases.
- **Confidence**: anecdotal
- **Quote**: "That said, rewrites being so cheap gives you a dangerous sense of confidence."
- **Our assessment**: Useful balanced counterweight; testimony only.

### Claim 10: Planning is lighter-weight and starts with an agent and a Slack thread; design docs persist but are thinner
- **Evidence**: Interview observations from Brian and Pranjal.
- **Confidence**: anecdotal
- **Quote**: "Design documents are still written, but are often thinner than they used to be."
- **Our assessment**: Small sample (three engineers); no evidence on outcomes.

### Claim 11: Per the intro, Ramp reports Inspect adoption at 99% of devs and a sixfold increase in sessions, driven mostly by automations
- **Evidence**: Chart caption in article; adoption up from 75% reported in the August article.
- **Confidence**: anecdotal
- **Quote**: "Inspect is used by 99% of devs at Ramp, and the number of coding sessions has increased sixfold – mostly thanks to automations triggering Inspect"
- **Our assessment**: Session growth is largely automation-triggered, so it is not evidence of human productivity. Adoption percentage definition (active use over what period) is not given.

### Claim 12: (From the intro summary only, body paywalled) Product releases stayed flat while AI spend rose, even as engineers commit 6x as much code
- **Evidence**: One sentence in the intro; the supporting section was not readable.
- **Confidence**: anecdotal
- **Quote**: "Also, the number of product releases stayed flat while Ramp spent more on AI, even as engineers commit 6x as much code versus before."
- **Our assessment**: Strikingly candid and aligns with the "more code, same release cadence" pattern in the ROI note. Without the body we cannot tell what "releases" means (customer-facing product launches vs. deploys) or why. Do not cite as a measured productivity result.

### Claim 13: (From the intro summary only, body paywalled) Ramp lists local agents, per-team harnesses, and tying AI spend to business outcomes as things that did not work
- **Evidence**: One-line summary only; reasons not visible.
- **Confidence**: anecdotal
- **Quote**: "Things that did not work. Local agents, every team building their own harness, and tying AI spend to business outcomes."
- **Our assessment**: Directionally consistent with the remote-agent motivation in the earlier Inspect note, but unverified detail; treat as a pointer, not a finding.

### Claim 14: (Preview only) Ramp does not mandate AI tools, had no central AI team at first, and has recently started consolidating duplicate efforts
- **Evidence**: Intro summary of Decision #4 plus the first sentence of the section. Remainder paywalled.
- **Confidence**: anecdotal
- **Quote**: "Even though it was clear that AI tools would become important over time, there were no mandates on any specific tools to use."
- **Our assessment**: Note the tension within the visible text: no central team and tool freedom led to duplicated harnesses (Claim 13), which then prompted consolidation. The full rationale is unread.

## Concrete Artifacts

```
Source: article, "Swiss cheese" testing layers at Ramp
1. Static analysis (static code analysis, linting, code review)
2. Unit tests
3. End-to-end suite: ~3,500 tests, ~5 min, ~0.1% flakiness (HTTP record/replay, VCR-inspired)
4. Testo (AI-generated, adversarial, throwaway tests; non-deterministic)
```

```
Source: article, agents in Ramp's "software factory"
Inspect (author) -> Review Buddy (deterministic checks + Codex review) <-> Inspect (responds)
-> Stamp Buddy (merge without human, or route to best human reviewer)
-> human clicks deploy -> post-deploy monitoring agent -> Slack alert
User-signal agents: support tickets / in-app chat -> reproduce -> fix PR with screenshots/video -> human review
```

```
Source: article, Laminar requirements (summarized from list)
Durable execution | sandboxed code execution + local filesystem | subagents | multiplayer
lifecycle hooks | internal integrations (MCPs, APIs) | observability (cost, latency, TTFT, cache hit ratio)
steering, compaction control, MCP interfaces, interoperability with other LLM APIs
```

## Cross-References

- **Corroborates**: `blog-pragmaticengineer-orosz-ramp-inspect.md` (Claim 5, local tools limited and remote environments needed, matches the "local agents did not work" pointer; Claim 8, Inspect verifying its own changes); `blog-pragmaticengineer-orosz-openai-software-factory.md` (Claim 12, risk-based auto-approve of low-risk PRs, parallels Stamp Buddy; Claim 14, multi-stage factory pipeline with agentic review and deploy).
- **Contradicts:** None filed. The flat-releases-despite-6x-commits sentence is in tension with productivity claims, but it matches the existing topic of C-003 in `CONTRADICTIONS.md` (individual vs organizational gains), so no new contradiction issue was filed; it should be considered as additional evidence for that entry.
- **Extends**: `blog-pragmaticengineer-orosz-ramp-inspect.md` (adoption 75% to 99%; adds Laminar, Router, Testo, review agents). `blog-pragmaticengineer-orosz-roi-of-ai-spend.md` (Claim 10, PR volume rising without velocity; Claim 11, higher spend not mapping to PR frequency) is consistent with the flat-releases claim.
- **Novel**: Throwaway adversarial test agent (Testo); VCR-style record/replay to get a 3,500-test E2E suite to ~5 min; LLM router as the observability and cost-control chokepoint with a 30% reported saving; in-house managed harness requirements list; public-by-default "multiplayer" coding sessions (headline only).

## Guide Impact

- **Chapter 03 (verification)**: Add Ramp as a worked example of layered ("Swiss cheese") gates, with deterministic layers first and a non-deterministic adversarial agent layer last; cite the ~5 min / ~0.1% flake E2E numbers as self-reported. Candidate note on disposable AI-generated tests.
- **Chapter 02 (harness)**: Use the Laminar requirements list as a build-vs-buy checklist; flag that Ramp's reasons (lock-in, traces) are point-in-time and Ramp had a strong Applied AI team.
- **Chapter 05 (team adoption)**: Mention the no-mandate approach only as a preview-level claim; do not describe rationale until full text is available. Flat releases vs 6x commits should be cited cautiously as an unexplained self-report.

## Extraction Notes

- Source is paywalled. Fetched the raw HTML and read the full free preview (intro, Decisions #1–#3, first sentence of #4). Decisions #4 (beyond the preview), #5, #6, #7 and the "did not work" section were NOT readable; Claims 12–14 rely on the intro summary alone and are labeled as such.
- All quotes were copied from the fetched page text. No linked pages were followed.
- Cross-reference claim numbers were verified against the cited notes' headings.
