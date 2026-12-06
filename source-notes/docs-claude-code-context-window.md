---
source_url: https://code.claude.com/docs/en/context-window
source_type: docs
title: "Explore the context window (Claude Code docs)"
author: Anthropic (Claude Code documentation)
date_published: unknown (living docs page; names Claude Code v2.1.304+, Fable models, Sonnet 5, Haiku 5.5)
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: settled
issue: "#5201"
---

# Explore the context window (Claude Code docs)

> The vendor's own account of what loads at startup and, in a per-mechanism table, what survives `/compact`: project-root CLAUDE.md, unscoped rules and auto memory are re-injected from disk, while path-scoped rules, nested CLAUDE.md files and hook-added context are not, with explicit re-injection caps (5 files, 5,000 tokens per skill, 25,000 total).

## Source Context

- **Type**: docs (official Claude Code documentation page; an interactive timeline plus a written breakdown).
- **Author credibility**: First-party Anthropic documentation, authoritative on Claude Code's own behavior. Version-gated statements (v2.1.304+) show it tracks the shipping product. The token counts are explicitly illustrative, not measured.
- **Scope**: Startup load contents, the compaction survival table, re-injection limits, ways to act before auto-compaction, 1M-window model support. Not covered on this page: the actual auto-compact threshold values (they live on the linked model-config page, whose relevant sections were not retrievable; see Extraction Notes).

## Extracted Claims

### Claim 1: Startup loads CLAUDE.md, auto memory, MCP tool names and skill descriptions before the user types
- **Evidence**: Written breakdown plus an example-session token table (system prompt 4,200; auto memory 680; environment 280; MCP tool names 120; skill descriptions 450; `~/.claude/CLAUDE.md` 320; project CLAUDE.md 1,800).
- **Confidence**: settled (the load list), anecdotal (the token numbers, which the page calls illustrative)
- **Quote**: "CLAUDE.md, auto memory, MCP tool names, and skill descriptions all load into context."
- **Our assessment**: Buy the list. Notably, MCP tools load as names only and skills as descriptions only at startup, so fixed overhead in the example is about 7,850 tokens. The page itself says counts "vary with your CLAUDE.md size, MCP servers, and file lengths", so do not cite them as typical.

### Claim 2: Project-root CLAUDE.md, unscoped rules and auto memory are re-injected from disk after compaction
- **Evidence**: "What survives compaction" table, rows 2 and 3.
- **Confidence**: settled
- **Quote**: "Project-root CLAUDE.md and unscoped rules | Re-injected from disk"
- **Our assessment**: This directly qualifies the claim in `failure-claudemd-ignored-compaction` that compaction summarizes CLAUDE.md rules away. Root-level instructions are reloaded, so loss of compliance after compaction is not explained by deletion of root CLAUDE.md (the "framing" and attention explanations in that note are separate). Compliance may still degrade; the docs do not claim otherwise.

### Claim 3: Path-scoped rules and nested CLAUDE.md files are summarized away by compaction; they reload only on demand
- **Evidence**: Table rows "Rules with `paths:` frontmatter" and "Nested CLAUDE.md in subdirectories" ("Claude Code reloads them on demand") plus the explanatory paragraph.
- **Confidence**: settled
- **Quote**: "Path-scoped rules and nested CLAUDE.md files load into message history when Claude reads, writes, or edits their trigger file, so compaction summarizes them away with everything else."
- **Our assessment**: The practical gotcha. A rule in a `paths:` file or subdirectory CLAUDE.md can disappear after compaction until Claude touches a matching file again. Matches the inference in `docs-claude-code-memory-and-instruction-files` Claim 15 and gives the vendor's own wording.

### Claim 4: A rule that must persist across compaction should drop `paths:` frontmatter or move to the project-root CLAUDE.md
- **Evidence**: Direct recommendation in the same paragraph.
- **Confidence**: settled
- **Quote**: "If a rule must persist across compaction, drop the `paths:` frontmatter or move it to the project-root CLAUDE.md."
- **Our assessment**: Actionable and consistent with the mechanism. It trades against the guide's advice to keep root CLAUDE.md short via path scoping, so scoping is a context-saving tool, not a persistence tool.

### Claim 5: Up to five recently read or edited files are re-read after compaction; files over 5,000 tokens come back as path references only
- **Evidence**: Table row "Files Claude read or edited" and explanatory paragraph. In the example session, four files are restored.
- **Confidence**: settled
- **Quote**: "A file over 5,000 tokens comes back as a path reference without its content, shown as `Referenced file` instead of `Read`."
- **Our assessment**: Gives concrete limits to the earlier community-sourced claim (`research-wasnotwas-context-compaction` Claim 5) that recently-read files are re-injected "within a token budget". Large files you were working in will not be restored in content.

### Claim 6: Invoked skill bodies are re-injected but capped at 5,000 tokens each and 25,000 total, oldest dropped first, truncation keeps the start
- **Evidence**: Table row and paragraph.
- **Confidence**: settled
- **Quote**: "Truncation keeps the start of the file, so put the most important instructions near the top of `SKILL.md`."
- **Our assessment**: Concrete authoring rule for skills. Also implies long skills silently lose their tail after compaction.

### Claim 7: Context that hooks added earlier is summarized, but SessionStart hooks matching the `compact` source rerun and add their output
- **Evidence**: Two table rows; hooks-guide section "Re-inject context after compaction" (followed) gives a working `SessionStart` + `"matcher": "compact"` example.
- **Confidence**: settled
- **Quote**: "Context that hooks added earlier | Summarized with the rest of the conversation"
- **Our assessment**: Official confirmation of the mitigation proposed by practitioners in `failure-claudemd-ignored-compaction` (Workaround 1). Note the nuance: hook-injected context is not durable on its own; only a compact-matched SessionStart hook restores it.

### Claim 8: Plan-mode plans, auto memory, skill descriptions and git status are restored after compaction; background commands and subagents keep running
- **Evidence**: Table rows. Skill description re-injection needs v2.1.304+; the git snapshot is re-read fresh from the repo.
- **Confidence**: settled
- **Quote**: "The plan Claude wrote in plan mode | Re-injected from disk"
- **Our assessment**: Vendor confirmation that the plan file survives compaction, which supports the plan-file workflow pattern cited in the wasnotwas note.

### Claim 9: Compaction replaces the conversation with a structured summary; in the example, usage drops from 22,225 to 17,095 tokens
- **Evidence**: Illustrative example session with per-step token table.
- **Confidence**: anecdotal (single illustrative example)
- **Quote**: "Before `/compact`, 22,225 tokens are in use. The subagent uses another 9,890 tokens in its own context window."
- **Our assessment**: Useful for intuition (the 1,725-token summary replaces all conversation; fixed startup content is retained) but not a measured benchmark. Do not generalize the numbers.

### Claim 10: Subagents keep large reads out of the main context; only a summary and small metadata trailer return
- **Evidence**: Timeline: the subagent consumed 9,890 tokens in its own window, while the parent received an 80-token call and a 420-token summary.
- **Confidence**: settled (mechanism), anecdotal (numbers)
- **Quote**: "Only the summary and a small metadata trailer come back."
- **Our assessment**: Consistent with the subagent heuristic in `blog-anthropic-session-management-1m-context` Claim 10.

### Claim 11: Users can steer or time compaction: focused `/compact`, partial summarize via `/rewind`, `/autocompact <tokens>`, `/clear`, subagent delegation
- **Evidence**: Bulleted list in "When your context fills up".
- **Confidence**: settled
- **Quote**: "The summary keeps what you choose instead of what the automatic pass guesses is important."
- **Our assessment**: Corroborates the proactive-compact advice in `blog-anthropic-session-management-1m-context` Claim 9 and adds the newer `/autocompact` setting.

### Claim 12: 1M-token windows are supported by Fable models, Sonnet 5 and later, Haiku 5.5, Opus 4.6 and later, and Sonnet 4.6; the auto-compact point depends on model and configuration
- **Evidence**: Page text; the linked model-config page (partially fetched) says Fable, Sonnet 5+, Haiku 5.5 and Opus 4.7+ run 1M by default, while Opus 4.6 and Sonnet 4.6 need the `[1m]` variant.
- **Confidence**: settled
- **Quote**: "The point where automatic compaction runs depends on your model and configuration."
- **Our assessment**: The page gives no numeric threshold, so no figures can be cited from it. The auto-compact thresholds table is on the model-config page (not retrieved).

## Concrete Artifacts

Survival table (condensed from the "What survives compaction" section of the source):

```
System prompt and output style            -> still apply
Project-root CLAUDE.md, unscoped rules    -> re-injected from disk
Auto memory                               -> re-injected from disk
Skill descriptions                        -> rebuilt and re-injected (v2.1.304+)
Git status snapshot                       -> fresh one read from repo
Plan-mode plan                            -> re-injected from disk
Rules with paths: frontmatter             -> reloaded on demand
Nested CLAUDE.md in subdirectories        -> reloaded on demand
Files Claude read or edited               -> up to five re-read, most recent first (>5,000 tokens = path reference)
Invoked skill bodies                      -> re-injected, 5,000/skill, 25,000 total, oldest dropped first
Background commands and subagents         -> keep running
Context that hooks added earlier          -> summarized
SessionStart hooks matching `compact`     -> run, output added to compacted context
```

Compaction-reinjection hook from the hooks guide (https://code.claude.com/docs/en/hooks-guide.md, "Re-inject context after compaction"):

```json
{
  "hooks": {
    "SessionStart": [
      {
        "matcher": "compact",
        "hooks": [
          {
            "type": "command",
            "command": "echo 'Reminder: use Bun, not npm. Run bun test before committing. Current sprint: auth refactor.'"
          }
        ]
      }
    ]
  }
}
```

## Cross-References

- **Corroborates**: `docs-claude-code-memory-and-instruction-files` Claim 15 (nested and path-scoped files reload only on demand after `/compact`; root CLAUDE.md re-injected) and Claim 7 (path-scoped rules load on file touch). `failure-claudemd-ignored-compaction` Workaround 1 (SessionStart hook re-injection after compaction) is the officially documented pattern. `blog-anthropic-session-management-1m-context` Claims 9 and 10 (proactive compact, subagent delegation).
- **Contradicts**: None filed. Partial tension with `failure-claudemd-ignored-compaction`, which says (Lesson 2, citing a blog) that "CLAUDE.md values get summarized away with everything else." For project-root CLAUDE.md the vendor docs say the file is re-injected from disk; the statement holds only for path-scoped rules, nested CLAUDE.md and hook-added context. This is a scoping correction (the failure note is already `status: stale`), not a filed contradiction, because the reporters' observed compliance drops can still occur without file loss.
- **Extends**: `research-wasnotwas-context-compaction` Claim 5 (community reading of Claude Code source) with the vendor's exact limits: five files, 5,000-token file threshold, 5,000/25,000 skill caps.
- **Novel**: The per-mechanism survival table; the skill-body caps and truncation-keeps-the-start rule; the statement that hook-added context is summarized; `Referenced file` path-reference behavior; the `/autocompact` command.

## Guide Impact

- **Chapter 02 (Harness)**: Wherever the guide says compaction summarizes away CLAUDE.md rules, change to: project-root CLAUDE.md, unscoped rules and auto memory are re-injected from disk; path-scoped rules and nested CLAUDE.md are summarized and reload only when a trigger file is next touched. Add the advice from Claim 4 for rules that must persist. Add the skill-authoring rule (most important instructions at the top of SKILL.md; 5,000-token cap).
- **Chapter 03 (Verification)**: Update the SessionStart re-injection hook mitigation to cite the vendor's `compact` matcher pattern and note that earlier hook-injected context is summarized.
- **Ref: other harnesses / Claude Code reference**: Replace community-sourced compaction restore details with the vendor's limits (five files, 5,000-token threshold, 5,000/25,000 skill caps); keep the 1M-window model list current.
- **Ch on context**: Treat the page's token counts as illustrative only. Do not quote them as measured overhead.

## Extraction Notes

- The page was fetched in full. Followed 2 linked pages: hooks-guide (re-inject section, read) and model-config (fetch covered only the first 100,000 of 142,443 characters, so the "Default auto-compact thresholds" and "Set the auto-compact window" sections were not retrieved). Auto-compact threshold values are therefore NOT extracted; a follow-up on model-config would be needed.
- The triage comment says path-scoped rules and nested CLAUDE.md are "not re-injected" and reload on next trigger; the page's table agrees ("reloads them on demand") and its paragraph adds that they are summarized into the compacted history.
- Fetching was done through a summarizing tool, so quotes were taken from the returned page text; they appear as verbatim in that text.
