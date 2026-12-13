---
source_url: https://blog.github.com/changelog/2026-12-10-issue-artifacts-ga/
source_type: docs
title: "Issue artifacts are now generally available (GitHub Changelog)"
author: GitHub
date_published: 2026-12-10
date_extracted: 2026-12-13
last_checked: 2026-12-13
status: current
confidence_overall: anecdotal
issue: "#5584"
---

# Issue artifacts are now generally available

> GitHub's changelog announces GA of "issue artifacts" — agent-generated plans, research, links and visualizations attached to a GitHub issue — with a `gh issue artifact` CLI entry point, Copilot app and Slack integration, and a tiered availability schedule.

## Source Context

- **Type**: docs (official GitHub changelog entry, Copilot feed)
- **Author credibility**: GitHub itself; authoritative for platform facts (availability, surfaces), not evidence of effectiveness. No author byline.
- **Scope**: Feature announcement only. No metrics, configs, examples, or practitioner evidence. Short page; the linked docs page (docs.github.com `.../using-issues/using-artifacts-with-issues`) was named but not fetched. Per triage, marketing framing is not extracted as evidence.

## Extracted Claims

### Claim 1: Issue artifacts attach agent-generated outputs and other context to an issue
- **Evidence**: Vendor changelog description (plans, research, links, visualizations).
- **Confidence**: settled (as a statement of what the feature is)
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Makes the issue a first-class container for non-text agent output (plans, research, HTML), not only a task description. Platform fact only; no evidence given that it improves agent outcomes.

### Claim 2: GA adds full-screen viewing, HTML artifact create/edit in the Copilot app, and Slack-thread attachment
- **Evidence**: Changelog's "new in GA" list. A Teams app version is stated as coming soon.
- **Confidence**: settled
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Indicates the issue is becoming the convergence point for chat (Slack/Teams) → issue → agent session context. Teams is future, so don't document it as available.

### Claim 3: Three entry points — "Add artifact" in the web UI, a Copilot app session, and `gh issue artifact` for CLI-based tools
- **Evidence**: Changelog "how to start" section. In the Copilot app, asking a session to create an artifact attaches it to the issue automatically.
- **Confidence**: settled
- **Quote**: "Add artifact"
- **Our assessment**: `gh issue artifact` gives non-GitHub agents (Claude Code, scripts) a scriptable path. The triage comment lists subcommands (create/edit/list/view/download/delete); the page text I could retrieve only confirmed the bare `gh issue artifact` command, so the subcommand list is unverified here.

### Claim 4: Availability tiers
- **Evidence**: GitHub Free, Team and Enterprise Cloud on GitHub.com now; GHES in 3.25; Enterprise Cloud with data residency planned for early 2027.
- **Confidence**: settled (vendor schedule; future dates may slip)
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Relevant for recommending the pattern: GHES and data-residency users cannot rely on it yet.

## Concrete Artifacts

```
# Entry points named in the changelog (GitHub, 2026-12-10)
GitHub.com issue UI:  "Add artifact"
GitHub Copilot app:   ask a session to create an artifact -> auto-attached to the issue
GitHub CLI:           gh issue artifact
Slack:                attach a Slack thread to an issue via the GitHub Slack app
```

Availability: Free / Team / Enterprise Cloud (GitHub.com) now; GHES 3.25; data residency early 2027.

## Cross-References

- **Corroborates**: none directly.
- **Contradicts**: none. No contradiction issue filed.
- **Extends**: `docs-ghaw-copilot-cloud-agent.md` — its dispatch decision table (Concrete Artifacts / Guide Impact, "whether an issue artifact is needed") uses "issue as artifact" to mean the issue as a coordination record. GA issue artifacts are a distinct, newer meaning: files/visualizations attached *to* an issue. The guide should keep the two senses separate.
- **Extends**: `blog-ghaw-weekly-2026-11-09.md` — Claim on gh-aw v1.2.1 lists "issue artifacts, label-scoped title dedup" (PRs #75323/#74941). This GA announcement is the platform-level counterpart; I did not verify they are the same underlying feature.
- **Related (different sense)**: `docs-ghaw-artifacts-reference.md` covers gh-aw workflow-run artifacts (`firewall-audit-logs`, `agent`), not issue artifacts. `blog-anthropic-claude-code-artifacts.md` covers Claude Code artifacts, also distinct.
- **Novel**: GA status, `gh issue artifact` CLI, Slack-thread-to-issue attachment, and tier/GHES/data-residency schedule.

## Guide Impact

- **guide/delegation.md**: Where issues are described as the dispatch/context surface, add a one-line note that GitHub issues can now carry attached agent artifacts (plans, research, HTML), GA 2026-12-10, with the GHES 3.25 / early-2027 data-residency caveat. Cite as vendor claim only.
- **guide/ref-github-agentic-workflows.md**: Disambiguate "issue artifact" (gh-aw/issue-coordination sense) from the GA platform feature.
- **guide/interactive-sessions.md**: Low priority; optionally mention Copilot app sessions auto-attaching artifacts.

## Extraction Notes

- Page is short; the fetch tool returned a summary rather than raw text, so verbatim quoting was limited to the "Add artifact" label. Other claims are marked with no direct quote rather than reconstructed.
- The linked docs page and community discussion were not followed.
- Triage rated novelty low; confidence is anecdotal (single vendor announcement, no outcomes data).
