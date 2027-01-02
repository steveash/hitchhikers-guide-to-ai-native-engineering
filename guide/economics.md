# Economics: Cost and Measured Impact

> Two questions decide whether any of this is worth it: what it costs, and
> what you measurably get. Cost is a metered token bill, not a seat count.
> It grows when models improve and is concentrated in a few people and
> workloads, so govern it in this order: attribution, defaults, limits.
> The gain reported at team level is much smaller than output counts
> suggest, and review capacity limits it. Judge the spend by full
> cost per accepted result, compared across teams for at least a quarter.

---

## What Drives Spend

Forecast AI spend from token volume. Seat count times list price does not
describe the bills reported in this chapter. Three things move the volume: how much
work people hand to agents, how long and how parallel that work runs, and
which model does it. [editorial]

### Volume rises when the model gets better

A better or cheaper model does not shrink the bill. Three dated cases:

- **Cursor, late 2025.** After major model improvements, workers sent 44%
  more agent messages per week, and high-complexity messages rose 68%.
  Cursor reads this as "a Jevons-style dynamic where usage tends to rise
  with capability rather than fall."
  [source: blog-cursor-cfo-council, Claim 5] [emerging]
- **Databricks, September 2026.** Rolling GPT-6 Astra out to about 3,500
  engineers after a pilot of about 200 "increased total coding spend by
  ~60%". This reaches the corpus second-hand, through a news digest.
  [source: blog-latentspace-ainews-reality-checks-gas-town-astra-cost, Claims 3, 4] [anecdotal]
- **Fable 5.1, September 2026.** The cache-read price fell 75%, yet
  Artificial Analysis measured cost per task at maximum effort about 20%
  higher than on Fable 5, because the new model wrote roughly 1.7 times as
  many output tokens.
  [source: blog-latentspace-ainews-fable-mythos-51-launch, Claims 2, 3] [emerging]

Organization-level figures match. JetBrains reports that its AI development
expenses "increased roughly 10x" in six months, and Thoughtworks that its
internal frontier-model bill was "growing about 27% a month" in September
2026.
[source: blog-jetbrains-central-cli-cost-origin-story, Claim 1;
blog-thoughtworks-nolan-renting-the-frontier, Claim 1] [anecdotal]
Uber's 2026 AI budget, set in 2025, was gone within four months, as Claude
Code adoption went from 32% to 84% of about 5,000 engineers.
[source: blog-simonwillison-uber-caps-usage, Claim 1;
blog-thoughtworks-omahony-feature-token-budgets, Claim 1] [emerging]

The direction is not fixed. Across 27 companies interviewed by The Pragmatic
Engineer in October 2026, "June and July saw peak monthly spend at nearly
all companies, and costs have roughly halved for those on API plans".
Interviewees put the fall down to a newer model generation and a move to
open models.
[source: blog-pragmaticengineer-orosz-roi-of-ai-spend, Claim 4] [anecdotal]
A bill that can grow tenfold in six months and halve in three cannot be
budgeted once a year from last year's number. [editorial]

### Long-running and multi-agent work multiplies tokens

A long session pays for its history again on every turn, and every subagent
or parallel worker is another session. The mechanics, and the operations
that silently break the prompt cache and raise the price of each turn, are
in [Context](context.md#principle-2-keep-the-stable-prefix-stable). This
page covers only what they do to the bill. [editorial]

Cursor ran one large task under four model mixes with the same swarm
harness. Quality was similar. Total cost ran "from $1,339 for the Opus 4.8
hybrid to $10,565 for GPT-5.5 alone", and workers carried at least 69% of
the tokens in every run.
[source: blog-cursor-agent-swarm-model-economics, Claim 15] [emerging]
This is one first-party experiment, but it shows the size of the range: an
eightfold difference in cost for the same result, decided by configuration.
[editorial]

When you attribute cost, count everything a session spawns. GitHub's
session limit for Copilot CLI draws the boundary at "model calls,
subagents, and background work like compaction".
[source: docs-github-copilot-cli-sdk-session-credit-limits, Claim 3] [settled]

Verification is a large share of the volume. One practitioner, Cindy
Sridharan, reports: "70% of my daily token spend goes into verifying
patches, and only ~20-30% into creating them." Martin Fowler adds, from
conversations with enterprise users, that one customer request "may trigger
a dozen turns to other models to probe its input and verify its output."
[source: blog-fowler-fragments-2026-11-10, Claims 5, 6] [anecdotal]
Both are self-reports with no method or task mix. If they hold for you,
the largest line in the bill is the one that makes the output usable, and
the wrong place to economize. [editorial]

The checks can also cost more than the model. Cate Huston is CTO of Twill,
which had two engineers and an intern in July and August: "In September, our CI
spend was higher than our AI spend, in part thanks to the Max subscription,
which wouldn’t have been the case on API metered usage."
[source: blog-pragmaticengineer-orosz-essay-challenge-category-winners-part2, Claims 4, 6] [anecdotal]
No dollar amounts are given. If your agents run on flat-rate plans, put CI on
the same report as model spend before deciding which one to cut; ways to
reduce the CI side are in
[Verification](verification.md#plan-ci-capacity-for-agent-volume-and-select-tests).
[editorial]

### Spend is concentrated in a few people and workloads

- Cursor's usage logs: p99 developers produced 46 times more AI-assisted
  lines per day than the median active user and merged 15 times more pull
  requests per week.
  [source: blog-cursor-cfo-council, Claim 6] [settled]
  Cursor says spend and token consumption are concentrated the same way,
  "more unequal than income distribution in any country in the world", but
  publishes no coefficient.
  [source: blog-cursor-cfo-council, Claim 7] [emerging]
- Thoughtworks, from 18 months of gateway logs: "a few hundred heavy users
  who drive most of the spend", and three workloads that carried about 27%
  of the bill.
  [source: blog-thoughtworks-nolan-renting-the-frontier, Claims 6, 7] [anecdotal]
- Inside one 5,000-employee company with a $1,000 soft cap, backend
  engineers ran about $1,500 a month and staff engineers and leads about
  $2,500. Across companies, "Company size and spend on AI are unrelated":
  a two-person shop spent $3,000 per developer per month while a public
  company with 1,500 engineers capped spend at $150.
  [source: blog-pragmaticengineer-orosz-roi-of-ai-spend, Claims 3, 11] [anecdotal]
- At the top of the range, OpenAI's own researchers (internal telemetry,
  2026-11): about $2,400 a day for the median researcher and about $23,000
  for the 90th percentile, at API list prices rather than what OpenAI pays.
  The median was up 62% on September.
  [source: blog-openai-research-acceleration-jagged-frontier, Claim 3] [emerging]

High spenders are not the problem by default. Anthropic's cost guidance for
Claude Code says high-cost sessions are often the highest-value ones and
that "Waste tends to sit in the long middle of heavy spenders", for example
an expensive model on routine work or a forgotten scheduled task. It gives
no measurement.
[source: blog-anthropic-claude-code-google-cloud-costs-roi, Claim 2] [anecdotal]

**Rule**: Forecast from the distribution of token use per person and per
workload, and redo the forecast whenever a new model tier is rolled out. An
average per seat describes neither the few who drive the bill nor the
median user.
[source: blog-cursor-cfo-council, Claims 5, 7;
blog-thoughtworks-nolan-renting-the-frontier, Claim 7;
blog-latentspace-ainews-reality-checks-gas-town-astra-cost, Claim 4] [anecdotal]

---

## Spend Governance

Work in this order: make spend visible and attributable to a person and a
team, set defaults so that the cheap path is the normal path, then set
limits with a way to exceed them. [editorial] Anthropic orders its own
enterprise controls similarly (access, then model controls, then hard caps)
and gives the reason for putting caps last: "it's hard to set a sensible
limit before you've seen a month of real usage."
[source: blog-anthropic-cost-visibility-control, Claim 5] [settled]
Its later guidance for Claude Code starts with an organization-wide cap, a
default model and a model allowlist, "then refine by role and team as usage
data comes in."
[source: blog-anthropic-claude-code-google-cloud-costs-roi, Claim 14] [emerging]
Read together: a loose organization-wide backstop on day one, per-person
limits once you have data. An agent nobody is watching needs its own
ceiling from its first run (see the next section). [editorial]

### What the organizations that ran over budget did

Every case below is from 2026. None is a controlled comparison. They show
what was tried, and only some report a result.

- **Uber.** By June it had capped each employee at "$1,500 in monthly token
  spending per AI coding tool".
  [source: blog-simonwillison-uber-caps-usage, Claim 2] [emerging]
  By October this had become spend tiers: an engineer gets a default tier,
  and "When they hit the limit, their manager can sign off to spend more in
  that month." Background agents have their own tier, and a plugin reviews
  each engineer's sessions and suggests cheaper habits. Orosz reports that
  Uber cut token costs by about 50% over recent months. The figure is in
  his narration, not the interview, with no baseline or method given.
  [source: blog-pragmaticengineer-orosz-ubers-ai-infra-from-the-inside, Claims 3, 4, 5] [anecdotal]
  Uber's own engineering blog (August 2026) gives its figures. Between
  February and August, weekly active users grew about 7x and weekly agentic
  requests 9.4x, while total spend stayed flat from April. With the model
  held constant, "cost per 1,000 model requests is down almost 34% from its
  peak" and "cost per session is down 52% from its June peak." These are
  self-reported, measured against peaks, and the effect of each change is
  not separated.
  [source: blog-uber-medisetty-efficient-software-factory, Claims 3, 4] [emerging]
  The defaults it describes: subagents on a cheaper model, a one-hour prompt
  cache lifetime for interactive sessions, and alerts "at 50/80/100% of
  expected spend".
  [source: blog-uber-medisetty-efficient-software-factory, Claims 6, 8, 9] [emerging]
  Automatic compaction triggers at 400K tokens even on 1M-context models.
  [source: blog-uber-medisetty-efficient-software-factory, Claim 5] [anecdotal]
- **Microsoft.** Ended most internal Claude Code licenses and moved
  engineers to its own Copilot CLI, reportedly because token costs ran past
  the annual AI budget months early.
  [source: blog-thoughtworks-kamelman-token-crisis, Claim 3] [emerging]
- **JetBrains.** Considered limiting developers to one or two tools and
  rejected it: "limiting ourselves in this way would likely cause us to
  miss out on the best options at any given time." It routed all agent
  traffic through its existing AI gateway instead, so that budgets apply to
  third-party tools as well as its own.
  [source: blog-jetbrains-central-cli-cost-origin-story, Claims 3, 7] [emerging]
- **Thoughtworks.** One gateway with three fixed tiers (frontier,
  open-weight, light). "Every request is metered and attributed to a
  person, a workload and a business unit, with budgets per person and per
  unit, and spend charged back to the unit that creates it." The post
  reports a forecast, not yet a result.
  [source: blog-thoughtworks-nolan-renting-the-frontier, Claims 9, 10, 11] [anecdotal]
- **Databricks.** Created a separate sub-budget for GPT-6 Astra "to
  encourage selective use".
  [source: blog-latentspace-ainews-reality-checks-gas-town-astra-cost, Claim 4] [anecdotal]
- **A 100-person AI SaaS company.** Runs a public Slack channel that pings
  people who are near their limit. To ask for more, "you run an AI skill
  that looks for common reasons why you might be burning tokens", then you
  ask your manager.
  [source: blog-pragmaticengineer-orosz-roi-of-ai-spend, Claim 13] [anecdotal]

The cost of doing nothing is also on record. J.R. Storment of the FinOps
Foundation: "In April and May, I started hearing from companies: 'Oh my
god, we are 3x over our entire 2026 token budget and it's only April'".
One unnamed company reportedly ran up a $500 million bill in a single month
"after failing to set usage limits."
[source: blog-thoughtworks-kamelman-token-crisis, Claim 6] [emerging]

### Attribution first: one layer every request passes through

JetBrains tried three things in sequence, and the sequence is the lesson.
Pulling data by hand from each tool's console into spreadsheets "took four
days" and produced a one-time snapshot. Dashboards built on each tool's
usage API gave continuing visibility, "but we still couldn't set or enforce
spending limits conveniently." Only routing every request through one
traffic layer let it apply budgets to third-party tools.
[source: blog-jetbrains-central-cli-cost-origin-story, Claims 4, 5, 7] [settled]

Uber made the same choice earlier. One gateway in front of every model, in
place since 2023, carries per-user and per-caller attribution, spend
tracking and audit logging: "Every model request at Uber goes through
this."
[source: blog-pragmaticengineer-orosz-ubers-ai-infra-from-the-inside, Claim 1] [emerging]

You may not need to build this. If your usage runs through one vendor, its
admin analytics already break spend down "by person, team, and model", with
exports meant to reconcile against the invoice.
[source: blog-anthropic-cost-visibility-control, Claim 9] [settled]
JetBrains needed its own layer because its developers use three to five AI
tools in a given month, and it says plainly when the effort is not worth
it: "If your AI usage is not that big and costs aren't yet a pressure
point, the economics probably won't work in your favor."
[source: blog-jetbrains-central-cli-cost-origin-story, Claims 2, 14] [settled]

### Defaults before limits

Most waste is decided at design time. Thoughtworks' diagnosis: "Token waste
at this scale is rarely caused by individual developers. It's caused by
defaults [...] that were set during a prototyping phase and never revisited
before production." The named defaults: a premium reasoning model on
classification-grade work, retry loops with no hard bound, conversation
history prepended to every request, and retrieval that fetches generously
because it looks cheap. The essay gives no frequency for any of them.
[source: blog-thoughtworks-kamelman-token-crisis, Claims 8, 9] [anecdotal]

Fix these before you cap anyone:

- **Set the default model.** Anthropic's observation: "most people will
  stick to the model default; if they want to switch models, they usually
  are switching for a reason."
  [source: blog-anthropic-claude-code-google-cloud-costs-roi, Claim 5] [anecdotal]
  Its enterprise guidance is to entitle the teams doing the hardest work to
  the most capable models "and default everyone else to Sonnet."
  [source: blog-anthropic-cost-visibility-control, Claim 7] [settled]
- **Don't start the agent when a script can decide.** In GitHub Agentic
  Workflows the first cost control listed is a deterministic check that
  cancels the run before the agent job starts, so that no inference is
  billed at all.
  [source: docs-ghaw-cost-management, Claim 5] [settled]
- **Treat the trigger as a cost decision.** The same reference rates
  workflows fired by pushes and check runs as high cost risk, and scheduled
  ones as predictable, because the schedule fixes the number of runs.
  [source: docs-ghaw-cost-management, Claims 9, 10] [settled]
  (Both points are documented for GitHub Agentic Workflows only; see
  [its tool notes](ref-github-agentic-workflows.md#cost-management).)

### Limits per engineer and per team

Limits are now normal. Among the 27 companies: "It's normal to have a
spending cap in place at medium-and-above spenders, where additional spend
needs to be justified. Most people say the caps are easily avoided."
[source: blog-pragmaticengineer-orosz-roi-of-ai-spend, Claim 5] [emerging]

Caps reported during 2026, per person per month:

| Organization | Cap | How it behaves |
|---|---|---|
| Uber (June) | $1,500 per tool | separate budget for each tool |
| Series D hospitality company | $1,500 default | can request more |
| Public SaaS company, ~600 engineers | $1,200 | under 5% of developers hit it |
| Public company, 5,000 employees | $1,000 soft | short justification form |
| AI SaaS company, ~100 employees | $2,000 | raises rarely granted |
| Multinational, 10,000+ employees | $4,000 hard | average spend about $1,000 |
| Quant trading firm, ~2,000 developers | $25,000 | average spend about $1,600 |

[source: blog-pragmaticengineer-orosz-roi-of-ai-spend, Claims 5, 7, 13;
blog-simonwillison-uber-caps-usage, Claim 2] [anecdotal]

Most of these caps work as a trigger for a conversation, not as a ration.
Where both figures are given the cap sits well above average spend, and
most have an approval path. [editorial]

Two questions remain once a cap exists. Who can lift it: at Uber the
manager does, and JetBrains is building the same, putting limits "in the
hands of engineering managers, since they're the ones who know how many
tokens their team needs and who needs them" (not shipped at publication).
[source: blog-pragmaticengineer-orosz-ubers-ai-infra-from-the-inside, Claim 3;
blog-jetbrains-central-cli-cost-origin-story, Claim 12] [emerging]
And who pays: Thoughtworks plans to teach people how their choices drive
cost before the first chargeback bill arrives, on the grounds that "Wider
access only stays affordable if people understand how their choices drive
cost." No outcome is reported yet.
[source: blog-thoughtworks-nolan-renting-the-frontier, Claim 13] [anecdotal]

### Counter-evidence: what caps and leaderboards get wrong

**A flat cap flags the wrong people.** Google's argument for analysing
sessions by behaviour instead: "A token count tells you how much the agent
wrote, not how useful or impactful the output was." It recommends narrow
guardrails, "such as capping single-turn output length or follow-up turns
that add no new source documents, rather than setting a flat session token
cap."
[source: blog-google-agent-anomaly-detection-token-misuse, Claims 2, 9] [emerging]
Its supporting results are vendor-run on a simulated document-review
workload and may not transfer to coding agents.
[source: blog-google-agent-anomaly-detection-token-misuse, Claims 7, 8] [anecdotal]

**Consumption is not merit.** An employee-built token leaderboard at Meta
turned consumption into a status symbol. Shopify renamed its own
leaderboard a usage dashboard, "as we don't want to encourage 'competing'
to make it to the top of this board".
[source: blog-thoughtworks-omahony-feature-token-budgets, Claims 3, 8a] [anecdotal]
Duolingo reversed a decision to evaluate developers on AI-activity metrics
"after discovering that usage does not reliably correlate with value
creation."
[source: blog-thoughtworks-kamelman-token-crisis, Claim 5] [settled]

**Rule**: Route agent traffic through one layer that attributes every
request to a person and a team. Watch a month of usage, set a default
model, then set per-person limits several times above typical spend, with a
manager-approved way to exceed them. Never score people on how much they
consume.
[source: blog-jetbrains-central-cli-cost-origin-story, Claims 5, 7;
blog-anthropic-cost-visibility-control, Claim 5;
blog-pragmaticengineer-orosz-roi-of-ai-spend, Claim 5;
blog-pragmaticengineer-orosz-ubers-ai-infra-from-the-inside, Claim 3;
blog-thoughtworks-kamelman-token-crisis, Claim 5] [emerging]

---

## Anti-Pattern: No Dollar Ceiling on Unsupervised Agent Spend

A monthly limit per person does not stop a loop from burning a month's
allowance overnight. A consecutive-failure circuit breaker (see
[Delegation](delegation.md#anti-pattern-no-circuit-breaker-on-retry-loops))
bounds only a retry loop you own in code. [editorial] Vercel names the
cases that are left: "Autonomous workflows that can loop or fan out without
supervision", "Demos and prototypes that could catch unexpected traffic if
shared or shipped", and "Developers exploring or experimenting without a
sense of per-model cost".
[source: blog-vercel-ai-gateway-api-key-budgets, Claim 4] [settled]

Put the ceiling where the money leaves:

- **On the key.** A Vercel AI Gateway API key can carry a dollar budget
  with a refresh period. Once spend exceeds it, the gateway rejects further
  requests on that key, pooled across every provider and model routed
  through it.
  [source: blog-vercel-ai-gateway-api-key-budgets, Claims 1, 3] [settled]
- **On the session or run.** Copilot CLI and the Copilot SDK accept a
  credit limit for one session, which GitHub calls "especially useful for
  automation, where no one is actively monitoring the agent's work."
  [source: docs-github-copilot-cli-sdk-session-credit-limits, Claims 1, 2] [settled]
  For scheduled agents on its managed platform, Anthropic suggests a
  per-run cap of three to five times the cost of a normal run, tightened
  from real data. The multiplier is a starting heuristic, not a measured
  result.
  [source: blog-claude-dev-building-effective-agent-automations, Claim 11] [anecdotal]
- **On the person's day.** Shopify's Farhan Thawar: "if personal spend
  spikes within a day, we can cut off access immediately, and you can renew
  if the usage spike was deliberate". He reports that the breaker has
  caught runaway agents and exposed bugs in Shopify's own infrastructure.
  [source: blog-thoughtworks-omahony-feature-token-budgets, Claim 8a] [anecdotal]

These ceilings are backstops with margin, not exact stops. Vercel's budget
"is a soft cap, not a hard limit. The check runs at the start of each
request, so the request that crosses the limit still completes". Copilot's
is soft for the opposite reason: "usage is only known after a response
returns". A new or changed Vercel budget can also take minutes to apply.
[source: blog-vercel-ai-gateway-api-key-budgets, Claims 2, 7;
docs-github-copilot-cli-sdk-session-credit-limits, Claim 7] [settled]

A ceiling can also fail silently: "A run that hits its cap pauses instead
of failing, so a cap set too low looks like a brief that went quiet."
[source: blog-claude-dev-building-effective-agent-automations, Claim 11] [anecdotal]

A cap bounds the damage and leaves the cause in place. Thoughtworks' advice
is to "move the decisions that generate the cost upstream, to where they
can actually be governed", which here means the defaults listed under
[Defaults before limits](#defaults-before-limits).
[source: blog-thoughtworks-kamelman-token-crisis, Claim 13] [anecdotal]

**Rule**: For any agent that runs without someone watching, put a dollar
ceiling on the key, session or run it spends through, sized at a few times
a normal run, and alert when it trips. Then fix the upstream default (model
tier, loop bound, context size) that let spend run away. (Confirmed for
Vercel AI Gateway keys, Copilot CLI and SDK sessions, and Claude Managed
Agents runs; whether your own gateway offers the same primitive is not
documented here.)
[source: blog-vercel-ai-gateway-api-key-budgets, Claims 2, 4;
docs-github-copilot-cli-sdk-session-credit-limits, Claims 2, 7;
blog-claude-dev-building-effective-agent-automations, Claim 11;
blog-thoughtworks-kamelman-token-crisis, Claim 13] [anecdotal]

---

## Choosing Models per Task Tier

Match the model to how hard the task is, in both directions. Anthropic's
cost guide names the two ways to get it wrong: "Assigning a less expensive
model complex reasoning often makes the finished task more expensive,
because it burns tokens on retries and needs more human correction. Putting
a frontier model on basic document processing pays for capabilities the
task never uses."
[source: blog-anthropic-cost-visibility-control, Claim 2] [settled]
That is the vendor's reasoning, with no measurement behind it in the
article. The measurements that exist point the same way:

- In Cursor's usage data, "cost per agent request varied by nearly 9 times
  across model families, while cost per accepted line varied by roughly 7
  times." 84% of its power users already use more than one model a week.
  [source: blog-cursor-cfo-council, Claims 8, 9] [settled]
- In Cursor's swarm experiment the cheapest run paired a frontier planner
  with a cheap worker model. The planner "produced a small fraction of the
  tokens but roughly two-thirds of the cost", and the whole worker fleet
  cost $411, against $9,373 when the workers ran on a frontier model.
  [source: blog-cursor-agent-swarm-model-economics, Claim 15] [emerging]
- In a ten-run experiment on one Java service, a cost-optimized model with
  a harness of contracts and contract-test sensors matched the frontier
  model without one: "a harnessed Luna attempt cost about 33% less than an
  unharnessed Sol attempt ($0.273 vs $0.406), and both conditions achieved
  the same 10-for-10 acceptance rate in this sample." The harnessed runs
  took about 35 minutes against 7.
  [source: blog-fowler-jain-are-harnesses-worth-the-cost, Claim 3] [anecdotal]
  The costs "exclude the upfront effort of authoring, reviewing, and
  maintaining the contracts, examples, assertions, and harness."
  [source: blog-fowler-jain-are-harnesses-worth-the-cost, Claim 12] [settled]
  Without the harness the cheaper model passed 3 of 10; the comparison is
  in [Evals](evals.md#some-harness-changes-move-correctness-a-great-deal).

### Three ways to split the work

**Cheap router, capable workers.** At Spiral (Every), "The lead agent runs
on Haiku: it fields incoming requests, poses quick follow-up questions when
needed, then delegates the drafting to subagents running on Opus."
[source: blog-anthropic-managed-agents-dreaming-outcomes, Claim 8] [anecdotal]
Routing and follow-up questions need speed and tolerate lower quality.
Drafting is the opposite. [editorial]

**Capable main loop, cheaper implementers.** Told in one Claude Code
instruction to delegate coding to a cheaper model,

> For all coding tasks use your judgement to decide an appropriate lower
> power model and run that in a subagent

Fable kept the top-tier model in the main loop for judgment, review and
synthesis and downgraded the implementation subagents (Sonnet for
substantive edits, Haiku for trivial ones), recording its own rationale
that "implementation work rarely needs the top-tier model."
[source: blog-simonwillison-fable-judgement, Claims 4, 6, 7] [anecdotal]
That instruction hands over operational calls such as which model to use.
It does not loosen any "never" rule.
[source: blog-simonwillison-fable-judgement, Claim 2] [anecdotal]
Drew Breunig runs the same split across vendors by hand: "I frequently chat
with Fable to interrogate and shape a design, before handing off a brief to
GLM." His cost case is that GLM 5.2 is "roughly 1/9th the cost" of Fable
and "for most rote coding it's more than sufficient. Especially when
provided with great context."
[source: blog-simonwillison-fable-end-free-lunch, Claims 4, 5] [anecdotal]

**Advisor.** A smaller model does most of the task and calls a frontier
model "at key moments, like evaluating work before it ships", so that you
"pay for the larger model only where its judgment is applied." The same
guide treats reasoning effort as a second dial: down for routing and
extraction, up for the final recommendation.
[source: blog-anthropic-cost-visibility-control, Claim 13] [settled]

**Debated: which role gets the capable model.** Spiral puts it in the
subagents, which draft. Fable and Cursor's swarm put it in the planner and
give the cheap model to workers that implement a fixed plan. The likely
reconciling variable is the kind of task, not the layer: Spiral's subagents
do quality-sensitive drafting, the others do quality-tolerant
implementation against a settled plan. [editorial] The contradiction is
tracked in issue #1627.

### Offer tiers, not model names

Thoughtworks' internal gateway exposes three fixed tiers and swaps the
model behind each one centrally: "People choose a tier, high, medium or
light, not a model or a provider." What sits behind a tier is re-tested on
real traffic when the workload, the price or the available models change.
[source: blog-thoughtworks-nolan-renting-the-frontier, Claims 10, 12] [emerging]
A model name written into a prompt or a config file becomes one more
default that nobody revisits. [editorial]

### Before a bigger model: a way to check, then more effort

Anthropic's November 2026 model playbook gives an order for when a model
falls short: first make sure it can verify its own work (a test, a build, a
script that calls the endpoint), then raise effort one level, then move up a
model, "starting at a lower effort level than you used on the smaller one."
Its reason for putting the check first: "Often providing a means of
self-verification is more cost effective and adds less latency than changing
effort levels."
[source: blog-claude-dev-osmani-which-claude-model-to-build-with, Claim 2] [emerging]
The effort steps it reports for Opus 5.5 on SWE-bench Pro, against high:

```
medium   about 2.5 points lower    at about 70% of the cost
low      about 8 points lower      at about a third of the cost
xhigh    about 1.4 points higher   at 2.5 times the cost
```
[source: blog-claude-dev-osmani-which-claude-model-to-build-with, Claim 3] [emerging]

Past high, the next model can be cheaper than the next effort level. On
FrontierCode 2.0, "Fable 5.2 at high scored about level with Opus 5.5 at max
(45.3% vs. 45.5%) for roughly half the cost per task."
[source: blog-claude-dev-osmani-which-claude-model-to-build-with, Claim 5] [emerging]
Anthropic's launch post for Fable 5.2 reports the same comparison.
[source: blog-anthropic-claude-fable-and-mythos-5-2, Claim 7] [emerging]
It is one vendor measurement on the vendor's own models, reported twice.
[editorial]

Where outcomes can be checked automatically, the playbook adds a cascade:
"run everything at a low level and re-run only the failures at a high one."
On a SWE-bench Pro subset that gave about 97% at about $0.17 a task, against
95.3% at $0.29 with everything at high. The post does not say how failures
were detected for the re-run.
[source: blog-claude-dev-osmani-which-claude-model-to-build-with, Claim 4] [emerging]

The top setting can also return nothing. Simon Willison's one-prompt test of
Fable 5.2 at `max` effort "failed to return an image at all, running out of
tokens after spending 128,000 thinking about them." Fable 5 and 5.1 had
handled `max` on the same prompt.
[source: blog-simonwillison-llm-anthropic-031, Claims 2, 3] [anecdotal]

Include the hard tasks when you price a step: "On one 20-problem search
benchmark, two problems carried 43% of the spend."
[source: blog-claude-dev-osmani-which-claude-model-to-build-with, Claim 6] [anecdotal]

**Rule**: When a model falls short, give it a way to check its own work
before you raise effort, and raise effort one level before you change model.
Price each step on your own tasks, and keep a mix of models only if it
"beats every single-model point" on a plot of score against spend. (The
figures are Anthropic's, on Anthropic models.)
[source: blog-claude-dev-osmani-which-claude-model-to-build-with, Claims 2, 5, 16] [emerging]

### Counter-evidence: routing is not free

- **Try a lower reasoning setting before building a router.** In a Google
  benchmark of 50 coding-agent tasks on its own models, one cheap model at
  a low thinking level solved all 50 at well below the default setting's
  cost. Its advice: "Start with Flash on low thinking before you build a
  router."
  [source: blog-google-cost-per-task-classifier-routing, Claim 6] [emerging]
- **Switching models breaks the cache.** "The catch is that a cache belongs
  to one model." Route short standalone tasks, and keep context-heavy turns
  on one model. Google argues this from product behaviour and did not
  measure it.
  [source: blog-google-cost-per-task-classifier-routing, Claim 9] [emerging]
  [Context](context.md#switching-models-mid-session) covers the cost of
  switching models mid-session.
- **A cheaper planning bill can produce a dearer run.** In Cursor's
  experiment the Fable 5 planner cost slightly less than the Opus 4.8
  planner, "But the Fable run's workers went through several times as many
  tokens, and the run as a whole came out substantially more expensive."
  [source: blog-cursor-agent-swarm-model-economics, Claim 16] [emerging]
- **Root-cause debugging may need the capable model.** In one Thoughtworks
  pilot of open-weight models, "Well-scoped stories touching 12 to 30 files
  shipped cleanly, yet both multi-step root-cause analysis (RCA) stories
  failed acceptance." That is two failures in one pilot.
  [source: blog-thoughtworks-jiang-open-weight-models-software-delivery, Claim 6] [anecdotal]

**Rule**: When you split work across model tiers, match the model to the
task's sensitivity to quality: the capable model for drafting, judgment and
synthesis, a cheaper one for execution against a settled plan. Do not
assign by orchestrator-or-subagent layer. Compare mixes by the cost of the
whole run.
[source: blog-anthropic-managed-agents-dreaming-outcomes, Claim 8;
blog-simonwillison-fable-judgement, Claims 6, 7;
blog-cursor-agent-swarm-model-economics, Claims 15, 16] [anecdotal]

---

## Cost per Outcome, Not per Token or per Seat

Report the full cost of each accepted result. Price per token and price per
seat both miss what you are paying for. [editorial] By late 2026 the
vendors say so themselves. Anthropic: "It's helpful to measure AI's
cost-per-outcome instead of token consumption as the primary metric of
value."
[source: blog-anthropic-cost-visibility-control, Claim 1] [settled]
Google gives the definition: "cost per successful task: total spend across
every loop iteration, tool call, retry and internal thinking pass divided
by the number of tasks that pass verification."
[source: blog-google-cost-per-task-classifier-routing, Claim 1] [emerging]
Anthropic offers no measured example. Google's is a 50-task benchmark on
its own models. The Fable 5.1 case under
[What Drives Spend](#volume-rises-when-the-model-gets-better) is the
clearest third-party one in the corpus: a lower token price and a higher
cost per task. [editorial]

An automotive pilot run by Thoughtworks tracked spend per story point while
four developer pairs alternated models week by week:

```
Model                   Spend per story point   Days per story point
Kimi K2.7               $8.63                   1.86
Kimi K3                 $48.05                  1.58
Proprietary baseline    about $33.01            1.6
```
[source: blog-thoughtworks-jiang-open-weight-models-software-delivery, Claims 4, 5, Concrete Artifacts] [anecdotal]

K3 was faster than K2.7 and had more of its code accepted (80.12% against
66.23%), but cost more than the proprietary baseline "because agentic loops
consumed more tokens."
[source: blog-thoughtworks-jiang-open-weight-models-software-delivery, Claims 4, 5] [anecdotal]
The arms were one week long and the baseline cost is approximate, so the
table does not rank these models for your work. If you are weighing a model
upgrade, run both versions on the same few tickets and compare spend per
accepted ticket. [editorial]

### Fix the unit before you fix the metric

Matt Wood (AWS Chief AI & Technology Officer) names the structural problem.
An AI business case sets a precise cost against a vague return: "Most AI
business cases start with a cost that's easy to count: licenses, model
calls, tokens. The return sits opposite it as productivity, better
decisions, improved experience, transformation. Those may all be real.
They're also too broad to sit across from a number that precise."
[source: blog-mattwood-unit-of-return, Claim 3] [anecdotal]

His fix is to give both sides the same unit, through three questions:

```
1. What useful result will the system produce?
2. What evidence will show the result is good enough?
3. What will the full path to that result cost?
```
*Verbatim from the essay's section headers.*
[source: blog-mattwood-unit-of-return, Claim 5] [anecdotal]

A token bill answers question 3 wrongly: "The model call is one part of the
answer. A system may also search, use other software, check its own work,
retry or hand off to a person." Build, integration and process-change costs
land before the first result, and maintenance lands after it.
[source: blog-mattwood-unit-of-return, Claim 8] [anecdotal]
Token counting stays, for operations: "Developers will still count tokens
to manage cost, monitor response times and catch runaway loops". Wood
rejects token price only as a stand-in for business value.
[source: blog-mattwood-unit-of-return, Claim 10] [anecdotal]

### Choosing the unit

A raw pull request is a poor unit: "a typo fix and a feature release are
both one PR." Anthropic's advice is to count merged PRs of a defined class,
and to remember that some units are not PRs at all.
[source: blog-anthropic-claude-code-google-cloud-costs-roi, Claim 11] [emerging]
Uber tags every PR as feature, bugfix, maintenance, testing or docs, so
that it can report feature velocity and not only the number of diffs.
[source: blog-pragmaticengineer-orosz-ubers-ai-infra-from-the-inside, Claim 8] [emerging]

Teams running GitHub Agentic Workflows get the unit from the platform. Its
telemetry reports accepted, rejected and no-op outcome counts for each
workflow, plus a zero-touch accepted count, so cost per accepted result is
credits consumed divided by accepted outcomes.
[source: docs-ghaw-open-telemetry-attributes, Claim 6] [settled]
Per-item records carry size and review-comment counts, which makes "are
large agent PRs rejected more often than small ones" a query.
[source: docs-ghaw-open-telemetry-attributes, Claim 7] [settled]

The same unit works before a feature is built. Thoughtworks' Ben O'Mahony
proposes a build, a run and a maintenance budget for every AI feature, and
one test: "Refuse to fund features whose run budget exceeds their plausible
business value, even if the build budget is cheap." No named team has
reported using it, and the author himself warns that a budget turned into
a target will be gamed.
[source: blog-thoughtworks-omahony-feature-token-budgets, Claims 4, 8, 9] [anecdotal]

**Rule**: Before adding another metric, define the accepted result your
agents produce. Then report value per accepted result and full cost per
accepted result, where full cost includes retries, self-checks, handoffs to
a person, and the build and maintenance work that the token bill leaves
out.
[source: blog-mattwood-unit-of-return, Claims 5, 8] [anecdotal]

---

## Allocating Access: Budget Tiers, Not Seats

Earlier versions of this guide, following Faros's January 2026 framework,
advised moving licenses from low-value to high-value users.
[source: blog-faros-claude-code-roi, Claim 6] [stale]
The unit has changed since then:

- GitHub moved Copilot "from predictable subscription pricing to
  usage-based AI credits".
  [source: blog-thoughtworks-kamelman-token-crisis, Claim 4] [emerging]
- Several of the 27 companies said "their subsidized AI subscriptions are
  coming to an end, so they need to prepare to either optimize costs, or
  have their bill increase 5-10x."
  [source: blog-pragmaticengineer-orosz-roi-of-ai-spend, Claim 6] [anecdotal]
- Hadley Wickham's cost analysis, relayed by Fowler, puts the remaining
  subsidy on flat-rate subscription plans and not on per-token API prices,
  which are what enterprises pay.
  [source: blog-fowler-fragments-2026-11-10, Claim 8] [emerging]

A seat is no longer the scarce thing. The allocation decision is which
budget tier and which model entitlement each person or team gets.
[editorial]

What the sources do: open access one team at a time ("Start with one team,
watch the results, and expand department by department"), entitle the
teams doing the hardest work to the most capable models, and let the
manager move people between tiers.
[source: blog-anthropic-cost-visibility-control, Claims 6, 7;
blog-pragmaticengineer-orosz-ubers-ai-infra-from-the-inside, Claim 3] [emerging]
Sequencing a rollout is covered in [Teams](teams.md).

The guide's own position is unchanged in substance: allocate by
verification capacity. The larger budget should go where the output can be
checked, which means teams with tests, CI and reviewers who will read the
diff. The evidence that spend without verification does not become delivery
is thin but consistent. At three companies that held their quality
standards, velocity was little changed, and at one of them PR volume had
risen: "When the focus is on quality, velocity probably does not increase
all that much."
[source: blog-pragmaticengineer-orosz-roi-of-ai-spend, Claim 10] [anecdotal]
This still looks like "tools for the seniors", and the mechanism is still
verification, not seniority. A junior with strong review habits and a good
harness should get the larger tier. A senior who will not review AI output
should not. [editorial]

**Rule**: Allocate budget tiers and model entitlements, not seats. Give the
larger tier to the teams that can verify what they generate, and let their
manager adjust it from the spend data.
[source: blog-anthropic-cost-visibility-control, Claims 6, 7;
blog-pragmaticengineer-orosz-ubers-ai-infra-from-the-inside, Claim 3;
blog-pragmaticengineer-orosz-roi-of-ai-spend, Claim 10] [editorial]

---

## Measuring Impact: Design

Measure teams, compare cohorts, and run the comparison for at least a
quarter. Faros's January 2026 methodology is still the clearest statement
of the design, and it does not depend on buying the Faros product.
[source: blog-faros-claude-code-roi, Claim 1] [stale]

### The unit is the team; the design is cohort comparison

- **Matched teams.** Match on project complexity, tech stack and developer
  seniority. The match is what makes the comparison mean anything.
- **Sample size.** At least 20 to 30 developers per group. Below that, team
  metrics are too noisy to detect anything but very large effects.
- **Time window.** At least one quarter.
[source: blog-faros-claude-code-roi, Claim 2] [stale]

Prefer six months where you can. In the one controlled study in the corpus
with a monthly series, the first two months after adoption looked nothing
like the months that followed.
[source: paper-miller-speed-cost-quality, Claims 1, 4] [stale]

Most teams cannot run a true control. Use before-and-after measurement on
the same team, and say in the report that this is weaker: it will credit AI
with changes caused by new hires, on-call rotations or a refactoring
sprint. [editorial]

### Record the baseline before the tool arrives

Before-and-after needs a "before", and most teams notice too late that they
have none. [editorial] Nikunj Gupta of Thoughtworks: "Recording work is cheap.
Recreating a record afterward cannot be done." His advice is to start
recording three workflows that AI has not reached yet.
[source: blog-thoughtworks-gupta-everyone-has-ai-nobody-can-price-it, Claim 11] [anecdotal]

One delivery team he worked with did it by adding a column to a board it
already used, holding what each story actually took in the same unit as its
estimate:

| | Estimated before AI | Actual |
|---|---|---|
| One feature, 10 stories | 50 points | 35 points |

*The 35 is Gupta's hypothetical, not a result.* He limits what the column can
show: "Estimates drift once everyone knows they are being compared against
actuals, so treat what follows as a directional signal about whether work
changed rather than as a financial figure."
[source: blog-thoughtworks-gupta-everyone-has-ai-nobody-can-price-it, Claim 4] [anecdotal]

**Rule**: Before AI reaches a workflow, start recording what each unit of
work actually takes, in the unit you already estimate in. Use the difference
to see whether work changed, not to calculate a return.
[source: blog-thoughtworks-gupta-everyone-has-ai-nobody-can-price-it, Claims 4, 11] [anecdotal]

Do not rank individuals. Individual output under AI is extremely skewed
(Cursor's p99 developer merges 15 times as many PRs a week as the median),
so an individual ranking mostly reports who the heavy users are.
[source: blog-cursor-cfo-council, Claim 6] [settled]
Duolingo tried evaluating developers on AI activity and reversed it.
[source: blog-thoughtworks-kamelman-token-crisis, Claim 5] [settled]

### What to track: four layers

Faros gives three layers: usage and adoption, code trust and acceptance,
team-level performance.
[source: blog-faros-claude-code-roi, Claim 4] [stale]
Anthropic's October 2026 ROI guidance arrives at nearly the same three:
adoption from telemetry, satisfaction from a survey before and after
rollout, impact against a baseline.
[source: blog-anthropic-claude-code-google-cloud-costs-roi, Claim 9] [emerging]
Neither includes code quality, which is where the Miller study found the
cost. Use four. [editorial]

1. **Usage and adoption.** Is the tool used at all, and by whom? Track it
   weekly, because engineers pick a tool up and drop it again.
   [source: blog-faros-claude-code-roi, Claim 7] [stale]
2. **Trust.** Do engineers accept what the tool produces, and what do they
   say in a short survey before and after rollout?
3. **Team outcomes.** Accepted units of work, cycle time and incidents
   resolved, against a baseline.
4. **Quality.** Static-analysis warnings, cognitive complexity, incident
   and reversion rates. In Miller et al., cognitive complexity rose 41.6%
   and static-analysis warnings 30.3% after adoption, and both persisted.
   [source: paper-miller-speed-cost-quality, Claims 2, 3] [stale]

Never report layer 3 without layer 4. Faros's own example team merged 47%
more PRs a day and had 35% longer review times.
[source: blog-faros-claude-code-roi, Claim 3] [stale]

### What not to count

Lines of code, raw PR counts and autocomplete acceptance rates all rise
reliably under AI and say little about delivery. Faros's summary:

> "Individual output increases dramatically, but organizational delivery
> velocity stays flat."
> [source: blog-faros-claude-code-roi, Claim 5] [stale]

Data from 2026 puts numbers on it:

- GitClear, relayed by Osmani: "daily AI users produce around 4x the raw
  output of non-users, but measured against their own output a year
  earlier, the real productivity gain is only about 12%."
  [source: blog-addyosmani-agentic-code-review, Claim 1] [emerging]
- A 5,000-employee company saw PR frequency stay flat while PRs came to
  have "3x as many lines of code per change request as before."
  [source: blog-pragmaticengineer-orosz-roi-of-ai-spend, Claim 11] [anecdotal]
- A tool's own PR metric may count PRs the agent opened, not PRs that
  merged. Anthropic documents this for Claude Code and tells teams to join
  telemetry to source control and ticketing.
  [source: blog-anthropic-claude-code-google-cloud-costs-roi, Claim 12] [settled]
- Across 655 firms, Chen and Stratton find that "intermediate metrics, such
  as lines of code or commits, overstate the gains from AI adoption." Their
  engineers spent about a third of their time writing code (40.8% from
  activity data, 30.8% in a survey), which limits what faster coding alone
  can deliver.
  [source: paper-chen-stratton-ai-in-the-firm-bottlenecks-software-production, Claims 9, 10] [emerging]

Chintan Turakhia, Senior Director of Engineering at Coinbase, rejects code
volume as a target outright:

> "We want to shift the focus to outcomes, not inputs. Every new line of
> code is a risk. We should not be incentivizing that."
> [source: blog-cursor-coinbase-agent-first-adoption, Claim 10] [emerging]

Coinbase's replacement is time from idea to production. One team lead in
the 27-company set trusts user stories closed per month over PR counts,
because the team's PR average was skewed by a single engineer.
[source: blog-cursor-coinbase-agent-first-adoption, Claim 10;
blog-pragmaticengineer-orosz-roi-of-ai-spend, Claim 12] [anecdotal]

### Vendor dashboards: read the field definitions

Seat and daily-active-user counts say nothing about whether the shared
skills, agents and MCP servers a team invested in are used, and the fields
that do report it are easy to misread. [editorial] GitHub Copilot's metrics
(Enterprise Cloud, as of September 2026) show the kinds of trap to look for
in any vendor's dashboard:

- **Automatic is not adopted.** Copilot's 28-day engagement count splits
  code review into *active* (the user asked for a review or applied a
  suggestion) and *passive* (Copilot was assigned automatically and the
  user did not engage). A user counts for a feature only after using it "on
  at least two days during the 28-day period."
  [source: docs-github-copilot-impact-dashboard-feature-engagement, Claims 1, 4] [settled]
- **Your own items may be hidden.** Customer-defined skills and agents are
  grouped as `other` in the top-five lists. Growth in a team's own harness
  shows only in the `distinct_*` counts of how many different items were
  used.
  [source: docs-github-copilot-cli-agentic-customization-metrics, Claims 4, 5, 7] [settled]
- **Counts do not add up, and null is not zero.** Plugin counts are a
  subset of skill counts, MCP counts are connections and not tool calls,
  and a null field means no data, not no activity.
  [source: docs-github-copilot-cli-agentic-customization-metrics, Claims 8, 9, 10] [settled]
- **Series break.** Before June 15, 2026 Copilot usage reports came from
  client-side telemetry alone, so "an active, billed user could be absent
  from your reports". A step up in active users that week is better
  coverage, not adoption.
  [source: docs-github-copilot-usage-metrics-server-side-telemetry, Claims 1, 2] [settled]

**Rule**: Before you chart a vendor's adoption metric, read how each field
is counted and note the dates on which the counting changed. For Copilot,
track shared-harness adoption with the `distinct_*` counts, treat passive
code review as auto-assignment, and mark June 15, 2026 as a break in the
trend line. (Field behaviour confirmed for GitHub Enterprise Cloud Copilot
only.)
[source: docs-github-copilot-cli-agentic-customization-metrics, Claims 5, 7;
docs-github-copilot-impact-dashboard-feature-engagement, Claims 1, 4;
docs-github-copilot-usage-metrics-server-side-telemetry, Claims 1, 2] [settled]

### Count the work that would not have been done

Anthropic's internal study (2025) found that "27% of Claude-assisted work
consists of tasks that wouldn't have been done otherwise".
[source: research-anthropic-ai-transforming-work, Claim 3] [stale]
A program that measures only whether the existing backlog moves faster
misses all of it. [editorial] Anthropic's cost guide now builds this into
its first question about any AI spend: "What would this work have cost
without AI, whether in resources, time, or never attempting the project at
all?"
[source: blog-anthropic-cost-visibility-control, Claim 1] [settled]

Two examples. National Australia Bank had not attempted its Assembly
mainframe migration for lack of Assembly expertise: "Without Cursor, the
time and cost of this migration would have been greater than the value
we'd get from it." This is a claim about viability, not speed, from a
vendor case study with named engineers and no independent validation.
[source: blog-cursor-nab-legacy-migration, Claim 6] [emerging]
A staff engineer at a public SaaS company reports the largest gains outside
code output: customer-issue triage that took a day is "finished in a few
minutes with agent work and a maximum one hour of human verification".
[source: blog-pragmaticengineer-orosz-roi-of-ai-spend, Claim 14] [anecdotal]

**Rule**: Keep a separate count of work that exists only because the agent
made it affordable: prototypes, internal tools, migrations nobody would
staff. Report it beside the throughput figures, not inside them.
[source: research-anthropic-ai-transforming-work, Claim 3] [stale]
[source: blog-cursor-nab-legacy-migration, Claim 6;
blog-anthropic-cost-visibility-control, Claim 1] [emerging]

---

## What the Evidence Says About the Size of the Gain

Budget from the full cost per accepted result and the usable capacity your team would have to gain to break even. Use the comparisons below to choose what to measure in a pilot. [editorial]
The Pragmatic Engineer, after interviewing 27 companies: "What's the ROI of
AI? A question that few companies seem able to answer – at least for now."
[source: blog-pragmaticengineer-orosz-roi-of-ai-spend, Claim 15] [emerging]

### What each source measured, and its limit

Listed from most to least controlled:

| Source | Setting | Result | Main limit |
|---|---|---|---|
| Chen and Stratton, staggered difference-in-differences (Nov 2026 version) | 655 firms in Jellyfish data; the added effect of adopting agents on top of earlier assistants, 12 months after | PRs opened +35.7%, merged PRs +26.0%, Jira issues resolved +13.7% (borderline significant; rules out more than +30.7%) | working paper, not peer reviewed; resolved issues are an imperfect proxy for shipped work |
| Murphy-Hill et al., synthetic control (Jul 2026) | Microsoft engineers who took up Claude Code or GitHub Copilot CLI in January 2026, against never-users | merged PRs per engineer per day +24.0% (95% CI +14.5% to +33.7%), no statistically detectable fade by late April | one company, studied by its own researchers; merged PRs only, quality unmeasured; 16 weeks |
| Miller et al., difference-in-differences (Nov 2025) | 806 open-source repos that adopted Cursor, Jan 2024 to Aug 2025; 1,380 matched controls | lines added +281% in month one, +48% in month two, no significant gain after | IDE assistant; velocity measured as lines added |
| METR (Feb 2026 update) | experienced developers working in familiar repositories | early-2025 tasks took 19% longer with AI | late-2025 follow-up had participation and task-selection biases (see below) |
| GitClear, relayed by Osmani (Jun 2026) | daily AI users | about 4x raw output; about 12% gain against their own output a year earlier | second-hand; method not described |
| Pragmatic Engineer interviews (Oct 2026) | 27 companies | PR counts up at some, flat at others; velocity little changed at three that held quality standards; one team closing about 3x the user stories | no control groups; mostly PR counts |
| 1Password with Codex (Sep 2026) | a "core user cohort" | 20.9% productivity improvement; median PR cycle time down 10.9% | vendor case study; cohort and method undefined |
| Coinbase with Cursor (Jun 2026) | 2,400 engineers | idea to production from 20 days to 1.8; 55% more PRs merged per engineer | vendor case study; no method or time window |
| Shopify (Apr 2026) | company-wide estimate | about 20%, called a "humble estimate" | one executive's estimate |
| Surveys cited by Osmani (Jun 2026) | not named | 25 to 39% self-reported gain | self-report; surveys not identified |
| Anthropic internal survey (2025) | Anthropic engineers | 50% self-reported gain | self-report with a 12-month recall window |

[source: blog-bvp-shopify-ai-playbook, Claim 5;
paper-miller-speed-cost-quality, Claims 1, 4;
research-anthropic-ai-transforming-work, Claim 2] [stale]
[source: blog-addyosmani-new-software-lifecycle, Claim 9;
blog-addyosmani-agentic-code-review, Claim 1;
blog-cursor-coinbase-agent-first-adoption, Claim 9] [emerging]
[source: blog-pragmaticengineer-orosz-roi-of-ai-spend, Claims 10, 11, 12;
blog-openai-1password-codex-case-study, Claim 1] [anecdotal]
[source: paper-murphy-hill-microsoft-cli-agents-adoption-impact, Claims 1, 2] [emerging]
[source: paper-murphy-hill-microsoft-cli-agents-adoption-impact, Claim 8, Source Context] [settled]
[source: paper-chen-stratton-ai-in-the-firm-bottlenecks-software-production, Claims 2, 3, 6] [emerging]

### The METR result: only what the corpus supports

In its February 2026 update, METR reports that early-2025 tasks took 19%
longer with AI. In the follow-up, estimates favored AI for both returning
and new participants, but both confidence intervals included zero. Some
developers declined to participate or withheld tasks they wanted to do
with AI. METR judged the follow-up unreliable for estimating the size of
a current productivity gain.
[source: blog-metr-uplift-update-experiment-redesign, Claims 1, 5, 6] [emerging]

### IDE-era decay is a baseline, not a forecast for agents

Earlier versions of this guide treated Miller's month-three decay as the
expected path for any adoption and told teams to watch for it. That went
further than the study does. It measured an IDE assistant in open-source
projects, mostly adopted between August 2024 and March 2025, and its
velocity metric is lines added.
[source: paper-miller-speed-cost-quality, Claims 1, 4] [stale]

The one controlled agent-era study in the corpus found no fade. Microsoft
researchers compared engineers who took up Claude Code or GitHub Copilot CLI
in January 2026 with a synthetic control built from engineers who never used
them. Merged PRs per engineer per day rose 24.0% (95% CI 14.5% to 33.7%);
the same analysis run on a placebo date in October 2025 gave -1.1%.
[source: paper-murphy-hill-microsoft-cli-agents-adoption-impact, Claim 1] [emerging]
The point estimate fell from about 29% in February to about 20% over March
and April, a difference the authors' monthly buckets cannot separate from
noise: "within the resolution of these buckets, the productivity gain is
sustained, not transient". The window ends after 16 weeks.
[source: paper-murphy-hill-microsoft-cli-agents-adoption-impact, Claim 2] [emerging]
The study did not measure quality, and the authors say what their metric
misses: "Merged PRs are an imperfect proxy for throughput and reward small,
frequent PRs; we may also miss quality costs such as added complexity."
[source: paper-murphy-hill-microsoft-cli-agents-adoption-impact, Claim 8] [settled]

Two uncontrolled reports point the same way. CodeRabbit's fixed cohort of
20,000 developers was creating 128% more PRs after a year.
[source: blog-pragmaticengineer-orosz-roi-of-ai-spend, Claim 1] [anecdotal]
The multinational team's story count was still about three times its old
level seven to eight months on.
[source: blog-pragmaticengineer-orosz-roi-of-ai-spend, Claim 12] [anecdotal]
The first counts PRs from self-selected users of an AI review tool.
[editorial]

**Unresolved: does the gain fade?** Miller's decay and Microsoft's
persistence are recorded as an open contradiction (C-091 in
`CONTRADICTIONS.md`). The two studies differ in tool generation (an IDE
assistant in 2024-25, command-line agents in 2026), population, metric
(lines and commits, merged PRs) and unit of analysis. The Microsoft authors
name one way a repository-level design can show decay that individuals do
not have: as adoption spreads to lighter users, the repository average
drifts back toward the mean, and a design that compares each engineer with
themselves is immune to that drift.
[source: paper-murphy-hill-microsoft-cli-agents-adoption-impact, Claim 3] [emerging]
Neither the tool-generation nor the unit-of-analysis explanation has been
tested. [editorial]

What the agent-era data does repeat from Miller is the quality side, in the
next subsection. So keep the long measurement window and the quality layer,
compare the same engineers or teams before and after rather than averaging
over a repository whose user mix is changing, and drop the expectation that
the gain disappears at month three. [editorial]
What this means for sequencing a rollout is in
[Teams](teams.md#what-the-ide-era-decay-does-and-does-not-tell-you).

### Review capacity sets the ceiling

The largest measured study in the corpus puts the ceiling in review: "Code
review becomes the bottleneck." Across 655 firms, adopting agents was
followed by a 56.1% rise in the time from PR submission to merge. Waiting for
a reviewer rose 59.9% and active review 58.5%, and comments per PR rose
38.6%.
[source: paper-chen-stratton-ai-in-the-firm-bottlenecks-software-production, Claims 1, 4, 5] [emerging]
The extra PRs merged less often: "only about 62.7% of the additional pull
requests opened following agent adoption are merged, well below the 86.1%
of pull requests merged at baseline."
[source: paper-chen-stratton-ai-in-the-firm-bottlenecks-software-production, Claim 6] [emerging]
Reviewers are not interchangeable: 82.8% of reviews were in a codebase the
reviewer had committed to before. AI review tools had not removed the
constraint: 79.1% of firms had adopted them by July 2026, but they wrote
23.3% of review comments.
[source: paper-chen-stratton-ai-in-the-firm-bottlenecks-software-production, Claims 7, 8] [emerging]
The design is observational over about 12 months, and several of its
estimates are only borderline significant.
[source: paper-chen-stratton-ai-in-the-firm-bottlenecks-software-production, Claim 1; Source Context] [emerging]

Faros's telemetry on 22,000 developers, relayed by Osmani in June 2026:
"code churn up 861%, the incidents-to-PR ratio up 242.7%, the per-developer
defect rate up from 9% to 54%, median review duration up 441.5%", with a
31.3% rise in PRs merged with no review at all.
[source: blog-addyosmani-agentic-code-review, Claim 2] [emerging]
These are a measurement vendor's figures, second-hand, with no method
given. Named companies describe the same pressure. At Uber, where a human
still reviews every PR: "I think reviews become a big bottleneck, same as
like any other company."
[source: blog-pragmaticengineer-orosz-ubers-ai-infra-from-the-inside, Claim 9] [anecdotal]
Uber's CI jobs "more than doubled in a 12-month timeframe", enough to force
an internal "code red" for the CI system.
[source: blog-pragmaticengineer-orosz-ubers-ai-infra-from-the-inside, Claim 6] [emerging]

Generation is no longer the constraint. The gain a team can keep is bounded
by what it can verify, and verification is paid for in reviewer time and,
increasingly, in tokens (see
[What Drives Spend](#long-running-and-multi-agent-work-multiplies-tokens)).
How to scale review to risk is in [Verification](verification.md).
[editorial]

**Rule**: Next to any throughput figure for an agent rollout, report the
time PRs wait for a reviewer, the time in active review, and the share of
opened PRs that merge.
[source: paper-chen-stratton-ai-in-the-firm-bottlenecks-software-production, Claims 4, 6] [emerging]

<a id="a-realistic-range"></a>

### What the comparisons can support

The figures in the table that are neither survey self-reports nor
single-project multiples sit between about 12% and 24%: GitClear's 12%
(daily AI users against their own output a year earlier), Shopify's 20%
(one executive's estimate), 1Password's 20.9% (a vendor case study's
cohort) and Microsoft's 24% more merged PRs.
[source: paper-murphy-hill-microsoft-cli-agents-adoption-impact, Claim 1] [emerging]
Only Microsoft's has a comparison group, and it counts merged PRs at one
company. Chen and Stratton's firm-level data shows why the unit matters:
after agents arrived, merged PRs rose 26.0% and resolved Jira issues 13.7%,
the second only borderline significant.
[source: paper-chen-stratton-ai-in-the-firm-bottlenecks-software-production, Claims 3, 6] [emerging]
Their different populations, measures and comparison periods give us no defensible planning range. [editorial] Larger
numbers come from particular conditions. A two-person shop on one stack,
clearing the backlog of systems five to ten years old, reports doing "the
work that would have taken about 5-7 people before AI".
[source: blog-pragmaticengineer-orosz-roi-of-ai-spend, Claim 9] [anecdotal]
A NAB team with no Kotlin experience built an Android app in under three
weeks against a four-month scope, and called it "a 5-8x improvement in
development velocity".
[source: blog-cursor-nab-legacy-migration, Claim 7] [emerging]
Earlier versions of this guide called any 5x claim marketing. The better
reading is that multiples are credible for a specific project or a very
small team and are not evidence about an organization's average.
[editorial]

**Rule**: Before assigning a gain to a rollout, name the unit of work,
its comparison group, a window of at least a quarter and a quality measure
reported beside it.
[source: blog-addyosmani-agentic-code-review, Claims 1, 2;
blog-bvp-shopify-ai-playbook, Claim 5;
blog-openai-1password-codex-case-study, Claim 1;
blog-faros-claude-code-roi, Claim 2] [editorial]

---

## Is the Spend Paying Off?

Most organizations cannot yet say. In Thoughtworks' account, Uber's
president and COO "couldn't draw a clear connection between rising token
consumption and an increase in useful consumer features".
[source: blog-thoughtworks-kamelman-token-crisis, Claim 2] [emerging]
A McKinsey figure relayed by Cursor: "88% of organizations have deployed AI
in at least one business function, but only 39% can trace that investment
to enterprise-level EBIT impact."
[source: blog-cursor-cfo-council, Claim 2] [emerging]

### Start with the break-even

The break-even is smaller than the argument around it. Willison's
arithmetic on Uber's cap: $1,500 a month for each of two tools is $36,000 a
year, about 11% of a median Uber engineer's $330,000 compensation.
[source: blog-simonwillison-uber-caps-usage, Claim 5] [anecdotal]
At the roughly $1,000 a month that two large companies in the 27-company
set average, the tool bill is under 5% of the $250,000 fully loaded cost
per developer that 1Password uses in its model.
[source: blog-pragmaticengineer-orosz-roi-of-ai-spend, Claims 5, 11;
blog-openai-1password-codex-case-study, Claim 2] [anecdotal]
In a capacity-value model, the required fraction of annual labor capacity freed is the annual incremental cost divided by the annual labor cost and by the fraction of freed capacity the team can put to use. At full realization, the tool bills alone require about 10.9% and 4.8% respectively. At half realization those thresholds double. At zero gain, the team incurs the full incremental cost. Include review and harness costs before using either example for a budget. [editorial]

Be wary of modeled answers. 1Password's published figure, about $784,000 of
annual capacity value and a 553% return for 50 developers, rests on "40%
directional Codex attribution, and 75% realization of productive capacity".
Neither value is justified in the source, and the result moves in
proportion to each.
[source: blog-openai-1password-codex-case-study, Claim 2] [anecdotal]

### A procedure

This sequence is the guide's synthesis of the sections above. [editorial]

1. **Name the accepted result**: a merged PR of a defined class, a closed
   story, a resolved incident.
2. **Compute full cost per accepted result**, including verification
   tokens, retries, reviewer time, and the build and upkeep of the harness.
   [source: blog-mattwood-unit-of-return, Claims 5, 8] [anecdotal]
3. **Compare** against a matched team, or against your own baseline, for at
   least a quarter.
   [source: blog-faros-claude-code-roi, Claim 2] [stale]
4. **Check that quality and maintenance cost have not risen with output.**
   James Shore's model states the condition: "The math only works if the
   LLM decreases your maintenance costs, and by exactly the inverse of the
   rate it adds code." In his worked example, a tool that doubles output
   and doubles the maintenance cost of each unit leaves the team back where
   it started after about five months, and worse off after that. The
   numbers are illustrative, not measured.
   [source: blog-simonwillison-james-shore-maintenance-costs, Claims 1, 3] [emerging]
5. **Look at the head of the spend distribution.** Are the top spenders
   also the top producers of accepted results, or is it a runaway loop or
   an expensive model on routine work?
   [source: blog-anthropic-claude-code-google-cloud-costs-roi, Claim 2] [anecdotal]
6. **Count never-attempted work separately**, so that it neither inflates
   the throughput figure nor gets lost.
7. **Say where the freed time went**: the next story, an earlier release
   date, a smaller budget line, or nowhere anyone can name. "Saving time is
   not the same as creating value."
   [source: blog-thoughtworks-gupta-everyone-has-ai-nobody-can-price-it, Claim 5] [emerging]

Then read the result:

- **Paying off.** Cost per accepted result is flat or falling, accepted
  results per team are rising, and quality holds. Raise tiers where there
  is verification capacity to absorb more output.
- **Not paying off.** Output counts are up, accepted results are flat and
  review time is up. The constraint is verification. Spend the next dollar
  on checks and review, not on more generation.
- **Cannot tell.** There is no agreed unit. Hold spend at the caps and fund
  the measurement. Wood's version: "A proposal that can't yet answer the
  three questions may still deserve funding as an experiment. The next
  investment should identify the useful unit, the evidence that proves it
  and the real cost of producing it".
  [source: blog-mattwood-unit-of-return, Claim 11] [anecdotal]

**Rule**: Decide whether AI spend is paying off from full cost per accepted
result and its trend against a comparison group, with a quality measure
beside it. Do not decide from token volume, PR counts or a modeled return
whose attribution percentages you did not measure.
[source: blog-mattwood-unit-of-return, Claims 5, 8;
blog-faros-claude-code-roi, Claim 2;
blog-simonwillison-james-shore-maintenance-costs, Claim 1;
blog-openai-1password-codex-case-study, Claim 2] [editorial]

---

*Sources for this chapter:
blog-addyosmani-agentic-code-review,
blog-addyosmani-new-software-lifecycle,
blog-anthropic-claude-code-google-cloud-costs-roi,
blog-anthropic-claude-fable-and-mythos-5-2,
blog-anthropic-cost-visibility-control,
blog-anthropic-managed-agents-dreaming-outcomes,
blog-bvp-shopify-ai-playbook,
blog-claude-dev-building-effective-agent-automations,
blog-claude-dev-osmani-which-claude-model-to-build-with,
blog-cursor-agent-swarm-model-economics,
blog-cursor-cfo-council,
blog-cursor-coinbase-agent-first-adoption,
blog-cursor-nab-legacy-migration,
blog-faros-claude-code-roi,
blog-fowler-fragments-2026-11-10,
blog-fowler-jain-are-harnesses-worth-the-cost,
blog-google-agent-anomaly-detection-token-misuse,
blog-google-cost-per-task-classifier-routing,
blog-jetbrains-central-cli-cost-origin-story,
blog-latentspace-ainews-fable-mythos-51-launch,
blog-latentspace-ainews-reality-checks-gas-town-astra-cost,
blog-mattwood-unit-of-return,
blog-metr-uplift-update-experiment-redesign,
blog-openai-1password-codex-case-study,
blog-pragmaticengineer-orosz-essay-challenge-category-winners-part2,
blog-pragmaticengineer-orosz-roi-of-ai-spend,
blog-pragmaticengineer-orosz-ubers-ai-infra-from-the-inside,
blog-simonwillison-fable-end-free-lunch,
blog-simonwillison-fable-judgement,
blog-simonwillison-james-shore-maintenance-costs,
blog-simonwillison-llm-anthropic-031,
blog-simonwillison-uber-caps-usage,
blog-thoughtworks-gupta-everyone-has-ai-nobody-can-price-it,
blog-thoughtworks-jiang-open-weight-models-software-delivery,
blog-thoughtworks-kamelman-token-crisis,
blog-thoughtworks-nolan-renting-the-frontier,
blog-thoughtworks-omahony-feature-token-budgets,
blog-uber-medisetty-efficient-software-factory,
blog-vercel-ai-gateway-api-key-budgets,
docs-ghaw-cost-management,
docs-ghaw-open-telemetry-attributes,
docs-github-copilot-cli-agentic-customization-metrics,
docs-github-copilot-cli-sdk-session-credit-limits,
docs-github-copilot-impact-dashboard-feature-engagement,
docs-github-copilot-usage-metrics-server-side-telemetry,
paper-chen-stratton-ai-in-the-firm-bottlenecks-software-production,
paper-miller-speed-cost-quality,
paper-murphy-hill-microsoft-cli-agents-adoption-impact,
research-anthropic-ai-transforming-work*

*Last updated: 2027-01-02*
