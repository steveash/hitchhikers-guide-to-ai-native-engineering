---
source_url: https://openai.com/index/introducing-shirudo
source_type: blog-post
title: "OpenAI and Cisco introduce Shirudo"
author: OpenAI (no individual byline; includes a quote from Greg Brockman)
date_published: 2026-11-23
date_extracted: 2026-12-22
last_checked: 2026-12-22
status: current
confidence_overall: anecdotal
issue: "#5821"
---

# OpenAI and Cisco introduce Shirudo

> A vendor launch post describing an operator-approved, signed, TPM-attested eBPF "shield" pattern in which an AI agent drafts temporary mitigations for unpatched vulnerabilities, useful to the guide mainly as an approval-gate and verification pattern, not as evidence of effectiveness.

## Source Context

- **Type**: blog-post (vendor product announcement, OpenAI + Cisco)
- **Author credibility**: OpenAI corporate post; a partner (Cisco) and the open-source repo exist, but the post itself is promotional. The only effectiveness evidence is one vendor-run "controlled test".
- **Scope**: Covers the Shirudo concept, four design capabilities, one Elasticsearch/Java4Shell example, long-term goals, and licensing. Does NOT give metrics, false-positive rates, performance overhead, or independent validation. Linked pages (repo, docs, Linux Plumbers walkthrough, Isovalent lab) were not read.

## Extracted Claims

### Claim 1: Patching lags disclosure, and a naive mitigation can take the service down, so a targeted temporary safeguard is needed
- **Evidence**: Argument by description; no data.
- **Confidence**: settled (the premise is widely accepted)
- **Quote**: "Protecting a service in the meantime can be challenging because an exploit and a legitimate request may rely on the same Linux operation. Blocking that operation entirely could take the service offline."
- **Our assessment**: Credible framing. It is the motivation for narrow, tested mitigations rather than blanket blocks.

### Claim 2: A shield is tested against both the exploit behavior and legitimate traffic, and deployed only after an operator approves it
- **Evidence**: Design description; no workflow trace in the post.
- **Confidence**: emerging
- **Quote**: "Once an operator approves the shield, it can be deployed while the service continues running."
- **Our assessment**: The core human-approval gate. The agent proposes; a human operator authorizes enforcement. Matches the corpus's "humans keep the judgment call" pattern.

### Claim 3: Proposed shields can be observed before they are enforced
- **Evidence**: Stated capability under "Live protection".
- **Confidence**: emerging
- **Quote**: "Security teams can monitor how a proposed shield would affect applications before enforcing it."
- **Our assessment**: An observe-then-enforce (dry-run) stage before an agent-authored change takes effect. Transferable to other agent-proposed changes to running systems. No data on how long observation runs or what pass criteria are.

### Claim 4: Agents get programmable controls to investigate, develop shields, and validate them, while security teams control what is deployed
- **Evidence**: Stated design intent ("designing Shirudo to"), not shipped-behavior evidence.
- **Confidence**: anecdotal
- **Quote**: "Security teams control what gets deployed."
- **Our assessment**: Agent autonomy ends at the deploy decision. Note the post says OpenAI and Cisco are "designing" this, so it is aspirational in part.

### Claim 5: Shields are signed and verified before loading, with kernel-level safety checks as additional layers
- **Evidence**: Architecture description; the VM quickstart ("sign, load, and verify a test protection") is linked but unread.
- **Confidence**: emerging
- **Quote**: "Shields are cryptographically signed and verified before loading."
- **Our assessment**: Provenance control for agent-generated artifacts. Layered defenses (signing, eBPF verifier, kernel controls) rather than trusting the agent's output.

### Claim 6: A TPM supports a verifiable record of protections being loaded or removed
- **Evidence**: Design description only.
- **Confidence**: emerging
- **Quote**: "Shirudo uses a Trusted Platform Module (TPM) to support a verifiable record of protections being loaded or removed."
- **Our assessment**: Hardware-backed audit trail for agent-driven changes. Interesting for auditability of agent actions, but the post does not say how the record is consumed.

### Claim 7: A Codex-generated shield blocked a Java4Shell exploit against a running Elasticsearch process without a restart
- **Evidence**: One vendor-reported controlled test; no metrics, no false-positive or overhead data, no independent replication.
- **Confidence**: anecdotal
- **Quote**: "When attempting to exploit the vulnerability, the shield rejected the malicious input, blocking the attack while Elasticsearch continued running."
- **Our assessment**: Per triage, treat as a single anecdote. It shows feasibility for one case, not general effectiveness.

### Claim 8: The goal is to publish tested shields alongside vulnerability disclosures
- **Evidence**: Stated goal.
- **Confidence**: anecdotal
- **Quote**: "Our goal is to make tested shields available alongside vulnerability disclosures, giving operators a way to evaluate and deploy temporary protections while preparing permanent patches."
- **Our assessment**: Suggests a future shared-mitigation artifact model. Unproven.

### Claim 9: Open-sourcing is intended to let teams reuse protections instead of starting from scratch
- **Evidence**: Brockman quote; licensing stated (BSD 2-Clause, BPF programs dual-licensed BSD and GPL).
- **Confidence**: anecdotal
- **Quote**: "Now when one team finds a better way to protect a system, others don't have to start from scratch."
- **Our assessment**: Marketing-flavored but consistent with the open-source release.

## Concrete Artifacts

Four capabilities as listed in the post (names verbatim): "Live protection", "Defense at machine speed", "Trusted deployment", "Hardware-backed verification".

Approval-gated agent-change loop, as described in the post (our condensation, not a quote):

```
agent (Codex) drafts shield -> observe-mode test vs exploit + legitimate traffic
 -> operator approves -> shield signed -> signature verified before load
 -> eBPF verifier safety check -> load without restart -> TPM-backed load/unload record
```

Example given: a shield "added an input check to Java's Base64 decoder and attached it directly to a running Elasticsearch process."

## Cross-References

- **Corroborates**: `blog-anthropic-comcast-booz-allen-mythos-exploit-chains.md` Claim 5 (models propose, humans validate and route) and `blog-openai-patch-the-planet.md` Claim 13 (humans retain control of what is deployed).
- **Contradicts**: none found.
- **Extends**: `blog-openai-patch-the-planet.md` (same vendor's security effort): moves from finding and patching to interim runtime mitigation of unpatched vulnerabilities.
- **Novel**: Runtime, cryptographically signed and TPM-attested agent-authored mitigations with an observe-before-enforce step. No existing note covers this deployment-side pattern.

## Guide Impact

- **Security chapter**: Candidate short example of runtime mitigation for unpatched vulnerabilities, flagged as vendor-reported with one anecdote. Do not cite as proof of effectiveness.
- **Guardrails chapter**: Cite the observe-mode, operator-approval, signed-artifact, and attested-audit-record sequence as a design pattern for agent-proposed changes to live systems (Claims 2, 3, 5, 6).

## Extraction Notes

- The fetch tool returned only a summary, so quotes were taken from the raw HTML text of the page and checked against it.
- Linked pages (GitHub repo, docs, Linux Plumbers walkthrough, Isovalent lab and blog) were not followed; the post is thin on specifics and the evidence in it is a single anecdote.
- No contradiction issue filed: no existing note opposes these claims.
