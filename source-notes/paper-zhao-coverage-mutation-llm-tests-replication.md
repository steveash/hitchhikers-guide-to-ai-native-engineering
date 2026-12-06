---
source_url: https://arxiv.org/abs/2607.22880
source_type: paper
title: "Do Coverage and Mutation Scores of LLM-Generated Test Suites Correlate with Their Effectiveness? (Replicability Study)"
author: Junda Zhao, Shurui Zhou, Eldan Cohen (University of Toronto)
date_published: 2026-07-24
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: emerging
issue: "#5197"
---

# Do Coverage and Mutation Scores of LLM-Generated Test Suites Correlate with Their Effectiveness? (Replicability Study)

> An ISSTA 2026 conceptual replication on Defects4J (11 LLMs, 101,123 tests) finding that coverage and mutation score are informative for comparing *models* when the code under test is assumed bug-free, but not reliable indicators of bug detection when the code under test is already buggy, and that mutation analysis is not applicable there at all.

## Source Context

- **Type**: paper (peer-reviewed, PACMSE vol. 3 / ISSTA 2026; arXiv:2607.22880v1, 24 Jul 2026; replication package on GitHub and Zenodo)
- **Author credibility**: University of Toronto software-engineering / ML researchers. The paper is a replication of two well-known studies (Inozemtseva & Holmes 2014; Papadakis et al. 2018) and ships data and scripts.
- **Scope**: Java only, Defects4J v3.0, 318 buggy focal methods across 17 projects, unit tests generated for a single method from a single fixed prompt workflow (Yang et al. 2024), temperature 0, one-shot generation (no agent loop, no iteration). Not covered: agentic test-writing loops, other languages, specification-only (black-box) prompting.
- **Read method**: arXiv HTML version (v1) read in full (all sections, threats to validity, discussion). Some large tables were only partially captured; numbers quoted below are those stated in prose or visible tables.

## Extracted Claims

### Claim 1: For LLM-generated tests, coverage and mutation score are informative proxies for real-bug detection only in the regression-style setting where the code under test can be assumed bug-free
- **Evidence**: 8,268 generated suites (101,123 tests) from 13 model settings on 318 Defects4J focal methods; correlation analysis in combined, intra-model and inter-model views. With bug-free input, inter-model coverage↔bug-detection correlations are moderate to strong; branch coverage is strong at k=5 and k=10 and r=0.679 at k=3. Raw mutation score↔bug-detection is moderate to strong at inter-model level.
- **Confidence**: emerging (single benchmark, Java, small n=13 at the inter-model level)
- **Quote**: "in regression-style settings where the code provided to the LLM can be reasonably assumed bug-free, these metrics can provide meaningful signals when comparing across models"
- **Our assessment**: Buy it, with the scope condition. Note the signal lives mostly at the *between-model* level; see Claim 3.

### Claim 2: When the code under test is already buggy, coverage no longer predicts bug detection and mutation analysis is not applicable
- **Evidence**: Tests regenerated from the buggy version; coverage measured on the buggy version correlated with detection. Correlations are weak in combined, intra-model and inter-model views (full coefficients only in the replication package). Mutation testing is excluded by construction because it presupposes a green suite on the code under test.
- **Confidence**: emerging
- **Quote**: "when the code-under-test is buggy, correlations between coverage and bug detection become uniformly weak across all three views, indicating that coverage measured on the buggy code is not informative of whether the generated tests detect that bug."
- **Our assessment**: The strongest finding for the guide. Mutation-score gating checks "would this suite catch changes to behavior currently believed correct", not "does this suite find the bug that is already there".

### Claim 3: Correlations between proxy metrics and effectiveness are mostly an inter-model phenomenon; within one model's suites they are weak
- **Evidence**: Intra-model correlations are weak (typically below 0.2 for coverage vs bug detection); combined-view correlations are weak-to-moderate; only the inter-model view (13 data points) reaches moderate/strong.
- **Confidence**: emerging
- **Quote**: "This drop suggests that the stronger combined-view correlation might be driven primarily by differences between models, motivating a closer look at the inter-model view."
- **Our assessment**: Implication: a higher mutation score is evidence one *model/setup* is better than another, not that a given suite from a given model is better than another suite from the same model. That cuts against using per-PR mutation score as a fine-grained quality ranking.

### Claim 4: LLMs generating tests from buggy code tend to encode the bug as expected behavior
- **Evidence**: Worked example: Defects4J Lang-14, `StringUtils.equals`. Bug-free input yields `assertTrue(StringUtils.equals("abc", new StringBuilder("abc")))`; buggy input yields `assertFalse(...)` for the same call. Cites Huang et al. 2025 that bug-detecting tests are substantially fewer from buggy input.
- **Confidence**: emerging (illustrative example plus cited prior work)
- **Quote**: "the LLM treats this faulty behavior as intended and generates a test that asserts the incorrect outcome via assertFalse"
- **Our assessment**: Concrete, memorable failure mode of implementation-derived tests: the oracle is conditioned on the code. Relates directly to tautological-test concerns in the Böckeler note.

### Claim 5: Test suite size is not a dominant confounder for LLM-generated tests, unlike for human-written tests
- **Evidence**: Size correlates only weakly with mutation score and bug detection (inter-model bug detection correlation ~0.4, not significant); fixing suite size at k∈{3,5,10} lowers correlations only modestly. Authors attribute this to suites being generated per focal method (size reflects the method's needs) rather than sampled from a project-wide pool.
- **Confidence**: emerging
- **Quote**: "our results for LLM-generated tests provide little support for this conclusion."
- **Our assessment**: Plausible but partly a design artifact (per-method suites of ~10 tests). Do not read it as "more tests never help".

### Claim 6: Different coverage criteria carry complementary information; stricter criteria (MC/DC) are worth reporting alongside statement/branch coverage
- **Evidence**: Coverage-type correlations are only moderate to strong, and modified condition coverage correlates weakly with statement/branch coverage under accumulated aggregation. Branch coverage was the strongest predictor of bug detection inter-model.
- **Confidence**: emerging
- **Quote**: "reporting multiple coverage criteria, including stricter ones such as modified condition coverage, can provide additional information about LLM-generated test suites."
- **Our assessment**: Contradicts Inozemtseva's "use the simple measure" advice for this setting. Minor for the guide.

### Claim 7: Test-correctness measures (compiles/passes) should be read as cost-effectiveness, not as bug-detection effectiveness
- **Evidence**: Argument in discussion item ⑥, drawing on weak size correlations.
- **Confidence**: anecdotal (argument, not directly tested)
- **Quote**: "correctness measures should not be conflated with bug detection effectiveness; instead, they are better viewed as measures of cost-effectiveness."
- **Our assessment**: Useful distinction: a high pass rate is not evidence the tests find bugs.

### Claim 8: Most LLM test-generation evaluations inherit the pre-LLM regression-testing assumption, and almost none consider buggy input
- **Evidence**: Table 1 review of 17 studies: coverage and correctness dominate; five report mutation, four evaluate real-bug detection; only Huang et al. consider buggy input.
- **Confidence**: emerging (literature survey by the authors)
- **Quote**: "except for Huang et al. (Huang et al., 2025), no prior study considers the setting in which the input code itself may be buggy."
- **Our assessment**: Explains why vendor/benchmark claims that rest on coverage or mutation score deserve scrutiny about what the code-under-test assumption was.

### Claim 9: Authors recommend directly measuring bug-finding ability, and report multiple metrics under multiple aggregations
- **Evidence**: Discussion ② and RQ3 summary: mutation-variant (raw vs normalized) matters for bug-detection correlation; raw mutation score correlated better inter-model.
- **Confidence**: emerging
- **Quote**: "we emphasize the need to directly evaluate an LLM’s ability to generate tests that detect bugs in the code-under-test."
- **Our assessment**: Agree. Practical analogue for agent workflows: seed known bugs / use fail-to-pass checks, in addition to mutation score.

## Concrete Artifacts

```
Source: Figure 4 (Defects4J Lang-14), arXiv:2607.22880 §5.4

Bug-free focal method (excerpt):
  if (cs1 instanceof String && cs2 instanceof String) return cs1.equals(cs2);
  return CharSequenceUtils.regionMatches(cs1, false, 0, cs2, 0, Math.max(cs1.length(), cs2.length()));
Buggy focal method: ends with `return cs1.equals(cs2);`

LLM test from bug-free input:  assertTrue(StringUtils.equals("abc", new StringBuilder("abc")));
LLM test from buggy input:     assertFalse(StringUtils.equals("abc", new StringBuilder("abc")));
```

```
Source: §3.6 and §3.7 measurement definitions
- Coverage: CodeCover (statement, branch, modified condition coverage)
- Mutation: PIT; raw = killed / mutants of the focal method; normalized = killed / mutants covered
- Bug detected: suite contains a test that passes on the fixed version and fails on the buggy version
- Correlation strength (Guilford): |r| <0.4 weak, 0.4-0.7 moderate, 0.7-0.9 strong, >0.9 very strong
- Suites: 1,000 draws of 100 focal methods; fixed sizes k in {3,5,10}
```

## Cross-References

- **Corroborates**: [[blog-fowler-boeckeler-tdd-in-the-agent-loop]] Claim 5 (test-first did not prevent tautological tests; one test checked the implementation's output against itself) and Claim 6 (red result does not prove failure was for the right reason). This paper adds a measured mechanism: tests derived from the implementation encode the implementation's behavior, including its bugs (Claim 4 here).
- **Contradicts**: None filed. This paper only partly qualifies the mutation-testing recommendation in [[blog-fowler-boeckeler-tdd-in-the-agent-loop]] Claim 11 and the mutation validation in [[blog-simonwillison-condense-json-1-1]] Claim 10; both are regression/validation settings where the paper says the signal holds, so it is a scope condition, not an opposed claim.
- **Extends**: [[blog-simonwillison-condense-json-1-1]] Claim 10 (mutation testing validated a property-based suite): the paper bounds what such validation can show (regression-style, cross-model comparisons) and does not refute it.
- **Novel**: Peer-reviewed, large-scale evidence on whether coverage/mutation track real-bug detection for LLM-written tests; the buggy-input failure of coverage; the observation that correlations are mostly inter-model; suite size not being a strong confounder. Topically adjacent but not read here: issue #5196 (SWE-Mutation).

## Guide Impact

- **Chapter verification (`guide/verification.md`, "Mutation testing: check that the suite would notice")**: Add a scope caveat citing this paper: mutation score checks regression-style sensitivity on code assumed correct; it does not tell you the suite finds bugs already present. Add the Lang-14 `assertFalse` example as the failure mode, and recommend pairing mutation score with a check anchored to intended behavior (specs, fail-to-pass tests, known-bug seeding).
- **Chapter teams (`guide/teams.md`, mutation-score comparison, ~line 605)**: If it compares models or setups by mutation score, that is the supported use; if it ranks individual suites, note that within-model correlations are weak (Claim 3).
- **Chapter harness (`guide/harness.md`, output-verification loop)**: Note that mutation/coverage gates in the loop are regression guards, and that pass rate is a cost metric, not a bug-detection metric (Claim 7).
- Do not reverse the mutation-testing recommendation; qualify it (emerging confidence; Java/Defects4J, single-shot generation).

## Extraction Notes

- Read the full arXiv HTML (v1); the PDF fetch returned binary only. Sections 4.1-4.4, 5.1-5.3 and 6.2 tables were partially captured; the claims use only numbers stated in prose.
- Inter-model analyses rest on 13 data points (authors acknowledge reduced power).
- The study is single-shot per-method generation, not agentic; extrapolation to agent loops that iterate against test feedback is ours, not the paper's.
- Contradiction check: no opposed claim found in existing notes, so no contradiction issue filed.
