---
source_url: https://code.claude.com/docs/en/memory.md
source_type: docs
title: "How Claude remembers your project (Claude Code docs: Memory and instruction files)"
author: Anthropic (Claude Code documentation)
date_published: unknown (living docs page; references Claude Code v2.1.234 through v2.1.309)
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: settled
issue: "#5199"
---

# How Claude remembers your project (Claude Code docs)

> The vendor's primary statement that CLAUDE.md and auto memory are context rather than enforced configuration, with concrete size limits (200 lines per CLAUDE.md, 200 lines/25KB of MEMORY.md), load order, on-demand/path-scoped loading, AGENTS.md handling, and the `/doctor prompt-audit` command.

## Source Context

- **Type**: docs (official Claude Code documentation page, living document, fetched as `memory.md`).
- **Author credibility**: First-party Anthropic documentation, authoritative on Claude Code's own behavior and limits. Version-gated statements (v2.1.211 to v2.1.309) show it tracks the shipping product. It makes no efficacy claims beyond "longer files ... reduce adherence", which is stated without evidence.
- **Scope**: CLAUDE.md locations and load order, imports, `.claude/rules/` and `paths` frontmatter, managed/org CLAUDE.md, `claudeMdExcludes`, AGENTS.md loading, auto memory (storage, limits, types), `/memory`, and troubleshooting. Not covered: skills, hooks internals and subagent memory (linked pages, not followed). The page was read in full; linked sub-pages were not mined.

## Extracted Claims

### Claim 1: CLAUDE.md and auto memory are context, not enforced configuration; blocking an action requires a hook or settings
- **Evidence**: Vendor documentation statement, repeated in several sections (intro, Write effective instructions, managed CLAUDE.md, troubleshooting).
- **Confidence**: settled
- **Quote**: "Claude treats CLAUDE.md files and auto memory as context. They aren't enforced configuration. To block an action regardless of what Claude decides, use a [PreToolUse hook](https://code.claude.com/docs/en/hooks-guide.md) instead."
- **Our assessment**: Buy it; it is the vendor's own design statement. It is the canonical citation for "instructions are advisory, hooks and permissions are deterministic".

### Claim 2: Managed settings enforce; managed CLAUDE.md only guides
- **Evidence**: A concern-to-mechanism table (`permissions.deny`, `sandbox.enabled`, `env` in managed settings vs. code style and compliance reminders in managed CLAUDE.md).
- **Confidence**: settled
- **Quote**: "Settings rules are enforced by the client regardless of what Claude decides to do. CLAUDE.md instructions shape Claude's behavior but are not a hard enforcement layer."
- **Our assessment**: Gives a clean org-level split: policy that must hold goes in managed settings, behavioral guidance in CLAUDE.md. Notably, a developer who disables CLAUDE.md loading entirely also loses the managed CLAUDE.md, which is another reason not to rely on it for compliance.

### Claim 3: Target under 200 lines per CLAUDE.md; longer files reduce adherence
- **Evidence**: Vendor guidance, no measurements cited. Backed by product behavior: a startup warning and `/status` warning when a file is over the recommended length, plus a combined-length warning.
- **Confidence**: emerging (the number is the vendor's recommendation; the causal claim is unquantified)
- **Quote**: "**Size**: target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence."
- **Our assessment**: Treat 200 lines as an official target, not a measured threshold. Consistent with practitioner guidance, but the page gives no data on where adherence drops.

### Claim 4: `@imports` organize but do not save context
- **Evidence**: Documentation statement; imports expand recursively to a max depth of four hops.
- **Confidence**: settled
- **Quote**: "[Imports](#import-additional-files) help you organize a long file but don't reduce its context cost, because imported files load together with the CLAUDE.md that imports them."
- **Our assessment**: Corrects a common assumption that splitting via `@` imports shrinks context. Path-scoped rules or skills are the real context-saving mechanisms.

### Claim 5: Files load additively from filesystem root down; subdirectory files load on demand
- **Evidence**: Documented load order (managed, user, project, local), concatenation rather than override, lazy loading of subdirectory files when Claude reads/writes/edits a file there.
- **Confidence**: settled
- **Quote**: "All discovered files are concatenated into context rather than overriding each other."
- **Our assessment**: Explains why contradictory instructions across levels are a real hazard (see Claim 6) and why subdirectory CLAUDE.md files are cheap in large monorepos. The `claudeMdExcludes` setting exists for noisy ancestor files.

### Claim 6: Conflicting instructions are resolved arbitrarily, not by precedence
- **Evidence**: Documentation statements for CLAUDE.md files and for user vs project rules.
- **Confidence**: settled
- **Quote**: "Neither set overrides the other: if a user rule and a project rule conflict, Claude may follow either one, so keep the two consistent."
- **Our assessment**: Order in context is not precedence. Practical implication: audit for conflicts rather than relying on "more specific wins".

### Claim 7: Path-scoped rules (`paths` frontmatter) load only when matching files are touched
- **Evidence**: YAML example, glob table, brace-expansion budget (1,000 expanded patterns and 4 MiB per rule), loading triggers (Read/Write/Edit, or Bash `cat`/`head` on a single file).
- **Confidence**: settled
- **Quote**: "A path-scoped rule loads when Claude uses the Read, Write, or Edit tool on a matching file."
- **Our assessment**: The documented mechanism for keeping root instructions short. Caveat: load is triggered by file access, so a rule may not be in context when Claude is planning before reading any matching file. `paths` is the only frontmatter field read; others are silently ignored.

### Claim 8: On-demand files have a per-file character cap; the tail is silently deferred
- **Evidence**: Troubleshooting section lists limits by context window; files over the limit are truncated with a note to Read the rest.
- **Confidence**: settled
- **Quote**: "When a subdirectory `CLAUDE.md` or a rules file that loads on demand is over a per-file size limit, Claude receives only the start of it."
- **Our assessment**: Specific failure mode with concrete numbers (200K window: 40,000 characters; 1M window: 200,000 characters on Opus 4.6 and Sonnet 4.6, 150,000 on later models; a global 4 MiB skip for any CLAUDE.md). Applies only from v2.1.309.

### Claim 9: Auto memory MEMORY.md loads only the first 200 lines or 25KB; detail lives in on-demand topic files
- **Evidence**: Documented load cap plus write-time checks that warn or error when the index is near or over the limit.
- **Confidence**: settled
- **Quote**: "While auto memory is on, the first 200 lines or 25KB of `MEMORY.md`, whichever comes first, load at session start."
- **Our assessment**: The index/topic-file split is a deliberate design for a small injected top layer. The vendor enforces it with tool feedback, not just guidance.

### Claim 10: Auto memory is per-repository (shared across worktrees), machine-local, and not loaded into subagents
- **Evidence**: Storage path `~/.claude/projects/<project>/memory/` derived from the git repo; exempt from transcript cleanup.
- **Confidence**: settled
- **Quote**: "Auto memory is machine-local. All worktrees and subdirectories within the same git repository share one auto memory directory. Files are not shared across machines or cloud environments."
- **Our assessment**: Operationally important for teams and CI/cloud agents: memory does not travel, so team-wide knowledge belongs in checked-in CLAUDE.md. Subagents do not inherit main-session memory (except forks).

### Claim 11: Auto memory records four typed notes and skips what is derivable from the code
- **Evidence**: Documented types `user`, `feedback`, `project`, `reference`; a `modified` timestamp is written to frontmatter.
- **Confidence**: settled
- **Quote**: "Claude skips anything it can derive from the codebase, such as architecture, file paths, or debugging fixes."
- **Our assessment**: A design heuristic matching the Anthropic agent-memory research note (selective memory beats indiscriminate writes).

### Claim 12: AGENTS.md is read instead of CLAUDE.md by default, not alongside it
- **Evidence**: A decision table, a `Project instructions` setting with four values, and version gates (v2.1.277+; v2.1.281 for Bedrock/telemetry-off sessions).
- **Confidence**: settled
- **Quote**: "By default, Claude reads `AGENTS.md` only when you have no `CLAUDE.md` in your working directory or above it."
- **Our assessment**: Adding a `CLAUDE.local.md` silently stops AGENTS.md from loading (the docs call this out). The safe multi-tool pattern remains `@AGENTS.md` inside CLAUDE.md. AGENTS.md read via the setting does not fire `InstructionsLoaded` hooks.

### Claim 13: HTML block comments are stripped before injection
- **Evidence**: Documentation statement; comments in code blocks are preserved.
- **Confidence**: settled
- **Quote**: "Block-level HTML comments (`<!-- maintainer notes -->`) in CLAUDE.md files are stripped before the content is injected into Claude's context."
- **Our assessment**: Free place for human-only maintainer notes. Note that the Read tool still shows them.

### Claim 14: `/doctor prompt-audit` audits instruction files for stale, missing-reference, and conflicting content
- **Evidence**: Documented command; requires v2.1.283+; runs via the bundled `/claude-api` skill; report-only until asked to apply.
- **Confidence**: settled (existence); the quality of its findings is not evaluated here
- **Quote**: "`/doctor prompt-audit` requires Claude Code v2.1.283 or later."
- **Our assessment**: A first-party implementation of the periodic config-review practice. The plain `/doctor` also proposes trims that cut derivable content (directory layouts, dependency lists, architecture overviews).

### Claim 15: CLAUDE.md is delivered as a user message, not part of the system prompt; compaction re-injects project-root CLAUDE.md
- **Evidence**: Troubleshooting section.
- **Confidence**: settled
- **Quote**: "CLAUDE.md content is delivered as a user message after the system prompt, not as part of the system prompt itself."
- **Our assessment**: Explains the lack of strict compliance. Instructions needed at system-prompt level should use `--append-system-prompt`. After `/compact`, nested and path-scoped files reload only on demand, so instructions can appear "lost".

## Concrete Artifacts

```markdown
---
paths:
  - "src/api/**/*.ts"
---

# API Development Rules

- All API endpoints must include input validation
- Use the standard error response format
- Include OpenAPI documentation comments
```
(Source: "Path-specific rules" section.)

```markdown
@AGENTS.md

## Claude Code

Use plan mode for changes under `src/billing/`.
```
(Source: "Share one file with other coding tools"; the page also notes `ln -s AGENTS.md CLAUDE.md` works but breaks on Windows clones without `core.symlinks` and blocks Edit/Write through the link.)

```json
{
  "claudeMd": "Always run `make lint` before committing.\nNever push directly to main."
}
```
(Source: managed-settings `claudeMd` key; honored only in managed/policy settings.)

```json
{
  "claudeMdExcludes": [
    "**/monorepo/CLAUDE.md",
    "/home/user/monorepo/other-team/.claude/rules/**"
  ]
}
```
(Source: "Exclude specific CLAUDE.md files"; cannot exclude the managed CLAUDE.md.)

```text
~/.claude/projects/<project>/memory/
├── MEMORY.md           # Index, one line per memory, loaded at session start
├── user_role.md        # One memory
├── feedback_testing.md # One memory
└── ...                 # Any other topic files Claude creates
```
(Source: "Storage location".)

Limits table (all from the page): CLAUDE.md target under 200 lines; MEMORY.md first 200 lines or 25KB; import depth max four hops; any CLAUDE.md over 4 MiB skipped; on-demand file cap 40,000 characters (200K window) / 150,000-200,000 characters (1M window).

## Cross-References

- **Corroborates**: `blog-anthropic-large-codebase-best-practices.md` Claim 6 (CLAUDE.md lean and layered, loaded additively root to subdirectories) and Claim 13 (periodic configuration reviews); `blog-addyosmani-audit-agent-files.md` Claim 1 (config goes stale), Claim 7 (context files for operational facts not inferable from code), and Claim 10 (`/doctor` as config audit); `blog-anthropic-components-of-agent-memory.md` Claim 9 (injected top layer must stay small), matching MEMORY.md's index-plus-topic-files design.
- **Contradicts**: None filed. Nothing opposes an existing note's claim on the same topic. Possible tension to watch: `blog-addyosmani-audit-agent-files.md` Claim 6 reports context files made no measurable difference to correctness, while this page treats them as the primary instruction channel. These differ in claim type (efficiency vs. intended use), so not filed.
- **Extends**: `blog-addyosmani-audit-agent-files.md` Claim 10 by documenting the `/doctor prompt-audit` subcommand with its version gate and scope; `blog-anthropic-large-codebase-best-practices.md` Claim 6 with the concrete 200-line target and on-demand character caps; `blog-anthropic-memory-works-everywhere.md` (consumer/Cowork memory) with the Claude Code auto-memory counterpart: file-based, per-repo, machine-local.
- **Novel**: The explicit "context, not enforced configuration" statement with the PreToolUse hook as the blocking mechanism; numeric limits (200 lines, 25KB, 4 MiB, 40K/150K/200K characters); AGENTS.md precedence rules and `CLAUDE.local.md` gotcha; `@import` does not reduce context cost; conflicting instructions resolved arbitrarily; HTML comment stripping; auto-memory not shared across machines/subagents.

## Guide Impact

- **harness**: Where the guide discusses instruction files, cite this page for "advisory, not enforced" and route must-hold rules to hooks/`permissions.deny`. State the 200-line CLAUDE.md target as a vendor recommendation, not a measured threshold.
- **context**: Add the corrections that `@imports` do not reduce context cost, that path-scoped rules and subdirectory files load on demand (with per-file character caps), and that MEMORY.md is capped at 200 lines/25KB.
- **ref-claude-code**: Add a reference entry for load order, AGENTS.md behavior (read only when no CLAUDE.md/CLAUDE.local.md; `Project instructions` setting; v2.1.277+), `claudeMdExcludes`, `claudeMd` managed key, HTML comment stripping, `/doctor prompt-audit` (v2.1.283+), and `/context all` for verifying loaded files.

## Extraction Notes

- Fetched the full page via WebFetch and read it end to end. Quotes were copied from the fetched text. The fetch is a processed rendering of the page, so the Assayer should re-check the quotes against the live URL if a character differs.
- Linked pages (hooks guide, sub-agents, large-codebases, skills) were not followed; this page is long and self-contained.
- The page is a living document with version-gated statements. Limits may change; re-check at `last_checked`.
- Figures quoted in the issue body were not relied on; all numbers above come from the page.
