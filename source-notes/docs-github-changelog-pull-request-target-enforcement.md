---
source_url: https://blog.github.com/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/
source_type: docs
title: "pull_request_target enforcement begins December 2 (GitHub Changelog)"
author: GitHub (GitHub Changelog)
date_published: 2026-12-02
date_extracted: 2026-12-04
last_checked: 2026-12-04
status: current
confidence_overall: settled
issue: "#5082"
---

# pull_request_target enforcement begins December 2 (GitHub Changelog)

> First-party, dated platform change: from 2026-12-02 GitHub Actions blocks `pull_request_target` workflows by default in affected public repos unless an event policy explicitly allows them — a vendor flipping an unsafe-by-default trigger to explicit opt-in.

## Source Context

- **Type**: docs (GitHub Changelog entry, "1 minute read", labelled Actions; page header tag reads "Retired")
- **Author credibility**: Published by GitHub itself; it is the vendor's own statement of platform behavior and enforcement date, so the facts are authoritative. It is a reminder of an announcement made on 2026-11-02, with the enforcement date unchanged.
- **Scope**: Covers the default block, who is affected, exemptions, and the two remediation paths. It does NOT give policy file syntax, an enumerated list of blocked workflows, or a threat narrative/incident. Those live on two linked docs pages (default policy for `pull_request_target`; configuring event policies and Policy insights), which were not fetched for this note.

## Extracted Claims

### Claim 1: From Dec 2, 2026, GitHub Actions blocks `pull_request_target` workflows by default in affected public repositories
- **Evidence**: First-party changelog statement with a specific enforcement date.
- **Confidence**: settled
- **Quote**: "Starting Wednesday, December 2, 2026, GitHub Actions will block"
- **Our assessment**: Shipped per changelog. The sentence continues "`pull_request_target` workflows by default in affected public repositories unless an applicable GitHub Actions event policy explicitly allows them." Default-deny with a policy-based allow is the key control shape. "Affected" is not defined on this page.

### Claim 2: The reason is that `pull_request_target` runs in the base repo's context with secrets, so running untrusted fork code there is dangerous
- **Evidence**: Vendor's stated rationale; no incident or metrics cited.
- **Confidence**: settled
- **Quote**: "Running untrusted code from a fork in that context can expose secrets or compromise your build pipeline."
- **Our assessment**: Matches the well-known "pwn request" class. Directly relevant to agent workflows, where the "untrusted code" may be a prompt-injected PR body or diff processed by an agent holding a token. The page itself does not mention agents.

### Claim 3: Private and internal repositories are not affected, and already-configured event policies still apply
- **Evidence**: Explicit scoping statement.
- **Confidence**: settled
- **Quote**: "Private and internal repositories aren't affected, and an applicable event policy you've already configured still applies."
- **Our assessment**: The risk model is tied to fork PRs against public repos; private repos are assumed to have a trusted contributor base. Teams that run agent workflows only on private repos see no change.

### Claim 4: Two sanctioned remediation paths: move to a safer event such as `pull_request`, or explicitly allow via an event policy scoped to specific workflow files
- **Evidence**: Prescriptive guidance in the changelog; policy mechanics not shown.
- **Confidence**: settled
- **Quote**: "If a workflow requires pull_request_target, create or update an applicable GitHub Actions event policy to explicitly allow it. You can scope the policy to specific workflow files."
- **Our assessment**: Scoping per workflow file gives least-privilege allow-listing rather than repo-wide opt-out. Note that `pull_request` from forks runs without secrets, which is the trade-off teams must accept (the page does not discuss this).

### Claim 5: Allowing the event is conditional on confirming the workflow doesn't run untrusted PR code with secrets or a privileged token
- **Evidence**: Guidance sentence; no checklist provided.
- **Confidence**: settled
- **Quote**: "Only allow the event after confirming your workflow won't execute untrusted pull request code with access to secrets or a privileged token."
- **Our assessment**: The responsibility stays with the maintainer; the platform only moves the default. The page gives no verification method.

### Claim 6: "Policy insights" lets maintainers find blocked runs before/after enforcement
- **Evidence**: Operational pointer only.
- **Confidence**: emerging
- **Quote**: "check Policy insights for blocked workflow runs."
- **Our assessment**: Useful as an observability hook for the migration, but the page doesn't describe what Policy insights shows beyond blocked runs.

### Claim 7: The change applies to affected public repos on GitHub Free, Team, and Enterprise Cloud
- **Evidence**: Plan scope statement.
- **Confidence**: settled
- **Quote**: "This change will apply to affected public repositories on GitHub Free, GitHub Team, and GitHub Enterprise Cloud."
- **Our assessment**: Plan-wide, not opt-in per org. GitHub Enterprise Server is not mentioned.

## Concrete Artifacts

```
Source: GitHub Changelog, 2026-12-02 (verbatim excerpts)
"This is a reminder of the change we announced on November 2. The enforcement date hasn't changed."
Links on page: original announcement (2026-11-02 "pull_request_target blocked by default December 2");
docs.github.com/actions/reference/security/securely-using-pull_request_target#default-policy-for-pull_request_target;
docs.github.com/actions/how-tos/administer/control-workflow-execution (event policies, Policy insights)
```

No policy YAML/UI syntax is given on the page.

## Cross-References

- **Corroborates**: `blog-ghaw-weekly-2026-11-16.md` Claim 5 and `blog-ghaw-weekly-2026-11-30.md` Claim 4 (gh-aw independently defaults `pull_request_target` to same-repo PRs; forks need explicit allow-list) — same default-deny posture at the tool layer. `blog-ghaw-weekly-2026-11-09.md` Claim 1 (v1.2.0 fork opt-in for `pull_request_target`).
- **Extends**: `blog-ghaw-weekly-2026-03-30.md` Claim 2 (stripping secret-bearing env vars in `pull_request_target` workflows), `blog-ghaw-weekly-2026-08-17.md` Claim 6 (confused-deputy protection extended to `pull_request_target`), and `blog-ghaw-weekly-2026-10-12.md` Claim 6 (strict-mode `pull_request_target` checkout policy): those are gh-aw-level mitigations; this is the platform-level default that sits beneath them.
- **Contradicts**: None found.
- **Novel**: The platform-wide (non-agentic) Actions default, its enforcement date, plan scope, and the event-policy opt-in mechanism; none of the existing notes record these.

## Guide Impact

- **Chapter 06 (Security / threat model)**: Add a dated, vendor-shipped example that platforms are moving unsafe-by-default triggers to explicit opt-in; the guide has no current `pull_request_target` coverage. Advise agent-on-PR workflows for public repos to use `pull_request` or a scoped event policy, with the page's condition on secrets/privileged tokens. Label as "shipped per changelog".
- **Chapter 02 (harness/CI)**: Optional one-line cross-reference that fork-triggered agent workflows on public repos may now be blocked by default and should be checked via Policy insights.

## Extraction Notes

- The page is a short reminder (~8 sentences); only 7 claims exist and several are scoping facts. Page text was read in full from the raw HTML.
- Linked docs (default policy page, event policy configuration) were not fetched; nothing here infers their syntax.
- The page header label "Retired" is GitHub's changelog category and refers to the old default behavior, not this source's status.
