---
source_url: https://code.claude.com/docs/en/permissions.md
source_type: docs
title: "Configure permissions (Claude Code docs)"
author: Anthropic (Claude Code documentation)
date_published: unknown (living docs page; references Claude Code v2.1.172 through v2.1.326)
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: settled
issue: "#5198"
---

# Configure permissions (Claude Code docs)

> The official Claude Code permissions reference: deny → ask → allow evaluation with first match winning, merged rules across all scopes where a deny anywhere wins, hooks that cannot override deny/ask rules, six permission modes, and an explicit list of what Bash rules do not match.

## Source Context

- **Type**: docs (vendor reference page, living document)
- **Author credibility**: Anthropic, the product vendor. Primary source for Claude Code behavior. Version notes are scattered through the page (for example v2.1.172, v2.1.257, v2.1.292, v2.1.326).
- **Scope**: Rule semantics and evaluation order, modes, rule syntax per tool (Bash, PowerShell, Read/Edit, WebFetch, MCP, Agent, Cd), hooks and mods precedence, working directories, sandbox interaction, managed settings, settings precedence, workspace trust. It defers to sub-pages for mode details (`permission-modes`), settings keys (`settings-reference`), sandboxing and hooks. Those sub-pages were not followed; only this page was read in full.

## Extracted Claims

### Claim 1: Rules are evaluated deny → ask → allow, first match wins, and specificity does not change the order
- **Evidence**: Direct statement on the page, plus a worked example (`Bash(aws *)` deny vs `Bash(aws s3 ls)` allow).
- **Confidence**: settled
- **Quote**: "Rules are evaluated in order: deny, then ask, then allow. The first match in that order determines the outcome, and rule specificity doesn't change the order."
- **Our assessment**: Buy it; first-party and unambiguous. This is the core correction to the guide's earlier three-level deny/check/prompt model. Practical consequence: you cannot write "deny broad, allow narrow" exceptions; carve-outs must be done by narrowing the deny itself.

### Claim 2: An allow rule cannot carve an exception out of a deny rule, and the same holds between ask and allow
- **Evidence**: Explicit example in the "Manage permissions" section.
- **Confidence**: settled
- **Quote**: "An allow rule can't carve an exception out of a deny rule. The same precedence applies between ask and allow: a matching ask rule prompts even when a more specific allow rule also matches the same call."
- **Our assessment**: Differs from firewall-style "most specific wins" intuition. Worth stating plainly in the guide because people will write `deny: Bash(rm *)` plus `allow: Bash(rm ./tmp/*)` and expect the latter to work.

### Claim 3: Permission rules from all settings levels and CLI args are combined; a deny at any scope beats an allow at any other scope
- **Evidence**: "Settings precedence" section, with managed-settings and `--allowedTools` examples.
- **Confidence**: settled
- **Quote**: "If a tool is denied at any level, no other level can allow it. For example, a managed settings deny can't be overridden by `--allowedTools`, and `--disallowedTools` can add restrictions beyond what managed settings define."
- **Our assessment**: Directly opposes the "outer tiers override inner ones" model in the old guide text (ccunpacked Claim 14). The model is merge-then-deny-first, not a scope hierarchy. One exception on the page: project allow rules wait for workspace trust (Claim 11), and `!` negations only carve out rules from the same source.

### Claim 4: A user-level deny blocks a project-level allow, and the reverse
- **Evidence**: Stated in Settings precedence.
- **Confidence**: settled
- **Quote**: "The same holds across settings scopes: if user settings allow a permission and project settings deny it, the deny rule blocks it. The reverse is also true: a user-level deny blocks a project-level allow, because deny rules from any scope are evaluated before allow rules."
- **Our assessment**: Confirms scope does not matter for deny vs allow. Managed settings are special only in that users cannot remove their rules, and a few keys only they can set.

### Claim 5: A PreToolUse hook's `"allow"` does not bypass deny or ask rules, but a hook that exits with code 2 blocks even when an allow rule matches
- **Evidence**: "Precedence among rules, hooks, and mods" section.
- **Confidence**: settled
- **Quote**: "PreToolUse hook decisions don't bypass permission rules."
- **Quote (second)**: "A hook that exits with code 2 stops the tool call before permission rules are evaluated, so the block applies even when an allow rule would otherwise let the call proceed."
- **Our assessment**: Gives a clean recipe: allow `Bash` broadly, then block a few commands with a PreToolUse hook. Consistent with the hooks reference note (see Cross-References). Hooks can tighten, not loosen, past deny/ask.

### Claim 6: Rules are enforced by Claude Code, not the model; CLAUDE.md instructions do not change them
- **Evidence**: NOTE callout under "Manage permissions".
- **Confidence**: settled
- **Quote**: "Permission rules are enforced by Claude Code, not by the model. Instructions in your prompt or `CLAUDE.md` shape what Claude tries to do, but they don't change these rules."
- **Our assessment**: Good one-line justification for the guide's "instructions are advice, permissions are enforcement" principle.

### Claim 7: A bare tool-name deny removes the tool from Claude's context; a scoped deny leaves the tool and blocks matching calls
- **Evidence**: Explicit description, with the `EndConversation` exception.
- **Confidence**: settled
- **Quote**: "A bare tool name like `Bash` removes the tool from Claude's context entirely, so Claude never sees it."
- **Our assessment**: Useful distinction for context engineering: a bare deny also shrinks the tool-definition footprint, a scoped deny does not. The page links to the prompt-caching page for mid-session effects (see `docs-claude-code-prompt-caching.md`).

### Claim 8: There are six permission modes, not a three-level model
- **Evidence**: Mode table: `default` (alias `manual`), `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions`.
- **Confidence**: settled
- **Quote**: "`dontAsk` | Auto-denies every call that would otherwise prompt"
- **Our assessment**: Modes are orthogonal to the allow/ask/deny rule types; the old guide conflated them. `permissions.denyInsteadOfPrompting` gives dontAsk-like behavior inside any mode, and `disableBypassPermissionsMode` / `disableAutoMode` can switch modes off (best placed in managed settings).

### Claim 9: Bash deny/ask rules are not a security boundary; they match the command text Claude writes
- **Evidence**: Table of rules vs forms they do not stop, e.g. `Bash(curl *)` does not stop `/usr/bin/curl` or `sh -c 'curl ...'`; `Bash(git push *)` does not stop `git -C . push`.
- **Confidence**: settled
- **Quote**: "a deny or ask rule covers the invocation Claude usually produces and isn't a security boundary around the program."
- **Our assessment**: Strong vendor admission that supports layering permissions with OS sandboxing and hooks (the page says to use sandboxing "for filesystem and network enforcement that doesn't depend on the command text"). Compound commands are split on `&&`, `||`, `;`, `|`, `|&`, `&` and newlines, and deny/ask match any subcommand, including nested ones.

### Claim 10: Bash argument-constraining patterns are fragile, and `WebFetch` alone does not prevent network access
- **Evidence**: WARNING callout using `Bash(curl http://github.com/ *)` and four ways to bypass it.
- **Confidence**: settled
- **Quote**: "Note that using WebFetch alone doesn't prevent network access. If Bash is allowed, Claude can still use `curl`, `wget`, or other tools to reach any URL."
- **Our assessment**: Concrete, reusable failure mode for the guardrails chapter. Recommended mitigations: deny curl/wget plus `WebFetch(domain:...)`, PreToolUse URL validation, sandbox network allowlist.

### Claim 11: Project `permissions.allow` rules and `additionalDirectories` are ignored until the user accepts workspace trust; `deny` and `ask` are not gated
- **Evidence**: "Project allow rules and workspace trust" section and a table of what runs before trust (hooks, `env`, and helper commands are still used).
- **Confidence**: settled
- **Quote**: "`deny` and `ask` rules aren't affected, since they only restrict."
- **Our assessment**: Capability-granting config from a cloned repo is gated, but hooks in settings files and the `env` block are not. The page gives mitigations for `claude -p` in untrusted repos (`--setting-sources user`, `--bare`, `--settings '{"disableAllHooks": true}'`).

### Claim 12: Read/Edit deny rules apply to built-in file tools on a best-effort basis; Bash subprocesses can still read denied files
- **Evidence**: "What Read and Edit rules cover" and WARNING callout; `.claudeignore` has no effect.
- **Confidence**: settled
- **Quote**: "If your project has a `.claudeignore` file, it has no effect, so move its entries into `Read` deny rules."
- **Our assessment**: Notable gotcha. Also path-syntax traps: `/path` is anchored to the settings source, not the filesystem root; `//path` is absolute. `Write(path)`, `Glob(path)` and `Grep(path)` rules do not match; use `Edit` / `Read`.

### Claim 13: Deny rules for symlinks match either the requested or resolved path; allow rules need both to match
- **Evidence**: "How rules match a symlinked path" section with a `~/.ssh/id_rsa` example.
- **Confidence**: settled
- **Quote**: "**Deny rules**: apply when either the requested path or the file it resolves to matches."
- **Our assessment**: Sound fail-closed design; low guide relevance beyond a mention.

### Claim 14: Permissions and sandboxing are complementary layers; the sandbox still holds if a prompt injection bypasses Claude's decision-making
- **Evidence**: "How permissions interact with sandboxing" section; `sandbox.autoAllowBashIfSandboxed` makes sandboxed Bash run without prompting.
- **Confidence**: settled
- **Quote**: "Use both for defense-in-depth, since sandbox restrictions still apply even if a prompt injection bypasses Claude's decision-making."
- **Our assessment**: Vendor endorsement of the layered model. Note `blockWritesOutsideWorkingDirectories` "doesn't limit shell commands, MCP tools, or the programs hooks run".

### Claim 15: Managed settings cannot be overridden by users or projects, apart from a few security-sensitive keys
- **Evidence**: "Managed settings" section; `allowManagedPermissionRulesOnly` makes managed settings the only source of permission rules.
- **Confidence**: settled
- **Quote**: "administrators deploy managed settings that user and project settings can't override, apart from a few [security-sensitive keys]"
- **Our assessment**: Managed settings do sit above project settings, but the mechanism for permission rules is merge plus deny-wins, not an override. Details on delivery and exceptions live on other pages that were not read.

### Claim 16: Installed "mods" can approve calls after PreToolUse hooks, and whether deny rules hold depends on whether managed settings or a Team/Enterprise login is present
- **Evidence**: Detailed list of default-guard outcomes vs. a setup lacking them.
- **Confidence**: settled (documented), but novel and unverified in practice
- **Quote**: "Your setup might lack managed settings, a `managed-mcp.json` file, and a Team or Enterprise `/login` as the session's credential. In that setup, the mod can approve a call that a `PreToolUse` hook blocked, and some calls that a deny rule refuses."
- **Our assessment**: A significant carve-out to "deny always wins" that the guide should not overstate: it holds for rules, hooks and settings, but unmanaged setups with a third-party mod can differ. Mods are covered on other pages not read here.

## Concrete Artifacts

```json
// Source: code.claude.com/docs/en/permissions.md, "Wildcard patterns"
{
  "permissions": {
    "allow": [
      "Bash(npm run *)",
      "Bash(git commit *)"
    ],
    "deny": [
      "Bash(git push *)"
    ]
  }
}
```

```json
// Source: same page, "Tool name wildcards" (deny every MCP tool)
{
  "permissions": {
    "deny": [
      "mcp__*"
    ]
  }
}
```

```json
// Source: same page, "Allow or deny every fetch" (fetch freely, sandbox allowlist unchanged)
{
  "permissions": {
    "allow": ["WebFetch"]
  }
}
```

```text
Source: same page, "Permission modes" table (mode names)
default | acceptEdits | plan | auto | dontAsk | bypassPermissions
```

```text
Source: same page, "How path patterns match"
//path   Absolute path from filesystem root      Read(//Users/alice/secrets/**)
~/path   Path from home directory                Read(~/Documents/*.pdf)
/path    Path relative to the settings source    Edit(/src/**/*.ts)
path     Path relative to current directory      Read(*.env)
```

```bash
# Source: same page, "Check the parameters Claude sends"
claude -p "Use a subagent on Opus to list the test files" --output-format stream-json --verbose
```

Settings keys named on the page: `defaultMode`, `permissions.disableBypassPermissionsMode`, `permissions.disableAutoMode`, `permissions.denyInsteadOfPrompting`, `permissions.blockReadsOutsideWorkingDirectories`, `permissions.blockWritesOutsideWorkingDirectories`, `allowManagedPermissionRulesOnly`, `sandbox.autoAllowBashIfSandboxed`.

## Cross-References

- **Corroborates**:
  - `docs-claude-code-hooks-reference.md` Claim 6 (precedence among hooks and rules, "deny and ask rules are still evaluated regardless of hook output") and Claim 10 ("use the permission system rather than a hook to enforce a hard allow or deny").
  - `docs-claude-code-hooks-reference.md` Claim 4 (only exit code 2 blocks), consistent with this page's exit-2 behavior.
  - `blog-simonwillison-breaking-auto-mode.md` Claim 11 (sandbox rather than rely on classifier), consistent with Claims 9 and 14 above.
- **Contradicts**:
  - `blog-ccunpacked-claude-code-architecture.md` Claim 14 ("3 permission levels (deny→check→prompt)" and four context tiers). The official page documents deny/ask/allow evaluation with merged scopes where deny wins. Contradiction issue filed: #5392. No verdict is picked here.
- **Extends**:
  - `blog-anthropic-claude-code-auto-mode.md` Claim 9 (three-tier permission structure under auto mode) and Claim 1 (users approve most prompts): this page supplies the rule layer and the dontAsk / denyInsteadOfPrompting alternatives to prompting.
  - `failure-hooks-enforcement-2k.md`: the failure there is hooks-based enforcement; this page shows which controls are enforced by Claude Code itself versus hooks.
  - `docs-claude-code-prompt-caching.md` for the effect of denying a whole tool mid-session (linked from this page; not re-verified here).
- **Novel**:
  - Exact evaluation order and "no carve-outs" semantics, with the cross-scope deny-wins rule.
  - Table of Bash forms that deny rules do not stop (`/usr/bin/curl`, `sh -c`, `git -C . push`).
  - Workspace-trust gating of project allow rules, and the `claude -p` untrusted-repo mitigations.
  - Mods carve-out to rule precedence in unmanaged setups.
  - Path-anchoring semantics (`/path` vs `//path`), allow vs deny depth difference for `src/**`.
  - `.claudeignore` has no effect.
- `docs-ghaw-permissions-reference.md` covers GitHub Agentic Workflows and does not overlap.

## Guide Impact

- **Chapter ref-claude-code, "The Permission Architecture"**: The section already withdraws the three-level model. Replace its reliance on the enterprise security guide for rule order and scope with this page, and mark the rule-order table "checked against the product docs 2026-12-07". Add the ask example from this page, and fill the `ask` row ("none given in the sources"), for instance `Bash(git push *)` as an ask rule.
- **Chapter ref-claude-code**: State that scopes are merged and deny wins at any scope. Remove any wording that implies outer scopes override inner ones. Add the mode list (`default`, `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions`) and note that modes are separate from rule types.
- **Chapter guardrails (permissions)**: Add (a) no allow carve-outs from deny, (b) hooks cannot loosen deny/ask but exit 2 can block past an allow, (c) Bash rules are not a security boundary, so pair with sandboxing, citing the Claim 9 table, (d) `.claudeignore` is ignored, and (e) the unmanaged-mod caveat.
- **Chapter ref-claude-code (config/security)**: Note workspace-trust gating of project allow rules and the `claude -p` mitigations when running in an unfamiliar repo.

## Extraction Notes

- Read the full page (about 875 lines as fetched, via WebFetch which returned the page's markdown text). Quotes were copied from that text. Because WebFetch output may have been lightly processed, the Assayer should spot-check against the live page.
- Did not follow linked sub-pages (`permission-modes`, `settings`, `sandboxing`, `mods`); claims about their content are limited to what this page says.
- The issue's Prospector summary was used only as a checklist; every claim above was verified against the page text.
- The page is a living document with in-text version markers; behavior may change. `date_published` is therefore unknown.
