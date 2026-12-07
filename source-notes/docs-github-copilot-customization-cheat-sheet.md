---
source_url: https://docs.github.com/en/copilot/reference/customization-cheat-sheet
source_type: docs
title: "GitHub Copilot customization cheat sheet"
author: GitHub Docs (GitHub)
date_published: null
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: settled
issue: "#5209"
---

# GitHub Copilot customization cheat sheet

> A first-party GitHub reference mapping seven Copilot customization features (instructions, prompt files, custom agents, subagents, skills, hooks, MCP) to file locations, trigger modes, and per-surface support, including explicit cross-tool paths (`AGENTS.md`, `.claude/skills/`, `.agents/skills/`).

## Source Context

- **Type**: docs (primary GitHub Docs reference page under Copilot > Reference)
- **Author credibility**: First-party GitHub documentation; authoritative for what Copilot reads and where. It is a reference table, not a tutorial, and gives no rationale or measurements.
- **Scope**: File locations, trigger mode, best-use guidance, and an IDE/surface support matrix. It does not cover precedence between instruction types, skill format details, hook schemas, or limits. Those are on linked pages that were not followed (the page itself says per-type instruction support lives in "Support for different types of custom instructions").
- **Date**: No visible publication date. The page mentions 2026 surfaces (Copilot app, Copilot SDK, Autopilot, Connectors) in its navigation, so it is treated as current as of 2026-12-07.

## Extracted Claims

### Claim 1: Copilot has a defined seven-feature customization taxonomy, each with a distinct file location
- **Evidence**: The "Feature overview" table lists custom instructions, prompt files, custom agents, subagents, agent skills, hooks, and MCP, each with a "Filename and location" column.
- **Confidence**: settled
- **Quote**: "This table shows what each customization feature is and where it lives."
- **Our assessment**: Authoritative and directly usable as the Copilot column of a cross-harness comparison. Note that Copilot treats subagents as runtime-only, not a file type.

### Claim 2: Copilot custom instructions read `.github/copilot-instructions.md`, path-scoped `.github/instructions/*.instructions.md`, and `AGENTS.md` for third-party agents
- **Evidence**: Table row for Custom instructions.
- **Confidence**: settled
- **Quote**: ".github/copilot-instructions.md (repo-wide), .github/instructions/*.instructions.md (path-specific), AGENTS.md (third-party agents), or personal/org settings via UI on GitHub"
- **Our assessment**: The `AGENTS.md` parenthetical "(third-party agents)" is a nuance. The cheat sheet frames AGENTS.md as the file for third-party agents, and does not on this page state it is the primary Copilot file. Another note (docs-github-copilot-code-review-agents-md-ui, Claim 2) says Copilot code review reads AGENTS.md. The portability argument should say "AGENTS.md is a recognized location", not "Copilot's native file".

### Claim 3: Copilot agent skills load from `.claude/skills/` and `.agents/skills/` as well as `.github/skills/`
- **Evidence**: Table row for Agent skills lists three project paths and two personal paths.
- **Confidence**: settled
- **Quote**: ".github/skills/<skill-name>/SKILL.md, .claude/skills/<skill-name>/SKILL.md, or .agents/skills/<skill-name>/SKILL.md (project); ~/.copilot/skills/<skill-name>/SKILL.md or ~/.agents/skills/<skill-name>/SKILL.md (personal)"
- **Our assessment**: This is the strongest primary-source evidence on the page for cross-tool portability. A skill authored for Claude Code in `.claude/skills/` is a documented Copilot project location. The page does not address whether Claude-specific frontmatter (e.g. `allowed-tools`, `context: fork`) is honored, so portability is of the folder layout and SKILL.md, not of every field.

### Claim 4: Hooks are deterministic, guaranteed-execution shell commands defined in `.github/hooks/*.json`
- **Evidence**: Feature overview and usage comparison tables.
- **Confidence**: settled
- **Quote**: "Custom shell commands that execute deterministically at specific points in an agent's workflow"
- **Our assessment**: Matches the guide's position that must-happen rules belong in hooks, not prose (compare docs-claude-code-skills Claim 7). The usage table's example uses include "approve or deny tool executions" and "prevent credential leaks with secret scanning", so hooks are positioned as a policy and guardrail mechanism, not only a formatter trigger.

### Claim 5: Hooks have the narrowest surface support: supported in Copilot CLI and GitHub.com, preview in VS Code, unsupported elsewhere
- **Evidence**: IDE and surface support matrix: Hooks row is `P | ✗ | ✗ | ✗ | ✗ | ✓ | ✓` across VS Code, Visual Studio, JetBrains, Eclipse, Xcode, GitHub.com, Copilot CLI.
- **Confidence**: settled
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: A table-cell fact, read from the matrix. A harness-portable workflow that relies on hooks will not work in Visual Studio, JetBrains, Eclipse, or Xcode. Hooks are the least portable of the seven features across Copilot's own surfaces.

### Claim 6: Subagents are supported in VS Code and Copilot CLI but not in Visual Studio or on GitHub.com
- **Evidence**: Support matrix row: Subagents `✓ | ✗ | P | P | P | ✗ | ✓`.
- **Confidence**: settled
- **Quote**: "Separate agent spawned by the main agent to handle delegated work in an isolated context"
- **Our assessment**: Subagents are not a user-configured file in Copilot ("N/A (runtime process, not a user-configured file)"), which differs from Claude Code, where subagents are defined as files. Custom agents (persona files) and subagents (runtime isolation) are separate concepts in Copilot.

### Claim 7: Only MCP is supported across every listed surface; prompt files are the most restricted after hooks
- **Evidence**: MCP row is ✓ in all seven columns. Prompt files are ✓ in VS Code and Visual Studio, P in JetBrains and Xcode, and ✗ in Eclipse, GitHub.com, and Copilot CLI.
- **Confidence**: settled
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: MCP is the one fully portable extension point in Copilot's matrix. Prompt files do not work in Copilot CLI or on GitHub.com, so a workflow built on prompt files does not carry to the agentic surfaces. Agent skills (✓ in VS Code, Visual Studio, GitHub.com, CLI; ✗ in Eclipse and Xcode) cover that use case more broadly.

### Claim 8: Each feature has a recommended trigger mode and "best for" use, separating always-on, manual, and automatic loading
- **Evidence**: "Usage comparison" table.
- **Confidence**: settled
- **Quote**: "Always-on context that automatically applies to every interaction within its defined scope"
- **Our assessment**: A tidy taxonomy by trigger: instructions are automatic and always on, prompt files and custom agents are manual, skills are chosen by Copilot when relevant, hooks fire at lifecycle events. It lines up with the guide's always-loaded versus on-demand context distinction. Skills are described as "Multi-step workflows with bundled assets that should be loaded as needed", which is progressive disclosure.

### Claim 9: Custom agents can be defined at repository, organization, enterprise, or user-profile level
- **Evidence**: Table row for Custom agents.
- **Confidence**: settled
- **Quote**: ".github/agents/AGENT-NAME.md (repository), /agents/AGENT-NAME.md in the organization's .github or .github-private repository (org-level), /agents/AGENT-NAME.md in a designated .github-private repository (enterprise-level), or user profile"
- **Our assessment**: Copilot has a four-tier scope hierarchy for agents. The page does not say which wins on a name clash. See docs-ghaw-copilot-agent-files for how these files are imported into gh-aw workflows.

### Claim 10: MCP configuration is split across `mcp.json` (path varies by IDE), repository settings on GitHub, and per-agent `mcp-servers`
- **Evidence**: Table row for MCP.
- **Confidence**: settled
- **Quote**: "mcp.json (path varies by IDE), repository MCP settings on GitHub (applies to Copilot in the cloud and Copilot code review), or mcp-servers property in custom agent configurations"
- **Our assessment**: MCP has no single canonical file in Copilot. This is a portability caveat even though MCP is supported everywhere.

### Claim 11: Connectors are a separate customization class, in public preview, and do not work in Actions-hosted cloud sessions
- **Evidence**: Usage table row plus a note under the support matrix.
- **Confidence**: emerging
- **Quote**: "In Copilot in the cloud, they work in sessions running in a cloud sandbox, but not in sessions running on GitHub Actions."
- **Our assessment**: Preview status means this could change. It is a concrete operational caveat for cloud-agent setups.

### Claim 12: Several features are still in preview on JetBrains, Eclipse, and Xcode
- **Evidence**: Support matrix; the page also describes a JetBrains "Agent Customizations editor" to manage agents, skills, instructions, and prompt files in one place.
- **Confidence**: emerging
- **Quote**: "GitHub recommends using the latest stable IDE, Copilot CLI, and Copilot extension versions to get the best Copilot experience."
- **Our assessment**: The matrix is a point-in-time snapshot that will drift; cite the date of access.

## Concrete Artifacts

Feature-to-location matrix (transcribed from the "Feature overview" table):

```
Feature            | Location
Custom instructions| .github/copilot-instructions.md ; .github/instructions/*.instructions.md ; AGENTS.md ; UI (personal/org)
Prompt files       | .github/prompts/*.prompt.md
Custom agents      | .github/agents/AGENT-NAME.md ; org/enterprise /agents/AGENT-NAME.md ; user profile
Subagents          | N/A (runtime process)
Agent skills       | .github/skills/<n>/SKILL.md ; .claude/skills/<n>/SKILL.md ; .agents/skills/<n>/SKILL.md ; ~/.copilot/skills/<n>/SKILL.md ; ~/.agents/skills/<n>/SKILL.md
Hooks              | .github/hooks/*.json
MCP                | mcp.json ; repo MCP settings on GitHub ; mcp-servers in agent config
```

Support matrix (✓ supported, ✗ not supported, P preview), source: "IDE and surface support" table:

```
Feature             VSCode  VS   JetBrains Eclipse Xcode GitHub.com CLI
Custom instructions   ✓     ✓      P         P      P      ✓        ✓
Prompt files          ✓     ✓      P         ✗      P      ✗        ✗
Custom agents         ✓     ✓      P         P      P      ✓        ✓
Subagents             ✓     ✗      P         P      P      ✗        ✓
Agent skills          ✓     ✓      P         ✗      ✗      ✓        ✓
Hooks                 P     ✗      ✗         ✗      ✗      ✓        ✓
MCP servers           ✓     ✓      ✓         ✓      ✓      ✓        ✓
```

## Cross-References

- **Corroborates**: docs-github-copilot-agent-skills-cli (Claim 5: the Agent Skills open spec works across Copilot, Claude Code, Cursor, Codex, and others). This page shows the file-system side: `.claude/skills/` and `.agents/skills/` are read by Copilot. docs-github-copilot-code-review-agents-md-ui (Claim 2: Copilot code review reads AGENTS.md).
- **Contradicts**: None found. The apparent tension is framing, not a contradiction: this page lists AGENTS.md under "third-party agents", while the code-review note describes Copilot itself reading it. Both can hold, and no contradiction issue was filed.
- **Extends**: docs-claude-code-skills (Claim 7: rules that must hold every time belong in a hook). This page gives Copilot's equivalent, `.github/hooks/*.json`, and its surface limits. docs-ghaw-copilot-agent-files (Copilot agent file locations; this page adds the org/enterprise/user tiers).
- **Novel**: The consolidated seven-feature by seven-surface support matrix, the explicit `.claude/skills/` and `.agents/skills/` read paths, and the statement that subagents are runtime-only rather than file-defined.

## Guide Impact

- **ref-other-harnesses**: Add a Copilot row or section using the feature-to-location matrix. State that Copilot reads `AGENTS.md`, `.claude/skills/`, and `.agents/skills/`, citing this page. Mention that hooks are only GA in Copilot CLI and on GitHub.com (preview in VS Code).
- **harness chapter (portability argument)**: The portability claim can now cite a primary source for skills (`.claude/skills/` is a documented Copilot path). Qualify it: this page establishes folder and file layout, not that Claude-specific frontmatter fields behave identically.
- **harness chapter (hooks)**: Note the uneven surface support for hooks in Copilot (✗ in Visual Studio, JetBrains, Eclipse, Xcode) when recommending hooks as the enforcement layer.

## Extraction Notes

- The page was fetched as raw HTML and converted to text to get exact table cells and quotes, because the summarizing fetcher would not reproduce the page verbatim. All quotes are copied from that text.
- Linked pages (e.g. "Support for different types of custom instructions", Copilot feature matrix) were not followed, so per-instruction-type support is not captured.
- Figures in the original submission were not relied on; everything above comes from the page itself. The matrix matches the triage comment's reading (hooks ✓ only in CLI and GitHub.com, VS Code preview; subagents ✗ in Visual Studio and GitHub.com).
- The page has no date or version marker, and the matrix will drift as preview features reach GA.
