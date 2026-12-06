# Tool Notes: Claude Code

> **Tool notes.** This page holds facts that depend on one tool and its
> version. They go out of date faster than the chapters, so each should
> carry the version it was observed on and the date it was last checked
> against the vendor's documentation. Sections moved here in the 2026-12
> restructure have **not** been re-verified yet; treat them as of the date
> of their sources.

---

## The Permission Architecture

Claude Code's permission system has three levels and four context tiers
(from the Claude Code architecture map):
[source: blog-ccunpacked-claude-code-architecture, Claim 14] [emerging]

```
# Permission system (3 levels)
deny    → tool call is blocked, no user interaction
check   → hook script runs and decides; exit non-zero blocks the call
prompt  → human must approve before the call executes

# Context tier hierarchy (4 levels, outer overrides inner)
global   → ~/.claude/settings.json
project  → .claude/settings.json
session  → runtime configuration for the current session
call     → per-tool-invocation overrides
```

The **check** tier is the most under-used: a PreToolUse hook script runs
before each tool call and can block it automatically based on custom logic
— no human in the loop. Claude Code already uses this for dangerous
operations; practitioners who write enforcement hooks are effectively
reimplementing this tier externally instead of using it directly.

The **four-tier hierarchy** answers "where should I put this
configuration?": outer tiers override inner ones. A project-level deny
overrides a session-level prompt; a call-level override applies to a
single invocation.
[source: blog-ccunpacked-claude-code-architecture, Claim 14] [emerging]

---

## What Persists Across Compaction

Claude Code's post-compaction re-injection list (from the seven-harness
study) is the canonical reference for "what state survives":

> "[Claude Code] re-injects: recently-read files (sorted by timestamp,
> within a token budget), any skills invoked during the session, the
> active plan file."
> [source: research-wasnotwas-context-compaction, Claim 5] [stale]

Three things make it through:
1. **Recently-read files** -- timestamp-ordered, budget-limited
2. **Invoked skills** -- the skill definition itself
3. **The active plan file** -- by name

Everything else (conversation, intermediate reasoning, the architectural "why" decker lost) is gone after compaction. If you need it preserved,
it has to land in one of those three buckets.
[source: research-wasnotwas-context-compaction, Claim 5;
failure-decker-4hr-session-loss, Lesson 2] [emerging]

---

## Where Customization Lives

Sankalp documents the three filesystem locations Claude Code uses for
persistent customization:

| Path                              | Purpose                       |
|-----------------------------------|-------------------------------|
| `.claude/commands/`               | Project-level slash commands  |
| `~/.claude/commands`              | Global slash commands         |
| `.claude/agents/<name>.md`        | Custom sub-agents             |

[source: blog-sankalp-claude-code-20, Claim 4] [stale]

These are first-class persistence layers: they are loaded on every
session, they cost only the tokens of the file content, and they survive
compaction by being re-loaded rather than re-injected. Sub-agents in
particular are a context-cheap form of customization -- configured
once, reused across sessions, and not subject to per-call overhead the
way MCP servers are.
[source: blog-sankalp-claude-code-20, Claim 4;
blog-bswen-mcp-token-cost, Claim 1 (cross-reference)] [emerging]

A fourth location sits outside Sankalp's list:
`~/.claude/projects/<project>/memory/`. Claude Code will write structured
memory files here — and it may do so on its own initiative. Given only a
plain-language instruction to delegate coding to cheaper subagents, Fable
wrote a persistent `memory/delegate-coding-to-subagents.md` codifying the
policy, without being told to persist anything. Audit this directory: what
lands there as standing "policy" can include one-off remarks the model chose
to make durable.
[source: blog-simonwillison-fable-judgement, Claim 5] [anecdotal]

---

## The Hidden Persistence Layer: Session JSONL Files

decker's failure report is also the most practitioner-accessible writeup
of where Claude Code stores session state on disk:
[source: failure-decker-4hr-session-loss, Lesson 3]

```
~/.claude/projects/[project-hash]/[session-id].jsonl
```

Each `.jsonl` file is "a complete record of a coding session" -- message
history, tool calls, results. It is not designed to be edited by users,
but it is preserved on disk and can be backed up trivially. See the
backup script in "Restart Recovery" below.
[source: failure-decker-4hr-session-loss, Lesson 3 / Recovery Path]
[settled]

---

*Sources for this chapter:
blog-bswen-mcp-token-cost,
blog-ccunpacked-claude-code-architecture,
blog-sankalp-claude-code-20,
blog-simonwillison-fable-judgement,
failure-decker-4hr-session-loss,
research-wasnotwas-context-compaction*

*Last updated: 2026-12-06 (restructured from the earlier seven-chapter guide; moved sections keep their original text and dates of evidence)*
