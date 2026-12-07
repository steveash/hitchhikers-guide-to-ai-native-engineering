---
source_url: https://wiz.io/blog/black-october-for-ai-developer-platforms
source_type: failure-report
title: "\"Black October\" for AI Developer Platforms"
author: Benjamin Read, Rami McCarthy (Wiz Research)
date_published: 2026-10-30
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: emerging
issue: "#5226"
---

# "Black October" for AI Developer Platforms

> Wiz's cross-vendor roundup of a month of incidents at AI developer platforms, with a forensic case study of how stolen enterprise Bedrock keys were validated, resold and drained at scale (LLMJacking). It shows the AI-provider API key sitting in a platform's environment variables is now the primary theft target.

## Source Context

- **Type**: failure-report (security-vendor roundup, partly firsthand telemetry, partly aggregating vendor disclosures). Page is a living document: the timeline was appended through 11-10 although the publish date is 2026-10-30.
- **Author credibility**: Wiz Research (Read, McCarthy), a cloud security vendor with direct visibility into customer cloud logs. The downstream-abuse case studies are firsthand Wiz observation; the incident list and root causes are second-hand from vendor disclosures. Wiz sells threat-intel products (commercial interest).
- **Scope**: The incident list, the shared pattern, two anonymized customer key-abuse cases, two reseller operations, an IOC table. Does NOT give per-vendor technical write-ups (links out), has no recommendations/remediation section, and does not establish who the original attacker(s) were.

## Extracted Claims

### Claim 1: At least nine AI developer platforms disclosed incidents in October 2026, and the list grew to roughly sixteen by 11-10
- **Evidence**: Dated list on the page. Original nine: Fireworks AI (Oct 6), Andromeda (Oct 9), Zeabur (Oct 14), Lightning AI (Oct 15), OpenCode (Oct 16–17), Railway (Oct 20), Warp (Oct 23), CommandCode (Oct 28), Northflank (Oct 30). Appended updates: Brev (NVIDIA), Trigger.dev, Chainstack, kernel.sh, Blacksmith, Tensorlake, NEAR AI, a second Fireworks incident (Oct 24), Notion downstream impact; a RunPod incident only as "social media reports". Counting only vendors with their own disclosure listed, the post-update total is 16 distinct platforms.
- **Confidence**: emerging (count is solid; causal linkage is not)
- **Quote**: "At least nine AI Developer Platforms have disclosed incidents over the course of the month:"
- **Our assessment**: The issue's "nine" matches the original headline; the page itself later lists more. Wiz is careful to say there is no single vulnerability linking them, so "one campaign" is an inference, not a finding.

### Claim 2: Where root causes are stated, they are credential access, not a shared bug
- **Evidence**: Fireworks, Zeabur, Lightning attribute to credential access; Lightning had earlier been hit by a supply chain attack in the Mini-Shai Hulud campaign; Railway "privilege escalation in our build infrastructure"; Warp a third-party vendor dependency; OpenCode a "legacy system". Later updates: Fireworks' second incident via breach of a "third-party cloud provider that hosted Fireworks R&D machines"; NEAR AI via "a remote code execution vulnerability in SGLang"; Tensorlake via "an upstream provider".
- **Confidence**: emerging (most incidents "still being analyzed")
- **Quote**: "Fireworks, Zeabur, and Lightning all attribute their incident root causes to credential access."
- **Our assessment**: The recurring shape is stolen/over-scoped credentials plus third-party and legacy dependencies, which is a toolchain/supply-chain failure rather than novel AI exploitation. Consistent with the Railway postmortem's chain.

### Claim 3: All public reports describe targeted hunting of stored environment variables that grant AI access
- **Evidence**: Wiz's synthesis across vendor reports. Corroborated in detail by Railway's database logs (see cross-references).
- **Confidence**: emerging
- **Quote**: "All public reports highlight targeted exploitation, explicitly hunting stored environment variables, with a focus on those granting AI access."
- **Our assessment**: Credible and actionable: platforms that hold customers' provider keys (BYOK, build env vars, CI secrets) are the high-value target; keys should not sit in plain environment variables where one breach reveals all.

### Claim 4: Several vendors report an "agent swarm" attack; two attribute theirs to distillation
- **Evidence**: Fireworks, OpenCode, Warp report indications of "agent swarm" attacks; Andromeda calls it part of an "industry-wide attack"; OpenCode and CommandCode attribute to attempted "distillation". Wiz ties this to recent reports on agentic attacks.
- **Confidence**: anecdotal (vendor characterizations; no artifacts shown on the page)
- **Quote**: "Fireworks, OpenCode, and Warp have all reported indications of an “agent swarm” attack."
- **Our assessment**: Treat "agent swarm" as the vendors' label for fast, parallel, automated intrusion tempo; the page does not show evidence of how it was identified.

### Claim 5: Stolen enterprise keys were first validated within 30 minutes of credential theft, via a single InvokeModel sweep with model fallback
- **Evidence**: Two Wiz-observed cases whose keys were stolen from vendor breaches. Identical first unauthorized activity: one InvokeModel from a residential IP in a one-minute sweep across multiple organizations; requested "Claude Fable 5.1", failed, fell back to Opus 5.5, which worked. Afterwards a small Go client sent 14–120 calls/day in lockstep (a keep-alive validity check).
- **Confidence**: emerging (firsthand telemetry, two cases)
- **Quote**: "It was a single InvokeModel from a residential IP address, in a one-minute sweep that tested stolen keys across multiple organizations."
- **Our assessment**: Strong detection insight: a never-before-seen source IP making one model call, especially one for a model the key is not normally used for, is a high-signal alert. The sub-30-minute window means rotation after notification is late; revoke on suspicion.

### Claim 6: Key policy scope decided blast radius: an over-broad `global.*` key was drained at ~800k calls, a `us.*`-restricted key was throttled
- **Evidence**: Case A: about 800k Bedrock calls over thirty hours, ~90% succeeded, only ~6% throttled because the policy allowed `global.*` cross-region inference profiles and the actor routed everything through them; Opus models were three quarters of successful calls. Case B: key restricted to `us.*` profiles; the reseller pool initially failed requesting `global.*`, then a checker found the working `us.*` IDs; ~1.7 million calls in thirteen hours from one Level 3 address, over a million successful, the rest throttled by regional quotas.
- **Confidence**: emerging
- **Quote**: "The key's policy allowed global.* cross-region inference profiles, and the actor routed every call through them."
- **Our assessment**: Scoping slowed but did not stop the attacker (the restricted key still yielded >1M successes in 13 hours). Policy scope plus quotas/spend caps are throttles, not defenses; only fast revocation ends it. Note also the comparison is confounded (different duration, different accounts).

### Claim 7: The abuse followed a recon-then-flood playbook with reusable tooling
- **Evidence**: Case A: catalog probe of one call per model across vendors via rotating proxy pool, then a `boto3` script enumerating Bedrock and EC2 quotas, then bulk traffic 22 seconds later. Case B: same script "down to the version string" later probed that key.
- **Confidence**: emerging
- **Quote**: "It was the same script, down to the version string, that had probed Case A."
- **Our assessment**: Shared tooling across two independently stolen keys suggests one operator or a shared kit; it also yields a concrete detection pattern (quota enumeration immediately preceding bulk calls).

### Claim 8: The traffic profile looks like resold coding-agent usage and the two cases alone likely cost over $100k at list price
- **Evidence**: Typical calls had a handful of uncached input tokens and a few hundred output tokens (prompt-caching signature); a long tail carried tens of thousands of uncached input tokens (many end users behind a reseller).
- **Confidence**: emerging (list-price estimate by Wiz)
- **Quote**: "At list price, these two cases alone likely ran up over $100k in usage."
- **Our assessment**: Cost exposure from one leaked key is large and fast. Relevant to the economics framing: an unmonitored agent key is an uncapped liability.

### Claim 9: A resale market (LLM brokers) is what makes platform breaches monetizable, and multiple actors held the same keys
- **Evidence**: Actor "momo" around 23.106.46.239 had access to both cases' keys, hosts llm-routing.com (USDT payment), hosted an "ARTEX" autonomous penetration testing console page on Oct 8, and was named by Zeabur as part of their compromise; ran key checks and attempted a `PutAccountDataRetention` call with the Case B key. "Xingjiabi" (xingjiabiapi.org, 38.246.114.118) ran permission checks after high-volume abuse had begun and runs a "distillation behaviour detection" page scoring users.
- **Confidence**: emerging, explicitly hedged by Wiz
- **Quote**: "While we cannot definitively tie this operation to the “flood” of abuse documented above, the operator did have access to the stolen keys."
- **Our assessment**: Keep the link between resellers and the original breaches hedged: Wiz establishes only that these operators had and tested the keys. The ARTEX tie-in is interesting because Railway's report (via Wiz) cites a harness "similar to ARTEX".

### Claim 10: Impact outside enterprise keys is only anecdotal
- **Evidence**: Social-media reports of ~$371,000 crypto theft from keys stored in Railway, and consumer bills in the hundreds to thousands of dollars from stolen OpenCode access.
- **Confidence**: anecdotal
- **Quote**: "Reports on the impact of these attacks have so far been limited to anecdotal reports on social media, which include:"
- **Our assessment**: Do not cite the $371k figure as established; Wiz itself labels it alleged.

## Concrete Artifacts

IOC table (Wiz; "These IPs were used to test stolen keys and are suspected to be linked to LLM token abuse and resale. We do not have evidence that links them directly to the “Black October” attacks mentioned in this blog."):

```
Indicator         Use                                              Observed Activity
23.106.46.239     Reported by Zeabur and later used for cred check 10/26 - 10/29
38.246.114.118    Checked permissions on several stolen keys       10/25 - 10/29
104.243.32.50     Checked permissions on several stolen keys       10/19 - 10/30
31.57.201.201     Identified using multiple stolen keys            10/18 - 10/25

Shared pools used for Bedrock abuse (IPs rotated):
PEG TECH   AS54600, AS398823   09/10 – 10/28
Alibaba(US) AS45102            9/10 – 10/25
Scloud     AS142002            10/03 – 10/28
Sharktech  AS46844             09/10 – 10/23
Level 3    AS10753             09/11 - 10/29
```

Abuse sequence (paraphrased from Case A/B sections, not a quote):
```
t+<30min  single InvokeModel from residential IP, multi-org sweep, model fallback
days      14-120 calls/day lockstep keep-alive from small Go client
+4d (A)   rotating proxy catalog probe, 1 call per model across vendors
          -> boto3 script lists Bedrock + EC2 quotas -> bulk traffic 22s later
+7d (B)   reseller pool tries global.* (fails on us.*-only policy) -> finds us.* -> flood
```

## Cross-References

- **Corroborates**: `failure-railway-october-build-escape-to-kms-decrypt.md` Claim 5 (Railway's database logs show the attacker "specifically prioritizing AI provider keys" by regex on variable names), which independently supports this note's Claim 3. Its Claim 6 attributes the "abliterated models and harness similar to ARTEX" characterization to Wiz; this note supplies the ARTEX console page observed on momo's infrastructure (Claim 9) as the likely basis, still unverified as attacker identity. Its Claim 10/11 (JIT scoped, push-only credentials) are the vendor-side remedy to the exposure this note documents.
- **Extends**: `failure-wiz-agent-framework-pypi-compromise.md` (same Wiz authors; credential stealers targeting developer toolchains) by showing where stolen developer/CI credentials end up: resale markets and bulk inference abuse.
- **Contradicts**: none found. No existing note makes an opposing claim, so no contradiction issue was filed.
- **Novel**: Cross-vendor incident count and timeline; the LLMJacking lifecycle (sub-30-minute validation, keep-alive, catalog probe, quota recon, flood) with concrete numbers; the `global.*` vs `us.*` inference-profile scoping outcome; the reseller/broker market; the IOC list.

## Guide Impact

- **Security chapter (`guide/security.md`)**: Add a short section on attacks against the AI developer toolchain and platforms: treat provider API keys as high-value theft targets; cite this note for the October 2026 incident cluster and the key lifecycle (Claims 3, 5, 6). Recommend per-key policy restriction (specific inference profiles/models), spend and quota caps, and alerting on first-seen-IP InvokeModel calls; also state that scoping only throttles (Claim 6), so revocation speed matters.
- **Guardrails chapter (`guide/guardrails.md`)**: If key-scope controls are discussed, add that restricted keys were still exploited (>1M successful calls) so quota/budget limits are a required companion to scope. Hedge: single case, confounded.
- **Economics chapter**: One sentence that a leaked agent key can burn >$100k at list price in a day or two (Claim 8), citing as an upper-bound anecdote.
- Do not present the IOC IPs as attributed to the platform breaches; Wiz explicitly does not.

## Extraction Notes

- Read the full page from the raw HTML (summarizing fetch was too lossy); all quotes were copied from it. The page has no recommendations section, so none are attributed to Wiz; guide recommendations above are ours.
- Did not follow vendor disclosure links (each is a primary source better captured separately; Railway already has its own note).
- The issue body's "nine incidents" is the original headline count; the page lists more via updates (Claim 1). Some page images (timeline visualization, token-usage breakdowns) are not extractable as text.
- Model names in the source (Fable 5.1, Opus 5, 5.5, 4.8, GPT-6 Astra) are quoted as the source gives them.
