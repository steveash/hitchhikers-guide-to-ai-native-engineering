# Tool Notes: Claude Code

> **Tool notes.** This page holds facts about Claude Code that depend on the
> tool and its version: settings keys, command names, thresholds and
> defaults. Each fact gives the date of its source, and the Claude Code
> version where the source states one. Everything here is drawn from source
> notes and has not been re-checked against Anthropic's documentation on any
> later date unless the text says so.

On this page:

- **Configuration:**
  [permissions](#the-permission-architecture),
  [instruction files](#instruction-files-claudemd-agentsmd-and-rules),
  [where customization lives](#where-customization-lives),
  [hooks](#hooks),
  [sandbox](#sandbox-and-managed-sandbox-keys),
  [shell command checks](#shell-command-checks),
  [plugins and mods](#plugins-and-mods)
- **Sessions:**
  [session commands](#session-commands),
  [session transcripts](#the-hidden-persistence-layer-session-jsonl-files),
  [compaction](#compaction-triggers-steering-and-cost),
  [what persists across compaction](#what-persists-across-compaction),
  [tool loading](#tool-loading),
  [prompt cache](#prompt-cache-layers-lifetime-and-what-breaks-it),
  [memory](#memory),
  [Opus 5.6 behavior](#opus-56-checking-effort-and-redirects)
- **Unattended and parallel work:**
  [goal and loop commands](#goal-and-loop-commands),
  [subagents and dynamic workflows](#subagents-and-dynamic-workflows),
  [code review and Claude Ship](#code-review-and-claude-ship)
- **Organization:**
  [spend caps](#spend-caps-gateway-and-managed-agents),
  [Claude Tag in Slack](#claude-tag-in-slack)

---

## The Permission Architecture

The principles are in [Guardrails](guardrails.md#permissions). This section
records what Claude Code is documented to do. Unless marked otherwise, the
facts come from Anthropic's enterprise security guide (2026-11-23), which
names no Claude Code version. Its settings keys were taken from the guide
and have not been checked against the product documentation.

An earlier version of this section described three permission levels (deny,
check, prompt) and a four-tier hierarchy in which "outer overrides inner".
That came from a third-party reading of the source code in early 2026 and
does not match the vendor's own description. It is withdrawn. [editorial]

### Rule types

Permission rules come in three types, evaluated in this order (2026-11-23):

| Type | At runtime | Example |
|------|------------|---------|
| `deny` | Checked first. A matching tool call is refused. | `Read(.env*)`, `Bash(curl *)` |
| `ask` | Checked second. A matching call waits for a person to approve it. | none given in the sources |
| `allow` | Checked last. A matching call runs without a prompt. | `Bash(make test)`, `Bash(git *)` |

[source: blog-anthropic-enterprise-guide-securing-coding-agents, Claim 9] [settled]

The guide states the order. The one-line runtime descriptions follow from
the rule names and are ours. [editorial] The example rules are from the
managed-settings sample in Anthropic's SDLC playbook (2026-08-21), which
pins `requiredMinimumVersion` to `2.1.193`.
[source: blog-anthropic-ai-native-sdlc-playbook, Claim 9] [settled]

What the guide adds about how rules are applied (2026-11-23):

- Deny and ask rules apply "to each part of a command in every permission
  mode, including bypassPermissions".
- Bash commands are parsed before matching: "Without parsing, a permission
  rule allowing git status would also approve git status && curl
  attacker.example, and wrapping a denied command in a subshell would get it
  past the rule."
- Subagents inherit the parent session's rules and mode.
- A hook cannot approve a call past a deny or ask rule.
- Broad allow rules such as `Bash(python:*)` are warned against, and rules
  are not a boundary by themselves: "Command rules match what the agent
  types, so back them with the sandbox and egress allowlist."

[source: blog-anthropic-enterprise-guide-securing-coding-agents, Claims 9, 10] [settled]

**Checked against the permissions documentation (2026-12-07; the page
carries version markers from v2.1.172 to v2.1.326).** The order above is
confirmed, with two consequences the guide did not state:

- "The first match in that order determines the outcome, and rule
  specificity doesn't change the order." So "An allow rule can't carve an
  exception out of a deny rule": with `Bash(aws *)` denied, an allow rule
  for `Bash(aws s3 ls)` never applies. The same holds between ask and
  allow. Narrow the deny rule instead.
  [source: docs-claude-code-permissions, Claims 1, 2] [settled]
- A `PreToolUse` hook that returns `"allow"` does not get past a deny or
  ask rule, but "A hook that exits with code 2 stops the tool call before
  permission rules are evaluated, so the block applies even when an allow
  rule would otherwise let the call proceed."
  [source: docs-claude-code-permissions, Claim 5] [settled]
- Bash rules match the command text: "a deny or ask rule covers the
  invocation Claude usually produces and isn't a security boundary around
  the program." The page's own examples: `Bash(curl *)` does not stop
  `/usr/bin/curl` or `sh -c 'curl ...'`, and `Bash(git push *)` does not
  stop `git -C . push`. Denying `WebFetch` does not stop network access
  while Bash can run `curl`.
  [source: docs-claude-code-permissions, Claims 9, 10] [settled]
- A bare tool name in a deny rule (`Bash`) removes the tool from Claude's
  context. A scoped deny leaves the tool in place and blocks matching
  calls.
  [source: docs-claude-code-permissions, Claim 7] [settled]
- Read and Edit deny rules cover the built-in file tools only; a Bash
  subprocess can still read a denied file. "If your project has a
  `.claudeignore` file, it has no effect, so move its entries into `Read`
  deny rules."
  [source: docs-claude-code-permissions, Claim 12] [settled]

### Where rules are set

Permission rules live in settings files. An instruction file such as
`CLAUDE.md` is prose for the model and enforces nothing.
[source: blog-anthropic-steering-claude-code-mechanisms, Claim 13] [settled]

| Scope | Where | Who controls it |
|-------|-------|-----------------|
| Project | `.claude/settings.json`, in git | The team; anyone who can commit |
| Organization | Managed settings | The platform or IT admin; "individual engineers cannot switch them off" |

[source: blog-anthropic-ai-native-sdlc-playbook, Claim 9] [settled]

Scopes do not override one another for permission rules. Rules from every
settings level and from CLI arguments are combined, and "If a tool is denied
at any level, no other level can allow it." The permissions documentation
(2026-12-07) is explicit that this runs both ways: "a user-level deny blocks
a project-level allow, because deny rules from any scope are evaluated
before allow rules." Managed settings differ in that users and projects
cannot remove them, "apart from a few security-sensitive keys".
[source: docs-claude-code-permissions, Claims 3, 4, 15] [settled]

A cloned repository's settings are partly gated. Project
`permissions.allow` rules and `additionalDirectories` are ignored until the
user accepts workspace trust; "`deny` and `ask` rules aren't affected, since
they only restrict." Hooks and the `env` block in project settings are not
gated in the same way. For `claude -p` in a repository you have not
reviewed, the page lists `--setting-sources user`, `--bare` and
`--settings '{"disableAllHooks": true}'`.
[source: docs-claude-code-permissions, Claim 11] [settled]

One exception to "deny wins" is documented: in a setup without managed
settings, a `managed-mcp.json` file or a Team or Enterprise login, an
installed mod "can approve a call that a `PreToolUse` hook blocked, and some
calls that a deny rule refuses." Mods are under
[Plugins and Mods](#plugins-and-mods).
[source: docs-claude-code-permissions, Claim 16] [settled]

Managed settings (2026-11-23) can arrive from three sources: server-managed,
MDM or OS-level policy, and a managed file. "By default, Claude Code applies
only the highest-ranked source and ignores the others, in that order, with
no warning." Setting `managedSourcesBehavior` to `"merge"` combines them,
and `/status` shows what is in force. The trap: MDM turns the sandbox on, a
managed file holds the allowlist, and the allowlist never applies.
[source: blog-anthropic-enterprise-guide-securing-coding-agents, Claim 15] [settled]

Managed keys that lock the permission layer, as named in the guide
(2026-11-23) and the playbook sample (2026-08-21):

| Key | Purpose, as the sources give it |
|-----|---------------------------------|
| `permissions.deny` | Deny rules, including Read rules for sensitive paths |
| `allowManagedPermissionRulesOnly` | Only managed permission rules count |
| `permissions.disableBypassPermissionsMode` | Turns off bypass mode (`"disable"` in the playbook sample) |
| `allowManagedHooksOnly` | Stops user, project and plugin hooks |
| `allowedMcpServers`, `allowManagedMcpServersOnly` | Restrict MCP servers to a managed list |
| `strictKnownMarketplaces` | A list of plugin marketplaces (one GitHub repo in the playbook sample; the sample does not explain the key) |

[source: blog-anthropic-enterprise-guide-securing-coding-agents, Claims 10, 15; blog-anthropic-ai-native-sdlc-playbook, Claim 9] [settled]

The sandbox keys are under
[Sandbox and Managed Sandbox Keys](#sandbox-and-managed-sandbox-keys).

### Modes

Auto mode, in which a classifier reviews actions in place of a person, is
the default as of 2026-11-23. Anthropic's stated reason is a study in which
"1,053 paid testers caught 13.6% of dangerous commands, and auto mode
blocked 89% of the same commands." The same guide: "Auto mode relies on
classification systems and does not eliminate all risk."
[source: blog-anthropic-enterprise-guide-securing-coding-agents, Claim 7] [emerging]

From the launch description (2026-03-25, not re-verified):

- "Blanket code execution permissions are dropped on entering auto mode."
- A blocked action comes back to the agent as a tool result. "Sessions with
  3 consecutive denials or 20 total denials escalate to human review (or
  terminate in headless mode)."

[source: blog-anthropic-claude-code-auto-mode, Claims 7, 9] [stale]

Two other modes are named in the sources: `bypassPermissions`, which deny
and ask rules still override and which a managed key can turn off, and
"accept edits", which a Gusto engineer switches to when a session touches
production infrastructure so that he can check each tool call.
[source: blog-anthropic-enterprise-guide-securing-coding-agents, Claim 9; blog-anthropic-auto-mode-production-case-studies, Claim 9] [emerging]

The permissions documentation (2026-12-07) lists six modes: `default`
(alias `manual`), `acceptEdits`, `plan`, `auto`, `dontAsk` and
`bypassPermissions`. Modes are separate from the allow, ask and deny rules.
`dontAsk` "Auto-denies every call that would otherwise prompt".
`permissions.disableBypassPermissionsMode` and `permissions.disableAutoMode`
switch modes off.
[source: docs-claude-code-permissions, Claim 8] [settled]

---

## Instruction Files: CLAUDE.md, AGENTS.md and Rules

What to put in these files is in [Harness](harness.md). When each one loads
and what it costs is under
[Where Customization Lives](#where-customization-lives); what survives
compaction is under
[What Persists Across Compaction](#what-persists-across-compaction).

**`AGENTS.md` is read natively from version 2.1.277** (reported 2026-09-18).
Anthropic's Thariq Shihipar: "We're adding support for AGENTS.md to Claude
Code. Starting today in version 2.1.277, if there is no CLAUDE.md in a
folder, Claude will check for and use AGENTS.md."
[source: blog-simonwillison-claude-code-mods-agents-md, Claim 1] [settled]
Anthropic's changelog entry (2026-09-18, marked generally available; checked
2026-12-07) adds a later version for some setups: "Requires Claude Code
2.1.277 or later, or 2.1.281 or later in some setups, such as on Amazon
Bedrock or with telemetry off." The setting is "under Project instructions in
/config."
[source: docs-claude-changelog-claude-code-reads-agents-md, Claims 3, 4] [settled]

The behavior comes from a built-in plugin, `agents-md`. Its README, as
fetched on 2026-09-25, specifies:

- **Default mode, `claude-md-or-agents-md`.** "a project with no instruction
  files of its own gets its `AGENTS.md` files instead, loaded exactly where
  and how `CLAUDE.md` would be." A `CLAUDE.md`, `.claude/CLAUDE.md` or
  `CLAUDE.local.md` in any directory from the root down to the working
  directory counts as the project's own, and `AGENTS.md` is then not loaded
  anywhere in the project. The organization's managed file and the user's
  `~/.claude/CLAUDE.md` do not count.
  [source: blog-simonwillison-claude-code-mods-agents-md, Claim 5] [settled]
- **Other modes.** The option is `instructionFiles`, with the values
  `claude-md`, `claude-md-or-agents-md`, `claude-md-and-agents-md` and
  `managed-only`. An older key, `projectInstructions`, is still honoured.
  [source: blog-simonwillison-claude-code-mods-agents-md, Claim 10] [settled]
- **Same treatment as `CLAUDE.md`.** An `AGENTS.md` the plugin loads is
  placed and framed as a project instruction file, and is skipped by the
  agents that skip project instructions (Explore, Plan, or a custom agent
  with `omitClaudeMd`).
  [source: blog-simonwillison-claude-code-mods-agents-md, Claim 6] [settled]
- **Nested files differ.** The README lists eight differences from nested
  `CLAUDE.md` handling. Two that matter in practice: "Nested files attach on
  a text `Read` only", not for a file `@`-mentioned in the prompt or opened
  in the IDE, and a nested `AGENTS.md` is not restored after compaction.
  [source: blog-simonwillison-claude-code-mods-agents-md, Claim 7] [settled]

To load both files in a project that has both, set the option in
`~/.claude/settings.json`, with `--settings`, or in managed settings:

```json
{
  "pluginConfigs": {
    "agents-md@builtin": {
      "options": { "instructionFiles": "claude-md-and-agents-md" }
    }
  }
}
```
[source: blog-simonwillison-claude-code-mods-agents-md, Claim 10] [settled]

The plugin API underneath is early access and "may change between releases
without notice", so treat the option names as of September 2026.
[source: blog-simonwillison-claude-code-mods-agents-md, Claim 9] [settled]

**Rules.** Files in `.claude/rules/` load at session start, or only when a
matching file is touched if the rule has a `paths` field (2026-06-18).
[source: blog-anthropic-steering-claude-code-mechanisms, Claim 4] [settled]

**Auditing.** `/doctor`, run inside a session, reviews configuration:
unused skills, MCP servers and plugins against their context cost,
over-specified `CLAUDE.md` files, and slow hooks. `claude doctor`, run from
a shell, "only prints installation diagnostics" (2026-08-27, one
practitioner's account).
[source: blog-addyosmani-audit-agent-files, Claims 10, 11] [emerging]

---

## Hooks

When to use a hook, and what one does not guarantee, is in
[Guardrails](guardrails.md#hooks).

**Types** (2026-06-18). There are five: "command, HTTP, mcp_tool, prompt,
and agent. All hooks are deterministically triggered. The first three
execute deterministically while the latter two, prompt and agent, use
Claude's judgment".
[source: blog-anthropic-steering-claude-code-mechanisms, Claim 8] [settled]

**Blocking** (2026-08-21). A `PreToolUse` hook that exits with code 2 blocks
the tool call, and what it writes to stderr goes back to Claude. Anthropic's
deploy-gate example, registered in `.claude/settings.json`:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          { "type": "command",
            "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/production-gate.sh" }
        ]
      }
    ]
  }
}
```

```bash
#!/bin/bash
# Production deploys require a named release authorization
cmd=$(jq -r '.tool_input.command' < /dev/stdin)
if [[ "$cmd" == *"deploy"* && "$cmd" == *"production"* ]]; then
  if [ -z "$RELEASE_APPROVAL" ]; then
    echo "Production deploys need a release authorization." >&2
    exit 2 # exit 2 blocks the action; the message goes to Claude
  fi
fi
exit 0
```
*`.claude/hooks/production-gate.sh`, from Anthropic's AI-Native SDLC
playbook; indentation added.*
[source: blog-anthropic-ai-native-sdlc-playbook, Claim 9] [settled]

The script matches on command text, so it has the limit described in
Guardrails: a deploy wrapped in a script with another name passes.
[editorial]

**Failure behavior** (2026-11-23). "By default, a hook that fails or times
out lets the call through." Setting `onFailure` to `"block"` on the hook
makes a failed or timed-out hook block the call. `allowManagedHooksOnly`
stops user, project and plugin hooks from running. `ConfigChange` hooks can
reject a loosening of settings in the middle of a session.
[source: blog-anthropic-enterprise-guide-securing-coding-agents, Claim 10] [settled]

**On-demand hooks** (2026-06-03). A skill can switch a hook on for the rest
of a session. Anthropic's example is `/careful`, which blocks `rm -rf`,
`DROP TABLE`, force-push and `kubectl delete` through a `PreToolUse` matcher
on Bash.
[source: blog-anthropic-claude-code-skills-lessons, Claim 13] [emerging]

**Hooks and mods** (2026-10-01). "A settings hook runs a shell command for
each event and passes JSON over stdin and stdout. A mod is loaded once and
stays in the session."
[source: blog-anthropic-getting-started-claude-code-mods, Claim 4] [emerging]

**What a hook reaches: two measured cases** (Claude Code 2.1.201, July
2026). JetBrains tested two third-party add-ons that install through hooks.
Whether they saved money is in
[Evals](evals.md#vendor-efficiency-claims-run-a-paired-ab-and-compare-the-bill);
the two facts about hooks are these.

- *A `PreToolUse` hook on Bash sees only Bash* (2026-07-20, rtk v0.43.0).
  rtk compresses command output through such a hook: "A Claude Code
  PreToolUse hook rewrites eligible shell commands transparently, so the
  model doesn't even have to know rtk exists." File reads do not pass
  through it: "Claude Code reads files with its built-in Read/Grep tools,
  which bypass the Bash hook entirely".
  [source: blog-jetbrains-rtk-token-savings-test, Claims 2, 3] [settled]
  The same limit applies to a Bash-only hook written as a guardrail: it
  does not see what the Read, Grep or Edit tools do. [editorial]
- *A skill left for the model to pick up may never load; a `SessionStart`
  hook forces it* (2026-07-28, Ponytail v4.8.4, `claude-sonnet-5`). With
  the bare `SKILL.md` copied into a skills folder, "Across all ten sessions
  it self-activated zero times." It ran reliably only when installed as a
  plugin whose `SessionStart` hook injects the ruleset.
  [source: blog-jetbrains-ponytail-token-savings-test, Claims 1, 2] [settled]

---

## Sandbox and Managed Sandbox Keys

Why the sandbox is the control that matters is in
[Guardrails](guardrails.md#sandboxes).

- **What it is** (2026-05-25). OS-level sandboxing: Seatbelt on macOS,
  bubblewrap on Linux. Anthropic reported an "84% reduction in permission
  prompts" after adding it.
  [source: blog-anthropic-how-contain-claude, Claim 7] [settled]
- **Where it runs** (2026-11-23). macOS, Linux and WSL2, not native Windows.
  [source: blog-anthropic-enterprise-guide-securing-coding-agents, Claim 11] [settled]
- **It does not fail closed by default** (2026-11-23). Of
  `failIfUnavailable`: "Without it, a sandbox that can't start leaves
  commands running uncontained instead of refusing to run them." With it
  set, Claude Code will not start on native Windows.
  [source: blog-anthropic-enterprise-guide-securing-coding-agents, Claim 11] [settled]
- **An external sandbox may cover Bash only** (2026-11-16). In Prime
  Radiant's integration, "Claude Code's read and edit tools do not run via
  the sandbox."
  [source: blog-primeradiant-external-sandboxes-coding-agents, Claim 7] [emerging]

Managed keys the enterprise guide names for the sandbox (2026-11-23; the
guide shows the names, not the values):

| Key | Purpose, as the guide gives it |
|-----|--------------------------------|
| `sandbox.enabled` | Sandbox on for local sessions |
| `failIfUnavailable` | Refuse to run if the sandbox cannot start |
| `allowUnsandboxedCommands: false` | No unsandboxed retries |
| `sandbox.network.allowedDomains` | The approved egress list |
| `allowManagedDomainsOnly` | Only the managed list counts |
| `sandbox.filesystem.denyRead`, `permissions.blockReadsOutsideWorkingDirectories` | Keep reads away from sensitive paths |
| `sandbox.credentials` | Credential masking |

[source: blog-anthropic-enterprise-guide-securing-coding-agents, Claim 11] [settled]

The playbook's sample (2026-08-21) places `failIfUnavailable` and
`allowUnsandboxedCommands` inside the `sandbox` block and denies `~/.ssh`,
`~/.aws/credentials` and the `GITHUB_TOKEN` variable under
`sandbox.credentials`.
[source: blog-anthropic-ai-native-sdlc-playbook, Claim 9] [settled]

---

## Shell Command Checks

Why a command allowlist is not a boundary is in
[Security](security.md#shell-execution-attack-surface). This section records
what is known about Claude Code's own checks on shell commands.

**Parsing before matching** (2026-11-23). Bash commands are parsed, and deny
and ask rules are applied to each part of a compound command; see
[Rule types](#rule-types) above.
[source: blog-anthropic-enterprise-guide-securing-coding-agents, Claim 9] [settled]

**The check inventory seen in the leaked source** (2026-03-31; version not
stated; not re-verified against any later release). An analysis of the
source exposed by the March 2026 source-map leak reported that
`bashSecurity.ts` held 23 numbered security checks. The ones the analysis
names:

| Check | What it defends against |
|-------|-------------------------|
| 18 blocked Zsh builtins | Zsh-specific builtins; the analysis does not list them |
| Zsh equals expansion | `=curl` runs `curl` and bypasses a permission check on `curl` |
| Unicode zero-width space | A zero-width space inside a command token slips past allowlist matching |
| IFS null-byte injection | Named in the analysis without further detail |
| Malformed-token bypasses | Added after a security review, per the analysis |

[source: failure-alex000kim-claudecode-source-leak, Lesson 4] [stale]

The inventory is partial: the analysis gives the count of 23 and names only
these. It is a reading of leaked code by a third party, eight months old at
the time of writing. Use it as a list of bypass classes to test in your own
harness. It is not a description of what the current release checks.
[editorial]

---

## Plugins and Mods

How to decide between checking skills into a repo and shipping a plugin is
in [Harness](harness.md).

- **Mods** are plugins that are loaded once and stay in the session, unlike
  a settings hook, which runs a shell command per event. They are documented
  for version 2.1.287 and later (2026-10-01), and "The API can change
  between releases."
  [source: blog-anthropic-getting-started-claude-code-mods, Claims 4, 8] [emerging]
- **Trust.** Mods run with Claude Code's full access: "So install mods the
  way you'd install a package: read the repo first and only install from
  people you trust."
  [source: blog-anthropic-getting-started-claude-code-mods, Claim 11] [settled]
- **Built-in mods** (README fetched 2026-09-25). Four ship with Claude Code:
  `sec-default`, `diff`, `telemetry` and `agents-md`. `sec-default` "Keeps an
  organization's classic hooks, prompt content, managed settings and tool
  policy out of reach of the plugins a person installs; adds no policy of
  its own." It is seated outermost "on a machine with managed settings or
  for a Team or Enterprise organization".
  [source: blog-simonwillison-claude-code-mods-agents-md, Claim 4] [settled]

No source note here says what a mod can do to a tool call on a machine
without managed settings, including whether it can override a hook's
decision. Until one does, treat an installed mod as able to change
enforcement. [editorial]

---

## What Persists Across Compaction

The principle is in
[Context Engineering, Principle 4](context.md#principle-4-what-must-survive-goes-on-disk-and-is-re-read).
This section records what Claude Code is documented to keep.

The June 18 comparison describes the mechanisms. For rules, the vendor’s context-window documentation checked December 6 distinguishes always-loaded instructions from rules triggered by file access.

| What | After compaction (June comparison, rules checked December 6) |
|------|--------------------------------------|
| `CLAUDE.md` at the project root | Re-read: "cache cleared and re-read after compaction" |
| `CLAUDE.md` in a subdirectory | "Lost until that subdirectory is touched again" |
| Unscoped rules | Re-injected from disk |
| Rules with `paths:` | Reload when a matching file is touched |
| Skills invoked in the session | "Invoked skills re-injected up to a shared budget; oldest dropped first" |
| Subagent work | Nothing to lose: only the final message ever reached the main session |
| Hooks | Unaffected: "Bypass compaction entirely" |
| Output styles, appended system prompt | "Never compacted" |

[source: blog-anthropic-steering-claude-code-mechanisms, Claims 2, 3, 4, 5, 6, 7, 9, 10] [settled]

Two cases need care:

- **Nested instruction files are lost, by the source's own account.** A
  subdirectory `CLAUDE.md` is gone until the agent reads a file under that
  directory again (row 2 above), and a nested `AGENTS.md` is not restored
  after compaction either (plugin README fetched 2026-09-25).
  [source: blog-anthropic-steering-claude-code-mechanisms, Claim 3; blog-simonwillison-claude-code-mods-agents-md, Claim 7] [settled]
- **Instructions needed immediately after compaction.** Put them in the project-root `CLAUDE.md` or remove the rule’s `paths:` scope.
  [source: docs-claude-code-context-window, Claims 2, 3, 4] [settled]

The conversation itself is replaced by a summary (2026-04-15).
[source: blog-anthropic-session-management-1m-context, Claim 6] [stale]

Two items rest only on older sources:

- **The active plan file and recently read files.** A code-reading study
  dated 2026-03-04 lists what was re-injected at that time: "recently-read
  files (sorted by timestamp, within a token budget), any skills invoked
  during the session, the active plan file."
  [source: research-wasnotwas-context-compaction, Claim 5] [stale]
- **Plans and todo lists.** A practitioner on Claude Code 2.0 (2025-12-27):
  "Plan and todo lists are stored as markdown file and they are persisted
  during compaction."
  [source: blog-sankalp-claude-code-20, Claim 6] [stale]

Neither has been re-verified against a current release. An earlier version
of this section said that exactly three things survive (recent files,
invoked skills, the plan file); the June 2026 table shows that list was
incomplete, and it is withdrawn.

What no list includes is the reasoning in the dialogue. In the one detailed
failure report we have (2026-02-21), the loss after an automatic compaction
was the "why" behind design decisions.
[source: failure-decker-4hr-session-loss, Lesson 2] [stale]

---

## Where Customization Lives

Where an instruction lives decides when it enters the context window and
what it costs there. Anthropic's comparison (2026-06-18, no version given,
not re-verified since):

| Location | When it loads | Context cost, in Anthropic's words |
|----------|---------------|------------------------------------|
| `CLAUDE.md` at the project root | Session start; stays all session | "High. Every line costs tokens whether relevant or not" |
| `CLAUDE.md` in a subdirectory | "On-demand, when Claude reads a file under that subdirectory" | "Low" |
| `.claude/rules/` | Session start, or only when matching files are touched if the rule has a `paths` field | "Medium. Always-on unless path-scoped" |
| `.claude/skills/` | "Name and description at session start; full body loads when the skill is invoked" | "Low" |
| Subagent definitions | "Name, description, and tool list at session start; body loads only when called via the Agent tool" | "Low" |
| `.claude/output-styles/` | Session start, into the system prompt | "High" |
| Hooks (registered in `settings.json`) | Fire on lifecycle events | "Low. Configuration lives outside main context" |

[source: blog-anthropic-steering-claude-code-mechanisms, Claims 2, 3, 4, 5, 6, 7, 9] [settled]

Every file-based mechanism also has a user-level counterpart "loaded for
every Claude Code session regardless of which repo you're in."
[source: blog-anthropic-steering-claude-code-mechanisms, Claim 11] [settled]

**Skills: limits and traps** (skills documentation read 2026-12-07; it names
versions up to 2.1.335):

- *The listing has a budget.* Each skill's `description` and `when_to_use`
  together are cut at 1,536 characters. All the listings together get 1% of
  the context window: "When the listing overflows, Claude Code drops
  descriptions starting with the skills you invoke least". Names are never
  dropped. `skillListingBudgetFraction` raises the budget, and `/doctor`
  estimates the cost.
  [source: docs-claude-code-skills, Claims 2, 3] [settled]
- *After compaction only the start of each skill comes back.* "Claude Code
  re-attaches the most recent invocation of each skill after the summary,
  keeping the first 5,000 tokens of each. Re-attached skills share a
  combined budget of 25,000 tokens." Put the instructions that matter most
  at the top of `SKILL.md`.
  [source: docs-claude-code-skills, Claim 5] [settled]
- *An invoked skill is not re-read.* "Claude Code does not re-read the skill
  file on later turns, so write guidance that should apply throughout a task
  as standing instructions rather than one-time steps." The page's example
  is "Run the tests after every edit" rather than "Run the tests".
  [source: docs-claude-code-skills, Claim 6] [settled]
- *A personal skill shadows the team's.* On a name clash, enterprise beats
  personal and personal beats project: "With `deploy` in both
  `~/.claude/skills/` and the project's `.claude/skills/`, `/deploy` runs
  the personal one".
  [source: docs-claude-code-skills, Claim 8] [settled]
- *A repository's skill can grant itself tools.* `allowed-tools`
  pre-approval applies to a project skill even in a `-p` run in a folder
  never trusted: "A skill can grant itself broad tool access, so review the
  `allowed-tools` of skills checked into a repository before you run Claude
  Code there."
  [source: docs-claude-code-skills, Claim 12] [settled]
- *A failing shell injection aborts the skill.* For `` !`cmd` `` lines, "A
  failed command aborts the entire skill invocation, not just its own
  placeholder." `PreToolUse` hooks do not fire for these commands.
  [source: docs-claude-code-skills, Claim 13] [settled]
- *Cloud sessions do not see personal skills.* A cloud scheduled task that
  calls a skill kept only in `~/.claude/skills/` reports it as not found.
  Commit the skill to the repository or enable it on claude.ai.
  [source: docs-claude-code-skills, Claim 16] [settled]

File paths recorded by a practitioner on Claude Code 2.0 (2025-12-27, not
re-verified):

| Path                              | Purpose                       |
|-----------------------------------|-------------------------------|
| `.claude/commands/`               | Project-level slash commands  |
| `~/.claude/commands`              | Global slash commands         |
| `.claude/agents/<name>.md`        | Custom sub-agents             |

[source: blog-sankalp-claude-code-20, Claim 4] [stale]

An earlier version of this section contrasted these files with MCP servers,
on the grounds that a server carries a fixed per-session overhead. That
contrast was dropped; see [Tool Loading](#tool-loading) below. The directory
Claude Code writes its own memory to is covered under [Memory](#memory).

---

## Session Commands

When to continue, rewind, compact or start again is in
[Interactive Sessions](interactive-sessions.md#each-turn-is-a-branch). This
section lists the commands the sources name. None of the sources gives a
Claude Code version, and the list is what the corpus happens to mention, not
the full command set.

| Command | What it does, per the source | Source date |
|---------|------------------------------|-------------|
| `/rewind` (Esc twice) | "jump back to a previous message and try again from there" | 2026-04-15 |
| "summarize from here" (with `/rewind`) | Has Claude "summarize its learnings and create a handoff message" for the earlier point | 2026-04-15 |
| `/compact <instructions>` | "asks the model to summarize the conversation so far, then replaces the history with that summary"; instructions steer what is kept, for example `/compact focus on the auth refactor, drop the test debugging` | 2026-04-15 |
| `/clear` | Starts a new session; you carry over only what you write down | 2026-04-15 |
| `/rename` | Names the session so you can find it after a `/clear` | 2026-08-14 |
| `/usage` | Reports token consumption; by 2026-06-30 it "breaks down recent usage by skills, subagents, and MCPs" | 2026-04-15, 2026-06-30 |
| `/context` | Shows what is loaded in the window (`CLAUDE.md`, MCP tool definitions) | 2026-08-14 |
| `/autocompact <threshold>` | Sets where automatic compaction fires | 2026-08-14 |
| `/mcp` | Turns an MCP server off for the session | 2026-08-14 |
| `/model`, `/effort` | Set the model and the effort level; changing either mid-session can cost the prompt cache (see [Prompt Cache](#prompt-cache-layers-lifetime-and-what-breaks-it)) | 2026-08-14 |

[source: blog-anthropic-session-management-1m-context, Claims 2, 5, 6, 7, 11] [stale]
[source: blog-anthropic-maximizing-session-value, Claims 5, 12 and Concrete Artifacts] [settled]
[source: blog-anthropic-getting-started-with-loops, Claim 7] [settled]

Rewinding lets you pick the point to return to. Anthropic's example is to
"rewind to just after the file reads, and re-prompt with what you learned",
so the reads stay in context and the failed attempt does not (2026-04-15).
[source: blog-anthropic-session-management-1m-context, Claim 4] [stale]

Commands covered in other sections: `/doctor` under
[Instruction Files](#instruction-files-claudemd-agentsmd-and-rules),
`/status` under [Where rules are set](#where-rules-are-set), `/goal`,
`/loop`, `/schedule` and `/workflows` under
[Goal and Loop Commands](#goal-and-loop-commands), and `/ship` and
`/code-review` under [Code Review and Claude Ship](#code-review-and-claude-ship).
The window size and the automatic compaction trigger are under
[Compaction](#compaction-triggers-steering-and-cost).

---

## The Hidden Persistence Layer: Session JSONL Files

Claude Code keeps each session's transcript on disk. The location, as
reported by a practitioner on 2026-02-21 (version not stated, not
re-verified since):

```
~/.claude/projects/[project-hash]/[session-id].jsonl
```

Each file is "a complete record of a coding session": messages, tool calls
and results.
[source: failure-decker-4hr-session-loss, Lesson 3] [stale]

**A transcript holds whatever passed through the session, secrets
included.** A complete record of tool calls and results includes any key,
token or `.env` content a command printed or a file read returned.
[editorial] No source note measures this for Claude Code's own files. The
evidence that it happens in practice is from another vendor: in Cursor's
2026 incident (reported 2026-11-13), coding-agent traces shared for model
training were exposed, and "A small number of those traces contained
credentials that had not been redacted; less than 0.01% of customers had API
credentials exposed."
[source: blog-cursor-security-incident-update, Claim 2] [emerging]
Treat `~/.claude/projects/` and any backup of it as a credential store:
include it in secret scanning, and do not copy it to shared storage or
attach a transcript to a ticket without checking it. The wider practice is
in
[Security](security.md#secrets-in-agent-configuration-memory-stores-and-session-logs).
[editorial]

Ways to get back to an earlier state, with the date of each source:

- **Rewind (2026-04-15).** `/rewind`, or Esc pressed twice, returns to an
  earlier message; see [Session Commands](#session-commands).
  [source: blog-anthropic-session-management-1m-context, Claims 2, 5] [stale]
- **Name a session before clearing it (2026-08-14).** "'/rename' before you
  '/clear' if you'll want the session back later."
  [source: blog-anthropic-maximizing-session-value, Claim 12] [settled]
- **Back up from a hook (2026-06-18).** Anthropic lists "back up chat history
  on PreCompact" among the uses of hooks.
  [source: blog-anthropic-steering-claude-code-mechanisms, Claim 7] [settled]
- **Copy the directory (2026-02-21).** The practitioner's own workaround,
  written after losing a session to automatic compaction:

  ```bash
  PROJECT_DIR="$HOME/.claude/projects"
  BACKUP_DIR="$HOME/.claude/session-backups/$(date +%Y%m%d_%H%M%S)"
  mkdir -p "$BACKUP_DIR" && cp -r "$PROJECT_DIR" "$BACKUP_DIR"
  ```

  To restore, copy the earlier `.jsonl` back and run
  `claude --resume <session-id>`.
  [source: failure-decker-4hr-session-loss, Recovery Path] [stale]

The guide used to recommend running that script on a schedule. It predates
the three options above it, and nobody has re-verified that restoring a file
and resuming works on current releases, so it is now listed as a fallback
and no longer as a rule. [editorial]

---

## Compaction: Triggers, Steering and Cost

When and why to compact is in
[Context Engineering, Principle 3](context.md#principle-3-choose-when-to-compact).

**Window size (2026-04-15).** "Claude Code has a context window of one
million tokens."
[source: blog-anthropic-session-management-1m-context, Claim 12] [stale]

**Current trigger (docs checked 2026-12-06).** On the native-1M models covered by the model-config page, `auto` sets a 400K window and typically triggers compaction near 367K. Some sessions run past that point. An idle session can compact below its configured size.
[source: docs-claude-code-model-config-context-window, Claims 1, 2, 9, 11] [settled]

**Idle compaction (since 2.1.299, 2026-10-14).** "a 200K+ token
conversation left idle for about 54 minutes is compacted before its
one-hour prompt cache expires, so your next message doesn’t reprocess it
all". Turn it off with `"idleCompaction": false`. Since 2.1.314 it also
runs in VS Code and the desktop app, and on Bedrock, Vertex, Foundry and
gateways once the one-hour cache is on.
[source: docs-claude-code-changelog, Claim 6] [settled]

Earlier observations used different windows and releases:

- 2026-03-04, from a reading of the source code: compaction fired after a
  turn when "tokens exceed `contextWindow - min(maxOutput, 20k) - 13k`,
  roughly 89% for Sonnet." The percentage was worked out for the smaller
  window in use then. It is superseded; do not plan around it.
  [source: research-wasnotwas-context-compaction, Claim 1] [stale]
- 2026-08-14: the threshold is adjustable, and on 1M models the default is
  no longer where it was. Anthropic's wording: "if you're on a 1M model and
  would rather have the auto-compact safety net where it used to be,
  `/autocompact 200k` puts it back."
  [source: blog-anthropic-maximizing-session-value, Claim 12] [settled]
- 2026-02-21: automatic compaction gave no warning. "It happens silently.
  No warning." Not re-verified since.
  [source: failure-decker-4hr-session-loss, Lesson 1] [stale]

**Commands.** `/compact <instructions>`, `/autocompact <threshold>`,
`/context` and `/usage` are described under
[Session Commands](#session-commands).

**Cost (2026-04-30).** Compaction runs as a fork of the conversation that
uses "the _exact same_ system prompt, user context, system context, and tool
definitions as the parent conversation," so the summarizing request reads
the parent's prompt cache instead of paying full price for the history.
[source: blog-anthropic-prompt-caching-everything, Claim 11] [emerging]
That saving exists only while the cache is warm (2026-08-14): "`/compact`
before you take a break from your keyboard. The prompt cache expires after
an hour, and summarizing a conversation is much cheaper while it's still
cached."
[source: blog-anthropic-maximizing-session-value, Concrete Artifacts] [settled]

---

## Tool Loading

The principle is in
[Context Engineering, Principle 1](context.md#principle-1-load-on-demand-not-up-front).

**MCP tool definitions are deferred (2026-04-30).** Claude Code sends
"lightweight stubs (just the tool name, with `defer_loading: true`) that the
model can 'discover' via tool search when needed." The source names no
version, and does not say whether deferral can be switched off or how it
behaves behind a gateway or a third-party model provider.
[source: blog-anthropic-prompt-caching-everything, Claim 9] [emerging]

**When deferral applies (changelog read 2026-12-07).** Tool search became
the default in 2.1.7 (2026-01-14): "When MCP tool descriptions exceed 10%
of the context window, they are automatically deferred and discovered via
the MCPSearch tool instead of being loaded upfront." Behind gateways and
third-party providers it was switched off and on several times (2.1.70,
2.1.72, 2.1.119, 2.1.221). Since 2.1.304 (2026-10-19) it is "on by default
behind a custom ANTHROPIC_BASE_URL; a 400 or 422 from the gateway is
retried without it". `ENABLE_TOOL_SEARCH` controls it. Whether a session
defers tools therefore depends on release, provider and gateway.
[source: docs-claude-code-changelog, Claims 1, 2] [settled]
Since 2.1.295 (2026-10-08), a tool description loaded through tool search
is cut at 16,384 characters, up from 2,048.
[source: docs-claude-code-changelog, Claim 3] [settled]

**An earlier measurement shows eager loading (2026-03-23).** One user
reported that each connected server loaded "all its tool definitions into
Claude's system prompt" before the first message: about 100K tokens for 15
servers and 15K for 3. He recommended keeping three to six servers.
[source: blog-bswen-mcp-token-cost, Claims 1, 2, 4] [stale]
The two sources are five weeks apart and disagree. The corpus does not
record which release changed the behaviour, or whether that user's setup had
deferral off. The guide's former budget of three to six servers rested on
this one measurement and is withdrawn for Claude Code. Check your own
session with `/context`. [editorial]

**Switching a server off for one session (2026-08-14).** "If there's an MCP
server you don't need in this session, turn it off with `/mcp`."
[source: blog-anthropic-maximizing-session-value, Claim 12] [settled]

**Skills shipped by MCP servers (2026-11-24).** "Skills over MCP is in
public beta in Claude and Claude Code, on by default for Pro, Max, and Ultra
plans and available to Team plans once an admin enables it."
[source: blog-anthropic-skills-over-mcp-tasks-elicitation, Claim 5] [settled]

**Plan mode keeps the tool list unchanged (2026-04-30).** The team's
description: "we keep _all_ tools in the request at all times and use
EnterPlanMode and ExitPlanMode as tools themselves." The reason is the
prompt cache (next section).
[source: blog-anthropic-prompt-caching-everything, Claim 8] [emerging]

**System prompt size (2026-07-24).** Anthropic says it "removed over 80% of
Claude Code's system prompt for models like Claude Opus 5 and Claude Fable 5
with no measurable loss on our coding evaluations." No evaluation is named.
The same post introduces `/doctor` "to rightsize your skills, and CLAUDE.md
files," without saying what it checks.
[source: blog-anthropic-context-engineering-claude-5, Claims 1, 14] [emerging]

**A fresh-session breakdown from 2026-03-23 (historical).** One user's
`/context` output: system prompts 35%, system tools 28%, MCP tools 12%,
memory files 5%, conversation 4%. The four fixed categories sum to 80%. The
guide used to present this as "96% overhead," which was an arithmetic error.
The snapshot predates the system-prompt reduction above and describes one
configuration.
[source: blog-bswen-mcp-token-cost, Claim 6] [stale]

**Command output (2026-08-14).** "After 30,000 characters Claude Code writes
the output to a file and only puts a short preview and the path in the
conversation." `BASH_MAX_OUTPUT_LENGTH` changes the threshold.
[source: blog-anthropic-maximizing-session-value, Claim 7] [settled]

**Subagents.** What a subagent starts with is under
[Subagents and Dynamic Workflows](#subagents-and-dynamic-workflows).

---

## Prompt Cache: Layers, Lifetime and What Breaks It

The principle is in
[Context Engineering, Principle 2](context.md#principle-2-keep-the-stable-prefix-stable).

**Layers (2026-04-30).** The Claude Code team's description of how its
prompt is ordered for caching:

| Layer | Cached | Changes |
|-------|--------|---------|
| 1. Static system prompt and tools | Globally, across sessions | Never within a release |
| 2. `CLAUDE.md` | Within a project | Per project |
| 3. Session context | Within a session | Per session |
| 4. Conversation messages | Grows each turn | Every turn |

[source: blog-anthropic-prompt-caching-everything, Claim 2] [emerging]

**Prices (2026-08-14).** "Reading from the cache costs 0.1x the input
price." Writing to it costs "a bit more than normal input, up to 2x," and
"output is priced at roughly 5x input."
[source: blog-anthropic-maximizing-session-value, Claims 2, 3] [settled]

**Lifetime (docs checked 2026-12-06).** By default the main conversation gets one hour on a subscription within included usage. Usage credits, API keys and cloud providers get five minutes. Other request types can have different lifetimes, so check the bucket and billing mode before estimating the cost of resuming a session.
[source: docs-claude-code-prompt-caching, Claims 9, 10, 11] [settled]

**What invalidates the cache.**

- *Switching model* (2026-04-30). At 100k tokens into a conversation it is
  "more expensive to switch to Haiku than to have Opus answer, because we
  would need to rebuild the prompt cache for Haiku."
  [source: blog-anthropic-prompt-caching-everything, Claim 6] [emerging]
- *Adding or removing tools mid-session* (2026-04-30). Because "tools are
  part of the cached prefix, adding or removing a tool invalidates the cache
  for the entire conversation."
  [source: blog-anthropic-prompt-caching-everything, Claim 7] [emerging]
- *Effort level: the sources conflict.* On 2026-08-14 Anthropic wrote: "Set
  your model and effort level before you start. Changing either one
  mid-conversation can bust your prompt cache." The same source lists fast
  mode and an hour without activity as further causes.
  [source: blog-anthropic-maximizing-session-value, Claim 5] [settled]
  On 2026-09-25 an Anthropic post described the newest models as responding
  to effort changes "without breaking the prompt cache in Claude Code." It
  names no model or version and shows no data.
  [source: blog-claude-dev-thariq-spending-your-effort, Claim 14] [anecdotal]
  Until this is confirmed for the model you use, assume a change of effort
  can cost you the cache. [editorial]

**Mid-session updates do not touch the system prompt (2026-04-30).** Changed
information is sent as "a <system-reminder> tag in the next user message or
tool result."
[source: blog-anthropic-prompt-caching-everything, Claim 5] [emerging]

**The harness controls caching (2026-03-31).** In Claude Code, where the
cache breaks and which operations bypass it are handled by the harness's own
code. An analysis of the Claude Code source exposed in the March 2026
source-map leak found that the harness tracks 14 distinct ways the prompt
cache can be invalidated, with guards so that switching a mode on or off
does not invalidate it. One internal function that skips the cache is named
`DANGEROUS_uncachedSystemPromptSection()`, so that anyone calling it is
warned by the name. Version not stated; not re-verified against any later
release.
[source: failure-alex000kim-claudecode-source-leak, Lesson 2] [stale]

**Monitoring (2026-04-30).** The team treats the cache as a production
metric: "we run alerts on our prompt cache hit rate and declare SEVs if
they're too low."
[source: blog-anthropic-prompt-caching-everything, Claim 12] [emerging]

---

## Memory

What to keep in memory and how to maintain it is in
[Context Engineering, Principle 4](context.md#memory-write-less-and-check-what-was-written).

**Automatic memory (2026-07-24).** "We used to encourage users to save
things to Claude's memory, by using the # hotkey to write to their CLAUDE.md
automatically. Instead, Claude now automatically saves memories that are
relevant to the work and to you." The source does not say what triggers a
save or how conflicts between memories are resolved.
[source: blog-anthropic-context-engineering-claude-5, Claim 10] [emerging]

**Where it is written (2026-07-03).** `~/.claude/projects/<project>/memory/`.
Simon Willison gave Claude Code only a plain-language instruction to delegate
coding to cheaper subagents, and it wrote a persistent
`memory/delegate-coding-to-subagents.md` stating the policy, without being
told to persist anything. Read this directory from time to time: what lands
there as standing policy can include a one-off remark the model chose to
keep.
[source: blog-simonwillison-fable-judgement, Claim 5] [anecdotal]

**How much is loaded (2026-11-06).** Of the auto-memory index file: "It
loads only the first 200 lines or 25 KB of MEMORY.md." Content past that
point is not in context at session start, so keep the top of the file as an
index that links to detail.
[source: blog-anthropic-components-of-agent-memory, Claim 9] [emerging]

---

## Opus 5.6: Checking, Effort and Redirects

From Anthropic's launch post and Addy Osmani's playbook on the Claude blog,
both 2026-12-21, except the last two items, which quote individual Anthropic
staff. The playbook's observations are the vendor's own and come without
measurements. How to choose a model and effort
level is in
[Economics](economics.md#choosing-models-per-task-tier).

- *It checks more by default.* "Opus 5.6 does more checks than Opus 5.5 and
  waits for them to finish, so some tasks take longer." If that is too much
  for routine edits, the playbook's `CLAUDE.md` text caps it and keeps full
  checking for risky work:

  ```
  Run the tests for what you changed, once. Run the full suite once at the end.
  Don't benchmark, compare old and new, or re-run passing tests unless I ask.
  Do what I asked. If you notice other work worth doing, list it at the end and leave it alone.
  For a bug that's hard to reproduce, or a risky change like a migration, check as much as you need to.
  ```
  [source: blog-claude-dev-osmani-getting-the-most-out-of-opus-56, Claim 9, Concrete Artifacts] [emerging]
- *Effort settings do not carry over.* "The levels don't map across models,
  so whatever you ended up using with Opus 5.5 should be retested." The same
  section says to remove old terse-writing rules from `CLAUDE.md`;
  `/doctor prompt-audit` can find them.
  [source: blog-claude-dev-osmani-getting-the-most-out-of-opus-56, Claim 12] [emerging]
- *It can give way to other agents.* In multi-agent setups it may stop when
  another agent objects, even if the objection is not valid. The suggested
  `CLAUDE.md` line is "Do independent thinking. Don't just blindly trust/obey
  other bots." No before-and-after result is given.
  [source: blog-claude-dev-osmani-getting-the-most-out-of-opus-56, Claim 11] [emerging]
- *Some requests are answered by an older model.* Requests that safety
  classifiers flag (biology, cybersecurity, cryptography and a narrow slice of
  LLM pretraining research) go from Opus 5.6 to Opus 5.5 and from Sonnet 5.6
  to Sonnet 5.5, with a notice to the user.
  [source: blog-anthropic-claude-opus-5-6-and-sonnet-5-6, Claim 2] [settled]
  What this means for measurement is in
  [Evals](evals.md#re-run-evals-when-the-model-changes).
- *A wider limit on pretraining research is announced.* Anthropic co-founder
  Sam McCandlish, in a tweet quoted by Simon Willison on 2026-12-21: "Starting
  with our next Opus model, we’ll block research on LLM pretraining."
  Anthropic's own research models are exempt. The post does not say what
  counts as pretraining research, or how the block relates to the redirect
  above.
  [source: blog-simonwillison-claude-56-sonnet-opus, Claims 1, 2] [emerging]
  If your team does this work with Claude, try it on a second provider before
  you move to the next Opus. [editorial]
- *It can over-apply rules, including ones it wrote.* Sholto Douglas of
  Anthropic, quoted by Simon Willison on 2026-12-26, calls 5.6 "too paranoid
  about rules, laws and guardrails" and says "we are making progress, but
  haven't fixed the issue yet." This is one person's comment, given without
  data.
  [source: blog-simonwillison-sholto-douglas-paranoid-rules, Claims 1, 2] [anecdotal]
  It answered a user's unverified complaint that Opus 5.6 "silently removed
  full protein sequences" from a training dataset.
  [source: blog-simonwillison-sholto-douglas-paranoid-rules, Concrete Artifacts] [anecdotal]
  Douglas suggests two workarounds, neither tested in the post: "regularly
  clean out the rules it makes for itself", and "get it to check that it isn't
  over-complying with some random constraint you mentioned in passing."
  [source: blog-simonwillison-sholto-douglas-paranoid-rules, Claims 3, 4] [anecdotal]
  If you see this, look first in the automatic [memory](#memory) directory for
  one-off remarks saved as rules. When 5.6 transforms data, ask it to list what
  it removed and why. [editorial]

---

## Goal and Loop Commands

How to write a goal a machine can check, and when a loop is the wrong tool,
is in [Delegation](delegation.md#goal-driven-loops). Versions are from the
Claude Code changelog (read 2026-12-07, through 2.1.337).

**Releases.**

- *`/goal` shipped in 2.1.139 (2026-05-11).* Later releases added
  check-ins on background work (2.1.234, opt out with
  `CLAUDE_CODE_GOAL_CHECKIN_MINUTES=0`), back-off between check-ins
  (2.1.239), retry or pause after API errors and token limits (2.1.269),
  and a fix for goals lost when resuming a compacted session (2.1.274).
  [source: docs-claude-code-changelog, Claim 4] [settled]
- *`/loop` shipped in 2.1.71 (2026-03-07).* Since 2.1.330 (2026-11-20)
  recurring loops and scheduled tasks "run up to 30 days instead of 7 while
  their session keeps running, and say when they end; tasks made before
  this release still end at 7 days". The seven-day figure below is
  therefore correct only for older releases and older tasks. Since 2.1.319
  a self-paced `/loop` ends when a turn finishes without rescheduling
  (`CLAUDE_CODE_LOOP_KEEPALIVE=1` restores the old behaviour).
  [source: docs-claude-code-changelog, Claim 5] [settled]

**`/goal`.**

- *Shipped 2026-05-12*, according to Gergely Orosz's timeline (2026-07-14),
  which also quotes the Claude Code documentation: "The /goal command sets a
  completion condition and Claude keeps working toward it without you
  prompting each step. After each turn, a small fast model checks whether
  the condition holds."
  [source: blog-pragmaticengineer-orosz-loop-engineering, Claim 5] [emerging]
- *A separate model decides when to stop* (2026-06-30). "Each time Claude
  tries to stop, an evaluator model checks your condition and sends it back
  to work until the goal is met or a number of turns you define is reached."
  [source: blog-anthropic-getting-started-with-loops, Claim 3] [settled]
- *The turn cap goes in the prompt* (2026-06-30). Anthropic's example:
  `/goal get the homepage Lighthouse score to 90 or above, stop after 5
  tries.` The source shows no separate flag or setting for the cap.
  [source: blog-anthropic-getting-started-with-loops, Claim 3] [settled]
- *Progress* (2026-06-30). "`/goal` with no arguments shows number of turns
  and token usage so far".
  [source: blog-anthropic-getting-started-with-loops, Claim 7] [settled]
- *What the evaluator does not do* (2026-08-14, a practitioner's
  description, not Anthropic's). "It doesn't look at the content to see if
  it's good or bad in any way, shape, or form. All it does is examine the
  conversation transcript to see if the hard rules you specified have been
  met."
  [source: blog-addyosmani-practical-loop-engineering, Claim 6] [emerging]

**`/loop` and `/schedule`.**

- *`/loop` re-runs a prompt on an interval, on your machine* (2026-06-30).
  Example: `/loop 5m check my PR, address review comments, and fix failing
  CI`. "`/loop` runs on your computer, so if you turn it off, it stops. You
  can move the loop to the cloud by creating a routine with `/schedule`."
  [source: blog-anthropic-getting-started-with-loops, Claim 4] [settled]
- *Expiry and scope* (2026-08-14). "Recurring loops expire seven days after
  creation. I'd been telling people this was three days. It's seven. And
  loops are session-scoped, so they stop when you start a new conversation".
  Resuming the session with `--resume` or `--continue` "brings back any
  recurring task still inside its seven-day window." This is Addy Osmani's
  account, with his own correction of an earlier figure; the note records
  that it was not checked against Anthropic's documentation.
  [source: blog-addyosmani-practical-loop-engineering, Claim 13] [settled]

**Watching what a loop spends** (2026-06-30). "The `/usage` command breaks
down recent usage by skills, subagents, and MCPs", and "`/workflows` shows
each agent's token usage and you can stop an agent at any time."
[source: blog-anthropic-getting-started-with-loops, Claim 7] [settled]

**Composing them** (2026-06-30). Anthropic's example of an unattended
pipeline puts a `/goal` inside a `/schedule` and asks for a workflow inside
that: "/schedule every hour: check #project-feedback for bug reports. /goal:
don't stop until every report found this run is triaged, actioned, and
responded to." The post gives the composition as intended use and reports
no production results.
[source: blog-anthropic-getting-started-with-loops, Claim 5] [emerging]

---

## Subagents and Dynamic Workflows

When a subagent is worth its cost is in
[Multi-Agent](multi-agent.md#subagents-isolation-first-speed-second).

**Subagents.**

- *What one starts with* (2026-08-14). "its own system prompt, the tools,
  and your `CLAUDE.md`, but not your conversation".
  [source: blog-anthropic-maximizing-session-value, Claim 9] [settled]
- *What comes back* (2026-06-18). The subagent "runs in its own fresh
  context window, and the only thing that returns to your main session is
  the subagent's final message (often the aggregated result of many
  subtasks) plus metadata." When its definition loads is under
  [Where Customization Lives](#where-customization-lives).
  [source: blog-anthropic-steering-claude-code-mechanisms, Claim 6] [settled]
- *Nesting* (2026-06-18). Subagents "can nest up to five levels deep".
  [source: blog-anthropic-steering-claude-code-mechanisms, Claim 15] [settled]
- *Permissions* (2026-11-23). Subagents inherit the parent session's
  permission rules and mode.
  [source: blog-anthropic-enterprise-guide-securing-coding-agents, Claim 9] [settled]
- *Skills are not passed down* (2026-07-28, one user's finding). "A subagent
  doesn't inherit skills active in the parent session unless the
  orchestrator passes them along explicitly."
  [source: blog-fowler-garg-orchestrator-tax, Claim 10] [anecdotal]
- *Instruction files can be skipped* (README fetched 2026-09-25). The
  Explore and Plan agents, and a custom agent with `omitClaudeMd`, skip
  project instruction files.
  [source: blog-simonwillison-claude-code-mods-agents-md, Claim 6] [settled]

The corpus has nothing yet on subagents that start as a fork of the parent's
context and share its cache.

**Dynamic workflows** (announced 2026-05-28). Claude writes an orchestration
script that runs tens to hundreds of subagents in one session.
[source: blog-anthropic-dynamic-workflows-claude-code, Claims 1, 2] [emerging]

- *Status.* Research preview on Max, Team and Enterprise plans, in the CLI,
  the desktop app, the VS Code extension and the API, including Amazon
  Bedrock, Vertex AI and Microsoft Foundry. Anthropic still called it a
  research preview on 2026-06-30; the corpus has no later statement.
  [source: blog-anthropic-dynamic-workflows-claude-code, Claim 9] [settled]
  [source: blog-anthropic-getting-started-with-loops, Claim 5] [emerging]
- *How one starts.* Either you ask for a workflow, or you turn on the
  `ultracode` setting, which sets effort to "xhigh" and lets Claude decide
  when to use one.
  [source: blog-anthropic-dynamic-workflows-claude-code, Claim 5] [settled]
- *Cost.* "Dynamic workflows can consume substantially more tokens than a
  typical Claude Code session." No multiplier is given. A month later
  Anthropic added: "Dynamic workflows can spawn hundreds of agents. Gauge
  usage on a smaller slice of the work first." `/workflows` shows usage per
  agent.
  [source: blog-anthropic-dynamic-workflows-claude-code, Claim 8] [settled]
  [source: blog-anthropic-getting-started-with-loops, Claim 7] [settled]
- *Resuming.* The announcement says progress is saved so that an interrupted
  job can resume. It does not describe how.
  [source: blog-anthropic-dynamic-workflows-claude-code, Claim 7] [emerging]

With `ultracode` on, the decision to fan out is the model's, so the cost
warning applies to every session that has the setting on, including routine
ones. [editorial]

---

## Code Review and Claude Ship

How to run AI review, and what it misses, is in
[Verification](verification.md#code-review-when-ai-wrote-it) and
[Evals](evals.md#evaluating-an-ai-code-reviewer). Everything below is from
Anthropic's launch post of 2026-11-23 unless marked. The Code Review and
Approvals documentation, read 2026-12-07, is under
[What the documentation adds](#what-the-documentation-adds). Any limit on
PR Steward's fix loop is not in the corpus.

**Components.** Claude Ship is Code Review (generally available), PR
Steward (beta) and Claude Approvals (beta).
[source: blog-anthropic-introducing-claude-ship, Claim 2] [settled]

| Component | What it does | Controls |
|-----------|--------------|----------|
| Code Review | "It collects findings, adversarially verifies them, categorizes them, and posts them to a PR." | Quick, Standard or Deep, set per repository |
| PR Steward | Fixes CI failures, merge conflicts and review feedback; it "works to keep a PR green, but is designed not to approve or merge pull requests." "After every push, it comments with what it changed and how to undo it." | `@claude <instruction>` to steer it, `@claude stop` to halt it |
| Claude Approvals | Applies an approval policy kept as a file on the repository's default branch. "It works like a smarter CODEOWNERS file." Inputs can be Code Review findings and classifiers a team writes in natural language. | Observe-only mode; an admin can turn it off |

[source: blog-anthropic-introducing-claude-ship, Claims 3, 5, 6, 7, 8, 9] [emerging]

- **`/ship`.** In a Claude Code session, "Claude pushes it, opens the PR,
  reviews the change, and works on feedback and failing checks to help get
  it ready to merge." The command was rolling out in Claude Code and the
  desktop app at launch.
  [source: blog-anthropic-introducing-claude-ship, Claim 11] [settled]
- **Rollout advice.** "we recommend enabling this first in observe-only mode
  to build confidence before configuring branch protection to require Claude
  Approvals' green light." Admin settings named in the post: per-repository
  enablement, review level, review timing and a monthly spend limit.
  [source: blog-anthropic-introducing-claude-ship, Claim 9] [emerging]
- **It adds to branch protection.** "Claude Ship works with existing branch
  protection and required checks." Whether a person can merge still depends
  on that person's repository permissions.
  [source: blog-anthropic-introducing-claude-ship, Claim 10] [emerging]
- **Billing.** Usage is billed by token. Approvals has no base charge,
  classifiers are billed per token, and a policy that uses Claude's review
  triggers a billed Code Review even in observe mode.
  [source: blog-anthropic-introducing-claude-ship, Claims 8, 13] [emerging]
- **Availability.** Team and Enterprise plans, on GitHub only. "Claude Ship
  is not available to organizations with Zero Data Retention, the HIPAA
  configuration, or customer-managed encryption keys."
  [source: blog-anthropic-introducing-claude-ship, Claim 13] [settled]

The post says PR Steward is "designed not to" approve or merge. It does not
say whether that is enforced by the permissions the app holds or only by
its instructions, so keep your own branch protection in place. [editorial]

**Before Claude Ship** (2026-06-30). The loops post named two ways to get a
second-agent review: "the built-in `/code-review` skill or Code Review for
Github."
[source: blog-anthropic-getting-started-with-loops, Claim 6] [emerging]

### What the documentation adds

From the Code Review and Approvals pages (read 2026-12-07; no version
given):

- **A review does not gate a merge by itself.** "By itself, a review doesn't
  approve or block the pull request." It counts only where an Approvals
  policy uses it.
  [source: docs-claude-code-code-review, Claim 2] [settled]
- **The policy file is `.claude/approvals.yml`** (beta). It sets how many
  people must approve per path and whether Claude may approve. The docs'
  example: "you can require two people for billing code, and one person for
  test fixtures once Code Review passes." Policy conditions cannot read CI
  results, so CI stays a separate required check.
  [source: docs-claude-code-code-review, Claims 3, 4] [emerging]
- **Configurations that allow a merge with no human review** are listed in
  the docs: the Approvals check left optional, `seats: 1` (the author can
  satisfy it alone), `seats: 0`, branch rules that count Claude's approving
  review, and `claude: approves` on a rule. "With `seats: 0`, a pull request
  can merge without any human review, whether a person or a bot wrote it."
  [source: docs-claude-code-code-review, Claim 5] [settled]
- **Adding a policy can switch automatic reviews off.** "Automatic reviews
  normally stop on a pull request whose changed files are each under a
  directory with a policy file, unless a rule for those files names the
  `claude/code_review` classifier." This applies in observe mode too.
  [source: docs-claude-code-code-review, Claim 6] [settled]
- **The reviewer reads; it does not run code.** "a review works from reading
  the diff and the surrounding code, without building or running your
  code." "A review with no findings doesn't mean your code is error-free or
  secure."
  [source: docs-claude-code-code-review, Claims 8, 11] [settled]
- **Review instructions come from the base branch.** "Code Review reads
  `REVIEW.md` from the pull request's base branch or from the default
  branch, never from the pull request's own changes", and only where branch
  protection can be confirmed. The local command reads different files:
  "The `/code-review` command, which you run inside a Claude Code session on
  your own machine, reads your `CLAUDE.md` files and not `REVIEW.md`."
  [source: docs-claude-code-code-review, Claims 9, 10] [settled]

Before turning on Approvals, list which of your paths match a policy file
and check that each has a rule naming `claude/code_review`, and that no
rule has `seats` below 2 where you expect a second person. [editorial]

---

## Spend Caps: Gateway and Managed Agents

Where to put a ceiling, and how to size it, is in
[Economics](economics.md#anti-pattern-no-dollar-ceiling-on-unsupervised-agent-spend).
Two Anthropic surfaces are covered here, and their caps behave differently:
the gateway refuses requests, and a Managed Agents run pauses.

### Claude apps gateway

The gateway (announced 2026-06-29) is "a self-hosted control plane that
gives you corporate SSO login, centrally enforced policy, role-based access,
and per-user cost attribution for Claude Code." It "is built and shipped by
Anthropic inside the same `claude` binary your developers already install".
Clients are pointed at it with `forceLoginMethod` and `forceLoginGatewayUrl`
in `managed-settings.json`, and receive managed settings from it at sign-in.
[source: blog-anthropic-claude-apps-gateway, Claims 2, 5, 10, 11] [settled]

| Behaviour | Detail | Source date |
|-----------|--------|-------------|
| Scope and period | "daily, weekly, and monthly spend limits", applied "per organization, group, or user" | 2026-06-29 |
| Group and org caps are per person | "Group and organization caps are per-developer defaults that each member inherits, not a shared pool." | 2026-10-27 |
| Warnings | Shown in the CLI past 75% and 95% of the cap | 2026-10-27 |
| At the cap | "the gateway returns 429 until the period resets or an admin raises the cap" | 2026-10-27 |
| Raising a cap | "you can script cap increases through the gateway's admin API" | 2026-10-27 |
| Attribution | `OTEL_RESOURCE_ATTRIBUTES` (for example `department=engineering,cost_center=eng-123`) tags usage with your cost centers | 2026-10-27 |

[source: blog-anthropic-claude-apps-gateway, Claim 7] [settled]
[source: blog-anthropic-claude-code-google-cloud-costs-roi, Claims 3, 4, 7] [settled]

Two consequences. A group cap is a cap for each member, so the group's
worst case is the cap times its headcount. And an agent running
unattended behind the gateway sees a 429 at the cap; the sources do not say
how Claude Code handles that response in a headless run, so test it before
you depend on it. [editorial]

### Claude Managed Agents: a cap per run

Claude Managed Agents is the Anthropic platform the daily-brief template
below runs on. It is not Claude Code; it is recorded here because the
guide's advice on unattended runs cites it. From that template
(2026-10-08):

```yaml
budget:
  type: limit
  max_list_cost:
    amount: "500" # a string, in cents: "500" is $5.00
    currency: USD
```

- **A capped run pauses.** It stops with `budget_reached` and does not
  fail: "A run that hits its cap pauses instead of failing, so a cap set too
  low looks like a brief that went quiet." Alert on the paused state.
  [source: blog-claude-dev-building-effective-agent-automations, Claim 11] [anecdotal]
- **Tool permissions must be granted in advance.** "MCP tools ask for
  approval by default and nobody is there to give it, so the GitHub toolset
  is set to always_allow and the GitHub token is read-only."
  [source: blog-claude-dev-building-effective-agent-automations, Claim 13] [emerging]

---

## Claude Tag in Slack

Claude Tag is Anthropic's agent in Slack, a separate product from Claude
Code. Its controls are recorded here because
[Teams](teams.md#decide-when-an-agent-in-a-shared-channel-should-speak)
refers to them. All from Anthropic's post of 2026-08-13, which names no
version.

- **Sleep.** "In a channel where, message after message, Claude keeps
  concluding it has nothing to add, it goes to sleep. A @-mention wakes it
  instantly."
  [source: blog-anthropic-claude-tag-context-awareness, Claim 5] [settled]
- **Steering in words.** Per-channel instructions such as "Never respond
  here unless someone tags you," or "Feel free to jump in on anything about
  the deploy pipeline." The model interprets these, so they steer and do
  not guarantee.
  [source: blog-anthropic-claude-tag-context-awareness, Claim 6] [settled]
- **The switch.** "any member can switch ‘Respond automatically’ off", after
  which Claude speaks in that channel only when tagged. No admin is needed.
  [source: blog-anthropic-claude-tag-context-awareness, Claim 7] [settled]
- **Scope.** "It acts within the boundaries of the permissions, tools, and
  scope you have configured."
  [source: blog-anthropic-claude-tag-context-awareness, Claim 8] [settled]
- **Availability and cost.** Claude Teams and Enterprise. "While holding
  more context does increase Claude Tag's usage, the additional context
  Claude Tag holds does not count toward usage or spend limits on any plan."
  [source: blog-anthropic-claude-tag-context-awareness, Claim 10] [settled]

---

*Sources for this chapter:
blog-addyosmani-audit-agent-files,
blog-addyosmani-practical-loop-engineering,
blog-anthropic-ai-native-sdlc-playbook,
blog-anthropic-auto-mode-production-case-studies,
blog-anthropic-claude-apps-gateway,
blog-anthropic-claude-code-auto-mode,
blog-anthropic-claude-code-google-cloud-costs-roi,
blog-anthropic-claude-code-skills-lessons,
blog-anthropic-claude-opus-5-6-and-sonnet-5-6,
blog-anthropic-claude-tag-context-awareness,
blog-anthropic-components-of-agent-memory,
blog-anthropic-context-engineering-claude-5,
blog-anthropic-dynamic-workflows-claude-code,
blog-anthropic-enterprise-guide-securing-coding-agents,
blog-anthropic-getting-started-claude-code-mods,
blog-anthropic-getting-started-with-loops,
blog-anthropic-how-contain-claude,
blog-anthropic-introducing-claude-ship,
blog-anthropic-maximizing-session-value,
blog-anthropic-prompt-caching-everything,
blog-anthropic-session-management-1m-context,
blog-anthropic-skills-over-mcp-tasks-elicitation,
blog-anthropic-steering-claude-code-mechanisms,
blog-bswen-mcp-token-cost,
blog-claude-dev-building-effective-agent-automations,
blog-claude-dev-osmani-getting-the-most-out-of-opus-56,
blog-claude-dev-thariq-spending-your-effort,
blog-cursor-security-incident-update,
blog-fowler-garg-orchestrator-tax,
blog-jetbrains-ponytail-token-savings-test,
blog-jetbrains-rtk-token-savings-test,
blog-pragmaticengineer-orosz-loop-engineering,
blog-primeradiant-external-sandboxes-coding-agents,
blog-sankalp-claude-code-20,
blog-simonwillison-claude-56-sonnet-opus,
blog-simonwillison-claude-code-mods-agents-md,
blog-simonwillison-fable-judgement,
blog-simonwillison-sholto-douglas-paranoid-rules,
docs-claude-changelog-claude-code-reads-agents-md,
docs-claude-code-changelog,
docs-claude-code-code-review,
docs-claude-code-context-window,
docs-claude-code-model-config-context-window,
docs-claude-code-permissions,
docs-claude-code-prompt-caching,
docs-claude-code-skills,
failure-alex000kim-claudecode-source-leak,
failure-decker-4hr-session-loss,
research-wasnotwas-context-compaction*

*Last updated: 2027-01-02*
