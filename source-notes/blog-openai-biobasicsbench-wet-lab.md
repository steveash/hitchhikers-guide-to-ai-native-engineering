---
source_url: https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science
source_type: blog-post
title: "Measuring how AI agents handle everyday wet-lab science"
author: OpenAI (with Ligo)
date_published: 2026-11-06
date_extracted: 2026-12-02
last_checked: 2026-12-02
status: current
confidence_overall: emerging
issue: "#5043"
---

# Measuring how AI agents handle everyday wet-lab science (OpenAI)

> OpenAI introduces BioBasicsBench, a 100-task rubric-graded benchmark of routine wet-lab data interpretation; the transferable contribution is the evaluation design (per-criterion partial credit, multi-stage expert review, whole-task resampling for CIs) and the named failure modes (control checking, assumptions overriding evidence, ignoring contradictory regions).

## Source Context

- **Type**: blog-post (vendor benchmark announcement)
- **Author credibility**: First-party from the lab that owns the evaluated models (GPT-6 Astra, GPT-5.6 Sol). Task authors are Ligo (enzyme-design company) scientists with internal and external PhD-level review, but headline scores are vendor-reported and not independently reproduced.
- **Scope**: 100 tasks in five areas (protein methods, imaging and cytometry, quantification and assays, nucleic acid methods, molecular cloning); inputs are gel images, plate photos, microscopy, sequencing files and instrument exports. Does not show agent transcripts or the harness. Wet-lab domain is off-topic for the guide; only the grading pattern is extracted.

## Extracted Claims

### Claim 1: Tasks are graded per-criterion with expert-written rubrics giving partial credit, not pass/fail
- **Evidence**: Benchmark design description; scores reported as a percentage of available credit.
- **Confidence**: emerging
- **Quote**: "allowing the benchmark to distinguish a correct conclusion from a partially correct analysis"
- **Our assessment**: Same design choice as LifeSciBench; plausible and reusable for grading agent output in engineering work. No evidence here on rubric reliability (no inter-grader agreement given in what we could read).

### Claim 2: "Recognizing when evidence cannot support a conclusion" is an explicitly graded behavior
- **Evidence**: Stated as a skill the tasks test; examples include calling for better controls when a dye signal was ambiguous.
- **Confidence**: emerging
- **Quote**: "recognize when the evidence cannot support a conclusion"
- **Our assessment**: Valuable verification idea: reward calibrated abstention/escalation, not just answers. Vendor-described only.

### Claim 3: Task authoring uses a multi-stage review chain
- **Evidence**: Scientists wrote tasks from their own experiments; internal review by a non-author, external PhD-level bench scientist review, then final internal review.
- **Confidence**: emerging
- **Quote**: "Each task underwent an internal review by a Ligo scientist who had not written it"
- **Our assessment**: Good practice (author != reviewer); consistent with other OpenAI science benchmark notes.

### Claim 4: Confidence intervals come from resampling whole tasks, keeping repeated attempts together
- **Evidence**: 7 models, 37 model/effort settings, 5 attempts per task, 18,500 results.
- **Confidence**: emerging
- **Quote**: "confidence intervals calculated by resampling whole tasks"
- **Our assessment**: Statistically sound: attempts on one task are correlated, so resampling at task level avoids overstated precision. Applicable to agent eval suites with repeated runs.

### Claim 5: Newer model (GPT-6 Astra, xhigh) scores 66.7% of available credit vs 43.8% for GPT-5.6 Sol
- **Evidence**: Aggregate benchmark scores with CIs.
- **Confidence**: anecdotal (vendor-reported, domain-specific)
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Paraphrase of the article's headline result. Do not generalize to engineering capability.

### Claim 6: Remaining failures involve assumptions overriding controls and ignoring contradictory evidence
- **Evidence**: Case examples: wrong colonies chosen in colony PCR; a vacuole contrast pattern generalized while ignoring contradictory regions; colony overcounting of about 12%.
- **Confidence**: anecdotal
- **Quote**: "Astra therefore selects the wrong colonies from the colony PCR results"
- **Our assessment**: Maps to a known agent failure: prior hypothesis beats checking controls/contradicting data. Single examples, not rates.

### Claim 7: Improvements include spotting anomalies in controls and confounds
- **Evidence**: Examples: spotted a mislabeled antibiotic on a control plate; recognized visibility changes across images as a z-stack artifact rather than biology.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Illustrates "skepticism toward inputs", cf. GeneBench-Pro Claim 13.

### Claim 8: High benchmark scores do not imply reliable judgment; multimodal capability is the suggested lever
- **Evidence**: Authors' conclusion.
- **Confidence**: emerging
- **Quote**: "Higher benchmark scores do not yet mean models can make reliable judgments in the lab."
- **Our assessment**: Appropriate hedge; also "stronger native multimodal capabilities may be key to improving performance on everyday wet-lab" is the authors' speculation, untested here.

## Concrete Artifacts

```
Benchmark parameters (OpenAI, BioBasicsBench post, as reported):
- 100 tasks, 5 areas
- 7 models, 37 model/reasoning-effort settings, 5 attempts/task => 18,500 results
- Review: internal (non-author) -> external PhD-level bench scientist -> internal
- Scoring: expert rubric, partial credit per criterion
- CIs: 95%, resampling whole tasks
- Headline (xhigh): GPT-6 Astra 66.7% vs GPT-5.6 Sol 43.8% of available credit
```

## Cross-References

- **Corroborates**: `blog-openai-lifescibench.md` Claim 7 (partial-credit scoring alongside pass rate) and Claim 11 (pass/fail hides partial capability); `blog-openai-genebench-pro-case-studies.md` Claim 13 (insufficient skepticism toward data discrepancies) and Claim 3 (external expert review of tasks).
- **Contradicts**: None found. (GeneBench-Pro Claim 7 prefers deterministic grading over rubric grading; that is a design difference, not a contradiction filed.)
- **Extends**: `blog-openai-lifescibench.md` Claim 9 (artifact interpretation is weak) with concrete image-interpretation failure examples.
- **Novel**: Whole-task resampling for CIs; graded "evidence insufficient" behavior; named control-checking failure.

## Guide Impact

- **Chapter 03 (verification)**: Optional supporting citation for rubric-based partial-credit grading of agent output and for rewarding "cannot conclude from this evidence" responses. Low priority; no existing recommendation changes.
- **Chapter 02**: Possibly cite whole-task resampling when reporting eval-suite results with repeated runs; weak fit.

## Extraction Notes

- The page was read through a summarizing fetch tool, not raw HTML; only the short quotes above were returned verbatim and were reproduced exactly. Other claims use no direct quote. The Assayer should spot-check quotes against the live page.
- Cross-reference claim numbers verified against the cited notes' headings.
- No linked pages followed; no contradiction issue filed.
