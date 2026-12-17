---
source_url: https://github.github.com/gh-aw/guides/opentelemetry-genai-migration
source_type: docs
title: "GitHub Agentic Workflows: Migrating to GenAI Semantic Conventions"
author: GitHub Agentic Workflows team (GitHub Next / Microsoft Research)
date_published: null
date_extracted: 2026-12-17
last_checked: 2026-12-17
status: current
confidence_overall: settled
issue: "#5695"
---

# GitHub Agentic Workflows: Migrating to GenAI Semantic Conventions

> A first-party migration guide showing what breaks in existing gh-aw telemetry queries when the default OpenTelemetry output switches to the current GenAI semantic conventions, plus a deprecated `gen_ai_compat` escape hatch. It also shows how to keep dashboards and cost reports from double-counting tokens across the cutover.

## Source Context

- **Type**: docs (single page in the `guides/` section of the gh-aw site; sidebar title "Migrating to GenAI Semantic Conventions").
- **Author credibility**: First-party from the gh-aw maintainers, who define the emitted schema. The page is authoritative for gh-aw's own behavior. It is not authoritative for the upstream OTel GenAI conventions, which it calls experimental.
- **Scope**: Covers the default-shape change, the before/after mapping, a query-audit checklist, the `gen_ai_compat` fallback, query-update advice and fallback removal. It does not give release numbers or dates, and it has no publication date. Its "specification's GenAI migration map" is linked but was not followed. The related `reference/open-telemetry` and attribute-reference pages are covered by [docs-ghaw-open-telemetry-attributes.md](docs-ghaw-open-telemetry-attributes.md).
- **Date check**: The page is undated. It names `gen_ai.provider.name`, `gen_ai.client.inference.usage.*` and `AI Credits`-era sidebar entries. The existing attribute-reference note (extracted 2026-08-28) still lists the old names, so this page postdates that note's extraction.

## Extracted Claims

### Claim 1: gh-aw's built-in OpenTelemetry export now defaults to the current GenAI semantic conventions; before, that shape was opt-in
- **Evidence**: First-party statement on the page. The opt-in value before the change was `gen_ai_v1`.
- **Confidence**: settled
- **Quote**: "gh-aw now exports built-in OpenTelemetry telemetry using the current GenAI semantic conventions by default."
- **Our assessment**: Believable and checkable. This is a breaking default change for any consumer, even though it is a "compat" upgrade in spirit. It stops the existing attribute-reference note from describing the default output.

### Claim 2: The change lands on upgrade plus recompile, because compiled workflows pin the gh-aw setup action version
- **Evidence**: Mechanism stated by the maintainers. Telemetry shape follows the compiled lock file, not the installed CLI alone.
- **Confidence**: settled
- **Quote**: "The change reaches a workflow when you upgrade gh-aw and recompile it, because compiled workflows pin the gh-aw setup action version."
- **Our assessment**: This matters operationally. Shape changes arrive per workflow at recompile time, so a fleet can emit mixed shapes for a while. The page tells you to add the fallback "in the same recompile" to avoid a gap.

### Claim 3: The agent span is renamed, changes kind, and is re-parented
- **Evidence**: Before/after table. Old: `gh-aw.<job>.agent`, kind `CLIENT`, child of the conclusion span. New: `invoke_agent <workflow>`, kind `INTERNAL`, sibling of the conclusion span.
- **Confidence**: settled
- **Quote**: "Agent span is a child of the conclusion span" (earlier default) vs "Agent span is a sibling of the conclusion span" (current default)
- **Our assessment**: Re-parenting is the least obvious break. Name filters are easy to grep for, but trace-tree joins and critical-path views will silently change. The page flags it as a query to find.

### Claim 4: Operation name and success status semantics change (`chat` → `invoke_agent`; status `OK` → `UNSET`)
- **Evidence**: Two table rows. Alerts that require status `OK` for success would stop matching.
- **Confidence**: settled
- **Quote**: "Successful spans have status UNSET"
- **Our assessment**: Following the OTel convention that instrumentation leaves success unset is reasonable. It makes "success = OK" alert logic a silent false-negative generator, because failed-to-match looks like "not successful".

### Claim 5: Several `gen_ai.*` attributes are renamed, and `total_tokens` is removed with no replacement
- **Evidence**: Table rows: `gen_ai.system` → `gen_ai.provider.name` (some values differ, e.g. `github_models` → `github`); `gen_ai.workflow.name` → `gen_ai.agent.name`; `gen_ai.usage.cache_creation.input_tokens` → `gen_ai.usage.cache_write.input_tokens`; `deployment.environment` → `deployment.environment.name`.
- **Confidence**: settled
- **Quote**: "No replacement; add the token components you need"
- **Our assessment**: Value changes under the renamed key (provider values) are harder to catch than key renames. Any dashboard that groups by provider will split into two series.

### Claim 6: `gen_ai.usage.input_tokens` semantics change to include cache-read and cache-write tokens, so adding cache counts double-counts
- **Evidence**: Table row plus an explicit warning in "Update queries".
- **Confidence**: settled
- **Quote**: "current gen_ai.usage.input_tokens already includes cache tokens, so don’t add cache counts to it again."
- **Our assessment**: This is the highest-value claim for cost work. A cost formula that was correct under the old meaning (input + cache_read + cache_write) overstates input tokens after the upgrade. The page also says the value is omitted when the total isn't known, so null-handling matters.

### Claim 7: The `gen_ai.client.token.usage` metric (with `gen_ai.token.type`) is replaced by `gen_ai.client.inference.usage.*` counters; `gh-aw.*` attributes and `gh_aw.*` metrics are unchanged
- **Evidence**: Table row and a scoping sentence.
- **Confidence**: settled
- **Quote**: "gh-aw.* attributes, gh_aw.* metrics, and the other built-in span names are unchanged."
- **Our assessment**: A useful stability signal. The platform's own namespaces (outcomes, credits, episodes) are the stable surface. The `gen_ai.*` layer follows upstream churn.

### Claim 8: A deprecated `gen_ai_compat` opt-in restores the earlier output exactly, and wins over other values in the list
- **Evidence**: YAML snippet; precedence rule for the comma-separated list. Workflows already on `gen_ai_v1` see no change. Previously `gen_ai_latest_experimental` alone selected the earlier shape.
- **Confidence**: settled
- **Quote**: "gen_ai_compat restores the earlier default export exactly."
- **Our assessment**: A reasonable time-boxed bridge. Because it overrides other values, a stray `gen_ai_compat` in a list silently pins the old shape, so audit for it when you remove the fallback.

### Claim 9: Old and new data coexist in the backend, so long-range queries must match both shapes and pick one name per record
- **Evidence**: Guidance in "Update queries". The recommended robust filter is `gen_ai.operation.name == "invoke_agent"`.
- **Confidence**: emerging (guidance is sound but untested at scale; no examples of a dual-shape query are given)
- **Quote**: "should pick one name per record rather than adding the earlier and current values together."
- **Our assessment**: This is the general lesson for telemetry schema migrations. Use a coalesce-style query over a window that spans the cutover, not a hard cutover date. The page gives no concrete dual-shape query.

### Claim 10: The compat flag is deprecated and the upstream conventions are still experimental, so the output may change again
- **Evidence**: Maintainer statement on lifecycle.
- **Confidence**: settled for the gh-aw policy; the upstream status is the maintainers' assertion.
- **Quote**: "The current GenAI conventions are still experimental upstream, so later gh-aw releases may change this output again when those conventions change."
- **Our assessment**: An honest stability caveat. Treat `gen_ai.*` names as moving; pin dashboards to a thin mapping layer if you can.

## Concrete Artifacts

Fallback configuration (source: page section "Keep the earlier shape while you migrate"; the rendered page flattens newlines, so line breaks here are reconstructed):

```yaml
---
on: workflow_dispatch
env:
  OTEL_SEMCONV_STABILITY_OPT_IN: gen_ai_compat
---
```

Query update (source: page section "Update queries"):

```
before: name startswith "gh-aw." and name endswith ".agent"
after:  name startswith "invoke_agent"
more robust: gen_ai.operation.name == "invoke_agent"
```

Before/after mapping (condensed from the page's "What changes" table):

```
Agent span name/kind     gh-aw.<job>.agent, CLIENT     -> invoke_agent <workflow>, INTERNAL
Agent span parent        child of conclusion span      -> sibling of conclusion span
gen_ai.operation.name    chat                          -> invoke_agent
Success status           OK                            -> UNSET
gen_ai.usage.input_tokens  source's meaning            -> includes cache-read + cache-write (omitted if total unknown)
gen_ai.system            -                             -> gen_ai.provider.name (github_models -> github)
gen_ai.workflow.name     -                             -> gen_ai.agent.name
gen_ai.usage.cache_creation.input_tokens -> gen_ai.usage.cache_write.input_tokens
gen_ai.usage.total_tokens                -> no replacement
gen_ai.client.token.usage (+ gen_ai.token.type) -> gen_ai.client.inference.usage.* counters
deployment.environment (resource attr)   -> deployment.environment.name
```

Audit checklist (from "Find affected queries"): span names `gh-aw.*.agent` or kind `CLIENT`; `gen_ai.operation.name == "chat"`; `gen_ai.system`, `gen_ai.workflow.name`, `gen_ai.usage.total_tokens`, `gen_ai.usage.cache_creation.input_tokens`; the `gen_ai.client.token.usage` metric; parent-child joins on the agent span; status `OK` checks; cost calculations that add cache tokens to `gen_ai.usage.input_tokens`.

## Cross-References

- **Corroborates**: None directly. [docs-ghaw-open-telemetry-attributes.md](docs-ghaw-open-telemetry-attributes.md) Claim 4 agrees on the principle of using `gen_ai.*` naming for tooling compatibility.
- **Contradicts**: No filed contradiction. This is a temporal supersession, not a disagreement between sources. `docs-ghaw-open-telemetry-attributes.md` Claim 4 lists `gen_ai.system`, `gen_ai.usage.cache_creation.input_tokens` and `gen_ai.usage.total_tokens` as emitted attributes. This page says those names are no longer emitted by default. The older note should be read as describing the pre-change (compat) shape. No `contradiction` issue was filed because the older note describes an earlier release, not a competing position.
- **Extends**: [docs-ghaw-open-telemetry-attributes.md](docs-ghaw-open-telemetry-attributes.md) — adds the default change, the `gen_ai_compat` opt-out and the before/after mapping that note lacks.
- **Novel**: The `gen_ai_compat` bridge; the `input_tokens` semantics change that makes cache tokens double-count; the OK→UNSET status change; the re-parenting of the agent span; and the generic dual-shape query advice.

## Guide Impact

- **`guide/ref-github-agentic-workflows.md` — "Outcome and Cost Telemetry"**: If it names `gen_ai.system`, `gen_ai.usage.total_tokens` or `cache_creation` attributes, update them to the current names or add a note that these are the earlier shape. Add a warning that `gen_ai.usage.input_tokens` already includes cache tokens in the current default (Claim 6).
- **`guide/economics.md`**: If any cost formula sums input and cache tokens from OTel data, add the double-counting caveat and the missing `total_tokens` (Claim 5, 6).
- **`guide/verification.md`**: If success alerts are described using span status, note the `OK` → `UNSET` change (Claim 4).
- **General observability advice**: Add a short "telemetry schema migrations" caution: audit queries, use a temporary compat flag, match both shapes over long ranges and pick one name per record (Claims 8, 9).

## Extraction Notes

- The page was read in full from the raw HTML. WebFetch returned only a summary, so quotes were checked against the extracted page text. Navigation sidebar content was ignored.
- The page has no date, and the Prospector asked for a date check. The page text itself gives no date; the check above is inferential, based on the older attribute-reference note still showing the previous names. Treat the exact release as unconfirmed.
- The linked "GenAI migration map" in the gh-aw specification was not followed. The page's own table is the primary extraction.
- The YAML snippet's line breaks are reconstructed from flattened text.
