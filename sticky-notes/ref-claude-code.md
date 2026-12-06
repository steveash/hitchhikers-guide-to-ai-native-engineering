# Sticky Notes: Tool Notes: Claude Code

Editorial guidance notes for [guide/ref-claude-code.md](../guide/ref-claude-code.md).

Sticky notes capture prescriptive or conditional editorial guidance that the
synthesis agents must respect when updating a chapter. Each note has a unique
ID that is never reused, even after the note is resolved. Notes that apply to
every chapter are in [all-chapters.md](all-chapters.md).

## Note Format

```
## SN-NNNN: Short title
- **Created**: YYYY-MM-DD
- **Type**: prescriptive | conditional
- **Status**: active | resolved | stale
- **Section**: §section-name (what part of the chapter this applies to)
- **Condition**: (conditional notes only) the condition under which the note applies
- **Note**: the editorial guidance
- **Resolved**: (resolved notes only) YYYY-MM-DD — one-line reason
```

New notes take the next ID in one sequence shared by every file in this
directory (SN-1001, SN-1002, ...). Notes written before the 2026-12
restructure keep their original SN-NN-NNN IDs; the NN was the number of the
old chapter they were filed against.

## Index

| ID | Title | Type | Status | Section |
|----|-------|------|--------|---------|
| SN-02-001 | Permission tiers must include concrete examples | prescriptive | resolved | §permission-architecture |
| SN-02-002 | Context tier hierarchy references settings.json only, not CLAUDE.md | prescriptive | resolved | §permission-architecture |

---

## SN-02-001: Permission tiers must include concrete examples
- **Created**: 2026-04-16
- **Type**: prescriptive
- **Status**: resolved
- **Section**: §permission-architecture (the .claude/settings.json section)
- **Note**: When introducing the three permission levels (deny / check / prompt), define each with a concrete description of what happens at runtime — not just an abstract label. The `check` tier in particular must describe that a PreToolUse hook script runs, can block on non-zero exit, and that Claude Code uses this internally. Reviewer asked "what does this mean, 'check'? is there an example where claude does this today?"
- **Resolved**: 2026-12-06 — the three-level "deny / check / prompt" permission model this note refers to was withdrawn from the guide (Claude Code's rules are allow / ask / deny; hooks are a separate mechanism), so there are no tiers left to illustrate.

**Why:** Abstract tier names without concrete runtime descriptions leave practitioners unable to decide whether or how to use them.
**How to apply:** For each permission level in the code block, write a description that describes the actual runtime behavior (what fires, who decides, what happens on rejection). Add a sentence after the block that gives a concrete example of the `check` tier in use.

---

## SN-02-002: Context tier hierarchy references settings.json only, not CLAUDE.md
- **Created**: 2026-04-16
- **Type**: prescriptive
- **Status**: resolved
- **Section**: §permission-architecture (the .claude/settings.json section)
- **Note**: The context tier hierarchy in the permission architecture section must reference only deterministic settings files (`.claude/settings.json`, `~/.claude/settings.json`). Do not list `CLAUDE.md` as an alternative for the project tier. `CLAUDE.md` is a system-instruction file, not a deterministic permission settings file. Reviewer flagged "project → .claude/settings.json (or CLAUDE.md)" as a category error.
- **Resolved**: 2026-12-06 — the context tier diagram this note refers to was removed with the withdrawn "deny / check / prompt" model; the page now describes settings files and instruction files in separate sections.

**Why:** Conflating settings.json (deterministic permission enforcement) with CLAUDE.md (instructional prose for the model) confuses practitioners about where permissions are actually enforced.
**How to apply:** In the context tier hierarchy code block, write `project → .claude/settings.json` with no parenthetical. If CLAUDE.md is mentioned elsewhere in the chapter in a different context, that is fine — just not inside the permission tier diagram.
