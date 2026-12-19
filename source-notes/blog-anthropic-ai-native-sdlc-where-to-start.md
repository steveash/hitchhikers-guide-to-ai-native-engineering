---
source_url: https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start
source_type: blog-post
title: "The path to an AI-native SDLC: where and how to start"
author: Louis Claxton, Reshmi Krishna, Bernard Park (Anthropic)
date_published: 2026-12-17
date_extracted: 2026-12-19
last_checked: 2026-12-19
status: current
confidence_overall: emerging
issue: "#5748"
---

# The path to an AI-native SDLC: where and how to start

> Anthropic's adoption-sequencing follow-up to its SDLC playbook: meet prerequisites, agree one speed and one quality target, measure per-stage waits, fix the longest wait with one team in shadow mode, then expand.

## Source Context

- **Type**: blog-post (first-party vendor guide on claude.com/resources; ~16 min read)
- **Author credibility**: Anthropic authors (Louis Claxton also wrote the original playbook); draws on internal Claude Code team practice and enterprise customer work. Vendor source that promotes its own products (Claude Ship, Claude Approvals, Claude Security, Claude Tag), so numbers are vendor-reported and unaudited.
- **Scope**: Covers prerequisites, target-setting, risk tiering, a small eval set, a per-stage wait-time measurement table, a Crawl/Walk/Run progression per SDLC stage, and a pilot-then-expand method. Does not re-explain the end-state design (deferred to the original playbook). Gives no measured results for the method itself.

## Extracted Claims

### Claim 1: Start with one team and fix the stage where work waits longest, rather than changing everything at once
- **Evidence**: Prescriptive guidance based on Anthropic's experience and "more teams with different levels of maturity, tech debt, budget, and organizational structures"; no data on the method's own success.
- **Confidence**: emerging
- **Quote**: "Find the stage where work waits the longest, fix it with one team, then move to the next one."
- **Our assessment**: Sensible theory-of-constraints sequencing and consistent with the corpus's bottleneck framing. The ordering heuristic is untested; "longest wait" ignores how much value each wait destroys.

### Claim 2: Speeding up one stage is not enough because AI-assisted coding moves the queue to code review and release evidence
- **Evidence**: Assertion by the authors; motivating premise of the original playbook.
- **Confidence**: emerging
- **Quote**: "AI-assisted coding gets more work moving, but it backs up at code review and release evidence."
- **Our assessment**: Plausible and widely echoed, but supported here only by assertion. The closing section adds that the Deputy CISO finds test and CI most painful (Claim 12).

### Claim 3: Six prerequisites should be true for at least one team before starting
- **Evidence**: A checklist: weekly real Claude Code use; agents can read and check codebase and tickets (short shared CLAUDE.md, repo map, tracked sessions); telemetry exported to an existing monitoring system; limits on agent reach (sandbox); tests and build run with one command plus at least one internal MCP tool; a named DRI and senior champion.
- **Confidence**: emerging
- **Quote**: "You are ready for Step 1 when these statements are true for at least one team:"
- **Our assessment**: A usable readiness checklist that bundles guardrails, telemetry and an owner before scaling. These are Anthropic's judgment calls, not empirically derived thresholds.

### Claim 4: Stripe deployed Claude Code to 1,370 engineers using a zero-configuration setup
- **Evidence**: Single customer anecdote with no citation or metrics beyond the headcount.
- **Confidence**: anecdotal
- **Quote**: "Stripe deployed Claude Code to 1,370 engineers with a zero-configuration setup that worked immediately on every developer's machine."
- **Our assessment**: Vendor-reported. Useful as a signal that low-friction setup matters, not as proof of outcomes.

### Claim 5: Sandboxing cut permission prompts by 84% in Anthropic's internal use
- **Evidence**: Internal Anthropic measurement, with no methodology or baseline given here.
- **Confidence**: anecdotal
- **Quote**: "In our internal use, the sandbox cut permission prompts by 84%."
- **Our assessment**: Vendor-reported and unaudited. Counts prompts, not safety or productivity. It supports the "bound reach, then grant autonomy" ordering. Compare the enterprise securing-agents note.

### Claim 6: Pair one speed target with one quality target so speed does not come from reducing integrity
- **Evidence**: Worked example plus three cases (Claude Code team, Intercom, Claude Code PR counts).
- **Confidence**: emerging
- **Quote**: "Pick one number for speed and one for quality. The first identifies the bottleneck and the second ensures additional speed doesn't come from reducing the integrity of the final output."
- **Our assessment**: A strong, reusable pattern. The article concedes PRs are an imperfect proxy and points to "effective output" (Salesforce with Stanford) as an alternative. Regression rate (reverts / merged PRs) is a cheap, well-defined guardrail.

### Claim 7: Example target: median ticket-to-deploy 20 to 15 days in 30 days with no regression-rate increase
- **Evidence**: Illustrative example, not a measured result.
- **Confidence**: anecdotal
- **Quote**: "In the next 30 days, median days from ticket to deploy will be decreased from 20 to 15 with no increase in regression rate (reverted PRs divided by total merged PRs)."
- **Our assessment**: Illustrative only; it is a template for phrasing targets, not a benchmark.

### Claim 8: Claude Code team results: merged PRs more than doubled June to September while the reverted share fell by more than 40%
- **Evidence**: Anthropic's internal figures; the same figures already appear in the Claude Ship note.
- **Confidence**: anecdotal
- **Quote**: "From June to September, merged PRs to the Claude Code codebase more than doubled while the share we had to revert fell by more than 40%."
- **Our assessment**: Vendor-reported, single team, and it measures the company's own flagship product. Not independent corroboration of the Ship note's identical claim.

### Claim 9: Reducing human approvals is the goal, but guardrails and AI-assisted review must come before it
- **Evidence**: Argument plus the Claude Code team's classifier-based risk detection, which cites a separate post ("Our PRs doubled every 45 days...").
- **Confidence**: emerging
- **Quote**: "Getting there starts with stronger safeguards. Put guardrails in place to monitor changes, and use AI to reduce the burden on reviewers (e.g. with code review) before you reduce approvals."
- **Our assessment**: Clear sequencing rule. It reframes approval reduction as focusing reviewers rather than taking on more risk. No data shows the point at which reducing is safe.

### Claim 10: Sort recent changes into exploration, routine and critical lists to set risk levels; the lists tell the reviewer how closely to look
- **Evidence**: Method: a senior engineer and control owner sort changes with rationale, informed by regulation, impact scope and incident/revert history. The same change can be low risk in one codebase and high in another.
- **Confidence**: emerging
- **Quote**: "Ask a senior engineer and your control owner to sort recent changes into three lists with rationale: exploration, routine, and critical."
- **Our assessment**: Concrete, low-cost method. The article does not define the tiers' approval counts here; the Claude Code review note gives a low/medium/high scheme (none/one/two).

### Claim 11: Build a small eval set from incidents, reverts, missed bugs and useful review comments, and mine session transcripts for corrections
- **Evidence**: Anthropic built its reviewer's eval set from past incident PRs, with engineers confirming each bug. `/eval-builder` (beta) helps. Transcript corrections become test cases.
- **Confidence**: emerging
- **Quote**: "Use a small sample as your first eval set. Test Claude's work against your own code and reviewers. Keep this step short."
- **Our assessment**: Pragmatic and corroborated by the Claude Code review note (Claim 11 there). It deliberately favors a small start over a rigorous benchmark.

### Claim 12: After fixing one bottleneck a new one appears; the Deputy CISO says test and CI is the most painful
- **Evidence**: Opinion from one Anthropic executive based on experience, not data.
- **Confidence**: anecdotal
- **Quote**: "Our Deputy CISO writes that, in his experience, test and CI is the most painful bottleneck for engineering teams that make this change."
- **Our assessment**: Consistent with the 25x CI load growth reported in the CI test-impact-analysis note. Still one person's experience.

### Claim 13: Measure per-stage wait times (plan, design, build/test, CI, review, release, maintain) from existing trackers, CI and PR history over one to three months
- **Evidence**: A seven-row table specifying start and end events and data sources for each stage.
- **Confidence**: emerging
- **Quote**: "Identify the path from idea to production for the work produced by the team. Gather data from the last month to three months at each stage."
- **Our assessment**: The most novel artifact for the corpus: a concrete, tool-agnostic baseline method. The table splits Deploy into CI, review and release, which the original six-stage model does not.

### Claim 14: Maturity runs Crawl (people prompt), Walk (people approve), Run (people set limits and/or policies)
- **Evidence**: Per-stage progression table (see artifacts), e.g. Test: CLAUDE.md-mandated checks, then verification loops with `/code-review` and `/verify`; Deploy: manual review, then REVIEW.md plus a hook blocking Bash deploy commands until a release manager approves, then test impact analysis, PR Steward and Claude Approvals.
- **Confidence**: emerging
- **Quote**: "Run: People set limits and/or policies"
- **Our assessment**: A tidy maturity ladder defined by the human's role. Many Run-stage items are beta Anthropic products, so the end state is partly a product roadmap.

### Claim 15: Prompt each step by hand, automate what works, write a policy as a skill before enforcing it, and use a hook for each rule with no exceptions
- **Evidence**: Prescriptive; agrees with the playbook's skill-is-advisory, hook-is-deterministic rule.
- **Confidence**: emerging
- **Quote**: "Write a policy as a skill before you enforce it. Use a hook for each rule that has no exceptions."
- **Our assessment**: Corroborates the playbook note (Claim 7) and gives a rollout order for it.

### Claim 16: Run a new agent in shadow mode: grade it on evals, let it assess live changes without acting, and compare with human decisions
- **Evidence**: Anthropic runs new AI reviewers in shadow mode until people trust them; Claude Approvals has an observe-only mode.
- **Confidence**: emerging
- **Quote**: "At Anthropic, new AI reviewers start in shadow mode, and people approve their comments until they trust the reviewer."
- **Our assessment**: A well-justified trust-building protocol that matches the Claude Ship note's observe-only rollout (Claim 9 there). No quantitative trust threshold given.

### Claim 17: Expand to more teams only when the speed target is hit with reverts flat, and standardize intent format, review policy and approval gates
- **Evidence**: Prescriptive; recommends two or three engineers from different teams own shared plugins, with managed settings distributing them.
- **Confidence**: emerging
- **Quote**: "Then add more teams if you hit your speed target while keeping reverts flat."
- **Our assessment**: Gives an explicit expansion gate tied to the paired metrics. The standard-with-local-latitude model is reasonable but untested.

### Claim 18: Humans can still approve every change; Block leaves merges and deploys to people
- **Evidence**: Block's head of AI capabilities is quoted; Block might merge a thousand agent-orchestrated PRs in one migration.
- **Confidence**: anecdotal
- **Quote**: "We always leave merges to main and deploys to production up to people."
- **Our assessment**: Shows that high agent volume and human final authority coexist. Quote attributed by the article; we did not check it against Block.

### Claim 19: Pilot workshop prep: one core feature with product owner present, masked real inputs, at least 10 acceptance cases, policies in repo with named owners, everyone on site
- **Evidence**: Prescriptive checklist; "Check this list together two days before the workshop."
- **Confidence**: anecdotal
- **Quote**: "Real, masked examples of system inputs, and at least 10 acceptance cases with expected results"
- **Our assessment**: Specific and practical, but the thresholds (10 cases, pod of four to six) are rules of thumb. The on-site requirement is a notable, debatable claim.

### Claim 20: For large or old codebases, start narrow, with per-area test and lint commands, and keep the test command under about two minutes
- **Evidence**: FAQ guidance: start in one package, give each area its own commands, block generated and vendored code reads, add a code intelligence plugin; "Don't start on your most fragile system."
- **Confidence**: emerging
- **Quote**: "If yours takes more than about two minutes, find a faster subset for the area you plan to change."
- **Our assessment**: Practical guidance; the two-minute figure is a heuristic without evidence.

## Concrete Artifacts

Per-stage wait-time measurement table (Step 2; reproduced as structure, wording from source):

```
Stage            | Measure the time from...                                      | Data source
Plan             | Request created -> requirements approved                      | Tracker
Design           | Requirements approved -> spec approved                        | Tracker or design docs
Build and test   | Ready to build -> PR ready for review                         | Tracker and PR history
Deploy: CI       | CI triggered -> final result, including queue time and reruns | CI history
Deploy: review   | PR ready for review -> required approvals complete            | PR history
Deploy: release  | PR merged -> live in production                               | PR history and deployment logs
Maintain         | Problem detected -> fix live in production                    | Incident tracker and deployment logs
```
(Source: Step 2, "Map your current state and find your longest wait")

Example target statement (Step 1):

```
In the next 30 days, median days from ticket to deploy will be decreased from 20 to 15 with no increase in regression rate (reverted PRs divided by total merged PRs).
```

Owner roles (Step 1): executive sponsor (DRI for priorities); product owner (specs and intent); tech lead (writes review policy); security lead (from the start); platform engineer and release/change manager (build and run approval gates).

Deploy-stage Crawl/Walk/Run (paraphrased summary of the source table): Crawl runs the same CI tests on every PR with manual peer review. Walk has Claude review every PR using the team's REVIEW.md, `/ship` opens PRs, a code owner approves every PR, and a hook blocks Claude's Bash deploy commands until a release manager approves. Run adds test impact analysis, PR Steward (beta) and Claude Approvals (beta).

## Cross-References

- **Corroborates:**
  - `blog-anthropic-ai-native-sdlc-playbook` Claim 1 (bottleneck shifts to human-speed stages) and Claim 7 (skill is advisory; hook is deterministic).
  - `blog-claude-dev-claude-code-team-code-review` Claim 1 (minimum human review time with reverts and incidents as the guardrail) and Claim 11 (incident/revert-derived eval cases).
  - `blog-anthropic-introducing-claude-ship` Claim 9 (observe-only rollout) and Claim 4 (PRs doubled, reverts down more than 40%). The latter is the same Anthropic-internal figure, not independent confirmation.
  - `blog-anthropic-ci-test-impact-analysis-scaling` Claim 1 (CI job volume growth), consistent with the Deputy CISO remark that CI is the next bottleneck.
- **Contradicts:** None found. The playbook's end-state and this article's incremental adoption are complementary, and no opposing claim surfaced, so no contradiction issue was filed.
- **Extends:**
  - `blog-anthropic-ai-native-sdlc-playbook` with the adoption sequence: prerequisites, paired targets, measurement table, shadow mode, and expansion gate.
  - `blog-anthropic-introducing-claude-ship` and `blog-claude-dev-claude-code-team-code-review` by placing their tooling in a Crawl/Walk/Run ladder.
- **Novel:** The seven-stage wait-time baseline table (Deploy split into CI, review and release); the "longest wait first" selection rule; the exploration/routine/critical change-list method for risk tiering; the pilot workshop preparation checklist; the explicit rule that approval reduction follows guardrails and AI-assisted review.

## Guide Impact

- **software-factories chapter**: Add the "measure per-stage wait, fix the longest first" adoption method and the Crawl/Walk/Run ladder as a sequencing complement to the playbook's end-state description, citing this note and the playbook note, labelled vendor-sourced.
- **teams chapter**: Add the owner-roles list (DRI, product owner, tech lead, security lead, platform/release) and the pilot-then-standardize expansion approach.
- **guardrails chapter**: Add the rule that approval reduction follows guardrails and AI review, the exploration/routine/critical tiering method, and the shadow-mode rollout for new agent reviewers.
- **evals chapter**: Add the "small first eval set" guidance (incidents, reverts, missed bugs, useful review comments, session-transcript corrections) and the re-run-on-change rule.
- Any numeric claims (Stripe 1,370, 84% fewer prompts, PRs doubled / reverts down 40%) should be presented as vendor-reported, not as established results.

## Extraction Notes

- The full article was fetched as raw HTML and read in full, including the addendum FAQ. Linked sub-pages (original playbook, large-codebase guides, "Our PRs doubled every 45 days") were not followed; the playbook is covered by an existing note.
- The Crawl/Walk/Run per-stage table was only partly extracted (Deploy detailed); the other stages are summarized in Claim 14 and are in the source.
- Claim 14 quotes only the Run line; the Crawl and Walk definitions are the two preceding lines in the source.
- The article contains no independent measurement of the approach; all numbers are Anthropic- or customer-reported.
