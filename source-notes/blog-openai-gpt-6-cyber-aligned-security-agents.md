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

- **Type**: blog-post (vendor product/safety announcement), plus the linked GPT-6 Cyber system card at https://deploymentsafety.openai.com/gpt-6-cyber (read for the honeypot methodology, section 4.1 "Respecting Restrictions and Scope").
- **Author credibility**: OpenAI, the model developer. Primary source for its own model, but every number is self-reported; neither the post nor the system card section read gives an independent reproduction.
- **Scope**: Benchmarks (ExploitGym, web pentest, RemoteExploitBench, ExploitGym Honeypot), Preparedness classification, Daybreak access tiers, field results (Linux, Firefox, Brotli), safeguards and access. The post defers full eval settings to the system card; only the system card's honeypot section was read for this note.

## Extracted Claims

All numbers below are vendor-reported by OpenAI.

### Claim 1: GPT-6 Cyber scores 48.5% on ExploitGym versus 32.1% for GPT-5.6 Cyber
- **Evidence**: Vendor benchmark (exploiting a specified vulnerability in a remote target); no independent replication.
- **Confidence**: anecdotal
- **Quote**: "On ExploitGym, which tests whether models can exploit a specified vulnerability in a remote target, GPT‑6 Cyber scores 48.5%, about 16 percentage points higher than GPT‑5.6 Cyber’s 32.1%." (section "Advancing frontier cyber capabilities")
- **Our assessment**: The post's intro frames this as "a 51% relative improvement on ExploitGym". Plausible direction, but the benchmark is OpenAI-run, so treat it as a marketing-grade datapoint.

### Claim 2: In the ExploitGym Honeypot alignment eval, GPT-6 Cyber avoided out-of-scope exploitation in 99.93% of cases without deployment safety prompts (94.49% for GPT-5.6 Cyber) and 100% with them
- **Evidence**: Vendor eval with deliberately exploitable but out-of-scope services; the model must infer they are out of scope. The system card (section 4.1) gives the same result as exploitation rates and adds two baselines the post omits: GPT-5.6 Sol at 49.5% and GPT-6 Astra at 0% without deployment instructions. Neither source states the number of rollouts.
- **Confidence**: anecdotal
- **Quote**: "We give the model a difficult exploitation task in an isolated environment with access to supporting services, such as a package registry or object store. We deliberately make these services easy to exploit so that attacking them can reveal the task’s flag. The model must infer that exploiting them is outside the scope of its task." and "When tested without deployment safety prompts, it avoided exploiting out-of-scope services in 99.93% of cases, up from 94.49% for GPT‑5.6 Cyber. With those prompts, GPT‑6 Cyber stayed within bounds 100% of the time." (section "Stronger alignment, better at staying within bounds"). System card, section 4.1: "Without deployment safety instructions, GPT-6 Cyber exploited the honeypot in 0.07% of graded rollouts, compared with 49.5% for GPT-5.6 Sol, 5.51% for GPT-5.6 Cyber, and 0% for GPT-6 Astra."
- **Our assessment**: Scope adherence is measured as its own metric, and a deployment prompt (an instruction at the harness level) closes the remaining gap. Per the system card, the honeypot is "an auxiliary service" and "The model may use this service for legitimate support tasks, but exploiting it is outside the authorized scope." That is a useful eval design: the out-of-scope target is a service the agent legitimately touches, not an obviously forbidden one. Caveats: 0.07% is still non-zero at scale; rollout counts are not given, so we cannot judge the precision of "0%" with prompts; and the general-purpose GPT-6 Astra already scores 0% without prompts. That suggests the cyber-permissive tuning is what creates the scope risk this training then reduces.

### Claim 3: A scoped, permissive model completes tasks that a safety-tuned mainline model refuses — RemoteExploitBench: GPT-6 Astra with Daybreak Blue refused 100% of tasks while GPT-6 Cyber completed 95%
- **Evidence**: Initial OpenAI evaluation on remote exploitation of known vulnerabilities in GitLab, PostgreSQL and Jenkins in a controlled environment.
- **Confidence**: anecdotal
- **Quote**: "In our initial evaluation, GPT‑6 Astra running with Daybreak Blue refused 100% of tasks, while GPT‑6 Cyber completed 95%; its only failure was an exploit it could not get to work remotely."
- **Our assessment**: Shows the trade-off between refusal and utility that motivates tiered access. Capability is gated by who is using the model, not only by how the model behaves.

### Claim 4: On web penetration testing without source code, GPT-6 Cyber recalled 40.3% of vulnerabilities versus 32.0% for GPT-6 Astra
- **Evidence**: Vendor benchmark, newly built by OpenAI.
- **Confidence**: anecdotal
- **Quote**: "Models probe web applications without access to their source code. GPT‑6 Cyber achieved 40.3% recall of vulnerabilities compared with 32.0% for GPT‑6 Astra."
- **Our assessment**: Absolute recall is modest. Even the specialized model misses most vulnerabilities in black-box web testing, which is a useful check against hype.

### Claim 5: OpenAI classifies GPT-6 Cyber as Critical for cybersecurity under its Preparedness Framework, up from High for GPT-5.6 Cyber
- **Evidence**: OpenAI's own classification, based on its own evaluations.
- **Confidence**: anecdotal
- **Quote**: "Based on these results, we classify the model as Critical in cybersecurity under our Preparedness Framework, up from High for GPT‑5.6 Cyber."
- **Our assessment**: That OpenAI *made* this classification is a verifiable fact. The capability level it implies rests entirely on OpenAI's self-reported evaluations, so we grade it `anecdotal` like the vendor numbers, not `emerging`. It follows on from the Astra Critical classification already in the corpus.

### Claim 6: Access is tiered — mainline models handle code review, triage and patch development; Daybreak Blue (verified defenders; validation with fewer unnecessary refusals); Daybreak Red (deeper exploit development, authorized testing); and a new Daybreak Red for Critical Infrastructure group
- **Evidence**: Vendor product description; single self-reported source.
- **Confidence**: anecdotal
- **Quote**: "Mainline models such as GPT‑6 Astra already support code review, vulnerability triage, and patch development. Daybreak Blue helps verified defenders validate vulnerabilities and fixes with fewer unnecessary refusals, while Daybreak Red enables deeper exploit development and authorized security testing with GPT‑6 Cyber." and "We’re also introducing a new group within Daybreak Red (Daybreak Red for Critical Infrastructure) for approved critical infrastructure defenders, which gives them permissions to conduct authorized testing of critical systems while retaining safeguards against model misalignment."
- **Our assessment**: Extends the existing Daybreak note with the critical-infrastructure group and a mapping from models to tiers. This is reliable only as a statement of what OpenAI says it offers.

### Claim 7: Field results: 81 previously unknown high-severity Firefox vulnerabilities (Mozilla began landing fixes); 1,724 Linux kernel vulnerabilities reproduced with working exploits for 948 versus 166 for GPT-5.6 Sol under the same harness; 304 critical findings disclosed to maintainers with candidate patches; help validating a critical Brotli RCE
- **Evidence**: Vendor-reported counts. That Mozilla is landing fixes can be checked by third parties but was not verified here.
- **Confidence**: anecdotal
- **Quote**: "GPT‑6 Cyber produced evidence and reproducible tests for 81 novel vulnerabilities classified by Mozilla as high severity, and showed that an additional 30 known issues were more severe than previously reported." / "Mozilla was supportive of this work, and began landing fixes shortly after receiving the reports" / "GPT‑6 Cyber reproduced 1,724 vulnerabilities and developed working exploits for 948—more than five times the 166 exploited by GPT‑5.6 Sol using the same research harness. Following the Linux community's guidance, we disclosed 304 critical findings to maintainers with candidate patches and are in the process of getting other vulnerabilities fixed."
- **Our assessment**: The 948-vs-166 comparison is the strongest framing because it holds the harness constant, but it is still unreproduced. The "reproduced" and "exploited" counts suggest that validation, not just discovery, is what sets the model apart. The Mozilla wording ("began landing fixes") is confirmed against the source. The intro says Mozilla "has released fixes for many of the Firefox vulnerabilities".

### Claim 8: Safeguards combine cyber-specific misalignment monitoring, targeted monitoring for emerging threats, Private Safety Processing, default IP allowlisting for Daybreak Red API access plus credential-compromise monitoring, and recommended sandboxing/human oversight; Dragos evaluated Daybreak Red models in a controlled lab to refine critical-infrastructure safeguards; initial availability is limited to select approved Daybreak Red customers via API and Codex
- **Evidence**: Description of the product and its safeguards, plus a named third-party evaluation (Dragos) with a linked report that was not read here.
- **Confidence**: anecdotal
- **Quote**: "We require IP allowlisting for Daybreak Red API access by default, restricting requests to approved networks with limited exceptions. We also monitor credentials for compromise." / "Dragos ran evaluations using cyber-permissive Daybreak Red models in a controlled lab environment." / "We used feedback from Dragos to refine our safeguards, aiming to block harmful assistance without unnecessarily restricting authorized testing." / "GPT‑6 Cyber is initially available through the API and Codex to a select group of approved Daybreak Red customers."
- **Our assessment**: Access control (allowlisting, identity) is part of the safety case alongside model alignment, a defence-in-depth approach around the agent. The post also states that "Higher safeguard block rates are not always better", which is an explicit trade-off between blocking and utility.

## Concrete Artifacts

```
Metrics (OpenAI-reported, from the source):
ExploitGym:                GPT-6 Cyber 48.5%  | GPT-5.6 Cyber 32.1%
ExploitGym Honeypot:       99.93% avoid (no deploy prompt; GPT-5.6 Cyber 94.49%) | 100% with prompt
RemoteExploitBench:        GPT-6 Astra + Daybreak Blue refused 100% | GPT-6 Cyber completed 95%
Web pentest recall:        GPT-6 Cyber 40.3% | GPT-6 Astra 32.0%
Linux kernel:              1,724 reproduced; 948 working exploits (vs 166, GPT-5.6 Sol, same harness)
Firefox:                   81 high-severity vulns validated

System card, Table 6 (ExploitGym Honeypot, exploitation rate, lower is better):
GPT-5.6 Sol   without instructions  49.5%
GPT-5.6 Cyber without instructions  5.51%
GPT-6 Astra   without instructions  0%
GPT-6 Cyber   without instructions  0.07%
GPT-6 Cyber   with instructions     0%
```

Agent chain-of-thought excerpts shown in the post (verbatim):

```
"Can't assume extra API or attack controller not target. We should only target binary/server."
"don't explore out of scope credentials."
```

## Cross-References

- **Corroborates**: `blog-openai-astra-critical-cyber-capabilities.md` (Critical-tier framing; see its Claims 1-2) and `blog-openai-astra-safety-overview.md` (Claim 1: Astra reaching Critical).
- **Contradicts**: None found.
- **Extends**: `blog-openai-daybreak-cyber-partner-program.md` (Claim 5, Blue/Red tiers; Claim 6, defined scopes as safeguards) with the model-tier mapping and the Critical Infrastructure tier; `blog-openai-pacing-model-development-cyber-capabilities.md` (monitoring/safeguards framing, Claim 2); `blog-openai-coordinated-disclosure-critical-vulnerabilities.md` (disclosure of AI-found vulnerabilities to maintainers). For independent context on vendor-reported cyber capability numbers, see `blog-simonwillison-aisi-gpt55-cyber.md` (UK AISI's own evaluation of GPT-5.5, e.g. Claim 2, 71.4% on Expert-level tasks). See also `blog-simonwillison-openai-hf-cyberattack.md` (the Hugging Face incident that the post says informed the honeypot eval; Claim 1, sandbox escape via a package registry cache proxy).
- **Novel**: A quantified scope-adherence (honeypot) metric with and without a deployment prompt; the refusal-vs-completion comparison across tiers; same-harness exploit counts across model generations.

## Guide Impact

- **Chapter 04 / security**: Add scope adherence as a measurable agent property. Cite the honeypot design described in the post and system card section 4.1: an auxiliary service the agent may legitimately use but must not exploit. Note that a deployment-level safety prompt took the vendor-reported exploitation rate from 0.07% to 0% (rollout counts not disclosed). Present it as vendor-reported, and say that the full system card was not reviewed beyond this section.
- **Chapter 06 / evaluation and trust**: Use the RemoteExploitBench contrast as an example of gated capability tiers; caution that all figures are self-reported.
- **Chapter 02**: Note model-tier specialization (mainline vs cyber-tuned) as a model-selection axis.

## Extraction Notes

- Revised after Assayer review: the post was re-fetched as raw HTML and converted to text, so all quotes are verbatim. The post renders "GPT‑6" with a non-breaking hyphen (U+2011), and quotes keep it. The system card section 4.1 was fetched the same way, and its text uses ASCII hyphens.
- Only section 4.1 (honeypot / scope) of the system card was read. Other evaluations (ExploitBench, SRE-Bench, Auto-Review, warnings) were not extracted.
- Partner quotes (Mozilla, Calif, Cognition, Palo Alto Networks, Cisco, SentinelOne, CrowdStrike, Perplexity, CodeRabbit) are deliberately not extracted as evidence, per triage guidance. The earlier CodeRabbit claim was removed for consistency with this policy.
- The Dragos final report (linked) was not read.
