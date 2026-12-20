---
source_url: https://claude.com/resources/articles/seven-security-projects-defenders-start-now
source_type: blog-post
title: "Seven security projects for defenders to start now"
author: Michael Moore (Anthropic Cybersecurity Lead)
date_published: 2026-12-18
date_extracted: 2026-12-20
last_checked: 2026-12-20
status: current
confidence_overall: emerging
issue: "#5778"
---

# Seven security projects for defenders to start now

> Second post in Anthropic's "Giving defenders the advantage" series: seven multi-quarter security projects (agent-usable observability, evergreen asset map, resilience, faster patching, mandatory AI security review, overlapping-incident planning, PQC), each with a concrete first-step exercise and a tracking metric.

## Source Context

- **Type**: blog-post (vendor; category "Best practices", product "Claude Enterprise", 18 min read; follow-up to the 2026-12-11 post)
- **Author credibility**: Michael Moore is Anthropic's Cybersecurity Lead. Recommendations are practitioner judgment, not experiments. Statistics are third-party (Verizon DBIR, Mandiant, Unit 42, CrowdStrike, VulnCheck) or Anthropic's own (Glasswing counts); none were independently verified here.
- **Scope**: Longer-term programs requiring budget and cross-team buy-in. Covers using agents *as* security tooling and securing the agents themselves. Does not give evidence that the projects work; no outcome data. Contains Anthropic product promotion (Claude Security plugin, Defense Access), discounted.

## Extracted Claims

### Claim 1: Observability should be judged by how fast an agent or analyst can answer the ~10 questions needed in the first hour of an incident
- **Evidence**: Author recommendation; a timing exercise rather than data. Also advises normalizing to a schema such as OCSF, UTC clocks, consistent identifiers, and documented fields.
- **Confidence**: emerging
- **Quote**: "Pick the 10 questions you would need answered in the first hour of an incident, and time how long each takes today."
- **Our assessment**: A cheap, concrete baseline. The point that "An agent, like a new analyst, may draw the wrong conclusion from an undocumented field" is a useful data-quality argument for agent-readable logs.

### Claim 2: Agents reading security data need their own identities, scoped sources, and must treat log content as untrusted; the observability stack itself needs protection and fallback plans
- **Evidence**: Assertion; Anthropic says its analysts query security-critical logs in natural language with each investigation auditable.
- **Confidence**: emerging
- **Quote**: "That combined access would be valuable to an attacker, so give each agent its own identity, limit it to the sources it needs, and treat what it reads in logs as untrusted input."
- **Our assessment**: Repeats the previous post's log-agent advice (see Cross-References) and adds context sources (source code, ownership, topology, change records, incident reports), which concentrates risk. Good prompt-injection and least-privilege example.

### Claim 3: Asset inventories are often too incomplete for agents or responders to use, and agents can maintain an "evergreen" map on infrastructure you already have
- **Evidence**: Author assertion. Exercise: look up 10 assets from last week's alerts and count how many have a current owner, function, and connections. Suggested stores: object store, git repo, or database; keep a versioned off-infrastructure backup and restrict read access.
- **Confidence**: emerging
- **Quote**: "You don’t need to build or buy a complex system. An agent can create the map and store it on infrastructure you already have, such as a cloud object store, a git repository, or a database."
- **Our assessment**: Plausible and low-cost. The map doubling as an attacker's roadmap is the right caveat. No evidence of agent accuracy in reconciling sources.

### Claim 4: Resilience means limiting blast radius and recovery time: immutable backups in a separate administrative domain, per-request authentication between services, default-deny egress, and rebuildable infrastructure
- **Evidence**: Cites Mandiant on ransomware operators targeting backups, identity services, and virtualization management planes. Exercise: time a from-scratch rebuild of one critical service without production identity provider credentials.
- **Confidence**: emerging
- **Quote**: "Hold the agents you deploy to the same standard, with their own identities, narrow permissions, and a sandbox."
- **Our assessment**: Mostly classic zero-trust, but the explicit extension to deployed agents is relevant to the guide. "Replace a suspect host instead of cleaning it" depends on infrastructure-as-code maturity.

### Claim 5: Legacy migrations once too costly are worth reconsidering because models can read old code, document it, write missing tests and check a rewrite against them
- **Evidence**: Assertion with a link (not followed). Legacy systems that cannot be rebuilt should be isolated, monitored, and given a replacement date.
- **Confidence**: anecdotal
- **Quote**: "Migrations that were once too expensive to justify are worth considering again"
- **Our assessment**: Directionally consistent with test-first migration practice elsewhere in the guide; no data here.

### Claim 6: Remediation speed is worsening, and the fix is process change rather than asking people to work faster
- **Evidence**: Verizon DBIR (attributed): 26% of CISA KEV fully remediated in 2025 vs 38% the year before; median time to full resolution up from 32 to 43 days. Anthropic's Glasswing counts as of Dec 5, 2026: 60,727 candidate vulnerabilities surfaced, 5,279 reported, 1,424 patched. VulnCheck (attributed): nearly 29% of first-exploited 2025 vulnerabilities were attacked on or before CVE publication.
- **Confidence**: emerging (third-party statistics, not verified)
- **Quote**: "Few organizations can get there by asking people to work faster. The process has to change:"
- **Our assessment**: The funnel (60,727 to 1,424) is vivid vendor-reported evidence that the bottleneck is verify/disclose/patch, matching earlier notes. Treat DBIR and VulnCheck numbers as attributed.

### Claim 7: Patch process reforms: automatic routing via asset owners, EPSS/SSVC prioritization over CVSS alone, pre-approved change classes, dependency pinning with a cooldown, and verification on the running system
- **Evidence**: Author recommendations; first-step exercise is mapping disclosure-to-fix time for the last 20 critical vulnerabilities, separating work hours from waiting days.
- **Confidence**: emerging
- **Quote**: "Prioritize by exploitation and reachability in your environment, using inputs like EPSS (opens in new tab) and SSVC (opens in new tab), rather than by CVSS (opens in new tab) score alone."
- **Our assessment**: The quote retains the page's "(opens in new tab)" link markers. The "Verify the fix on the running system. A closed ticket is not evidence that the vulnerability is gone." line is a good agent-verification principle. The dependency-cooldown advice is a supply-chain control.

### Claim 8: Agents can ship more patches safely only if bad patches are cheap to catch and undo (tests, canaries, fast rollback); start with low-risk systems and widen with evidence
- **Evidence**: Author reasoning; links resilience (Claim 4) to patching.
- **Confidence**: emerging
- **Quote**: "if you can roll back or rebuild quickly, you can confidently let agents ship more patches."
- **Our assessment**: A clean statement of the "autonomy follows reversibility" principle. Also says to "measure how often the fixes hold".

### Claim 9: Make an agent security review mandatory on every PR (including agent-written ones, IaC, and pipeline config), rolling out advisory-first and then required with a logged exception path
- **Evidence**: Author recommendation building on April advice; exercise is running an agent review against the PRs that introduced your last 10 vulnerabilities to estimate what a required review would have prevented.
- **Confidence**: emerging
- **Quote**: "Run it in advisory mode on a few repositories first and tune it until developers trust the findings, then make it a required check with a logged path for exceptions."
- **Our assessment**: The retrospective-backtest exercise is the most novel, actionable element: it yields a local recall estimate before mandating anything. No catch-rate data is provided.

### Claim 10: Keep a threat model in each repository and update it in the same PR as any change affecting it; an agent can flag new entry points, data flows, dependencies, or trust boundaries
- **Evidence**: Author recommendation; Claude Security plugin (beta) can draft an initial model (product promotion).
- **Confidence**: emerging
- **Quote**: "Many teams threat model once at design time, and the document goes stale as the code changes."
- **Our assessment**: Treating the threat model as a versioned repo artifact is a "context file" pattern applied to security. Also gives the reviewing agent context for ranking findings.

### Claim 11: Incident response plans must assume faster, overlapping incidents, with pre-decided automation tiers for containment
- **Evidence**: Unit 42 (attributed): fastest quarter of cases went from initial access to exfiltration in 72 minutes. CrowdStrike (attributed): 29 minutes average lateral movement in 2025, fastest 27 seconds.
- **Confidence**: emerging
- **Quote**: "Decide and document which containment actions can run automatically, which the on-call responder can take alone, and which need an escalation."
- **Our assessment**: A three-tier action-authority model that maps to agent permission design. Agents gather evidence, build timelines, draft updates; people "should still own the major containment calls, disclosure, and what you tell customers."

### Claim 12: Plan for losing response tooling, and confirm the AI used in response is approved for incident data
- **Evidence**: Advice: out-of-band comms, break-glass accounts, offline runbooks, retainers, tabletop with five incidents in the same week and a compromised supplier or identity provider scenario.
- **Confidence**: emerging
- **Quote**: "If AI is part of your response, confirm that it is approved for incident data and apply for Defense Access (opens in new tab) in Anthropic’s Cyber Verification Program now."
- **Our assessment**: The approval/access-program point recurs across vendors; the product plug is discounted. The exercise to list steps needing a human and ask if each could be decided in advance, delegated, or prepared by an agent for approve/reject is a reusable human-in-the-loop design prompt.

### Claim 13: PQC migration should start now with a named owner and inventory (key exchange and signatures), and agents can scan code and configs for cryptographic usage
- **Evidence**: References US government guidance, NSA guidance, and NIST crypto-agility paper (not followed); Anthropic says it is moving its own migration to the first half of 2027.
- **Confidence**: emerging
- **Quote**: "Agents can do much of the searching by scanning code and configurations for cryptographic libraries, algorithms, and certificates, and they can keep the inventory current as your systems change."
- **Our assessment**: Peripheral to the guide's core. The dependency note ("a good inventory, automated certificate and key rotation, and a fast, safe path to production all make the migration shorter") reinforces that the projects compound.

### Claim 14: Each project should have a named owner, a budget line, and a tracked metric, and the baseline should be measured and shared with leadership
- **Evidence**: Author recommendation; seven specific metrics listed (see Concrete Artifacts).
- **Confidence**: emerging
- **Quote**: "Give each one a named owner, a budget line, and a metric to track:"
- **Our assessment**: The metrics are measurable and agent-computable (e.g., share of repos with a required agent review and current threat model). "Your own baseline is usually the most useful evidence in a budget request" is a pragmatic framing.

## Concrete Artifacts

First-step exercises and metrics as published (Anthropic, Michael Moore); condensed paraphrase of the page, not a quote:

```
Project                    First step                                              Metric
1 Observability            Time answers to 10 first-hour incident questions        Time to answer the 10 questions
2 Estate map               Look up 10 assets from last week's alerts               % assets with verified owner and recent update
3 Resilience               Time a from-scratch rebuild of one critical service     Time to rebuild a critical service
4 Patching                 Map disclosure-to-fix time for last 20 criticals        Median disclosure-to-verified-fix time
5 Security review          Run agent review on PRs behind last 10 vulns            % repos with required agent review + current threat model
6 Incident response        List IR steps needing a person; pre-decide/delegate/    Time from first alert to containment
                           prepare-by-agent
7 PQC                      Name an owner, start inventory                          % systems covered by crypto inventory
```

Patching process list (page wording condensed): assign owners; prioritize with EPSS/SSVC rather than CVSS alone; pre-approve change classes (OS updates, dependency security fixes, base image rebuilds); pin and delay new dependency releases and scan with SCA; invest in tests, canaries, rollback; verify on the running system.

Third-party statistics (attributed, unverified): Verizon DBIR 26% KEV remediated (38% prior), median 43 days (32 prior); VulnCheck ~29% exploited on/before CVE day; Unit 42 72 minutes access-to-exfiltration (fastest quarter); CrowdStrike 29 minutes average, 27 seconds fastest lateral movement. Anthropic: 60,727 / 5,279 / 1,424 (Dec 5, 2026).

## Cross-References

- **Corroborates**: `blog-anthropic-giving-defenders-the-advantage` (same author, series part one; Claim 5: 24-hour patching with staged rollout and rollback; Claim 11: agents read logs read-only and treat them as untrusted; Claim 14: finding outpaces fixing). `blog-anthropic-ai-accelerated-offense` (Claim 4: KEV plus EPSS prioritization; Claim 11: zero-trust and short-lived tokens; Claim 12: human decision speed should not rate-limit evidence collection). `blog-openai-defenders-window` (Claim 10: staged automation from read-only to advisory to live; Claim 12: trusted-access programs). `blog-anthropic-secure-ai-native-sdlc` (Claim 5: automated PR review coverage and retrospective incident catch rate; Claim 9: shadow-mode rollout of automated reviewers).
- **Contradicts**: None. No claim opposes an existing note, so no contradiction issue was filed.
- **Extends**: `blog-anthropic-giving-defenders-the-advantage` by turning its six quick steps into longer programs with first-step exercises and metrics. `blog-anthropic-secure-ai-native-sdlc` (Claim 9) by offering a retrospective backtest and advisory-then-required rollout for review.
- **Novel**: The "backtest on your last 10 vulnerabilities' PRs" exercise; the advisory-then-required PR review rollout with logged exception path; EPSS/SSVC over CVSS and pre-approved change classes; dependency cooldown; the three-tier containment authority model; the per-project metrics; the Glasswing funnel numbers (60,727 / 5,279 / 1,424).

## Guide Impact

- **security.md**: Add a short "agent-ready security data" subsection: asset map and logs as agent-readable, agent-maintained, access-limited artifacts (Claims 1-3), with the untrusted-log caveat.
- **guardrails.md**: Cite Claim 8 and Claim 11 for "autonomy follows reversibility" and tiered containment authority (automatic / on-call / escalate) as a template for agent action permissions.
- **verification.md**: Cite Claim 7 ("A closed ticket is not evidence") and Claim 9 (backtest an automated reviewer against past vulnerable PRs before making it mandatory; advisory-then-required rollout).
- Attribute all third-party statistics to their reports; do not state them as verified facts.

## Extraction Notes

- Fetched the full page HTML and read the entire article text. Linked pages (Verizon DBIR, Mandiant, Unit 42, CrowdStrike, VulnCheck, NIST/NSA/CISA guidance, Anthropic Glasswing source) were NOT followed.
- All Quote fields are verbatim contiguous fragments from the page text; Claim 7's quote keeps the page's "(opens in new tab)" link markers as extracted.
- Cross-reference claim numbers were checked against the headings in the cited notes.
- Vendor promotion (Claude Security plugin, Defense Access) was discounted per the triage comment.
