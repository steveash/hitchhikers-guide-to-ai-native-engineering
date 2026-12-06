# Tool Notes: Other Harnesses

> **Tool notes.** This page holds facts that depend on one tool and its
> version. They go out of date faster than the chapters, so each should
> carry the version it was observed on and the date it was last checked
> against the vendor's documentation. Sections moved here in the 2026-12
> restructure have **not** been re-verified yet; treat them as of the date
> of their sources.

---

## Compaction Triggers by Harness

Different harnesses fire compaction at wildly different fill levels.
The seven-harness comparative study cites code locations for each:

| Harness      | Trigger             | Approx fill |
|--------------|---------------------|-------------|
| Codex        | `model_auto_compact_token_limit` (default) | 90% |
| Gemini CLI   | hardcoded default   | 50%         |
| opencode     | `contextTokens >= context - reserved` | 96-99% |
| Claude Code  | `contextWindow - min(maxOutput, 20k) - 13k` | ~89% (Sonnet) |
| Roo Code     | `allowedTokens` formula | ~86%    |
| Pi           | `contextTokens > contextWindow - reserveTokens` | ~92% |
| OpenHands    | none (agent must call `request_condensation()`) | n/a |

[source: research-wasnotwas-context-compaction, Claim 1] [stale]

The 50-99% spread is striking. Gemini CLI's aggressive 50% trigger is a
deliberate choice and matches French-Owen's "smart half" advice as a
default. Claude Code's 89% means by the time the auto-compactor fires,
the model has been operating in the degraded long-context regime for the
entire back half of the session.
[source: research-wasnotwas-context-compaction, Claim 1;
blog-french-owen-coding-agents-feb-2026, Claim 1] [emerging]

**Rule**: Look up your harness's threshold. Set your manual handoff at
roughly half of it. The auto-compactor is a safety net, not a workflow.
[editorial]

---

## Compaction Quality Varies by Harness

Not all compaction is equally lossy. The seven-harness study documents
several harness-level mitigations that change the practical reliability
of long sessions.

### Compaction quality scales with model generation

Before assuming your compaction problem is a harness-config problem, check
which model is doing the compacting. Anthropic's first-party benchmark on
BrowseComp shows that the ability to convert a compaction budget into
post-compaction task accuracy is a property of the model generation, not the
harness:

| Model | Post-compaction BrowseComp accuracy |
|-------|-------------------------------------|
| Sonnet 4.5 | 43% (flat regardless of compaction budget) |
| Opus 4.5 | 68% |
| Opus 4.6 | 84% |

[source: blog-anthropic-harnessing-claude-intelligence, Claim 7] [emerging]

Sonnet 4.5 cannot use more compaction budget — throwing more tokens at
the summarizer does nothing. Opus 4.6 nearly doubles the score on the same
benchmark. If your team is fighting compaction quality on a Sonnet-tier
model, the binding constraint is the model, not the harness.

**Rule**: Before tuning compaction settings, confirm which model your harness
uses for compaction. If it is a smaller model and you need high
post-compaction accuracy, upgrade the model before attributing the
degradation to a fundamental limitation.
[source: blog-anthropic-harnessing-claude-intelligence, Claim 7] [emerging]

### Gemini CLI: tail preservation + self-critique

> "not full replacement, but extract + tail preservation. The last 30%
> of conversation (by character count) is always kept verbatim."
> [source: research-wasnotwas-context-compaction, Claim 4] [stale]

> "Two LLM passes: an initial summarization, then a self-critique
> verification pass."
> [source: research-wasnotwas-context-compaction, Claim 8] [stale]

Gemini's combination (aggressive 50% trigger, 30% verbatim tail, two-pass summary with self-critique) is the most quality-conscious
compaction implementation in the studied set. It costs more per
compaction but preserves more of the conversation.
[source: research-wasnotwas-context-compaction, Claims 1, 4, 8] [stale]

### Roo Code: tag-and-hide instead of delete

> "Old messages are never deleted. They're tagged with a `condenseParent`
> UUID and hidden."
> [source: research-wasnotwas-context-compaction, Claim 7] [stale]

Roo Code users can in principle reach back into pre-compaction history
because the original messages are still on disk -- just hidden. Claude
Code users cannot. If you regularly need to recover specific decisions
from earlier in a session, harness choice matters.
[source: research-wasnotwas-context-compaction, Claim 7] [stale]

### OpenHands: reversible event store, no compaction by default

> "[OpenHands] maintains an event store: a persistent, append-only log
> of typed events... Nothing is ever deleted from the persistent store.
> Compaction is fully reversible."
> [source: research-wasnotwas-context-compaction, Claim 6] [stale]

OpenHands is the existence proof that lossy compaction is a *design
choice*, not a technical necessity. The lossy LLM-summary pattern is
the practical default for most users, but it is not the only way to
build a coding-agent harness.
[source: research-wasnotwas-context-compaction, Claim 6] [stale]

**Practical implication**: when you choose a coding-agent tool, the
compaction policy is part of the choice. Factor it in alongside the
features you actually use.
[editorial]

---

*Sources for this chapter:
blog-anthropic-harnessing-claude-intelligence,
blog-french-owen-coding-agents-feb-2026,
research-wasnotwas-context-compaction*

*Last updated: 2026-12-06 (restructured from the earlier seven-chapter guide; moved sections keep their original text and dates of evidence)*
