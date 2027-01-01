---
source_url: https://latent.space/p/ainews-claude-conjectures/
source_type: blog-post
title: "[AINews] Claude Conjectures — up to $100M to test hypotheses from 2.3 million AI-generated leads"
author: swyx / Latent Space AINews (secondary reporting on an Anthropic announcement and technical paper)
date_published: 2026-12-17
date_extracted: 2027-01-01
last_checked: 2027-01-01
status: current
confidence_overall: emerging
issue: "#5971"
---

# [AINews] Claude Conjectures — up to $100M to test hypotheses from 2.3 million AI-generated leads

> A secondary report on Anthropic's Claude Conjectures biology campaign that exposes a concrete generate-cheaply / verify-expensively funnel (2.3M leads → 270 curated) and a rederivation test whose scope is narrower than it first looks.

## Source Context

- **Type**: blog-post (daily AINews digest; the lead section is swyx's own write-up of the Anthropic announcement)
- **Author credibility**: swyx / Latent Space, a well-read AI-engineering publication. The funnel numbers, rubric and grant terms are relayed from Anthropic's technical paper and grant FAQ, which the author cites but which this note did not fetch. Treat the figures as reported, not independently checked.
- **Scope**: Only the "Claude Conjectures" lead section was extracted. The AI Twitter recap, Mistral, and Reddit recaps were ignored, except that the Twitter recap's Model 7 scaling claim is noted as unverified. The source does not cover the paper's methods in detail or the outcomes of any lab validation beyond four early examples.

## Extracted Claims

### Claim 1: Claude agents generated about 2.3M research leads, and only about 0.012% survived the human-plus-agent selection funnel
- **Evidence**: Funnel as reported from the technical paper (11-week campaign over public genomic and protein data): 2.3M estimated unique leads → 331,000 flagged and investigated by other agents → 60,000 posted to a forum for human review (about 2,000 engaged by scientists) → 690 highly ranked leads reviewed by 17 scientists → 270 manually curated.
- **Confidence**: emerging (single secondary report of a vendor paper)
- **Quote**: "270 manually curated for the study, about 0.012% of the original leads."
- **Our assessment**: The funnel is the most reusable artifact. It shows agent generation is effectively free relative to verification, and that each stage narrows by roughly 1–2 orders of magnitude, with the scarce resource being scientist attention (about 2,000 engaged posts, 17 reviewers at the top). Caveat: "estimated unique" leads implies deduplication was approximate, so the 0.012% is a rough figure.

### Claim 2: Agents were used at every filter stage, not just for generation — they checked literature, sought supporting data, and narrowed claims to the evidence
- **Evidence**: Description of the pipeline stages; "other agents" investigated the 331k flagged leads.
- **Confidence**: emerging
- **Quote**: "Agents checked the literature, sought supporting data and narrowed claims to the evidence."
- **Our assessment**: This is a multi-stage generate → agent-triage → human-review pattern. The source gives no per-stage precision or cost data, so the quality of the agent triage can't be assessed from this note.

### Claim 3: "Top-rated" is defined by an LLM rubric that measures impact if true, not whether the claim is true
- **Evidence**: Model 7 rated each lead 2–3 times, blinded to the generating model, guided by about 50 scientist-assessed examples. The 5-point rubric runs from minor observations (1) through family/pathway insights (2), new mechanisms (3), findings that alter a domain or major process (4), to discoveries with implications across biology (5). Ratings of 4–5 count as top-rated.
- **Confidence**: emerging
- **Quote**: "The score measures the impact if the claim is true."
- **Our assessment**: An important limit on any "agent X generated more top-rated leads" metric. It is LLM-as-judge on significance, with blinding to generator as the main bias control. A separate axis of truthfulness is still needed. The note that final ranking used "impact, likelihood of being true, novelty and quality" (Claim 1 source text) shows truth-likelihood was also rated, but only by judgment, not experiment.

### Claim 4: The rederivation test measures inference from supplied evidence, not discovery
- **Evidence**: Models were given the underlying evidence with species names hidden. Model 7 recovered the central claim in 99.7% of attempts, Model 4 in 97%, Mythos 5.2 in 91%. Without the data, Model 7 recovered only one conjecture.
- **Confidence**: emerging
- **Quote**: "Without the data, Model 7 recovered only one conjecture."
- **Our assessment**: A useful eval-design pattern: an evidence-given condition against a no-evidence control separates "the claim is derivable from data" from "the model already knew it." The high 91–99.7% rates sit close to ceiling, so they discriminate weakly between models, and they say nothing about whether the claims are true in the lab. The source itself says "Experimental testing is still needed."

### Claim 5: The experimental success rate of the catalog is unknown; only four early examples have experimental evidence
- **Evidence**: The author states the limit directly. The Twitter recap in the same issue separately says FRIDGE, a new RNA-guided DNA-cutting enzyme family, was validated in Anthropic's lab in two weeks (relayed from social posts, not the paper).
- **Confidence**: settled (that the rate is unreported); emerging (about the four examples)
- **Quote**: "We still do not know the catalog's overall experimental success rate."
- **Our assessment**: The strongest honesty signal in the source. A funnel whose final stage has no measured precision is a throughput story, not an accuracy story. Readers should not infer a hit rate from the 270 count.

### Claim 6: Catalog entries publish their own limitations, including failed blind tests and alternative explanations
- **Evidence**: The possible 23rd genetically encoded amino acid entry lists that several blind tests fell short of their thresholds and that a post-synthesis protein modification could explain the observation.
- **Confidence**: emerging
- **Quote**: "Each catalog entry includes the potential significance, supporting evidence, limitations and references."
- **Our assessment**: A good template for AI-generated claim records: require limitations and a competing explanation as mandatory fields. The entry notes a post-hoc-artifact explanation, which is the failure mode to watch for when an agent fits a story to data.

### Claim 7: Anthropic is outsourcing verification via grants — $120K cash plus $100K Claude credits per conjecture, with open-results terms
- **Evidence**: Grant FAQ as relayed: up to $20K of the $120K is institutional overhead; credits valid 12 months; one grant per conjecture; rolling reviews from January 2027; Claude assists application review while Anthropic scientists decide; grantees asked to publish within six months including inconclusive results; institutions keep results and IP; Anthropic has no publication-approval rights.
- **Confidence**: emerging
- **Quote**: "Grantees are asked to publish results within six months, including inconclusive findings."
- **Our assessment**: Relevant to verification economics: the cost of the physical verification step is pushed to external labs and subsidized at a fixed price per claim. Requiring negative results to be published is what would eventually yield the missing success rate (Claim 5).

### Claim 8: The author frames math verification (Lean) versus biology verification (experiments) as the central asymmetry, and questions crowdsourced triage
- **Evidence**: Editorial commentary by swyx.
- **Confidence**: anecdotal (opinion)
- **Quote**: "In math, much of the verification work can happen in Lean. In biology, experiments take time, equipment, and scientists."
- **Our assessment**: A crisp statement of why verification cost depends on the domain's oracle. The author also worries about "a million monkeys on typewriters worth of claudeslop" — a fair concern about burden shifted onto human reviewers, though no data is offered.

### Claim 9: Unreleased Model 7 reportedly out-generates many weaker agents on top-rated leads (low-confidence, excluded from guide use)
- **Evidence**: Figure S7b in the paper, relayed through social-media accounts: in 24 hours a single Model 7 agent produced more top-rated leads than 100 Opus 5.5 agents, and ten Model 7 agents roughly matched 100 Mythos 5.2 agents. The Twitter recap gives a slightly different comparison for a single Model 7 agent versus Mythos 5.2 ("nearly matching 30 Mythos 5.2 agents").
- **Confidence**: anecdotal
- **Quote**: "Ten Model 7 agents roughly matched 100 Mythos 5.2 agents."
- **Our assessment**: Do not use as a general "one agent beats 100" claim. The model is unreleased, the metric is the LLM-judged impact-if-true score from Claim 3, and the source provides figures via social media. Noted only so the Assayer sees it was considered and rejected.

## Concrete Artifacts

```
Selection funnel (Latent Space AINews summary of the Anthropic technical paper, 11-week campaign):
  2,300,000  estimated unique research leads generated by Claude agents
    331,000  flagged as promising and investigated by other agents
     60,000  posted to a forum for human review (~2,000 engaged by scientists)
        690  highly ranked leads reviewed by 17 scientists
        270  manually curated for the study (~0.012% of original leads)
```

```
Impact rubric (Latent Space summary; scored by Model 7, 2-3 ratings per lead,
blinded to generating model, ~50 scientist-assessed examples as guidance):
  1 minor observation
  2 insight on one family or pathway
  3 new mechanism
  4 finding that alters a domain or major process
  5 discovery with implications across biology
  Ratings of 4 or 5 = "top-rated". Measures impact IF TRUE.
```

```
Grant terms (as summarized): $120,000 cash (incl. up to $20,000 overhead)
  + $100,000 Claude credits, 12 months; one grant per conjecture;
  rolling review from Jan 2027; publish within 6 months incl. inconclusive.
```

## Cross-References

- **Corroborates**: `blog-simonwillison-ten-advances-mathematics.md` Claim 2 (cost/success reporting without a denominator for failed attempts) is the same survivorship pattern: here the headline 270 without a reported validation rate. `blog-simonwillison-ten-advances-mathematics.md` Claim 7 (Tao on formal verification enabling low-trust decentralized collaboration) is the math-side counterpart of this note's Claim 8 and Claim 7: where no formal checker exists, verification is purchased via grants.
- **Contradicts**: None found. No contradiction issue filed.
- **Extends**: `blog-latentspace-ainews-deepmind-reshuffle-discovery-loop.md` Claim 8 (automated discovery loops as a product direction) — this note gives a concrete, numbered instance of such a loop and its verification bottleneck. `blog-openai-safety-alignment-long-horizon-models.md` Claim 3 (evaluation conditions never match real deployment, so pair evals with monitoring) parallels the note that rederivation and LLM-rated impact don't substitute for experiments.
- **Novel**: A published numeric generate→filter→verify funnel for AI-generated scientific claims; the "evidence-given vs. no-evidence" rederivation control; the explicit impact-if-true vs. truth distinction in an LLM rubric; grant-based outsourcing of verification.

## Guide Impact

- **Verification chapter (`verification.md`)**: Add the 2.3M → 270 funnel as a worked example of verification cost dominating when generation is cheap, with the caveat that final-stage precision is unreported. Cite this note with Claims 1, 5 and 7.
- **Evals chapter (`evals.md`)**: Add the evidence-given vs. no-evidence rederivation control as an eval-design pattern, plus the warning that an LLM-judged "impact if true" score is not a correctness metric (Claims 3–4).
- **Multi-agent chapter (`multi-agent.md`)**: Mention the tiered pattern (mass generation, agent triage, human top-layer review) as an example of agent fan-out. Do not cite the Model 7 vs. 100-agent figure (Claim 9).
- **Economics chapter (`economics.md`)**: The per-conjecture grant price ($120K + $100K credits) is a rare explicit price point for physical verification of an agent-generated claim. Use cautiously, as it is a program figure and not a measured cost of verification.

## Extraction Notes

- Fetched the page HTML directly and read the full lead section plus the relevant Twitter-recap bullets. The quotes are copied from the page text.
- Did not fetch the Anthropic technical paper or grant FAQ. The Prospector suggested they are better primary targets; a follow-up issue for them would be worthwhile.
- Page header shows Dec 17, 2026; the feed entry was timestamped Dec 18 GMT. Used the page date.
- All cross-reference claim numbers were checked against the headings in the cited notes.
