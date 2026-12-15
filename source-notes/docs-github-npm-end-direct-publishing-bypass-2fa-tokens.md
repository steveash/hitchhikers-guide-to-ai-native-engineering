---
source_url: https://blog.github.com/changelog/2026-12-14-npm-ending-bypass-2fa-direct-publishing-feb-28-2027-whats-next-ga/
source_type: docs
title: "npm to end direct publishing with bypass-2FA tokens"
author: GitHub (Changelog; no individual author named)
date_published: 2026-12-14
date_extracted: 2026-12-15
last_checked: 2026-12-15
status: current
confidence_overall: settled
issue: "#5624"
---

# npm to end direct publishing with bypass-2FA tokens

> GitHub announces that npm targets 2027-02-28 to expire all bypass-2FA granular access tokens with direct-publishing access, leaving trusted publishing, staged publishing, or direct publishing with 2FA as the remaining paths, which matters for any autonomous or CI release agent holding a long-lived token.

## Source Context

- **Type**: docs (GitHub changelog entry, label "Supply Chain Security", one-minute read)
- **Author credibility**: First-party announcement from GitHub, which operates npm. It is authoritative on the policy and date. It gives no rationale or threat data.
- **Scope**: Covers only the policy change, the effective date and the migration options. It has no commands, config or metrics. It links to the npm trusted-publishers docs, the staged-publishing docs and a GitHub Community roadmap discussion (discussions/215216). Those were not fetched or verified for this note.

## Extracted Claims

### Claim 1: npm is targeting 2027-02-28 to end direct publishing with bypass-2FA granular access tokens
- **Evidence**: Official GitHub changelog entry dated 2026-12-14. The wording is "targeting", not a firm commitment.
- **Confidence**: settled (as a stated plan); the date is a target
- **Quote**: "npm is targeting"
- **Our assessment**: The date is a target, so the guide should say "targeted" and not state it as fixed. The effective date of February 28, 2027 appears in the page as a separate element; the quote above is the contiguous fragment from the same sentence.

### Claim 2: On the effective date, all affected tokens expire automatically
- **Evidence**: Stated policy; no staged deprecation of individual tokens is described.
- **Confidence**: settled
- **Quote**: "npm will automatically expire all bypass-2FA GATs with direct-publishing access."
- **Our assessment**: This is a hard cutoff. Release agents and CI jobs with long-lived bypass-2FA tokens will fail at publish time and with no gradual warning. They need inventory and migration before the date.

### Claim 3: Trusted publishing is the path for keeping unattended direct publishing from CI
- **Evidence**: Recommendation in the changelog; links to docs.npmjs.com/trusted-publishers (not fetched).
- **Confidence**: settled
- **Quote**: "switch to"
- **Our assessment**: The full sentence is "If your workflow uses one of these tokens, switch to trusted publishing to keep publishing directly from CI." This replaces a stored secret with CI-identity-based publishing, which also removes the long-lived credential that infostealers and compromised accounts abuse. The quote above is only a fragment; the full wording lives in the page.

### Claim 4: Staged publishing keeps a human 2FA approval on every release
- **Evidence**: The changelog describes a new bypass-2FA GAT usable only for staged publishing.
- **Confidence**: settled
- **Quote**: "where a maintainer approves each release with 2FA."
- **Our assessment**: This is the human-in-the-loop option. An agent can build and stage a release but cannot complete it. That fits agent workflows where publishing is the irreversible step.

### Claim 5: Direct publishing with 2FA remains available
- **Evidence**: Single sentence in the changelog.
- **Confidence**: settled
- **Quote**: "Direct publishing with 2FA remains available."
- **Our assessment**: This is the interactive-human path. It does not suit autonomous agents, since 2FA requires a person.

### Claim 6: The migration is incomplete, and npm invites blocker reports through a roadmap discussion
- **Evidence**: The page points to a GitHub Community discussion for "planned improvements to staged and trusted publishing" and for sharing blockers.
- **Confidence**: emerging
- **Quote**: "for planned improvements to staged and trusted publishing and to share migration blockers."
- **Our assessment**: The alternatives are not yet feature-complete, so teams with unusual pipelines (e.g., non-GitHub CI, monorepo multi-package releases) should track the roadmap discussion before February 2027.

## Concrete Artifacts

```
Policy summary (from the changelog, 2026-12-14):
- Target date: February 28, 2027
- Affected: granular access tokens (GATs) that bypass 2FA and have direct-publishing access (auto-expired)
- Remaining options:
  1. Trusted publishing (direct publish from CI, no stored token)
  2. New bypass-2FA GAT for staged publishing (maintainer approves each release with 2FA)
  3. Direct publishing with 2FA
Linked: docs.npmjs.com/trusted-publishers, docs.npmjs.com/staged-publishing,
        github.com/orgs/community/discussions/215216
```

The source provides no commands or configuration.

## Cross-References

- **Corroborates**: `failure-tenable-miasma-developer-credential-economy.md` Claim 11 recommends human-gated publishing via npm CLI 11.15.0 staged publishing and scoped OIDC. This policy change makes the same direction a platform default.
- **Contradicts**: none found.
- **Extends**: `failure-microsoft-mastra-npm-supply-chain-compromise-sapphire-sleet.md` (Claim 1, one maintainer account with publish rights was enough to compromise 140+ packages) and `failure-redhat-rhsb-2026-006-redhat-cloud-services-npm-compromise.md` (Claim 7, response required token revocation of user and automation tokens). Both describe publish-credential compromise. This note covers the registry-side policy response. The changelog itself does not name those incidents as its cause.
- **Novel**: A dated registry-level deadline, and the three-way migration choice (trusted publishing, staged publishing, 2FA direct publishing).

## Guide Impact

- **Security / supply-chain chapter**: Add a dated callout that bypass-2FA npm tokens with direct-publish access are targeted to expire on 2027-02-28. Recommend trusted publishing or staged publishing for agent-driven releases, and cite this note alongside the Tenable note's Claim 11.
- **CI / release-automation guidance**: Advise that autonomous release agents should not hold long-lived publish tokens. They should stage a release for human approval or use CI trusted publishing.

## Extraction Notes

- The source is a very short changelog entry. I read the full page text, so no claims were missed, but the claim count is below the usual 5-15 target.
- The linked npm docs and the community discussion were not fetched, so no details about them are asserted.
- Page text was obtained with curl and HTML stripping because the summarizing fetch tool would not give verbatim text.
