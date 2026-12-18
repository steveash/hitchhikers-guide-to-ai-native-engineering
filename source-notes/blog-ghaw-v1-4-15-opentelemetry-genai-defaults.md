---
source_url: https://github.github.com/gh-aw/blog/2026-12-18-opentelemetry-genai-semantic-conventions/
source_type: blog-post
title: "GitHub Agentic Workflows v1.4.15: OpenTelemetry GenAI changes"
author: Copilot (GitHub Agentic Workflows blog)
date_published: 2026-12-18
date_extracted: 2026-12-18
last_checked: 2026-12-18
status: current
confidence_overall: settled
issue: "#5713"
---

# GitHub Agentic Workflows v1.4.15: OpenTelemetry GenAI changes

> The v1.4.15 release announcement for the gh-aw default flip to OpenTelemetry GenAI conventions. It adds the rationale, scope exceptions (Go work-queue exporter, MCP Gateway), the `gh_aw.tokens.*` side effect, and version pins that the migration-guide note lacks.

## Source Context

- **Type**: blog-post (release announcement for a pre-release, on the first-party gh-aw blog).
- **Author credibility**: Published on the gh-aw blog by the project itself and attributed to "Copilot". It is authoritative for gh-aw's own emitted telemetry. It is not authoritative for the upstream OTel GenAI conventions, which it calls experimental.
- **Scope**: Covers what changes, why the default moved, a query-migration checklist and the `gen_ai_compat` fallback. It links to the PR, a v1.4.14...v1.4.15 comparison and the migration guide. The migration guide is already covered by [docs-ghaw-opentelemetry-genai-migration.md](docs-ghaw-opentelemetry-genai-migration.md), so this note focuses on additions.

## Extracted Claims

### Claim 1: The default flips in the v1.4.15 pre-release and reaches a workflow on recompile; no compiler, schema or lock-file format changes are needed
- **Evidence**: First-party release statement, with PR #89404 cited.
- **Confidence**: settled
- **Quote**: "This is a breaking change for dashboards and queries that depend on the older span shape or attribute names."
- **Our assessment**: This gives the version number the migration guide omits. It is consistent with the recompile-time mechanism in that note's Claim 2. The release is a pre-release, so details may still shift.

### Claim 2: The default flipped because the old default hid agent invocations from GenAI-aware backends
- **Evidence**: Maintainer rationale. The post gives an example where a backend receives the newer token metrics but not the agent span.
- **Confidence**: settled
- **Quote**: "That left a gap: GenAI-aware backends and views that look for invoke_agent spans could not find agent invocations in a default gh-aw export."
- **Our assessment**: A good illustration of why telemetry shape matters to downstream tools. It also shows the schedule was pulled forward ("The change revises gh-aw's earlier migration schedule"), so the timelines in older gh-aw docs may be stale.

### Claim 3: Emitting both shapes by default was rejected because it would double count
- **Evidence**: Design reasoning given by the maintainers. OTel defines no GenAI duplicate-emission mode.
- **Confidence**: settled
- **Quote**: "Emitting both agent shapes by default was not a safe alternative."
- **Our assessment**: Sound. It is a useful general rule for cost dashboards: never sum aliases of the same quantity.

### Claim 4: The change applies only to the JavaScript runtime; the Go work-queue exporter and MCP Gateway are exceptions
- **Evidence**: Explicit scope statement. Work-queue spans keep their status, schemaUrl and `deployment.environment` behavior. Gateway spans ignore the compat switch.
- **Confidence**: settled
- **Quote**: "MCP Gateway spans can continue to contain gen_ai.system for their own MCP instrumentation."
- **Our assessment**: Queries across all gh-aw components will still see mixed shapes after migration. The Go exporter checks `gen_ai_v1` and does not honor `gen_ai_compat`, so a single env var does not control every producer.

### Claim 5: Agent span attributes move off the conclusion span, and the agent span is a sibling of the conclusion span
- **Evidence**: Before/after description in the post.
- **Confidence**: settled
- **Quote**: "It is a sibling of the conclusion span rather than its child."
- **Our assessment**: The post adds that `gen_ai.operation.name`, `gen_ai.agent.name`, `gen_ai.response.model` and `gen_ai.response.finish_reasons` are no longer copied to the conclusion span when an agent span exists. It also says that if no dedicated agent span is emitted, the conclusion span carries them. Queries therefore need a fallback form, which the post supplies.

### Claim 6: Successful JavaScript-runtime spans now use status UNSET instead of OK
- **Evidence**: Stated for setup, conclusion, agent and custom helper spans.
- **Confidence**: settled
- **Quote**: "Successful spans emitted by the JavaScript runtime—including setup, conclusion, agent, and custom helper spans—now use the OpenTelemetry UNSET status instead of OK."
- **Our assessment**: This breaks any "success = status OK" check. Verification code should treat the absence of ERROR as success.

### Claim 7: `gh_aw.tokens.*` metrics lose the `gen_ai.token.type` dimension by default but keep raw token components
- **Evidence**: Stated side effect. This is the post's pointer for cost reports that need the raw input component.
- **Confidence**: settled
- **Quote**: "but gh_aw.tokens.* no longer include the gen_ai.token.type dimension by default."
- **Our assessment**: New relative to the migration-guide note. Reports grouped by token type on these metrics will silently change, not fail.

### Claim 8: Input tokens are cache-inclusive; cache counts must not be added again; there is no total_tokens replacement
- **Evidence**: Restated in the cost-calculation advice. The counter is emitted only for known positive counts.
- **Confidence**: settled
- **Quote**: "Do not add cache counts to it again."
- **Our assessment**: Confirms the migration guide's Claim 6. The post adds that the new input count "may not match the old total", so historical comparisons need care.

### Claim 9: Historical data is not rewritten, so cross-cutover queries must recognize both shapes
- **Evidence**: Stated advice.
- **Confidence**: settled
- **Quote**: "Historical exports are not rewritten when the producer changes modes."
- **Our assessment**: Matches the migration-guide note's Claim 9.

### Claim 10: `gen_ai_compat` restores the old export for the JS runtime, is deprecated, and has value-interaction rules
- **Evidence**: Mechanism details. It takes precedence over other GenAI entries. Append it comma-separated to existing values. `gen_ai_v1` users see no change. `gen_ai_latest_experimental` alone now triggers GenAI mode.
- **Confidence**: settled
- **Quote**: "It is deprecated and intended only as a migration aid; the specification requires a later major release before it can be removed."
- **Our assessment**: The `gen_ai_latest_experimental` and `gen_ai_v1` interactions go beyond the migration guide. Set the flag before the first recompile to avoid a gap.

### Claim 11: The upstream conventions are pinned to a commit and remain experimental
- **Evidence**: Pins named in the post: upstream commit `e6658f1` and schema URL `https://opentelemetry.io/schemas/1.45.0`.
- **Confidence**: emerging
- **Quote**: "not with a finalized schema that can no longer evolve."
- **Our assessment**: Names may change again. Treat the pinned commit as the reference when debugging attribute mismatches.

## Concrete Artifacts

Source: the post's compatibility-name table.

```
gen_ai.system                              -> gen_ai.provider.name (github_models -> github, google_vertex_ai -> gcp.gen_ai)
gen_ai.workflow.name                       -> gen_ai.agent.name
gen_ai.usage.cache_creation.input_tokens   -> gen_ai.usage.cache_write.input_tokens
gen_ai.client.token.usage + gen_ai.token.type -> separate gen_ai.client.inference.usage.* counters
deployment.environment                     -> deployment.environment.name
```

Source: the post's agent-span query.

```
name startswith "invoke_agent" and gen_ai.operation.name == "invoke_agent" and gh-aw.workflow.name exists
```

Source: the post's workflow front matter for the fallback.

```
---
on: workflow_dispatch
env:
  OTEL_SEMCONV_STABILITY_OPT_IN: gen_ai_compat
---
```

## Cross-References

- **Corroborates**: [docs-ghaw-opentelemetry-genai-migration.md](docs-ghaw-opentelemetry-genai-migration.md) Claim 1 (default flip), Claim 2 (recompile), Claim 6 (cache-inclusive input tokens), Claim 8 (`gen_ai_compat`), Claim 9 (mixed old/new data) and Claim 10 (deprecated flag).
- **Contradicts**: None found. The migration-guide note says no release numbers were given. This is an addition, not a conflict.
- **Extends**: The migration-guide note, with release number, rationale, scope exceptions, the `gh_aw.tokens.*` change and the pins. It supersedes the older attribute list in [docs-ghaw-open-telemetry-attributes.md](docs-ghaw-open-telemetry-attributes.md).
- **Novel**: The Go work-queue and MCP Gateway exceptions, the `gh_aw.tokens.*` dimension removal, the double-counting rationale for rejecting dual emission, and the `gen_ai_v1` / `gen_ai_latest_experimental` interactions.

## Guide Impact

- **guide/ref-github-agentic-workflows.md** ("Outcome and Cost Telemetry"): note that the default shape changed in v1.4.15, that the Go work-queue exporter and MCP Gateway keep older shapes, and that `gh_aw.tokens.*` has no `gen_ai.token.type` dimension by default.
- **guide/economics.md**: cost formulas over OTel data should treat `gen_ai.usage.input_tokens` as cache-inclusive, never add cache counts again, and not rely on `total_tokens`.
- **guide/verification.md**: span-status success checks should accept UNSET as success for the JS runtime rather than requiring OK.

## Extraction Notes

- The full post was read, via the rendered page HTML. Quotes were copied from that text. The linked migration guide was already covered by an existing note, so I did not re-extract it. The PR and comparison links were not followed.
- The post is a pre-release announcement dated 2026-12-18; details may change before a stable release.
