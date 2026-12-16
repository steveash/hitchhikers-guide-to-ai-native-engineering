---
source_url: https://openai.com/index/our-first-phase-of-embedded-assessments
source_type: blog-post
title: "Our first phase of embedded assessments"
author: OpenAI (unsigned corporate voice)
date_published: 2026-11-16
date_extracted: 2026-12-16
last_checked: 2026-12-16
status: current
confidence_overall: anecdotal
issue: "#5658"
---

# Our first phase of embedded assessments

> OpenAI announces four independent assessors (Apollo Research, Goodfire, METR, Transluce) with deep internal access, and publishes the access, security, oversight and publication protocols it uses; useful as a lab-scale template for independent verification of alignment evals and safeguards, with no results yet.

## Source Context

- **Type**: blog-post (OpenAI Safety and Alignment, November 16, 2026)
- **Author credibility**: Unsigned OpenAI corporate post; first-party description of its own commitments. Nothing here is externally validated and no assessment findings are reported.
- **Scope**: Who the assessors are, what each will test, what access they get, and the governance protocols. Covers alignment and safeguards "for models during training and internal use". It contains no code, config, or metrics. Footnotes were read. The linked METR red-teaming post and other linked pages were not followed.

## Extracted Claims

### Claim 1: Embedded assessments mean deep, extended access to a lab's internal models and systems, scoped to what each evaluation needs
- **Evidence**: Authorial description of the program; no results yet.
- **Confidence**: anecdotal
- **Quote**: "assessors receive access to some of the same internal resources our researchers use, including model checkpoints, source code, training and evaluation data, monitoring systems, technical documentation, and discussions with the researchers and engineers responsible for the work."
- **Our assessment**: Defines the access model. Differs from black-box third-party evals; the claim that this surfaces "failures we may not have anticipated" is untested.

### Claim 2: Apollo Research will test four specific claims about covert subversion in two stages
- **Evidence**: Enumerated list; first-stage access is listed (checkpoints, training data, evaluation results, training intervention records, monitoring flags, researchers, tools and compute).
- **Confidence**: anecdotal
- **Quote**: "Training did not incentivize subversion."
- **Our assessment**: The four claims (training did not incentivize subversion; evals and red teaming do not elicit it; no attempts in internal use; reasoning behind subversion would be detectable) are a reusable claim-based structure for assurance of agent safety. The assessment is framed as testing claims, not open-ended probing.

### Claim 3: METR will assess misalignment in OpenAI's largest RL run, with independence over priorities, and a separate monitor assessment is pending
- **Evidence**: Scope and access description; footnote 1 says the scope is narrower than METR's own proposal; footnote 2 cites a prior 3-week monitor red-teaming exercise.
- **Confidence**: anecdotal
- **Quote**: "METR will assess misaligned behavior in our largest reinforcement learning run to date, including failures that our existing tests and monitors may have missed."
- **Our assessment**: Notable that the assessor sets priorities within agreed access, and that the scope was negotiated down from the assessor's proposal. The second assessment is "pending mutual agreement on the assessment scope".

### Claim 4: Transluce will assess the quality and coverage of post-training alignment evals, with an ~8-week follow-on planned for early 2027
- **Evidence**: Scope statement and access list (alignment evals and results, behavior data, safety case documentation).
- **Confidence**: anecdotal
- **Quote**: "Transluce will conduct an initial assessment of our post-training alignment evaluations, examining their quality and coverage."
- **Our assessment**: Third-party review of the eval suite itself (not just the model) is the most transferable idea for the evals chapter.

### Claim 5: Goodfire embeds interpretability researchers mainly to serve internal researchers
- **Evidence**: Description only.
- **Confidence**: anecdotal
- **Quote**: "The main objective of their assessment is training run monitoring, debugging, and alignment."
- **Our assessment**: Differs from the other three in that it is not primarily a public-reporting audit; the primary audience is internal.

### Claim 6: Assessors needing sensitive information work on site on OpenAI devices; sensitive IP may be mediated by pairing assessors with OpenAI researchers
- **Evidence**: Protocol description.
- **Confidence**: anecdotal
- **Quote**: "Assessors who need access to sensitive confidential information will work on site at OpenAI offices and be provided OpenAI devices to conduct their work."
- **Our assessment**: A concrete access-versus-confidentiality tradeoff. Cost is travel and scale limits; the post itself anticipates "space constraints".

### Claim 7: Oversight and dispute resolution run through the Safety and Security Committee, with escalation to SAG and executives
- **Evidence**: Protocol description.
- **Confidence**: anecdotal
- **Quote**: "They will receive unredacted reports, and both the assessors and the SSC will be able to speak with each other during the assessment, including privately."
- **Our assessment**: Independence rests on a board-level committee that receives unredacted reports. Disputes escalate to SAG, executives, then SSC. This is an unverified design.

### Claim 8: Employee conversations are off the record, with an attestation pathway for publishable statements
- **Evidence**: Protocol description.
- **Confidence**: anecdotal
- **Quote**: "Assessors may publish statements that OpenAI attests to, or disclose that OpenAI declined to attest to a statement."
- **Our assessment**: A clever mechanism: declining to attest is itself publishable signal.

### Claim 9: Publication stays with assessors, but OpenAI retains redaction and responsible-disclosure delay rights; conflicts and cool-off periods are still being designed
- **Evidence**: Protocol text and footnotes 4-5 (Apollo and Goodfire accept non-contingent compensation; METR and Transluce accept none but may accept API credits or compute; cool-off before embedding at another lab).
- **Confidence**: anecdotal
- **Quote**: "Assessors maintain independence in publishing their assessments, but we will retain the right to redact confidential information, consistent with our previous third-party engagements."
- **Our assessment**: The redaction right is a real limit on independence. Funding disclosure is commendable.

### Claim 10: Norms for embedded assessments are not standardized and the protocols will evolve
- **Evidence**: Self-declared.
- **Confidence**: emerging
- **Quote**: "norms for embedded assessments, which have yet to be standardized."
- **Our assessment**: Honest caveat. Future scope includes compliance with safety frameworks and "organizational culture and processes".

## Concrete Artifacts

```
Apollo Research claims to be assessed (source, "Apollo Research" section):
1. Training did not incentivize subversion.
2. Strong evaluations and red teaming do not elicit subversion.
3. Models have not attempted subversion during internal use.
4. Reasoning behind subversion would be detectable.
```

## Cross-References

- **Corroborates**: `blog-openai-safety-cases-frontier-training.md` Claim 4 (alignment evals need backtesting and quality tracking) and Claim 9 (monitors must be measured). Transluce's eval-quality review and METR's monitor assessment are external versions of these. `blog-openai-hf-incident-road-ahead.md` Claim 2 (METR and Redwood independent investigation) shows the precursor engagement.
- **Contradicts**: none found.
- **Extends**: `blog-openai-model-misalignment-reporting-framework.md` Claim 2 (evidence outsiders can examine) by describing the access mechanism for outsiders.
- **Novel**: Access, on-site, attestation, redaction, and dispute-escalation protocols for third-party assessors; claim-structured assessment of subversion.

## Guide Impact

- **evals chapter**: Add a short pointer that independent review of the alignment-eval suite (quality and coverage), not only of models, is being done at a frontier lab (Transluce); label as announced, not yet validated.
- **guardrails chapter**: Cite the Apollo four-claim structure as an example of stating safeguard assumptions as testable claims.
- **verification chapter**: Note the protocol elements (scoped access, assessor-set priorities, attestation, disclosure delays) as an example of independence design; mark as a vendor self-description without results.

## Extraction Notes

Full page read via direct fetch, including footnotes. No findings exist yet; revisit when assessors publish. Lab-scale governance, so low practitioner transfer.
