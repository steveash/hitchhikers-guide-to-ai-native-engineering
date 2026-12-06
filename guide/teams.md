# Teams: Rollout, Roles and Comprehension

> How to go from one person using AI agents to a team doing it consistently.
> The earlier chapters were about getting one engineer's setup right.
> This chapter is about what changes -- and what doesn't -- when you scale that
> to twenty, two hundred, or two thousand. The honest answer: less than vendors
> claim, more than skeptics fear, and almost nothing about it is automatic.

Measuring whether adoption is paying off, and what it costs, is in
[Economics](economics.md). Reviewing AI-written code is in
[Verification](verification.md#code-review-when-ai-wrote-it).

---

## The Empirical Anchor

Before recommending anything, anchor on three numbers from three independent
sources. Every recommendation in this chapter follows from these.

**1. Senior engineers are the heaviest agent users, not juniors.** The
Pragmatic Engineer 2026 AI Tooling Survey (n=906, January-February 2026) found
that staff+ engineers regularly use AI agents at 63.5%, versus 49.7% for
regular engineers, 51.9% for directors/VPs, and 46.1% for engineering managers.
[source: survey-pragmaticengineer-ai-tooling-2026, Claim 3] [stale]

**2. The 60% ceiling is real even at the most AI-aggressive engineering
culture on Earth.** Anthropic's mixed-methods internal study (132 surveys, 53
interviews, 200,000 Claude Code transcripts analyzed via Clio) reports that
Anthropic engineers use Claude in 60% of their work, up from 28% one year prior.
[source: research-anthropic-ai-transforming-work, Claim 1] [stale]

**3. More than half of those same Anthropic engineers say they can only fully
delegate 0-20% of their work to the agent.**
[source: research-anthropic-ai-transforming-work, Claim 4] [stale]

Hold these three numbers in mind for the rest of the chapter. The first one
tells you who to roll out to. The second tells you what "transformation" looks
like (it is not 100%). The third tells you that verification capacity is the
binding constraint -- even at the upper bound of what is possible today.

---

## Start with the Harness

If you take one operational recommendation from this chapter, take this one:
**stop trying to standardize which AI tool your team uses, and start
standardizing the harness underneath the tools.**

The empirical case for this is the multi-tool finding. The Pragmatic Engineer
2026 survey reports that 70% of respondents use 2-4 AI tools simultaneously,
and 15% use 5 or more.
[source: survey-pragmaticengineer-ai-tooling-2026, Claim 2] [stale]

This is not chaotic individual preference; it is a stable pattern across
seniority levels and company sizes. Any team-adoption playbook that mandates a
single tool is fighting the median practitioner reality and will be silently
violated.

Shopify made this an explicit policy. Farhan Thawar, Shopify's VP of
Engineering, describes engineers using Cursor, Claude Code, GitHub Copilot,
OpenAI Codex, and Gemini in parallel by deliberate company choice.
[source: blog-bvp-shopify-ai-playbook, Claim 1] [stale]

The reason is structural: cost control, model flexibility, no procurement
lock-in. The implication for adoption strategy is that the standardization
target moves down the stack, away from the client and toward the harness layer
that all clients consume.

### The harness above the harness

Shopify's architectural answer is an LLM proxy: a centralized infrastructure
layer that routes all AI requests through one control point.
[source: blog-bvp-shopify-ai-playbook, Claim 2] [stale]

The proxy is the layer that survives tool churn. By routing every client
through one gateway, Shopify gets cost analytics, model choice flexibility,
audit logging, and a single point to enforce policy -- without locking
engineers to one client. This is the most architecturally interesting pattern
in our corpus for organizational AI adoption: it makes per-engineer freedom
possible by standardizing the layer engineers do not see.

**Pattern**: Build (or buy) a meta-harness layer. For Shopify-scale
organizations, this is a custom proxy. For mid-sized teams, an off-the-shelf
gateway (LiteLLM, Helicone, Portkey, or equivalent) serves the same purpose
with less infrastructure investment. For solo engineers and small teams, the
equivalent is a single shared `.env` or secrets manager that holds the API
keys all clients consume -- the discipline is "one configuration source," not
"one client."
[source: blog-bvp-shopify-ai-playbook, Claim 2] [editorial]

### Standardize the harness files, not the client

The next layer up the standardization stack is the harness files themselves --
CLAUDE.md, AGENTS.md, slash commands, hooks, settings.json. [The Harness](harness.md)
documents the patterns for getting these right at the project level. The
team-adoption move is to make those files **tool-agnostic** so they survive
the inevitable tool change.

Sentry's pattern is the cleanest example. Their `CLAUDE.md` is 11 bytes:

```
@AGENTS.md
```

All guidance lives in `AGENTS.md` files (root + subdirectories), and an
`agents.toml` declares support for both Claude and Cursor:

```toml
agents = ["claude", "cursor"]
```

[source: practitioner-getsentry-sentry] [stale]

This is the architectural posture the multi-tool reality demands. Putting
guidance in a tool-agnostic file means the file remains useful when your team
adds a third tool, drops the first one, or has half its engineers on Cursor
and half on Claude Code -- which, per the survey, is the median state.

**Caveat**: The team must still operate one of the convergent CLAUDE.md
patterns from [The Harness](harness.md) (thin redirect, hub-and-spoke, monolith, or terse
external) when shaping the actual content of `AGENTS.md`. Tool-agnosticism is
about the file format and naming, not about the content density. A blank
AGENTS.md is no better than no AGENTS.md.
[editorial]

### Stage the harness rollout to match how usage matures

The Anthropic transformation report's most operationally useful behavioral finding (because it comes from instrumented log analysis, not self-report) is the change in *what* engineers use Claude Code for over time.

Between February 2025 and August 2025, feature implementation grew from 14%
to 37% of Claude Code usage, and code design/planning grew from 1% to 10%.
[source: research-anthropic-ai-transforming-work, Claim 6] [stale]

The harness needed for code-design tasks is fundamentally different from the
harness needed for autocomplete. A team that ships an autocomplete-grade
CLAUDE.md and walks away will hit a wall when their engineers try to use the
same harness for feature implementation six months later. The right move is
to stage the harness rollout in three phases that match this trajectory:

| Phase | Dominant usage | Harness focus |
|-------|---------------|---------------|
| Phase 1 (months 1-3) | Refactoring, explanation, debugging | Stack context, surgical LLM-targeting rules, prohibitions |
| Phase 2 (months 3-9) | Feature implementation | Slash commands for repeated workflows, test scaffolding patterns, CI awareness |
| Phase 3 (months 9+) | Design and planning | Skills for domain knowledge, plan templates, architecture-decision context |

[source: research-anthropic-ai-transforming-work, Claim 6;
practitioner-getsentry-sentry] [editorial]

A team that tries to ship Phase 3 content on day one will overwhelm the agent
context budget and the engineers' attention. A team that never expands past
Phase 1 will see usage plateau and engagement decay.

A second timing finding sharpens the rollout schedule. Cursor's behavioral
study with the University of Chicago Booth School (n=500 companies, 8 months,
two model step-changes) measured the lag between a model upgrade and the
visible shift in *what* developers used the model for: low-complexity
messages grew +22% over the period, but high-complexity messages grew +68%
— "with most of that growth occurring during the last six weeks." The
authors attribute the lag to "the time it takes developers to discover what
a better model can do, and the need for firms to reorient their workflows
around new capabilities."
[source: blog-cursor-better-models-ambitious-work, Claims 2, 3] [emerging]

The operational implication is direct: a measurement window that closes at
week 1 or 2 captures volume growth in existing-complexity tasks and *misses*
the complexity shift entirely. A team that evaluates a model upgrade — or a
phase-transition rollout — at the four-week mark will conclude the change
did less than it actually did.

**Rule**: Set rollout-evaluation milestones at weeks 4, 8, and 12 — not
week 2. Behavioral shifts after a model upgrade or phase transition take
4–6 weeks to manifest in the data.
[source: blog-cursor-better-models-ambitious-work, Claim 2] [emerging]

### The harness must include quality automation from day one

The Speed at the Cost of Quality study (Miller et al., MSR '26, peer-reviewed,
n=806 Cursor adopters + 1,380 matched controls) provides the hardest-edged
finding for harness design: **AI tools amplify the existing velocity-quality
dynamics of a project rather than introducing new bug categories.**
[source: paper-miller-speed-cost-quality, Claim 6] [stale]

The implication is direct. A team with strong existing quality practices (lint,
typecheck, test coverage, code review, CI gates) will scale those practices
under AI adoption. A team with weak practices will see the cracks widen at
exactly the rate the AI lets them ship faster. A CLAUDE.md that omits lint,
test, and typecheck commands is a CLAUDE.md that will let your team's
cognitive complexity drift up by 41.6% -- which is what Miller et al.
measured, *persistently*, across 806 adopting projects.
[source: paper-miller-speed-cost-quality, Claim 2] [stale]

**Rule**: Before rolling out AI tools to a team, audit the harness to
guarantee it can run lint, format, typecheck, and tests as documented commands
the agent will discover. If the harness cannot quickly verify its own work,
the velocity gain from AI adoption will mortgage your future quality.
[source: paper-miller-speed-cost-quality, Claims 2, 5, 6;
practitioner-mikelane-pytest-test-categories] [emerging]

---

## Verification Before Autonomy

This is the empirical anchor for the entire chapter. Read it first, recommend
it loudest, repeat it most often.

> More than half of Anthropic engineers report they can only "fully delegate"
> 0-20% of their work to the agent.
> [source: research-anthropic-ai-transforming-work, Claim 4] [stale]

These are the engineers who built the model. They have direct model access, no
procurement friction, no security review delays, internal Slack channels with
the model team, and a culture that rewards AI use. **At the upper bound of
what is operationally possible today, full delegation is the exception, not
the norm.**

Any team-adoption playbook that promises "you can hand work off to agents"
should set expectations against this number. Verification is not a temporary
phase you escape. It is the binding constraint.

### The most credible practical adopter does not allow autonomous merges

Shopify is one of the most aggressive AI adopters in commerce technology. They
intentionally use multiple tools, they put AI behavior in performance reviews,
and they invest in building meta-harness infrastructure. They also do not
allow agents to commit code:

> "Shopify is not yet at the place where we allow AI to check in code
> automatically into the repos."
> [source: blog-bvp-shopify-ai-playbook, Claim 3] [stale]

The "not yet" framing is honest. Farhan is not opposed in principle; he is
opposed in current practice because the harness isn't trustworthy enough yet.
Cite this as the empirical answer when an executive or vendor asks "when can
we let agents commit?" The answer from the most aggressive practical adopter
in our corpus is: "not yet, and we're being deliberate about why."

**Counter-evidence: OpenAI auto-approves low-risk PRs.** By September 2026
OpenAI lets parts of its codebase skip human acceptance, according to Orosz's
on-site report: "Code changes are classified by risk. High-risk changes can be
sent through stricter processes; for example, they might invoke more AI code
reviews, or mandate that a human reviews it after the AI agents finish. Low-risk
changes follow an easier path; areas of the codebase can opt in to an agent that
will auto-approve low risk PRs, removing human acceptance as a bottleneck and
improving velocity."
[source: blog-pragmaticengineer-orosz-openai-software-factory, Claim 12] [emerging]

**Our take** [editorial]: The two adopters do not disagree on principle. OpenAI's
autonomy covers only code areas that opt in, and only low-risk changes; high-risk
changes get more review, not less. "Can agents merge?" is a per-area decision you
make after classifying risk, not one org-wide switch. [Verification](verification.md) §Tier human review by
blast radius covers how to draw the line.

### Quality assurance is the major bottleneck

The peer-reviewed evidence converges with the executive interview. Miller et
al. find that AI tools cause a 281% velocity spike in month 1, decaying to
48% in month 2, and to *zero* by month 3 -- alongside a persistent 41.6%
increase in cognitive complexity that does not decay. The authors' synthesis
is unambiguous:

> "[We identify] quality assurance as a major bottleneck for early Cursor
> adopters."
> [source: paper-miller-speed-cost-quality, Claim 5] [stale]

The cause-and-effect chain implied by the data: velocity spike → expanding
codebase size → accumulated complexity → quality degradation creates a
long-tail of complexity-driven slowdowns → those slowdowns wash out the
original velocity gains. The treated repositories still have the Cursor
config files and presumably still use the tool. The decay is not "people
stopped using it." The decay is "the quality cost caught up."
[source: paper-miller-speed-cost-quality, Claims 1, 2, 4, 5] [stale]

**Rule**: A team rolling out AI tools must invest in quality automation
*before* the velocity gains decay, not after. By the time the productivity
spike has flattened, the technical debt has already accumulated.
[source: paper-miller-speed-cost-quality, Claim 5] [stale]

### Senior engineers should be the early adopters

The Pragmatic Engineer survey's staff+ adoption finding (63.5% vs. 49.7% for
regular engineers) cuts directly against the common framing that "AI helps
juniors more."
[source: survey-pragmaticengineer-ai-tooling-2026, Claim 3] [stale]

The pattern is consistent with the verification finding. The people who get
the most out of agents are the people who can verify the output competently
and quickly. AI is a verification-capacity multiplier, not a verification
substitute. A team rollout that prioritizes seniors as early adopters is
working *with* the empirical pattern; a rollout that prioritizes juniors is
working against it.

**Operational implication**: Pilot AI tooling with the engineers who already
have the strongest review instincts. They will catch the harness failures
fastest, build the team-specific corrections, and produce the patterns that
become the second-wave rollout's documentation. Pilot with juniors and you
will build a feedback loop where the agent's mistakes go uncorrected and the
team's harness drifts toward a configuration that does not catch them.
[source: survey-pragmaticengineer-ai-tooling-2026, Claim 3;
research-anthropic-ai-transforming-work, Claim 4] [editorial]

This is uncomfortable advice because it is the opposite of how junior-focused
training programs are often structured. The honest framing: AI tools can
*help* juniors learn, but they should not be the first place a junior learns
verification discipline. That has to come from review interaction with seniors
who have already calibrated their own AI workflow.

---

## Shared Commands and Rules

The team-adoption question that produces the most arguments is: what should we
standardize, and what should we leave personal?

The evidence tells you the answer is the *opposite* of the default
intuition. Most teams default to standardizing the tool ("everyone use Claude
Code") and leaving the harness personal ("write your own CLAUDE.md however you
like"). This is exactly backwards.

### Standardize the harness, not the client

The Pragmatic Engineer 70% multi-tool finding makes single-tool standardization
empirically untenable for any team larger than a handful of engineers. Even
when an org tries, individual engineers will install other tools as personal
augments (autocomplete in one IDE, agent in another, code review in a third)
because the cost of doing so is approximately zero and the marginal value of
each additional tool is positive for at least some workflows.
[source: survey-pragmaticengineer-ai-tooling-2026, Claim 2] [stale]

Shopify's decision to make this explicit policy is the leading-edge pattern.
Recognize the multi-tool reality, build a meta-harness that all clients
consume, and standardize *up* to that layer rather than *down* to the client.
[source: blog-bvp-shopify-ai-playbook, Claims 1, 2] [stale]

### What to standardize

| Layer | Standardize? | Why |
|-------|--------------|-----|
| LLM proxy / API gateway | Yes | Cost analytics, audit logging, model choice |
| Harness files (CLAUDE.md, AGENTS.md) | Yes | Stability across tool churn |
| Slash commands and skills | Yes (if multi-tool format) | Repeated workflows, domain knowledge |
| Settings.json permissions | Yes | Hard enforcement (see the enforcement hierarchy in [Guardrails](guardrails.md)) |
| Lint, format, test, typecheck commands | Yes | Quality automation; agent-discoverable |
| Hook scripts (lifecycle enforcement) | Yes | The only 100%-reliable enforcement layer |

[source: practitioner-getsentry-sentry; blog-bvp-shopify-ai-playbook, Claims 1, 2;
failure-claudemd-ignored-compaction; failure-hooks-enforcement-2k] [emerging]

### What to leave personal

| Layer | Personal? | Why |
|-------|-----------|-----|
| Which client wraps the API | Yes | Engineer preference, IDE integration |
| Per-engineer aliases and shortcuts | Yes | Workflow ergonomics |
| Editor and terminal configuration | Yes | Personal productivity tools |
| Note-taking and scratchpad practices | Yes | Cognitive style varies |

The boundary principle is "who pays the cost of inconsistency." Standardizing
the proxy and harness files distributes a small one-time cost (everyone learns
one set of conventions) for a large recurring benefit (the harness improves
over time as a shared artifact). Standardizing the client distributes a large
recurring cost (every engineer fights their preferred tool) for almost no
benefit (the underlying API is the same).
[editorial]

### Tool-agnostic from day one

The Pragmatic Engineer survey's company-size finding is operationally relevant
here. Startups (<50 engineers) hit 75% Claude Code adoption; enterprises
(10K+) sit at 56% GitHub Copilot dominance. This is procurement, not
preference.
[source: survey-pragmaticengineer-ai-tooling-2026, Claim 6] [stale]

Enterprise teams should assume a 6-12 month lag between "the best tool exists"
and "your engineers can install it." Any team-adoption playbook for a large
organization should make harness files tool-agnostic from the first commit, so
they survive the inevitable tool change when procurement catches up. The
Sentry `@AGENTS.md` redirect pattern (see [The Harness](harness.md)) is the cheapest
implementation of this principle.
[source: survey-pragmaticengineer-ai-tooling-2026, Claim 6;
practitioner-getsentry-sentry] [emerging]

---

## Model Deprecation Is a Recurring Governance Event

Workflows that pin specific model identifiers have a shelf life
measured in weeks, not months. GitHub deprecated GPT-5.2 and
GPT-5.2-Codex on May 1, 2026, with a June 1 cutover — approximately
seven weeks after GPT-5.4 support was added to Copilot.
[source: docs-github-copilot-gpt52-deprecation, Claim 7] [emerging]

The failure mode is silent. Enterprise admins who do not enable the
replacement model in policy before the cutover find that pinned models
simply disappear, with no automatic migration:

> "update your workflows and integrations to use supported models
> before these dates"
> [source: docs-github-copilot-gpt52-deprecation, Claim 5]

> "Enterprise administrators should enable alternative models through
> Copilot settings and verify availability in the model selector
> across VS Code and github.com"
> [source: docs-github-copilot-gpt52-deprecation, Claim 5]

The same pattern, framed at the industry level by The Batch's editorial
on the GPT-5.5 launch — the fourth flagship model in approximately
three months:

> "Developers should design their software stacks to swap models as
> easily as bumping a dependency."
> [source: blog-thebatch-gpt55-hallucination-kimi-k26, Claim 4]

Model lifecycle management cannot be a one-time setup. The Copilot
case is concrete evidence that hardcoded model identifiers are
fragile: the platform retired one generation seven weeks after
documenting the next.

The notice window can also collapse to zero. On May 7, 2026, GitHub
published a Copilot changelog labeled "Retired" announcing that Claude
Sonnet 4 had been deprecated across all Copilot surfaces effective
the previous day, May 6 — a *retroactive* notice with negative lead
time
[source: docs-github-copilot-claude-sonnet4-deprecation, Claim 2]
[settled]. The same May 7 changelog also carried a 25-day advance
notice for GPT-4.1; notice characteristics now vary by model rather
than by provider or platform-wide policy
[source: docs-github-copilot-claude-sonnet4-deprecation, Claim 8]
[emerging]. A governance process designed only to monitor changelogs
and schedule migrations cannot protect against a notice published
after the model is already gone — proactive policy coverage of the
successor model is the only mitigation that survives the zero-notice
case
[source: docs-github-copilot-claude-sonnet4-deprecation, Claim 3]
[settled].

**Rule**: Treat model identifiers as versioned dependencies. Prefer
auto-routing or admin-policy-managed selection over hardcoded model
names in scripts, harness configurations, or CI jobs. Maintain admin
policy entries for the *next* generation of every model your team
uses — based on the model roadmap, not the deprecation notice — so
that a zero-notice retirement leaves a working successor already
enabled.
[source: docs-github-copilot-gpt52-deprecation, Claims 5, 7;
docs-github-copilot-claude-sonnet4-deprecation, Claims 2, 3, 8;
blog-thebatch-gpt55-hallucination-kimi-k26, Claim 4] [emerging]

### Deprecation is the soft version; availability shock is the hard one

Deprecation at least names a successor. A model can also vanish with no successor
and no notice at all. The week of June 13, 2026, a US export-control directive
required Anthropic to block Fable 5 and Mythos 5 for all non-US nationals, and its
only compliance path was to shut both models down globally: "The dependency didn't
degrade; it disappeared overnight."
[source: blog-thoughtworks-kamelman-sovereign-ai-dependency, Claim 4] [emerging]
A team "near-entirely reliant on Fable for coding work" switched to Codex within
hours — survivable only because the alternative already worked: "Resilience
architecture that hadn't been built couldn't be improvised at that moment."
[source: blog-thoughtworks-kamelman-sovereign-ai-dependency, Claim 4] [anecdotal]

This is a different failure than vendor lock-in or jurisdictional risk, and moving
to a domestically-hosted or "sovereign" model does not fix it: assurance tiers
"define who owns and controls the infrastructure. None of them specify what
happens when that infrastructure fails."
[source: blog-thoughtworks-kamelman-sovereign-ai-dependency, Claim 1] [emerging]

**Rule**: Keep a second model provider genuinely runnable — periodically exercised
on your real workload, not merely configured — so a zero-notice availability shock
is a config switch rather than an emergency migration. Resilience that isn't built
before the outage cannot be improvised during it.
[source: blog-thoughtworks-kamelman-sovereign-ai-dependency, Claims 1, 4] [emerging]

---

## How AI Changes Who Does the Iteration Work

Most of this chapter has been about engineering throughput — PRs merged,
review cycle time, complexity drift, license allocation. There is a parallel
adoption question: *which decisions still require an engineer as
intermediary between a domain expert and an answer?* For some classes of
work, AI collapses that intermediation, which changes the team composition
and the iteration timeline more than any productivity number does.

The clearest production case in our corpus is Carta Healthcare, who replaced
a rules/NLP-based clinical data extraction pipeline with an LLM-based one.
The before/after on iteration velocity, from Hannah Glaser, their applied
AI applications manager:

> "Our clinical abstractors regularly hand us long explanations of how a
> specific data point works in practice. Instead of spending weeks
> translating that into data science models and custom code, we use that
> feedback directly in the prompts. What used to take months of engineering
> and QA per registry now ships in a week."
> [source: blog-anthropic-carta-healthcare-context-engineering, Claim 7] [emerging]

The structural change is not "things are faster." It is *who does which
iteration step*. In the old workflow, a clinical abstractor explained an
extraction rule to a data scientist, who translated it into labeled training
data, retrained a model, ran QA, and shipped — over months. In the new
workflow, the abstractor explains the rule in natural language, an engineer
edits the prompt, and the change is in production in a week. The data
science translation layer is gone. Domain expert language goes directly to
prompt language.

The Cursor + UChicago Booth study finds the same shift in a different
dataset. Across 500 companies, the task categories that grew fastest as
models improved were **documentation (+62%), architecture (+52%), code
review (+51%), and learning (+50%)** — not raw code generation, which only
grew +15% in UI/styling specifically. The authors' interpretation:

> "as AI-generated code expands codebase size, the need to document,
> understand, and review that code grows in proportion. Larger and
> faster-moving codebases also increase the complexity of managing how
> it all fits together, which may explain the sharp growth in cross-system
> tasks like architecture and deployment."
> [source: blog-cursor-better-models-ambitious-work, Claim 4] [emerging]

Both findings point in the same direction: AI shifts work composition
toward judgment-heavy, integrative, non-engineer-translated tasks. For team
adoption, the operational question is not just "are engineers more
productive?" but "which decisions still need an engineer in the loop?"

### What this means for measurement

Most adoption measurement programs (Layer 1–4 above) are calibrated to
engineering throughput. A team running clinical extraction, document
classification, compliance checks, or any other domain-expert-driven
pipeline should add a fifth measurement layer:

```
Layer 5: Domain-expert unblocking
  — How long does it take a non-engineer SME to ship a rule change?
  — How many decisions still require an engineer as intermediary?
  — Are domain experts authoring/iterating on prompts directly?
```

If the answer to the first two questions has not improved after AI
adoption, the AI-native value of the change is limited even when the
engineering throughput numbers look good.

**Rule**: For domains where expertise lives in natural language (clinical
knowledge, legal reasoning, compliance rules, content guidelines), measure
whether domain experts are unblocked, not only whether engineers are
faster. The biggest AI-native wins in these domains come from removing the
engineering translation layer, not from speeding it up.
[source: blog-anthropic-carta-healthcare-context-engineering, Claim 7] [emerging]

---

## Comprehension Debt: The Invisible Risk

Comprehension debt is the gap between code that exists and your team's
understanding of that code. AI-generated code creates comprehension debt
by default because you did not write it -- and the act of writing is how
engineers build mental models.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 6 (Comprehension Debt)] [stale]

### The numbers

Anthropic's randomized controlled trial (52 engineers):
- AI users scored **17% lower** on comprehension quizzes (50% vs. 67%)
- Largest declines in **debugging capability** specifically
- Two usage patterns emerged:
  - **Delegation** (below 40% comprehension): "Write the function for me"
  - **Conceptual inquiry** (above 65% comprehension): "Explain how this handles X"

[source: blog-addyosmani-code-agent-orchestra, Linked Source 6] [stale]

### Why metrics miss it

Velocity and DORA metrics remain green while comprehension declines.
You ship more features, your cycle time drops, your test coverage is
high -- but nobody on the team can debug the code without asking the
agent. This becomes visible only when:
- The agent is unavailable (outage, rate limit, policy change)
- A bug requires understanding the full call chain across 10 files
- A new team member asks "why does it work this way?" and nobody knows

[source: blog-addyosmani-code-agent-orchestra, Linked Source 6] [stale]

### Mitigating comprehension debt

**1. Write the test first — yourself.**
Writing the test first means you must understand the expected behavior
before the agent writes any implementation code. NetPace's CLAUDE.md
makes this mandatory:
[source: practitioner-frankray78-netpace] [anecdotal]

```markdown
TDD (Test-Driven Development) is non-negotiable. Every line of
production code must be written in response to a failing test.
```

**Debated: does TDD *inside the agent loop* buy anything?**

Böckeler's exploratory eval at Thoughtworks ran five batches of matched
greenfield Python tasks, half built under a fully agent-internal TDD
workflow and half without, and had an Opus 4.8 judge — blind to which
workflow produced each solution — rank them:
[source: blog-fowler-boeckeler-tdd-in-the-agent-loop, Claim 1] [emerging]

> TLDR; Based on Opus's judgment of the quality of the outcomes, there was
> no clearly discernable difference based on TDD workflow versus no TDD
> workflow. On the contrary, more than once Opus ranked the non-TDD
> workflow solutions slightly higher in design and test quality. There was
> also no meaningful difference in mutation scores across the solutions.

Her proposed mechanism: the non-TDD runs front-loaded a full design
(architecture, data types, edge cases, contracts) before writing anything,
while the TDD runs let the design emerge from many locally-minimal
decisions that were rarely revisited — and behaviour the agent never
thought to test never got implemented at all.
[source: blog-fowler-boeckeler-tdd-in-the-agent-loop, Claim 3] [emerging]
Agent-internal TDD also cost 2.96x-8.5x the tokens depending on task size,
though the author flags that figure as a rough proxy inflated by cheap
cache reads.
[source: blog-fowler-boeckeler-tdd-in-the-agent-loop, Claim 9] [emerging]
She has stopped instructing her own agents to do it.
[source: blog-fowler-boeckeler-tdd-in-the-agent-loop, Claim 10] [anecdotal]

**Our take** [editorial]: The two sides are not measuring the same thing.
Böckeler's experiment covers only the fully autonomous mode — agent writes
the failing test, agent writes the implementation, no human checkpoint in
between — and explicitly does not evaluate the mode where the human writes
the tests.
[source: blog-fowler-boeckeler-tdd-in-the-agent-loop, Source Context] [emerging]
That distinction is the whole comprehension argument: the understanding
comes from *you* specifying the expected behavior, not from the ceremony
happening somewhere in the transcript. Keep test-first as your own
discipline. Stop paying several times the tokens to make the agent perform
it unsupervised, and check the resulting suite by outcome instead — see
"Mutation testing: check that the suite would notice" under Known
Verification Failure Modes.

**2. Use the agent for inquiry, not just delegation.**
Ask "explain this function" and "what edge cases does this miss?"
The comprehension study found that conceptual inquiry sessions produced
above-65% comprehension scores -- better than the control group in some
cases.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 6] [stale]

**3. Apply Willison's rule: "I won't commit code I couldn't explain to
someone else."**
This is a personal kill criterion for comprehension debt. If you cannot
explain the code, do not commit it -- ask the agent to explain it until
you can.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 4 (Good Spec)] [anecdotal]

**4. Require documentation in the same commit as code.**
pytest-test-categories mandates this:

```markdown
Keep documentation synchronized with code changes.
Update relevant documentation in the SAME commit as code changes.
```

Documentation forces articulation, and articulation forces comprehension.
[source: practitioner-mikelane-pytest-test-categories] [anecdotal]

---

## Forming the Human-Agent Team

Most of this chapter treats agents as throughput infrastructure. Anthropic's
June 2026 guidance on human-agent teams treats them instead as team *members*,
and names the organizational scaffolding that lets them function as one. The
framing is deliberately deflationary:

> "A strong north star, clear roles, strong documentation, a shared bar for
> quality, and room to learn from mistakes are the healthy team habits we've
> known for decades. Agents just make it even more important not to skip them."
> [source: blog-anthropic-human-agent-teams, Claim 11] [settled]

These habits stop being optional for a mechanical reason: an agent builds its
understanding entirely from text the team makes searchable, so anything living
only in hallway conversations or private DMs is invisible to it.
[source: blog-anthropic-human-agent-teams, Claim 3] [settled]

### Write down the roster

Without an explicit statement of what each human and each agent owns, teams
default to running "fleets of personal AIs on the side, duplicating work and
fracturing the team's context."
[source: blog-anthropic-human-agent-teams, Claim 5] [emerging]
The remedy is a written roster — every human and every agent, with the scope
each one owns — maintained as shared team infrastructure alongside the harness
files this chapter already tells you to standardize.
[editorial]

### Name a human accountable for the outcome, not just the work

A roster says who owns each piece of work; it does not say who is *accountable*
if the work goes wrong. Those are different, and only one of them can be an agent.
Borrowing Apple's term (via GitLab's handbook), a project's Directly Responsible
Individual (DRI) is the person "ultimately accountable for the success or failure
of a specific project, initiative, or activity."
[source: blog-simonwillison-directly-responsible-individuals, Claim 1] [settled]
An agent can hold none of that — being a DRI is "something that feels uniquely
human... because humans can take accountability for their actions where machines
cannot."
[source: blog-simonwillison-directly-responsible-individuals, Claim 2] [emerging]

DRI is not a rubber stamp on agent output: the role has "final decision-making
power but should consult and collaborate with relevant stakeholders," and its
value depends on there being exactly one such person, not a diffuse "the team" or
"the model."
[source: blog-simonwillison-directly-responsible-individuals, Claims 4, 5] [settled]

**Rule**: However much of the work an agent performs, assign a single named human
as the DRI accountable for the outcome — accountability does not transfer to a
machine, so a task whose only "owner" is an agent has no owner.
[source: blog-simonwillison-directly-responsible-individuals, Claims 1, 2] [emerging]

### Give agents a north star

A shared, mission-aligned goal is what makes agent proactivity productive
rather than random: the agent can test a proposed action against the goal
before initiating it. In Anthropic's internal example, a tools team with the
north star "make product onboarding more helpful" saw an agent proactively
recommend onboarding error-message copy revisions that measurably increased
onboarding success the following week.
[source: blog-anthropic-human-agent-teams, Claim 7] [emerging]

### Decide when a channel-resident agent should speak

A north star tells a proactive agent what to aim at. It does not tell the agent
when to open its mouth in a shared channel, which is the decision teams actually
complain about. Anthropic rebuilt exactly that layer in Claude Tag and published
the before state: "Previously a lightweight classifier decided when Claude should
act. It looked at each new message on its own and made one yes-or-no call."
[source: blog-anthropic-claude-tag-context-awareness, Claim 2] [settled]

The replacement is a choice among four named moves, each with a stated trigger:

```
Reply inline                        "when the answer is short, verifiable, and
                                     something the channel doesn't already know"
Start deeper work in a thread       "when a message deserves real time"
Route the message to work in flight "when it adds to a workstream Claude
                                     already has open"
Say nothing                         "when nothing is called for"
```
[source: blog-anthropic-claude-tag-context-awareness, Claim 3] [settled]

The third mode is the one a yes/no classifier cannot express at all: it requires
the agent to track its own open workstreams per channel and match incoming
messages against them. [editorial]

The grading criteria are just as portable as the taxonomy. Decisions are graded
"against a rubric based on principles like how useful the comment is, how
confident Claude is in the response, and whether there is a person better suited
to respond."
[source: blog-anthropic-claude-tag-context-awareness, Claim 4] [settled]
"Is there a person better suited" is a comparative-advantage test rather than a
quality test, and it is the criterion most teams leave out when they write a
proactivity prompt. [editorial]

Two throttles ship with it. The agent stands down where it has repeatedly had
nothing to offer: "In a channel where, message after message, Claude keeps
concluding it has nothing to add, it goes to sleep. A @-mention wakes it
instantly."
[source: blog-anthropic-claude-tag-context-awareness, Claim 5] [settled]
And teams get two controls that look similar but work differently — a
plain-language instruction the model interprets ("Never respond here unless
someone tags you," or "Feel free to jump in on anything about the deploy
pipeline.") and a deterministic switch: "And if you'd rather Claude only spoke
in a channel when someone tags it, any member can switch 'Respond
automatically' off."
[source: blog-anthropic-claude-tag-context-awareness, Claims 6, 7] [settled]

Only the toggle is guaranteed rather than steered, and any channel member can
flip it without an admin in the loop. That makes it the thing to name in the
pilot announcement — before anyone decides the agent is noise and quietly stops
reading the channel. [editorial]

None of this widens what the agent may do: "It acts within the boundaries of the
permissions, tools, and scope you have configured."
[source: blog-anthropic-claude-tag-context-awareness, Claim 8] [settled]

**Rule**: When you put an agent in a shared channel, specify its response
decision as a choice among a small set of named actions — answer, escalate to a
thread, fold into work already open, stay silent — rather than a
respond/don't-respond judgment, and grade it on whether a human was better
suited to answer, not only on whether the answer was good. Tell the channel
where the hard off switch is on day one.
[source: blog-anthropic-claude-tag-context-awareness, Claims 3, 4, 7] [settled]

### Expand autonomy in proportion to demonstrated reliability

Anthropic's teams "grant agents autonomy in proportion to demonstrated
reliability, then expand it deliberately" — starting with heavy oversight,
teaching agents to surface hard tradeoffs, and widening scope only as
reliability is shown.
[source: blog-anthropic-human-agent-teams, Claim 9] [emerging]
This is the human-team framing of the [autonomy ladder](principles.md#the-autonomy-ladder) in the Principles
chapter: the rung you trust an agent at is earned by evidence, not granted on
a schedule.
[editorial]
One concrete tracking mechanism is a weekly, agent-compiled "lessons &
missteps" report, so recurring mistakes are recorded and avoided rather than
repeated.
[source: blog-anthropic-human-agent-teams, Claim 10] [anecdotal]

### Run the pre-launch self-assessment

Anthropic offers five yes/no questions for a team forming a human-agent
collaboration:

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

Question 4 is this chapter's verification-first stance applied at the team
level. Anthropic's named mechanism for it is the "Doer-Verifier" harness — one
agent does the task, a second checks the first agent's work — which only adds
value when the verifier has an explicit rubric to check against rather than a
vague instruction to "review."
[source: blog-anthropic-human-agent-teams, Claims 8, 12] [emerging]

**Rule**: Before pointing agents at shared team work, run Anthropic's
five-question self-assessment and treat any "no" as a gap to close first — an
agent cannot bridge it by social inference the way a human teammate can.
[source: blog-anthropic-human-agent-teams, Claims 3, 12] [settled]

---

## Common Objections and Real Answers

The discipline this section requires is to take objections seriously when the
evidence supports them and to push back precisely when it doesn't. Cheerleading
is the failure mode at one end. Reflexive skepticism is the failure mode at
the other. Both are easy to spot and both are unhelpful.

### Objection 1: "AI tools are a fad that will pass"

**Honest answer**: Empirically false in the short term. The Pragmatic Engineer
2026 survey reports that 95% of respondents use AI weekly or more, 75% use AI
for at least 50% of engineering work, and 56% do at least 70% of their work
with AI. Anthropic's internal data shows usage doubling year-over-year (28%
→ 60% of work). Resistance to *trying* AI tools is no longer a meaningful
position in the senior tech audience.
[source: survey-pragmaticengineer-ai-tooling-2026, Claim 4;
research-anthropic-ai-transforming-work, Claim 1] [emerging]

**But** here's the part vendors leave out: high adoption is not the same as high effectiveness. The fact that everyone is using these tools is
not evidence that the tools are working. It is evidence that the tools have
crossed a threshold of utility where engineers find some value in them. The
right follow-up question is "how do we use them well," not "should we use
them."

### Objection 2: "AI helps juniors more than seniors"

**Honest answer**: The data points the other direction. Staff+ engineers are
the heaviest agent users at 63.5%, versus 49.7% for regular engineers. The
pattern is consistent across the Anthropic data, where the heaviest internal
adoption is in research and infrastructure teams led by senior engineers.
[source: survey-pragmaticengineer-ai-tooling-2026, Claim 3;
research-anthropic-ai-transforming-work, Claim 7] [emerging]

The mechanism is the verification finding: AI is a multiplier on verification
capacity, and seniors have more of it. Pair this with the >50%-of-engineers-
can-only-fully-delegate-0-20% finding and the picture is clear: AI is
sharpest in the hands of someone who can sanity-check the output at speed.
[source: research-anthropic-ai-transforming-work, Claim 4;
survey-pragmaticengineer-ai-tooling-2026, Claim 3] [emerging]

The implication for adoption strategy: do not treat agents as a productivity
floor for juniors; treat them as a productivity multiplier for seniors who
can sanity-check outputs at speed.

### Objection 3: "The productivity numbers are inflated"

**Honest answer**: This objection is largely correct and is supported by the
strongest peer-reviewed evidence in our corpus.

Miller et al. measured a 281% velocity spike in month 1 that decayed to *zero*
by month 3. That decay alone disproves any vendor claim that 30-day pilot
numbers represent durable productivity gains.
[source: paper-miller-speed-cost-quality, Claims 1, 4] [stale]

Self-reported productivity estimates are consistently higher than instrumented
measurements. Anthropic engineers self-report 50% gains, but the same report
acknowledges that 12-month productivity recall is unreliable and that the
METR study (pre-cutoff) found self-reports wildly diverging from objective
measurement -- specifically, experienced developers self-reported a 24%
productivity gain on the same tasks where objective measurement showed a 19%
*slowdown*.
[source: research-anthropic-ai-transforming-work, Claim 2] [anecdotal]

A practitioner summarizing their own experience with unstructured agentic use
independently arrives at the same pattern as Miller et al.:

> "Our output has not changed, except maybe a little more speed alongside a
> little more slop. People who do get it to work do so by throwing a lot of
> money at tokens. Is that all we are doing? Funding the AI platform vendors
> and stressing ourselves over... a minor speed improvement?"
> — codingdave
[source: discussion-hn-agentic-coding-jobs, Claim 10] [anecdotal]

This experience (more speed, more slop, marginal net gain) is the expected result for engineers who have not adopted spec-first, harness-structured,
verification-checkpointed workflows. Miller et al.'s measured data (41% more
complexity, speed spike decaying to zero) and codingdave's self-report are
consistent. The guide's thesis is that structured agentic use changes this
outcome -- but that claim needs to be defended, not assumed.
[editorial]

Shopify's "humble 20%" framing is much closer to what the durable evidence
supports than the typical "5x productivity" vendor pitch.
[source: blog-bvp-shopify-ai-playbook, Claim 5] [anecdotal]

The honest framing: yes, AI productivity gains are commonly overstated. The
gains are real but smaller than advertised, transient if you don't pair them
with quality investment, and difficult to measure correctly without a 6-month
cohort design.

### Objection 4: "AI generates worse code"

**Honest answer**: The evidence is mixed in a specific way. Miller et al.
found a persistent 41.6% increase in cognitive complexity and 30.3% increase
in static analysis warnings post-Cursor adoption. These are large effects,
peer-reviewed, and survive matching.
[source: paper-miller-speed-cost-quality, Claims 2, 3] [stale]

But the *mechanism* matters. The same paper finds that AI tools amplify
existing velocity-quality dynamics rather than introducing new bug categories
per line of code. A team with strong existing quality practices (lint,
typecheck, code review, CI) will scale those practices under AI adoption. A
team with weak practices will see the cracks widen.
[source: paper-miller-speed-cost-quality, Claim 6] [stale]

Shopify reports no quality decline based on reversion rate tracking, which is
consistent with both findings: reversion rate captures bugs serious enough to
revert, but not the slow drift in complexity that the CMU paper measures. A
team can have flat reversion rates and rising complexity at the same time.
[source: blog-bvp-shopify-ai-playbook, Claim 6;
paper-miller-speed-cost-quality, Claims 2, 6] [emerging]

The honest framing: AI does not generate "worse code" per line, but it lets
teams ship more code, which exposes the limits of their existing quality
practices. If your team's quality bar is fragile, AI adoption will expose it.
If your quality bar is strong, AI adoption will scale it.

### Objection 5: "We'll lose comprehension of our own systems"

**Honest answer**: This is the most credible objection in the corpus, raised
independently by the engineers building the agents and by the executives
deploying them. Take it seriously.

The Anthropic transformation report quotes Anthropic engineers directly:

> "When producing output is so easy and fast, it gets harder to actually take
> time to learn something."
>
> "I like working with people and it's sad that I need them less now."
>
> "I feel optimistic short-term but long-term AI will make me irrelevant."
> [source: research-anthropic-ai-transforming-work, Claim 8] [stale]

These are the engineers building the model voicing concerns that are usually
dismissed as outsider Luddism.

Farhan Thawar at Shopify reaches the same conclusion from the executive
vantage:

> "The brain is a muscle. If you stop using your brain -- it will atrophy."
> [source: blog-bvp-shopify-ai-playbook, Claim 8] [stale]

Two of the most AI-aggressive engineering organizations on Earth (Shopify and Anthropic) independently warn about comprehension debt and skill atrophy. This is the strongest convergence in our objections evidence base,
and the most credible voices on AI risks are not AI skeptics; they are AI
insiders.
[source: research-anthropic-ai-transforming-work, Claim 8;
blog-bvp-shopify-ai-playbook, Claim 8] [emerging]

The Miller findings supply the mechanism: if AI-generated code is 41.6% more
complex on average, then *not reading it carefully* compounds two problems
into one feedback loop. Complexity goes up because AI helped you ship faster.
Comprehension goes down because you stopped reading carefully. The loop runs
until someone has to debug code nobody understands.
[source: paper-miller-speed-cost-quality, Claim 2;
research-anthropic-ai-transforming-work, Claim 8] [emerging]

The supervision-paradox concern (that atrophied coding skills undermine the ability to oversee AI output) directly contradicts the "AI lets juniors
operate at senior level" framing. If senior engineers atrophy, the
verification capacity that the staff+ adoption pattern depends on will erode
over time. This is not a future risk. It is a present concern raised by the
current heaviest users.
[source: research-anthropic-ai-transforming-work, Claim 8;
survey-pragmaticengineer-ai-tooling-2026, Claim 3] [emerging]

**The defensive practice**: Make code review a deliberate learning ritual,
not a rubber stamp. Require engineers to be able to *explain* code in their
PRs, not just to have authored or accepted it. This is the only sustainable
counter to comprehension debt at the team level.
[source: research-anthropic-ai-transforming-work, Claim 8;
blog-bvp-shopify-ai-playbook, Claim 8] [editorial]

### Objection 6: "I don't want to be forced to use AI"

**Honest answer**: This objection is legitimate and the operational stance on
the leading edge is to make AI use a measured competency rather than a
prohibition or a personal choice.

Shopify includes "AI-reflexive" behavior in performance reviews -- engineers
are evaluated on whether they used AI tools where appropriate.
[source: blog-bvp-shopify-ai-playbook, Claim 7] [stale]

This is the most operationally radical claim in the Bessemer interview and
the one most likely to be controversial. Tooling adoption is no longer
optional in this org; it is a measured competency.
[source: blog-bvp-shopify-ai-playbook, Claim 7] [stale]

The legitimate pushback is real: skill atrophy, autonomy reduction, and
top-down mandate replacing engineering judgment are all valid concerns
(see Objection 5). A team adopting the Shopify framing should also adopt the
Shopify caveats: comprehension debt is a tracked risk, autonomous merges are
not allowed, and the brain-as-muscle warning is part of the same playbook as
the AI-reflexivity expectation.
[source: blog-bvp-shopify-ai-playbook, Claims 3, 7, 8] [stale]

The honest framing: forcing AI use without forcing the verification discipline
that goes with it is a failure mode. The two together are the leading-edge
practice.

### Objection 7: "AI catches security bugs my engineers miss"

**Honest answer**: This is a vendor claim, not a finding. The most credible
practitioner in our corpus on this question is Farhan Thawar at Shopify, who
runs one of the largest e-commerce attack surfaces in the world, and who is
explicitly skeptical that AI writes more secure code. Shopify uses AI as a
security partner, not a security guarantor.
[source: blog-bvp-shopify-ai-playbook, Claim 9] [stale]

The Miller paper's 30.3% increase in static analysis warnings includes a
security-warning subcategory, which is evidence in the *opposite* direction:
AI-generated code triggers more security warnings, not fewer.
[source: paper-miller-speed-cost-quality, Claim 3] [stale]

The honest framing: the security-improvement claim should be treated as
"possibly true on average for some narrow categories of vulnerability,
definitely not a guarantee, and definitely not a substitute for security
review."

---

## Pulling It Together: A Rollout Playbook

For a team of 20-200 engineers considering a deliberate AI adoption program,
the operational sequence the evidence supports is:

**A note on the demo gap.** High-efficiency parallel workflows — multiple
terminal windows, agents running concurrent features in the background —
embed months of configuration investment (git worktrees, harness tuning,
planning discipline, tool familiarity) that is invisible in the demo. One
practitioner documented trying to replicate the Claude Code author's
parallel-session demo and failing:

> "He runs multiple sessions in parallel. I tried to replicate that.
> It didn't work." — sukit

The thread's responses revealed the gap: the demonstrator's workflow
depended on infrastructure and practices the practitioner had not yet set
up. When those were added (worktrees, ticket-based task scoping, planning
first), parallel sessions became possible — but the ramp took weeks, not
hours.
[source: failure-sukit-parallel-session-ceiling, Lesson 4] [editorial]

Benchmark your team's month-1 results against realistic month-1 baselines,
not against an expert's year-1 workflow. The playbook below reflects the
timeline the evidence actually supports.
[editorial]

**Months 1-3: Prepare the harness.**
- Audit existing quality automation (lint, format, typecheck, tests, CI).
  Fix gaps before introducing AI tools, not after.
  [source: paper-miller-speed-cost-quality, Claims 5, 6] [stale]
- Build tool-agnostic harness files (CLAUDE.md → AGENTS.md, with
  Sentry-style redirect or equivalent).
  [source: practitioner-getsentry-sentry;
  survey-pragmaticengineer-ai-tooling-2026, Claim 6] [emerging]
- Stand up a meta-harness layer (LLM proxy, gateway, or shared secrets store)
  proportional to org size.
  [source: blog-bvp-shopify-ai-playbook, Claim 2] [stale]
- Identify 5-10 senior pilot users with strong review instincts. Allocate
  full-tier licenses to them, not to a representative sample.
  [source: survey-pragmaticengineer-ai-tooling-2026, Claim 3;
  blog-faros-claude-code-roi, Claim 6] [emerging]

**Months 3-6: Pilot with verification at Rung 1-2 of the [autonomy ladder](principles.md#the-autonomy-ladder).**
- Pilot users operate at turn-by-turn or action-batch review (no autonomous
  task completion).
  [source: research-anthropic-ai-transforming-work, Claims 4, 5] [stale]
- Stand up the four-layer measurement framework (adoption, trust, performance,
  quality) with weekly tracking.
  [source: blog-faros-claude-code-roi, Claims 4, 7] [stale]
- Capture the surgical LLM-targeting rules pilot users discover. These become
  the second-wave harness improvements.
  [source: practitioner-nikolays-postgres-dba;
  practitioner-mikelane-pytest-test-categories] [emerging]
- Maintain code review depth even as PR volume grows. Resist the bottleneck
  pressure to relax review.
  [source: blog-bvp-shopify-ai-playbook, Claim 4;
  paper-miller-speed-cost-quality, Claims 2, 3] [emerging]

**Months 6-12: Expand to second wave with cohort measurement.**
- Compare pilot-team metrics against a matched non-pilot team across all four
  measurement layers.
  [source: blog-faros-claude-code-roi, Claims 1, 2, 4] [stale]
- Watch for the velocity-decay pattern (281% → 48% → 0%). If month-3 velocity
  has not been sustained by month 6, the harness is the prime suspect.
  [source: paper-miller-speed-cost-quality, Claims 1, 4] [stale]
- Stage harness expansion from Phase 1 (refactoring) into Phase 2 (feature
  implementation) per the Anthropic usage trajectory.
  [source: research-anthropic-ai-transforming-work, Claim 6] [stale]
- Address comprehension debt explicitly: require PR authors to be able to
  explain the code, not just to have authored or accepted it.
  [source: research-anthropic-ai-transforming-work, Claim 8;
  blog-bvp-shopify-ai-playbook, Claim 8] [emerging]

**Month 12 onwards: Org-wide rollout with continuous measurement.**
- Maintain the meta-harness as the standardization point. Let clients vary.
  [source: blog-bvp-shopify-ai-playbook, Claims 1, 2;
  survey-pragmaticengineer-ai-tooling-2026, Claim 2] [emerging]
- Treat productivity gains in the 10-30% range as the realistic ceiling.
  Any number above 30% should be checked against a 6-month window.
  [source: blog-bvp-shopify-ai-playbook, Claim 5;
  paper-miller-speed-cost-quality, Claims 1, 4] [editorial]
- Keep autonomous merges off until the harness produces evidence (not vendor benchmarks) that it can be trusted.
  [source: blog-bvp-shopify-ai-playbook, Claim 3;
  research-anthropic-ai-transforming-work, Claim 4] [emerging]

The playbook is deliberately slow. The honest case for the slowness is
empirical: the velocity-decay finding means a 30-day sprint will overstate
your gain, the complexity-increase finding means rushing the harness will
cost you maintainability, and the verification-capacity finding means rushing
the rollout will outrun your reviewers' ability to catch the failures the
agent will inevitably produce.

A team that runs this playbook deliberately and reaches Shopify-realistic
gains (~20% productivity, no quality decline, comprehension preserved) at
month 12 is ahead of the median. A team that promises "5x productivity by
end of quarter" is selling fiction the evidence does not support.

---

## Summary: The Three Anchors

Every recommendation in this chapter follows from three numbers. Memorize
them, and you can derive the operational implications yourself.

| Anchor | Value | Source | Implication |
|--------|-------|--------|-------------|
| Senior agent adoption | 63.5% (vs. 49.7% regular) | Pragmatic Engineer 2026 (n=906) | Pilot with seniors, allocate licenses by verification capacity |
| The 60% ceiling | 60% of work (up from 28% YoY) | Anthropic Societal Impacts (n=132+53+200k) | Aim for transformation, not 100% |
| The delegation floor | >50% of engineers can only fully delegate 0-20% | Anthropic Societal Impacts | Verification is the binding constraint -- not a phase to escape |

If your adoption strategy contradicts any of these three anchors, the
empirical evidence is against you. If your adoption strategy is consistent
with all three, you are in alignment with the most rigorous data available
in early 2026.

---

*Sources for this chapter:
blog-addyosmani-code-agent-orchestra,
blog-anthropic-carta-healthcare-context-engineering,
blog-anthropic-claude-tag-context-awareness,
blog-anthropic-human-agent-teams,
blog-bvp-shopify-ai-playbook,
blog-cursor-better-models-ambitious-work,
blog-faros-claude-code-roi,
blog-fowler-boeckeler-tdd-in-the-agent-loop,
blog-pragmaticengineer-orosz-openai-software-factory,
blog-simonwillison-directly-responsible-individuals,
blog-thebatch-gpt55-hallucination-kimi-k26,
blog-thoughtworks-kamelman-sovereign-ai-dependency,
discussion-hn-agentic-coding-jobs,
docs-github-copilot-claude-sonnet4-deprecation,
docs-github-copilot-gpt52-deprecation,
failure-claudemd-ignored-compaction,
failure-hooks-enforcement-2k,
failure-sukit-parallel-session-ceiling,
paper-miller-speed-cost-quality,
practitioner-frankray78-netpace,
practitioner-getsentry-sentry,
practitioner-mikelane-pytest-test-categories,
practitioner-nikolays-postgres-dba,
research-anthropic-ai-transforming-work,
survey-pragmaticengineer-ai-tooling-2026*

*Last updated: 2026-12-06 (restructured from the earlier seven-chapter guide; moved sections keep their original text and dates of evidence)*
