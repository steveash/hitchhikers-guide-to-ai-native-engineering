# Teams: Rollout, Roles and Comprehension

> Going from one engineer using agents well to a team doing it is mostly
> organisational work. Put checks a machine can run in place first. Share one
> harness and let the client vary. Widen the rollout as fast as your
> verification capacity allows, decide who may merge area by area, and keep a
> named human accountable for every outcome. The agent-era evidence for this is
> self-reported by a handful of well-resourced companies; the measured studies
> are older and describe IDE assistants. This chapter says which is which.

What adoption costs, and how to measure whether it pays off, is in
[Economics](economics.md). How to review AI-written code is in
[Verification](verification.md#code-review-when-ai-wrote-it). The rungs of
autonomy are defined in [Principles](principles.md#the-autonomy-ladder).

---

## What the Evidence Is, and How Old

The chapter rests on two layers of evidence that differ in strength and age.

### Agent-era accounts (May to December 2026)

These are first-party posts and on-site reporting from organisations where
agents write most of the code: Anthropic, OpenAI, Ramp, Coinbase, PayPal, and
a Thoughtworks practitioner retreat. They agree on three things.

**Adoption saturates quickly once the tool is good.** Ramp (about 300
engineers) reports that its in-house agent "is used by 99% of devs at Ramp",
up from 75% in August.
[source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claim 11] [anecdotal]
Fiona Fung, Anthropic's Director of Engineering for Claude Code, wrote in
June: "I don't think I've seen a non-Claude-assisted commit in the last four
months".
[source: blog-anthropic-ai-native-engineering-org, Claim 11] [emerging]
OpenAI reports that a goal setting for long-running tasks took Codex adoption
from 60% to 90% between April and May 2026.
[source: blog-pragmaticengineer-orosz-openai-software-factory, Claim 4] [emerging]

**Writing code stops being the constraint; checking it takes over.**

> "On the Claude Code team, writing code, writing tests, and refactoring
> rarely slows us down anymore. But the bottlenecks didn't go away when
> agentic coding took away the actual need to type code. Verification, code
> review, and security took their place."
> [source: blog-anthropic-ai-native-engineering-org, Claim 1] [emerging]

The Thoughtworks retreat report puts the same finding first in its list of
five: "Code generation is no longer the bottleneck — verification is."
[source: blog-fowler-fragments-2026-07-21, Claim 1] [emerging]

**More output is not more delivery.** Orosz's summary of Ramp: "the number of
product releases stayed flat while Ramp spent more on AI, even as engineers
commit 6x as much code versus before." Only the article's free preview was
read for this guide, so what counts as a "release" is not known.
[source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claim 12] [anecdotal]
The retreat report names the mechanism: teams find that "while developer
throughput has exploded, overall cycle time hasn't improved; this is because
decision-making and specification clarity are now the constraint."
[source: blog-fowler-fragments-2026-07-21, Claim 5] [emerging]
At Anthropic, "The average engineer actually spends more time coordinating
than on implementation!"
[source: blog-pragmaticengineer-orosz-lesse-how-anthropic-builds-software-2026, Claim 9] [anecdotal]
Fung's warning to other leaders: "Don't confuse throughput with success."
[source: blog-anthropic-ai-native-engineering-org, Claim 12] [emerging]

Every figure above is self-reported, by AI labs or well-funded technology
firms that had strong engineering practices before agents arrived. No
controlled study of an agent-era team rollout is in this guide's corpus. Read
the accounts as what is possible under good conditions.
[editorial]

### The IDE-era baseline (2025 to early 2026)

The measured studies are older and describe a different tool: an assistant
inside an editor, with a person accepting each change.

- **Miller et al.** (MSR '26, peer-reviewed; 806 open-source projects that
  adopted Cursor, 1,380 matched controls): lines added rose 281% in the first
  month and 48% in the second, then the gain disappeared, while cognitive
  complexity rose 41.6% and stayed up.
  [source: paper-miller-speed-cost-quality, Claims 1, 2, 4] [stale]
- **Anthropic's internal study** (132 surveys, 53 interviews, 200,000 Claude
  Code transcripts, February to August 2025): engineers used Claude in 60% of
  their work, and more than half said they could fully delegate only 0-20% of
  it.
  [source: research-anthropic-ai-transforming-work, Claims 1, 4] [stale]
- **The Pragmatic Engineer survey** (n=906, January-February 2026): 70% of
  respondents used two to four AI tools at once, and staff+ engineers were
  the heaviest agent users (63.5%, against 49.7% for regular engineers).
  [source: survey-pragmaticengineer-ai-tooling-2026, Claims 2, 3] [stale]

Earlier versions of this chapter were built on these three sources. They are
still the only measured ones, and they are a year old and about a different
way of working. Use them as the baseline for what happened when teams adopted
AI assistance without quality automation, not as a forecast for agents.
[editorial]

---

## Start with the Harness

### Standardize the harness, not the client

Teams tend to standardize the tool ("everyone uses X") and leave the harness
personal ("write your own instruction file"). Do the opposite.

The client layer is not stable enough to standardize on. In the early-2026
survey, 70% of respondents already used two to four tools at once.
[source: survey-pragmaticengineer-ai-tooling-2026, Claim 2] [stale]
As of April 2026 Shopify ran several clients in parallel as deliberate
policy.
[source: blog-bvp-shopify-ai-playbook, Claim 1] [stale]
Ramp set "no mandates on any specific tools to use" and still reached 99%
adoption.
[source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claims 11, 14] [anecdotal]
A client can also lose its models for reasons unrelated to your team. In
August 2026 OpenAI gave notice, under a change-of-control clause triggered
by Cursor's acquisition, that "we intend to wind down our contract providing
OpenAI models to Cursor, with a proposed shutoff date of November 12, 2026."
[source: blog-openai-cursor-spacex-decision, Claims 1, 4] [settled]

Leaving the harness to each team fails in the other direction. Ramp lists
"every team building their own harness" among the things that did not work,
and has started consolidating duplicate efforts.
[source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claims 13, 14] [anecdotal]

| Layer | Standardize? | Why |
|-------|--------------|-----|
| Model gateway (one route for every model call) | Yes | Spend, audit and model choice in one place |
| Instruction files, commands, skills | Yes, in a tool-agnostic format | Survive a change of client |
| Permissions and hooks | Yes | Enforcement cannot be per-person (see [Guardrails](guardrails.md)) |
| Lint, format, typecheck and test commands | Yes | The agent must be able to check its own work |
| Which client wraps the API | No | Preference; changes too often to fix |
| Aliases, editor and terminal setup, notes | No | Personal ergonomics |

[editorial]

**Rule**: Standardize the gateway, the instruction files, the permissions
and the check commands. Leave the choice of client to the engineer.
[source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claims 13, 14] [anecdotal]
[source: blog-bvp-shopify-ai-playbook, Claims 1, 2] [stale]

### Put one gateway in front of every model call

Shopify routes all AI requests through a single LLM proxy.
[source: blog-bvp-shopify-ai-playbook, Claim 2] [stale]
Ramp built a router in 2023 and sends every call from its agent through it,
which lets it track usage by model, provider, cost and team.
[source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claim 2] [anecdotal]

The gateway is what makes client freedom affordable: spend limits, audit
logs and model switches happen in one place whatever the engineer runs. A
large organisation builds one, a mid-sized team buys one, and a small team
gets most of the benefit from one shared secrets store that every client
reads its keys from. Budgets and spend data are in [Economics](economics.md).
[editorial]

### Keep instruction files tool-agnostic

Sentry's `CLAUDE.md` is 11 bytes:

```
@AGENTS.md
```

All guidance lives in `AGENTS.md` files (root and subdirectories), and an
`agents.toml` declares both supported clients:

```toml
agents = ["claude", "cursor"]
```

[source: practitioner-getsentry-sentry] [stale]

The file keeps working when the team adds a third tool or drops the first.
What goes inside it is covered in [The Harness](harness.md). [editorial]

### Put quality automation in before the agents

Ramp is the clearest agent-era example. Static analysis, unit tests and an
end-to-end suite of about 3,500 tests, running in about five minutes at
roughly 0.1% flakiness, were in place before the agents; the end-to-end work
began around 2022. Ramp's coding agent, its AI reviewer and its adversarial
test agent all run on top of those gates.
[source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claim 4] [emerging]

Thoughtworks states the general form: "AI amplifies the foundations already
in place. Teams with strong engineering practices can move faster because
they have mechanisms for validating and controlling change; weak foundations
simply allow problems to scale faster too."
[source: blog-thoughtworks-xu-path-to-ai-first-organization, Claim 13] [anecdotal]

The IDE-era measurement agrees. Miller et al. found that AI assistance
amplified a project's existing velocity-quality dynamics; it did not add
more quality problems than a project moving at the same speed without it.
[source: paper-miller-speed-cost-quality, Claim 6] [stale]

**Counter-evidence**: "gates first, then agents" is the reporter's reading
of Ramp's history; it was not tested against the other order.
[source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claim 4] [emerging]

**Rule**: Before widening a rollout, confirm the repository can run lint,
format, typecheck and tests from documented commands the agent will find,
and that the suite is fast and stable enough to run on every agent change.
[source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claim 4] [emerging]

---

## Verification Capacity Sets the Pace

Once agents write the code, the amount of change a team can absorb is set by
how much it can check, and how much of that a person must do depends on
whether a machine can do it instead. [editorial]

In Anthropic's 2025 study, more than half of engineers said they could
fully delegate only 0-20% of their work.
[source: research-anthropic-ai-transforming-work, Claim 4] [stale]
By late 2026 the same company had rewritten its Messages API from Python to
Rust with engineers closely reading an estimated 20% of the generated code.
The old API served as the test oracle: the new one shadowed it "until all
responses were identical".
[source: blog-pragmaticengineer-orosz-lesse-how-anthropic-builds-software-2026, Claims 3, 4] [anecdotal]
The 20% is one lead's estimate, and it applies where an exact behavioural
oracle exists. Most product work has none. The 2025 delegation figure has
not been re-measured in the corpus, so treat neither number as current.
[editorial]

### Decide who may merge per area, by risk

Earlier versions of this chapter said the most credible adopters do not
allow autonomous merges, on the strength of Shopify's April 2026 position:
"Shopify is not yet at the place where we allow AI to check in code
automatically into the repos."
[source: blog-bvp-shopify-ai-playbook, Claim 3] [stale]

That is no longer the leading practice. By autumn 2026 three teams at two
companies describe approving or merging some changes without a person, each
scoped by risk:

- **OpenAI** classifies changes by risk. "Low-risk changes follow an easier
  path; areas of the codebase can opt in to an agent that will auto-approve
  low risk PRs". High-risk changes get more AI reviews or a mandatory human
  review.
  [source: blog-pragmaticengineer-orosz-openai-software-factory, Claim 12] [emerging]
- **The Claude Code team** has a classifier set the approval tier from the
  change: low risk needs no person, medium one, high two. "The change sets
  the tier, not the author." Low risk means docs, copy, internal-only
  changes and additions behind a flag. Only authors on a trusted list are
  eligible for the lighter paths.
  [source: blog-claude-dev-claude-code-team-code-review, Claim 7] [emerging]
- **Anthropic's platform team** lets mechanical changes skip human review;
  for flaky-test fixes, "another Claude does the review, then merges and
  deploys it."
  [source: blog-pragmaticengineer-orosz-lesse-how-anthropic-builds-software-2026, Claim 6] [anecdotal]

Ramp has not gone that far. Its agents review and route each PR, a human
still clicks deploy, and the no-human path for low-risk changes is an
experiment: "So far, these are not live".
[source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claim 6] [emerging]
[source: blog-pragmaticengineer-orosz-how-ramp-builds-with-ai, Claim 7] [anecdotal]

Two conditions travel with the autonomy. Accountability does not move: "A
person is accountable for every change that ships, whoever typed it", and
"An agent's approval never counts as a person's, either."
[source: blog-claude-dev-claude-code-team-code-review, Claims 8, 13] [emerging]
And the outcome is watched: "Revert and incident rates are the guardrail: if
they rise, we haven't saved human time, we've only moved it."
[source: blog-claude-dev-claude-code-team-code-review, Claim 1] [emerging]

**Counter-evidence**: the safety valve is unfinished even at the team that
built the tool. "We don't yet have circuit breakers that tighten approval
when those numbers move; engineers here want them before more code moves to
zero-human merges."
[source: blog-claude-dev-claude-code-team-code-review, Claim 14] [anecdotal]
The practice is also weeks old. In September 2026 one Anthropic engineer
told Orosz that there "a human merges even low-risk changes"; the two
Anthropic accounts above were published in October and November.
[source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 7] [anecdotal]
Elsewhere, review volume has outrun reviewers with no such design. One
startup engineer told Orosz: "Everyone is playing the theater of doing
reviews".
[source: blog-pragmaticengineer-orosz-state-of-tech-industry-2026, Claim 11] [emerging]

**Our take** [editorial]: "Can agents merge?" is not one switch for the
organisation. It is a decision per code area, taken after you have classified
risk and have checks in that area that are hard to fake. A human on every
change produces review theater at agent volume; a human on none removes the
control where it matters.
[Verification](verification.md#tier-human-review-by-blast-radius) covers how
to draw the tiers; the [autonomy ladder](principles.md#the-autonomy-ladder)
defines the rungs.

**Rule**: Set merge autonomy per code area from the risk of the change.
Start every area at human review, let an area opt in to agent approval only
for change types you have written down as low-risk, keep a named person
accountable for each change, and tighten the tier when the revert or
incident rate moves.
[source: blog-pragmaticengineer-orosz-openai-software-factory, Claim 12;
blog-claude-dev-claude-code-team-code-review, Claims 1, 7, 13] [emerging]

### What the IDE-era decay does and does not tell you

Miller et al. found the velocity gain from Cursor gone by the third month,
with the complexity increase still there, and identified "quality assurance
as a major bottleneck for early Cursor adopters."
[source: paper-miller-speed-cost-quality, Claims 4, 5] [stale]

Earlier versions of this chapter told teams to expect that curve in their
own rollout. The evidence does not support carrying it over to agents. The
study covers open-source projects adopting an editor assistant, and the
agent-era accounts show volume that keeps rising: the Claude Code team
reports merged PRs more than doubling from June to September 2026 while the
share reverted fell by more than 40% (self-reported, no control group).
[source: blog-claude-dev-claude-code-team-code-review, Claim 1] [emerging]
Microsoft's controlled study of its own 2026 rollout of command-line agents
found merged PRs 24% above a synthetic control, with no statistically
detectable fade over 16 weeks.
[source: paper-murphy-hill-microsoft-cli-agents-adoption-impact, Claims 1, 2] [emerging]
Whether the gain fades is recorded as unresolved (C-091 in
`CONTRADICTIONS.md`). The throughput figures, and what to measure over what
window, are in [Economics](economics.md#ide-era-decay-is-a-baseline-not-a-forecast-for-agents).

What carries over is the mechanism: more change exposes whatever quality
practice the project already had. The agent-era pattern to watch for is the
one Ramp reports, where output rises and delivery does not. [editorial]
Complexity rises after agent adoption too, and less where the team had
written down its rules. A study by authors of the Cursor paper re-analyzed
509 repositories that adopted coding agents. Where agents became the main
tool, cognitive complexity rose 52.7% in repositories with no committed AI
configuration and 26.7% in those with at least a rules file, coding-style
document or similar.
[source: paper-denisov-blanch-few-pages-of-markdown, Claim 2, Source Context, Methodology] [emerging]
The design is observational, the two confidence intervals overlap, and the
authors list the confounds themselves: teams that commit configuration may
also have stronger engineering discipline or use stronger models.
[source: paper-denisov-blanch-few-pages-of-markdown, Claim 8] [settled]
Commit volume rose 28 to 38% at every level, so configuration did not cost
speed.
[source: paper-denisov-blanch-few-pages-of-markdown, Claim 1] [emerging]

**Rule**: Before the rollout, commit at least a rules file and a
coding-standards document to each repository agents will work in, and
measure complexity alongside throughput. (Observational evidence; the
configuration may be a marker of discipline rather than its cause.)
[source: paper-denisov-blanch-few-pages-of-markdown, Claims 2, 5] [emerging]

### Pilot with people who can specify and verify

The older data says seniors adopt agents most: staff+ engineers were the
heaviest agent users in the early-2026 survey.
[source: survey-pragmaticengineer-ai-tooling-2026, Claim 3] [stale]

**Debated: is it seniority, or something narrower?** Two authors read the
same Anthropic study of about 400,000 Claude Code sessions differently.
Osmani reports that "having even intermediate expertise about the task that
you were trying to complete increased the chances of you reaching verified
success", without needing "a decade of experience across the stack".
[source: blog-addyosmani-agentic-skill-decay, Claim 5] [emerging]
Kamelman says the study rated expertise by "precision of instruction,
verification behavior, error detection and the ability to redirect the
agent", and concludes "expertise isn't the multiplier; transmissibility is."
[source: blog-thoughtworks-kamelman-unbundling-expertise, Claims 2, 6] [anecdotal]
Neither source note read the study itself.

**Our take** [editorial]: Both readings point away from job title. Choose
pilot engineers who know the problem domain well enough to say what good
looks like, who write precise instructions, and who catch errors. Many will
be senior. A senior who does not check agent output is a worse pilot than a
mid-level engineer who does.

### Spread it by showing, not by mandate

The vendor case studies describe pull, not push. PayPal (8,000 engineers)
seeded the teams building its highest-impact products and let adoption
spread as other engineers saw the results.
[source: blog-cursor-paypal-enterprise-adoption, Claim 1] [emerging]
Coinbase's Senior Director of Engineering used the tool daily himself and
promoted early power users as champions: "You can't tell people to use AI
and expect meaningful change. You have to show them what is possible." He
also ran "agent speedruns", 30-minute sessions in which every developer on
the team ships a PR with the agent. Early sessions produced 50-70 PRs; later
ones more than 500.
[source: blog-cursor-coinbase-agent-first-adoption, Claims 6, 7] [emerging]
OpenAI found that once the product was capable, the limit was awareness:
people learned new uses "from teammates via word-of-mouth". Its response was
skills and plugins built per team and role.
[source: blog-pragmaticengineer-orosz-openai-software-factory, Claims 5, 6] [emerging]
These are vendor case studies and an AI lab describing itself; none reports
a team where the approach failed. [editorial]

Microsoft's rollout data measures the same effect. Engineers whose
skip-level peers were more than 25% users had 216% higher odds of trying
GitHub Copilot CLI, and a direct manager using it raised the odds by 82%.
[source: paper-murphy-hill-microsoft-cli-agents-adoption-impact, Claim 6] [emerging]
Staying with the tool tracked how much an engineer already shipped, not
tenure or level, and prior use of the IDE Copilot predicted trying the CLI
agent but slightly lower retention.
[source: paper-murphy-hill-microsoft-cli-agents-adoption-impact, Claim 7] [emerging]
The authors note the data is cross-sectional, so influence cannot be
separated from similar people clustering together.
[source: paper-murphy-hill-microsoft-cli-agents-adoption-impact, Claim 6] [emerging]

**Rule**: Make use visible, starting with managers and the peers engineers
review with, and judge a pilot by who keeps using the tool after two weeks
rather than by who tried it.
[source: paper-murphy-hill-microsoft-cli-agents-adoption-impact, Claims 6, 7] [emerging]

---

## Model Deprecation Is a Recurring Governance Event

A workflow that pins a model identifier has a shelf life of weeks. On May 1,
2026 GitHub announced that GPT-5.2 and GPT-5.2-Codex would be deprecated in
Copilot on June 1, about seven weeks after it added GPT-5.4.
[source: docs-github-copilot-gpt52-deprecation, Claim 7] [stale]
Admin policy did not migrate by itself: administrators had to enable the
replacement models before the cutover.
[source: docs-github-copilot-gpt52-deprecation, Claim 5] [emerging]

Notice can be zero. On May 7, 2026 GitHub published a changelog entry
labelled "Retired" for Claude Sonnet 4, effective the previous day.
[source: docs-github-copilot-claude-sonnet4-deprecation, Claim 2] [settled]
Watching changelogs cannot protect against a notice published after the
model is gone. A successor already enabled in policy can. [editorial]

A model can also vanish with no successor. In the week of June 13, 2026 a
US export-control directive led Anthropic to shut Fable 5 and Mythos 5 down
globally: "The dependency didn't degrade; it disappeared overnight."
[source: blog-thoughtworks-kamelman-sovereign-ai-dependency, Claim 4] [emerging]
One team "near-entirely reliant on Fable for coding work" switched to Codex
within hours, which worked only because the alternative already ran:
"Resilience architecture that hadn't been built couldn't be improvised at
that moment."
[source: blog-thoughtworks-kamelman-sovereign-ai-dependency, Claim 4] [anecdotal]

A forced switch can also go smoothly. A Thoughtworks team lost access to
Claude through a regional restriction and ran a two-week sprint entirely on
open-weight models (Kimi K3, Kimi K3.1 Pro, DeepSeek V4.1 Flash). Velocity
was about 28% above its pre-AI level, against about 25% over its previous 25
AI-assisted sprints, and cycle time about 3.3 days against 3.4.
[source: blog-thoughtworks-jiang-open-weight-models-software-delivery, Claim 7, Concrete Artifacts] [anecdotal]
The author adds that "one sprint isn't enough to draw general conclusions".
The team was experienced, had just adopted explicit spec, plan and build
stages, and planned slightly less work than usual.
[source: blog-thoughtworks-jiang-open-weight-models-software-delivery, Claim 7] [anecdotal]
To learn whether yours would cope, run one ordinary sprint on the fallback
before you need it. [editorial]

The standing advice from The Batch, after four flagship launches in about
three months: "Developers should design their software stacks to swap models
as easily as bumping a dependency."
[source: blog-thebatch-gpt55-hallucination-kimi-k26, Claim 4] [stale]
Nadella says the same from the vendor side: keep "the harness, memory, and
model" uncoupled "so that they can be changed with ease", and build private
evals to choose and upgrade models.
[source: blog-pragmaticengineer-orosz-nadella-software-engineering-after-cheap-code, Claim 6] [emerging]
A model change is a change to the thing producing your code. Re-run your
own evals on the replacement before it becomes the default; see
[Evals](evals.md#re-run-evals-when-the-model-changes). [editorial]

**Rule**: Treat model identifiers as versioned dependencies. Keep them out
of scripts and CI jobs where a routing or policy layer can hold them, enable
the next generation in admin policy before any notice arrives, and keep a
second provider that you exercise on real work, so a retirement or outage is
a configuration change.
[source: docs-github-copilot-gpt52-deprecation, Claims 5, 7;
docs-github-copilot-claude-sonnet4-deprecation, Claim 2;
blog-thoughtworks-kamelman-sovereign-ai-dependency, Claim 4] [stale]

---

## How Roles Are Changing

The evidence in this section is thinner than elsewhere in the chapter:
self-descriptions from a few companies, one consultancy essay and one
retreat report. It shows what some leading teams have done. It does not show
that the changes cause better outcomes. [editorial]

### Who judges and who verifies

Thoughtworks describes the shift as "from execution to judgment": the human
contribution becomes "deciding what to delegate, evaluating outputs and
determining when intervention is required."
[source: blog-thoughtworks-xu-path-to-ai-first-organization, Claim 5] [anecdotal]
The Claude Code team lists the decisions its people keep: whether to build
something, risky code, architecture, reading the evidence the checks
produce, and owning the outcome.
[source: blog-claude-dev-claude-code-team-code-review, Claim 13] [emerging]

Review splits by kind of judgment. On the Claude Code team the AI reviewer
handles style, linting, bug-catching and added tests; people are brought in
for expertise: legal for risk tolerance, domain experts for trust boundaries
and security-sensitive code, product and design for taste.
[source: blog-anthropic-ai-native-engineering-org, Claim 6] [emerging]
Code owners still own the standard: they write the file that tells the AI
reviewer what failure looks like in their area.
[source: blog-claude-dev-claude-code-team-code-review, Claim 4] [anecdotal]
Whoever prompted a change is a required reviewer of it.
[source: blog-claude-dev-claude-code-team-code-review, Claim 8] [emerging]

### Who owns the agent platform

Somebody has to own the shared harness, and the accounts differ on who.
Coinbase created a dedicated group: "These developers are carved off from
the product roadmap and are tasked solely with increasing engineering
velocity with internal tooling."
[source: blog-cursor-coinbase-agent-first-adoption, Claim 8] [emerging]
Ramp began with no central AI team and is now consolidating the duplicate
harnesses that produced.
[source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claims 13, 14] [anecdotal]
At Anthropic, product engineers themselves spend "a lot more time building
tools that help them to accelerate their own work."
[source: blog-pragmaticengineer-orosz-lesse-how-anthropic-builds-software-2026, Claim 11] [anecdotal]

**Rule**: Name an owner for the shared harness and gateway, with time that
product deadlines cannot take back. (One company's named role and one
company's trouble without it; no comparison of outcomes exists.)
[source: blog-cursor-coinbase-agent-first-adoption, Claim 8;
blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claims 13, 14] [anecdotal]

### Team shape, hiring and performance

Small teams persist where systems need owners. "Teams at Anthropic are still
two-pizza teams of around 5-8 people", sized to understand a system and
staff its on-call rotation, even though a single project often has no more
than two people on it.
[source: blog-pragmaticengineer-orosz-lesse-how-anthropic-builds-software-2026, Claim 10] [anecdotal]
[source: blog-pragmaticengineer-orosz-state-of-tech-industry-2026, Claim 10] [anecdotal]

Performance measures move from output to impact. "Ramp focuses on business
and customer impacts, not on the number of pull requests."
[source: blog-pragmaticengineer-orosz-how-ramp-builds-with-ai, Claim 11] [anecdotal]
Hiring moves the same way. The Claude Code team looks for product sense and
deep systems expertise: "What I index on less, on the other hand, is raw
throughput; the models handle that."
[source: blog-anthropic-ai-native-engineering-org, Claim 9] [emerging]

### Domain experts move closer to the work

Carta Healthcare replaced a rules-and-NLP extraction pipeline with an
LLM-based one, and with it the data-science step between a clinician's
explanation and a shipped change: "Instead of spending weeks translating
that into data science models and custom code, we use that feedback directly
in the prompts. What used to take months of engineering and QA per registry
now ships in a week."
[source: blog-anthropic-carta-healthcare-context-engineering, Claim 7] [stale]
On the Claude Code team, "Our PMs code a lot now".
[source: blog-anthropic-ai-native-engineering-org, Claim 8] [emerging]

**Counter-evidence**: this has a limit and a cost. Orosz asked AI labs and
startups and "did not find any single company where PMs/designers/non-technical
people ship to production!"
[source: blog-pragmaticengineer-orosz-state-of-tech-industry-2026, Claim 15] [anecdotal]
The Thoughtworks retreat describes a team where a product manager and a
designer shipped features with agents while the engineer did cleanup. It was
productive, and leadership saw it as "a disaster in the making".
[source: blog-fowler-fragments-2026-07-21, Claim 5] [emerging]

**Rule**: Where expertise lives in natural language (clinical, legal,
compliance, content rules), let domain experts change prompts and rules
directly, and keep an engineer accountable for what reaches production.
[source: blog-pragmaticengineer-orosz-state-of-tech-industry-2026, Claim 15] [anecdotal]
[source: blog-anthropic-carta-healthcare-context-engineering, Claim 7] [stale]

### Junior hiring: the evidence is contested

**The case that agents are closing the entry level.** Indeed Hiring Lab
data shows junior and standard tech postings down 34% since early 2020,
against 19% for senior and manager roles. A Stanford Digital Economy Lab
follow-up found a 16% relative employment decline through October 2025 for
the most AI-exposed workers aged 22-25.
[source: blog-addyosmani-earning-taste-judgment, Claim 4] [emerging]
Microsoft's Russinovich and Hanselman argue that agents "help senior
developers while robbing juniors of theirs and narrowing the pyramid".
[source: blog-addyosmani-earning-taste-judgment, Claim 5] [emerging]
Senior practitioners at the Thoughtworks retreat raised the same fear in at
least six separate sessions: if juniors never struggle with real code and
real incidents, the industry loses its way of growing engineers with
judgment.
[source: blog-fowler-fragments-2026-07-21, Claim 6] [emerging]

**The case against.** Fowler reports organisations treating junior training
as more urgent, not less: "Recent graduates, who are growing up with LLMs,
are often well-suited to figuring this future out." He adds that teaching
juniors is part of how seniors develop.
[source: blog-fowler-fragments-2026-09-29, Claims 11, 12] [anecdotal]
Nadella expects the slowdown to be a temporary effect of teams reorganising,
a prediction with no hiring data behind it. Microsoft and Carnegie Mellon
have started a preceptorship, borrowed from nursing, that pairs experienced
engineers with newer ones; no outcomes are published.
[source: blog-pragmaticengineer-orosz-nadella-software-engineering-after-cheap-code, Claims 9, 10] [anecdotal]
At Anthropic, new engineers "ship real code now within their first week".
[source: blog-anthropic-ai-native-engineering-org, Claim 11] [emerging]

**Our take** [editorial]: The postings figure starts in 2020, before agents,
and the employment figure ends in October 2025, before most of the change
this chapter describes. The reassurance on the other side is opinion and one
new programme, and no source compares teams that kept hiring juniors with
teams that stopped. Both sides agree that learning by doing the routine work
no longer happens by default. If you hire juniors, design their practice on
purpose ([Comprehension Debt](#comprehension-debt) lists how), and do not
expect agents to make a junior perform as a senior: checking agent output is
the skill a junior has had least time to build.

---

## Comprehension Debt

Comprehension debt is the gap between the code a team owns and the code its
people understand. Agents widen it by default, because writing the code was
how engineers used to build the understanding.
[source: blog-addyosmani-agentic-skill-decay, Claim 1] [anecdotal]

### What has been measured

A randomized controlled trial by Anthropic had 52 mostly junior engineers
learn the Python library Trio with and without an AI assistant in a chat
sidebar. The assisted group scored 50% on a quiz taken straight after the
task; the group working by hand scored 67% (Cohen's d=0.738, p=0.01).
[source: paper-anthropic-ai-assistance-coding-skills, Claim 1] [emerging]
The assisted group was only about two minutes faster, a difference that was
not statistically significant.
[source: paper-anthropic-ai-assistance-coding-skills, Claim 2] [emerging]
The largest gap was on debugging questions, the skill a reviewer of agent
output needs most.
[source: paper-anthropic-ai-assistance-coding-skills, Claim 3] [emerging]
The study does not show long-term skill loss: "Whether immediate quiz
performance predicts longer-term skill development is an important question
this study does not resolve."
[source: paper-anthropic-ai-assistance-coding-skills, Claim 9] [settled]
The authors expect agentic tools such as Claude Code to have a larger effect
than the chat sidebar they tested, but they did not measure this.
[source: paper-anthropic-ai-assistance-coding-skills, Claim 7b] [anecdotal]

A second study tested an editing agent directly. Fifty-four computer-science
students built a small web game with either an Aider-based agent or a
chatbot limited to snippets of five lines or fewer. The agent users finished
the first task faster and more accurately but understood their own code
substantially less (p < 0.002, d > 0.80).
[source: paper-balepur-impaired-programming-agents-student-comprehension, Claim 1] [emerging]
When both groups then had to extend the code without an agent, the agent
users' advantage had largely gone.
[source: paper-balepur-impaired-programming-agents-student-comprehension, Claim 2] [emerging]
They knew it: agent users rated "I understand how my code works" 3.3 out of
5 against 4.2 for chatbot users, yet still preferred the agent for new tasks.
[source: paper-balepur-impaired-programming-agents-student-comprehension, Claim 7] [emerging]
Both studies used learners on one short task, and the second is a preprint
that has not been peer reviewed. They agree on the direction, and the second
shows that people will not opt out of the agent on their own account.
[editorial]

A Wharton study that Osmani cites alongside it found the confidence problem
that makes the gap hard to see from inside: "When the AI was wrong, nearly
three-quarters of people accepted it anyway, and felt more confident than
they would have without the AI."
[source: blog-addyosmani-own-the-outer-loop, Claim 6] [emerging]

The people closest to the tools say the same. Anthropic engineers in the
2025 study: "When producing output is so easy and fast, it gets harder to
actually take time to learn something." They also named the supervision
problem: overseeing an agent takes the skills that erode when you lean on
one.
[source: research-anthropic-ai-transforming-work, Claim 8] [stale]
Shopify's VP of Engineering: "The brain is a muscle. If you stop using your
brain — it will atrophy."
[source: blog-bvp-shopify-ai-playbook, Claim 8] [stale]

Delivery metrics miss all of this. "When a task is finished, it doesn't
necessarily mean that you have learned something."
[source: blog-addyosmani-agentic-skill-decay, Claim 3] [anecdotal]
The debt shows when the agent is unavailable, when a bug crosses ten files,
or when a new joiner asks why something works the way it does. [editorial]

### Debated: does anyone need to read the code?

Some of the teams furthest along have stopped reading most of it. A Ramp
platform engineer: "Engineers own systems of which they have not read the
code."
[source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claim 8] [anecdotal]
The Claude Code team no longer relies on review to spread understanding:
"When someone wants to understand a part of the codebase, they ask Claude to
write an explainer for exactly that slice." Nobody has measured whether
understanding survives this.
[source: blog-claude-dev-claude-code-team-code-review, Claim 15] [anecdotal]

**Our take** [editorial]: These reports come from teams with fast,
trustworthy automated checks, and they are testimony, not measurement. The
studies above measured the opposite outcome in learners. The two fit together
if the question is asked per area, like merge autonomy. Where a machine can
prove behaviour, reading every line is not what protects you. Where it
cannot, somebody on the team has to be able to debug the code without the
agent. Decide which areas those are, and name the people.

### What a team can do

**1. Make the author explain the change.** A PR author who cannot say in
their own words what the diff does has not read it; see "The author who
never read the diff" in [Verification](verification.md). [editorial]

**2. Use the agent to ask, not only to delegate.** Within the assisted
group in the Anthropic trial, "the strong results came from those who asked
conceptual questions and requested explanations rather than treating the
model as a code vending machine."
[source: blog-addyosmani-agentic-skill-decay, Claim 4] [settled]
The primary report breaks this down by how people worked. Participants who
generated code and then asked the AI follow-up questions about it averaged
86% on the quiz; those who handed the task over averaged 39%, and those who
used the AI to debug their errors averaged 24%. Each pattern covers two to
seven people, and the authors draw no causal link.
[source: paper-anthropic-ai-assistance-coding-skills, Claims 5, 6, Concrete Artifacts] [anecdotal]
The agent study points the same way on prompting. Users who restated the
task's criteria as code syntax understood the most, and users who pasted the
criteria into the prompt unchanged understood less. But the six users who
asked the agent to explain the codebase scored lowest of all, so an
explanation request is no guarantee.
[source: paper-balepur-impaired-programming-agents-student-comprehension, Claim 4] [anecdotal]
The habit both results support is to generate first and then check your own
understanding against the code, rather than delegating the task outright or
asking for summaries in place of reading. [editorial]
Kent Beck gives one prompt for that check: "I tell the genie to form a
mental model of what I understand & what I don’t & to ask me questions that
will refine that model." He reports "good experiences" but no results, and
says the weakness is that it is an extra step people skip once the feature
is done.
[source: blog-kentbeck-human-need-mastery, Claim 3] [anecdotal]

**3. Review each file instead of accepting everything.** In the agent
study, users who accepted the agent's edits one file at a time scored 0.777
on comprehension. Users who told the agent to apply its edits automatically
scored 0.615, and users who pressed "Accept All" scored 0.664. The groups
were six to twenty self-selected users, so this is a pattern to test on your
own team, not a proven effect.
[source: paper-balepur-impaired-programming-agents-student-comprehension, Claim 5] [anecdotal]

**4. Write the test yourself.** Specifying the expected behaviour before the
agent writes the implementation forces you to understand it. NetPace's
`CLAUDE.md` makes it mandatory:
[source: practitioner-frankray78-netpace] [stale]

```markdown
TDD (Test-Driven Development) is non-negotiable. Every line of
production code must be written in response to a failing test.
```

The benefit comes from the person writing the test. Böckeler's exploratory
eval at Thoughtworks had agents do TDD entirely inside their own loop and
found, on blind judging, "no clearly discernable difference based on TDD
workflow versus no TDD workflow", at roughly 3x to 8.5x the tokens. She has
stopped instructing her agents to do it. Her experiment did not cover tests
written by a person.
[source: blog-fowler-boeckeler-tdd-in-the-agent-loop, Claims 1, 9, 10, Source Context] [anecdotal]
Keep test-first as your own discipline, and check an agent-written suite by
outcome instead; see mutation testing in [Verification](verification.md).
[editorial]

**5. Sort tasks into work and gym when you assign them.** The test
Schneier borrows from Daniel Miessler: if only the output matters, use the agent; if doing the task is how someone
builds a skill the team needs, do not. It applies to delegation too: "If
it's a gym task, it's a waste of everyone's time to give it to an AI because
no one learns or gets stronger as a result." He also explains why leaving
this to individuals fails: nobody is paid to go to the gym.
[source: blog-simonwillison-schneier-work-vs-gym, Claims 10, 11] [anecdotal]

**6. Give juniors designed practice.** The retreat report lists
countermeasures already being piloted: a "design quorum" in which "a senior
leads design conversation while juniors do the actual prompting", and
"explicit non-AI learning exercises with public accountability".
[source: blog-fowler-fragments-2026-07-21, Claim 6] [emerging]

**Rule**: For each area where the team must be able to debug without the
agent, name who holds that understanding and assign them work in it that
they do or specify by hand. Individual discipline will not hold against
delivery pressure.
[source: blog-simonwillison-schneier-work-vs-gym, Claims 10, 11;
blog-addyosmani-own-the-outer-loop, Claim 7] [anecdotal]

---

## Forming the Human-Agent Team

Anthropic's June 2026 guidance treats agents as team members and names what
a team needs for that to work. Its framing is modest:

> "A strong north star, clear roles, strong documentation, a shared bar for
> quality, and room to learn from mistakes are the healthy team habits we've
> known for decades. Agents just make it even more important not to skip them."
> [source: blog-anthropic-human-agent-teams, Claim 11] [settled]

The reason is mechanical. An agent builds its understanding from the text a
team makes searchable, so knowledge that lives in hallway conversations or
private messages does not exist for it.
[source: blog-anthropic-human-agent-teams, Claim 3] [settled]

### Write down the roster and the goal

Without a statement of what each human and each agent owns, "people end up
running fleets of personal AIs on the side, duplicating work and fracturing
the team's context."
[source: blog-anthropic-human-agent-teams, Claim 5] [emerging]
Keep a written roster of every human and every agent with the scope each
owns, next to the shared harness files. [editorial]

Write the team's goal down in the same place. A shared goal lets an agent
test a proposed action before starting it. In Anthropic's example, a tools
team whose goal was to "make product onboarding more helpful" had an agent
propose revised error-message copy, and onboarding success rose the
following week.
[source: blog-anthropic-human-agent-teams, Claim 7] [emerging]

### Separate who uses an agent from who trains it

Asana gives each agent a profile page listing "the people who can use it,
the administrators, instructions, skills, integrations, and permissions."
[source: blog-anthropic-asana-coachable-agents, Claim 3] [anecdotal]
The two lists differ because only one of them can change what the agent
remembers:

```
Anyone:            feedback applies to the current task only
Admins / editors:  can commit feedback to permanent memory, undo it, or delete it
```
*Asana's memory write policy, paraphrased in
[source: blog-anthropic-asana-coachable-agents, Concrete Artifacts] [anecdotal]*

The editors are the owners of the standard the agent applies. Asana's comms
team edits its writing agent; the CPO can draft with it but cannot change how
it behaves.
[source: blog-anthropic-asana-coachable-agents, Claim 5] [anecdotal]
Everyone else is spared the internals: "Not everybody on the team needs to
understand these concepts, like skills and behavior and memory."
[source: blog-anthropic-asana-coachable-agents, Claim 6] [anecdotal]
This is one vendor describing its own product; the post reports no
measurement of whether the split prevents memory drift. [editorial]

**Rule**: For an agent with shared memory, add a "can train" column to the
roster, give it to the people who own the standard the agent applies, and
keep everyone else's feedback scoped to the task (one vendor's reported
practice; untested elsewhere).
[source: blog-anthropic-asana-coachable-agents, Claims 5, 6] [anecdotal]

### Name a human accountable for the outcome

A roster says who does each piece of work. It does not say who answers if
the work goes wrong, and only a person can. A Directly Responsible
Individual (Apple's term, defined in GitLab's handbook) is the person
"ultimately accountable for the success or failure of a specific project,
initiative, or activity."
[source: blog-simonwillison-directly-responsible-individuals, Claim 1] [settled]
Willison's position is that an agent should never hold that role, because
"humans can take accountability for their actions where machines cannot."
[source: blog-simonwillison-directly-responsible-individuals, Claim 2] [emerging]
The DRI is not a rubber stamp. The role has "final decision-making power but
should consult and collaborate with relevant stakeholders," and it works
only when it is one person, not "the team" or "the model."
[source: blog-simonwillison-directly-responsible-individuals, Claims 4, 5] [settled]

**Rule**: However much of the work an agent does, assign one named human as
the DRI for the outcome. A task whose only owner is an agent has no owner.
[source: blog-simonwillison-directly-responsible-individuals, Claims 1, 2] [emerging]

### Decide when an agent in a shared channel should speak

Anthropic replaced a per-message yes-or-no classifier in its Slack agent
with a choice among four moves:
[source: blog-anthropic-claude-tag-context-awareness, Claim 2] [settled]

```
Reply inline                        "when the answer is short, verifiable, and
                                     something the channel doesn't already know"
Start deeper work in a thread       "when a message deserves real time"
Route the message to work in flight "when it adds to a workstream Claude
                                     already has open"
Say nothing                         "when nothing is called for"
```
[source: blog-anthropic-claude-tag-context-awareness, Claim 3] [settled]

**Rule**: Specify a channel agent's decision as a choice among a few named
actions that include staying silent, grade it on whether a person was better
placed to answer, and tell the channel on day one how to switch proactive
replies off. (One vendor's design for one product; the taxonomy is the
portable part.)
[source: blog-anthropic-claude-tag-context-awareness, Claims 3, 4, 7] [settled]

### Expand autonomy as reliability is shown

Anthropic's teams "grant agents autonomy in proportion to demonstrated
reliability, then expand it deliberately".
[source: blog-anthropic-human-agent-teams, Claim 9] [emerging]
This is the [autonomy ladder](principles.md#the-autonomy-ladder) seen from
inside a team: a rung is earned by evidence. One way to collect the evidence
is a weekly agent-compiled "lessons & missteps" report.
[source: blog-anthropic-human-agent-teams, Claim 10] [anecdotal]

### Run the pre-launch self-assessment

Anthropic offers five yes/no questions for a team about to work with agents:

```
1. Is all the information and access that agents and humans need
   both public and broadly searchable?
2. Can you write down your team's roster (humans and agents),
   and say what each member owns?
3. Does every human and agent on the team have access to the
   right tools to perform their job?
4. Do you have rubrics or tests for humans and agents to verify
   key work products?
5. Does your team have a clear north star that everyone can
   reference?
```
[source: blog-anthropic-human-agent-teams, Claim 12] [settled]

**Rule**: Before pointing agents at shared team work, answer the five
questions and close every "no" first. An agent cannot fill the gap by
social inference the way a new colleague would.
[source: blog-anthropic-human-agent-teams, Claims 3, 12] [settled]

---

## Common Objections and Real Answers

### "AI tools are a fad"

Not on the adoption evidence. Agent-authored pull requests grew ninefold in
eight months and outnumbered human-authored ones on GitHub in August 2026,
on a GitHub chart Orosz published that does not define "agent-authored".
[source: blog-pragmaticengineer-orosz-state-of-tech-industry-2026, Claim 3] [emerging]
High adoption shows the tools are worth using. It does not show that a given
team uses them well. [editorial]

### "The productivity numbers are inflated"

Often correct, and the reason is what gets counted. Self-reports run high:
Anthropic's engineers self-reported a 50% gain in 2025.
[source: research-anthropic-ai-transforming-work, Claim 2] [stale]
Osmani sets the two kinds of number side by side: "Surveys put the
productivity gain at 25 to 39%. A METR study found experienced developers
going 19% slower on some tasks once you count the time spent checking and
fixing. Both are true."
[source: blog-addyosmani-new-software-lifecycle, Claim 9] [emerging]
The METR study predates this guide's December 2025 source cutoff, so the
corpus holds it only second-hand, and it predates the agents this chapter is
about. Set beside the surveys, it shows that self-reported and measured
figures can disagree. It is not a current estimate, and this chapter no
longer leans on it.
[editorial]

Output counts run high too. Ramp's sixfold rise in commits came with flat
product releases.
[source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claim 12] [anecdotal]
One practitioner's account of unstructured use:

> "Our output has not changed, except maybe a little more speed alongside a
> little more slop. People who do get it to work do so by throwing a lot of
> money at tokens."
> — codingdave
> [source: discussion-hn-agentic-coding-jobs, Claim 10] [stale]

Ask of any productivity claim what it measured, over how long, and against
what comparison. [Economics](economics.md) covers how to measure your own.
[editorial]

### "AI generates worse code"

Mixed. In the IDE-era study, cognitive complexity rose 41.6% and
static-analysis warnings 30.3% after adoption, and stayed up. The mechanism
was more code exposing existing practice, not worse code at a given speed.
[source: paper-miller-speed-cost-quality, Claims 2, 3, 6] [stale]
Agent-era reports conflict. The Claude Code team reports a falling revert
share as volume doubled; Orosz relays practitioners who see quality and
reliability declining, as opinion with no measurement.
[source: blog-claude-dev-claude-code-team-code-review, Claim 1] [emerging]
[source: blog-pragmaticengineer-orosz-state-of-tech-industry-2026, Claim 12] [anecdotal]
A revert rate catches bugs bad enough to roll back, not a slow rise in
complexity. A team can have a flat revert rate and code that is getting
harder to change. [editorial]

### "We'll lose comprehension of our own systems"

The best-supported objection in the chapter, raised by the people building
and deploying the agents. See [Comprehension Debt](#comprehension-debt) for
the measurement, the counter-reports and what to do.
[editorial]

### "I don't want to be forced to use AI"

Organisations differ. As of April 2026 Shopify evaluated "AI-reflexive"
behaviour in performance reviews.
[source: blog-bvp-shopify-ai-playbook, Claim 7] [stale]
Ramp never mandated a tool and reports 99% adoption anyway.
[source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claims 11, 14] [anecdotal]
Coinbase's engineering lead rejects telling people to use AI, and also makes
the speedrun sessions compulsory.
[source: blog-cursor-coinbase-agent-first-adoption, Claims 6, 7] [emerging]
The version to refuse is an expectation to use the tools with no matching
expectation to check their output and keep one's skills.
[editorial]

---

## The Rollout Sequence

Earlier versions of this chapter laid out a 12-month calendar and called it
deliberately slow. The agent-era accounts do not move at that pace: adoption
at OpenAI and Ramp moved in weeks to months (see the top of this chapter),
and PayPal's first teams went from weekly or biweekly deployment to daily
within two weeks of adopting the tool.
[source: blog-cursor-paypal-enterprise-adoption, Claim 2] [emerging]
None of these accounts includes a team that tried the same speed without
strong checks already in place. The sequence below is gated on conditions,
not dates: move to the next step when the exit check passes, whether that
takes a week or a quarter. [editorial]

**Before Step 1: find where work waits, and set two targets.** Anthropic's
adoption guide (2026-12-17, vendor) says: "Find the stage where work waits
the longest, fix it with one team, then move to the next one."
[source: blog-anthropic-ai-native-sdlc-where-to-start, Claim 1] [emerging]
It measures the wait per stage from one to three months of tracker, CI and
PR history, with deploy split into CI, review and release:

```
Stage            | Measure the time from...                                      | Data source
Plan             | Request created -> requirements approved                      | Tracker
Design           | Requirements approved -> spec approved                        | Tracker or design docs
Build and test   | Ready to build -> PR ready for review                         | Tracker and PR history
Deploy: CI       | CI triggered -> final result, including queue time and reruns | CI history
Deploy: review   | PR ready for review -> required approvals complete            | PR history
Deploy: release  | PR merged -> live in production                               | PR history and deployment logs
Maintain         | Problem detected -> fix live in production                    | Incident tracker and deployment logs
```
[source: blog-anthropic-ai-native-sdlc-where-to-start, Claim 13, Concrete Artifacts] [emerging]

Anthropic's guide then pairs one speed number with one quality number, "the second
ensures additional speed doesn't come from reducing the integrity of the
final output".
[source: blog-anthropic-ai-native-sdlc-where-to-start, Claim 6] [emerging]
Its example target: "In the next 30 days, median days from ticket to deploy
will be decreased from 20 to 15 with no increase in regression rate
(reverted PRs divided by total merged PRs)."
[source: blog-anthropic-ai-native-sdlc-where-to-start, Claim 7] [anecdotal]

**Rule**: Before choosing tools, measure the wait at each stage for one
team, and write the goal as a speed target with a revert-rate floor.
[source: blog-anthropic-ai-native-sdlc-where-to-start, Claims 1, 6, 13] [emerging]

**Step 1: Checks a machine can run.**
- Lint, format, typecheck and tests run from documented commands, and the
  suite is fast and stable enough to run on every agent change.
  [source: blog-pragmaticengineer-orosz-inside-ramps-ai-transformation, Claim 4] [emerging]
- *Exit check*: an agent given a small task runs the checks itself, and the
  checks fail when you seed a defect. [editorial]

**Step 2: One shared harness, one gateway.**
- A tool-agnostic instruction file in the repository, every model call
  through one gateway, and a named owner for both.
  [source: practitioner-getsentry-sentry;
  blog-bvp-shopify-ai-playbook, Claim 2] [stale]
- Spend limits before unattended use: see [Economics](economics.md).
  [editorial]
- *Exit check*: two different clients produce a passing change from the
  same repository setup. [editorial]

**Step 3: Pilot with people who can verify, a human on every change.**
- Choose pilots for domain knowledge and checking habits, on the
  highest-value work.
  [source: blog-addyosmani-agentic-skill-decay, Claim 5;
  blog-cursor-paypal-enterprise-adoption, Claim 1] [emerging]
- Turn each correction the pilots make into a lint rule, a type constraint,
  a documentation convention or a test, not a chat message.
  [source: blog-addyosmani-agentic-skill-decay, Claim 10] [anecdotal]
- Do not judge the pilot on its first two weeks. In Cursor's study of
  developer usage, developers "did more of the same" after a model upgrade
  and moved to more complex tasks only "after a lag of 4–6 weeks".
  [source: blog-cursor-better-models-ambitious-work, Claim 2] [stale]
- *Exit check*: revert and incident rates are no worse than before, and a
  baseline for the measures in [Economics](economics.md) exists. [editorial]
  Anthropic's guide sets the same gate for adding teams: "add more teams if
  you hit your speed target while keeping reverts flat."
  [source: blog-anthropic-ai-native-sdlc-where-to-start, Claim 17] [emerging]

**Step 4: Widen to the team.**
- Spread by demonstration: leaders using the tool, pilots as champions,
  short sessions where everyone ships a real PR.
  [source: blog-cursor-coinbase-agent-first-adoption, Claims 6, 7] [emerging]
- Write the roster and name a DRI for each outcome.
  [source: blog-anthropic-human-agent-teams, Claim 5;
  blog-simonwillison-directly-responsible-individuals, Claim 1] [emerging]
- Watch PR cycle time, one of the three signals Anthropic's Claude Code
  team uses to tell whether new norms are holding.
  [source: blog-anthropic-ai-native-engineering-org, Claim 11] [emerging]
- *Exit check*: the review queue is not growing. If it is, review is the
  constraint and more agent output will not help. [editorial]

**Step 5: Tier review by risk, area by area.**
- Classify changes, write down what always needs a person, and let areas
  with strong checks opt in to agent approval for low-risk changes.
  [source: blog-pragmaticengineer-orosz-openai-software-factory, Claim 12;
  blog-claude-dev-claude-code-team-code-review, Claim 7] [emerging]
- *Exit check*: none. This step is reversible by design; tighten the tier
  when revert or incident rates rise.
  [source: blog-claude-dev-claude-code-team-code-review, Claims 1, 14] [anecdotal]

**Continuously.** Name who must understand which areas and protect their
practice ([Comprehension Debt](#comprehension-debt)). Keep a successor model
enabled and a second provider exercised, and re-run evals on every model
change ([Evals](evals.md)). [editorial]

**The demo gap.** Do not benchmark a first month against an expert's
practised workflow. One practitioner tried to copy a demo of parallel
sessions: "He runs multiple sessions in parallel. I tried to replicate that.
It didn't work." What he lacked was the setup behind the demo: worktrees,
ticket-scoped tasks and a planning-first habit.
[source: failure-sukit-parallel-session-ceiling, Lesson 4] [stale]

---

## Summary

| Question | Answer | Evidence |
|----------|--------|----------|
| What comes first? | Checks a machine can run, then a shared harness | Ramp, Dec 2026 (self-reported); Miller et al., IDE era |
| What do we standardize? | Gateway, instruction files, permissions, check commands; not the client | Shopify, Apr 2026; Ramp, Dec 2026; OpenAI-Cursor cutoff, Aug 2026 |
| How fast can we roll out? | As fast as each exit check passes; weeks in the reported cases | PayPal, OpenAI, Ramp (vendor and first-party) |
| Can agents merge? | Per code area, by risk, with a person accountable | OpenAI and Claude Code team, Sep-Oct 2026 (self-reported) |
| Will velocity decay to zero? | Measured for IDE assistants; one controlled agent study found no fade over 16 weeks (unresolved, C-091). Watch for output without delivery | Miller et al.; Murphy-Hill et al., Jul 2026; Ramp |
| Who owns the outcome? | One named human per outcome | Willison; Claude Code team |
| What about comprehension? | Decide where the team must debug unaided; assign that practice | Anthropic RCT (via Osmani); practitioner counter-reports |
| Should we hire juniors? | Contested; no outcome data. If you do, design their practice | Indeed and Stanford data; Fowler; Nadella |

[editorial]

---

*Sources for this chapter:
blog-addyosmani-agentic-skill-decay,
blog-addyosmani-earning-taste-judgment,
blog-addyosmani-new-software-lifecycle,
blog-addyosmani-own-the-outer-loop,
blog-anthropic-ai-native-engineering-org,
blog-anthropic-asana-coachable-agents,
blog-anthropic-carta-healthcare-context-engineering,
blog-anthropic-claude-tag-context-awareness,
blog-anthropic-human-agent-teams,
blog-bvp-shopify-ai-playbook,
blog-claude-dev-claude-code-team-code-review,
blog-cursor-better-models-ambitious-work,
blog-cursor-coinbase-agent-first-adoption,
blog-cursor-paypal-enterprise-adoption,
blog-fowler-boeckeler-tdd-in-the-agent-loop,
blog-fowler-fragments-2026-07-21,
blog-fowler-fragments-2026-09-29,
blog-openai-cursor-spacex-decision,
blog-pragmaticengineer-orosz-code-review-approaches,
blog-pragmaticengineer-orosz-how-ramp-builds-with-ai,
blog-pragmaticengineer-orosz-inside-ramps-ai-transformation,
blog-pragmaticengineer-orosz-lesse-how-anthropic-builds-software-2026,
blog-pragmaticengineer-orosz-nadella-software-engineering-after-cheap-code,
blog-pragmaticengineer-orosz-openai-software-factory,
blog-pragmaticengineer-orosz-state-of-tech-industry-2026,
blog-simonwillison-directly-responsible-individuals,
blog-simonwillison-schneier-work-vs-gym,
blog-thebatch-gpt55-hallucination-kimi-k26,
blog-thoughtworks-jiang-open-weight-models-software-delivery,
blog-thoughtworks-kamelman-sovereign-ai-dependency,
blog-thoughtworks-kamelman-unbundling-expertise,
blog-thoughtworks-xu-path-to-ai-first-organization,
discussion-hn-agentic-coding-jobs,
docs-github-copilot-claude-sonnet4-deprecation,
docs-github-copilot-gpt52-deprecation,
failure-sukit-parallel-session-ceiling,
paper-anthropic-ai-assistance-coding-skills,
paper-balepur-impaired-programming-agents-student-comprehension,
paper-denisov-blanch-few-pages-of-markdown,
paper-miller-speed-cost-quality,
paper-murphy-hill-microsoft-cli-agents-adoption-impact,
practitioner-frankray78-netpace,
practitioner-getsentry-sentry,
research-anthropic-ai-transforming-work,
survey-pragmaticengineer-ai-tooling-2026*

*Last updated: 2027-01-02*
