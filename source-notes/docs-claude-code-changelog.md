---
source_url: https://code.claude.com/docs/en/changelog
source_type: docs
title: Claude Code changelog (versions 0.2.21 – 2.1.337)
author: Anthropic (Claude Code team)
date_published: 2026-12-04
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: settled
issue: "#5206"
---

# Claude Code changelog (versions 0.2.21 – 2.1.337)

> Primary, version-and-date-stamped record of Claude Code behaviour changes; the guide's tool notes can pin facts about tool search, `/goal`, `/loop`, idle compaction, auto-compact windows and skill management to exact releases.

## Source Context

- **Type**: docs (generated changelog; the page says "This page is generated from the CHANGELOG.md on GitHub.")
- **Author credibility**: Anthropic's official Claude Code docs. It is the vendor's own release record, so the dated facts are authoritative. Entries are terse and carry no rationale or measurements.
- **Scope**: Releases from 0.2.21 (April 2, 2025) to 2.1.337 (December 4, 2026), with added/changed/fixed items per version. Does NOT cover why a change was made, how well it works, or defaults not changed in a release. The page is very long (hundreds of versions); this note extracts only the threads the guide's tool notes depend on. Some version numbers are absent from the page (e.g., 2.1.324).

## Extracted Claims

### Claim 1: MCP tool search (deferred tool loading) became default-on in 2.1.7 (Jan 14, 2026), triggered when MCP tool descriptions exceed 10% of the context window
- **Evidence**: Dated changelog entry; 2.1.9 (Jan 16, 2026) added a threshold syntax.
- **Confidence**: settled
- **Quote**: "Enabled MCP tool search auto mode by default for all users. When MCP tool descriptions exceed 10% of the context window, they are automatically deferred and discovered via the MCPSearch tool instead of being loaded upfront."
- **Our assessment**: Gives the exact release for the "tool search default" the meta review flagged. The 2.1.9 entry reads: "Added auto:N syntax for configuring the MCP tool search auto-enable threshold, where N is the context window percentage (0-100)". The original opt-out was adding MCPSearch to `disallowedTools`; later entries call it "tool search" and control it with `ENABLE_TOOL_SEARCH`.

### Claim 2: Tool search's availability behind gateways and on third-party providers changed repeatedly; since 2.1.304 (Oct 19, 2026) it is on by default behind a custom `ANTHROPIC_BASE_URL`, with a retry-without fallback
- **Evidence**: Sequence of dated entries: 2.1.70 (Mar 6) disabled `tool_reference` blocks for proxy endpoints; 2.1.72 (Mar 10) activated it behind `ANTHROPIC_BASE_URL` when `ENABLE_TOOL_SEARCH` is set; 2.1.119 (Apr 23) disabled it by default on Vertex AI; 2.1.221 (Aug 4) re-enabled it on Vertex for Claude 4.5-generation and newer models; 2.1.304 (Oct 19) default-on behind a custom base URL; 2.1.305 (Oct 20) fixed a 2.1.304 regression with a retry; 2.1.314 (Oct 30) remembers a gateway's refusal per session.
- **Confidence**: settled
- **Quote**: "Changed tool search to be on by default behind a custom ANTHROPIC_BASE_URL; a 400 or 422 from the gateway is retried without it"
- **Our assessment**: Corroborates the prompt-caching note's treatment of tool search as "unavailable" in some gateway setups. "Does this session have tool search" depends on version + provider + gateway, so guide prose should not say "tool search is on" without a qualifier.

### Claim 3: The cap on MCP tool descriptions loaded through tool search rose from 2,048 to 16,384 characters in 2.1.295 (Oct 8, 2026)
- **Evidence**: 2.1.295 entry; 2.1.325 (Nov 13) raised new cloud sessions from 4,096 to the same 16,384 limit.
- **Confidence**: settled
- **Quote**: "Changed MCP tool descriptions the model loads through tool search to be cut at 16,384 characters instead of 2,048"
- **Our assessment**: A concrete number for guidance on writing MCP tool descriptions. Version-dependent: older sessions still truncate at 2,048.

### Claim 4: `/goal` shipped in 2.1.139 (May 11, 2026) and has since gained check-in, backoff and retry behaviour for background work
- **Evidence**: 2.1.234 (Aug 17) added 30-minute check-ins on background tasks (opt out with `CLAUDE_CODE_GOAL_CHECKIN_MINUTES=0`) and made `/goal` clear itself on unrecoverable errors; 2.1.236 (Aug 19) automatic check-in after 30 min; 2.1.239 (Aug 21) back-off 30 min, 1 h, then every 2 h, and resume restores the goal; 2.1.246 (Aug 25) at most three check-ins per goal until the next message; 2.1.269 (Sep 11) retry with backoff or pause after API errors, network drops or token limits; 2.1.274 (Sep 17) fixed goal loss when resuming a compacted session.
- **Confidence**: settled
- **Quote**: "Added /goal command: set a completion condition and Claude keeps working across turns until it’s met. Works in interactive, -p, and Remote Control. Shows live elapsed/turns/tokens as an overlay panel"
- **Our assessment**: Dates the primitive the Anthropic loops post describes. The later entries are failure-mode fixes (stalls, lost goals after compaction, runaway check-ins), which suggests unattended goal loops needed bounding. Check-in cadence kept changing, so cite it only with a version.

### Claim 5: `/loop` shipped in 2.1.71 (Mar 7, 2026); its lifetime was extended from 7 to 30 days in 2.1.330 (Nov 20, 2026), and self-paced loops end rather than schedule a fallback wakeup since 2.1.319
- **Evidence**: 2.1.71 added it; 2.1.243 (Aug 25) added a per-loop "Loops breakdown" to `/usage`; 2.1.248 (Aug 27) made self-paced mode available on Bedrock/Vertex/Foundry; 2.1.319 (Nov 6) behaviour change with an env var to restore the old behaviour; 2.1.325 (Nov 13) asks before running a skill with `allowed-tools` or hooks unattended; 2.1.329 (Nov 19) loops and goal listed in `/tasks`; 2.1.330 (Nov 20) 30-day lifetime.
- **Confidence**: settled
- **Quote**: "Changed recurring scheduled tasks and /loop to run up to 30 days instead of 7 while their session keeps running, and say when they end; tasks made before this release still end at 7 days"
- **Our assessment**: Exact version for the "/loop limits" item. Also: "Changed self-paced /loop to end when a turn finishes without rescheduling, instead of scheduling a fallback wakeup; set CLAUDE_CODE_LOOP_KEEPALIVE=1 to keep the old behavior" (2.1.319). Many fixes concern loops silently dying or double-firing (2.1.290, 2.1.292, 2.1.295, 2.1.337), so loop durability is a real operational concern.

### Claim 6: Idle compaction arrived in the terminal in 2.1.299 (Oct 14, 2026): a 200K+ token conversation idle about 54 minutes is compacted before the one-hour prompt cache expires
- **Evidence**: 2.1.299 added it plus `CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS` and `"idleCompaction": false`; 2.1.302 (Oct 16) added an Idle compaction row to `/config`; 2.1.314 (Oct 30) extended it to VS Code and Desktop's Code tab, and to telemetry-off, Bedrock, Vertex, Foundry and LLM gateways once the one-hour cache is on; fixes in 2.1.318 (replacing a conversation with a non-summary reply) and 2.1.332 (skipped for subscribers well under their weekly limit).
- **Confidence**: settled
- **Quote**: "Added idle compaction in the terminal: a 200K+ token conversation left idle for about 54 minutes is compacted before its one-hour prompt cache expires, so your next message doesn’t reprocess it all"
- **Our assessment**: Extends the prompt-caching note's point that compaction is cheap on a warm cache and expensive after the TTL: Claude Code now compacts inside the cache window. The 2.1.318 fix shows the feature could damage a conversation, so it is a trade-off.

### Claim 7: Auto-compact windows became user-configurable (`/autocompact`, `autoCompactWindow`) and per-model; on most current 1M models the automatic setting moved to near 400K in 2.1.334 (Dec 1, 2026)
- **Evidence**: 2.1.288 (Oct 2) per-model saving; 2.1.296 (Oct 9) `autoCompactWindow` in subagent frontmatter; 2.1.285 (Sep 29) and 2.1.323 (Nov 12) assume 1M windows for gateway/unknown model IDs; 2.1.334 change below, "rolling out".
- **Confidence**: emerging (the 400K default is explicitly "rolling out")
- **Quote**: "Changed auto-compact’s per-model auto setting to near 400K on most current 1M models, -p and SDK runs too (rolling out; on now with third-party providers or telemetry off); see /autocompact"
- **Our assessment**: Refines the context-window note's claim that the auto-compact point depends on model and configuration. 2.1.335 also made the thrashing error name large instruction files: "Improved the “Autocompact is thrashing” error to name instruction files such as CLAUDE.md when they take up more of the context than anything else" — a vendor-acknowledged symptom of bloated instruction files.

### Claim 8: AGENTS.md native read shipped in 2.1.277 (Sep 18, 2026) and was extended to Bedrock/Vertex/Foundry/gateways in 2.1.281
- **Evidence**: Two dated entries; 2.1.290 fixed a subdirectory AGENTS.md not being attached when a file under it is @-mentioned.
- **Confidence**: settled
- **Quote**: "Added AGENTS.md support: in a project with no CLAUDE.md, Claude Code reads AGENTS.md instead; change it under “Project instructions” in /config"
- **Our assessment**: Confirms "read instead of CLAUDE.md, not alongside it" and dates it. Tracked separately as #5207; noted here for completeness.

### Claim 9: Skill management has accumulated incrementally: hot reload (2.1.0), nested `.claude/skills` discovery (2.1.6), `/reload-skills` (2.1.152), claude.ai skill sync (2.1.275), and a capped recoverable `.trash`
- **Evidence**: 2.1.0 (Jan 7, 2026); 2.1.6 (Jan 13); 2.1.121 (Apr 28) type-to-filter in `/skills`; 2.1.152 (May 27) `/reload-skills`; 2.1.178 (Jun 15) nested skill name clash shown as `<dir>:<name>`; 2.1.275 (Sep 17) claude.ai sync with opt-outs; 2.1.304 (Oct 19) compaction re-sends the skill list and `/reload-skills` sends only changes; 2.1.314 (Oct 30) `.trash` capped at about 1024 entries; 2.1.334 (Dec 1) fixed sessions with more than 4,096 skills losing prompt cache on every resume.
- **Confidence**: settled
- **Quote**: "Added /reload-skills command to re-scan skill directories without restarting the session"
- **Our assessment**: There is no single "skill management" release; it is a series of increments. Nested-skill loading was tightened several times for safety (2.1.319, 2.1.321, 2.1.325), so "skills load from any nested directory" is no longer unconditionally true.

### Claim 10: Prompt-cache TTL controls reached the CLI: `ENABLE_PROMPT_CACHING_1H` (2.1.108, Apr 14) and `promptCacheTtl`/`subagentPromptCacheTtl` (2.1.243, Aug 25)
- **Evidence**: Dated entries.
- **Confidence**: settled
- **Quote**: "Added promptCacheTtl and subagentPromptCacheTtl settings so API-key and cloud-provider users can keep a 1-hour prompt cache on the main conversation while subagents stay at 5 minutes"
- **Our assessment**: Gives release dates for the TTL overrides in the prompt-caching docs note, and explains why idle compaction (Claim 6) applies on API/gateway providers only once the 1-hour cache is on.

### Claim 11: Compaction was repeatedly changed and hardened: uploaded files and saved tool results are no longer re-attached (2.1.333), and summary overruns were fixed (2.1.332)
- **Evidence**: Entries in 2.1.333 and 2.1.332; 2.1.274 (Sep 17) fixed "Prompt is too long" in hook-driven sessions such as an active `/goal`.
- **Confidence**: settled
- **Quote**: "Changed compaction so that uploaded files, downloads and saved tool results are no longer re-attached afterwards; Claude can read them again when it needs them"
- **Our assessment**: Compaction is a moving target; chapter text on what survives compaction needs a version note. Also (2.1.332): "Fixed compaction failing when a summary kept running past the output limit: after three cut-off replies, the last try now asks for a shorter summary".

## Concrete Artifacts

```
# Version/date headings and entries from https://code.claude.com/docs/en/changelog

2.1.7   January 14, 2026   Enabled MCP tool search auto mode by default for all users. ...
2.1.71  March 7, 2026      Added /loop command to run a prompt or slash command on a recurring interval (e.g. /loop 5m check the deploy)
2.1.139 May 11, 2026       Added /goal command: set a completion condition and Claude keeps working across turns until it’s met. ...
2.1.152 May 27, 2026       Added /reload-skills command to re-scan skill directories without restarting the session
2.1.277 September 18, 2026 Added AGENTS.md support: in a project with no CLAUDE.md, Claude Code reads AGENTS.md instead; ...
2.1.299 October 14, 2026   Added idle compaction in the terminal: a 200K+ token conversation left idle for about 54 minutes is compacted ...
2.1.304 October 19, 2026   Changed tool search to be on by default behind a custom ANTHROPIC_BASE_URL; a 400 or 422 from the gateway is retried without it
2.1.330 November 20, 2026  Changed recurring scheduled tasks and /loop to run up to 30 days instead of 7 ...
2.1.334 December 1, 2026   Changed auto-compact’s per-model auto setting to near 400K on most current 1M models ...
```

Settings and env vars named by the changelog (with first cited version):
- `ENABLE_TOOL_SEARCH` (2.1.72; `auto` in 2.1.300)
- `CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS`, `"idleCompaction": false` (2.1.299)
- `CLAUDE_CODE_GOAL_CHECKIN_MINUTES=0` (2.1.234)
- `CLAUDE_CODE_LOOP_KEEPALIVE=1` (2.1.319)
- `CLAUDE_CODE_AUTO_COMPACT_WINDOW` (2.1.304), `autoCompactWindow` in subagent frontmatter (2.1.296)
- `ENABLE_PROMPT_CACHING_1H` (2.1.108), `promptCacheTtl`, `subagentPromptCacheTtl` (2.1.243)

## Cross-References

- **Corroborates**: `docs-claude-code-prompt-caching.md` Claim 7 and Claim 8 (tool search's cache role and unavailability on some gateways; the changelog supplies the gateway history, Claim 2 here), Claim 9 (compaction cost after the TTL; idle compaction is the shipped mitigation) and Claim 11 (TTL overrides). `docs-claude-code-memory-and-instruction-files.md` Claim 12 (AGENTS.md read instead of CLAUDE.md).
- **Contradicts**: None found.
- **Extends**: `blog-anthropic-getting-started-with-loops.md` Claim 3 (`/goal`) and Claim 4 (`/loop`) by dating them and listing later bounding behaviour; `docs-claude-code-context-window.md` Claim 11 and Claim 12 (`/autocompact`, 1M windows) with the 400K automatic setting; `docs-claude-code-skills.md` Claim 3 and Claim 5 (skill listing budget; re-attach after compaction) with the 2.1.304 re-send of the skill list after compaction.
- **Novel**: Exact release numbers and dates for the tool search default, `/goal`, `/loop`, idle compaction and `/reload-skills`; the 7 to 30 day loop lifetime; the 2,048 to 16,384 character tool-description cap; the long fix history for loops silently dying across restarts.

## Guide Impact

- **ref-claude-code**: Add a dated behaviour timeline using Claims 1, 4, 5, 6, 8 and 9 (version + date each), and mark `/goal` check-in cadence and the 400K auto-compact default as version-sensitive.
- **guide/context.md**: Where it discusses compaction and the prompt cache, mention idle compaction (2.1.299) and the configurable auto-compact window (2.1.334, rolling out) so advice is not tied to a fixed 1M/200K assumption; cite Claim 11 for what is no longer re-attached.
- **guide/harness.md**: Where tool search and loops are described, add the provider/gateway qualifiers (Claim 2) and the 30-day loop lifetime (Claim 5).

## Extraction Notes

- Fetched the full HTML page (about 5 MB), converted it to text, and searched all versions for each topic thread, then read the dated entries. I did not read every one of the hundreds of releases line by line; entries unrelated to the guide's threads (VS Code UI, mods, Desktop, cloud) were skipped.
- Page headings use the format "2.1.337December 4, 2026"; dates above come from those headings.
- The triage comment said entries run "from 2.1.245 through 2.1.337"; the live page goes back to 0.2.21 (April 2025). All items the meta review listed (tool search default, /goal, /loop limits, idle compaction, skill management commands) are present and dated above.
- The page gives no rationale; "Our assessment" lines are interpretation. Claim quotes are contiguous verbatim fragments; the Concrete Artifacts block abbreviates some entries with "...".
