---
source_url: https://blog.github.com/changelog/2026-12-10-github-desktop-4-0-account-aware-authorship-and-copilot-assisted-commits-ga-ga/
source_type: docs
title: "GitHub Desktop 4.0: Copilot-assisted and per-account commits"
author: GitHub
date_published: 2026-12-10
date_extracted: 2026-12-12
last_checked: 2026-12-12
status: current
confidence_overall: anecdotal
issue: "#5555"
---

# GitHub Desktop 4.0: Copilot-assisted and per-account commits

> A vendor changelog showing two small mechanics: an agent that plans, splits and creates multiple focused commits from a human-selected change set, and per-account commit identity so a repository commits as its assigned account.

## Source Context

- **Type**: docs (vendor changelog, ~2 minute read)
- **Author credibility**: GitHub's own changelog; authoritative on what the product does, but it is an announcement with no metrics, evaluation, or user experience.
- **Scope**: Covers per-account commit identity and Copilot-assisted commits in GitHub Desktop 4.0. The "road to 4.0" recap of earlier releases and availability/marketing sections were skimmed, not mined. It says nothing about how the commit plan is generated, quality of splits, or failure rates.

## Extracted Claims

### Claim 1: Copilot-assisted commits move from one generated message to plan-split-create across several commits
- **Evidence**: Product description only; no demo, metrics or examples.
- **Confidence**: anecdotal
- **Quote**: "Copilot has been able to write a commit message for one commit at a time."
- **Our assessment**: The step from per-commit message generation to agent-driven decomposition of a change set is a real progression in agent-assisted version-control hygiene. Without any quality data we can only record that the capability is claimed.

### Claim 2: The agent is scoped by a human-selected set of changes and produces focused commits
- **Evidence**: Feature description.
- **Confidence**: anecdotal
- **Quote**: "you select the changes you want to include and Copilot plans, splits, and creates the commits for you, each focused and with its own generated message."
- **Our assessment**: Human selection of scope before the agent acts is a lightweight guardrail. The source does not say whether the user can review or edit the plan before commits are created.

### Claim 3: The human retains control of Git operations and recovery is supported
- **Evidence**: One-sentence assertion; mechanism (undo, reflog, preview) is not described.
- **Confidence**: anecdotal
- **Quote**: "You stay in control of the Git operations, and you can recover if something goes wrong."
- **Our assessment**: Recoverability is the right design principle for agents that rewrite history-shaped state, but the claim is unsupported by detail. Treat as vendor positioning.

### Claim 4: Repositories can commit under their assigned account's identity instead of global Git config
- **Evidence**: Describes the prior gap (identity from Git config could leak the wrong email across work/personal repos) and the fix.
- **Confidence**: anecdotal
- **Quote**: "a commit in a work repository could carry your personal email, or the reverse."
- **Our assessment**: A concrete, real failure mode that matters more as agents commit on a user's behalf across multiple repos and accounts. The fix is per-account identity, scoped to Desktop by default.

### Claim 5: Identity sharing with external tools is opt-in and off by default
- **Evidence**: Feature description.
- **Confidence**: anecdotal
- **Quote**: "It's off unless you choose it."
- **Our assessment**: Conservative default: the identity override does not silently change what terminals, editors or other agents see.

### Claim 6: Copilot-assisted commits are available on all Copilot plans, but require Copilot access
- **Evidence**: Availability statement.
- **Confidence**: settled (product fact as of date)
- **Quote**: "Copilot-assisted commits are available to users on all"
- **Our assessment**: The fragment is the contiguous text before a link ("GitHub Copilot plans"). Availability is minor for the guide.

## Concrete Artifacts

```
Per-account identity options listed in GitHub Desktop 4.0 (GitHub changelog, 2026-12-10):
- Set a commit name and email for each account.
- Choose which repositories use an account directly from Accounts settings.
- Pick an account when you create a new repository.
- Opt in to sharing these identities with external Git applications.
```

No code, config, or metrics are present in the source.

## Cross-References

- **Corroborates**: None directly.
- **Contradicts**: None found.
- **Extends**: Related vendor-feature notes in the same Copilot family, e.g. `docs-github-copilot-agent-plugins-1-0.md` and `docs-ghaw-copilot-cloud-agent.md` (different surface: those are agent platforms; this is a desktop Git client feature).
- **Novel**: Agent-driven commit splitting in a GUI client, and per-account commit identity as a safeguard against wrong-email commits. No existing note covers GitHub Desktop.

## Guide Impact

- **Interactive sessions chapter**: At most a one-line example that vendor clients now offer agent-planned commit splitting with human-selected scope and recoverability, flagged as vendor claim without evidence. Not enough to change recommendations.
- Wrong-identity commits across work and personal accounts could be a small note under agent-authorship hygiene, if such a section exists.

## Extraction Notes

- Read the full changelog page (raw HTML text). Short post; two substantive features, the rest is a recap of earlier releases and availability.
- The linked GitHub Desktop documentation was not followed; the Prospector marked the source low priority and thin.
- Claim 6's quote is an exact contiguous fragment; the rest of the sentence continues past a hyperlink.
