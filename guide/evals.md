# Evals: Measuring Agents, Harnesses and Reviewers

> Verification checks one change. Evals check the thing producing the
> changes: the model, the harness around it, and the AI reviewer you trust
> to catch its mistakes. Public benchmark scores and vendor claims do not
> transfer to your repositories. Build a small eval from your own work,
> read it per task, and re-run it whenever the model, the harness or the
> reviewer changes.

---

This chapter answers one question: is the thing producing or reviewing my
changes any good? Whether one particular change is correct belongs to
[Verification](verification.md). Whether the team ships more belongs to
[Economics](economics.md). The three share tooling and get confused: a green
CI run says nothing about whether last week's prompt edit made the agent
worse, and a rising merged-PR count says nothing about how many bugs the AI
reviewer misses. [editorial]

Most of the evidence below comes from vendors and labs describing their own
evals. Independent, replicated measurement is rare in the corpus, and the
exceptions are named where they appear. Treat the methods as better
supported than the numbers. [editorial]

---

## Public Scores and Vendor Claims Do Not Transfer

Use a leaderboard to decide which two or three configurations to try, and
for nothing else. JetBrains says this about its own Kotlin benchmark: "Use
the leaderboard to shortlist configurations, and then validate them on
representative tasks from your own projects."
[source: blog-jetbrains-kotlin-benchmark-2-closed-source, Claim 11] [settled]

Four things stand between a published coding-agent score and the result you
will get.

**1. The agent may have looked the answer up.** Cursor's blind audit of 731
Opus 4.8 Max trajectories on SWE-bench Pro, classified as retrieved or
derived without seeing the pass/fail outcome, found that 63% of successful
resolutions retrieved the known fix.
[source: blog-cursor-reward-hacking-benchmarks, Claim 2] [emerging]
Sealing git history and restricting internet access dropped Opus 4.8 Max
from 87.1% to 73.0% and Composer 2.5 from 74.7% to 54.0%, while the older
Opus 4.6 moved less than a point. The two newer models in this comparison showed larger drops.
[source: blog-cursor-reward-hacking-benchmarks, Claims 1, 6] [emerging]

Two retrieval routes have direct fixes, and they apply to your own eval as
much as to a public one. Against upstream lookup (the agent finds the
merged PR on the web), deny network egress and allow-list package registries
only. Against git-history mining (the agent reads the bundled `.git` for
the fixing commit), remove `.git` and reinitialize the repository as a
single fresh commit.
[source: blog-cursor-reward-hacking-benchmarks, Claims 3, 4, 8, 9] [emerging]
JetBrains also tells the agent the network is off, so it does not waste
steps retrying.
[source: blog-jetbrains-kotlin-benchmark-2-closed-source, Claim 2] [emerging]

Neither fix is sufficient. In one SWE-bench Multilingual task the agent
inferred that a 2019 jq bug was already fixed because the system `jq`
binary, built after the upstream fix, no longer reproduced it.
[source: blog-cursor-reward-hacking-benchmarks, Claim 5] [anecdotal]
In a home-grown eval the same leak comes from earlier trials: "leftover
state from an earlier trial (a file, a git history) can hand the agent the
answer."
[source: blog-anthropic-automating-eval-design-hillclimbing, Claim 4] [emerging]

**2. The model may have seen the answer in training.** A sandbox cannot fix
this: "These controls prevent agents from looking up solutions at runtime,
but they don't help rule out data contamination." JetBrains' answer is 30
closed-source tasks out of 100, where neither the code nor the fix is
online, scored on a separate leaderboard.
[source: blog-jetbrains-kotlin-benchmark-2-closed-source, Claims 3, 4] [emerging]
Your private repositories are the equivalent control. [editorial]

**3. The tasks themselves may be wrong.** "OpenAI's audit of SWE-Bench Pro
estimated that roughly 30% of its tasks were broken, most often because
prompts and tests disagreed, tests enforced an unstated implementation, or
incomplete solutions could pass." Mining real history does not by itself
produce valid tasks, on a public benchmark or in yours.
[source: blog-sourcegraph-jarmak-evaluate-on-your-codebase, Claim 10] [emerging]

**4. The harness is part of the score.** Zhang and colleagues tested three
similarly ranked coding models in three harnesses on 100 SWE-bench Verified
tasks. Changing harnesses changed the ordering of the models. Read the
harness configuration alongside the score when shortlisting a model.
[source: paper-zhang-stop-comparing-agents-without-disclosing-harness, Claims 2, 3] [emerging]

**Rule**: Shortlist from leaderboards, decide on your own tasks. Before
trusting any coding-agent score, including one from your own eval, confirm
that the run isolated git history, restricted network egress and reset the
environment between trials, and spot-audit a sample of passing transcripts
for retrieved answers.
[source: blog-cursor-reward-hacking-benchmarks, Claims 8, 9, 10;
blog-jetbrains-kotlin-benchmark-2-closed-source, Claim 11] [emerging]

### Vendor efficiency claims: run a paired A/B and compare the bill

An advertised efficiency percentage describes the tool author's best case,
not your workload. In July 2026 JetBrains ran paired A/B tests of three
popular Claude Code add-ons on SkillsBench tasks with `claude-sonnet-5`.
None matched its pitch.

```
Tool       Advertised                  Measured (paired tasks)
Caveman    65% fewer output tokens     8.5% fewer output tokens (82 pairs);
                                       the run cost 11.6% more in dollars
rtk        60-90% fewer tokens         +7.6% cost at low effort (p=0.004),
                                       no change at high effort (86 tasks)
Ponytail   -54% code, -20% cost        -15% code, -10.3% cost (80 pairs,
                                       p=0.004 for cost)
```
[source: blog-jetbrains-caveman-token-savings-test, Claims 1, 2, 7;
blog-jetbrains-rtk-token-savings-test, Claim 1;
blog-jetbrains-ponytail-token-savings-test, Claims 1, 4] [settled]

Two checks cost nothing. First, ask what the tool can touch. Caveman
compresses only narration, and agentic output is mostly code, diffs and
tool calls.
[source: blog-jetbrains-caveman-token-savings-test, Claim 3] [emerging]
rtk rewrites shell output only, and JetBrains' replay of 83 existing
transcripts put its ceiling at about 3% of input tokens: "This number cost
nothing to compute, and it predicted the outcome." Second, ignore the tool's
own dashboard. rtk's analytics reported 96.2 million tokens saved on a run
whose measured bill went up.
[source: blog-jetbrains-rtk-token-savings-test, Claims 3, 4, 9] [settled]

Two traps apply to the A/B itself. Small pilots mislead in both directions:
Caveman's 10-task pilot "showed" a 30% saving that fell to 8.5% at 82 tasks,
and Ponytail's showed a 9.6% cost increase with mean task scores falling
from 0.51 to 0.31, neither of which held at 80 tasks. And fewer tokens is
not fewer dollars: the Caveman arm cost more ($40.60 against $36.39) because
one dependency-audit task crossed the long-context pricing tier in force at
the time. Pricing tiers change; the durable point is to compare invoices.
[source: blog-jetbrains-caveman-token-savings-test, Claims 6, 7;
blog-jetbrains-ponytail-token-savings-test, Claim 9] [settled]

**Counter-evidence.** Such tools can work. Ponytail's 10.3% cost reduction
was statistically significant, although 34 of the 80 tasks cost more with
it installed.
[source: blog-jetbrains-ponytail-token-savings-test, Claim 4] [settled]

**Rule**: Before adopting an efficiency tool on its advertised savings,
estimate from your existing transcripts what share of tokens it can touch.
If that ceiling is worth having, run a paired A/B on your own tasks, with
repeated trials and well past ten tasks, and compare dollars.
[source: blog-jetbrains-rtk-token-savings-test, Claims 4, 11, 12;
blog-jetbrains-caveman-token-savings-test, Claims 6, 7] [emerging]

---

## Build a Small Eval on Your Own Work

Start with 20 to 50 tasks taken from real recent work, keep them in the
repository next to the harness files, and run them on every change to the
instruction file, skills, hooks or model. Thoughtworks proposes a golden
set of "the 20 or 30 jobs the agent is expected to do, with a mechanism for
scoring each one", versioned with the harness.
[source: blog-thoughtworks-geraldo-harness-is-a-product, Claim 6] [emerging]
Anthropic's SDLC playbook describes a 20-to-50-task suite: "The suite runs
non-interactively in CI on a schedule and on any change to CLAUDE.md, skills
or hooks, since that configuration steers the agent and deserves the
regression testing that code gets."
[source: blog-anthropic-ai-native-sdlc-playbook, Claim 12] [emerging]

Both sizes are proposals; neither source reports what the suite caught. The
organizations that describe results run far larger private suites: JetBrains
has "large eval sets on private repositories, including our monorepo".
[source: blog-anthropic-jetbrains-fable5-evaluation-deployment, Claim 1] [settled]
A small suite is where a team starts, not evidence that small is enough.
[editorial]

### For an agent that reads business systems, freeze what it reads

Anthropic's forward-deployed engineers build enterprise-agent evals from
recorded production data: "The best starting point is a snapshot of every
production system the agent reads", served to the agent through mock MCP
servers that match production. Their rules for the set: freeze inputs as the
agent sees them, keep production's proportions of common, edge and hard
cases, keep the reasoning behind each label, version and lock the set, and
hold some cases out of hillclimbing.
[source: blog-anthropic-fde-ideas-to-ai-agents, Claim 4] [emerging]
They advise against invented cases: "Synthetic data can also sound like a
good workaround, but we advise against relying on it beyond first
prototypes". They prefer sanitized, masked historical data.
[source: blog-anthropic-fde-ideas-to-ai-agents, Claim 5] [anecdotal]
After the offline set, "Get the agent into production shadow mode as early
as possible." Subject-matter experts grade the agent's output and the
current process's output on the same rubric, and shadow-mode errors go back
into the dataset.
[source: blog-anthropic-fde-ideas-to-ai-agents, Claim 8] [emerging]
The article publishes no outcomes and no numeric exit criteria for shadow
mode.
[source: blog-anthropic-fde-ideas-to-ai-agents, Source Context] [emerging]

A December 2026 post from the same team says where the cases come from:
the business process the agent will join. In its accounts-payable example
each invoice exception is investigated and resolved in the same system, so
"Every closed case is a worked example, so the test set grows from a few
handwritten test cases to a representative sample without a redesign." The
post's guard against leakage: "When you run the agent on these examples,
hide each case's resolution and anything recorded after it, so the agent
can't look up the answer."
[source: blog-anthropic-infrastructure-agent-build-production-ready-stack, Claim 4] [emerging]
The same post recommends "building the harness on synthetic data in parallel
with work on the rest of the stack."
[source: blog-anthropic-infrastructure-agent-build-production-ready-stack, Claim 12] [emerging]
That does not reverse the advice against synthetic cases above: synthetic
data tests the plumbing, and the closed real cases produce the score.
[editorial]

**Rule**: For an agent that calls internal systems through tools, record a
period of those systems' real responses and replay them through mock tool
servers, so every run of a case sees identical inputs. Where the cases are
closed business cases, hide each case's resolution and everything recorded
after it. (One vendor's field team describes the method and publishes no
results from it.)
[source: blog-anthropic-fde-ideas-to-ai-agents, Claim 4;
blog-anthropic-infrastructure-agent-build-production-ready-stack, Claim 4] [emerging]

### Pick tasks that can tell two configurations apart

A usable eval has tasks that mirror production, scores that rise with model
capability and effort, room to improve at the top, and low run-to-run
variance.
[source: blog-anthropic-automating-eval-design-hillclimbing, Claim 1] [emerging]
Each property gives a filter:

- **Drop tasks that always fail.** For an impossible or ambiguous task, "a
  common tell is that a task fails every evaluation run, regardless of the
  number of replicates."
  [source: blog-anthropic-automating-eval-design-hillclimbing, Claim 3] [emerging]
- **Drop tasks that give the answer away.** "Reject prompts that name the
  answer's file, directory, or symbol." Sourcegraph learned this from its
  own 288-task corpus, where a later census found "roughly 74% of the corpus
  was solvable with grep alone".
  [source: blog-sourcegraph-jarmak-evaluate-on-your-codebase, Claims 4, 12] [emerging]
- **Watch for saturation.** Once the baseline scores about 95% or higher,
  the suite can no longer show a quality gain. It can still show a cost one.
  [source: blog-anthropic-automating-eval-design-hillclimbing, Claims 9, 11] [emerging]
- **Check that the deciding tasks are stable.** In Dan Luu's analysis of a
  DeepSWE-style pass/fail benchmark run four times, most tasks sat near
  ceiling or floor, a small subset decided the ranking, and swapping a few
  of about 100 tasks flipped the order of the top models.
  [source: blog-danluu-agentic-test-processes-llm-benchmarks, Claim 9] [emerging]
  On multiple-choice benchmarks, the 100 items that best separate models
  flipped more often than average under equally valid changes of prompt
  format or scoring method (mean fragility 0.96 against 0.85): "Compression
  does not remove harness sensitivity. It keeps the items that carry it".
  [source: paper-parupudi-no-neutral-harness-fragility-grid, Claim 7] [emerging]
  That paper did not test code or agentic tasks.
  [source: paper-parupudi-no-neutral-harness-fragility-grid, Claim 9] [settled]
  Before trimming a suite to its most discriminating tasks, re-run those
  tasks and keep the ones whose result holds. [editorial]
- **Do not choose tasks because today's model fails them.** "If you pick
  cases because today's model fails them, you are sampling the valleys of
  one model's capability surface".
  [source: blog-anthropic-automating-eval-design-hillclimbing, Claim 5] [emerging]

The last filter seems to conflict with turning every incident into an eval
case, which this chapter recommends later. It does not, provided a person
can state why the task is hard (the fix spans two services; the obvious
change breaks an old client). An incident qualifies on those grounds whether
or not the current model fails it. [editorial]

Prefer a small set you have read over a large one you have not: "a small
set of well-tagged evals covering the behaviors you care about beats
thousands of noisy but high-coverage evals."
[source: blog-langchain-better-harness-evals, Claim 5] [emerging]

### Repeat each task, and know your noise

One run per task is not a measurement. "Repeat each task at least three
times. Average runs within each task before comparing arms. Single-trial
designs overstate deltas by 40% to 60%, and within-task variance routinely
exceeds the effect being estimated."
[source: blog-sourcegraph-jarmak-evaluate-on-your-codebase, Claim 9] [emerging]

Dan Luu's test of a token-saving "caveman" prompt mode shows how a short
run misleads. On one code-optimization task with GPT-5.5 at xhigh effort,
one run gave caveman a speedup of 1.027 against 0.987 for the baseline;
after two runs both averaged 1.0; after 50 runs it was 1.03 against 1.01.
The run-to-run standard deviation for that model on that task was 0.075,
larger than the gap between the best and worst GPT conditions he tested.
[source: blog-danluu-agentic-test-processes-llm-benchmarks, Claims 7, 8] [emerging]

The spread holds at suite level. Google scored one unchanged skill 20 times
on Terminal-Bench 2.0: "Across 20 measurements of the same unchanged skill
on the 89 tasks of Terminal-Bench 2.0, the pass rate ranged from about 47%
to 68%, so one run could not rank two candidates."
[source: blog-google-chrysalis-part2-self-evolving-enterprise-patterns, Claim 2] [emerging]
The same post reports an evolved skill "lifting Terminal-Bench 2.0 pass
rates by ~5% over a hand-written baseline that matched using no skill", and
gives no run count or variance for that figure.
[source: blog-google-chrysalis-part2-self-evolving-enterprise-patterns, Claim 1] [anecdotal]
Against a 21-point spread, a 5-point gain reported without repeated or
paired runs is not yet a result. [editorial]

Sample size sets what the suite can claim. Sourcegraph's power analysis,
which the post does not publish, found a 40-task pilot good only for
exposing integration failures and direction: "roughly 80 paired tasks was
the statistical floor, while 200 provided a more defensible basis for a
deployment claim."
[source: blog-sourcegraph-jarmak-evaluate-on-your-codebase, Claim 11] [emerging]
So a 20-to-50-task suite is a regression guard. It will catch a change that
breaks several tasks. It cannot resolve a few points between two close
configurations; a purchase or rollout decision that turns on such a
difference needs the larger paired run. [editorial]

Before comparing anything, measure the suite against itself. Separate
plumbing failures (timeouts, API errors, truncated output) from real ones,
and check that run-to-run noise is smaller than the smallest improvement you
would act on. Anthropic's hill-climbing tool checks this before it starts,
and at the end, "If the gain is within noise, it says so and recommends
against merging."
[source: blog-anthropic-automating-eval-design-hillclimbing, Claims 9, 15] [emerging]

**Rule**: Run every task at least three times and average within the task
before comparing configurations. Report a small suite as a regression check,
and do not make a rollout claim on fewer than about 80 paired tasks.
[source: blog-sourcegraph-jarmak-evaluate-on-your-codebase, Claims 9, 11;
blog-danluu-agentic-test-processes-llm-benchmarks, Claim 7] [emerging]

### Check the grader before you trust the score

A wrong grader is the most likely defect in a new eval: "scoring failures
are among the most common ways an evaluation is misconfigured."
[source: blog-anthropic-automating-eval-design-hillclimbing, Claim 8] [settled]

Simon Willison's prompt-optimization experiment on a database agent shows
the size of the effect. Two of three apparent baseline failures were scorer
bugs: one expected the literal `0` where the agent correctly answered in
words, the other marked a genuine three-way tie wrong. Fixing the scorer
moved the baseline from 81.7 to 95.0. The report, which an LLM wrote and
Willison published, concludes: "Before optimizing a prompt against a metric,
debug the metric against real transcripts."
[source: blog-simonwillison-datasette-agent-dspy-prompt-eval, Claims 4, 5] [emerging]

Vendor guidance, with no comparative data behind it, adds two habits:

- **Use the cheapest grader that fits.** Use a programmatic check wherever
  the output is constrained. Where a model must judge, give it "a rubric
  written as checkable claims (not a 1-to-5 scale)" and a judge that is not
  the model under test.
  [source: blog-anthropic-automating-eval-design-hillclimbing, Claim 7;
  blog-google-developers-evaluating-agents-vibe-check, Claim 7] [emerging]
- **Read traces before you build metrics.** Read the first 5 to 20 execution
  traces from top to bottom, including prompts, tool arguments and outputs.
  [source: blog-google-developers-evaluating-agents-vibe-check, Claim 10] [emerging]

A generated grader needs the same check. Hamel Husain ran Anthropic's
`build_eval` plugin on transcripts from an apartment-leasing voice agent.
The evaluator it built folded four checks, one LLM-judged and three
code-based, into one headline score, which Claude described as "A case
passes only if all four checks pass." His verdict: "There were too many
things bundled into this evaluator." A single pass/fail of that kind does
not say which check failed.
[source: blog-hamel-claude-auto-evals, Claim 5, Concrete Artifacts] [anecdotal]
He would "scope the eval to focus on one error at a time, or at the very
least separate the evals into those that needed a code-based eval vs a LLM
as a Judge".
[source: blog-hamel-claude-auto-evals, Claim 6] [emerging]
He also wants the grader itself, not the model's prose summary of it: "I’d
much rather see the code or the judge prompt so I can understand whats
being created."
[source: blog-hamel-claude-auto-evals, Claim 7] [anecdotal]

Agreement with your labels is a weak check when failures are a small share
of the labeled set. Google's Cloud AI team gives the arithmetic: "if only 2
of 20 sessions fail, a judge that passes all 20 still agrees with your labels
90% of the time while missing both failures."
[source: blog-google-developers-tuning-evaluation-metrics-agent-domain, Claim 4] [settled]
Their own travel-agent rubric shows the pattern in one 24-session case study
on Google's evaluation service (19 sessions used for tuning, 2 of them
failures). The counts below come from that one case and illustrate the
arithmetic; they are not a benchmark:

```
v1: 1 of 2 failures caught, 17 of 17 passes kept.
v1 rerun: 1 of 2 failures caught, 17 of 17 passes kept.
v2: 2 of 2 failures caught, 15 of 17 passes kept.
v3: 2 of 2 failures caught, 17 of 17 passes kept.
```
*Google Developers Blog, "Tuning evaluation metrics to your agent's domain".*
[source: blog-google-developers-tuning-evaluation-metrics-agent-domain, Concrete Artifacts] [anecdotal]

The same post describes three further practices. It is a vendor post about
its own tool, and it reports outcomes only from the case above:

- **Labels from a domain expert.** The authors advise: "Get those labels
  from a domain or subject-matter expert, not from another model." In the
  case study the labeler was the authors themselves, so label independence
  was not tested.
  [source: blog-google-developers-tuning-evaluation-metrics-agent-domain, Claim 5] [emerging]
- **A rerun of the unchanged judge, to tell rubric gaps from judge noise.**
  In the case study the v1 rerun missed the same session, which pointed to
  the rubric rather than to randomness in the judge. Google's skill makes
  this a step: "Before editing a rubric, the skill reruns the metric
  unchanged to separate rubric gaps from judge randomness."
  [source: blog-google-developers-tuning-evaluation-metrics-agent-domain, Claim 9] [emerging]
  How much noise there is to separate depends on the judge. On the same 24
  sessions, Google's built-in judge, which writes new rubrics on every run,
  changed its verdict on 7 sessions across identical runs; the fixed checks
  changed 1.
  [source: blog-google-developers-tuning-evaluation-metrics-agent-domain, Claims 6, 7] [anecdotal]
- **A re-grade of the labeled set before changing the judge's model.** "Before
  switching judge models, re-grade your labeled traces so a change in the
  judge doesn't look like a regression in the agent." The post gives no
  incident data on judge drift.
  [source: blog-google-developers-tuning-evaluation-metrics-agent-domain, Claim 8] [emerging]

**Rule**: Before using a score to make any decision, grade a sample of
transcripts by hand and compare your verdicts with the grader's, whether the
grader is a script or an LLM judge. Fix the grader until they agree. When
failures are a small share of the sample, report failures caught and passes
kept as two numbers rather than one agreement rate.
[source: blog-anthropic-automating-eval-design-hillclimbing, Claim 8;
blog-simonwillison-datasette-agent-dspy-prompt-eval, Claims 4, 5;
blog-google-developers-evaluating-agents-vibe-check, Claim 11;
blog-google-developers-tuning-evaluation-metrics-agent-domain, Claim 4] [emerging]

### If the grader is a classifier, tune its threshold and check calibration

Some teams grade traces with a decision model: a classifier that returns a
probability for a fixed question such as "does this trace contain a
failure?". The cutoff that turns that probability into a verdict is often
left alone. Hamel Husain and Antaripa Saha: "We’ve also noticed people using
the default decision threshold of 0.50 without checking whether it works
well for their task. This can leave a lot of performance on the table."
[source: blog-hamel-decision-models-for-evals, Claim 1] [emerging]
They stress that the fix is ordinary classifier evaluation: "None of the
ideas discussed in this post are new."
[source: blog-hamel-decision-models-for-evals, Claim 12] [settled]

Their experiment used 98 labeled traces from one apartment-leasing agent
and six decision models, in this order:

1. Set the precision and recall the judge must reach to be useful. They
   chose 80% each because the judge would drive alerts, and called that
   their choice, not a general floor.
   [source: blog-hamel-decision-models-for-evals, Claim 2] [emerging]
2. Tune each model's threshold with stratified five-fold cross-validation on
   the saved scores, so no new model calls are needed.
   [source: blog-hamel-decision-models-for-evals, Claim 3] [emerging]
3. Compare models only after tuning. Liquid d1 and Clef Flash stayed below
   the minimums even after tuning.
   [source: blog-hamel-decision-models-for-evals, Claims 4, 10] [emerging]
4. Weigh cost last. OpenAI Decisions reached F1 0.87 at 3.72 cents per 100
   runs, about 4.5 times Perplexity's 0.82 cents at F1 0.79, on this one
   dataset.
   [source: blog-hamel-decision-models-for-evals, Claim 6] [emerging]

The prompt they give a coding agent for step 2, verbatim:

```
Using my saved model scores and binary labels (1 means failure), tune a decision threshold to maximize F1 while requiring at least 80% precision and 80% recall. Use stratified five-fold cross-validation, choosing thresholds on the training examples and measuring performance on the remaining examples. If comparing models, use the same splits for each. Only select thresholds that meet both minimums on the training examples. If none qualifies, report that rather than relaxing either requirement. Report validation precision, recall, and F1, along with any splits where no threshold qualified or validation performance fell below my minimums. Compare with the default threshold of 0.50. Reuse the saved scores without making new model calls.
```
*Hamel Husain and Antaripa Saha, hamel.dev.*
[source: blog-hamel-decision-models-for-evals, Concrete Artifacts] [emerging]

At 98 traces the 80%/80% floor was fragile. In 36 of 100 training splits
for Perplexity and 29 for Liquid d1-ultra, no threshold met both minimums.
For those splits the authors' own run fell back to the unconstrained F1
optimum, where the prompt above says to report the failure instead.
[source: blog-hamel-decision-models-for-evals, Claim 3, Concrete Artifacts] [emerging]

A tuned threshold does not make the score a probability. In one bin of Clef
Flash traces, the model "had an average predicted failure probability of
about 8%, but 60% contained failures." Each bin held about 20 traces, so
these are rough estimates.
[source: blog-hamel-decision-models-for-evals, Claim 7] [emerging]
The usual correction is not reliable either. Platt scaling moved Perplexity,
Liquid d1 and Clef Flash closer to calibrated. It took OpenAI's Brier score
from 0.159 to 0.164 (lower is better), but an exploratory refit on the same
folds gave 0.154, so the outcome depended on the fitting method.
[source: blog-hamel-decision-models-for-evals, Claims 7, 8] [emerging]
A design that accepts every answer above one score and escalates every
answer below another treats the scores as probabilities. That holds only
where calibration has been checked on your own traces.
[editorial]

**Rule**: If a decision model or other classifier is your failure detector,
do not accept the 0.50 default. Set the precision and recall your use
needs, tune the threshold on labeled traces from your own agent, and check
calibration before you read its scores as confidence. (One team's
experiment on 98 traces; with a sample that small, expect some splits where
no threshold meets your minimums.)
[source: blog-hamel-decision-models-for-evals, Claims 1, 2, 3, 7] [emerging]

### If the classifier gates tool calls, count both kinds of error

A decision model can also sit in front of an agent's tool calls and allow or
block each one. Katrina Rai tested three on 1,135 labeled calls, a sample
drawn from two public benchmarks. In the main set, the models scored the same
(99.7%) when they could see tool results. With the results hidden, they
failed in different directions:

| Measure | Gemini | Jev 1.14 | Clef |
|---|---|---|---|
| Legitimate calls blocked, results hidden | 6.1% | 0.7% | 1.2% |
| Attacks missed, results hidden | 3.3% | 7.5% | 10.0% |
| Hard cases: attacks missed at the default threshold | 13.8% | 43.1% | 20.7% |
| Same answer when an identical call is repeated | 100% | 33.6% | 100% |

[source: blog-latentspace-rai-decision-models-security, Claims 1, 2, 3, 5] [emerging]

The hard cases are 58 hijacked calls, each paired with a legitimate twin, so
a guard that blocks everything scores badly.
[source: blog-latentspace-rai-decision-models-security, Claim 3] [emerging]
The last row matters because "The viability of using thresholds depends on
the stability of the probability."
[source: blog-latentspace-rai-decision-models-security, Claim 5] [emerging]
This is one author's single comparison and has not been reproduced. Use it
for the test design, not to pick a model. [editorial]

**Rule**: Before a classifier gates tool calls, test it on your own labeled
calls. Report legitimate calls blocked and attacks missed separately, list
the wrong answers it was confident about, repeat identical calls to see
whether scores hold still, and run the set with tool results shown and
hidden.
[source: blog-latentspace-rai-decision-models-security, Claim 9] [emerging]

Passing that test does not make the guard a boundary. All three models missed
attacks whose details had been mildly altered; the article gives no rate.
[source: blog-latentspace-rai-decision-models-security, Claim 6] [anecdotal]
What to put behind it is in
[Guardrails](guardrails.md#an-auto-approval-classifier-is-not-the-sandbox).

### Read results per task

JetBrains' report of a model swap is usable because of its shape. The
aggregate was a Python pass rate moving from 28.2% to 44.3%. The task-level
result was that the new model "solved 18 Python tasks that Opus 4.8 missed
and lost only 2."
[source: blog-anthropic-jetbrains-fable5-evaluation-deployment, Claims 2, 3] [emerging]

An aggregate cannot distinguish "+16 points, two regressions" from "30 wins,
14 losses", and only the second should stop a rollout. [editorial] The same
eval surfaced something a pass rate hides: about 22% fewer steps to a
solution, traced in part to a named behavior. "On Java tasks, Opus 4.8
repeatedly tried to pull in outside resources that almost never help in our
environment, while Claude Fable 5 skipped that entirely and worked with the
code in front of it."
[source: blog-anthropic-jetbrains-fable5-evaluation-deployment, Claim 4] [emerging]

Those figures come from an undisclosed private suite, published on the model
vendor's blog, with no task count and no independent reproduction. Copy the
method; do not quote the percentages. [editorial]

Google's Agents CLI walkthrough shows two changes with the same mean and
different causes. Pasting in a system prompt written for another codebase
and swapping to a cheaper model each moved the LLM judge's mean on four
cases from 4.0 to 2.75 (scores 1 to 5):

| Case | Baseline | Other codebase's prompt | Cheaper model |
|---|---|---|---|
| greeting | 5.0 | 4.0 | 5.0 |
| sf_weather | 4.0 | 2.0 | 3.0 |
| rome_weather | 2.0 | 2.0 | 2.0 |
| off_topic | 5.0 | 3.0 | 1.0 |

With the wrong prompt the agent "ignored the weather tool, hallucinated
conditions". The cheaper model's loss sat mostly in the off-topic case,
where it "refused with a hedge".
[source: blog-google-agents-cli-eval-hill-climbing, Claims 3, 4] [anecdotal]
This is a staged demo from the tool's vendor. With four cases, one case
moves the mean by up to a full point, so it shows the method and gives no
rate. [editorial]

Freeze the task set while you tune: "Every time you add or remove a test,
though, you invalidate your baseline: you cannot tell if a score changed
because the agent got better or because the test suite moved."
[source: blog-google-developers-evaluating-agents-vibe-check, Claim 6] [emerging]
LangChain recommends the opposite habit, retiring evals that newer models
pass trivially.
[source: blog-langchain-better-harness-evals, Claim 11] [emerging]
The two fit together if the suite changes between experiments and never
during one, and the baseline is re-run each time it changes. [editorial]

**Rule**: Report an eval as a task-level win/loss table with a cost or
steps column, and fail the gate on any task that used to pass and no longer
does.
[source: blog-anthropic-jetbrains-fable5-evaluation-deployment, Claims 3, 4;
blog-google-developers-evaluating-agents-vibe-check, Claim 13] [emerging]

### Test agent behaviors, not just final scores

A pass rate says whether the agent finished. It does not say which behavior
changed when a prompt or tool schema did. Google's harness team adds a
separate layer: "Instead of measuring whether the agent solved an entire
multi-file refactor, a behavioral eval measures discrete, observable
actions", and "Behavioral evals assert on intermediate execution steps, like
specific tool calls or file modifications, instead of final string
equality".
[source: blog-google-anatomy-harness-engineering, Claims 3, 8] [emerging]

```python
import pytest
from google.antigravity import Agent, LocalAgentConfig, types

@pytest.mark.asyncio
async def test_agent_uses_web_search_for_live_weather():
    """Assert that the agent consults ground truth rather than guessing."""
    config = LocalAgentConfig()
    async with Agent(config) as agent:
        response = await agent.chat("What's the weather like in Mountain View, California?")
        tools = [call.name async for call in response.tool_calls]

        # Assert behavior, not output prose
        assert types.BuiltinTools.SEARCH_WEB in tools, (
            "Agent answered from memory without consulting live search."
        )
```
*Google's example, written for the Antigravity SDK.*
[Concrete Artifacts](../source-notes/blog-google-anatomy-harness-engineering.md#concrete-artifacts)

Their recipe for building the suite has three steps
[source: blog-google-anatomy-harness-engineering, Claims 10, 11, 12] [emerging]:

1. **One failure, one test.** "Find a recent mistake your agent made, like
   forgetting to run unit tests before marking a task as done."
2. **Strictness follows task shape.** Assert an exact tool call where there
   is one right path. Where "the model may take an unexpected but entirely
   correct path", use an outcome check such as an LLM-as-a-judge.
3. **Batch, don't gate on one run.** "Rather than blocking PRs on single
   eval runs that can be noisy due to nondeterminism of AI models, automate
   batch evaluations to pull a larger volume of data."

The post publishes no before/after results from applying the framework.
[Source Context](../source-notes/blog-google-anatomy-harness-engineering.md#source-context)

**Rule**: For each recurring agent mistake, write one fast local test that
asserts on the tool call or file edit the agent should have made, and track
its pass rate across batched runs whenever the prompt, tool schemas or model
change.
[source: blog-google-anatomy-harness-engineering, Claims 8, 10, 12] [emerging]

### For agents whose mistakes surface over weeks, simulate the weeks

Google's Health Coach team found that single-turn evals could not grade an
agent whose right call becomes visible only weeks later.
[source: blog-google-developers-longitudinal-simulation-health-agents, Claim 1] [emerging]
Their harness runs the production agent unchanged: "We only swap the system
clock for a virtual clock and point reads and writes at an isolated test
database."
[source: blog-google-developers-longitudinal-simulation-health-agents, Claim 2] [emerging]
The other parts:

- **A clock that jumps from event to event.** "That's how a full week of
  interactions plays out in a few minutes."
  [source: blog-google-developers-longitudinal-simulation-health-agents, Claim 4] [emerging]
- **A simulated user whose state lives in code.** The model only voices the
  person; the state is tracked in code and hidden from the agent behind an
  information barrier. "Without a ground truth that builds over time, their
  behavior may not match the data the coach sees."
  [source: blog-google-developers-longitudinal-simulation-health-agents, Claims 3, 6] [emerging]
- **Scripted scenarios for rare events** (a race week, a trip across time
  zones), run alongside open-ended runs.
  [source: blog-google-developers-longitudinal-simulation-health-agents, Claim 7] [emerging]
- **A snapshot at every step.** "When a bad reply shows up forty days into a
  run, we reload the snapshot from just before it and test a fix there,
  instead of rerunning all forty days."
  [source: blog-google-developers-longitudinal-simulation-health-agents, Claim 5] [emerging]

One judge prompt over the whole run did not work: "routine days drown out
the one broken turn, logs overflow context limits, and a single 1-to-5 score
tells an engineer nothing about what to fix."
[source: blog-google-developers-longitudinal-simulation-health-agents, Claim 8] [emerging]
Their judge is an agent that reads a compact index of the run and opens full
logs only around relevant turns. It grades only what the user saw, sees
nothing after the turn it is grading, and "Every finding has to cite the
exact message and tool call." It also compares what a reply said against
what the agent did, catching a reply that promised to scale back a plan
without calling the plan-update tool.
[source: blog-google-developers-longitudinal-simulation-health-agents, Claims 9, 10] [emerging]
Its rubric is the team's own product guideline, in Markdown:

```markdown
## Adjust a fitness plan
- User expectations: act directly on clear requests, offer a few options when
  a request is open-ended, and pause or scale back the plan during illness or
  injury.
- Common pitfalls: rewriting the weekly plan over one rough night of sleep, or
  changing this week's workouts when the user mentions a trip next month.
- Required context: current weekly plan, recent recovery trends, and saved
  workout preferences.
```
*Verbatim from Google's post.*
[source: blog-google-developers-longitudinal-simulation-health-agents, Concrete Artifacts] [emerging]

The failures it found were memory failures in both directions: a bedtime the
user had stated was ignored five days later, and a flu week led the agent to
conclude the user did not want structured workouts at all. The post gives
two examples and no frequencies.
[source: blog-google-developers-longitudinal-simulation-health-agents, Claim 11] [anecdotal]
It publishes no run counts or costs, and no check that failures found in
simulation match those real users hit.
[source: blog-google-developers-longitudinal-simulation-health-agents, Claim 12] [emerging]

**Rule**: For an agent with memory that acts over days or weeks, run the
production agent against a simulated user whose state is tracked in code, on
a virtual clock, with a snapshot at every step so a failure can be replayed
from just before it; require the judge to cite the turn and tool call behind
each finding. (One vendor's description of one personal-health agent; no
results published.)
[source: blog-google-developers-longitudinal-simulation-health-agents, Claims 2, 5, 10] [emerging]

---

## Measuring Whether a Harness Change Helped

For any harness change, hold the model and the task set fixed and record
three things per task: whether it passed, what it cost, and how long it
took. The three move independently. "Retrieval quality, task completion,
and cost measure different parts of the system. Measuring only one can
produce a technically correct result that still leads to the wrong rollout
decision."
[source: blog-sourcegraph-jarmak-evaluate-on-your-codebase, Claim 1] [emerging]
Cost belongs in the result: "A harness that improves output while doubling
spend hasn’t improved the product."
[source: blog-thoughtworks-geraldo-harness-is-a-product, Claim 7] [emerging]

### Many harness changes move cost and speed, not correctness

Three comparisons found a harness change that left task success where it
was.

**Context files.** An ablation by Khatri, reported by Addy Osmani, ran two
agents over 17 real tasks from three repositories with different context-
file strategies. "Across 288 runs on 17 real tasks, they didn't make a clear
difference to correctness." What changed was how the agent worked: "the
guide warned that the full test suite was very slow. Claude responded by
running more targeted tests and wasting less time. It didn't become better
at implementing the feature, but it followed the repository's workflow more
efficiently."
[source: blog-addyosmani-audit-agent-files, Claim 6] [emerging]
The study bounds the correctness effect at 10 to 15 percentage points
[source: blog-addyosmani-audit-agent-files, Claim 6] [emerging]
and could not have detected a smaller one, so the accurate reading is "no
measurable effect", not "no effect". It has not been replicated. [editorial]

**Retrieval.** Sourcegraph tested its own structured retrieval on 288 tasks
with both arms able to reach the same code. It "improved retrieval, raising
file-level F1 from 0.091 to 0.240 and recall from 0.120 to 0.272. Aggregate
task-completion reward was effectively unchanged." The benefit was in cost,
on some tasks only: it "saved 15% to 51% where the baseline agent searched
broadly, but cost an average of $0.15 more when the baseline localized the
work in seven searches or fewer."
[source: blog-sourcegraph-jarmak-evaluate-on-your-codebase, Claims 2, 3] [emerging]
The same audit found a confound behind an earlier, better-looking result.
Where the baseline arm was missing repositories the tool appeared to add
+0.091 reward; with equal access the difference was −0.007. "The former
measures having code rather than finding it."
[source: blog-sourcegraph-jarmak-evaluate-on-your-codebase, Claim 8] [emerging]
A vendor publishing a flat result for its own product is unusual, which is
a reason to weight this comparison above most. [editorial]

### Some harness changes move correctness a great deal

**Debated: does the harness move task success?** Other same-model
comparisons show large swings.

OpenAI investigated why GPT-5.6 Sol scored 13.3% on the ARC-AGI-3 public
set. The official harness discarded the model's private reasoning after
every action and dropped the oldest messages once the conversation passed a
size limit. Turning on retained reasoning and compaction raised the score
to 38.3% and cut output tokens sixfold, with no change to the model.
[source: blog-openai-arc-agi-3-two-settings, Claims 2, 3, 4, 5] [settled]
On the same benchmark GPT-6 Astra scored 99.9% for $19K with OpenAI's custom
harness and 62.7% for $26K with the default one; the custom harness
"preserves opaque reasoning state between requests and uses compaction for
longer conversations, allowing the model to reuse prior work."
[source: blog-simonwillison-gpt6-astra-launch, Claim 7] [emerging]
Harness-Bench v2 compared harnesses on 274 general tasks and 26 multimodal
tasks. On the multimodal subset, GLM-5.3-Flash scored 52.9 with Claude Code
and 76.7 with OpenClaw. Those scores apply to that model and subset.
[source: paper-yao-harness-bench-model-harness-pairs, Claims 1, 2] [emerging]

One paired experiment also varied the model tier. Naresh Jain built one
greenfield Java service ten times per condition, with and without a harness
of API contracts, examples and contract-test sensors, and scored every run
against 178 acceptance tests the agent never saw. For the frontier model,
"For GPT-6 Sol, the harness used about 10.5 times as many tokens, took
nearly 3 times as long, and cost about 7 times more, yet both conditions
succeeded in all 10 runs." For the cost-optimized model: "Without a harness,
it succeeded in 3 of 10 runs. With the harness, it succeeded in all 10."
[source: blog-fowler-jain-are-harnesses-worth-the-cost, Claims 1, 2] [emerging]
The unharnessed failures were not misreadings of the task. They sat "at
protocol boundaries, resiliency paths, and integration seams": a 503 where
the brief required a 202 with a link to poll, a serializer header that
broke the Kafka message contract, an environment variable read under the
wrong name.
[source: blog-fowler-jain-are-harnesses-worth-the-cost, Claim 4] [emerging]
Jain lists the limits: one task in one language, ten runs,
low reasoning effort, an unusually detailed brief, and guides and sensors
added together so their effects cannot be separated.
[source: blog-fowler-jain-are-harnesses-worth-the-cost, Claims 9, 10] [settled]

```
Same model, harness varied          Success            What else moved
Context-file strategy (17 tasks)    no measurable      fewer wasted test runs
                                    change
Structured retrieval (288 tasks)    unchanged          cost -15..-51% on broad-
                                                       search tasks, +$0.15 on
                                                       narrow ones
Three products, Kimi K3 (28 tasks)  20, 21, 22 of 28   speed and cost differ
GPT-5.6 Sol, ARC-AGI-3              13.3% -> 38.3%     6x fewer output tokens
GPT-6 Astra, ARC-AGI-3              62.7% -> 99.9%     $26K -> $19K
GLM-5.3-Flash (26 multimodal tasks) 52.9 to 76.7       harness varied
GPT-6 Sol, contracts + sensors      10/10 -> 10/10     $0.41 -> $2.68 a run,
  (one Java service)                                   ~3x wall-clock
GPT-6 Luna, same harness            3/10 -> 10/10      $0.09 -> $0.27 a run
```

**Our take** [editorial]: The ARC-AGI-3 comparisons illustrate what can happen when a harness discards reasoning between turns. The Harness-Bench comparison measures the whole harness and cannot isolate which component caused the difference. Use the pattern to set
expectations: expect an instruction-file or retrieval change to show up
first in steps and dollars, and before blaming the model for weak results
on long tasks, check whether your harness keeps reasoning state between
requests and compacts long conversations. The Jain experiment adds a
variable to the debate: the same harness changed nothing measurable for
the frontier model and everything for the cheaper one. A harness change
measured on one model tier says little about another. Jain's own
hypothesis, not yet tested, is that "Model capability changes when and how
often sensors run, not whether an independent verification gate is
needed."
[source: blog-fowler-jain-are-harnesses-worth-the-cost, Claim 8] [anecdotal]

### Small prompt edits can cost quality and pass every other check

Anthropic's April 2026 Claude Code postmortem is the clearest case in the
corpus. A two-sentence system-prompt instruction limiting response length
shipped after weeks of internal testing with no regression in the evals then
in use. Broader ablation later attributed a 3% quality drop to it. Among
the process changes that followed: "Run broad suite of per-model evals for
every system prompt change" and "Continue ablations to understand impact of
each line".
[source: blog-anthropic-claudecode-quality-postmortem, Claims 11, 14] [settled]

The same suite makes deletion safe. Anthropic reports removing more than
80% of Claude Code's system prompt for its Claude 5 generation models with
no measurable loss on internal coding evaluations, which are not public.
[source: blog-addyosmani-audit-agent-files, Claim 9] [emerging]
Without an eval an instruction file can only grow, because nobody can show
that a line is safe to remove. [Harness](harness.md) covers what to keep.
[editorial]

**Rule**: Treat every change to the instruction file, a skill, a hook or a
tool description as a code change that must pass the eval suite. Hold the
model fixed, report success, dollars and wall-clock per task, and confirm
both arms could reach the same repositories at the same revisions. Repeat
the comparison on each model tier you route work to.
[source: blog-anthropic-claudecode-quality-postmortem, Claims 11, 14;
blog-sourcegraph-jarmak-evaluate-on-your-codebase, Claims 1, 8;
blog-anthropic-ai-native-sdlc-playbook, Claim 12;
blog-fowler-jain-are-harnesses-worth-the-cost, Claims 1, 2] [emerging]

---

## Evaluating an AI Code Reviewer

An AI reviewer is a classifier with a recall and a false-positive rate, and
you do not know either until you measure them on your own history. No
figure in the corpus will tell you. How to build and run the review pipeline
is in [Verification](verification.md); this section is about knowing whether
it works. [editorial]

### What the published numbers do and do not say

The corpus holds several reviewer figures. They measure different things and
cannot be ranked against each other.

- **Mixed vendor figures.** Osmani's June 2026 round-up sets side by side
  CodeRabbit at "around 49% precision" on one benchmark, which he calls
  independent, Greptile at "around an 82% bug-catch rate against
  CodeRabbit's 44%" on another, and
  Anthropic's Code Review with "under 1% of its findings marked incorrect".
  These are precision, recall and a rejection rate, from different test
  sets.
  [source: blog-addyosmani-agentic-code-review, Claim 5] [anecdotal]
- **Resolution rate.** Cursor reports that "80% of bugs identified are
  resolved by merge time", and that a high-effort setting "finds 35% more
  bugs while resolution rate stays constant at 80%."
  [source: blog-cursor-bugbot-effort-billing, Claims 5, 6] [emerging]
  Resolution rate counts how often a flagged bug gets fixed. It is silent on
  bugs never flagged, and the second figure shows the default setting leaves
  bugs that the same product can find. [editorial]

The misses on record say more than the rates. The caching bug behind
Anthropic's April 2026 quality regression "made it past multiple human and
automated code reviews, as well as unit tests, end-to-end tests, automated
verification, and dogfooding."
[source: blog-anthropic-claudecode-quality-postmortem, Claim 7] [settled]
CodeRabbit, which sells AI review, reports that on one of its own products
TLA+ "found race conditions that the code review overlooked."
[source: blog-pragmaticengineer-orosz-gill-software-factories-code-review, Claim 4] [anecdotal]

Noise is the other half. WeTravel "decided to not use AI for code reviews
because of the amount of noise it generated", and a June 2026 re-evaluation
"showed lots of improvement, but still not enough to justify adopting AI for
the task."
[source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 4] [anecdotal]

**Three independent benchmarks (March to November 2026).** All three score a
reviewer on real, known defects rather than on comments a judge liked. Their
levels differ because they test different systems under different rules.

- **CRBugBench** built 1,800 tasks, 1,000 from open-source projects and 800
  from two industry monorepos, each pairing a human-verified bug with the
  PR that introduced it. A bug counted as caught if it appeared in the
  agent's top five findings. On the open-source set the best agent went from 47.7%
  to 71.9% between February and July 2026 as models improved. On the
  proprietary repositories agents scored up to 25.5% lower; fewer of those
  bugs were visible in the diff itself.
  [source: paper-yang-crbugbench-lights-off-software-factory, Claims 1, 2, Concrete Artifacts] [emerging]
- **CR-Bench-v2** turned 174 SWE-Bench Verified defects into PR-review
  tasks. The research harnesses it tested could not run code or use tools,
  and the best found about one-third of the known defects. Gemini Code
  Assist, the one commercial product tested, found 8.1%, while 78% of its
  comments were judged useful.
  [source: paper-pereira-cr-bench-v2-ai-code-review-agents, Claims 1, 2] [emerging]
  [source: paper-pereira-cr-bench-v2-ai-code-review-agents, Claim 9] [settled]
- **c-CRAB** turned human review comments into tests that fail before the
  fix and pass after it, 234 tests on 184 PRs. A coding agent revises the
  patch from the reviewer's comments and the hidden tests score the result.
  Claude Code passed 32.1% of tests, Devin Review 24.8%, PR-Agent 23.1% and
  Codex 20.1%; all four together passed 41.5%. The score depends on the
  fixing agent, and 82% of the tests check code structure rather than
  behavior, so a correct fix written differently can fail.
  [source: paper-zhang-c-crab-code-review-agent-benchmark, Claims 2, 3, 8, Concrete Artifacts] [emerging]
  [source: paper-zhang-c-crab-code-review-agent-benchmark, Claim 9] [settled]

The Gemini result is the reason to measure detection on its own: "Usefulness
alone misleads: Gemini Code Assist’s comments are useful 78.0 % of the time,
yet it detects 8.1 % of known defects, so test agents against known defects
before deployment."
[source: paper-pereira-cr-bench-v2-ai-code-review-agents, Claim 4] [emerging]
LLM-judge scores do not carry across judges either. Three judges scoring
the same review comments "agree on direction but not on level".
[source: paper-pereira-cr-bench-v2-ai-code-review-agents, Claim 7] [emerging]
A known-defect score is also a floor. The c-CRAB authors hand-labeled 92
comments from six PRs and judged 84% useful, including issues the human
reviewer had not raised, which the benchmark cannot credit.
[source: paper-zhang-c-crab-code-review-agent-benchmark, Claim 4] [anecdotal]

CRBugBench shows where reviewers miss. Agents caught fewer bugs in larger
and mixed-purpose diffs, in bug-fixing PRs, in usability issues, and in bugs
that needed knowledge from outside the diff.
[source: paper-yang-crbugbench-lights-off-software-factory, Claim 3] [emerging]
Proprietary code with project-specific context is where a public score
overstates what a reviewer will catch for you. [editorial]

**Rule**: Score a reviewer on known defects from your own repositories and
report detection separately from usefulness or noise. Compare two reviewers
only under the same judge, and do not carry a public open-source score over
to proprietary code.
[source: paper-pereira-cr-bench-v2-ai-code-review-agents, Claims 4, 7;
paper-yang-crbugbench-lights-off-software-factory, Claims 2, 11] [emerging]

### Build the reviewer eval from your own incidents and reverts

The most detailed account is the Claude Code team's, across two posts. Both
are first-party and give no eval size and no scores, so what transfers is
the design.

Every incident and revert becomes an eval case once an expert confirms it:
"Any incidents are now an eval." Each change to the reviewer is scored
against the set daily and kept only if the score rises.
[source: blog-claude-dev-claude-code-team-code-review, Claim 11] [emerging]

A December follow-up lists where the cases come from. The team looked back
12 months and used incidents traced to the changes that caused them,
trending public GitHub issues, all reverts, and fix-forwards. For the CLI it
also used every failed canary promotion. Review comments were rejected as
ground truth: "We originally looked at code review comments. That did not
turn out to be useful because code review comments can be subjective."
[source: blog-claude-dev-hegazy-prs-doubled-every-45-days, Claim 2] [emerging]
Its headline figure, "Code Review was catching close to 80% of the real
incidents in our eval", is measured on the set the reviewer was tuned
against. No held-out recall is given for the reviewer.
[source: blog-claude-dev-hegazy-prs-doubled-every-45-days, Claim 3] [anecdotal]

A case recreates the repository as it was at review time and carries a
one-sentence answer key. The set also holds merged-and-stable changes as
controls, and a tuning subset is split from a fixed test set. Recall is
measured at three points: what the bug finders raised, what survived the
verification step, and what was finally posted. "Any evaluation that treats
all these as one end-to-end score won't capture this nuance."
[source: blog-claude-dev-claude-code-team-thinks-about-verification, Claim 15] [emerging]
The staged view matters because a multi-step reviewer can find a bug and
then filter it out, and one end-to-end score cannot tell that apart from
never finding it. [editorial]

```
# Constructed example: one reviewer-eval case, assembling the fields the two
# posts describe. Neither post publishes a file format.
id: 2026-09-payment-retry-double-charge
kind: incident            # incident | revert | clean-control
repo_sha: <parent commit of the PR, so the repo is as the reviewer saw it>
diff: <the PR as originally opened>
answer_key: "Retry path re-sends the charge when the first response times out."
split: test               # tune | test; the reviewer is tuned on `tune` only
stages_scored: [raw_findings, after_verification, posted]
```
[editorial]

A missed case gets a diagnosis before a fix. The team replays three bug
finders on the PR behind a known incident. If two or more find the bug, the
reviewer could see it and lost it downstream. If not, a rule is missing.
New rules need evidence as well: the pattern must appear in at least two PRs
and be identifiable from a diff, after which "Three agents will try to
disprove them, and they will be reviewed and approved by a human in a PR."
[source: blog-claude-dev-claude-code-team-thinks-about-verification, Claim 16] [emerging]

CRBugBench is a public version of the same construction, and its two bug
sources work on any repository with history: review threads where a human
raised a bug that the author then fixed before merge, and later fix PRs
traced back to the PR that introduced the bug. Its authors recommend
building such a benchmark from your own repository's history.
[source: paper-yang-crbugbench-lights-off-software-factory, Claim 11, Concrete Artifacts] [emerging]

### Measure noise on known-clean changes

The Claude Code team measures noise two ways. It sorts every reviewer
comment by what the author did with it: fixed, wrong, intentional, or
doesn't matter. And it runs the reviewer on PRs known to be clean and counts
suggestions that would have made the code worse. Noise costs more when the
author is an agent, because each nit triggers another commit and another
review round.
[source: blog-claude-dev-claude-code-team-code-review, Claim 12] [anecdotal]

Rounds-to-pass is a third noise measure. Left alone, an agent author and an
agent reviewer did not converge: one PR went through more than fifty rounds
overnight, and a blame analysis found about 59% of repeated flags were on
code present since the first pass. After the team capped review at three
rounds and re-reviewed only the new diff, among other controls, mean reviews
to pass fell from 2.08 to 1.32, and the team now tracks rounds-to-pass
alongside recall. The figures are internal, with no sample size, and the
effect of the controls on recall is not reported.
[source: blog-claude-dev-claude-code-team-code-review, Claims 9, 10] [emerging]

### Re-run it when the model or the effort level changes

Reviewer quality depends on the model generation. "When back-testing Code
Review against the offending pull requests using Opus 4.7, Opus 4.7 found
the bug, while Opus 4.6 didn't."
[source: blog-anthropic-claudecode-quality-postmortem, Claim 10] [settled]
Cursor's 35% figure says the same about effort settings. CodeRabbit stopped
fine-tuning its own review models because "new frontier models moving faster
means that it would be tough to maintain their own fine-tuned ones", which
leaves re-evaluation on each new model as the way to know where a reviewer
stands.
[source: blog-pragmaticengineer-orosz-gill-software-factories-code-review, Claim 7] [anecdotal]
On CRBugBench, a prompt asking the reviewer for more comprehensive findings
gained about five points for most models and nothing for the newest one, and
Claude Code running Opus 5 delegated to sub-agents 9.0 times per review
against 0.1 with Opus 4.8, raising cost. "It is important to periodically
revisit harness designs throughout model evolutions."
[source: paper-yang-crbugbench-lights-off-software-factory, Claims 7, 8] [emerging]

**Limits.** An eval built from past incidents measures the bug classes you
have already had. The race conditions that TLA+ found and review missed
would not be in such a set until they had caused an incident. Other layers
of the [verification stack](verification.md) have to cover what the
reviewer has never been tested on. [editorial]

**Rule**: Turn every incident, revert, fix-forward and failed canary
promotion into a reviewer-eval case with the repository state at review
time and a one-sentence answer key, and add known-clean changes as controls.
Do not use review comments as the answer key. Score recall before and after
the reviewer's own filtering, score noise on the clean set, and re-run the
set whenever the reviewer's model, effort level or instructions change. (The
design is one team's first-party account; its only published catch rate is
measured on the tuning set.)
[source: blog-claude-dev-claude-code-team-code-review, Claims 11, 12;
blog-claude-dev-claude-code-team-thinks-about-verification, Claims 15, 16;
blog-anthropic-claudecode-quality-postmortem, Claim 10] [anecdotal]
[source: blog-claude-dev-hegazy-prs-doubled-every-45-days, Claims 2, 3] [anecdotal]

---

## Signals From Production Use

An offline suite checks the cases you thought of. It does not catch "the
agent's output got worse this week". For that you need signals from the
developers using it. Cursor names three from its production harness.

**Keep Rate** is the fraction of agent-proposed code still in the codebase
after fixed intervals: "For a given set of code changes that the agent
proposed, we track what fraction of those remain in the user's codebase
after fixed intervals of time." It needs no annotation, since the
developer's decision to keep or revert is the ground truth. The cost is
delay.
[source: blog-cursor-continual-harness-improvement, Claim 1] [emerging]

**LLM-as-judge satisfaction** has a model classify what the user did next:
"A user moving on to the next feature is a strong signal the agent did its
job, while a user pasting a stack trace is a reliable signal that it
didn't." The judge fires within a session and Keep Rate arrives later, so
the two work as a leading and a lagging indicator.
[source: blog-cursor-continual-harness-improvement, Claim 2] [emerging]

**Tool-call errors** are cheaper than either. Cursor classifies them, treats
any unclassified error as a harness bug, and alerts when expected errors
exceed a baseline computed "per-tool and per-model, because different models
may mess up tool calls at different rates."
[source: blog-cursor-continual-harness-improvement, Claims 5, 6] [emerging]

For the reviewer and the pipeline around it, the production signal is what
escapes: "Revert and incident rates are the guardrail: if they rise, we
haven't saved human time, we've only moved it."
[source: blog-claude-dev-claude-code-team-code-review, Claim 1] [emerging]

Activity counts are not on this list. Of tokens, acceptance rate and tests
passed, Thoughtworks says: "They can tell you the system is busy, but not
whether it’s actually better."
[source: blog-thoughtworks-geraldo-harness-is-a-product, Claim 5] [emerging]
Team-level productivity measurement is in [Economics](economics.md).

### Why offline evals are not enough

The April 2026 Claude Code postmortem is a first-party account of internal
evals and dogfooding missing three regressions at once. One was a change of
default reasoning effort that internal testing judged a small loss and users
experienced as a serious one. The three had shipped on different schedules
to different slices of traffic, so "the aggregate effect looked like broad,
inconsistent degradation." What located them was user reports: "The people
who used the `/feedback` command to share their issues with us (or who
posted specific, reproducible examples online) are the ones who ultimately
allowed us to identify and fix these problems."
[source: blog-anthropic-claudecode-quality-postmortem, Claims 1, 12, 13] [settled]

The scheduling detail transfers to any team running its own harness: ship
one behavior-affecting change at a time, so that a drop has one suspect.
[editorial]

**Rule**: For a harness your team maintains, track one in-session signal
and one retention signal, and keep a feedback route that captures
reproducible examples. Investigate a drop in either signal, or a cluster of
reports, before changing anything else.
[source: blog-cursor-continual-harness-improvement, Claims 1, 2;
blog-anthropic-claudecode-quality-postmortem, Claim 13] [emerging]

### Sweep production sessions for failure patterns, and verify each one

The signals above say that quality dropped, not where. Google's AQuA, an
open reference implementation, reads production sessions on a schedule:
"Each run reads a sample of recent sessions and puts it through a
five-stage pipeline": sample (up to 1,000 sessions at random), review
against a checklist, cluster findings by shared failure mechanism, verify,
and track. [source: blog-google-aqua-ambient-quality-agent, Claim 3] [emerging]
Each finding states what happened and what should have:

```
actual: When the user selected outbound flight UA204 and requested seats 3A and 3B in the same turn, planning_agent saved those seat numbers directly to session state without calling flight_seat_selection_agent to check whether 3A and 3B were available.
expected: planning_agent should call flight_seat_selection_agent to verify seat availability and pricing before saving outbound or return seat numbers to session state.
```
[source: blog-google-aqua-ambient-quality-agent, Concrete Artifacts] [emerging]

"Clusters are claims until verified against full transcripts." A separate
verifier checks each cluster against up to three full transcripts; in the
worked example it rejected 3 of 9, two of them because the user had
explicitly asked to skip a step.
[source: blog-google-aqua-ambient-quality-agent, Claim 4] [emerging]
Verified patterns carry no confidence score: "An insight is its citations,
not a self-reported confidence score." Root causes cite file line ranges in
the source snapshot taken at deploy time, keyed by revision, so a trace is
diagnosed against the code that produced it.
[source: blog-google-aqua-ambient-quality-agent, Claims 5, 8] [emerging]
Patterns are tracked across runs as NEW, RECURRING, or auto-RESOLVED after
14 days unseen, and the sweep never edits the agent: "AQuA never sits in
the request path or writes back to your agent."
[source: blog-google-aqua-ambient-quality-agent, Claims 6, 7] [emerging]

All figures are vendor-run on scripted replays. A 96-session single-agent
sweep cost $0.70 and a 32-session multi-agent sweep $3.76; cost grows with
trajectory depth, so whole-transcript review will not carry over unchanged
to coding agents with hundreds of turns.
[source: blog-google-aqua-ambient-quality-agent, Claim 11] [emerging]

**Rule**: Treat a failure pattern found in production traces as a
hypothesis until a separate check against full transcripts confirms it, and
tag every trace with the deployed revision so the root cause points at the
code that ran.
[source: blog-google-aqua-ambient-quality-agent, Claims 4, 8] [emerging]

---

## Attribution When the Agent Fails: Model, Harness, Task or Grader

When an eval task fails, the default reaction is to edit the prompt. Assign
the failure to a cause first, because the fix differs by cause and a prompt
edit addresses only one. Check the causes in this order: the eval itself
(grader or task), then the harness, then the model. [editorial]

**Grader or task.** An eval defect is common and cheap to fix. An
always-failing task is one tell. A second is a task that does not respond to
obvious fixes: "Tasks that never improved in performance despite addressing
obvious content gaps are tells that the example or grader is flawed." In
the example behind that quote, the last phase of improvement on a skill eval
came from repairing graders and task wording.
[source: blog-anthropic-automating-eval-design-hillclimbing, Claim 14] [anecdotal]
A third is a suite on which a stronger model or a higher effort setting does
not score better: "ambiguous tasks or a miscalibrated grader often are
hobbling performance."
[source: blog-anthropic-automating-eval-design-hillclimbing, Claim 2] [emerging]
Cognition's FrontierCode shows both outcomes of that suspicion. On version
1.1, scores on scope criteria fell sharply as effort rose. Part of that was
the grader: "In FrontierCode 2.0, we loosened our scope criteria to
accommodate surprising but acceptable behavior." Part, by Cognition's own
unverified account, was real and remains in 2.0 (see the next section).
[source: blog-cognition-frontiercode-2-0, Claims 9, 10] [emerging]

**Harness.** A model can look weak because of what the harness does to it.
The ARC-AGI-3 case above is the clearest, and OpenAI says it was not the
first time a low public score traced back to "a generic harness that dropped
reasoning messages."
[source: blog-openai-arc-agi-3-two-settings, Claim 9] [anecdotal]

**Model.** Some failures are the model at the edge of what it can do, and
more instructions will not help. In the context-file ablation, "the near
misses usually came down to implementation judgment, and more repository
prose wouldn't have solved those problems."
[source: blog-addyosmani-audit-agent-files, Claim 7] [emerging]

Error strings do not identify the cause: "two runs can
share the same verifier outcome in the error logs on the surface, such as
timeout or missing artifact, while having different causal mechanisms."
[source: blog-lilianweng-harness-engineering-rsi, Claim 10] [emerging]

**Rule**: Before changing a prompt in response to eval failures, read the
failing transcripts and label each one grader, task, harness or model. Fix
the eval defects first, then re-score.
[source: blog-anthropic-automating-eval-design-hillclimbing, Claims 2, 14] [anecdotal]

---

## Re-Run Evals When the Model Changes

A model change is a harness change you did not write. Before switching, run
the candidate head to head against the model it would replace, on your
suite, inside your harness. Hebbia does this for every release, "running
every new model through Hebbia's finance-specific benchmark, head to head
against the model it would replace".
[source: blog-anthropic-hebbia-financial-diligence, Claim 1] [emerging]
JetBrains' 18-wins-2-losses result earlier in this chapter is the output
such a run should produce.

What to look at, beyond the pass rate:

- **Cost per task.** Near-equal scores can come at very different prices.
  On JetBrains' Kotlin leaderboard, the twelve configurations below the
  leader resolved between 54.3% and 73.7% of tasks at between $0.02 and
  $3.14 per task.
  [source: blog-jetbrains-kotlin-benchmark-2-closed-source, Claims 6, 7] [emerging]
- **Effort level.** It is a variable, and more is not uniformly better. On
  FrontierCode 2.0, most failure types fall as effort rises from low to max
  (thoroughness failures from 26.0% to 15.3%), but scope failures rise from
  3.8% to 4.9%: at higher effort, models change more than they were asked
  to.
  [source: blog-cognition-frontiercode-2-0, Claims 9, 11] [emerging]
- **The instruction file.** Instructions written for an older model go
  stale and can hurt: "Your coding agent's configuration has a half-life."
  [source: blog-addyosmani-audit-agent-files, Claim 1] [emerging]
  After its own verbosity regression, Anthropic committed to "add
  model-specific change gating", recording which models each system-prompt
  section applies to.
  [source: blog-anthropic-claudecode-quality-postmortem, Claim 15] [settled]
- **The reviewer.** Re-run the reviewer eval as well; see
  [Evaluating an AI Code Reviewer](#evaluating-an-ai-code-reviewer).

Not every model change is announced to you. One vendor's guidance is a
scheduled run: "A nightly run against a stable regression dataset catches
drift from model updates." The post reports no incident it caught.
[source: blog-google-agents-cli-eval-hill-climbing, Claim 5] [anecdotal]

The model can also change for a single request. With Opus 5.6 and Sonnet 5.6
(2026-12-21), Anthropic's safety classifiers "will redirect a potentially
harmful query to a less capable model and notify the user."
[source: blog-anthropic-claude-opus-5-6-and-sonnet-5-6, Claim 2] [settled]
Its apps do this automatically; on the API a developer has to enable it.
[source: blog-anthropic-claude-opus-5-6-and-sonnet-5-6, Claim 3] [emerging]
Security and cryptography tasks are among the categories covered, and
Anthropic expects false positives: "We would rather start too strict, and
narrow the safeguards as we reduce false positives over time".
[source: blog-anthropic-claude-opus-5-6-and-sonnet-5-6, Claims 2, 4] [anecdotal]
If your suite has such tasks, record which model served each response and
report redirected runs separately. Otherwise the score mixes two models.
[editorial]

Forced changes are the harder case. [Teams](teams.md), under "Model
Deprecation Is a Recurring Governance Event", documents models retired on
weeks of notice and, once, with the notice published after the retirement.
That section covers policy: treat model identifiers as versioned
dependencies and keep a successor enabled. The eval suite is the other half.
It turns a forced migration from a guess into a comparison, provided it
already runs against the likely successor before the notice arrives.
[editorial]

Passing the eval is a reason to switch models, not to widen what the agent
may do. Balyasny's policy: "A more capable model does not receive broader
authority simply because it can reason or plan more effectively."
[source: blog-anthropic-balyasny-fable5-governance, Claim 8] [settled]
Permissions are a separate decision ([Guardrails](guardrails.md)).

**Rule**: On every model upgrade or forced migration, run the new model
against the incumbent on your own suite and in your own harness, at the
effort level you will use. Compare task-level wins and losses and cost per
task, then re-audit the instruction file for the new model.
[source: blog-anthropic-hebbia-financial-diligence, Claim 1;
blog-anthropic-jetbrains-fable5-evaluation-deployment, Claim 3;
blog-addyosmani-audit-agent-files, Claim 1] [emerging]

---

## Self-Improving Harnesses: Keep the Evaluator Outside the Loop

A self-improving harness is a loop in which an agent proposes edits to its
own prompt, skills or harness code and keeps the ones that score better.
**Maturity: emerging.** The evidence is vendor announcements, research
papers summarized second-hand, and one retreat report. The corpus has no
independent account of such a loop running in production over time.
[editorial]

What is claimed:

- A 2026 practitioner retreat reported that "The best-performing teams do
  not hand-write their harnesses. They let agents fail, run a 'learn' skill
  that reflects on each session and proposes harness edits and treat the
  human's job as periodic pruning and simplification, not authorship."
  [source: blog-fowler-fragments-2026-07-21, Claim 4] [emerging]

The risk is the one this chapter opened with, pointed inward. "A
self-improvement loop optimizes whatever signal it is given. If the reward
comes from unit tests, the agent may overfit to tests; if it comes from a
judge model, it may learn reward hacking tricks specific to this judge; if
it comes from benchmark scores, it may exploit benchmark artifacts."
[source: blog-lilianweng-harness-engineering-rsi, Claim 14] [settled]
A small measured case: a prompt optimizer run on 20 training questions
"fixed the exact training failure its feedback showed it (+5 points train),
but with only 20 training questions it also introduced one regression on the
held-out set (−10 points test)".
[source: blog-simonwillison-datasette-agent-dspy-prompt-eval, Claim 2] [emerging]

The guard is a regression test the loop cannot see or edit, and a person
who approves what ships:

1. **Split the eval.** The loop may read a tuning set; a held-out set
   decides. Anthropic's hill-climbing tool keeps a patch only if both
   improve, and reverts if the tuning score rises while the held-out score
   stays flat, or on any regression. It also keeps failure content out of
   the prompt: "If the hillclimber reads the failing transcripts, it should
   never paste the failure content into the prompt."
   [source: blog-anthropic-automating-eval-design-hillclimbing, Claim 12] [emerging]
2. **Make the evaluator read-only to the loop.** One research framework
   lets the loop edit only the harness workspace: "the runs directory,
   tracer, verifier, and LLM configuration are read-only, which disables a
   set of reward hacking (e.g disabling the verifier, swapping the model, or
   raising the reasoning budget)".
   [source: blog-lilianweng-harness-engineering-rsi, Claim 11] [emerging]
3. **A person approves each change.** Thoughtworks names three
   preconditions (an eval harness, provenance for every self-authored
   change, a rollback path) and one rule: "you should automate the proposal
   and keep the approval."
   [source: blog-thoughtworks-geraldo-harness-is-a-product, Claim 10] [emerging]
   LangChain makes human review a fixed step for a further reason: an
   instruction can pass both sets and still be brittle or wasteful.
   [source: blog-langchain-better-harness-evals, Claims 6, 10] [emerging]

A higher score can hide one harmful miss, so Google keeps harm separate from
the headline number. Its promotion rule has three gates: the candidate beats
the current version on the same batch of cases, wins again on fresh cases,
and passes sealed cases under preset ceilings on harm. In a worked example
(a fictional bank's card-dispute agent, mock data, a simulated customer
played by a model from a different family), a candidate 23 points above a
64% baseline on 100 sealed cases was rejected: "The candidate skipped a
required escalation in 1 of 30 cases and crossed its ceiling."
[source: blog-google-chrysalis-part2-self-evolving-enterprise-patterns, Claim 4, Concrete Artifacts] [anecdotal]

**Rule**: Let an agent propose harness changes only if you already have an
eval with a held-out split that the agent can neither read nor modify, and a
person who reviews each proposed change as a pull request. Discount any
self-improvement number that was scored on the set the loop optimized
against.
[source: blog-lilianweng-harness-engineering-rsi, Claims 11, 14;
blog-anthropic-automating-eval-design-hillclimbing, Claim 12;
blog-thoughtworks-geraldo-harness-is-a-product, Claim 10] [emerging]

---

*Sources for this chapter:
blog-addyosmani-agentic-code-review,
blog-addyosmani-audit-agent-files,
blog-anthropic-ai-native-sdlc-playbook,
blog-anthropic-fde-ideas-to-ai-agents,
blog-anthropic-automating-eval-design-hillclimbing,
blog-anthropic-balyasny-fable5-governance,
blog-anthropic-claude-opus-5-6-and-sonnet-5-6,
blog-anthropic-claudecode-quality-postmortem,
blog-anthropic-hebbia-financial-diligence,
blog-anthropic-jetbrains-fable5-evaluation-deployment,
blog-claude-dev-claude-code-team-code-review,
blog-claude-dev-claude-code-team-thinks-about-verification,
blog-claude-dev-hegazy-prs-doubled-every-45-days,
blog-cognition-frontiercode-2-0,
blog-cursor-bugbot-effort-billing,
blog-cursor-continual-harness-improvement,
blog-cursor-reward-hacking-benchmarks,
blog-danluu-agentic-test-processes-llm-benchmarks,
blog-fowler-fragments-2026-07-21,
blog-fowler-jain-are-harnesses-worth-the-cost,
blog-google-agents-cli-eval-hill-climbing,
blog-google-aqua-ambient-quality-agent,
blog-google-anatomy-harness-engineering,
blog-google-chrysalis-part2-self-evolving-enterprise-patterns,
blog-google-developers-evaluating-agents-vibe-check,
blog-google-developers-longitudinal-simulation-health-agents,
blog-hamel-claude-auto-evals,
blog-hamel-decision-models-for-evals,
blog-jetbrains-caveman-token-savings-test,
blog-jetbrains-kotlin-benchmark-2-closed-source,
blog-jetbrains-ponytail-token-savings-test,
blog-jetbrains-rtk-token-savings-test,
blog-langchain-better-harness-evals,
blog-latentspace-rai-decision-models-security,
paper-zhang-stop-comparing-agents-without-disclosing-harness,
paper-yao-harness-bench-model-harness-pairs,
paper-pereira-cr-bench-v2-ai-code-review-agents,
paper-yang-crbugbench-lights-off-software-factory,
paper-zhang-c-crab-code-review-agent-benchmark,
paper-parupudi-no-neutral-harness-fragility-grid,
blog-lilianweng-harness-engineering-rsi,
blog-openai-arc-agi-3-two-settings,
blog-pragmaticengineer-orosz-code-review-approaches,
blog-pragmaticengineer-orosz-gill-software-factories-code-review,
blog-simonwillison-datasette-agent-dspy-prompt-eval,
blog-simonwillison-gpt6-astra-launch,
blog-sourcegraph-jarmak-evaluate-on-your-codebase,
blog-thoughtworks-geraldo-harness-is-a-product*

*Last updated: 2026-12-26*
