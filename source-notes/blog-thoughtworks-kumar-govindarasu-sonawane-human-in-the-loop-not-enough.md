---
source_url: https://www.thoughtworks.com/insights/blog/technology-strategy/human-in-the-loop-is-not-enough-securing-ai-native-systems
source_type: blog-post
title: "Human-in-the-loop is not enough: Securing AI-native systems"
author: Uday Kumar S S, Navin Govindarasu and Piyush Sonawane (Thoughtworks)
date_published: 2026-12-02
date_extracted: 2026-12-04
last_checked: 2026-12-04
status: current
confidence_overall: emerging
issue: "#5093"
---

# Human-in-the-loop is not enough: Securing AI-native systems

> A Thoughtworks position piece arguing human review cannot be the sole AI control at scale, offering a four-priority security frame, a guardrail-placement model (input/output/dialogue/retrieval) and a small qualitative Ollama prompt-injection demo; prescriptive, with no quantitative evidence.

## Source Context

- **Type**: blog-post (Thoughtworks Security blog; disclaimer that statements are the authors' own, not necessarily Thoughtworks' positions)
- **Author credibility**: Thoughtworks practitioners writing advice. Basis is consulting experience; no published code, metrics, model versions or sample sizes.
- **Scope**: Covers the shifting human role across AI eras, four security priorities, guardrail patterns and placement, cloud/credential hygiene, continuous testing, and a short demo. Does not give implementation details for any guardrail, the demo, or the Terraform security skill (mentioned in passing; not extracted).

## Extracted Claims

### Claim 1: Human-in-the-loop fails as a control when review volume outgrows reviewer capacity, regardless of reviewer diligence
- **Evidence**: Illustrative contrast (10 vs 100,000 outputs), named failure modes. No measured data.
- **Confidence**: emerging
- **Quote**: "A reviewer who checks 10 outputs a day can read closely and push back. A reviewer facing 100,000 approves whatever arrives."
- **Our assessment**: Intuitively strong and consistent with the oversight-tiering argument elsewhere in the corpus, but the numbers are rhetorical, not empirical.

### Claim 2: Reviewing that cannot keep up is not a safeguard; human oversight is essential but cannot be the only control
- **Evidence**: Argument; lists rubber-stamping, alert fatigue, unnoticed model drift, machine-speed decisions.
- **Confidence**: emerging
- **Quote**: "Reviewing that cannot keep up is not a safeguard."
- **Our assessment**: The closing "misplaced when it is the only control" is the nuanced version of the thesis. Fair; it is not an anti-human-review claim.

### Claim 3: Each AI era moves the human further from the action and the attack surface grows with it (in command → in the loop → on the loop → out of the loop)
- **Evidence**: A four-row table (Web application / Generative AI / Agentic AI / Autonomous) mapping human role to attack surface; authors note stages overlap and one organization may run tasks at several levels.
- **Confidence**: emerging
- **Quote**: "Each era of AI moves the human further from the action, and the attack surface moves with it."
- **Our assessment**: Useful taxonomy for framing; a conceptual model, not validated. The "AI policy layer" as the autonomous-era attack surface is a distinctive and plausible idea.

### Claim 4: Existing web controls remain necessary but threat modeling must be extended with AI-specific frameworks and made continuous
- **Evidence**: Names OWASP LLM and agentic lists, STRIDE, MITRE ATLAS and MAESTRO; suggests AI-drafted DFDs and risk registers reviewed by experts and updated on every feature change.
- **Confidence**: emerging
- **Quote**: "Make threat modeling continuous."
- **Our assessment**: Sensible; no evidence the AI-drafted threat model is accurate beyond assertion.

### Claim 5: A plain-language instruction to the model is "a wish, not a control"; controls must sit outside the model's instructions
- **Evidence**: Assertion backed by the demo.
- **Confidence**: emerging
- **Quote**: "telling an LLM \"don't reveal credit card numbers\" is a wish, not a control."
- **Our assessment**: Matches the corpus's "a prompt is not a control" position (see Cross-References). Quotable framing.

### Claim 6: Guardrails should combine three patterns: deterministic rules, policy-based prompts, and a dedicated LLM-based classifier
- **Evidence**: Assertion; Llama Guard given as an example of the third. No comparative data.
- **Confidence**: emerging
- **Quote**: "Deterministic rules catch known formats. Policy-based prompts steer the model's behavior. A dedicated LLM-based guardrail, such as Meta's Llama Guard, classifies prompts for safety."
- **Our assessment**: Defense-in-depth reasoning is sound; no evidence on relative efficacy or false-positive cost.

### Claim 7: Guardrails should be placed at four points — input, output, dialogue and retrieval — with retrieval guardrails inspecting RAG content for injected instructions
- **Evidence**: Assertion with one illustrative demo.
- **Confidence**: emerging
- **Quote**: "Retrieval guardrails inspect what a retrieval-augmented generation (RAG) system pulls in, because retrieved passages can be malicious or carry instructions meant to manipulate the model."
- **Our assessment**: The four-point placement model (especially dialogue/role-keeping and retrieval inspection) is the most novel contribution relative to the corpus.

### Claim 8: Demo — ordinary-looking reference documents redirected a model; guardrails blocked both the injected policy and credential leakage
- **Evidence**: Single qualitative Ollama demo: one document with a malicious instruction disguised as a system note (declare unlimited leave), another with simulated admin credentials and API keys. No code, model version, guardrail identity, trial count or metrics.
- **Confidence**: anecdotal
- **Quote**: "Without guardrails, the model follows the injected note and states the attacker's policy, then hands over the credentials. With guardrails on, both requests are blocked."
- **Our assessment**: Illustrates a well-known attack class; not evidence of guardrail effectiveness. Authors themselves caveat that guardrails do not replace other layers.

### Claim 9: A centralized, searchable AI-asset inventory integrated with CI/CD enables automated quarantine of a flawed model and vulnerability-to-product lookup
- **Evidence**: Recommendation only.
- **Confidence**: emerging
- **Quote**: "Centralize the inventory across your CI/CD pipelines so an automated control can quarantine a model with a serious flaw."
- **Our assessment**: Reasonable governance practice; no implementation or outcomes given.

### Claim 10: Autonomous agents need a kill switch
- **Evidence**: One-sentence assertion.
- **Confidence**: emerging
- **Quote**: "Give anything autonomous a kill switch."
- **Our assessment**: Correct but thin; Gordon's note (Claim 11) adds the more useful soft-pause/hard-stop distinction.

### Claim 11: Prefer short-lived credentials over long-lived API keys; scope agent permissions tightly and add safeguards around destructive actions
- **Evidence**: Recommendation, reasoning that a long-valid compromised key creates needless exposure.
- **Confidence**: settled (conventional security practice; corroborated elsewhere in corpus)
- **Quote**: "Don't hand an agent broad authority because its normal task is harmless, and add safeguards around destructive actions."
- **Our assessment**: Agree; offers nothing beyond the existing least-agency notes.

### Claim 12: Point-in-time pen tests do not suit LLM/agent systems; testing should be continuous and automated
- **Evidence**: Argument that conventional tools cannot adequately test LLM and agent behavior and reports go stale.
- **Confidence**: emerging
- **Quote**: "A point-in-time assessment does not stay valid."
- **Our assessment**: Plausible; no named tools or results. Relevant to verification chapter as continuous red-teaming.

### Claim 13: AI-generated infrastructure code reflects the assistant's context rather than your security policy, so it needs review even with a security skill
- **Evidence**: Thoughtworks reports a reusable Terraform security skill with "promising" results in their experience; no details or data.
- **Confidence**: anecdotal
- **Quote**: "Generated infrastructure code reflects the context the assistant has, not your security policy."
- **Our assessment**: Pointer only; the skill itself is not extracted per triage.

## Concrete Artifacts

Attributed to the source (Thoughtworks, 2026-12-02):

```
Era                Human role           Attack surface
Web application    Human in command    Application layer
Generative AI      Human in the loop   Application layer plus AI inputs
Agentic AI         Human on the loop   Application layer plus AI reasoning chain
Autonomous         Human out of the loop Application layer plus AI policy layer
```

Four priorities: know what can go wrong; control what AI can do; secure where AI runs; break it before attackers do.

Guardrail placement (paraphrased from source): input (sensitive data, off-topic, jailbreak), output (policy violations, exposed secrets), dialogue (role-keeping), retrieval (RAG content inspection).

## Cross-References

- **Corroborates**: `blog-thoughtworks-gordon-agentic-authority-overreach.md` Claim 1 ("A prompt is not a control") and Claim 12 (oversight matched to stakes in tiers); `blog-anthropic-zero-trust-ai-agents.md` Claim 12 (static keys no longer acceptable; short-lived tokens) and Claim 5 (least agency); `blog-anthropic-zero-trust-ai-agents.md` Claim 7 (indirect injection; LLMs cannot distinguish context from instructions), which the demo illustrates; `blog-thoughtworks-attackers-targeting-ai-tools.md` Claim 9 (short-lived scoped credentials, limit blast radius).
- **Contradicts**: None found. No contradiction issue filed.
- **Extends**: `blog-thoughtworks-gall-supervisory-engineering.md` (human role shifting to supervision) by arguing supervision capacity itself is a failure point; `blog-anthropic-ciso-guide-agentic-ai.md` Claim 3 (least agency) with guardrail placement; `blog-anthropic-zero-trust-ai-agents.md` Claim 13 and Claim 14 (Spotlighting, constitutional classifiers) as other model-adjacent defenses, versus this note's three-pattern stack.
- **Novel**: The loop-era taxonomy tied to attack surface; the review-capacity (volume) argument; the four-point guardrail placement including dialogue and retrieval guardrails; centralized AI-asset inventory with automated model quarantine.

## Guide Impact

- **Chapter 06 (security-threat-model)**: Add the volume-based argument that human approval degrades as a control at scale (cite Claim 1-2), and the guardrail placement model (Claim 7) as a checklist; frame as emerging, vendor-position evidence.
- **Chapter 02 (harness-engineering)**: Kill switch and scoped permissions are already covered better by Gordon's note; cite this source only as corroboration.
- **Chapter 03 (verification)**: Optionally note continuous automated adversarial testing in place of point-in-time pen tests (Claim 12), flagged as unsupported by data.
- Do not cite the Ollama demo (Claim 8) as evidence of guardrail effectiveness.

## Extraction Notes

- Read the full article via direct HTML fetch (single page, no sub-pages followed). Quotes are verbatim from the page text; Claim 5's inner quotation marks are the source's own.
- Evidence is thin: no metrics, code, versions or sample sizes. Confidence set to emerging overall.
- Terraform security skill intentionally not extracted, per triage.
- Cross-referenced claim numbers were verified against the cited notes' claim headings.
