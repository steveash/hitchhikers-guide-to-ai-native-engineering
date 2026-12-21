---
source_url: https://blog.github.com/changelog/2026-12-18-github-apps-now-trust-actions-workflows-as-credentials/
source_type: docs
title: "GitHub Apps now trust Actions workflows as credentials"
author: GitHub
date_published: 2026-12-18
date_extracted: 2026-12-21
last_checked: 2026-12-21
status: current
confidence_overall: emerging
issue: "#5802"
---

# GitHub Apps now trust Actions workflows as credentials

> GitHub's public-preview workload federation lets an Actions workflow exchange its OIDC token for a short-lived GitHub App installation token, removing the stored app private key from Actions secrets, with narrow per-workflow trust policies.

## Source Context

- **Type**: docs (first-party GitHub changelog entry, plus the linked "Security hardening with workload federation in GitHub Apps" docs page)
- **Author credibility**: GitHub, the platform vendor; authoritative on its own feature behaviour. No independent evaluation or adoption data.
- **Scope**: Covers the preview feature's setup, limits and cleanup advice. Does not cover agent-specific threat models, claim-matching syntax (the docs page does not list policy claim names or wildcard rules), or GA timing.
- **Sources read**: the changelog entry and the docs hardening page. The changelog body is short. The "creating a workload federation policy" page was not fetched. Fetch tooling returned summaries, so quotes are limited to one sentence the tool returned in quotation marks; other claims are marked no direct quote.

## Extracted Claims

### Claim 1: GitHub Apps can now authenticate from Actions with an OIDC token instead of a stored private key (public preview)
- **Evidence**: First-party changelog dated 2026-12-18; labelled Actions / Application Security.
- **Confidence**: emerging (vendor announcement; preview status)
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: A trusted workflow uses its OIDC token to get a short-lived installation access token for the app, so the app private key need not live in Actions secrets. This applies the OIDC-federation pattern to GitHub's own app credentials. It is a preview, so the guide should not call it settled.

### Claim 2: Trust is granted by narrow policies: each policy trusts one workflow file on one branch
- **Evidence**: Docs page. The changelog also says each app can have up to 10 policies, and that a policy names repository, workflow file, branch and allowed trigger events.
- **Confidence**: emerging
- **Quote**: "Each policy trusts a single workflow file running on a single branch."
- **Our assessment**: This is a least-privilege design. Trust is bound to a specific file and branch, not a whole repo or org, which is stricter than a repo-wide trust subject. It limits the blast radius of the "any code in the job can mint a token" problem. The cap of 10 policies per app may limit fan-out for large fleets.

### Claim 3: Only org-owned private apps, within the same org, with GitHub Actions as the sole issuer, are supported
- **Evidence**: Changelog "limitations" and docs constraints.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: The feature does not yet cover public or cross-org apps, or external issuers. This is a real adoption limit for marketplace-style apps and multi-org setups.

### Claim 4: Setup requires id-token: write, client-id (not app-id), and actions/create-github-app-token v3.5.0+ with no private-key input
- **Evidence**: Docs workflow requirements and Before/After example (Before pins v3.4.0 with a private key secret).
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: The migration is small: add `id-token: write`, switch to `client-id`, drop the key. Because `id-token: write` is required, the existing guide caveat applies. Any code in that job can request an OIDC token, so scope the permission to jobs that need it.

### Claim 5: Installation tokens carry all of the installation's permissions by default, and the workflow permissions block does not narrow them
- **Evidence**: Docs say to use `permission-*` inputs to narrow the token.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: This is a notable pitfall. A workflow author may assume `permissions:` limits the minted token, but it does not. Narrow the token explicitly with `permission-*` inputs.

### Claim 6: Only five REST endpoints accept the OIDC-based credential; other endpoints still need a private-key-signed JWT
- **Evidence**: Docs list: create installation token, get authenticated app, and get org / repo / user installation.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: The feature is mainly for minting installation tokens. Workflows that need app-level JWT calls cannot fully drop the key yet.

### Claim 7: After migrating, delete the private-key secret, and the key itself if nothing else uses it
- **Evidence**: Docs security recommendations; also the changelog's note that the static secret can be removed.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Federation only reduces risk if the old long-lived key is revoked. Leaving it valid keeps the attack surface.

### Claim 8: The failure mode is a policy mismatch
- **Evidence**: Docs troubleshooting: `401 Federated credential authentication failed` usually means the token claims match no policy.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Narrow policies fail closed. Operators must compare token claims to the policy when debugging.

## Concrete Artifacts

```
# Paraphrase of docs example (not verbatim): job on ubuntu-latest,
# permissions: contents: read, id-token: write
# step id app-token: actions/create-github-app-token@v3 (>= v3.5.0)
#   with: client-id: ${{ vars.APP_CLIENT_ID }}   # no private-key
# Before: pinned v3.4.0 with a private-key secret.
```
Attribution: docs.github.com "Security hardening with workload federation in GitHub Apps". Limits: up to 10 policies per app; five supported REST endpoints.

## Cross-References

- **Corroborates**: `blog-anthropic-workload-identity-federation.md` (Claim 3, short-lived scoped credentials replacing static keys; Claim 6 lists GitHub Actions tokens as a supported provider). Same pattern on the GitHub side.
- **Contradicts**: none found.
- **Extends**: the guide's `guide/security.md` passage on Actions `id-token: write` (sourced from `failure-wiz-agent-framework-pypi-compromise`, Claim 6). This adds a concrete mitigation shape: per-workflow-file, per-branch trust policies.
- **Novel**: policy granularity (one file, one branch, 10 per app); the `permissions:` block does not limit the minted token; the five-endpoint limit.

## Guide Impact

- **Chapter security (`guide/security.md`, ~L668–674)**: add a sentence after the `id-token: write` advice noting that GitHub Apps can now federate from Actions (public preview, 2026-12-18 changelog), so agent workflows can drop the app private-key secret. Pair it with the warning that tokens need `permission-*` narrowing, and mark it [emerging]. This is a modest addition, not a restructure.

## Extraction Notes

- Changelog body is short and has no code. Most detail came from the linked docs page.
- The fetch tool paraphrased pages; only one sentence was returned as a quote, so most claims use the no-direct-quote form. The Assayer should verify that quote against the docs page.
- The policy-creation page and community discussion #215931 were not read. Claim-matching details are unknown.
