# Sticky Notes: Context Engineering

Editorial guidance notes for [guide/context.md](../guide/context.md).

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
| SN-04-001 | §billing-window stays rule-only | prescriptive | active | §billing-window |
| SN-04-002 | Cache breakpoints are harness-controlled in Claude Code | prescriptive | active | §billing-window |

---

## SN-04-001: §billing-window stays rule-only
- **Created**: 2026-04-15
- **Type**: prescriptive
- **Status**: stale
- **Section**: §billing-window (The billing window is not the inference window)
- **Note**: The billing section must contain only the rule — no failure-case narratives, no token arithmetic, no "cheap per token" cross-references. Reviewer explicitly said "the whole section could just be this rule; all of the above is a waste of time to read" and flagged the section as overly explicit about a secondary concern.

**Why:** Billing details are not the core topic of a context-engineering chapter. Lengthy narratives distract from the primary evidence and inflate read time for a point that can be made in one rule.
**How to apply:** When synthesizing §billing-window, write the **Rule** block only. Do not add supporting failure cases, code blocks with token counts, or cross-references to MCP cost framing.

---

## SN-04-002: Cache breakpoints are harness-controlled in Claude Code
- **Created**: 2026-04-15
- **Type**: prescriptive
- **Status**: stale
- **Section**: §billing-window (The billing window is not the inference window)
- **Note**: In Claude Code specifically, cache breakpoints are set by the harness — not by the frontier model vendor (Anthropic). Do not write "cache breakpoints are determined by the vendor" without qualifying that in Claude Code the harness controls this. The distinction matters because it affects whether users can influence caching behavior through harness configuration.

**Why:** Reviewer corrected a factual error: "cache breakpoints are picked by the harness, not the frontier model vendor (at least in the case of claude code)."
**How to apply:** If §billing-window or any caching section discusses who controls cache breakpoints, attribute that control to the harness (for Claude Code) rather than the vendor in blanket statements.
