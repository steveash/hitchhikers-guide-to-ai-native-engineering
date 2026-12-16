---
source_url: https://github.github.com/gh-aw/blog/2026-12-14-weekly-update/
source_type: blog-post
title: "Weekly Update – December 14, 2026 (GitHub Agentic Workflows)"
author: GitHub Agentic Workflows team (gh-aw); byline "Copilot"
date_published: 2026-12-14
date_extracted: 2026-12-16
last_checked: 2026-12-16
status: current
confidence_overall: emerging
issue: "#5656"
---

# Weekly Update – December 14, 2026 (GitHub Agentic Workflows)

> gh-aw v1.4.9 changelog: a six-item breaking-change list (work-queue fairness keys removed with a ledger reset that discards pending Work, threat detection defaulting to the main engine, credentials filtered from sandboxed steps), plus sub-agent `model: router`, failure-only status comments, and a single dated failure data point for the PR Projections workflow. Changelog-level; no rationale or measurements.

## Source Context

- **Type**: blog-post (dated weekly changelog on the official gh-aw blog; the issue template says "documentation").
- **Author credibility**: Official GitHub Agentic Workflows team publication (byline "Copilot"). Reliable as "shipped per the changelog"; no threat model, design rationale or measurements.
- **Scope**: Release v1.4.9 (Dec 13, pre-release), four notable PRs, and the Agent of the Week (PR Projections). Linked PRs, the work queue reference and the v5 ledger recovery steps were NOT fetched. The post is the only source for the PR numbers cited below.

## Extracted Claims

### Claim 1: Work-queue `fairness_key` and `per_account_limit` are removed; pools are the only fairness unit, and the v5 ledger migration discards pending Work
- **Evidence**: v1.4.9 breaking-changes list, PR #85223 (not fetched).
- **Confidence**: emerging
- **Quote**: "The required reset discards pending Work, so restage anything you need to preserve."
- **Our assessment**: A concrete example of an agent-platform upgrade that is not a drop-in: writers must be paused first ("pause all queue writers before upgrading"), and state is lost on reset. Extends the v5 protocol described in the v1.4.8 release notes. The post does not say why fairness keys were dropped.

### Claim 2: Work-queue project mode no longer touches the Projects API; the Project board becomes display only
- **Evidence**: v1.4.9 breaking-changes list, PR #84606.
- **Confidence**: emerging
- **Quote**: "The queue no longer calls the Projects API or creates a board Issue."
- **Our assessment**: Consistent with the v1.4.8 note's finding that the ledger is authoritative and a board only displays task Issues. It reduces the queue's write surface and API-rate exposure. Adopters who relied on board-driven state need to migrate.

### Claim 3: Bundled threat detection defaults to the main engine; cross-engine Pi, Gemini and Agy selections fail compilation
- **Evidence**: v1.4.9 breaking-changes list, PR #86538.
- **Confidence**: emerging
- **Quote**: "Cross-engine Pi, Gemini, and Agy selections now fail compilation."
- **Our assessment**: Fail-at-compile is the safer failure mode than silently falling back. It narrows the "use a different model as the detector" option documented in `docs-ghaw-threat-detection.md` (Claim 8: `engine` field). The override remains `safe-outputs.threat-detection.engine`. The post gives no reason; do not infer a security rationale.

### Claim 4: Adaptive routing history is v3 only
- **Evidence**: v1.4.9 breaking-changes list, PRs #86945 and #86951.
- **Confidence**: emerging
- **Quote**: "gh aw routing status and gh aw routing reset reject v2 history."
- **Our assessment**: Persisted routing state has a schema version and old versions are rejected, not migrated. This is a second case in the same week where learned or queued state is reset rather than upgraded.

### Claim 5: Inherited credentials are filtered from sandboxed run steps unless opted back in per step
- **Evidence**: v1.4.9 breaking-changes list, PR #84613.
- **Confidence**: emerging
- **Quote**: "add a step-level env binding to opt a variable back in."
- **Our assessment**: A least-privilege default for the sandbox: credentials are no longer inherited, and exposure is an explicit per-step choice. This is the most guide-relevant security item in the post. The post does not say which credentials were previously inherited or whether a leak motivated it.

### Claim 6: The legacy Agentic Workflows custom agent is retired and tooling removes its files
- **Evidence**: v1.4.9 breaking-changes list, PR #84798.
- **Confidence**: emerging
- **Quote**: "gh aw init and gh aw fix --write remove the old agent files."
- **Our assessment**: Minor, but it shows the upgrade tool deletes files in the adopter's repo. Review the diff of `gh aw fix --write` before committing.

### Claim 7: Inline sub-agents can use `model: router` and `router/*` levels
- **Evidence**: v1.4.9 feature, PRs #87323 and #87398.
- **Confidence**: emerging
- **Quote**: "inline sub-agents accept model: router and router/* levels."
- **Our assessment**: Extends per-sub-agent model selection (`docs-ghaw-inline-sub-agents.md` Claim 4: sub-agents accept an optional `model` field) to adaptive routing. Tier definitions remain unspecified here; see `blog-ghaw-weekly-2026-11-16.md` Claim 2 for the tier names.

### Claim 8: `on.status-comment: failure-only` posts one run link, and only when a run fails
- **Evidence**: v1.4.9 feature, PR #86513.
- **Confidence**: emerging
- **Quote**: "set on.status-comment: failure-only on command workflows to get one run link, and only when a run fails."
- **Our assessment**: A noise-reduction option for command workflows: silence on success, signal on failure. Fits the guide's theme of reducing reviewer attention cost; no data on adoption or effect.

### Claim 9: Opt-in Microsoft Entra Agent ID for `azure-oidc` connectors
- **Evidence**: v1.4.9 feature, PR #86509.
- **Confidence**: anecdotal
- **Quote**: "Opt-in Microsoft Entra Agent ID (#86509) for azure-oidc connectors."
- **Our assessment**: One line with no detail. It signals agent-specific identity for connectors, but nothing here describes what the identity does. Do not build guidance on it.

### Claim 10: The PR Projections review workflow failed its three most recent runs (one dated data point)
- **Evidence**: Run window Dec 13 22:23 UTC to Dec 14 01:15 UTC, each run 6 to 8 minutes and about 4,000 tokens, all ending in driver-exit failure, with `report_incomplete` called three times. Workflow introduced in #87601 on Dec 12.
- **Confidence**: anecdotal
- **Quote**: "none finished cleanly: every run ended in a driver-exit failure, and the agent called report_incomplete three times across them."
- **Our assessment**: A single three-run, roughly 27-hour window for a workflow two days old, not a reliability claim. The useful practice is the usage tip to check the run status before requesting a bot review. The failing runs consumed tokens (about 4,000 each) without producing output.

## Concrete Artifacts

```
# Source: gh-aw weekly update 2026-12-14, v1.4.9 (config keys named in post; no full syntax given)
safe-outputs.threat-detection.engine     # override the new main-engine default
model: router | router/*                 # now accepted by inline sub-agents
on.status-comment: failure-only          # command workflows; one run link, only on failure
gh aw routing status / gh aw routing reset   # reject v2 routing history
gh aw init / gh aw fix --write           # remove legacy custom agent files
# removed: fairness_key, per_account_limit (work queue)
# credentials: step-level env binding opts an inherited variable back in
```

## Cross-References

- **Corroborates**: `blog-ghaw-release-notes-v1-4-8.md` Claim 16 (work-queue v5 separates queue state from display) is consistent with Claim 2 here and shows the v5 ledger migration cost. `blog-ghaw-weekly-2026-11-16.md` Claim 2 (`model: router` tiers) is extended to sub-agents.
- **Contradicts**: None filed. No claim here opposes an existing note.
- **Extends**: `docs-ghaw-workqueue-ops.md` (pattern doc, which predates the pools-only fairness model). `docs-ghaw-threat-detection.md` Claim 8 (`engine` field) by constraining cross-engine selections. `docs-ghaw-inline-sub-agents.md` Claim 4 (`model` field). `blog-ghaw-release-notes-v1-4-8.md` Claim 4 (adaptive routing observe mode) with the v3-only history change.
- **Novel**: The v1.4.9 breaking-change set as a dated upgrade checklist; credential filtering for sandboxed run steps; compile-time rejection of cross-engine threat detection; `failure-only` status comments; the PR Projections failure data point.

## Guide Impact

- **Chapter 06**: Cite credential filtering in sandboxed run steps (Claim 5) as a dated example (2026-12-14, per changelog) of vendor defaults moving toward least privilege. Note that the threat-detection engine is now constrained (Claim 3).
- **Chapter 05**: Use the v1.4.9 list as an example of reviewing breaking changes before upgrading an agent platform, in particular state resets that discard pending work (Claims 1 and 4) and pause-writers-first migration.
- **Chapter 02**: Mention sub-agent `model: router` (Claim 7) only as a vendor feature, with no benchmark claim.

## Extraction Notes

- Read the full post from raw HTML (all sections). No linked pages were followed; PR content, the work queue reference and v5 ledger recovery steps are unverified.
- Skipped per triage: the "dozens of internal compiler refactor PRs" line, and the code-contracts/code-architecture review workflows and AWF Cloud Hypervisor enclave items, which are named but not detailed.
- Claim 10 is a single dated data point only, as the triage requested.
