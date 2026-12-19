---
source_url: https://github.blog/changelog/2026-12-17-sync-your-copilot-customizations-to-the-cloud-with-dotfiles/
source_type: docs
title: "Customize GitHub Copilot in the cloud with dotfiles"
author: GitHub (official changelog)
date_published: 2026-12-17
date_extracted: 2026-12-19
last_checked: 2026-12-19
status: current
confidence_overall: settled
issue: "#5743"
---

# Customize GitHub Copilot in the cloud with dotfiles

> GitHub's Dec 17, 2026 changelog adds a personal layer for Copilot cloud sessions: a `.copilot` folder in the user's dotfiles repo, mirroring the local `~/.copilot` layout, syncs personal skills, custom agents and custom instructions into cloud sessions.

## Source Context

- **Type**: docs (GitHub official changelog, "Release", 1-minute read, tagged `copilot`). Short announcement (~250 words); no code, config schema or metrics. Linked pages ("Personalizing your cloud sessions", Copilot cloud settings, Customize page) were not followed; they were not needed for the portability/surface questions raised in triage.
- **Author credibility**: GitHub product team; authoritative for stated behavior, not for edge cases (precedence, conflicts, policy interaction, security).
- **Scope**: Covers the dotfiles sync mechanism, folder layout, UI surfaces, setup steps and availability. Does NOT cover: precedence between personal, repo and org/team customizations; interaction with enterprise policy such as `strictPluginOnlyCustomization`; whether MCP servers, hooks or plugins sync (only skills, agents, instructions are named); private-dotfiles-repo access scoping; or any conflict resolution.

## Extracted Claims

### Claim 1: Personal skills, custom agents and custom instructions can now be carried into Copilot cloud sessions via the user's dotfiles repository
- **Evidence**: Product announcement; available now on github.com and GHE Cloud.
- **Confidence**: settled
- **Quote**: "You can now bring your personal skills, custom agents, and custom instructions into Copilot in the cloud by pushing them to your dotfiles repository."
- **Our assessment**: Makes the personal layer portable between local and cloud harness runs. Buy as a description of the feature; no data on adoption or behavior.

### Claim 2: Customizations follow the user across cloud sessions regardless of the client used to start them
- **Evidence**: Stated behavior; github.com and GitHub Mobile are named.
- **Confidence**: settled
- **Quote**: "Your customizations follow you across cloud sessions, no matter which client you use to start them, including github.com and GitHub Mobile."
- **Our assessment**: Notable because mobile-started sessions get the same personal harness configuration. Whether every client truly honors them is untested by this source.

### Claim 3: The gap being closed: personal customizations were local-only, and repo-defined skills/agents were not personal or cross-project
- **Evidence**: Stated "Previously" description of the prior limitation.
- **Confidence**: settled
- **Quote**: "Previously, customizations saved in your"
- **Our assessment**: The quote is truncated at the inline `~/.copilot` code element; the full sentence reads "Previously, customizations saved in your ~/.copilot directory were only available locally." The following sentence states "Skills and agents defined in a repository were available in cloud sessions for that repository, but weren’t personal to you or available across your projects." Together these describe a two-scope gap (local-personal vs. cloud-repo) that this feature fills with cloud-personal.

### Claim 4: The mechanism is a `.copilot` directory in the dotfiles repo, which may be the same repo used for Codespaces dotfiles
- **Evidence**: Stated mechanism.
- **Confidence**: settled
- **Quote**: "Copilot in the cloud reads a"
- **Our assessment**: Quote truncated at the inline code element; full text is "Copilot in the cloud reads a .copilot directory from your dotfiles repository, the same repository you may already use for Codespaces dotfiles." Reusing the Codespaces dotfiles convention means no new distribution mechanism: plain git, versionable and reviewable.

### Claim 5: The cloud folder layout is identical to the local `.copilot` layout
- **Evidence**: Stated; no schema shown.
- **Confidence**: settled
- **Quote**: "follow the same folder structure as your local"
- **Our assessment**: Quote is a fragment adjacent to inline code (full: "Personal skills, custom agents, and custom instructions follow the same folder structure as your local .copilot directory."). Implies a single authoring format for local and cloud; the practical test is copying a working local dir into dotfiles unchanged.

### Claim 6: Synced customizations are visible in the Customize page "Installed" tab and custom agents in the github.com cloud-session agent picker
- **Evidence**: UI description.
- **Confidence**: settled
- **Quote**: "Custom agents also appear in the agent picker when you start a cloud session from github.com."
- **Our assessment**: Skills appear in the Installed tab but are not stated to appear in the picker (picker is agents only). Gives a way to verify sync worked.

### Claim 7: Setup is opt-in: choose/create a dotfiles repo, then enable "Sync your customizations to the cloud" in Copilot cloud settings
- **Evidence**: Three-step "To get started" list; docs provide a prompt to run in a local Copilot session to help set up the repo.
- **Confidence**: settled
- **Quote**: "Go to"
- **Our assessment**: Quote is a fragment before inline links; the full step is "Go to Copilot in the cloud settings, select your dotfiles repository, and enable Sync your customizations to the cloud." Opt-in per user, with a single selected repo. The "run this prompt in a local Copilot session" setup is itself an example of using the agent to bootstrap its own configuration.

### Claim 8: Availability is github.com and GitHub Enterprise Cloud now; GHES 3.25 will support it
- **Evidence**: Stated availability.
- **Confidence**: settled
- **Quote**: "This is available now on github.com and GitHub Enterprise Cloud, and will be supported in GitHub Enterprise Server 3.25."
- **Our assessment**: Not tied to a licence tier in the text. Enterprise admins' controls over this are not mentioned (see Cross-References).

## Concrete Artifacts

```
Source: GitHub Changelog, 2026-12-17 ("To get started")
1. Create a personal repository for your dotfiles, or use one you already have.
   (Optional: copy the prompt in "Personalizing your cloud sessions" and run it in a local Copilot session.)
2. Go to Copilot in the cloud settings, select your dotfiles repository, and enable
   "Sync your customizations to the cloud".
3. View your synced customizations on the Customize page.

Layout (per source): <dotfiles-repo>/.copilot/  — same folder structure as local ~/.copilot
```

## Cross-References

- **Corroborates**: `source-notes/docs-github-copilot-team-default-plugins.md` frames team defaults as a middle layer "between individual customization and organization-wide policy" (its Claim 1); this note supplies the individual layer of that stack, now reaching cloud sessions.
- **Contradicts**: None found. Possible tension with `source-notes/docs-github-copilot-strict-plugin-only-customization.md` (its Claim 1 and Claim 2: admins can block user-sourced standalone customizations) is unresolved rather than contradicted: this source is silent on whether dotfiles-synced customizations count as "user" sourced and are blocked. No contradiction issue filed.
- **Extends**: `source-notes/docs-github-copilot-chat-agent-sessions.md` (cloud agent sessions): adds how personal configuration reaches those sessions.
- **Novel**: Dotfiles-repo as the distribution mechanism for personal harness config to cloud agents; cloud-personal scope as distinct from repo-scoped and local-personal.

## Guide Impact

- **guide/harness.md**: Where personal vs. repo-scoped customization is discussed, add Copilot's three scopes (local `~/.copilot`, repo-defined, and dotfiles-synced personal for cloud), citing this note. Treat as "emerging" for cross-tool guidance since only one vendor's mechanism is shown.
- **guide/ref-other-harnesses.md**: In the Copilot entry, note that `.copilot` in a dotfiles repo syncs skills, agents and instructions to cloud sessions (github.com, GitHub Mobile), available on GHE Cloud with GHES 3.25 planned.
- **Open question for the Smith**: do not claim precedence or policy behavior; the source does not state it.

## Extraction Notes

- Read the full changelog page (fetched raw HTML and stripped tags to get exact text, since inline code elements split sentences). Quotes in Claims 3, 4, 5 and 7 are deliberately contiguous fragments ending at inline code/link boundaries; the full sentences are given in the assessment lines.
- Did not follow linked docs. Source is very short; claim count reflects its actual content.
- Cross-references verified against the numbered claims in the cited notes (team-default-plugins Claim 1; strict-plugin-only Claims 1 and 2).
