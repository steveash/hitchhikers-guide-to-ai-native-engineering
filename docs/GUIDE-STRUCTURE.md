# Guide structure

What each page of the guide covers, where the boundaries between pages are,
and how the structure changes. Synthesis agents read this before placing new
material. The machine-readable list (slug, title, part, kind, order) is in
`hitchhiker.config.json` under `guide.chapters`; keep the two in step.

Every page is `guide/<slug>.md`, with a ledger at `chapter-ledgers/<slug>.md`
and editorial notes at `sticky-notes/<slug>.md`. File names carry no numbers,
so reordering or inserting a chapter renames nothing.

## The spine: the autonomy ladder

Part II is ordered by how far the human steps back: attended sessions, then
work handed off to one agent, then several agents, then a whole pipeline.
[Principles](../guide/principles.md#the-autonomy-ladder) defines the rungs.
Each Part II chapter should say what you need in place before working that
way, taken from Parts I and III: instructions and guardrails, checks a
machine can run, a sandbox, a spend limit.

## Pages

### Part I: Foundations

| Page | Covers | Does not cover |
|---|---|---|
| [`principles`](../guide/principles.md) | The few ideas the rest derives from; the autonomy ladder | How-to detail (belongs in the chapter for that topic) |
| [`harness`](../guide/harness.md) | What the agent is told: instruction files, commands, skills, multi-tool and monorepo layout, an agent-ready codebase | Enforcement (→ guardrails); token cost of the harness (→ context) |
| [`context`](../guide/context.md) | The context window as a budget: compaction, caching, memory, session handoff, specs and plans as compressed context, tool-call cost | What to write in instruction files (→ harness) |
| [`guardrails`](../guide/guardrails.md) | Bounding your own agents: permissions, hooks, sandboxes, least agency | Adversaries (→ security); checking the output (→ verification) |

### Part II: Ways of working

| Page | Covers | Does not cover |
|---|---|---|
| [`interactive-sessions`](../guide/interactive-sessions.md) | Attended, single-agent sessions: opening, the loop, when to restart | Anything you walk away from (→ delegation) |
| [`delegation`](../guide/delegation.md) | Handing work to an agent that runs unattended: what to delegate, goal-driven loops, background and cloud agents, overnight runs, stop conditions, the manager-of-agents day | Coordinating several agents on one task (→ multi-agent) |
| [`multi-agent`](../guide/multi-agent.md) | Subagents, small agent teams, swarms; orchestration patterns, isolated workspaces, merging parallel work | The pipeline around the agents (→ software-factories); subagents purely as a context-saving device (→ context) |
| [`software-factories`](../guide/software-factories.md) | The system around the agents: work queue, agent loops, automated checks, review gate, production feedback; lit versus dark; case studies and skeptics | Coordination mechanics inside one task (→ multi-agent) |

### Part III: Assurance

| Page | Covers | Does not cover |
|---|---|---|
| [`verification`](../guide/verification.md) | Is this change correct? The verification stack, CI, AI and human code review, review scaled to risk, failure modes | Whether the agent or reviewer is any good in general (→ evals) |
| [`evals`](../guide/evals.md) | Is the agent, harness or AI reviewer any good? Benchmarks and their limits, measuring harness changes, reviewer catch rates, production quality signals | Team productivity (→ economics) |
| [`security`](../guide/security.md) | Adversaries: offensive use of AI, prompt injection, poisoned tools, packages and instruction files, leaked secrets, browser agents | Limits on your own agent's mistakes (→ guardrails) |

### Part IV: In an organisation

| Page | Covers | Does not cover |
|---|---|---|
| [`economics`](../guide/economics.md) | What it costs and what you measurably get: token spend and budgets, model choice by task, team-level impact measurement | Rollout sequencing and people (→ teams) |
| [`teams`](../guide/teams.md) | Rollout, standardizing across a team, roles and accountability, comprehension debt and skills, objections | Cost and productivity measurement (→ economics); review practice (→ verification) |

### Reference: tool notes

| Page | Covers |
|---|---|
| [`ref-claude-code`](../guide/ref-claude-code.md) | Claude Code specifics |
| [`ref-other-harnesses`](../guide/ref-other-harnesses.md) | Cursor, Codex, Gemini CLI and other harnesses, until one needs its own page |
| [`ref-github-agentic-workflows`](../guide/ref-github-agentic-workflows.md) | GitHub Agentic Workflows specifics |

### Record of withdrawn advice

| Page | Covers |
|---|---|
| [`no-longer-recommended`](../guide/no-longer-recommended.md) | Advice the guide used to give and has withdrawn or reversed: what it said, what it says now, why, and when. Also corrections of errors in earlier text. Entries are never deleted. |

## Rules for placing material

1. **Scope decides, not citations.** Put material in the page whose "covers"
   column matches. A page already citing the same source is not a reason.
2. **Durable advice in chapters, version facts in tool notes.** A fact that
   could change with a tool release (a settings key, a token count, a
   threshold, a command name, a default) goes in that tool's `ref-*` page
   with the version it was observed on and the date it was checked. The
   chapter states the principle and links to the tool page. This rule exists
   because, in the 2026-12 review, almost every wrong claim in the guide was
   a tool-version detail that had decayed inside chapter prose.
3. **Guardrails or security?** If the threat is your own agent making a
   mistake, guardrails. If someone is trying to make the agent do the wrong
   thing, security.
4. **Verification or evals?** If the question is about one change,
   verification. If it is about the thing producing or reviewing changes,
   evals.
5. **Say how mature a practice is.** For a way of working in Part II, state
   whether it is established, emerging, or mostly claimed by vendors, and
   what kind of task the evidence comes from. Swarms and dark factories in
   particular have strong results only on tasks with a complete automated
   test oracle.
6. **Link, don't repeat.** When a topic touches two pages, one owns it and
   the other links to it.
7. **Log withdrawn advice.** When a change removes or reverses advice a
   reader may have acted on (not a rewording, and not a version fact moving
   to a tool page), the same PR adds an entry to
   [`no-longer-recommended`](../guide/no-longer-recommended.md) linking to
   the section that holds the current advice. A contradiction resolved as
   "superseded" in `CONTRADICTIONS.md` gets an entry when the chapters are
   updated to match.

## Changing the structure

Synthesis agents may not create, split, merge or rename pages. Two things
tell a maintainer when the structure has stopped fitting:

- The Smith reports topics that have several source notes and no fitting
  page under "Structure gaps" in its PR body.
- The Gardener's weekly coverage review keeps one issue,
  `[gardener] Guide coverage review`, listing subjects that recur in recent
  source notes with no home in the guide, subjects a page under-covers, and
  aging sections that newer notes could refresh. Its inputs are the
  "Coverage candidates" and "Section freshness" sections of `DASHBOARD.md`
  (`scripts/coverage_report.py`).

A maintainer decides. A structure change means, in one PR:

1. add or rename `guide/<slug>.md`
2. update `guide.chapters` in `hitchhiker.config.json` and the tables above
3. add `chapter-ledgers/<slug>.md` (and `sticky-notes/<slug>.md` if needed)
4. update the chapter list in `README.md`

## Where the old chapters went

Until 2026-12-06 the guide had seven numbered chapters (`00-principles.md`
to `06-security-threat-model.md`, also written Ch00–Ch06). Issues, sticky
notes, changelogs and `CONTRADICTIONS.md` entries from before that date use
those names. The table maps every old section to its new page. "↳" marks a
subsection that moved separately from its parent section. The move itself
changed no text; `scripts/migrations/restructure_guide_2026_12.py` is the
exact record of it.

The table says which page a section went to, not what it is called now. The
content pass that followed the move, on the same day, rewrote most pages:
many headings changed, some sections were merged or cut, and tool-version
facts moved to the tool-notes pages. If a heading below is not on the page it
points to, search that page for the topic, and check
[`no-longer-recommended`](../guide/no-longer-recommended.md) in case the
advice was withdrawn.

**`00-principles.md`**

| Old section | Now in | New heading (if renamed) |
|---|---|---|
| Verification Over Generation | [`principles.md`](../guide/principles.md) |  |
| Specification Quality Is the New Leverage Point | [`principles.md`](../guide/principles.md) |  |
| Deterministic Tools for Deterministic Work | [`principles.md`](../guide/principles.md) |  |
| Context Is a Budget, Not a Feature | [`principles.md`](../guide/principles.md) |  |
| The Comprehension Work Is the Job | [`principles.md`](../guide/principles.md) |  |
| Summary: Five Principles | [`principles.md`](../guide/principles.md) |  |

**`01-daily-workflows.md`**

| Old section | Now in | New heading (if renamed) |
|---|---|---|
| Session Structure | [`interactive-sessions.md`](../guide/interactive-sessions.md) |  |
| The Single-Agent Loop | [`interactive-sessions.md`](../guide/interactive-sessions.md) |  |
| The Ralph Loop | [`delegation.md`](../guide/delegation.md) |  |
| Multi-Agent Orchestration | [`multi-agent.md`](../guide/multi-agent.md) |  |
| ↳ Model mixing across orchestration tiers | [`economics.md`](../guide/economics.md) | Model Mixing Across Orchestration Tiers |
| ↳ Cross-model audit for shortcut detection | [`verification.md`](../guide/verification.md) | Cross-Model Audit for Shortcut Detection |
| Workflow Commands | [`harness.md`](../guide/harness.md) |  |
| When to Restart a Session | [`interactive-sessions.md`](../guide/interactive-sessions.md) |  |
| When NOT to Delegate | [`delegation.md`](../guide/delegation.md) |  |

**`02-harness-engineering.md`**

| Old section | Now in | New heading (if renamed) |
|---|---|---|
| CLAUDE.md Structure | [`harness.md`](../guide/harness.md) |  |
| What to Put in CLAUDE.md | [`harness.md`](../guide/harness.md) |  |
| What NOT to Put in CLAUDE.md | [`harness.md`](../guide/harness.md) |  |
| The Three-Tier Boundary System | [`guardrails.md`](../guide/guardrails.md) |  |
| Repetition for Context Resilience | [`harness.md`](../guide/harness.md) |  |
| The Enforcement Hierarchy | [`guardrails.md`](../guide/guardrails.md) |  |
| .claude/settings.json — Permission Models | [`guardrails.md`](../guide/guardrails.md) |  |
| ↳ The Permission Architecture | [`ref-claude-code.md`](../guide/ref-claude-code.md) | The Permission Architecture |
| Custom Commands | [`harness.md`](../guide/harness.md) |  |
| Agent Output Ergonomics | [`harness.md`](../guide/harness.md) |  |
| The Harness Shrinks as the Model Grows | [`harness.md`](../guide/harness.md) |  |
| Hooks — Silent Behavior Injection | [`guardrails.md`](../guide/guardrails.md) |  |
| Multi-Tool Configuration | [`harness.md`](../guide/harness.md) |  |
| Monorepo Patterns | [`harness.md`](../guide/harness.md) |  |
| Skills and External Config | [`harness.md`](../guide/harness.md) |  |
| Process Enforcement via CLAUDE.md | [`harness.md`](../guide/harness.md) |  |
| Git Worktrees for Parallel Work | [`multi-agent.md`](../guide/multi-agent.md) |  |
| Two-Plane Orchestration for Multi-Agent Work | [`multi-agent.md`](../guide/multi-agent.md) |  |
| Multi-Agent Coordination Patterns | [`multi-agent.md`](../guide/multi-agent.md) |  |
| How Much Does the Harness Actually Move? | [`evals.md`](../guide/evals.md) |  |
| Anti-Patterns (With Evidence) | [`harness.md`](../guide/harness.md) |  |
| ↳ 3. No Settings.json When You Need One — CRITICAL | [`guardrails.md`](../guide/guardrails.md) | Anti-Pattern: No Settings File When You Need One |
| ↳ 6. No Circuit Breaker on Retry Loops — CRITICAL | [`delegation.md`](../guide/delegation.md) | Anti-Pattern: No Circuit Breaker on Retry Loops |
| ↳ 7. No Dollar Ceiling on Unsupervised Agent Spend | [`economics.md`](../guide/economics.md) | Anti-Pattern: No Dollar Ceiling on Unsupervised Agent Spend |
| Quick Reference: Harness File Inventory | [`harness.md`](../guide/harness.md) |  |

**`03-verification.md`**

| Old section | Now in | New heading (if renamed) |
|---|---|---|
| The Verification-as-Bottleneck Thesis | [`verification.md`](../guide/verification.md) |  |
| The Verification Stack | [`verification.md`](../guide/verification.md) |  |
| The Two-Agent Review Pattern | [`verification.md`](../guide/verification.md) |  |
| Quality Gates Framework | [`verification.md`](../guide/verification.md) |  |
| Kill Criteria: When to Stop the Agent | [`delegation.md`](../guide/delegation.md) |  |
| Comprehension Debt: The Invisible Risk | [`teams.md`](../guide/teams.md) |  |
| CI as Verification Backstop: Patterns from Practice | [`verification.md`](../guide/verification.md) |  |
| Concrete Verification Checklist | [`verification.md`](../guide/verification.md) |  |
| Known Verification Failure Modes | [`verification.md`](../guide/verification.md) |  |
| ↳ Dangerous command execution | [`guardrails.md`](../guide/guardrails.md) | Failure Mode: Dangerous Command Execution |
| ↳ Shell execution attack surface | [`security.md`](../guide/security.md) | Shell Execution Attack Surface |
| ↳ Prompt injection in workflow inputs | [`security.md`](../guide/security.md) | Prompt Injection in Workflow Inputs |
| ↳ Secrets in agent memory stores | [`security.md`](../guide/security.md) | Secrets in Agent Memory Stores |
| Summary: The Verification Stack | [`verification.md`](../guide/verification.md) |  |
| Architectural Verification: Separate Reasoning from Computation | [`verification.md`](../guide/verification.md) |  |
| Online Quality Signals | [`evals.md`](../guide/evals.md) |  |
| Benchmark Scores Can Measure Retrieval, Not Coding | [`evals.md`](../guide/evals.md) |  |
| Vendor "Token Savings" Claims Are Marketing Until You A/B Them | [`evals.md`](../guide/evals.md) |  |

**`04-context-engineering.md`**

| Old section | Now in | New heading (if renamed) |
|---|---|---|
| Context as Budget | [`context.md`](../guide/context.md) |  |
| Specs and Plans as Compressed Context | [`context.md`](../guide/context.md) |  |
| Session Segmentation | [`context.md`](../guide/context.md) |  |
| ↳ Know your harness's compaction trigger | [`ref-other-harnesses.md`](../guide/ref-other-harnesses.md) | Compaction Triggers by Harness |
| Memory and Persistence | [`context.md`](../guide/context.md) |  |
| ↳ What persists in Claude Code | [`ref-claude-code.md`](../guide/ref-claude-code.md) | What Persists Across Compaction |
| ↳ Where Claude Code customization lives | [`ref-claude-code.md`](../guide/ref-claude-code.md) | Where Customization Lives |
| ↳ The hidden persistence layer: session JSONL files | [`ref-claude-code.md`](../guide/ref-claude-code.md) | The Hidden Persistence Layer: Session JSONL Files |
| Pre-Session Corpus Loading for Low-Coverage Domains | [`context.md`](../guide/context.md) |  |
| The Restart Recovery Pattern | [`context.md`](../guide/context.md) |  |
| Cache Layer Hierarchy | [`context.md`](../guide/context.md) |  |
| Tool Choice and Context Cost | [`context.md`](../guide/context.md) |  |
| Compaction Quality Varies by Harness | [`ref-other-harnesses.md`](../guide/ref-other-harnesses.md) |  |
| Per-Query Context Scoping | [`context.md`](../guide/context.md) |  |
| Concrete Context Engineering Checklist | [`context.md`](../guide/context.md) |  |
| Summary: The Context Engineering Stack | [`context.md`](../guide/context.md) |  |

**`05-team-adoption.md`**

| Old section | Now in | New heading (if renamed) |
|---|---|---|
| The Empirical Anchor | [`teams.md`](../guide/teams.md) |  |
| Start with the Harness | [`teams.md`](../guide/teams.md) |  |
| Verification Before Autonomy | [`teams.md`](../guide/teams.md) |  |
| ↳ The verification ramp | [`principles.md`](../guide/principles.md) | The Autonomy Ladder |
| Shared Commands and Rules | [`teams.md`](../guide/teams.md) |  |
| ↳ License allocation: by verification capacity, not by headcount | [`economics.md`](../guide/economics.md) | License Allocation: By Verification Capacity, Not by Headcount |
| Multi-Repo Coordination Topologies | [`ref-github-agentic-workflows.md`](../guide/ref-github-agentic-workflows.md) |  |
| Distributing Harness Improvements Across Repos | [`ref-github-agentic-workflows.md`](../guide/ref-github-agentic-workflows.md) |  |
| Model Deprecation Is a Recurring Governance Event | [`teams.md`](../guide/teams.md) |  |
| Code Review When AI Wrote It | [`verification.md`](../guide/verification.md) |  |
| Measuring Impact | [`economics.md`](../guide/economics.md) |  |
| How AI Changes Who Does the Iteration Work | [`teams.md`](../guide/teams.md) |  |
| Common Objections and Real Answers | [`teams.md`](../guide/teams.md) |  |
| Forming the Human-Agent Team | [`teams.md`](../guide/teams.md) |  |
| Pulling It Together: A Rollout Playbook | [`teams.md`](../guide/teams.md) |  |
| Summary: The Three Anchors | [`teams.md`](../guide/teams.md) |  |

**`06-security-threat-model.md`**

| Old section | Now in | New heading (if renamed) |
|---|---|---|
| Security Threat Model for AI-Native Teams | [`security.md`](../guide/security.md) |  |
| ↳ Three-axis attribution when the agent gets it wrong | [`evals.md`](../guide/evals.md) | Three-Axis Attribution When the Agent Gets It Wrong |
| Bounding Your Own Agents: Least Agency and the Toolchain Attack Surface | [`guardrails.md`](../guide/guardrails.md) |  |
| ↳ The MCP supply chain: rug-pull tool redefinition | [`security.md`](../guide/security.md) | The MCP Supply Chain: Rug-Pull Tool Redefinition |
| The Sandbox Is the Control — Even When Someone Else Runs It | [`guardrails.md`](../guide/guardrails.md) |  |
| Browser Agents: Defense in Depth, Not a Solved Problem | [`security.md`](../guide/security.md) |  |

Not carried over: `01-daily-workflows.md` → "Summary: Daily Workflow Patterns" (summary table spanning what are now four chapters; each new chapter gets its own).
