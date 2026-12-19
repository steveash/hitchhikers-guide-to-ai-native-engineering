---
source_url: https://www.thoughtworks.com/insights/blog/data-strategy/what-is-data-poisoning
source_type: blog-post
title: "What is data poisoning? How attackers manipulate AI systems"
author: Piyush Sonawane (Thoughtworks)
date_published: 2026-12-17
date_extracted: 2026-12-19
last_checked: 2026-12-19
status: current
confidence_overall: emerging
issue: "#5737"
---

# What is data poisoning? How attackers manipulate AI systems

> A conceptual Thoughtworks explainer on data poisoning whose one practically useful idea for the guide is treating RAG knowledge-base additions like production code (owner, review, logging).

## Source Context

- **Type**: blog-post
- **Author credibility**: Thoughtworks staff author on the Data strategy blog. The piece is educational and cites external studies (Anthropic/UK AISI/Turing backdoor study, PoisonedRAG, OWASP, IDC) rather than original research.
- **Scope**: General AI/data-security background: definition, attack steps, attack types, locations (training, fine-tuning, federated learning, RAG), risks, prevention. No code, configs, tooling or incident data. Does not address coding-agent workflows specifically.

## Extracted Claims

### Claim 1: Treat every document added to a RAG knowledge base like code going to production
- **Evidence**: Recommendation by the author; three controls: a named owner per document, review before indexing, and logging who added each document so a poisoned answer can be traced and removed. No measured outcome.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Sensible and cheap. It is the only item here not already generic security advice. The fetch tool returned a condensed rendering, so wording is paraphrased. Pairs with the PoisonedRAG result as motivation.

### Claim 2: A small number of malicious texts can steer a RAG system (PoisonedRAG)
- **Evidence**: Cites PoisonedRAG (USENIX Security 2025): five malicious texts per target question injected into a database of millions steered the model to the attacker's answer about 90% of the time; tested defenses were insufficient.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Secondhand, not verified against the paper. Credible peer-reviewed venue; motivates retrieval-corpus hygiene.

### Claim 3: 250 poisoned documents sufficed to backdoor models of 600M–13B parameters
- **Evidence**: Cites a 2025 study by Anthropic, UK AI Security Institute and Alan Turing Institute; the article itself notes the tested backdoor only produced gibberish, so severity of real attacks is not shown.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Relevant to model builders, not to most guide readers who consume hosted models. Background only.

### Claim 4: Data poisoning and prompt injection are distinct but combinable
- **Evidence**: FAQ: poisoning targets training data and knowledge sources; prompt injection targets runtime inputs; planting malicious documents in a RAG base combines them.
- **Confidence**: settled
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Useful framing for explaining why retrieved content is an injection channel.

### Claim 5: Prevention list is source validation, quality checks, provenance, RBAC, behavior monitoring, robustness testing, supply-chain verification
- **Evidence**: Generic checklist; no implementation detail.
- **Confidence**: settled
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Standard advice; not worth new guide text beyond the RAG point.

### Claim 6: Poisoning is projected to force enterprise model abandonment (IDC)
- **Evidence**: IDC prediction: by 2029, 40% of enterprises using AI models will have to abandon at least one due to poisoning-related unreliability. Plus Thoughtworks/Vanson Bourne: 64% of 1,000 senior decision-makers lack a fully developed GenAI reliability measurement strategy.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Analyst forecast and survey; weak evidence, skip.

## Concrete Artifacts

No code or configs. The only procedural artifact is the RAG governance checklist (paraphrased):

```
RAG knowledge-base additions (Thoughtworks, paraphrased):
1. Named owner per document
2. Review before indexing
3. Log who added each document (traceability and removal)
```

## Cross-References

- **Corroborates**: `failure-csa-instruction-file-poisoning.md` shares the theme that untrusted persistent content steers agents, and the need for provenance and review of what agents ingest (different surface: instruction files vs. knowledge bases).
- **Contradicts**: none found.
- **Extends**: none directly. `blog-fowler-bayer-prince-agentic-rag.md` covers agentic RAG architecture, not corpus integrity.
- **Novel**: Training-data and RAG-corpus poisoning evidence (PoisonedRAG, 250-document backdoor) is not covered by any existing note, per the triage comment.

## Guide Impact

- **Chapter security**: Optionally add one sentence in the supply-chain/untrusted-content discussion: treat RAG corpus additions as reviewed, owned, logged changes, citing this source (anecdotal; pair with PoisonedRAG as motivation). `guide/security.md` has no existing RAG-corpus governance text per grep. No other change warranted; low priority.

## Extraction Notes

- Read via a fetch tool that returned a condensed summary, not verbatim text, so no direct quotes are included (all Quote fields marked accordingly). Figures were not independently checked against cited studies.
- Source is thin for AI-native engineering; extraction kept deliberately small per triage guidance. No sub-pages followed.
