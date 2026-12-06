---
source_url: https://code.claude.com/docs/en/prompt-caching
source_type: docs
title: "How Claude Code uses prompt caching (Claude Code docs)"
author: Anthropic (Claude Code documentation)
date_published: unknown (living docs page; names Claude Code v2.1.238-v2.1.290, Fable 5.1, Opus 5.5, Sonnet 5.5, Haiku 5.5)
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: settled
issue: "#5202"
---

# How Claude Code uses prompt caching (Claude Code docs)

> First-party, current reference for what invalidates or preserves the Claude Code prompt cache, per-request TTL defaults and overrides, cache scope, compaction and subagent cache behaviour — several details correct or refine the guide's context chapter.

## Source Context

- **Type**: docs (first-party, living page; read via the page's `.md` rendering)
- **Author credibility**: Anthropic's own Claude Code documentation; describes the product's actual behaviour with version gates.
- **Scope**: Cache layering, invalidating vs. cache-safe actions, resume, TTL buckets and overrides, cache scope, cache metrics, subagents, disabling caching. Does not give pricing figures (links to API pricing) or quantify "a fraction" for compaction. The page's linked sub-pages (workflows, sub-agents, model-config) were not followed.

## Extracted Claims

### Claim 1: The cache is effectively scoped to one machine and directory
- **Evidence**: Mechanistic explanation: system prompt embeds auto-memory paths; conversation opens with a working-directory/platform/shell/OS announcement.
- **Confidence**: settled
- **Quote**: "In Claude Code, the cache is effectively scoped to one machine and directory."
- **Our assessment**: Directly conflicts with the guide's "Globally cached across sessions" description of the system-prompt layer (guide/context.md ~line 670), which derives from the Anthropic blog's "(globally cached)" label. Contradiction filed as #5299. Parallel same-directory sessions can share; sequential sessions share only if the startup git snapshot matches (see Claim 2).

### Claim 2: Sequential sessions share a prefix only when the startup git status snapshot matches
- **Evidence**: Stated rule; the snapshot carries branch and recent commits.
- **Confidence**: settled
- **Quote**: "Sequential sessions share the prefix only when the git status snapshot taken at startup matches, since each conversation also carries the branch and recent commits from that snapshot."
- **Our assessment**: Practical consequence: a new commit between sessions means a cold start. Also "Sessions you run in parallel in the same directory build matching prefixes and can read each other's cache." Agent SDK fleets can move auto-memory out of the system prompt to improve sharing.

### Claim 3: Request layers are ordered so rarely-changing content comes first, and a system-prompt change invalidates everything
- **Evidence**: Three-layer table (System prompt / Project context / Conversation).
- **Confidence**: settled
- **Quote**: "A change to the system prompt invalidates everything, because all later content now sits behind a different prefix."
- **Our assessment**: Three layers here vs. four in the blog; the docs fold session context into project context. Consistent in substance.

### Claim 4: Each model has its own cache; `/model` recomputes the whole request, and Claude Code asks for confirmation only while the cache is warm
- **Evidence**: Documented behaviour with version note (v2.1.238) and PreModelSwitch hook.
- **Confidence**: settled
- **Quote**: "Each model has its own cache. Switching with [`/model`](https://code.claude.com/docs/en/model-config#setting-your-model) means the next request reads the entire conversation history with no cache hits, even though the content is identical."
- **Our assessment**: Corroborates the blog's Opus→Haiku rebuild-cost argument. New detail: `opusplan` makes every plan-mode toggle a model switch; automatic model fallback and skills/commands with a `model` value are also switches (except `context: fork`, which goes to a subagent with its own cache).

### Claim 5: Effort changes keep the cache on newer models (API key or subscription) but invalidate it on most others
- **Evidence**: Documented with version gate (v2.1.260).
- **Confidence**: settled
- **Quote**: "With an API key or a Claude subscription, changing effort keeps the cache on Fable 5.1 and later, Opus 5.5, Sonnet 5.5, and Haiku 5.5."
- **Our assessment**: Exceptions: Bedrock, Google Cloud's Agent Platform, Claude apps gateway, `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS`, or HIPAA configuration behave "as on most models". Blanket "never change effort mid-session" advice is outdated for current models.

### Claim 6: Fast mode keeps a separate cache; turn it on at session start
- **Evidence**: Documented behaviour.
- **Confidence**: settled
- **Quote**: "[Fast mode](https://code.claude.com/docs/en/fast-mode.md) and standard speed keep separate caches, so after you turn fast mode on or off, the next request can't use what the other speed cached."
- **Our assessment**: Automatic fallback to standard speed after a rate limit counts as a toggle too.

### Claim 7: MCP server changes are cache-safe when tool search defers tools; otherwise adding or deliberately removing a definition invalidates
- **Evidence**: Documented table of mid-session changes.
- **Confidence**: settled
- **Quote**: "Claude Code keeps the tool list from the conversation's first request for the whole conversation, so a server connecting or disconnecting mid-session doesn't disturb anything already cached."
- **Our assessment**: Confirms the blog's deferred-loading design in shipped form. Without tool search: server connect/dynamic tool add = invalidated; process exit = kept; auto-reconnect = kept unless `WaitForMcpServers` is added once; deny rule or disabling in `/mcp` = invalidated. Toggling `/advisor` keeps the prefix. Plugin skills/commands/agents/hooks/monitors/themes never invalidate; plugin MCP servers follow MCP rules.

### Claim 8: Denying a whole tool invalidates the cache only when tool search is unavailable; scoped deny/allow/ask rules never do
- **Evidence**: Documented rule.
- **Confidence**: settled
- **Quote**: "Scoped deny rules like `Bash(rm *)`, and all allow and ask rules, don't change which tools Claude sees."
- **Our assessment**: Useful for permission-policy chapters; only name-position deny rules (`Bash`, `Bash(*)`, tool-name globs) change the tool list.

### Claim 9: Compaction costs a fraction of context size on a warm cache, but reprocesses history uncached after the TTL — so it is most expensive on resumed old sessions
- **Evidence**: Mechanism description: the summarization request repeats the conversation's system prompt, tools and history.
- **Confidence**: settled
- **Quote**: "While the cache is warm, that request reads your prefix from the cache. A mid-session `/compact` then costs a fraction of what the context size suggests and spends most of its time generating the summary."
- **Our assessment**: Refines the "compaction destroys the cache" framing: the compaction call itself is cheap when warm; post-compaction the conversation and project-context layers rebuild, but only for the short history. Page does not give numbers. Also: `/rewind` returns to an already-cached prefix and is preferable to compaction for abandoning a path; idle compaction can fire on one-hour-TTL conversations (`idleCompaction`, v2.1.290+).

### Claim 10: TTL is decided per request bucket; one hour only on a subscription within plan usage
- **Evidence**: Table of bucket × billing mode.
- **Confidence**: settled
- **Quote**: "Unless you choose a TTL yourself, Claude Code requests the one-hour TTL only on a Claude subscription within your plan's included usage."
- **Our assessment**: Main conversation: 1h on subscription within plan, 5m on usage credits/API key/cloud provider. Everything else (subagents, workflows, teammates, forks, compaction, session titles): 5m, except server-controlled helper requests (1h). Going over plan usage drops the main conversation to 5m.

### Claim 11: TTL can be overridden per bucket with documented precedence
- **Evidence**: Settings, env vars and precedence list (v2.1.242+; subagent `cacheTtl` frontmatter v2.1.248+).
- **Confidence**: settled
- **Quote**: "When more than one control applies, Claude Code takes the first match in this order:"
- **Our assessment**: Order: `FORCE_PROMPT_CACHING_5M=1` > bucket env var (`CLAUDE_CODE_PROMPT_CACHE_TTL` / `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL`) > bucket setting (`promptCacheTtl` / `subagentPromptCacheTtl`) > subagent `cacheTtl` frontmatter > `ENABLE_PROMPT_CACHING_1H=1` > default. Verification: `claude -p "hello" --output-format json`, read `usage.cache_creation`.

### Claim 12: Subagents cold-start their own cache; forks and workflow fan-outs can share the parent's
- **Evidence**: Documented behaviour.
- **Confidence**: settled
- **Quote**: "Its first request doesn't read the parent's cache, because the two prefixes differ, and it warms a cache of its own across its turns."
- **Our assessment**: A fork "inherits the parent's system prompt, tools, and conversation history exactly, so its first request reads the parent's cache". Workflow fan-outs hold all but the first agent for up to 5 seconds by default so they read the first agent's cache. Subagents default to 5m even on a subscription.

### Claim 13: Images accumulate and are pruned in batches, causing one slow turn per batch; upgrades cold-start the cache
- **Evidence**: Documented behaviour.
- **Confidence**: settled
- **Quote**: "Because Claude Code removes a batch at a time, you see one slower turn per batch rather than one with each new screenshot."
- **Our assessment**: Upgrades apply on next launch (never mid-session); resumed conversations keep the system prompt they started with by default.

### Claim 14: Many actions keep the cache: file edits, mid-session CLAUDE.md edits, permission mode, output style, skills, `/recap`, `/rewind`
- **Evidence**: Documented list.
- **Confidence**: settled
- **Quote**: "When you edit your project-root or user-level CLAUDE.md mid-session, the cached prefix stays intact."
- **Our assessment**: The edit doesn't take effect until `/clear`, `/compact` or restart, so "cache-safe" partly means "not applied". Output-style switches apply on the next message since v2.1.251.

### Claim 15: Gateways can silently defeat caching
- **Evidence**: Documented three-way behaviour on `cache_control` markers.
- **Confidence**: settled
- **Quote**: "**Removes the markers while returning success**: your entire conversation history bills as uncached input on every turn."
- **Our assessment**: High-value for enterprise/gateway users; a 400 naming `cache_control` triggers a fallback that moves the marker to the last message. Also `/usage` shows a `Prompt cache (main)` line (v2.1.251+) with likely-cause text (v2.1.260+).

## Concrete Artifacts

```
Source: https://code.claude.com/docs/en/prompt-caching (Which TTL each request gets)
| Request bucket | Claude subscription, within plan usage | Usage credits, API key, or cloud provider |
| Main conversation | One hour | Five minutes |
| Everything else | Five minutes, except the server-controlled helper requests, which get one hour | Five minutes |
```

```
Source: same page (Choose the TTL yourself) — precedence
1. FORCE_PROMPT_CACHING_5M=1
2. The bucket's environment variable
3. The bucket's setting
4. subagent `cacheTtl` frontmatter (experimental), v2.1.248+
5. ENABLE_PROMPT_CACHING_1H=1
6. The default for the request's bucket
Verify: claude -p "hello" --output-format json  -> usage.cache_creation
  (ephemeral_1h_input_tokens vs ephemeral_5m_input_tokens)
```

```
Source: same page (Disable prompt caching)
DISABLE_PROMPT_CACHING, DISABLE_PROMPT_CACHING_HAIKU, DISABLE_PROMPT_CACHING_SONNET,
DISABLE_PROMPT_CACHING_OPUS, DISABLE_PROMPT_CACHING_FABLE
```

## Cross-References

- **Corroborates**: `blog-anthropic-prompt-caching-everything.md` Claim 6 (model switch rebuilds cache), Claim 11 (compaction reuses parent prefix — docs confirm warm-cache compaction reads the prefix), and its deferred MCP tool loading (Claim 9) in shipped form.
- **Contradicts**: `blog-anthropic-prompt-caching-everything.md` Claim 2 — "globally cached" system prompt vs. docs' "effectively scoped to one machine and directory". Filed as contradiction issue #5299. No verdict assigned here.
- **Extends**: `blog-anthropic-prompt-caching-everything.md` Claim 10 (cold compaction cost): the docs specify when it's cold (after the TTL, e.g. resumed old sessions). Also complements `docs-claude-code-context-window.md` (what loads into context/survives compaction) with the cost side.
- **Novel**: TTL buckets and precedence; effort-change cache retention on Fable 5.1+/Opus 5.5/Sonnet 5.5/Haiku 5.5; fast-mode separate cache; subagent cold start vs. fork warm start; fan-out 5 s hold; gateway `cache_control` handling; image-pruning invalidation; `/usage` cache line; `opusplan` toggles as model switches.

## Guide Impact

- **Chapter context (guide/context.md, Cache Layer Hierarchy ~line 663-670)**: Replace "Globally cached across sessions" with per-machine-and-directory scope (Claim 1-2), pending resolution of #5299.
- **Chapter context (compaction)**: Refine "compaction destroys cache" to: the summarization call reads the warm prefix and is cheap; cost is highest after the TTL has lapsed or on resume; post-compaction rebuild covers only the shorter history (Claim 9). Add `/rewind` as the cache-preserving alternative.
- **Chapter context (model/effort switching)**: Add that effort changes are cache-safe on current models (Claim 5), `/model`, `opusplan` toggles and model-setting skills are not (Claim 4), fast mode has a separate cache (Claim 6).
- **Chapter context (subagents)**: Add cold-start vs. fork distinction and 5m default TTL for subagents (Claims 10, 12).
- **ref-claude-code**: Add TTL settings/env vars/precedence, `DISABLE_PROMPT_CACHING_*` variables, `/usage` cache line, and `idleCompaction`.

## Extraction Notes

- Read the full page via `https://code.claude.com/docs/en/prompt-caching.md` (fetched directly, not summarized), so quotes are verbatim from that rendering. Quotes containing link markup were kept as in the markdown source.
- Figures in the issue body were treated as unverified; everything above is from the page. Claim numbering follows this note's order.
- The page gives no numeric cost for compaction ("a fraction") or cache-write multipliers.
- Linked sub-pages were not followed; page content was already comprehensive.
