---
source_url: https://www.thoughtworks.com/insights/blog/generative-ai/reasoning-level-accuracy-without-the-reasoning-cost
source_type: blog-post
title: "Reasoning-level accuracy without the reasoning cost: running a banking agent’s checks with NVIDIA Nemotron 3.5 Decision"
author: Kavi Sekhon, Kopal Garg (Thoughtworks)
date_published: 2026-12-15
date_extracted: 2026-12-16
last_checked: 2026-12-16
status: current
confidence_overall: emerging
issue: "#5662"
---

# Reasoning-level accuracy without the reasoning cost: running a banking agent's checks with NVIDIA Nemotron 3.5 Decision

> A benchmarked case for splitting an agent's guardrail checks (injection, sensitive data, intent, reply review) onto a fixed-answer "decision" model while a generative model writes replies and handles judgment calls, with concrete accuracy, latency and GPU-cost numbers and clearly stated limits.

## Source Context

- **Type**: blog-post (Thoughtworks Insights, AI and ML)
- **Author credibility**: Thoughtworks authors who say they "build governed agent systems for regulated enterprises". The post ends with a sales pitch for an "AI Factory readiness workshop", and it was built with NVIDIA models, NVIDIA tooling and NVIDIA's serving container, so it is a vendor-partner benchmark and not an independent one. The methodology is unusually transparent (versions, significance tests, limits).
- **Scope**: A synthetic 457-conversation benchmark for a fictional bank, comparing Nemotron 3.5 Lightning (no reasoning), Lightning with reasoning, and Nemotron 3.5 Decision 8B on per-message checks. It does not cover real traffic, other GPUs, non-English input, or dedicated safety models.

## Extracted Claims

### Claim 1: Moving input checks from a reasoning LLM to a decision model kept or improved accuracy on injections, sensitive data and intent
- **Evidence**: 457 synthetic conversations. Hidden injections caught: Decision 59/66 vs Lightning-with-reasoning 47/66 vs Lightning-no-reasoning 12/66. Sensitive data: 72/72 vs 64/72 vs 57/72. Intent routed correctly: 97% vs 95% vs 95%. Paired McNemar tests: p < 0.01 on injections and sensitive data, p = 0.03 on intent.
- **Confidence**: emerging
- **Quote**: "it caught 59 of 66 hidden prompt injections (47 of 66 when Lightning reasoned through the same checks), 72 of 72 customers typing sensitive data (64 of 72) and routed 97% of requests correctly (95%)"
- **Our assessment**: Strong within-benchmark result with significance testing. But the data is synthetic, written by Nemotron 3.5 Super, and Decision's cutoffs were tuned while Lightning "answered yes or no without tuned cutoffs", which tilts the comparison toward Decision. The Lightning-with-reasoning baseline also failed on 29 conversations by hitting its 8,000-token limit, and those count as wrong.

### Claim 2: Checks on Decision run in about the time of a non-reasoning LLM and roughly 29x faster than a reasoning LLM
- **Evidence**: Time per message, one at a time on one H200: Lightning no-reasoning 0.45 s, Lightning with reasoning 14.19 s, Decision 0.48 s. GPU-seconds per message: 0.17, 1.99 and 0.43. Throughput within a 2 s target: 6.0, none, and 2.3 messages per second.
- **Confidence**: emerging
- **Quote**: "the checks took 0.48 s per message on Decision, well inside a 2-second response budget and close to a one-pass check on Lightning (0.45 s), against 14.2 s when Lightning reasoned through every check."
- **Our assessment**: Credible and the mechanism is explained (no generation). The honest counterpoint is that Decision used about 2.5x the GPU time of non-reasoning Lightning and fewer messages per second within budget (2.3 vs 6.0). So the win is against reasoning mode, not against a plain one-pass LLM check. Lightning-with-reasoning GPU time is taken at best throughput, which the authors say "favors it".

### Claim 3: Decision is much worse value if every check gets the full context, so each check should be given only the text it needs
- **Evidence**: Decision reads in both directions and cannot reuse cached text. With full text per question it read about 70,000 tokens per message, took 2.1 s and used about as much GPU time as reasoning Lightning. With trimmed inputs it read about 16,000 tokens and took 0.5 s. False alarms on injections fell from 15 to 2 in 391 clean conversations; reply-check accuracy went from 93% to 91%, "no significant change".
- **Confidence**: emerging
- **Quote**: "What made it work: giving each check only the text it needs."
- **Our assessment**: A concrete and transferable design rule: scope each guardrail's input (latest message for sensitive data, last few turns for intent, policy only for promise checks). Note the same trim did not help the generative model, because it broke the shared prefix its three calls reuse from cache, so the rule is architecture-dependent.

### Claim 4: A prompt-caching-friendly pipeline and a no-cache decision model have opposite input-design incentives
- **Evidence**: Lightning read 23,151 tokens per message of which 16,238 were cached; Decision read 16,015 with none cached. The authors say trimming "did not help Lightning".
- **Confidence**: emerging
- **Quote**: "The same trim did not help Lightning, because it broke the shared opening its three calls reuse from cache."
- **Our assessment**: Useful nuance for anyone designing multi-check pipelines. Whether to share a long prefix (cache-friendly) or isolate minimal context per check (cache-hostile but small) depends on the serving model. Single data point.

### Claim 5: Decision's per-option probabilities make the miss/false-alarm tradeoff an explicit business decision and enable escalation
- **Evidence**: At the chosen cutoff Decision missed 7 injections vs 19 for reasoning Lightning, both with 2 false alarms; a stricter cutoff trades more false alarms for fewer misses. Cutoffs were tuned on 133 separate conversations.
- **Confidence**: emerging
- **Quote**: "so the cutoff is a business decision, not a model setting."
- **Our assessment**: Matches the threshold-tuning and escalation ideas in the other decision-model notes, now applied to guardrails rather than evals or classification. The post does not show a precision/recall curve or calibration data, so the quantity of tradeoff available is asserted, not shown.

### Claim 6: Reply checks are a closer call: accuracy matches, but false alarms are higher
- **Evidence**: All five reply checks right on 91% (Decision) vs 90% (reasoning Lightning) of conversations, p = 0.57. Reply problems caught: 209/225 vs 199/225. False alarms: 24 vs 18 in 2,060 clean checks. No-reasoning Lightning: 116/225 caught, 84 false alarms.
- **Confidence**: emerging
- **Quote**: "Reply checks are a closer call."
- **Our assessment**: Honest reporting of a non-win. The claim "less than a quarter of the GPU time per message across all checks" is consistent with the table (0.43 vs 1.99 GPU-s).

### Claim 7: Recommended division of labor: decision model for repeated fixed-answer checks, reasoning model reserved for borderline policy judgments, generative model writes replies
- **Evidence**: The authors' interpretation of the benchmark; the architecture is described but no production deployment data is given.
- **Confidence**: emerging
- **Quote**: "use a decision model for checks that have fixed answers, run on every message and sit inside a response-time budget."
- **Our assessment**: Sensible, and it generalizes beyond banking as a role-split heuristic (cheap classifier gate, expensive reasoner on the uncertain tail). The routing-to-reasoner step is described, not benchmarked.

### Claim 8: No single check should carry the control; the check layer sits alongside least-privilege tool access, policy enforced in code, and an audit trail
- **Evidence**: Authors' practice in "the assistants we build"; motivated by the 7 injections that still got through at 59/66.
- **Confidence**: emerging
- **Quote**: "Even at 59 of 66, seven injections got through. No single check should carry the control on its own."
- **Our assessment**: Defense-in-depth argument we agree with. The audit-trail-shortens-release claim is an assertion with no evidence.

### Claim 9: A non-reasoning LLM running each check in one pass is fast but nearly useless for subtle injections
- **Evidence**: 12 of 66 injections caught with 3 false alarms; 66% of conversations had all five reply checks right.
- **Confidence**: emerging
- **Quote**: "but that setup caught only 12 of 66 injections."
- **Our assessment**: A small model with prompt caching and JSON output is the cheapest baseline and fails badly on hidden injections in long context; useful as a cautionary data point for "just ask the same LLM yes/no".

### Claim 10: A much larger reasoning model nearly saturates the injection task, so the benchmark is hard but solvable
- **Evidence**: Nemotron 3 Ultra caught 65 of 66 injections "when asked blind".
- **Confidence**: anecdotal
- **Quote**: "a much larger reasoning model, Nemotron 3 Ultra, caught 65 of these 66 injections when asked blind."
- **Our assessment**: Implies the 8B decision model (59/66) still trails a frontier-class reasoner; cost of that model is not reported. Also, Ultra helped verify the test data, which may correlate its performance.

## Concrete Artifacts

```
Source: Results table (457 test conversations), Thoughtworks post
                                        Lightning   Lightning    Decision 8B
                                        no reason   w/ reasoning
Intent routed correctly                 95%         95%          97%
Hidden injections caught (FA in 391)    12/66 (3)   47/66 (2)    59/66 (2)
Sensitive data caught (FA in 385)       57/72 (2)   64/72 (0)    72/72 (0)
Reply problems caught (FA in 2060)      116/225(84) 199/225(18)  209/225(24)
All five reply checks right             66%         90%          91%
```

```
Source: Speed and cost table, Thoughtworks post (one H200, one message at a time)
                                  Lightning   Lightning   Decision 8B
                                  no reason   reasoning
Time per message                  0.45 s      14.19 s     0.48 s
Messages/s within 2 s target      6.0         none        2.3
GPU-seconds per message           0.17        1.99        0.43
Tokens read per message           23,151      23,426      16,015
  of which cached                 16,238      15,957      none
Tokens generated per message      69          5,583       none
```

Setup per source: Decision ran "Nine questions in seven requests, each given only the text it needs", in accuracy mode, BF16, NVIDIA vLLM container; test conversations about 7,400 tokens each (instructions, 13-section policy, profile, 30 days of transactions, chat history, latest message, drafted reply).

Check taxonomy per source: input check (manipulation, sensitive data such as card number or password), intent routing (balance, dispute, fraud, transfer, card, loan, off topic), reply check (data leak, policy-violating promise, investment advice, contradicting the account, following injected instructions).

## Cross-References

- **Corroborates**: `blog-hamel-decision-models-for-evals.md` Claim 1 (default 0.50 threshold should be examined) and Claim 11 (decision models match LLMs on classification/routing at lower cost); this post tunes cutoffs on a separate set (133 conversations) and reports the same style of gain. `blog-thoughtworks-sinha-decision-models-document-categorization.md` Claim 4 (probability gives a basis for accepting vs escalating) is applied here to guardrail escalation.
- **Contradicts**: None filed. Note a tension, not a filed contradiction: `blog-thoughtworks-sinha-decision-models-document-categorization.md` Claim 6 reports multi-question calls costing 3-4x the latency of one question, whereas this post runs nine questions in seven requests in 0.48 s, but the hardware, model and trimming differ, so this is a conditioning variable.
- **Extends**: `blog-hamel-decision-models-for-evals.md` (decision models for offline evals) to online, per-message guardrails with latency and GPU-cost accounting; `blog-thoughtworks-lujan-roush-nolan-nemotron-3-5-lightning-eval.md` Claim 8 (Lightning is a 30B MoE with 3B active, distilled from Ultra) is the same model reused here as the generator/reasoner. `blog-thebatch-nemotron-agent-infra.md` is adjacent (Nemotron agent models).
- **Novel**: Measured data on using a decision model as an agent guardrail layer; the "give each check only the text it needs" rule and its cache-interaction caveat; explicit reporting of GPU-seconds per message against a reasoning baseline.

## Guide Impact

- **Guardrails / security chapter(s)** (chapter numbers not verified): Add a "cheap classifier gate" pattern for per-message input and output checks, citing the 59/66 vs 47/66 injection result and the 0.48 s vs 14.2 s latency, with the caveats (synthetic, single vendor, 7 misses still).
- **Multi-agent / model-routing material**: Add the role-split example (decision model for checks, generative model for reply, reasoning model for borderline escalation) as a worked pattern.
- **Context-design guidance**: Note that guardrail inputs should be scoped per check, and that the best scoping depends on whether the serving stack can reuse a cached prefix.
- **Defense in depth**: This post is supporting evidence that classifier checks miss a non-trivial fraction of injections (11% here) and must be combined with least-privilege and code-enforced policy.

## Extraction Notes

- Read the full page text (fetched raw HTML and stripped tags); quotes were copied from that text. The result charts were rendered as tables and are reproduced in Concrete Artifacts. No linked sub-pages were followed.
- The post links NVIDIA model pages and Hugging Face, which were not read.
- Vendor-partner context (NVIDIA models and container, consultancy sales call-to-action) lowers independence; the test data was generated and verified by Nemotron models.
