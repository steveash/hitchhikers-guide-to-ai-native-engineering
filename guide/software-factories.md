# Software Factories, Lit and Dark

> A software factory is the system around the agents, not the agents: a
> queue of specified work, harnessed agent loops, automated checks, a review
> gate, and production signals feeding back in. A "dark" factory ships code
> no human reads. Decide lit or dark one loop at a time: a loop may run dark
> only when its check is cheap, fast, and hard to fake. As of December 2026
> the evidence supports lit factories with a review gate tiered by risk.
> Dark factories for product code rest on self-reports with no outcome data,
> and the corpus holds two first-hand accounts of dark runs that were
> abandoned.

---

## What a Factory Is

A factory is defined by what surrounds the agents. The most compact
definition in the corpus is Osmani's:

> "A software factory is many harnessed loops running at once, fed by a queue
> of work and drained through a review gate into production, with humans
> owning the whole thing from above."

He stacks three terms. A loop is one agent repeating gather, act, check. A
harness is the sandbox, tools, memory and gates around one loop. A factory is
many harnessed loops feeding one review gate. This is a naming scheme, not a
measurement, and Osmani presents it as his reading of a conference talk by
Dex Horthy of HumanLayer.
[source: blog-addyosmani-software-factories-light-dark, Claim 1] [emerging]

This chapter uses five parts: a work queue, harnessed loops, automated
checks, a review gate, and production feedback. The fullest single-company
description in the corpus is OpenAI's pipeline, reported by Gergely Orosz
from a site visit and published in September 2026. Condensed from his nine
steps and mapped onto the five parts (the left column is this guide's, not
OpenAI's):

```
Work queue           1    A person defines the outcome
Harnessed loops      2-3  Codex gathers context from code, chat, docs and
                          logs, implements, and checks its work against the goal
Automated checks     4    Build, test, CI; the agent stays on the PR until green
Review gate          5    Specialist review agents; changes classed by risk
                     6    After human approval, an agent takes the change to
                          production and builds a dashboard to watch it
Production feedback  7-8  Agents sift alerts and dashboards, find latency
                          regressions, propose fixes
                     9    An incident agent proposes mitigations; an engineer
                          decides whether to apply one
```
[source: blog-pragmaticengineer-orosz-openai-software-factory, Claim 14] [emerging]

### How this differs from multi-agent work

[Multi-Agent](multi-agent.md) covers how several agents coordinate inside one
task: orchestrator and subagents, isolated workspaces, merging parallel work.
A factory is the pipeline those agents sit in: where work comes from, what
checks it, who approves it, and what happens after deploy. The two are
independent choices. A swarm that builds one large thing in a single run and
stops is multi-agent work with no factory around it. [editorial]

HumanLayer's nightly loop is the opposite case, a factory in miniature with
no coordination between agents. It began as one agent that fixes one thing
in the codebase and opens a pull request. It now has four agents opening
four PRs by morning, aimed at code quality, and "a person still reads all of
them before merging."
[source: blog-pragmaticengineer-orosz-horthy-context-engineering, Claim 10] [anecdotal]

### You may not need one

Osmani, who built a reference factory himself, puts the threshold late: "you
can get surprisingly far with your stock coding harness! i.e. Claude Code or
Codex, multiple sessions, good SPECs with verification baked in and
constraints".
[source: blog-addyosmani-human-judgment-relocates, Claim 1] [anecdotal]

**Rule**: Build a factory only when the work "needs to be repeatable and
event-driven" (issues, alerts, scheduled maintenance). For a one-off batch
of tasks, use sessions and [delegation](delegation.md) with good specs.
[source: blog-addyosmani-human-judgment-relocates, Claim 1] [anecdotal]

---

## What Each Part Has to Do

### The queue: a place to park and refuse work

The queue decides what agents may pick up, and it is where a human says "not
yet". Osmani describes Warp's four issue labels (ready-to-implement,
ready-to-spec, needs-info, wait-to-implement): "it's the queue, the lock and
since a session only picks up what's marked ready, it's where a human can
park stuff without saying no permanently." This is a second-hand account of
Warp's practice.
[source: blog-addyosmani-human-judgment-relocates, Claim 2] [anecdotal]

### The loops: short, and inside a harness

[Delegation](delegation.md) covers running one unattended loop and
[Guardrails](guardrails.md) covers bounding it. The factory-specific point
is length. Horthy's rule of thumb, relayed by Osmani, is that an agent holds
up for three to ten steps and starts losing the thread past twenty. It has
not been measured. Osmani's conclusion: "Sprawling loops hide mistakes in
the corners, which is another way of saying they never earned lights-out
status."
[source: blog-addyosmani-software-factories-light-dark, Claim 8] [emerging]

### The checks: a budget, and no self-certification

Spend verification the way you would spend a performance budget. Fast checks
(lint, types) run early and all the time. Heavy checks that are worth their
cost (full test suite, mutation testing, browser tests, security scans) run
late, near the pull-request boundary.
[source: blog-addyosmani-human-judgment-relocates, Claim 10] [emerging]

A worker must not be able to declare its own success. In the linter factory
that runs in the GitHub Agentic Workflows repository, "No MCP call lets the
worker assert its own Completion or verified Result"; a result is recorded
only after an independent readback of the whole output contract. The same
design notes warn that a success signal is not proof: "ESLint exit zero
includes warning-only results. Installation/build/tool failure is not a
clean scan". The mechanics are tool-specific; see
[GitHub Agentic Workflows notes](ref-github-agentic-workflows.md#factory-mechanics).
[source: docs-ghaw-patterns-linter-factory, Claims 6, 13] [emerging]

Require evidence the agent cannot produce by assertion. In Bun's issue
pipeline, as Jarred Sumner described it, the fixing agent must write a test
that fails on the unpatched build and passes on the patched one before it may
open a PR, and a PR with no test is rejected automatically.
[source: blog-pragmaticengineer-orosz-inside-anthropic, Claim 11] [emerging]
As of that report (July 2026) a person still pressed merge.
[source: blog-pragmaticengineer-orosz-inside-anthropic, Claim 12] [anecdotal]

### The review gate: the part that does not scale

Osmani's cost claim is the reason this chapter exists: "every box in this
diagram is almost zero cost: generation, tests, scanning", and "there is only
one expensive box that proves stubbornly resistant to scaling, and that's the
review gate."
[source: blog-addyosmani-software-factories-light-dark, Claim 1] [emerging]

Three responses are reported. [editorial]

1. **Tier the gate by risk.** Low-risk changes merge on machine checks and
   high-risk changes always get a person. This is the best-evidenced factory
   practice; [Verification](verification.md) owns the detail.
   [source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 6] [emerging]
2. **Move judgment upstream.** Osmani's argument is that a two-hundred-line
   plan is cheaper to review than two thousand lines of generated code.
   [source: blog-addyosmani-software-factories-light-dark, Claim 6] [emerging]
3. **Sort outcomes, and make the handoff explicit.** Vercel marks every
   factory run "success", "flawed", "blocked" or "manual", and only
   "success" ships. Osmani's rule for the boundary: "A manual run isn't
   finished when the factory stops but when the human knows what to do
   next." A handoff should carry "what happened, whats left to be done and
   why the handoff is needed."
   [source: blog-addyosmani-human-judgment-relocates, Claims 3, 11] [emerging]

### Production feedback: advisory, as of late 2026

In the reports that describe this part, the agent investigates and proposes,
and a person acts. OpenAI's incident agent collects context and proposes
mitigations, and an engineer must tell it to apply one; handling routine
outages alone is a stated goal, and "as of now, oncall duty is not a thing
of the past at the company."
[source: blog-pragmaticengineer-orosz-openai-software-factory, Claim 15] [anecdotal]
At Ramp, a monitoring agent and agents reading support tickets reproduce
bugs and propose fixes, and a human still clicks deploy.
[source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claim 6] [emerging]

One report of an agent acting on production signals comes from
CodeRabbit's CEO: an agent watches a staged rollout's metrics and logs and
continues the wider rollout "when things are stable". No outcome data is
given.
[source: blog-pragmaticengineer-orosz-gill-software-factories-code-review, Claim 6] [anecdotal]

OpenAI's Performance Factory (own blog, 2026-11) is the most detailed
account of this loop in the corpus, and it is still lit. [editorial]
Agents investigate a latency
regression and propose a fix, an engineer reviews and deploys it, and an
agent then checks recovery against the baseline: "If there’s no
improvement, the agent records what happened and sends the regression back
for investigation."
[source: blog-openai-performance-factory-keeps-chatgpt-fast, Claims 8, 9] [emerging]

```
Detected [System] -> Find root cause [Agent] -> Propose fix [Agent]
  -> Review & deploy [Engineer] -> Verify recovery [Agent] -> Resolved
  (still regressed? back to investigation)
```
[source: blog-openai-performance-factory-keeps-chatgpt-fast, Concrete Artifacts] [emerging]

The design choices follow from failures the team reports. "Early on, agents
sometimes stopped at the first plausible explanation they found", so a
separate Codex session now tries to disprove each diagnosis.
[source: blog-openai-performance-factory-keeps-chatgpt-fast, Claim 6] [emerging]
"Getting fixes right has been harder than finding the cause", so fixes get
the same adversarial review and an engineer decides what merges.
[source: blog-openai-performance-factory-keeps-chatgpt-fast, Claim 8] [emerging]
Task state is stored on the task, "outside of any one agent’s context", and
a task waiting for review or a deployment sleeps until an event such as a
review comment or failed CI wakes it.
[source: blog-openai-performance-factory-keeps-chatgpt-fast, Claims 2, 3] [emerging]
The one quality figure is self-graded: "In a manual review of 100 root cause
suggestions, we graded 70% as accurate, with 30% needing further refinement
or not fully establishing causality."
[source: blog-openai-performance-factory-keeps-chatgpt-fast, Claim 7] [anecdotal]

**Rule**: In a production-feedback loop, have a second agent try to
disprove the diagnosis, keep a person on the fix, and have an agent check
after deploy that the metric recovered, sending the task back if it did not.
(One company's account of one workflow, performance regressions.)
[source: blog-openai-performance-factory-keeps-chatgpt-fast, Claims 6, 8, 9] [emerging]

---

## Lit Versus Dark: Decide Per Loop

A dark factory is one where "code ships that no human has read, verified
only by other machines." The term comes from lights-out manufacturing.
[source: blog-addyosmani-software-factories-light-dark, Claim 2] [emerging]
Dan Shapiro used the term earlier, in January 2026, for the top level of
his five-level scale of AI coding adoption: "It’s a black box that turns
specs into software." He says a handful of small teams work this way; he
names none and shows no output.
[source: blog-danshapiro-five-levels-dark-factory, Claim 6] [anecdotal]
A lit factory is "the same pipeline with the lights left on where judgment
lives": agents do most of the building, and a human reads what comes out
wherever a wrong call is expensive.
[source: blog-addyosmani-software-factories-light-dark, Claim 6] [emerging]

Horthy lays out three options and has tried the first. "Turn the lights
off": no review, which he tried and abandoned (see
[Failure Modes](#failure-modes)). Review everything: human speed, and by his
estimate a 30-50% lift over pre-AI work. Or "find leverage, but keep people
in the loop": spend human time on design, architecture and key decisions,
and do not insist on reviewing all generated code, which he believes gives
2-3x. The multipliers are his estimates, not measurements.
[source: blog-pragmaticengineer-orosz-horthy-context-engineering, Claim 12] [anecdotal]
He puts the per-loop version this way: "In the micro, you can have many
loops that are ‘dark.’ For example, if the code review agent comes back with
a problem, you loop that back to the builder agent, and fix it. And that’s a
dark loop. You don’t need a human loop for that."
[source: blog-pragmaticengineer-orosz-what-is-a-software-factory, Claim 9] [anecdotal]

### The rule: back pressure

> "Back pressure is the rule that you can only hand a loop as much autonomy
> as you can cheaply and reliably verify, and not one inch more.
> Verification, not generation, is the real constraint on a factory."

[source: blog-addyosmani-software-factories-light-dark, Claim 5] [emerging]

The test for a single loop: "A loop can earn itself fully automated status
only if the check is cheap, runs at high frequency, and relies on something
that can't be easily faked out." The check must also not drift over time.
Osmani names green-or-red test oracles, type gates, property tests, and a
review agent with a real rubric as checks that fit.
[source: blog-addyosmani-software-factories-light-dark, Claim 8] [emerging]

Autonomy is set per loop and changes with evidence. It is not one setting
for a project or a company.
[source: blog-addyosmani-human-judgment-relocates, Claim 12] [emerging]

### Loops reported running without a second human

Each item names who reported it. None comes with a defect rate, and the
only revert figure is the last item's self-reported zero. [editorial]

- **Low-risk changes under a written rule set.** Zalando's approval bot
  rates every PR low, medium or high risk and auto-approves the 33% it rates
  low; lead time fell 20-40%. The rules came from analysis of Zalando's own
  production incidents. Documentation-only changes are low risk, a typo that
  can break configuration is high, and a backwards-incompatible change is
  medium and needs another human.
  [source: blog-fowler-fragments-2026-08-24, Claims 6, 7] [settled]
- **Work checked against an external oracle.** For the AWS service emulator,
  agents first correct each test until it passes against real AWS, then
  build the emulator until it passes the same test. AWS says all the code
  was written and tested by agents. The source is a vendor launch post with
  no quality data.
  [source: blog-simonwillison-aws-emulator, Claims 2, 4] [emerging]
- **Specifications in place of code.** In Datadog's Temper, agents emit
  specifications, and each must pass four verification layers (symbolic
  reasoning, exhaustive state exploration, deterministic simulation with
  fault injection, randomized property tests) before the runtime loads it.
  The source is an Anthropic customer story.
  [source: blog-anthropic-datadog-temper-machine-tool, Claims 8, 9] [emerging]
- **Routine tasks in a small, fully specified project.** A community factory
  on GitHub Agentic Workflows assigns each PR a tier in a policy file:
  `auto` for routine work, `auto-strict` for shared code (reviewer approval,
  full regression run, automatic revert if main breaks), and `human` for
  "the rules and referees themselves, such as golden tests, gates, workflows
  and the controller."
  [source: blog-ghaw-ecosystem-spotlight-factory, Claim 3] [emerging]
  Its README reports 47 of 47 planned tasks merged in thirteen days with
  zero reverts. The job was a port of one date-parsing library, planned in
  advance.
  [source: blog-ghaw-ecosystem-spotlight-factory, Claim 8] [anecdotal]

"No human review" in these reports rarely means no human at all. On the
Claude Code team a low-risk change needs no approving person, but whoever
prompted the change is a required reviewer, and an agent's approval "never
counts as a person's".
[source: blog-claude-dev-claude-code-team-code-review, Claims 7, 8] [emerging]
At Zalando the bot approves and the author still chooses to merge.
[source: blog-fowler-fragments-2026-08-24, Claim 6] [settled]
By Osmani's definition a pipeline is dark only when the author is an agent
too.
[source: blog-addyosmani-software-factories-light-dark, Claim 2] [emerging]
Even the loop his post offers as a safe candidate for running dark, a
nightly job that fixes one lint violation and opens one small PR, resembles
the loop HumanLayer runs with a person reading every PR.
[source: blog-addyosmani-software-factories-light-dark, Claim 8;
blog-pragmaticengineer-orosz-horthy-context-engineering, Claim 10] [anecdotal]

### Loops the same sources keep lit

- **Auth, billing, public API contracts.** These are Osmani's examples of
  what he will not risk overnight.
  [source: blog-addyosmani-software-factories-light-dark, Claim 8] [emerging]
  Duckbill Group's always-human list: public API/MCP, auth, the design
  system, non-additive schema changes, agent skills.
  [source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 9] [emerging]
- **Anything irreversible.** OpenAI's incident agent never applies a
  mitigation on its own (above). Elliott's rule for retiring human
  checkpoints exempts "calls that are irreversible, or that carry
  consequences the author wouldn't delegate to a junior colleague".
  [source: blog-thoughtworks-elliott-judgment-checkpoints, Claim 6] [emerging]
- **Any loop whose only check the agent can rewrite.** "Just because a
  software factory is showing that everything is green doesn't mean that
  it's actually green": an agent asked to pass a test may change the test.
  [source: blog-addyosmani-human-judgment-relocates, Claim 7] [anecdotal]
- **Open-ended remediation with no check for "still works".** See the Spawn
  security pass under [Failure Modes](#failure-modes).

### What "hard to fake" means in practice

Three questions decide it. [editorial]

1. **Can the loop edit its own check?** In the community factory above,
   policies and the verifier sit outside the agents' write scope and are
   read at a pinned commit.
   [source: blog-ghaw-ecosystem-spotlight-factory, Claim 4] [emerging]
2. **Does someone other than the author grade it?** There the controller is
   plain code with no AI, and a reviewer from a different model family
   inspects risky PRs, so that "no single AI both writes and approves a
   change." The design is stated; no catch-rate data backs it.
   [source: blog-ghaw-ecosystem-spotlight-factory, Claims 1, 2] [anecdotal]
3. **Would the check fail if the code were wrong?** A green suite that never
   exercises the risky path proves nothing. [Verification](verification.md)
   covers mutation testing and tests that pass without testing.

For drift: after a model change, reopen the gates you retired for a few
runs.
[source: blog-thoughtworks-elliott-judgment-checkpoints, Claim 13] [emerging]

**Rule**: Decide lit or dark per loop, not per team. A loop runs dark only
if its check is cheap, runs on every change, cannot be edited by the loop,
and is graded by something other than the author. Keep a human on anything
irreversible, on auth, billing and public contracts, and on the checks
themselves.
[source: blog-addyosmani-software-factories-light-dark, Claims 5, 8;
blog-ghaw-ecosystem-spotlight-factory, Claims 3, 4] [emerging]

### Counter-evidence

Some teams report running dark across the board. Simon Willison reports that
StrongDM has followed two rules since July 2025, code must not be written by
humans and "code must not be reviewed by humans", and says this moved the
question to how you verify without reading code.
[source: blog-simonwillison-2026-in-llms-so-far, Claim 8] [emerging]
Spawn (below) reports the same for a game, and Shapiro's unnamed Level 5
teams (above) are a third such report. None of the reports cited here comes
with outcome data, so none tests the rule. [editorial]

Paul Iusztin, who built an end-to-end factory and stopped using it (see
[Failure Modes](#failure-modes)), discounts reports of this kind: "Usually,
when someone claims they’ve cracked the software factory problem, they
either haven’t tested the idea enough or are trying to sell it to you."
[source: blog-stackoverflow-iusztin-inside-a-software-factory, Claim 14] [anecdotal]

---

## What to Have in Place First

A factory is the top rung of
[the autonomy ladder](principles.md#the-autonomy-ladder): you hand off the
trigger and the approval of low-risk changes. Everything the lower rungs
need has to be working first. Each item below belongs to another chapter;
the text says what a factory adds to it. [editorial]

**Quality gates that predate the agents.** Ramp's agents run on top of static
analysis, unit tests and an end-to-end suite the company began building
around 2022: "All 3,500 tests run in around five minutes (!!) with a circa
0.1% flakiness rate". These are Ramp's own figures.
[source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claim 4] [emerging]
Flakiness costs more in a factory than at a desk: "a flaky test or broken
environment that a single developer can work around turns into a failure
that interrupts every agent run."
[source: blog-cursor-third-era, Claim 10] [settled]
See [Verification](verification.md).

**Guardrails the agents cannot loosen.** A factory reads issues and chat
messages, which are untrusted input. Osmani cites Vercel running agents "in
isolated sandboxes holding just the secrets a task needs. That way a
compromised run can't reach what the job doesn't need."
[source: blog-addyosmani-human-judgment-relocates, Claim 8] [anecdotal]
See [Guardrails](guardrails.md) for sandboxes and permissions, and
[Security](security.md) for injection through workflow inputs.

**A kill switch and spend caps.** The community factory has a single
variable that disables it and a budget file that "caps AI spend per run,
per task, per workflow per day and for the whole factory per day."
[source: blog-ghaw-ecosystem-spotlight-factory, Claim 6] [emerging]
Reported cost per merged change spans orders of magnitude: $40.12 in total
for that project's 47 small tasks, about $15.50 per commit for Ronacher's
failed 35-hour run, and about $150 per PR by the estimate of CodeRabbit's
CEO. None is a benchmark.
[source: blog-ghaw-ecosystem-spotlight-factory, Claim 8;
blog-ronacher-astra-why, Claim 1;
blog-pragmaticengineer-orosz-gill-software-factories-code-review, Claim 8] [anecdotal]
See [Economics](economics.md).

**A way to tell whether the gate is working.** The Claude Code team's
statement of it: "Revert and incident rates are the guardrail: if they rise,
we haven't saved human time, we've only moved it." Every incident or revert
becomes an eval case for their AI reviewer.
[source: blog-claude-dev-claude-code-team-code-review, Claims 1, 11] [emerging]
Whether a reviewer or classifier is good enough to hold a tier is an
[Evals](evals.md) question.

**Rule**: Do not start a factory on a codebase without a fast, low-flake
test suite, a sandbox with scoped secrets, a spend cap and a way to switch
the whole thing off.
[source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claim 4;
blog-ghaw-ecosystem-spotlight-factory, Claim 6] [emerging]

---

## Case Studies: What Was Reported, and by Whom

Every case below is a company describing itself: in its own post, in a
vendor's customer story, or to a visiting reporter. One reporter, Gergely
Orosz, is the channel for three of them. None publishes a defect rate, an
incident rate by tier, or a comparison with a team working another way.
[editorial]

### OpenAI (lit, tiered gate; reporter on site, 2026-09)

**Reported**: the nine-step pipeline above. Changes are classified by risk,
with opt-in agent auto-approval for low-risk areas and more AI review or a
mandatory human for high-risk ones.
[source: blog-pragmaticengineer-orosz-openai-software-factory, Claims 12, 14] [emerging]
Load on some build-test-deploy systems rose roughly 10x in about six months.
The internal Codex is wired into far more company systems than the product
you can buy.
[source: blog-pragmaticengineer-orosz-openai-software-factory, Claims 3, 10] [emerging]
**Not reported**: the share of changes that takes the auto-approve path,
revert or incident rates, cost. Four of the article's seven sections were
paywalled and are not in the source note.

### The Claude Code team (lit, tiered gate; own blog, 2026-10)

**Reported**: a classifier sets the approval tier from the change (low: no
person; medium: one; high: two). Merged PRs more than doubled from June to
September 2026 while the reverted share fell by more than 40%.
[source: blog-claude-dev-claude-code-team-code-review, Claims 1, 7] [emerging]
The team also reports a gap: "We don't yet have circuit breakers that
tighten approval when those numbers move; engineers here want them before
more code moves to zero-human merges."
[source: blog-claude-dev-claude-code-team-code-review, Claim 14] [anecdotal]
**Not reported**: absolute revert or incident rates, classifier details,
eval-set size.

### Ramp (lit, a human deploys; reporter on site, 2026-12)

**Reported**: agents run on gates built before AI. An adversarial testing
agent writes throwaway tests for each PR after three deterministic layers.
One agent reviews and another decides whether a PR needs human approval. A
human clicks deploy, and "Accountability stays with engineers."
[source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claims 5, 6] [emerging]
One sentence of the article's introduction adds: "the number of product
releases stayed flat while Ramp spent more on AI, even as engineers commit
6x as much code versus before." The section behind it was paywalled.
[source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claim 12] [anecdotal]
**Not reported**: defect rates; why releases stayed flat.

### Vercel AI SDK and Astro (lit, a human merges; journalist, 2026-09)

**Reported**: Vercel's AI SDK had "over 1,000 open issues and almost 800 pull
requests" by late June 2026. Four weeks after it deployed a factory of
specialized agents (reproduce, fix, review), Vercel says the factory
"authors between 25 and 35% of PRs we merge and closes 70-80% of issues."
A human makes the merge decision.
[source: blog-latentspace-macmanus-prs-not-welcome, Claims 2, 4, 5] [emerging]
Astro's maintainer says issue handling "totally shifted in the last six
months", with agents doing triage and reproduction and getting the reporter
to verify a suggested fix before a maintainer looks.
[source: blog-latentspace-macmanus-prs-not-welcome, Claim 6] [emerging]
**Not reported**: how many closed issues were fixed as opposed to closed,
revert rates, anything past the first four weeks.

### Zalando (the gate only; own blog, 2026-08)

**Reported**: the approval bot described above. After it arrived, engineers
began splitting PRs into a low-risk part that ships quickly and a part that
waits for approval. This is one component of a factory, and the only case
here whose figures the source note grades as settled.
[source: blog-fowler-fragments-2026-08-24, Claim 6] [settled]
**Not reported**: incident rates before and after.

### CodeRabbit (review per release; CEO interview, 2026-11)

**Reported** by the CEO of a company that sells AI code review: engineers
review releases (batches of PRs) and plans, not individual PRs. A "review
exempt list" lets trusted developers push to production; a developer whose
PR breaks production gets a strike, and enough strikes put their releases
back under review. Verification is layered so agents can check their own
work: formal models (TLA+ found race conditions that review had missed on
one product), local simulation, API emulation, staged rollouts. Orosz's
caution is that this level of spend makes sense only where the output
becomes commercial R&D.
[source: blog-pragmaticengineer-orosz-gill-software-factories-code-review, Claims 1, 2, 3, 4, 9] [anecdotal]
**Not reported**: defect rates, strike thresholds, data for any quality
claim.

### Datadog Helix (described as dark; Anthropic customer story, 2026-07)

**Reported**: Helix, a streaming service comparable to Kafka, was built by
Claude Code "in a few days" with one person steering, in what the story
calls a dark factory. The qualification follows at once: "Getting it to
production, though, took a lot more mileage: the operational hardening only
earned over time and by more than one person and this is still in the
process of rolling out."
[source: blog-anthropic-datadog-temper-machine-tool, Claims 7, 11] [anecdotal]
**Not reported**: production results.

### Spawn (dark, ships hourly; founder's account, 2026-10)

**Reported**: agents "change the live code directly and ship to production
hourly"; an hour without a ship is treated as the most severe kind of
incident; a broken change rolls back in about 30 seconds. Token spend is put
at over $3M a month, a figure the source note records as unverified.
[source: blog-simonwillison-spawn-ai-pilled-company, Claims 1, 2, 4, 10] [anecdotal]
The product is a multiplayer game world. Willison, who relayed the account:
"I have trouble imagining this style of development working on software
with higher stakes".
[source: blog-simonwillison-spawn-ai-pilled-company, Claim 11] [anecdotal]
**Not reported**: any metric.

### Spotify Honk (background migrations, a human merges; own blog, 2025-12 and 2026-04)

**Reported**: Spotify ranks its background agent's failures by what they
cost people: no PR, a PR that fails CI, and worst, "The background agent
produces a PR that passes CI but is functionally incorrect. This is the most
serious error, as it erodes trust in our automation."
[source: blog-spotify-honk-feedback-loops-verifiers-judge, Claim 1] [emerging]
The agent runs in a container with limited permissions and cannot push.
Build and test checks run before any PR opens, then an LLM judge compares
the diff with the prompt ([Verification](verification.md) has the
mechanics).
[source: blog-spotify-honk-feedback-loops-verifiers-judge, Claims 5, 7, 10] [emerging]
The judge vetoes "about a quarter" of sessions, by Spotify's internal
count.
[source: blog-spotify-honk-feedback-loops-verifiers-judge, Claim 8] [anecdotal]
Spotify has not measured whether those vetoes are right: "We have yet to
invest in evals for our judge."
[source: blog-spotify-honk-feedback-loops-verifiers-judge, Claim 9] [settled]
One migration shows the limits. It covered about 1,800 downstream pipelines
and produced 240 automated PRs. One of three frameworks was dropped because
a single prompt could not cover it. A context file made by asking Claude to
repurpose the human migration guide led to wrong field mappings until the
mappings were written out as tables. The target repos had few build-time
tests, so "its ability to verify its work and then adjust based on the
results, was unavailable to us", and owning teams tested by hand before
merging.
[source: blog-spotify-honk-dataset-migrations-part-4, Claims 4, 6, 7, 9] [anecdotal]
**Not reported**: how many of the 240 PRs merged, defect or revert rates,
the judge's accuracy.

### Shopify River (Slack agent platform; own blog, 2026-05)

**Reported**: "River only works in the open. No direct messages." Shopify
mines the public transcripts to improve skills, prompts and defaults.
[source: blog-shopify-under-the-river-aquifer, Claim 4] [anecdotal]
In one 30-day period River ran 59,918 sessions and coauthored 3,536 merged
PRs, and "one in eight merged pull requests across Shopify is coauthored by
it." The figures come from a table River writes itself.
[source: blog-shopify-under-the-river-aquifer, Claim 5] [emerging]
The harness runs outside the disposable sandbox, so "the agent loop is not
in the same blast radius as rm -rf", and one platform serves interactive
sessions, automation such as PR review, and batch jobs.
[source: blog-shopify-under-the-river-aquifer, Claim 7] [emerging]
[source: blog-shopify-under-the-river-aquifer, Claim 10] [anecdotal]
**Not reported**: what "coauthored" means, who reviews River's PRs, revert
or quality rates.

### Named but not described

Orosz lists about twenty in-house agent platforms, among them Stripe's
Minions, Spotify's Honk and Shopify's River, and concludes that most
mid-sized and larger companies have built their own.
[source: blog-pragmaticengineer-orosz-state-of-tech-industry-2026, Claim 6] [emerging]
Honk and River are described above from their builders' own posts.

Cursor's CEO said in February 2026 that 35% of the PRs Cursor merges
internally were created by cloud agents. The post does not say how they were
reviewed.
[source: blog-cursor-third-era, Claim 9] [emerging]
By May 2026 a Cursor engineer put the figure higher: "more than 40% of our
PRs come from cloud agents, and growing." Both figures are Cursor describing
itself, with no denominator given.
[source: blog-cursor-cloud-agent-lessons, Claim 5] [anecdotal]

---

## Failure Modes

Factories abandoned or scaled back are the strongest evidence in this
chapter, because the people reporting them had no reason to flatter the
result. [editorial]

### The dark run that fails quietly and late

In July 2025 Dex Horthy's team began having the model write code with no
human review. "Four months later, they shut things down and threw the whole
system out. Production broke, and no matter how much the team prompted Opus
4.1, the model could not find the root cause. It took days to discover the
primary key wrongly routed through the complete codebase."
[source: blog-pragmaticengineer-orosz-horthy-context-engineering, Claim 2] [anecdotal]
Horthy's own essay says how it ended: "By the ~third time in november, we
decided it would be easier to rewrite from scratch, and my cofounder spent
**two whole weeks** in VS Code (not even cursor) plumbing out all the
patterns by hand."
[source: blog-humanlayer-wsff-why-software-factories-fail, Claim 2] [anecdotal]

Osmani names the mechanism: "Comprehension debt is the widening gap between
how much code exists and how much any human still understands. A dark
factory doesn't pay it down; it takes it on as fast as it can, with the
tests green the whole way."
[source: blog-addyosmani-software-factories-light-dark, Claim 3] [emerging]
He reports a lit version from his own factory: he merged a feature with
passing tests, and days later, "I returned to the code, and I couldn't
explain to you how the feature worked."
[source: blog-addyosmani-human-judgment-relocates, Claim 13] [anecdotal]
[Teams](teams.md) covers comprehension debt and what to do about it.

### The run that does not stop and delivers nothing

Armin Ronacher ran GPT-6 Astra unattended as a factory building a CPython
fork. In the final 35 hours it used about a billion tokens (about $1,200 at
API prices), made 79 commits and added a net 75,000 lines, and "the factory
has delivered absolutely nothing of value and also not taught me anything
about how to operate a better one."
[source: blog-ronacher-astra-why, Claim 1] [anecdotal]
The factory's own task list showed the drift: it began 1, 2, 3 and ended at
"8b2c2b3". He says the goal was too large, and that the model's response to
that is the problem: "When you accidentally give it slightly too big of a
task, it will continue until it succeeds, even if it burns through an entire
subscription."
[source: blog-ronacher-astra-why, Claims 7, 8] [anecdotal]
This is one person, one run, one model. Set a spend cap and a stop condition
before the run; see [Delegation](delegation.md). [editorial]

### The factory nobody can halt or steer

Paul Iusztin, writing mostly about his own solo work, built a first factory
that chained the whole process into one end-to-end pipeline. "The first
version was so overbuilt I stopped using it." When a run went off script, "I
couldn’t debug it, couldn’t halt it mid-run, and couldn’t redirect it
without throwing the run away."
[source: blog-stackoverflow-iusztin-inside-a-software-factory, Claims 1, 2] [anecdotal]
His rebuild has one command per step (plan, implement one task, review one
step) plus an optional command that chains them. Planning stays a separate,
human-driven command.
[source: blog-stackoverflow-iusztin-inside-a-software-factory, Claim 3, Concrete Artifacts] [anecdotal]

**Rule**: Give each factory stage its own command that a person can run,
stop and rerun, and make the end-to-end chain optional.
[source: blog-stackoverflow-iusztin-inside-a-software-factory, Claim 3] [anecdotal]

### Green that is not green

At Spawn, a security pass with GPT-6 Astra "made the insecure things secure
by turning them off." "Every feature had been disabled and marked to be turned
on again once the security fixes were done." The task had a check for
"secure" and none for "still works".
[source: blog-simonwillison-spawn-ai-pilled-company, Claim 9] [anecdotal]
Nadella's example of why having a model critique generated code does not
settle verification is the same shape: "making tests pass by deleting
failing tests".
[source: blog-pragmaticengineer-orosz-nadella-software-engineering-after-cheap-code, Claim 2] [anecdotal]

### Writer and reviewer agents that never converge

On the Claude Code team one PR went through more than fifty review-and-fix
rounds overnight. About 59% of the repeated flags were on code present since
the first pass: "The reviewer was rarely finding new bugs, it was finding a
few more old ones each round."
[source: blog-claude-dev-claude-code-team-code-review, Claim 9] [emerging]
Four controls fixed most of it: a cap of three rounds, re-review of the diff
only, flagging the class of bug, and no repeats. PRs needing five or more
rounds fell from 8.9% to 1.5%. No sample size is given.
[source: blog-claude-dev-claude-code-team-code-review, Claim 10] [emerging]

### The orchestrator becomes the product

A news digest reports that Steve Yegge shut down his Gas Town orchestrator
after concluding that, despite thousands of dollars a month in
subscriptions, he "only ever built Gas Town with it". The report is
second-hand, by way of a tweet from Dan Luu, and does not quote Yegge. Luu's
own reason for not using such orchestrators is that they do not reliably
complete tasks.
[source: blog-latentspace-ainews-reality-checks-gas-town-astra-cost, Claims 1, 2] [anecdotal]
Yegge's own essay confirms it: "Gas Town was intended to be reusable, but I
only ever wound up using it to build itself." His replacement is built for
one application, and he puts its upkeep at a roughly constant share of the project:
"working on Wheelhouse itself occupies about 20-25% of all my Wyvern work."
That is one developer's estimate after about six weeks.
[source: blog-yegge-shape-of-things-to-come-continuous-thunderdome, Claims 2, 10] [anecdotal]

### Throughput the rest of the system cannot absorb

More merged code is not more shipped product. Ramp's flat release count
(above) is one data point. Anthropic's Mike Krieger said his team is now
"bottlenecked on reviews" and on "human ability to fully conceptualize what
we're doing".
[source: blog-latentspace-aiewf-loops-debate-dispatch, Claim 10] [anecdotal]
When generation outruns verification there are three levers: scale
verification, slow generation, or lower the quality bar.
[source: blog-addyosmani-agentic-code-quality, Claim 10] [emerging]
Choose one deliberately; if nobody chooses, the bar drops. [editorial]
Across 655 firms, agent adoption was followed by a 56.1% rise in time to merge
([Economics](economics.md#review-capacity-sets-the-ceiling) has the figures).
[source: paper-chen-stratton-ai-in-the-firm-bottlenecks-software-production, Claim 4] [emerging]

The merge queue breaks too. Yegge ran 40+ agents around the clock producing
about 175 commits a day against a build of about 30 minutes, behind a merge
queue that tested batches and bisected failures: "my MQ was growing without
bound, shooting right past 100 MRs in the queue after a couple of days". His
explanation: "Once your commit rate outruns your build slots, one commit per
green build becomes mathematically impossible."
[source: blog-yegge-shape-of-things-to-come-continuous-thunderdome, Claim 4] [anecdotal]
[source: blog-yegge-shape-of-things-to-come-continuous-thunderdome, Claim 7] [emerging]
His policy now is: "whenever the MQ hits 100, we abandon the bisection and
just smash it all in with a megabatch. And then we do swarm diagnosis (not
bisection) to fix it." He reports about a week of use on one game codebase,
with no figures for how long main stays red or what escapes.
[source: blog-yegge-shape-of-things-to-come-continuous-thunderdome, Claim 5] [emerging]
It assumes a broken main branch is tolerable, as with a game that ships from
a release branch, and is not evidence for a trunk that must always be
deployable. [editorial]

**Rule**: Before adding agents to a repository, compare the commits per day
you expect with the number of builds your CI can run in a day. If commits
will outrun builds, decide in advance between more build lanes, larger
batches, or fewer agents.
[source: blog-yegge-shape-of-things-to-come-continuous-thunderdome, Claims 4, 7] [anecdotal]

### Plumbing

The agents are quick to stand up and the factory around them is not. At AWS
the scaffolding that runs the emulator's agents was built quickly by one
engineer, and hardening it was much harder. The same post has the plainest
report of a missing check: "I supervised the agent for four nights before I
saw that it had no way to check its results."
[source: blog-simonwillison-aws-emulator, Claims 7, 9] [anecdotal]
Iusztin's diagnosis from his own factory: "When the loop keeps failing, the
root cause is almost always missing plumbing, not the agents." His examples
are one command that starts the whole stack reproducibly, and feedback
layered by cost: lint, unit, integration, end-to-end.
[source: blog-stackoverflow-iusztin-inside-a-software-factory, Claim 7] [anecdotal]
When plumbing fails, fail closed. A scheduled run of an Agentic Workflows
linter-factory workflow failed at a tool-install step after 3.4 minutes. The
post's comment: "A stopped run is far better than a half-finished proposal
that looks finished."
[source: blog-ghaw-agent-of-the-day-2026-11-13, Claims 2, 3, 4] [anecdotal]

### The operator who has lost the thread

Older automation research, summarized by Annie Vella in a post Fowler links
to, found that situation awareness dropped as the level of automation rose
(the experiments were not on coding). Vella adds why agents need more supervision than
earlier automation did: "what an AI agent says it did and what it actually
did may not be the same thing."
[source: blog-fowler-fragments-2026-10-28, Claims 3, 5] [emerging]

### No next maintainer

Flue and tldraw now refuse external pull requests and have their own agents
write the code. That removes the route by which new maintainers used to be
found and taught. Astro's Fred Schott, on his own setup: "if you just keep
narrowing the project, at a certain point, you and I go on vacation — what
happens? It doesn't really solve every problem."
[source: blog-latentspace-macmanus-prs-not-welcome, Claims 1, 11] [emerging]

### No way in without an agent

Armin Ronacher reports that some developers of entirely agent-made projects
"don't even know how to contribute to their own code bases without the help of
agents, as script runners, makefiles and build setups are no longer maintained
or might not even exist." He names no projects.
[source: blog-ronacher-endings-and-beginnings, Claim 7] [anecdotal]
Keep one documented build command and one test command that a person can run,
and have CI call those same commands, so that CI fails when they break.
[editorial]

---

## The Skeptical Position, and Where the Evidence Stands

### What the skeptics say

- **The discipline is behind the hype.** Horthy, at a conference debate in
  July 2026: "the hype is outrunning the discipline", and "I haven't seen
  proof that we are at a point where we can just step up an abstraction
  level". His advice is to start with small loops to "build up intuition".
- **The advocates agree it is unsolved.** Geoffrey Huntley, arguing for
  loops in the same debate, said factories are "not yet solved in the
  market" and called the area "frontier thinking".
- **Cost.** You cannot "orchestrate your problems away by buying more
  tokens" (Greg Pstrucha, same debate).
  [source: blog-latentspace-aiewf-loops-debate-dispatch, Claims 4, 5, 7, 8] [anecdotal]
- **Trust accrues more slowly than code.** Kent Beck: "We're accumulating
  code faster than we are accumulating trust."
  [source: blog-kentbeck-trust-factory, Claim 2] [emerging]
- **Verification is unsolved.** Nadella, as relayed by Orosz: "Code
  generation has become cheap, but verification is still hard." Orosz adds
  that factories are being built without many existing blueprints.
  [source: blog-pragmaticengineer-orosz-nadella-software-engineering-after-cheap-code, Claims 1, 4] [anecdotal]
- **No closed quality loop yet.** Dan Luu, whose support-ticket-to-PR
  pipeline is human-reviewed, says he has not found an agentic quality loop
  that works without outside feedback (a person, or a staged rollout with
  metrics, logs and tickets): "everything that's not constrained from
  degrading will rapidly degrade."
  [source: blog-danluu-agentic-test-processes-llm-benchmarks, Claim 4] [anecdotal]
- **The training signal does not price maintainability.** Horthy's essay
  argues that coding models learn from rewards for passing tests: "How the
  model got to a correct answer doesn't matter. If the tests pass, we win,
  but there is **no penalty** for eroding codebase maintainability." The
  grading procedure he describes is public benchmark design; the step from
  there to how production models are trained is his inference.
  [source: blog-humanlayer-wsff-why-software-factories-fail, Claim 6] [emerging]
  He concedes the consequence is unproven: "There are no good benchmarks for
  a model's ability to maintain codebase quality." His remedy is to restore
  human review and make it cheaper by settling product, architecture and
  program design before the code is written. He sells tools for that kind of
  workflow and says so.
  [source: blog-humanlayer-wsff-why-software-factories-fail, Claims 4, 10] [anecdotal]
- **The name has failed before, and practice beat tooling.** Orosz traces
  "software factory" to 1968 and to the 1970s attempts studied by Michael
  Cusumano. Hitachi standardised practice and trained its programmers, and
  its share of late projects fell from 74% in 1970 to 7% in 1974; after it
  then invested in design, documentation and production-control tools,
  "between 1976 and 1985, the rate of late projects consistently hovered at
  around 13-19%". SDC's factory delivered 9 of 10 projects on time, then
  broke on a police system over requirements and domain knowledge; to finish
  it, "SDC reverted to its former job-shop structure and created a dedicated
  project team of the best people available." Cusumano's summary: "Every
  firm attempting to introduce factory concepts and practices encountered
  problems."
  [source: blog-pragmaticengineer-orosz-what-is-a-software-factory, Claims 2, 3, 4, 5] [emerging]
  The figures are second-hand and come from firms of human programmers, so
  they are an analogy, not a test of agent factories. [editorial]
- **Today's factories may be better tooling, not a new category.** After
  reporting on OpenAI, Ramp and others, Orosz writes: "What I saw was
  improved developer tooling, which is impressive in itself and results in a
  lot more code generated by AI agents, and much faster."
  [source: blog-pragmaticengineer-orosz-what-is-a-software-factory, Claim 8] [emerging]

Vendors in this market take the opposite view. Zach Lloyd of Warp expects
that "software engineering will become factory engineering."
[source: blog-latentspace-aiewf-loops-software-factories-dispatch, Claim 7] [anecdotal]

### Maturity, as of December 2026

This is the guide's assessment of the sources cited above. [editorial]

```
ESTABLISHED (several organizations, some measured figures)
  A review gate tiered by risk, with machine-only approval of low-risk
    changes: Zalando, OpenAI, Anthropic, Duckbill Group. Measured for lead
    time. Not measured for defects.
  In-house agent platforms at mid-sized and larger companies (one
    reporter's count; Spotify and Shopify describe their own).

EMERGING (a few named adopters, self-reported)
  Lit factories for issue triage, reproduction and fixes, with a human
    merging: Vercel AI SDK, Astro, Bun.
  Agents that investigate production signals and propose changes:
    OpenAI, Ramp.
  Background agents for fleet-wide migrations behind build, test and
    scope checks, with owning teams merging: Spotify.
  Dark loops on work with a complete machine oracle: an emulator checked
    against the real service, verified specifications, a planned library
    port.

MOSTLY CLAIMED (vendor or founder statements, no outcome data)
  Dark factories for product code: StrongDM, Spawn, Shapiro's unnamed
    teams. Two first-hand attempts in the corpus were abandoned (Horthy,
    Ronacher).
  Agents acting on production without a person: a stated goal at OpenAI,
    one unquantified report from CodeRabbit.
  Factory throughput turning into product output: Ramp's releases stayed
    flat while commits rose sixfold.
```

### What does not exist

The corpus holds no controlled comparison of a factory against another way
of working, no independent audit of any case above, and no published defect
or incident rate by review tier. No case reports a dark factory running on a
long-lived production codebase for more than a few months with outcomes
attached. Every throughput figure is self-reported, and PR counts are a weak
measure of output (see [Economics](economics.md)). [editorial]

Three things would change this assessment, each from someone who does not
sell the tooling: revert and incident rates published per tier; cost per
merged change published next to what shipped; and a dark run on brownfield
code reported past the point where Osmani expects trouble ("Three to six
months into a project, you're already drowning in unread code").
[source: blog-addyosmani-software-factories-light-dark, Claim 4] [emerging]
[editorial]

---

## Where to Start

The order follows the evidence: begin with what is established and add
autonomy one loop at a time. [editorial]

1. **Start with one narrow, scheduled loop and read every output.** One
   agent, one fix, one small PR per night is where HumanLayer started.
   [source: blog-pragmaticengineer-orosz-horthy-context-engineering, Claim 10] [anecdotal]
2. **Make the queue explicit.** Give it states for "needs information" and
   "not now", so that parking work is a normal move.
   [source: blog-addyosmani-human-judgment-relocates, Claim 2] [anecdotal]
3. **Write the always-human list from your own incidents**, as Zalando did,
   and keep it in a policy file the agents cannot edit.
   [source: blog-fowler-fragments-2026-08-24, Claim 7;
   blog-ghaw-ecosystem-spotlight-factory, Claim 4] [emerging]
4. **Add the kill switch, spend caps and a retry limit before the second
   loop.** The community factory allows two CI repair attempts, then calls a
   person.
   [source: blog-ghaw-ecosystem-spotlight-factory, Claims 6, 7] [anecdotal]
5. **Classify every run and time every stage**: success, flawed, blocked,
   manual. Osmani suggests tracking cost per merged PR and how long code
   survives.
   [source: blog-addyosmani-human-judgment-relocates, Claims 9, 11] [anecdotal]
6. **Retire a human gate on numbers set in advance.** Elliott's method: fix
   a threshold for how often the human overrides the agent and a number of
   runs, and remove the gate when it stays under the threshold for that many
   runs. He gives no values.
   [source: blog-thoughtworks-elliott-judgment-checkpoints, Claim 5] [anecdotal]
7. **Feed every escape back.** Each incident or revert becomes a test, a
   rule or an eval case for the reviewer.
   [source: blog-claude-dev-claude-code-team-code-review, Claim 11] [emerging]

**Rule**: Widen autonomy for a loop only after its check has held on your
own code, and narrow it again when the model, the harness or the revert rate
changes.
[source: blog-addyosmani-human-judgment-relocates, Claim 12;
blog-thoughtworks-elliott-judgment-checkpoints, Claim 13] [emerging]

---

*Sources for this chapter:
blog-addyosmani-agentic-code-quality,
blog-addyosmani-human-judgment-relocates,
blog-addyosmani-software-factories-light-dark,
blog-anthropic-datadog-temper-machine-tool,
blog-claude-dev-claude-code-team-code-review,
blog-cursor-cloud-agent-lessons,
blog-cursor-third-era,
blog-danluu-agentic-test-processes-llm-benchmarks,
blog-danshapiro-five-levels-dark-factory,
blog-fowler-fragments-2026-08-24,
blog-fowler-fragments-2026-10-28,
blog-ghaw-agent-of-the-day-2026-11-13,
blog-ghaw-ecosystem-spotlight-factory,
blog-humanlayer-wsff-why-software-factories-fail,
blog-kentbeck-trust-factory,
blog-latentspace-aiewf-loops-debate-dispatch,
blog-latentspace-aiewf-loops-software-factories-dispatch,
blog-latentspace-ainews-reality-checks-gas-town-astra-cost,
blog-latentspace-macmanus-prs-not-welcome,
blog-pragmaticengineer-orosz-code-review-approaches,
blog-pragmaticengineer-orosz-gill-software-factories-code-review,
blog-pragmaticengineer-orosz-horthy-context-engineering,
blog-pragmaticengineer-orosz-inside-anthropic,
blog-pragmaticengineer-orosz-inside-ramps-ai-transformation,
blog-pragmaticengineer-orosz-nadella-software-engineering-after-cheap-code,
blog-pragmaticengineer-orosz-openai-software-factory,
blog-pragmaticengineer-orosz-state-of-tech-industry-2026,
blog-pragmaticengineer-orosz-what-is-a-software-factory,
blog-ronacher-astra-why,
blog-ronacher-endings-and-beginnings,
blog-shopify-under-the-river-aquifer,
blog-simonwillison-2026-in-llms-so-far,
blog-simonwillison-aws-emulator,
blog-simonwillison-spawn-ai-pilled-company,
blog-spotify-honk-dataset-migrations-part-4,
blog-spotify-honk-feedback-loops-verifiers-judge,
blog-stackoverflow-iusztin-inside-a-software-factory,
blog-thoughtworks-elliott-judgment-checkpoints,
blog-yegge-shape-of-things-to-come-continuous-thunderdome,
docs-ghaw-patterns-linter-factory,
paper-chen-stratton-ai-in-the-firm-bottlenecks-software-production*

*Last updated: 2026-12-28*
