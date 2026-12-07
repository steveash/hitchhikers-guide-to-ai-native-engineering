---
source_url: https://arxiv.org/abs/2605.22175
source_type: paper
title: "SWE-Mutation: Can LLMs Generate Reliable Test Suites in Software Engineering?"
author: Yuxuan Sun, Yuze Zhao, Yufeng Wang, Yao Du, Zhiyuan Ma, Jinbo Wang, Mengdi Zhang, Kai Zhang, Zhenya Huang
date_published: 2026-05-21
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: emerging
issue: "#5196"
---

# SWE-Mutation: Can LLMs Generate Reliable Test Suites in Software Engineering?

> An ACL 2026 Findings benchmark (800 SWE-bench-derived instances, 2,636 mutants, seven LLMs) showing that model-written tests often fail to reproduce the target issue and kill far fewer hard mutants than easy ones, which supports using mutants as an independent check on agent-written tests, but is a benchmark-construction paper, not a verification-workflow study.

## Source Context

- **Type**: paper (arXiv 2605.22175v1, cs.SE/cs.AI, 21 May 2026; ACL 2026 Findings; 24 pages, 8 figures)
- **Author credibility**: Academic authors; the work targets the shortage of reliable tests for repair-trajectory synthesis and RL feedback. Evaluation is by the authors on their own benchmark; no independent replication yet.
- **Scope**: Python (500 instances, 1,664 mutants) and a nine-language multilingual subset (300 instances, 972 mutants), built on SWE-bench Verified and SWE-bench-Multilingual. Two tasks: test generation and test repair. Not covered: whether mutation gating improves real-world agent outcomes in production repos.
- **Read method**: arXiv HTML v1 read through Appendix G (prompts); the final appendix text (appendix H and footer) contains only a language-polish note. Quotes below were taken from the HTML; the fetch tool summarizes pages, so the Assayer should spot-check them against the source.

## Extracted Claims

### Claim 1: Model-synthesized test suites tend to be trivial and weak at separating correct from incorrect code
- **Evidence**: Motivation of the paper; tested across seven LLMs.
- **Confidence**: emerging
- **Quote**: "the synthesized test suites tend to be trivial."
- **Our assessment**: Consistent with the guide's premise that agent-written tests need an independent check. The paper's own measurements (Claims 2-3) are the real evidence.

### Claim 2: Models write valid test diffs but often not tests that reproduce the issue (high Pass@1, low VRR)
- **Evidence**: VRR (verification) = tests fail on buggy code and pass on the golden fix. Best test-generation VRR in the abstract is 10.20% (DeepSeek-V3.1); in Mini-Swe-Agent Claude Sonnet 4.5 reaches 29.80% VRR, GPT-oss-120B 8.00%. Test repair is easier: Claude Sonnet 4.5 in Claude Code has VRR 59.20%.
- **Confidence**: emerging
- **Quote**: "VRR measures how often the model successfully reproduces the specific issue without breaking correct functionality."
- **Our assessment**: Strong caution against treating "tests exist and pass" as evidence. Note VRR is relative to the SWE-bench golden fix, a narrower setting than general agent test-writing. The 10.20% abstract figure is for one model in one setup; stronger models/agents score higher in the paper's tables.

### Claim 3: Detection (RDR) is the share of mutants killed; test-suite RDR is only 36.15% for the best generation result in the abstract
- **Evidence**: RDR is a micro-average over mutants the original test suite missed; for test generation it reduces to the plain mutation score. Claude Sonnet 4.5 generation RDR 63.70% (Mini-Swe-Agent); GPT-oss-120B 25.61%; test repair top RDR 81.15% (Claude Code).
- **Confidence**: emerging
- **Quote**: "which specifically represents the relative proportion of mutants killed by the test suites."
- **Our assessment**: The 36.15% headline is DeepSeek-V3.1, not the best model overall; do not cite it as "LLM tests kill ~36% of mutants" generally.

### Claim 4: Agentic, LLM-generated mutants are harder to detect than conventional ones (average detection 71.04% to 39.81%)
- **Evidence**: Four-module generator (Locate, Mutation, Judge, Self-Play) with five strategy groups; for Claude Sonnet 4.5 RDR: rule-based (cosmic-ray) 75.43%, few-shot 69.52%, agentic 63.70%. Mutants must fail at least one F2P test; Self-Play keeps the top 50% that evaded more than 3 test suites. 100 sampled mutants: Realistic Rate 38% / 72% / 100% and compilability 100% / 84% / 93% (rule-based / few-shot / agentic).
- **Confidence**: emerging
- **Quote**: "Our agentic mutation ensures more realistic and discriminative evaluation metrics"
- **Our assessment**: Implication: a low-effort operator-based mutation score overstates test quality. Caveats: the numbers come from mutants *selected* for evading tests, so low detection is partly by design; "realistic" is judged on 100 samples by the authors.

### Claim 5: Adding a stronger agent harness (Claude Code) improves Pass@1 and VRR but not clearly RDR
- **Evidence**: Authors compare Mini-Swe-Agent and Claude Code; RDR shows no clear upward trend. Claude Sonnet 4.5 repair VRR 42.60% (Mini-Swe-Agent) vs 59.20% (Claude Code).
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Better scaffolding helps tests reproduce bugs but does not by itself make them discriminative; authors attribute this to model capability. Bears on "just use a better harness" arguments.

### Claim 6: Performance drops in multilingual settings and failure causes are mostly issue misunderstanding and environment mismatch
- **Evidence**: Claude Sonnet 4.5 repair VRR 42.60% (Python) to 33.33% (multilingual). Java, PHP, Rust outperform C/C++ and JS/TS. Failure modes include "Lack of Global Understanding", unstable cross-file interaction, and indentation errors from sed-based editing; issue misunderstanding and inconsistent package versions are the most common causes (Table 12).
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Many failures are environment/setup, not test-design, so part of the low VRR is infrastructure rather than model judgment.

### Claim 7: The oracle problem and generator bias limit the benchmark
- **Evidence**: Golden tests/code may be imperfect ground truth. Claude-4 generated the mutants; swapping in DeepSeek-V3.1 and Qwen3-Coder changed RDR by at most about 1.5 points with confidence intervals covering zero (App. D.2). Statistical analysis covers only the Claude Code repair setting.
- **Confidence**: emerging
- **Quote**: "This phenomenon, widely known in software testing as the oracle problem"
- **Our assessment**: Honest limitation list; small mutator-bias check is reassuring but narrow.

## Concrete Artifacts

```
Models (paper, Sec. 4): Claude Sonnet 4.5, Claude Sonnet 3.7, Qwen3-Coder-480B-A35B-Instruct,
DeepSeek-V3.1, Kimi K2-0905, GPT-oss-120B, GLM-4.6. Frameworks: Mini-Swe-Agent, Claude Code.

Agentic mutation pipeline (paper, Sec. 3): Locate -> Mutation -> Judge -> Self-Play
  Locate: restrict mutation to files modified in the golden solution
  Judge: mutant must fail at least one F2P test
  Self-Play: keep the top 50% of mutants that evaded more than 3 test suites
Strategy groups (a-e) include API contract violations, boundary/conditional logic,
type/data shape, stateful sequences, test-expectation alignment.
```

Selected results (paper tables; Claude Sonnet 4.5 unless noted): repair/Claude Code VRR 59.20%, RDR 81.15%; generation/Mini-Swe-Agent VRR 29.80%, RDR 63.70%; GPT-oss-120B generation VRR 8.00%, RDR 25.61%.

## Cross-References

- **Corroborates**: `paper-zhao-coverage-mutation-llm-tests-replication.md` (Claims 1-2 there: mutation/coverage signals about LLM tests are informative only in limited settings; both papers urge caution about trusting LLM-written tests) and `blog-fowler-vaccari-tests-as-data.md` (tests as the verification artifact for AI-generated code; this paper measures how weak model-written ones are).
- **Contradicts**: None found. Mild tension worth noting but not a contradiction: this paper uses mutant detection as the *quality yardstick* for test suites, while the Zhao replication finds mutation score is a reliable signal mainly between models and not within one model's suites; these differ in unit of comparison.
- **Extends**: Adds a benchmark-scale measurement of detection rates on agent-written tests, with an LLM-driven mutant generator the Zhao note does not discuss.
- **Novel**: Agentic mutant generation with test-evasion self-play; evidence that conventional operator-based mutation overstates detection (71.04% vs 39.81%); VRR vs Pass@1 gap.

## Guide Impact

- **Chapter verification (`guide/verification.md`)**: In "Mutation testing: check that the suite would notice", add this paper as benchmark evidence that model-written tests are weak at reproducing issues (VRR) and at killing harder mutants, and note that cheap rule-based mutation likely overstates suite quality. Pair it with the Zhao replication caveat in "Counter-evidence". Avoid the overclaim that the paper validates mutation gating as a workflow; it uses mutants to *score models*.
- **Known Verification Failure Modes**: Add "tests that pass but do not reproduce the issue" (high Pass@1, low VRR).
- **Chapter evals (`guide/evals.md`)**: Mention that LLM-generated tests used as eval/RL signal are only as good as their discrimination; this paper's stated motivation.

## Extraction Notes

- The abstract page and HTML v1 were read. The fetch tool returned summaries, so some quotes were captured via a summarizing step; I kept quotes to short fragments. The Assayer should spot-check.
- Open question from triage: reusability of the generator. The paper calls it "language-agnostic" and the abstract points to public code/data, but I could not confirm from the HTML how easily it adapts to new repositories. It also restricts mutation to files in the golden solution, which presumes a known fix, so it is not a drop-in verification step for new work.
- Figures from the issue body were checked: 800 instances, 2,636 mutants, nine languages, 10.20% / 36.15%, 71.04% to 39.81% all match the abstract.
