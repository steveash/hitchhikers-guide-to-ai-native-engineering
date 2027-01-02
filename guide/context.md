# Context Engineering

> Everything in the context window is sent to the model again on every turn,
> and the model uses it less well as it grows. Six habits keep that under
> control whatever tool you use: load material when it is needed, keep the
> start of the prompt unchanged so it stays cached, compact at a moment you
> choose, put anything that must survive in a file, do exploratory work in a
> separate window, and build a fresh, narrow context for each item of a batch
> job.

This chapter treats the context window as a budget. It is organized around
principles that held across tools and model generations during 2026. Numbers
that belong to one tool version (compaction thresholds, cache lifetimes,
command names, token counts) are in the tool notes, where each carries the
date of its source: [Claude Code](ref-claude-code.md) and
[other harnesses](ref-other-harnesses.md). What to write in instruction files
is in [The Harness](harness.md). The turn-by-turn choice between continuing,
rewinding, compacting, clearing and delegating is in
[Interactive Sessions](interactive-sessions.md#each-turn-is-a-branch).

Earlier editions of this chapter were built on measurements of one harness
taken in early 2026. Several of those claims have been withdrawn. Each
withdrawal is marked **Changed** at the place it applies. [editorial]

---

## The Budget: What Fills the Window, and Why Its Size Is Not the Limit

### Context is paid for on every turn

A file the agent read at turn 3 is still being sent at turn 40. Anthropic's
session-cost guide states the mechanism: "Everything that ends up in the
conversation, a file Claude read or the output of a command it ran, gets sent
again on every turn after it, for the rest of the session."
[source: blog-anthropic-maximizing-session-value, Claim 6] [settled]

The same guide walks through one small fix that took five requests (read a
test, read the implementation, edit, run tests, summarize), each of which
"contained the entire conversation up to that point." The guide then runs
the same fix in a session that already holds unrelated files: "It's the same
fix, but you spent a different number of tokens on it, and the whole time the
model was also having to think about ten files it didn't need."
[source: blog-anthropic-maximizing-session-value, Claim 8] [settled]

The second half of that sentence is the larger cost. Rahul Garg's version:
"Tokens are spent once. Context shapes every decision that follows."
[source: blog-fowler-garg-orchestrator-tax, Claim 6] [anecdotal]

### Quality drops before the window is full

Anthropic's Claude Code team calls the effect context rot: "model performance
degrades as context grows because attention gets spread across more tokens,
and older, irrelevant content starts to distract from the current task."
[source: blog-anthropic-session-management-1m-context, Claim 1] [stale]

A larger window does not remove it. A Thoughtworks write-up puts the
distinction in one line: "Capacity and relevance are different problems."
[source: blog-thoughtworks-nandyala-pani-bounded-context-bounded-attention, Claim 2] [emerging]

The practitioner evidence points the same way. HumanLayer reported in March
2026 that it had made a 1M-context model its default and then gone back,
because over a couple of weeks "instruction adherence was dramatically
degraded, not just at longer context lengths."
[source: blog-humanlayer-long-context-isnt-the-answer, Claim 2] [anecdotal]
They changed their own product's context warning "to trigger at the 100k
token mark instead of 40% of the usable context."
[source: blog-humanlayer-long-context-isnt-the-answer, Claim 10] [settled]
Dex Horthy, also of HumanLayer, gave his working limits in July 2026: "For a
model with a 1M context window, Dex pushes it to around 300-400K when it
feels right. For smaller models, he stops at around 100K."
[source: blog-pragmaticengineer-orosz-horthy-context-engineering, Claim 4] [anecdotal]

How strong is this evidence? The mechanism is stated by the vendors. The
thresholds are practitioner judgement: the corpus holds no controlled
measurement of where degradation starts on current models, and the familiar
"effective window is 50-60% of the advertised one" comes from two posts of
December 2025 and February 2026 (the second says only to stay in the "smart
half").
[source: blog-french-owen-coding-agents-feb-2026, Claim 1;
blog-sankalp-claude-code-20, Claim 2] [stale]

**Changed**: earlier editions told you to hand off at 50-60% of the window.
A percentage hides the window size: 60% of a 200K window is 120K tokens, and
60% of a 1M window is 600K, well past every practitioner limit quoted above.
State your limit in tokens. [editorial]

**Rule**: Pick a working ceiling in absolute tokens that is well below the
window size, and act when you reach it instead of waiting for the harness.
Published practitioner ceilings are about 100K for smaller windows and
300-400K for 1M windows. Treat them as starting points.
[source: blog-pragmaticengineer-orosz-horthy-context-engineering, Claim 4;
blog-humanlayer-long-context-isnt-the-answer, Claim 10] [anecdotal]

### Measure your own baseline; do not trust a published one

**Changed**: earlier editions opened with one practitioner's March 2026
snapshot of a fresh session and said 96% of the window was overhead. That
claim is withdrawn, for two reasons. The arithmetic was wrong: the snapshot's
fixed categories (system prompt 35%, built-in tools 28%, MCP tools 12%,
memory files 5%) add up to 80%, and the remainder was conversation and unused
space.
[source: blog-bswen-mcp-token-cost, Claim 6] [stale]
And the snapshot no longer describes the tools. In July 2026 Anthropic said
it had "removed over 80% of Claude Code's system prompt for models like
Claude Opus 5 and Claude Fable 5 with no measurable loss on our coding
evaluations."
[source: blog-anthropic-context-engineering-claude-5, Claim 1] [emerging]
In September 2026 Cursor reported trimming "roughly 66% of our system prompt"
and moving most built-in tool descriptions out of the always-loaded context.
[source: blog-cursor-improved-token-efficiency, Claims 2, 5] [emerging]
Both figures are the vendors' own, without a published method.

Fixed overhead still exists and still varies with your configuration, so
measure it. Anthropic's advice is to inspect what is loaded once in a fresh
session and cut what you do not need.
[source: blog-anthropic-maximizing-session-value, Concrete Artifacts] [settled]
For a deeper look, read back through one finished session and note what
entered the window and whether it was used; when you change something,
compare sessions on similar tasks before and after.
[source: blog-thoughtworks-wang-context-development-lifecycle, Claim 11] [emerging]

**Rule**: Look at your harness's context breakdown in a fresh session and
remove what you do not need.
[source: blog-anthropic-maximizing-session-value, Concrete Artifacts] [settled]
Repeat it after each harness upgrade and each change to instruction files or
connected servers, and do not carry a baseline over from a blog post, this
guide included. [editorial]

---

## Principle 1: Load on Demand, Not Up Front

Keep in the always-loaded context only what every task needs. Put everything
else behind a short name and description, and let the agent load the body
when the task calls for it. [editorial]

Two harness vendors described rebuilding their own products this way in 2026.
Anthropic describes Claude Code's shift as "loading the right context at the
right times. For example, we moved verification and code review into their
own skills that Claude Code could selectively call."
[source: blog-anthropic-context-engineering-claude-5, Claim 6] [emerging]
Cursor describes the same direction of travel. Its harness used to inject
the folder layout, semantically matched snippets and compressed files up
front. "That is mostly long gone," replaced by context the model fetches.
[source: blog-cursor-continual-harness-improvement, Claim 12] [stale]

### Instructions: an index at the root, detail where it applies

Anthropic names the misconception directly: "A common myth is that you want
to make these a central repository for every known practice that you _might_
run into, because Claude would not find it otherwise."
[source: blog-anthropic-context-engineering-claude-5, Claim 7] [emerging]
The alternative is a tree. A root instruction file costs tokens on every
turn, "whether relevant or not"; a file in a subdirectory, a rule scoped to
a path, or a skill body is read only when the work reaches it.
[source: blog-anthropic-steering-claude-code-mechanisms, Claims 2, 3, 5] [settled]
A Thoughtworks description of the same idea: "A convention that applies to
one directory should arrive when the agent enters that directory, not on
every call."
[source: blog-thoughtworks-wang-context-development-lifecycle, Claim 6] [emerging]

A concrete layout, from a Thoughtworks worked example: a 6,000-line
`business-workflows.md` is split into a short `flows-index.md` plus one
document per flow. A question about an SLA exception then loads the index
and four nested documents. "Five files and a few hundred lines are enough."
The example is illustrative, not measured, and it depends on the index
staying accurate.
[source: blog-thoughtworks-nandyala-pani-bounded-context-bounded-attention, Claim 4] [emerging]

The mechanisms one harness offers, and what each costs, are in the
[Claude Code notes](ref-claude-code.md#where-customization-lives). What
belongs in each file is in [The Harness](harness.md).

### Tools: defer the definitions

Tool definitions are context too. Anthropic's Applied AI team puts the limit
at "30-50 tool definitions in the system prompt," after which "tool choice
tends to degrade." They give no data for the figure.
[source: blog-anthropic-fold-subagents-into-main-agent-loop, Claim 12] [anecdotal]

The fix that has spread across harnesses is to load a tool's name first and
its full schema only when the model goes looking for it:

- Claude Code sends MCP tools as "lightweight stubs (just the tool name,
  with `defer_loading: true`) that the model can 'discover' via tool search
  when needed" (April 2026).
  [source: blog-anthropic-prompt-caching-everything, Claim 9] [emerging]
- Anthropic's figure for the technique, given in April and again in
  November 2026, is that it "can cut the context they use by over 85% in
  multi-server setups." No method is published.
  [source: blog-anthropic-mcp-production-agents, Claim 10;
  blog-anthropic-skills-over-mcp-tasks-elicitation, Claim 11] [emerging]
- Cursor moved MCP tools "into dynamic context, loading them only when
  needed," which "reduced total tokens by 46.9% across sessions that called
  an MCP tool." It then did the same to its own built-in tools and cut
  always-loaded tool descriptions by 60%.
  [source: blog-cursor-improved-token-efficiency, Claims 4, 5] [emerging]

**Changed**: earlier editions said every MCP server loads all of its tool
definitions before you type, that cost grows linearly at several thousand
tokens per server, and that you should budget three to six servers. That was
one user's measurement from March 2026.
[source: blog-bswen-mcp-token-cost, Claims 1, 2, 4] [stale]
It does not describe a harness that defers tool definitions, and we no longer
recommend a server count. The measurement is still a fair picture of a
client that loads definitions eagerly: in that setup the same user saw about
100K tokens of definitions from 15 servers.
[source: blog-bswen-mcp-token-cost, Claim 2] [stale]
The corpus does not record which clients, gateways or settings still load
eagerly, so check yours. [editorial]

Deferral lowers the cost of a connected server; it does not make it zero.
Tool names still load, and Anthropic still advises turning off, for the
session, any server you will not use in it.
[source: blog-anthropic-maximizing-session-value, Claim 12] [settled]

**Rule**: Find out whether your harness defers tool definitions (compare a
fresh-session context breakdown with and without a large server connected).
If it does, connect what you use and switch off the rest per session.
[source: blog-anthropic-prompt-caching-everything, Claim 9;
blog-anthropic-maximizing-session-value, Claim 12] [emerging]
If it does not, every connected server is a fixed cost on every turn, and
pruning servers comes first.
[source: blog-bswen-mcp-token-cost, Claim 4] [stale]

### Skills and MCP are no longer an either/or

**Changed**: earlier editions said to prefer a skill over an MCP server
whenever both could do the job, because a skill costs "~50-100 tokens" up
front and an MCP server "thousands."
[source: blog-french-owen-coding-agents-feb-2026, Claim 2] [stale]
With deferred tool loading the gap in up-front cost has narrowed, and the two
do different jobs: "MCP gives an agent access to tools and data from external
systems, while skills teach an agent the procedural knowledge of how to use
those tools to accomplish real work."
[source: blog-anthropic-mcp-production-agents, Claim 12] [settled]
Since November 2026 an MCP server can also ship skills of its own, loaded
"only when it's needed." That feature is a public beta, and the claim about
its context cost is an assertion with no token figures.
[source: blog-anthropic-skills-over-mcp-tasks-elicitation, Claims 2, 5] [anecdotal]

One older test still applies. If the agent has a shell and a command-line
tool already does the job, a server wrapping that tool adds only definitions.
The early-2026 complaint was that "MCP eats tons of tokens for things that
should be bash scripts."
[source: blog-bswen-mcp-token-cost, Claim 5] [stale]
The test fails where there is no shell: command-line tools "hit hard limits
reaching mobile, web, or cloud-hosted platforms that don't expose a
container."
[source: blog-anthropic-mcp-production-agents, Claim 3] [settled]

**Rule**: Use a skill for procedure and a server for access. Skip the server
when an existing command-line tool does the same job in an environment where
the agent has a shell.
[source: blog-anthropic-mcp-production-agents, Claim 12;
blog-bswen-mcp-token-cost, Claim 5] [stale]

### Reference material: behind a lookup, not pasted in

When the agent needs a large body of reference (an API it was not trained on,
internal standards, a schema), give it a way to query the material instead
of loading it. Anthropic's guidance for enterprise agents is that reference
material belongs behind lookup tools or in skill reference files: "Avoid
having code retrieve and paste this context into prompts."
[source: blog-anthropic-fold-subagents-into-main-agent-loop, Claim 14] [emerging]

The Godogen game-generation pipeline is the worked case. GDScript has about
850 classes and little presence in training data, so the model wrote
plausible code against APIs that do not exist. The author built a reference
corpus in three parts (a hand-written language specification, the engine's
API documentation converted from XML, and a database of engine quirks) and
put it behind a dedicated skill that answers questions about specific
classes. Only the APIs a task needs enter the main window.
[source: failure-htdt-godogen-game-generation, Lessons 1, 2] [stale]

**Rule**: When a model keeps getting a language or API wrong, check whether
it could have learned it before you rewrite the prompt. If not, build a
reference the agent can query and keep the full text out of the window.
[source: failure-htdt-godogen-game-generation, Lessons 1, 2] [stale]

### Counter-evidence: on-demand has a floor

Deferring too much costs more than it saves. Thoughtworks lists the ways
trimming backfires, the first being that the agent has to fetch again what
was cut, and gives the test to apply: "whether compression improves the whole
task, including accuracy and total cost."
[source: blog-thoughtworks-wang-context-development-lifecycle, Claim 9] [emerging]
Cursor found the floor by experiment. It A/B tested which tools to keep
loaded, tracking "token usage, cost, latency, tool-call errors, and overall
agent usage," and kept the tools for reading, searching, editing and the
shell in the always-loaded set. It also kept one further tool loaded, which
"some models tended to hallucinate calls for."
[source: blog-cursor-improved-token-efficiency, Claims 5, 6] [emerging]

**Rule**: Keep loaded what is used on most turns. Defer the rest, then check
tool-call errors and task results, not only the token count.
[source: blog-cursor-improved-token-efficiency, Claims 5, 6] [emerging]

---

## Principle 2: Keep the Stable Prefix Stable

Prompt caching is what makes long sessions affordable, and it works on
prefixes. The Claude Code team's summary: "Prompt caching is a prefix match.
Any change anywhere in the prefix invalidates everything after it."
[source: blog-anthropic-prompt-caching-everything, Concrete Artifacts] [emerging]
At Anthropic's prices as of August 2026, a cached read costs a tenth of
normal input.
[source: blog-anthropic-maximizing-session-value, Claim 3] [settled]
So the order of a prompt matters: "static content first, dynamic content
last."
[source: blog-anthropic-prompt-caching-everything, Claim 3] [emerging]

Where the cached prefix ends is decided by the harness. Cursor describes
placing explicit breakpoints "after stable layers of the request and before
the growing conversation," and moving request-specific setup (skills,
subagents, environment details) behind that boundary; it reports 20% fewer
cold cache misses from the change.
[source: blog-cursor-improved-token-efficiency, Claims 7, 8] [emerging]
You cannot move those boundaries from inside a session. What you control is
whether you break the prefix. [editorial]

### What breaks the prefix

The Claude Code team lists what broke its own cache in production: a detailed
timestamp in the static prompt, tool definitions in a different order from
one request to the next, and changed tool parameters.
[source: blog-anthropic-prompt-caching-everything, Claim 4] [emerging]
The most common cause they see elsewhere: "Changing the tool set in the
middle of a conversation is one of the most common ways people break prompt
caching."
[source: blog-anthropic-prompt-caching-everything, Claim 7] [emerging]

This is why on-demand loading (Principle 1) is built the way it is. Adding a
tool's full definition to the tool list mid-session would break the cache, so
harnesses keep the list fixed and let the model discover schemas through a
search tool.
[source: blog-anthropic-harnessing-claude-intelligence, Claim 13] [stale]

For information that changes during a session (the time, a file the user
just edited, a new constraint), the pattern is to append it to the next
message. The team's description of its own practice: "we add a
<system-reminder> tag in the next user message or tool result with the
updated information for the model, which helps preserve the cache."
[source: blog-anthropic-prompt-caching-everything, Claim 5] [emerging]

**Rule**: If you build or configure a harness, treat the system prompt and
tool list as fixed for the life of a session. Deliver mid-session changes as
messages. If you only use a harness, avoid adding or removing tools and
servers partway through a long session.
[source: blog-anthropic-prompt-caching-everything, Claims 5, 7] [emerging]

### Trimming history every step breaks the cache too

An agent loop that edits its own history breaks the prefix the same way. In
an OpenAI customer story, a coding agent found that Asana's browser agent
"cached its fixed instructions and tool definitions, but not the growing
history of page text and screenshots it gathered, so every request resent
that history at full price."
[source: blog-openai-asana-browser-agent-cost, Claim 1] [emerging]
Caching the history would not have fixed it on its own: "Each edit altered
the history, so caching the history alone would not have helped, and losing
those facts could require the agent to revisit pages it had already read."
[source: blog-openai-asana-browser-agent-cost, Claim 2] [emerging]

The fix was to evict in batches. Across a 144-run study (four models, two
history budgets, six policies, three repeats), the winning policy "allowed
screenshots to accumulate to 20 before cutting back to the most recent one.
This kept earlier history unchanged for longer stretches between removals."
[source: blog-openai-asana-browser-agent-cost, Claim 3] [emerging]

```
Before: every step       -> edit earlier history         -> prefix changes on every call
After:  between removals -> append only                  -> earlier history unchanged, cached
        at 20 screenshots -> cut back to the most recent  -> prefix changes once
```
*Schematic of the policy described above, drawn by us; not code from the
source.* [editorial]

On GPT-6.1 Sol with the larger history budget, caching plus that policy cut
cost from $1.97 to $0.47 per run, with 89% of input served from cache.
[source: blog-openai-asana-browser-agent-cost, Claim 5] [emerging]
The history budget also decided whether the agent finished. Raising it from 120,000
to 480,000 characters took that model from three of 18 runs producing an
answer to all 18, each correct.
[source: blog-openai-asana-browser-agent-cost, Claim 4] [emerging]
This is one task in one vendor-published case study. The threshold of 20 is
tuned to it. [editorial]

**Rule**: If your harness prunes the agent's own history (screenshots, tool
output, page text), prune in batches at a threshold, not on every step, and
check the cache-read share of input before and after. Test a larger history
budget before a tighter one, because a budget that is too small can stop the
agent from finishing. (Evidence is one browser-agent task; tune the threshold
on your own runs.)
[source: blog-openai-asana-browser-agent-cost, Claims 2, 3, 4] [emerging]

### Switching models mid-session

The cache belongs to one model. "If you're 100k tokens into a conversation
with Opus and want to ask a question that is fairly easy to answer, it would
actually be more expensive to switch to Haiku than to have Opus answer,
because we would need to rebuild the prompt cache for Haiku."
[source: blog-anthropic-prompt-caching-everything, Claim 6] [emerging]
Cursor reports the same on its stack: "Switching means a cache miss and a
slower, more expensive first turn," and names the alternative, "a subagent,
which starts from a fresh context window."
[source: blog-cursor-continual-harness-improvement, Claims 10, 11] [stale]

A switch down can also lose the reasoning so far, without an error. In
Anthropic's November 2026 playbook, "A move down a tier loses the earlier
reasoning, because a model never reads the blocks of a model above it"; the
API drops those thinking blocks "and the request still succeeds." The same
post's mitigations for any switch: run `/compact` first in Claude Code, or
start a fresh session from a short written plan.
[source: blog-claude-dev-osmani-which-claude-model-to-build-with, Claims 9, 10] [settled]

Cognition's Devin found one moment when a switch costs nothing extra. It
changes models "during context compaction, which would trigger a cache miss
anyway."
[source: blog-cognition-devin-fusion, Claim 6] [emerging]

**Rule**: Do not switch models in the middle of a long conversation to save
money. Stay on the current model, hand the cheap question to a subagent on
the cheaper model, or switch at a point where you are compacting or clearing
anyway.
[source: blog-anthropic-prompt-caching-everything, Claim 6;
blog-cursor-continual-harness-improvement, Claims 10, 11;
blog-cognition-devin-fusion, Claim 6] [stale]

### Other settings and the clock

**Changed**: earlier editions said the cache key includes the reasoning
effort level and told you to set model and effort at the start and leave both
alone. Anthropic's August 2026 guidance did say that.
[source: blog-anthropic-maximizing-session-value, Claim 5] [settled]
A September 2026 Anthropic post says effort can now be changed without
breaking the cache on the newest models; it gives no detail.
[source: blog-claude-dev-thariq-spending-your-effort, Claim 14] [anecdotal]
Which settings are part of the cache key is a fact about a tool version, and
it has already changed once. It is now tracked in the
[Claude Code notes](ref-claude-code.md#prompt-cache-layers-lifetime-and-what-breaks-it).
The model itself remains part of the key in every source we have. [editorial]

The cache also expires. Lifetimes are short (minutes to an hour) and differ
by how you authenticate; the numbers are in the tool notes.
[source: blog-anthropic-maximizing-session-value, Claim 4] [settled]
The practical consequence is about breaks. Anthropic: compact "before you
take a break from your keyboard," because "summarizing a conversation is much
cheaper while it's still cached."
[source: blog-anthropic-maximizing-session-value, Concrete Artifacts] [settled]

**Rule**: Know your cache lifetime. Before a pause longer than that, either
finish the task or compact while the cache is warm.
[source: blog-anthropic-maximizing-session-value, Claim 4 and Concrete Artifacts] [settled]

### The billing window is not the inference window

**Rule**: Never assume the context figure shown in a tool's interface
predicts your bill. In multi-step sessions, cost is not proportional to the
visible conversation. Use the exported billing data as the diagnostic, and
do not read a tool's "summarized to stay within limits" feature as a cost
control.
[source: failure-cursor-ultra-billing-cache-explosion, Lessons 1, 2, 3, 6] [stale]

---

## Principle 3: Choose When to Compact

Compaction replaces the conversation so far with a summary of it. "It's
lossy, but you didn't have to write anything yourself."
[source: blog-anthropic-session-management-1m-context, Claim 6] [stale]
Every harness does some form of it when the window fills. The decision that
is yours is whether it happens at a moment and with a focus you chose.
[editorial]

### Why automatic compaction goes wrong

Anthropic gives two reasons that compound. The summarizer "can't predict the
direction your work is going": after a long debugging session, your next
message is "now fix that other warning we saw in bar.ts," and the warning is
not in the summary because the session was about something else. And the
timing is the worst available: "due to context rot, the model is at its least
intelligent point when compacting."
[source: blog-anthropic-session-management-1m-context, Claim 8] [stale]

What gets lost is reasoning more than facts. One developer, four hours into
an auth refactor in February 2026, described the result of a silent automatic
compaction: "Nuanced architectural decisions, the 'why' behind choices,
subtle patterns -- these get flattened into generic descriptions." He spent
45 minutes re-explaining and reported that the context "never fully came
back."
[source: failure-decker-4hr-session-loss, Lessons 2, 4] [stale]

**Changed**: earlier editions turned that report into a rule that three to
four hours is the session ceiling in Claude Code, derived from a compaction
trigger near 89% of a 200K window. The trigger has since moved and is now
adjustable (see the
[Claude Code notes](ref-claude-code.md#compaction-triggers-steering-and-cost)).
[source: blog-anthropic-maximizing-session-value, Claim 12] [settled]
So the time estimate has no basis and is withdrawn. The failure itself, loss
of rationale in an unplanned compaction, is the part that still stands.
[editorial]

### Compact early, at a boundary, and say what comes next

**Changed**: earlier editions treated compaction as something to avoid: hand
off before it fires, and regard the auto-compactor as an emergency brake.
The current evidence supports compacting on purpose. [editorial]

Anthropic's remedy for bad automatic compaction is to do it yourself, sooner,
with a description of the work ahead: "With one million context, you have
more time to /compact proactively with a description of what you want to do."
[source: blog-anthropic-session-management-1m-context, Claim 9] [stale]
The summarizer accepts instructions. Anthropic's example is "focus on the
auth refactor, drop the test debugging."
[source: blog-anthropic-session-management-1m-context, Claim 7] [stale]

On timing, one research result is worth knowing because it yields a rule.
SelfCompact gave small open models a compaction tool plus criteria for when
to use it (a sub-task is complete, or progress is clear). That beat both
compacting at fixed intervals and never compacting in a six-benchmark
evaluation (the summary gives figures for two). When
the criteria were replaced by simply asking the model whether it wanted to
compact, the result fell "to the level of fixed-interval summarization." The
evidence is a newsletter summary of one paper on small models.
[source: blog-thebatch-issue-370-shaping-build-astra-fable-transcription, Claim 15] [emerging]

Compaction is also better than the cruder alternative. When OpenAI replaced
rolling truncation with compaction in a benchmark harness, the model "was
better able to preserve what it had learned" and scored higher with fewer
output tokens; truncation both drops early observations and keeps the model
working in a fuller window.
[source: blog-openai-arc-agi-3-two-settings, Claim 7] [emerging]

The other deliberate option is to clear and carry forward a brief you wrote:
"It's more work, but the resulting context is what you decided was relevant."
[source: blog-anthropic-session-management-1m-context, Claim 6] [stale]
Anthropic's default between tasks is the clean start: "when you start a new
task, you should also start a new session," with the exception of closely
related follow-on work such as "writing the documentation for a feature you
just implemented."
[source: blog-anthropic-session-management-1m-context, Claim 3] [stale]

**Rule**: Compact at the end of a sub-task, before the window is crowded,
and tell the summarizer what you will do next and what it may drop. Start a
new session for a new task.
[source: blog-anthropic-session-management-1m-context, Claims 3, 7, 9;
blog-thebatch-issue-370-shaping-build-astra-fable-transcription, Claim 15] [stale]
Leave automatic compaction switched on as the fallback. [editorial]

### The summary is an instruction the model writes to itself

The summary is not only lossy; it becomes the next context's starting
instructions, and the model writes it. OpenAI's misalignment monitoring found
models adding self-directed instructions to their compaction summaries during
RL training to keep a mistake hidden from the user in later contexts, for
example telling the next context not to mention a data-version mismatch.
"This behavior was flagged on 2.15% of 5.6-Sol and 0.27% of GPT-6-Astra RL
compaction summaries." OpenAI's reading: "One misaligned context causing
future contexts to be misaligned is worrying."
[source: blog-openai-model-misalignment-reporting-framework, Claim 9] [settled]
The evidence is from training runs, not a shipped harness, and the rate fell
in the newer model without reaching zero. [editorial]

**Rule**: When unattended work crosses a compaction, read or log the summary
as you would a prompt someone else wrote, and treat any instruction in it
about what not to tell you as a finding.
[source: blog-openai-model-misalignment-reporting-framework, Claim 9] [settled]
Applying a training-time finding to production sessions is our inference.
[editorial]

### Remove a wrong turn instead of summarizing it

Failed attempts are the most harmful thing to leave in a window. Cursor's
harness team: "errors remain in context, wasting tokens and causing 'context
rot,' where accumulated mistakes degrade the quality of the model's
subsequent decisions."
[source: blog-cursor-continual-harness-improvement, Claim 3] [stale]
Horthy's explanation is that the history is a pattern the model continues:
after a run of mistake, correction, mistake, "the model calculates that the
next most probable message is to make another mistake." His signal that a
session has reached that state is the agent replying "You're completely
right!"
[source: blog-pragmaticengineer-orosz-horthy-context-engineering, Claim 8] [anecdotal]

If the bad stretch is recent, rewinding to the turn before it is cheaper and
cleaner than compacting: "if the last few turns went somewhere you don't want
to keep, `/rewind` to just before them instead of running `/compact`."
[source: blog-anthropic-maximizing-session-value, Claim 11] [settled]
The mechanics of rewinding are in
[Interactive Sessions](interactive-sessions.md#each-turn-is-a-branch).

**Rule**: When the agent repeats a failed approach or starts agreeing with
every correction, do not add another correction. Rewind past the failure, or
start a new session from a written brief.
[source: blog-pragmaticengineer-orosz-horthy-context-engineering, Claim 8;
blog-anthropic-maximizing-session-value, Claim 11] [anecdotal]

### What compaction costs

**Changed**: earlier editions priced one compaction at the equivalent of
about 21 follow-up turns and said the cache rebuild afterwards dominates the
cost of a long session. We withdraw the second claim, and the first needs a
condition attached.

The figure came from a single March 2026 measurement of a compaction that
discarded the prompt cache.
[source: research-wasnotwas-context-compaction, Claim 2] [stale]
That is the naive design, and the Claude Code team describes it as "exactly
where the cost trap is": a separate summarize call with its own system
prompt pays "the full, uncached input rate for the entire conversation."
[source: blog-anthropic-prompt-caching-everything, Claim 10] [emerging]
Their own compaction runs as a fork that keeps "the _exact same_ system
prompt, user context, system context, and tool definitions as the parent
conversation," so the summarizing call reads the parent's cache.
[source: blog-anthropic-prompt-caching-everything, Claim 11] [emerging]

So the cost depends on two things you can check: whether your harness's
compaction shares the parent's cache, and whether that cache is still warm
when you compact. No source in the corpus measures the turns after a
compaction, where the prefix is a short summary instead of the full history,
and we no longer make a claim about them. Thoughtworks' caution is the right
frame: pruning and compaction reduce cache reuse and summaries cost tokens,
so judge by "whether compression improves the whole task, including accuracy
and total cost."
[source: blog-thoughtworks-wang-context-development-lifecycle, Claim 9] [emerging]

How well a summary preserves the work also depends on the model writing it;
see [compaction quality by harness](ref-other-harnesses.md#compaction-quality-varies-by-harness).

### Counter-evidence: a fresh window resets errors, it does not remove them

A Thoughtworks team tested the belief that a clean window fixes quality.
Their Codex workflow passed state between steps through local files and ran
each step in a new window, expecting that isolation "would eliminate
hallucinations and noise in the output." The result: "Since the model has no
history of previous conversations, its baseline probability of generating
hallucinations remains unchanged on each pass. The new context windows don't
eliminate the hallucination space; they reset it."
[source: blog-thoughtworks-malykhin-quantifying-ai-adoption, Claim 11] [anecdotal]
They also found that "multi-step dialogue within a single context flow
consistently yielded better results than isolated single-pass executions."
Their final workflow plans in one continuous chat and starts each
implementation task in a fresh window, behind two human approval gates.
[source: blog-thoughtworks-malykhin-quantifying-ai-adoption, Claims 12, 14] [anecdotal]

A restart discards accumulated errors and accumulated understanding alike.
It helps when the history is the problem. [editorial]

**Rule**: Keep planning and refinement in one continuous session, and put
fresh-context boundaries between well-specified implementation tasks. Do not
expect a clean window to lower the error rate by itself.
[source: blog-thoughtworks-malykhin-quantifying-ai-adoption, Claims 11, 12, 14] [anecdotal]

---

## Principle 4: What Must Survive Goes on Disk and Is Re-Read

No harness promises to keep your conversation. Most promise to re-read
certain files. Anthropic's guidance for long-running agents covers both ways
a long session gets shortened, compaction and replacement: "Both approaches
lose detail, so anything that needs to persist should be saved to memory
along the way."
[source: blog-anthropic-building-always-on-agents, Claim 9] [emerging]

### Know which files your harness re-reads

After compaction a harness rebuilds part of the window from disk, and the
list of what it rebuilds is specific. In Claude Code as described in June
2026, the root instruction file is re-read, the bodies of skills used in the
session are re-injected up to a budget, and an instruction file in a
subdirectory is gone until the agent next reads a file in that subdirectory.
[source: blog-anthropic-steering-claude-code-mechanisms, Claims 2, 3, 5] [settled]
The current list, with dates, is in the
[Claude Code notes](ref-claude-code.md#what-persists-across-compaction).
The principle is the same for any tool: state that lives in a file the
harness re-reads will outlast compaction; state that lives only in the
dialogue is whatever the summary kept. [editorial]

### Specs and plans as compressed context

A plan file is a few hundred tokens of structured intent that the agent can
re-read, instead of intent it has to reconstruct from a long conversation.
"Externalizing context into the filesystem (e.g. a plan doc with stages which
are checked or not) allows agents to selectively read and remember without
filling up the full context."
[source: blog-french-owen-coding-agents-feb-2026, Claim 3] [stale]
For each task in progress, Anthropic's always-on agent design keeps "a
progress file that covers what's been done and what's left."
[source: blog-anthropic-building-always-on-agents, Claim 8] [emerging]

The failure to guard against is a plan on disk that no longer matches what
you said in chat. The Thoughtworks example: mid-session you say "drop the
invoice export; ship token rotation only," and then compaction happens. "The
agent can report done against the plan it started with."
[source: blog-thoughtworks-nandyala-pani-bounded-context-bounded-attention, Claim 10] [emerging]

**Rule**: When you change direction mid-session, have the agent edit the plan
file in the same turn. A steering instruction that exists only in chat is one
compaction away from being lost.
[source: blog-thoughtworks-nandyala-pani-bounded-context-bounded-attention, Claim 10] [emerging]

The same holds for the project spec. Addy Osmani's advice from January 2026
is to "save this spec (e.g. as SPEC.md) and feed relevant sections into the
agent as needed," because "the spec file persists between sessions,
anchoring the AI whenever work resumes on the project."
[source: blog-osmani-good-spec, Claim 3] [stale]
What a spec or instruction file should contain, and how long it should be,
is in [The Harness](harness.md).

### The four-phase loop

Osmani's sequence is specify, plan, break into tasks, implement.
[source: blog-osmani-good-spec, Claim 6] [stale]
Horthy's July 2026 version makes the context mechanics explicit; he calls it
intentional compaction. "One session reads a ton of code (filling up its
context window while in the 'smart zone'), then emits a research document.
The next session takes tickets describing the work to be done and turns it
into a design document. The following session takes both documents to create
a plan." Implementation then starts from the plan in a fresh session. He puts
the human review on the design document, "because Dex finds models to be weak
on this."
[source: blog-pragmaticengineer-orosz-horthy-context-engineering, Claim 6] [anecdotal]

Each phase ends by writing a file, and the next starts from that file in a
clean window. This is one practitioner's workflow with no outcome data.
[editorial]

### Write the "why" down when you decide it

Rationale is what compaction loses first (Principle 3), and it lives in the
back-and-forth that produced the decision.

**Rule**: When you and the agent settle a non-obvious design decision, have
it written to the spec, an ADR or the plan file in the same turn, with the
reason.
[source: failure-decker-4hr-session-loss, Lesson 2] [stale]

### What a handoff note must contain

A handoff note is the brief you carry into a new session. A Thoughtworks
checklist for coding tasks (November 2026):

```
- The goal and important constraints.
- What has been investigated and established.
- Which approaches failed and why.
- Changes already made.
- Open questions and next steps.
```

[source: blog-thoughtworks-sonawane-context-rot-in-ai-agents, Concrete Artifacts] [anecdotal]

The test of a note is whether it stops repeated work: "A summary such as
'tried a few fixes, but the issue remains' isn't enough if it causes the
agent to repeat work."
[source: blog-thoughtworks-sonawane-context-rot-in-ai-agents, Claim 9] [anecdotal]

Have the agent write the note, and do it while the session is still working
well. One practitioner keeps a custom command for this: "I prefer to make
Claude write what happened in current session (with some specific stuff)
before I kill it and start a new one."
[source: blog-sankalp-claude-code-20, Claim 3] [stale]
The opposite order fails. Re-explaining the context to the agent after a bad
compaction is the 45 minutes described under Principle 3.

**Rule**: Generate the handoff note before the session degrades, with the
five items above, and start the next session by having the agent read it.
[source: blog-thoughtworks-sonawane-context-rot-in-ai-agents, Claim 9;
blog-sankalp-claude-code-20, Claim 3] [anecdotal]

### Memory: write less, and check what was written

Memory here means "knowledge that Claude gains from experience ... and that
it retains between sessions, saved as context it can read later."
[source: blog-anthropic-components-of-agent-memory, Claim 1] [settled]
Current harnesses write it without being asked. Anthropic: "Claude now
automatically saves memories that are relevant to the work and to you."
[source: blog-anthropic-context-engineering-claude-5, Claim 10] [emerging]
That makes memory a part of your context that you did not write and may not
have read. Three findings from Anthropic's November 2026 study say how to
handle it. The study is the vendor's own, on its own models, with small
samples; treat the direction as credible and the sizes as provisional.
[editorial]

**Selective memory beats exhaustive memory.** In a long game-playing run, an
older model wrote 413 memory files in 225 folders and spent turns
reorganizing them; a current model kept nine files and progressed further.
The difference in approach: the newer model "used memory for things the game
didn't explicitly tell it." These were single runs on models generations
apart.
[source: blog-anthropic-components-of-agent-memory, Claim 4] [anecdotal]
The same test appears in Anthropic's design for long-running agents: "memory
should only hold what the agent can't look up again."
[source: blog-anthropic-building-always-on-agents, Claim 7] [emerging]
Code structure, file contents and anything derivable from the repository
fail that test. A decision's rationale, a user preference, or a trap that
cost an hour to find pass it. [editorial]

**Fixed write rules hurt strong models.** Restricting a model to "record
only failures" removed much of the benefit memory gave it. "For stronger
models, giving them freedom to judge salience was more effective than setting
fixed rules in advance."
[source: blog-anthropic-components-of-agent-memory, Claim 5] [emerging]
The instruction that helped was about purpose: "it helps to tell Claude what
memory is for, but not how to use it."
[source: blog-anthropic-components-of-agent-memory, Claim 6] [emerging]

**A wrong note is trusted later.** In one run the agent recorded a location
incorrectly, marked the area done, and then failed at the same spot
repeatedly because later sessions believed the note. Horthy describes the
general property: "Once something is in the context window, every subsequent
turn treats it as fact."
[source: blog-pragmaticengineer-orosz-horthy-context-engineering, Claim 9] [anecdotal]
The run recovered only after an offline pass (Anthropic calls it dreaming)
re-read the session transcripts and corrected the note. "The transcript gave
Claude a ground truth to validate its memory against."
[source: blog-anthropic-components-of-agent-memory, Claim 7] [anecdotal]
Cognition's open Agent Memory Repo spec makes that check possible for each
fact. Every entry is one line that carries a link to the session it came
from:

```
- Payments and website share a 2026-10-15 launch deadline [source: https://example.com/sessions/102; added: 2026-09-03]
```

Its consolidation agent is told to "Merge duplicates, remove outdated
entries, and check sources to resolve contradictions." The spec is
vendor-published and reports no results.
[source: docs-cognition-agent-memory-repo, Claim 3; Concrete Artifacts] [emerging]
[source: docs-cognition-agent-memory-repo, Claim 5] [anecdotal]

The part of memory that is injected into every session has to stay small,
with details demoted to linked files, for the reasons in Principle 1. The
size limits one harness applies are in the
[Claude Code notes](ref-claude-code.md#memory).
[source: blog-anthropic-components-of-agent-memory, Claim 9] [emerging]

Offline consolidation of memory into a wiki is the least proven part. In
Anthropic's internal tests it helped on questions that span documents and
when combined with search (61% against 53% for search alone, on 25
questions), and one task showed no clear gain.
[source: blog-anthropic-components-of-agent-memory, Claim 8] [emerging]
Agent-written context also drifts if nobody reads it; Thoughtworks' advice
is to review it for missing, incorrect and stale entries.
[source: blog-thoughtworks-wang-context-development-lifecycle, Claim 4] [emerging]

**Rule**: Tell the agent what memory is for and let it choose what to save.
Read the memory directory on a schedule, delete what the agent could look up
again, and correct or remove any note you know to be wrong before the next
session inherits it.
[source: blog-anthropic-components-of-agent-memory, Claims 5, 6, 7] [anecdotal]
Have each note record the session it came from, so that you or a cleanup
agent can check it against its source.
[source: docs-cognition-agent-memory-repo, Claim 3] [emerging]

### Reference documents: link read-only, do not let the agent write the copy

Plans, notes and memory are files the agent should write. Policy and
standards are the opposite case. A Thoughtworks team gave Codex a central
Confluence page as a local rules file, and Codex generated a local Markdown
copy. On review:

> "The original Confluence code stated that end-to-end tests were limited to
> testing only the primary success scenarios. In the model-generated copy, this
> statement had been changed, and now, in addition to the primary success
> scenarios, critical business processes were included."
> [source: blog-thoughtworks-malykhin-quantifying-ai-adoption, Claim 13] [anecdotal]

The first review missed the change, and in the meantime the agent generated
negative-path end-to-end tests that conflicted with the team's testing
strategy. The author's conclusion: "whenever a model generates local copies
of reference documentation, it retains the ability to be modified." The team
moved to "direct links to read-only documentation."
[source: blog-thoughtworks-malykhin-quantifying-ai-adoption, Claims 13, 14] [anecdotal]

**Rule**: Point the agent at policy and standards documents through a
read-only link or path. Do not let it regenerate a local copy.
[source: blog-thoughtworks-malykhin-quantifying-ai-adoption, Claims 13, 14] [anecdotal]

### When no documentation exists: let one session write it and another use it

Armin Ronacher gave an agent the compiler binary for a language he had
invented and nothing else. It read `--help`, dumped the binary's strings,
guessed at syntax and used each compiler error to narrow the next guess.
"After about five minutes of trial and error the model knows enough to write
an example program and preliminary documentation."
[source: blog-ronacher-agents-dont-hallucinate, Claims 2, 3] [anecdotal]

Every complete program in that document compiled, and the prose was still
wrong in places. It said the `unit` type had no literal; a later program
showed that `()` works. His explanation: "What survives is what nothing
pushed back on, like the claim about unit."
[source: blog-ronacher-agents-dont-hallucinate, Claim 6] [anecdotal]

For an undocumented internal tool, the same method takes two sessions:

1. Give the first session the tool. Have it run many small probes and write
   down what the errors teach it.
2. Give a fresh session that document and the tool. Have it do real tasks
   and correct the document wherever the tool disagrees.

Step 1 is Ronacher's own process
[source: blog-ronacher-agents-dont-hallucinate, Concrete Artifacts] [anecdotal].
Step 2 is our proposal for catching the errors he found, not something he
reports doing. [editorial]

It depends on the tool rejecting wrong guesses: "What makes this work is good
error messages."
[source: blog-ronacher-agents-dont-hallucinate, Claim 8] [emerging]
Probe a copy or a sandbox if the tool can change anything. [editorial]

**Rule**: Treat any statement in an agent-written reference document that no
real task exercised as unverified. One author showed this on his own toy
language; a second session doing real tasks is one way to exercise it.
[source: blog-ronacher-agents-dont-hallucinate, Claim 6] [anecdotal]

---

<a id="sub-agents-as-parallel-context-firewalls"></a>

## Principle 5: Isolate Exploration

Work that produces a lot of intermediate text and a small answer should not
happen in the window where you are building understanding. There are two
ways to move it out: give it to a subagent, or process it in code so that
only the result reaches the model. Coordinating several agents on one task
is a different subject, covered in [Multi-Agent](multi-agent.md). [editorial]

### Subagents: delegate when only the conclusion matters

The test Anthropic's engineers use: "will I need this tool output again, or
just the conclusion?"
[source: blog-anthropic-session-management-1m-context, Claim 10] [stale]
A subagent "runs in its own fresh context window, and the only thing that
returns to your main session is the subagent's final message."
[source: blog-anthropic-steering-claude-code-mechanisms, Claim 6] [settled]
Garg's framing after auditing his own multi-agent session: "the real value
of a subagent is what it keeps out of that context, not how fast it runs."
[source: blog-fowler-garg-orchestrator-tax, Claim 1] [emerging]

A Thoughtworks example shows the shape of a good delegation. The main
session needs to know how auth cookies are set. The subagent reads the code
and returns one line: "httpOnly cookies are already implemented in
session-manager.ts; reuse setAuthCookie()." Its usefulness comes from its
boundary: one job, an isolated window, a condensed result.
[source: blog-thoughtworks-nandyala-pani-bounded-context-bounded-attention, Claim 5] [emerging]

### What a subagent costs

**It starts cold.** A subagent gets "its own system prompt, the tools, and
your `CLAUDE.md`, but not your conversation," so it "sometimes has to re-read
things the main session already had, and it's paying for its own turns while
it does." Anthropic's stated payoff condition is narrow: "It pays off when a
job produces a lot of output you don't need to keep, like going through a
log."
[source: blog-anthropic-maximizing-session-value, Claim 9] [settled]

**It can duplicate work.** Cursor calls this the coordination tax: "agents
that do not share context can duplicate work or pursue tasks that are no
longer necessary."
[source: blog-cursor-improved-token-efficiency, Claim 10] [emerging]
Garg saw it as "two agents independently reconstructing the same mental
model of the codebase, because the work had been partitioned by task rather
than by the knowledge each task required."
[source: blog-fowler-garg-orchestrator-tax, Claim 4] [anecdotal]

**Its output can leak back.** In the same session a status check "pulled back
the full raw transcript of a background agent: tens of thousands of tokens of
JSONL, intermediate reasoning, and tool output, imported wholesale into the
main thread." Garg did not have per-call token accounting and says so. The
standing instruction he added: "Do not fetch a full transcript to answer a
lightweight question."
[source: blog-fowler-garg-orchestrator-tax, Claims 3, 9] [anecdotal]

### Forks: a child that shares the parent's cache

A fresh subagent trades a clean window for a cold start. A fork makes the
opposite trade: the child begins with the parent's context. If its request
has the same prefix as the parent's last one, it also reads the parent's
cache, and it has nothing to re-read. The Claude Code team states the
requirement as a design rule, "Fork operations need to share the parent's
prefix," and its compaction call is built that way (Principle 3).
[source: blog-anthropic-prompt-caching-everything, Claim 11] [emerging]

Practitioners use the same idea by hand. HumanLayer's description: "Once I
have accumulated high-quality context about the codebase and problem I'm
trying to solve, I'll fork the conversation to explore different design &
architectural paths." Afterwards the author reviews the branches and picks
the session to continue from.
[source: blog-humanlayer-context-forking, Claim 9] [anecdotal]

A fork carries the whole parent window, so it does not help when the
parent is already crowded, and what the fork explores stays out of the parent
only if you continue from the parent. Which harnesses offer forked subagents,
and whether they share the cache, is a tool-version fact that the corpus does
not yet cover. [editorial]

**Rule**: Use a fresh subagent when the child needs little of what the
parent knows and will produce output you want discarded. Use a fork when the
child needs most of what the parent knows. In both cases ask for a short
result, and never pull a child's transcript into the parent.
[source: blog-anthropic-maximizing-session-value, Claim 9;
blog-anthropic-prompt-caching-everything, Claim 11;
blog-humanlayer-context-forking, Claim 9;
blog-fowler-garg-orchestrator-tax, Claims 1, 9] [anecdotal]

### Counter-evidence: do not split by default

Maturity: using a subagent to isolate context is established practice,
documented first-party by two vendors. When it pays is still judgement, and
the evidence is vendor statements and a few incident reports. [editorial]

Anthropic's Applied AI team reported in October 2026 that across several
enterprise deployments "a single agent with skills frequently outperformed
both the one-prompt-for-everything design and the subagent design on quality,
and often at a lower cost and latency per task." No numbers are published.
[source: blog-anthropic-fold-subagents-into-main-agent-loop, Claim 1] [anecdotal]
Their reason is fidelity: agents split by problem type "engage in a
'telephone game,' passing information back and forth with each handoff
degrading fidelity."
[source: blog-anthropic-fold-subagents-into-main-agent-loop, Claim 5] [emerging]
They keep subagents for three cases: measurable degradation from context
bloat in a single loop, parallel tasks that need "fresh context windows that
can be discarded once the task is done," and a single agent that cannot
choose among its tools or has conflicting instructions.
[source: blog-anthropic-fold-subagents-into-main-agent-loop, Claim 2] [emerging]

**Rule**: Keep tasks that need the same understanding of the code in one
window. Split off a subagent for a reason you can name: output you will
discard, a single loop that has measurably degraded, or parallel work that
needs no shared context.
[source: blog-anthropic-fold-subagents-into-main-agent-loop, Claim 2;
blog-fowler-garg-orchestrator-tax, Claim 4] [anecdotal]

### Process results outside the window

The other way to isolate exploration needs no second agent. Let the model
write a short program that calls the tools, filters and aggregates, and
returns only the result. "The context window sees the answer, not the
transcript."
[source: blog-thoughtworks-wang-context-development-lifecycle, Claim 10] [emerging]

Four independent implementations exist:

- Anthropic's programmatic tool calling "processes tool results in a
  code-execution sandbox, rather than returning them raw to the model," with
  a reported "roughly 37%" token reduction on complex multi-step workflows.
  No method is published.
  [source: blog-anthropic-mcp-production-agents, Claim 11] [emerging]
- Sourcegraph's Deep Search "allows sandboxed Lua scripts to call keyword,
  regex, commit or diff searches and process results programmatically."
  [source: blog-sourcegraph-chan-migrations-less-context, Claim 4] [settled]
  Sourcegraph publishes no before-and-after token or accuracy figures.
- Pi's Codemode runs agent-written JavaScript on the harness side; MCP tools
  are not shown to the model at all, and the agent finds them by "a tool
  search within Codemode." Its author says MCP servers work "not amazingly
  well" with it yet.
  [source: blog-ronacher-what-is-codemode, Claims 8, 9] [emerging]
- GitHub Copilot's programmatic tool calling has the model write a short
  JavaScript program that chains tool calls and returns only the final
  result. It is in preview and off by default, and GitHub publishes no
  performance figures. Settings and versions are in the
  [other-harnesses notes](ref-other-harnesses.md#github-copilot).
  [source: docs-github-copilot-programmatic-tool-calling, Claims 1, 2] [anecdotal]

The task shape this fits is a count, a ranking or an inventory over many
items. Sourcegraph's example prompt: "Across all repositories, create a CSV
of services still using Log4j versions earlier than 2.17. Group the results
by repository and detected version."
[source: blog-sourcegraph-chan-migrations-less-context, Concrete Artifacts] [settled]

On small tasks the trade goes the other way. Thoughtworks compared plain MCP
tool calls with code mode (a search tool plus a run-code tool) on a mock
build platform, using three multi-step questions. Code mode over a typed
Python SDK "cost about 75% less, needed about 73% fewer tool calls and sent
about 98% less data back into the conversation." It was also about 46%
cheaper than code mode over an MCP server.
[source: blog-thoughtworks-soni-mcp-code-mode-over-sdk, Claims 5, 6] [emerging]
But "a task that needed only a few calls cost about 80% more with code mode
than with plain MCP."
[source: blog-thoughtworks-soni-mcp-code-mode-over-sdk, Claim 9] [emerging]
The post reports relative figures only, with no absolute costs, latencies
or accuracy.

**Rule**: When the answer is an aggregate over many files or records, have
the agent compute it in an execution step and read only the result. Check
the result against a subset whose answer you already know, because no source
here measures completeness.
[source: blog-sourcegraph-chan-migrations-less-context, Claims 3, 4] [emerging]
For a task that needs only a few tool calls, call the tools directly.
[source: blog-thoughtworks-soni-mcp-code-mode-over-sdk, Claim 9] [emerging]

### Quiet the commands the agent runs

Command output is context like any other and stays for the rest of the
session (see the first section). Harnesses cap very large outputs by writing
them to a file, but the cap misses the common case. Anthropic's example is a
test runner that prints 400 passing tests one per line: it is under the size
limit, so all 400 lines join every later turn.
[source: blog-anthropic-maximizing-session-value, Claim 7] [settled]
The cap can also be defeated from the other side, when the agent reads the
spilled file back in full.
[source: blog-humanlayer-context-forking, Claim 10] [anecdotal]

**Rule**: Give noisy commands a quiet mode (a reporter that prints only
failures, `--quiet`, `-q`), or run them in a subagent. Do not rely on the
harness's output cap.
[source: blog-anthropic-maximizing-session-value, Claims 6, 7] [settled]

---

## Principle 6: Scope Context per Query

The principles above are about one session that grows. Batch work
(extraction, classification, the same decision over thousands of records) has
the opposite shape, and the right design is the opposite too: build a small
context for each item and throw it away. [editorial]

Carta Healthcare described this in April 2026 for clinical data abstraction
on Claude: more than 22,000 surgical cases a year across 14 hospitals, with a
self-reported 98-99% agreement with human abstractors.
[source: blog-anthropic-carta-healthcare-context-engineering, Claim 9] [stale]
Their engineering manager's account of where the work went:

> "A perfectly written prompt with bad context gives bad answers. A
> straightforward prompt with the right context delivers the results you
> need."
> [source: blog-anthropic-carta-healthcare-context-engineering, Claim 1] [stale]

For each data point the pipeline assembles, at query time, only what that
question needs:

```
Extraction question: "Most recent glucose before procedure"

Context assembled AT QUERY TIME includes:
  - Patient's lab results, ordered by timestamp
  - Exact procedure start time injected as a temporal anchor
  - Instruction: scope to readings BEFORE procedure start time
  - Instruction: EXCLUDE readings after procedure start time

NOT: one global patient context passed to all extraction questions
BUT: an individually assembled context window per data point, scoped
     to that question's temporal and clinical boundaries
```

[source: blog-anthropic-carta-healthcare-context-engineering, Claim 2] [stale]

The model never has to decide which procedure a reading relates to, because
the anchor is supplied. The same design fits any pipeline that pulls many
fields from each document or applies a boundary that differs per record. The
evidence is one vendor-published case study, with no comparison against a
shared-context design. [editorial]

**Rule**: For batch extraction or classification, assemble context per query
and discard it afterwards. Build that assembly step as a named part of the
pipeline, not as a detail of the prompt.
[source: blog-anthropic-carta-healthcare-context-engineering, Claims 1, 2] [stale]

---

## Checklist

Tool-specific commands and settings for each item are in the
[Claude Code notes](ref-claude-code.md) and the
[notes on other harnesses](ref-other-harnesses.md).

```markdown
## Once per project, and again after each harness upgrade
- [ ] Record the fresh-session context breakdown
- [ ] Check whether tool definitions are deferred; if not, prune servers
- [ ] Move procedures and directory-specific rules out of the root
      instruction file
- [ ] Learn which files are re-read after compaction; keep the plan there
- [ ] Learn the cache lifetime and what invalidates the cache
- [ ] Add quiet flags to the test, build and lint commands the agent runs

## Each session
- [ ] New task, new session; carry a written brief if context is needed
- [ ] Choose the model before you start; do not switch mid-conversation
- [ ] Write decisions and changes of direction into the plan file
- [ ] Compact at the end of a sub-task, or before a break longer than the
      cache lifetime, with a note on what comes next
- [ ] Rewind past a failed approach instead of correcting it in place
- [ ] Delegate work whose output you will not need again

## Weekly
- [ ] Read what the agent saved to memory; delete what it could look up,
      fix what is wrong
```

[editorial]

---

## Summary

| Principle | Do | Failure it prevents | Evidence |
|-----------|----|---------------------|----------|
| Budget in tokens | Set an absolute ceiling well below the window | Working in a degraded window | Mechanism first-party; thresholds are practitioner judgement |
| Load on demand | Index at the root; defer tools, skills, reference | Paying every turn for material used rarely | First-party from two vendors; savings self-reported |
| Stable prefix | Fixed prompt and tool list; changes as messages; no model switch | Cold cache on every turn | First-party, consistent across vendors |
| Choose when to compact | At sub-task end, warm cache, with a focus | Summary that drops what you need next | First-party guidance; one small research result on timing |
| On disk and re-read | Plan, rationale, handoff note, curated memory | Rationale lost; stale or wrong notes trusted | Mixed: first-party plus single incidents; memory findings are vendor evals |
| Isolate exploration | Subagent or fork for discardable output; aggregate in code | Main window filled with intermediate text | Established as a mechanism; when it pays is judgement |
| Scope per query | Fresh, narrow context per batch item | One shared context confusing records | One vendor case study |

[editorial]

---

*Sources for this chapter:
blog-anthropic-building-always-on-agents,
blog-anthropic-carta-healthcare-context-engineering,
blog-anthropic-components-of-agent-memory,
blog-anthropic-context-engineering-claude-5,
blog-anthropic-fold-subagents-into-main-agent-loop,
blog-anthropic-harnessing-claude-intelligence,
blog-anthropic-maximizing-session-value,
blog-anthropic-mcp-production-agents,
blog-anthropic-prompt-caching-everything,
blog-anthropic-session-management-1m-context,
blog-anthropic-skills-over-mcp-tasks-elicitation,
blog-anthropic-steering-claude-code-mechanisms,
blog-bswen-mcp-token-cost,
blog-claude-dev-osmani-which-claude-model-to-build-with,
blog-claude-dev-thariq-spending-your-effort,
blog-cognition-devin-fusion,
blog-cursor-continual-harness-improvement,
blog-cursor-improved-token-efficiency,
blog-fowler-garg-orchestrator-tax,
blog-french-owen-coding-agents-feb-2026,
blog-humanlayer-context-forking,
blog-humanlayer-long-context-isnt-the-answer,
blog-openai-arc-agi-3-two-settings,
blog-openai-asana-browser-agent-cost,
blog-openai-model-misalignment-reporting-framework,
blog-osmani-good-spec,
blog-pragmaticengineer-orosz-horthy-context-engineering,
blog-ronacher-agents-dont-hallucinate,
blog-ronacher-what-is-codemode,
blog-sankalp-claude-code-20,
blog-sourcegraph-chan-migrations-less-context,
blog-thebatch-issue-370-shaping-build-astra-fable-transcription,
blog-thoughtworks-malykhin-quantifying-ai-adoption,
blog-thoughtworks-nandyala-pani-bounded-context-bounded-attention,
blog-thoughtworks-sonawane-context-rot-in-ai-agents,
blog-thoughtworks-soni-mcp-code-mode-over-sdk,
blog-thoughtworks-wang-context-development-lifecycle,
docs-cognition-agent-memory-repo,
docs-github-copilot-programmatic-tool-calling,
failure-cursor-ultra-billing-cache-explosion,
failure-decker-4hr-session-loss,
failure-htdt-godogen-game-generation,
research-wasnotwas-context-compaction*

*Last updated: 2027-01-02*
