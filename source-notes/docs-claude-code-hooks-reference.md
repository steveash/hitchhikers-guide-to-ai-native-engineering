---
source_url: https://code.claude.com/docs/en/hooks.md
source_type: docs
title: "Hooks reference (Claude Code docs)"
author: Anthropic (Claude Code documentation)
date_published: unknown (living docs page; references Claude Code v2.1.199 through v2.1.328)
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: settled
issue: "#5200"
---

# Hooks reference (Claude Code docs)

> The vendor's authoritative catalog of hook lifecycle events, handler types, declaration locations, and blocking semantics, showing that the guide's four-event hook example covers a small fraction of the current surface and that exit-code and `onFailure` choices decide whether a hook enforces or merely advises.

## Source Context

- **Type**: docs (official, undated living reference; version-gated statements run v2.1.199 to v2.1.328, so treat it as 2026 material).
- **Author credibility**: First-party Anthropic documentation, authoritative on Claude Code behavior. It makes no efficacy claims, only behavioral specifications.
- **Scope**: Event list, handler types, declaration locations, matchers, exit codes, JSON output and decision control, timeouts, failure handling, managed-hook security controls, plus the Notification matchers. Not covered: the hooks *guide* page (linked, not followed). Caveat: the page is about 300,000 characters. It was read through a summarizing fetch tool in three windows, not verbatim in full. The per-event input schemas and the full decision-control summary table were only partially seen. Quotes below are the fetch tool's quoted fragments and were not re-checked against the raw page.

## Extracted Claims

### Claim 1: The hook lifecycle spans roughly 35 events, far beyond tool-use hooks
- **Evidence**: Lifecycle table grouped as per-session (`SessionStart`, `SessionEnd`), setup (`Setup`), per-turn (`UserPromptSubmit`, `Stop`, `StopFailure`), tool loop (`PreToolUse`, `PostToolUse`, `PostToolUseFailure`, `PostToolBatch`, `PermissionRequest`, `PermissionDenied`), prompt/skill (`UserPromptExpansion`, `PreSkillShellCommand`), subagents/tasks (`SubagentStart`, `SubagentStop`, `TaskCreated`, `TaskCompleted`, `TeammateIdle`), context/config (`InstructionsLoaded`, `ConfigChange`, `CwdChanged`, `DirectoryAdded`, `FileChanged`), worktrees (`WorktreeCreate`, `WorktreeRemove`), compaction/models (`PreCompact`, `PostCompact`, `PreModelSwitch`, `PostModelSwitch`), other (`Notification`, `MessageDisplay`, `Elicitation`, `ElicitationResult`).
- **Confidence**: settled
- **Quote**: "When you start Claude Code with `--init-only`, or with `--init` or `--maintenance` in `-p` mode"
- **Our assessment**: The quote is only the `Setup` row's trigger; the full list is our extraction of the table. Matters for the guide: hooks cover compaction, permissions, subagents, worktrees and config changes, not only PreToolUse/PostToolUse. `PreCompact` is directly relevant to the context-loss failure in failure-hooks-enforcement-2k (Lesson 2).

### Claim 2: There are five handler types, and `agent` is explicitly experimental
- **Evidence**: `command` (shell, stdin JSON), `http` (POSTs JSON to a URL), `mcp_tool`, `prompt` (single-turn model evaluation returning JSON), `agent` (subagent with tools).
- **Confidence**: settled
- **Quote**: "experimental and may change."
- **Our assessment**: The "experimental" fragment is the fetch tool's quote about agent handlers. Model-judged (`prompt`/`agent`) hooks are non-deterministic, so they sit closer to advisory than command hooks. That distinction is our inference, not stated by the page.

### Claim 3: Hooks can be declared in seven places, including managed policy, plugins, skill and subagent frontmatter
- **Evidence**: Table: `~/.claude/settings.json` (all projects), `.claude/settings.json` (shareable), `.claude/settings.local.json` (not shared), managed policy settings (organization-wide), plugin `hooks/hooks.json`, skill frontmatter, subagent frontmatter.
- **Confidence**: settled
- **Quote**: "While that subagent is running"
- **Our assessment**: Quote is the scope cell for subagent frontmatter. Scoping hooks to a skill or subagent lets enforcement travel with the workflow. Identical handlers in multiple settings files run once; plugin and skill copies stay separate.

### Claim 4: Only exit code 2 blocks; exit 1 is a non-blocking error
- **Evidence**: Exit-code section and a warning callout. Behavior of exit 2 varies by event: blocks the call (`PreToolUse`), blocks the prompt (`UserPromptSubmit`), prevents stopping (`Stop`), blocks compaction (`PreCompact`), only shows stderr (`PostToolUse`, tool already ran), ignored (`PermissionDenied`), not read as a decision (`PermissionRequest`).
- **Confidence**: settled
- **Quote**: "Exit code 1 without valid JSON output is a non-blocking error... To enforce a policy, use `exit 2`."
- **Our assessment**: The quote contains the source's own ellipsis. The most actionable enforcement fact in the page: a hook script that crashes or exits 1 silently fails open. Corroborates the guide's "PreToolUse with exit 2" tier and adds the exit-1 trap.

### Claim 5: Timeouts and crashes fail open on PreToolUse unless `onFailure: "block"` is set
- **Evidence**: Timeout defaults 600s for command/http/mcp_tool, 30s for prompt, 60s for agent; 30s on `UserPromptSubmit`, `PreModelSwitch`, `PostModelSwitch`; 10s on `MessageDisplay`. `onFailure: "block"` needs v2.1.295+ (`mcp_tool` v2.1.328+) and has no effect on `Stop`, `SubagentStop`, `TaskCompleted`, `TeammateIdle` or background hooks.
- **Confidence**: settled
- **Quote**: "doesn't block the tool call"
- **Our assessment**: Quote is the fragment about a timed-out PreToolUse hook. Fail-open is the default, so an enforcement hook needs `onFailure: "block"` or a fast deterministic script.

### Claim 6: PreToolUse can rewrite tool input (`updatedInput`), and the rewritten input is what permission rules see
- **Evidence**: Decision-control table for PreToolUse; precedence `deny` > `defer` > `ask` > `allow` when hooks disagree; deny and ask rules are still evaluated regardless of hook output.
- **Confidence**: settled
- **Quote**: "Replaces the entire input object, so include unchanged fields alongside modified ones."
- **Our assessment**: Hooks can silently transform behavior (for example inject flags), not only veto. Pairing with `allow` auto-approves the rewritten call, which is powerful and needs review discipline.

### Claim 7: `updatedToolOutput` changes only what Claude sees, not what the tool did
- **Evidence**: PostToolUse decision table and warning block; `decision: "block"` only adds a reason beside the original output.
- **Confidence**: settled
- **Quote**: "`updatedToolOutput` only changes what Claude sees. The tool has already run by the time the hook fires, so any files written, commands executed, or network requests sent have already taken effect."
- **Our assessment**: Output redaction is context hygiene, not prevention. Prevention must be at PreToolUse.

### Claim 8: `continue: false` does not block a PreToolUse call; `permissionDecision: "deny"` does
- **Evidence**: Universal JSON fields table.
- **Confidence**: settled
- **Quote**: "It doesn't block a `PreToolUse` tool call, so to do that, also return `permissionDecision: \"deny\"`."
- **Our assessment**: A common misconfiguration source. Worth a one-line warning in the guide.

### Claim 9: Async hooks and `PostToolUse` hooks cannot enforce; the page steers blocking logic to non-async hooks
- **Evidence**: Page fragments on `async: true` and on timeouts discarding `UserPromptSubmit` output.
- **Confidence**: settled
- **Quote**: "which means the hook can't block or rewrite the result."
- **Our assessment**: The async option suits slow tests or notifications, not gates.

### Claim 10: `if` filters and matchers are best-effort; hard allow/deny belongs in the permission system
- **Evidence**: Matcher rules (exact list vs unanchored JS regex; MCP needs `mcp__server__.*`; events like `UserPromptSubmit` and `Stop` silently ignore `matcher`).
- **Confidence**: settled
- **Quote**: "use the permission system rather than a hook to enforce a hard allow or deny."
- **Our assessment**: Honest vendor admission that hooks are not the strongest layer. Supports the guide's layered permission/hook/sandbox framing.

### Claim 11: Organizations can force hooks via managed settings that users cannot disable
- **Evidence**: `disableAllHooks` in user/project/local settings cannot disable managed hooks; `allowManagedHooksOnly` blocks user, project, local and plugin hooks; `allowedHttpHookUrls` and `httpHookAllowedEnvVars` limit HTTP hooks; project-scoped frontmatter hooks follow workspace trust.
- **Confidence**: settled
- **Quote**: "can't disable those managed hooks."
- **Our assessment**: Gives the org-level enforcement story the guide lacks. See also docs-claude-code-memory-and-instruction-files Claim 2 on managed settings vs. CLAUDE.md.

### Claim 12: Hooks inject context via `additionalContext`, with a size cap
- **Evidence**: `additionalContext` is injected as a system reminder; strings over 10,000 characters are saved to a file with the path plus a 2,000-character preview. `SessionStart`, `SubagentStart`, `PostModelSwitch` have context-only output.
- **Confidence**: settled
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Ties to the guide's "silent behavior injection" framing; the 10,000-character spill is a concrete limit for context-injection hooks.

## Concrete Artifacts

```json
// Source: hooks reference, handler example (as returned by fetch tool)
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "if": "Bash(rm *)",
            "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/block-rm.sh",
            "args": []
          }
        ]
      }
    ]
  }
}
```

```json
// Source: hooks reference, PostToolUse updatedToolOutput example
{
  "hookSpecificOutput": {
    "hookEventName": "PostToolUse",
    "additionalContext": "Additional information for Claude",
    "updatedToolOutput": {
      "stdout": "[redacted]",
      "stderr": "",
      "interrupted": false,
      "isImage": false
    }
  }
}
```

Notification matchers: `permission_prompt`, `idle_prompt`, `auth_success`, `auth_storage_failure`, `elicitation_dialog`, `elicitation_url_dialog`, `elicitation_complete`, `elicitation_response`.

## Cross-References

- **Corroborates**: failure-hooks-enforcement-2k, Lesson 3 (hooks operate outside the context window and are the deterministic layer) and Lesson 2 (compaction threat; `PreCompact`/`PostCompact` events exist for this); docs-claude-code-memory-and-instruction-files, Claim 1 (CLAUDE.md is context; use a PreToolUse hook to block).
- **Contradicts**: none found. Tension to note, not filed: the page says hooks cannot be the hard layer (Claim 10), while the failure report treats hooks as architecturally superior to prose. These differ in comparison target, so it is not a contradiction.
- **Extends**: failure-hooks-enforcement-2k (adds the official event surface and fail-open semantics); docs-ghaw-permissions-reference (a parallel permission-model reference for a different platform).
- **Novel**: full event catalog, five handler types, `onFailure: "block"`, exit-1 non-blocking trap, `updatedInput`/`updatedToolOutput`, decision precedence, `allowManagedHooksOnly`.

## Guide Impact

- **guide/guardrails.md, "Hooks — Silent Behavior Injection"**: replace the four-event example with a short event-group table (Claim 1) and handler types (Claim 2). The existing enforcement ladder ("PreToolUse hooks with exit 2") should add the caveats from Claims 4, 5 and 8: exit 1 and timeouts fail open, `continue:false` does not block.
- **guide/guardrails.md**: add a distinction between enforcing (PreToolUse deny, exit 2, `onFailure: "block"`), rewriting (`updatedInput`, `updatedToolOutput`) and advising (additionalContext, async, PostToolUse) hooks (Claims 6, 7, 9).
- **sticky-notes/ref-claude-code.md**: add declaration locations (Claim 3) and managed-hook controls (Claim 11).

## Extraction Notes

- The page is very large; extraction used a fetch tool that summarizes and returned fragments across three windows (0-100k, 100k-200k, 200k-300k characters). The third window's output was saved to disk and only its opening (Notification matchers) was reviewed; the `stop_hook_active` loop-protection section and most per-event input schemas were not extracted. A follow-up pass could cover them.
- Quotes are the fetch tool's quoted fragments; the Assayer should spot-check them against the live page.
- Event count (~35) is our tally of the lifecycle table.
