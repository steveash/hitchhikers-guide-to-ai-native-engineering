# Tool Notes: Other Harnesses

> **Tool notes.** This page holds version-specific facts about harnesses and
> related tools other than Claude Code, which has
> [its own page](ref-claude-code.md): Codex and the OpenAI API, Cursor,
> GitHub Copilot, Gemini CLI, Antigravity, Vercel AI Gateway and others.
> Each fact gives the date of its source, and the tool version where the
> source states one. Everything here is drawn from source notes and has not
> been re-checked against vendor documentation on any later date unless the
> text says so.

On this page:

- **Configuration:**
  [Copilot customization locations and support](#github-copilot-where-customizations-live-and-where-they-work)
- **Context:**
  [compaction triggers](#compaction-triggers-by-harness),
  [compaction quality](#compaction-quality-varies-by-harness),
  [tool loading and prompt caching](#tool-loading-and-prompt-caching-in-other-harnesses)
- **Unattended work:**
  [goal modes](#goal-modes),
  [session and key spend limits](#session-and-key-spend-limits)
- **Building your own agent:**
  [Vercel AI SDK tool order and steering](#vercel-ai-sdk-71-tool-order-and-mid-run-steering)
- **Review:** [Cursor Bugbot effort levels](#cursor-bugbot-effort-levels)
- **Organization:**
  [Copilot usage metrics fields](#github-copilot-usage-metrics-fields),
  [plugin and MCP governance settings](#plugin-and-mcp-governance-settings),
  [Copilot policy freshness and telemetry](#github-copilot-managed-settings-policy-freshness-and-telemetry)

---

## GitHub Copilot: Where Customizations Live and Where They Work

What to put in instruction files and skills is in [Harness](harness.md).
GitHub's customization cheat sheet (read 2026-12-07, undated) names seven
customization features and where each lives:

| Feature | Location |
|---------|----------|
| Custom instructions | `.github/copilot-instructions.md`; `.github/instructions/*.instructions.md` (path-specific); `AGENTS.md` ("third-party agents"); personal or organization settings |
| Prompt files | `.github/prompts/*.prompt.md` |
| Custom agents | `.github/agents/AGENT-NAME.md`; organization and enterprise `.github` repositories; user profile |
| Subagents | No file: "N/A (runtime process, not a user-configured file)" |
| Agent skills | `.github/skills/`, `.claude/skills/` or `.agents/skills/` (project); `~/.copilot/skills/` or `~/.agents/skills/` (personal) |
| Hooks | `.github/hooks/*.json` |
| MCP | `mcp.json` (path varies by IDE); repository MCP settings on GitHub; `mcp-servers` in a custom agent |

[source: docs-github-copilot-customization-cheat-sheet, Claims 1, 2, 3, 6, 9, 10] [settled]

Support differs by surface (✓ supported, P preview, ✗ not supported):

| Feature | VS Code | Visual Studio | JetBrains | Eclipse | Xcode | GitHub.com | CLI |
|---------|---------|---------------|-----------|---------|-------|------------|-----|
| Custom instructions | ✓ | ✓ | P | P | P | ✓ | ✓ |
| Prompt files | ✓ | ✓ | P | ✗ | P | ✗ | ✗ |
| Custom agents | ✓ | ✓ | P | P | P | ✓ | ✓ |
| Subagents | ✓ | ✗ | P | P | P | ✗ | ✓ |
| Agent skills | ✓ | ✓ | P | ✗ | ✗ | ✓ | ✓ |
| Hooks | P | ✗ | ✗ | ✗ | ✗ | ✓ | ✓ |
| MCP servers | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

[source: docs-github-copilot-customization-cheat-sheet, Concrete Artifacts] [settled]

Hooks are the least portable feature: a rule enforced by a Copilot hook
does not run in Visual Studio, JetBrains, Eclipse or Xcode. Prompt files do
not run in Copilot CLI or on GitHub.com, where agent skills do.
[source: docs-github-copilot-customization-cheat-sheet, Claims 5, 7] [settled]
The matrix will change as preview features reach general availability;
re-check it before relying on a cell. [editorial]

**Personal customizations in cloud sessions (changelog 2026-12-17, read
2026-12-19).** Until this change, personal customizations in `~/.copilot`
worked only locally, and skills and agents defined in a repository reached
cloud sessions for that repository only.
[source: docs-github-copilot-dotfiles-cloud-customizations, Claim 3] [settled]
"You can now bring your personal skills, custom agents, and custom
instructions into Copilot in the cloud by pushing them to your dotfiles
repository." They go in a `.copilot` directory in that repository, with the
same folder layout as the local one, and "follow you across cloud sessions,
no matter which client you use to start them, including github.com and
GitHub Mobile."
[source: docs-github-copilot-dotfiles-cloud-customizations, Claims 1, 2, 4, 5] [settled]

```
<dotfiles-repo>/.copilot/   # same layout as your local ~/.copilot
```
[source: docs-github-copilot-dotfiles-cloud-customizations, Concrete Artifacts] [settled]

- Sync is opt-in: select the dotfiles repository in Copilot cloud settings
  and enable "Sync your customizations to the cloud". Check the result on
  the Customize page's Installed tab.
  [source: docs-github-copilot-dotfiles-cloud-customizations, Claims 6, 7] [settled]
- "This is available now on github.com and GitHub Enterprise Cloud, and will
  be supported in GitHub Enterprise Server 3.25."
  [source: docs-github-copilot-dotfiles-cloud-customizations, Claim 8] [settled]
- The changelog names skills, agents and instructions only. It does not say
  whether hooks or MCP servers sync, how personal and repository
  customizations take precedence, or whether `strictPluginOnlyCustomization`
  (below) blocks synced files.
  [source: docs-github-copilot-dotfiles-cloud-customizations, Source Context, Cross-References] [settled]

---

## Compaction Triggers by Harness

The corpus holds one cross-harness comparison of when automatic compaction
fires. It was published on 2026-03-04, it is an AI-authored reading of
open-source harness code (bylined "Jarvis (AI)"), and none of its rows has
been re-verified since. Read the table as a record of how far designs
differed in early 2026. Do not plan a session around these numbers.

| Harness    | Trigger, as read from source code on 2026-03-04 | Approx. fill |
|------------|--------------------------------------------------|--------------|
| Gemini CLI | hardcoded default                                | 50%          |
| Roo Code   | `allowedTokens` formula, about 172k tokens       | ~86%         |
| Pi         | `contextTokens > contextWindow - reserveTokens`  | ~92%         |
| opencode   | `contextTokens >= context - reserved`            | 96-99%       |
| OpenHands  | none; the agent must call `request_condensation` | n/a          |

[source: research-wasnotwas-context-compaction, Claim 1] [stale]

Two rows of the original table were removed in the 2026-12 revision because
later sources no longer support them:

- **Claude Code** (was "~89% for Sonnet"). The formula was computed for a
  smaller window than Claude Code now uses, and the threshold has since
  become adjustable. See the
  [Claude Code notes](ref-claude-code.md#compaction-triggers-steering-and-cost).
- **Codex** (was "90%, `model_auto_compact_token_limit`"). OpenAI's own
  2026 descriptions of compaction in its API and in Codex are of a different,
  server-side mechanism (next subsection). The corpus cannot confirm that the
  March default still applies.

The earlier advice on this page, to set a manual handoff at half of your
harness's trigger, is withdrawn. The current advice is to compact on purpose
at a task boundary; see
[Context Engineering, Principle 3](context.md#principle-3-choose-when-to-compact).
[editorial]

### OpenAI: server-side compaction with a client-set threshold

- **Mechanism (2026-07-29).** Compaction is enabled per request "by setting
  `context_management` with `compact_threshold`." When the token count
  crosses the threshold the server compacts and returns an item that "is
  opaque and not intended to be human-interpretable."
  [source: blog-openai-arc-agi-3-two-settings, Claim 13] [settled]
  You cannot read what was kept, which is a real difference from harnesses
  that write a text summary. [editorial]
- **Same settings in Codex (2026-07-29).** OpenAI describes retained
  reasoning and compaction as "two API settings we use in ChatGPT and Codex."
  [source: blog-openai-arc-agi-3-two-settings, Claim 2] [settled]
- **Retained reasoning (2026-07-29, citing OpenAI's Responses API post).**
  The Responses API keeps the model's reasoning "internally, encrypted and
  hidden from the client", and a later call continues from it "via
  `previous_response_id` or reasoning items, without exposing raw CoT."
  [source: blog-openai-arc-agi-3-two-settings, Claim 12] [settled]
  The older API does not: "In Chat Completions, reasoning is dropped between
  calls". OpenAI's one figure for the effect outside ARC-AGI-3: "GPT-5
  integrated via Responses scores 5% better on TAUBench compared to Chat
  Completions, purely by taking advantage of preserved reasoning." That is
  vendor-reported, for an older model, and not reproduced.
  [source: blog-openai-arc-agi-3-two-settings, Claim 11] [emerging]
- **Agents API (2026-09-10, public beta).** It "automatically compacts
  earlier context as a session approaches its context limit."
  [source: blog-openai-agents-api-launch, Claim 5] [settled]
- **Notes instead of a summary (2026-09-11, experimental, off by default).**
  "In Codex, Astra can record detailed notes that persist as a conversation
  nears its context limit, instead of compacting a long session into a single
  summary, making more information searchable."
  [source: blog-thebatch-issue-370-shaping-build-astra-fable-transcription, Claim 8] [settled]
- **A price step by prompt length (2026-09-11).** For GPT-6 Astra on the
  API, "requests greater than 272,000 input tokens cost 2 times input and
  cache rates and 1.5 times output rates." A threshold like this is a reason
  to compact below it. Whether Codex sets its default compaction point with
  that boundary in mind is not in the corpus.
  [source: blog-thebatch-issue-370-shaping-build-astra-fable-transcription, Concrete Artifacts] [emerging]

### Devin: switching models at compaction

Cognition's Devin Fusion (2026-06-29) uses each compaction as the moment to
reconsider which model is in charge, because compaction "would trigger a
cache miss anyway."
[source: blog-cognition-devin-fusion, Claim 6] [emerging]

---

## Compaction Quality Varies by Harness

How much survives a compaction depends on the model writing the summary and
on what the harness keeps besides the summary.

### Compaction quality scales with model generation

Anthropic's benchmark from 2026-04-02 measured task accuracy after
compaction on BrowseComp. The models are now two generations old; the result
that matters is the spread.

| Model | Post-compaction BrowseComp accuracy |
|-------|-------------------------------------|
| Sonnet 4.5 | 43% (flat regardless of compaction budget) |
| Opus 4.5 | 68% |
| Opus 4.6 | 84% |

[source: blog-anthropic-harnessing-claude-intelligence, Claim 7] [stale]

The weakest model could not use a larger compaction budget at all, and the
strongest nearly doubled its score on the same task. Since then at least one
vendor has made compaction a training target: Meta said in August 2026 that
Muse Code's training "included rejection sampled harness trajectories and
recipe optimizations for goals, compaction, and subagents."
[source: blog-simonwillison-muse-code-spark-12, Claim 4] [emerging]

**Rule**: Before tuning compaction settings, find out which model your
harness uses to compact. If it is a smaller model and post-compaction
quality matters, change the model first.
[source: blog-anthropic-harnessing-claude-intelligence, Claim 7] [stale]

### If you call the API yourself, turn the vendor's context settings on

OpenAI reported on 2026-07-29 that a benchmark harness using rolling
truncation understated its model badly: enabling retained reasoning and
compaction "tripled scores and cut output tokens by 6x on the public task
set."
[source: blog-openai-arc-agi-3-two-settings, Claim 2] [settled]

**Rule**: When you build your own loop on a model API, or compare models in
an eval, use the context-management settings the vendor ships in its own
products. OpenAI's stated list: "Use our Responses API, not our legacy Chat
Completions API; Retain reasoning; Use compaction."
[source: blog-openai-arc-agi-3-two-settings, Claim 10] [settled]

### Gemini CLI: tail preservation and a self-critique pass

As of 2026-03-04, not re-verified:

> "not full replacement, but extract + tail preservation. The last 30%
> of conversation (by character count) is always kept verbatim."
> [source: research-wasnotwas-context-compaction, Claim 4] [stale]

> "Two LLM passes: an initial summarization, then a self-critique
> verification pass."
> [source: research-wasnotwas-context-compaction, Claim 8] [stale]

Together with the 50% trigger above, this was the most conservative design
in the studied set: it compacts early, keeps the recent conversation word
for word, and checks its own summary.
[source: research-wasnotwas-context-compaction, Claims 1, 4, 8] [stale]

### Roo Code: tag and hide instead of delete

As of 2026-03-04, not re-verified:

> "Old messages are never deleted. They're tagged with a `condenseParent`
> UUID and hidden."
> [source: research-wasnotwas-context-compaction, Claim 7] [stale]

### OpenHands: reversible event store, no compaction by default

As of 2026-03-04, not re-verified:

> "[OpenHands] maintains an event store: a persistent, append-only log
> of typed events... Nothing is ever deleted from the persistent store.
> Compaction is fully reversible."
> [source: research-wasnotwas-context-compaction, Claim 6] [stale]

Roo Code and OpenHands show that discarding the original messages is a
design choice. If you often need to recover an exact earlier exchange, check
whether your harness keeps the full history on disk and whether you can get
back to it.
[editorial]

---

## Tool Loading and Prompt Caching in Other Harnesses

These facts support
[Principle 1](context.md#principle-1-load-on-demand-not-up-front) and
[Principle 2](context.md#principle-2-keep-the-stable-prefix-stable) of the
context chapter.

### Cursor

All figures are Cursor's own, without a published method.

- **MCP tools load on demand (reported 2026-09-23; shipped "earlier this
  year").** Cursor "moved MCP tools into dynamic context, loading them only
  when needed. This reduced total tokens by 46.9% across sessions that called
  an MCP tool."
  [source: blog-cursor-improved-token-efficiency, Claim 4] [emerging]
- **Built-in tools load on demand (2026-09-23).** Tools for reading,
  searching, editing and the shell stay loaded, along with `ask_question`
  and tools a product flow depends on, such as `create_plan` in Plan Mode.
  "The remaining tools now load when the agent needs them." Always-loaded
  tool-description tokens fell by 60%.
  [source: blog-cursor-improved-token-efficiency, Claim 5] [emerging]
- **System prompt (2026-09-23).** Trimmed by "roughly 66%."
  [source: blog-cursor-improved-token-efficiency, Claim 2] [emerging]
- **Cache breakpoints (2026-09-23).** Cursor places explicit breakpoints
  "after stable layers of the request and before the growing conversation,"
  using a capability the OpenAI API has offered since GPT-5.6. Reported
  effect: cold cache misses down 20%.
  [source: blog-cursor-improved-token-efficiency, Claim 7] [emerging]
- **File reads (2026-09-23).** Line numbers appear "only on every tenth
  line," which "reduced cache-read tokens by 1.6% with no reduction in
  quality."
  [source: blog-cursor-improved-token-efficiency, Claim 9] [emerging]
- **Model switch mid-chat (2026-04-30).** "Switching means a cache miss and
  a slower, more expensive first turn." Cursor has tried summarizing the
  conversation at the moment of the switch to reduce the penalty.
  [source: blog-cursor-continual-harness-improvement, Claim 10] [stale]

### Pi

- **Codemode (Pi 1.0, 2026-10-06).** MCP tools are not placed in the model's
  context; instead "the agent first uses provided APIs to issue a tool search
  within Codemode." The author, Armin Ronacher, says MCP servers work "not
  amazingly well" with this yet.
  [source: blog-ronacher-what-is-codemode, Claims 8, 9] [emerging]

### GitHub Copilot

- **Programmatic tool calling (public preview, changelog 2026-12-10;
  checked 2026-12-13).** The model writes a short JavaScript program, run by
  a `run_program` tool, that chains tool calls, loops over items and returns
  only the final result. GitHub publishes no token, latency or accuracy
  figures for it.
  [source: docs-github-copilot-programmatic-tool-calling, Claims 1, 2] [anecdotal]
  Programs run in a restricted JavaScript environment with no filesystem,
  network or shell access beyond Copilot's existing tools. GitHub says
  permission prompts, hooks and sandbox settings still apply to the program
  and to every tool call inside it, but it does not demonstrate this.
  [source: docs-github-copilot-programmatic-tool-calling, Claims 3, 4] [anecdotal]
  It is off by default and turned on separately on each surface. It is open
  to all plans, and Business and Enterprise access follows organization
  Copilot policies.
  [source: docs-github-copilot-programmatic-tool-calling, Claims 5, 6] [settled]

  ```
  Copilot CLI (v1.0.123+):      /settings programmaticToolCalling on   (then restart)
  GitHub Copilot app (v1.7.0+): Settings -> Experimental -> "Programmatic tool calling" (new sessions)
  VS Code (v1.150.0+):          chat.copilot.programmaticToolCalling.enabled   (new and resumed sessions)
  Copilot SDK (v2.0.11+):       tools.programmaticToolCalling.enabled = true   (session options)
  ```
  *Reformatted from the GitHub changelog.*
  [source: docs-github-copilot-programmatic-tool-calling, Concrete Artifacts] [settled]

---

## Goal Modes

How to write a goal a machine can check is in
[Delegation](delegation.md#goal-driven-loops). Claude Code's `/goal` is in
the [Claude Code notes](ref-claude-code.md#goal-and-loop-commands).

| Tool | Shipped | What the source says | Source date |
|------|---------|----------------------|-------------|
| Codex | April 2026 (day not given) | From its documentation: "Goals are persistent objectives in Codex that keep a thread working toward a defined outcome across turns. A Goal gives Codex a completion condition: what should be true, how success should be checked, and what constraints must stay intact." | 2026-07-14 |
| Hermes | 2026-05-02 | From its documentation: "It's our take on the Ralph loop, directly inspired by Codex CLI 0.128.0's /goal by Eric Traut (OpenAI)... The implementation here is independent and adapted to Hermes' architecture." | 2026-07-14 |
| Antigravity | Not stated | "/goal mode in Google Antigravity, which preserves the goal across context compactions so the agent keeps running until the task is finished." | 2026-10-13 |

[source: blog-pragmaticengineer-orosz-loop-engineering, Claim 5] [emerging]
[source: blog-google-adk-gemini-4-argon-overnight-optimization, Claim 3] [emerging]

The Codex and Hermes rows are Gergely Orosz's timeline, which quotes each
vendor's documentation; "Codex CLI 0.128.0" is the only version number in
it.
[source: blog-pragmaticengineer-orosz-loop-engineering, Claim 5] [emerging]
The Antigravity row is from a Google post about one 11-hour run, in which
the goal prompt stayed pinned at the top and bottom of the window while
finished work collapsed into summaries.
[source: blog-google-adk-gemini-4-argon-overnight-optimization, Claim 3] [emerging]
That post describes keeping the goal in view. It does not describe a second
model that judges whether the goal is met, as Claude Code's does, so do not
assume the two stop the same way. [editorial]

---

## Session and Key Spend Limits

Where to put a ceiling on unattended spend is in
[Economics](economics.md#anti-pattern-no-dollar-ceiling-on-unsupervised-agent-spend)
and
[Delegation](delegation.md#in-the-budget-spend-caps-and-spike-breakers).
Claude Code's gateway caps are in the
[Claude Code notes](ref-claude-code.md#spend-caps-gateway-and-managed-agents).

### GitHub Copilot CLI and SDK: AI credit session limits

As of 2026-07-01: public preview, "supported in Copilot CLI 1.0.66 and
later, and in Copilot SDK 1.0.5 and later", for Copilot for Individuals,
Business and Enterprise, and "subject to change".

| Item | Detail |
|------|--------|
| Interactive session | `/limits` "to view, set, or remove your limit. When it's reached, Copilot prompts you to raise or adjust it and then continues from where it stopped." |
| Noninteractive run | `--max-ai-credits` "to bound a single run. The run ends when the limit is reached, so it's easy to use in scripts." |
| What counts | "model calls, subagents, and background work like compaction" |
| Unit | "each credit equals $0.01 USD, and usage depends on the model and the number of tokens consumed" |
| Lowest useful setting | "AI credit session limits work best when set to > 30 AI credits as most model calls will cost more than 20 AI credits." |
| Soft cap | "a response that's already underway finishes before Copilot stops, so actual usage may slightly exceed the number you set." |
| Scope | "A session limit controls spend for one session—it complements, but doesn't replace, your overall budgets and spending limits." |

[source: docs-github-copilot-cli-sdk-session-credit-limits, Claims 3, 5, 6, 7, 8, 9, 10, 11] [settled]

### Vercel AI Gateway: a budget on an API key

As of 2026-06-09. From the changelog:

```bash
vercel ai-gateway api-keys create --name <NAME> --budget <DOLLARS> --refresh-period <PERIOD>
```

- **Flags.** `--budget` is in dollars, minimum $1. `--refresh-period` is
  `daily`, `weekly`, `monthly` or `none` (the default).
  [source: blog-vercel-ai-gateway-api-key-budgets, Claim 5] [settled]
- **Scope.** "The cap applies to all AI Gateway providers and models running
  through the key".
  [source: blog-vercel-ai-gateway-api-key-budgets, Claim 3] [settled]
- **Soft cap.** "The check runs at the start of each request, so the request
  that crosses the limit still completes and total spend can end up slightly
  over the budget."
  [source: blog-vercel-ai-gateway-api-key-budgets, Claim 2] [settled]
- **Resets are calendar boundaries in UTC.** `daily` at 12:00 AM UTC,
  `weekly` at 12:00 AM UTC every Monday, `monthly` at 12:00 AM UTC on the
  1st. `none` never resets, so the limit is a lifetime total for the key.
  [source: blog-vercel-ai-gateway-api-key-budgets, Claim 6] [settled]
- **Enforcement lags.** "A new budget is not enforced instantly. For up to a
  minute or two after the key is created, requests may not be counted
  against the budget." A change to an existing budget takes "typically tens
  of seconds and up to about 5 minutes for a key in active use."
  [source: blog-vercel-ai-gateway-api-key-budgets, Claim 7] [settled]
- **Reading spend.** A separate Quotas API (`/v1/quotas`) returns
  `limitAmount`, `currentSpend`, `refreshPeriod` and `active` for a
  budgeted key.
  [source: blog-vercel-ai-gateway-api-key-budgets, Claim 8] [settled]

---

## Vercel AI SDK 7.1: Tool Order and Mid-Run Steering

For teams building an agent on the SDK. From Vercel's release post
(2026-12-03, read 2026-12-29), which reports no measurements.

**Tool calls run concurrently unless you say otherwise.** "By default, AI SDK
runs multiple tool calls in a step concurrently."
[source: blog-vercel-ai-sdk-7-1-release, Claim 8] [settled]
If the model asks for an edit and a read of the same file in one step, the
read can run before the edit finishes. [editorial]
A `toolCallConcurrency` of `1` runs the calls one at a time, in the order the
model generated them:

```ts
const result = await generateText({
  model, tools,
  prompt: 'Update the file, then read it.',
  toolCallConcurrency: 1,
});
```
[source: blog-vercel-ai-sdk-7-1-release, Claim 8, Concrete Artifacts] [settled]

**A correction sent mid-run waits for the current step.** The SDK has two
ways to send one: "steer() adds a user message at the next step boundary
without interrupting running tools. queue() holds a follow-up until the agent
has finished its current task."
[source: blog-vercel-ai-sdk-7-1-release, Claim 3] [emerging]
Neither stops a tool that is already running, so an agent that can do damage
needs a separate abort. [editorial]

```ts
const steering = experimental_createSteering();
const result = streamText({ /* ... */ experimental_steering: steering });
await steering.steer('I meant Paris, Texas.');          // next step boundary
steering.queue('Then compare it with the weather in Austin.'); // after current task
```
[source: blog-vercel-ai-sdk-7-1-release, Concrete Artifacts] [emerging]

The SDK's `HarnessAgent` wraps other vendors' coding agents behind one
interface. The post describes mid-turn steering there for the Codex adapter
only, so check for it before swapping one harness for another.
[source: blog-vercel-ai-sdk-7-1-release, Claims 1, 2] [emerging]

**Rule**: In an agent built on AI SDK 7.1, set `toolCallConcurrency: 1` when
one tool call can depend on another's side effects. (Confirmed for this SDK
only; check the default in any other.)
[source: blog-vercel-ai-sdk-7-1-release, Claim 8] [settled]

---

## Cursor Bugbot Effort Levels

How to evaluate an AI reviewer on your own code is in
[Evals](evals.md#evaluating-an-ai-code-reviewer). The figures below are
Cursor's, from "internal runs", in its billing announcement of 2026-05-11.
Nobody outside Cursor has reproduced them.

- **Levels.** "Users can configure Bugbot to think for longer and run deeper
  reviews, or set up custom logic that Cursor uses to dynamically determine
  review effort." The post does not show how the custom logic is written.
  [source: blog-cursor-bugbot-effort-billing, Claim 4] [emerging]
- **Default effort.** "Default effort preserves how Bugbot works today: 80%
  of bugs identified are resolved by merge time."
  [source: blog-cursor-bugbot-effort-billing, Claim 5] [emerging]
- **High effort.** "From our internal runs, Bugbot with high effort finds
  35% more bugs while resolution rate stays constant at 80%."
  [source: blog-cursor-bugbot-effort-billing, Claim 6] [emerging]
- **Price.** Effort levels arrived with a move from "$40 per seat per
  month" to usage-based billing on Teams and Individual plans. "The average
  Bugbot run costs $1.00-$1.50, depending on PR size and complexity." The
  post gives no separate price for a high-effort run.
  [source: blog-cursor-bugbot-effort-billing, Claims 1, 3] [emerging]

Neither percentage is a catch rate. The 80% is the share of flagged bugs
that were fixed before merge, and "35% more" compares high effort with
default effort; the post reports no set of known bugs to measure either
against. [editorial]

---

## GitHub Copilot Usage Metrics Fields

How to read a vendor dashboard is in
[Economics](economics.md#vendor-dashboards-read-the-field-definitions). This
section records the field names and their documented limits. The reports
are open to enterprise owners and billing managers, organization owners,
and custom roles with the View Copilot Metrics permission, and the Copilot
usage metrics policy must be enabled (2026-09-17).
[source: docs-github-copilot-cli-agentic-customization-metrics, Claim 11] [settled]

**Spend per user: `ai_credits_used`** (2026-06-19). "The Copilot usage
metrics API now includes an `ai_credits_used` field for each user in
user-level reports, showing total AI credits consumed per day." It appears
in single-day and 28-day user-level reports and comes from the billing
data, not from client telemetry. Two limits: it "is not currently broken
down by feature, model, or surface", and it "serves as a metrics signal for
consumption analysis, not a billed total".
[source: docs-github-copilot-usage-metrics-ai-credits-per-user, Claims 1, 2, 3, 4, 5] [settled]

**Copilot CLI customizations** (2026-09-17).

| Field | Reports | Read it with care because |
|-------|---------|---------------------------|
| `totals_by_skill`, `totals_by_custom_agent`, `totals_by_mcp`, `totals_by_slash_cmd`, `totals_by_plugin` | Up to five items with the most activity, each with an `interaction_count` | The unit differs by array: invocations (skills, slash commands, plugin skills), starts (custom agents), connection attempts (MCP servers) |
| `distinct_skill_use_count`, `distinct_custom_agent_use_count`, `distinct_mcp_use_count`, `distinct_slash_cmd_use_count`, `distinct_plugin_use_count` | How many different items were used, including those outside the top five | In an aggregate report an item counts once for the whole organization, "not once per user" |

- Names you defined are hidden. "Skills, custom agents, MCP servers, and
  plugins are grouped under other", and custom slash commands under
  `custom`. A team that runs on its own skills will see mostly `other`.
- For MCP servers, `interaction_count` rises "only when Copilot CLI attempts
  to connect or reconnect to the server." Tool calls on an open connection
  do not add to it.
- "Because the plugin totals are a subset of the skill totals, you should
  not add the two together."
- "Empty arrays and zero counts indicate no matching activity. The fields
  are null or absent when customization data is unavailable."

[source: docs-github-copilot-cli-agentic-customization-metrics, Claims 3, 4, 5, 7, 8, 9, 10] [settled]

**Feature engagement** (2026-09-17). `copilot_feature_engagement`, with a
`totals_by_feature` breakdown, counts active users who "engaged with each
included feature on at least two days during the 28-day period", across
"code completion, agent edit, passive Copilot code review, active Copilot
code review, Copilot cloud agent, Copilot CLI, and Copilot app."

- It is in 28-day aggregate reports only, and "A user can be counted under
  more than one feature", so the counts do not sum to a headcount.
- "Active Copilot code review means a user manually requested a Copilot
  review or applied a Copilot review suggestion. Passive Copilot code review
  means Copilot was automatically assigned to review the user's pull request
  without the user actively engaging with the review."
- `users_in_phase_28d` gives "the full rolling 28-day population classified
  into each AI adoption phase as of that day." It is omitted when the phase
  was not measured; 0 means measured and empty.
- The whole object "can be absent or null when the calculation is
  unavailable."

[source: docs-github-copilot-impact-dashboard-feature-engagement, Claims 1, 2, 3, 4, 5, 6, 7, 8] [settled]

**Pull request review** (2026-04-08; older source, not re-verified).
`pull_requests.total_merged_reviewed_by_copilot` counts merged pull requests
that received a Copilot review, and
`pull_requests.median_minutes_to_merge_copilot_reviewed` is the median time
from creation to merge for those pull requests, in single-day and 28-day
windows.
[source: docs-github-copilot-pr-review-metrics, Claims 2, 3] [stale]
The first is an adoption count. The second is half of a comparison: the API
gives no matching figure for pull requests Copilot did not review, so you
have to compute that side yourself. [editorial]

**A break in the series on 2026-06-15.** Before that date the reports were
built from client telemetry, which "does not always reach us", so "an
active, billed user could be absent". From that date, users confirmed from
the server side are added to enterprise single-day and 28-day reports.
[source: docs-github-copilot-usage-metrics-server-side-telemetry, Claims 1, 2] [settled]
GitHub's illustration is a report that showed 1,000 daily active users and
"might now show 1,050". For the added users "the high-level counts go up
while the detailed breakdowns stay empty until richer telemetry is
available for them."
[source: docs-github-copilot-usage-metrics-server-side-telemetry, Claims 3, 4] [anecdotal]

**Measuring the gap** (2026-11-05, read 2026-11-06). Four fields show which
users are in that detail-less group and why.

| Field | Where | Meaning, as documented |
|-------|-------|------------------------|
| `client_telemetry_present` | Per user, enterprise and organization 1-day and 28-day user reports | "false means Copilot saw the user’s activity, but no usage events arrived from their editor" |
| `usage_metrics_requirements` | Per user, same reports | Each IDE and Copilot extension as "met, unmet, or unknown against the minimum supported versions" |
| `missing_client_telemetry_user_count`, `below_usage_metrics_minimum_user_count` | Enterprise and organization 1-day reports, and each `day_totals` entry of 28-day reports | Users that day missing telemetry, and users with at least one IDE or extension below the minimum |

[source: docs-github-copilot-usage-metrics-telemetry-version-gap-flags, Claims 1, 2, 3, 10] [settled]

- Users without client telemetry "still count as active, but their reports
  lack detail such as lines of code, feature breakdowns, and model
  breakdowns."
  [source: docs-github-copilot-usage-metrics-telemetry-version-gap-flags, Claim 4] [settled]
  Report any feature, model or lines-of-code breakdown with the
  telemetry-present count as its denominator. [editorial]
- The two signals are independent: "A user can meet every version minimum
  and still be missing telemetry (e.g., they’re behind a proxy)." The
  documented causes are "outdated editors or extensions, disabled IDE
  telemetry, and proxies or firewalls that block events", and only the
  first shows up in `usage_metrics_requirements`.
  [source: docs-github-copilot-usage-metrics-telemetry-version-gap-flags, Claims 5, 7] [settled]
- "don’t add the two counts together. Don’t add counts across days to count
  unique users."
  [source: docs-github-copilot-usage-metrics-telemetry-version-gap-flags, Claim 8] [settled]
  For unique affected users over a window, count distinct users from the
  per-user rows. [editorial]
- "Null or omitted values mean the data is unavailable, not false or zero.
  Days before this release have no values."
  [source: docs-github-copilot-usage-metrics-telemetry-version-gap-flags, Claim 9] [settled]
  Keep three states in your pipeline; coercing null to `false` inflates the
  missing-telemetry count for older days. [editorial]

---

## Plugin and MCP Governance Settings

Why configuration that an agent loads is a supply-chain path is in
[Security](security.md#instruction-files-skills-and-tool-definitions).

### GitHub Copilot: `strictKnownMarketplaces`

Public preview as of 2026-06-25, for Copilot CLI and VS Code. "Add
`strictKnownMarketplaces` to your enterprise-managed `settings.json`, and
Copilot will only allow plugins to be installed from the marketplaces
you've explicitly defined." It is applied automatically "for users licensed
through your Copilot Business or Copilot Enterprise account."
[source: docs-github-copilot-enterprise-strict-known-marketplaces, Claims 1, 2, 5] [settled]

The shape of the setting, from the linked documentation as the note
recorded it (check the live page before relying on it):

```json
{
  "strictKnownMarketplaces": [
    { "source": "github", "repo": "OWNER/REPO" }
  ]
}
```

A marketplace in another Git host uses `"source": "git"` with a `url`.
Settings take effect "the next time they authenticate from a supported
client", so there is a gap between changing the list and every client
enforcing it.
[source: docs-github-copilot-enterprise-strict-known-marketplaces, Claims 4, 6] [emerging]

A key with the same name appears in Anthropic's managed-settings sample for
Claude Code (see the
[Claude Code notes](ref-claude-code.md#where-rules-are-set)). No source
note says the two share a schema. [editorial]

### GitHub Copilot: default policy for new features

Announced 2026-09-24 for Copilot Business and Enterprise; in effect from
2026-10-22. One enterprise or organization setting decides whether generally
available Copilot features that an admin has never configured are on or off.
It covers more than editor features: besides the features on the
enterprise's "Features & clients" page, it applies "as well as the Copilot
Code Review policy on the "Agents" page and the MCP servers in Copilot
policy."
[source: docs-github-copilot-features-default-enablement, Claim 3] [settled]

```
Enabled                 current and future eligible features on by default
Disabled                current stay off; future ones need admin approval
Let organizations decide  each organization's admins choose
```
[source: docs-github-copilot-features-default-enablement, Claim 4] [settled]

The default is on: "This policy is enabled by default. If you don't take
action, unconfigured features will be enabled on October 22." Explicit
per-feature choices are never overridden, and "The policy does not apply to
features in preview."
[source: docs-github-copilot-features-default-enablement, Claims 5, 6, 9] [settled]

**Rule**: If your Copilot governance relies on features staying off until
someone turns them on, set this policy to Disabled or configure each feature
explicitly; leaving a feature Unconfigured now means it follows the global
default.
[source: docs-github-copilot-features-default-enablement, Claims 5, 9] [settled]

### GitHub Copilot: `strictPluginOnlyCustomization`

As of 2026-11-16, on GitHub Enterprise Cloud with Copilot Business or
Enterprise licenses. The source is a short changelog entry with no example
configuration.

- **What it does.** "The strictPluginOnlyCustomization managed setting
  blocks standalone customizations from user and project sources. Eligible
  plugins and managed settings remain allowed, subject to your other
  policies."
- **Per category.** "You can apply the restriction to all five supported
  categories or select individual ones: skills, custom agents, hooks, MCP
  servers, and executable Copilot extensions." "Extensions here include
  executable canvas providers, not VS Code Marketplace extensions."
- **It is not an allowlist of sources.** "Plugin-only does not mean
  enterprise-managed plugins only, and it isn’t a marketplace allowlist.
  Pair it with strictKnownMarketplaces to restrict eligible marketplace
  sources."

[source: docs-github-copilot-strict-plugin-only-customization, Claims 2, 3, 5, 6, 9] [emerging]

### Visual Studio: MCP server trust and `RegistryOnly`

As of 2026-07-14 (Visual Studio's June 2026 update; documentation retrieved
2026-07-16).

- **Two checks at startup.** "Before the server process starts, the current
  configuration is compared against a previously trusted baseline. After it
  starts, the fingerprint of its tools, prompts, resources, and instructions
  is compared to the last-trusted fingerprint. If anything has diverged, a
  trust dialog asks you to review the changes before the server is allowed
  to run."
  [source: docs-github-copilot-vs-june-2026, Claim 2] [settled]
- **When a server changes its tool list mid-session.** On the MCP
  `notifications/tools/list_changed` event, "Visual Studio resets any prior
  acceptances or permissions on tools (to prevent rug-pull attacks),
  refetches the tool list, and updates the count and UI live."
  [source: docs-github-copilot-vs-june-2026, Claim 3] [settled]
- **When there is no prompt.** "Visual Studio skips the prompt when: The
  server is built in and shipped with the extension. Organization policy is
  set to RegistryOnly. You already selected Always Trust for that server.
  It's the first time the server is seen. Visual Studio saves an initial
  trust baseline automatically."
  [source: docs-github-copilot-vs-june-2026, Claim 4] [settled]

So the first connection to a server is trusted without review, and the
checks catch only later drift. `RegistryOnly` is the organization policy
that limits servers to a registry; the source names it and does not say how
it is set. [editorial]

---

## GitHub Copilot Managed Settings: Policy Freshness and Telemetry

### `forceRemoteSettingsRefresh`: fail closed on stale policy

As of 2026-10-13, in Copilot CLI, VS Code and the GitHub Copilot app
(JetBrains is not listed).
[source: docs-github-copilot-enterprise-managed-settings-enforcement-oct2026, Claim 4] [settled]
By default a client starts from its cached copy of managed settings, "for
faster startup and resilience during transient service failures". That cache
is the gap noted above for `strictKnownMarketplaces`. Setting
`forceRemoteSettingsRefresh` to `true` makes the client confirm current
policy at startup: "If the client cannot confirm current policy, it fails
closed rather than running with a stale or unconfirmed policy."
[source: docs-github-copilot-enterprise-managed-settings-enforcement-oct2026, Claims 1, 2, 5] [settled]

The delivery channel decides when it starts to bind: "MDM-managed and
file-based delivery can require freshness before the client signs in for
the first time. A server-managed value begins requiring refreshes on
subsequent startups after the client has received it once."
[source: docs-github-copilot-enterprise-managed-settings-enforcement-oct2026, Claim 3] [settled]
So a server-managed setting alone leaves the first startup after the
change uncovered. [editorial]

**Rule**: When a policy change must bind before the next session starts,
deliver `forceRemoteSettingsRefresh` by MDM or file, and tell users that
Copilot will not start while the settings service is unreachable (Copilot
CLI, VS Code and the Copilot app as of 2026-10-13; JetBrains not listed).
[source: docs-github-copilot-enterprise-managed-settings-enforcement-oct2026, Claims 2, 3, 4] [settled]

### A minimum client version on the `sandbox` key

Also as of 2026-10-13: "When this key is included in managed settings,
users who pin to older versions of Copilot clients will now be forced to
update in order to resume using Copilot." The changelog does not give the
minimum versions.
[source: docs-github-copilot-enterprise-managed-settings-enforcement-oct2026, Claim 6] [settled]
GitHub says it is "adding minimum client version requirements to
governance-focused managed settings keys over time, starting with the
sandbox key."
[source: docs-github-copilot-enterprise-managed-settings-enforcement-oct2026, Claim 7] [anecdotal]
A fleet that pins client versions should upgrade before adding the key.
[editorial]

### GitHub Copilot: telemetry capture classes

As of 2026-10-12. The `telemetry` managed setting now separates who did
something from what was said:

- **Identity.** `telemetry.capture.identity` lets an admin "attribute
  GitHub Copilot activity to a user without collecting their prompts,
  responses, or tool content." It adds `user.name` (the GitHub login),
  `process.user.name` and `host.name`, and is off by default.
  [source: docs-github-copilot-client-telemetry-identity-capture-classes, Claims 1, 2, 3] [emerging]
- **Content, in five classes.** `prompts`, `responses`, `toolArguments`,
  `toolOutput` and `policyDetail` are switched independently. "Every
  capture class is off by default." The older `captureContent` setting
  remains as shorthand for all five and never turns on identity.
  [source: docs-github-copilot-client-telemetry-identity-capture-classes, Claims 4, 6] [emerging]
- **Precedence.** "Explicit managed values take precedence over local
  settings, SDK configuration, and environment variables."
  [source: docs-github-copilot-client-telemetry-identity-capture-classes, Claim 5] [emerging]
- **Where it applies.** Copilot CLI, the GitHub Copilot app and VS Code
  sessions using Agent Host. VS Code's local agent harness applies
  `capture.identity` and the legacy shorthand only, not the five classes.
  [source: docs-github-copilot-client-telemetry-identity-capture-classes, Claim 8] [emerging]

Identity-only attribution, from GitHub's reference page as the note
recorded it:

```json
{ "telemetry" : { "capture" : { "identity" : true } } }
```

[source: docs-github-copilot-client-telemetry-identity-capture-classes, Concrete Artifacts] [emerging]
What content capture can expose is in
[Security](security.md#secrets-in-agent-configuration-memory-stores-and-session-logs).

---

*Sources for this chapter:
blog-anthropic-harnessing-claude-intelligence,
blog-cognition-devin-fusion,
blog-cursor-bugbot-effort-billing,
blog-cursor-continual-harness-improvement,
blog-cursor-improved-token-efficiency,
blog-google-adk-gemini-4-argon-overnight-optimization,
blog-openai-agents-api-launch,
blog-openai-arc-agi-3-two-settings,
blog-pragmaticengineer-orosz-loop-engineering,
blog-ronacher-what-is-codemode,
blog-simonwillison-muse-code-spark-12,
blog-thebatch-issue-370-shaping-build-astra-fable-transcription,
blog-vercel-ai-gateway-api-key-budgets,
blog-vercel-ai-sdk-7-1-release,
docs-github-copilot-cli-agentic-customization-metrics,
docs-github-copilot-cli-sdk-session-credit-limits,
docs-github-copilot-client-telemetry-identity-capture-classes,
docs-github-copilot-customization-cheat-sheet,
docs-github-copilot-enterprise-managed-settings-enforcement-oct2026,
docs-github-copilot-enterprise-strict-known-marketplaces,
docs-github-copilot-features-default-enablement,
docs-github-copilot-impact-dashboard-feature-engagement,
docs-github-copilot-pr-review-metrics,
docs-github-copilot-programmatic-tool-calling,
docs-github-copilot-strict-plugin-only-customization,
docs-github-copilot-usage-metrics-ai-credits-per-user,
docs-github-copilot-usage-metrics-server-side-telemetry,
docs-github-copilot-vs-june-2026,
research-wasnotwas-context-compaction*

*Last updated: 2026-12-31*
