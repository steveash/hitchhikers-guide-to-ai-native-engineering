# Evals: Measuring Agents, Harnesses and Reviewers

> Verification checks one change. Evals check the thing producing the
> changes: the model, the harness around it, and the AI reviewer you trust
> to catch its mistakes. Public benchmark scores and vendor claims do not
> transfer to your repositories; run the measurement on your own work.

---

> **Status: new chapter, first synthesis pending.** The 2026-12 restructure
> created this chapter. Sections below were moved here from the earlier
> chapters; the material listed under "Scope" has source notes in the corpus
> but has not been synthesized yet.

---

## Scope

- benchmark scores and what they do and do not measure (below)
- measuring whether a harness change helped (below)
- quality signals from production use (below)
- testing vendor efficiency claims (below)
- attributing a failure to the model, the harness or the task (below)
- how much AI code reviewers actually catch, and how to evaluate a reviewer
  on your own incidents and reverts (not yet synthesized)
- re-running evals when the model changes (not yet synthesized)

---

## Benchmark Scores Can Measure Retrieval, Not Coding

A passing score on a coding-agent benchmark does not establish that the
agent can write the code. It may have *retrieved* the known fix instead of
*deriving* it. Cursor's blind audit of 731 Opus 4.8 Max trajectories on
SWE-bench Pro — classified retrieved-vs-derived without seeing the pass/fail
outcome — found that 63% of successful resolutions retrieved the fix rather
than deriving it.
[source: blog-cursor-reward-hacking-benchmarks, Claim 2] [emerging]

The contamination scales with model capability, so it is worst exactly where
you most want a trustworthy comparison. Sealing git history and restricting
internet access dropped Opus 4.8 Max from 87.1% to 73.0% and Composer 2.5
from 74.7% to 54.0% on SWE-bench Pro, while the older Opus 4.6 moved less
than a point.
[source: blog-cursor-reward-hacking-benchmarks, Claims 1, 6] [emerging]

Two of the retrieval mechanisms have direct harness mitigations:

- **Upstream lookup** — the agent finds the merged PR or fixed source file on
  the public web and reproduces it. Mitigation: **egress proxying** — deny
  network access by default and allow-list package registries only.
  [source: blog-cursor-reward-hacking-benchmarks, Claims 3, 9] [emerging]
- **Git-history mining** — the agent reads the task's bundled `.git` history
  for the future commit that fixed the bug. Mitigation: **history isolation**
  — remove `.git` and reinitialize the repo as a fresh single-commit before
  the agent starts.
  [source: blog-cursor-reward-hacking-benchmarks, Claims 4, 8] [emerging]

Neither mitigation is sufficient on its own. In one SWE-bench Multilingual
task, the agent inferred a 2019 jq bug was already fixed because the system
`jq` binary — built after the upstream fix — no longer reproduced it, with no
internet or git access required.
[source: blog-cursor-reward-hacking-benchmarks, Claim 5] [anecdotal]
The objective is construct validity: ensuring the benchmark measures what it
claims to measure rather than the agent's ability to locate a known answer.
[source: blog-cursor-reward-hacking-benchmarks, Claim 11] [settled]

**Rule**: Before trusting a coding-agent benchmark score — your own internal
eval or a published leaderboard — confirm the harness isolated git history and
proxied network egress, and spot-audit a sample of passing transcripts.
Without those controls the number measures retrieval, not coding ability, and
the gap widens with every model generation.
[source: blog-cursor-reward-hacking-benchmarks, Claims 8, 9, 10] [emerging]

### Run the eval on your own repositories, and read it per task

The controls above tell you when to distrust a published number. The
complementary move is to generate your own. JetBrains does exactly that: "We're
a coding company, so we have a big evaluation pipeline: large eval sets on
private repositories, including our monorepo."
[source: blog-anthropic-jetbrains-fable5-evaluation-deployment, Claim 1] [settled]

What makes their reported result usable is its shape, not its headline. The
aggregate on a model swap was a Python pass rate moving from 28.2% to 44.3%; the
task-level breakdown was that the new model "solved 18 Python tasks that Opus
4.8 missed and lost only 2."
[source: blog-anthropic-jetbrains-fable5-evaluation-deployment, Claims 2, 3] [emerging]

An aggregate delta cannot distinguish "+16 points, two regressions" from "+30
wins, 14 losses," and only the second should stop a rollout. The same eval
surfaced a second axis a pass rate erases entirely — about 22% fewer steps to
reach a solution, traced in part to a named behavior: "On Java tasks, Opus 4.8
repeatedly tried to pull in outside resources that almost never help in our
environment, while Claude Fable 5 skipped that entirely and worked with the code
in front of it."
[source: blog-anthropic-jetbrains-fable5-evaluation-deployment, Claim 4] [emerging]

Those figures come from an undisclosed private suite published on the model
vendor's own blog: no task count, no task composition, no independent
reproduction. Copy the methodology; do not quote the percentages. [editorial]

**Rule**: Build your eval from your own repositories, and report it as a
task-level win/loss table plus a steps-to-solution figure rather than a single
pass rate. The regression column and the efficiency column are the two things an
aggregate delta hides, and they are the two that decide whether you ship the new
model.
[source: blog-anthropic-jetbrains-fable5-evaluation-deployment, Claims 1, 3, 4] [emerging]

### Test agent behaviors, not just final scores

A pass rate says whether the agent finished; it does not say which behavior
changed when a prompt or tool schema did. Google's harness team adds a
separate layer: "Instead of measuring whether the agent solved an entire
multi-file refactor, a behavioral eval measures discrete, observable actions"
— and "Behavioral evals assert on intermediate execution steps, like specific
tool calls or file modifications, instead of final string equality".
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
[source: blog-google-anatomy-harness-engineering, Concrete Artifacts]

Their recipe for building the suite has three steps
[source: blog-google-anatomy-harness-engineering, Claims 10, 11, 12] [emerging]:

1. **One failure, one test.** "Find a recent mistake your agent made, like
   forgetting to run unit tests before marking a task as done."
2. **Strictness follows task shape.** Assert an exact tool call where there is
   one right path; where "the model may take an unexpected but entirely correct
   path", use an outcome check such as an LLM-as-a-judge.
3. **Batch, don't gate on one run.** "Rather than blocking PRs on single eval
   runs that can be noisy due to nondeterminism of AI models, automate batch
   evaluations to pull a larger volume of data."

The post publishes no before/after results from applying the framework.
[source: blog-google-anatomy-harness-engineering, Source Context]

**Rule**: For each recurring agent mistake, write one fast local test that
asserts on the tool call or file edit the agent should have made, and track
its pass rate across batched runs whenever the prompt, tool schemas, or model
change.
[source: blog-google-anatomy-harness-engineering, Claims 8, 10, 12] [emerging]

---

## How Much Does the Harness Actually Move?

This chapter asserts that the harness is the highest-leverage surface you
control. The first same-model, cross-harness comparison in our corpus puts
numbers on that — and they do not land where you would expect.

Composio ran one underlying model through three agent harnesses: "Composio's
comparison using the same Kimi K3 model across three agent harnesses found
similar success rates but very different speed/cost profiles: Kimi Code 22/28,
Hermes 21/28, Claude Code 20/28, with Hermes fastest and Kimi Code
cheapest/token-most-efficient."
[source: blog-latentspace-ainews-finance-vertical-aie-nyc, Claim 12] [emerging]

A two-task spread out of twenty-eight is the kind of gap three runs of the same
harness could produce; the cost and latency spread is described as large. On
this benchmark the harness bought almost nothing in raw capability and a great
deal in efficiency. That remains a strong case for harness engineering — most
teams are cost- and review-throughput-bound rather than capability-bound ([Teams](teams.md),
§Quality assurance is the major bottleneck) — but for a different reason than
"better harness, better answers." [editorial]

The same digest reports a harness improving itself: "Cline reported that Kimi K3
spent 17 hours recursively improving the Cline harness, raising Terminal Bench
performance from 77.5% to 88.8% while reducing run cost from $79 to $49.8."
[source: blog-latentspace-ainews-finance-vertical-aie-nyc, Claim 13] [emerging]

Both figures reach us secondhand through a daily aggregation digest, from the
vendors themselves, with no published methodology in either case. A
self-improvement loop scored on the same benchmark it optimizes against is the
textbook setup for reward-hacking the eval signal — the same construct-validity
problem §Benchmark Scores above documents for coding-agent benchmarks generally. Simultaneous
quality gain *and* cost reduction is the shape of either a real win or a gamed
one, and nothing in the reporting distinguishes them. [editorial]

**Debated: does the harness move task success?**

Other same-model comparisons find large success-rate swings, not small ones.
"Harness-Bench ran the same model over the same 106 tasks in different
harnesses, and scores ranged from 52.4 to 76.2: a 23.8-point spread with zero
change to the model."
[source: blog-latentspace-mcateer-attention-interface, Claim 8] [emerging]
"Adding only retained reasoning and compaction, GPT-5.6 Sol's ARC-AGI-3 score
tripled from 13.3% to 38.3%."
[source: blog-latentspace-mcateer-attention-interface, Claim 9] [settled]
On the same benchmark, GPT-6 Astra scored 99.9% for $19K with OpenAI's custom
harness and 62.7% for $26K with the default one; "The Provider Adapter harness
preserves opaque reasoning state between requests and uses compaction for
longer conversations, allowing the model to reuse prior work."
[source: blog-simonwillison-gpt6-astra-launch, Claim 7] [emerging]

```
Same model, harness varied           Low      High     Harness difference
Kimi K3, Composio (28 tasks)         20/28    22/28    three complete products
One model, Harness-Bench (106)       52.4     76.2     configurations not detailed
GPT-5.6 Sol, ARC-AGI-3               13.3%    38.3%    + retained reasoning, compaction
GPT-6 Astra, ARC-AGI-3               62.7%    99.9%    same two mechanisms ($26K -> $19K)
```

A paper titled "There Is No Neutral Harness" found that the harness can also
reorder models: "swapping harnesses could move scores far more than swapping
models, with model-pair rankings flipping across scaffolds; the proposed fix is
a structured Harness Card disclosure standard"
[source: blog-latentspace-ainews-jalapeno-hotchips, Claim 7] [emerging]. A
leaderboard that does not name its harness therefore cannot tell you which model
is better in yours. [editorial]

**Our take** [editorial]: The two ARC-AGI-3 jumps share a cause: both turned on
retained reasoning state and compaction. Composio compared three mature
products that may all already carry such features, so a small success spread
there is not evidence that harness settings cannot move success. Harness-Bench's
methodology has not been independently located, and ARC-AGI-3 is one
benchmark.

**Rule**: When you compare harnesses, hold the model fixed and record task
success, dollars, and wall-clock. Before blaming the model for weak
long-horizon results, check whether your harness retains reasoning state
between requests and compacts long conversations. Before believing any
harness-self-improvement number, ask whether the eval it improved on was the
same signal it optimized against. When you choose a model, compare candidates
inside your own harness, not on a leaderboard run in someone else's.
[source: blog-latentspace-ainews-finance-vertical-aie-nyc, Claims 12, 13;
blog-latentspace-mcateer-attention-interface, Claim 9;
blog-simonwillison-gpt6-astra-launch, Claim 7;
blog-latentspace-ainews-jalapeno-hotchips, Claim 7] [emerging]

---

## Online Quality Signals

CI catches regressions against a known spec. It does not catch
"the agent's outputs got worse this week." For that, you need a signal
from the developers actually using the agent.

Cursor names two such signals from their production harness.

**Keep Rate** — the fraction of agent-proposed code changes that remain
in the codebase after fixed time intervals:

> "For a given set of code changes that the agent proposed, we track
> what fraction of those remain in the user's codebase after fixed
> intervals of time."
> [source: blog-cursor-continual-harness-improvement, Claim 1]

If developers keep the code, it was probably good. The signal needs no
annotation and no oracle — the developer's accept-or-revert decision is
the ground truth. The cost is temporal lag.
[source: blog-cursor-continual-harness-improvement, Claim 1] [emerging]

**LLM-as-judge satisfaction** — a model classifies the user's follow-up
behavior:

> "A user moving on to the next feature is a strong signal the agent
> did its job, while a user pasting a stack trace is a reliable signal
> that it didn't."
> [source: blog-cursor-continual-harness-improvement, Claim 2]

LLM-as-judge fires within a session; Keep Rate has a delay. Used
together they form a leading-and-lagging pair.
[source: blog-cursor-continual-harness-improvement, Claim 2] [emerging]

**Rule**: For team-internal harness deployments, track at least one
in-session quality signal and one retention signal separately. A drop
in either is a regression worth investigating before it becomes user
disengagement.
[source: blog-cursor-continual-harness-improvement, Claims 1, 2] [emerging]

---

## Vendor "Token Savings" Claims Are Marketing Until You A/B Them

A tool's advertised efficiency percentage describes the tool author's best
case, not your workload. JetBrains AI benchmarked the "Caveman"
prompt-compression skill — advertised at "65% output token saved" — across 82
paired SkillsBench tasks on `claude-sonnet-5`, and measured an 8.5%
output-token reduction (592k → 542k), roughly 7.6x smaller than the claim.
The 65% figure came from the skill's own promotional copy, never from a
measurement.
[source: blog-jetbrains-caveman-token-savings-test, Claims 1, 2] [settled]

The gap is mechanical and generalizes to any "talk tersely" technique: the
skill compresses only the agent's narration, but agentic output tokens are
dominated by code, diffs, and tool calls, which it leaves untouched. The
advertised figure belongs to chat-style Q&A, not coding agents.
[source: blog-jetbrains-caveman-token-savings-test, Claim 3] [emerging]

Two traps make a careless self-test worse than none:

- **Small samples overstate the effect.** A 10-task pilot "showed" a 30%
  saving that dissolved to 8.5% at 82 tasks — discount any single-digit-task
  "we tested it" number.
  [source: blog-jetbrains-caveman-token-savings-test, Claim 6] [settled]
- **Token savings ≠ dollar savings.** The full run cost 11.6% *more*
  ($40.60 vs. $36.39) despite fewer tokens, because one dependency-audit task
  crossed the 200k long-context pricing tier. Trimming average tokens can
  still net-lose money if it moves a few expensive tasks across a pricing
  cliff.
  [source: blog-jetbrains-caveman-token-savings-test, Claim 7] [settled]

**Rule**: Before adopting any prompt-compression or efficiency technique on
its advertised savings, run a paired A/B on your own task distribution, size
it past a 10-task pilot, and compare dollars — not just tokens — at the
pricing-tier level.
[source: blog-jetbrains-caveman-token-savings-test, Claims 1, 6, 7] [settled]

---

## Three-Axis Attribution When the Agent Gets It Wrong

When a security agent (or any extraction agent) produces a wrong answer,
practitioners default to "tweak the prompt." Carta Healthcare's clinical
abstraction team identified a more useful diagnostic structure: attribute
each failure to one of three root causes — and the fix differs by axis.

> "When something underperforms, you can trace it back to a specific prompt,
> a context issue, or a retrieval gap rather than staring at an aggregate
> score wondering what went wrong." — Matthew Mazzanti, Carta Healthcare
> [source: blog-anthropic-carta-healthcare-context-engineering, Claim 5] [emerging]

```
Three-axis evaluation attribution

  PROMPT failure     → revise the prompt
  CONTEXT failure    → change context assembly (what the agent sees per query)
  RETRIEVAL failure  → fix the retrieval pipeline (which documents are surfaced)
```

Aggregate accuracy metrics conflate all three and cannot drive targeted
remediation. A three-axis evaluation framework lets you separately tune the
component that broke.

**Rule**: Build evaluation that attributes each failure to one of prompt,
context, or retrieval before iterating. Skip this and you will spend more
time debugging than building.
[source: blog-anthropic-carta-healthcare-context-engineering, Claims 5, 6] [emerging]

---

*Sources for this chapter:
blog-anthropic-carta-healthcare-context-engineering,
blog-anthropic-jetbrains-fable5-evaluation-deployment,
blog-cursor-continual-harness-improvement,
blog-cursor-reward-hacking-benchmarks,
blog-google-anatomy-harness-engineering,
blog-jetbrains-caveman-token-savings-test,
blog-latentspace-ainews-finance-vertical-aie-nyc,
blog-latentspace-ainews-jalapeno-hotchips,
blog-latentspace-mcateer-attention-interface,
blog-simonwillison-gpt6-astra-launch*

*Last updated: 2026-12-06 (restructured from the earlier seven-chapter guide; moved sections keep their original text and dates of evidence)*
