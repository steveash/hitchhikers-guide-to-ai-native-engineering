---
source_url: https://github.blog/changelog/2026-12-04-require-expiring-user-tokens-for-new-github-apps-and-oauth-apps-ga-ga/
source_type: docs
title: "New GitHub Apps and OAuth apps require expiring user tokens"
author: GitHub (official changelog)
date_published: 2026-12-04
date_extracted: 2026-12-08
last_checked: 2026-12-08
status: current
confidence_overall: settled
issue: "#5458"
---

# New GitHub Apps and OAuth Apps Require Expiring User Tokens

> From January 5, 2027, newly registered GitHub Apps and OAuth apps can only issue 8-hour expiring user access tokens (refresh-token flow mandatory, opt-out removed), so any agent or tool acting on a user's behalf through a new app must implement refresh handling.

## Source Context

- **Type**: docs (GitHub changelog, ~1 minute read, plus the linked "Refreshing user access tokens" docs page)
- **Author credibility**: First-party GitHub announcement; authoritative for the policy and its dates. Says nothing about agents specifically.
- **Scope**: User-to-server tokens for newly registered GitHub Apps and OAuth apps on GitHub.com and GHE.com. Does not cover installation tokens (covered in the adjacent Copilot server-to-server note), existing apps, or any agent-specific guidance. The agent-related implications in this note are our inference, labeled as such.

## Extracted Claims

### Claim 1: From January 5, 2027, new GitHub Apps and OAuth apps support only expiring user access tokens; existing tokens are unaffected
- **Evidence**: Dated first-party policy statement.
- **Confidence**: settled
- **Quote**: "Starting January 5, 2027, newly registered GitHub Apps and OAuth apps support only expiring user access tokens. Tokens issued before then aren't affected."
- **Our assessment**: Clear and checkable. Scope is "newly registered" apps; apps registered earlier keep whatever setting they have.

### Claim 2: The opt-out of user token expiration is removed at registration
- **Evidence**: Changelog; expiry was already the default and only the opt-out goes away.
- **Confidence**: settled
- **Quote**: "When you register a new GitHub App or OAuth app starting January 5, 2027, the setting to opt out of user token expiration will no longer be available."
- **Our assessment**: A shift from a secure default to an enforced one. Teams that scaffold quick agent integrations with non-expiring tokens lose that shortcut for new apps.

### Claim 3: The stated rationale is limiting exposure from leaked bearer tokens
- **Evidence**: Design rationale only; no incident data.
- **Confidence**: settled (as stated rationale)
- **Quote**: "A non-expiring token stays valid until it's revoked, so a leaked token can be used indefinitely."
- **Our assessment**: Sound and widely accepted. This is the same short-lived-credential principle as the installation-token note, applied to user tokens.

### Claim 4: Access tokens for new apps live 8 hours and are renewed via refresh token without user re-login
- **Evidence**: Changelog; the docs page adds the refresh token lifetime (six months).
- **Confidence**: settled
- **Quote**: "User access tokens for new apps expire after eight hours. Your app uses the refresh token it receives to get a new access token without asking the user to sign in again."
- **Our assessment**: An 8-hour lifetime is short enough that an unattended or long-running agent holding a user token will cross an expiry. The refresh path is non-interactive, so headless agents can cope, but only if they implement it.

### Claim 5: Developers must verify refresh-flow support in their app or auth SDK before registering
- **Evidence**: Changelog guidance.
- **Confidence**: settled
- **Quote**: "If you're building a new app, make sure your app or authentication SDK supports the refresh token flow before you register it."
- **Our assessment**: The migration burden falls on app and SDK authors. Our inference: agent frameworks or MCP servers that hard-code a single static GitHub token or lack a refresh loop will break for new apps.

### Claim 6: Refresh tokens are single-use and expire after six months (linked docs)
- **Evidence**: Docs page "Refreshing user access tokens".
- **Confidence**: settled
- **Quote**: "The user access token expires after eight hours, and the refresh token expires after six months."
- **Our assessment**: The docs also say "Once you use a refresh token, that refresh token and the old user access token will no longer work." Rotation on use means two concurrent agent processes sharing one credential can race and invalidate each other. That consequence is our inference from the docs, not stated by GitHub. A refresh token unused for six months forces an interactive re-auth via web or device flow.

### Claim 7: The change applies to both GitHub.com and GHE.com
- **Evidence**: Changelog.
- **Confidence**: settled
- **Quote**: "This change applies to GitHub.com and GHE.com starting January 5, 2027."
- **Our assessment**: Includes data-residency cloud enterprise. The docs page note only mentions GitHub.com, so GHES is unaddressed.

## Concrete Artifacts

```
Source: GitHub Docs, "Refreshing user access tokens"
Refresh request: POST https://github.com/login/oauth/access_token
Parameters: client_id (required); client_secret (required unless the token
was generated via device flow); grant_type=refresh_token; refresh_token
Opt-in for a single authorization on non-expiring apps: request scope offline_access
Revoke pre-existing non-expiring tokens: DELETE /applications/CLIENT_ID/token
```

Key lifetimes: user access token 8 hours; refresh token 6 months (docs page).

## Cross-References

- **Corroborates**: `docs-github-copilot-server-to-server-authentication.md`. It states "Installation tokens expire after one hour." (Claim 4). Both show GitHub moving agent-adjacent credentials to short-lived, rotating forms.
- **Contradicts**: None found.
- **Extends**: `docs-github-copilot-server-to-server-authentication.md`. That note covers installation tokens (org-owned app identity); this one covers the user-to-server token lifecycle for apps acting on behalf of a user.
- **Novel**: Mandatory 8-hour user token expiry and single-use refresh-token rotation for new apps, effective 2027-01-05.

## Guide Impact

- **Security chapter (`guide/security.md`)**: In the agent credential and identity section, add that GitHub will enforce expiring (8 h) user tokens with rotating refresh tokens for new apps from 2027-01-05, and pair it with the installation-token (1 h) guidance. Practical advice: unattended agents should either use app installation identity or implement refresh with a single owner of the refresh token.
- **`guide/ref-github-agentic-workflows.md`**: Only relevant if workflows authenticate as a user-token OAuth/GitHub App; no change is evidenced by this source alone.

## Extraction Notes

- Read the full changelog (fetched from the page HTML for verbatim text) and the linked "Refreshing user access tokens" docs page. The second linked page ("Authorizing OAuth apps") was not read.
- The source contains no agent-specific content; agent implications are labeled inferences. The Prospector's question about headless failure modes is not answered by GitHub in these pages.
