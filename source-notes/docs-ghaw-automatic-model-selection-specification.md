---
source_url: https://github.github.com/gh-aw/specs/automatic-model-selection-specification
source_type: docs
title: "GitHub Agentic Workflows: Automatic Model Selection Specification (v1.1.0 Draft)"
author: GitHub Agentic Workflows Team
date_published: 2026-11-30
date_extracted: 2026-12-01
last_checked: 2026-12-01
status: current
confidence_overall: emerging
issue: "#5031"
---

# GitHub Agentic Workflows: Automatic Model Selection Specification (v1.1.0 Draft)

> A normative, RFC 2119-style contract for how gh-aw picks a concrete model, wire endpoint, and reasoning effort per role (main agent, threat detection, sub-agent), splitting AWF-router "routed" selection from read-only "non-routed" tier-fallback selection (`POST /select-model`), with explicit precedence, fail-closed validation, and per-engine rules.

## Source Context

- **Type**: docs (formal specification in the gh-aw "Specs" section; page header reads Version 1.1.0, Status: Draft, Publication Date 2026-11-30. The Prospector triage comments say v1.0.0; the page itself is 1.1.0, whose change log adds Copilot SDK sub-agent rules, T-MAF-081 to 083.)
- **Author credibility**: First-party spec by the gh-aw team, written alongside the implementation (a Sync Notes table maps sections to source files and test suites, "Last verified: 2026-11-30"). It is a Draft: "It may be updated, replaced, or made obsolete at any time under the project's review process."
- **Scope**: Contracts for one tool (gh-aw + AWF firewall). Covers precedence, routed selection, the selector protocol, role rules, engine-specific notes (Copilot CLI/SDK, Claude, Codex, Pi), and conformance tests T-MAF-060..083. Does NOT cover alias grammar (Model Alias Format Spec), AWF router internals, or session serialization (Unified Agent Session Spec). These are implementation contracts, not general patterns; read them as a worked example of how a harness can govern model choice.

## Extracted Claims

### Claim 1: Router values are valid only for the main agent; sub-agents, threat detection, evals and other jobs must reject them.
- **Evidence**: Normative MUST in §6, cross-referencing Model Alias Format Spec §9.4.
- **Confidence**: emerging
- **Quote**: "Routed selection applies to the main agent only. Router values MUST be rejected for sub-agents, threat detection, evals, and other jobs"
- **Our assessment**: Sensible: the router classifies a whole-run task, so per-role re-routing would be incoherent. Sub-agents instead get a separate non-routed tier-fallback path (Claim 6). Draft spec for one tool.

### Claim 2: Precedence is evaluated per role against that role's effective model; concrete pins bypass automatic selection but cannot bypass an explicit `model: router`.
- **Evidence**: §5.1 rules 1-5 (authored `models[""]`, shadowed `models.auto`, compile-time auto→router normalization, concrete pins/runtime overrides, unshadowed automatic inputs).
- **Confidence**: emerging
- **Quote**: "A runtime model override may take precedence over implicit default routing, but MUST NOT bypass an explicit model: router."
- **Our assessment**: Notable design choice: the explicit/implicit distinction decides whether an override wins. Also "a pinned main model does not suppress an explicit auto sub-agent", so pin scope is per role, not per workflow.

### Claim 3: Implicit default routing needs AWF and apiProxy both at v0.29.21+, and `model-routing: false` disables it without changing model precedence.
- **Evidence**: §6.1 normative text.
- **Confidence**: emerging
- **Quote**: "Eligible workflows using GitHub Copilot inference route automatically when both AWF and apiProxy are v0.29.21+ and no model and no models[\"\"] entry are set."
- **Our assessment**: Routing is on by default for eligible workflows (no model set), so teams that need deterministic models must pin or opt out. Opt-out: "model-routing: false (in the workflow or a shared import) MUST disable implicit routing without selecting a model or changing model override precedence."

### Claim 4: Explicit `model: router` fails compilation rather than silently degrading when AWF or the model catalog is disabled.
- **Evidence**: §6.1.
- **Confidence**: emerging
- **Quote**: "disabling AWF or setting engine.model-catalog: false fails compilation rather than silently falling back to a compatibility path."
- **Our assessment**: Fail-closed for explicit intent versus silent fallback for implicit/authored `auto` ("ineligible workflows roll back to non-routed behavior"). A useful principle: explicit requests error, defaults degrade.

### Claim 5: When the router cannot choose, AWF falls back deterministically to the highest-tier eligible model and records why; a run fails only if no compatible model exists.
- **Evidence**: §6.2 Router fallback with `selection_source: "fallback"` and `fallback_reason` (`router_unavailable`, `no_route`).
- **Confidence**: emerging
- **Quote**: "AWF falls back deterministically to the highest-tier eligible model and records selection_source: \"fallback\" with the triggering fallback_reason"
- **Our assessment**: Fallback goes to the *highest* tier, which favors success over cost. Cost-sensitive teams should know a router outage biases spend upward. The spec does not bound the cost of that fallback.

### Claim 6: Non-routed selection is a read-only `POST /select-model` call that applies the same admission, endpoint, and effort constraints as router fallback, without invoking the router classifier.
- **Evidence**: §3 terminology and §7.1 request table (provider, endpoints, supported_efforts, optional candidate_models, allow_no_effort, effort_override, objective). The execution role is not part of the request body.
- **Confidence**: emerging
- **Quote**: "Read-only selection via AWF’s POST /select-model endpoint (AWF v0.29.22+) that applies the same admission, endpoint, and effort constraints as router fallback without invoking the router classifier."
- **Our assessment**: Tier-fallback means the "auto" result is deterministic ranking within constraints, not task-aware routing. The spec leaves unspecified which tier/model is chosen (that lives in AWF internals); only constraints and validation are normative here.

### Claim 7: Selector answers are untrusted and validated field by field; out-of-constraint answers are terminal failures, with no wildcard guessing.
- **Evidence**: §7.2 lists nine checks (wire model ID charset/length, endpoint, provider, candidate pattern, effort vocabulary, effort_override match, allow_no_effort, supported_efforts). Failure causes `catalog_unavailable`, `unsupported_endpoint`, `no_eligible_candidate`; conformance T-MAF-065 and T-MAF-080.
- **Confidence**: emerging
- **Quote**: "Terminal failures: no_eligible_candidate, catalog_unavailable, HTTP or transport errors, and out-of-constraint selector answers are terminal. The harness MUST fail before launch and MUST NOT fall back to wildcard alias guessing."
- **Our assessment**: Strong example of treating a model-selecting service as an untrusted component: validate, fail before launch, record a failed provenance record. Only `unsupported_provider` yields a compatibility fallback.

### Claim 8: Sub-agents with no model declaration inherit the parent's resolved model and make zero selector calls; the name `main` is reserved.
- **Evidence**: §8.3; tests T-MAF-063, T-MAF-067, T-MAF-076.
- **Confidence**: emerging
- **Quote**: "A sub-agent with no model declaration (or Claude/Codex explicit inherit) inherits the resolved parent model and MUST make zero POST /select-model calls."
- **Our assessment**: Matches `docs-ghaw-inline-sub-agents` Claim 4 ("model (defaulting to parent's model)") and adds the mechanics: selection happens only for explicit unshadowed `auto` sub-agents. Cost-neutral by default.

### Claim 9: During threat detection, automatic selection applies only for an explicit or inherited unshadowed `auto` detector model; an empty detector model keeps the lightweight built-in default.
- **Evidence**: §8.2; also §5.1 rule 1 (`models[""]` suppresses implicit routing "in every phase (including threat detection)").
- **Confidence**: emerging
- **Quote**: "An empty or omitted detector model retains the lightweight built-in detection default (Model Alias Format Specification §9.2) and MUST NOT invoke POST /select-model solely because detection is running."
- **Our assessment**: Detection model choice is deliberately decoupled from main-agent routing. The spec does not say how strong the "lightweight default" is; the security implication (a small detector model) is only implied.

### Claim 10: Shadowing: authoring `models.auto` (or `models[""]`) changes which path runs, but restating the built-in list does not shadow at runtime.
- **Evidence**: §3 "Shadowed auto" and §5.1 rule 2.
- **Confidence**: emerging
- **Quote**: "Restating the identical built-in models.auto list does not shadow runtime selection because unchanged built-in entries are omitted from the runtime alias overlay."
- **Our assessment**: A subtle compile-time/runtime asymmetry (any authored `models.auto` suppresses the compile-time rewrite, but only a *differing* list shadows at runtime) that practitioners could trip on. Worth a troubleshooting note.

### Claim 11: Engine capabilities live in one shared data file that both the compiler and the runtime read, and workflow/runtime inputs may only narrow it.
- **Evidence**: §4 table (copilot: /responses, /chat/completions; claude: /v1/messages, `claude-*`, no `none`/`minimal` effort; codex: /responses; pi: all three endpoints, `max` needs >= 1.3.0) and §4.3.
- **Confidence**: emerging
- **Quote**: "Both the compiler (pkg/workflow/model_routing_endpoints.go) and runtime harnesses (actions/setup/js/awf_model_routing.cjs) MUST read static defaults from this table rather than maintaining separate copies."
- **Our assessment**: Single-source-of-truth for capabilities, byte-synced at build time, avoids compile/run drift. Practical pattern for harness builders supporting multiple engines.

### Claim 12: Engine quirks produce engine-specific effort rules, e.g. Codex sub-agents must always send an explicit effort, and Copilot CLI cannot set a separate sub-agent effort.
- **Evidence**: §9.1-9.4.
- **Confidence**: emerging
- **Quote**: "workflow-declared Codex sub-agents MUST send allow_no_effort: false, because omitting model_reasoning_effort in a TOML role can inherit the parent or spawn-default effort."
- **Our assessment**: Illustrates that "model selection" really means (model, endpoint, effort) tuples and that inheritance behavior differs per harness. Related: Copilot CLI "cannot set a separate effort in a generated sub-agent definition", so selection is constrained to the session effort. Claude honors `CLAUDE_CODE_EFFORT_LEVEL` over per-agent effort; Pi shares one gateway entry per model ID across consumers and retries within advertised alternatives on conflict.

### Claim 13: Every selection outcome is recorded as provenance (`model.resolution`), written only after the choice is successfully applied.
- **Evidence**: §7.3, §8.3; T-MAF-062, T-MAF-070.
- **Confidence**: emerging
- **Quote**: "Sub-agent harnesses MUST defer publishing the resolved record until applying or staging the child definition succeeds."
- **Our assessment**: Auditable model choice (configured vs resolved model, tier, effort, `selection_source`) supports cost governance. Links to the session-format spec (`docs-ghaw-unified-agent-session-specification`, Claim 6, on `aw_session.jsonl`).

## Concrete Artifacts

```
Engine capability table (§4.2, spec text, condensed)
engine  endpoints                                  candidate_models  supported_efforts                        gates
copilot /responses, /chat/completions              (none)            none..max (7 values)                     (none)
claude  /v1/messages                               claude-*          low, medium, high, xhigh, max            (none)
codex   /responses                                 (none)            none..max                                (none)
pi      /v1/messages, /responses, /chat/completions (none)           none..max                                max requires >= 1.3.0; none maps to off
```

```
Selector request fields (§7.1): provider, endpoints, supported_efforts (required);
candidate_models, allow_no_effort, effort_override, objective (optional).
"The execution role (main, detection, or sub-agent name) is NOT a field in the AWF request body."
```

```
Failure causes recorded in a failed model.resolution (selection_source: "tier_fallback", §7.2):
  catalog_unavailable   - HTTP/network errors, malformed payloads, invalid wire model IDs, provider mismatch, non-canonical values
  unsupported_endpoint  - canonical endpoint outside the requested endpoints
  no_eligible_candidate - AWF no_eligible_candidate, or model/effort violating request constraints
Router fallback (§6.2): selection_source: "fallback" with fallback_reason router_unavailable | no_route
```

```
Selector effort vocabulary (§3/§4.1): none, minimal, low, medium, high, xhigh, max
Compile-time alias ?effort= values: low, medium, high
Version gates: router fallback AWF+apiProxy v0.29.21+; apiProxy.routing.supportedEfforts and POST /select-model v0.29.22+; Claude Code 2.1.257+ per-agent effort
```

## Cross-References

- **Corroborates**: `docs-ghaw-inline-sub-agents` Claim 3 (sub-agents always run in the parent's engine) and Claim 4 (sub-agent `model` defaults to the parent's). This spec formalizes inheritance with zero selector calls.
- **Contradicts**: None found. No existing note takes an opposing position on router/selector precedence, so no contradiction issue was filed.
- **Extends**: `docs-ghaw-awf-reflect-reference` (Claim 1: `GET /reflect` endpoint; Claim 2: runtime capabilities including provider/model selection). This spec adds the `/reflect` `model_selector` advertisement, `POST /select-model`, and constraint validation. `docs-ghaw-threat-detection` (Claim 8: the detection `engine` field) gains the model-selection boundary for detection. `docs-ghaw-unified-agent-session-specification` Claim 6 (`aw_session.jsonl`) is where `model.resolution` events are projected. `docs-ghaw-engines-reference` and `docs-ghaw-cost-management` cover engine choice and cost controls but not automatic selection.
- **Related, different system**: `docs-github-copilot-cli-auto-model-selection-task-based-routing` and the other `docs-github-copilot-*-auto-model-selection` notes describe Copilot-product-side auto selection; do not conflate. gh-aw's routing builds on Copilot inference but is configured and validated by gh-aw/AWF. `blog-cursor-router-model-classifier` is a conceptually similar router-classifier approach in a different product.
- **Novel**: The precedence ladder (per-role pins vs explicit router vs implicit routing), the fail-closed selector answer validation with named failure causes, the single shared capability table, deterministic highest-tier router fallback, and the per-engine effort/inheritance quirks.

## Guide Impact

- **Chapter 02 (harness engineering)**: Add the spec as a worked example of governing model choice in a harness: (a) treat model, endpoint, and effort as one tuple with a shared capability table; (b) validate any model-selecting service's answer and fail before launch (Claim 7); (c) sub-agents inherit the parent model unless they explicitly opt into automatic selection (Claim 8). Present as a Draft single-tool contract, not a stable standard.
- **Chapter 05 (team adoption/cost governance)**: Note that in gh-aw routing is implicit by default for eligible workflows and fallback goes to the highest tier (Claims 3, 5), so teams wanting predictable spend should pin models or set `model-routing: false`; recorded provenance (Claim 13) enables auditing configured vs resolved model.
- **Chapter 06 (security)**: Threat detection has its own model default and is excluded from router selection (Claims 1, 9). Only a minor note; the spec does not argue detector model strength.

## Extraction Notes

- Read the whole page (all 13 sections, §10 test IDs, and the migrated change log). Followed no sub-pages: the Model Alias Format Spec, AWF config spec and Model Routing Reference are referenced but were out of scope for this single-page spec note, so some behavior (alias grammar, tier tables) is only referenced.
- The Prospector comments cite v1.0.0 and §9.4 for the Pi/alias rule; the page is v1.1.0, and "Model Alias Format Specification §9.4" is the cross-reference for the router-rejection rule (spec §6). Triage suggested claim 3 on §8.2 and claim 2 on §8.3; both verified.
- All quotes were copied from the fetched page text. Grades are `emerging` because it is a Draft spec from the implementers with no outcome data, rather than independent evidence.
