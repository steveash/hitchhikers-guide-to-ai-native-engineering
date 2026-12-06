# Delegation: Background and Long-Running Agents

> Delegation is deciding what an agent may do while you are not watching,
> and designing the stop conditions and evidence before you leave. The skill
> is decomposition and judgment: what to hand off, what done looks like in
> a form a machine can check, and when to pull the plug.

---

> **Status: new chapter, first synthesis pending.** The 2026-12 restructure
> created this chapter. Sections below were moved here from the earlier
> chapters; the material listed under "Scope" has source notes in the corpus
> but has not been synthesized yet.

---

## Scope

This chapter covers work handed to an agent that runs without you attending
each step:

- deciding what to delegate and what to keep (below)
- goal-driven loops with machine-checkable completion criteria (below; the
  product features that now implement them still need synthesis)
- background and cloud agents that return a pull request plus evidence
- unattended and overnight runs, and what must be in place first
- the "manager of agents" day: dispatch, triage, review, redirect
- stop conditions and circuit breakers (below)

---

## When NOT to Delegate

Not every task benefits from an agent. The three-part delegation
framework (adapted from OpenAI's framework, via Osmani) provides
concrete criteria:
[source: blog-addyosmani-code-agent-orchestra, Linked Source 5 (Coding Agents Manager)] [stale]

### Fully delegate (fire and forget)

Tasks that are mechanical, well-specified, and easy to verify:

- Dependency version bumps with passing tests
- Code formatting migrations
- Generating boilerplate from a template
- Writing tests for existing, well-understood functions

The agent works unsupervised. You review the final diff.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 5] [stale]

One less obvious category also belongs here: cold-start codebase exploration.
Give Claude Code an unfamiliar repository and a bounded question, and expect
a verifiable working artifact in a single session. Willison gave Claude Code
the `openai/codex` repo with no prior knowledge and received a working,
published LLM plugin in return.
[source: blog-simonwillison-gpt55-codex-plugin, Claim 3] [anecdotal]

### Delegate with checkpoints (supervised)

Tasks that involve judgment at specific decision points:

- Features that touch shared interfaces
- Refactors with edge cases
- Changes to code with poor test coverage

Use the "Ask First" tier from the three-tier boundary system (see
[Guardrails](guardrails.md)) to create natural pause points. The agent works, but
stops for your approval at key decisions.
[source: blog-addyosmani-code-agent-orchestra, Linked Sources 4, 5] [stale]

### Do not delegate

Tasks where the value IS the understanding:

- Architecture decisions
- Security-sensitive code (auth, encryption, access control)
- "Should we build this?" questions
- Debugging production incidents in unfamiliar code

For these tasks, use the agent for **inquiry** ("explain this code," "what are the failure modes here?"), not delegation. The Anthropic
study found that conceptual inquiry sessions produced comprehension
scores above 65%, while pure delegation sessions dropped below 40%.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 6 (Comprehension Debt)] [stale]

### The task-size threshold

If you can execute a task in under 10 seconds and you know exactly what to
type, just type it. Agent overhead — writing the instruction, reviewing output,
applying the result — exceeds the time saved for micro-tasks.
[source: discussion-hn-agentic-coding-jobs, Claim 9] [anecdotal]

### Example: applying the framework

```
Task: "Add rate limiting to the login endpoint"

Architecture decision (don't delegate):
  "What rate limiting approaches work with our Redis setup?
   What are the tradeoffs between sliding window and token bucket?"

Implementation (delegate with checkpoints):
  "Implement sliding window rate limiting per the plan we discussed.
   Ask before modifying the database schema or the auth middleware."

Tests (fully delegate):
  "Write tests for the rate limiter covering: normal usage,
   rate exceeded, window expiry, concurrent requests."
```

The same feature decomposes into three delegation levels. The key
insight: delegation is not a property of the feature. It is a property
of the sub-task.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 5] [editorial]

---

## The Ralph Loop

For tasks that exceed a single context window (large features, multi-file refactors, long-running test campaigns) you need a pattern that survives context resets. The Ralph Loop (named after the
"Ralph Wiggum Technique" in the community) is a stateless-but-iterative
cycle where the agent picks up where it left off by reading persistent
state rather than relying on conversation history.
[source: blog-addyosmani-code-agent-orchestra, Claim 6] [stale]

### The five-step cycle

```
1. Pick task     — Read tasks.json (or equivalent), select next item
2. Implement     — Make the change
3. Validate      — Run tests, type checks, linter
4. Commit        — If validation passes, commit the change
5. Reset context — Clear the session, start fresh, repeat from step 1
```

Memory persists through four channels, NOT through conversation history:

| Channel | What it stores | Example |
|---------|---------------|---------|
| Git history | Completed work | Each commit is a checkpoint |
| Progress log | What happened, what is next | `progress.txt` |
| Task state | Remaining work, dependencies | `prd.json`, `tasks.json` |
| Agent config | Rules, patterns, knowledge | `AGENTS.md` |

[source: blog-addyosmani-code-agent-orchestra, Linked Source 3 (Self-Improving Agents)] [stale]

### Stopping conditions

Without explicit stop conditions, the Ralph Loop runs forever. Define
these before starting:
[source: blog-addyosmani-code-agent-orchestra, Linked Source 3] [stale]

```
- Max 50 iterations
- 3-hour time limit
- Stop if no commits in last 5 iterations
- 3+ failures on same task = skip and flag for human
```

### When to use the Ralph Loop

Use this when a task will take more than ~30 minutes of agent time, or
when you notice the agent starting to lose track of earlier context.
The deliberate context reset prevents the drift and tunnel vision that
accumulate in long sessions.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 3] [stale]

### Counter-evidence

The Ralph Loop does not address tasks that require understanding the
full codebase context that was deliberately reset. If task N modifies
files that task N+1 depends on, the fresh agent must rediscover that
context by reading git history. For tightly coupled changes, a single
long session with careful context management may be more efficient.
[source: blog-addyosmani-code-agent-orchestra, Claim 6 assessment] [editorial]

None of our six practitioner profiles use the Ralph Loop explicitly,
though tin's auto-commit-on-session-end hook is a partial implementation
of the "commit and reset" pattern.
[source: practitioner-dadlerj-tin] [anecdotal]

---

## Kill Criteria: When to Stop the Agent

Not every agent task succeeds. Knowing when to kill a stuck agent saves
tokens, time, and frustration.

### The 3-iteration rule

Kill an agent that has attempted the same error fix 3 or more times.
Three iterations allows for: one genuine fix attempt, one retry with
a different approach, and one signal that the task needs human
intervention.
[source: blog-addyosmani-code-agent-orchestra, Claim 12] [anecdotal]

The Self-Improving Agents post elaborates on stopping conditions:

```
- Max 50 iterations per session
- 3-hour time limit
- Stop if no commits in last 5 iterations
- 3+ failures on same task = skip and flag for human
```

[source: blog-addyosmani-code-agent-orchestra, Linked Source 3 (Self-Improving Agents)] [stale]

### What stuck looks like

Symptoms that an agent is looping without progress:
- Same error message appears in 3+ consecutive turns
- Agent proposes reverting a change it just made
- Token count spikes without corresponding code changes
- Agent says "let me try a different approach" and produces the same code

### Example: implementing a kill switch

NetPace's `/bugmagnet` command includes a built-in attempt limit:

```markdown
Maximum 3 attempts per test
```

This is a concrete, per-test kill criterion embedded in the command
definition. The agent does not decide when to give up -- the command
tells it.
[source: practitioner-frankray78-netpace] [anecdotal]

**Rule**: Set explicit attempt limits in your agent instructions. Do
not rely on the agent to recognize when it is stuck. An agent in a
failure loop will burn tokens indefinitely unless told to stop.
[editorial]

---

## Anti-Pattern: No Circuit Breaker on Retry Loops

Any retry loop in a harness — compaction retries, tool-call retries, agent
loop retries — needs a consecutive-failure counter that trips to a safe
degraded state. Without one, a single persistent failure can burn massive
API budget in a loop.

Claude Code's production autoCompact subsystem learned this the hard way.
A comment in `autoCompact.ts` (BigQuery data, 2026-03-10):

```
# BQ 2026-03-10: 1,279 sessions had 50+ consecutive failures
# (up to 3,272) in a single session, wasting ~250K API calls/day globally.
MAX_CONSECUTIVE_AUTOCOMPACT_FAILURES = 3
```

Before the three-line circuit breaker shipped, 1,279 sessions were retrying
autoCompact 50+ times in a row in a single session — one session reached
3,272 consecutive failures. The entire $250K API calls/day waste was
preventable with a single constant.
[source: failure-alex000kim-claudecode-source-leak, Lesson 1] [stale]

The three-failure threshold is instructive: it counts *consecutive* failures,
not total failures. Transient errors self-heal before the breaker trips;
persistent failures trip it after three attempts. This is the reference
implementation — apply the same pattern to any retry loop in a custom harness.

**Rule**: In any harness with a retry loop, add a consecutive-failure counter.
After N consecutive failures (3 is a reasonable default), trip to a safe
degraded state rather than continuing to retry. The autoCompact case is the
only measured production cost of omitting one in our corpus.
[source: failure-alex000kim-claudecode-source-leak, Lesson 1] [stale]

---

*Sources for this chapter:
blog-addyosmani-code-agent-orchestra,
blog-simonwillison-gpt55-codex-plugin,
discussion-hn-agentic-coding-jobs,
failure-alex000kim-claudecode-source-leak,
practitioner-dadlerj-tin,
practitioner-frankray78-netpace*

*Last updated: 2026-12-06 (restructured from the earlier seven-chapter guide; moved sections keep their original text and dates of evidence)*
