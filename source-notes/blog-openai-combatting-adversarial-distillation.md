---
source_url: https://openai.com/index/combatting-adversarial-distillation
source_type: blog-post
title: "Combatting adversarial distillation"
author: OpenAI (no individual author listed)
date_published: 2026-11-20
date_extracted: 2026-12-20
last_checked: 2026-12-20
status: current
confidence_overall: emerging
issue: "#5779"
---

# Combatting adversarial distillation

> OpenAI's vendor-side account of adversarial distillation as a safety problem: an internal study suggesting exact reasoning traces transfer more cyber capability than summaries, a layered defense (request-level plus campaign-level), and vendor-reported red-team numbers (extraction attack success 54.0% to 0.2%).

## Source Context

- **Type**: blog-post (vendor safety/policy post on openai.com)
- **Author credibility**: OpenAI, speaking as the model developer with access to its own training runs, red-team data and account-enforcement telemetry. All numbers come from OpenAI's internal evaluations and are not independently validated. The post also has a policy-advocacy component (national security, legislation).
- **Scope**: Covers why distillation is a safety issue, the exact-trace vs. summary-trace transfer study, request-level and campaign-level defenses, reported metrics, national-security framing, and recommendations for other developers. It does not publish the study's full methodology, model sizes, or raw data, and the fetch tool gave only a partial verbatim view of the page (see Extraction Notes).
- **Section headings** (as returned by the fetch): Why distillation is a safety issue; The importance of protecting exact reasoning traces for cyber safety; Defenses that reinforce one another (Protecting individual requests and responses; Investigating and disrupting coordinated campaigns); Measuring progress (Resistance to reasoning extraction; Campaign detection and enforcement); The national security implications of adversarial distillation; How others can build on this work.

## Extracted Claims

### Claim 1: Adversarial distillation is framed as a safety problem because copied capabilities lack the original model's safeguards
- **Evidence**: Authority (vendor statement); concern is stated to be greatest in dual-use domains such as cybersecurity and biology.
- **Confidence**: emerging
- **Quote**: "Adversarial distillation creates a path for bad actors to reproduce these capabilities without appropriate safeguards."
- **Our assessment**: A coherent threat model: the harm is not IP loss alone but safeguard-free capability. Plausible, though the post offers no public example of a distilled model causing harm.

### Claim 2: In OpenAI's internal study, students trained on exact reasoning traces generally outperformed students trained on reasoning summaries after supervised fine-tuning
- **Evidence**: Internal study; both students started from the same pretrained model, trained on Astra-teacher coding and cyber trajectories (per the Prospector's triage and the page).
- **Confidence**: emerging
- **Quote**: "the student trained on exact reasoning traces generally outperformed the student trained on reasoning summaries"
- **Our assessment**: Intuitive and consistent with trace-based distillation literature. Unreviewed, no sample sizes or benchmark names available to us.

### Claim 3: After a light round of RL, the exact-trace student still scored higher at the largest inference budget, but the summary-trained student scored higher at lower budgets
- **Evidence**: Same internal study; RL was in cybersecurity and coding environments.
- **Confidence**: emerging
- **Quote**: "the summary-trained student scored higher at lower budgets."
- **Our assessment**: An important caveat to the headline: the exact-trace advantage appears only at the largest inference budget. The post's conclusion that protecting traces limits cyber capability transfer rests on that regime. Reads as a partial, not blanket, mitigation. The "lightweight round of reinforcement learning in cybersecurity and coding environments" quote below is the study's RL description.
- **Study-design quotes**: "We started each training run from the same pretrained student model." / "a lightweight round of reinforcement learning in cybersecurity and coding environments."

### Claim 4: Request-level defenses combine adversarial training, input/output classifiers (including tool-call arguments), and API controls that bind protected reasoning to its conversation and prevent reuse across users or model families
- **Evidence**: Description of deployed mitigations; no implementation detail.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: The API-binding control directly answers the cross-session/cross-user/cross-model replay attack documented in `blog-simonwillison-stealing-reasoning-traces.md` Claim 1 and Claim 2. Classifying tool-call arguments is a notable detail for agent harnesses.

### Claim 5: Campaign-level defense is needed alongside request-level defense: OpenAI investigates coordinated account networks, enforces, and shares indicators of compromise with other providers
- **Evidence**: Reported enforcement scale; no case-level data.
- **Confidence**: emerging
- **Quote**: "Combine request-level mitigations with campaign-level investigation and enforcement."
- **Our assessment**: Sensible defense-in-depth; per-request filters cannot see distributed low-and-slow extraction. Inter-provider IOC sharing is a governance practice worth noting.

### Claim 6: Weekly enforcement actions against distillation campaigns have ranged from thousands to tens of thousands of accounts
- **Evidence**: Vendor-reported operational metric.
- **Confidence**: anecdotal
- **Quote**: "ranged in scale from thousands to tens of thousands of accounts"
- **Our assessment**: Indicates the activity is industrial in scale, if accurate. Unverifiable; no definition of "campaign" or false-positive rate.

### Claim 7: Adaptive red-teaming attack success rate for extracting protected reasoning fell from 54.0% (GPT-6 Astra, original safeguards) to 0.2% (GPT-6.2 Astra, updated safeguards); for the current-request variant it fell from 22.9% to 0.9%
- **Evidence**: OpenAI internal adaptive red-team evaluation.
- **Confidence**: anecdotal (vendor-reported, not independently validated; adaptive attacker budget unspecified)
- **Quote**: "The average attack success rate fell from 54.0% against GPT‑6 Astra with its original safeguards"
- **Our assessment**: Large improvement, but a 0.2% rate against an in-house red team is not a guarantee against determined external attackers. The 22.9%-to-0.9% figure and the 0.2% endpoint come from the fetch summary rather than a verbatim quote, so treat those as paraphrased.

### Claim 8: Successful attacks are kept as regression tests, and safeguards are coordinated with deployment partners
- **Evidence**: Recommendations section ("How others can build on this work").
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Recommendations to other developers: protect reasoning across full interactions, keep successful attack logs as regression tests, combine request- and campaign-level measures, coordinate with deployment partners. Regression-suite-from-attacks is a reusable eval pattern.

### Claim 9: OpenAI ties adversarial distillation to national security, attributes part of one campaign to individuals associated with Moonshot AI, and supports legislation giving the U.S. government more sanction tools
- **Evidence**: Vendor attribution; no public technical evidence in the fetched text.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Policy advocacy by an interested party; the attribution is unverifiable by us. Of low direct relevance to harness practice, but useful context on why vendors restrict reasoning visibility.

## Concrete Artifacts

```
Reported metrics (OpenAI internal evaluations, per post "Measuring progress"):
- Reasoning-extraction attack success (previous request, adaptive red-team):
  54.0% (GPT-6 Astra, original safeguards) -> 0.2% (GPT-6.2 Astra, updated safeguards)
- Current-request variant: 22.9% -> 0.9%
- Weekly enforcement actions: thousands to tens of thousands of accounts
```

```
Study design (as described in the post and triage):
- Same pretrained student model for every run
- Stage 1: supervised fine-tuning on Astra-teacher coding/cyber trajectories
  (exact reasoning traces vs. reasoning summaries)
- Stage 2: lightweight RL in cybersecurity and coding environments
- Result: exact-trace student ahead at largest inference budget;
  summary-trained student ahead at lower budgets
```

## Cross-References

- **Corroborates**: `blog-simonwillison-stealing-reasoning-traces.md` Claim 3 (the paper lists anti-distillation bypass as an attack vector; this post is the vendor-side view of the same threat) and Claim 9 (providers acknowledged and patched the disclosure). `blog-anthropic-claude-fable-and-mythos-5-2.md` Claim 12 (Anthropic also applies anti-distillation protections to all accounts), showing convergence across labs.
- **Contradicts**: None found. (No contradiction issue filed.)
- **Extends**: `blog-simonwillison-stealing-reasoning-traces.md` Claims 1 and 2 (portable encrypted traces and the decryption-oracle attack) with the defender's mitigations and measured results. `blog-openai-astra-safety-overview.md` Claim 3 (universal monitoring including chains of thought) adds external-facing safeguards to the internal ones.
- **Novel**: The exact-trace vs. summary-trace transfer study and its inference-budget caveat; the campaign-level enforcement scale numbers; the idea of keeping successful extraction attacks as regression tests.

## Guide Impact

- **Chapter security.md**: Add a short section on distillation and reasoning-trace extraction as a provider-side threat, citing this post's layered defense (request-level plus campaign-level), and note that provider-bound reasoning blocks should not be committed to public repos (see Willison note Claim 6).
- **Chapter guardrails.md**: Note that classifiers should cover tool-call arguments as well as text output, per Claim 4.
- **Chapter evals.md**: Recommend retaining successful attack transcripts as regression tests (Claim 8), labelling the 54.0%-to-0.2% figures as vendor-reported.
- **Chapter context.md**: Only a minor note that preserved/bound reasoning is increasingly scoped to a conversation, so harnesses should not assume reasoning blocks are portable across sessions or models.

## Extraction Notes

- The fetch tool returns a processed summary and refused to reproduce the full article. Verbatim quotes were obtained only through a targeted second request, and are limited to short fragments. Claims without a reliable verbatim fragment are marked "no direct quote". The Assayer should check quoted fragments against the live page, in particular the "54.0%" fragment and curly-hyphen "GPT‑6".
- Figures 0.2%, 22.9% and 0.9%, the Moonshot AI attribution, and the regression-test recommendation come from the fetch summary and the Prospector triage, not verbatim text.
- No sub-pages were followed. All numbers are vendor-reported.
