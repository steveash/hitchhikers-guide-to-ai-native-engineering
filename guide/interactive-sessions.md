# Interactive Sessions

> An attended session is one agent, one task, and you directing each turn.
> This chapter covers how to open one, how to run the loop, when to throw
> the context away, what to carry into the next session, how to close, and
> when to stop attending and hand the work off.

This is the first rung of the
[autonomy ladder](principles.md#the-autonomy-ladder) and the baseline the
other rungs are built from: "Every prompt you send starts a manual loop with
you directing each turn. Claude gathers context, takes action, checks its
work, repeats if needed, and responds."
[source: blog-anthropic-getting-started-with-loops, Claim 2] [settled]

Most examples here come from Claude Code because most of the sources do.
The moves are described in plain terms; the command names for them are in
[Claude Code notes](ref-claude-code.md). Work you walk away from is covered
in [Delegation](delegation.md).

---

## Opening a Session

### One task, one session

Anthropic's Claude Code team: "Our general rule of thumb is when you start
a new task, you should also start a new session." The exception is a
related task that still needs the context, such as writing the
documentation for a feature you just implemented.
[source: blog-anthropic-session-management-1m-context, Claim 3] [stale]

A run of near-identical tasks can be another exception. Simon Willison edited
a month of short videos with coding agents: "I didn’t use a single prompt for
this. Instead, I had a long running conversation that I used to edit multiple
videos over the course of the month." His feedback on early edits carried
forward, and later prompts shrank to "edit day 23".
[source: blog-simonwillison-datasette-advent-calendar-retrospective, Claims 4, 5] [anecdotal]
He does not say whether compaction lost any of that feedback. For a related
workflow in the same project, turning recordings into annotated transcript
pages, he had Claude Code extract the pattern into a skill.
[source: blog-simonwillison-datasette-advent-calendar-retrospective, Claim 6] [anecdotal]
If you keep one session for a series, have the agent write your corrections
into a skill once they stop changing. [editorial]

### State the task before the first tool call

The agent starts with your instruction files and whatever it reads. It does
not know what you intend this session. Give it, in the first prompt:

1. What done looks like, and how you will check it
2. What must not change
3. Which files to read first

[editorial]

These are the parts of a task spec from
[Principles](principles.md#specification-quality-is-the-new-leverage-point),
sized for one session.

pytest-test-categories makes the opening step a written artifact. Its
instruction file requires an issue before any implementation:

```markdown
**CRITICAL: All agents working on this repository MUST follow these requirements:**

1. **GitHub Issue Required**: Create a GitHub issue for ALL work before
   starting implementation
   - Use descriptive titles and comprehensive descriptions
   - Add appropriate labels (bug, enhancement, documentation, etc.)
   - Reference related issues if applicable
```
[source: practitioner-mikelane-pytest-test-categories] [anecdotal]

The issue becomes the session's anchor. When the agent drifts, point it
back to the issue.
[editorial]

### For large work, have the agent interview you first

Matt Pocock's `grill-me` skill is "really just telling the agent to
interview you relentlessly about the topic."
[source: blog-pragmaticengineer-orosz-pocock-ai-skills, Claim 2] [anecdotal]
What it surfaces is scope: "do this. This is in scope. This is not in
scope. Here's what I think is important."
[source: blog-pragmaticengineer-orosz-pocock-ai-skills, Claim 3] [anecdotal]
He does not use it for everything: "Is it a small enough thing that I can
align afterwards? Then don't use grill me. Does it fit into a single
session? Then use grill me." For work that spans several sessions he uses
a separate planning skill.
[source: blog-pragmaticengineer-orosz-pocock-ai-skills, Claim 5] [anecdotal]

### When the spec starts as someone else's notes, sort before drafting

Asked to draft from incomplete notes, a model fills the holes with plausible
rules. In Himanshu Sharma's example the notes confirmed a CSV export, a date
filter and access to authorized records, and said nothing about duplicates.
The draft added "remove duplicate records" and so "invented a business
rule". Sharma names the failure: "I think of these as confident gaps: places
where the output sounds certain because the model quietly filled a hole the
team never looked at."
[source: blog-thoughtworks-sharma-dont-ask-ai-write-user-story-yet, Claim 2] [anecdotal]

Sharma's first prompt asks for piles, not a draft:

```
Review these notes using only the evidence supplied. Separate confirmed requirements, assumptions and unknowns. For each missing decision, explain its consequence and suggest a question for the relevant stakeholder. Keep optional enhancements separate. Do not invent business rules or write final acceptance criteria.
```
*Himanshu Sharma, Thoughtworks.*
[source: blog-thoughtworks-sharma-dont-ask-ai-write-user-story-yet, Concrete Artifacts] [anecdotal]

The model's labels need a check: "It may label an assumption as “confirmed”,
so ask it to quote the source line for every confirmed item." Once the
stakeholders have settled the open items, "Only then ask AI to draft
acceptance criteria, and draft them from that record."
[source: blog-thoughtworks-sharma-dont-ask-ai-write-user-story-yet, Claims 4, 9] [emerging]
The examples are illustrative, and the post reports no measure of how often
models follow the quote requirement. Sharma suggests trying the method on one
upcoming requirement and noting which questions were useful, which were
noise, and how long review took.
[source: blog-thoughtworks-sharma-dont-ask-ai-write-user-story-yet, Claim 8] [anecdotal]

**Rule**: When an agent turns other people's notes into a spec, have it
separate confirmed, assumed and unknown items first, with a quoted source
line for each confirmed one, and draft only from decisions a person has
confirmed. (One practitioner's method, shown on illustrative examples; trial
it on one requirement before adopting it.)
[source: blog-thoughtworks-sharma-dont-ask-ai-write-user-story-yet, Claims 4, 8, 9] [anecdotal]

### Carrying prior research into the session

When you first explored the problem in another tool (a chat app on your
phone, a browser scratchpad), the coding agent starts with none of it.
Willison's handoff when porting LiteParse to the browser used two files:

> "I forked the original repo on GitHub, cloned a local copy, started
> a new `web` branch and pasted that last reply from Claude into a new
> file called notes.md. Then I told Claude Code: `Get this working as
> a web app. index.html, when loaded, should render an app that lets
> users open a PDF in their browser and select OCR or non-OCR mode and
> have this run. Read notes.md for initial research on this problem,
> then write out plan.md with your detailed implementation plan`"
> [source: blog-simonwillison-liteparse-browser, Claim 5] [anecdotal]

The plan file then outlives the session's context
([Context Engineering](context.md) covers specs and plans as compressed
context).

**Rule**: When the coding agent is the second tool to see your problem, put
the first tool's output in a file, and have the agent read it and write a
plan before it touches code.
[source: blog-simonwillison-liteparse-browser, Claim 5] [anecdotal]

---

## The Loop

One human and one agent on one task, in four steps:

```
1. Explore  — the agent reads code and explains what it finds
2. Plan     — the agent proposes an approach; you approve or redirect
3. Execute  — the agent writes code
4. Verify   — the checks run; you review the diff
```
[editorial]

A constructed example, not a transcript:

```
You:    "Read src/auth/rate_limiter.py and explain how the sliding
         window works."
You:    "I need per-IP limits alongside the per-user limits. Propose a
         plan. Do not write code yet."
You:    "Plan is right, but leave the database schema alone and use the
         existing redis store. Go."
You:    "Run the tests."
```

### Spend your attention at the plan step

A wrong plan produces a large diff you have to reject. Dex Horthy's advice
is to "Find out where an hour spent in planning could save four hours'
worth of implementation."
[source: blog-pragmaticengineer-orosz-horthy-context-engineering, Claim 12] [anecdotal]
In his own workflow the human reviews the design document and the
architecture, "because Dex finds models to be weak on this."
[source: blog-pragmaticengineer-orosz-horthy-context-engineering, Claim 6] [anecdotal]

### Give the agent checks it can run

The verify step is faster when the agent can do most of it. The Claude Code
team's advice is to turn the checks you repeat by hand into something the
agent can call, and to make them measurable: "The more quantitative the
checks are, the easier it is for Claude to self-verify."
[source: blog-anthropic-getting-started-with-loops, Claims 2, 10] [emerging]
[Verification](verification.md) covers what to check.

### Long turns cost your focus (one practitioner's hypothesis)

Kent Beck argues that tools are moving toward longer autonomous turns and
that the human's flow pays for it: "We’re currently trying to get the genie
to do more work even at the expense of longer turns." He lists the
thresholds he has in mind, without citing a source for them:

```
0.1 seconds of delay is instantaneous
1 second makes it easy to stay on task
10 seconds makes it easy to lose your train of thought
1 minute & you’re doom scrolling
```
[source: blog-kentbeck-human-need-flow, Claims 1, 2] [anecdotal]

He proposes tracking the distribution of turn lengths, not the mean ("Don’t
tell me about average turn length! Not without telling me about the
distribution of turn lengths, anyway."), and judging the agent's questions
too: "We aren’t allowed to make turn length shorter by asking dumber
questions." His suggested first experiment is one line in the prompt:
"Never take a turn longer than X. If you exceed X, stop, discard any partial
work, and ask me for help." He reports no results from it.
[source: blog-kentbeck-human-need-flow, Claims 5, 6, 8] [anecdotal]
Whether a model can time itself and stop reliably is untested; a limit
enforced by the harness is more likely to hold. [editorial]

**Rule**: If long turns are breaking your concentration during attended
work, try a turn-length cap and look at the slowest turns rather than the
average. Treat it as an experiment: the idea is one practitioner's and has
not been measured.
[source: blog-kentbeck-human-need-flow, Claims 5, 8] [anecdotal]

### For a bug you can observe but not yet explain, evidence before code

For bugs, Cindy Sridharan reverses the explore step: "having an agent start
an investigation by first reading the code is an anti-pattern." The agent
"should first collect all available evidence about the bug, and only then
formulate the hypotheses from the code that might best explain what’s being
observed."
[source: blog-fowler-fragments-2026-10-21, Claims 2, 3] [anecdotal]

Sridharan's method, as Martin Fowler summarizes it:

```
1. Find the signals among the facts, using a control: a behavior of the
   system without the bug (requests that don't trigger it, another build,
   or the same build in another environment).
2. Rank hypotheses against signals in a table. A signal that few
   hypotheses explain is the most valuable.
3. Validate each promising hypothesis against every fact. Each fact is a
   constraint; one contradicting fact rules the hypothesis out.
```
*Reconstructed from Fowler's summary; no transcript or table is published.*
[source: blog-fowler-fragments-2026-10-21, Claims 4, 5, 6, 7, Concrete Artifacts] [anecdotal]

The agent did not take the first step unprompted: "It didn’t set up a
control in the “latency bug” until I asked it to". Sridharan's own part was
"picking a control, choosing a constraint, and rejecting a hypothesis that
hadn’t been validated."
[source: blog-fowler-fragments-2026-10-21, Claims 8, 12] [anecdotal]
The evidence is three of Sridharan's own bug hunts, reported second-hand; the
primary article could not be read for the source note.
[source: blog-fowler-fragments-2026-10-21, Source Context] [anecdotal]

**Rule**: When a bug shows up at runtime and you have no failing test for
it yet, tell the agent to list the evidence and set up a control before it
reads source, and reject any diagnosis that a known fact contradicts. (One
engineer's three bug hunts; the runtime-bug condition is ours, and the
method is untested on bugs that already have a failing test.)
[source: blog-fowler-fragments-2026-10-21, Claims 2, 4, 12] [anecdotal]

### Each turn is a branch

After any turn you have five moves, and continuing is only one of them.

| Situation | Move | What it does |
|-----------|------|--------------|
| Same task, context still relevant | Continue | Keeps the context that is still doing work |
| The agent went down a wrong path | Rewind to an earlier message | Keeps the file reads, drops the failed attempt |
| Mid-task, context full of stale exploration | Compact, with a hint | The agent summarizes the history; the hint says what to keep |
| A new task | Clear | You write down what carries forward and start clean |
| The next step produces output you only need the conclusion of | Subagent | The intermediate output stays in the child's context |

[source: blog-anthropic-session-management-1m-context, Claims 2, 7] [stale]

Rewinding is the one people skip. The example from the same post: "Claude
reads five files, tries an approach, and it doesn't work. Your instinct may
be to type 'that didn't work, try X instead.' But the better move may be to
rewind to just after the file reads, and re-prompt with what you learned.
'Don't use approach A, the foo module doesn't expose that—go straight to
B.'"
[source: blog-anthropic-session-management-1m-context, Claim 4] [stale]
Correcting in place leaves the failed attempt in context, and Horthy argues
the argument itself becomes the pattern: "Model makes a mistake → user
'yells' → model keeps making mistakes".
[source: blog-pragmaticengineer-orosz-horthy-context-engineering, Claim 8] [anecdotal]

The subagent move is about context, not parallelism. "The mental test used
at Anthropic: will I need this tool output again, or just the conclusion?"
One of the post's prompts:

```
"Spin off a subagent to read through this other codebase and summarize
 how it implemented the auth flow, then implement it yourself in the
 same way"
```
[source: blog-anthropic-session-management-1m-context, Claim 10] [stale]
[Multi-Agent](multi-agent.md) covers subagents used for more than this.

**Rule**: After a turn that went wrong, pick one of the four moves other
than Continue before you type a correction.
[source: blog-anthropic-session-management-1m-context, Claims 2, 4] [stale]

---

## When to Restart

Long sessions degrade. The Claude Code team's name for it is context rot:
"model performance degrades as context grows because attention gets spread
across more tokens, and older, irrelevant content starts to distract from
the current task."
[source: blog-anthropic-session-management-1m-context, Claim 1] [stale]
A larger window postpones this and does not remove it: "A long context
window allows a model to process more information, but it doesn't guarantee
that all of it will be used equally well."
[source: blog-thoughtworks-sonawane-context-rot-in-ai-agents, Claim 2] [emerging]

### Signals

Thoughtworks' symptom list: the agent forgets earlier constraints, repeats
failed approaches, loses track of the current state, gets distracted by
irrelevant details, or makes inconsistent decisions. Look for a pattern:
"One mistake doesn't necessarily indicate context rot."
[source: blog-thoughtworks-sonawane-context-rot-in-ai-agents, Claim 4] [anecdotal]

Two specific tells from practitioners:

1. **The same command, a third time, with the same result.** "Give the same
   command a third time with no change from the second and it's probably
   time to stop."
   [source: blog-addyosmani-practical-loop-engineering, Claim 12] [anecdotal]
   A fresh context does not fix an unclear task. Re-read your task
   statement before you restart.
   [editorial]
2. **The agent agrees with you and then repeats the mistake.** "'You're
   completely right!' or 'you're right to push back on that' are phrases
   that mean it's time to start a new session."
   [source: blog-pragmaticengineer-orosz-horthy-context-engineering, Claim 8] [anecdotal]

### Turn counts are weak evidence

Earlier versions of this chapter said to restart past 30 turns. That number
was the guide's own estimate, and no source note supports a turn threshold.
We have withdrawn it.
[editorial]
It also dates from a smaller context window than current harnesses offer.
[source: blog-pragmaticengineer-orosz-loop-engineering, Claim 4; blog-anthropic-session-management-1m-context, Claim 12] [stale]
The rules of thumb practitioners publish are stated in tokens used and
scale with the window: "the less of the context window that is used, the
better the outcomes are."
[source: blog-pragmaticengineer-orosz-horthy-context-engineering, Claim 4] [anecdotal]
[Context Engineering](context.md) has the numbers and the compaction
mechanics.

**Rule**: Restart on a pattern of symptoms. A long session that is still
following its constraints does not need restarting because of its length.
[source: blog-thoughtworks-sonawane-context-rot-in-ai-agents, Claim 4; blog-pragmaticengineer-orosz-horthy-context-engineering, Claim 8] [anecdotal]

---

## What to Carry Over

Anything that exists only in the conversation is gone when the context is.
Before you clear, compact, or close:
[editorial]

**Commit.** Git history is the cheapest durable record you have.
[editorial]

**Write the handoff, or have the agent write it.** Thoughtworks' field list
for a coding task:

```
- The goal and important constraints.
- What has been investigated and established.
- Which approaches failed and why.
- Changes already made.
- Open questions and next steps.
```

"A summary such as "tried a few fixes, but the issue remains" isn't enough
if it causes the agent to repeat work."
[source: blog-thoughtworks-sonawane-context-rot-in-ai-agents, Claim 9] [anecdotal]
When rewinding, you can have the agent write this itself, as "a message to
the previous iteration of Claude from its future self that tried something
and it didn't work."
[source: blog-anthropic-session-management-1m-context, Claim 5] [stale]

**Choose between clearing and compacting on purpose.** Compaction is
"lossy, but you didn't have to write anything yourself". Clearing and
writing your own brief is "more work, but the resulting context is what you
decided was relevant."
[source: blog-anthropic-session-management-1m-context, Claim 6] [stale]
If you compact, do it before the window fills and say what comes next.
Automatic compaction goes wrong "when the model can't predict the direction
your work is going", and it fires when "the model is at its least
intelligent point".
[source: blog-anthropic-session-management-1m-context, Claims 8, 9] [stale]

**For work that spans sessions, keep the state in a file.** Horthy's
version: "take a long and noisy context, compress it into a Markdown
document, then start a new session fresh, pointing the model to this
'compressed context'".
[source: blog-pragmaticengineer-orosz-horthy-context-engineering, Claim 6] [anecdotal]
[Context Engineering](context.md) covers plan files, handoff notes and
which files a harness re-reads after compaction.

---

## Closing a Session

Two things happen at the end: the work is committed, and you decide whether
the session taught the harness anything.

### Commit

tin registers a session-end hook that stages the changed files and commits
them with the first human prompt as the message, so no session ends without
a checkpoint whether or not anyone remembered.
[source: practitioner-dadlerj-tin] [anecdotal]
The hook configuration is in [Guardrails](guardrails.md). Without such a
hook, commit by hand before you close.
[editorial]

### Decide whether to change the harness

The Claude Code team's advice for any result that missed the standard:
"don't stop at fixing the individual issue, try to encode it to improve the
system for all future iterations."
[source: blog-anthropic-getting-started-with-loops, Claim 6] [emerging]
Osmani names where a correction can go: "a linting rule, some type
constraint, a documentation convention or a test".
[source: blog-addyosmani-agentic-skill-decay, Claim 10] [anecdotal]
Reasons belong on the list too: "every 'we tried X and it didn't work
because Y' is intent that would otherwise have lived only in your memory of
a bad afternoon."
[source: blog-addyosmani-intent-debt, Claim 8] [emerging]

The opposite habit is a named failure. Osmani found "Add a rule every time
the agent errors" among the causes of bloat in his own instruction files.
[source: blog-addyosmani-audit-agent-files, Claim 3] [anecdotal]
His threshold for adding: "I wouldn't promote a preference into permanent
agent memory because I mentioned it once."
[source: blog-addyosmani-audit-agent-files, Claim 5] [emerging]
Deleting is part of the same decision. Instructions written for an older
model stay behind, so "ask each instruction to earn its place again."
[source: blog-addyosmani-audit-agent-files, Claim 1] [emerging]

Put together:

| What the session showed | Do |
|---|---|
| The agent broke a rule a tool could check | Add the check: lint rule, type, test or hook. Do not add a sentence. |
| You made a correction you have made before | Add one line to the instruction file |
| You repeated a multi-step procedure by hand | Make it a skill |
| You made a correction for the first time | Nothing yet |
| You learned why something is the way it is | Write the reason where the next session will read it |
| An instruction was not needed, or was ignored without harm | Delete it |

[editorial]

The skill row follows Anthropic's split: "Procedures belong in skills."
[source: blog-anthropic-steering-claude-code-mechanisms, Claim 12] [settled]
If you ask the agent to draft the change, review it like any other diff:
"automate the proposal and keep the approval."
[source: blog-thoughtworks-geraldo-harness-is-a-product, Claim 10] [emerging]
[Harness](harness.md) covers how to write instruction files and skills.

**Rule**: End each session with one explicit decision about the harness:
add a check, add a line, delete a line, or leave it alone.
[source: blog-anthropic-getting-started-with-loops, Claim 6; blog-addyosmani-audit-agent-files, Claims 1, 5] [emerging]

---

## Where Attended Sessions Stop

Stay attended while you are exploring or deciding. That is the case
Anthropic's loop guidance assigns to the manual loop; the goal-driven loop
is for when "You know what done looks like".
[source: blog-anthropic-getting-started-with-loops, Claim 8] [emerging]
Two kinds of task stay here for longer:

- Tasks where done is a matter of taste. "Tasks that require human taste,
  subjective design, or open-ended creative exploration aren't a good fit"
  for unattended loops.
  [source: blog-addyosmani-practical-loop-engineering, Claim 11] [settled]
- Sensitive changes. Osmani runs five to ten agents a day and still says
  that for anything touching "authentication, or something related to
  security or finance, I'll definitely be watching that closely."
  [source: blog-addyosmani-practical-loop-engineering, Claim 8] [anecdotal]

Signs that attending has stopped adding anything:
[editorial]

- You can write the finish line as a check a machine can run.
- You are approving steps without reading them. Before Claude Code had a
  sandbox, "users approved roughly 93% of permission prompts."
  [source: blog-anthropic-how-contain-claude, Claim 6] [settled]
- The task recurs, or it will run longer than you will sit there. Pocock
  plans in a "day shift" and lets agents implement in a "night shift".
  [source: blog-pragmaticengineer-orosz-pocock-ai-skills, Claim 6] [anecdotal]

Handing off is not always an improvement. In Orosz's reader survey,
"Several devs reject looping after trying it. Agents drifting, and the
'human in the loop' having better results are some reasons."
[source: blog-pragmaticengineer-orosz-loop-engineering, Claim 8] [anecdotal]

**Rule**: Hand a task off when you can state done as a machine check and
the agent can run inside a sandbox with a spend limit. Until then, attend.
[Delegation](delegation.md) picks up from there.
[source: blog-anthropic-getting-started-with-loops, Claim 8; blog-addyosmani-practical-loop-engineering, Claim 11] [emerging]

---

## Summary

| Phase | Do | Detail |
|---|---|---|
| Open | One task per session. State done, what must not change, and what to read first. Interview first for large work. When drafting a spec from others' notes, sort confirmed, assumed and unknown before drafting. | [Principles](principles.md#specification-quality-is-the-new-leverage-point) |
| Loop | Explore, plan, execute, verify. Review hardest at the plan. Give the agent checks it can run. For a runtime bug with no failing test, evidence and a control before code. | [Verification](verification.md) |
| After a bad turn | Rewind, compact with a hint, clear, or use a subagent before you type a correction. | [Claude Code notes](ref-claude-code.md#session-commands) |
| Restart | On a pattern of symptoms: forgotten constraints, repeated failures, agreeing and repeating. Not on a turn count. | [Context Engineering](context.md) |
| Carry over | Commit. Write goal, findings, failed approaches, changes, next steps. | [Context Engineering](context.md) |
| Close | Commit. Decide: add a check, add a line, delete a line, or nothing. | [Harness](harness.md) |
| Stop attending | When done is a machine check and the agent is sandboxed with a spend limit. | [Delegation](delegation.md) |

---

*Sources for this chapter:
blog-addyosmani-agentic-skill-decay,
blog-addyosmani-audit-agent-files,
blog-addyosmani-intent-debt,
blog-addyosmani-practical-loop-engineering,
blog-anthropic-getting-started-with-loops,
blog-anthropic-how-contain-claude,
blog-anthropic-session-management-1m-context,
blog-anthropic-steering-claude-code-mechanisms,
blog-fowler-fragments-2026-10-21,
blog-kentbeck-human-need-flow,
blog-pragmaticengineer-orosz-horthy-context-engineering,
blog-pragmaticengineer-orosz-loop-engineering,
blog-pragmaticengineer-orosz-pocock-ai-skills,
blog-simonwillison-datasette-advent-calendar-retrospective,
blog-simonwillison-liteparse-browser,
blog-thoughtworks-geraldo-harness-is-a-product,
blog-thoughtworks-sharma-dont-ask-ai-write-user-story-yet,
blog-thoughtworks-sonawane-context-rot-in-ai-agents,
practitioner-dadlerj-tin,
practitioner-mikelane-pytest-test-categories*

*Last updated: 2027-01-02*
