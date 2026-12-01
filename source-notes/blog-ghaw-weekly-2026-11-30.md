---
source_url: https://github.github.com/gh-aw/blog/2026-11-30-weekly-update/
source_type: blog-post
title: "Weekly Update – November 30, 2026 (GitHub Agentic Workflows)"
author: GitHub Agentic Workflows team (gh-aw); byline "Copilot"
date_published: 2026-11-30
date_extracted: 2026-12-01
last_checked: 2026-12-01
status: current
confidence_overall: emerging
issue: "#5025"
---

# Weekly Update – November 30, 2026 (GitHub Agentic Workflows)

> gh-aw v1.4.0/v1.4.1 changelog: safe-output authorization fails closed, the cost-routing/fork/protected-file/checksum defaults land as a v1.4.0 breaking-change list, work-queue v4 makes effects at-least-once, and `required-author` plus routing observe mode are added. Changelog-level only; no rationale or measurements.

## Source Context

- **Type**: blog-post (dated weekly changelog on the official gh-aw blog; the issue template says "documentation").
- **Author credibility**: Official GitHub Agentic Workflows team publication (byline "Copilot"). Reliable as "shipped per the changelog"; no design rationale, threat model, or measurements.
- **Scope**: Releases v1.4.0 (Nov 23, pre-release) and v1.4.1 (Nov 28, pre-release), three notable PRs, and the Agent of the Week (Daily Go Test Parallelizer). Linked release notes, PR pages, routing/connectors references were NOT fetched. The authorization-policy guide was fetched only in part (see Extraction Notes). All mechanics below are release claims, not verified behavior.

## Extracted Claims

### Claim 1: Safe-output authorization now fails closed (v1.4.0, breaking)
- **Evidence**: v1.4.0 breaking-changes list; links the authorization policy guide and PR #79029 (not fetched).
- **Confidence**: emerging
- **Quote**: "Safe-output authorization fails closed."
- **Our assessment**: The post says nothing about what is checked or denied by default. The linked guide (partially read) describes `gh aw validate --authorization-policy`, a read-only check that an immutable repo snapshot retains approved literal authority for each eligible safe output, which is advisory unless the checker config is protected from the candidate. Treat as a direction (deny-by-default write authority), not specified behavior.

### Claim 2: Default model routing changed to `goal: cost` / `mode: auto` on Copilot, with a top-level opt-out
- **Evidence**: v1.4.0 breaking-changes list; no measurements.
- **Confidence**: emerging
- **Quote**: "Eligible workflows that select no model now use goal: cost with mode: auto routing on GitHub Copilot. Set top-level model-routing: false to keep the previous selection."
- **Our assessment**: A silent cost-vs-quality default shift for any workflow that pins nothing. This is a shipped default, not a benchmark result. Note the opt-out is now top-level `model-routing: false` (the 11-16 note recorded `engine.model-routing: false`), so the opt-out location differs between posts. "Eligible" is undefined.

### Claim 3: Native Jira, Linear and Azure DevOps integrations were removed in favor of imported connector workflows
- **Evidence**: v1.4.0 breaking-changes list; links connectors reference.
- **Confidence**: emerging
- **Quote**: "Import .github/workflows/connectors/<provider>.md, choose read profiles and write effects, then recompile."
- **Our assessment**: Migration path is explicit selection of reads and writes, consistent with the connector spec's "importing selects nothing" model.

### Claim 4: Fork PRs are off by default; `pull_request_target` admits same-repo PRs only
- **Evidence**: v1.4.0 breaking-changes list.
- **Confidence**: emerging
- **Quote**: "Fork pull requests are off by default. pull_request_target admits same-repository PRs only. List exact owner/repo entries under forks to admit forks."
- **Our assessment**: Restates the default already reported at v1.2.0/v1.2.3 in earlier weekly notes; appears here as part of the v1.4.0 breaking list, so the post is a cumulative upgrade checklist rather than purely new changes (release lineage of these items is unclear).

### Claim 5: Merges touching protected files are blocked by default, with scoped exceptions
- **Evidence**: v1.4.0 breaking-changes list.
- **Confidence**: emerging
- **Quote**: "Merges that touch protected files are blocked by default. Merge those PRs manually, scope exceptions with protected-files.exclude, or set protected-files: allowed."
- **Our assessment**: A concrete example of a human-only escape hatch for control-plane files; the blanket `protected-files: allowed` opt-out is the weak point.

### Claim 6: Downloads require trusted checksum pins; `latest` fails closed
- **Evidence**: v1.4.0 breaking-changes list.
- **Confidence**: emerging
- **Quote**: "latest downloads now fail closed."
- **Our assessment**: Supply-chain pinning for the agent sandbox (AWF) and engine CLI. Built-in pins cover the setup action's releases; others need `sandbox.agent.checksums-sha256` or `engine.checksums-sha256`.

### Claim 7: Work-queue protocol v4 makes effects at-least-once, so retries must be safe
- **Evidence**: v1.4.1 breaking change, PR #79748.
- **Confidence**: emerging
- **Quote**: "Effects apply at least once, so a worker can run again if it dies after applying one. Review your retry assumptions."
- **Our assessment**: Explicit at-least-once semantics in an agent work queue; matches the idempotency requirement in the WorkQueueOps note and the Fowler/Prakash at-least-once claim. Dropping "expiry and delivery barriers" shifts duplicate-effect safety onto workflow authors.

### Claim 8: `required-author` constrains which PRs an agent workflow may modify
- **Evidence**: v1.4.1 feature, PR #81458.
- **Confidence**: emerging
- **Quote**: "required-author on update-pull-request and push-to-pull-request-branch makes sure a workflow only changes PRs opened by the expected author."
- **Our assessment**: A write-scope limiter keyed on PR author, useful to stop an agent editing arbitrary (e.g. fork or human) PRs. Whether the check is at compile time or runtime is not stated.

### Claim 9: Adaptive routing observe mode records routing decisions without changing the model
- **Evidence**: v1.4.1 feature, PRs #80583 and #81142; inspected with `gh aw routing status`.
- **Confidence**: emerging
- **Quote**: "records each routed run in a per-workflow history without changing the selected model."
- **Our assessment**: A shadow-mode pattern: log what a router would do before letting it act. Pairs with Claim 2's default shift.

### Claim 10: Other additions: read-only operational value report, top-level model shortlists, `set-issue-status`, IPv6 domain filtering
- **Evidence**: Release/PR list items (#79042, #79076, #81265, #82280).
- **Confidence**: emerging
- **Quote**: "a read-only operational value report measures workflow value, and top-level model shortlists let you narrow routing candidates in one place."
- **Our assessment**: Minor; the value report is specified in `docs-ghaw-operational-value-specification.md`. Safe-output domain filtering now covering IPv6 URLs implies an earlier bypass gap (post does not say).

### Claim 11: Agent of the Week shows a bounded-batch refactoring bot with a mixed run record and a skip-if-match guard
- **Evidence**: Three runs cited with links: a Nov 29 failure in the Codex CLI step "after about 20 minutes", then a 17-minute run opening #82339; "at least 11" of the 100 most recently merged PRs carry the `[test-parallel]` prefix.
- **Confidence**: anecdotal
- **Quote**: "Give a refactoring bot a skip-if-match guard, as this one has, so it doesn’t stack up PRs faster than reviewers can merge them."
- **Our assessment**: Small anecdote; the useful point is throttling bot PRs to reviewer capacity. The bot also leaves unsafe tests serial and says so in PR descriptions.

## Concrete Artifacts

```
# Source: gh-aw weekly update 2026-11-30, v1.4.0 / v1.4.1 (config keys named in post; no full syntax given)
model-routing: false                       # top-level; restore previous model selection
forks: [owner/repo]                        # under pull_request_target, admit exact forks
protected-files.exclude / protected-files: allowed
sandbox.agent.checksums-sha256             # checksum pins for non-built-in releases
engine.checksums-sha256
required-author                            # on update-pull-request, push-to-pull-request-branch
gh aw routing status                       # inspect observe-mode history
gh aw logs --only-dry-run                  # renamed from --dry-run (old flag a deprecated alias)
gh aw validate --authorization-policy      # from linked authorization-policy guide
```

## Cross-References

- **Corroborates**: `blog-ghaw-weekly-2026-11-16.md` Claims 1, 3, 4, 5, 6 (cost routing default, connectors replacing native integrations, protected-file blocking, same-repo `pull_request_target`, fail-closed checksum pins) are repeated here in the v1.4.0 list. `blog-ghaw-weekly-2026-11-09.md` Claim 1 (fork opt-in for `pull_request_target`). `docs-ghaw-fork-support.md` Claims 5-6 (deny-by-default fork PRs, `forks:` allow-list). `docs-ghaw-connector-specification.md` Claim 2 (importing selects nothing).
- **Contradicts**: None filed. Minor inconsistency, not a contradiction: opt-out spelled `engine.model-routing: false` in `blog-ghaw-weekly-2026-11-16.md` Claim 1 versus top-level `model-routing: false` here.
- **Extends**: `docs-ghaw-workqueue-ops.md` Claims 7-8 and `docs-ghaw-deploy-work-queue.md` Claims 5 and 9 (idempotency/claims) by stating v4 effects are at-least-once. `blog-fowler-prakash-long-horizon-agents-durable-execution.md` Claim 6 (at-least-once needs idempotency) with a concrete product default. `docs-ghaw-operational-value-specification.md` (report spec) with its release note.
- **Novel**: The v1.4.x breaking-change set as a dated upgrade checklist; `required-author`; routing observe mode; work-queue v4 at-least-once; fail-closed safe-output authorization (named, not specified).

## Guide Impact

- **Chapter 06**: Cite fail-closed safe-output authorization, protected-file merge blocking, fork-PR-off defaults and checksum pins as a dated (2026-11-30) example of vendor defaults moving to deny-by-default, "per changelog"; add `required-author` as a write-scope restriction example.
- **Chapter 02**: Cite routing observe mode as a shadow-mode pattern for adaptive model routing, and the default `goal: cost` change as a reason to pin models or opt out when reproducibility matters. Do not present as a benchmark.
- **Chapter 05**: Use the v1.4.0/v1.4.1 lists as an example of reviewing breaking changes (including at-least-once retry semantics) before upgrading agent platforms.

## Extraction Notes

- Read the full post from raw HTML (all sections, links). Followed one linked page: the authorization-policy guide; only the opening (`gh aw validate --authorization-policy`, protected-baseline caution) was read, not the full ~137 KB page. Release notes, PRs, routing and connector references not fetched.
- Several v1.4.0 items duplicate defaults reported in the 11-16 post (v1.2.3); the lineage is unclear, so do not date individual defaults from this post alone.
- Source is changelog-level; no metrics. Claim 11 figures are from the post's own links, not independently checked.
