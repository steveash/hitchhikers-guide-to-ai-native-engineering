---
source_url: https://claude.dev/blog/unhobbling-agent-harnesses/
source_type: blog-post
title: "Unhobbling agent harnesses"
author: Lance Martin (Claude blog, Playbooks)
date_published: 2026-12-08
date_extracted: 2026-12-10
last_checked: 2026-12-10
status: current
confidence_overall: emerging
issue: "#5509"
---

# Unhobbling agent harnesses

> A first-party catalog of harness anti-patterns (verification rituals, per-step review, mandatory delegation, boosters, undersized budgets) with illustrative cost deltas from a toy support-desk benchmark, plus `prompt-audit`/`harness-audit` commands.

## Source Context

- **Type**: blog-post (Anthropic first-party, "Playbooks" category, 8 min read)
- **Author credibility**: Lance Martin, writing on the Claude blog. Draws on Anthropic's internal harness work (Claude Code system-prompt reduction, game-maker harness, Fermat's Last Theorem formalization). Authority is first-party; the quantitative evidence is self-described as illustrative.
- **Scope**: Three anti-pattern families (patching gaps Claude no longer has; telling Claude how to solve problems; hiding/distorting resource signals), consolidated guidance, and audit commands. Does not publish benchmark code or raw data. Figures (charts/videos) were not readable as text; only captions and prose were extracted.

## Extracted Claims

### Claim 1: Verification rituals ("double-check your work") are now an anti-pattern on Opus 5-class models
- **Evidence**: Support-desk benchmark: injecting an instruction to look an order up again after any refund or escalation raised cost ~23% per ticket (avg over all 44 tickets) with no performance gain (Fig. 2). Docs now recommend removing such instructions.
- **Confidence**: emerging
- **Quote**: "More advanced models, starting with the Opus 5 release, began to check their own work without being asked."
- **Our assessment**: Plausible and consistent with other Anthropic guidance. The benchmark is a toy and the ritual was injected by the authors, so the 23% is illustrative, not a general rate. Note the nuance: the advice is to drop *instructions to verify*, not verification itself (see Claim 2).

### Claim 2: Per-step review is wasteful; do one completion check instead
- **Evidence**: A reviewer checking every tool call raised cost per ticket ~89% with no accuracy gain (Fig. 3). Game-maker anecdote: with Opus 4.5 an evaluator tested after each build stage; with Opus 4.6 it moved to one check of the final app. Suggested mechanisms: `/goal` in Claude Code, dynamic workflows in Claude Managed Agents (beta).
- **Confidence**: emerging
- **Quote**: "With Claude Opus 4.6, we moved this evaluator from the intermediate build stages to a single work completion check of the final application."
- **Our assessment**: Strong cost signal, but it applies to benchmarks where tool-call errors are rare. High-stakes or irreversible actions may still warrant intermediate gates; the article keeps "required approvals" elsewhere (Claim 10).

### Claim 3: Reasoning scaffolds and think tools are mostly obsolete
- **Evidence**: Interleaved thinking since Claude 4 models; with Opus 5.5 instructions asking Claude to write out its reasoning "may even cause a request to be declined". No measurement.
- **Confidence**: emerging
- **Quote**: "Starting with Claude 4 models, interleaved thinking let Claude reason between tool calls natively, and dedicated think tools became unnecessary in most cases."
- **Our assessment**: Corroborated by the Opus 5.5 guidance note. The "declined" claim is stated without evidence.

### Claim 4: Fixed process guidance should shift to goal + reasons + completion criteria
- **Evidence**: Claude Code removed over 80% of its system prompt for Opus 5 / Fable 5 with no measurable loss on coding evals. Example: "avoid comments by default" replaced by matching the surrounding code's "comment density, naming, and idiom".
- **Confidence**: emerging
- **Quote**: "The change moved judgment from the prompt to Claude."
- **Our assessment**: Already captured in an existing note; here it is framed as one anti-pattern in a catalog. Still first-party and eval numbers are not published.

### Claim 5: General tools (shared SQL DB, git) beat purpose-built coordination tools for capable models
- **Evidence**: FLT formalization: first run used the Prove2Me platform; a later run gave git and a SQL database, and an early Fable 5.2 designed its own coordination tables (announcements, assignments, notes, subtasks, finished work) for a 1,000-agent team. Starting from parts of the earlier proof, the team finished faster using one-third of the output tokens.
- **Confidence**: anecdotal
- **Quote**: "But as Claude gets more capable, a narrow tool can become a ceiling because its author decides in advance what it can do."
- **Our assessment**: Confounded (different models, partial reuse of prior proof), so "one-third of tokens" cannot be attributed to the tooling alone. Guidance still says keep narrow tools that enforce a boundary.

### Claim 6: Mandatory sub-agent delegation raises cost; offer it instead
- **Evidence**: Requiring delegation of fact-finding to a specialist raised cost per ticket ~55% vs. offering it optionally (Fig. 6); the specialist ran its own lookups and Claude often repeated the same order lookup. Separately, "across several enterprise deployments" a single agent with skills often beat a predefined specialist team.
- **Confidence**: emerging
- **Quote**: "Claude has gotten better at context management and delegates to sub-agents without being told."
- **Our assessment**: New quantified mandatory-vs-optional comparison. Mechanism (duplicate work across the boundary) is credible and testable by readers.

### Claim 7: Undersized token budgets with a visible countdown cause early stopping and lost work
- **Evidence**: 12-ticket shift, 6,000-token budget with countdown, nothing enforced: Claude wrote hand-off notes nothing picked up and resolved 41% of late-shift tickets (37/90) vs 90/90 at 40,000 tokens (Fig. 8, 18 shifts, last five tickets each).
- **Confidence**: emerging
- **Quote**: "It resolved only 41% of the last five tickets in each shift, compared with 100% for a 40,000-token budget"
- **Our assessment**: Useful demonstration that a soft visible budget is behaviorally binding. Also notes thinking is always on in Opus 5.5 (off by default through Opus 4.8), so budgets sized for older models are too small.

### Claim 8: Show elapsed time; Opus 5.5 uses it to pace work and sub-agents
- **Evidence**: Assertion only, no measurement. Claimed benefit: Claude keeps more sub-agents running in parallel to finish sooner.
- **Confidence**: anecdotal
- **Quote**: "Opus 5.5 is highly responsive to elapsed time when a harness shows it."
- **Our assessment**: Actionable and cheap to try; unverified.

### Claim 9: Booster words (IMPORTANT, MUST, CRITICAL) are now an uncalibrated effort signal; use the `effort` parameter
- **Evidence**: "Be extra careful on every ticket" caused an extra refund-history check on refund tickets, raising cost ~11% (Fig. 9).
- **Confidence**: emerging
- **Quote**: "Boosters are now a secondary, uncalibrated effort signal."
- **Our assessment**: Smallest effect in the set; benefit of removal is modest. Pairs with the effort-spending guidance already in the corpus.

### Claim 10: Consolidated guidance: verify against completion criteria, retry-limit, general tools, say when delegation helps, show real limits, keep hard backstops
- **Evidence**: Guidance list (Verification, Effort, Process, Tool design, Multi-agent, Resource signals). Includes "If work looks shallow, try higher effort before adding instructions", "Keep narrow tools that enforce a boundary", and "keep required approvals".
- **Confidence**: emerging
- **Quote**: "Avoid resource limits that are too small for the task, but keep hard limits as backstops."
- **Our assessment**: Balanced; explicitly retains boundary-enforcing tools, approvals and hard limits, so it is not an argument for removing all structure.

### Claim 11: Audit commands cut cost ~23% on planted anti-patterns, with ~+0.8 points accuracy
- **Evidence**: Eight anti-patterns (five prompt, three harness) planted one at a time; matching audit run on each; average cost per ticket reduction ~23% (Fig. 10).
- **Confidence**: anecdotal
- **Quote**: "We planted these patterns ourselves, so treat this as illustrative."
- **Our assessment**: Circular by design (authors plant patterns the audit looks for). Readers should run before/after evals, as the article itself advises.

### Claim 12: Give unattended agents a tool to report problems with their task or environment
- **Evidence**: Recommendation only; `/claude-api harness-audit` suggests adding it and uses saved reports as evidence. Examples: missing file, non-working credential, tool failing without an error.
- **Confidence**: anecdotal
- **Quote**: "These reports can reveal harness problems you might otherwise miss."
- **Our assessment**: Novel, cheap observability pattern for unattended runs.

## Concrete Artifacts

Audit commands (from the article):

```
$ claude update
$ claude
> /doctor prompt-audit          # audits Claude Code instructions (CLAUDE.md, skills)

> /claude-api prompt-audit      # custom harnesses on Claude Platform: prompts, tool descriptions, skills
> /claude-api harness-audit     # harness code itself
```

Measured effects (support-desk benchmark, Anthropic-injected patterns; illustrative):

| Pattern | Cost effect | Accuracy |
|---|---|---|
| Verification ritual (re-look-up after refund/escalation) | +~23% per ticket | no gain |
| Reviewer on every tool call | +~89% per ticket | no gain |
| Mandatory delegation to specialist | +~55% per ticket | n/s |
| "Be extra careful" booster | +~11% per ticket | n/s |
| 6,000-token budget vs 40,000 (12-ticket shift) | n/s | 41% vs 100% late-shift resolution |
| Audits applied to 8 planted patterns | −~23% per ticket | +~0.8 points |

## Cross-References

- **Corroborates:** `blog-anthropic-context-engineering-claude-5` Claim 1 (>80% system-prompt reduction) and Claim 3 (comment rule replaced by "match the surrounding code"); `blog-anthropic-fold-subagents-into-main-agent-loop` Claim 1 (single agent with skills often beat subagent designs) and Claim 7 (newer models make harness structure redundant); `blog-anthropic-safely-scaling-multi-agent-teams-fable-5-2` Claim 1 (shared SQL DB plus Git coordinated 1,000 agents); `blog-claude-dev-osmani-getting-the-most-out-of-opus-55` Claim 2 (remove "think carefully" lines).
- **Contradicts:** None filed. Tension to note, not a contradiction: this note says to avoid intermediate review and verification-ritual instructions, while `blog-claude-dev-claude-code-team-thinks-about-verification` and `blog-anthropic-claude-code-verification-loops-skills` advocate verification loops. Both centre on completion-criteria checks, so the difference appears to be placement (final check vs per-step), not opposition.
- **Extends:** `blog-anthropic-context-engineering-claude-5` Claim 14 (`/doctor`) by adding `prompt-audit`/`harness-audit`; `blog-anthropic-fold-subagents-into-main-agent-loop` with a quantified mandatory-vs-optional delegation cost.
- **Novel:** Measured cost deltas for verification rituals, per-call reviewers, boosters; the token-budget-with-countdown early-stop result (41% vs 100%); elapsed-time signal for sub-agent pacing; problem-reporting tool for unattended runs; the audit commands.

## Guide Impact

- **harness.md**: Add an "anti-patterns that age out" section (rituals, per-step review, scaffolds, boosters) with the cost table, labeled first-party illustrative; advise periodic pruning per model upgrade.
- **verification.md**: Recommend one completion check against explicit criteria with limited retries over per-tool-call review (+~89% cost, no accuracy gain in this benchmark).
- **multi-agent.md**: Add "offer, don't mandate, delegation" (+~55% cost) next to existing single-agent-with-skills guidance.
- **context.md / economics.md**: Show real token and time limits; undersized visible budgets cause premature stopping; cost of redundant verification/delegation/boosters.

## Extraction Notes

- Full article read via direct HTML fetch (not a summary); all quotes copied from that text. Figures/videos are not text, so only captions and prose were used.
- Benchmark is a self-described "toy support-desk benchmark" with Anthropic-planted patterns; treat numbers as illustrative.
- Followed no sub-pages; links point to other claude.dev posts (some already in the corpus).
