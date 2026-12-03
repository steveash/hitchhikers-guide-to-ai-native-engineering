---
source_url: https://github.github.com/gh-aw/specs/ssdf-mapping-specification
source_type: docs
title: "GitHub Agentic Workflows: SSDF Mapping Specification (v1.2.1, Working Draft)"
author: GitHub Agentic Workflows Team (GitHub Next / Microsoft Research)
date_published: 2026-12-02
date_extracted: 2026-12-03
last_checked: 2026-12-03
status: current
confidence_overall: emerging
issue: "#5073"
---

# GitHub Agentic Workflows: SSDF Mapping Specification (v1.2.1, Working Draft)

> A vendor self-assessment mapping all 42 NIST SP 800-218 (SSDF v1.1) tasks to gh-aw features, with four coverage classes (Enforced/Supported/Evidence/Organizational), a 12-entry gap register of what gh-aw does NOT cover, and a three-level deployment profile.

## Source Context

- **Type**: docs (first-party working-draft specification, RFC 2119 style; v1.2.1, published 2026-12-02)
- **Author credibility**: Written by the gh-aw product team. Authoritative about what gh-aw does, but it is a self-assessment, not independent validation. Feature descriptions defer to the gh-aw reference pages where they diverge.
- **Scope**: All 19 practices / 42 tasks of SSDF v1.1. Excludes gh-aw's own internal development practices, GitHub platform controls (branch protection, rulesets, CODEOWNERS, secret scanning, attestations), legal attestation, and other SSDF revisions. Sections 4, 9, 10 and Appendix B are normative; mapping tables are informative.

## Extracted Claims

### Claim 1: Using gh-aw does not by itself establish SSDF conformance or satisfy an attestation
- **Evidence**: Explicit disclaimer in the spec's status section; reinforced in Section 9.4 (claims must not describe Evidence/Supported entries as enforced).
- **Confidence**: settled (as a statement of the vendor's position)
- **Quote**: "Using gh-aw does not by itself establish SSDF conformance or satisfy any attestation (for example, the CISA Secure Software Development Attestation Form)."
- **Our assessment**: Buy it. Important framing for Ch06: tool features are inputs to a compliance argument, not the argument.

### Claim 2: Four coverage classes distinguish blocking controls from optional features, records, and pure process
- **Evidence**: Section 4.2 definitions; Appendix C counts: Enforced 8, Supported 25, Evidence 5, Organizational 4 (= 42).
- **Confidence**: emerging
- **Quote**: "gh-aw applies a control by default or by declarative configuration, and violations fail compilation or block the run or write."
- **Our assessment**: A useful, reusable taxonomy (enforce / enable / observe / out-of-tool) for rating any agent-security feature. Only 8 of 42 tasks (19%) are Enforced; 25 are merely "Supported", i.e. depend on the adopter configuring them.

### Claim 3: The spec forbids rating a control Enforced if it can be silently disabled
- **Evidence**: Normative rule in 4.2; test T-SSDF-006 requires that disabling an Enforced control produces a compile error/warning, runtime failure, or blocked write.
- **Confidence**: emerging
- **Quote**: "A mapping MUST NOT assign Enforced to a control that can be disabled without a compile-time or runtime diagnostic."
- **Our assessment**: A sound, testable definition of "enforced" worth borrowing for the guide's own security-control vocabulary.

### Claim 4: The Enforced set is eight tasks centred on pinning, isolation, strict compile, threat-detection review, and secure defaults
- **Evidence**: Appendix C lists PO.3.2, PO.5.1, PS.1.1, PW.4.4, PW.6.1, PW.6.2, PW.7.2, PW.9.1. Mapping tables name features: SHA-pinned actions + actions-lock.json, compat.json version revocation, read-only agent job with writes in separate safe-output jobs, Agent Workflow Firewall, integrity filtering, strict mode, protected files, frontmatter hash.
- **Confidence**: emerging
- **Quote**: "Secure-by-default compilation: read-only agent permissions, network firewall enabled, strict mode on, threat detection on, protected files on, trigger roles limited to [admin, maintainer, write]"
- **Our assessment**: Gives a concise checklist of gh-aw's actual default posture. These are the vendor's claims; they match the individual reference notes (see Cross-References).

### Claim 5: Code review (PW.7.2) is rated Enforced only at the "threat detection + protected files" level, and independent human approval is left to branch protection
- **Evidence**: PW.7.2 row: every agentic patch passes threat detection before safe outputs apply; protected-file changes default to request-review on create-pull-request and blocked on merge-pull-request.
- **Confidence**: emerging
- **Quote**: "Require independent human approval before merge through branch protection or rulesets."
- **Our assessment**: Honest and important: the agent-side gate is not a substitute for human merge approval. Appendix E repeats this.

### Claim 6: Gap G-004 — threat detection is model-based, non-deterministic, and in default warning mode annotates rather than blocks
- **Evidence**: Gap register entry G-004 (Partial, since 1.1.0).
- **Confidence**: emerging
- **Quote**: "Threat detection is model-based and not deterministic; in default warning mode (continue-on-error: true) reviewable outputs are annotated rather than blocked"
- **Our assessment**: One of the most citable vendor admissions. Note the PW.7.2 row says `continue-on-error: false` is needed to block all safe outputs, which is more nuanced than the simpler "any true field blocks" description in our threat-detection note (see Cross-References).

### Claim 7: Gap G-005 — there is no enforced organization-wide allowlist of engines, models, or MCP servers
- **Evidence**: Gap register G-005 (Partial).
- **Confidence**: emerging
- **Quote**: "No organization-wide allowlist of approved engines, models, or MCP servers is enforced at compile time or runtime."
- **Our assessment**: Directly relevant to Ch05 governance: central defaults exist (`gh aw env`) but can be overridden, so tool-supply-chain governance for agents still relies on process.

### Claim 8: Gap G-001 — no signed provenance or artifact attestations for lock files or agentic changes
- **Evidence**: G-001 (Open); integrity relies on SHA pinning, checksums, and repository history.
- **Confidence**: emerging
- **Quote**: "gh-aw does not generate signed provenance or artifact attestations for compiled lock files or for agentic changes."
- **Our assessment**: A clear current limitation for supply-chain claims (SLSA-style provenance) about agent-authored changes.

### Claim 9: Agentic SBOM/OBOM support exists but is opt-in and explicitly incomplete; runner telemetry is unverified
- **Evidence**: Section 6.1 and G-002 (Partial; reclassified from Open in v1.2.0). `gh aw compile --sbom` emits lock-bound CycloneDX 1.7 workflow SBOMs; full single-run `gh aw audit` emits run OBOMs.
- **Confidence**: emerging
- **Quote**: "Declared dependencies are not promoted to observed dependencies merely because they occur in a lock file."
- **Our assessment**: The declared-vs-observed distinction is a good design principle for agent inventories. Related quote on limits: "runner telemetry is unverified, not cryptographic attestation."

### Claim 10: Evidence retention is weak by default (G-006) and Supported/Evidence entries can yield evidence without control
- **Evidence**: G-006: run evidence is Actions artifacts with configurable retention, no tamper-evident or long-term storage; Appendix E warning.
- **Confidence**: emerging
- **Quote**: "Supported and Evidence entries depend on correct organizational configuration; misconfiguration can produce evidence without the intended control."
- **Our assessment**: Worth stating in Ch06: audit trails from agent platforms are only as good as retention config and storage choice.

### Claim 11: An agent performing a security task (e.g. review) is itself part of the toolchain being secured, and attribution is not review
- **Evidence**: Appendix E bullets.
- **Confidence**: emerging
- **Quote**: "Attribution of an agentic change to a publishing identity is not evidence of human review."
- **Our assessment**: Strong, generalizable point: bot-authored/bot-reviewed commits do not satisfy human-review requirements. Also: "AI-generated review and triage are not substitutes for accountable human decisions where SSDF tasks or organizational policy require them."

### Claim 12: A three-level deployment profile (Baseline / Governed / Evidenced) turns the mapping into citable settings
- **Evidence**: Section 9 (normative) with tests T-SSDF-101 – 303.
- **Confidence**: emerging
- **Quote**: "Level 3 (Evidenced): Level 2 plus retained telemetry, audit evidence, and external authorization of writes."
- **Our assessment**: A practical graded adoption ladder for Ch05/Ch06. Level 1 is mostly "do not weaken defaults"; Level 2 adds repo-wide `strict`, scanners (actionlint, zizmor, poutine) and mandatory human PR approval; Level 3 adds telemetry retention, `safe-outputs.authorization`, and periodic audit review. See Concrete Artifacts.

### Claim 13: Most Organizational tasks and several SDLC outcomes are explicitly out of scope of the tool
- **Evidence**: Gaps G-008 – G-011 (Out of scope): endpoint hardening, training and management commitment, release archiving, deciding whether testing is needed. G-003: tests not required before change creation. G-012: advisory drafting but no disclosure policy.
- **Confidence**: settled (as vendor statement)
- **Quote**: "Safe outputs do not require tests to pass before creating or pushing a change; merge gating depends on CI and rulesets configured outside gh-aw."
- **Our assessment**: Reasonable and expected; useful as a template for what an agent platform can and cannot claim.

### Claim 14: Claim hygiene — adopters must declare scope, Organizational entries, and open gaps, and must not overstate Evidence/Supported as enforced
- **Evidence**: Section 9.4.
- **Confidence**: emerging
- **Quote**: "A claim MUST NOT describe an Evidence or Supported entry as enforced by gh-aw."
- **Our assessment**: Good compliance-communication discipline.

## Concrete Artifacts

Appendix C coverage summary (source: spec Appendix C):

```
Enforced        8   PO.3.2, PO.5.1, PS.1.1, PW.4.4, PW.6.1, PW.6.2, PW.7.2, PW.9.1
Supported      25   (PO.1.x, PO.2.1, PO.3.1, PO.4.1, PO.5.2, PS.2.1, PW.1.1, PW.1.3, PW.2.1,
                     PW.4.1, PW.4.2, PW.5.1, PW.7.1, PW.8.2, PW.9.2, RV.1.1–RV.3.1, RV.3.3, RV.3.4)
Evidence        5   PO.3.3, PO.4.2, PS.3.2, PW.1.2, RV.3.2
Organizational  4   PO.2.2, PO.2.3, PS.3.1, PW.8.1
```

Gap register (Appendix B, status / since), condensed:

```
G-001 PS.2.1, PS.3.2   no signed provenance/attestations for lock files or agentic changes   Open 1.1.0
G-002 PS.3.2, PW.4.1   SBOM/OBOM partial (opt-in, transitive deps, container pkgs, etc.)     Partial 1.2.0
G-003 PW.8.2           tests not required before change creation                              Partial 1.1.0
G-004 PW.7.2           threat detection non-deterministic; warning mode annotates             Partial 1.1.0
G-005 PO.3.1, PO.1.1   no enforced org allowlist of engines/models/MCP servers                Partial 1.1.0
G-006 PO.3.3, PO.4.2   evidence in Actions artifacts, no tamper-evident/long-term storage     Partial 1.1.0
G-007 PO.1.3           no machine-readable security requirements for third parties            Open 1.1.0
G-008 PO.5.2           runner/endpoint hardening not verified                                 Out of scope
G-009 PO.2.2, PO.2.3   training and management commitment                                     Out of scope
G-010 PS.3.1           released software not archived                                         Out of scope
G-011 PW.8.1           testing-need decision is policy                                        Out of scope
G-012 RV.1.3           drafts advisories, no disclosure policy                                Partial 1.1.0
```

Deployment profile (Section 9), condensed:

```
Level 1 (Baseline)  MUST: strict mode on (never strict: false); commit .lock.yml + .github/aw/actions-lock.json;
                    keep threat detection on for write-capable safe outputs; no protected-files: allowed on
                    create-pull-request / push-to-pull-request-branch; firewall on; no extra agent write perms;
                    no on.roles: all with pull_request_target.
Level 2 (Governed)  + "strict": true in .github/workflows/aw.json; gh aw compile --actionlint --zizmor --poutine in CI,
                    new error-severity findings blocking; human approval of agent PRs via branch protection/rulesets.
                    SHOULD: gh aw env org defaults, tools.github.min-integrity != none, central shared policy import, SBOMs.
Level 3 (Evidenced) + OpenTelemetry export or artifact retention for the org's retention period; safe-outputs.authorization
                    on writing workflows; documented-interval review of gh aw audit / gh aw logs.
```

Appendix D example Level 2 workflow (verbatim from source):

```
---
on:
  pull_request:
    types: [opened, synchronize]
permissions:
  contents: read
  pull-requests: read
tools:
  github:
    min-integrity: approved
safe-outputs:
  create-pull-request-review-comment:
    max: 10
  submit-pull-request-review:
    max: 1
---
# Security Review
Review the changed files for injection, authorization, and secret-handling
defects. Report each finding as a review comment with a remediation.
```
plus `.github/workflows/aw.json` → `{ "strict": true }` and `gh aw compile --sbom --actionlint --zizmor --poutine`.

## Cross-References

- **Corroborates**: `docs-ghaw-safe-outputs-specification` Claim 3 (agents execute without write permissions; writes via separate processor) — echoed in PO.5.1/PS.1.1 rows. `docs-ghaw-threat-detection` Claim 4 (threat detection enabled by default when safe outputs configured) and Claim 11 (protected-files default `blocked`) — consistent with Section 9.1 and the PW.7.2 row. `docs-ghaw-integrity-reference` Claim 4 / Claim 3 (integrity levels; `min-integrity`) — referenced as a SHOULD at Level 2. `docs-ghaw-sandbox-reference` Claim 3 (`sandbox.agent: false` disables the firewall) — Level 1 forbids disabling the firewall.
- **Contradicts**: None filed. Minor nuance: `docs-ghaw-threat-detection` Claim 3 says any `true` threat field "blocks safe outputs", whereas this spec's G-004 and PW.7.2 say default warning mode (`continue-on-error: true`) annotates reviewable outputs and only `continue-on-error: false` blocks all. This looks like a version/default difference or imprecision in one description rather than an opposing position (the spec itself says the reference pages govern), so no contradiction issue was opened; Smith should verify against the current threat-detection reference before citing either.
- **Extends**: `docs-ghaw-permissions-reference`, `docs-ghaw-audit-reference` (the audit/OBOM evidence role), and the sibling gh-aw spec notes, by overlaying a compliance (NIST SSDF) framing.
- **Novel**: Compliance-mapping framing (NIST SP 800-218); the Enforced/Supported/Evidence/Organizational taxonomy; the gap register as a vendor's explicit list of non-coverage; the L1–L3 deployment profile; SBOM vs OBOM (declared vs observed) distinction. No existing note covers SSDF (searched earlier by triage).

## Guide Impact

- **Chapter 06 (security/threat model)**: Add a "what a vendor claims vs. what you must still do" section citing Claims 1, 5, 6, 8: even a first-party sandboxed agent platform rates only 8 of 42 SSDF tasks as enforced, admits non-deterministic AI threat detection (G-004), and offers no signed provenance (G-001). Recommend adopting the enforce/support/evidence/organizational vocabulary (Claim 2–3) and the rule that "enforced" requires a diagnostic on disablement.
- **Chapter 06**: Cite Claim 11 / Appendix E: bot attribution is not human review; keep human merge approval via branch protection/rulesets regardless of agent-side review.
- **Chapter 05 (team adoption)**: Use the Level 1/2/3 profile (Claim 12) as a worked example of graded governance, and G-005 (Claim 7) as evidence that central allowlists for engines/models/MCP servers are still a process control.
- **Chapter 03 (verification)**: G-003 (tests not required before agent-created change) supports advice to gate agent PRs on CI outside the agent tool.
- Treat all coverage claims as vendor self-assessment of a working draft; do not cite as independently verified.

## Extraction Notes

- Read the entire page (fetched raw HTML and converted to text, so quotes are verbatim; curly quotes/apostrophes were avoided in quoted fragments). Followed no sub-pages: the spec's linked reference pages are already covered by existing gh-aw notes.
- Working draft v1.2.1; may change. Confidence capped at `emerging` per triage guidance.
- Only a subset of the 42 task rows is reproduced; the per-task tables in Sections 5–8 hold the rest, notably the Supported-class RV.* rows (agentic triage, advisories, variant analysis), which are low-novelty.
