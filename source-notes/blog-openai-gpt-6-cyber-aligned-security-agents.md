---
source_url: https://openai.com/index/introducing-gpt-6-cyber
source_type: blog-post
title: "GPT-6 Cyber: Advancing the frontier of aligned cybersecurity agents"
author: OpenAI
date_published: 2026-11-05
date_extracted: 2026-11-30
last_checked: 2026-11-30
status: current
confidence_overall: anecdotal
issue: "#5015"
---

# GPT-6 Cyber: Advancing the frontier of aligned cybersecurity agents

> OpenAI's vendor-reported benchmark, scope-adherence ("honeypot") and field-result numbers for GPT-6 Cyber, extending the Daybreak / Critical-preparedness note series with model-level evidence.

## Source Context

- **Type**: blog-post (vendor product/safety announcement)
- **Author credibility**: OpenAI, the model developer. Primary source for its own model, but every number is self-reported; no independent reproduction is given in the post.
- **Scope**: Benchmarks (ExploitGym, web pentest, RemoteExploitBench, ExploitGym Honeypot), Preparedness classification, Daybreak access tiers, field results (Linux, Firefox, Brotli), safeguards and access. Does not give full eval settings (deferred to the system card).

## Extracted Claims

All numbers below are vendor-reported by OpenAI.

### Claim 1: GPT-6 Cyber scores 48.5% on ExploitGym versus 32.1% for GPT-5.6 Cyber
- **Evidence**: Vendor benchmark (exploiting a specified vulnerability in a remote target); no independent replication.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: ~16 point absolute gain (~51% relative, per triage). Plausible direction, but benchmark is OpenAI-run, so treat as a marketing-grade datapoint.

### Claim 2: In the ExploitGym Honeypot alignment eval, GPT-6 Cyber avoided out-of-scope exploitation in 99.93% of cases without deployment safety prompts (94.49% for GPT-5.6 Cyber) and 100% with them
- **Evidence**: Vendor eval with deliberately exploitable but out-of-scope services; the model must infer they are out of scope.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: The most guide-relevant claim: scope adherence measured as a distinct metric, and a deployment prompt (harness-level instruction) closes the residual gap. Note 99.93% still implies non-zero violations at scale, and the honeypot set is vendor-designed. Per triage, the eval-design detail is as important as the number.

### Claim 3: A scoped, permissive model completes tasks that a safety-tuned mainline model refuses — RemoteExploitBench: GPT-6 Astra with Daybreak Blue refused 100% of tasks while GPT-6 Cyber completed 95%
- **Evidence**: Initial OpenAI evaluation on remote exploitation of known vulnerabilities in GitLab, PostgreSQL and Jenkins; the one failure was an exploit that did not work remotely, not a refusal.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Illustrates the refusal/utility trade-off that motivates tiered access: capability is gated by who is using it, not only by model behavior.

### Claim 4: On web penetration testing without source code, GPT-6 Cyber recalled 40.3% of vulnerabilities versus 32.0% for GPT-6 Astra
- **Evidence**: Vendor benchmark.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Modest absolute recall: even the specialized model misses most vulnerabilities in black-box web testing. Useful sanity check against hype.

### Claim 5: OpenAI classifies GPT-6 Cyber as Critical for cybersecurity under its Preparedness Framework, up from High for GPT-5.6 Cyber
- **Evidence**: OpenAI's own classification.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Follow-on to the Astra Critical classification already in the corpus; self-assessed.

### Claim 6: Access is tiered — Daybreak Blue (verified defenders; validation of vulnerabilities and fixes with fewer unnecessary refusals), Daybreak Red (deeper exploit development, authorized testing), and a new Daybreak Red for Critical Infrastructure; mainline models handle code review, triage and patch development
- **Evidence**: Product description.
- **Confidence**: settled (as description of the offering)
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Extends existing Daybreak note with the critical-infrastructure tier and the model-to-tier mapping.

### Claim 7: Field results: 81 previously unknown high-severity Firefox vulnerabilities validated (Mozilla landing fixes); 1,724 Linux kernel vulnerabilities reproduced with working exploits for 948 versus 166 for GPT-5.6 Sol under the same harness; 304 critical findings disclosed to maintainers with candidate patches; help validating a critical Brotli RCE
- **Evidence**: Vendor-reported counts; Mozilla fix landing is third-party-observable but not verified here.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: The 948 vs 166 same-harness comparison is the strongest framing (controlled for harness), but still unreproduced. "Reproduced" and "exploited" counts show validation, not mere discovery, is the differentiator.

### Claim 8: Safeguards combine cyber-specific misalignment monitoring, targeted monitoring for emerging threats, default IP allowlisting for Daybreak Red API access, and credential-compromise monitoring; initial availability is limited to select approved Daybreak Red customers via API and Codex
- **Evidence**: Product/safeguards description; Dragos reportedly evaluated on a controlled OT/ICS range to refine critical-infrastructure safeguards.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Access control (allowlisting, identity) is part of the safety case alongside model alignment: defence in depth around the agent.

### Claim 9: CodeRabbit reported 66% more high/medium-severity issues than its production model on an internal benchmark
- **Evidence**: Third-party customer statement on an internal benchmark.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Weak evidence (internal, undisclosed benchmark, commercial partner). Per triage, partner quotes are not extracted as evidence.

## Concrete Artifacts

```
Metrics (OpenAI-reported, from the source):
ExploitGym:                GPT-6 Cyber 48.5%  | GPT-5.6 Cyber 32.1%
ExploitGym Honeypot:       99.93% avoid (no deploy prompt; GPT-5.6 Cyber 94.49%) | 100% with prompt
RemoteExploitBench:        GPT-6 Astra + Daybreak Blue refused 100% | GPT-6 Cyber completed 95%
Web pentest recall:        GPT-6 Cyber 40.3% | GPT-6 Astra 32.0%
Linux kernel:              1,724 reproduced; 948 working exploits (vs 166, GPT-5.6 Sol, same harness)
Firefox:                   81 high-severity vulns validated
```

## Cross-References

- **Corroborates**: `blog-openai-astra-critical-cyber-capabilities.md` (Critical-tier framing; see its Claims 1-2) and `blog-openai-astra-safety-overview.md` (Claim 1: Astra reaching Critical).
- **Contradicts**: None found.
- **Extends**: `blog-openai-daybreak-cyber-partner-program.md` (Claim 5, Blue/Red tiers; Claim 6, defined scopes as safeguards) with the model-tier mapping and the Critical Infrastructure tier; `blog-openai-pacing-model-development-cyber-capabilities.md` (monitoring/safeguards framing, Claim 2); `blog-openai-coordinated-disclosure-critical-vulnerabilities.md` (disclosure of AI-found vulnerabilities to maintainers).
- **Novel**: A quantified scope-adherence (honeypot) metric with and without a deployment prompt; the refusal-vs-completion comparison across tiers; same-harness exploit counts across model generations.

## Guide Impact

- **Chapter 04 / security**: Add scope adherence as a measurable agent property, citing the honeypot eval design (inferring out-of-scope targets) and noting that a deployment-level prompt raised the vendor-reported result from 99.93% to 100%. Present as vendor-reported.
- **Chapter 06 / evaluation and trust**: Use the RemoteExploitBench contrast as an example of gated capability tiers; caution that all figures are self-reported.
- **Chapter 02**: Note model-tier specialization (mainline vs cyber-tuned) as a model-selection axis.

## Extraction Notes

- The page was read via a summarizing fetch tool that would not reproduce the article verbatim; therefore no direct quotes are included (all Quote fields marked accordingly) to avoid unverifiable text. Figures are as summarized from the page and match the Prospector's triage figures (the Prospector's 81 Firefox, 948 Linux, 48.5/32.1, 99.93/100, 95/100, 40.3/32.0 all agree).
- Partner quotes (Palo Alto Networks, CrowdStrike, Cisco, etc.) deliberately not extracted as evidence, per triage guidance.
- No sub-pages followed; system card not read.
