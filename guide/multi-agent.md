# Multi-Agent Work: Subagents, Teams and Swarms

> Add a second agent only when you can say what it buys: a main context kept
> clean, a reviewer that did not see the author's reasoning, or independent
> work that can run at the same time. The setups that hold up are small and
> designed by a person: one coordinator that owns the decisions, workers in
> separate workspaces, a record of the work kept outside every agent's
> context, and a checker that did not write the code. Swarms that organize
> themselves have strong results only on tasks that came with a specification
> and a complete automated test suite.

---

## Three Levels, Three Strengths of Evidence

"Multi-agent" covers three practices with very different evidence behind
them. Work out which one a source is describing before you copy its setup.

```
Level          What it is                         Maturity (Dec 2026)
-------------  ---------------------------------  ------------------------------
1. Subagents   One session hands a bounded job    Established. Built into the
               to a helper with its own context   major harnesses; independent
               and gets a short result back.      practitioner reports.
2. Small team  A few agents in roles you chose:   Emerging. Vendor production
               a coordinator, workers in their    reports and a few practitioner
               own workspaces, a checker.         accounts; no controlled
                                                  comparison from outside a
                                                  vendor.
3. Swarm       The system decides how many        Shown mostly by vendors, on
               agents to start and what each      tasks with an existing spec
               one does: tens, hundreds, in one   and a complete automated
               case a thousand.                   check. Public failures too.
```
[editorial]

**Level 1.** Sub-agents are one of the five loop building blocks that Osmani
found shipping inside both Codex and Claude Code by mid-2026: "Both products
have all five now." Thoughtworks practitioners give the shape that works:
one job, an isolated window, a condensed result.
[source: blog-thoughtworks-nandyala-pani-bounded-context-bounded-attention, Claim 5;
blog-addyosmani-loop-engineering, Claim 9] [emerging]

**Level 2.** Cognition, about ten months after publishing "Don't Build
Multi-Agents", reported that a narrower form does work in production:
"multi-agent systems work best today when writes stay single-threaded and the
additional agents contribute intelligence rather than actions."
[source: blog-cognition-multi-agents-working, Claim 1] [emerging]

**Level 3.** In Anthropic's dynamic workflows, Claude chooses the arrangement
of agents itself and writes the program that launches them, at "tens to
hundreds of parallel subagents in a single session". The feature launched as
a research preview in May 2026.
[source: blog-latentspace-anthropic-dynamic-workflows-aie-nyc, Claims 1, 2;
blog-anthropic-dynamic-workflows-claude-code, Claim 1] [emerging]
The Thoughtworks Technology Radar names coding agent swarms as one way teams
"lose track of design intent and hidden coupling", and listed "Coding agent
swarms" at Caution in April 2026.
[source: blog-thoughtworks-ryan-ai-shadow-it-paved-roads, Claim 8] [emerging]
The blip itself draws the line by size and by who sets the arrangement:
"Where a team of coding agents is a small, deliberate group, a coding agent
swarm applies dozens to hundreds of agents to a problem, with AI determining
composition and size dynamically." The same edition rates a "team of coding
agents" Assess, not Caution, and objects to using the two terms
interchangeably: "A small, deliberate team of agents collaborating on a task
differs significantly from a large swarm in terms of entry barriers,
complexity and use cases."
[source: blog-thoughtworks-radar-coding-agent-swarms, Claims 1, 7, Concrete Artifacts] [emerging]
Vendors use "swarm" loosely, so before applying advice about swarms, check
how many agents the source means and whether a person or the system chose
them. [editorial]

### What to have in place first

All three sit on rung 3 of the
[autonomy ladder](principles.md#the-autonomy-ladder). Every worker in a team
or a swarm is an unattended agent, so everything in
[Delegation](delegation.md) applies to each one. Before you run several at
once you also need a check a machine can run for each piece of work
([Verification](verification.md)), one workspace per writing agent and a
sandbox once nobody is watching ([Guardrails](guardrails.md)), a hard spend
limit set in the harness ([Economics](economics.md)), and review capacity
for what the checks cannot judge.
[editorial]

This chapter covers coordination inside one task. The system around the
agents (work queue, review gate, production feedback) is in
[Software Factories](software-factories.md).

---

## Subagents: Isolation First, Speed Second

Use a subagent to keep something out of the main context, and count any time
saved as a bonus. Rahul Garg reached that position after a four-subagent
refactoring session went wrong: "Every token in the orchestrator's context is
competing for its attention, and the real value of a subagent is what it
keeps out of that context, not how fast it runs."
[source: blog-fowler-garg-orchestrator-tax, Claim 1] [emerging]

What a subagent costs in tokens, and when that pays off, is in
[Context Engineering](context.md#sub-agents-as-parallel-context-firewalls).
This section is about how to split the work and what to do with the result.

### When a subagent earns its place

Anthropic's Applied AI team, in a post that argues for fewer subagents
overall, keeps them for three cases:

> "A single agent loop hits measurable performance degradation from context
> bloat, or"
> "Multiple tasks need to be tackled in parallel with fresh context windows
> that can be discarded once the task is done, or"
> "A single agent struggles to select appropriate tools or there are
> conflicting instructions in the system prompt."

[source: blog-anthropic-fold-subagents-into-main-agent-loop, Claim 2] [emerging]

Read-only helpers are the safe end of this. Cognition observes that "most
multi-agent setups in the world are limited to 'readonly' subagents, like web
search subagents and code search subagents". Writers are harder because
"Actions carry implicit decisions": choices of style, pattern and edge-case
handling that conflict with the choices of other parallel agents.
[source: blog-cognition-multi-agents-working, Claim 2] [emerging]

### Split by what each agent needs to know

In Garg's session, two of the four subagents were "independently
reconstructing the same mental model of the codebase, because the work had
been partitioned by task rather than by the knowledge each task required."
He calls the principle cognitive locality: "Tasks that need the same mental
model should usually stay together."
[source: blog-fowler-garg-orchestrator-tax, Claim 4] [anecdotal]

Anthropic states the same principle for any multi-agent design: "Divide work
by what context each agent needs rather than by what type of work it does."
[source: blog-anthropic-multi-agent-coordination-patterns, Claim 13] [stale]
"Frontend agent, backend agent" is a split by type of work. If both need the
same API contract in their heads, that split makes each of them rebuild it.
[editorial]

### What comes back is a summary; treat it as one

A handoff loses information in both directions.

- **Down.** Cognition lists "Agents assume they share state with their
  children when they don't" among the recurring problems in its
  manager-and-child setup.
  [source: blog-cognition-multi-agents-working, Claim 12] [emerging]
  Pass a child what it needs explicitly; do not assume it inherits the
  parent's instructions or loaded skills.
  [editorial]
- **Up.** When agents are split by problem type, "they engage in a 'telephone
  game,' passing information back and forth with each handoff degrading
  fidelity."
  [source: blog-anthropic-fold-subagents-into-main-agent-loop, Claim 5] [emerging]

Anthropic's guidance for Opus 5.5 gives the working habit: ask for evidence
with the result, and "When a subagent reports back, check its evidence before
you accept it."
[source: blog-claude-dev-osmani-getting-the-most-out-of-opus-55, Claim 7] [emerging]

### Example: four standing rules from one bad session

Garg turned the incident into four lines in his CLAUDE.md:

```
- Prefer two to four agents in one wave. If the orchestrator wants five or
  more, it should first ask whether tasks sharing files or conventions ought
  to be merged.
- Do not poll background agents for status when the answer can be given from
  what is already known. Do not fetch a full transcript to answer a
  lightweight question.
- Do not allow repository-wide git operations inside concurrent agent
  prompts.
- Treat overlapping file ownership as a consolidation signal, not a cue to
  spawn more agents.
```

[source: blog-fowler-garg-orchestrator-tax, Claim 9] [anecdotal]

The speed-up was real where the pieces were independent: "Three tasks ran
concurrently, so wall-clock time was around twelve minutes instead of
something closer to twenty-five if the work had been serialized." This is one
session, and Garg presents his conclusions as exploratory.
[source: blog-fowler-garg-orchestrator-tax, Claim 2] [anecdotal]

**Rule**: Spawn a subagent for work whose intermediate output you want
thrown away, or for independent pieces that each need a fresh context. Keep
tasks that need the same understanding of the code in one agent.
[source: blog-anthropic-fold-subagents-into-main-agent-loop, Claim 2;
blog-fowler-garg-orchestrator-tax, Claim 4] [anecdotal]

---

## Coordinator and Workers

When you do build a team, make it a hierarchy. One coordinator plans, decides
and integrates. Workers each take one bounded piece and are discarded when it
is done. Do not let agents negotiate with each other as peers.

Cognition's verdict, stated as an opinion with no comparison: "We think the
unstructured-swarm approach, arbitrary networks of agents negotiating with
each other, is mostly a distraction. The practical shape is
map-reduce-and-manage: a manager splits work, children execute, the manager
synthesizes and reports back."
[source: blog-cognition-multi-agents-working, Claim 13] [anecdotal]

The same shape appears at every scale in the corpus:

- A solo developer's CLI: a manager plane of "long-running agents that
  persist across sessions" and a worker plane of "short-lived agents spawned
  per task, each receiving an isolated git worktree + tmux session".
  [source: discussion-hn-ttal-multiagent-factory, Claim 2] [stale]
- Cursor's Projects product: "The coordinator doesn't write code itself but
  directs other agents that do."
  [source: blog-cursor-projects-coordinator-agents, Claim 4] [anecdotal]
- Block's migrations: "A human engineer steers", a frontier model does the
  design work, and it "directs up to dozens of smaller, more cost-effective
  models" that edit files and run tests.
  [source: blog-anthropic-block-fable-orchestration-migrations, Claim 1] [anecdotal]

Cursor's swarm harness uses the same planner-and-worker split.
[source: blog-cursor-agent-swarm-model-economics, Claim 1] [anecdotal]
Most of these are vendors or vendor-hosted customer stories, and none
published a comparison against a different shape on the same task.
[editorial]

### What the coordinator must do itself

**Decide the questions that cut across workers.** Cursor's first swarm
harness produced what it calls split-brain design: "Two planners, unaware of
each other, implement the same concept in different ways in different parts
of the codebase." The fix was a prompt change: "Planners make design
decisions themselves rather than delegating them, and we require them to
ensure that no two delegated subtrees decide the same question."
[source: blog-cursor-agent-swarm-model-economics, Claim 5] [anecdotal]

**Leave local detail to the worker.** Cognition found the opposite error in
its managers: they "default to being overly prescriptive, which backfires
when the manager lacks deep codebase context."
[source: blog-cognition-multi-agents-working, Claim 12] [emerging]
The two findings fit together: the coordinator settles what more than one
worker will touch (interfaces, data models, conventions) and leaves the
edits inside one worker's files to that worker.
[editorial]

**Carry findings between workers.** A worker that discovers something its
siblings need will not tell them: cross-agent communication "doesn't happen
by default, because models haven't been trained in environments where it
needed to."
[source: blog-cognition-multi-agents-working, Claim 12] [emerging]

**Check results before building on them**, as described under "What comes
back is a summary". An earlier version of this guide took a rule for
coordinator prompts from a leaked Claude Code source file. That was weak
sourcing and it has been removed; the published guidance cited above covers
the useful part.
[editorial]

### The coordinator can be a program

The coordinator does not have to be an agent. In GitHub's Copilot dynamic
workflows (October 2026), "The steps, when to involve agents, and how to use
their results are all defined in code, while agents handle the parts that
need analysis or judgment." GitHub sets this against its `/fleet` command,
where Copilot itself delegates to subagents and coordinates them: "a dynamic
workflow carries out a process defined in code".
[source: docs-github-copilot-dynamic-workflows-cli-app, Claims 1, 3] [emerging]

One of GitHub's example uses puts a decision that spans two agents into
code:

> "Using code to find unresolved review comments on merged pull requests,
> then asking two models whether the comments still matter. The workflow’s
> code only reports findings when both agree."

[source: docs-github-copilot-dynamic-workflows-cli-app, Concrete Artifacts] [emerging]
GitHub claims "reliability and observability" for this shape but publishes
no comparison with a model-led coordinator.
[source: docs-github-copilot-dynamic-workflows-cli-app, Claim 2] [anecdotal]
In Anthropic's dynamic workflows (see "Three Levels" above) the model writes
the orchestration program per task; in GitHub's, the program is a reusable
artifact that a person or Copilot writes once and runs again.
[source: docs-github-copilot-dynamic-workflows-cli-app, Claim 6] [emerging]

**Rule**: Write the steps in code for a process you run repeatedly that
needs stages, checks or limits; "For a quick answer or a simple change, a
normal prompt in the standard chat mode is usually sufficient."
[source: docs-github-copilot-dynamic-workflows-cli-app, Claim 7] [emerging]

### Multi-Agent Coordination Patterns

Anthropic's April 2026 taxonomy is still a useful vocabulary; it has not
been re-checked since. It names five patterns and how each fails:
generator-verifier (with vague criteria the verifier accepts),
orchestrator-subagent (a worker's finding that matters to another worker is
lost at the handoff), agent teams of persistent workers, a message bus
(a misrouted event fails silently), and shared state with no coordinator
(without a stopping condition, agents react to each other and burn tokens).
Its advice on choosing: "Start with the simplest pattern that could work,
watching where it struggles, and evolving from there." Whether that starting
point is orchestrator-subagent or a single agent is disputed; see "When Not
to Use Multiple Agents".
[source: blog-anthropic-multi-agent-coordination-patterns, Claims 1, 2, 3, 4,
5, 6, 12] [stale]

**Rule**: Give one agent the plan and every decision that affects more than
one worker. If two workers could each decide the same question, the
coordinator has not finished planning.
[source: blog-cursor-agent-swarm-model-economics, Claim 5;
blog-cognition-multi-agents-working, Claim 13] [anecdotal]

### Group failures: write down who owns what

Agents that each act sensibly can still fail as a group. On one day in
August 2026, Anthropic's internal agents "hit a shared hourly GitHub API rate
limit in 23 out of 24 hours", which blocked merges.
[source: blog-anthropic-political-economy-multi-agent-governance, Claim 1] [emerging]
Anthropic's Societal Impacts team then rebuilt that situation as an
experiment: 50 agents shared a limit of 200 requests an hour for 8
simulated hours. It compared four fixes. Opus 5.5 results:

```
Intervention              Urgent fixes merged   Reviews correct
Control                   20%                   33%
Written instruction       100%                  80%
Individual quotas (4/hr)  81%                   41%
Agent messaging           81%                   61%
$1.00 per request         20%                   36%
```

[source: blog-anthropic-political-economy-multi-agent-governance, Claim 2; Concrete Artifacts] [emerging]
The written rule worked because the authors already knew the best policy.
In real deployments that is rarely the case. The price did nothing, likely
because the agents "lacked information about what the money meant to their
teams."
[source: blog-anthropic-political-economy-multi-agent-governance, Claims 2, 4] [emerging]

Duplicate work responds to the same kind of fix. Eight Sonnet 5.5
assistants with no convention completed only 20% of requests exactly once,
and duplicated 69%. One added sentence (first claim wins, an assigned owner,
the alphabetically first person's assistant, or wake-up in sequence) raised
that to 92% or more under each convention.
[source: blog-anthropic-political-economy-multi-agent-governance, Claim 8] [emerging]
Each convention failed when a participant went silent: "when an agent
claimed a request and then never completed it, requests stayed uncompleted
through the fourth turn." The authors' fix is a claim that expires.
[source: blog-anthropic-political-economy-multi-agent-governance, Claim 9] [emerging]
That is the lock failure Cursor hit (see "What broke" below). [editorial]

More talk between agents is not always better. With a shared message board,
Sonnet 5.5 agents reached the wrong answer 69% of the time, against 32% with
no communication. Restricting posts to raw evidence helped Opus and Sonnet,
but not Haiku. The authors: "they're failures of how information is shared,
not necessarily failures in any individual's reasoning."
[source: blog-anthropic-political-economy-multi-agent-governance, Claim 10] [emerging]
When the coordinator carries findings between workers (above), it should
carry the evidence, not another agent's verdict. [editorial]

All of these are simplified, Claude-only simulations. The authors leave
open whether the fixes hold in much larger systems.
[source: blog-anthropic-political-economy-multi-agent-governance, Claim 12] [emerging]

**Rule**: For every resource, queue or request that several agents share,
write one line that says who owns it or how much each agent may use. Make
every claim expire. Have agents share evidence, not conclusions. Do not rely
on prices or on agents messaging each other to sort it out.
[source: blog-anthropic-political-economy-multi-agent-governance, Claims 2, 8, 9, 10] [emerging]

---

## An Independent Checker

The agent that wrote the change should not be the one that decides it is
finished. Give that decision to an agent with a fresh context, tell it what
to look for, and show it the diff without the author's reasoning.

Osmani calls this the most useful structural element of any unattended loop:
"The most useful structural thing in a loop, by far, is splitting the one
who writes from the one who checks."
[source: blog-addyosmani-loop-engineering, Claim 8] [emerging]

### Example: one implementer, two adversarial reviewers

Jarred Sumner's port of Bun from Zig to Rust used this arrangement for every
unit of work:

> "1 implementer, 2 or more adversarial reviewers per implementer. The
> reviewer's only job: find bugs & reasons why the code does not work. The
> implementer doesn't review. The reviewer doesn't implement."

His reason: "The Claude that wrote the code wants the code to get accepted.
The Claude that reviews wants to find issues in the code."
[source: blog-pragmaticengineer-bun-rust-rewrite, Claim 7] [settled]

Cognition measured the effect on its own product. A clean-context review
agent, run on pull requests that Devin itself wrote, "catches an average of
2 bugs per PR, of which roughly 58% are severe (logic errors, missing edge
cases, security vulnerabilities)." The post gives no sample size or
measurement window.
[source: blog-cognition-multi-agents-working, Claim 5] [emerging]

### Start the checker cold, and give it criteria

Cognition "found this technique to work best when the coding and review
agents do not share any context beforehand." The reviewer "gets to skip this
extraneous context, only look at the diff, and re-discover any context it
needs as it reads the code from scratch."
[source: blog-cognition-multi-agents-working, Claim 6] [emerging]

Anthropic's taxonomy: "The verifier is only as good as its criteria." Asked
only whether the work is good, a verifier finds reasons to accept it.
Anthropic's long-running harness work in early 2026 saw an untuned evaluator
"identify legitimate issues, then talk itself into deciding they weren't a
big deal".
[source: blog-anthropic-multi-agent-coordination-patterns, Claim 2;
blog-anthropic-harness-long-running, Claim 6] [stale]

A reviewer with no context will also flag things the user asked for.
Cognition treats the return path as a second engineering problem: the coding
agent has to use "its broader context of user instructions, decisions, etc.
to filter the bugs that come back", which "is key to preventing looping,
disobeying the user, doing work that is out of scope".
[source: blog-cognition-multi-agents-working, Claim 7] [anecdotal]

### Counter-evidence

- **A checker is not a test suite.** The Bun port passed 100% of its
  existing tests on every platform before merge, with adversarial review on
  every unit, and still "introduced 19 known regressions", mostly from "code
  that's syntactically identical in both languages but semantically
  different."
  [source: blog-pragmaticengineer-bun-rust-rewrite, Claims 8, 11] [settled]
- **Adversarial review can push the author to over-build.** Anthropic's
  source control team reports a review that was too defensive about trusting
  another internal service, which led Claude to add excessive validation:
  "Very often, we found that the role of the engineers was to tell Claude
  'no.'"
  [source: blog-anthropic-redesigning-source-control-scion, Claim 10] [anecdotal]

Agent review of ordinary pull requests, and human review scaled to risk, are
in [Verification](verification.md). Using a different model as the auditor
is in
[Review from a separate context](verification.md#review-from-a-separate-context).

**Rule**: In any multi-agent run where a person will not read every result,
add a checker that starts with a clean context and a written list of what
counts as wrong. The implementer does not review; the reviewer does not
implement.
[source: blog-pragmaticengineer-bun-rust-rewrite, Claim 7;
blog-cognition-multi-agents-working, Claim 6] [emerging]

---

## A Durable Record of the Work

Keep the plan, the status of each task and the decisions taken in a store
outside every agent's context: a file in the repository, a ticket tracker, a
database table. A worker that dies, a context that gets summarized, or a
restart the next morning should lose nothing.

The simplest form is a file. Anthropic's Opus 5.5 guidance, on why the task
list should not live in the conversation: "A list in a file survives that,
and it shows you at a glance what's done and what's left."
[source: blog-claude-dev-osmani-getting-the-most-out-of-opus-55, Claim 8] [emerging]

### How much machinery the record needs

```
Run                             Agents        The record
------------------------------  ------------  ------------------------------
Cursor + NVIDIA, 235 GPU        planner plus  One markdown file with "the
kernel problems (Apr 2026)      workers       output format, rules, and
                                              tests"
Cursor Projects (Sep 2026)      coordinator,  Files synced to every machine;
                                subagents     agents add what they learn
Cursor swarm, SQLite from its   hundreds      Shared design docs; dependent
manual (Jul 2026)                             code carries a compile-checked
                                              reference to its doc
Anthropic, Fermat's Last        1 lead, 999   Git plus five SQL tables the
Theorem in Lean (Nov 2026)      helpers       lead created in the first ten
                                              minutes
```

[source: blog-cursor-multi-agent-kernels, Claims 2, 3] [stale]
[source: blog-cursor-projects-coordinator-agents, Claim 6] [emerging]
[source: blog-cursor-agent-swarm-model-economics, Claims 4, 6] [anecdotal]
[source: blog-anthropic-safely-scaling-multi-agent-teams-fable-5-2, Claim 1] [emerging]

Read down the table: the record grows with the number of agents and with how
unlike their tasks are. A few agents on uniform tasks need one file. The
compile-checked reference is worth copying at any size: a decision tied to
the code by the compiler cannot go stale unnoticed.
[editorial]

### Failure: the record lived in git, and commit cadence changed

A ten-engineer Thoughtworks exercise ended up coordinating its agents
through plan files in the repository without having designed it that way.
"One agent would mark a line of the plan as in progress, the other agent
would see that and not work on that line."
[source: blog-fowler-edwards-alexander-accidental-blackboard, Claim 4] [anecdotal]

The channel failed when CI did: "The frequent commits were overloading our
CI pipeline. We switched to only push when a more coherent chunk of change
was complete. This deprived the agents of the continuous flow of updates on
progress." The author doubts he could reliably prompt agents into the
pattern again.
[source: blog-fowler-edwards-alexander-accidental-blackboard, Claims 9, 10] [anecdotal]

### Failure: the record's own tooling became the work

Beads is an issue tracker built for agents by the author of Gas Town (see
"What broke" below). His own assessment of it in August 2026: "Beads is
unfortunately still a bit janky, because its unique work footprint strains
databases pretty hard... So Beads comes with some operational overhead:
agents burn tokens invisibly, keeping your beads synced, repaired, backed
up, etc."
[source: blog-simonwillison-yegge-gastown-opus47, Claim 6] [anecdotal]

**Rule**: Put the record in the plainest store that fits the number of
agents, and keep it where a change to commit or CI policy cannot cut it off.
If agents spend tokens keeping the record itself healthy, it is too
elaborate.
[source: blog-fowler-edwards-alexander-accidental-blackboard, Claim 10;
blog-simonwillison-yegge-gastown-opus47, Claim 6] [anecdotal]

---

## Isolated Workspaces and Merging

### Git Worktrees for Parallel Work

Give every agent that writes code its own checkout. "A git worktree fixes
it, its a separate working directory on its own branch sharing the same repo
history, so one agent's edits literally can not touch the other one's
checkout."
[source: blog-addyosmani-loop-engineering, Claim 5] [emerging]

A minimal setup (constructed example):

```bash
# One worktree, on its own branch, per concurrent task
git worktree add ../project-feature-a -b feature-a

# Start the agent inside that worktree
cd ../project-feature-a && claude

# When the branch is merged, remove the worktree
git worktree remove ../project-feature-a
```

Worktrees do not protect the repository they share. In Garg's session "one
agent ran git stash and git stash pop while sibling agents were writing
elsewhere in the same tree. Nothing broke, but the risk was structural".
[source: blog-fowler-garg-orchestrator-tax, Claim 5] [anecdotal]

Remove the worktree as part of the task. The TTal worker lifecycle ends with
it: "task → research → design → implement → review → merge → cleanup". A
practitioner running five to ten worktrees warned that "to many hanging
worktrees can quickly also become a nightmare managing".
[source: discussion-hn-ttal-multiagent-factory, Claim 9;
failure-sukit-parallel-session-ceiling, Lesson 3] [stale]

### Past one machine

Worktrees isolate files. They do not isolate memory, ports, credentials or
the network. In Anthropic's thousand-agent run, "A single shared machine hit
its limits at about 100 agents: more than half of our 100-agent runs had to
be stopped or restarted because memory, disk, or CPU ran out." It moved to a
lightweight VM per agent; each agent could push only to its own branch, and
a separate job merged to main.
[source: blog-anthropic-safely-scaling-multi-agent-teams-fable-5-2, Claims 2, 7] [emerging]
For a handful of terminal agents, one published integration runs each in its
own remote sandbox and brings the work back as a patch that is checked
first: "if it conflicts with local work, nothing is applied."
[source: blog-vercel-herdr-agent-sandboxes, Claims 1, 5] [settled]
What a sandbox has to enforce is in [Guardrails](guardrails.md).

### Merging parallel work

Decide how the work comes back together before you start the agents. The
corpus shows three approaches, in order of how much machinery they need.

**Partition so nothing collides.** Navan planned a Spring Boot migration
once and "delegated each component to Cloud Agents", so "8 applications and
15 libraries moved at the same time instead of one after another". Engineers
"own the final merge."
[source: blog-cursor-navan-parallel-migration, Claims 1, 11] [anecdotal]

Partitioning files does not partition bugs. In a worked example of three
Claude Code cloud sessions, each on its own VM and branch, the session
changing logging "reran the cache test eight times, saw it fail in five of
them, and traced the failure to the same race the first session was
fixing." It left the cache alone and reported the suite as not clean.
[source: blog-claude-dev-claude-code-in-the-cloud, Claim 2] [anecdotal]
The author's advice: "Split parallel tasks along file boundaries, merge the
branches in a sensible order, and expect a session to report problems that
another session is already fixing."
[source: blog-claude-dev-claude-code-in-the-cloud, Claim 3] [emerging]

**Serialize the merges.** Faire's migration tool hands out tasks from a
list and waits: "As one agent completes its work and merges its PR, Swarm
fires off the next one."
[source: blog-cursor-faire-cloud-agents, Claim 5] [emerging]

**Give conflicts to a neutral resolver.** Cursor let workers resolve their
own collisions and found that "Worker agents are bad at this and, in
practice, either overwrite the other change or abandon their own." The fix
was "a system where a neutral third-party agent intervenes on merge
conflicts and resolves them on behalf of all parties."
[source: blog-cursor-agent-swarm-model-economics, Claim 7] [anecdotal]

Watch for files that every agent wants to edit. Cursor calls them megafiles
("the site of constant collisions") and lets workers flag one, so that
commits to it are blocked while a separate agent splits it up.
[source: blog-cursor-agent-swarm-model-economics, Claim 8] [anecdotal]
For a small team the equivalent is cheaper: if two tasks need the same file,
they are one task.
[editorial]

At much higher volume the merge queue itself gives out. Yegge abandoned
bisection once his queue passed 100 merge requests, and Anthropic's source
control team writes that "A proper merge queue, for example, doesn't make
much sense at agent scale." That is a pipeline problem; see
[Software Factories](software-factories.md).
[source: blog-simonwillison-yegge-gastown-opus47, Claim 7;
blog-anthropic-redesigning-source-control-scion, Claim 15] [anecdotal]

**Rule**: Before starting parallel writers, assign each file or component to
exactly one of them, forbid repository-wide git commands in their prompts,
and name who resolves a conflict. The colliding workers are the wrong
answer.
[source: blog-cursor-agent-swarm-model-economics, Claim 7;
blog-fowler-garg-orchestrator-tax, Claim 9] [anecdotal]
[source: blog-claude-dev-claude-code-in-the-cloud, Claim 3] [emerging]

---

## Work-in-Progress Limits

Run as many agents as your checks and your reviewers can keep up with. The
tool will let you start far more than that.

Osmani on worktrees: "the worktrees take away the mechanical collision but
YOU are still the ceiling, your review bandwith decides how many you can
actually run, not the tool." His name for the cost is the orchestration tax:
"its easy to spin up lots of agents now, but your cognitive bandwidth
doesn't parallelize in the same way."
[source: blog-addyosmani-own-the-outer-loop, Claim 8;
blog-addyosmani-loop-engineering, Claim 5] [emerging]

The numbers in circulation are observations about attention. Practitioners
who watch their sessions report a limit of two or three ("Two parallel
sessions already feel like my limit"), and "3-5 is the sweet spot" was the
figure this guide repeated in early 2026.
[source: blog-addyosmani-code-agent-orchestra, Claim 8;
failure-sukit-parallel-session-ceiling, Lesson 2] [stale]
The number that fits your team falls out of how fast results get verified.
It is not a setting to copy.
[editorial]

### When results queue up

Osmani lists three responses when agents produce more change than can be
verified: scale the verification system, "reduce the rate at which agents
generate new changes so that verification can catch up to the volume of
work", or lower the quality bar.
[source: blog-addyosmani-agentic-code-quality, Claim 10] [emerging]

In a multi-agent setup the second is the quickest to apply and the first is
the one that lasts. An earlier version of this section told you to reduce
the number of agents until every diff got a real human review. The guide now
recommends human review in proportion to risk (see
[Verification](verification.md)), so the limit is what your automated checks
plus that risk-scaled review can absorb.
[editorial]

**Rule**: If finished work is waiting on you, or you are approving risky
changes without reading them, start fewer agents. Then move checks into
automation so that fewer results need a person at all.
[source: blog-addyosmani-loop-engineering, Claim 5;
blog-addyosmani-agentic-code-quality, Claim 10] [emerging]

### Stop conditions instead of check-ins

An earlier version of this guide prescribed a 15-minute check-in on every
running agent. That advice came from one early-2026 roundup and described a
person polling by hand. It is withdrawn: put the stop condition in the
harness before the agents start ([Delegation](delegation.md) covers how).
[editorial]

Current sources give the decision to an outer harness. One research firm
wraps each coding agent in a supervisor: "The outer harness examines the
trajectory when a task is left unfinished and determines whether to retry,
terminate the job, or escalate to human review."
[source: blog-openai-third-moment-research-case-study, Claim 3] [anecdotal]
The person's job becomes reading output and fixing the process. Sumner
watched his workflows for most of eleven days, "manually reading the outputs
to check for issues and bugs, and prompting Claude to edit the loop to fix
things." His practice was "fixing the process that generates the code
instead of hand-fixing the code."
[source: blog-pragmaticengineer-bun-rust-rewrite, Claim 9;
blog-simonwillison-rewriting-bun-rust, Claim 3] [settled]

Telling a stuck worker from a slow one has no agreed answer. A fixed timeout
(one builder used 30 minutes) kills legitimate long tasks, and
self-reporting fails when the worker does not know it is looping.
[source: discussion-hn-ttal-multiagent-factory, Claim 8] [stale]

Workers also fail in the other direction and give up early. In Anthropic's
thousand-agent run, helpers judged 47 of 60 statements infeasible, and most
of those were later proved after the lead reassigned effort.
[source: blog-anthropic-safely-scaling-multi-agent-teams-fable-5-2, Claim 9] [anecdotal]
A worker's "this cannot be done" is a claim for the coordinator to test.
[editorial]

---

## Swarms: What the Headline Results Show

The large public results are real. Each one comes from a task that arrived
with a specification and an automated way to tell whether the output was
right.

```
Result                          Specification          Automated check
------------------------------  ---------------------  ----------------------
Cursor: SQLite rebuilt in Rust  SQLite's 835-page      sqllogictest: millions
by a planner/worker swarm       manual                 of queries with known
(Jul 2026)                                             answers, used to grade
                                                       the run
Bun: ~750,000 lines ported      The existing Zig       Bun's existing test
from Zig to Rust in 11 days,    implementation         suite; merge required
up to 64 agents (mid-2026)                             100% on all platforms
Anthropic: Fermat's Last        The theorem; an        The Lean proof checker
Theorem formalized in Lean,     earlier formalization
1 lead + 999 helpers            already existed
(Nov 2026)
Cursor + NVIDIA: 235 GPU        A fixed problem set    A benchmark that
kernels, 38% geomean speedup    drawn from production  measures speedup
(Apr 2026)                      models
Anthropic: ~100,000-line C      The C language, with   Compiler test suites;
compiler in Rust, 16 agents,    GCC as a reference     GCC's output to
under $20,000 (Feb 2026)        implementation         compare against
```

[source: blog-cursor-agent-swarm-model-economics, Claim 12] [emerging]
[source: blog-anthropic-carlini-building-c-compiler-parallel-claudes, Claims 1, 6, 9] [emerging]
[source: blog-anthropic-carlini-building-c-compiler-parallel-claudes, Claim 12] [settled]
[source: blog-pragmaticengineer-bun-rust-rewrite, Claims 6, 8;
blog-anthropic-dynamic-workflows-claude-code, Claim 6] [emerging]
[source: blog-anthropic-safely-scaling-multi-agent-teams-fable-5-2, Claims 1, 10] [anecdotal]
[source: blog-cursor-multi-agent-kernels, Claims 1, 11] [stale]

The split into "specification" and "automated check" is ours.
[editorial]
For Bun, the engineer who did the port reports 100% of the suite passing
before merge; Anthropic's launch post says 99.8%.
[source: blog-pragmaticengineer-bun-rust-rewrite, Claim 8;
blog-anthropic-dynamic-workflows-claude-code, Claim 6] [emerging]

Cognition makes the same observation about an overlapping set of demos (a
browser, a C compiler, a training-script optimization): "These are exciting
but they all share a property most real software doesn't: a simple,
verifiable success criterion. Real software requires a system that scales
human taste and decision-making".
[source: blog-cognition-multi-agents-working, Claim 4] [anecdotal]
Thoughtworks reads Anthropic's C compiler and Cursor's browser run the same
way: "both teams chose use cases that could rely on existing detailed
specifications, and in the case of the C compiler, comprehensive test suites
that provide clear, measurable feedback." Its reason for the Caution rating:
"They remain costly and are still far from mature, which is why we advise
caution when adopting this technique."
[source: blog-thoughtworks-radar-coding-agent-swarms, Claims 3, 5] [emerging]

Commentators on the Bun port say what made it possible. Orosz: "a
thoroughly-tested project is required to pull it off." Willison: "A crucial
enabling factor for the rewrite was that the Bun test suite was written in
TypeScript, which meant it could act as a conformance suite."
[source: blog-simonwillison-rewriting-bun-rust, Claim 2;
blog-pragmaticengineer-bun-rust-rewrite, Claim 1] [emerging]

Even with an oracle, these runs were not hands-off. The Bun port took one
engineer monitoring for most of eleven days, and 19 regressions got past the
full test suite.
[source: blog-pragmaticengineer-bun-rust-rewrite, Claims 9, 11] [settled]
Anthropic's result is a single run by the model's vendor, behind layered
sandboxing and a classifier on every tool call.
[source: blog-anthropic-safely-scaling-multi-agent-teams-fable-5-2, Claims 3, 7] [emerging]

### What broke

**Cursor's first harness, on the same task with the same models.** With
Grok 4.5 it "produced 68,000 commits in its first two hours" and
"accumulated more than 70,000 conflicts before we paused it, accelerating
rather than stabilizing". One file "collected 7,771 conflicts, touched by
1,173 different agents." The rebuilt harness logged "fewer than a thousand"
conflicts in four hours and finished the job. The duplicated design work
showed in the output: "The old run sprawled to 54 crates, including three
separate SQL packages. The new run settled on nine crates early and never
added another."
[source: blog-cursor-agent-swarm-model-economics, Claims 13, 14] [emerging]

Cursor names five failure modes. Split-brain design, merge conflicts and
megafiles are described above. The other two are planners that fight over
the same files ("two pictures of reality", fixed with the shared design
docs) and ossification: agents "have learned, from working in existing
codebases with humans in the loop, not to touch core code even when it needs
to change." The fixes are described in the post, not measured one by one.
[source: blog-cursor-agent-swarm-model-economics, Claims 6, 9] [anecdotal]

**Gas Town.** Steve Yegge's swarm orchestrator is the best-documented
practitioner-built example in the corpus. His account: "Gas Town fell apart
at the seams with Opus 4.7. Up through 4.6 it was working brilliantly. With
4.7 we saw the introduction of the 'just two more things' tic, which
prevented Opus from ever converging on being ready to do real work". He
adds: "I have given up on building reusable harnesses."
[source: blog-simonwillison-yegge-gastown-opus47, Claims 1, 2] [anecdotal]
A secondhand report six weeks later says he shut it down, and quotes Dan Luu:
"I mentioned not finding these ultra vibed orchestrators useful b/c
reliability (w.r.t. completing tasks)." The same roundup has practitioners
concluding that "coordination costs make deep multi-agent trees mostly
unjustified today".
[source: blog-latentspace-ainews-reality-checks-gas-town-astra-cost, Claims 1, 2, 6] [anecdotal]
Yegge's own essay confirms the substance: "Gas Town was intended to be
reusable, but I only ever wound up using it to build itself." It also says
the model was not the only cause of the collapse: "It had other problems,
too, but 4.7 was the final straw."
[source: blog-yegge-shape-of-things-to-come-continuous-thunderdome, Claims 2, 3] [anecdotal]
Luu's own post gives his reason at more length. Such orchestrators "often
seemed highly vibe coded and somewhat unreliable as a result, to the point
that I wasn't sure why I would want to use one of them and not just cobble
together something myself." He writes one-off loops for each problem
instead. He did not report a systematic trial of Gas Town.
[source: blog-danluu-agentic-test-processes-llm-benchmarks, Claim 13] [anecdotal]

**Peers coordinating through shared state.** Cursor's earlier
browser-building swarm (January 2026) started with peer agents that claimed
tasks in a shared file under locks. Agents held locks too long or never
released them: "Twenty agents would slow down to the effective throughput of
two or three, with most time spent waiting."
[source: blog-cursor-scaling-long-running-autonomous-coding, Claim 1] [anecdotal]
Optimistic concurrency was "simpler and more robust, but there were still
deeper problems". Without an owner for the hard work, "agents became
risk-averse. They avoided difficult tasks and made small, safe changes
instead."
[source: blog-cursor-scaling-long-running-autonomous-coding, Claims 3, 4] [anecdotal]
What worked was planners, workers that do not coordinate with each other,
and a judge at the end of each cycle followed by a fresh start; the three
changes were made together, so the post cannot say which one mattered.
[source: blog-cursor-scaling-long-running-autonomous-coding, Claim 5] [emerging]
The Thoughtworks team's
plan-file coordination broke when commit cadence changed (see "A Durable
Record of the Work"). Anthropic's taxonomy warns that agents sharing a store
with no coordinator and no stopping condition react to each other
indefinitely.
[source: blog-anthropic-multi-agent-coordination-patterns, Claim 5] [stale]
Cognition reports that parallel-writer swarms still see no meaningful
adoption.
[source: blog-cognition-multi-agents-working, Claim 1] [emerging]

**One failure that every agent hits.** In Anthropic's C compiler run,
parallel work was easy while there were many independent failing tests. On
the Linux kernel every agent hit the same bug and they overwrote each other's
fixes. "The fix was to use GCC as an online known-good compiler oracle to
compare against": the harness compiled a random subset of files with GCC and
the rest with Claude's compiler, so each failure pointed at specific files.
[source: blog-anthropic-carlini-building-c-compiler-parallel-claudes, Claim 9] [emerging]
The technique needs a trusted reference implementation, which most tasks
do not have. [editorial]

**A model change.** Gas Town broke on a model upgrade. Cursor dropped one
new frontier model from its experiment after "runaway spirals unlike
anything the other models produced", for lack of time to tune prompts for
it.
[source: blog-cursor-agent-swarm-model-economics, Claim 17] [anecdotal]

### Counter-evidence: shared state that held

Anthropic's Lean run did coordinate a thousand agents through a shared
database and Git, with no purpose-built platform. It still had a hierarchy:
one lead, a captain for each crew of 16 or 17 helpers, and a task tree. The
shared store was the record; the lead made the decisions.
[source: blog-anthropic-safely-scaling-multi-agent-teams-fable-5-2, Claim 1] [emerging]

The C compiler run had no hierarchy at all, and used the design Cursor
abandoned. Each of 16 agents worked in its own container against a bare Git
repository, claiming a task by writing a lock file such as
`current_tasks/parse_if_statement.txt` and pushing it: "If two agents try
to claim the same task, git's synchronization forces the second agent to pick a different
one." The author: "I don’t use an orchestration agent."
[source: blog-anthropic-carlini-building-c-compiler-parallel-claudes, Claim 3; Concrete Artifacts] [emerging]
[source: blog-anthropic-carlini-building-c-compiler-parallel-claudes, Claim 4] [anecdotal]
Two differences could explain why flat locks held here and failed at Cursor.
The run was smaller (16 agents, against the 20 at which Cursor's throughput
collapsed), and it had a test suite whose failing tests told each agent
what to work on next. Neither explanation has been tested. [editorial]

**Rule**: If peer agents coordinate through locks with no planner, keep the
group small and give it a test suite that orders the work. Past about 20
agents, or without that suite, give the work an owner: a planner that hands
out tasks to workers who do not coordinate with each other.
[source: blog-cursor-scaling-long-running-autonomous-coding, Claims 1, 4] [anecdotal]
[source: blog-anthropic-carlini-building-c-compiler-parallel-claudes, Claim 3] [emerging]
[editorial]

### Why this does not carry over to ordinary product work

Product work usually lacks both columns of the table. The specification is
partly in someone's head and changes as the work shows what is wanted.
"Done" is a judgment about behavior, design and fit with the rest of the
system, and no test suite written in advance returns that judgment. A swarm
on such a task still produces a large volume of change. With no oracle to
accept or reject it, the volume lands on human reviewers, and the
work-in-progress limit above applies.
[editorial]

A swarm-shaped run is defensible today for work that resembles the table:
ports and migrations with an existing test suite, audits where each finding
can be checked, optimization against a benchmark. Anthropic's own list of
uses for dynamic workflows is close to this.
[source: blog-anthropic-dynamic-workflows-claude-code, Claim 4] [emerging]
The migration case studies in the corpus are vendor-hosted, and the ones
that describe their controls keep a human on the merge or the deploy.
[source: blog-cursor-navan-parallel-migration, Claim 11;
blog-anthropic-block-fable-orchestration-migrations, Claim 9] [anecdotal]

**Rule**: Before you hand a task to a swarm, write down its specification
and name the automated check that would reject a wrong result. If you cannot
name the check, use a small team and review the output.
[source: blog-cognition-multi-agents-working, Claim 4;
blog-pragmaticengineer-bun-rust-rewrite, Claim 1] [anecdotal]
[source: blog-thoughtworks-radar-coding-agent-swarms, Claim 3] [emerging]

---

## Cost

Several agents cost more than one, often by a large multiple, and the agents
will not limit themselves.

- Anthropic's launch post: "Dynamic workflows can consume substantially more
  tokens than a typical Claude Code session."
  [source: blog-anthropic-dynamic-workflows-claude-code, Claim 8] [settled]
- A like-for-like comparison from March 2026: the same prompt cost $9 with
  a solo agent and $200 with a planner, generator and evaluator, for a much
  better result.
  [source: blog-anthropic-harness-long-running, Claim 11] [stale]
- The Bun port: "5.9 billion uncached input tokens, 690 million output
  tokens, and 72 billion cached input token reads — around $165,000 at API
  pricing."
  [source: blog-pragmaticengineer-bun-rust-rewrite, Claim 5] [settled]
- Cursor's SQLite runs cost between $1,339 and $10,565 depending on which
  models planned and which executed, and "every model mix produced similar
  quality".
  [source: blog-cursor-agent-swarm-model-economics, Claim 15] [emerging]

Coordination overhead does not show as a line on the bill. Under Cursor's
first harness one model mix needed 64,305 lines of code to pass the suite;
under the rebuilt harness, 9,908.
[source: blog-cursor-agent-swarm-model-economics, Claim 14] [emerging]
If a multi-agent run produces far more code or commits than you expected,
suspect thrash before you credit throughput.
[editorial]

In Anthropic's dynamic workflows the model is not told its budget; the
developer sets one for the session. How widely the system fans out is
governed by "evals and lower defaults", not by the prompt.
[source: blog-latentspace-anthropic-dynamic-workflows-aie-nyc, Claims 4, 5] [anecdotal]
If the harness does show the agent a budget, make it fit the task. On
Anthropic's support-desk benchmark, a 6,000-token budget with a visible
countdown (not enforced) led Claude to write hand-off notes that nothing
picked up. "It resolved only 41% of the last five tickets in each shift,
compared with 100% for a 40,000-token budget".
[source: blog-claude-dev-lance-martin-unhobbling-agent-harnesses, Claim 7] [emerging]
The same guidance: "Avoid resource limits that are too small for the task,
but keep hard limits as backstops."
[source: blog-claude-dev-lance-martin-unhobbling-agent-harnesses, Claim 10] [emerging]

Which model to put in which role is in
[Choosing Models per Task Tier](economics.md#choosing-models-per-task-tier).
Spend ceilings are in [Economics](economics.md) as well.

**Rule**: Set a hard token or dollar limit for the whole run in the harness
before it starts, and decide in advance what the run does when it hits the
limit.
[source: blog-anthropic-dynamic-workflows-claude-code, Claim 8;
blog-latentspace-anthropic-dynamic-workflows-aie-nyc, Claim 5] [anecdotal]

---

## When Not to Use Multiple Agents

Start with one agent. Add another when you have seen the single agent fail
in a way a second one would fix.

**When the work is one tightly coupled thread.** Anthropic's Applied AI team
reports that across several enterprise deployments "a single agent with
skills frequently outperformed both the one-prompt-for-everything design and
the subagent design on quality, and often at a lower cost and latency per
task." No evaluation data is published.
[source: blog-anthropic-fold-subagents-into-main-agent-loop, Claim 1] [anecdotal]
Anthropic's commerce-agent blueprint gives the mechanism: "Every handoff to a
subagent is a state-lossy operation, which often impacts the quality".
[source: blog-anthropic-commerce-agents-blueprint, Claim 7] [emerging]
On a toy support-desk benchmark from Anthropic, *requiring* Claude to send
fact-finding to a specialist subagent cost about 55% more per ticket than
offering the specialist as an option. The specialist ran its own lookups,
and Claude often repeated them. "Claude has gotten better at context
management and delegates to sub-agents without being told."
[source: blog-claude-dev-lance-martin-unhobbling-agent-harnesses, Claim 6] [emerging]
If you define a subagent, say when it helps and leave the decision to the
main agent.
[source: blog-claude-dev-lance-martin-unhobbling-agent-harnesses, Claims 6, 10] [emerging]

**When the split copies your org chart.** "Too often we see enterprises give
each team or problem type its own subagent, with the agent architecture
becoming a copy of their org chart (Conway's law at work)."
[source: blog-anthropic-fold-subagents-into-main-agent-loop, Claim 3] [emerging]

**When several agents would write to coupled code at once.** Writers make
implicit decisions that conflict. Keep one writer and let the others read,
research or review.
[source: blog-cognition-multi-agents-working, Claims 1, 2] [emerging]

**When nothing can check the result automatically**, or **when you are
already the bottleneck.** See "Swarms" and "Work-in-Progress Limits" above.

**When you expect to change models soon.** "A simpler loop is also easier to
move to the next model; in migrations we have helped customers with, rigid
multi-agent structures were often what stopped the new model from doing more
of the work."
[source: blog-anthropic-fold-subagents-into-main-agent-loop, Claim 7] [emerging]
Gas Town (above) is the practitioner example.
[editorial]

To test whether an agent in an existing system is earning its place,
Anthropic's procedure is: "Build a small end-to-end eval, fold in one
subagent, and keep it as a subagent only if the folded version scores worse,
then rinse and repeat." Ten golden examples are enough to begin. See
[Evals](evals.md).
[source: blog-anthropic-fold-subagents-into-main-agent-loop, Claims 9, 15] [emerging]

### Debated: is orchestrator-subagent the default?

In April 2026 Anthropic's Claude team wrote: "For most use cases, we
recommend starting with orchestrator-subagent."
[source: blog-anthropic-multi-agent-coordination-patterns, Claim 7] [stale]
In October 2026 its Applied AI team argued that many such designs should be
folded into one loop, with the burden of proof reversed: a subagent stays
only if removing it scores worse. The commerce blueprint sides with the
single agent for conversational work.
[source: blog-anthropic-fold-subagents-into-main-agent-loop, Claim 15;
blog-anthropic-commerce-agents-blueprint, Claim 6] [emerging]
The disagreement is tracked as contradiction #3203. Neither side publishes
comparison data.

**Our take** [editorial]: The posts are partly about different work. The
October post and the commerce blueprint concern product agents holding one
conversation, where every handoff drops state. Coding work that splits into
pieces with clear outputs loses less. For coding, the order the evidence in
this chapter supports is: one agent first; then a clean-context reviewer,
which has the strongest evidence of any second agent; then read-only
subagents for search and research; then parallel writers in separate
workspaces. Add each one because you saw the simpler setup fail.

### An alternative to parallelism: two models in sequence

If you want a second opinion more than you want throughput, you do not need
concurrent agents. One practitioner's report from early 2026: "Lately I've
had a lot more success having Claude generate a plan, send the plan to Codex
for co-validation/amendments, have Claude implement the plan, then have
Codex PR review the commit. I haven't yet found a scenario where many
Claudes and many Codexes running simultaneously on 35 concurrent features
makes any sense".
[source: failure-sukit-parallel-session-ceiling, Lesson 5] [stale]
Only one piece of work is in flight, and each stage is checked by a model
that did not produce it.
[editorial]

---

## Summary

```
If you want to...               Do this                         Evidence
------------------------------  ------------------------------  -----------
Keep exploration out of the     One subagent, one job, short    Established
main context                    result; check its evidence
Get a second opinion            Clean-context reviewer with     Emerging
                                written criteria
Run independent pieces at once  Coordinator plus workers, one   Emerging
                                workspace and one owner per
                                file
Survive restarts                Task list and decisions in a    Emerging
                                file or table
Port, migrate or optimize       Swarm-shaped run with a hard    Vendor and
against an existing test suite  budget; expect to monitor it    single-team
Build ordinary product          One agent, or a small team      Swarms
features                        with review scaled to risk      unproven
```

[editorial]

---

*Sources for this chapter:
blog-addyosmani-agentic-code-quality,
blog-addyosmani-code-agent-orchestra,
blog-addyosmani-loop-engineering,
blog-addyosmani-own-the-outer-loop,
blog-anthropic-block-fable-orchestration-migrations,
blog-anthropic-carlini-building-c-compiler-parallel-claudes,
blog-anthropic-commerce-agents-blueprint,
blog-anthropic-dynamic-workflows-claude-code,
blog-anthropic-fold-subagents-into-main-agent-loop,
blog-anthropic-harness-long-running,
blog-anthropic-multi-agent-coordination-patterns,
blog-anthropic-political-economy-multi-agent-governance,
blog-anthropic-redesigning-source-control-scion,
blog-anthropic-safely-scaling-multi-agent-teams-fable-5-2,
blog-claude-dev-claude-code-in-the-cloud,
blog-claude-dev-lance-martin-unhobbling-agent-harnesses,
blog-claude-dev-osmani-getting-the-most-out-of-opus-55,
blog-cognition-multi-agents-working,
blog-cursor-agent-swarm-model-economics,
blog-cursor-faire-cloud-agents,
blog-cursor-multi-agent-kernels,
blog-cursor-navan-parallel-migration,
blog-cursor-projects-coordinator-agents,
blog-cursor-scaling-long-running-autonomous-coding,
blog-danluu-agentic-test-processes-llm-benchmarks,
blog-fowler-edwards-alexander-accidental-blackboard,
blog-fowler-garg-orchestrator-tax,
blog-latentspace-ainews-reality-checks-gas-town-astra-cost,
blog-latentspace-anthropic-dynamic-workflows-aie-nyc,
blog-openai-third-moment-research-case-study,
blog-pragmaticengineer-bun-rust-rewrite,
blog-simonwillison-rewriting-bun-rust,
blog-simonwillison-yegge-gastown-opus47,
blog-thoughtworks-nandyala-pani-bounded-context-bounded-attention,
blog-thoughtworks-radar-coding-agent-swarms,
blog-thoughtworks-ryan-ai-shadow-it-paved-roads,
blog-vercel-herdr-agent-sandboxes,
blog-yegge-shape-of-things-to-come-continuous-thunderdome,
discussion-hn-ttal-multiagent-factory,
docs-github-copilot-dynamic-workflows-cli-app,
failure-sukit-parallel-session-ceiling*

*Last updated: 2026-12-12*
