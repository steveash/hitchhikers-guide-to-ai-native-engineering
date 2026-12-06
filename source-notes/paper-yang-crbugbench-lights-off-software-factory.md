---
source_url: https://arxiv.org/abs/2610.13668
source_type: paper
title: "(When) Should a Software Factory be Lights-off? Benchmarking Code Review Agents on Bug Detection"
author: Chenyang Yang, Hao He, Ti-Chung Cheng, Jenna Butler, Emerson Murphy-Hill, Carmen Badea, Christian Bird
date_published: 2026-10-09
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: emerging
issue: "#5194"
---

# (When) Should a Software Factory be Lights-off? Benchmarking Code Review Agents on Bug Detection (CRBugBench)

> A bug-grounded benchmark (1,000 open-source + 800 proprietary tasks) shows frontier review agents catching 71.9% of human-verified bugs in their top-5 comments (up from 47.7% five months earlier), with sharp drops on proprietary repos, and concludes that "lights-off" review is only supported for narrow, low-consequence PRs.

## Source Context

- **Type**: paper (arXiv cs.SE, v1, submitted 2026-10-09; read in full from the arXiv HTML version, v1)
- **Author credibility**: Microsoft-affiliated authors (several, e.g. Murphy-Hill, Butler, Bird, also wrote the Microsoft CLI-agent adoption study already in the corpus). Not yet peer reviewed (preprint). Industry-side data comes from "one large company" and its replication package is not public; an open-source benchmark version is at github.com/malusamayo/CRBugBench.
- **Scope**: Measures *recall of known, human-verified bugs* in the introducing PR (recall@k, top-k self-ranked findings, judged by a three-LLM panel). Does not measure review usefulness, false-positive/noise rate, or precision. Five languages (Python, Rust, C#, JS/TS, Java); popular, mature OSS projects plus two large industry monorepos. Models tested are Feb–Jul 2026 generation (opus-4.6 → opus-5, GPT-5.x), run mainly through copilot-cli.

## Extracted Claims

### Claim 1: The best review agent catches 71.9% of human-verified bugs in its top-5 findings, up from 47.7% over five months of model releases
- **Evidence**: Table 1 (open-source tasks, recall@5). claude-opus-5 (xhigh, copilot-cli): 79.6% pre-merge ("Cmt.") and 64.2% post-merge ("Fix"); claude-opus-4.6 (max): 59.1% / 36.4%. The headline figures are the unweighted average across the two tracks: (79.6+64.2)/2 = 71.9; (59.1+36.4)/2 ≈ 47.7 (verified arithmetic). Denominator: 500 tasks per track from 98 OSS repos. Intermediate points: opus-4.8 70.0/46.6, sonnet-5 64.7/45.2, gpt-5.6-sol 65.6/49.0, gpt-5.5 63.3/47.8, haiku-4.5 43.0/23.0.
- **Confidence**: emerging
- **Quote**: "We also observe a steady increase of review capability from frontier models: From February to July, the review agents have gone from catching 47.7% to 71.9% (with opus-4.6 vs. opus-5 , ***) of bugs, averaged across both pre-merge and post-merge bugs."
- **Our assessment**: The figure is real but conditional: it is top-5 recall on bugs that were later confirmed by humans, on popular OSS repos likely overlapping with training data, with an LLM judge. It is not "71.9% of bugs in your PRs." It is still the best quantitative support in our corpus for "upgrade the model that reviews the code." Note the issue's "five months" is the abstract's wording; the body says February to July.

### Claim 2: Agents do much worse on proprietary industry repositories, up to 25.5% lower, largely because bugs there are less visible in the diff
- **Evidence**: 800 tasks from two industry monorepos (>100k source files on average vs ~3k for OSS per the paper's setup; four models evaluated there). Locally visible bugs: 22.8% in industry tasks vs 46.1% on GitHub. Adjusting for bug visibility alone explains 20% of the gap. Similar upward trend over model generations is reported on the proprietary set.
- **Confidence**: emerging
- **Quote**: "We found that review agents struggle much more with the proprietary portion, dropping up to 25.5% performance, but with a similar promising trend of increased performance over model evolution"
- **Our assessment**: The paper gives only a partial explanation (80% of the gap is unexplained by visibility). Authors also note proprietary code is "certainly not part of models' training data", so the OSS numbers may be inflated by contamination; the paper does not separate contamination from context effects. The industry-side numbers cannot be independently reproduced (replication package unavailable).

### Claim 3: Agents are weaker on larger, more heterogeneous, and bug-fixing PRs, on non-functional/less severe bugs, and on bugs needing non-local reasoning
- **Evidence**: Multivariable logistic regression with adjusted odds ratios: larger diff OR=0.591 (***); heterogeneous diff OR=0.795 (*); bug-fixing PR OR=0.521 (***); usability bugs OR=0.454 (***); more severe bugs OR=1.906 (**); diff-visible bug OR=2.621 (***). No significant effect of language (H3) or repository size once diff size is adjusted (H5). Authors flag these as associations, not causal effects.
- **Confidence**: emerging
- **Quote**: "Agents succeed more with bugs that are directly visible in the diff (OR=2.621, ***), compared to bugs that need additional project knowledge, cross-files check beyond the diff, or run-time checks."
- **Our assessment**: Directly actionable (split PRs; expect weak coverage of usability/maintainability). The "bug-fixing PRs are harder" result is interesting: the authors hypothesise attention is diverted to verifying the fix. The quote above is condensed from the paper's sentence "We also found that agents succeed more with bugs that are directly visible in the diff (OR=2.621, ***), ..." — the quoted fragment starts mid-sentence at "agents succeed".

### Claim 4: Humans alone catch ~50% of bugs, the best agent 71.9%, and combined 82.1%; human strengths (maintainability) differ from agent strengths (severity, reliability)
- **Evidence**: Figure 5(b) and text; interaction regression: humans better at maintainability (OR=2.702, *), worse at more severe bugs (OR=0.450, *) and reliability issues (OR=0.591, *). Caveat in the paper: by benchmark construction, pre-merge bugs are ones humans already caught, so the "humans ~50%" figure is partly an artifact of the 49.7%/50.3% pre/post-merge split.
- **Confidence**: emerging
- **Quote**: "If they were to collaborate together and combine their findings, this can catch 82.1% of the bugs."
- **Our assessment**: Supports "agent review as additional layer, not replacement." The 50% human figure is a construction artifact and should not be quoted as a measured human recall rate.

### Claim 5: Agents mostly read and search; they rarely execute code, and fail at diagnosis rather than retrieval
- **Evidence**: Trajectory analysis: reading + searching = 75% of turns (39% Read, 36% Probe), running code ≈ 8%; opus-5 executes in 9.7% of turns vs 6.9% for gpt-5.6-sol. 95.6% of runs inspect the defective file, 80.2% produce a finding about that file, 56.2% hit the bug (opus-5: 91.9% finding, 75% correct diagnosis). Examples: opus-5 built an MSBuild probe and queried the Wayback CDX API to prove bugs.
- **Confidence**: emerging
- **Quote**: "Failures come from diagnostics instead of retrieval."
- **Our assessment**: Suggests reviewers get value from being allowed (and prompted) to run code, but the paper only observes correlation in a few anecdotes. Relevant to how much sandbox/execution access a review agent should get.

### Claim 6: Review agents can be misled by PR descriptions and code comments ("overtrust")
- **Evidence**: Qualitative coding of 20 sampled tasks. Selenium case: all models endorsed the buggy condition because the comment and PR description asserted intended behaviour. Elasticsearch case: opus-5 cited the defective line as its gold standard of correctness.
- **Confidence**: anecdotal
- **Quote**: "These cases suggest an overtrust failure: agents accept author claims or existing code as evidence of correctness without independently verifying behavior, even when those descriptions are wrong."
- **Our assessment**: Small qualitative sample, but a practical risk when the same agent writes the code, the PR description and the review (the exact lights-off setup). The authors also link it to security risks in automated review.

### Claim 7: Exploration-nudging ("comprehensive") prompts are the most cost-effective compute scaling; multi-agent setups cost far more for less
- **Evidence**: Abstract/intro: up to +5.8% at 1.10x cost; multi-agent +4.7% at 5.55x (intro) but "+2.8% on average ... 3.68x" in the RQ4 text for gpt-5.6-sol xhigh (the paper is internally inconsistent on this figure). The comprehensive prompt asks for more findings then ranks by severity; 89% of ever-found hits are in the top-3. Table 2: opus-4.8 +5.5/+6.0 @5 (Cmt./Fix); gpt-5.6-sol +5.6/+5.0; gpt-5.5 +4.2/+5.2; opus-5 ≈ 0 (+0.3 / −1.8). Table 3: ensembles +2.4–4.7 @5 at roughly 2.4–5x cost; sub-agents −3.7 (Cmt.) / +6.0 (Fix). Reasoning effort: gpt-5.6-luna ~36% → ~57% low→max at 23.22x cost.
- **Confidence**: emerging
- **Quote**: "Comprehensive prompting is more cost-effective and performant compared to multi-agents for code review."
- **Our assessment**: Mixed-effect results on a single benchmark; the "+5.8%" headline is the best case (and "5.8%" in the intro is a performance-point/relative mix the paper does not define precisely). Useful nuance: the benefit vanishes for the newest model.

### Claim 8: Harness prompt gains decay as models improve, and new models can silently change cost (sub-agent delegation)
- **Evidence**: opus-5 gains from the comprehensive prompt are "much smaller or even non-existent". copilot-cli outperformed claude-code in the authors' runs; claude-code + opus-5 used sub-agents 9.0 times per run (vs 0 for copilot-cli, 0.1 for claude-code + opus-4.8), sharply raising cost. They cite Anthropic docs that "Claude Opus 5 delegates to sub-agents more readily than prior models."
- **Confidence**: emerging
- **Quote**: "It is important to periodically revisit harness designs throughout model evolutions."
- **Our assessment**: Strong supporting evidence for periodically re-evaluating harness scaffolding on model upgrades. The harness comparison is of a specific copilot-cli vs claude-code configuration by Microsoft authors; treat as one data point, not a ranking of products.

### Claim 9: Smaller models can be cost-efficient review choices
- **Evidence**: Pareto front dominated by gpt-5.6-luna for cheap options and opus-4.8/opus-5 for best performance. opus-5 costs $2.97 per task on average (Table 1 Cmt. $2.55, Fix $3.38) with 9.8 min mean latency; gpt-5.6-luna ($0.51 / $0.72).
- **Confidence**: emerging
- **Quote**: "gpt-5.6-luna matched 78% claude-opus-5 performance at 21% cost."
- **Our assessment**: Supports dispatching model tier by PR size/complexity. Costs reflect the benchmark's per-task token use, not any vendor's list billing.

### Claim 10: Current evidence supports lights-off operation only for narrowly scoped, low-consequence PRs
- **Evidence**: Discussion §5.1, drawn from Claims 1–3: the best agent still misses known bugs, big drops on proprietary repos, failures concentrated in non-local/domain-specific reasoning.
- **Confidence**: emerging
- **Quote**: "The present evidence therefore supports “lights-off” operation only for narrowly scoped, low-consequence PRs."
- **Our assessment**: A calibrated, measured conclusion, though the benchmark measures bug recall only. Note it is a position the authors derive from the data, not a tested result about lights-off factories themselves.

### Claim 11: Concrete adoption guidance for review agents
- **Evidence**: §5.2 recommendations derived from Claims 3, 5, 8.
- **Confidence**: emerging
- **Quote**: "Developers should provide custom instructions that reflect their priorities – for example, explicitly asking an agent to examine usability, portability, backward compatibility, or maintainability when those properties matter."
- **Our assessment**: Five recommendations: scale review effort to PR complexity (and split unrelated changes); steer with explicit priorities; supply repository-specific knowledge; dispatch cheaper configs for small PRs; monitor and adapt the harness, building a custom benchmark from your own repo history. Sensible; the "build your own benchmark" advice parallels the eval loop described in the Claude Code team's process.

## Concrete Artifacts

```
CRBugBench setup (paper §3, §4.1):
- 1,000 OSS tasks (98 repos, 5 languages) + 800 proprietary tasks (2 industry monorepos)
- Two bug sources: (a) pre-merge: addressed human review threads (472,039 candidate threads -> 865 vetted bugs);
  (b) post-merge: fix PRs traced to inducing PR via SZZ (689 fix-inducing pairs)
- Agent output: review.md with findings self-ranked by severity; metric recall@{1,3,5,10}
- Judging: 3-LLM panel, majority vote; human-LLM kappa 0.89 (per paper)
```

```
Table 1 (recall@5, open-source; Cmt. = pre-merge, Fix = post-merge; paper Table 1):
claude-opus-5        Cmt. 79.6  Fix 64.2   $2.55 / $3.38 per task
claude-opus-4.8      Cmt. 70.0  Fix 46.6
claude-opus-4.6(max) Cmt. 59.1  Fix 36.4
gpt-5.6-sol          Cmt. 65.6  Fix 49.0
claude-sonnet-5      Cmt. 64.7  Fix 45.2
gpt-5.6-luna         Cmt. 63.9  Fix 47.8   $0.51 / $0.72 per task
claude-haiku-4.5     Cmt. 43.0  Fix 23.0
```

```
Review-prompt ablation (paper §4.4): default copilot-cli prompt "optimizes for signal-to-noise ratios";
alternative prompt asks for more comprehensive findings then ranks by severity.
```

## Cross-References

- **Corroborates**: `blog-cursor-bugbot-effort-billing.md` Claim 6 (high-effort Bugbot "finds 35% more bugs") — independent evidence that more review effort buys more bug catches, though CRBugBench finds the cheapest lever is the prompt (+~1.10x cost), not effort (23.22x for luna). `blog-claude-dev-claude-code-team-code-review.md` Claims 5 and 11 (parallel bug-hunting agents with voting; scoring reviewer changes against confirmed-bug eval cases) — CRBugBench's method (historical confirmed bugs as ground truth) is the benchmark analogue of that team's incident/revert-derived eval cases, and its Claim 11 recommends building the same thing per repo. `blog-addyosmani-agentic-code-review.md` Claim 5 (precision/recall spread among review tools).
- **Contradicts**: None filed. Mild tension, not a contradiction: multi-agent review (Claude Code team's parallel agents + voting, Claim 5) vs this paper's finding that comprehensive prompting beats multi-agent setups on cost-effectiveness (differing contexts: production precision-focused voting vs. recall@5 benchmark), so not opened as a C-NNN issue.
- **Extends**: `paper-meta-radar-automating-low-risk-code-review.md` Claims 6–7 (automated approval limited to low-risk diffs) — this paper supplies a bug-recall measurement consistent with restricting lights-off review to low-consequence PRs. `paper-murphy-hill-microsoft-cli-agents-adoption-impact.md` (same research group; adoption of Copilot CLI/Claude Code) — this paper evaluates the quality side of the review loop that study left unmeasured (its Claim 8: quality costs unmeasured). `blog-pragmaticengineer-orosz-gill-software-factories-code-review.md` (review exempt lists / batch review) — gives numbers on where agent review does and does not cover bugs.
- **Novel**: A catch-rate progression across model generations; the open-source vs proprietary gap with a visibility explanation; regression-based task features predicting detection; trajectory stats (8% execution, 75% read/search); the "comprehensive prompt" result and its decay in opus-5; the sub-agent cost surge for opus-5 in claude-code.

## Guide Impact

- **guide/evals.md**: Add the CRBugBench recipe (mine human-verified bugs from repo history, pair with introducing PR, measure recall@k) as a way to build a repo-specific review eval, and cite the progression 47.7% → 71.9% with its conditions (top-5, OSS, averaged across pre/post-merge tracks).
- **guide/verification.md**: Where the guide discusses agent reviewers, state that even the best agent misses 20%+ of human-found bugs, that humans + agent reached 82.1%, and that catch rates fall on proprietary code where bugs need project context. Add the overtrust failure (agents trusting PR descriptions/comments) as a reason not to let the author-agent write the review's framing.
- **guide/software-factories.md**: Cite §5.1's conclusion (lights-off only for narrowly scoped, low-consequence PRs) and the §5.2 guidance (scale review effort to PR complexity, split PRs, supply repo knowledge, monitor harness across model upgrades).

## Extraction Notes

- Read the full arXiv HTML (v1) text, including intro, RQ1–RQ4, discussion, limitations, and tables 1–3; abstract quotes were checked verbatim against the abstract page. Quotes were copied from the HTML-derived text; the curly quotes around "lights-off" in Claim 10 are as in the source.
- The issue's figures (47.7% → 71.9%) were verified against Table 1: they are averages of pre- and post-merge recall@5 for opus-4.6 (max) vs opus-5 (xhigh), "Feb to July 2026" in the body (abstract says "five months").
- Internal inconsistency in the paper: multi-agent cost is 5.55x / +4.7% in the intro but 3.68x / +2.8% in §4.6; I report both. Proprietary-track per-model numbers sit in a figure (Figure 2a) that was not readable in the text extraction, so only the "up to 25.5%" aggregate is recorded.
- Replication package is not public; industry results cannot be verified. Only the abstract, not the figures, was available for Figure 2.
