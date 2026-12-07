---
source_url: https://arxiv.org/abs/2606.15828
source_type: paper
title: "Configuration Smells in AGENTS.md Files: Common Mistakes in Configuring Coding Agents"
author: Helio Victor F. dos Santos, Vitor Costa, Joao Eduardo Montandon, Luciana Lourdes Silva, Marco Tulio Valente
date_published: 2026-06-14
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: emerging
issue: "#5268"
---

# dos Santos et al.: Configuration Smells in AGENTS.md Files

> First catalog of six "configuration smells" in AGENTS.md/CLAUDE.md files, with LLM- and heuristic-based detectors run over the top-100 starred open-source repositories: 91 of 100 files had at least one smell, and smells co-occur (notably Context Bloat with Conflicting Instructions / Skill Leakage).

## Source Context

- **Type**: paper (arXiv cs.SE; 26th IEEE SCAM 2026; v1 2026-06-14, v5 2026-07-30). Replication package on Zenodo (10.5281/zenodo.20600327).
- **Author credibility**: Software-engineering research group around Marco Tulio Valente (UFMG/PUC Minas lineage; code-smell and mining-repositories research). Standard MSR-style methodology, but validation is thin (see Extraction Notes).
- **Scope**: Smell catalog derived from grey literature (14 Google-search documents), repository mining, and PR analysis; prevalence in 100 popular repos (39 AGENTS.md, 61 CLAUDE.md, sampled Jan 2026). Does NOT measure whether smells hurt agent performance — prevalence and co-occurrence only.

## Extracted Claims

### Claim 1: Six configuration smells exist: Context Bloat, Skill Leakage, Lint Leakage, Blind Reference, Init Fossilization, Conflicting Instructions
- **Evidence**: Grey literature review (first 30 Google results of ~532,000, 14 kept), mining of the repositories, and analysis of PRs (760 commits → 383 PRs → 17 relevant, only 2 discussing configuration problems; both about already-known smells, so no new smell was added).
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: A useful taxonomy and vocabulary. The catalog is derived from practitioner advice (mostly Claude Code-style guidance), so it encodes folk best practice rather than measured harm.

### Claim 2: Lint Leakage is the most prevalent smell (62% of files), followed by Context Bloat (42%) and Skill Leakage (35%)
- **Evidence**: Detector counts over 100 repos. Lint Leakage detected 62 (4 false positives, 93% precision); Skill Leakage 35 (6 FP, reported 82%); Context Bloat 42 (threshold ≥200 lines, precision not computed). Manually confirmed counts are lower for the LLM-based smells (58 and 29), so the headline percentages are detected, not confirmed, counts.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Cite as "detected in" rather than "confirmed in". Sample is top-100 by stars, so these are popular, likely more-maintained repos; typical repos may be worse or just different.

### Claim 3: Other smell prevalence — Conflicting Instructions 28, Init Fossilization 24, Blind Reference 16; 91/100 files have at least one smell
- **Evidence**: Detector counts. Conflicting Instructions uses an LLM with examples (12 FP, only 57% precision). Init Fossilization = single commit in file history (24 files; some projects had 1,500+ commits). Blind Reference (LLM, 2 FP, 87%). 9 files smell-free.
- **Confidence**: anecdotal (low-precision detector for Conflicting Instructions; single-rater validation)
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Conflicting Instructions figure is the weakest; do not cite 28% without the precision caveat.

### Claim 4: Context Bloat is defined by a ≥200-line threshold, taken from practitioner guidance; flagged files ran 216–1,477 lines
- **Evidence**: Grey literature recommends the limit; detector is a simple line count.
- **Confidence**: anecdotal (threshold is not empirically validated here)
- **Quote**: "target under 200 lines per CLAUDE.md file" (Section IV-A, as quoted from grey literature; "Longer files consume more context and reduce adherence." same section)
- **Our assessment**: The 200-line figure is a convention, not a finding. Corroborates but does not independently validate it.

### Claim 5: Lint Leakage — style rules already enforced by linters/formatters waste instruction budget
- **Evidence**: Grey-literature rationale (Section IV-C) plus LLM detection at 93% precision.
- **Confidence**: emerging
- **Quote**: "Spending instruction budget on style rules is dead weight" (Section IV-C, grey literature)
- **Our assessment**: Reasonable and cheap to act on: move style to linters/hooks.

### Claim 6: Skill Leakage — task-specific procedures kept in the always-loaded file; most common types are Testing (10), Workflow (8), Scaffolding (4), Infrastructure (4), Architecture (3)
- **Evidence**: Manual categorization of detected instances.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Supports progressive-disclosure advice (move testing/workflow procedures into skills or on-demand docs).

### Claim 7: Blind Reference — referencing files without explaining their purpose is a smell because agents may ignore bare paths
- **Evidence**: Grey literature (Section IV-D); LLM detector 16 instances, 87% precision.
- **Confidence**: anecdotal
- **Quote**: "If you just mention the path [of an external document], Claude will often ignore it." (Section IV-D, grey literature)
- **Our assessment**: Plausible but the ignore-behavior is asserted by practitioners, not measured here.

### Claim 8: Conflicting instructions may be resolved arbitrarily by the agent
- **Evidence**: Grey literature (Section IV-F).
- **Confidence**: anecdotal
- **Quote**: "if two rules contradict each other, Claude may pick one arbitrarily."
- **Our assessment**: Consistent with other corpus findings on instruction adherence; no measurement here.

### Claim 9: Smells co-occur; Context Bloat is often a downstream symptom of other smells
- **Evidence**: Apriori association-rule mining (support threshold 0.05, 91 transactions): Conflicting Instructions → Context Bloat (support 0.14, confidence 0.81, lift 1.76); Skill Leakage → Lint Leakage (0.24, 0.76, 1.19); {Conflicting, Skill Leakage} → Context Bloat (0.06, 0.83, 1.81). Context Bloat + Lint Leakage is the most frequent pair (12 files); 15 combinations occur in ≥2 files.
- **Confidence**: emerging
- **Quote**: "We observe that configuration smells frequently overlap in AGENTS.md files" (Section VII)
- **Our assessment**: Note the intro's phrase that these "increase the likelihood of Context Bloat by 83%" misreads confidence 0.83 as a likelihood increase; cite lift/confidence, not that phrasing.

## Concrete Artifacts

```
Smell catalog and detectors (paper Table II, as summarized; counts out of 100 repos)
Context Bloat           threshold >=200 lines                          42 detected
Skill Leakage           LLM (gemini-3.1-flash-lite, temp 0)            35 detected, 6 FP
Lint Leakage            LLM                                            62 detected, 4 FP
Blind Reference         LLM + TP/FP examples in prompt                 16 detected, 2 FP
Init Fossilization      single commit in file history (/init output)   24 detected
Conflicting Instructions LLM + examples                                28 detected, 12 FP
Validation: manual check of detections by first author; recall not reported.
Sample: top 100 by stars (GitHub Search API, Jan 2026), 39 AGENTS.md / 61 CLAUDE.md, non-applications removed.
```

## Cross-References

- **Corroborates**: `blog-addyosmani-audit-agent-files.md` Claim 2 cites this paper's three headline figures secondhand; this note is the primary source (figures match). `blog-humanlayer-writing-a-good-claude-md.md` gives the same kind of practitioner advice (brevity, no style rules) that this paper codifies as smells.
- **Contradicts**: None filed. Note the tension of framing only: `paper-gloaguen-agentsmd-effectiveness.md` Claims 1–3 show measured effects of context files, while this paper's smells are unvalidated against outcomes.
- **Extends**: `paper-gloaguen-agentsmd-effectiveness.md` (does the file help?) with a descriptive question: what goes wrong in real files? `paper-lulla-agentsmd-efficiency.md` (efficiency of AGENTS.md) is complementary.
- **Novel**: The six-smell taxonomy, detector heuristics with precision figures, and co-occurrence statistics; "Init Fossilization" (never-updated /init output) and "Blind Reference" are new to the corpus.

## Guide Impact

- **Chapter context.md**: Where instruction-file hygiene is discussed, cite the six-smell checklist and state prevalence with scope: "detected in the top 100 starred repos," not "in the wild."
- **Chapter harness.md**: Use Lint Leakage and Skill Leakage as concrete rules: push style to linters/hooks and task procedures to skills.
- **Chapter principles.md**: If a general hygiene claim is made, mark the 200-line threshold as practitioner convention (Claim 4), not empirical.
- **Osmani note**: Replace secondhand citation with this note.

## Extraction Notes

- Read via arXiv HTML (v5) rendering through a summarizing fetch; the PDF could not be text-extracted in this environment (no PDF tooling). Quotes are limited to short fragments reported with section locations and should be spot-checked against the PDF; the abstract page was used for venue/dates.
- Paper-internal inconsistencies: Skill Leakage precision is 86% in text but 82% in Table II (29/35 ≈ 83%); headline percentages use detected counts (confirmed: Skill 29, Lint 58).
- Limitations: single-rater validation, no recall, LLM non-determinism, popularity-biased sample, Google-only grey literature, no outcome measurement.
