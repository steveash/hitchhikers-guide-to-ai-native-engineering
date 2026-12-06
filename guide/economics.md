# Economics: Cost and Measured Impact

> Two questions decide whether any of this is worth it: what it costs, and
> what you measurably get. Cost is now driven by token volume, not seat
> licenses, and it varies enormously between engineers. Impact is smaller
> than vendor numbers and only visible with a careful measurement design.

---

> **Status: new chapter, first synthesis pending.** The 2026-12 restructure
> created this chapter. Sections below were moved here from the earlier
> chapters; the material listed under "Scope" has source notes in the corpus
> but has not been synthesized yet.

---

## Scope

- spend ceilings for unattended agents (below)
- choosing models per task tier (below)
- allocating access (below)
- measuring impact at the team level (below)
- token economics and spend governance: per-engineer budgets, chargeback,
  what drives volume, cost per outcome (not yet synthesized)

---

## Anti-Pattern: No Dollar Ceiling on Unsupervised Agent Spend

A consecutive-failure circuit breaker (see [Delegation](delegation.md#anti-pattern-no-circuit-breaker-on-retry-loops)) bounds a retry loop
you own in code. It does nothing for spend you *can't* guard that way — a
hosted or third-party agent, a fan-out that spawns work you never see, a demo
key that catches unexpected traffic, or a developer experimenting with no
sense of per-model cost. For those, cap the credential. Vercel AI Gateway
added a dollar-denominated budget on an API key: set a limit and the gateway
rejects further requests on that key once spend exceeds it, pooled across
every provider and model routed through the key (currently confirmed for
Vercel AI Gateway; whether other gateways ship the same primitive is not yet
documented).
[source: blog-vercel-ai-gateway-api-key-budgets, Claims 1, 3] [settled]

```bash
vercel ai-gateway api-keys create --name <NAME> --budget <DOLLARS> --refresh-period <PERIOD>
# --refresh-period: daily | weekly | monthly | none
```
[source: blog-vercel-ai-gateway-api-key-budgets, Claim 5] [settled]

Treat it as a blast-radius backstop, not an exact stop. The budget is a soft
cap checked at the *start* of each request, so the request that crosses the
line still completes — a $10 key one $50 request from its limit can land at
$60 before the next request is blocked — and a newly-set budget takes up to a
few minutes to enforce.
[source: blog-vercel-ai-gateway-api-key-budgets, Claims 2, 7] [settled]

A cap bounds the damage; it does not remove the cause. Waste usually traces to
design-time defaults — a premium model wired onto classification-grade work,
unbounded loops, verbose context — set during prototyping and never revisited
before production, which is why the durable fix moves the cost decision
upstream to those defaults rather than leaving it at the billing layer.
[source: blog-thoughtworks-kamelman-token-crisis, Claims 8, 9, 13] [anecdotal]

**Rule**: For any agent whose loop you can't guard in code — hosted,
third-party, or fan-out — put a dollar budget on the credential it spends
through as a soft blast-radius backstop, then fix the upstream default (model
tier, loop bound, context size) that made the runaway spend possible.
[source: blog-vercel-ai-gateway-api-key-budgets, Claim 4;
blog-thoughtworks-kamelman-token-crisis, Claim 13] [anecdotal]

---

## Model Mixing Across Orchestration Tiers

A second multi-model pattern — distinct from kevinsync's serial Claude-then-Codex
pipeline above — is to assign different models to different roles inside a
single orchestrator-subagent run. The Spiral team (Every) runs their lead agent
on Haiku and their drafting subagents on Opus:

> "The lead agent runs on Haiku: it fields incoming requests, poses quick
> follow-up questions when needed, then delegates the drafting to subagents
> running on Opus. When a user asks for multiple drafts, the subagents run
> in parallel."
> [source: blog-anthropic-managed-agents-dreaming-outcomes, Claim 8]

This is the first production-validated assignment in the corpus pairing a
specific cheap model with a specific expensive one for orchestrator-vs-subagent
work. The economic logic: routing and follow-up questions are latency-sensitive
but quality-tolerant; drafting is the opposite.
[source: blog-anthropic-managed-agents-dreaming-outcomes, Claim 8] [anecdotal]

The reverse assignment is also documented. Told, in a single Claude Code
instruction, to delegate coding to a cheaper model —

> For all coding tasks use your judgement to decide an appropriate lower
> power model and run that in a subagent

— Fable kept the top-tier model in the *main loop* for judgment, review, and
synthesis and downgraded the *implementation* subagents (sonnet for
substantive edits, haiku for trivial ones), recording its own rationale that
"implementation work rarely needs the top-tier model."
[source: blog-simonwillison-fable-judgement, Claims 4, 6, 7] [anecdotal]

Drew Breunig runs the same split across vendors, by hand: "I frequently chat
with Fable to interrogate and shape a design, before handing off a brief to
GLM." His cost case is that GLM 5.2 is "roughly 1/9th the cost" of Fable and
"for most rote coding it's more than sufficient. Especially when provided with
great context."
[source: blog-simonwillison-fable-end-free-lunch, Claims 4, 5] [anecdotal]
He also argues the split changes what harness work is worth: "Prior to Fable,
it felt silly to waste too much time improving your coding harness or context
strategies. A new model would arrive at the same price (or cheaper!) and paper
over most of your problems." Better harnesses, in his view, are what keep the
cheaper tier viable as prices fall.
[source: blog-simonwillison-fable-end-free-lunch, Claims 1, 6] [anecdotal]

**Debated: which role gets the capable model.** Spiral puts the capable model
in the subagents (they draft) and the cheap model in the orchestrator; Fable
puts the capable model in the orchestrator (it judges and reviews) and the
cheap model in the subagents (they implement to a fixed plan). The two cases
answer the same question in opposite directions, and the likely reconciling
variable is task type rather than layer: Spiral's subagents do
quality-sensitive drafting, Fable's do quality-tolerant implementation against
a settled plan [editorial]. The contradiction is tracked in issue #1627.

The judgement-based instruction delegates operational calls — which model,
when to write tests — not safety boundaries; it is not a license to loosen
"never" prohibitions.
[source: blog-simonwillison-fable-judgement, Claim 2] [anecdotal]

**Rule**: When you split work across model tiers, match the model to the
task's quality-sensitivity — capable model for drafting, judgment, and
synthesis; cheaper model for quality-tolerant execution — rather than
assigning by orchestrator-vs-subagent layer.
[source: blog-anthropic-managed-agents-dreaming-outcomes, Claim 8;
blog-simonwillison-fable-judgement, Claims 6, 7;
blog-simonwillison-fable-end-free-lunch, Claim 5] [emerging]

---

## License Allocation: By Verification Capacity, Not by Headcount

Faros's measurement framework includes a counterintuitive operational
recommendation: **reallocate licenses from low-value to high-value users
rather than spreading equally.**
[source: blog-faros-claude-code-roi, Claim 6] [anecdotal]

This is consistent with the staff+ adoption pattern (63.5% vs. 49.7%) and the
verification-capacity finding. A team rolling out Claude Code to 100 engineers
may get more total value from giving 30 engineers full access plus extensive
harness investment than from spreading thin licenses across all 100.
[source: blog-faros-claude-code-roi, Claim 6;
survey-pragmaticengineer-ai-tooling-2026, Claim 3] [editorial]

The honest framing: AI tools work best where the verification capacity is
highest. License allocation should follow verification capacity, not
headcount. This is uncomfortable because it looks like "tools for the senior
engineers, not the juniors," and that framing is partly correct -- but the
mechanism is verification, not seniority. A junior with strong review
instincts and a good harness should get a license; a senior who refuses to
review AI output should not.

---

## Measuring Impact

Most teams measuring AI tool ROI are measuring the wrong things. The Faros
methodology piece is the cleanest framework available for getting this right,
and the structural moves it recommends are independent of whether you buy the
Faros product.
[source: blog-faros-claude-code-roi] [stale]

### The right unit is the team; the right design is cohort comparison

Faros's foundational principle: **the right unit of measurement is the team,
not the individual; the right design is cohort comparison.**
[source: blog-faros-claude-code-roi, Claim 1] [stale]

Individual-level productivity is gameable, noisy, and politically toxic.
Team-level cohort comparison is the only design that controls for the local
conditions (stack, codebase familiarity, on-call rotations, review capacity)
that dominate individual-level variance. Any measurement program that ranks
individual engineers by AI productivity is doing it wrong; any program that
compares matched teams over time is doing it right.

The recommended methodology:

- **Matched teams**: Match on project complexity, tech stack, and developer
  seniority. The match is what makes the comparison meaningful.
- **Sample size**: 20-30 developers per group minimum. Below this, team-level
  metrics are too noisy to detect anything but very large effects.
- **Time window**: At least one quarter (Faros recommendation), preferably six
  months (Miller decay timeline). Anything shorter will overstate the gain.
[source: blog-faros-claude-code-roi, Claim 2;
paper-miller-speed-cost-quality, Claim 1] [emerging]

For teams that cannot run a true control (most teams), use before-and-after
measurement on the same team with explicit acknowledgment that this is weaker
than a cohort design and may attribute changes to AI that were caused by
other shifts (new hires, on-call changes, refactor sprints).
[source: blog-faros-claude-code-roi, Claim 2] [editorial]

### The four-layer measurement framework

Faros recommends three measurement layers. The Miller paper makes the case
for a fourth. Use all four:

**Layer 1: Granular usage and adoption.** Is the tool being used at all? The
median engineer who installs Claude Code and never opens it is the most
common failure mode. Track weekly adoption to catch disengagement before it
becomes invisible. Faros recommends a specific trigger: if adoption drops 20%
week-over-week, investigate the harness.
[source: blog-faros-claude-code-roi, Claims 4, 7] [stale]

**Layer 2: Code trust and acceptance.** Do engineers accept the suggestions?
Low acceptance rates indicate model/harness mismatch or eroded trust after
hallucinations. Acceptance rate is also a leading indicator: it drops before
engagement drops.
[source: blog-faros-claude-code-roi, Claim 4] [stale]

**Layer 3: Team-level performance.** Does any of this translate to outcomes?
PRs merged, features shipped, incidents resolved, cycle time. Pair with
Layer 4 below; performance metrics in isolation can hide quality regression.
[source: blog-faros-claude-code-roi, Claim 4] [stale]

**Layer 4: Quality outcomes.** Static analysis warnings, cognitive complexity,
incident rates, reversion rates. This layer is missing from the Faros
framework but is non-negotiable given the Miller findings: a team that ships
47% more PRs while complexity drifts up 41.6% is not winning. Shopify's
practice of tracking reversion rate (PR rollback frequency) is one
implementation; Sentry's `sentry-backend-bugs` skill (built on 638 real
production issues, 27M events) is a more sophisticated one.
[source: paper-miller-speed-cost-quality, Claims 2, 3;
blog-bvp-shopify-ai-playbook, Claim 6;
practitioner-getsentry-sentry] [emerging]

### Available measurement primitives (enterprise GitHub)

GitHub Enterprise teams using Copilot have vendor-native access to two PR
review fields in the Copilot usage metrics REST API (`GET
/orgs/{org}/copilot/metrics`, single-day and 28-day rolling windows,
added April 2026):

```
pull_requests.total_merged_reviewed_by_copilot
  → Count of merged PRs that received a Copilot code review.
  → Measures: Copilot review adoption penetration (Layer 1).
  → Does NOT measure: review quality or engineer engagement.

pull_requests.median_minutes_to_merge_copilot_reviewed
  → Median time from PR creation to merge for Copilot-reviewed PRs.
  → Measures: cycle time for the Copilot-reviewed cohort (Layer 3).
  → Does NOT measure: cycle time for non-Copilot-reviewed PRs.
```

[source: docs-github-copilot-pr-review-metrics, Claims 2, 3] [emerging]

The first field is an **adoption metric** — it tells you whether Copilot
review touched a PR, not whether the review helped. The second field is a
genuine **outcome metric**, but it is only half the measurement: to
determine whether Copilot review speeds up merges, you also need the same
metric for PRs *not* reviewed by Copilot in the same period. Compute this
from the GitHub PR API or a third-party analytics layer (e.g., Faros).
[source: docs-github-copilot-pr-review-metrics, Claims 3, 6] [anecdotal]

**Caveat**: These fields are restricted to GitHub Enterprise Cloud
administrators. They are unavailable on free/team GitHub.com plans. The
GitHub changelog positions Copilot review as already beneficial ("capture
how Copilot *helps* review pull requests") — treat this as a hypothesis to
test with these metrics, not a demonstrated finding.
[source: docs-github-copilot-pr-review-metrics, Claims 5, 6] [anecdotal]

These fields are a no-cost starting point for teams before investing in
a full Faros-style cohort study — if you are on GitHub Enterprise Cloud,
you already have access.

### Measure whether the shared harness is used, not just the tool

Seat and DAU counts say nothing about whether the shared skills, agents, and MCP
servers recommended above are actually being used. Two September 2026 additions
to the same API measure that. The first breaks Copilot CLI activity down by
customization type
[source: docs-github-copilot-cli-agentic-customization-metrics, Claims 3, 4] [settled]:

```
totals_by_skill / _custom_agent / _mcp / _slash_cmd / _plugin
  → Top five items by interaction_count. The unit differs by array:
    invocations (skills, slash commands, plugin skills), starts (custom
    agents), connection attempts (MCP servers).
  → Customer-defined names are hidden: grouped as `other`
    (`custom` for slash commands).

distinct_<type>_use_count
  → How many different items were used, including ones outside the top five.
  → Aggregate value counts each item once org-wide; it is not a sum
    of per-user counts.
```

The second adds a 28-day engagement count per feature. A user counts only after
using a feature "on at least two days during the 28-day period."
[source: docs-github-copilot-impact-dashboard-feature-engagement, Claim 1] [settled]
Code review is split into *active* (the user "manually requested a Copilot review
or applied a Copilot review suggestion") and *passive* (Copilot "was
automatically assigned to review the user's pull request without the user
actively engaging with the review").
[source: docs-github-copilot-impact-dashboard-feature-engagement, Claim 4] [settled]

Several traps are built into the field definitions:
- **Plugin counts are a subset of skill counts.** "you should not add the two
  together." [source: docs-github-copilot-cli-agentic-customization-metrics, Claim 9] [settled]
- **MCP `interaction_count` counts connections, not tool calls.** Two hundred
  tool calls on one connection count as 1.
  [source: docs-github-copilot-cli-agentic-customization-metrics, Claim 8] [settled]
- **Null is not zero.** Empty or zero means no activity. Null or absent means no
  data, for example during rollout.
  [source: docs-github-copilot-cli-agentic-customization-metrics, Claim 10] [settled]
- **Engagement counts overlap.** One user can count under several features, so
  the per-feature counts do not add up to a headcount.
  [source: docs-github-copilot-impact-dashboard-feature-engagement, Claim 5] [settled]

Because custom items are hidden, a team that standardized on its own skills will
see a top-five list dominated by `other`. The `distinct_*` counts are where
growth in the number of skills in use still shows up
[source: docs-github-copilot-cli-agentic-customization-metrics, Claims 5, 7] [settled].
GitHub presents the data as a way to "find enablement gaps." Nothing in the
source shows that customers changed course because of it
[source: docs-github-copilot-cli-agentic-customization-metrics, Claim 6] [anecdotal].

**Rule**: Track adoption of your shared harness with the `distinct_*` counts and
the two-of-28-days engagement figure. Count a high passive-to-active code-review
ratio as auto-assignment, not developer adoption. (GitHub Enterprise Cloud
Copilot only. For per-skill detail on custom skills, you need your own
telemetry.) [editorial]
[source: docs-github-copilot-cli-agentic-customization-metrics, Claims 5, 7;
docs-github-copilot-impact-dashboard-feature-engagement, Claims 1, 4] [settled]

### A measurement discontinuity to watch: June 15, 2026

Copilot daily-active-user counts are not comparable across June 15, 2026. Before
that date, usage reports were built from client-side telemetry alone, which "does
not always reach us" in proxy- or network-restricted environments — so "an active,
billed user could be absent from your reports"
[source: docs-github-copilot-usage-metrics-server-side-telemetry, Claim 1]
[settled]. The June 15 update added server-side telemetry, surfacing those
previously uncounted users
[source: docs-github-copilot-usage-metrics-server-side-telemetry, Claim 2]
[settled]. GitHub's own illustration: a report that showed 1,000 DAU "might now
show 1,050"
[source: docs-github-copilot-usage-metrics-server-side-telemetry, Claim 3]
[anecdotal].

A ~5% step-up in DAU the week of June 15 is improved coverage, not adoption
growth — and the inverse risk is worse: a genuine drop can be masked by the
coverage gain, defeating the 20%-week-over-week trigger above. The newly surfaced
users also carry empty `totals_by_ide` / `totals_by_feature` breakdowns, so the
sum of those breakdowns runs below the DAU total by design
[source: docs-github-copilot-usage-metrics-server-side-telemetry, Claim 4]
[settled].

**Rule**: Mark June 15, 2026 as a break point in any Copilot adoption trend line.
Do not compare DAU across it without accounting for the coverage change, and
expect breakdown sums to fall short of the top-line count for proxy-heavy orgs.
[source: docs-github-copilot-usage-metrics-server-side-telemetry, Claims 1, 2, 3, 4] [settled]

### Vanity metrics to avoid

Faros enumerates the metrics that look like productivity wins but measure
nothing useful:

- **Lines of code** -- the canonical vanity metric. Goes up reliably, means
  nothing.
- **Raw PR counts** -- same problem; an engineer who splits one good PR into
  five bad ones gets credit for 5x productivity.
- **Autocomplete acceptance percentages** -- measures "did the model say
  something the engineer accepted," not "did the suggestion improve the code."
[source: blog-faros-claude-code-roi, Claim 5] [stale]

> "Individual output increases dramatically, but organizational delivery
> velocity stays flat."
> [source: blog-faros-claude-code-roi, Claim 5] [stale]

This sentence is the productivity paradox in one line. A measurement program
that reports individual output without reporting organizational delivery is
producing the wrong report.

A named enterprise practitioner reaches the same verdict on lines of code from
the other side of the room. Chintan Turakhia, Senior Director of Engineering at
Coinbase (a 2,400-developer engineering org), rejects code volume as a
measurement target outright:

> "We want to shift the focus to outcomes, not inputs. Every new line of code
> is a risk. We should not be incentivizing that."
> [source: blog-cursor-coinbase-agent-first-adoption, Claim 10] [emerging]

Coinbase's replacement north-star is time from idea to production, not a count
of code or PRs [source: blog-cursor-coinbase-agent-first-adoption, Claim 10]
[emerging]. The analytics vendor (Faros) and the practitioner (Coinbase) now
converge from independent vantage points: the input metrics that rise most
reliably under AI adoption are the ones worth measuring least. [editorial]

### Fix the unit before you fix the metric

The metrics above are bad numerators. Matt Wood (AWS Chief AI & Technology
Officer) names the structural problem underneath them — an AI business case
sets a precise cost against a vague return: "Most AI business cases start
with a cost that's easy to count: licenses, model calls, tokens. The return
sits opposite it as productivity, better decisions, improved experience,
transformation. Those may all be real. They're also too broad to sit across
from a number that precise."
[source: blog-mattwood-unit-of-return, Claim 3] [anecdotal]

His fix is to make both sides share a unit, gated on three questions:

```
1. What useful result will the system produce?
2. What evidence will show the result is good enough?
3. What will the full path to that result cost?
```
*Verbatim from the essay's own section headers.*
[source: blog-mattwood-unit-of-return, Claim 5; Concrete Artifacts]
[anecdotal]

Question 3 is the one a token bill answers wrongly: "The model call is one
part of the answer. A system may also search, use other software, check its
own work, retry or hand off to a person." Build, integration, and
process-change costs land before the first result; maintenance lands after.
[source: blog-mattwood-unit-of-return, Claim 8] [anecdotal]
The payoff is provider substitutability. With the same unit on both sides,
"The business can move between them and keep getting resolved requests."
[source: blog-mattwood-unit-of-return, Claim 9] [anecdotal]

This does not retire token counting. Wood keeps it explicitly for operations
— "Developers will still count tokens to manage cost, monitor response times
and catch runaway loops" — and rejects token price only as a stand-in for
business value.
[source: blog-mattwood-unit-of-return, Claim 10] [anecdotal]

Teams running gh-aw workflows do not have to build the unit; the platform
emits it. [editorial] The OpenTelemetry attribute reference names the fields
directly:

```
gh-aw.outcome.accepted             Accepted count
gh-aw.outcome.acceptance_rate      Accepted fraction
gh-aw.outcome.waste_rate           Rejected fraction
gh-aw.outcome.noop_rate            No-op fraction
gh-aw.outcome.zero_touch_count     Zero-touch accepted count
gh-aw.outcome.zero_touch_rate      Zero-touch accepted fraction
gh-aw.outcome.median_resolution_sec
```

Cost per accepted result is then a division rather than a research project:
AI credits consumed (`gh-aw.aic`) over `gh-aw.outcome.accepted`.
[source: docs-ghaw-open-telemetry-attributes, Claim 6] [settled]
Per-item spans carry `changed_files`, `additions`, `deletions`, and
`review_comments` alongside a `zero_touch` boolean, so "are large agent PRs
rejected more often than small ones" is a query rather than a study.
[source: docs-ghaw-open-telemetry-attributes, Claim 7] [settled]

**Rule**: Before adding another metric, define the accepted result your
agents produce, then report value per accepted result and full cost per
accepted result — full cost including retries, self-checks, handoffs to a
person, and the build and maintenance the token bill omits.
[source: blog-mattwood-unit-of-return, Claims 5, 8] [anecdotal]

### The 27% finding: measure new categories of work

The Anthropic transformation report contains the most under-discussed metric
in the AI productivity literature: **27% of Claude-assisted work consists of
tasks that wouldn't have been done otherwise.**
[source: research-anthropic-ai-transforming-work, Claim 3] [stale]

A significant fraction of "AI productivity" is not "doing the same work
faster" but "doing additional work that wasn't worth doing before." A team
that measures only "lines of code per engineer per week" or "PRs merged" will
miss the entire 27%. The correct metric is whether *new categories of work*
are being done -- quality-of-life improvements, exploratory prototypes,
internal tools, the "papercut fixes" Anthropic identified as 8.6% of tasks.
[source: research-anthropic-ai-transforming-work, Claims 3, 6] [stale]

The most concrete enterprise example of this category is National Australia
Bank's Assembly mainframe migration — a project the bank had not attempted
because it lacked Assembly expertise:

> "Before Cursor, we couldn't even think about moving away from Assembly.
> We just didn't have the expertise or time to tackle an enormous project
> like this manually."
> — Harjot Singh, Engineering Manager
> [source: blog-cursor-nab-legacy-migration, Claim 6]

> "Without Cursor, the time and cost of this migration would have been
> greater than the value we'd get from it."
> — Harjot Singh, Engineering Manager
> [source: blog-cursor-nab-legacy-migration, Claim 6]

This is a viability claim, not a velocity claim. The same pattern appears
in NAB's greenfield Kotlin/Android payment app, completed in less than
three weeks by a team with no prior Kotlin experience: "We've seen a 5-8x
improvement in development velocity. But the main thing is we wouldn't have
even tried to build this app without Cursor"
[source: blog-cursor-nab-legacy-migration, Claim 7] [emerging]. Treat
"wouldn't have tried" as a distinct value category from "now faster" — and
treat the source as vendor case-study evidence, since it is published on
Cursor's blog with named NAB engineers but no independent validation.

**Recommendation**: Add an explicit "new-categories-of-work" metric to your
measurement program. Count the prototypes, the internal tools, the
documentation improvements that landed because someone could now ship them in
an afternoon — and separately count the projects that were not on the
roadmap because the expertise to staff them was unavailable. This is where
a meaningful chunk of AI value lives, and no standard productivity dashboard
surfaces it.

### The realistic ceiling is much lower than the vendor pitch

Three sources independently converge on a much lower productivity number than
the typical vendor narrative.

- **Shopify** estimates 20% productivity improvement, characterized by
  Farhan as a "humble estimate."
  [source: blog-bvp-shopify-ai-playbook, Claim 5] [anecdotal]
- **Anthropic** engineers self-report 50% productivity gains, but the same
  report acknowledges that self-reported productivity is the least reliable
  evidence available; the METR study (pre-cutoff) found self-reports wildly
  diverging from instrumented measurement.
  [source: research-anthropic-ai-transforming-work, Claim 2] [anecdotal]
- **Miller et al.** show that the early velocity spike (281% in month 1)
  decays to zero by month 3 -- meaning any measurement window shorter than
  three months will systematically overstate the durable gain.
  [source: paper-miller-speed-cost-quality, Claims 1, 4] [stale]

The realistic ceiling for organizational productivity gains in a large
company appears to be in the 10-30% range, with the upper bound requiring
continuous quality investment to sustain. Anything claiming "5x developer
productivity" is marketing. Anything above 30% should be questioned and
checked against a 6-month measurement window.
[source: blog-bvp-shopify-ai-playbook, Claim 5;
paper-miller-speed-cost-quality, Claims 1, 4;
research-anthropic-ai-transforming-work, Claim 2] [editorial]

---

*Sources for this chapter:
blog-anthropic-managed-agents-dreaming-outcomes,
blog-bvp-shopify-ai-playbook,
blog-cursor-coinbase-agent-first-adoption,
blog-cursor-nab-legacy-migration,
blog-faros-claude-code-roi,
blog-mattwood-unit-of-return,
blog-simonwillison-fable-end-free-lunch,
blog-simonwillison-fable-judgement,
blog-thoughtworks-kamelman-token-crisis,
blog-vercel-ai-gateway-api-key-budgets,
docs-ghaw-open-telemetry-attributes,
docs-github-copilot-cli-agentic-customization-metrics,
docs-github-copilot-impact-dashboard-feature-engagement,
docs-github-copilot-pr-review-metrics,
docs-github-copilot-usage-metrics-server-side-telemetry,
paper-miller-speed-cost-quality,
practitioner-getsentry-sentry,
research-anthropic-ai-transforming-work,
survey-pragmaticengineer-ai-tooling-2026*

*Last updated: 2026-12-06 (restructured from the earlier seven-chapter guide; moved sections keep their original text and dates of evidence)*
