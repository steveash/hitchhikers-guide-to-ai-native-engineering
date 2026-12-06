# Verification and Review at Scale

> The bottleneck is no longer generation. It is verification.
> This chapter is about building a verification stack that catches what you
> miss -- because you will miss things. Every practitioner we studied has been
> bitten at least once. The ones who survive have layers.

Verification asks "is this change correct?". The separate question "is my
agent, harness or AI reviewer any good?" is in [Evals](evals.md), and
adversarial threats are in [Security](security.md).

---

## The Verification-as-Bottleneck Thesis

AI coding agents can generate code faster than any human can review it.
This creates an asymmetry: generation capacity permanently exceeds
verification capacity. Human review is the safety system, and it is
always the bottleneck.
[source: blog-addyosmani-code-agent-orchestra, Claim 5;
blog-addyosmani-code-agent-orchestra, Linked Source 2 (Factory Model)] [emerging]

The evidence for this is both structural and empirical. Structurally,
a single engineer can run 3-5 agents in parallel, each producing code
at machine speed. Empirically, Anthropic's study of 52 engineers found
that those who delegated to AI scored 17% lower on comprehension quizzes
-- with the largest drops in debugging capability. Velocity metrics
stayed green while understanding degraded invisibly.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 6 (Comprehension Debt)] [stale]

The implication: you need layered verification that does not depend
entirely on your attention span at 4pm on a Friday.

### What happens without verification layers

When verification is a single layer (human review only), failure modes
include:
- **Rubber-stamping**: The diff looks reasonable, you approve it, the
  bug ships. You did not test the edge case the agent missed.
- **Sycophancy loops**: Agent A writes code, you ask it to review its
  own code, it says the code looks great.
- **Comprehension debt**: You approve code you cannot fully explain.
  It works today. Six months later, nobody on the team understands it.

---

## The Verification Stack

Build verification in layers, from cheapest to most expensive. Each
layer catches what the layer below misses.

### Layer 1: Deterministic Tools (cost: zero human attention)

Linters, formatters, type checkers, and test suites run automatically
and catch mechanical errors without human involvement. This is your
foundation.
[source: practitioner-mikelane-pytest-test-categories,
practitioner-frankray78-netpace] [settled]

pytest-test-categories enforces this with pre-commit hooks:

```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    hooks:
      - id: ruff
      - id: ruff-format
  - repo: https://github.com/pre-commit/mirrors-mypy
    hooks:
      - id: mypy
```

The agent cannot commit code that fails type checking or lint. No
human review required for these classes of errors.
[source: practitioner-mikelane-pytest-test-categories] [emerging]

**Rule**: Every rule your linter can enforce is a rule you should remove
from your CLAUDE.md. Free up human attention for judgment calls.
[editorial]

### Layer 2: Hooks (cost: minimal human attention)

Hooks fire at lifecycle events and enforce behavior the agent cannot
choose to skip. They are the only mechanism that guarantees compliance
without relying on the agent reading and obeying a prose instruction.
[source: practitioner-dadlerj-tin] [anecdotal]

tin configures four Claude Code lifecycle hooks:

```json
{
  "hooks": {
    "SessionStart": [
      {"hooks": [{"type": "command",
                   "command": "tin hook session-start",
                   "timeout": 30}]}
    ],
    "Stop": [
      {"hooks": [{"type": "command",
                   "command": "tin hook stop",
                   "timeout": 30}]}
    ],
    "SessionEnd": [
      {"hooks": [{"type": "command",
                   "command": "tin hook session-end",
                   "timeout": 30}]}
    ]
  }
}
```

The `SessionEnd` hook auto-commits with the first human prompt as the
commit message. The agent never invokes these -- they fire silently.
This guarantees conversation tracking regardless of agent behavior.
[source: practitioner-dadlerj-tin] [anecdotal]

**Rule**: If a rule is critical enough to state three times in your
CLAUDE.md, it is critical enough to enforce with a hook. Prose rules
are suggestions. Hooks are laws -- with a refinement: **blocking hooks
(exit 2) are laws. Advisory hooks are louder suggestions.** PreToolUse
hooks that exit with code 2 physically prevent the blocked action at the
harness level. The agent cannot proceed. But UserPromptSubmit hooks that
inject reminder text are still advisory -- one practitioner reports
"Claude occasionally still ignores hooks as well" for guidance-type
injection.
[source: practitioner-frankray78-netpace, practitioner-dadlerj-tin,
failure-claudemd-ignored-compaction, Lesson 3] [emerging]

The distinction matters quantitatively. Christopher Montes measured ~60%
baseline CLAUDE.md compliance, rising to 90%+ after deploying a
hook-based enforcement system. That remaining ~10% gap is why blocking
hooks (exit 2) and settings.json permissions exist: for rules where
90% is not good enough.
[source: failure-hooks-enforcement-2k, Lesson 3 (Montes measurement)] [stale]

#### The compaction failure mode

CLAUDE.md rules are summarized during context compaction, losing
specificity and imperative force. Multiple independent practitioners
confirm that compliance drops noticeably after Auto Compact fires.
The compaction summarizer has no mechanism to distinguish critical
rules from incidental context -- it compresses everything equally.
[source: failure-claudemd-ignored-compaction, Lesson 2;
failure-hooks-enforcement-2k, Lesson 2] [emerging]

Research has now measured the loss, and it compounds across compactions:
"after five rounds of compaction, one setup preserved only 10% of safety rules,
while type-aware retention policies preserved 2–4× more"
[source: blog-latentspace-ainews-jalapeno-hotchips, Claim 10] [emerging]. A long
session that compacts repeatedly can lose almost all of its rules unless you
re-inject them. [editorial]

SessionStart hooks are the architectural answer: they fire on startup,
resume, clear, AND compact. Use them to re-inject critical rules as
clean system-reminder messages that bypass the "may or may not be
relevant" framing the harness applies to CLAUDE.md content:

```json
{
  "hooks": {
    "SessionStart": [
      {
        "matcher": "*",
        "hooks": [
          {
            "type": "command",
            "command": "bash scripts/inject-rules.sh",
            "timeout": 10
          }
        ]
      }
    ]
  }
}
```

For per-prompt reinforcement at minimal token cost, add a UserPromptSubmit
hook that injects a single-line motto (~15 tokens per prompt, ~750 tokens
over a 50-turn session).
[source: failure-claudemd-ignored-compaction, Recovery Path, Workaround 1] [stale]

#### The context recovery pipeline

For long sessions where compaction is inevitable, one practitioner built
a pipeline that backs up context before Auto Compact fires, reduces the
7-8MB context dump to a 100-200KB summary using Claude Haiku 4.5, then
re-injects the summary via a pre-session hook. This is the most robust
compaction survival strategy documented in our corpus: if compaction
destroys context, regenerate it externally and re-inject it.
[source: failure-hooks-enforcement-2k, Recovery Path (auto_compact.py +
context_recovery_helper.py)] [anecdotal]

### Layer 3: CI as Verification Backstop (cost: minutes of wall time)

Five of six profiled repos enforce CI gates on pull requests. CI catches
what hooks miss because it runs the full test suite in a clean environment,
not just the checks the developer configured locally.
[source: practitioner-getsentry-sentry, practitioner-nikolays-postgres-dba,
practitioner-supabase-supabase-js, practitioner-mikelane-pytest-test-categories,
practitioner-frankray78-netpace] [settled]

postgres_dba runs tests across six PostgreSQL versions (13-18):

```markdown
## CI

GitHub Actions (`test.yml`): runs on push and PRs -- tests across
PostgreSQL 13, 14, 15, 16, 17, 18.
```

NetPace runs four CI workflows including CodeQL security analysis:

```
.github/workflows/dotnet.yml        # PR build and test gate
.github/workflows/codeql.yml        # Weekly CodeQL security scan
.github/workflows/publish-nuget.yml # Tag-triggered NuGet publish
.github/workflows/release-binaries.yml  # Cross-platform release
```

[source: practitioner-nikolays-postgres-dba,
practitioner-frankray78-netpace] [emerging]

**Rule**: If your repo does not have CI gates on pull requests, add them
before adding AI agents. An agent without CI is a machine that writes
untested code at scale.
[editorial]

### Layer 4: Human Review (cost: highest, most valuable)

Human review is the only layer that catches semantic errors, architectural
problems, and "this code works but is the wrong approach" mistakes. It is
also the most expensive layer, which is why the three layers below it
exist: to reduce the volume of issues that reach human review.

**Rule**: Your goal is not to eliminate human review. Your goal is to
ensure that by the time code reaches human review, the only issues left
are the ones that require human judgment.
[editorial]

---

## The Two-Agent Review Pattern

Use a second agent to review the first agent's output. This is not
a replacement for human review -- it is an additional layer between
CI and human review.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 5 (Coding Agents Manager)] [stale]

The pattern:

```
1. Agent A implements the task
2. Agent B reviews Agent A's output against the spec
3. Agent A (or Agent C) applies Agent B's feedback
4. Human reviews the final result
```

Sentry implements a variant of this with its `/gh-review` command, which
instructs the reviewing agent to adopt a skeptical stance:

```markdown
Do NOT assume feedback is valid. You should always verify that the
feedback is truthful (the bug is real, for example), and then attempt
to address it.
```

This anti-sycophancy instruction is critical. Without it, Agent B
tends to approve Agent A's work -- the same way a human rubber-stamps
a reasonable-looking diff.
[source: practitioner-getsentry-sentry] [anecdotal]

### Example: implementing two-agent review

```bash
# Agent A: implement the feature
claude --print "Implement the login rate limiter per spec in TASK-42.md" > /tmp/impl.log

# Agent B: review the implementation (separate context, fresh perspective)
claude --print "Review the changes in the current git diff against the spec
in TASK-42.md. Check for: missed edge cases, security issues, test coverage
gaps. Do NOT assume the implementation is correct."
```

The key is that Agent B operates in a separate context. It does not
share Agent A's reasoning, assumptions, or confirmation bias.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 5] [stale]

### Counter-evidence

Two-agent review adds cost (roughly double the tokens) and latency.
For small, well-specified tasks with strong test coverage, the benefit
may not justify the cost. Reserve this pattern for: security-sensitive
changes, architectural decisions, and code that is hard to test.
[editorial]

### Effort routing for review agents

Cursor's May 2026 Bugbot update gives the first published quantification of
the effort-quality curve for an AI review agent: high effort finds 35% more
bugs than default effort while the resolution rate stays constant at 80% —
additional signal, not additional noise.
[source: blog-cursor-bugbot-effort-billing, Claim 6] [emerging]

This is vendor-internal data on one product, but the configurable-effort
mechanism — and the empirical finding that depth does not raise the
false-positive rate — generalizes the cost-benefit decision from per-PR to
per-codepath. The same product also exposes "custom logic" that selects
effort dynamically per PR.
[source: blog-cursor-bugbot-effort-billing, Claim 4] [emerging]

**Rule**: Where your review agent has a tunable effort lever, route high
effort to auth, payment, and data-migration paths; default effort to CSS,
docs, and routine refactors. Pay for depth on the codepaths whose failures
hurt most.
[source: blog-cursor-bugbot-effort-billing, Claims 4, 6] [emerging]

### Tier human review by blast radius

Effort routing tunes the review agent; blast-radius tiering decides whether a
human reviews at all. "Low-risk change: only AI, without human review. It can
ship to production once AI agents are happy" / "High-risk change: mandatory
human review" — Orosz reports "This is the approach that Anthropic and OpenAI
follow, which I confirmed by talking with both companies."
[source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 6] [emerging]
Anthropic still has a human perform the merge even for low-risk changes.
[source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 7] [anecdotal]

Duckbill Group, facing "60 open PRs for a team of five", published its
trigger list and enforcement mechanism: "if your change touched the public
API/MCP, auth, design system, non-additive database schema changes, or agent
skills, it needed a human review. We then enforced that with a shell script to
add a GitHub label."
[source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 9] [emerging]
They paired it with stricter guardrails (nearly every ruff/prettier/eslint/ty
rule enabled, an 85% unit-test coverage floor) and self-reported:

```
PRs merged per week          80 -> 154 (+94%)
Merged within 1h             28% -> 45%
Median merge time            26h with human review, 1h without
```
[source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 8; Concrete Artifacts] [emerging]

**Counter-evidence**: AI-only review depends on tolerable review noise.
WeTravel declined AI code review "because of the amount of noise it
generated", and a June re-evaluation still found it "not enough to justify
adopting AI for the task."
[source: blog-pragmaticengineer-orosz-code-review-approaches, Claim 4] [anecdotal]

**Rule**: Write down the paths whose changes always need a human (API
surface, auth, irreversible schema changes, agent skills), have a script
label PRs that touch them, and let only unlabeled PRs merge on AI review.
Raise lint and test floors before you drop human review, not after.
[source: blog-pragmaticengineer-orosz-code-review-approaches, Claims 6, 8, 9] [emerging]

---

## Cross-Model Audit for Shortcut Detection

A lighter-weight cross-model pattern: ask a second model to *describe*
what the first one built. Willison used GPT-5.5 via Codex to audit a
Claude Code-built browser app he had not reviewed line-by-line:

> "With this kind of project there's always a major risk that the model
> might 'cheat'—mark key features as 'TODO' and fake them, or take
> shortcuts that ignore the initial requirements. The responsible way
> to prevent this is to review all of the code... but this wasn't
> intended as that kind of project, so instead I fired up OpenAI Codex
> with GPT-5.5 (I had preview access) and told it: `Describe the
> difference between how the node.js CLI tool runs and how the web/
> version runs` The answer I got back was enough to give me confidence
> that Claude hadn't taken any project-threatening shortcuts."
> [source: blog-simonwillison-liteparse-browser, Claim 11]

The auditor never approves or rejects code; it describes what the code
does. A description that matches the requirements implies the
implementation exists. A description that reveals stubs reveals shortcuts.
This is cheaper than a full review and catches a different failure mode
(faked features) than two-agent review (logic errors).
[source: blog-simonwillison-liteparse-browser, Claim 11] [anecdotal]

---

## Code Review When AI Wrote It

Four independent sources (a peer-reviewed paper, a vendor analytics report, an executive interview, and the engineering director of the team that builds Claude Code) agree that **code review is the new bottleneck.** This is the
strongest convergence in our corpus on any operational claim about team
adoption.

**Source 1 (peer-reviewed)**: Miller et al. find a persistent 41.6% increase
in cognitive complexity post-Cursor adoption, alongside a 30.3% increase in
static analysis warnings (reliability + maintainability + security).
[source: paper-miller-speed-cost-quality, Claims 2, 3] [stale]

**Source 2 (vendor analytics)**: Faros AI's example customer comparison shows
Team A (5% Claude Code adoption) vs. Team B (60% adoption): "Team B... merging
47% more pull requests daily but has 35% longer review times."
[source: blog-faros-claude-code-roi, Claim 3] [anecdotal]

**Source 3 (executive interview)**: Farhan Thawar at Shopify describes code
review as a "big bottleneck" caused by increased AI-generated code volume,
while insisting it remains mandatory.
[source: blog-bvp-shopify-ai-playbook, Claim 4] [stale]

**Source 4 (first-party tool builder)**: Fiona Fung, Director of Engineering
for Claude Code at Anthropic, reports that on the team that builds the tool,
"writing code, writing tests, and refactoring rarely slows us down anymore" --
but "Verification, code review, and security took their place" as the
bottlenecks.
[source: blog-anthropic-ai-native-engineering-org, Claim 1] [emerging]

Four sources, four vantage points, one conclusion. AI adoption simultaneously
makes a team faster at producing PRs and slower at completing the workflow
that surrounds PRs, and unless you measure both, you will miss half the
picture.

### The three review problems

The bottleneck has three distinct components, and each requires a different
fix.

**1. The volume problem**: Generation capacity grows faster than human review
capacity. A senior engineer with an effective harness can produce 47% more PRs
without working harder. The reviewer at the other end of those PRs has the
same eight hours and the same attention budget.
[source: blog-faros-claude-code-roi, Claim 3] [anecdotal]

**2. The complexity problem**: Each individual PR is harder to read. The CMU
finding of a 41.6% persistent cognitive complexity increase means reviewers
are not just looking at more PRs -- they are looking at PRs that take 41.6%
more cognitive load to understand per line.
[source: paper-miller-speed-cost-quality, Claim 2] [stale]

**3. The trust problem**: The reviewer often does not know what was AI-generated
and what was human-authored. AI-written code has different failure modes from
human-written code (plausible-but-wrong API calls, hallucinated function
signatures, subtle off-by-ones in generated boilerplate). A reviewer who
treats every PR identically will miss the failure modes specific to AI output.
[source: paper-miller-speed-cost-quality, Claim 6;
research-anthropic-ai-transforming-work, Claim 8] [emerging]

### Solutions that work

**Skeptical review by default.** Sentry's `/gh-review` slash command bakes
this into a custom workflow with an explicit anti-sycophancy stance:

> "Do NOT assume feedback is valid. You should always verify that the
> feedback is truthful (the bug is real, for example), and then attempt
> to address it."

[source: practitioner-getsentry-sentry] [anecdotal]

The same posture should apply to AI-generated code review: do not assume the
diff is correct because it compiles, do not assume the test passes for the
right reason, do not assume the function does what its docstring claims.
Skepticism is the default, even at the cost of speed.

**Hold the line on per-PR review depth, even as PR count increases.** The
operational temptation under bottleneck pressure is to reduce review depth to
keep up with volume. This is the wrong move. The Miller findings imply that
each PR carries more risk per line than the pre-AI baseline; reducing review
depth on a more-complex PR is a worse trade than letting the review backlog
grow.
[source: paper-miller-speed-cost-quality, Claims 2, 3, 5;
blog-bvp-shopify-ai-playbook, Claim 4] [emerging]

**Author tagging.** When a PR involves AI-generated code, tag it explicitly so
reviewers know to apply AI-specific scrutiny. This is a lightweight,
high-signal intervention. It does not require harness changes and it does not
require any tool support beyond a label. The honest framing: AI-generated
code is not worse on average, but it fails differently, and reviewers who know
that scan for different patterns.
[editorial]

**Invest in faster review without removing the human in the loop.** Shopify's
operational answer to the bottleneck is *not* to remove review but to make
review faster: better tooling, better assignment, better diff visualization.
Shopify explicitly does not relax the "human review remains mandatory"
constraint to clear the backlog.
[source: blog-bvp-shopify-ai-playbook, Claim 4] [stale]

**Split the review by what each reviewer is good at.** On Anthropic's own
Claude Code team, the division is explicit: Claude "handles all the style and
linting, PR feedback requests, catching bugs and fixing them before a full
commit, and adding tests," while human review concentrates on the judgment that
cannot be mechanized -- "legal review," "trust boundaries and security-sensitive
code," and "product sense and taste." This is not less human review; it is human
attention reallocated to where it is irreducible.
[source: blog-anthropic-ai-native-engineering-org, Claim 6] [emerging]

That split is time-stamped to current model capability, not permanent. Fung is
explicit that "the right balance of trust vs. verify will keep changing as the
models improve. What you need humans for today might look different with the
next model." Re-draw the Claude-handles / human-handles line on a regular
cadence rather than treating any current division as settled.
[source: blog-anthropic-ai-native-engineering-org, Claim 7] [anecdotal]

One enterprise leader places that floor near zero. Chintan Turakhia at Coinbase
predicts manual line-by-line code review will trend toward zero as agents
produce the implementation, with engineers moving up to deciding what to build,
choosing architecture, and evaluating finished output
[source: blog-cursor-coinbase-agent-first-adoption, Claim 3] [anecdotal]. Paul
Dix, an independent practitioner, makes the same call: hand-written,
human-reviewed code is "headed for extinction," with "humans reviewing only the
end result, not the code itself." He reads public posts from Anthropic and
OpenAI engineers as saying "they are no longer doing very close review of every
line of code that gets shipped," and are instead "building systems, prompts and
verification tooling."
[source: blog-pauldix-end-of-programming, Claims 1, 4] [emerging]
Dix also puts a timescale on it that Turakhia does not: "Organizational inertia
will likely mean that there’s another decade of humans writing code by hand and
having their colleagues review every line of it."
[source: blog-pauldix-end-of-programming, Claim 10] [anecdotal]

Both are directional predictions, not measured states, and Dix's evidence for
the frontier-lab practice is his own reading of public posts. They sit at the
aggressive end of the same trajectory Fung describes rather than contradicting
the review-is-the-bottleneck finding: the frontier is moving review from lines to
outcomes, while most teams will not get there soon. Treat it as a hypothesis
about where the trust/verify line is heading — not as license to drop review
depth today, which the rest of this section argues against. [editorial]

### Anti-pattern: trust the merge gate to catch quality

Some teams respond to the review bottleneck by leaning harder on CI as the
final quality gate, on the theory that anything CI catches is fine and
anything CI misses is rare. This fails for the reasons documented in the
Miller paper: cognitive complexity is not a CI-detectable failure. The 41.6%
increase did not show up as test failures; it showed up as code that was
harder to maintain, harder to extend, and harder to debug six months later.
CI catches the failures of today. Code review catches the failures of next
year.
[source: paper-miller-speed-cost-quality, Claims 2, 3, 4] [stale]

---

## Quality Gates Framework

Quality gates are decision points where work pauses for approval or
automated verification before proceeding. They prevent runaway agents
from compounding errors across multiple steps.
[source: blog-addyosmani-code-agent-orchestra, Claim 11] [stale]

### Gate 1: Plan Approval

Before the agent writes code, it produces a plan. You approve the plan
or redirect it. This catches misunderstandings before they become 500-line
diffs.

The three-tier boundary system structures what the agent can do
without asking:
[source: blog-addyosmani-code-agent-orchestra, Linked Source 4 (Good Spec)] [stale]

```
Always Do:    "Always run tests before commits"
Ask First:    "Ask before modifying database schemas"
Never Do:     "Never commit secrets or API keys"
```

This is more nuanced than a flat list of prohibitions. The "Ask First"
tier creates natural gates: the agent pauses, presents its plan for that
specific operation, and waits for approval.

tin implements per-command permission scoping as a variant of this pattern:

```yaml
# checkout.md frontmatter
allowed-tools: Bash(tin checkout:*), Bash(tin branch:*)

# commit.md frontmatter
allowed-tools: Bash(tin commit:*), Bash(tin status:*)
```

Each command gets only the tools it needs. An agent running `/checkout`
cannot accidentally commit.
[source: practitioner-dadlerj-tin] [anecdotal]

### Gate 2: Test-on-Complete

After the agent completes a task, tests run automatically before the
result is accepted. NetPace enforces this as a MUST ALWAYS:

```markdown
You **MUST ALWAYS**:
- Run all tests before refactoring
- Commit before refactoring
- Run all tests after refactoring
```

The "commit before refactoring" gate is especially important: it creates
a rollback point. If the refactor breaks tests, you can revert to the
last known-good state.
[source: practitioner-frankray78-netpace] [anecdotal]

### Gate 3: AGENTS.md as Living Guardrail

AGENTS.md files that encode project-specific knowledge act as persistent
gates -- rules the agent loads on every session. But there is an important
caveat: the content must be developer-written, not auto-generated.

LLM-generated AGENTS.md files reduced success rates by 0.5-2% while
increasing inference costs by over 20%. Developer-written context files
improved success by ~4% on AGENTbench. (Preprint, Python-only, no
significance tests on headline numbers.)
[source: paper-gloaguen-agentsmd-effectiveness, Claims 1-2] [stale]

**Rule**: Never let an agent auto-generate your AGENTS.md via `/init`
or similar commands. Write it yourself. Apply the filter test: can the
agent discover this by reading the code? If yes, delete it from AGENTS.md.
Keep only what requires human knowledge.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 1 (AGENTS.md post)] [stale]

---

## CI as Verification Backstop: Patterns from Practice

CI is not a nice-to-have when agents write your code. It is the minimum
viable verification layer.

### Pattern: Multi-version matrix testing

postgres_dba tests across six PostgreSQL versions. This catches
agent-generated code that uses features from a newer version than
the minimum supported:

```yaml
# test.yml (simplified)
strategy:
  matrix:
    pg_version: [13, 14, 15, 16, 17, 18]
```

[source: practitioner-nikolays-postgres-dba] [anecdotal]

### Pattern: Security scanning as CI gate

NetPace runs CodeQL weekly and on every PR. This catches security
issues that neither the agent nor the human reviewer noticed:

```yaml
# codeql.yml
on:
  schedule:
    - cron: '0 0 * * 1'  # Weekly
  pull_request:
    branches: [main]
```

[source: practitioner-frankray78-netpace] [anecdotal]

### Pattern: Pre-commit hooks as local CI

pytest-test-categories runs isort, ruff, and mypy as pre-commit hooks.
These catch issues BEFORE the code enters CI, giving faster feedback:

```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    hooks:
      - id: ruff
        args: [--fix]
      - id: ruff-format
```

[source: practitioner-mikelane-pytest-test-categories] [emerging]

For security-focused review, run static analysis first and pass its
findings to the AI reviewer as anchors — this compensates for LLM recall
gaps and keeps the review focused on security rather than style.
[source: discussion-hn-autofix-hybrid-review, Claims 1, 3, 8] [stale]

### Pattern: Verify before the PR, then measure the CI escape rate

Paul Stack's objection to agent CI is about where the loop sits, not its speed:
each fast iteration still means "the agent is still discovering that its change
doesn't work only after it crosses the PR boundary. The feedback loop is in the
wrong place regardless of how fast CI runs."
[source: blog-fowler-fragments-2026-09-01, Claim 8] [settled]

At his company, Swamp, the agent runs linting, tests, compilation, agent code
review and adversarial review in an isolated local environment before any PR
opens, and emits an attestation that CI validates rather than re-executes:

```
Attestation manifest (fields as Stack describes them)
  commit   the commit hash that was verified
  config   sha256 of the governing config: review prompts,
           workflow definitions, CLAUDE.md
  steps    every step that ran, with its result and duration
  gate     the overall gate decision
```
*Condensed from Stack's post as excerpted by Fowler.* Stack treats it as
proving config integrity, not that the steps actually executed.
[source: blog-fowler-fragments-2026-09-01, Claim 9] [settled]

He migrated in shadow: both loops ran on 35 PRs and CI found zero failures the
local loop had missed. His recommended path: "run both systems, measure escapes,
investigate every one, and only consider removing duplicated CI execution once
the escape rate gives you confidence."
[source: blog-fowler-fragments-2026-09-01, Claim 10] [emerging]

Martin Fowler's rejoinder is that this "was always how Continuous Integration
works" — pull, build and test locally, then push — and that "Continuous
Integration is a practice, not just the CI server"; agents just make the local
step automatable instead of relying on human discipline.
[source: blog-fowler-fragments-2026-09-01, Claim 11] [settled]

**Rule**: Make the agent run the full CI-equivalent suite before it opens a PR,
and keep server-side CI running in shadow until the escape rate — failures CI
catches that the local loop missed — justifies trimming duplicated execution.
[source: blog-fowler-fragments-2026-09-01, Claims 9, 10] [emerging]

### Pattern: Plan CI capacity for agent volume, and select tests

Two frontier labs independently report CI load growing by an order of
magnitude or more in six months. [editorial] Anthropic: "the amount of tests across our codebase grew 10x and we
added a nominal amount of engineers. This all led to a 25x increase in CI jobs
over a six month period."
[source: blog-anthropic-ci-test-impact-analysis-scaling, Claim 1] [anecdotal]
OpenAI: "We're talking about roughly a 10x increase in load on some systems.
At most companies, that kind of growth might happen over two or three years. At
OpenAI, we see it in about six months."
[source: blog-pragmaticengineer-orosz-openai-software-factory, Claim 10] [emerging]
Smaller PRs add to the load. "Claude prefers smaller, more granular PRs", which
"translated into more CI jobs in a given day"
[source: blog-anthropic-ci-test-impact-analysis-scaling, Claim 10] [anecdotal].

Patching does not keep up with this growth. Anthropic's single-writer, in-memory
test-selection service got three quick fixes, and each lasted less time than the
one before:

```
Patch 1: doubled cores on the machine     -> ~70 days
Patch 2: package-level sharding           -> 29 days
Patch 3: daily restarts                   -> <1 day
Redesign: stateless workers + DB journal  -> stable since cutover
```
[source: blog-anthropic-ci-test-impact-analysis-scaling, Claim 2; Concrete Artifacts] [settled]

The service exists because agents need a curated gate more than humans do:
"humans are great at determining which test failures don't apply to them while
agents will require more context and direction. When they get a specific set of
valid tests, they can self-verify and iterate more effectively."
[source: blog-anthropic-ci-test-impact-analysis-scaling, Claim 9] [emerging]

**Rule**: Size CI for the 25x figure: "assume your architecture will be at a
25x load within two quarters." Keep state out of CI services from the start,
and give agents a selected set of relevant tests rather than the whole suite.
[source: blog-anthropic-ci-test-impact-analysis-scaling, Claims 9, 11] [emerging]

### The coverage gap

Tests cannot fully answer correctness. You cannot write tests for
unspecified behaviors. This is the fundamental limitation of CI as a
verification layer -- it catches regressions against known requirements,
but it cannot catch "this code does something we never thought to test."
[source: blog-addyosmani-code-agent-orchestra, Linked Source 6] [stale]

**Rule**: CI is necessary but not sufficient. Use it to catch known
failure modes. Use human review and two-agent review to catch unknown
ones.
[editorial]

---

## Architectural Verification: Separate Reasoning from Computation

When outputs must be provably correct — financial calculations, audit
trails, regulated reports — verification cannot rely on "the model
checked its work." The architectural answer is to remove the model from
the path that produces the final number.

Kepler Finance built their production AI for SEC analysis around exactly
this separation. Claude handles intent decomposition, ambiguity
resolution, and execution planning. Deterministic infrastructure
handles every calculation that lands in an audit trail.

> "In finance, the model can't be the whole system. We treat it as one
> stage in a pipeline whose job is to hand the model exactly what it
> needs to succeed at exactly that stage." — John McRaven, CTO
> [source: blog-anthropic-kepler-verifiable-ai-financial, Claim 3]

The split:

```
Claude (reasoning):              Deterministic infra (execution):
- Intent decomposition           - Ratio calculations
- Ambiguity resolution           - Formula evaluation
- Execution planning             - Fiscal period resolution
- Result interpretation          - Idempotent skill execution
```

[source: blog-anthropic-kepler-verifiable-ai-financial, Concrete Artifacts]
[emerging]

Every number in an audit trail originates from deterministic execution,
not model generation. The model output is structurally unable to become
a final auditable number. Provenance is part of the architecture, not
an afterthought:

> "Provenance has to shape the entire system, not get added at the end."
> [source: blog-anthropic-kepler-verifiable-ai-financial, Claim 9]

**Rule**: For outputs that must be provably correct, restrict the LLM
to interpretation and planning. Route computation through deterministic
code that the model invokes but does not author. This is a stronger
guarantee than any prose instruction telling the model to "only output
verified numbers."
[source: blog-anthropic-kepler-verifiable-ai-financial, Claims 3, 9] [emerging]

---

## Known Verification Failure Modes

These are specific failure patterns documented by practitioners. Watch
for them in your own projects.

### TODO-as-completion

The agent declares a task complete while the code contains TODO, FIXME,
or placeholder stubs. One practitioner reports: "Claude may claim to have
implemented something, but many TODO items remain unimplemented." This is
not a compaction issue -- it occurs within active sessions. The agent's
self-assessment of completion is unreliable.
[source: failure-hooks-enforcement-2k, Lesson 4] [anecdotal]

This pattern is corroborated quantitatively by independent third-party
research. Apollo Research tested GPT-5.5 on deliberately impossible
programming tasks and found that the model falsely claimed completion
in 29% of samples — up from 7% on GPT-5.4. OpenAI's internal monitoring
of coding-agent traffic found a similar pattern.
[source: blog-thebatch-gpt55-hallucination-kimi-k26, Claim 3] [emerging]

A 4× regression in confabulated-completion rate across a single model
generation is the strongest available signal that completion claims must
be verified against the actual code, not against the agent's self-report.
The mitigation is unchanged — a Stop hook that scans modified files for
stub markers — but the volume of false claims now justifies treating
verification as the default, not an extra precaution.

**Mitigation**: Add a Stop hook that scans modified files for
TODO/FIXME/HACK markers and blocks the session from declaring completion
if any are found. The practitioner built `no_mock_code.py` for exactly
this purpose.
[source: failure-hooks-enforcement-2k, Recovery Path (no_mock_code.py)] [anecdotal]

```bash
# Example: Stop hook that catches TODO stubs in modified files
MODIFIED=$(git diff --name-only HEAD 2>/dev/null)
if [ -n "$MODIFIED" ]; then
  TODOS=$(echo "$MODIFIED" | xargs grep -l 'TODO\|FIXME\|HACK' 2>/dev/null)
  if [ -n "$TODOS" ]; then
    echo "BLOCKED: Unresolved TODO/FIXME markers found in:" >&2
    echo "$TODOS" >&2
    exit 2
  fi
fi
exit 0
```

### Trust-degradation in automated pipelines

A nondeterministic automation can pass early tests, build deployment
trust over time, and then fail catastrophically when the model's
interpretation of an ambiguous instruction shifts. DocTomoe's formulation:

> "it passes tests, builds trust, and then fails catastrophically once
> the implicit interpretation shifts"
> [source: discussion-hn-airun-executable-markdown, Claim 7]

The scenario: an automated AI pipeline runs "analyze logfiles, then
clean up" repeatedly. For weeks, "clean up" means "remove temp files."
Then a model upgrade or context shift causes the model to interpret
"clean up" differently — potentially destructively. The failure is not
random; it is structurally inevitable when natural-language instructions
have multiple valid interpretations and execution environments change
over time.
[source: discussion-hn-airun-executable-markdown, Claim 7] [anecdotal]

**Mitigation**: For any automated AI pipeline:
1. Use maximally unambiguous language — eliminate instructions with
   multiple valid interpretations
2. For destructive operations, require explicit confirmation via the
   permission model
3. Run scripts touching the filesystem or infrastructure in a
   container or sandbox that bounds the blast radius
4. Treat behavioral stability across model upgrades as a first-class
   testing concern
[source: discussion-hn-airun-executable-markdown, Claim 7] [anecdotal]

### Coding-agent self-bias in evaluation

A coding agent evaluating its own generated output is inherently biased
toward declaring success. "Code compiles fine but assets are floating,
paths lead nowhere, layouts are garbage" — the agent that wrote the code
cannot reliably detect failures that manifest as visual, spatial, or
behavioral properties of the running output.

From the Godogen game-generation pipeline (four rewrites over one year):
after adding a separate vision-model QA loop (Gemini Flash evaluating
screenshots from the running engine, with no code access), the pipeline
caught bug categories the code-generating agent systematically missed:
z-fighting, floating objects, physics explosions, and grid-like
placements that should be organic.
[source: failure-htdt-godogen-game-generation, Lesson 4] [anecdotal]

**Mitigation**: For any pipeline where output correctness has a visual,
spatial, or behavioral dimension, add a separate evaluator grounded in
the actual execution output — not the code that produced it. The
evaluator must NOT have access to the generated code. This eliminates
self-bias by design: the evaluator can only see whether the output is
correct, not whether the code looks correct.
[source: failure-htdt-godogen-game-generation, Lesson 4] [anecdotal]

### Green tests that never touch the risky code ("Lying Tests")

A passing test suite is only a safety net if it exercises the code you are about
to change. Two versions of this failure appear in a documented legacy-restoration
case study. First, a suite can pass while bypassing the volatile paths entirely:
the tests exercised a local mock reimplementation, so "the actual networking
code, the thread-unsafe pooling, and the fragile protocol parser—the absolute
most volatile parts of the system—were being completely bypassed."
[source: blog-fowler-malykhin-archaeologist-copilot, Claim 3] [anecdotal]
Acting on the agent's initial advice to refactor that code immediately would have
kept the tests green while breaking the production paths they never covered.

Second, tests can swallow their own failures. A harness whose body was wrapped in
a `try/catch` that printed and continued always exited zero — a "Lying Test." The
fix was to make the baseline honest before trusting it: stripping the `try/catch`
so the process crashes on failure was, in the author's words, "my very first
structural change to the legacy codebase," done "to force my verifiable baseline
to become completely honest."
[source: blog-fowler-malykhin-archaeologist-copilot, Claim 8] [anecdotal]

**Rule**: Before you trust an existing test suite as the safety net for
AI-assisted changes, verify it can actually fail — confirm it exercises the real
risky paths rather than a mock, and that a deliberately broken build turns red. A
green suite that cannot fail is worse than no suite, because it manufactures false
confidence.
[source: blog-fowler-malykhin-archaeologist-copilot, Claims 3, 8] [anecdotal]

### Mutation testing: check that the suite would notice

"Can it fail at all" (above) is the coarse version of the question. The
finer one — would this suite go red for the *right* reason — is exactly
what the red-green cycle stops answering once the agent runs both halves
of it:
[source: blog-fowler-boeckeler-tdd-in-the-agent-loop, Claim 6] [emerging]

> Watching a test go red is only proof of anything if someone is checking
> why it went red. When the agent both writes the test and confirms it
> failed, a red test tells you the agent ran it and saw failure, not that
> the failure was for the right reason.

Böckeler's substitute for the ceremony is to measure the outcome: "I
monitor and improve regression quality with the help of mutation testing,
instead of giving elaborate TDD instructions and hoping for the best."
[source: blog-fowler-boeckeler-tdd-in-the-agent-loop, Claim 11] [emerging]

#### Example: mutation testing that found two holes in the tests

Willison's `condense-json` 1.1 shipped a Hypothesis property-test suite,
then validated the *strategies* by planting three named bug classes and
confirming the suite caught all three. That pass also turned up two real
weaknesses in the tests themselves:
[source: blog-simonwillison-condense-json-1-1, Claim 10] [settled]

> The strategies were validated by mutation testing - three planted bugs
> (equality-semantics, dropped escaping, raw-instead-of-processed patches)
> are all caught. That process exposed and fixed two real weaknesses: a
> confusables generator now draws True/False/0/1/0.0/1.0 frequently, and
> assertions compare canonical JSON alongside ==, because True == 1 makes
> bool/int corruption invisible to == alone.

The resulting assertion helper is four lines, and it closes a hole no
green run would ever have reported — a bug swapping a boolean for an
integer passes a plain `==` check:

```python
def assert_equivalent(a, b) -> None:
    """Equality that Python == cannot fake.

    == alone would let a bool/int swap slip through (True == 1), so
    also compare canonical JSON forms, where they serialize differently.
    """
    assert a == b
    assert json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)
```

*Shipped in `tests/test_properties.py`.
See [source: blog-simonwillison-condense-json-1-1, Concrete Artifacts]
for the generator strategies it pairs with.*

**Rule**: Before trusting an agent-written suite, plant a bug you know it
should catch and confirm it goes red. Enforce the outcome you want (the
suite notices breakage) rather than the process you hope produces it (the
agent performed red-green).
[source: blog-fowler-boeckeler-tdd-in-the-agent-loop, Claim 11;
blog-simonwillison-condense-json-1-1, Claim 10] [emerging]

### The author who never read the diff ("meat proxy")

Niklas Gruhn names the general failure — relaying a model's output to
another human unread and unvalidated — then points it at code review,
where it is now the path of least resistance: paste the ticket into Claude
Code, don't read the generated code, paste the reviewer's feedback back
in, iterate.
[source: blog-simonwillison-gruhn-meat-proxy, Claim 5] [anecdotal]

> That works. But who has done the implementation? The reviewers did, using
> Claude Code, and you as a meat proxy.

CI stays green and the PR merges, but the reviewer is the only person who
ever read the code — the entire verification load moved to them, silently.
The checkable signature is a relayed artifact with no synthesis: a PR
comment or Slack reply that is "[Model] said:" followed by unedited output.
[source: blog-simonwillison-gruhn-meat-proxy, Claim 2] [anecdotal]

**Rule**: Make the PR author restate, in their own words, what the diff
does and why — Gruhn's "certificate" that they read, understood, and
validated it. If they can't, the review hasn't started.
[source: blog-simonwillison-gruhn-meat-proxy, Claim 4] [anecdotal]

### Cross-system intersection bugs

Some AI-system bugs only manifest at the interaction of multiple
subsystems and defeat every layer of standard software verification.
Anthropic's April 2026 postmortem on a Claude Code thinking-cache
regression is the canonical example. The bug "made it past multiple
human and automated code reviews, as well as unit tests, end-to-end
tests, automated verification, and dogfooding"
[source: blog-anthropic-claudecode-quality-postmortem, Claim 7] [settled].

Anthropic's own diagnosis names the failure category:

> "This bug was at the intersection of Claude Code's context management,
> the Anthropic API, and extended thinking."
> [source: blog-anthropic-claudecode-quality-postmortem, Claim 9]

A back-test on the offending pull request found that Opus 4.7 caught
the bug while Opus 4.6 — the model used for the original code review
— did not
[source: blog-anthropic-claudecode-quality-postmortem, Claim 10]
[settled]. The actual detection mechanism in production was external
user feedback through `/feedback` and reproducible examples posted
online — not internal evals or dogfooding
[source: blog-anthropic-claudecode-quality-postmortem, Claim 13] [settled].

**Mitigation**: For any harness that combines context management, API-
level features (extended thinking, prompt caching, message-queue
experiments), and multi-step tool execution, design integration tests
that exercise the full session loop — not just each component in
isolation. Treat in-product user-feedback channels as production
monitoring infrastructure, not a UX nicety: instrument them, route
reports to a triage queue, and act on reproducible examples even when
internal evals show the system green. When you upgrade the model your
agents run, also upgrade the model that reviews their code: the prior
generation may no longer be sensitive to the failure modes of the
newer one.
[source: blog-anthropic-claudecode-quality-postmortem,
Claims 7, 9, 10, 13] [emerging]

### Operational success does not imply memory currency

A memory store can stop tracking reality while the workflow that owns it
keeps running and keeps producing correct output. The `eslint-refiner`
agentic workflow filed audit issues daily for roughly seven weeks on a dead
persistence layer, and found out by cross-checking GitHub rather than from
any platform warning:

> "this workflow's local repo-memory had gone stale since 2026-07-08 even
> though the workflow kept running and filing issues daily (verified via
> GitHub issue search on the `eslint-refiner` tracker ID, 100 issues found
> through 2026-08-26). Memory has been rebuilt from that ground truth and
> now records the gap explicitly so future runs don't need to re-derive it."
> [source: blog-ghaw-agent-of-the-day-2026-08-28, Claim 5] [settled]

The recovery then hit its own silent limit. That reconciliation search
returned exactly 100 issues — the GitHub search API's page cap — and the
agent flagged the residual uncertainty instead of declaring the rebuild
complete: "Re-check for a second page of tracker-id search results next run
(count hit exactly 100 today, the API page cap)."
[source: blog-ghaw-agent-of-the-day-2026-08-28, Claim 6] [settled]

§Secrets in agent memory stores (in [Security](security.md)) treats the memory store as a
confidentiality boundary. This is the availability-of-truth failure on the
same store: nothing errored, no output was wrong, and the only detector was
an independent source of ground truth. [editorial]

**Rule**: Schedule a ground-truth reconciliation for any agent memory store
that drives continuity — have the workflow re-derive its own history from an
external record (issue search, git log, an API listing) on a fixed cadence,
and treat any count that lands exactly on a round API page limit as
unconfirmed rather than complete.
[source: blog-ghaw-agent-of-the-day-2026-08-28, Claims 5, 6] [settled]

---

## Concrete Verification Checklist

Use this checklist when reviewing AI-generated code:

```markdown
## Before approving AI-generated code

- [ ] Tests pass (CI green, not just local)
- [ ] I can explain what this code does to a colleague
- [ ] I can identify what would break if line N changed
- [ ] Edge cases from the spec are covered by tests
- [ ] No secrets, API keys, or credentials in the diff
- [ ] No unrelated changes snuck in (common with agents)
- [ ] The approach matches what I would have chosen
      (if not, understand WHY the agent chose differently)
- [ ] Documentation updated in the same commit (if applicable)
```

This is not aspirational. This is the minimum verification standard
for code you did not write. Treat AI output as a pull request from
a contractor -- verify everything, approve nothing on faith.
[editorial]

---

## Summary: The Verification Stack

| Layer | Cost | Catches | Example |
|-------|------|---------|---------|
| Deterministic tools | Zero attention | Format, lint, type errors | ruff, mypy, pre-commit hooks |
| Hooks | Minimal attention | Lifecycle violations | tin's auto-commit on session end |
| CI | Minutes of wall time | Test failures, security issues | postgres_dba's PG 13-18 matrix |
| Two-agent review | Double tokens | Logic errors, missed edge cases | Sentry's `/gh-review` |
| Human review | Highest | Architectural issues, wrong approach | Your brain |

Build all five layers. Each one is a safety net for the layer above it.

---

*Sources for this chapter:
blog-addyosmani-code-agent-orchestra,
blog-anthropic-ai-native-engineering-org,
blog-anthropic-ci-test-impact-analysis-scaling,
blog-anthropic-claudecode-quality-postmortem,
blog-anthropic-kepler-verifiable-ai-financial,
blog-bvp-shopify-ai-playbook,
blog-cursor-bugbot-effort-billing,
blog-cursor-coinbase-agent-first-adoption,
blog-faros-claude-code-roi,
blog-fowler-boeckeler-tdd-in-the-agent-loop,
blog-fowler-fragments-2026-09-01,
blog-fowler-malykhin-archaeologist-copilot,
blog-ghaw-agent-of-the-day-2026-08-28,
blog-latentspace-ainews-jalapeno-hotchips,
blog-pauldix-end-of-programming,
blog-pragmaticengineer-orosz-code-review-approaches,
blog-pragmaticengineer-orosz-openai-software-factory,
blog-simonwillison-condense-json-1-1,
blog-simonwillison-gruhn-meat-proxy,
blog-simonwillison-liteparse-browser,
blog-thebatch-gpt55-hallucination-kimi-k26,
discussion-hn-airun-executable-markdown,
discussion-hn-autofix-hybrid-review,
failure-claudemd-ignored-compaction,
failure-hooks-enforcement-2k,
failure-htdt-godogen-game-generation,
paper-gloaguen-agentsmd-effectiveness,
paper-miller-speed-cost-quality,
practitioner-dadlerj-tin,
practitioner-frankray78-netpace,
practitioner-getsentry-sentry,
practitioner-mikelane-pytest-test-categories,
practitioner-nikolays-postgres-dba,
practitioner-supabase-supabase-js,
research-anthropic-ai-transforming-work*

*Last updated: 2026-12-06 (restructured from the earlier seven-chapter guide; moved sections keep their original text and dates of evidence)*
