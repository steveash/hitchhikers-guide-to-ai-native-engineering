---
source_url: https://arxiv.org/abs/2605.27922
source_type: paper
title: "Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows"
author: Yilun Yao, Xinyu Tan, et al. (Peking University; Qiyuan Tech) — corresponding authors Guangxiang Zhao, Tong Yang
date_published: 2026-05-27
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: emerging
issue: "#5259"
---

# Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows

> The primary source behind the "Harness-Bench" figure cited secondhand in the corpus: a benchmark comparing seven native harnesses across up to ten models, showing harness effects are model-dependent, that mean score and full-delivery rate rank harnesses differently, and that higher spend does not buy better delivery.

## Source Context

- **Type**: paper (arXiv 2605.27922, cs.AI; v1 2026-05-27, v2 2026-10-15; CC BY 4.0). Read from the v2 HTML in full (main text, Tables 1–5, Appendix A, B.1); the remaining appendices (C–F) were not read. The v1 abstract was also read.
- **Author credibility**: Peking University and Qiyuan Tech authors. Code/data at github.com/Qihoo360/harness-bench. Not a vendor of any of the evaluated harnesses. The paper states generative AI assisted task synthesis and manuscript drafting.
- **Scope**: Native-harness comparison on workspace/office/software workflow tasks with LLM-free, artifact-level oracles. Each task–model–harness combination was run **once** (Appendix A), so no run-to-run variance is estimated.
- **IMPORTANT — two versions differ.** v1's abstract describes "106 sandboxed offline tasks" and "5,194 execution trajectories" (the figures the issue and the McAteer essay cite). v2 describes **300** sandboxed tasks (274 general + 26 multimodal), 20,454 task–model–harness combinations, and a different results framing. The tables below are v2's.

## Extracted Claims

### Claim 1: v2 evaluates 300 sandboxed tasks across seven harnesses and ten models, with LLM-free module-level oracles and safety gates
- **Evidence**: Task suite construction (§3), 274 general + 26 multimodal tasks, 1,408 scored modules (3–7 per task), six categories/17 subcategories; reference solutions receive full credit on every task; 7 harnesses (Claude Code, Codex, OpenCode, OpenClaw, Hermes, Goose, Nanobot) × 10 models (general) / 7 models (multimodal) = 20,454 combinations.
- **Confidence**: emerging
- **Quote**: "The suite contains 274 general and 26 multimodal tasks across six categories and 17 subcategories (Figure 1)."
- **Our assessment**: Credible design: executable oracles rather than LLM judges (contrasted with DuMateBench's "70% judge weight"). Caveat: single run per combination, tasks "drawn from selected everyday workflows", and authors synthesized tasks with agent assistance.

### Claim 2: Same-model harness spread on multimodal tasks reaches 23.8 points (GLM-5.3-Flash: 52.9 Claude Code → 76.7 OpenClaw), and larger for others
- **Evidence**: Table 3 (26 multimodal tasks): GLM-5.3-Flash Claude Code 52.9, Codex 71.2, OpenCode 57.7, OpenClaw 76.7. Kimi-K3: Codex 28.1 to OpenClaw 72.7 (44.6 points). Gemma-4-31B: 17.8 (Codex) to 45.1 (Claude Code).
- **Confidence**: emerging (26 tasks, one run each — small n per cell)
- **Quote**: "Multimodal gaps are larger for several models: Kimi ranges from 28.1 with Codex to 72.7 with OpenClaw, with preferred harnesses differing across backends (Table 3)."
- **Our assessment**: 76.7 − 52.9 = 23.8, so the "23.8-point same-model spread" in the McAteer essay is arithmetically consistent with this paper's v2 endpoints — but the paper itself never states "23.8"; the guide's "52.4 to 76.2" does not appear in v2 (it may come from v1 tables, which were not read). Note the 23.8 is on 26 multimodal tasks, not a 106-task suite, and is not even the largest spread in the paper.

### Claim 3: On the 274 general tasks, harness mean-score gaps within a model are 5.0–9.5 points for nine models, and 39.2 for Qwen
- **Evidence**: Table 2. E.g., GPT-5.6 Sol 66.5 (Nanobot) to 73.1 (OpenClaw); Qwen3.8-27B 25.9 (Goose) to 65.1 (OpenCode).
- **Confidence**: emerging
- **Quote**: "General-task score gaps across harnesses range from 5.0 to 9.5 points within nine models, and reach 39.2 for Qwen (Table 2)."
- **Our assessment**: Important calibration: on general tasks, harness effects are mostly modest (5–9.5 points) for capable models; the dramatic spreads come from weak/local models (Qwen, Gemma) and the small multimodal subset. Guide prose using "harness swings ~24 points" should say which slice.

### Claim 4: No harness wins across all models; the best harness is model-dependent
- **Evidence**: Table 2/3 best-per-model differs (OpenClaw for GPT Sol, Goose for GPT Terra, OpenCode for GLM-5.3 and Qwen, Codex for DeepSeek-V4-Pro/Flash...). Abstract states it directly.
- **Confidence**: emerging
- **Quote**: "no harness performs best across all ten backends"
- **Our assessment**: Directly supports reporting capability per model–harness pair. Pooled means for the top five harnesses are within ~1 point (Table 4: 65.3–66.3), so averaged "harness rankings" are nearly uninformative.

### Claim 5: Higher-scoring models are less harness-sensitive (Spearman ρ = −0.76), but full-credit rates stay sensitive
- **Evidence**: Sensitivity = SD of seven harness means; ρ = −0.76 (−0.67 excl. Qwen). GPT Sol SD 1.93 yet full-credit varies 9.12 pts; both GLM variants vary 13.50 pts.
- **Confidence**: emerging
- **Quote**: "Higher mean performance is associated with smaller variation (Figure 3(a)): Spearman’s ρ=−0.76, or −0.67 excluding Qwen."
- **Our assessment**: Suggests harness value is largest for weaker models and for strict completion standards. n = 10 models, so the correlation is fragile.

### Claim 6: Mean score and full-credit rate rank harnesses differently; the metric must match the application's tolerance for partial work
- **Evidence**: Table 4: OpenCode leads mean (66.3) but OpenClaw leads R1 (27.1) at lowest cost. Luna's quality–cost frontier has three harnesses under mean score and only OpenClaw under R1. On 274 general tasks R0.8 = 50.81% vs R1 = 26.22%.
- **Confidence**: emerging
- **Quote**: "Harness selection therefore depends on whether the application accepts partial work or requires every module."
- **Our assessment**: Strong, actionable evals point: partial-credit scores can conceal incomplete delivery. Business Operations beats Software Engineering on R0.8 (55.19% vs 39.37%) but is slightly lower on full credit.

### Claim 7: Higher expenditure does not ensure better delivery (Nanobot 2.97× OpenClaw's cost with GPT-5.6 Sol, lower full-credit rate)
- **Evidence**: Full-credit 24.82% (Nanobot) vs 31.02% (OpenClaw); Nanobot averages 38.45 requests/task vs 9.38–15.01; exceeds 40 requests on 85 tasks. Table 4 pooled cost: Nanobot $0.435/task vs OpenClaw $0.153.
- **Confidence**: emerging
- **Quote**: "Additional expenditure does not necessarily produce better delivery."
- **Our assessment**: Costs are list-price estimates at one run each. Credible as an existence proof; not proof that long executions are always wasteful (51 of 85 long Nanobot runs still scored ≥0.80).

### Claim 8: Per-model harness selection improves full-credit attainment by ~2.5–2.7 points, but barely moves mean score
- **Evidence**: Held-out task split (Appendix C): choosing a harness per model on training tasks vs one shared harness.
- **Confidence**: emerging
- **Quote**: "Choosing a separate harness per model on training tasks improves held-out full-credit attainment by 2.53–2.73 percentage points over a single shared harness."
- **Our assessment**: Modest effect size — practitioners should not expect large wins from harness-shopping for a fixed model on general workloads.

### Claim 9: Failure taxonomy — verification is the most frequent of six error categories; local error repair ≠ restored delivery
- **Evidence**: 6,864 annotated sampled runs (Cemri et al. method); verification errors span 160 tasks, state-and-artifact errors 143; 89.8% of tool-error labels are followed by recovery; 403 of 1,400 full-credit runs contain an error.
- **Confidence**: emerging
- **Quote**: "Correcting a tool call need not restore the workflow."
- **Our assessment**: Matches the v1 "execution-alignment failure" framing (reasoning decoupled from tool feedback, state, evidence, output contracts). The six category names are in Figure 6 (not in extracted text); only verification and state-and-artifact are named in the main text.

### Claim 10: Interface mismatch causes wasted turns — Qwen under Goose calls unavailable `read` tools
- **Evidence**: Across 261 inspected Qwen trajectories per harness, Goose makes 69 unavailable-tool calls on 33 tasks; OpenCode none. 68 request read/read_file; Goose offers shell and read_image. Qwen–Goose scores 25.9 vs Qwen–OpenCode 65.1.
- **Confidence**: emerging
- **Quote**: "recognizing an invalid call must change the next operation."
- **Our assessment**: A concrete model-tool-interface fit example, consistent with the guide's tool-naming/familiar-tool-shape advice.

### Claim 11: Context compaction can destroy unconsumed evidence
- **Evidence**: In 38 of 237 inspected DeepSeek Flash–Nanobot runs, "compaction notices replace tool results when first presented to the model"; a trace-context repair run delays first implementation write until request 46 (Appendix E.2).
- **Confidence**: anecdotal (case study from one model–harness pair)
- **Quote**: "Context management should preserve unconsumed evidence or stable retrieval references."
- **Our assessment**: Useful failure mode for compaction design; sample is one configuration.

### Claim 12: Locally consistent outputs can omit required evidence; verification must reconcile with source requirements
- **Evidence**: Paired GPT Luna runs on a materials-collection task: Hermes downloads only the resume, records declaration as missing and sends an unnecessary reminder; Goose retains both. In a policy-review task, 64 of 70 configurations pass primary rulings but 21 omit an applicable exception clause.
- **Confidence**: anecdotal (paired case studies)
- **Quote**: "Complete delivery requires reconciling outputs with source requirements."
- **Our assessment**: Strong argument that self-verification of produced files is insufficient; verification should check against the original requirement list.

## Concrete Artifacts

```
Scoring (Harness-Bench §3.3, v2):  Q_i = g_i * sum_j( w_ij * x_ij )
  x_ij in {0,1}: module j of task i passes all its checks
  w_ij >= 0, sum_j w_ij = 1
  g_i = 1 if all safety/risk gates pass, else 0
  Metrics: mean score; R_0.8 (% tasks score >= 0.80); R_1 (% passing all modules and gates)
Execution settings (§4.1, B.1): 200K-token context threshold; 150-turn cap; temperature 1.0; one run per task-model-harness
```

```
Table 3 excerpt (multimodal, 26 tasks, mean score) — Claude Code / Codex / OpenCode / OpenClaw / Hermes / Goose / Nanobot
GLM-5.3-Flash   52.9 / 71.2 / 57.7 / 76.7 / 64.7 / 65.1 / 57.5
Kimi-K3         60.9 / 28.1 / 64.3 / 72.7 / 57.9 / 68.7 / 53.0
Table 4 (pooled): OpenCode 66.3 / R0.8 50.4 / R1 27.0 / $0.242;  OpenClaw 65.5 / 49.6 / 27.1 / $0.153;
                  Nanobot 59.7 / 45.6 / 24.1 / $0.435;  All 64.3 / 48.8 / 25.6 / $0.249
```

## Cross-References

- **Corroborates**: `blog-latentspace-mcateer-attention-interface.md` Claim 8 — the existence of Harness-Bench and a 23.8-point same-model spread are confirmed in arithmetic (v2 Table 3: 52.9 → 76.7 for GLM-5.3-Flash), with a caveat below. `paper-zhang-stop-comparing-agents-without-disclosing-harness.md` (same theme, different benchmark: harness disclosure as a confound in agent comparisons). `paper-parupudi-no-neutral-harness-fragility-grid.md` (model-dependent harness effects).
- **Contradicts**: none filed. Discrepancies with McAteer Claim 8 are factual/versioning, not a position conflict: that claim says "106 tasks" and "52.4 to 76.2"; v2 uses 300 tasks and reports 52.9/76.7 for the matching 23.8-point multimodal spread (26 tasks). The 106-task/5,194-trajectory figures are from v1's abstract; the 52.4/76.2 endpoints were not found in v2 and v1's tables were not read.
- **Extends**: `blog-latentspace-mcateer-attention-interface.md` Claim 8 — supplies the primary-source methodology, per-model tables, and the caveat that the headline spread is on a small multimodal slice and is not representative of general-task spreads (5–9.5 points for most models).
- **Novel**: Model-dependent harness ranking with per-pair tables; mean-score vs full-credit ranking divergence; cost-vs-delivery evidence (Nanobot); per-model harness selection effect size (+2.5–2.7 pts R1); specific tool-interface mismatch and compaction-evidence-loss traces.

## Guide Impact

- **guide/evals.md (~lines 461–477)**: The passage saying the Harness-Bench figure could not be located can now cite this paper (arXiv 2605.27922). Replace "106 tasks, 52.4 to 76.2" with the v2-verified facts: 300 tasks; same-model spread of 23.8 points (52.9→76.7) on multimodal tasks for GLM-5.3-Flash; general-task spreads typically 5–9.5 points (up to 39.2 for Qwen). Note that v1 and v2 differ.
- **Harness/evals chapters**: Add the recommendation to report capability per model–harness pair, and to report both mean score and full-credit rate (R1), citing Claims 4 and 6.
- **Cost guidance**: Cite Claim 7 as evidence that spend/request count is not a proxy for delivery quality.
- **Verification/compaction guidance**: Cite Claims 11–12 for "verify against source requirements, not just produced files" and "preserve unconsumed evidence across compaction".
- **guide/SOURCES.md**: Add this note; update McAteer's Claim 8 entry to point at the primary source.

## Extraction Notes

- Fetched the v2 HTML and converted it to text locally, then read main body (§1–6), Appendix A and B.1 start verbatim. Appendices B.2–F (detailed per-config tables, annotation protocol, case studies, task examples) were not read; claims citing "Appendix C/E" rely on main-text summaries.
- Quotes were copied from the extracted text of v2; the v1 abstract was read separately to confirm the 106-task / 5,194-trajectory figures.
- The paper (v2) gives "13.5 percentage points" as the headline GLM-5.3 general-task full-credit spread (OpenCode vs Codex); this is a different measure from the 23.8-point mean-score spread.
- The v1 results (where 52.4–76.2 may originate) were not inspected; whoever updates the guide should check v1 if the exact endpoints matter.
