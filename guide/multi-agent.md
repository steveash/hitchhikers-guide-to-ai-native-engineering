# Multi-Agent Work: Subagents, Teams and Swarms

> Running several agents at once changes the job from pair-programming to
> managing. The patterns that hold up are small and deliberate: one
> orchestrator, isolated workspaces, a durable record of the work, and an
> independent check on each result.

---

> **Status: new chapter, first synthesis pending.** The 2026-12 restructure
> created this chapter. Sections below were moved here from the earlier
> chapters; the material listed under "Scope" has source notes in the corpus
> but has not been synthesized yet.

---

## Scope

- subagents used to isolate context (see also
  [Context Engineering](context.md#sub-agents-as-parallel-context-firewalls))
- small, deliberately designed teams of agents: roles, coordination, merging
- isolated workspaces for parallel work (worktrees, below)
- self-organizing swarms, and why the evidence for them is limited to tasks
  with strong automated tests (not yet synthesized)
- planner/worker/judge hierarchies and durable work ledgers (not yet
  synthesized)

---

## Multi-Agent Orchestration

When you move from one agent to multiple agents running in parallel,
the skill set changes. You stop pair-programming and start managing.
Osmani frames this as the shift from "conductor" (you play with one
instrument) to "orchestrator" (you coordinate a section).
[source: blog-addyosmani-code-agent-orchestra, Claim 1] [stale]

### The Factory Model

The six-step production line for multi-agent work:
[source: blog-addyosmani-code-agent-orchestra, Linked Source 2 (Factory Model)] [stale]

```
1. Plan     — Specs with acceptance criteria
2. Spawn    — Create agents and assign tasks
3. Monitor  — Check progress every 5-10 minutes
4. Verify   — Run tests and review code
5. Integrate — Merge branches
6. Retro    — Update AGENTS.md with patterns learned
```

This is a heavier process than the single-agent loop. The overhead
pays off only when you have 3+ agents running concurrently.

### WIP Limits

Do not run more agents than you can meaningfully review. Start with 3.
Scale based on your review capacity, not your machine's capacity.
[source: blog-addyosmani-code-agent-orchestra, Claim 8] [anecdotal]

The number 3 is not sacred -- but the **mode** matters. Osmani reports
running 4-5 background agents plus 3-5 human-in-the-loop sessions; Boris
Cherny reportedly runs 15+. These figures apply to **background-autonomous**
sessions in isolated git worktrees, where each agent runs a scoped task
with no human actively tracking it. For **interactively attended** parallel sessions, where you are watching what each agent is doing and ready to redirect it, two independent practitioners independently hit a wall at 2-3:

> "Two parallel sessions already feel like my limit. Once I go beyond that,
> my brain starts falling apart within minutes. Context switching is painful,
> I will lose myself in ten minutes." — sukit

> "I can only keep 3 threads like this going at once. Sometimes it's only
> 1 or 2, depending on complexity." — dontwannahearit

The ceiling of 2-3 is a human-attention constraint, not a tool constraint.
With git worktrees and atomic task scoping, the same practitioners report
reaching 5-10 concurrent sessions (see §Git Worktrees for
Parallel Work below, for the concrete infrastructure and a reference workflow).
[source: blog-addyosmani-code-agent-orchestra, Claim 8 assessment;
failure-sukit-parallel-session-ceiling, Lessons 2, 3] [anecdotal]

**Rule**: If you are rubber-stamping diffs because you have too many
agents running, you have too many agents running. Reduce until every
diff gets a real review.
[editorial]

### Quality Enforcement in Coordinator Prompts

When managing multiple agents, the coordinator role requires active
quality synthesis — not just task routing. Anthropic's own production
coordinator (`coordinatorMode.ts`, from the Claude Code source map leak)
implements quality control through system prompt directives:

```
"Do not rubber-stamp weak work"
"You must understand findings before directing follow-up work.
 Never hand off understanding to another worker."
```

[source: failure-alex000kim-claudecode-source-leak, Lesson 3] [stale]

This is what Anthropic's team found necessary to encode in production:
coordinators naturally drift toward approval and delegation without
explicit counter-instructions, because each sub-agent handoff is an
invitation to forward a summary rather than understand it.

**Rule**: When writing coordinator prompts, include explicit
anti-rubber-stamping language. Name the specific failure mode: "You must
understand findings before directing follow-up work."
[source: failure-alex000kim-claudecode-source-leak, Lesson 3] [stale]

### The 15-minute cadence

If an agent has not made significant progress in 15 minutes, it should
stop and report blockers. This is a management cadence, not a timer --
you check in on your agents the way a tech lead checks in on a team.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 5 (Coding Agents Manager)] [stale]

```
Check-in questions (every 15 minutes):
- Has the agent committed anything since my last check?
- Is the agent looping on the same error?
- Is the token count climbing without code changes?
```

If the answer to the last two is yes, kill the agent and reassess the
task spec. A stuck agent does not unstick itself with more tokens.
[source: blog-addyosmani-code-agent-orchestra, Claim 12] [anecdotal]

### Multi-Model Cooperation

Running many parallel Claude sessions is not the only path to multi-agent
throughput. Routing different task phases to different models can deliver
quality and parallelism without requiring you to track many simultaneous
in-flight tasks:

```
1. Claude  →  Generate plan
2. Codex   →  Co-validate and amend plan
3. Claude  →  Implement
4. Codex   →  PR review
```

> "Lately I've had a lot more success having Claude generate a plan, send
> the plan to Codex for co-validation/amendments, have Claude implement
> the plan, then have Codex PR review the commit. I haven't yet found a
> scenario where many Claudes and many Codexes running simultaneously on
> 35 concurrent features makes any sense, but I'd definitely encourage
> people to try multi-model cooperation since they all seem to have
> different sensibilities." — kevinsync
[source: failure-sukit-parallel-session-ceiling, Lesson 5] [anecdotal]

This sidesteps the 2-3 interactive-session ceiling: instead of tracking
three in-flight agents simultaneously, you hand off between two models in
sequence. The review burden is distributed across models, not across your
attention budget.
[editorial]

Routing is also a cost lever, not only a throughput one. In Cursor's
first-party telemetry, cost per accepted line of code varied roughly 7x
across model families (cost per agent request nearly 9x), and 84% of power
users already run multiple models each week — routing planning, frontend,
debugging, and cheap execution to different models.
[source: blog-cursor-cfo-council, Claims 8, 9] [settled]

---

## Multi-Agent Coordination Patterns

Two-plane orchestration is one specific topology. As you add more agents and
more cross-agent dependencies, the topology choice itself starts to matter.
Anthropic's Claude team published a five-pattern taxonomy that names the
trade-offs explicitly — including the failure mode that justifies evolving from
one pattern to the next.
[source: blog-anthropic-multi-agent-coordination-patterns, Claim 1] [emerging]

### The five patterns and their failure modes

```
1. GENERATOR-VERIFIER
   Mechanics: Generator → verifier criteria check → loop until accept or max iters
   Failure: Vague criteria → verifier rubber-stamps (the "early victory problem")
   Guard:   Make criteria explicit and behavioral before generation starts

2. ORCHESTRATOR-SUBAGENT
   Mechanics: Lead plans + dispatches → subagents complete bounded work
              → orchestrator synthesizes
   Failure: Information bottleneck — cross-cutting insights lost in handoffs
   Guard:   Design explicitly for cross-cutting propagation;
            consider a shared-state hybrid

3. AGENT TEAMS
   Mechanics: Coordinator spawns persistent workers from a shared queue;
              workers retain context across assignments
   Failure: Strict independence required; shared-resource conflicts;
            completion detection is hard
   Guard:   Partition tasks to minimize inter-worker dependencies

4. MESSAGE BUS
   Mechanics: Agents publish/subscribe via a router; new agents join
              without rewiring
   Failure: Silent failures if the router misclassifies an event
   Guard:   Explicit event logging at the router; do not use for
            predictable workflows

5. SHARED STATE
   Mechanics: Agents read/write a persistent store autonomously;
              no central coordinator
   Failure: Token-burning reactive loops without a convergence criterion
   Guard:   Require explicit termination — time budget, convergence threshold,
            or a designated judge agent
```

[source: blog-anthropic-multi-agent-coordination-patterns, Claims 2, 3, 5, 6;
Concrete Artifacts] [settled]

### Start with orchestrator-subagent

Anthropic's explicit recommendation: "For most use cases, we recommend
starting with orchestrator-subagent. It handles the widest range of problems
with the least coordination overhead."
[source: blog-anthropic-multi-agent-coordination-patterns, Claim 7] [emerging]

The other four patterns are evolution paths, not parallel design choices. Each
adds coordination complexity to fix a specific failure mode of the simpler
pattern. The team frames the meta-principle as: "Start with the simplest
pattern that could work, watching where it struggles, and evolving from there."
[source: blog-anthropic-multi-agent-coordination-patterns, Claim 12] [emerging]

The pairwise evolution criteria from the post:

```
Orchestrator-Subagent → Agent Teams
  Trigger: Subtasks require sustained, multi-step engagement
  Test:    Do workers develop familiarity that improves performance over time?

Orchestrator-Subagent → Message Bus
  Trigger: Workflow structure is unpredictable; steps emerge from events
  Test:    Can you write the workflow DAG before it runs?
           Yes → stay. No → message bus.

Agent Teams → Shared State
  Trigger: Agents need each other's intermediate findings in real-time
  Test:    Do results combine at the end, or must findings flow mid-work?

Message Bus → Shared State
  Trigger: Agents need to build on accumulated findings over time
  Test:    Discrete pipeline stages, or a shared knowledge base?
```

[source: blog-anthropic-multi-agent-coordination-patterns, Concrete Artifacts] [emerging]

**Rule**: Pick the simplest topology in the taxonomy and document the
specific failure mode you would need to observe to justify the next one. Do
not pre-build for failure modes you have not seen.
[source: blog-anthropic-multi-agent-coordination-patterns, Claim 12] [emerging]

**Debated: orchestrator-subagent as the default**

Anthropic's commerce-agent blueprint reports the opposite for its domain: "a
single agent with skills consistently has outperformed both the
one-prompt-for-everything design and the subagent design on quality." Its stated
mechanism: "Every handoff to a subagent is a state-lossy operation, which often
impacts the quality." The post publishes no eval numbers, sample size or task
breakdown.
[source: blog-anthropic-commerce-agents-blueprint, Claims 6, 7] [emerging]

**Our take** [editorial]: Both positions are first-party Anthropic guidance and
neither publishes comparison data. The likely reconciling variable, which neither
source states, is how tightly context is coupled across turns — one continuous
multi-intent conversation (a shopping session, a support thread) loses state at
every handoff, while separable subtasks with clear outputs do not. For
conversational agents, start with one agent plus skills; for decomposable work,
orchestrator-subagent remains a reasonable start. Either way, move only on an
observed failure.

### Generator-verifier for unattended pipelines

For long-running pipelines where a human cannot review every output — think
nightly data extraction, autonomous patching, scheduled audit jobs — the
generator-verifier split is the structural answer to "who catches the bugs?"
The post warns explicitly that the verifier is "only as good as its criteria,"
and that vague criteria produce a verifier that rationalizes acceptance rather
than catching defects.
[source: blog-anthropic-multi-agent-coordination-patterns, Claim 2] [emerging]

This is the same failure mode the long-running harness post named "Claude is
a poor QA agent out of the box" and the source-leaked coordinator prompt
addresses with "Do not rubber-stamp weak work" (see §Quality Enforcement in
Coordinator Prompts above). The fix is not better prompting — it is making
the criteria explicit and behavioral *before* generation starts.

**Rule**: For any unattended generator-verifier pipeline, write down the
acceptance criteria as an enumerable, checkable list before the generator
runs. If the verifier prompt contains the word "good" without a definition,
the early-victory failure mode is loaded and pointed at production.
[source: blog-anthropic-multi-agent-coordination-patterns, Claim 2] [emerging]

### Decompose by context, not by work type

The post's design principle for splitting work across agents:

> "Divide work by what context each agent needs rather than by what type of
> work it does."
> [source: blog-anthropic-multi-agent-coordination-patterns, Claim 13] [emerging]

The common decomposition ("agent A handles frontend, agent B handles backend")
is work-type decomposition. If frontend and backend agents need overlapping
context to make coordinated decisions, that boundary generates information
bottlenecks. Context-needs decomposition asks: what does each agent need to
know to do its work? Decompose so each agent holds the minimum context it
actually needs.

### Shared state carried by git breaks when commit cadence changes

A ten-engineer Thoughtworks exercise arrived at pattern 5 (Shared State) by
accident. The workflow, as reported:

1. Agents wrote plans scoped to numbered spec sections and committed them to the
   repo; every agent worked from the same numbered spec.
   [source: blog-fowler-edwards-alexander-accidental-blackboard, Claim 3] [anecdotal]
2. To catch build failures locally, agents were required to continually commit
   and rebase from main.
   [source: blog-fowler-edwards-alexander-accidental-blackboard, Claim 2] [anecdotal]
3. Plan lines became locks: "One agent would mark a line of the plan as in
   progress, the other agent would see that and not work on that line," and on
   completion the waiting agent also received notes on how the line was built.
   [source: blog-fowler-edwards-alexander-accidental-blackboard, Claim 4] [anecdotal]

The channel failed when CI did: "The frequent commits were overloading our CI
pipeline. We switched to only push when a more coherent chunk of change was
complete. This deprived the agents of the continuous flow of updates on
progress." The author doubts he could reliably prompt agents into the pattern
again.
[source: blog-fowler-edwards-alexander-accidental-blackboard, Claims 9, 10] [anecdotal]

**Rule**: If agents coordinate through shared state, put that state in a channel
independent of source control, so throttling commits to relieve CI does not
silently cut coordination.
[source: blog-fowler-edwards-alexander-accidental-blackboard, Claim 10] [anecdotal]

---

## Two-Plane Orchestration for Multi-Agent Work

As you scale beyond 3-5 worktrees, the management overhead — switching
terminals, copy-pasting feedback, redirecting stuck workers — becomes the
bottleneck, not task execution itself. The architectural answer is to
separate the management concern from the execution concern explicitly.

The **two-plane pattern**: one persistent **Manager plane** that maintains
strategic state, routes work, and unblocks stuck workers — and ephemeral
**Worker planes** that execute bounded tasks in isolated worktrees and are
destroyed on completion.

```
Manager Plane (persistent):
  - Long-running; survives session resets across tasks
  - Maintains task queue, priorities, and unresolved blockers
  - Routes tasks to appropriate worker types
  - Unblocks stuck workers rather than timing out silently

Worker Plane (ephemeral, one per task):
  Lifecycle: task → research → design → implement → review → merge → cleanup
  - One git worktree + one terminal session per task
  - Auto-cleanup on completion: destroys worktree and session
  - State written back to task queue and PR, not held in agent memory
```

TTal implements this as a Go CLI with named persistent agents (Yuki for
routing, Athena for research, Inke for planning) and short-lived workers for
implementation. Addy Osmani's experimental Claude Code Agent Teams
(persistent Team Lead + ephemeral Teammates in tmux) converges on the same
pattern from the vendor side. Two independent implementations arriving at the
same architecture — one from a CLI author, one from Anthropic — is meaningful
signal that this structure is doing real work.
[source: discussion-hn-ttal-multiagent-factory, Claims 2, 9] [anecdotal]
[source: blog-addyosmani-code-agent-orchestra, Claim 4] [stale]

### Cleanup as a first-class lifecycle stage

The lifecycle above names "cleanup" explicitly. This matters: sukit
identified worktree accumulation as a "nightmare managing" risk — too many
hanging worktrees from tasks whose workers were never torn down. The Worker
plane pattern addresses this by making cleanup mandatory at task completion,
handled by the same worker that created the worktree.
[source: discussion-hn-ttal-multiagent-factory, Claim 9;
failure-sukit-parallel-session-ceiling, Lesson 3] [anecdotal]

**Rule**: In any autonomous multi-agent harness, the agent that creates the
worktree is responsible for destroying it. Do not leave cleanup to a manual
garbage-collection step.
[editorial]

### The stuck-vs-slow open problem

Autonomous orchestration surfaces a detection challenge that attended sessions
avoid: how do you distinguish a task that is genuinely taking a long time from
a task stuck in a loop? In attended sessions you notice within 15 minutes (see
§Multi-Agent Orchestration above — "The 15-minute cadence"). In
autonomous orchestration, the manager plane may not check for much longer.

Current state of practice (early 2026) has no consensus solution:

- **Timeout-based**: Kill workers after a fixed interval. One practitioner
  building a parallel multi-agent system uses 30 minutes as a threshold.
  Simple, but crude — some tasks legitimately take longer.
- **Self-reporting**: Workers alert the manager when blocked rather than
  waiting for a timeout. Effective when the worker knows it is stuck; fails
  if the worker is in an infinite loop and does not self-diagnose.
- **Progress-signal**: Check whether the worker has committed code or produced
  meaningful output since the last check. Absence of output is a proxy for
  stuck — but not a reliable one.

None of these handles infinite loops that produce output without making
progress. Set explicit timeouts in any autonomous harness and treat them as a
safety net, not a solution.
[source: discussion-hn-ttal-multiagent-factory, Claim 8] [anecdotal]

---

## Git Worktrees for Parallel Work

Git worktrees give each agent session an isolated working directory with
its own branch, index, and file state. Without them, multiple Claude
instances running against the same checkout will write to the same files
and your git state becomes a collision waiting to happen. With them, you
can run 5-10 concurrent agents without any instance stomping on another.
[source: failure-sukit-parallel-session-ceiling, Lesson 3] [anecdotal]

### Setup

```bash
# Create an isolated worktree for feature A on its own branch
git worktree add ../project-feature-a feature-a

# Start a Claude session inside that worktree
cd ../project-feature-a && claude
```

Each `git worktree add` creates a new linked checkout at a separate path.
The main repo and all worktrees share the same `.git` directory, so you
can push from any of them. Use one worktree per concurrent agent task.

### The atomic tasks constraint

Worktrees give you isolation; **atomic task scoping** gives you manageable
merges. A worktree with an open-ended multi-week task becomes a merge
nightmare. A worktree scoped to one ticket at a time stays clean.

> "Yes if you operate with worktrees, its actually possible to operate up
> to 5-10 at least I've succeeded with that multiple times. I think whats
> important is, that you keep atomical small tasks and increments, and
> whenever possible merge things. to many hanging worktrees can quickly
> also become a nightmare managing" — sukit
[source: failure-sukit-parallel-session-ceiling, Lesson 3] [anecdotal]

### Reference: an 11-step concurrent workflow

The most concrete practitioner workflow for parallel agent sessions in our
corpus (dontwannahearit, self-reported cap of 3 simultaneous worktrees;
steps adapted from the original GitLab-specific workflow for generality):

```
1.  Add a ticket in your tracker with as much detail as possible,
    including acceptance criteria (expected tests, browser tests, etc.).
2.  In a worktree, create a branch based on the ticket ID.
3.  Start Claude; tell it to pull the ticket, research, and make a plan.
4.  Review the plan, ask questions, refine.
5.  Approve the plan and let Claude implement.
6.  Have Claude run linters / tests / code-quality checks until they pass.
7.  Start a new Claude instance; ask it to review the changes. Feed
    that feedback to the first Claude instance.
8.  Commit and push; create a draft PR.
9.  Review the diff yourself in your code host. Comment on anything wrong.
10. Get Claude to pull those comments and resolve them; feed in CI failures.
11. Close resolved comments and push. Repeat until ready for co-worker
    review.
```

Key constraint from the same practitioner: "I can only keep 3 threads like
this going at once. Sometimes it's only 1 or 2, depending on complexity.
Smaller is better. Try to stay atomic and avoid feature creep in each MR."
[source: failure-sukit-parallel-session-ceiling, Lesson 3] [anecdotal]

Step 7 — spinning up a second Claude instance as a reviewer inside the
same worktree — is the harness move that makes the workflow self-correcting
before the human ever opens the diff.
[editorial]

---

*Sources for this chapter:
blog-addyosmani-code-agent-orchestra,
blog-anthropic-commerce-agents-blueprint,
blog-anthropic-multi-agent-coordination-patterns,
blog-cursor-cfo-council,
blog-fowler-edwards-alexander-accidental-blackboard,
discussion-hn-ttal-multiagent-factory,
failure-alex000kim-claudecode-source-leak,
failure-sukit-parallel-session-ceiling*

*Last updated: 2026-12-06 (restructured from the earlier seven-chapter guide; moved sections keep their original text and dates of evidence)*
