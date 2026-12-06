# Interactive Sessions

> What a productive attended session looks like, from the first prompt to
> the final commit: how to open it, how to run the loop, and when to throw
> the session away and start a clean one.

This is the first rung of the [autonomy ladder](principles.md#the-autonomy-ladder):
you are present and steering. Work you hand off and walk away from is covered
in [Delegation](delegation.md).

---

## Session Structure

Every session has three phases: orient, execute, close. Practitioners
who skip the orient phase waste the first 15 minutes re-explaining
context the agent should have loaded. Practitioners who skip the close
phase lose work to context evaporation.

### Orient (first 2 minutes)

Load context before issuing task prompts. The agent starts with your
CLAUDE.md and whatever files it reads, but it does not know what YOU
plan to do this session.

pytest-test-categories mandates an issue-first workflow -- the agent
creates a GitHub issue before any implementation begins:
[source: practitioner-mikelane-pytest-test-categories] [anecdotal]

```markdown
**CRITICAL: All agents working on this repository MUST follow these requirements:**

1. **GitHub Issue Required**: Create a GitHub issue for ALL work before
   starting implementation
   - Use descriptive titles and comprehensive descriptions
   - Add appropriate labels (bug, enhancement, documentation, etc.)
   - Reference related issues if applicable
```

This is prescriptive: create the issue, state the goal, reference
related work. The issue becomes the session's anchor -- when the agent
drifts, point it back.

**Do this at session start**:

1. State the task in one sentence with acceptance criteria
2. Name the files the agent should read first
3. State what the agent must NOT touch

If your project uses an issue-first workflow, create the issue before
the first implementation prompt.
[source: practitioner-mikelane-pytest-test-categories] [emerging]

### Carrying prior research into the session

When the problem was first explored in a different chat session — Claude.ai
on mobile, ChatGPT, a browser scratchpad — Claude Code starts with no
memory of any of it. The fix is a two-file handoff: paste the prior
session's last reply into `notes.md`, then tell Claude Code to read
`notes.md` and write `plan.md` before touching code.
[source: blog-simonwillison-liteparse-browser, Claim 5] [anecdotal]

Willison used this exact pattern when porting LiteParse to the browser:

> "I forked the original repo on GitHub, cloned a local copy, started
> a new `web` branch and pasted that last reply from Claude into a new
> file called notes.md. Then I told Claude Code: `Get this working as
> a web app. index.html, when loaded, should render an app that lets
> users open a PDF in their browser and select OCR or non-OCR mode and
> have this run. Read notes.md for initial research on this problem,
> then write out plan.md with your detailed implementation plan`"
> [source: blog-simonwillison-liteparse-browser, Claim 5]

The plan file then becomes the artifact that survives compaction (see
[Context Engineering](context.md), "Specs and Plans as Compressed Context").

**Rule**: When Claude Code is the second AI tool to see your problem,
externalize the prior session's output into `notes.md` and have Claude
Code read it before writing `plan.md`.
[source: blog-simonwillison-liteparse-browser, Claim 5] [anecdotal]

### Execute (the bulk of the session)

Use one of the execution loops described in the sections below. The
single-agent loop for focused tasks, the Ralph Loop (see [Delegation](delegation.md)) for long tasks
that exceed context limits.

### Close (last 2 minutes)

Commit your work. Update any progress tracking files. If you are using
hooks, the close may happen automatically.

tin auto-commits on session end via a `SessionEnd` lifecycle hook:
[source: practitioner-dadlerj-tin] [anecdotal]

```json
{
  "hooks": {
    "SessionEnd": [
      {"hooks": [{"type": "command",
                   "command": "tin hook session-end",
                   "timeout": 30}]}
    ]
  }
}
```

The hook creates a git commit using the first human prompt as the
commit message. The agent never invokes it -- it fires silently. This
guarantees no session ends without a checkpoint, regardless of whether
you remembered to commit.
[source: practitioner-dadlerj-tin] [anecdotal]

**If you do not have auto-commit hooks**: Commit manually before ending
the session. Context evaporates when the session dies. Git history is
the cheapest, most durable persistence channel you have.
[editorial]

---

## The Single-Agent Loop

The core execution loop for one human + one agent working on a focused
task. This is what Osmani calls the "conductor" model -- you are
pair-programming, not managing a fleet.
[source: blog-addyosmani-code-agent-orchestra, Claim 1] [stale]

The loop has four steps:

```
1. Explore  — Agent reads code, explains what it finds
2. Plan     — Agent proposes an approach, you approve or redirect
3. Execute  — Agent writes code
4. Verify   — Tests pass, you review the diff
```

Each step is a natural checkpoint. The plan step is where you prevent
bad work, not the verify step. A bad plan produces a large diff you
must reject; a good plan produces a diff you can review in minutes.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 4 (Good Spec)] [stale]

### Example: the loop in practice

```
You:    "Read src/auth/rate_limiter.py and explain how the sliding
         window works."
Agent:  [explores, explains the current implementation]

You:    "Good. I need to add per-IP rate limits alongside the existing
         per-user limits. Propose a plan -- do not write code yet."
Agent:  [produces a plan with file list and approach]

You:    "Plan looks right, but don't modify the database schema yet.
         Use the existing redis store. Go."
Agent:  [executes, writes code]

You:    "Run the tests."
Agent:  [runs tests, reports results]
```

The explore step costs a few thousand tokens and saves you from a
10-minute do-over when the agent misunderstands the codebase.
[editorial]

### When to use the single-agent loop

Use this for tasks that fit within a single context window and require
your judgment at multiple points: feature implementation, debugging,
refactoring. This is the default mode for most engineering work.
[editorial]

---

## When to Restart a Session

Context degrades over long sessions. The agent starts repeating itself,
misses instructions it followed earlier, or proposes changes that
contradict its own previous work. These are signals, not vibes.

### The session management toolkit

Anthropic's Claude Code team labels the degradation phenomenon **context rot**:
"model performance degrades as context grows because attention gets spread
across more tokens, and older, irrelevant content starts to distract from the
current task."
[source: blog-anthropic-session-management-1m-context, Claim 1] [settled]

Most practitioners think every turn is a binary choice: continue or start
over. The Claude Code team frames it as a five-way branch — the right tool
depends on what just happened and what comes next:

| Situation | Tool | What it does |
|-----------|------|--------------|
| Same task, context still relevant | Continue | Keep the context that's still doing work; don't rebuild |
| Claude went down a wrong path | `/rewind` (⎋⎋) | Keep the file reads, drop the failed attempt, re-prompt with what you learned |
| Mid-task, session bloated with stale exploration | `/compact <hint>` | Claude summarizes; steer it with a hint about what to preserve |
| Starting a genuinely new task | `/clear` | You write down what carries forward; zero rot |
| Next step generates output you'll only need the conclusion from | Subagent | Intermediate noise stays in the child; only the result returns |

[source: blog-anthropic-session-management-1m-context, Claim 2] [settled]

The `/rewind` move is the most under-used. Concrete example from the same
post: Claude reads five files, tries an approach, and it doesn't work. The
naive correction is "that didn't work, try X instead" in the same session —
which keeps the failed attempt in context as noise. The better move is
`/rewind` to just after the file reads, then re-prompt: "Don't use approach A,
the foo module doesn't expose that — go straight to B."
[source: blog-anthropic-session-management-1m-context, Claim 4] [settled]

The subagent decision is also a heuristic, not a parallelism choice. The
question Anthropic's engineers ask: *will I need this tool output again, or
just the conclusion?* If only the conclusion, spawn a subagent — the
intermediate exploration trace stays in the child's context, not yours.
Concrete invocations from the post:

```
"Spin up a subagent to verify the result of this work based on the
 following spec file"

"Spin off a subagent to read through this other codebase and summarize
 how it implemented the auth flow, then implement it yourself in the
 same way"

"Spin off a subagent to write the docs on this feature based on my git
 changes"
```

[source: blog-anthropic-session-management-1m-context, Claim 10] [settled]

**Rule**: Before continuing past a stuck turn, pick one of the four
non-Continue options. Continuing is the default that produces context rot;
the other four are the levers that prevent it.
[source: blog-anthropic-session-management-1m-context, Claim 2] [settled]

### Concrete restart signals

1. **The agent proposes reverting a change it just made.** This means
   it has lost track of its own work.

2. **The same error appears 3+ times.** The agent is looping. A fresh
   context will not magically fix the underlying problem, but it will
   stop the token burn. Reassess the task spec before restarting.
   [source: blog-addyosmani-code-agent-orchestra, Claim 12] [anecdotal]

3. **The agent ignores a CLAUDE.md rule it was following earlier.**
   Context window pressure pushes earlier instructions out of working
   memory. Restarting reloads the full config.
   [source: practitioner-frankray78-netpace] [stale]

4. **Token count is climbing without corresponding code changes.** The
   agent is generating reasoning that does not produce work. Kill and
   restart with a more focused prompt.

5. **You are past 30+ turns on a single task.** This is not a hard rule
   -- some practitioners report productive 50+ turn sessions. But if you
   are past 30 turns AND seeing any of the symptoms above, restart. See
   [Context Engineering](context.md) for more rigorous context-budget
   guidance grounded in measured compaction triggers and the "smart half"
   rule.
   [editorial]

### What to preserve across restarts

Commit before restarting. The Ralph Loop's four memory channels (git
history, progress log, task state, agent config) are your persistence
layer. Anything not in one of these channels is lost.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 3] [stale]

If you use tin's lifecycle hooks, the `SessionEnd` hook auto-commits
for you. If you do not, commit manually.
[source: practitioner-dadlerj-tin] [anecdotal]

---

*Sources for this chapter:
blog-addyosmani-code-agent-orchestra,
blog-anthropic-session-management-1m-context,
blog-simonwillison-liteparse-browser,
practitioner-dadlerj-tin,
practitioner-frankray78-netpace,
practitioner-mikelane-pytest-test-categories*

*Last updated: 2026-12-06 (restructured from the earlier seven-chapter guide; moved sections keep their original text and dates of evidence)*
