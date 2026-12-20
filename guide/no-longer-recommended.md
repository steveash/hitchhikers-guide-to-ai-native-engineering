# What We No Longer Recommend

> A log of advice this guide used to give and has withdrawn or reversed:
> what we said, what we say now, and why. If you set up your tools or your
> team from an earlier edition, read this page first. When the guide changes
> its mind it records the change here instead of silently rewriting.

Much of the withdrawn advice dates from early 2026 and rested on a few
practitioner reports about one harness with a smaller context window. The
December 2026 revision checked it against newer sources. [editorial]

Two December 6 entries have since been corrected. See the updated guidance on [team productivity budgets](#a-default-team-productivity-gain) and [reviewer voting](#several-reviewers-and-a-vote-by-default).

Each entry has four parts:

- **We said**: the earlier advice, quoted or closely paraphrased.
- **Now**: the current advice in brief, linked to the chapter section that
  carries it and its evidence. This page cites only the principal source.
- **Why**: what changed. It opens with one of three kinds:
  - *Newer evidence*: later sources contradict the advice. *Evidence aged
    out* is the weaker case: the only source went stale and nothing current
    supports the advice. Those entries carry `[editorial]`.
  - *Tool change*: the advice worked around tool behaviour that has changed.
  - *Correction*: the earlier text was wrong when written. These are
    grouped under [Corrections](#corrections).
- **Withdrawn**: the date the guide changed. The replacement will age too.

Groups are by topic, most consequential entry first. Where the evidence
for the replacement is thin or self-reported, the entry says so. [editorial]

---

## Review, verification and evals

### Review every AI-written change at full depth

- **We said**: "Treat every AI-generated change as untrusted input." "Hold
  the line on per-PR review depth, even as PR count increases." Tag
  AI-authored PRs for extra scrutiny, and keep autonomous merges off.
- **Now**: Machine checks on every change. Human review is set by what
  breaks if the change is wrong, not by who wrote it; the lowest tier may
  merge with no human approval, with a person still accountable. See
  [Tier human review by blast radius](verification.md#tier-human-review-by-blast-radius).
- **Why**: *Newer evidence.* Sources report uniform review at agent volume
  turning into approval without reading, and Orosz confirmed that Anthropic
  and OpenAI tier review by risk. No source publishes defect rates by tier.
  [source: blog-addyosmani-agentic-code-review, Claim 7] [emerging]
  [source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 6] [emerging]
- **Withdrawn**: 2026-12-06

### One second agent as the reviewer

- **We said**: "Use a second agent to review the first agent's output":
  agent A implements, agent B reviews, a human reads the result.
- **Now**: Keep the reviewer in a separate context; add several finders, a
  vote on findings before posting, and a cap on review-and-fix rounds. See
  [Several finders, then verify or vote](verification.md#several-finders-then-verify-or-vote).
- **Why**: *Newer evidence.* The Claude Code team posts a finding only when
  a separate group of agents agrees it is real, and saw one PR go through
  more than fifty review-and-fix rounds. One team's account, uncontrolled.
  [source: blog-claude-dev-claude-code-team-code-review, Claims 5, 9] [emerging]
- **Withdrawn**: 2026-12-06

### Trace every failed eval task to prompt, context or retrieval

- **We said**: "Build evaluation that attributes each failure to one of
  prompt, context, or retrieval before iterating."
- **Now**: Check the eval itself first (grader and task), then the harness,
  then the model. The three-way split survives inside "harness". See
  [Attribution When the Agent Fails](evals.md#attribution-when-the-agent-fails-model-harness-task-or-grader).
- **Why**: *Newer evidence.* Anthropic: when a stronger model or higher
  effort does not score better, "ambiguous tasks or a miscalibrated grader
  often are hobbling performance." The old rule had one non-coding source.
  [source: blog-anthropic-automating-eval-design-hillclimbing, Claim 2] [emerging]
- **Withdrawn**: 2026-12-06

---

## Instruction files and the harness

### Repeat critical rules so they survive compaction

- **We said**: Compaction summarizes instruction-file rules away and only
  three things survive it, so "Place your cardinal rule at the top, in the
  relevant section, and at the bottom" and re-inject rules with a hook.
- **Now**: Put a convention that must stay in view in the root instruction
  file, and a must-never rule in a blocking hook or permission rule. See
  [Keeping Rules in Force Through a Long Session](harness.md#keeping-rules-in-force-through-a-long-session).
- **Why**: *Tool change.* Anthropic's June 2026 description of Claude Code
  says the root file is "re-read after compaction" and a subdirectory file
  is "Lost until that subdirectory is touched again". Either the behaviour
  changed or the earlier explanation was wrong. Claude Code only.
  [source: blog-anthropic-steering-claude-code-mechanisms, Claims 2, 3] [settled]
- **Withdrawn**: 2026-12-06

### A thin `CLAUDE.md` redirect to `AGENTS.md`

- **We said**: Make `CLAUDE.md` an 11-byte pointer containing `@AGENTS.md`.
  We listed three other multi-tool strategies, two of them built on copies.
- **Now**: Make `AGENTS.md` the one instruction file. Add a `CLAUDE.md` only
  for Claude-specific content, then confirm `AGENTS.md` still loads. An
  existing redirect keeps working. See
  [Start from one tool-agnostic file](harness.md#start-from-one-tool-agnostic-file).
- **Why**: *Tool change.* The redirect worked around a tool that did not
  read `AGENTS.md`. Claude Code reads it from version 2.1.277 (September
  2026), as a fallback when a folder has no `CLAUDE.md`.
  [source: blog-simonwillison-claude-code-mods-agents-md, Claim 1] [settled]
- **Withdrawn**: 2026-12-06

### Hand-written instruction files improve task success

- **We said**: Developer-written context files "improved success by ~4%" in
  the February 2026 ETH Zurich study, cited as quantitative support.
- **Now**: A hand-written instruction file buys efficiency and adherence to
  your workflow, and little or no correctness. See
  [What the studies say instruction files are for](principles.md#what-the-studies-say-instruction-files-are-for).
- **Why**: *Newer evidence.* A later ablation (288 runs on 17 real tasks)
  found context files "didn't make a clear difference to correctness" but
  changed how efficiently the agent worked. One study, not yet replicated.
  [source: blog-addyosmani-audit-agent-files, Claim 6] [emerging]
- **Withdrawn**: 2026-12-06

### Process rules written as prose

- **We said**: We showed instruction-file mandates such as "Create a GitHub
  issue for ALL work before starting implementation" as a pattern to copy.
- **Now**: Enforce an "every time X, do Y" rule with a hook or a CI check,
  and keep the sentence in the file as the explanation. See
  [Do not enforce process in prose](harness.md#do-not-enforce-process-in-prose).
- **Why**: *Newer evidence.* Anthropic's June 2026 guidance says a behaviour
  that should happen reliably belongs in a hook, not the instruction file.
  [source: blog-anthropic-steering-claude-code-mechanisms, Claim 14] [settled]
- **Withdrawn**: 2026-12-06

### "Never run `/init`"

- **We said**: "Never run `/init` or equivalent auto-generation commands for
  your agent config. Write it by hand."
- **Now**: Treat a generator's output as a draft and delete every line the
  agent could have found by reading the code. See
  [Do not commit a generated file unedited](harness.md#do-not-commit-a-generated-file-unedited).
- **Why**: *Evidence aged out.* The evidence concerns what the file
  contains, not which command drafted it, and both sources are stale and
  predate current generators. Softened, not reversed. [editorial]
- **Withdrawn**: 2026-12-06

---

## Context and compaction

### Avoid compaction; hand off before it fires

- **We said**: "Plan to handoff *before* it fires, not to be rescued by it."
  The rebuild afterwards "dominates multi-hour-session arithmetic".
- **Now**: Compact on purpose at the end of a sub-task, and tell the
  summarizer what comes next. Leave automatic compaction on as fallback. See
  [Compact early, at a boundary, and say what comes next](context.md#compact-early-at-a-boundary-and-say-what-comes-next).
- **Why**: *Newer evidence.* Anthropic's remedy for bad automatic compaction
  is to compact yourself, sooner, with a description of the work ahead. The
  cost claim came from one March 2026 measurement of a compaction that
  discarded the prompt cache; Claude Code's compaction reuses it.
  [source: blog-anthropic-session-management-1m-context, Claim 9] [emerging]
  [source: blog-anthropic-prompt-caching-everything, Claim 11] [settled]
- **Withdrawn**: 2026-12-06

### Hand off at 50-60% of the window

- **We said**: "Treat 50-60% as your handoff window", or hand off at half of
  your harness's compaction trigger.
- **Now**: Pick a working ceiling in absolute tokens, well below the window
  size, and act when you reach it. See
  [Quality drops before the window is full](context.md#quality-drops-before-the-window-is-full).
- **Why**: *Tool change.* The percentages were written against 200K
  windows; 60% of a 1M window is 600K tokens. Horthy's July 2026 limits:
  around 300-400K on a 1M window, around 100K on smaller. Judgement, not data.
  [source: blog-pragmaticengineer-orosz-horthy-context-engineering, Claim 4] [anecdotal]
- **Withdrawn**: 2026-12-06

### Budget three to six MCP servers, and prefer skills over MCP

- **We said**: Every connected MCP server loads all its tool definitions up
  front, so keep "3-6 essential servers" and "prefer Skills over MCP
  whenever both can do the job."
- **Now**: Find out whether your harness defers tool definitions. If it
  does, connect what you use and switch off the rest per session; no server
  count is recommended. Use a skill for procedure and a server for access.
  See [Tools: defer the definitions](context.md#tools-defer-the-definitions).
- **Why**: *Tool change.* Claude Code sends MCP tools as name-only stubs and
  loads a schema when the model searches for it. The old numbers, one
  user's March 2026 measurement, still describe a client that loads eagerly.
  [source: blog-anthropic-prompt-caching-everything, Claim 9] [settled]
- **Withdrawn**: 2026-12-06

### A three-to-four-hour session ceiling, and a backup cron job

- **We said**: "Treat 3-4 hours of active complex work as the practical
  session ceiling in Claude Code", derived from a compaction trigger near
  89% of the window. Run a session-backup script on a cron schedule.
- **Now**: No time limit. Write decisions to disk and compact on purpose;
  the backup script is a fallback, not a rule. See
  [Why automatic compaction goes wrong](context.md#why-automatic-compaction-goes-wrong).
- **Why**: *Tool change.* The 89% was worked out for a smaller window. The
  threshold is now adjustable and its default on 1M models has moved; the
  corpus does not hold the current default.
  [source: blog-anthropic-maximizing-session-value, Claim 12] [settled]
- **Withdrawn**: 2026-12-06

### Restart past 30 turns

- **We said**: "if you are past 30 turns AND seeing any of the symptoms
  above, restart."
- **Now**: Restart on a pattern of symptoms: forgotten constraints, repeated
  failed approaches, inconsistent decisions. Length alone is no reason. See
  [Turn counts are weak evidence](interactive-sessions.md#turn-counts-are-weak-evidence).
- **Why**: *Newer evidence.* Current sources state limits in symptoms and in
  tokens used, not turns. The 30 was the guide's own estimate against a
  smaller window; no source note supports a turn threshold.
  [source: blog-thoughtworks-sonawane-context-rot-in-ai-agents, Claim 4] [anecdotal]
- **Withdrawn**: 2026-12-06

---

## Ways of working: loops, delegation, multi-agent

### A hand-built Ralph Loop for long tasks

- **We said**: Hand-build a loop that clears context between tasks "when a
  task will take more than ~30 minutes of agent time".
- **Now**: State the finish line as a condition a machine can check and use
  the harness's goal feature. Keep the bash loop only where none exists, and
  keep state outside the conversation. See [Goal-Driven Loops](delegation.md#goal-driven-loops).
- **Why**: *Tool change.* "A year ago if you wanted a loop you wrote a pile
  of bash and you maintained that pile forever and it was yours and only
  yours. Now the pieces just ship inside the products."
  [source: blog-addyosmani-loop-engineering, Claim 9] [emerging]
- **Withdrawn**: 2026-12-06

### Check on running agents every 5 to 15 minutes

- **We said**: "Check progress every 5-10 minutes"; check in "every 15 minutes".
- **Now**: Set stop conditions, spend caps and failure signals before the
  run. Keep timed check-ins only for runs that lack those controls. See
  [Stop Conditions, Kill Criteria and Circuit Breakers](delegation.md#stop-conditions-kill-criteria-and-circuit-breakers).
- **Why**: *Newer evidence.* The cadence came from one stale early-2026
  roundup and described polling by hand. Current accounts give the decision
  to an outer harness that retries, stops or escalates (one firm, no rates).
  [source: blog-openai-third-moment-research-case-study, Claim 3] [anecdotal]
- **Withdrawn**: 2026-12-06

### Six review rungs, climbed in order from Rung 1

- **We said**: A six-rung "verification ramp" from turn-by-turn review to
  autonomous. "Most teams new to AI tools should start at Rung 1 and move
  up explicitly", and a pilot stays on Rungs 1-2.
- **Now**: Four rungs: attended session, delegated task, several agents,
  pipeline. Autonomy is granted per kind of task, on evidence, and can be
  withdrawn. See [The Autonomy Ladder](principles.md#the-autonomy-ladder).
- **Why**: *Newer evidence.* Current sources tie autonomy to what can be
  verified for a given loop, not to a team's stage: "you can only hand a
  loop as much autonomy as you can cheaply and reliably verify". The four
  rungs are the guide's own grouping.
  [source: blog-addyosmani-software-factories-light-dark, Claim 5] [emerging]
- **Withdrawn**: 2026-12-06

### Orchestrator-subagent as the default shape

- **We said**: "Start with orchestrator-subagent", with the other
  coordination patterns as "evolution paths" to grow into.
- **Now**: Start with one agent. Add another when the single agent has
  failed in a way a second would fix. Swarm results carry over only to
  tasks with a specification and an automated check. See
  [When Not to Use Multiple Agents](multi-agent.md#when-not-to-use-multiple-agents).
- **Why**: *Newer evidence*, and still debated. The vendor that recommended
  the default in April 2026 reported in October that a single agent with
  skills "frequently outperformed" the subagent design. No data is published.
  [source: blog-anthropic-fold-subagents-into-main-agent-loop, Claim 1] [anecdotal]
  [source: blog-cognition-multi-agents-working, Claim 4] [anecdotal]
- **Withdrawn**: 2026-12-06

### Start with three agents and review every diff yourself

- **We said**: "Do not run more agents than you can meaningfully review.
  Start with 3." Reduce the number until every diff gets a human review.
- **Now**: No fixed number. The limit is what your automated checks plus
  risk-scaled human review can absorb. See
  [Work-in-Progress Limits](multi-agent.md#work-in-progress-limits).
- **Why**: *Newer evidence.* This follows from the first entry on this page.
  Osmani's responses when changes outrun verification are to scale
  verification, slow generation, or lower the quality bar.
  [source: blog-addyosmani-agentic-code-quality, Claim 10] [emerging]
- **Withdrawn**: 2026-12-06

### Never delegate debugging in unfamiliar code

- **We said**: "Do not delegate" a list of tasks that included "Debugging
  production incidents in unfamiliar code".
- **Now**: Unfamiliar code does not disqualify a task if you can supply the
  check. Keep the tasks where you need the understanding afterwards. See
  [Fully delegate](delegation.md#fully-delegate).
- **Why**: *Newer evidence*, and thin: one vendor case study in which an
  engineer who "wasn't entirely sure how the feature worked" handed over a
  port with a way to verify it. A port is not incident debugging.
  [source: blog-openai-notion-codex-case-study, Claim 6] [anecdotal]
- **Withdrawn**: 2026-12-06

---

## Permissions and guardrails

### Hooks, permission rules and CI as "100%" enforcement

- **We said**: Permission settings, blocking hooks and CI gates enforce
  "100%"; prose is followed "~70-80%" of the time. Hooks "are the only
  mechanism that enforces behavior the agent cannot choose to skip."
- **Now**: No layer is unconditional. Put a must-never rule in the highest
  layer that can express it, set blocking hooks to fail closed, and back
  rules and hooks with a sandbox. See
  [The Enforcement Hierarchy](guardrails.md#the-enforcement-hierarchy).
- **Why**: *Newer evidence*, and a *correction*: neither percentage was a
  measurement. In Claude Code, "a hook that fails or times out lets the call
  through" by default. Documented for Claude Code only.
  [source: blog-anthropic-enterprise-guide-securing-coding-agents, Claim 10] [settled]
- **Withdrawn**: 2026-12-06

### "Deny, check, prompt" and "outer overrides inner"

- **We said**: Claude Code has three permission levels (deny, check, prompt)
  and four configuration tiers in which "outer tiers override inner ones".
- **Now**: Three kinds of rule: allow, ask, deny. Deny wins, and organization
  settings sit above the project. See [Allow, ask, deny](guardrails.md#allow-ask-deny).
- **Why**: *Newer evidence.* The earlier model was a third-party reading of
  the source code in early 2026 and does not match the vendor's November
  2026 description. Either the tool changed or the reading was wrong.
  [source: blog-anthropic-enterprise-guide-securing-coding-agents, Claim 9] [settled]
- **Withdrawn**: 2026-12-06

---

## Security

### Prompt injection as an input-sanitization problem

- **We said**: Prompt injection appeared only under browser agents and
  workflow inputs: route user content "through a sanitization layer first".
- **Now**: Assume an injection will get through wherever the agent reads
  content it did not write, and remove or gate its outbound channel with a
  control outside the model. Sanitizing inputs stays as one control. See
  [What limits the damage](security.md#what-limits-the-damage).
- **Why**: *Newer evidence.* The researcher who disclosed a self-spreading
  injection in Word documents: any LLM in a trusted workflow "must assume
  that attacker-controlled content entering the model's context will result
  in compromise at some rate."
  [source: blog-simonwillison-ai-worming-through-word, Claim 6] [emerging]
- **Withdrawn**: 2026-12-06

### Counting shell security checks

- **We said**: "If your harness allows shell execution and you have fewer
  than 23 documented security checks, you have unknown exposure."
- **Now**: A command allowlist is not the boundary. Parse commands instead
  of matching prefixes, and put a sandbox and egress allowlist behind it. See
  [Shell execution attack surface](security.md#shell-execution-attack-surface).
- **Why**: *Newer evidence.* The count was one tool's internal list from a
  March 2026 source leak, never a standard. Anthropic's November 2026 guide
  says command rules match what the agent types and need a sandbox behind.
  [source: blog-anthropic-enterprise-guide-securing-coding-agents, Claim 9] [settled]
- **Withdrawn**: 2026-12-06

---

## Teams, rollout and measurement

### A 12-month, deliberately slow rollout

- **We said**: A twelve-month calendar: "The playbook is deliberately slow."
- **Now**: Five steps, each with an exit check and no calendar; move on when
  the check passes. See [The Rollout Sequence](teams.md#the-rollout-sequence).
- **Why**: *Newer evidence.* Agent-era accounts move in weeks to months:
  PayPal teams went from weekly or biweekly deployment to daily within two
  weeks (vendor case study). None tried that speed without strong checks.
  [source: blog-cursor-paypal-enterprise-adoption, Claim 2] [emerging]
- **Withdrawn**: 2026-12-06

### Expect the velocity gain to vanish by month three

- **We said**: Watch for "the velocity-decay pattern (281% → 48% → 0%)" in
  your own rollout, on the strength of "the most rigorous data available".
- **Now**: Those studies are a dated baseline for editor assistants, not a
  forecast for agents. Keep the long window and the quality measures. See
  [What the IDE-era decay does and does not tell you](teams.md#what-the-ide-era-decay-does-and-does-not-tell-you).
- **Why**: *Newer evidence*, and an over-reading of the original, which
  measured an editor assistant in open-source projects by lines added. No
  agent-era source reports throughput falling back: one vendor's fixed
  cohort was creating 128% more PRs after a year. Neither is controlled.
  [source: paper-miller-speed-cost-quality, Claims 1, 4] [stale]
  [source: blog-pragmaticengineer-orosz-roi-of-ai-spend, Claim 1] [anecdotal]
- **Withdrawn**: 2026-12-06

### Pilot with senior engineers

- **We said**: "Senior engineers should be the early adopters", and "strong
  software engineers get MORE leverage from AI tools than weak ones".
- **Now**: Choose pilot engineers who know the problem domain, write precise
  instructions and catch errors. Job title is not the test. See
  [Pilot with people who can specify and verify](teams.md#pilot-with-people-who-can-specify-and-verify).
- **Why**: *Newer evidence*, and debated. Two authors read the same
  Anthropic study of about 400,000 sessions differently; one reports that
  "even intermediate expertise about the task" raised the chance of
  verified success. The leverage claim had only a stale roundup behind it.
  [source: blog-addyosmani-agentic-skill-decay, Claim 5] [emerging]
- **Withdrawn**: 2026-12-06

### Allocate licences by verification capacity

- **We said**: "License allocation should follow verification capacity, not
  headcount": move seats from low-value to high-value users.
- **Now**: Allocate budget tiers and model entitlements, not seats. The
  criterion stays: the larger tier goes to teams that can verify output. See
  [Allocating Access: Budget Tiers, Not Seats](economics.md#allocating-access-budget-tiers-not-seats).
- **Why**: *Tool change*, in pricing. With usage-based billing a seat is no
  longer the scarce thing: GitHub moved Copilot "from predictable
  subscription pricing to usage-based AI credits".
  [source: blog-thoughtworks-kamelman-token-crisis, Claim 4] [emerging]
- **Withdrawn**: 2026-12-06

### "Any 5x claim is marketing"

- **We said**: "Anything claiming '5x developer productivity' is marketing."
- **Now**: Budget on a 10 to 30% team-level gain. A multiple is credible
  for one project or a very small team, not as an organization's average.
  See [A realistic range](economics.md#a-realistic-range).
- **Why**: *Newer evidence.* A two-person shop on one stack self-reports
  doing "the work that would have taken about 5-7 people before AI".
  [source: blog-pragmaticengineer-orosz-roi-of-ai-spend, Claim 9] [anecdotal]
- **Withdrawn**: 2026-12-06

---

## Corrections

Errors in the earlier text: the guide was wrong when it was written. The "100%"
entry under [Permissions and guardrails](#permissions-and-guardrails) has one too. [editorial]

### METR developers "self-reported a 24% gain"

- **We said**: In the METR study, "experienced developers self-reported a
  24% productivity gain on the same tasks where objective measurement showed
  a 19% *slowdown*."
- **Now**: The guide keeps only the relayed finding that developers were
  "going 19% slower on some tasks", and not as a current estimate. See
  [The METR result](economics.md#the-metr-result-only-what-the-corpus-supports).
- **Why**: *Correction: a misquoted study.* No extracted claim supports a
  24% self-report. The error came from the assessment text of two of our
  own source notes, corrected the same day; they now call the 24% a forecast
  made before the tasks, unchecked against the study itself.
  [source: blog-addyosmani-new-software-lifecycle, Claim 9] [emerging]
- **Withdrawn**: 2026-12-06

### "96% of the context window is overhead"

- **We said**: Of one practitioner's window, "The other 96% was system
  prompts, tool definitions, memory files, and harness boilerplate".
- **Now**: Measure your own baseline, again after each harness upgrade. See
  [Measure your own baseline](context.md#measure-your-own-baseline-do-not-trust-a-published-one).
- **Why**: *Correction: arithmetic.* The snapshot's fixed categories (35%,
  28%, 12% and 5%) add up to 80%; the rest was conversation and unused
  space. The March 2026 snapshot also no longer describes the tools.
  [source: blog-bswen-mcp-token-cost, Claim 6] [stale]
- **Withdrawn**: 2026-12-06

### "$250K API calls/day"

- **We said**: "The entire $250K API calls/day waste was preventable with a
  single constant."
- **Now**: About 250,000 wasted API calls a day: a count, not a dollar
  amount. The advice is unchanged. See
  [Anti-Pattern: No Circuit Breaker on Retry Loops](delegation.md#anti-pattern-no-circuit-breaker-on-retry-loops).
- **Why**: *Correction: a unit error.* The source comment reads "wasting
  ~250K API calls/day globally."
  [source: failure-alex000kim-claudecode-source-leak, Lesson 1] [stale]
- **Withdrawn**: 2026-12-06

### A "20% week-over-week" adoption trigger

- **We said**: "Faros recommends a specific trigger: if adoption drops 20%
  week-over-week, investigate the harness."
- **Now**: Track adoption weekly; the guide gives no threshold. See
  [What to track: four layers](economics.md#what-to-track-four-layers).
- **Why**: *Correction: a figure not in its source.* Faros recommends weekly
  tracking. The 20% is our own assessment text in the source note
  (`blog-faros-claude-code-roi`), misattributed to Faros. [editorial]
- **Withdrawn**: 2026-12-06

### Shadow, inform, gate as "the only" evidenced rollout

- **We said**: "Shadow → inform → gate is the only deployment sequence with
  corroborating production evidence."
- **Now**: The sequence is still recommended for a security agent or any
  blocking control, without the superlative. See
  [Gradual trust rollout](security.md#gradual-trust-rollout-shadow--inform--gate).
- **Why**: *Correction: a claim not in its source.* It rested on one
  vendor's account of its own rollout, with no comparison. [editorial]
- **Withdrawn**: 2026-12-06

---

## How entries get added

- When a change withdraws or reverses advice a reader may have acted on,
  the same pull request adds an entry here, in the format above.
- Not logged: rewording, an added caveat, a version fact moving to a
  tool-notes page, a grade changing while the recommendation stays.
- Entries are never deleted or rewritten. If withdrawn advice is later
  reinstated, a new entry says so and links to the old one.
- A contradiction resolved as "superseded" in [`CONTRADICTIONS.md`](../CONTRADICTIONS.md)
  produces an entry when the chapters are updated to match.
- Each entry cites at most two sources; the chapter has the rest. [editorial]

---

## Corrections to the December 6 withdrawals

### A default team productivity gain

- **We said**: “Budget on a 10 to 30% team-level gain.”
- **Now**: Calculate the [gain needed to break even](economics.md#start-with-the-break-even) and measure the cost per accepted result in your own cohort.
- **Why**: *Correction.* The 1Password figure describes a selected cohort. Its capacity model depends on how much of the freed time a team can use. The comparisons in Economics do not establish a transferable team gain. [source: blog-openai-1password-codex-case-study, Claims 1, 2] [anecdotal]
- **Withdrawn**: 2026-12-06

### Several reviewers and a vote by default

- **We said**: “add several finders, a vote on findings before posting”
- **Now**: Keep an independent reviewer and a stop condition. [Compare review designs](verification.md#several-finders-then-verify-or-vote) if noise or missed defects warrant the expense.
- **Why**: *Correction.* The reported change from 16% to 54% measures PRs receiving substantive comments. It does not establish the accuracy gain from adding a vote. [source: blog-claude-dev-claude-code-team-code-review, Claim 5] [emerging]
- **Withdrawn**: 2026-12-06

*Sources for this chapter:
blog-addyosmani-agentic-code-quality,
blog-addyosmani-agentic-code-review,
blog-addyosmani-agentic-skill-decay,
blog-addyosmani-audit-agent-files,
blog-addyosmani-loop-engineering,
blog-addyosmani-new-software-lifecycle,
blog-addyosmani-software-factories-light-dark,
blog-anthropic-automating-eval-design-hillclimbing,
blog-anthropic-enterprise-guide-securing-coding-agents,
blog-anthropic-fold-subagents-into-main-agent-loop,
blog-anthropic-maximizing-session-value,
blog-anthropic-prompt-caching-everything,
blog-anthropic-session-management-1m-context,
blog-anthropic-steering-claude-code-mechanisms,
blog-bswen-mcp-token-cost,
blog-claude-dev-claude-code-team-code-review,
blog-cognition-multi-agents-working,
blog-cursor-paypal-enterprise-adoption,
blog-openai-1password-codex-case-study,
blog-openai-notion-codex-case-study,
blog-openai-third-moment-research-case-study,
blog-pragmaticengineer-orosz-code-review-approaches,
blog-pragmaticengineer-orosz-horthy-context-engineering,
blog-pragmaticengineer-orosz-roi-of-ai-spend,
blog-simonwillison-ai-worming-through-word,
blog-simonwillison-claude-code-mods-agents-md,
blog-thoughtworks-kamelman-token-crisis,
blog-thoughtworks-sonawane-context-rot-in-ai-agents,
failure-alex000kim-claudecode-source-leak,
paper-miller-speed-cost-quality*

*Last updated: 2026-12-06*
