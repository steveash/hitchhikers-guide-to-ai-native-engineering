---
source_url: https://github.github.com/gh-aw/specs/lsp-integration-specification
source_type: docs
title: "GitHub Agentic Workflows: LSP Integration Specification (v2.0.0)"
author: GitHub Agentic Workflows maintainers (GitHub Next / Microsoft Research)
date_published: null
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: emerging
issue: "#5385"
---

# GitHub Agentic Workflows: LSP Integration Specification (v2.0.0)

> A normative (but "Experimental draft") spec for exposing LSP-backed symbol queries and guarded, transactional refactorings (rename/move/extract) to an agent, plus non-attested structural-diff evidence — a worked example of bounded snapshots, validate-whole-edit-before-apply, and no text-rewrite fallback.

## Source Context

- **Type**: docs (RFC 2119-style spec page, version 2.0.0, status "Experimental draft", "Editors: GitHub Agentic Workflows maintainers")
- **Author credibility**: First-party spec for the gh-aw product, written against its own implementation (it cites repo test files per requirement, T-LSP-001..005). It is an implementation spec, not independent evidence that the design works; no outcome metrics are reported.
- **Scope**: Three independent LSP "consumers" — native Copilot LSP, a symbol/refactoring MCP server, and offline structural diff analysis. Covers config schema, provisioning, MCP tool contract, refactor safety, structural evidence trust model. Does not cover: effectiveness for agent task success, non-GH-AW harnesses.
- **Correction to triage figures**: The Prospector comment cites a 50k-entries/2k-sources/1 MiB/8 MiB bound. In the spec that is the *live-source capture before refactoring* (R3). The *pre-agent MCP snapshot* (M2) is 2,000 files, 128 KiB/file, 8 MiB, 15 s enumeration deadline.

## Extracted Claims

### Claim 1: The MCP symbol index is built from a bounded pre-agent snapshot of Git-indexed worktree files, with hard caps and credential screening
- **Evidence**: Normative requirement M2 with specific numbers.
- **Confidence**: emerging
- **Quote**: "Files that are not valid UTF-8, contain NUL, match credential screening, or exceed 128 KiB MUST be omitted. Capture is capped at 2,000 files and 8 MiB of serialized snapshot data, with a 15-second enumeration deadline and a one-minute capture step timeout."
- **Our assessment**: A concrete template for sizing agent-visible code indexes. Note the spec's own caveat that "Filtering is not a secrecy guarantee: names, paths, and locations are deliberately returned to the agent". Also note a trade-off: capture failure "can fail the step; there is no best-effort activation guarantee for MCP".

### Claim 2: Refactors validate the entire WorkspaceEdit before any write
- **Evidence**: Requirement R3 enumerating validated properties.
- **Confidence**: emerging
- **Quote**: "Before applying any edit it MUST validate the entire WorkspaceEdit: canonical local file URIs, enabled source paths within the primary checkout, protected paths, UTF-16 ranges, text encoding, document versions, source bytes/metadata, duplicate documents, and overlapping edits."
- **Our assessment**: Generalizable: treat a tool-produced multi-file edit as a transaction and reject it wholesale. R3 also rejects symlinks, hard links, hidden/dependency components and non-regular files.

### Claim 3: Unsupported refactorings return `not_supported`; there is no text-rewriting fallback
- **Evidence**: R1/R2, plus a per-language support table showing many `not_supported` cells (e.g., Pyright: move and extract; yaml-language-server: all three).
- **Confidence**: emerging
- **Quote**: "Unsupported operations MUST NOT have text-rewriting fallbacks."
- **Our assessment**: Strong design choice: the tool refuses rather than approximating, and the agent is told to fall back to normal edit tools. R6: "Agent instructions SHOULD prefer semantic refactoring for supported operations and use existing editing tools when not_supported is returned." This means the fallback is the agent's, under existing editing guardrails, not the tool's.

### Claim 4: Application is staged and transactional with rollback, but explicitly not atomic or crash-safe
- **Evidence**: R4.
- **Confidence**: emerging
- **Quote**: "Any validation/staging error MUST leave sources unchanged."
- **Our assessment**: Honest about limits: "Filesystem-wide atomic visibility, exclusion of concurrent writers, and crash/runner-loss recovery are not guaranteed; agents MUST NOT continue editing after a reported rollback failure."

### Claim 5: Mutation is opt-in, independent of the general edit tool, and conservatively disabled under filesystem policy
- **Evidence**: R5 and config defaults C1.
- **Confidence**: emerging
- **Quote**: "Defaults are mcp: false, refactor: false, and structural diffs disabled."
- **Our assessment**: Mutating tool advertised only when permitted (M4: "It MUST advertise refactor only when mutations are permitted under R5"), annotated `destructiveHint: true`, `idempotentHint: false`. R5 also disables mutation when an agent filesystem policy is configured or Cloud Hypervisor is used — fail-closed.

### Claim 6: Refactoring mutates the real worktree but does not grant remote write authority
- **Evidence**: R6.
- **Confidence**: emerging
- **Quote**: "It MUST NOT authorize remote repository writes or bypass safe-output publication policies."
- **Our assessment**: Keeps the existing patch generation / protected-file / safe-outputs pipeline as the control point; local mutation and publication remain separate privileges.

### Claim 7: The symbol MCP runs in a network-less, read-only, non-root container and never executes repository code
- **Evidence**: M3 details (no network, read-only root, gopls with `GOPROXY=off`, YAML schema fetch disabled, Roslyn project loading disabled, rust-analyzer with no build scripts/proc macros).
- **Confidence**: emerging
- **Quote**: "The pinned container runs non-root, with networking disabled, a read-only root and read-only snapshot, runtime scripts, and tool mounts."
- **Our assessment**: Language servers normally execute build tooling (Gradle, cargo, go list); this spec shows the cost of making them safe: synthetic projects, no dependency resolution ("dependencies outside the checkout are not resolved"). Reduced fidelity is the explicit price.

### Claim 8: Symbol IDs are opaque, random, session-scoped handles and are explicitly not authorization tokens
- **Evidence**: M5.
- **Confidence**: emerging
- **Quote**: "IDs are not stable across sessions, do not encode symbol identity, and are not authorization tokens."
- **Our assessment**: Also: stale IDs produce a tool error ("Unknown or stale symbol ID; call list_symbols or find_symbol again"), and snapshot IDs can have stale ranges after live edits while workspace queries see live state.

### Claim 9: Failures and limits surface as explicit tool errors, never silent empty success
- **Evidence**: M4, M6, query budgets (40 s deadline, 128 queries/session, 32 indexing attempts/backend, 500 results capped, pages of 50).
- **Confidence**: emerging
- **Quote**: "Unsupported operations MUST return a tool error, not empty success"
- **Our assessment**: Important for agent reliability: an empty result an agent trusts is worse than an error. Also: "An absent path or exhausted indexing budget is an error, not an empty successful page."

### Claim 10: Structural-diff evidence is non-attested and separated from the agent's trust and permissions
- **Evidence**: §1, S4, S5.
- **Confidence**: emerging
- **Quote**: "Structural evidence is an observation about captured worktree state and available LSP responses, not an attestation of authorship, behavior, or semantic equivalence."
- **Our assessment**: The caveat the triage asked us to preserve. S5: provenance `attested: false`; "The evidence MUST NOT authorize safe outputs or change the agent's context or permissions."

### Claim 11: Structural analysis runs in a separate job and discards agent-supplied claims
- **Evidence**: S2, S4.
- **Confidence**: emerging
- **Quote**: "Conclusion MUST discard agent-supplied sdiff.* claims and the legacy structural_diff.* prefix."
- **Our assessment**: A trust-boundary pattern: evidence about the agent's work is produced by a job that never mounts the checkout and cannot be spoofed by the agent. Intake is bounded (128 KiB, 64 observations, 384 retained edits) and a rejected report yields only an unavailable coverage record.

### Claim 12: Absence of evidence is not evidence of absence
- **Evidence**: S1 ("Capture and transfer are best effort"), S4.
- **Confidence**: emerging
- **Quote**: "Absence of observations alone does not establish absence of changes."
- **Our assessment**: Consistent with the "absence is not zero" principle in the UAS spec note; text-only edits "MUST NOT contribute to a structural group", and C# reports are inherently partial (Roslyn semantic tokens unsupported for miscellaneous files).

### Claim 13: The spec itself disclaims what its formal model and tests prove
- **Evidence**: Appendix B (TypeSpec projection + bounded TLA+ model) and §2.
- **Confidence**: emerging
- **Quote**: "An exhausted finite exploration is not proof of the implementation."
- **Our assessment**: Unusually candid; §2 also says a conformance claim "MUST NOT treat the TypeSpec compiler or a bounded model check as a runtime conformance test". The language-support table is derived from "Source inspection", which "is not a live conformance test".

## Concrete Artifacts

Frontmatter example (Appendix A):

```yaml
---
engine: claude
tools:
  lsp:
    languages: [typescript, javascript]
    agent: false
    mcp: true
---
```
Source commentary: "It gets no source mutations, native LSP, or structural evidence from this declaration. Add refactor: true under lsp to opt in to guarded source mutations."

Failed-lookup exchange (Appendix A), reconstructed from the page's JSON:

```json
{"jsonrpc":"2.0","id":9,"result":{"isError":true,"content":[{"type":"text","text":"Unknown or stale symbol ID; call list_symbols or find_symbol again"}]}}
```

Tool surface (M4/R1): navigation tools `list_symbols`, `get_symbol`, `find_symbol`, `find_references` (readOnlyHint: true); mutation tool `refactor` with exactly `rename` / `move` / `extract` (kind: function, method, variable, constant).

Key limits table (from the spec):

| Limit | Value | Req |
|---|---|---|
| MCP snapshot files / bytes / per-file | 2,000 / 8 MiB / 128 KiB | M2 |
| Live-source capture before refactor | 50,000 dir entries, 2,000 sources, 1 MiB/source, 8 MiB | R3 |
| Workspace query | 40 s deadline, 128 queries/session, 500 results, pages of 50 | M4 |
| Structural capture | 256 KiB/file side, 10,000 files, 32 MiB; transfer 64 files / 4 MiB | S1 |
| Structural report intake | 128 KiB, 64 observations, 384 edits, 64 groups | S4 |
| Raw snapshot artifact retention | one day | S6 |

## Cross-References

- **Corroborates**: `docs-ghaw-unified-agent-session-specification.md` — same "absence is not zero" / evidence-not-success posture (cited by section theme, not claim number); `docs-ghaw-safe-outputs-specification.md` — local mutation does not bypass publication policy (R6).
- **Contradicts**: None found; no contradiction issue filed.
- **Extends**: `docs-ghaw-guides-serena.md` (Serena is the practitioner-facing LSP/MCP route in the same product; this spec defines the first-party, sandboxed alternative with refactoring); `docs-ghaw-sandbox-reference.md` and `docs-ghaw-threat-detection.md` for the isolation context.
- **Novel**: Transactional whole-WorkspaceEdit validation; the "no text-rewrite fallback" rule; non-attested structural-diff evidence with spoof-discarding intake; explicit per-language refactor support matrix. Background-only related: `blog-jetbrains-netflix-ide-intelligence-agents.md`, `blog-sourcegraph-dorfman-file-picker-symbol-ranking.md`.

## Guide Impact

- **Chapter ref-github-agentic-workflows**: Add an LSP integration entry: three independent consumers (`tools.lsp.agent|mcp|refactor|structural-diffs`), defaults off for mcp/refactor/structural diffs, experimental v2.0.0.
- **Chapter guardrails**: Add as a worked example of guarding a mutating tool: opt-in, whole-edit validation, staged apply with rollback, fail-closed under filesystem policy, `not_supported` instead of fallback.
- **Chapter context**: Cite the bounded-snapshot + paged symbol query design (50/page, 500 cap, explicit errors) as a pattern for giving agents symbol-level code navigation without dumping files.
- **Chapter verification / security (optional)**: Preserve the caveat that structural-diff evidence is "not an attestation of authorship, behavior, or semantic equivalence" and must not widen permissions.

## Extraction Notes

- Fetched the page HTML directly and read the full text (all §1–9 and appendices). The WebFetch summarizer would not reproduce the text, so all quotes were copied from the raw page text. No sub-pages followed; the spec links mostly to repo files.
- The triage summary's numeric bounds conflate M2 and R3; corrected above.
- Spec is a draft; claims describe intended/implemented design, not measured outcomes, so confidence is capped at "emerging".
