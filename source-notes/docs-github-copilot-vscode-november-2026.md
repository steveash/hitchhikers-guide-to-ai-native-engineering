---
source_url: https://blog.github.com/changelog/2026-12-04-github-copilot-in-visual-studio-code-november-2026-releases/
source_type: docs
title: "GitHub Copilot in VS Code, November 2026 releases"
author: GitHub (official changelog)
date_published: 2026-12-04
date_extracted: 2026-12-08
last_checked: 2026-12-08
status: current
confidence_overall: emerging
issue: "#5456"
---

# GitHub Copilot in VS Code, November 2026 Releases

> GitHub's December 4, 2026 monthly VS Code roundup (v1.145–v1.148) adds agent browser control (Browser Use), an inbox-style triage view for parallel agent sessions, sandbox permission grants without leaving the sandbox, and in-chat credential prompts whose answers are routed to the requesting program rather than the model.

## Source Context

- **Type**: docs (GitHub official product changelog, "5 minutes read" monthly roundup covering VS Code v1.145–v1.148, five sections).
- **Author credibility**: GitHub's Copilot product team. Authoritative for feature existence, naming, setting names and preview/experimental status. Not a source for adoption, effectiveness, or security-assurance data; the page has no metrics.
- **Scope**: Feature-level prose with setting names. The linked full VS Code release notes (v1.145–1.148) were not fetched. The "more in November" items (inline HTML previews, model comparison updates, MCP skills, Markdown editor enhancements) are only named, not described.

## Extracted Claims

### Claim 1: Browser Use (preview) lets Copilot drive the user's default Chrome or Edge browser, including existing signed-in sessions, with humans completing sign-in and sensitive steps
- **Evidence**: Vendor feature description with setup steps (browser extension, Node.js 22+, `chat.agentHost.browserUse.enabled`, restart, `/plugin enable browser-use`).
- **Confidence**: emerging
- **Quote**: "Browser Use, now in preview, lets Copilot interact directly with the default Chrome or Edge browser, including existing signed-in sessions."
- **Our assessment**: Reusing a real signed-in browser profile is a large expansion of agent authority versus a clean headless browser. The page's mitigation is procedural (site-access approval, manual sign-in), with nothing said about scoping or auditing. Treat it as a capability to approach cautiously.

### Claim 2: Browser Use requires per-site approval and leaves sign-in and sensitive steps to the human
- **Evidence**: Single sentence in setup instructions.
- **Confidence**: anecdotal
- **Quote**: "Approve site access when prompted and complete sign-in and sensitive steps manually."
- **Our assessment**: A human-in-the-loop boundary for credentials, consistent with Claim 5. It is guidance to the user, not an enforced guarantee, and "sensitive steps" is undefined.

### Claim 3: The integrated browser can preview apps on remote agent hosts and open HTML files from remote workspaces (SSH, WSL, Dev Containers) without copying files locally (preview)
- **Evidence**: Vendor description; gated by `workbench.browser.enableRemoteProxy`.
- **Confidence**: emerging
- **Quote**: "The page and its resources load directly from trusted remote folders."
- **Our assessment**: Closes the verify-in-browser loop for agents running on remote hosts. Minor, but it shows the remote-agent topology is becoming first class.

### Claim 4: Inbox mode (experimental) organizes parallel agent sessions like an email inbox, and acknowledging a session does not stop or archive its agent
- **Evidence**: Vendor description; gated by `sessions.list.inboxEnabled` plus an Inbox toggle. Actions: Acknowledge, Put on Hold, Snooze; new activity or notification clears the acknowledgement; workspace and environment filters.
- **Confidence**: emerging
- **Quote**: "Inbox mode organizes agent sessions much like an email inbox, bringing those that need attention to the top."
- **Our assessment**: Attention management for parallel agents is the new bottleneck, and the product now models it explicitly. Pairs with the "Mark as Done" and badge features in the September roundup. Experimental, with no evidence it improves throughput.

### Claim 5: Interactive credential prompts (`sudo -A`, `ssh`, `git`) can be answered in chat, and the answer goes only to the requesting program, not the model, when the connection can send it privately
- **Evidence**: Vendor description of shipped behavior; no threat model or test evidence. Caveat in same paragraph: in some relayed sessions VS Code can't send an answer, so the user can only cancel.
- **Confidence**: emerging
- **Quote**: "the response goes only to the requesting program, not to the model, when the connection can send it privately."
- **Our assessment**: A concrete context-isolation pattern for secrets in an agent harness: the model sees the prompt, never the secret. The conditional ("when the connection can send it privately") and the cancel-only fallback show it is best-effort, and the fail-safe direction (cancel rather than leak) is the right one. Corroborates and extends the May note's terminal-only sensitive prompts.

### Claim 6: When a command is blocked by sandbox file or folder restrictions, Copilot can retry it inside the sandbox with updated permissions
- **Evidence**: Vendor description; no settings named.
- **Confidence**: emerging
- **Quote**: "Copilot can now retry it inside the sandbox with updated permissions."
- **Our assessment**: Moves from binary "run outside the sandbox or fail" to widening the sandbox narrowly. Who approves the widened permissions is covered in Claim 7.

### Claim 7: With sandbox bypass enabled, the approval dropdown can grant access for the session, workspace, or user without letting the command run outside the sandbox
- **Evidence**: Vendor description of three grant scopes.
- **Confidence**: emerging
- **Quote**: "use the approval dropdown to grant access for the session, workspace, or user without allowing the command to run outside the sandbox."
- **Our assessment**: Scoped, persistent grants are convenient but "user" scope makes a one-off approval durable across all projects. The page doesn't say how grants are listed or revoked.

### Claim 8: Chat windows (preview) let chats open in separate windows, each holding chats from one or more sessions, restored after restart
- **Evidence**: Vendor description; gated by `sessions.chatWindows.enabled`.
- **Confidence**: anecdotal
- **Quote**: "Each window can contain multiple chats from one or more sessions, with a customizable layout that fits the task."
- **Our assessment**: UI ergonomics for parallel work. Extends the August side-by-side chat layout (Claim 1 of that note).

### Claim 9: A redesigned Remote Environments editor shows connection status, last activity and OS, and "Share as GitHub Environment" makes a host's sessions reachable from another device or Copilot client
- **Evidence**: Vendor description; includes Troubleshoot flow with diagnostic report.
- **Confidence**: emerging
- **Quote**: "This makes its agent sessions accessible from another device or supported Copilot client."
- **Our assessment**: Operational tooling for the remote Agent Host model described in the May and Universe notes. Sharing a host exposes its sessions to other devices, but the page doesn't discuss access control.

### Claim 10: Experimental Dev Container creation for agent sessions gives agents separate Linux workspaces without writing a container configuration
- **Evidence**: Vendor description; gated by `chat.agentHost.devContainer.environments.enabled`, requires a connected host with Docker.
- **Confidence**: anecdotal
- **Quote**: "run agents in separate Linux workspaces without writing a container configuration."
- **Our assessment**: Zero-config isolation lowers the barrier to per-task environments. This is container isolation of the workspace, not a permission sandbox, and the page doesn't say what network or credential access the container has.

## Concrete Artifacts

```
Settings named on the page (GitHub changelog, 2026-12-04):
chat.agentHost.browserUse.enabled          # Browser Use (preview); also needs GitHub Copilot browser extension + Node.js 22+ on PATH
/plugin enable browser-use                 # in a local Copilot harness session
workbench.browser.enableRemoteProxy        # remote HTML preview in integrated browser (preview)
sessions.list.inboxEnabled                 # exposes Inbox toggle (experimental)
sessions.chatWindows.enabled               # chat windows (preview, Stable)
chat.agentHost.devContainer.environments.enabled   # Dev Containers for agent sessions (experimental)
```

```
Inbox actions (GitHub changelog, 2026-12-04): Acknowledge | Put on Hold | Snooze
"New activity or a new notification clears the acknowledgement. Acknowledging a session doesn't stop its agent or archive it."
```

## Cross-References

- **Corroborates**: [docs-github-copilot-vscode-may-2026](docs-github-copilot-vscode-may-2026.md) Claim 11 (sensitive prompts entered directly in the terminal, not shared with the LLM) — this release extends the same principle to `sudo -A`, `ssh` and `git` prompts answered in chat, with the relayed-session limitation. [docs-github-copilot-app-local-sandboxing](docs-github-copilot-app-local-sandboxing.md) Claim 10 (a "Run outside the sandbox?" prompt) — the November release adds in-sandbox permission widening as an alternative to leaving the sandbox.
- **Contradicts**: None found.
- **Extends**: [docs-github-copilot-vscode-september-2026](docs-github-copilot-vscode-september-2026.md) (session hygiene and attention signals, which Inbox mode continues); [docs-github-copilot-vscode-august-2026](docs-github-copilot-vscode-august-2026.md) Claim 1 (side-by-side chats, now separate windows); [docs-github-copilot-vscode-may-2026](docs-github-copilot-vscode-may-2026.md) Claim 2 (remote agents over SSH/Dev Tunnels, now with a management UI and sharing).
- **Novel**: Agent control of the user's own signed-in browser (Browser Use); inbox/snooze triage model for parallel agent sessions; session/workspace/user-scoped sandbox grants that keep the command inside the sandbox.

## Guide Impact

- **Chapter security**: Add the credential-prompt routing as a worked example of keeping secrets out of model context (Claim 5), noting its best-effort condition and cancel-only fallback. Add Browser Use as a case of agent access to authenticated sessions, citing the manual sign-in guidance (Claims 1–2).
- **Chapter harness**: Cite the shift from run-outside-sandbox to scoped in-sandbox grants (Claims 6–7), with the caveat that user-scope grants are durable.
- **Chapter multi-agent**: Cite Inbox mode (Claim 4) as evidence that attention triage across parallel sessions is now a product-level concern, alongside the September session-hygiene features.
- **Chapter interactive-sessions**: Note chat windows and remote-environment management/sharing (Claims 8–9) as feature inventory only.

## Extraction Notes

- Read the full single page; the linked VS Code v1.145–1.148 release notes were not fetched, per the Prospector's guidance. Feature status labels (preview/experimental) are as stated on the page.
- Page contains no metrics or quality evidence, so confidence is capped at emerging.
- No contradictions found, so no contradiction issue was filed.
