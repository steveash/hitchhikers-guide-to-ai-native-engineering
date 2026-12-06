---
source_url: https://github.blog/changelog/2026-10-10-new-controls-and-chat-improvements-in-copilot-for-jetbrains
source_type: docs
title: "New controls and chat improvements in Copilot for JetBrains"
author: GitHub (official changelog)
date_published: 2026-10-10
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: emerging
issue: "#4053"
---

# New controls and chat improvements in Copilot for JetBrains

> GitHub's Oct 10, 2026 JetBrains release lets enterprises set a managed default agent model and adds an MCP setting to disable automatic server startup for Copilot and Claude servers, alongside UX and quality items.

## Source Context

- **Type**: docs (official GitHub changelog entry)
- **Author credibility**: First-party GitHub announcement; authoritative on what shipped, but terse. It names no setting keys, versions, or defaults.
- **Scope**: Two configuration changes (managed default model; MCP startup control), one workflow feature (Fix from diagnostics), UX and quality lists, and a deprecation (JetBrains IDE 2025.1). Only the changelog page was read; it has no sub-pages worth following.

## Extracted Claims

### Claim 1: Enterprise admins can set any available Copilot agent model as the default for new conversations via managed settings
- **Evidence**: Official changelog statement; no config example or key name.
- **Confidence**: emerging (first-party, newly shipped, undocumented key)
- **Quote**: "Enterprise administrators can now use managed settings to choose any available Copilot agent model as the default"
- **Our assessment**: This extends the managed-settings surface to model choice. The page says users can still pick a model explicitly, so it is a default, not an enforcement. It is not the same as a model allowlist. The Aug 2026 JetBrains note's supported-keys table lists no `permissions.model` for JetBrains, so this may be the JetBrains-side counterpart; the changelog does not say. Needs verification against the reference doc.

### Claim 2: A new MCP setting disables automatic server startup for Copilot and Claude MCP servers
- **Evidence**: Official changelog statement; no key name or scope given.
- **Confidence**: emerging
- **Quote**: "A new MCP setting lets you disable automatic server startup for Copilot and Claude"
- **Our assessment**: The page says this controls when configured tools become active. It is a user-level or IDE-level control, not stated to be admin-enforceable. It complements `allowedMcpServers`/`deniedMcpServers` (Aug 2026 note, Claim 3): those govern which servers may connect, while this governs when they start. The mention of "Claude" suggests the plugin reads Claude-format MCP configs. It is useful for teams with many project-level MCP configs, since servers don't launch just from opening a repo.

### Claim 3: Diagnostics intention menus gain a Fix action that opens inline chat and has Copilot repair the issue
- **Evidence**: Official changelog statement; feature description only.
- **Confidence**: emerging
- **Quote**: "Diagnostic intention menus now include a Fix action that opens inline chat and asks Copilot to repair the issue."
- **Our assessment**: Background item. It routes IDE diagnostics (compiler/inspection errors) into an agent loop, a small instance of feeding deterministic checks to the model.

### Claim 4: Support for JetBrains IDE 2025.1 has ended
- **Evidence**: Deprecation notice.
- **Confidence**: settled
- **Quote**: "GitHub Copilot has ended support for JetBrains IDE 2025.1. You now need JetBrains IDE 2025.2 or later to use the plugin."
- **Our assessment**: A practical constraint for fleets pinning IDE versions. It parallels the client-version forcing in the Oct 13 enforcement note (Claim 6).

## Concrete Artifacts

No code or config was published. Page structure (headings): What's new → Enterprise-managed default models; Faster fixes from diagnostics; More control over MCP server startup; User experience enhancements; Quality improvements; Deprecation.

UX/quality items (background only, summarized, not quoted): account labels and Switch Account, grouping of chat messages by turn, copy/edit on user messages, Go Back after migration command, and fixes to language server startup, model/provider switching, MCP configuration, customization refreshes, worktrees.

## Cross-References

- **Corroborates**: `docs-github-copilot-jetbrains-enterprise-managed-settings-aug2026.md` (Claim 3: MCP governance in JetBrains) in direction. Both widen centrally managed control in JetBrains.
- **Contradicts**: none found.
- **Extends**: `docs-github-copilot-jetbrains-enterprise-managed-settings-aug2026.md` (Claim 6: it lists no model key for JetBrains; this entry adds a managed default model). `docs-github-copilot-enterprise-managed-settings-enforcement-oct2026.md` (Claim 6: forced client updates; same pattern as the 2025.1 drop).
- **Novel**: Managed *default model* for new conversations in JetBrains; an MCP auto-start toggle.

## Guide Impact

- **Chapter 02**: Where the guide discusses MCP scoping, add that auto-start can now be disabled in Copilot for JetBrains, so tool exposure can be gated at activation time as well as by allow/deny lists. Mark the key name as unverified.
- **Chapter 05**: In enterprise rollout guidance, note that admins can set a default agent model centrally (default, not lock). Cite with the Aug 2026 note and flag the allowlist-vs-default distinction.

## Extraction Notes

- Read only the single changelog page. The fetch tool summarized the page, so quoted strings come from its excerpts and should be spot-checked against the live page. The exact wording of Claims 1-2 is the most worth verifying.
- Setting key names are not given in the source; none are invented here.
- No contradiction was found, so no contradiction issue was filed.
