---
source_url: https://blog.github.com/changelog/2026-12-10-programmatic-tool-calling-in-github-copilot/
source_type: docs
title: "Programmatic tool calling in GitHub Copilot (GitHub Changelog)"
author: GitHub
date_published: 2026-12-10
date_extracted: 2026-12-13
last_checked: 2026-12-13
status: current
confidence_overall: anecdotal
issue: "#5585"
---

# Programmatic tool calling in GitHub Copilot (GitHub Changelog)

> GitHub ships a code-mode-style feature in Copilot (the model writes a short JavaScript program that chains tool calls in a restricted runtime), off by default in public preview across four surfaces, with no published performance data.

## Source Context

- **Type**: docs (vendor changelog announcement)
- **Author credibility**: GitHub's official changelog. It is authoritative on what the product does and how to enable it. It is a product announcement, so it carries no measurements and no independent evaluation.
- **Scope**: Covers the mechanism (a `run_program` tool running model-written JavaScript), per-surface opt-in settings and minimum versions, plan availability, and the security posture. It does not give numeric limits, cost or latency data, or comparisons with direct tool calling.

## Extracted Claims

### Claim 1: Copilot lets the model write a short JavaScript program that runs through a `run_program` tool, instead of returning to the model after every tool call
- **Evidence**: Product description in the changelog. No metrics.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Paraphrase of the changelog: the program can chain dependent calls, loop over items, filter large outputs, and return only the final result. This is the same pattern as the "code mode" sources in the corpus, now in a mainstream vendor product. It is a vendor description of intent, so the claimed savings in round trips, context noise and tokens are not backed by data here.

### Claim 2: The stated benefit is fewer round trips, less context noise and lower token use
- **Evidence**: Assertion only. The changelog gives no benchmark.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Directionally consistent with Thoughtworks' measured results (Claim 5 of blog-thoughtworks-soni-mcp-code-mode-over-sdk) and Ronacher's Claim 4, but Copilot offers no numbers of its own. Treat as a corroborating design signal, not as evidence.

### Claim 3: Programs run in a restricted JavaScript environment inside the Copilot runtime, with no direct filesystem, network or shell access beyond Copilot's existing tools
- **Evidence**: Product description.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Matches the "deliberately limited sandbox on the harness side" design in Ronacher's Claim 3, and the locked-down sandbox requirement in Thoughtworks' Claim 11. The changelog does not describe the isolation technology, so how strong the restriction is cannot be judged.

### Claim 4: Existing permission prompts, hooks and sandbox settings still apply to each program and to every tool call it makes
- **Evidence**: Product description. No test or demonstration.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: This is the governance-relevant claim. Programmatic calling does not add a new bypass path around the harness's approval layer. It is consistent with Thoughtworks' Claim 7 (policy enforced outside the sandbox), but nothing here shows that hooks fire per inner tool call, so verify before relying on it.

### Claim 5: The feature is opt-in, off by default, and enabled separately on each surface
- **Evidence**: Specific settings and minimum versions listed in the changelog (see Concrete Artifacts).
- **Confidence**: settled (the facts are documented by the vendor)
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Four surfaces share one capability but use four different toggles (CLI slash setting, app experimental setting, VS Code setting, SDK session option). The CLI needs a restart, the app applies to new sessions only, and VS Code applies to new and resumed sessions. Enterprise rollout needs per-surface configuration.

### Claim 6: Public preview is open to all Copilot plans, and on Business and Enterprise access follows organization Copilot policies
- **Evidence**: Availability statement in the changelog.
- **Confidence**: settled
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Administrators can govern the feature through existing policy mechanisms. See docs-github-copilot-enterprise-managed-settings-enforcement-oct2026 for the managed-settings family.

### Claim 7: The changelog publishes no numeric limits
- **Evidence**: Absence of any limit (timeouts, call counts, memory) in the entry.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: An answer to the triage question. The Prospector asked what the limits are, and the entry states only the restricted environment and the inherited permission controls. Expect details in the Copilot SDK docs, which this note did not read.

## Concrete Artifacts

Opt-in settings as listed in the changelog (attribution: GitHub changelog, 2026-12-10; reformatted from a fetched summary, not copied verbatim):

```
Copilot CLI (v1.0.123+):      /settings programmaticToolCalling on   (or Behavior in /settings), then restart
GitHub Copilot app (v1.7.0+): Settings -> Experimental -> "Programmatic tool calling" (new sessions)
VS Code (v1.150.0+):          chat.copilot.programmaticToolCalling.enabled   (new and resumed sessions)
Copilot SDK (v2.0.11+):       tools.programmaticToolCalling.enabled = true   (session options)
```

Tool name: `run_program`. Language: JavaScript.

## Cross-References

- **Corroborates**: blog-ronacher-what-is-codemode (Claims 3 and 4: harness-side restricted sandbox, composition without passing through the LLM context). blog-thoughtworks-soni-mcp-code-mode-over-sdk (Claim 1: every result flowing back through the model is costly; Claim 11: agent-written code needs a locked-down sandbox).
- **Contradicts**: None found. Thoughtworks' Claim 9 (code mode cost more on easy tasks) does not conflict with Copilot's opt-in default, but it is a reason the opt-in default is reasonable.
- **Extends**: docs-github-copilot-cli-settings-command (the `/settings` mechanism is how the CLI toggle is set). docs-github-copilot-app-local-sandboxing (the sandbox settings that programs inherit).
- **Novel**: First vendor-product data point in the corpus of code mode shipped inside a mainstream coding assistant, with a per-surface rollout and explicit preservation of the permission and hook layer.

## Guide Impact

- **Chapter context (guide/context.md)**: In the MCP-vs-code-execution discussion, add GitHub Copilot's `run_program` as a vendor adoption example next to the Ronacher and Thoughtworks sources. State that it is off by default and in preview, and that no performance data has been published. Do not cite it for efficiency claims.
- **Governance material**: Where the guide discusses approvals and hooks, note that Copilot says programmatic calls remain subject to them. Flag this as vendor-stated and unverified.

## Extraction Notes

- The page was fetched through a summarizing fetch tool that would not reproduce the article verbatim, so no direct quotes are included. Every claim quote is marked as a paraphrase, per MINER.md §2a.
- The old github.blog URL redirects (301) to blog.github.com; the latter is recorded as source_url.
- The linked Copilot SDK docs were not followed. The source is thin, as the Prospector expected, but it does answer the triage question about mechanism, opt-in and limits.
