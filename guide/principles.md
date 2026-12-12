# Principles

> Six ideas the rest of the guide derives from, and the ladder that orders
> Part II. Each section gives the rule, the evidence behind it as of late
> 2026, and what cuts against it. The other chapters are the how-to detail.

---

## Verification Over Generation

Agents write code faster than anyone can read it, so checking limits
delivery and writing does not. Osmani's July 2026 wording: "Verification,
not generation, is the real constraint on a factory."
[source: blog-addyosmani-software-factories-light-dark, Claim 5] [emerging]

The numbers are vendor-reported. GitHub's platform data shows pull requests
opened up fivefold over three years.
[source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 1] [emerging]
Faros AI's tracking of 22,000 developers found median review duration up
441.5% and a 31.3% rise in PRs merging with no review at all.
[source: blog-addyosmani-agentic-code-review, Claim 2] [emerging]

A human reading every diff does not survive that volume. "A reviewer who
checks 10 outputs a day can read closely and push back. A reviewer facing
100,000 approves whatever arrives."
[source: blog-thoughtworks-kumar-govindarasu-sonawane-human-in-the-loop-not-enough, Claim 1] [emerging]
The same thing was measured on permission prompts: before Claude Code had a
sandbox, "users approved roughly 93% of permission prompts."
[source: blog-anthropic-how-contain-claude, Claim 6] [settled]
A gate that approves whatever arrives is theatre. It records a check that
did not happen.
[editorial]

The practice that replaced it has two parts. Every change goes through the
checks a machine can run. Human review is then assigned by what breaks if
the change is wrong: "Tier by risk, not by author. A config change earns a
linter and a glance. A payments path earns the full stack".
[source: blog-addyosmani-agentic-code-review, Claim 7] [emerging]
Orosz confirmed with both companies that Anthropic and OpenAI work this way.
[source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 6] [emerging]

### What this looks like in practice

The Claude Code team's published tiers (October 2026). A classifier sets
the tier from the change; AI review and a security review run on everything
first, and their open findings block the merge.

```
Risk    Examples                                                              Human approvals
Low     Docs, copy, internal-only features, additive changes behind a flag    None required once automated review and security checks are green
Medium  Ordinary product changes, and changes to sensitive areas such as      One person
        caching, the auto-updater, or system prompts
High    The highest-risk code, plus a small set of paths that always need two Two people
        people
```
[source: blog-claude-dev-claude-code-team-code-review, Claims 6, 7 (risk-tier table)] [anecdotal]

Three rules keep the tiers honest: "An agent's approval never counts as a
person's", whoever prompted the change is a required reviewer, and "A person
is accountable for every change that ships, whoever typed it."
[source: blog-claude-dev-claude-code-team-code-review, Claims 8, 13] [emerging]
Reverts and incidents are the team's test of whether this works: "if they
rise, we haven't saved human time, we've only moved it." Its reported
results are self-measured, with no absolute numbers.
[source: blog-claude-dev-claude-code-team-code-review, Claim 1] [emerging]

A December follow-up on the same review pipeline publishes numbers:

```
Month   Merged changes   Reverts per 1,000 merged changes
Jun     13,362           4.9
Jul     13,098           3.6
Aug     30,527           2.5
Sep     58,235           1.6
Oct     100,788          1.6
```

Fix-forwards are not counted as reverts, and nothing was held constant, so
the table shows quality holding while volume grew. It does not show what
caused it.
[source: blog-claude-dev-hegazy-prs-doubled-every-45-days, Claim 10; Concrete Artifacts] [emerging]
"By early November, 96% of our changes
across our web and desktop, mobile and CLI repos went in with one human or
fewer, and about a third went in with no human review at all, where policy
allows."
The one human is usually the person who instructed Claude.
[source: blog-claude-dev-hegazy-prs-doubled-every-45-days, Claim 6] [emerging]

How to write the tiers and enforce them is in
[Verification](verification.md#tier-human-review-by-blast-radius).

### The rule

**Rule:** Verify every change by machine, whoever or whatever wrote it, and
spend human review in proportion to what breaks if the change is wrong.
Write down which paths always need a person. Where a person does approve,
the approval means they read it.
[source: blog-addyosmani-agentic-code-review, Claims 7, 11; blog-claude-dev-claude-code-team-code-review, Claims 7, 13] [emerging]

### Counter-evidence

Stacked checks lower the odds of a bad change; they do not remove it.
Anthropic's April 2026 postmortem reports a regression that "made it past
multiple human and automated code reviews, as well as unit tests, end-to-end
tests, automated verification, and dogfooding"
[source: blog-anthropic-claudecode-quality-postmortem, Claim 7] [settled]
and was diagnosed from external users' reports.
[source: blog-anthropic-claudecode-quality-postmortem, Claim 13] [settled]

The zero-human tier is new and its safety valve is unfinished. The same
Claude Code team writes: "We don't yet have circuit breakers that tighten
approval when those numbers move; engineers here want them before more code
moves to zero-human merges."
[source: blog-claude-dev-claude-code-team-code-review, Claim 14] [anecdotal]
The December follow-up describes what the team built in the meantime: a
daily "outer loop" that reviews outcomes, runs the evals against baselines,
and updates the risk classifiers. "We have established eval baselines that
tell us when there is a problem. When there is, we go look at the problem and
update our classifiers."
[source: blog-claude-dev-hegazy-prs-doubled-every-45-days, Claim 10] [emerging]
That is a daily check by people, not the automatic tightening the October
post wanted. [editorial]
The tooling did not settle trust: engineers kept blocking on reviews after
zero-human approval was enabled.
[source: blog-claude-dev-hegazy-prs-doubled-every-45-days, Claim 9] [anecdotal]

Removing human review altogether has one dated failure report. Dex Horthy's
team stopped reviewing AI-written code in July 2025; four months later
"they shut things down and threw the whole system out." When it broke in
production, "no matter how much the team prompted Opus 4.1, the model could
not find the root cause."
[source: blog-pragmaticengineer-orosz-horthy-context-engineering, Claim 2] [anecdotal]

---

## Specification Quality Is the New Leverage Point

"An agent can't generate intent, because intent is the one input that has
to come from you."
[source: blog-addyosmani-intent-debt, Claim 2] [emerging]
The further you step back, the more your written task has to carry. Claude
Code's goal loop is built on this: "When you define the success criteria,
Claude doesn't have to make a determination on what is "good enough" and end
the loop early."
[source: blog-anthropic-getting-started-with-loops, Claim 3] [settled]
The limit is stated just as plainly: "if you don't have a clear idea of what
the end-state/done/good means for your completion, it may not be the right
pattern for your work."
[source: blog-addyosmani-practical-loop-engineering, Claim 11] [settled]

### What this looks like in practice

Anthropic's shortest example of a task a machine can close out, written for
Claude Code's goal loop:

```
/goal get the homepage Lighthouse score to 90 or above, stop after 5 tries.
```
[source: blog-anthropic-getting-started-with-loops, Claim 3] [settled]

It names a finish line a tool can measure and a point at which to stop.
Osmani's fuller version adds an invariant ("Do not change the public API of
any hooks") and a rule for giving up when progress stalls.
[source: blog-addyosmani-practical-loop-engineering, Claim 5] [anecdotal]
[Delegation](delegation.md) shows it in full. The same parts work as the
first prompt of an attended session.
[editorial]

### The rule

**Rule:** Write the task so a machine can tell when it is done: the finish
line, how it is measured, and when to stop trying.
[source: blog-anthropic-getting-started-with-loops, Claim 3; blog-addyosmani-practical-loop-engineering, Claim 11] [settled]
Add what must not change.
[source: blog-addyosmani-practical-loop-engineering, Claim 5] [anecdotal]
If you cannot write these, you do not understand the task well enough to
hand it off. Work it in an attended session until you can.
[editorial]

### Counter-evidence

Up-front specification is not always worth its cost. Matt Pocock, whose
`grill-me` skill has the agent interview him before work starts, skips it
for small changes: "Is it a small enough thing that I can align afterwards?
Then don't use grill me."
[source: blog-pragmaticengineer-orosz-pocock-ai-skills, Claim 5] [anecdotal]

---

## Deterministic Tools for Deterministic Work

If a linter, formatter, type checker or test suite can enforce a rule,
enforce it there and leave it out of the instruction file.
[editorial, see also: Editorial Constitution Tenet #10]

Most published instruction files break this rule. A June 2026 study of 100
popular repositories found "lint-related leakage in 62%" of their AGENTS.md
and CLAUDE.md files.
[source: blog-addyosmani-audit-agent-files, Claim 2] [settled]
Prose also does not enforce. Anthropic's guidance on its own harness:
"When there's something that absolutely must not happen, an instruction is
the wrong tool", and anything that must happen every time belongs in a hook.
[source: blog-anthropic-steering-claude-code-mechanisms, Claims 13, 14] [settled]
[Guardrails](guardrails.md) covers hooks, permissions and sandboxes.

### What the studies say instruction files are for

The February 2026 ETH Zurich study (Gloaguen et al.) found LLM-generated
context files lowered task success by 0.5% on SWE-bench Lite and 2% on
AGENTbench and raised inference cost by 20-23%, while developer-written
files improved success by about 4% on AGENTbench. No single repository
showed a significant effect, so read the direction and not the magnitudes.
[source: paper-gloaguen-agentsmd-effectiveness, Claims 1, 2, 3, 10] [stale]

Two other studies measured something else and found a benefit. Lulla et
al. ran 124 small pull requests with and without the repository's
developer-written AGENTS.md, using one agent (Codex): median wall-clock time
fell 28.64% and median output tokens 16.58%.
[source: paper-lulla-agentsmd-efficiency, Claims 1, 2] [emerging]
Median input and total tokens did not fall, so the saving is in time and
generated output, not in overall token spend. Correctness was not
measured; the authors only checked 50 runs by hand for obvious failures.
[source: paper-lulla-agentsmd-efficiency, Claim 3] [emerging]
[source: paper-lulla-agentsmd-efficiency, Claim 5] [anecdotal]
A later ablation, 288 runs on 17 real tasks, found context files "didn't
make a clear difference to correctness" but changed how the agent worked:
told the full test suite was slow, it ran targeted tests instead.
[source: blog-addyosmani-audit-agent-files, Claim 6] [emerging]

Read together: a hand-written instruction file buys efficiency and
adherence to your workflow, and little or no correctness.
[editorial]
"A context file can tell an agent about expensive commands, generated files,
architectural boundaries, or project-specific safety rules. It can't
necessarily teach the agent how to make a subtle design decision".
[source: blog-addyosmani-audit-agent-files, Claim 7] [emerging]

### What this looks like in practice

pytest-test-categories enforces ruff, mypy and isort through pre-commit
hooks. Its CLAUDE.md does not restate them. It adds the two corrections the
tools do not catch:

```markdown
- all import statements must be at the top of the file unless there is
  literally no way around it.
- You will never import anything from unittest. If you need something like
  unittest.Mock, fetch it from the pytest-mock mocker fixture.
```
[source: practitioner-mikelane-pytest-test-categories] [anecdotal]

### The rule

**Rule:** For each line of an instruction file, ask where it belongs. If a
tool can check it, move it to the tool. If it must never happen, or must
happen every time, make it a hook or a permission. If the agent can read it
from the code, delete it. Keep the operational facts and the reasons that
the code does not show.
[source: blog-addyosmani-audit-agent-files, Claim 7; blog-anthropic-steering-claude-code-mechanisms, Claims 13, 14] [emerging]

---

## Context Is a Budget, Not a Feature

Everything loaded on every turn is paid for on every turn. Anthropic rates
the context cost of a root CLAUDE.md as "High. Every line costs tokens
whether relevant or not."
[source: blog-anthropic-steering-claude-code-mechanisms, Claim 2] [settled]

The strongest evidence that less is enough comes from the vendor cutting its
own prompt: "We removed over 80% of Claude Code's system prompt for models
like Claude Opus 5 and Claude Fable 5 with no measurable loss on our coding
evaluations."
[source: blog-anthropic-context-engineering-claude-5, Claim 1] [emerging]
Those evaluations are not public. Osmani's caution applies: "That result is
not a target; the evaluations are not public, and it covers specific models
in a specific harness."
[source: blog-addyosmani-audit-agent-files, Claim 9] [emerging]

The same post names the habit to drop: "A common myth is that you want to
make these a central repository for every known practice that you _might_
run into, because Claude would not find it otherwise."
[source: blog-anthropic-context-engineering-claude-5, Claim 7] [emerging]
It is a common habit: the 100-repository study found context bloat in 42%.
[source: blog-addyosmani-audit-agent-files, Claim 2] [settled]

A larger window does not lift the budget: "A long context window allows a
model to process more information, but it doesn't guarantee that all of it
will be used equally well."
[source: blog-thoughtworks-sonawane-context-rot-in-ai-agents, Claim 2] [emerging]
[Context Engineering](context.md) has the mechanics.

### What this looks like in practice

Sentry's root CLAUDE.md is 11 bytes. It redirects to an AGENTS.md that
routes the agent to the guide for the files it is editing:

```
- Backend (src/**/*.py) -> src/AGENTS.md (backend patterns)
- Tests (tests/**/*.py, src/**/tests/**/*.py) -> tests/AGENTS.md (testing patterns)
- Frontend (static/**/*.{ts,tsx,js,jsx,css,scss}) -> static/AGENTS.md (frontend patterns)
```
[source: practitioner-getsentry-sentry] [anecdotal]

### The rule

**Rule:** Load what the current task needs. Keep the always-loaded file
short and spend it on what the code does not show; put the rest where the
agent loads it on demand; after a model or harness upgrade, make each line
earn its place again.
[source: blog-anthropic-context-engineering-claude-5, Claims 7, 12; blog-addyosmani-audit-agent-files, Claim 1] [emerging]

---

## The Comprehension Work Is the Job

Generating code got cheap and understanding it did not. "Comprehension debt
is the widening gap between how much code exists and how much any human
still understands", and a pipeline nobody reads takes it on "with the tests
green the whole way."
[source: blog-addyosmani-software-factories-light-dark, Claim 3] [emerging]

The controlled evidence is one Anthropic randomized trial, which our corpus
holds only through Osmani's summaries of it. Engineers who worked
through AI scored 50% on a comprehension quiz against 67% for those who
wrote the code themselves.
[source: blog-addyosmani-own-the-outer-loop, Claim 7] [settled]
The subjects were junior engineers learning one Python library over a short
period. Within the AI group, "the strong results came from those who asked
conceptual questions and requested explanations rather than treating the
model as a code vending machine."
[source: blog-addyosmani-agentic-skill-decay, Claim 4] [settled]

Two field reports are first-hand (a third, Horthy's, is under the first
principle):

- Jepsen's October 2026 analysis of a database built with LLM assistance
  found a vendor that could not explain its bugs or its fixes: "New builds
  simply materialized, sans changelogs, each hopefully containing a slew of
  improvements." Jepsen hedges on how much of this the LLM use caused.
  [source: failure-jepsen-particledb-llm-assisted-database, Claim 5] [emerging]
- Osmani, on a feature he had approved with tests passing: "I returned to
  the code, and I couldn't explain to you how the feature worked."
  [source: blog-addyosmani-human-judgment-relocates, Claim 13] [anecdotal]

This does not contradict the first principle. Under risk-tiered review some
changes ship that no person read. What has to survive is that someone can
still explain each part of the system where a wrong call is expensive, well
enough to direct the next change to it.
[editorial]
Geoffrey Litt's bar, as Willison reports it: "you need to understand the
code to a depth that enables you to participate further with the model."
[source: blog-simonwillison-litt-understand-to-participate, Claim 2] [emerging]

[Teams](teams.md) covers comprehension debt at team scale.

### The rule

**Rule:** For a change you approve yourself, be able to say what it does and
what would break if it changed. For code no person reads, keep that
understanding at the level of the component: its contract, its tests and a
named owner. Ask the agent to explain before you ask it to write.
[source: blog-addyosmani-agentic-skill-decay, Claim 4; blog-claude-dev-claude-code-team-code-review, Claim 13] [emerging]

### Counter-evidence

Understanding may be recoverable on demand. The Claude Code team no longer
relies on review to spread knowledge: "When someone wants to understand a
part of the codebase, they ask Claude to write an explainer for exactly that
slice." Nobody has measured whether that preserves understanding.
[source: blog-claude-dev-claude-code-team-code-review, Claim 15] [anecdotal]

Whether a test-first workflow protects understanding is argued in
[Verification](verification.md).

---

## The Autonomy Ladder

Part II of this guide is ordered by how far you step back from the work.
Each rung hands the agent one more thing you used to do yourself.

| Rung | You hand off | You review | In place first |
|---|---|---|---|
| 1. [Attended session](interactive-sessions.md) | The typing, and the check inside each turn | Each turn or small batch of actions | Instructions the agent follows; checks it can run |
| 2. [Delegated task](delegation.md) | The decision that the work is done | The finished change and its evidence | A goal a machine can check; guardrails and a sandbox; a spend limit |
| 3. [Several agents](multi-agent.md) | Coordinating parallel work | The merged result | Rung 2 for each agent; isolated workspaces; a way to merge |
| 4. [Pipeline](software-factories.md) | The trigger, and approval of low-risk changes | The high-risk tier, a sample of the rest, production outcomes | Risk tiers for review; fast rollback; incidents fed back into the checks |

[editorial]

The rungs are this guide's grouping. They follow the progression Anthropic
gives for loops, where you hand off first the check, then the stop
condition, then the trigger, then the prompt itself.
[source: blog-anthropic-getting-started-with-loops, Claim 8] [emerging]

### Each rung is earned

Autonomy is granted per kind of task, on evidence, and it can be withdrawn.
"Back pressure is the rule that you can only hand a loop as much autonomy as
you can cheaply and reliably verify, and not one inch more."
[source: blog-addyosmani-software-factories-light-dark, Claim 5] [emerging]
"Teams at Anthropic grant agents autonomy in proportion to demonstrated
reliability, then expand it deliberately".
[source: blog-anthropic-human-agent-teams, Claim 9] [emerging]

The Claude Code team's account of how some files reached AI-only review
shows what the evidence looks like: "In the beginning we had human review
for everything, and then increasingly we would say, okay, for code changes
that touch these files, code review is catching 100% of the issues there —
so we actually don't need a human manually reviewing those." Pull requests
that caused incidents went into an eval set for the reviewer.
[source: blog-simonwillison-cat-thariq-fireside-chat, Claim 5] [settled]

### What has to be in place

Above rung 1 nobody is watching each step, so four things take your place.
[editorial]

1. **A goal a machine can check.** "A loop can earn itself fully automated
   status only if the check is cheap, runs at high frequency, and relies on
   something that can't be easily faked out."
   [source: blog-addyosmani-software-factories-light-dark, Claim 8] [emerging]
2. **Limits that do not depend on the agent's judgment.** An unattended
   agent's permissions are granted in advance, because "nobody is there" to
   approve a prompt.
   [source: blog-claude-dev-building-effective-agent-automations, Claim 13] [emerging]
   The boundary therefore has to be the environment: "A sandbox is a
   protection that doesn't depend on any model's judgment."
   [source: blog-primeradiant-external-sandboxes-coding-agents, Claim 2] [emerging]
   See [Guardrails](guardrails.md).
3. **Verification by something other than the agent that did the work**: an
   evaluator for the stop condition, a reviewer with fresh context for the
   diff.
   [source: blog-anthropic-getting-started-with-loops, Claims 3, 6] [emerging]
   See [Verification](verification.md).
4. **A spend limit.** One team's starting point is a per-run cap at three to
   five times a normal run, with a warning attached: "A run that hits its
   cap pauses instead of failing, so a cap set too low looks like a brief
   that went quiet."
   [source: blog-claude-dev-building-effective-agent-automations, Claim 11] [anecdotal]
   See [Economics](economics.md).

### How mature each rung is

Rung 1 is the baseline every harness ships: "Every prompt you send starts a
manual loop with you directing each turn."
[source: blog-anthropic-getting-started-with-loops, Claim 2] [settled]
Rung 2 is established for narrow, well-defined work; in about 210 replies to
Orosz, triggers and scheduled jobs were the common uses, and "Several devs
reject looping after trying it."
[source: blog-pragmaticengineer-orosz-loop-engineering, Claims 6, 8] [anecdotal]
Rung 3 is emerging and is bounded by your attention: "your cognitive
bandwidth doesn't parallelize in the same way."
[source: blog-addyosmani-own-the-outer-loop, Claim 8] [emerging]

Rung 4 is reported mostly by AI labs and vendors about themselves. OpenAI
lets areas of its codebase opt in to an agent that auto-approves low-risk
pull requests.
[source: blog-pragmaticengineer-orosz-openai-software-factory, Claim 12] [emerging]
Review policies also vary by team and over time. [Teams](teams.md#decide-who-may-merge-per-area-by-risk) tracks the September account and later opt-in policies together. [editorial]
Not every team needs it: "you can get surprisingly far with your stock
coding harness", and a factory helps "when this system needs to be
repeatable and event-driven".
[source: blog-addyosmani-human-judgment-relocates, Claim 1] [anecdotal]

### The rule

The ladder is not a maturity score. Anthropic's own advice is "start with
the simplest solution and use these patterns selectively."
[source: blog-anthropic-getting-started-with-loops, Claim 9] [settled]
The same engineer can run a lint fix at rung 4 and an authentication change
at rung 1 on the same afternoon.
[editorial]

**Rule:** Autonomy is earned by what a machine can check. Move a kind of
task up a rung only when its goal can be verified by a machine, the agent
runs inside limits that do not depend on its judgment, and that kind of task
has a record of passing verification on the rung below. Move it back down
when reverts or incidents rise. A vendor saying its product can run
unattended is not a record on your codebase.
[source: blog-addyosmani-software-factories-light-dark, Claims 5, 8; blog-anthropic-human-agent-teams, Claim 9; blog-primeradiant-external-sandboxes-coding-agents, Claim 2] [emerging]

---

## Summary: Six Principles

| # | Principle | One-line test |
|---|-----------|---------------|
| 1 | Verification over generation | Did a machine check this, and did a person review it if the blast radius calls for one? |
| 2 | Specification quality is leverage | Could a machine tell when this task is done? |
| 3 | Deterministic tools for deterministic work | Can a tool or a hook enforce this? Then it is not a sentence in the instruction file. |
| 4 | Context is a budget | Does the current task need this loaded? |
| 5 | The comprehension work is the job | Can someone explain this part of the system well enough to direct the next change? |
| 6 | Autonomy is earned by what a machine can check | What evidence moved this kind of task up the [ladder](#the-autonomy-ladder)? |

---

*Sources for this chapter:
blog-addyosmani-agentic-code-review,
blog-addyosmani-agentic-skill-decay,
blog-addyosmani-audit-agent-files,
blog-addyosmani-human-judgment-relocates,
blog-addyosmani-intent-debt,
blog-addyosmani-own-the-outer-loop,
blog-addyosmani-practical-loop-engineering,
blog-addyosmani-software-factories-light-dark,
blog-anthropic-claudecode-quality-postmortem,
blog-anthropic-context-engineering-claude-5,
blog-anthropic-getting-started-with-loops,
blog-anthropic-how-contain-claude,
blog-anthropic-human-agent-teams,
blog-anthropic-steering-claude-code-mechanisms,
blog-claude-dev-building-effective-agent-automations,
blog-claude-dev-claude-code-team-code-review,
blog-claude-dev-hegazy-prs-doubled-every-45-days,
blog-pragmaticengineer-orosz-code-review-approaches,
blog-pragmaticengineer-orosz-horthy-context-engineering,
blog-pragmaticengineer-orosz-loop-engineering,
blog-pragmaticengineer-orosz-openai-software-factory,
blog-pragmaticengineer-orosz-pocock-ai-skills,
blog-primeradiant-external-sandboxes-coding-agents,
blog-simonwillison-cat-thariq-fireside-chat,
blog-simonwillison-litt-understand-to-participate,
blog-thoughtworks-kumar-govindarasu-sonawane-human-in-the-loop-not-enough,
blog-thoughtworks-sonawane-context-rot-in-ai-agents,
failure-jepsen-particledb-llm-assisted-database,
paper-gloaguen-agentsmd-effectiveness,
paper-lulla-agentsmd-efficiency,
practitioner-getsentry-sentry,
practitioner-mikelane-pytest-test-categories*

*Last updated: 2026-12-12*
