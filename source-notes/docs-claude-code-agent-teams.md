---
source_url: https://code.claude.com/docs/en/agent-teams
source_type: docs
title: "Orchestrate teams of Claude Code sessions (Claude Code docs: Agent teams)"
author: Anthropic (Claude Code documentation)
date_published: unknown (living docs page; references Claude Code v2.1.186 through v2.1.317)
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: settled
issue: "#5205"
---

# Orchestrate teams of Claude Code sessions (Claude Code docs: Agent teams)

> First-party operating manual for Claude Code's experimental peer "agent teams" (lead + teammates + shared task list + mailbox), including the subagent comparison, the opt-in flag that silently turns named subagents into teammates, permission/model inheritance rules, and a short list of explicit limitations.

## Source Context

- **Type**: docs (living reference page, fetched as markdown from `/docs/en/agent-teams.md`)
- **Author credibility**: Anthropic's own product documentation; authoritative for what Claude Code does at the cited versions. Describes mechanics, not measured outcomes, so the performance claims in the "use case" prose are design rationale, not evidence.
- **Scope**: Enablement, display modes, model selection, plan approval, permissions, task list, mailbox architecture, hooks, best practices, troubleshooting, limitations. Does not give any token-cost numbers; the cost link (`costs.md#agent-team-token-costs`) was followed and also gives none.

## Extracted Claims

### Claim 1: Agent teams are experimental and off by default, enabled via an environment variable
- **Evidence**: Warning banner and "Enable agent teams" section; settings.json `env` example.
- **Confidence**: settled
- **Quote**: "Agent teams are experimental and disabled by default. Enable them by setting `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` in your [settings.json](https://code.claude.com/docs/en/settings.md) or environment."
- **Our assessment**: Any guide advice on teams must carry the "experimental" caveat; the flag name itself may change.

### Claim 2: Teams differ from subagents on communication, coordination and cost, and the page gives a one-line selection rule
- **Evidence**: Five-row comparison table (Context, Communication, Coordination, Best for, Token cost).
- **Confidence**: settled
- **Quote**: "Use subagents when you need quick, focused workers that report back. Use agent teams when teammates need to share findings, challenge each other, and coordinate on their own."
- **Our assessment**: Matches the guide's orchestrator-subagent default. Note the table concedes that named subagents "can also message each other", blurring the old "subagents only report up" distinction.

### Claim 3: Enabling teams silently changes ordinary delegation: a named subagent launches as a teammate, with no confirmation
- **Evidence**: "Enable agent teams" and "How Claude starts agent teams" sections; troubleshooting section gives the opt-out (`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` = `0`, re-read at each spawn, overridable by higher-precedence or managed settings).
- **Confidence**: settled
- **Quote**: "while agent teams are enabled, a subagent that Claude names launches as a teammate, so teams can form even when you didn't ask for one."
- **Our assessment**: A significant operational trap: turning the flag on for one experiment changes behavior (and cost) of unrelated delegation. Also: "Claude Code doesn't ask you to confirm the launch."

### Claim 4: Non-interactive runs (`-p`, Agent SDK) never spawn teammates
- **Evidence**: Stated in "Enable agent teams".
- **Confidence**: settled
- **Quote**: "In [non-interactive mode](https://code.claude.com/docs/en/headless.md) with the `-p` flag, including Agent SDK sessions, Claude doesn't spawn teammates"
- **Our assessment**: Teams are a human-in-the-loop interactive feature; CI/headless harnesses must use subagents or their own orchestration.

### Claim 5: Token usage is "significantly more" and scales with active teammates; the cost page gives guidance but no figures
- **Evidence**: Main page "Token usage" section; `costs.md` "Agent team token costs" lists: use Sonnet for teammates, keep teams small, keep spawn prompts focused, shut down finished teammates ("Each active teammate continues consuming tokens until it exits or the session ends"). Neither page quantifies the multiplier.
- **Confidence**: settled (direction); no quantitative evidence
- **Quote**: "Agent teams use significantly more tokens than a single session. Each teammate has its own context window, and token usage scales with the number of active teammates."
- **Our assessment**: Do not cite any multiplier (e.g. "Nx") from this source; none exists. The cost-control list is actionable: idle-but-running teammates are a leak.

### Claim 6: In-process teammates get a 5-minute prompt cache by default, configurable to 1 hour at a higher write price
- **Evidence**: "Token usage" section; setting `subagentPromptCacheTtl`.
- **Confidence**: settled
- **Quote**: "An in-process teammate's requests fall outside the main conversation's [cache TTL bucket](https://code.claude.com/docs/en/prompt-caching.md#which-ttl-each-request-gets), so its cache holds for five minutes by default, including on a Claude subscription."
- **Our assessment**: A hidden cost lever: long-idle teammates lose cache and pay full re-read on wake-up.

### Claim 7: Recommended team size is 3-5 teammates and 5-6 tasks per teammate; there is no hard limit
- **Evidence**: "Choose an appropriate team size" and "Size tasks appropriately"; rationale is linear token cost, coordination overhead, diminishing returns. No measurements.
- **Confidence**: anecdotal (rule of thumb, unmeasured)
- **Quote**: "Start with 3-5 teammates for most workflows."
- **Our assessment**: Reasonable heuristic, but it is Anthropic's guidance, not a benchmark. Contrast with the 1,000-agent run in the safely-scaling note, which used a very different (non-interactive, SQL+Git) architecture.

### Claim 8: The best use cases are parallel exploration with adversarial challenge; sequential or same-file work is a poor fit
- **Evidence**: "When to use" list (research/review, new modules, competing-hypothesis debugging, cross-layer work) and the debugging example, which argues sequential investigation suffers from anchoring.
- **Confidence**: emerging (mechanism asserted, no data)
- **Quote**: "Sequential investigation suffers from anchoring: once one theory is explored, subsequent investigation is biased toward it."
- **Our assessment**: Plausible and consistent with generator-verifier / debate literature, but the page offers no results. Treat "the theory that survives is much more likely to be the actual root cause" as an unverified claim.

### Claim 9: Teammates share nothing but project context and the spawn prompt; the lead's conversation history does not carry over
- **Evidence**: "Context and communication" section; teammates load CLAUDE.md, MCP servers and skills.
- **Confidence**: settled
- **Quote**: "A teammate also receives the spawn prompt from the lead. The lead's conversation history does not carry over."
- **Our assessment**: Spawn-prompt quality is the main quality lever; the page's own best-practice example embeds file paths, tech stack and output format.

### Claim 10: Permissions are inherited from the lead, with no per-teammate mode at spawn, including `bypassPermissions`
- **Evidence**: "Permissions" section and Limitations. Teammate permission prompts surface in the lead. `dontAsk` lead yields Manual teammate. Split-pane teammates do not receive `--allowedTools`. An in-process teammate marked Manual still runs in the lead's mode if the lead is in `acceptEdits`, `auto` or `bypassPermissions`.
- **Confidence**: settled
- **Quote**: "You can't set per-teammate permission modes at spawn time. A new teammate starts with the lead's mode, including `bypassPermissions` mode, which `--dangerously-skip-permissions` turns on."
- **Our assessment**: A least-privilege gap: you cannot spawn a read-only reviewer teammate by mode; use a subagent definition's `tools` list instead (Claim 12). The "status bar shows Manual" mismatch is a UI trap.

### Claim 11: Agent-to-agent messages cannot approve permissions, and in auto mode the classifier treats relayed approvals as untrusted and reviews `SendMessage` content
- **Evidence**: "Messages between agents" subsection.
- **Confidence**: settled
- **Quote**: "It treats an approval claim relayed from another agent as untrusted input rather than confirmation from you."
- **Our assessment**: A concrete prompt-injection/privilege-escalation defense for multi-agent setups worth citing in the security material.

### Claim 12: A subagent definition can be reused as a teammate role, but only some fields apply
- **Evidence**: Applied: `tools` (plus SendMessage / Task tools), `model`, and for in-process teammates `disallowedTools`, `effort`, `autoCompactWindow`, and body appended to system prompt. Not applied: `skills` (any mode); `mcpServers` (ignored in-process). Split-pane teammates replace the system prompt with the body.
- **Confidence**: settled
- **Quote**: "Claude Code doesn't apply the definition's `skills` to a teammate in either display mode."
- **Our assessment**: "Define once, use both ways" is only partly true; skills-based role definitions silently lose their skills. High-value gotcha.

### Claim 13: Model selection precedence for teammates is explicit and has changed across versions
- **Evidence**: Ordered list: spawn-prompt model, definition `model`, `CLAUDE_CODE_SUBAGENT_MODEL`, lead's model; `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` overrides the first two (v2.1.257+); `availableModels` allowlist substitution; `teammateDefaultModel` removed in v2.1.234.
- **Confidence**: settled
- **Quote**: "A teammate's model and fast mode are fixed when it spawns."
- **Our assessment**: Pairs with the cost advice to use Sonnet teammates; the guide should state the precedence rather than "set a model".

### Claim 14: Coordination uses a shared task list with file-locked claiming and a file-based JSON mailbox
- **Evidence**: Architecture table; task states pending / in progress / completed with dependencies; mailbox at `~/.claude/teams/{team-name}/inboxes/{agent-name}.json`; team config removed on normal lead exit but task list persists under `~/.claude/tasks/{team-name}/`.
- **Confidence**: settled
- **Quote**: "Task claiming uses file locking to prevent race conditions when multiple teammates try to claim the same task simultaneously."
- **Our assessment**: Filesystem-as-bus, consistent with the SQL+Git coordination in the safely-scaling note. Agents without Task tools coordinate by messages only. Team config is runtime state: "don't edit it by hand or pre-author it"; there is no project-level team config.

### Claim 15: Quality gates are available as three hooks using exit code 2
- **Evidence**: "Enforce quality gates with hooks".
- **Confidence**: settled
- **Quote**: "`TeammateIdle`: runs when a teammate is about to go idle. Exit with code 2 to send feedback and keep the teammate working."
- **Our assessment**: `TaskCreated` and `TaskCompleted` use exit 2 to block creation/completion. Combined with the hooks note's caveat that `onFailure: "block"` has no effect on `TaskCompleted`/`TeammateIdle`, exit 2 is the only enforcement path.

### Claim 16: Documented limitations make teams unsuitable for long-lived or unattended work
- **Evidence**: Limitations list: no `/resume` or `/rewind` restoration of in-process teammates; task status can lag and block dependents; slow shutdown; one team per session; no nested teams; no background subagents from in-process teammates; fixed lead; no per-teammate permission modes; split panes need tmux or iTerm2. Troubleshooting adds that teammates "may stop after encountering errors instead of recovering" and the lead may declare the team finished early or start implementing itself.
- **Confidence**: settled (first-party admissions)
- **Quote**: "Task status can lag: teammates sometimes fail to mark tasks as completed, which blocks dependent tasks."
- **Our assessment**: The most valuable section. Failure modes are human-in-loop recoveries (nudge, respawn, tell lead to keep going), reinforcing "Monitor and steer": "Letting a team run unattended for too long increases the risk of wasted effort."

### Claim 17: Teammates editing the same file overwrite each other; ownership must be partitioned by file
- **Evidence**: "Avoid file conflicts" best practice; no isolation mechanism described for teammates.
- **Confidence**: settled (as stated limitation)
- **Quote**: "Two teammates editing the same file leads to overwrites."
- **Our assessment**: No worktree isolation is built in (worktrees listed as a manual alternative), which is a notable gap versus orchestrators that isolate per agent.

## Concrete Artifacts

```json
// settings.json, from "Enable agent teams" (code.claude.com/docs/en/agent-teams)
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
  }
}
```

```json
// ~/.claude/settings.json, from "Choose a display mode"
{
  "teammateMode": "auto"
}
```

```text
# Prompt, from "Investigate with competing hypotheses"
Users report the app exits after one message instead of staying connected.
Spawn 5 agent teammates to investigate different hypotheses. Have them talk to
each other to try to disprove each other's theories, like a scientific
debate. Update the findings doc with whatever consensus emerges.
```

```text
# Prompt, from "Run a parallel code review"
Spawn three teammates to review PR #142:
- One focused on security implications
- One checking performance impact
- One validating test coverage
Have them each review and report findings.
```

```text
# Prompt, from "Wait for teammates to finish"
Wait for your teammates to complete their tasks before proceeding
```

Storage paths (from "Architecture"): mailbox `~/.claude/teams/{team-name}/inboxes/{agent-name}.json`; team config `~/.claude/teams/{team-name}/config.json`; tasks `~/.claude/tasks/{team-name}/`; team name is `session-` plus first eight characters of the session ID.

## Cross-References

- **Corroborates**: `blog-anthropic-multi-agent-coordination-patterns` Claim 8 (teams vs orchestrator-subagent chosen by how long workers must keep context) and Claim 12 (start simple): the docs' "check whether a lighter option does the job" and sequential-task caveat agree. `blog-anthropic-fold-subagents-into-main-agent-loop` Claim 1 (single agent often beats multi-agent) is consistent with the docs' advice that a single session is more cost-effective for routine tasks.
- **Contradicts**: None filed. Mild tension, not a contradiction: coordination-patterns Claim 4 describes teammates as "persistent" and improving over time, whereas this page says in-process teammates are not restored by `/resume` or `/rewind`, and idle-row/cache details show persistence is session-scoped.
- **Extends**: `docs-claude-code-hooks-reference` (`TeammateIdle`, `TaskCreated`, `TaskCompleted` lifecycle events; this note supplies when they fire and the exit-2 semantics). `docs-claude-code-prompt-caching` (adds the 5-minute teammate cache bucket and `subagentPromptCacheTtl`). `blog-anthropic-safely-scaling-multi-agent-teams-fable-5-2` Claim 1 (filesystem/DB as coordination substrate): the product's mailbox and task list are the interactive-scale analogue.
- **Novel**: The silent subagent-to-teammate conversion under the flag; no per-teammate permission mode and `bypassPermissions` inheritance; `skills` not applied from subagent definitions; the model-selection precedence; the relayed-approval-is-untrusted rule; the enumerated limitations list. None appear elsewhere in the corpus.

## Guide Impact

- **Multi-agent chapter**: Add a "Claude Code agent teams" subsection stating status (experimental, opt-in), the subagent-vs-team rule (Claim 2), and the Limitations list (Claim 16). Existing text that treats teammates as persistent specialists (derived from coordination-patterns Claim 4) should note that persistence ends at session resume.
- **Cost material**: Add the cost-control checklist (Sonnet teammates, small teams, focused spawn prompts, shut down finished teammates) and the 5-minute cache note, explicitly stating that the docs publish no multiplier.
- **Security / permissions material**: Add that teammates inherit the lead's permission mode (including `bypassPermissions`) and cannot approve permissions through messages (Claims 10-11). Recommend subagent definitions with a restricted `tools` list for read-only roles.
- **Harness / hooks material**: Cite `TeammateIdle`/`TaskCreated`/`TaskCompleted` with exit-2 as the quality-gate mechanism (Claim 15).
- **Claude Code reference chapter**: Document `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS`, `teammateMode`, `--teammate-mode`, `CLAUDE_CODE_SUBAGENT_MODEL(_FORCE)`, and the flag's side effect on named subagents.

## Extraction Notes

- Read the full page via the raw markdown endpoint (`/docs/en/agent-teams.md`), so quotes were copied from the page text. Also followed the linked `costs.md#agent-team-token-costs` section. Did not read the sub-agents, permission-modes or errors pages.
- The issue's submitted figures were unverified; none were used. The page contains version numbers (e.g. v2.1.257, v2.1.317) that will date quickly; re-check on revisit.
- Living docs page; no publication date shown. The triage comment's 2026-12-03 date was not found on the page itself.
