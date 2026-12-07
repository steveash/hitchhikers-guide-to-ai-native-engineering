---
source_url: https://claude.com/changelog/claude-code-reads-agents-md
source_type: docs
title: "Claude Code now reads AGENTS.md when a project has no CLAUDE.md"
author: Anthropic (Claude changelog, Claude Code product entry)
date_published: 2026-09-18
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: settled
issue: "#5207"
---

# Claude Code now reads AGENTS.md when a project has no CLAUDE.md

> The vendor's own dated announcement that Claude Code falls back to AGENTS.md when a project has no CLAUDE.md, with the version gates (2.1.277, or 2.1.281 on Bedrock / telemetry off) and the `/config` "Project instructions" control.

## Source Context

- **Type**: docs (first-party changelog entry, tagged "Generally available", Sep 18, 2026; Product: Claude Code; Department: Engineering; account types Individual, Team, Enterprise, API).
- **Author credibility**: Anthropic's own changelog. Authoritative on what shipped and when. It is a short entry, so it states the rule but not the edge cases.
- **Scope**: The fallback rule, who needs no setup, where to change it, and the minimum versions. Not covered: what happens when both files exist, nested AGENTS.md handling, the setting's option values, or `CLAUDE.local.md`. Those edge cases are in the docs page ([docs-claude-code-memory-and-instruction-files](docs-claude-code-memory-and-instruction-files.md)) and the mod README quoted by Willison ([blog-simonwillison-claude-code-mods-agents-md](blog-simonwillison-claude-code-mods-agents-md.md)).

## Extracted Claims

### Claim 1: Claude Code reads AGENTS.md in a project that has no CLAUDE.md
- **Evidence**: First-party changelog entry, labelled "Generally available" and dated Sep 18, 2026.
- **Confidence**: settled
- **Quote**: "In a project with no CLAUDE.md, Claude Code now reads AGENTS.md instead, so projects that already keep their instructions there work as they are."
- **Our assessment**: Accept. It is a fallback ("instead"), not a merge. The entry does not say what happens when both files exist. The docs note's Claim 12 gives that (AGENTS.md is skipped when a CLAUDE.md exists in the working directory or above).

### Claim 2: A team that keeps one instructions file for several tools needs no second copy, and no first-open setup
- **Evidence**: Stated as the rationale; no data.
- **Confidence**: settled (as behaviour); the benefit claim is the vendor's framing.
- **Quote**: "If your team keeps one instructions file for several coding tools, you don't need a second copy, and there's nothing to set up when someone opens the project for the first time."
- **Our assessment**: True only for projects with no CLAUDE.md of any kind. A personal `CLAUDE.local.md` or `.claude/CLAUDE.md` turns the fallback off by default (docs note Claim 12; Willison note Claim 5). So "no second copy" holds for the file, but a Claude-specific extra file can silently disable AGENTS.md. The `@AGENTS.md` redirect is therefore no longer required for a new repo, but it remains the safe way to add Claude-specific content.

### Claim 3: The behaviour is user-adjustable under Project instructions in /config
- **Evidence**: Stated; the option names are not given in this entry.
- **Confidence**: settled
- **Quote**: "You can change it under Project instructions in /config."
- **Our assessment**: The entry names the control but not its values. The Willison note (Claim 10) records the underlying option `instructionFiles` with `claude-md`, `claude-md-or-agents-md`, `claude-md-and-agents-md`, `managed-only`. That is the route to load both files. Treat that mapping as secondary to this entry.

### Claim 4: Minimum version is 2.1.277, or 2.1.281 in some setups such as Bedrock or telemetry off
- **Evidence**: Stated version gate.
- **Confidence**: settled
- **Quote**: "Requires Claude Code 2.1.277 or later, or 2.1.281 or later in some setups, such as on Amazon Bedrock or with telemetry off."
- **Our assessment**: Useful for team rollouts. The guide's "2.1.277 and later" is correct for the default case but incomplete for Bedrock or telemetry-off. The reason for the later gate is not given. The Willison note shows the feature ships as a built-in mod with a telemetry event, which may explain it, but that is our inference, not the source's.

## Concrete Artifacts

```
Changelog entry (claude.com/changelog/claude-code-reads-agents-md)
Date: Sep 18, 2026   Status tag: Generally available
Headline: "Claude Code now reads AGENTS.md when a project has no CLAUDE.md"
Setting: /config -> "Project instructions"
Versions: >= 2.1.277; >= 2.1.281 on Amazon Bedrock or with telemetry off
Plans: Individual, Team, Enterprise, API
```

## Cross-References

- **Corroborates**: [blog-simonwillison-claude-code-mods-agents-md](blog-simonwillison-claude-code-mods-agents-md.md) Claim 1 (2.1.277 fallback) and Claim 5 (project-wide, no CLAUDE.md anywhere root to working directory). [docs-claude-code-memory-and-instruction-files](docs-claude-code-memory-and-instruction-files.md) Claim 12 ("read instead of CLAUDE.md by default, not alongside it").
- **Contradicts**: None. The Willison and docs notes agree. The Sentry redirect ([practitioner-getsentry-sentry](practitioner-getsentry-sentry.md)) is not contradicted; it becomes optional, which the guide already reflects (CONTRADICTIONS.md C-002 is resolved and the redirect framing is marked stale in `guide/harness.md`). No contradiction issue filed.
- **Extends**: Adds the primary vendor date and the 2.1.281 gate for Bedrock / telemetry-off, which the other two notes do not carry.
- **Novel**: The 2.1.281 provider/telemetry gate, and the Individual/Team/Enterprise/API availability.

## Guide Impact

- **Chapter 02 (`guide/harness.md`, "Start from one tool-agnostic file")**: The Claude Code bullet cites the Willison quote. Add this primary changelog as a second source, and add the version note "2.1.281 on Amazon Bedrock or with telemetry off". The "Thin redirect" text already says it is no longer needed for new repos; no change of recommendation is needed.
- **`guide/ref-claude-code.md` (Instruction files)**: Add the 2.1.281 gate next to the 2.1.277 gate.
- **Not impacted**: C-002 is resolved. This source does not reopen it.

## Extraction Notes

- The changelog page is short, so only four claims exist. The fetch tool returned a summary, so I read the page's raw HTML and copied the quoted text from there. The headline, summary sentence, body paragraph and version line are all verbatim.
- The issue text said "reported as v2.1.277, 2026-09-18"; the page confirms both. The triage question about both-files-exist is not answered on this page, so it is cited to the existing docs note instead of being asserted here.
- Related pages listed ("Docs", "Release notes") were not followed; the docs page is already in the corpus.
