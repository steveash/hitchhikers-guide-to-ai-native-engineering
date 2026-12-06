---
source_url: https://github.blog/changelog/2026-10-22-github-copilot-in-visual-studio-september-update-2
source_type: docs
title: "GitHub Copilot in Visual Studio — September Update"
author: GitHub (official changelog)
date_published: 2026-10-22
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: settled
issue: "#4312"
---

# GitHub Copilot in Visual Studio — September Update

> GitHub's October 22, 2026 changelog announces a breaking change that moves Visual Studio's Bring Your Own Model (BYOM) onto a new Agent (Preview) built on the GitHub Copilot SDK-powered harness, plus Git-agent pull request exploration via Git-provider MCP servers and a NuGet Audit fixer that drives agent mode through the NuGet MCP server.

## Source Context

- **Type**: docs (GitHub product changelog, "2 minutes read", published October 22, 2026; the page's feed entry dated 23 Oct 2026 UTC).
- **Author credibility**: GitHub / Microsoft Visual Studio engineering teams; first-party vendor statement of shipped behavior. It is a feature announcement, so it carries no independent evaluation or metrics.
- **Scope**: Three highlights (PR exploration, BYOM, NuGet fix). One linked sub-page was followed per MINER.md §1: the Visual Studio devblogs post "Visual Studio September Update — Power Your Workflow with Your Model" (https://devblogs.microsoft.com/visualstudio/visual-studio-september-update-power-your-workflow-with-your-model), which adds setup steps, the NU190x warning codes, and two non-Copilot debugging features. The generic release-notes link was not followed (general aggregator, consistent with `docs-github-copilot-vs-august-2026.md` handling).

## Extracted Claims

### Claim 1: BYOM in Visual Studio now works only with the new Agent (Preview), built on the GitHub Copilot SDK-powered harness; the older Ask and Agent modes lose BYOM (breaking change)
- **Evidence**: Vendor changelog and devblogs post both flag it as a breaking change; no migration tooling is described beyond installing the latest release.
- **Confidence**: settled (as a statement of shipped behavior; the feature itself is preview)
- **Quote**: "BYOM now requires the new Agent (Preview), built on the GitHub Copilot SDK-powered harness. The previous Ask and Agent modes no longer support BYOM"
- **Our assessment**: Concrete example of a model-routing capability being tied to a specific harness rather than being a model-level setting. Custom-model support is a property of the harness generation you run, so teams relying on BYOM cannot stay on the legacy modes. The SDK harness is the same one covered in `docs-ghaw-copilot-sdk-driver-specification.md`, but this source does not describe its internals.

### Claim 2: Previously configured Ollama models must be re-added after the update
- **Evidence**: Stated in the changelog; the devblogs post attributes it to "a few backend updates for that provider."
- **Confidence**: settled
- **Quote**: "you’ll need to re-add previously configured Ollama models after updating"
- **Our assessment**: Local-model configuration is not preserved across harness migrations. This is a small but real operational cost for teams using local models for privacy or cost reasons, and a reminder to keep provider config reproducible.

### Claim 3: BYOM is in preview, on by default in Community, Professional and Enterprise editions, and works whether or not the user is signed in to GitHub
- **Evidence**: Changelog text; devblogs post lists the supported providers and how to add a model.
- **Confidence**: settled
- **Quote**: "BYOM is available in preview and lets you use the models your team prefers, through GitHub Copilot or your own model deployments, whether or not you’re signed in to GitHub."
- **Our assessment**: Decouples the agent harness from GitHub account/billing. Relevant to organizations standardizing on approved deployments (Foundry, custom endpoints). Preview status means feature parity is not guaranteed (see Claim 4).

### Claim 4: Not every BYOM model supports every Agent Mode capability; unsupported features are marked in the UI rather than failing silently
- **Evidence**: devblogs post only; no capability matrix is provided.
- **Confidence**: anecdotal (vendor assertion, no matrix or test data)
- **Quote**: "Not every model supports every Agent Mode capability yet. When a feature isn’t supported, Visual Studio marks it clearly instead of failing silently."
- **Our assessment**: Honest acknowledgement that harness features (tools, thinking effort, etc.) depend on model capabilities. Worth noting for the model-choice discussion; we cannot verify the "not silent" claim from the source.

### Claim 5: Supported BYOM providers are Microsoft Foundry, OpenAI, Anthropic and Ollama, with custom endpoints for OpenAI and Ollama
- **Evidence**: Provider list in both pages; setup path is model picker → "Add a model" or "Manage Models".
- **Confidence**: settled
- **Quote**: "Supported providers are Microsoft Foundry, OpenAI, Anthropic, and Ollama, with custom endpoint support for OpenAI and Ollama."
- **Our assessment**: Builds on the model picker's "Manage models" view from the August update. Notably includes Anthropic directly, so Claude models can be used with this harness outside Copilot-hosted routing.

### Claim 6: The Git agent can explore a pull request attached as context, returning a summary with navigable links to comments and files, and this requires the Git provider's MCP servers
- **Evidence**: Changelog and devblogs descriptions; no sample output or timing.
- **Confidence**: emerging
- **Quote**: "attach a pull request as context from the Git Repository window to get a summary with navigable links to the underlying comments and files. This functionality requires connecting your Git provider’s MCP servers; GitHub and Azure DevOps are both supported."
- **Our assessment**: A concrete daily-workflow pattern (PR comprehension before review) that depends on MCP rather than built-in provider integration. The devblogs post adds that follow-up questions are supported and that links open "directly in the pull request view in the IDE." No evidence of accuracy is offered.

### Claim 7: NuGet Audit warnings (NU1901–NU1904) now carry a Fixer-column action that opens Copilot Chat in agent mode and uses the NuGet MCP server to fix vulnerable packages
- **Evidence**: Changelog plus step-by-step in devblogs post; the NuGet MCP server is described there as built into Visual Studio but must be enabled.
- **Confidence**: emerging
- **Quote**: "asks Copilot to fix the vulnerable packages using the NuGet MCP server"
- **Our assessment**: Pattern of wiring a deterministic diagnostic (build warning) to an agent action with a domain-specific MCP server. Changes are proposed for the user to "review and apply," so a human gate remains. Opt-in requirement (enable MCP server from the tools menu) is a good default.

## Concrete Artifacts

```
Breaking-change notice (changelog, Updates to Bring Your Own Model):
"Breaking change: BYOM now requires the new Agent (Preview), built on the GitHub Copilot SDK-powered harness."

BYOM setup path (devblogs post):
Chat -> model picker -> "Add a model" or "Manage Models" -> connect to provider -> work in Agent Mode (Agent (Preview))

NuGet fix path (devblogs post):
restore -> NU1901 / NU1902 / NU1903 / NU1904 warning -> View > Error List -> sparkle action in Fixer column
-> Copilot Chat (agent mode) via NuGet MCP server -> review and apply proposed changes

PR exploration path (changelog):
GitHub Copilot Chat -> select Git agent -> attach PR from Git Repository window (requires GitHub or Azure DevOps MCP server)
```

## Cross-References

- **Corroborates**: `docs-github-copilot-vs-august-2026.md` Claim 5 (the named Git agent) — September extends it from reviewing uncommitted changes/commits to exploring existing PRs; and Claim 4 (model picker "Manage models" view for custom models), which BYOM setup uses.
- **Contradicts**: None found.
- **Extends**: `docs-github-copilot-vs-august-2026.md` (previous monthly update in the series; no earlier September VS note existed). `docs-ghaw-copilot-sdk-driver-specification.md` documents the SDK driver contract for the same GitHub Copilot SDK harness named here; this source is the first in the corpus to show it becoming the user-facing Visual Studio agent.
- **Novel**: A vendor-documented breaking change gating custom-model use on a specific harness generation; Git-provider MCP servers as the required dependency for PR exploration; NuGet Audit → agent-mode fixer.

## Guide Impact

- **Chapter 02 (harness engineering)**: Candidate example that model-routing/BYOM capability is a function of the harness (Agent (Preview) on the Copilot SDK harness), and that harness migrations can break provider configuration (Ollama re-add). Cite as vendor-stated, preview.
- **Chapter 01 (daily workflows)**: Candidate short example of PR exploration through the Git agent with Git-provider MCP servers; mark as vendor-described and unevaluated.

## Extraction Notes

- The changelog was read in full from raw page HTML (verbatim text); the devblogs post was also read in full. The devblogs post additionally covers C# `&&`/`||` deciding-operand highlighting and Podman attach-to-process; both are non-AI debugging features and were not extracted as claims.
- No metrics are given anywhere in the source; all claims are vendor feature descriptions.
