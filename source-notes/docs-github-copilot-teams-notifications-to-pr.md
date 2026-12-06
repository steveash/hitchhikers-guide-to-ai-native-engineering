---
source_url: https://github.blog/changelog/2026-10-23-turn-notifications-into-code-with-github-copilot-in-teams
source_type: docs
title: "Turn notifications into code with GitHub Copilot in Teams"
author: GitHub (official changelog)
date_published: 2026-10-23
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: emerging
issue: "#4313"
---

# Turn notifications into code with GitHub Copilot in Teams

> A short GitHub changelog entry that consolidates the Teams "GitHub notifications" app and the Copilot integration into one "GitHub" app, and shows a notification-to-PR loop in which a human still reviews, tests, and merges.

## Source Context

- **Type**: docs (GitHub official changelog, Oct 23, 2026; labeled "Improvement", 1-minute read, tags "Client Apps" and "Copilot").
- **Author credibility**: First-party GitHub. Authoritative for app naming and retirement dates. Gives no adoption data, metrics, or security analysis.
- **Scope**: Very short. It covers the app consolidation, the legacy app retirement, and a three-step notification-to-PR example. It does not cover shared-session mechanics, identity, permissions, or billing. Those are in `docs-github-copilot-teams-shared-agentic-work.md`.

## Extracted Claims

### Claim 1: Notifications and Copilot are consolidated into one GitHub app in Teams, replacing the former "GitHub notifications" app
- **Evidence**: First-party changelog statement. No screenshots or configuration detail in the text.
- **Confidence**: settled
- **Quote**: "Explore the new GitHub app in Microsoft Teams, previously called GitHub notifications. If you already have GitHub notifications installed, update the app to the latest version. Your existing notification capabilities will continue to work."
- **Our assessment**: Notification delivery and agent action now sit in one app. Teams that installed only the notifications app get Copilot by updating it, and existing notification behavior is stated to be preserved.

### Claim 2: The legacy GitHub app will be renamed "GitHub (deprecated)" and retired on November 16, and users must install the consolidated app to keep using Copilot in Teams
- **Evidence**: Dated first-party deprecation notice. The year is not stated in the body. The post is dated Oct 23, 2026, so Nov 16 is presumably 2026.
- **Confidence**: settled
- **Quote**: "If you use the legacy GitHub app, which will be renamed “GitHub (deprecated)” and retired on November 16, install the consolidated GitHub app using the link above to continue using Copilot in Teams."
- **Our assessment**: This is a concrete migration deadline. The earlier Teams note (Aug 2026) says "Install the GitHub app for Microsoft Teams" without distinguishing app generations. Anyone following older instructions could have the legacy app. As of the extraction date (2026-12-06) the retirement date has passed, so the legacy app should be gone.

### Claim 3: In the consolidated app, setup is to mention @GitHub, follow prompts to connect a GitHub account, and select a repository
- **Evidence**: One sentence in the changelog.
- **Confidence**: settled
- **Quote**: "In the consolidated app, mention @GitHub and follow any prompts to connect your GitHub account and select a repository."
- **Our assessment**: This matches the account-link and default-repository steps in the earlier note (Claim 8 there). This post adds no new setup mechanics.

### Claim 4: Copilot can be triggered from notifications in channels, group chats, or private chats
- **Evidence**: Changelog description of the feature.
- **Confidence**: settled
- **Quote**: "Get notified in channels, group chats, or private chats, then @mention GitHub to turn updates into action."
- **Our assessment**: The entry point is now a GitHub event notification already in the chat, not only a human discussion. Per the earlier note (Claim 4), shared contexts attribute PRs to the app identity, and DMs use the personal account. This post does not mention that distinction.

### Claim 5: The documented loop is bug report notification, then @github investigates, fixes, and opens a PR, then the team reviews, tests, and merges
- **Evidence**: Three-step example ("Get notified", "Take action", "Review and ship") with no transcripts or metrics.
- **Confidence**: anecdotal (illustrative example, no measured outcomes)
- **Quote**: "@github investigates the issue, fixes the bug, and creates a pull request."
- **Our assessment**: The loop keeps the human gate after the agent opens the PR. The final step says "Your team reviews, tests, and merges the fix". Nothing here describes merge automation. It is consistent with the extra-approval ruleset in the earlier note (Claim 5 there). This post does not mention that control.

### Claim 6: The product goal is to ship code faster without leaving the conversation
- **Evidence**: Marketing framing, with no measurement.
- **Confidence**: anecdotal
- **Quote**: "helping teams turn issues into fixes and ship code faster without leaving the conversation."
- **Our assessment**: This is a vendor speed claim and nothing supports it. Use it only as an indicator of design intent.

## Concrete Artifacts

```
Turn an issue notification into a pull request
Get notified: A bug report arrives in Teams.
Take action: @github investigates the issue, fixes the bug, and creates a pull request.
Review and ship: Your team reviews, tests, and merges the fix.

Source: https://github.blog/changelog/2026-10-23-turn-notifications-into-code-with-github-copilot-in-teams
```

Timeline: legacy GitHub app renamed "GitHub (deprecated)" and retired November 16 (same source).

## Cross-References

Claim numbers below were checked against the numbered headings in `docs-github-copilot-teams-shared-agentic-work.md`.

- **Corroborates**: `docs-github-copilot-teams-shared-agentic-work.md` Claim 1 (@GitHub mention starts a session in channel, thread, or DM) and Claim 8 (repository selection).
- **Contradicts**: None found.
- **Extends**: `docs-github-copilot-teams-shared-agentic-work.md`. It adds the notification-triggered entry point, the app consolidation, and the legacy retirement. Loosely related: `docs-github-copilot-slack-shared-agentic-work.md` (the Slack counterpart).
- **Novel**: The app naming history (GitHub notifications to GitHub, legacy to "GitHub (deprecated)") and the Nov 16 retirement date. Also the notification-to-PR example with an explicit human review/test/merge step.

## Guide Impact

- **Chapter 01**: Where Teams `@GitHub` is described, add that event notifications (for example a bug report) can be the trigger, not only human discussion. The example flow is notification, agent PR, human review.
- **Chapter 05**: Add a rollout note that the legacy Teams GitHub app was retired Nov 16 (2026). Teams must use the consolidated "GitHub" app, and existing notification setups are updated in place.

## Extraction Notes

- The page was fetched via curl and the article text read in full. It is about 150 words and has no linked substantive sub-pages. The Prospector asked for incremental content only, so shared-session mechanics are not restated.
- Quotes were copied verbatim from the page text. The page uses curly quotes around "GitHub (deprecated)".
- The source is thin by nature. Confidence is rated "emerging" because it is first-party, has no metrics, and the integration was in preview when the earlier note was written. A Nov 6 related post ("@GitHub in Slack and Teams is generally available") appears in the page's related-posts list but was not fetched. It may update the preview status.
