---
source_url: https://code.claude.com/docs/en/model-config
source_type: docs
title: "Model configuration: extended context and auto-compact window (Claude Code docs)"
author: Anthropic (Claude Code documentation)
date_published: 2026-12-04 (living docs page, per Prospector triage; names Claude Code v2.1.334, Fable 5.2, Sonnet 5.5, Opus 5.5, Haiku 5.5)
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: settled
issue: "#5203"
---

# Model configuration: extended context and auto-compact window (Claude Code docs)

> The vendor's own figures for 1M-context models in Claude Code: `auto` compaction defaults to a 400K window (fires near 367K), the 1M window is billed at standard rates with no >200K premium on the Anthropic API (Haiku 5.5 excepted, >100K), and `/autocompact`, `--autocompact`, `autoCompactWindow` and `CLAUDE_CODE_AUTO_COMPACT_WINDOW` control the threshold.

## Source Context

- **Type**: docs (official Claude Code page; the full page also covers aliases, allowlists, effort, fallback chains and pinning, which are out of scope here).
- **Author credibility**: Primary vendor documentation; the authoritative statement of Claude Code's own behavior.
- **Scope**: Read the whole page; extraction focuses on "Extended context" and "Context window and auto-compaction" (incl. sub-sections). Not covered: exact Haiku 5.5 per-token rates (the page defers to the pricing page, which was not fetched) and the subscription-plan rules for current models beyond the Opus 4.6 / Sonnet 4.6 table.

## Extracted Claims

### Claim 1: Current native-1M models compact near 400K by default, not at 1M
- **Evidence**: Explicit default-threshold section plus a user-facing notice text; stated rationale is cost.
- **Confidence**: settled
- **Quote**: "On [current models with a native 1M context window](#default-auto-compact-thresholds), `auto` is 400K, so your session compacts near 400K tokens, or [later in some cases](#sessions-that-run-past-400k-on-auto)."
- **Our assessment**: Directly supersedes any guide text that treats 1M as the effective working window or compaction point. The vendor is deliberately trading window size for cost. Caveat: `auto` is "tuned per model" and may change for future models.

### Claim 2: Compaction actually fires at about 367K on `auto` (and about 967K when set to 1M)
- **Evidence**: Numeric statements on the page; the gap implies a ~33K reserve below the configured window.
- **Confidence**: settled
- **Quote**: "On `auto` at 400K, compaction runs at about 367K tokens."
- **Our assessment**: Useful for planning budgets. Consistent with the buffer-subtraction formula in `research-wasnotwas-context-compaction` (window minus a fixed reserve), though the reserve here (~33K) differs from that note's formula; recompute rather than reuse.

### Claim 3: The stated reason for the 400K default is lower cost of long sessions
- **Evidence**: The in-product notice and the page's rationale sentence.
- **Confidence**: settled (as vendor statement); the magnitude of savings is not quantified.
- **Quote**: "Your later requests are smaller when compaction runs sooner, so long sessions use fewer tokens."
- **Our assessment**: Pairs with the caching economics in `blog-anthropic-prompt-caching-everything` (every request re-reads the prefix). No numbers are given, so treat as direction, not magnitude.

### Claim 4: The 1M window carries no long-context price premium on the Anthropic API, except Haiku 5.5 (>100K)
- **Evidence**: Pricing statement in "Extended context" and again in the Haiku 5.5 sub-section; exact Haiku rates deferred to the pricing page.
- **Confidence**: settled
- **Quote**: "On the Anthropic API, the 1M context window uses standard model pricing with no premium for tokens beyond 200K, except on Haiku 5.5, which [costs more on prompts longer than 100K tokens](#haiku-5-5-context-window-and-pricing)."
- **Our assessment**: Any guide text referring to a "200K long-context pricing tier" (e.g. `guide/evals.md` line ~315) is obsolete for these models on the Anthropic API; the page does not say what applies on Bedrock/Vertex/Foundry. Haiku 5.5 is a new, counterintuitive exception: the cheapest tier has a lower threshold.

### Claim 5: Extended context is billed differently per plan: included in subscription vs usage credits
- **Evidence**: Plan table (for Opus 4.6 and Sonnet 4.6 `[1m]` variants) and a general billing sentence.
- **Confidence**: settled
- **Quote**: "For plans where extended context is included with your subscription, usage remains covered by your subscription. For plans that access extended context through usage credits, tokens are billed to usage credits."
- **Our assessment**: The table is only for the older 4.6 models: Opus 4.6 1M is included on Max/Ultra/Team/Enterprise, Pro needs usage credits, Sonnet 4.6 1M needs usage credits on every subscription plan. The page gives no equivalent table for current models, which run 1M by default.

### Claim 6: Which models get 1M by default versus only via `[1m]`
- **Evidence**: Explicit model list.
- **Confidence**: settled
- **Quote**: "Fable models, Sonnet 5 and later, Haiku 5.5, and Opus 4.7 and later run with the 1M window by default, with no `[1m]` suffix needed."
- **Our assessment**: Opus 4.6 and Sonnet 4.6 are the only ones that still need `[1m]`. Version-dependent; guide should cite the page rather than hard-code lists.

### Claim 7: There are five ways to set the window, with a defined precedence
- **Evidence**: Enumerated list: `/autocompact`, `autoCompactWindow` setting, `--autocompact` flag, `CLAUDE_CODE_AUTO_COMPACT_WINDOW`, per-subagent setting. Minimum 100K; capped at the model's window; `200` means 200,000 for the command/flag but 200 tokens for the env var.
- **Confidence**: settled
- **Quote**: "Whichever way you set the window, Claude Code caps it at the model's context window."
- **Our assessment**: The env var wins over the command, flag and setting (unless ignored); the flag overrides even managed settings for one launch, while `/autocompact` saves per-model under `modelSettings` and loses to higher-priority scopes. Note the unit trap between env var and command.

### Claim 8: A malformed `CLAUDE_CODE_AUTO_COMPACT_WINDOW` produces warnings and falls back silently
- **Evidence**: Warnings table: values under 100K are treated as the 100K minimum; unusable values are ignored in favor of the other settings or default.
- **Confidence**: settled
- **Quote**: "A number with no suffix is read as that many tokens, so `CLAUDE_CODE_AUTO_COMPACT_WINDOW=200` means 200 tokens even though `/autocompact 200` means 200,000."
- **Our assessment**: A concrete misconfiguration failure mode worth a callout. `k`/`M` suffixes need v2.1.304+.

### Claim 9: Some sessions run past 400K on `auto`
- **Evidence**: Table of cases: >~180K tokens of system prompt/tools/instructions per request, resuming a conversation already past 400K, scheduled/cloud/self-hosted sessions, and versions before v2.1.334 all get larger windows (1M).
- **Confidence**: settled
- **Quote**: "If you see the notice `Raised this conversation's auto-compact window`, use fewer tools or shorter instruction files instead, because a smaller window can refill right after each compaction."
- **Our assessment**: Ties instruction-file/tool bloat directly to compaction behavior: a ~180K fixed overhead breaks the cost-saving default. Reinforces trimming CLAUDE.md and MCP tool sets.

### Claim 10: Organizations can keep 1M via managed `modelSettings`, which replaces developer-saved sizes
- **Evidence**: Config example for `claude-opus-5-5`; Desktop/WSL caveats.
- **Confidence**: settled
- **Quote**: "The managed entry replaces the size a developer saved for that model. A developer can still override it with `--autocompact` or `CLAUDE_CODE_AUTO_COMPACT_WINDOW`."
- **Our assessment**: Gives platform teams a fleet-level cost lever (or an opt-out of it).

### Claim 11: Idle conversations can compact below the configured size
- **Evidence**: Mentioned twice, pointing to the `idleCompaction` setting.
- **Confidence**: settled
- **Quote**: "A conversation you leave idle can still compact below the size you set. To prevent that, turn off [idle compaction](https://code.claude.com/docs/en/settings-reference.md#idlecompaction)."
- **Our assessment**: Likely cache-TTL driven but the page does not say; unexplained by the source. Relevant to long-lived interactive sessions.

### Claim 12: Behind a gateway, Claude Code cannot detect server-side limits; set the window yourself
- **Evidence**: Gateway sub-sections; unrecognized model IDs assume a window (warning text quoted) and `CLAUDE_CODE_MAX_CONTEXT_TOKENS` / `CLAUDE_CODE_DISABLE_1M_CONTEXT` rules.
- **Confidence**: settled
- **Quote**: "Claude Code can't detect a lower limit that the gateway or the server behind it enforces."
- **Our assessment**: Failure mode for enterprise proxies: 200K-limited gateways need `CLAUDE_CODE_AUTO_COMPACT_WINDOW=200000` or requests fail.

### Claim 13: `CLAUDE_CODE_DISABLE_1M_CONTEXT=1` forces a 200K window even on natively-1M models
- **Evidence**: Page text; with auto-compaction off the session errors at 200K.
- **Confidence**: settled
- **Quote**: "Setting the auto-compact window above 200K doesn't lift the hold, because Claude Code caps that window at the model's context window."
- **Our assessment**: Third cost lever alongside `/autocompact`; blunt but works.

## Concrete Artifacts

```text
# Source: model-config, "Compaction near 400K on a 1M model"
This session is on auto, which now autocompacts near 400k tokens instead of 1m to lower the cost of long sessions. To opt out, run /autocompact 1m.
```

```text
# Source: model-config, "Set the auto-compact window" (forms)
/autocompact 500k        # saved per model under modelSettings
/autocompact auto        # return to tuned default
claude --autocompact 500k   # one launch; overrides every settings scope
"autoCompactWindow": 200000  # ~/.claude/settings.json, all models
CLAUDE_CODE_AUTO_COMPACT_WINDOW=200000  # scripts/cloud; highest precedence
```

```json
// Source: model-config — managed settings example (as described in text)
"claude-opus-5-5": { "autoCompactWindow": 1000000 }
```

| Source: model-config, "Default auto-compact thresholds" | Compaction point |
| - | - |
| Sonnet 4.6 / Opus 4.6 without `[1m]` | 200K boundary |
| `CLAUDE_CODE_DISABLE_1M_CONTEXT=1` on native-1M models | 200K boundary |
| Fable, Sonnet 5+, Haiku 5.5, Opus 4.7+ (default `auto`) | near 400K (about 367K trigger) |
| `/autocompact 1M` | about 967K trigger |

## Cross-References

- **Corroborates**: `docs-claude-code-context-window` Claim 11 (`/autocompact <tokens>`) and Claim 12 (supported 1M models; that note says the thresholds table was on this page and not retrieved, so this note supplies them). `blog-anthropic-session-management-1m-context` Claim 8 and Claim 9 (autocompact quality problems and proactive `/compact`) — now with the vendor's own cost-driven default.
- **Contradicts**: No filed contradiction. It supersedes figures in `blog-anthropic-session-management-1m-context` Claim 12 ("Claude Code has a context window of one million tokens"): the window is 1M but the default auto-compaction point is ~400K. Superseded-figure, not a contested claim, so no C-NNN issue.
- **Extends**: `blog-anthropic-prompt-caching-everything` (cost mechanics of long sessions; Claim 10 on compaction cost); `research-wasnotwas-context-compaction` (trigger-threshold formula now has concrete current values).
- **Novel**: The 400K `auto` default and 367K trigger; the Haiku 5.5 >100K surcharge; no >200K premium for other 1M models on the API; the five-layer window precedence and unit trap; ~180K overhead raising the window; gateway window rules.

## Guide Impact

- **guide/context.md** (line ~341, "60% of a 1M window (600K)"): add that on current models the default compaction window is 400K (trigger ~367K), so percent-of-window reasoning should use the effective window, and that the user can opt into 1M via `/autocompact 1M`.
- **guide/evals.md** (line ~315, "crossed the 200k long-context pricing tier"): the 200K tier no longer applies on the Anthropic API for 1M models; only Haiku 5.5 has a (100K) threshold. Verify and update.
- **guide/economics.md**: add the compaction-window default as a cost lever, with `CLAUDE_CODE_DISABLE_1M_CONTEXT` and managed `modelSettings`; add plan-billing distinctions (subscription-included vs usage credits).
- **guide/harness.md and guide/interactive-sessions.md**: replace any hard-coded compaction-trigger figures; document `/autocompact` and the 180K-overhead caveat (keep instruction files and tool sets lean).
- **ref-claude-code (reference chapter)**: add `/autocompact`, `--autocompact`, `autoCompactWindow`, `CLAUDE_CODE_AUTO_COMPACT_WINDOW`, `CLAUDE_CODE_MAX_CONTEXT_TOKENS`, `CLAUDE_CODE_DISABLE_1M_CONTEXT`, `idleCompaction`.

## Extraction Notes

- Fetched the page's markdown form and read the Extended context and Context window/auto-compaction sections in full; skimmed the remaining headings. The Haiku pricing page and `idleCompaction` settings reference were not followed, so no per-token rates are reported.
- Issue-body figures were not used; all figures come from the page. Date 2026-12-04 comes from the Prospector comment, not the fetched text.
- Quotes are verbatim, including markdown link syntax as it appears in the source markdown.
