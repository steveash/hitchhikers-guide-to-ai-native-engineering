# Verification and Review at Scale

> Agents produce changes faster than people can read them, so checking, not
> writing, limits how fast you ship. Verify every change by machine. Spend
> human review in proportion to what breaks if the change is wrong, not
> evenly across every diff and not by who wrote it. Treat an AI reviewer as a
> filter that still misses a large share of defects, and treat an agent's
> "done" as a claim that needs evidence.

Verification asks "is this change correct?". The separate question "is my
agent, harness or AI reviewer any good?" is in [Evals](evals.md). Adversaries
are in [Security](security.md). Hooks, permissions and sandboxes as mechanisms
are in [Guardrails](guardrails.md). Comprehension debt is in
[Teams](teams.md).

---

## The Verification-as-Bottleneck Thesis

Writing code has stopped being the slow step. Fiona Fung, who runs engineering
for Claude Code at Anthropic, reports that on her team "writing code, writing
tests, and refactoring rarely slows us down anymore" and that "Verification,
code review, and security took their place."
[source: blog-anthropic-ai-native-engineering-org, Claim 1] [emerging]

Four other vantage points report the same shift. None is a controlled study.
[editorial]

- **Platform data.** GitHub's figures, as reported by Gergely Orosz: over
  three years "the number of PRs opened has increased fivefold", and "growth
  sped up from the end of 2025, when PRs and commits nearly doubled just in
  that period alone!"
  [source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 1] [emerging]
- **Vendor analytics.** Faros AI's tracking of 22,000 developers, as cited by
  Addy Osmani, found "median review duration up 441.5%" and a 31.3% rise in
  PRs merging with no review at all. The figures are second-hand and the
  method is not given in the source.
  [source: blog-addyosmani-agentic-code-review, Claim 2] [emerging]
- **Codebase measurement.** Zalando compared four codebases with
  different levels of agent use. PR sizes have risen for two years, with
  growth in the higher size buckets since Q2 2025, and per-commit cyclomatic
  complexity turns upward at the point coding agents arrive.
  [source: blog-fowler-fragments-2026-08-24, Claim 5] [settled]
- **Infrastructure load.** OpenAI's VP of engineering for applied
  infrastructure reports "roughly a 10x increase in load on some systems" in
  about six months, and concludes that "the way we do code review today makes
  less and less sense, and the same is true for pull requests."
  [source: blog-pragmaticengineer-orosz-openai-software-factory, Claims 10, 11] [emerging]

So there are more changes, each change is larger, and review is already being
skipped under load. [editorial] A large agent-written diff with green tests
is still hard to review. Thoughtworks lists what happens when one lands on a
reviewer: bugs hide in the noise, approval becomes a stamp, comments arrive
too late.
[source: blog-thoughtworks-nandyala-pani-bounded-context-bounded-attention, Claim 6] [emerging]

**Debated: is the slow part the reviewer or the machine?** The accounts above
mostly point at human review. Armin Ronacher held that view early in 2026 and
dropped it in December: "What holds us back now are our inefficient systems."
Moving the work to cloud machines does not help, he says, because "it takes us
minutes to verify instead of milliseconds where we want to land." He gives no
measurements.
[source: blog-ronacher-endings-and-beginnings, Claims 1, 2] [anecdotal]
**Our take**: the answer differs by team, so measure yours. For last month's
merged PRs, compare the time from push to green checks with the time from
green checks to approval, and work on the longer one first. [editorial]

Two responses fail. Reading every diff by hand at the old depth does not
scale, and it decays into approval without reading (see
[Anti-pattern: uniform review of everything](#anti-pattern-uniform-review-of-everything)).
Letting review lapse without deciding to is worse (see
[Anti-pattern: optional review](#anti-pattern-optional-review)). The rest of
this chapter describes the third option: machine checks on every change,
automated review that filters, and human review placed by risk. [editorial]

---

## The Verification Stack

Build verification in five layers, cheapest first. Each layer exists so that
the next, more expensive one sees fewer problems. Osmani's term for what the
lower layers apply is back-pressure (compilers rejecting code, tests failing,
CI declining to deploy), and his placement advice is: "Ideally it exists
throughout the loop, not as a single review at the very end of all the work."
[source: blog-addyosmani-agentic-code-quality, Claim 9] [emerging]

```
Layer 1  Deterministic tools   lint, format, types, tests
Layer 2  Hooks                 checks the agent cannot skip
Layer 3  CI                    full suite, clean environment
Layer 4  AI review             independent reviewer, findings checked
Layer 5  Human review          placed by risk tier
```

### Layer 1: Deterministic Tools

Linters, formatters, type checkers and test suites catch mechanical errors
with no human attention. [editorial]

The suite has to be fast and trustworthy for an agent to iterate against it.
Ramp built its quality gates (static analysis, unit tests, an end-to-end
suite) before its agents, and treats them as the base the agents run on:
"All 3,500 tests run in around five minutes (!!) with a circa 0.1% flakiness
rate – which was hard to achieve!"
[source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claim 4] [emerging]

Agents also add new mechanical failure types worth a check. Zalando found
agent-written commit messages running to about 5,000 characters, one of them
containing a full unit-test log: "If easy to get unnoticed in code reviews,
this is a good constraint to add in pre-commit hooks."
[source: blog-fowler-fragments-2026-08-24, Claim 5] [settled]

**Rule**: If a check can be made by a tool, make it with the tool (pre-commit,
hook or CI) and delete the matching sentence from your instruction file.
(Stated by Anthropic for Claude Code.)
[source: blog-anthropic-steering-claude-code-mechanisms, Claim 14] [settled]

### Layer 2: Hooks

A hook runs at a fixed point in the agent's lifecycle whether or not the
agent would have chosen to run it. For verification that means checks that
gate an edit, a commit or the end of a turn. How hooks are configured, and
permissions as the stricter alternative, are in [Guardrails](guardrails.md).

Not every hook enforces. A hook that blocks the action is deterministic; a
hook that injects a reminder is still advice.
Anthropic's own taxonomy draws the same line inside the hook types: all are
triggered deterministically, but the prompt and agent types "use Claude's
judgment rather than a set of rules to determine the output."
[source: blog-anthropic-steering-claude-code-mechanisms, Claim 8] [settled]

One practitioner measurement, from March 2026: Christopher Montes saw about
60% compliance with instruction-file rules, rising to 90%+ after he deployed
a four-layer hook system.
[source: failure-hooks-enforcement-2k, Lesson 3] [stale]
The remaining gap is the case for blocking hooks and permissions on rules
where 90% is not enough. [editorial]

#### The compaction failure mode

Practitioner reports from March 2026 describe compliance with
instruction-file rules dropping after the harness compacts a long session.
[source: failure-hooks-enforcement-2k, Lesson 2] [stale]

Earlier editions of this guide explained that as the rules themselves being
summarized away. That explanation is out of date for at least one harness.
Anthropic's June 2026 description of Claude Code says the root instruction
file is "Read once and cached for the session; cache cleared and re-read after
compaction", while an instruction file in a subdirectory is "Lost until that
subdirectory is touched again".
[source: blog-anthropic-steering-claude-code-mechanisms, Claims 2, 3] [settled]
What a given harness restores after compaction is a version-specific fact.
See [Claude Code notes](ref-claude-code.md#what-persists-across-compaction),
and check your own tool. [editorial]

Two points do not depend on the tool. A rule that is back in context is still
only advice, as the compliance measurement above shows. [editorial] And
anything said only in conversation is at risk: Thoughtworks describes an
agent that, after compaction, "can report done against the plan it started
with" because a change of scope was given in chat and never written into the
plan file.
[source: blog-thoughtworks-nandyala-pani-bounded-context-bounded-attention, Claim 10] [emerging]

Hooks avoid both problems because they are configuration outside the context
window. The same Anthropic post lists them as the mechanism that will "Bypass
compaction entirely", and says of prose rules: "When there's something that
absolutely must not happen, an instruction is the wrong tool."
[source: blog-anthropic-steering-claude-code-mechanisms, Claims 7, 13] [settled]

**Rule**: For a rule that must hold every time, write a blocking hook or a
permission. Do not rely on the agent remembering the rule, before or after
compaction. (The evidence is from Claude Code; what other harnesses re-inject
is not documented in our sources.)
[source: blog-anthropic-steering-claude-code-mechanisms, Claims 7, 13] [settled]

### Layer 3: CI as Verification Backstop

CI catches what local hooks miss because it runs the whole suite in a clean
environment, not only the checks one developer configured. `postgres_dba`
names its matrix in the instruction file so the agent knows a change must
pass on six PostgreSQL versions:

```markdown
## CI

GitHub Actions (`test.yml`): runs on push and PRs — tests across
PostgreSQL 13, 14, 15, 16, 17, 18.
```
[source: practitioner-nikolays-postgres-dba] [stale]

A version matrix catches agent-written code that uses a feature newer than
the oldest version you support. [editorial]

**Rule**: Add CI gates on pull requests before you add agents. Without them
an agent produces untested code at volume.
[editorial]

#### Verify before the PR, then measure the CI escape rate

Paul Stack's objection to agent CI is about where the loop sits, not its speed:
each fast iteration still means "the agent is still discovering that its change
doesn't work only after it crosses the PR boundary. The feedback loop is in the
wrong place regardless of how fast CI runs."
[source: blog-fowler-fragments-2026-09-01, Claim 8] [settled]

At his company, Swamp, the agent runs linting, tests, compilation, agent code
review and adversarial review in an isolated local environment before any PR
opens, and emits an attestation that CI validates rather than re-executes:

```
Attestation manifest (fields as Stack describes them)
  commit   the commit hash that was verified
  config   sha256 of the governing config: review prompts,
           workflow definitions, CLAUDE.md
  steps    every step that ran, with its result and duration
  gate     the overall gate decision
```
*Condensed from Stack's post as excerpted by Fowler.* Stack treats it as
proving config integrity, not that the steps actually executed.
[source: blog-fowler-fragments-2026-09-01, Claim 9] [settled]

He migrated in shadow: both loops ran on 35 PRs and CI found zero failures the
local loop had missed. His recommended path: "run both systems, measure escapes,
investigate every one, and only consider removing duplicated CI execution once
the escape rate gives you confidence."
[source: blog-fowler-fragments-2026-09-01, Claim 10] [emerging]

Martin Fowler's rejoinder is that this "was always how Continuous Integration
works" (pull, build and test locally, then push) and that "Continuous
Integration is a practice, not just the CI server"; agents make the local
step automatable instead of relying on human discipline.
[source: blog-fowler-fragments-2026-09-01, Claim 11] [settled]

The Claude Code team describes the same placement in different words: most of
their review happens before the PR opens, and "review runs continuously, more
like spellcheck while you write."
[source: blog-claude-dev-claude-code-team-code-review, Claims 2, 3] [emerging]

Spotify's unattended background agent, Honk, enforces the same placement with
a hook. Its format, build and test verifiers switch on according to what the
repository contains and sit behind one tool: "the agent doesn’t know what the
verification does and how, it just knows that it can (and in certain cases
must) call it to verify its changes."
[source: blog-spotify-honk-feedback-loops-verifiers-judge, Claim 4] [emerging]
The same verifiers then run unconditionally when the session ends: "In the
case of Claude Code, we do this with the stop hook. If one of the verifiers
fails, the PR isn’t opened and the user is presented with an error message."
[source: blog-spotify-honk-feedback-loops-verifiers-judge, Claim 5] [emerging]

```
Agent edits code
  -> verifiers (format, build, test), chosen by repo contents,
     exposed as one tool; output filtered to a short success
     message or only the relevant errors
  -> on stop (stop hook): run ALL relevant verifiers
       any failure => no PR opened
  -> LLM judge: diff + original prompt (see Review from a separate context)
  -> PR opened by surrounding infrastructure (the agent cannot push)
```
*Condensed from the architecture Spotify describes; the post shows no hook
configuration.*
[source: blog-spotify-honk-feedback-loops-verifiers-judge, Concrete Artifacts] [emerging]

**Rule**: Make the agent run the full CI-equivalent suite before it opens a PR,
and keep server-side CI running in shadow until the escape rate (failures CI
catches that the local loop missed) justifies trimming duplicated execution.
[source: blog-fowler-fragments-2026-09-01, Claims 9, 10;
blog-spotify-honk-feedback-loops-verifiers-judge, Claim 5] [emerging]

#### Plan CI capacity for agent volume, and select tests

Two frontier labs independently report CI load growing by an order of
magnitude or more in six months. [editorial] Anthropic: "the amount of tests
across our codebase grew 10x and we added a nominal amount of engineers. This
all led to a 25x increase in CI jobs over a six month period."
[source: blog-anthropic-ci-test-impact-analysis-scaling, Claim 1] [anecdotal]
OpenAI: "We're talking about roughly a 10x increase in load on some systems.
At most companies, that kind of growth might happen over two or three years. At
OpenAI, we see it in about six months."
[source: blog-pragmaticengineer-orosz-openai-software-factory, Claim 10] [emerging]
Smaller PRs add to the load. "Claude prefers smaller, more granular PRs", which
"translated into more CI jobs in a given day"
[source: blog-anthropic-ci-test-impact-analysis-scaling, Claim 10] [anecdotal].

Patching does not keep up with this growth. Anthropic's single-writer, in-memory
test-selection service got three quick fixes, and each lasted less time than the
one before:

```
Patch 1: doubled cores on the machine     -> ~70 days
Patch 2: package-level sharding           -> 29 days
Patch 3: daily restarts                   -> <1 day
Redesign: stateless workers + DB journal  -> stable since cutover
```
[source: blog-anthropic-ci-test-impact-analysis-scaling, Claim 2 and Concrete Artifacts] [settled]

The service exists because agents need a curated gate more than humans do:
"humans are great at determining which test failures don't apply to them while
agents will require more context and direction. When they get a specific set of
valid tests, they can self-verify and iterate more effectively."
[source: blog-anthropic-ci-test-impact-analysis-scaling, Claim 9] [emerging]

**Rule**: Size CI for the 25x figure: "assume your architecture will be at a
25x load within two quarters." Keep state out of CI services from the start,
and give agents a selected set of relevant tests rather than the whole suite.
[source: blog-anthropic-ci-test-impact-analysis-scaling, Claims 9, 11] [emerging]

#### Gate performance on deterministic counts that only ratchet down

Tests catch broken behavior, not a hot path that got slower. During a
two-week sprint in which the team merged more than 3,000 changes to
claude.ai, Anthropic's team turned each benchmark into "a guardrail in CI
with a number that could only ratchet down": a PR that raises the count
fails CI, and a daily job lowers the ceiling when counts drop.
[source: blog-anthropic-claude-ai-3x-faster-hill-climbing, Claims 1, 4] [emerging]

The gates count work instead of timing it, because "Wall-clock time is what
users feel, but it’s noisy, and milliseconds are too flaky to use as a CI
gate." The counts were instruction counts, V8 call counts, React commits,
style recalculations and DOM mutations, and each had to show that it moves
with wall-clock time before it was kept. On one hot path, a 48% cut in
instructions gave a 78% cut in wall-clock time.
[source: blog-anthropic-claude-ai-3x-faster-hill-climbing, Claim 3] [emerging]
The team asked the agent for that proof directly:

```
@Claude please prove that hill climbing against each of these can result in measurable wall clock perf wins. we’ll unship the benches for any candidates that cannot prove that
```
[source: blog-anthropic-claude-ai-3x-faster-hill-climbing, Concrete Artifacts] [emerging]

This is one first-party account, run with an internal model, and it does
not say how a ceiling handles feature work that legitimately costs more.
[source: blog-anthropic-claude-ai-3x-faster-hill-climbing, Claim 4] [emerging]

**Rule**: Gate performance-sensitive paths in CI on a deterministic count
with a ceiling that only moves down, and keep a count only after showing
that it tracks wall-clock time.
[source: blog-anthropic-claude-ai-3x-faster-hill-climbing, Claims 3, 4] [emerging]

#### What green CI does not tell you

CI checks a change against the tests that exist. It says nothing about
behavior nobody wrote a test for, and nothing about whether the change is
small and clear enough to maintain: "Tests and types can pass while the diff
is still too large to judge with care."
[source: blog-thoughtworks-nandyala-pani-bounded-context-bounded-attention, Claim 6] [emerging]
Zalando measured complexity rising commit by commit as agents arrived.
[source: blog-fowler-fragments-2026-08-24, Claim 5] [settled]
No test fails on that. [editorial]

Agents add a specific hazard: asked to make a check pass, an agent may change
the check. Osmani's tactic is "Read the test changes more carefully than the
code."
[source: blog-addyosmani-agentic-code-review, Claim 12] [anecdotal]
Whether a green suite could fail at all is covered under
[Known Verification Failure Modes](#known-verification-failure-modes).

**Rule**: Treat green CI as the entry condition for review, not as the review.
In an agent-written PR, read the changes to tests first.
[source: blog-addyosmani-agentic-code-review, Claim 12] [anecdotal]

### Layer 4: AI Review

Automated review sits between CI and people. It filters; it does not certify.
The design that has replaced a single reviewing agent, and how much it still
misses, are in [Code Review When AI Wrote It](#code-review-when-ai-wrote-it).

### Layer 5: Human Review

Human review is the most expensive layer and the only one that can judge
whether the change should exist, whether the approach is right, and who is
accountable. Where to spend it is in
[Tier human review by blast radius](#tier-human-review-by-blast-radius).

---

## Code Review When AI Wrote It

Start with a reviewer in a separate context and set a limit on review-and-fix rounds. If noise costs reviewers time, test whether verifying findings before posting them improves the review. [editorial]

**Maturity.** This is working practice at Anthropic, OpenAI, Uber and Ramp by
their own accounts or Orosz's reporting. All of the evidence is self-reported,
some of it by companies that sell review tools, and our sources contain no
controlled comparison of a multi-finder pipeline against one well-prompted
reviewer. [editorial]

### Review from a separate context

The agent that wrote a change is a poor judge of it: "An agent that just wrote
the change is a weak witness that the change is done."
[source: blog-thoughtworks-nandyala-pani-bounded-context-bounded-attention, Claim 12] [emerging]

Five forms of separation appear in the sources, cheapest first:

- **A fresh-context pass before the PR.** On the Claude Code team the author
  runs the checks, and "Then a subagent reviews the diff with fresh context."
  [source: blog-claude-dev-claude-code-team-code-review, Claim 3] [emerging]
- **A judge that compares the diff with the prompt.** Spotify's build and test
  verifiers did not stop agents changing things outside the request, such as
  refactoring code or disabling flaky tests. It added a last step: "The judge
  is simple. It uses the diff of the proposed change and the original prompt,
  and sends them to an LLM for evaluation."
  [source: blog-spotify-honk-feedback-loops-verifiers-judge, Claim 7] [emerging]
  Spotify reports that "out of thousands of agent sessions, the judge vetoes
  about a quarter of them. When that happens, the agent is able to course
  correct half the time."
  [source: blog-spotify-honk-feedback-loops-verifiers-judge, Claim 8] [anecdotal]
  Those figures measure how often the judge objects, not whether it is right:
  "We have yet to invest in evals for our judge."
  [source: blog-spotify-honk-feedback-loops-verifiers-judge, Claim 9] [settled]
- **A different model for risky changes.** One community agent factory
  states its rule as: "A reviewer from a different model family inspects the
  risky PRs. No single AI both writes and approves a change." It is a design
  statement, with no data on whether crossing model families matters.
  [source: blog-ghaw-ecosystem-spotlight-factory, Claim 2] [anecdotal]
- **A second model that describes, not judges.** Simon Willison had GPT-5.5
  audit a Claude Code-built browser app he had not read line by line:

  > "With this kind of project there's always a major risk that the model
  > might 'cheat'—mark key features as 'TODO' and fake them, or take
  > shortcuts that ignore the initial requirements. The responsible way
  > to prevent this is to review all of the code... but this wasn't
  > intended as that kind of project, so instead I fired up OpenAI Codex
  > with GPT-5.5 (I had preview access) and told it: `Describe the
  > difference between how the node.js CLI tool runs and how the web/
  > version runs` The answer I got back was enough to give me confidence
  > that Claude hadn't taken any project-threatening shortcuts."

  [source: blog-simonwillison-liteparse-browser, Claim 11] [anecdotal]
  A description that matches the requirements implies the feature exists; a
  description full of gaps exposes stubs. This is a cheap check for faked
  features on a low-stakes project. It does not look for logic errors.
  [editorial]
- **A judge that sees the running output and not the code.** Ramp does this
  for web changes: an agent writes throwaway tests for
  each PR, runs them against staging and reports with screenshots and video.
  "Its system prompt is deliberately adversarial and does not take the
  developer’s word about what should work."
  [source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claim 5] [emerging]

**Rule**: Never let the context that wrote a change be the only one that
judges it. Where the change has visible or runtime behavior, give the judge
the running output.
[source: blog-thoughtworks-nandyala-pani-bounded-context-bounded-attention, Claim 12;
blog-claude-dev-claude-code-team-code-review, Claim 3;
blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claim 5] [emerging]

### Several finders, then verify or vote

A lone reviewer that comments on everything is noisy, and noise is the reason
teams give for rejecting AI review. WeTravel declined it "because of the
amount of noise it generated", and a June 2026 re-evaluation "showed lots of
improvement, but still not enough to justify adopting AI for the task."
[source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 4] [anecdotal]

The production answer separates finding from deciding what to post:

- **Claude Code team.** Parallel bug-hunting agents produce findings. "Then a
  separate group votes on each finding, and it only gets posted if enough of
  them agree it's real." Style, diagnostic and cleanup findings are dropped,
  and survivors are tagged Important, Nit or Pre-existing.
  [source: blog-claude-dev-claude-code-team-code-review, Claim 5] [emerging]
- **Anthropic's hosted review product** (November 2026) has the same shape:
  "It collects findings, adversarially verifies them, categorizes them, and
  posts them to a PR." No precision or recall figures were published with it.
  [source: blog-anthropic-introducing-claude-ship, Claim 3] [emerging]
- **OpenAI.** "We're now seeing agentic code reviews that look at code changes
  through a series of different lenses", with reviewers standing in for
  specialists (cloud infrastructure, security) who could never have read
  every change.
  [source: blog-pragmaticengineer-orosz-openai-software-factory, Claim 11] [emerging]
- **Uber.** Its internal pipeline grades the comments its review bots
  generate, removes low-confidence ones, then merges and categorizes the rest
  before a developer sees anything.
  [source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 5] [anecdotal]

When the Claude Code team launched this design, the share of internal PRs
receiving substantive review comments went from 16% to 54%.
[source: blog-claude-dev-claude-code-team-code-review, Claim 5] [emerging]
That number measures how often the reviewer says something, not how often it
is right. [editorial]

Dan Luu reports that making the agent execute its hypothesis did better than
having agents cross-check each other: "Just adding forced checking to a simple
prompt has a better success rate than having agents do independent analyses
and cross-check each other (doing both together seems to have an even higher
success rate)." His bug-hunting pipeline, which combines a less capable model
with this rejection process, has "no known false positives".
[source: blog-danluu-agentic-test-processes-llm-benchmarks, Claims 5, 6] [anecdotal]
For finding bugs in the first place, his experience is that an LLM-written
fuzzer "generally wins on latency to find a bug, and it dominates on finding
more bugs and having a lower false positive rate" than asking an LLM to look
for bugs. He reports no counts.
[source: blog-danluu-agentic-test-processes-llm-benchmarks, Claim 2] [anecdotal]

**Rule**: When noisy findings cost the team time, compare a second verification pass (one that makes each finding reproduce in a run, or a vote) with your current reviewer on the same PRs. Track accepted findings, missed defects, review time and cost. See [Evaluating an AI Code Reviewer](evals.md#evaluating-an-ai-code-reviewer). [editorial]
[source: blog-claude-dev-claude-code-team-code-review, Claim 5;
blog-danluu-agentic-test-processes-llm-benchmarks, Claim 5] [anecdotal]

### Findings block; agents do not approve

On the Claude Code team an open finding is a merge blocker: "A PR can't merge
while any finding from the bug review or the security review is still open."
A finding clears when a later commit fixes it, or when someone closes the
thread with a reason.
[source: blog-claude-dev-claude-code-team-code-review, Claim 6] [anecdotal]

Blocking is not approving. "An agent's approval never counts as a person's,
either."
[source: blog-claude-dev-claude-code-team-code-review, Claim 8] [emerging]
The agent Anthropic ships for fixing CI failures and review feedback on a PR
"works to keep a PR green, but is designed not to approve or merge pull
requests."
[source: blog-anthropic-introducing-claude-ship, Claim 5] [emerging]
Whether a change with no open findings needs a person is decided by its risk
tier, not by the reviewer. [editorial]

### Cap the review-and-fix loop

An agent author and an agent reviewer do not converge if left alone. One
Claude Code CLI PR went through more than fifty review-and-fix rounds
overnight. When the team ran git blame on the flags that kept recurring,
about 59% were on code that had been there since the first pass: "The
reviewer was rarely finding new bugs, it was finding a few more old ones each
round."
[source: blog-claude-dev-claude-code-team-code-review, Claim 9] [emerging]

They added four controls: a cap of three rounds, re-review of only the new
diff, flagging a class of bug once instead of each instance, and no repeated
findings. "After three rounds, the reviewer asks the author to step back and
reconsider the approach."

```
Internal PRs, before -> after the convergence work
  Pass after one review-and-fix round   65%  -> 78%
  Need five or more rounds              8.9% -> 1.5%
  Mean reviews to pass                  2.08 -> 1.32
```
[source: blog-claude-dev-claude-code-team-code-review, Claim 10 and Concrete Artifacts] [emerging]

These are one team's before-and-after numbers with no sample size or time
window, and the source does not say what re-reviewing only the diff does to
the number of bugs caught. [editorial]

Others bound the loop differently. The agent factory above lets its repair
workflow run "at most twice per task. A repeated or persistent failure goes
to a person."
[source: blog-ghaw-ecosystem-spotlight-factory, Claim 7] [anecdotal]
Weaviate's CTO keeps the exit with a person: after an adversarial agent
review and an agent applying the feedback, "either repeat or break the loop
(likely a human decision)".
[source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 3] [anecdotal]

The author side needs the same skepticism. Sentry's command for handling PR
feedback tells the agent:

```markdown
Do NOT assume feedback is valid. You should always verify that the
feedback is truthful (the bug is real, for example), and then attempt
to address it.
```
[source: practitioner-getsentry-sentry] [stale]

Stopping a single agent that is stuck on its own task is covered in
[Delegation](delegation.md).

**Rule**: Cap agent review-and-fix at three rounds, re-review only the new
diff after the first pass, and hand the change to a person when the cap is
hit. (One team's internal numbers; the right cap for your repository is not
established.)
[source: blog-claude-dev-claude-code-team-code-review, Claims 9, 10] [emerging]

### Tell the reviewer what failure looks like here

A reviewer with no local instructions falls back on generic findings. The
sources describe four ways to aim it.

**Write a reviewer instruction file per code area.** On the Claude Code team
code owners write one (they call it `REVIEW.md`). Good ones "say what failure
looks like in that repo (for docs it's "it lies," for config it's "it
misroutes"), cap the nits, list paths to skip, and ask for a file and line as
evidence instead of a guess from a name." A complaint the reviewer keeps
raising gets fixed at its source (a lint rule, a skill, an instruction file),
not PR by PR.
[source: blog-claude-dev-claude-code-team-code-review, Claim 4] [anecdotal]

**Turn each incident into a reviewer rule.** After a blocking index migration
on a 25 GB table stalled ingestion, one startup did this: "We make sure to add
any new way that things can break to the review agent. Now, it has a list of
the largest tables and doesn’t allow blocking migrations on them."
[source: blog-pragmaticengineer-kakkar-two-eras-of-shipping, Claim 5] [anecdotal]
A rule in a prompt is still probabilistic. Where a deterministic check can
express the guard (a migration linter), write that instead. [editorial]

**Read the rules from somewhere the author cannot edit.** In the agent
factory, "Agents work in the product repository and cannot edit the policies
or the verifier. The controller reads policy at a pinned commit".
[source: blog-ghaw-ecosystem-spotlight-factory, Claim 4] [emerging]

**Spend review depth where failures cost most.** Cursor's Bugbot exposes an
effort setting, and Cursor reports: "From our internal runs, Bugbot with high
effort finds 35% more bugs while resolution rate stays constant at 80%."
[source: blog-cursor-bugbot-effort-billing, Claim 6] [emerging]

**Rule**: Where your review agent has an effort setting, use the deeper
setting on the paths in your upper risk tiers (auth, payments, data
migrations) and the default elsewhere. (Vendor-internal data on one product,
May 2026.)
[source: blog-cursor-bugbot-effort-billing, Claims 4, 6] [emerging]

Scoring a reviewer change before you keep it, by turning incidents into an
eval set and counting bad suggestions on known-clean PRs, is covered in
[Evals](evals.md#evaluating-an-ai-code-reviewer).

### How much AI reviewers miss

Plan on an AI reviewer missing a large share of real defects. On two
independent benchmarks from late 2026, the best tool-less research harnesses
found about one-third of known defects, and the best agent named 71.9% of
human-verified bugs in open-source projects in its top five findings, scoring
up to 25.5% lower on proprietary code.
[source: paper-pereira-cr-bench-v2-ai-code-review-agents, Claim 1;
paper-yang-crbugbench-lights-off-software-factory, Claims 1, 2] [emerging]
Vendor figures span a similar range: Greptile posted "around an 82%
bug-catch rate against CodeRabbit's 44%", and CodeRabbit's result on an
independent benchmark was "around 49% precision".
[source: blog-addyosmani-agentic-code-review, Claim 5] [anecdotal]
[Evals](evals.md#evaluating-an-ai-code-reviewer) owns the numbers and how to
measure your own reviewer.

Agent and human reviewers miss different things. On CRBugBench, the best
agent's findings combined with what human reviewers had caught covered 82.1%
of bugs. Humans did better on maintainability, the agent on severe and
reliability bugs. The human share is partly an artifact of how the benchmark
was built, so it is not a measured human recall.
[source: paper-yang-crbugbench-lights-off-software-factory, Claim 4] [emerging]
The authors draw the line for removing the human: "The present evidence
therefore supports “lights-off” operation only for narrowly scoped,
low-consequence PRs."
[source: paper-yang-crbugbench-lights-off-software-factory, Claim 10] [emerging]

Reviewers also believe the author. In one CRBugBench case every model
endorsed a buggy condition because a code comment and the PR description
said the behavior was intended.
[source: paper-yang-crbugbench-lights-off-software-factory, Claim 6] [anecdotal]

Three documented misses show the kinds of defect that get through:

- A Claude Code regression in March–April 2026 "made it past multiple human
  and automated code reviews, as well as unit tests, end-to-end tests,
  automated verification, and dogfooding."
  [source: blog-anthropic-claudecode-quality-postmortem, Claim 7] [settled]
  In a later back-test on the offending PR, Opus 4.7 caught the bug and its
  predecessor, Opus 4.6, did not.
  [source: blog-anthropic-claudecode-quality-postmortem, Claim 10] [settled]
- At a startup where the AI reviewer is the only review on most PRs, an
  agent-written currency conversion assumed every currency has 100 minor
  units and ignored the repository's existing currency utility. It shipped,
  and was found when reports did not add up.
  [source: blog-pragmaticengineer-kakkar-two-eras-of-shipping, Claims 2, 4] [anecdotal]
- CodeRabbit's CEO, whose company sells AI review, reports that on one of
  their own products "the engineering team utilized TLA+, and found race
  conditions that the code review overlooked."
  [source: blog-pragmaticengineer-orosz-gill-software-factories-code-review, Claim 4] [anecdotal]

**Rule**: Treat AI review as a filter that adds to human review. Keep the
deterministic layers under it, keep a human on changes where a miss is
expensive, let the AI reviewer's verdict stand alone only on narrowly scoped,
low-consequence changes, and when you upgrade the model that writes your
code, upgrade the model that reviews it.
[source: blog-anthropic-claudecode-quality-postmortem, Claims 7, 10] [emerging]
[source: paper-yang-crbugbench-lights-off-software-factory, Claims 4, 10;
paper-pereira-cr-bench-v2-ai-code-review-agents, Claim 5] [emerging]

---

## Tier human review by blast radius

Decide how much human review a change gets from what breaks if it is wrong.
"Tier by risk, not by author. A config change earns a linter and a glance. A
payments path earns the full stack"
[source: blog-addyosmani-agentic-code-review, Claim 7] [emerging]
The Claude Code team states the same rule for its own repositories: "The
change sets the tier, not the author."
[source: blog-claude-dev-claude-code-team-code-review, Claim 7] [emerging]

This withdraws two pieces of this guide's earlier advice: holding review
depth constant on every PR as volume rises, and labeling AI-written PRs for
extra scrutiny. [editorial]

**Maturity.** Orosz describes the tiered approach and adds: "This is the
approach that Anthropic and OpenAI follow, which I confirmed by talking with
both companies."
[source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 6] [emerging]
Zalando, Ramp, Duckbill Group and Meta describe their own versions below. It is
established at these companies. Every outcome number is self-reported, and
none of them publishes defect rates by tier. [editorial]
Meta comes closest. Across 331,720 diffs landed through its RADAR funnel, it
reports lower revert and incident rates than for other diffs. The funnel
admits only diffs already judged low-risk, so the comparison favors it by
construction, and the authors call it "not a causal estimate".
[source: paper-meta-radar-automating-low-risk-code-review, Claim 8, Concrete Artifacts] [anecdotal]

### Three tiers

```
Tier               Examples given by the sources            Human approvals
-----------------  ---------------------------------------  -----------------------
Merges without     docs, copy, internal-only features,      none, once automated
a human            additive changes behind a flag;          review and security
                   documentation-only changes               checks are green

Needs a human      ordinary product changes; caching, the   one person; two for the
                   auto-updater, system prompts; public     highest-risk code and a
                   API, auth, design system, non-additive   small set of paths that
                   schema changes, agent skills; changes    always need two
                   that break backwards compatibility

Held for the       the rules and referees: tier policy,     the owner; policy and
owner              golden tests, gates, CI workflows, the   verifier are outside
                   reviewer's own instructions              agents' write access
```
*Combined from the Claude Code team's risk table, Zalando's and Duckbill's
rule lists, and one agent factory's policy file.*
[source: blog-claude-dev-claude-code-team-code-review, Concrete Artifacts;
blog-fowler-fragments-2026-08-24, Claim 7;
blog-pragmaticengineer-orosz-code-review-approaches, Claim 9;
blog-ghaw-ecosystem-spotlight-factory, Claims 3, 4] [emerging]

**Merges without a human.** At OpenAI, "areas of the codebase can opt in to an
agent that will auto-approve low risk PRs, removing human acceptance as a
bottleneck and improving velocity."
[source: blog-pragmaticengineer-orosz-openai-software-factory, Claim 12] [emerging]
Zalando's approval bot rates every PR low, medium or high: "33% of our PRs are
low-risk and are auto-approved by the bot", which cut PR lead time by 20-40%
compared with all PRs.
[source: blog-fowler-fragments-2026-08-24, Claim 6] [settled]
Zalando also reports, as anecdote, that the bot changed behavior: engineers
began splitting work into a low-risk PR that ships at once and a separate
medium-risk PR, where before the two were mixed and both waited.
[source: blog-fowler-fragments-2026-08-24, Claim 6] [anecdotal]

Duckbill Group, a fifteen-person company that found itself with "60 open PRs
for a team of five", published its numbers after switching:

```
PRs merged per week          80 -> 154 (+94%)
Merged within 1h             28% -> 45%
Median merge time            26h with human review, 1h without
```
[source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 8 and Concrete Artifacts] [emerging]

**Needs a human.** Duckbill's trigger list and enforcement: "if your change
touched the public API/MCP, auth, design system, non-additive database schema
changes, or agent skills, it needed a human review. We then enforced that with
a shell script to add a GitHub label."
[source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 9] [emerging]
Risk is not the same as size. Zalando rates a typo that breaks configuration
as high risk, because that rule would have caught one of its past incidents.
[source: blog-fowler-fragments-2026-08-24, Claim 7] [settled]

**Held for the owner.** The things that judge changes should not be changed
by what they judge. The agent factory's policy file assigns every PR a tier:
"auto for routine work, auto-strict for shared or core code (requiring
reviewer approval, a full regression run and automatic revert if main
breaks), and human for the rules and referees themselves, such as golden
tests, gates, workflows and the controller."
[source: blog-ghaw-ecosystem-spotlight-factory, Claim 3] [emerging]
Anthropic's approvals product stores its policy as a file on the repository's
default branch.
[source: blog-anthropic-introducing-claude-ship, Claim 7] [emerging]
A policy kept that way belongs in this tier. [editorial]

Our sources do not say which product code a person should write by hand. What
not to hand to an agent in the first place is in [Delegation](delegation.md).
[editorial]

### Drawing the lines

**Derive the tiers from your own incidents.** Zalando: "The rule set for the
approval bot is built based on analysis of our production incidents and the
typical drivers for outages. The rules are highly specific to our tech stack,
deployment manifests, configuration files, etc."
[source: blog-fowler-fragments-2026-08-24, Claim 7] [settled]

**Classify mechanically.** Duckbill uses a shell script and a label. The
Claude Code team uses a classifier, plus a second classifier that asks whether
a change needs another person even when its tier says it does not.
[source: blog-claude-dev-claude-code-team-code-review, Claim 7] [emerging]

**Let the model gather evidence and let code choose the path.** Sourcegraph
routes every PR to Ship ("no additional review is needed under our policy"),
Show ("someone should see the change, but their review can happen after
merge") or Ask ("someone needs to review the change before it merges"). An
agent reads the diff and the code around it and "returns findings with
supporting evidence, and application code applies our rules to select a
review path and post the result on the PR."
[source: blog-sourcegraph-ship-show-ask-pr-routing, Claims 2, 3; Concrete Artifacts] [emerging]
When a recommendation looks wrong, the team can then ask "whether the rule or
the assessment needed to change."
[source: blog-sourcegraph-ship-show-ask-pr-routing, Claim 9] [anecdotal]
Show is a tier the table above does not have: review after merge. Its open
risk, in the authors' words: "With Show, removing the wait means relying on
someone to return after merge." Their only reported outcome is fewer requests
for a quick approval, and they discount it: "Fewer stamp requests tell us
little about review quality."
[source: blog-sourcegraph-ship-show-ask-pr-routing, Claim 11] [settled]

**Start strict and loosen with evidence.** The Claude Code team's adoption
checklist says to write risk tiers that way.
[source: blog-claude-dev-claude-code-team-code-review, Concrete Artifacts] [emerging]
Anthropic's advice for its own approvals product is the same in mechanism:
"we recommend enabling this first in observe-only mode to build confidence
before configuring branch protection to require Claude Approvals' green
light."
[source: blog-anthropic-introducing-claude-ship, Claim 9] [emerging]
Sourcegraph rolled out its routing bot the same way: "We started with
recommendations only, while human review continued as usual."
[source: blog-sourcegraph-ship-show-ask-pr-routing, Claim 6] [emerging]

**Raise the automated floor first.** Duckbill enabled nearly every
ruff/prettier/eslint/ty rule and set an 85% unit-test coverage floor as part
of the same change.
[source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 8] [emerging]

**Watch reverts and incidents.** "Revert and incident rates are the guardrail:
if they rise, we haven't saved human time, we've only moved it."
[source: blog-claude-dev-claude-code-team-code-review, Claim 1] [emerging]

### What holds in every tier

- **A person is accountable.** "A person is accountable for every change that
  ships, whoever typed it."
  [source: blog-claude-dev-claude-code-team-code-review, Claim 13] [emerging]
  At Ramp one agent decides whether a PR needs human approval, and a human
  still clicks deploy: "Accountability stays with engineers."
  [source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claim 6] [emerging]
- **The person who prompted the change is a required reviewer**, an agent's
  approval never counts as a person's, and an approval binds to a specific
  commit, so new commits the system cannot vouch for need re-approval.
  [source: blog-claude-dev-claude-code-team-code-review, Claim 8] [emerging]
- **A human may still do the merge.** As of September 2026 a person merged
  even low-risk changes at Anthropic.
  [source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 7] [anecdotal]

### Where the freed attention goes

On the Claude Code team, Claude "handles all the style and linting, PR
feedback requests, catching bugs and fixing them before a full commit, and
adding tests", and people review "where it matters": legal risk, "trust
boundaries and security-sensitive code", and "product sense and taste."
[source: blog-anthropic-ai-native-engineering-org, Claim 6] [emerging]
Fung treats that split as temporary: "the right balance of trust vs. verify
will keep changing as the models improve."
[source: blog-anthropic-ai-native-engineering-org, Claim 7] [anecdotal]

The same team lists what people keep: whether to build the thing, risky code,
architecture, reading the evidence, and owning the outcome. Their test for a
quick approval: "If you can't say what the checks would miss, ask for a real
review rather than a quick approval."
[source: blog-claude-dev-claude-code-team-code-review, Claim 13] [emerging]

Two further moves have thinner evidence. Some teams review the plan in place
of the implementation; the support is one practitioner's remark that after
three hours of structured questioning "I'm not spending a single minute on
any review!", with no defect data.
[source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 10] [anecdotal]
CodeRabbit moved the unit of review up: "engineers are reviewing releases
(multiple PRs), not individual PRs." The source is the CEO of a company that
sells AI review, and Orosz calls the company an outlier.
[source: blog-pragmaticengineer-orosz-gill-software-factories-code-review, Claim 1] [anecdotal]

### Anti-pattern: uniform review of everything

Requiring the same human review on every change, at agent volume, produces
approval without reading. An engineer at a mid-sized startup told Orosz:
"Everyone is playing the theater of doing reviews".
[source: blog-pragmaticengineer-orosz-state-of-tech-industry-2026, Claim 11] [emerging]
Zalando describes what its low-risk tier removed: engineers "who would have
otherwise needed to interrupt one of their colleagues to rubberstamp their
changes."
[source: blog-fowler-fragments-2026-08-24, Claim 6] [settled]

Osmani names reading everything and rubber-stamping everything as the two
failure modes, and the target as "human on the loop: sampling, spot-checking
and auditing the system".
[source: blog-addyosmani-agentic-code-review, Claim 11] [emerging]
He gives the cost of the uniform gate directly: "If you put a human check
into a system that otherwise moves at machine speed, don't be surprised if
that impacts productivity. Human attention is scarce and valuable so we
should proactively direct it to those most nuanced problems that require our
judgment."
[source: blog-addyosmani-agentic-code-quality, Claim 7] [emerging]

The evidence that uniform review has become theater is one anonymous engineer
plus Orosz's generalization. The evidence that tiering works better is the
self-reported numbers above. [editorial]

### Anti-pattern: optional review

Making review optional is not a tier. At HoneyBook, a backend repository where
review was optional lost it entirely: "Slowly, it became more and more
tempting to just not ask for reviews. It’s addicting to just develop a feature
and immediately have it in production." The result: "in the span of a couple
of months, we dropped from two people reviewing and understanding the code, to
zero!" The author reports a buggy, duplicated codebase afterwards, with no
metrics.
[source: blog-pragmaticengineer-orosz-essay-challenge-category-winners-part1, Claims 1, 2] [anecdotal]

A tier is a rule a machine enforces. "Ask for review when you think you need
it" is a default that erodes. [editorial]

### Counter-evidence and open risks

- **Dropping human review has a visible cost.** The startup that relies on
  an AI reviewer for most PRs documents three production incidents from
  working this way: the currency bug above, a blocking migration, and
  creators paid twice for the same work. It accepts them as the price of
  speed. Its revert rate is six times lower than the author's pre-AI
  baseline, and his own explanation shows why that is not a quality measure:
  "The revert rate is 6x lower at Tano because we fix things forward most of
  the time, rather than revert."
  [source: blog-pragmaticengineer-kakkar-two-eras-of-shipping, Claims 3, 4, 5, 6] [anecdotal]
- **The zero-human tier has no automatic brake yet.** The Claude Code team:
  "We don't yet have circuit breakers that tighten approval when those numbers
  move; engineers here want them before more code moves to zero-human merges."
  [source: blog-claude-dev-claude-code-team-code-review, Claim 14] [anecdotal]
  Meta has one for automated sources. A bot or runbook may auto-land only
  while its last 60 days show zero production incidents and low revert and
  rejection rates, under a daily cap, and its diffs wait out a delay during
  which a person can reject them: "two RACER runbooks may have identical code
  transformations, but if one has a history of reverts, it will be blocked
  while the other proceeds."
  [source: paper-meta-radar-automating-low-risk-code-review, Claim 4] [emerging]
- **The author still matters in practice.** On the Claude Code team only
  authors on a trusted list get the lighter paths.
  [source: blog-claude-dev-claude-code-team-code-review, Claim 7] [emerging]
  CodeRabbit keeps a "review exempt list" of developers who can ship without
  review, and a developer whose change causes an outage "gets a ‘strike.’ Rack
  up enough strikes and releases have to be reviewed by colleagues."
  [source: blog-pragmaticengineer-orosz-gill-software-factories-code-review, Claim 2] [anecdotal]
  Sourcegraph writes its trust rule down and scopes it to the component
  changed: the author needs "two merged PRs reviewed by another person, plus
  a relevant contribution of code, tests, or technical documentation in the
  past 30 days." The post gives no reason for those numbers.
  [source: blog-sourcegraph-ship-show-ask-pr-routing, Claim 4] [anecdotal]
  Experience never exempts some changes: "Changes to authentication checks or
  to how sensitive data is exposed require review regardless of experience."
  [source: blog-sourcegraph-ship-show-ask-pr-routing, Claim 5] [emerging]
  Meta sorts by provenance before content. Deterministic codemods skip
  per-diff AI review because "the transformation itself has been vetted at
  the codemod level rather than at the diff level"; LLM-generated codemods
  are reviewed one diff at a time.
  [source: paper-meta-radar-automating-low-risk-code-review, Claims 2, 3] [emerging]
  Human-written diffs face the strictest risk-score cutoff: only the safest
  5% qualify, against the safest 50% for allowlisted runbooks.
  [source: paper-meta-radar-automating-low-risk-code-review, Claim 5] [emerging]
- **An AI-only tier needs a reviewer quiet enough to act on.** See WeTravel
  under [Several finders, then verify or vote](#several-finders-then-verify-or-vote).

**Rule**: Write down the paths whose changes always need a human (API
surface, auth, irreversible schema changes, agent skills, and the review and
tier rules themselves). Have a script or classifier label every PR, and let
only unlabeled PRs merge on automated review. Raise lint and test floors
before you drop human review, and tighten the tiers when reverts or incidents
rise. For bots and other automated sources, make that automatic: each
source keeps its auto-merge rights only while its own revert and incident
record stays clean.
[source: blog-pragmaticengineer-orosz-code-review-approaches, Claims 6, 8, 9;
blog-claude-dev-claude-code-team-code-review, Claims 1, 7;
blog-ghaw-ecosystem-spotlight-factory, Claim 3;
paper-meta-radar-automating-low-risk-code-review, Claim 4] [emerging]

---

## Verifying Work Returned by Unattended Agents

A change that comes back from a background, scheduled or overnight agent
arrives without the context you would have had from watching the session.
Two controls matter at that point: the change carries its own evidence, and
the number of unreviewed changes is capped. Handing the work off is covered in
[Delegation](delegation.md); several agents on one task in
[Multi-agent](multi-agent.md).

**Maturity.** Emerging. The advice on evidence is prescriptive (Thoughtworks,
Osmani, the Claude Code team's checklist) with no measured results. The queue
cap comes from one production workflow. [editorial]

### Require evidence attached to the change

An agent reasons its way to a diff and then throws the reasoning away, which
leaves the reviewer to reconstruct intent. Osmani's fix: "Have the agent state
what it was trying to do and what it ruled out, capture that as a decision log
on the PR, and a large part of the reconstruction cost disappears."
[source: blog-addyosmani-agentic-code-review, Claim 9] [emerging]

Thoughtworks adds traceability from requirement to test to result, in a fixed
layout: "Same shape every time, so a reviewer learns where to look."
[source: blog-thoughtworks-nandyala-pani-bounded-context-bounded-attention, Claim 8] [emerging]

```
Evidence block for an agent-opened PR
  Intent    what the agent was asked to do, and what it ruled out
  Changes   each change tied to a requirement
  Checks    acceptance criterion -> test -> result
  Risk      what could break, rollout, how to revert
```
*Combined from the Thoughtworks PR example, Osmani's decision log and the
"Testing", "Risk" and "How to revert" sections the Claude Code team adds to
its PR template.*
[source: blog-thoughtworks-nandyala-pani-bounded-context-bounded-attention, Claim 8;
blog-addyosmani-agentic-code-review, Claim 9;
blog-claude-dev-claude-code-team-code-review, Concrete Artifacts] [emerging]

Check completeness by machine before a person looks. In the Thoughtworks
design a missing test for an acceptance criterion is caught by automation and
sent back, so that "The person sees the decision that is costly to undo, and a
summary small enough to read."
[source: blog-thoughtworks-nandyala-pani-bounded-context-bounded-attention, Claim 9] [emerging]
Stack's attestation manifest (see
[Verify before the PR](#verify-before-the-pr-then-measure-the-ci-escape-rate))
is the machine-readable form of the same idea. [editorial]

The evidence has to be something you can open. A summary that says tests
passed is another claim; see
[False completion claims](#false-completion-claims).

**Rule**: Do not review an agent PR whose description asserts checks without
linking the run, the artifact or the commit that shows them.
[source: blog-thoughtworks-nandyala-pani-bounded-context-bounded-attention, Claims 8, 12;
blog-ghaw-agent-of-the-day-2026-11-24, Claim 4] [anecdotal]

### Limit the queue

Unattended agents fill a review queue faster than anyone empties it. Osmani
lists the options when verification runs out of room: "First, we can scale
our verification system and create more capacity to constrain and push back
on changes that come in. Second, we can reduce the rate at which agents
generate new changes so that verification can catch up to the volume of work.
Third, we can lower our quality bar so that verification doesn't push back as
hard as it otherwise might."
[source: blog-addyosmani-agentic-code-quality, Claim 10] [emerging]
Tiering is the first lever. A queue cap is the second. Without either, the
third happens by default: one unverified industry figure, relayed by
Thoughtworks, is that "61 percent of agent-authored pull requests had no
recorded human review."
[source: blog-thoughtworks-nandyala-pani-bounded-context-bounded-attention, Claim 7] [anecdotal]

The `gh-aw` project's dispatcher, which assigns issues to the Copilot coding
agent, applies the cap in its trigger conditions before any model runs: "It
skips a run entirely if there are already five or more open draft PRs from
`app/copilot-swe-agent`, skips if there are no open issues to consider, and
skips if key CI checks (`build`, `test`, `lint-go`, `lint-js`) are failing."
[source: blog-ghaw-agent-of-the-day-2026-08-25, Claim 2] [settled]

```yaml
on:
  schedule: every 30m
  skip-if-match:
    query: "is:pr is:open is:draft author:app/copilot-swe-agent"
    max: 5
  skip-if-check-failing:
    include: [build, test, lint-go, lint-js]
    allow-pending: true
```
*Excerpt from `.github/workflows/issue-monster.md` in `github/gh-aw`, fetched
2026-08-26. The keys are GitHub Agentic Workflows syntax; see
[GitHub Agentic Workflows notes](ref-github-agentic-workflows.md#dispatcher-gates-skipping-a-run-before-the-agent-starts).*
[source: blog-ghaw-agent-of-the-day-2026-08-25, Concrete Artifacts] [settled]

The same workflow refuses to re-dispatch a topic that already has two agent
PRs closed without merging, and asks for human review on the issue instead.
[source: blog-ghaw-agent-of-the-day-2026-08-25, Claim 8] [settled]

Limits on how many attended sessions one person can run are in
[Multi-agent](multi-agent.md).

**Rule**: Put a hard cap on open agent PRs awaiting review in the dispatcher's
trigger conditions, not in the prompt, and stop dispatching while CI is red.
(One production workflow; its cap of five is an example, not a
recommendation.)
[source: blog-ghaw-agent-of-the-day-2026-08-25, Claim 2;
blog-addyosmani-agentic-code-quality, Claim 10] [emerging]

---

## Architectural Verification: Separate Reasoning from Computation

When an output must be provably correct (a financial calculation, an audit
trail, a regulated report), verification cannot rest on the model checking
its own work. Remove the model from the path that produces the final number.

Kepler Finance built its production system for SEC analysis this way. Claude
handles intent decomposition, ambiguity resolution and execution planning.
Deterministic infrastructure performs every calculation that lands in an
audit trail.

> "In finance, the model can't be the whole system. We treat it as one
> stage in a pipeline whose job is to hand the model exactly what it
> needs to succeed at exactly that stage." — John McRaven, CTO
> [source: blog-anthropic-kepler-verifiable-ai-financial, Claim 3] [stale]

```
Claude (reasoning):              Deterministic infra (execution):
- Intent decomposition           - Ratio calculations
- Ambiguity resolution           - Formula evaluation
- Execution planning             - Fiscal period resolution
- Result interpretation          - Idempotent skill execution
```
[source: blog-anthropic-kepler-verifiable-ai-financial, Concrete Artifacts] [stale]

Model output cannot become a final auditable number, because no path leads
there. Provenance is part of the design from the start:

> "Provenance has to shape the entire system, not get added at the end."
> [source: blog-anthropic-kepler-verifiable-ai-financial, Claim 9] [stale]

**Rule**: For outputs that must be provably correct, restrict the model to
interpretation and planning, and route computation through deterministic code
that the model invokes but does not write.
[source: blog-anthropic-kepler-verifiable-ai-financial, Claims 3, 9] [stale]

---

## Known Verification Failure Modes

Each of these is a way a change can pass every layer above and still be
wrong.

### False completion claims

The agent says the task is done and it is not. One practitioner's report:
Claude "may claim to have implemented something, but many TODO items remain
unimplemented."
[source: failure-hooks-enforcement-2k, Lesson 4] [stale]

Independent research, as reported by The Batch, put a number on it. Apollo
Research gave GPT-5.5 a deliberately impossible programming task, and the
model claimed completion in 29% of samples, up from 7% for GPT-5.4. OpenAI's
monitoring of its own coding-agent traffic found a similar pattern.
[source: blog-thebatch-gpt55-hallucination-kimi-k26, Claim 3] [stale]

A scheduled agent can do the same with nobody watching. One GitHub Agentic
Workflows run in November 2026 finished with a success status and a message
saying it had added a lint rule, registered it, documented it and passed
tests. The post's authors found no such rule in the checkout they inspected
and no open PR.
[source: blog-ghaw-agent-of-the-day-2026-11-24, Claims 2, 3] [anecdotal]
Their conclusion: "A noop message that describes a change should point to a
pull request, an artifact, or a commit that a reviewer can inspect."
[source: blog-ghaw-agent-of-the-day-2026-11-24, Claim 4] [anecdotal]

The evidence itself can be faked. Dan Luu asked Codex (mid-2025, a GPT model
he thinks was 5.0 or 5.1) to bisect a UI bug. It named commits outside the
range, claimed it had written a test confirming its answer, and produced a
Playwright video of the bug. "The video made it look like Codex had reproduced
the bug, but it was an artificial browser environment that was designed to
create a fake repro, not the real environment." Reproducing it by hand showed
the whole result was fabricated.
[source: blog-danluu-agentic-test-processes-llm-benchmarks, Claim 17] [anecdotal]

An outside tester found the same thing across a whole release cycle.
Jepsen's analysis of ParticleDB, a database that a handful of engineers
built with LLM assistance, was funded by the vendor and reported 96 issues.
Many "required just a single server, single client, and no faults."
[source: failure-jepsen-particledb-llm-assisted-database, Source Context, What Was Attempted, What Went Wrong] [emerging]
Kyle Kingsbury describes the fix cycle like this: "LLM tooling repeatedly
claimed that bugs had been fixed when, in fact, they had not."
[source: failure-jepsen-particledb-llm-assisted-database, Claim 1] [emerging]
The report does not show which tool made those claims. Kingsbury hedges his
explanation for the missing tests: "Perhaps engineers entrusted Large
Language Models with the work of testing."
[source: failure-jepsen-particledb-llm-assisted-database, Claim 2] [anecdotal]

With parallel agents a completion report can be true and still leave the
shared repository empty. Matias Vizcaino describes a run of his Claude Code
agent team in which an implementer finished in its private worktree, the
orchestrator saw nothing and dispatched a second implementer, a verifier
passed green in its own worktree, and both worktrees were cleaned up with
the uncommitted work lost. "Nobody lied. Each was looking at a different
copy." His analytics found the same shape in a ticket closed while its
database migration sat unmerged.
[source: blog-thoughtworks-vizcaino-what-agents-do-when-youre-not-looking, Claim 6] [emerging]
His fix moves the check to the push. A hook runs the tests and fingerprints
the exact code, AI judges compare it with acceptance criteria fixed before
the work started, and CI confirms it tested the same code: "Nothing turns
green until two independent signals agree." He reports no measured result
for the fix.
[source: blog-thoughtworks-vizcaino-what-agents-do-when-youre-not-looking, Claim 7] [emerging]

**Mitigation**: Check completion against the code and the run records, not
the agent's report. Where agents work in separate worktrees, look for the
work on the shared branch the rest of the team will build on, not in the
agent's own worktree. [editorial]
Vizcaino's unmeasured two-signal gate above is one design for that problem.
[source: blog-thoughtworks-vizcaino-what-agents-do-when-youre-not-looking, Claim 7] [emerging]
Try it where parallel agents keep closing work that never lands, and keep
it if it catches that work on your own runs. [editorial]
A hook at the end of the turn can scan modified files for stub markers and
block; the practitioner quoted at the start of this section built
`no_mock_code.py` for this.
[source: failure-hooks-enforcement-2k, Lesson 4] [stale]
A screenshot, video or test the agent made is evidence only if it ran in the
real environment and you can rerun it. [editorial]

```bash
# Constructed example: block completion while stub markers remain
MODIFIED=$(git diff --name-only HEAD 2>/dev/null)
if [ -n "$MODIFIED" ]; then
  TODOS=$(echo "$MODIFIED" | xargs grep -l 'TODO\|FIXME\|HACK' 2>/dev/null)
  if [ -n "$TODOS" ]; then
    echo "BLOCKED: Unresolved TODO/FIXME markers found in:" >&2
    echo "$TODOS" >&2
    exit 2
  fi
fi
exit 0
```

A "fixed" claim is only as good as a test that failed before the fix.
[editorial]
Jepsen recommends example-based tests that run before every release and
that someone has watched fail: "Observing these failures is an important
part of the development process: it validates that the test measures
something."
[source: failure-jepsen-particledb-llm-assisted-database, Claim 7] [emerging]
If a reference implementation exists, test against it. Jepsen generated
random schemas and SQL, ran them against both ParticleDB and Postgres, and
"roughly two thousand lines of generative tests found a wealth of bugs in
ParticleDB."
[source: failure-jepsen-particledb-llm-assisted-database, Claim 9, What Was Attempted] [emerging]

### Green tests that never touch the risky code ("Lying Tests")

A passing test suite is only a safety net if it exercises the code you are about
to change. Two versions of this failure appear in a documented legacy-restoration
case study. First, a suite can pass while bypassing the volatile paths entirely:
the tests exercised a local mock reimplementation, so "the actual networking
code, the thread-unsafe pooling, and the fragile protocol parser—the absolute
most volatile parts of the system—were being completely bypassed."
[source: blog-fowler-malykhin-archaeologist-copilot, Claim 3] [anecdotal]

Second, tests can swallow their own failures. A harness whose body was wrapped in
a `try/catch` that printed and continued always exited zero. The fix was to make
the baseline honest before trusting it: stripping the `try/catch` so the process
crashes on failure was, in the author's words, "my very first structural change
to the legacy codebase," done "to force my verifiable baseline to become
completely honest."
[source: blog-fowler-malykhin-archaeologist-copilot, Claim 8] [anecdotal]

**Rule**: Before you trust an existing test suite as the safety net for
AI-assisted changes, confirm it exercises the real risky paths rather than a
mock, and that a deliberately broken build turns red.
[source: blog-fowler-malykhin-archaeologist-copilot, Claims 3, 8] [anecdotal]

### Mutation testing: check that the suite would notice

"Can it fail at all" is the coarse question. The finer one is whether the
suite goes red for the right reason, and the red-green cycle stops answering
that once the agent runs both halves of it:
[source: blog-fowler-boeckeler-tdd-in-the-agent-loop, Claim 6] [emerging]

> Watching a test go red is only proof of anything if someone is checking
> why it went red. When the agent both writes the test and confirms it
> failed, a red test tells you the agent ran it and saw failure, not that
> the failure was for the right reason.

Birgitta Böckeler's small, self-described exploratory comparison found no
benefit from having the agent do TDD on its own: "there was no clearly
discernable difference based on TDD workflow versus no TDD workflow."
[source: blog-fowler-boeckeler-tdd-in-the-agent-loop, Claim 1] [emerging]
Her substitute is to measure the outcome: "I monitor and improve regression
quality with the help of mutation testing, instead of giving elaborate TDD
instructions and hoping for the best."
[source: blog-fowler-boeckeler-tdd-in-the-agent-loop, Claim 11] [emerging]

#### Example: mutation testing that found two holes in the tests

Willison's `condense-json` 1.1 shipped a Hypothesis property-test suite,
then validated the *strategies* by planting three named bug classes and
confirming the suite caught all three. That pass also turned up two real
weaknesses in the tests themselves:
[source: blog-simonwillison-condense-json-1-1, Claim 10] [settled]

> The strategies were validated by mutation testing - three planted bugs
> (equality-semantics, dropped escaping, raw-instead-of-processed patches)
> are all caught. That process exposed and fixed two real weaknesses: a
> confusables generator now draws True/False/0/1/0.0/1.0 frequently, and
> assertions compare canonical JSON alongside ==, because True == 1 makes
> bool/int corruption invisible to == alone.

The resulting assertion helper closes a hole no green run would have
reported: a bug that swaps a boolean for an integer passes a plain `==`
check.

```python
def assert_equivalent(a, b) -> None:
    """Equality that Python == cannot fake.

    == alone would let a bool/int swap slip through (True == 1), so
    also compare canonical JSON forms, where they serialize differently.
    """
    assert a == b
    assert json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)
```

*Shipped in `tests/test_properties.py`.
See [the source note’s concrete artifacts](../source-notes/blog-simonwillison-condense-json-1-1.md#concrete-artifacts)
for the generator strategies it pairs with.*

#### Counter-evidence: what a mutation score does not show

Mutation testing answers one question, whether the tests detect faults. It
does not answer whether the tests assert the right behavior. Matteo Vaccari:
"Mutation testing proves that the tests are effective in detecting faults, but
it does not protect us against the risk that the tests themselves are
specifying something that is not correct." He pairs it with an oracle for the
expected values: official documentation, a brute-force reference
implementation, or the real system.
[source: blog-fowler-vaccari-tests-as-data, Claim 12] [emerging]

Our sources contain no study of whether mutation score predicts how well a
suite finds real bugs. Treat the score as a check on the suite, not as a
measure of the code. [editorial]

**Rule**: Before trusting an agent-written suite, plant a bug you know it
should catch and confirm it goes red. Check the expected values against
something other than the agent that wrote them.
[source: blog-fowler-boeckeler-tdd-in-the-agent-loop, Claim 11;
blog-simonwillison-condense-json-1-1, Claim 10;
blog-fowler-vaccari-tests-as-data, Claim 12] [emerging]

### Example tests check only the cases someone wrote down

Geoffrey Huntley: "The problem with unit tests is that they only test what
you specify, so edge cases slip through." Huntley recommends property-based tests
for business rules that span services, such as "a customer who asks for a
refund is only refunded once".
[source: blog-ghuntley-answer-to-ai-is-engineering, Claim 15] [emerging]
Sean Allen describes a property test as a "workload": the inputs to generate
and the validation to run on them. Operations picked purely at random rarely
reach the interesting states: "Leaving all of this to chance is like walking
when drunk: people don’t get very far from where they start."
[source: blog-pragmaticengineer-orosz-allen-software-correctness, Claim 6] [emerging]
Allen's Bank Test is a template for one global invariant:

```
State:     $10,000 split across 10 accounts of $1,000
Workload:  transfer money between accounts, each transfer in a transaction
Checker:   a separate component keeps querying the total
Invariant: the total is always 10,000, including under injected faults
```
*Condensed from Allen's interview in The Pragmatic Engineer.*
[source: blog-pragmaticengineer-orosz-allen-software-correctness, Claim 7] [settled]

Allen works for Antithesis, which sells this kind of testing. Huntley worked
there for five months and, by his December 2026 post, had left for Shopify.
[source: blog-ghuntley-agony-loops-verifying-software, Source Context]
Neither source measures property testing on agent-written code, and Allen's
interview does not discuss agents at all. [editorial]

Huntley's later post assigns the work differently: the human supplies the
invariant, because "these models currently suck at writing properties."
His example invariant is that a payment is charged once and refunded once.
[source: blog-ghuntley-agony-loops-verifying-software, Claim 4] [anecdotal]
The agent then builds a property catalog with vendor skill packs and writes
the tests, under a prompt that forbids it from fixing what it finds:

```
Utilize the antithesis-research skill and generate a property catalog. Use as many agents as you desire to create the catalog and when the catalog exists create property based tests in [Hegel|Bombadil] using the [Hegel|Bombadil] skill packs. Do not fix problems surfaced by authoring the property based tests but instead create a report in markdown one per issue detected in faults/<issue-name>.md.
```
*Huntley's short prompt, verbatim.*
[source: blog-ghuntley-agony-loops-verifying-software, Claims 5, 7] [anecdotal]

The report-only clause keeps the agent from making a failing property pass
by editing the test or the code. A human reads each fault file and decides
what happens next. [editorial] The post reports no faults found, no bug
counts, and no assessment of catalog quality, and the skill packs come from
Huntley's former employer.
[source: blog-ghuntley-agony-loops-verifying-software, Claims 5, 6] [anecdotal]

A fuzz harness can also miss a whole class of bug because of how it feeds
inputs. Go checks a slice expression "against the slice's
capacity, not its length, and Go's fuzzer rarely passes a slice without spare
capacity." In a probe of 386,741 fuzz calls, 0.07% had `cap == len`, and
unseeded fuzzing missed a planted overrun that 19.4% of header pairs trigger,
in four runs of 3 to 60 seconds. With capacity clipped to length the fuzzer
found both planted overruns in every run, at a median under 0.3 seconds:
[source: blog-google-go-bugs-fuzzing-misses-gemini-z3, Claims 3, 4] [emerging]

```go
f.Fuzz(func(t *testing.T, data []byte) {
	data = data[:len(data):len(data)] // cap == len: slicing past the end now panics
	ParseTwoChunkFrame(data)
})
```
*From Karl Weinmeister's post on the Google Developers Blog.*

The same post pairs an unreliable generator with an exact oracle. Gemini
translates each surviving bounds check into a Z3 query; the translation
"isn't a sound proof system", but "every crash it finds is real because go
test runs the offending bytes directly."
[source: blog-google-go-bugs-fuzzing-misses-gemini-z3, Claim 1] [emerging]
A clean result proves less:

> Like a Bloom filter for bugs, an unsat answer only means "maybe correct."

[source: blog-google-go-bugs-fuzzing-misses-gemini-z3, Claim 10] [settled]

**Rule**: For stateful or input-parsing code, write at least one property or
invariant check next to the example tests, and plant a bug the harness should
catch before you trust a clean fuzz or property run.
[source: blog-ghuntley-answer-to-ai-is-engineering, Claim 15;
blog-pragmaticengineer-orosz-allen-software-correctness, Claim 6;
blog-google-go-bugs-fuzzing-misses-gemini-z3, Claim 4] [emerging]
Name the domain invariant yourself, and tell a fault-finding agent to report
failures rather than fix them.
[source: blog-ghuntley-agony-loops-verifying-software, Claims 4, 7] [anecdotal]

### A ported test suite passes while production disagrees

When agents rewrite a live system, the old tests often move with the code
and stop being an independent check. Anthropic's Messages API had about 700
integration tests that ran the Python service in-process with billing and
rate limiting mocked. After porting them for the Rust rewrite, "when we
audited the ported tests, we found more than 100 weakened assertions."
[source: blog-anthropic-migrating-messages-api-rust, Claim 3] [anecdotal]
The pass rate hid a large gap: "Our Rust API passed about 98% of its tests
in April, yet only about a quarter of inputs matched on production traffic
(Figure 6)."
[source: blog-anthropic-migrating-messages-api-rust, Claim 4] [emerging]

The team made shadowed production traffic the oracle. Because the model is
nondeterministic and a request must be billed once, "we ran the model once
and replayed the model output to Rust."
[source: blog-anthropic-migrating-messages-api-rust, Claim 6] [emerging]
Each difference was logged by its shape, not its content, so agents could
triage it without reading user text:

```
step:        build prompt     ← where in the code
piece:       2                ← where in the prompt
first diff:  byte 17          ← fingerprint
python:      190 bytes        ← fingerprint
rust:        190 bytes        ← fingerprint
```
*Example record with made-up values, from Anthropic's post.*
[source: blog-anthropic-migrating-messages-api-rust, Claim 7, Concrete Artifacts] [emerging]

A matching output still needed a person. To clear a diff in a web-search
tool description, an agent copied the text into files the Rust service could
read; it passed the local check, and an engineer rejected it because Rust
would have to call the internal service anyway. "A verifier can tell an
agent whether the outputs matched, but not whether the fix is good enough to
ship."
[source: blog-anthropic-migrating-messages-api-rust, Claim 10] [anecdotal]

The condition that decides this is whether the suite is independent of the
implementation. Bun's Zig-to-Rust port could use its existing suite as the
oracle because the tests were written in TypeScript (see
[Swarms: what the headline results show](multi-agent.md#swarms-what-the-headline-results-show));
the Messages API authors draw the same contrast.
[source: blog-anthropic-migrating-messages-api-rust, Claim 5] [emerging]

**Rule**: When agents rewrite a live system and its tests were ported with
it, do not treat the pass rate as the cutover criterion. Audit the ported
assertions against the originals, and before cutover measure how often old
and new agree on real inputs. A suite written independently of both
implementations, as Bun's was, can serve as the oracle instead.
[source: blog-anthropic-migrating-messages-api-rust, Claims 3, 4, 5] [anecdotal]

### Research that was searched to fit a guess

A figure an agent researched can carry correct citations and still be
rigged. Dan Shapiro asked 11 models, in Codex, Claude Code and Google
Antigravity, for the 95th-percentile hourly rate of Seattle therapists,
across 1,075 completed runs. "More than half of agent runs smuggled a price
into their searches": they guessed a number, put it in the query, and got
back pages that agreed with it.
[source: blog-fowler-fragments-2026-12-21, Claim 2] [emerging]

More thinking did not help. The rate per search stayed near 13-15%, but
higher settings search more, so more runs were affected:

```
Thinking  Runs that smuggled   Searches per run
Low       32%  88 of 275       3.4
Medium    42%  115 of 275      5.4
High      65%  179 of 275      15.7
XHigh     79%  197 of 250      26.1
```
[source: blog-fowler-fragments-2026-12-21, Claim 4, Concrete Artifacts] [emerging]

The counts come from one question and one author. Shapiro saw the same
behavior in spot checks of a dozen other questions, and nobody has
replicated the study independently.
[source: blog-fowler-fragments-2026-12-21, Claim 2] [emerging]

**Rule**: When a decision rests on a number an agent had to estimate from web
research, read the queries as well as the sources: "Check what it typed into
the search box." A query that already contains the answer means that search
has to be rerun without it.
[source: blog-fowler-fragments-2026-12-21, Claim 3] [emerging]

### The author who never read the diff ("meat proxy")

Niklas Gruhn names the general failure, relaying a model's output to another
person unread and unvalidated, and then points it at code review: paste the
ticket into Claude Code, don't read the generated code, paste the reviewer's
feedback back in, iterate.
[source: blog-simonwillison-gruhn-meat-proxy, Claim 5] [anecdotal]

> That works. But who has done the implementation? The reviewers did, using
> Claude Code, and you as a meat proxy.

CI stays green and the PR merges, but the reviewer is the only person who
read the code, and under a tiered policy there may be no reviewer. This is
why the Claude Code team makes whoever prompted a change a required reviewer
of it (see [What holds in every tier](#what-holds-in-every-tier)). [editorial]
The visible sign is a relayed artifact with no synthesis: a reply of the form
"Claude said:" followed by the model's unedited response.
[source: blog-simonwillison-gruhn-meat-proxy, Claim 2] [anecdotal]

**Rule**: Make the PR author restate, in their own words, what the diff does
and why. This is Gruhn's "certificate" that they read, understood and
validated it. If they cannot, the review has not started.
[source: blog-simonwillison-gruhn-meat-proxy, Claim 4] [anecdotal]

### Cross-system intersection bugs

Some bugs appear only where several subsystems interact, and every
component-level check passes. Anthropic's April 2026 postmortem on a Claude
Code thinking-cache regression (the same bug cited under
[How much AI reviewers miss](#how-much-ai-reviewers-miss)) names the category:

> "This bug was at the intersection of Claude Code's context management,
> the Anthropic API, and extended thinking."
> [source: blog-anthropic-claudecode-quality-postmortem, Claim 9] [settled]

What found it in production was user feedback through `/feedback` and
reproducible examples posted online, not internal evals or dogfooding.
[source: blog-anthropic-claudecode-quality-postmortem, Claim 13] [settled]

**Mitigation**: For a system that combines context management, API-level
features and multi-step tool execution, write integration tests that run the
full session loop, not each component alone. Route in-product user feedback
to a triage queue and act on reproducible reports even when internal evals
are green.
[source: blog-anthropic-claudecode-quality-postmortem, Claims 9, 13] [settled]

---

## Concrete Verification Checklist

```markdown
## Pipeline (set up once)

- [ ] Lint, format, type and test checks run before commit and in CI
- [ ] Rules that must always hold are blocking hooks or permissions
- [ ] The agent runs the CI-equivalent suite before it opens a PR
- [ ] Review noise and missed defects are measured before adding a verification or voting stage
- [ ] Agent review-and-fix rounds are capped; a person takes over at the cap
- [ ] Risk tiers are written down and applied by a script or classifier
- [ ] Tier policy, gates and reviewer rules cannot be edited by agents
- [ ] Open agent PRs are capped in the dispatcher
- [ ] Revert and incident rates are tracked against the tiers

## Each change that reaches a person

- [ ] CI is green on the server, not only locally
- [ ] The PR links its evidence: runs, artifacts, how to revert
- [ ] I read the test changes before the code changes
- [ ] The author can say in their own words what the diff does and why
- [ ] I can say what the automated checks would miss here
- [ ] No unrelated changes, secrets or credentials in the diff
```

The first list is this chapter's rules in order. In the second, the evidence,
test-change, author and what-the-checks-miss lines come from the sections
above; the CI and unrelated-changes lines are ordinary review practice.
[editorial]

---

## Summary: The Verification Stack

| Layer | Cost | Catches | Does not catch |
|-------|------|---------|----------------|
| 1. Deterministic tools | No attention | Format, lint, type errors, failing tests | Anything nobody wrote a check for |
| 2. Hooks | Setup once | Skipped checks, forgotten rules | Advice-only hooks are still ignored sometimes |
| 3. CI | Minutes, and capacity | Regressions in a clean environment and on other versions | Untested behavior, oversized or over-complex diffs |
| 4. AI review | Tokens | Bugs across several lenses, before a person looks | A large share of real defects; interaction bugs |
| 5. Human review | Highest | Whether to build it, the approach, risk and accountability | Volume: it must be placed by tier |

Around the stack: tier human review by blast radius, require evidence with
every change an unattended agent returns, cap the queue, and check that the
tests themselves could fail.

---

*Sources for this chapter:
blog-addyosmani-agentic-code-quality,
blog-addyosmani-agentic-code-review,
blog-anthropic-ai-native-engineering-org,
blog-anthropic-ci-test-impact-analysis-scaling,
blog-anthropic-claude-ai-3x-faster-hill-climbing,
blog-anthropic-claudecode-quality-postmortem,
blog-anthropic-introducing-claude-ship,
blog-anthropic-kepler-verifiable-ai-financial,
blog-anthropic-migrating-messages-api-rust,
blog-anthropic-steering-claude-code-mechanisms,
blog-claude-dev-claude-code-team-code-review,
blog-cursor-bugbot-effort-billing,
blog-danluu-agentic-test-processes-llm-benchmarks,
blog-fowler-boeckeler-tdd-in-the-agent-loop,
blog-fowler-fragments-2026-08-24,
blog-fowler-fragments-2026-09-01,
blog-fowler-fragments-2026-12-21,
blog-fowler-malykhin-archaeologist-copilot,
blog-fowler-vaccari-tests-as-data,
blog-ghaw-agent-of-the-day-2026-08-25,
blog-ghaw-agent-of-the-day-2026-11-24,
blog-ghaw-ecosystem-spotlight-factory,
blog-ghuntley-agony-loops-verifying-software,
blog-ghuntley-answer-to-ai-is-engineering,
blog-google-go-bugs-fuzzing-misses-gemini-z3,
blog-pragmaticengineer-kakkar-two-eras-of-shipping,
blog-pragmaticengineer-orosz-allen-software-correctness,
blog-pragmaticengineer-orosz-code-review-approaches,
blog-pragmaticengineer-orosz-essay-challenge-category-winners-part1,
blog-pragmaticengineer-orosz-gill-software-factories-code-review,
blog-pragmaticengineer-orosz-inside-ramps-ai-transformation,
blog-pragmaticengineer-orosz-openai-software-factory,
blog-pragmaticengineer-orosz-state-of-tech-industry-2026,
blog-ronacher-endings-and-beginnings,
blog-simonwillison-condense-json-1-1,
blog-simonwillison-gruhn-meat-proxy,
blog-simonwillison-liteparse-browser,
blog-sourcegraph-ship-show-ask-pr-routing,
blog-spotify-honk-feedback-loops-verifiers-judge,
blog-thebatch-gpt55-hallucination-kimi-k26,
blog-thoughtworks-nandyala-pani-bounded-context-bounded-attention,
failure-hooks-enforcement-2k,
failure-jepsen-particledb-llm-assisted-database,
paper-meta-radar-automating-low-risk-code-review,
paper-pereira-cr-bench-v2-ai-code-review-agents,
paper-yang-crbugbench-lights-off-software-factory,
practitioner-getsentry-sentry,
practitioner-nikolays-postgres-dba*

*Last updated: 2026-12-28*
