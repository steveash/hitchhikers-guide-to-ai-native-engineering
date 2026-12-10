---
source_url: https://blog.github.com/changelog/2026-12-07-github-copilot-in-visual-studio-november-update-2/
source_type: docs
title: "GitHub Copilot in Visual Studio — November update"
author: GitHub (official changelog)
date_published: 2026-12-07
date_extracted: 2026-12-10
last_checked: 2026-12-10
status: current
confidence_overall: emerging
issue: "#5505"
---

# GitHub Copilot in Visual Studio — November update

> GitHub's December 7, 2026 changelog adds per-skill and per-MCP-tool toggles, instruction-file browsing, and AI-assisted git conflict resolution (Auto Resolve) that surfaces rationale for human review before staging. All claims are vendor-stated.

## Source Context

- **Type**: docs (GitHub product changelog, "2 minutes read", published December 7, 2026).
- **Author credibility**: First-party vendor announcement. It is authoritative about what ships, but it has no metrics or independent evaluation.
- **Scope**: Eight highlight bullets covering Copilot Chat, instruction files, skills, MCP servers, crash-dump debugging, Git conflict resolution, Change Groups, and PR opening. It gives no implementation detail, so how the permission scoping works is not documented. It does not say how Auto Resolve treats low-confidence merges. The page links out to the Visual Studio blog and release notes, which were not followed.

## Extracted Claims

### Claim 1: Visual Studio exposes skills discovered from four location types, each individually toggleable and editable
- **Evidence**: Vendor feature description; no screenshots or config shown.
- **Confidence**: emerging
- **Quote**: "Review skills discovered from solution, repository, user, and built-in locations. Enable or disable each skill individually, and edit its"
- **Our assessment**: The quote stops before `SKILL.md` because the page marks that token as separate markup. The full bullet continues "`SKILL.md` file from the menu." It confirms the skill scope hierarchy (solution/repo/user/built-in) and a per-skill kill switch, which is a skill-governance surface. It is the first Visual Studio source we hold for it. Whether disabled skills are removed from the model's context or only from the UI is not stated.

### Claim 2: MCP servers can be managed at tool granularity, including revoking saved authentication
- **Evidence**: Vendor feature description.
- **Confidence**: emerging
- **Quote**: "Search server tools and enable or disable them individually."
- **Our assessment**: Per-tool toggling lets teams cut the tool surface of an MCP server rather than accepting all or none. This reduces context bloat and blast radius. The same bullet adds review of prompts, resources, and read-only instructions, plus revocation of saved auth. Credential lifecycle management is therefore in the UI, not just in config files.

### Claim 3: Instruction files, including organization-level guidance, are browsable with provenance, and organization instructions reach new chats and custom agents
- **Evidence**: Vendor feature description.
- **Confidence**: emerging
- **Quote**: "New Chat sessions and custom agents also receive organization instructions."
- **Our assessment**: "Inspect instruction sources" is a provenance and debuggability feature, which answers "why did the agent do that?" for layered instructions. Org instructions flowing into custom agents means a subagent does not start with only its own prompt.

### Claim 4: Chat now has independent conversation modes and tool permissions, plus trusted paths
- **Evidence**: Vendor feature description.
- **Confidence**: emerging
- **Quote**: "The new experience is now the default for eligible accounts and adds independent conversation modes and tool permissions."
- **Our assessment**: Decoupling the mode (ask/agent) from the permission level is a design choice worth noting. The page also lists "Copilot trusted paths" and "shared user-agent storage" with no explanation. Compare Claim 1 of the assisted-permissions note, which classifies requests with an LLM.

### Claim 5: Auto Resolve produces a rationale summary and waits for human review before staging and completing the merge
- **Evidence**: Vendor feature description; entry points are Git Changes, the merge editor, and the Merge branches dialog.
- **Confidence**: emerging
- **Quote**: "Copilot summarizes its decisions and rationale so you can review the results before asking it to stage resolutions and complete the merge."
- **Our assessment**: This is a human-in-the-loop checkpoint with an explicit two-step flow: resolve and explain, then a separate human-initiated stage and complete. The rationale is meant to make review cheaper than re-deriving the merge. No accuracy data is given, so the claim is that the design is reviewable, not that it is correct.

### Claim 6: Change Groups organize large PRs for review with tags, summaries, guidance, and progress tracking
- **Evidence**: Vendor feature description (secondary point per triage).
- **Confidence**: emerging
- **Quote**: "GitHub Copilot organizes related changes into groups with tags, summaries, review guidance, and progress tracking to help you navigate large pull requests."
- **Our assessment**: This answers the reviewer-bottleneck problem for AI-generated large diffs by restructuring the review, not by auto-approving. There is no evidence on whether it reduces missed defects.

### Claim 7: Agents can open a PR by number, and a built-in Reviews subagent exists, in first-party SDK agent sessions
- **Evidence**: Vendor feature description.
- **Confidence**: emerging
- **Quote**: "In sessions using first-party SDK agents, ask Copilot to open a pull request by number."
- **Our assessment**: A named built-in subagent for review is consistent with the Git agent in earlier notes. It is limited to first-party SDK agents, so it is a harness feature, not a general one.

### Claim 8: The update is available on every Copilot plan, including Free
- **Evidence**: Vendor statement.
- **Confidence**: settled
- **Quote**: "This update is available to users on all"
- **Our assessment**: The quote is a fragment because "GitHub Copilot plans" is a link on the page. The following text lists Free, Student, Pro, Pro+, Max, Business, and Enterprise. Skill and MCP governance UI is not gated to enterprise tiers.

## Concrete Artifacts

```
Highlights listed in the changelog (GitHub, 2026-12-07):
- A more capable Copilot Chat
- Manage Copilot instruction files
- Manage Copilot skills
- Manage Copilot MCP servers
- Debug crash dumps with Copilot
- Resolve Git conflicts with AI (Auto Resolve)
- Review pull requests faster with Change Groups
- Git and pull request improvements
```

## Cross-References

- **Corroborates**: `docs-github-copilot-customization-cheat-sheet` (Claim 3 on skill discovery locations; Claim 10 on MCP configuration split). This source adds the Visual Studio management UI for the same artifacts.
- **Contradicts**: None found. No contradiction issue filed.
- **Extends**: `docs-github-copilot-vs-september-2026` (Claim 6 on the Git agent exploring PRs through Git-provider MCP servers); `docs-github-copilot-vs-august-2026` (Claim 5 on the Git agent reviewing changes, Claim 2 on org-published custom agents); `docs-github-copilot-assisted-permissions-ga` (Claim 1 on permission classification, as a different approach to tool permissions).
- **Novel**: Per-skill enable/disable and per-MCP-tool toggles in an IDE. AI merge-conflict resolution with a rationale-then-approve flow. Change Groups for PR review.

## Guide Impact

- **harness.md**: The skills and MCP material can cite this as vendor evidence that per-skill and per-MCP-tool disable controls are shipping in mainstream IDEs. Treat it as emerging, vendor-stated.
- **guardrails.md**: Auto Resolve is a concrete example of "explain, then require human confirmation" for a destructive-adjacent operation (merge completion). Cite it as a design pattern, without effectiveness claims.
- **verification.md**: Change Groups are an example of tooling that restructures review of large AI-produced diffs. No outcome data, so it should not be used as support for efficacy.

## Extraction Notes

- The page was fetched via curl and parsed from the HTML, so the quotes are verbatim from the page text. WebFetch returned only a summary, which was not used for quotes.
- Quotes 1 and 8 end before inline-formatted or linked tokens (`SKILL.md`, "GitHub Copilot plans") to keep each quote a contiguous fragment.
- The source is short and has no metrics. Linked Visual Studio blog and release notes pages were not followed. Chapter mapping was made from file names in `guide/`, not from the chapter text.
