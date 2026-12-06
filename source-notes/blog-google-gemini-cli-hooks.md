---
source_url: https://developers.googleblog.com/en/tailor-gemini-cli-to-your-workflow-with-hooks/
source_type: blog-post
title: "Tailor Gemini CLI to your workflow with hooks"
author: Edi Palencia, Jack Wotherspoon, Abhi Patel (Google)
date_published: 2026-01-28
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: emerging
issue: "#5208"
---

# Tailor Gemini CLI to your workflow with hooks

> Google's first-party announcement that Gemini CLI has a hook system (scripts run synchronously at lifecycle points such as `BeforeTool` and `AfterAgent`, with a `matcher` and a structured allow/deny JSON response) is a cross-vendor data point that hooks are a shared deterministic-enforcement pattern, not a Claude Code feature.

## Source Context

- **Type**: blog-post (official Google Developers Blog, vendor announcement, Jan. 28, 2026)
- **Author credibility**: Two Gemini CLI software engineers and a developer advocate; they are the implementers, so the mechanism description is authoritative. As a launch post it is promotional and provides no measurements.
- **Scope**: Concept overview, one worked example (secret-scanning `BeforeTool` hook), four best-practice bullets, extension-bundled hooks (Ralph loop via `AfterAgent`), and availability (enabled by default from v0.26.0). The full event list, input/output schemas and threat model are deferred to linked docs pages (not followed; see Extraction Notes).

## Extracted Claims

### Claim 1: Hooks are synchronous middleware inside the agent loop; the CLI waits for them
- **Evidence**: Vendor description of design; the example hook blocks a write.
- **Confidence**: emerging
- **Quote**: "When an event fires, the CLI waits for your hook to complete before continuing, ensuring your custom logic is always respected."
- **Our assessment**: Matches the Claude Code model (see Cross-References). The "always respected" wording is a design claim; the post does not discuss timeouts, crashes or fail-open behaviour, which the Claude docs treat as a real enforcement gap.

### Claim 2: Hooks cover five use cases: context injection, validation, policy enforcement, logging/tool-selection tuning, notifications
- **Evidence**: Bulleted list in the post; only validation is demonstrated.
- **Confidence**: emerging
- **Quote**: "Notifications: Get updates when Gemini CLI is idle, awaiting input or requires a tool confirmation."
- **Our assessment**: The category set closely mirrors Claude Code hook uses. Of the five, only the deny path has code; the rest are asserted. The "dynamically adjust tool selection to improve model accuracy and reduce token costs" use is unique here and unsupported by evidence.

### Claim 3: A `BeforeTool` hook can act as a secret-scanning safety net that denies writes
- **Evidence**: Full working script and settings.json (see Concrete Artifacts).
- **Confidence**: emerging
- **Quote**: "With a BeforeTool hook, you can prevent the AI from accidentally writing sensitive data, like API keys or passwords, into your codebase."
- **Our assessment**: A real deterministic pre-write check. But the example is a naive regex (`api[_-]?key|password|secret|AKIA...`) that will false-positive on any code that merely mentions "password" or "secret" and false-negative on other key formats. It is also scoped to `write_file|replace`, so a shell-tool write path is not covered by this config (our inference; the post does not say which other tools exist). Treat as an illustration, not a production scanner.

### Claim 4: Hooks return structured allow/deny JSON (`decision`, `reason`, `systemMessage`), and the denial reason goes back to the agent so it can self-correct
- **Evidence**: The script emits `{"decision": "deny", "reason": ..., "systemMessage": ...}` and exits 0; the post describes the agent's reaction.
- **Confidence**: emerging
- **Quote**: "If a secret is detected, the operation is blocked, and the agent receives a clear explanation of why it was denied, allowing it to self-correct."
- **Our assessment**: Notable difference from Claude Code, where blocking is signalled by exit code 2 (docs-claude-code-hooks-reference Claim 4) and the example here exits 0 with a JSON `decision`. Same principle (error message as feedback to the model), different protocol. No evidence is given that the agent actually recovers.

### Claim 5: Matchers scope hooks to specific tools, and the post recommends using them
- **Evidence**: `"matcher": "write_file|replace"` in config; best-practice bullet.
- **Confidence**: emerging
- **Quote**: "Use specific matchers: Instead of running a hook for every single tool, use the matcher property (e.g., \"matcher\": \"write_file|replace\") to limit execution to relevant events."
- **Our assessment**: Matcher is a pipe-delimited tool-name pattern, framed as a performance measure. Claude's docs frame matchers as best-effort and say hard allow/deny belongs in the permission system (docs-claude-code-hooks-reference Claim 10); Google does not make that caveat, so scoping-as-gap is a risk the post leaves implicit.

### Claim 6: Hooks run synchronously, so slow hooks slow the agent
- **Evidence**: Design consequence of Claim 1; no measurements.
- **Confidence**: emerging
- **Quote**: "Keep hooks fast: Because they run synchronously, any delay in your script will delay the agent’s response; use parallel operations and caching for expensive tasks."
- **Our assessment**: Sound, generic guidance. Supports the guide advice to keep deterministic checks cheap and push expensive checks to CI.

### Claim 7: Project-level hooks execute with user privileges and must be reviewed before being enabled
- **Evidence**: Single best-practice bullet; a "Best Practices & Security" docs page is linked but not summarised.
- **Confidence**: emerging
- **Quote**: "Hooks execute with your user privileges, so always review the source of project-level hooks before enabling them."
- **Our assessment**: Important and under-stated: hooks are arbitrary code committed to the repo, so a cloned repo's `.gemini/settings.json` is an execution vector. The same holds for Claude Code project hooks. The post gives no sandboxing or trust-prompt details.

### Claim 8: Extensions can bundle hooks, giving one-command install of enforcement behaviour
- **Evidence**: Statement plus two named examples (Ralph extension and a Gemini CLI team member's variant).
- **Confidence**: emerging
- **Quote**: "Extension authors can bundle hooks directly within their extension, allowing users to install them with a single command and no manual configuration."
- **Our assessment**: Hooks become a distributable packaging unit, like Claude Code plugins; this also widens the supply-chain surface flagged in Claim 7.

### Claim 9: An `AfterAgent` hook can intercept the completion signal and force a continuous loop (Ralph loop), refreshing context between attempts
- **Evidence**: Description of the Ralph extension; no results, benchmarks or failure data.
- **Confidence**: anecdotal
- **Quote**: "By leveraging an AfterAgent hook, the extension intercepts the agent's completion signal and forces it into a continuous, iterative loop."
- **Our assessment**: Shows hooks used for loop control (the analogue of a Claude Code Stop hook), not only blocking. The claims about preventing "context rot" and a "tireless, autonomous worker" are marketing prose with no evidence; note the post itself calls the technique "viral".

### Claim 10: Hooks are on by default from Gemini CLI v0.26.0, with a `/hooks` command to inspect them
- **Evidence**: Version statement and best-practice bullet.
- **Confidence**: settled (as a fact about the release; it may have changed since)
- **Quote**: "Hooks are enabled by default in Gemini CLI as of v0.26.0+."
- **Our assessment**: Useful dating anchor for the guide's other-harnesses chapter. The post is nearly 11 months old at extraction; later versions may differ.

## Concrete Artifacts

Hook script, attributed to the source (`.gemini/hooks/block-secrets.sh`):

```bash
#!/usr/bin/env bash
# Read hook input from stdin
input=$(cat)
# Extract content being written using jq
content=$(echo "$input" | jq -r '.tool_input.content // .tool_input.new_string // ""')
# Check for common secret patterns
if echo "$content" | grep -qE 'api[_-]?key|password|secret|AKIA[0-9A-Z]{16}'; then
  # Return structured denial to the agent
  cat <<EOF
{
  "decision": "deny",
  "reason": "Security Policy: Potential secret detected in content.",
  "systemMessage": "Security scanner blocked operation"
}
