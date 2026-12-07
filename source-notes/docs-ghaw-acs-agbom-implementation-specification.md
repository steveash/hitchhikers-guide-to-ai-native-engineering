---
source_url: https://github.github.com/gh-aw/specs/acs-agbom-implementation-specification
source_type: docs
title: "GitHub Agentic Workflows: ACS AgBOM Implementation Specification (v0.2.0, Working Draft)"
author: GitHub Agentic Workflows Team (GitHub)
date_published: 2026-12-06
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: emerging
issue: "#5384"
---

# GitHub Agentic Workflows: ACS AgBOM Implementation Specification (v0.2.0, Working Draft)

> A working-draft spec for exporting an audited agent run as an OWASP ACS "AgBOM" that keeps *declared*, *available*, and *recorded-as-used* capabilities as independent facts, binds the inventory to a verified session checkpoint and a historical SBOM, and forbids reading absence from the graph as proof of absence.

## Source Context

- **Type**: docs (formal specification in gh-aw `specs/`, RFC 2119 language, test IDs T-AGB-001..010). Version 0.2.0, draft date 2026-12-06.
- **Author credibility**: First-party (GH-AW team). Claims about what the gh-aw exporter does are authoritative; the spec itself disclaims standing: "It is not a W3C or OWASP publication, endorsement, or conformance certification." It is not evidence the behaviour has shipped to all users (it references PRs #84935 and #84858 and Go tests in the repo).
- **Scope**: Export artifact `run.obom.agbom.json`, UAS checkpoint verification, execution provenance and SBOM binding, component graph and per-category evidence limits, three digests, privacy/failure rules, compliance tests. Does NOT implement the ACS protocol (Guardian, JSON-RPC hooks, `agbom/snapshot`, `agbom/changed`, audit chain) or claim any ACS conformance level.

## Extracted Claims

### Claim 1: An agent inventory must separate what was declared, what was available, and what was recorded as used
- **Evidence**: §1 framing; §5.1 requires `declared` and `available` to be independent booleans and `usage.used`/`observed` to be separate ID lists; test T-AGB-006 (two tools available, one called, then a changed list: unused tool stays available, not used).
- **Confidence**: emerging (first-party draft with tests; no external adoption evidence)
- **Quote**: "It distinguishes what was declared, what was available, and what was recorded as used. For example, a gateway tool can appear in inventory even when no call to that tool occurred."
- **Our assessment**: The most reusable idea. Capability-at-risk (what a prompt-injected agent *could* have touched) is a different question from audit-of-actions, and most agent logs only answer the second. Buy it.

### Claim 2: Absence from the graph is never proof of absence, and a conforming export is expected to be incomplete
- **Evidence**: §5.2 requires `x-gh-aw.completeness: "incomplete"` with sorted missing reasons; §2 says partial evidence "is an expected output"; Appendix A example lists reasons such as "native tool availability may be incomplete; engine metadata varies".
- **Confidence**: emerging
- **Quote**: "Consumers MUST NOT treat absence from the graph, usage lists, or change lists as proof of absence during execution."
- **Our assessment**: Honest and important: an inventory that implies completeness is worse than none. Also: a false `available` flag "means no positive availability was recorded", not confirmed unavailability. Same principle as UAS "absence is not zero".

### Claim 3: Export must verify the finalized session's original bytes, and a bad checkpoint fails the export rather than degrading to "unverified"
- **Evidence**: §3.2 table: valid checkpoint → `verified` + four fields copied; checkpoint absent → `unverified`; invalid → fail, and "A stale run.obom.agbom.json MUST NOT stand for the failed export." Input caps 64 MiB/file, 10 MiB/record; symlinks rejected. Test T-AGB-003 mutates bytes/count/version/framing.
- **Confidence**: emerging
- **Quote**: "Fail the export, rather than downgrading to \"unverified\" or trying another copy."
- **Our assessment**: Distinguishing "no evidence" (soft) from "evidence present but wrong" (hard) is a sound tamper-handling design. Appendix B reinforces it: "do not strip the checkpoint to get unverified output".

### Claim 4: A checkpoint reference does not verify a separately supplied artifact; consumers must re-verify raw bytes
- **Evidence**: §3.2 consumer rules; T-AGB-003 "Independently verify against the raw UAS, not a parsed array."
- **Confidence**: emerging
- **Quote**: "A consumer MUST NOT infer byte verification of a separately supplied UAS from the reference alone."
- **Our assessment**: Good guard against "verified" labels being trusted transitively.

### Claim 5: Provenance fields come only from authorized historical evidence; mutable refs, PR head SHAs, and current checkout are forbidden substitutes
- **Evidence**: §4.2; T-AGB-004 (foreign run, conflicting workflow claims, only `head_sha`). Unavailable fields are omitted, not invented (§4.1).
- **Confidence**: emerging
- **Quote**: "The producer MUST NOT substitute a PR head_sha, a generic run SHA, the current checkout, or today’s resolution of a mutable branch or tag."
- **Our assessment**: Audit-after-the-fact is only meaningful if it binds to what actually ran. The resulting `workflow_source` label is candid: "runner-reported workflow SHA; not independent cryptographic attestation".

### Claim 6: Missing companion SBOM is regenerated only from the bound lock bytes; authorization denial is never retried or treated as "missing"
- **Evidence**: §4.2: 404 or failed binding → regenerate from fetched lock; 401/403 → no retry with other credentials; old companion removed before attempting new binding; T-AGB-005.
- **Confidence**: emerging
- **Quote**: "The producer MUST NOT retry an authorization denial with other credentials or treat it as a missing companion."
- **Our assessment**: Subtle, valuable: credential-fallback on denial is a classic privilege-widening bug in automation. Also "Consumers MUST NOT infer a binding just because a file exists alongside the AgBOM."

### Claim 7: Three digests answer three different questions (byte integrity, document integrity, inventory identity), and the inventory digest is deliberately not a configuration hash
- **Evidence**: §6 table; seal order is one-way: UAS → inventory digest → `agbom_hash` last; JCS (RFC 8785); null (not `[]`) for empty selections; T-AGB-009 (changing only usage/execution changes only document hash).
- **Confidence**: emerging
- **Quote**: "Equal inventory digests do not establish equal usage, evidence completeness, or execution."
- **Our assessment**: Clear separation helps reviewers know what a matching hash does and doesn't prove. Caveat in spec: later evidence can change merged fields of a selected component and so the inventory digest.

### Claim 8: Components are merged by (kind, owner, name) with deterministic IDs; different owner/alias yields a different ID
- **Evidence**: §5.1: ID `gh-aw:<kind>:<digest>` over SHA-256 of JCS of `{kind, owner, name}`; origin/source_id priority table (available → `tool_output`/`runtime-discovery`; declared → `system`/`workflow-configuration`; else observed-only).
- **Confidence**: emerging
- **Quote**: "consumers MUST NOT assume a provider-less declaration and a provider-qualified observation refer to the same component."
- **Our assessment**: Honest about identity-resolution limits. Origin labels "describe evidence origin, not authenticated identity or trust".

### Claim 9: Gateway discovery is a startup snapshot; native tool-list differences are reported as deltas and never evict earlier availability
- **Evidence**: §5.3: derived from post-init MCP `tools/list`; `nextCursor` means partial and is not followed; no tool-list-change subscription; consecutive `availableTools` compared per engine; deltas are labels not component IDs; T-AGB-007.
- **Confidence**: emerging
- **Quote**: "This snapshot does not subscribe to tool-list changes and does not produce MCP availability deltas."
- **Our assessment**: A concrete limitation: dynamic MCP tool changes mid-run are invisible. Relevant to tool-poisoning/rug-pull threat models.

### Claim 10: Evidence is projected by allowlist — secrets, prompts, transcripts, tool schemas, skill bodies and memory contents are excluded; endpoints reduced to scheme+host
- **Evidence**: §7; T-AGB-008 (secrets in endpoint URLs, prompts, tool payloads, false-source events). Also warns identifier checks "are not general secret detection".
- **Confidence**: emerging
- **Quote**: "The producer MUST project allowlisted evidence fields, not copy raw records or configuration objects."
- **Our assessment**: Allowlist-over-denylist is right for an artifact meant to be shared with auditors. Matches UAS redaction layering (see cross-refs).

### Claim 11: Document hash, checkpoint, and SBOM binding all detect change but none authenticates the producer
- **Evidence**: Appendix C.
- **Confidence**: settled (inherent property of unsigned self-consistent hashes)
- **Quote**: "Neither the checkpoint, a document hash, an inventory digest, nor the historical SBOM binding authenticates the producer."
- **Our assessment**: Important limit: whoever can rewrite both evidence and checkpoint can forge a consistent export; deletion of the whole checkpoint can look like an old artifact. Pair with signed attestations where authenticity matters.

### Claim 12: Skills, agent peers, and models are always "partial" components with current evidence
- **Evidence**: §5.2 table: skill SKILL.md digest "is not the ACS digest of the complete loadable artifact"; a local subagent start "does not establish an A2A endpoint, protocol version, or Agent Card"; model aliases "are neither immutable weights nor model versions".
- **Confidence**: emerging
- **Quote**: "Always partial with current evidence."
- **Our assessment**: Notable: model identity is only an alias, so an AgBOM cannot currently pin model version — a real gap for reproducibility claims.

### Claim 13: Model-checking the publish ordering is suggested but not done
- **Evidence**: Appendix D proposes TLA+ invariants (InvalidNeverPublishes, VerifiedReferencesOriginal, CompanionReferenceRequiresBinding, SealFollowsProjection).
- **Confidence**: anecdotal
- **Quote**: "This is a model suggestion, not an ACS protocol model or a completed model-checking result."
- **Our assessment**: Interesting idea but explicitly unrealized.

## Concrete Artifacts

Digest table (§6, condensed; attribution: GH-AW ACS AgBOM spec):

```
execution.uas_checkpoint.digest  -> SHA-256 of original uncompressed UAS prefix before checkpoint line
agbom_hash                       -> RFC 8785 JCS of whole AgBOM minus top-level agbom_hash
x-gh-aw.inventory_sha256         -> JCS of {projection_version:1, agent, components, partial_components}
```

Example minimal export (Appendix A, verbatim excerpt):

```json
{
  "agbom_hash": "118e260d5012aa4ef1669890b244d820a643ef267d5d46097fa78a1b8749ce0d",
  "agbom_version": "0.1.0",
  "agent": { "agent_id": "gh-aw" },
  "components": [],
  "generated_at": "2026-12-05T12:00:00Z",
  "x-gh-aw": {
    "completeness": "incomplete",
    "execution": { "run_id": "42", "uas_integrity": "unverified" },
    "inventory_changes": null,
    "missing": [ "session_id unavailable", "unified session evidence unavailable" ],
    "usage": {}
  }
}
```

Origin priority (§5.1): available → `tool_output`/`runtime-discovery`; otherwise declared → `system`/`workflow-configuration`; neither → `tool_output`/`unified-session-observation`.

Test command (§8):

```
go test ./pkg/bom ./pkg/cli ./pkg/workflow -run 'AgBOM|CanonicalizeJSON|AuditBOM|SBOM' -count=1
```

## Cross-References

- **Corroborates**: `docs-ghaw-unified-agent-session-specification.md` Claim 2 (absence is not zero — same "never fabricate" stance, here applied to identities/versions/digests) and Claim 8 (full-fidelity trace separated from redacting publication layer — mirrored by §7 allowlist projection). `docs-ghaw-ssdf-mapping-specification.md` Claim 9 (agentic SBOM/OBOM exists but is opt-in, incomplete, runner telemetry unverified) — this spec is the concrete export contract behind that; Claim 8 (G-001, no signed provenance) — Appendix C confirms hashes here are not attestation.
- **Contradicts**: None found; no contradiction issue filed.
- **Extends**: `docs-ghaw-unified-agent-session-specification.md` (consumes its finalized checkpoint; verification rules live there); `docs-ghaw-audit-reference.md` (the `gh aw audit` full-run scope produces this artifact; job/step/grouped audits do not). `docs-ghaw-ssdf-mapping-specification.md` Claim 7 (G-005, no enforced org allowlist of engines/models/MCP servers): an AgBOM gives the evidence, not enforcement.
- **Novel**: declared/available/used triad as first-class inventory; fail-closed on invalid checkpoint vs soft "unverified"; one-way digest ordering with a non-config-hash inventory digest; no-credential-retry on denied historical fetch; explicit "incomplete is conforming" semantics.

## Guide Impact

- **Chapter guardrails.md**: Add the declared/available/used distinction when discussing audit trails: log what the agent *could* reach (tool lists, MCP servers) alongside what it called. Cite this spec as a draft example.
- **Chapter security.md**: Add guidance that integrity hashes (checkpoint, document hash, SBOM binding) detect change but do not authenticate the producer (Appendix C), and that "invalid evidence → fail" beats "downgrade to unverified". Note MCP tool-list changes mid-run are not captured by startup snapshots.
- **Chapter ref-github-agentic-workflows.md**: Add an AgBOM entry: artifact `run.obom.agbom.json`, produced only for full-run audits, native ACS format (not CycloneDX), labelled working draft v0.2.0 and not confirmed as universally shipped.

## Extraction Notes

- Page fetched via curl and HTML-stripped to read all sections (§1–§11, Appendices A–D); the WebFetch summariser would not return verbatim text, so quotes were taken from the stripped text. No sub-pages followed; PR numbers (#84935, #84858) were not checked.
- Spec text states profile version 0.1.0 in §2 ("The profile version (0.1.0)") while the document is v0.2.0 — an internal version-label inconsistency, likely stale prose.
- Quote in Claim 3 begins at the table cell text "Fail the export, rather than downgrading…" (capitalised as in the table).
