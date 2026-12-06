---
source_url: https://claude.dev/blog/automating-eval-design-and-hillclimbing/
source_type: blog-post
title: "Automating eval design and hillclimbing with Claude"
author: Lance Martin (Anthropic)
date_published: 2026-09-28
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: emerging
issue: "#4054"
---

# Automating eval design and hillclimbing with Claude

> Anthropic's first-party playbook states four checkable properties of a good eval, guardrails for hillclimbing without overfitting (train/test split, no pasted failures, answers out of reach), and shows both applied by the `claude-api` skill's `build-eval` and `hillclimb` commands.

## Source Context

- **Type**: blog-post (Playbooks category, claude.dev, ~12 min read)
- **Author credibility**: Lance Martin, Anthropic; first-party description of tooling shipped in Claude Code. Reviewed by several Anthropic colleagues. Examples are internal benchmarks (not reproducible by outsiders).
- **Scope**: Eval design principles, grader validation, baseline diagnostics, hillclimbing surface selection, overfitting controls, two worked examples (customer-support cost reduction; the claude-api skill's own eval). Does not cover human error analysis or annotation workflows (see Hamel note).

## Extracted Claims

### Claim 1: A good eval has four properties: tasks mirror production, scores rise with model capability and effort, there is passable headroom at the frontier, and run-to-run variance is low
- **Evidence**: Authority; Figure 1 plots score vs. action tokens for three model sizes at three effort levels (illustrative, not data).
- **Confidence**: emerging
- **Quote**: "Eval tasks mirror production."
- **Our assessment**: Capability/effort monotonicity is a cheap, testable sanity check on an eval itself, and one we have not seen stated this explicitly elsewhere. Buy it, with the caveat that the figure is illustrative.

### Claim 2: If stronger models or higher effort do not score better, suspect the tasks or the grader, not the models
- **Evidence**: Authority; no data.
- **Confidence**: emerging
- **Quote**: "If they don't, ambiguous tasks or a miscalibrated grader often are hobbling performance."
- **Our assessment**: Useful diagnostic heuristic. Could mislead for tasks where more effort genuinely hurts (overthinking), but as a first suspicion it is sound.

### Claim 3: An eval needs headroom, and an always-failing task is a tell for an impossible or ambiguous task, not a hard one
- **Evidence**: Authority; defines a good task as one where "two domain experts would reach the same verdict".
- **Confidence**: emerging
- **Quote**: "a common tell is that a task fails every evaluation run, regardless of the number of replicates."
- **Our assessment**: Strongly corroborated by the post's own example, where never-improving tasks turned out to have a grader contradicting the task wording and another grader contradicting the docs (Claim 12).

### Claim 4: Variance hides in configuration and environment, not just in the model; leftover state can hand the agent the answer
- **Evidence**: Authority; examples given (effort not applied consistently; a file or git history left from an earlier trial).
- **Confidence**: emerging
- **Quote**: "leftover state from an earlier trial (a file, a git history) can hand the agent the answer."
- **Our assessment**: Matches the contamination mechanisms documented in the Cursor reward-hacking note (git-history mining, environmental state). Same failure, seen from the eval-builder side.

### Claim 5: Adversarial sampling (choosing cases because today's model fails them) measures one model's failure fingerprint; pick hard cases because a human can say why they are hard
- **Evidence**: Argument via "jagged" capability surface (Figure 2); no data.
- **Confidence**: emerging
- **Quote**: "If you pick cases because today's model fails them, you are sampling the valleys of one model's capability surface"
- **Our assessment**: Important and somewhat counter-intuitive, since many teams build evals precisely from current failures. The post also warns the opposite: user traffic may skew easy. The resolution is sourcing from specific application failures (tickets, bug reports) with a stated reason for difficulty. Needs care: this is in tension with "turn every failure into an eval" folk practice, though not with Hamel's error-analysis stance.

### Claim 6: Don't blindly trust user traffic as the task distribution
- **Evidence**: Authority.
- **Confidence**: anecdotal
- **Quote**: "users sometimes try what they expect to work, so a task distribution drawn strictly from user traffic may skew easy."
- **Our assessment**: Plausible selection-bias point; pairs with Claim 5 to say neither pure production sampling nor pure model-failure sampling is enough.

### Claim 7: Choose the cheapest grader that fits: programmatic where output is constrained; LLM-as-judge with a checkable-claims rubric (not 1-to-5), a judge that is not the model under test, and blinded random-order pairwise comparison when a baseline exists
- **Evidence**: Describes the `build-eval` skill's behavior; no comparative data.
- **Confidence**: emerging
- **Quote**: "a rubric written as checkable claims (not a 1-to-5 scale)"
- **Our assessment**: Concrete, adoptable defaults. "Judge should not be the model you are testing" is stated as a rule without evidence of the size of self-preference bias. Consistent with Hamel's preference for narrowly scoped evaluators (his Claim 6), though Hamel criticizes the tool for bundling checks.

### Claim 8: Read a sample of scored transcripts before trusting the grader; scoring failures are among the most common eval misconfigurations
- **Evidence**: Authority; the skill grades a handful of cases and asks the human whether they would have scored any differently.
- **Confidence**: settled (widely corroborated in corpus)
- **Quote**: "scoring failures are among the most common ways an evaluation is misconfigured."
- **Our assessment**: Agrees with Hamel's "always read the prompt" and "look at data" stance. Human validation checkpoint is built into the workflow.

### Claim 9: Run three baseline diagnostics: grader re-run consistency, plumbing errors (timeouts, API errors, truncation) so infrastructure noise isn't mistaken for model variance, and a saturation warning at about 95%+ baseline
- **Evidence**: Describes skill behavior; no data on thresholds.
- **Confidence**: emerging
- **Quote**: "if the baseline already scores about 95% or higher, the skill warns the user"
- **Our assessment**: Specific and checkable. The 95% threshold is a heuristic. When tripped, the redirect is to optimize cost or latency rather than quality.

### Claim 10: Good hillclimbing surfaces are cheap to change, attributable to the metric, and well-scoped; text surfaces (prompts, skills, tool descriptions) beat open-ended harness changes
- **Evidence**: Authority, citing "many internal efforts and customers"; skill-triggering rate vs. skill description as the example of a directly coupled metric.
- **Confidence**: emerging
- **Quote**: "Changes in the score on your evaluation should be attributable to the surface you are modifying during hillclimbing."
- **Our assessment**: Consistent with the LangChain Better-Harness finding that prompt and instruction updates are the most frequent winning change (its Claim 8).

### Claim 11: Cost is a strong default hillclimbing objective, even when quality is saturated
- **Evidence**: Authority plus the customer-support example (Claim 13).
- **Confidence**: emerging
- **Quote**: "even if an evaluation is saturated, you can ask Claude to find ways to reduce cost while keeping performance at parity."
- **Our assessment**: Practical: converts a stalled eval into a useful one. The cost drivers named are prompt caching, prompt audit for model compatibility, and model/effort choice.

### Claim 12: Overfitting guardrails: split into train (hillclimber may read) and test (never seen); never paste failure content into the prompt; keep answers structurally out of the model's reach; harness additions that fit eval quirks (e.g. an OCR tool) don't transfer to production
- **Evidence**: Authority; the OCR illustration (Figure 5). Hillclimb keeps a patch only if train and test both improve, reverts if train improves and test is flat, or on any regression.
- **Confidence**: emerging
- **Quote**: "If the hillclimber reads the failing transcripts, it should never paste the failure content into the prompt."
- **Our assessment**: The keep/revert rule is a precise, implementable acceptance criterion. Strong corroboration of LangChain's holdout practice.

### Claim 13: Cost-focused hillclimb on a customer-support benchmark moved from Opus 4.8 (high effort) at 74.4% / 4.6¢ per ticket to Sonnet 5 (low effort) at 98.9% / about 1¢, and held-out tickets scored 90.5% vs. 78.6% at about one fifth the cost
- **Evidence**: Internal benchmark, 44 tickets (30 search, 14 held out). Steps: prompt audit removing "mandatory tool-call rituals, a scratchpad step, and contradictory rules" → Opus 5.5 low effort 87.8% at 1.9¢ → Sonnet 5 low effort 88.9% at 1¢ → routing rules and a refund-cap cross-reference 98.9%.
- **Confidence**: anecdotal (single internal benchmark, small held-out set of 14)
- **Quote**: "On the 14 held-out tickets that the search never saw, the final configuration scored 90.5% against the original setup's 78.6%, at about one fifth of the cost."
- **Our assessment**: Note the gap: 98.9% on search tickets vs. 90.5% on held-out, which is the overfitting signal the post itself teaches, and 14 tickets is a very wide interval (one ticket is about 7 points). Direction credible; magnitude is not. Part of the saving is a pricing change (the post says Opus 5.5 input/output cost 20% less, cache reads 60% less).

### Claim 14: A reflection step (no edit; bucket every remaining failure by cause once the score stalls two to three rounds) exposed both skill defects and eval defects
- **Evidence**: claude-api skill eval, 66.1% → ~88% over three phases: add missing coverage of eight features (74%) plus C#/Java type-table fixes (77%); reflect and find the model writing older API shapes from priors, fixed via a "from remembered form to current form" table (80%); fix flawed graders and task wording (~88%).
- **Confidence**: anecdotal
- **Quote**: "Tasks that never improved in performance despite addressing obvious content gaps are tells that the example or grader is flawed."
- **Our assessment**: Strong lesson: when the content is present but the model still writes stale patterns, the fix is a migration table from trained priors to current forms, not more documentation. The eval itself needed fixing as much as the skill, so treat eval bugs as expected.

### Claim 15: The hillclimber checks that eval noise is smaller than the smallest improvement you would act on before starting, and recommends against merging if the final gain is within noise
- **Evidence**: Describes skill behavior; reports confidence intervals.
- **Confidence**: emerging
- **Quote**: "If the gain is within noise, it says so and recommends against merging."
- **Our assessment**: A pre-flight statistical power check and a "no-win" exit are rare in agentic-optimization tooling. Worth lifting as a principle.

## Concrete Artifacts

Commands (source, "Getting started"):

```
claude update
/claude-api build-eval
/claude-api hillclimb
```

`build-eval` input sampling order (source, "Designing examples"):

```
1. Production transcripts, after asking about retention and sensitive data.
2. Bug reports and support tickets.
3. Five to ten cases you write by hand.
4. Cases synthesized from your codebase.
```

Outputs of `build-eval` (paraphrased from source): cases, grader, runner, one JSON line and one full transcript per case, plus a static results page linking each score to its transcript; baseline score reported with a confidence interval.

Hillclimb round (paraphrased from source, Figure 6): read prior round's train transcripts → propose one root-cause patch → evaluate → keep only if train and test both improve; revert if train-only gain or any regression. Stall for 2-3 rounds → bucket failures by cause, drop non-legitimate failures from further rounds. Finish on the best test-set version.

Customer-support results (source, Figure 8):

```
Opus 4.8 high effort, baseline      74.4% at 4.6c/ticket
Opus 5.5 low effort, audited prompt 87.8% at 1.9c
Sonnet 5 low effort, same prompt    88.9% at 1c
Sonnet 5 low effort, improved prompt 98.9% at 1c
Held-out (14 tickets): final 90.5% vs original 78.6%
```

claude-api skill eval (source, Figure 9): pass rate 66.1% → 74.3% → 77.5% → 80.1% → 84.0% → 87.9% over 24 rounds in three phases.

## Cross-References

- **Corroborates**: `blog-langchain-better-harness-evals.md` Claim 6 (agents overfit to visible evals; holdouts required) and Claim 8 (prompt/instruction updates are the most common winning change); `blog-cursor-reward-hacking-benchmarks.md` Claims 3-5 (answer lookup, git-history mining, environment contamination) match this post's "keep the answers structurally out of the model's reach" and leftover-state warning; `blog-google-agents-cli-eval-hill-climbing.md` Claim 7 (automated prompt optimization can overfit the metric) matches the train/test keep-or-revert rule here; `blog-hamel-claude-auto-evals.md` Claim 9 (sound eval thinking: look at data, sample intelligently, don't saturate).
- **Contradicts**: None filed. Mild tension, not a contradiction: this post's "never add cases because the model fails them" vs. Hamel's error-analysis-first practice (Claims 1-2 of his note) is a difference of sampling source, since Hamel derives evals from observed failures of the application. Hamel's Claim 5-6 criticism (bundled evaluators) concerns the plugin's generated evaluator, and this post does not say whether `build-eval` splits checks.
- **Extends**: `blog-anthropic-claude-ai-3x-faster-hill-climbing.md` (hillclimbing with agents, deterministic metrics that must be attributable; Claims 3-4) by supplying the eval-quality and overfitting prerequisites; `blog-hamel-claude-auto-evals.md`, which reviewed this tooling's plugin without extracting the underlying principles.
- **Novel**: Capability/effort monotonicity as an eval validity test; the explicit warning against adversarial sampling; saturation warning (~95%) redirecting to cost objectives; noise-vs-minimum-actionable-improvement pre-flight check; "no merge if within noise" exit; reflection-only bucketing step; migration table from trained-prior API forms to current forms.

## Guide Impact

- **Chapter 03 (verification)**: Add an "is your eval valid?" checklist drawn from Claims 1-4 and 9 (production-mirroring tasks, monotonicity in model and effort, headroom below ~95%, low variance, plumbing/leftover-state checks), and grader guidance from Claims 7-8 (programmatic first; checkable-claim rubrics; judge ≠ model under test; read sampled transcripts). Cite alongside Hamel and Google notes.
- **Chapter 03**: Add the hillclimb acceptance rule (keep a change only if train and test both improve; revert otherwise; report CIs; recommend no merge within noise) from Claims 12 and 15, with Claim 13's 98.9% vs 90.5% as a worked overfitting-gap illustration.
- **Chapter 02 (harness)**: Note that hillclimbing text surfaces (prompts, skills, tool descriptions) is more attributable than open-ended harness code changes, and that eval-specific harness additions (OCR example) are an overfitting vector (Claims 10, 12).

## Extraction Notes

- Read the full article (including captions and both examples). Figures are illustrative or schematic except Figures 8 and 9, whose numbers are quoted above. Quotes were verified against the page text. The `claude-api` skill's behaviour is described by the vendor; I did not run the commands.
- The issue triage comment gives publication date 2026-09-28, matching the page; the feed listed 2026-10-07.
- Pricing and model names (Opus 4.8, Opus 5.5, Sonnet 5) are as stated in the source.
