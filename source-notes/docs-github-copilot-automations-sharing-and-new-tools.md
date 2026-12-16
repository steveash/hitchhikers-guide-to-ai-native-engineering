---
source_url: https://blog.github.com/changelog/2026-12-15-copilot-automations-easier-sharing-and-new-tools/
source_type: docs
title: "Copilot Automations: easier sharing and new tools"
author: GitHub (official changelog)
date_published: 2026-12-15
date_extracted: 2026-12-16
last_checked: 2026-12-16
status: current
confidence_overall: emerging
issue: "#5651"
---

# Copilot Automations: Easier Sharing and New Tools

> GitHub's Dec 15, 2026 changelog adds copy-to-repo and share-by-link for Copilot automations, four issue/PR artifact tools, and a "Change branch" tool. It is thin on governance, so the open questions for Ch05/Ch06 are mostly unanswered.

## Source Context

- **Type**: docs (GitHub changelog, short). The linked docs page "Creating automations with Copilot cloud agent" was also fetched. The canonical URL `github.blog/changelog/...` 301-redirects to `blog.github.com/changelog/...`.
- **Author credibility**: GitHub product team describing a shipped feature. Authoritative on the feature's design, with no measurements or outcome data.
- **Scope**: Covers copy and share, issue/PR artifact tools, branch switching, and availability. It does not say whether a copied or imported automation can be edited afterward, whether it needs a review step, or how Change branch interacts with branch protection.

## Extracted Claims

### Claim 1: Automations can be copied across repos or shared by link, and the link is a point-in-time snapshot
- **Evidence**: Changelog feature description. The docs page also says the link takes a snapshot.
- **Confidence**: emerging (vendor-stated, not independently observed)
- **Quote**: "When you share an automation, the link captures a snapshot of your automation at the time you create it."
- **Our assessment**: This makes automations portable team assets, similar to sharing a skill or prompt file. The snapshot semantics mean there is no upstream sync: an author who fixes a prompt-injection hole or tightens tools must issue a new link, and existing importers keep the old version. That is a drift and patching problem for shared agent configs.

### Claim 2: Copying requires only write access on the destination repo
- **Evidence**: Changelog bullet.
- **Confidence**: emerging
- **Quote**: "Copy an automation directly to another repository you have write access to."
- **Our assessment**: Write access is already enough to create or edit shared automations (see [docs-github-copilot-shared-automations.md](docs-github-copilot-shared-automations.md) Claim 1), so this adds no new privilege tier. It does make it easy to spread a configuration widely.

### Claim 3: Share links let others import an automation into their own repositories
- **Evidence**: Changelog bullet. The docs page states "You can reuse an automation in another repository."
- **Confidence**: emerging
- **Quote**: "Share an automation using a link that others can use to import it into their own repositories."
- **Our assessment**: An importer is trusting a link author's prompt, triggers, and tool selection. The sources do not say whether the import shows a preview or confirmation of the tool list, or whether the importer can edit tools after import. The changelog reads as if the whole configuration is carried over, but I could not verify this in the docs. Treat any cross-team imported automation as untrusted until its prompt and tools are reviewed.

### Claim 4: New issue and PR artifact tools let automations attach findings to issues and PRs
- **Evidence**: Changelog lists four tools: "Read issue artifacts", "Write issue artifacts", "Read PR artifacts", "Write PR artifacts". Examples given are reproducing bugs labeled `bug` and testing PRs in a browser. The docs page mentions that "Group members with the same ownership share persistent artifact storage".
- **Confidence**: emerging
- **Quote**: "Automations can now read, create, and manage issue and pull request artifacts."
- **Our assessment**: Splitting read and write into separate tools fits the "tools are the main scope control" model from the earlier note (Claim 8 there). It also widens what an automation can alter on issues and PRs. Artifacts are findings and attachments rather than code, which probably limits the blast radius, but the changelog does not say who can see or delete them.

### Claim 5: A "Change branch" tool lets an automation switch branches within a run
- **Evidence**: Changelog section "Switch between branches", with the example of updating the same long-running PR across runs. The docs page did not mention this tool in the excerpts I read.
- **Confidence**: emerging
- **Quote**: "You can now give your automation the **Change branch** tool to allow it to switch between branches."
- **Our assessment**: Useful for long-lived PRs. The triage question was whether it can reach branches that protection rules block. The changelog is silent. The shared-automation note records an extra-approval default for PRs and says Actions don't run on automation PRs until a write-access user approves (its Claims 6 and 9). Whether those defaults cover pushes to existing branches via Change branch is unverified. This is an open question to flag, not a finding.

### Claim 6: Automations are available in private and internal repos on all paid plans
- **Evidence**: Changelog availability line.
- **Confidence**: emerging
- **Quote**: "Automations are available in private and internal repositories on all paid Copilot plans."
- **Our assessment**: Consistent with the earlier note, which recorded the private/internal restriction. The restriction limits exposure to public untrusted input.

### Claim 7: The tool allowlist still does not limit MCP-server tools
- **Evidence**: Linked docs page.
- **Confidence**: emerging
- **Quote**: "This setting doesn't limit tools from MCP servers"
- **Our assessment**: This matters more now that automations are shareable. An imported automation that includes MCP tools can act beyond the destination repo.

## Concrete Artifacts

```
New tools (changelog, 2026-12-15):
  Read issue artifacts | Write issue artifacts
  Read PR artifacts    | Write PR artifacts
  Change branch
Where to manage: Agents tab on github.com, Automations tab in the GitHub Copilot app,
Agents window in Visual Studio Code (changelog availability section, paraphrased).
Feedback thread: https://github.com/orgs/community/discussions/215594
```

## Cross-References

- **Corroborates**: [docs-github-copilot-shared-automations.md](docs-github-copilot-shared-automations.md) Claim 8 ("Selecting tools is the main way you control the scope of an automation") — the new tools add more allowlist entries to the same control.
- **Contradicts**: None.
- **Extends**: [docs-github-copilot-shared-automations.md](docs-github-copilot-shared-automations.md) Claims 1, 3 and 7 (write-access editing, Copilot attribution, no Git versioning). Sharing now moves the same unreviewed configuration between repos. Also extends [docs-github-copilot-automations-comment-trigger.md](docs-github-copilot-automations-comment-trigger.md) as a later step in the same feature line.
- **Novel**: Snapshot-based share links for agent configs, separate read/write artifact tools, and branch switching as a grantable tool.

## Guide Impact

- **Chapter 05**: Add copy and share-by-link as a mechanism for propagating agent workflows between repos, noting snapshot semantics (Claim 1), so fixes do not propagate automatically.
- **Chapter 06**: Add a governance caveat that shareable, non-Git-versioned agent configs (see shared-automations Claim 7) need a manual review step on import. Flag the Change branch and artifact-write tools as open questions until GitHub documents their interaction with branch protection and the extra-approval default.

## Extraction Notes

- Read the changelog via a fetch tool that summarizes pages, so quotes are limited to sentences the tool returned in quotation marks. I did not quote anything I could not see rendered that way. The docs page excerpts are from the same tool and are partial.
- The changelog is short and had no code or config artifacts. Several triage questions (importer edit rights, branch protection) remain unanswered by the source.
- The community discussion (#215594) was not read.
