---
source_url: https://openai.com/index/block-ai-powered-security
source_type: blog-post
title: "How Block is building AI-powered security with OpenAI technology"
author: "OpenAI (customer story; unsigned, featuring James Nettesheim, CISO, Block)"
date_published: 2026-10-14
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: anecdotal
issue: "#4338"
---

# How Block is building AI-powered security with OpenAI technology

> An OpenAI-published customer story describing Block's security harness built on Daybreak: task-based model routing, human-takeover and agent-cross-verification hooks, stored raw investigation evidence enabling detection replay, and a locate→patch→confirm→verify→human-deploy remediation loop. All metrics are vendor-published and unvalidated.

## Source Context

- **Type**: blog-post (OpenAI customer case study; marketing page with "Contact sales" CTA; products listed: Codex, Daybreak)
- **Author credibility**: Published by OpenAI about a customer; quotes come from Block's CISO James Nettesheim. Commercial incentive: it promotes OpenAI products. No methodology, baselines, sample sizes or false-negative rates are given.
- **Scope**: Covers Block's security operations (detection tuning, alert triage, red teaming, vulnerability remediation). Does not cover the harness's architecture in detail, the benchmarks used, failure modes, or costs.

## Extracted Claims

### Claim 1: Block routes security tasks to different models rather than defaulting to the newest model
- **Evidence**: CISO statement; the harness is described as built on Daybreak to route tasks. No routing criteria or benchmark numbers disclosed.
- **Confidence**: anecdotal
- **Quote**: "We used to use the latest model, but you don’t need to do that anymore,"
- **Our assessment**: Plausible and consistent with other routing reports, but no data on which tasks go to which model or on cost/quality trade-offs. Useful as a practitioner datapoint only.

### Claim 2: The security harness includes hooks for human takeover and for agents to verify each other's work, and sends work to human review when responsible
- **Evidence**: Description of the architecture; continuous evaluation against internal benchmarks and real-world performance (not published).
- **Confidence**: anecdotal
- **Quote**: "it includes hooks for humans to take over tasks or for agents to verify each other’s work."
- **Our assessment**: A concrete harness pattern (cross-verification plus human escape hatch), but the mechanism (what verifies what, how disagreement resolves) is unspecified.

### Claim 3: Storing raw query evidence for every investigation lets proposed detection changes be replayed against seven months of telemetry in under an hour
- **Evidence**: Vendor-reported metric ("<1 hour"); contrasted with previously requerying hundreds of old cases by hand. No baseline timing or accuracy of replay.
- **Confidence**: anecdotal
- **Quote**: "every investigation stores its raw query evidence, so the team can now replay a proposed detection change against seven months of production telemetry in under an hour."
- **Our assessment**: The most transferable idea: persist evidence artifacts from agent runs so changes can be regression-tested against history. The speed figure is unvalidated; the pattern stands independently.

### Claim 4: Every finding follows a remediation loop: locate code and owner, propose patch, confirm exploitability, verify the fix, with a human guiding and deploying
- **Evidence**: CISO's description of team process.
- **Confidence**: anecdotal
- **Quote**: "You propose a patch, you confirm exploitability, and then you verify that you have fixed it, with a human in the loop guiding it and deploying the code changes."
- **Our assessment**: Matches the verify-before-ship discipline in other security notes; human retains the deploy step. Process description, not measured.

### Claim 5: Automated triage returned ~600 analyst-hours/quarter and raised throughput 50%; ~1,100 analyst-hours/quarter of investigation are done
- **Evidence**: Vendor-reported figures with no baselines, sample sizes, or false-negative rates.
- **Confidence**: anecdotal
- **Quote**: "Block’s security team has seen a 50% boost to triage throughput, a 50% increase in intelligence gathering and investigations, and an entirely new autonomous hunting capability."
- **Our assessment**: Treat as marketing-grade. Notably missing: whether auto-closed false positives were audited for missed true positives.

### Claim 6: Every alert now gets a full, deep investigation
- **Evidence**: CISO statement.
- **Confidence**: anecdotal
- **Quote**: "every alert now gets a full, deep investigation across all elements the alert involves."
- **Our assessment**: Interesting reframing: agents change the economics from sampling/prioritizing alerts to exhaustive investigation. Untested claim of completeness.

### Claim 7: A model during peer review joined an incidental indicator against identity logs, turning a minor endpoint alert into a campaign takedown
- **Evidence**: Single anecdote; no details.
- **Confidence**: anecdotal
- **Quote**: "One routine endpoint alert became a campaign takedown. No single tool makes that join. The signal only exists across two products’ logs,"
- **Our assessment**: Illustrates cross-source correlation value; survivorship-biased single example. Note that it occurred during a peer-review step, supporting Claim 2's pattern.

### Claim 8: In a red team exercise the model chained SQL injection, privilege escalation, foothold, credential enumeration and pivot in about two hours (days for a human), and submission-to-proposed-patch took 18 minutes
- **Evidence**: One exercise, given "a few hints"; vendor-reported.
- **Confidence**: anecdotal
- **Quote**: "This would typically take a human red teamer several days."
- **Our assessment**: Hints given and single exercise limit generalization. Patch time is "proposed", not verified/deployed.

### Claim 9: Agents lack organizational context and prior decision rationale, so humans supply context and strategy; autonomy will expand gradually with proven judgment
- **Evidence**: CISO opinion.
- **Confidence**: anecdotal
- **Quote**: "we’ll slowly ladder up the risk level to use it for more sensitive systems."
- **Our assessment**: A staged-autonomy stance consistent with the incremental-automation advice in other OpenAI security posts; a reasonable but untested policy.

### Claim 10: Even with AI, a human validates every result
- **Evidence**: Page statement.
- **Confidence**: anecdotal
- **Quote**: "with a human still validating every result."
- **Our assessment**: Sits in tension with "every alert now gets a full investigation" and automated false-positive triage at scale; unclear whether "every result" means every output or every finding escalated.

## Concrete Artifacts

```
Metrics as published (OpenAI customer page, 2026-10-14; vendor-reported, no baselines):
- Detection tuning: <1 hour to replay a proposed detection change against seven months of telemetry
- Proposed patch: 18 minutes from submitting a high-level vulnerability to an automated proposed patch (recent red team exercises)
- False-positive triage: ~600 analyst-hours per quarter handed back
- Investigations: ~1,100 analyst-hours per quarter
- 50% boost to triage throughput; 50% increase in intelligence gathering and investigations
```

```
Remediation loop (paraphrased structure from the page):
locate vulnerable code + owner -> propose patch -> confirm exploitability -> verify fix -> human guides and deploys
```

## Cross-References

- **Corroborates**: `blog-openai-defenders-window.md` Claim 7 (AI triages almost all initial alerts, humans responsible for highest-impact decisions) and Claim 10 (incremental automation as confidence grows); `blog-openai-1password-codex-case-study.md` (another OpenAI customer story with vendor-reported metrics; Claim 11 on encoding security policy into reusable skills). `blog-openai-daybreak-cyber-partner-program.md` Claim 3 (a report alone does not protect; need exploitability, fix, production) matches Block's locate→patch→verify loop.
- **Contradicts**: None found.
- **Extends**: `blog-openai-gpt-6-cyber-aligned-security-agents.md` Claim 6 (tiered access: Daybreak Blue/Red) with a customer-side harness view; `blog-openai-defenders-window.md` Claim 7 with evidence-store/replay detail. Model-routing theme relates to `blog-latentspace-macmanus-glean-model-routing.md` and `blog-google-api-gateway-model-routing.md`.
- **Novel**: Persisting raw query evidence per agent investigation to enable replay of detection changes against historical telemetry; agent-verifies-agent plus human-takeover hooks in a security harness; "every alert gets a full investigation" framing.

## Guide Impact

- **Chapter 02 (harness engineering)**: Add Block's harness as a case example of task-based model routing plus takeover/cross-verification hooks, flagged as vendor-reported (Claims 1, 2).
- **Chapter 03 (verification)**: Cite the stored-evidence replay pattern (Claim 3) as a regression-testing technique for agent-driven detection changes, and the confirm-exploitability→verify-fix loop (Claim 4).
- **Chapter 06 (security)**: Note the staged-autonomy stance (Claim 9) and flag the unaddressed false-negative risk of automated triage (Claim 5).

## Extraction Notes

- Read the full page (fetched raw HTML and stripped markup); no sub-pages followed. The page has no byline or technical appendix.
- All numeric results are vendor-reported with no baselines, sample sizes, or false-negative rates, per the Prospector's guidance.
- Cross-referenced claim numbers were verified against the cited notes' numbered claims.
