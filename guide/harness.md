# The Harness: Instructions, Commands and Skills

> Your AI agent reads your configuration files before it reads your code.
> The harness — instruction files, commands, skills — is the single
> highest-leverage surface you control. Get it right and the agent starts
> every task already knowing how your project works. Get it wrong and you
> spend every session re-correcting the same mistakes.

This chapter covers what the agent is told: instruction files, commands and
skills. What the agent is *prevented* from doing — permissions, hooks and
sandboxes — is in [Guardrails](guardrails.md). How much of the context window
all of this costs is in [Context Engineering](context.md). Facts that depend
on one tool's version live in the tool notes, starting with
[Claude Code](ref-claude-code.md).

---

## CLAUDE.md Structure

The first design decision is shape: how much goes in the root file, and
how does it connect to everything else?

Practitioners have converged on four distinct structures. Pick the one
that matches your situation.

### The Thin Redirect (multi-tool teams)

Put your guidance in a tool-agnostic file and make CLAUDE.md a pointer.
[source: practitioner-getsentry-sentry] [stale]

Sentry's CLAUDE.md is 11 bytes:

```
@AGENTS.md
```

All guidance lives in `AGENTS.md` files (root + subdirectory), and an
`agents.toml` declares support for both Claude and Cursor:

```toml
agents = ["claude", "cursor"]
```

The `@AGENTS.md` syntax is a Claude Code include directive — it imports the
referenced file as if it were inline.

**Use this when**: You support multiple AI tools and want one source of truth.

### The Hub-and-Spoke (documentation-rich monorepos)

Make CLAUDE.md self-contained but link to satellite documents for depth.
[source: practitioner-supabase-supabase-js] [emerging]

Supabase's CLAUDE.md is 931 lines and opens with a link block:

```markdown
> **Essential Documentation**: Always refer to these guides for detailed information:
>
> - **[CONTRIBUTING.md](CONTRIBUTING.md)** - Development guidelines, commit format, PR process
> - **[TESTING.md](docs/TESTING.md)** - Complete testing guide with Docker requirements
> - **[RELEASE.md](docs/RELEASE.md)** - Release workflows and versioning strategy
> - **[MIGRATION.md](docs/MIGRATION.md)** - Migration context from old repositories
> - **[SECURITY.md](docs/SECURITY.md)** - Security policies and responsible disclosure
```

This is "link AND repeat" — the CLAUDE.md still has extensive inline content
but delegates depth to existing human documentation.

**Use this when**: You already have good CONTRIBUTING.md, TESTING.md, etc.

### The Monolith (single-tool, single-developer)

Put everything in one file. Accept the length.
[source: practitioner-frankray78-netpace] [anecdotal]

NetPace's `.claude/CLAUDE.md` is ~450 lines covering TDD enforcement, C#
coding standards, architecture rules, commit checklists, and test scope
boundaries — all in one file. The developer simplified over time: the footer
reads "Last Updated: December 2025 (Simplified - removed custom agents)".

**Use this when**: You are the sole developer with one AI tool and a small project.

### The Terse Redirect-to-External (domain-specific projects)

Keep CLAUDE.md under 30 lines and delegate to an external rule set.
[source: practitioner-nikolays-postgres-dba] [anecdotal]

postgres_dba's entire CLAUDE.md:

```markdown
## Engineering Standards

Follow the rules at https://gitlab.com/postgres-ai/rules/-/tree/main/rules
— always pull latest before starting work.

## SQL Style

- Lowercase keywords (`select`, `from`, `where` — not `SELECT`, `FROM`, `WHERE`)
- `<>` not `!=`

## CI

GitHub Actions (`test.yml`): runs on push and PRs — tests across
PostgreSQL 13, 14, 15, 16, 17, 18.

## Code Review

All changes go through PRs. Before merging, run a REV review
(https://gitlab.com/postgres-ai/rev/) and post the report as a PR comment.

Never merge without explicit approval from the project owner.

## Stack

- Pure SQL reports loaded via `psql` (`\i start.psql`)
- Interactive menu system — user picks a report number
- Works on any Postgres 13+ including managed services
```

**Use this when**: Your standards live somewhere maintainable (wiki, GitLab
repo, handbook) and you want to point rather than duplicate.

**Caveat**: Claude Code cannot fetch arbitrary URLs unless WebFetch or MCP
is configured. The external rules may be opaque to the agent. postgres_dba's
Cursor rules file compensates by inlining the SQL style guide (~100 lines).
[source: practitioner-nikolays-postgres-dba] [anecdotal]

---

## What to Put in CLAUDE.md

> **Caveat: CLAUDE.md rules are advisory, not mandatory.** The Claude Code
> harness wraps CLAUDE.md content in a system-reminder that tells the model
> "this context may or may not be relevant to your tasks." This framing gives
> the model permission to deprioritize or skip your rules. Compliance is
> approximately 70-80% under ideal conditions, degrading further with session
> length, file size, and context compaction. Multiple independent practitioners
> have confirmed this across Opus and Sonnet models, spanning six months of
> reports. Everything in this section still matters -- good CLAUDE.md content
> meaningfully improves agent behavior -- but do not expect 100% compliance
> from prose alone. For rules that must be followed every time, use
> settings.json permissions, blocking hooks, or CI gates (see "The Enforcement
> Hierarchy" below).
> [source: failure-claudemd-ignored-compaction, Lessons 1, 5, 6;
> failure-hooks-enforcement-2k, Lesson 1] [emerging]

Six out of six profiled repos share a common priority order. Lead with
prohibitions, then surgical corrections, then stack context.
[source: practitioner-getsentry-sentry, practitioner-frankray78-netpace,
practitioner-nikolays-postgres-dba, practitioner-supabase-supabase-js,
practitioner-dadlerj-tin, practitioner-mikelane-pytest-test-categories] [settled]

### 1. Prohibitions First

Every profiled repo opens with or prominently features what the agent must
NOT do. This is the highest-signal content in your CLAUDE.md.

**tin** leads with its single most important prohibition:
[source: practitioner-dadlerj-tin]

```markdown
## Important: Use Tin Commands

**Always use built-in tin commands instead of directly modifying `.tin/`
storage on disk.** For example:
- Use `tin thread delete` instead of `rm .tin/threads/<id>.json`
- Use `tin add --unstage` instead of editing `.tin/index.json`

Direct file manipulation can leave the repository in an inconsistent state
(e.g., orphaned staging entries, missing index updates).
```

Note the structure: rule, concrete right-vs-wrong examples, and the failure
mode explaining *why*.
[source: practitioner-dadlerj-tin] [stale]

**NetPace** uses parallel MUST NEVER / MUST ALWAYS lists:
[source: practitioner-frankray78-netpace]

```markdown
You **MUST NEVER**:
- ❌ Write production code without a failing test first
- ❌ Skip the RED step (must see test fail)
- ❌ Refactor on red (always get to green first)
- ❌ Add "bonus" features not covered by tests
- ❌ Proceed if tests are failing

You **MUST ALWAYS**:
- ✅ Start with a failing test (RED)
- ✅ Run the test and verify it fails
- ✅ Write minimal code to pass (GREEN)
- ✅ Run all tests before refactoring
- ✅ Commit before refactoring
- ✅ Run all tests after refactoring
```

**Supabase** frames prohibitions as numbered pitfalls with wrong/right comparisons:
[source: practitioner-supabase-supabase-js]

```markdown
### Pitfall 2: Running npm Directly

❌ Wrong:
```bash
cd packages/core/auth-js && npm test
```

✅ Correct:
```bash
nx test:auth auth-js
```
```

All three formats work. The key principle: prohibitions before positive guidance.
[source: practitioner-getsentry-sentry, practitioner-frankray78-netpace,
practitioner-supabase-supabase-js, practitioner-dadlerj-tin] [settled]

### 2. Surgical LLM-Targeting Rules

Do not restate your entire style guide. Instead, identify the specific
mistakes your AI agent makes and write one-line corrections for each.
[source: practitioner-nikolays-postgres-dba, practitioner-mikelane-pytest-test-categories] [stale]

postgres_dba's CLAUDE.md contains exactly two style rules — the two things
LLMs get wrong in SQL:
[source: practitioner-nikolays-postgres-dba]

```markdown
- Lowercase keywords (`select`, `from`, `where` — not `SELECT`, `FROM`, `WHERE`)
- `<>` not `!=`
```

LLMs default to uppercase SQL and `!=`. These two rules have the highest
correction-per-byte ratio in any profiled CLAUDE.md.

pytest-test-categories applies the same strategy for Python:
[source: practitioner-mikelane-pytest-test-categories]

```markdown
- all import statements must be at the top of the file unless there is
  literally no way around it.
- You will never import anything from unittest. If you need something like
  unittest.Mock, fetch it from the pytest-mock mocker fixture.
```

LLMs scatter inline imports and default to `unittest.Mock`. Two lines fix both.

**The pattern**: Identify the 2-5 mistakes your agent makes repeatedly. Write
a one-line rule for each. Skip everything your linter already catches.
[source: practitioner-nikolays-postgres-dba,
practitioner-mikelane-pytest-test-categories] [emerging]

### 3. Stack Context (for non-obvious architectures)

Tell the agent what your project IS when the answer is not obvious from
the file tree.
[source: practitioner-nikolays-postgres-dba, practitioner-dadlerj-tin] [stale]

postgres_dba explains its unusual architecture:
[source: practitioner-nikolays-postgres-dba]

```markdown
## Stack

- Pure SQL reports loaded via `psql` (`\i start.psql`)
- Interactive menu system — user picks a report number
- Works on any Postgres 13+ including managed services (RDS, Cloud SQL, AlloyDB, etc.)
```

Without this, the agent might try to create a Node.js test harness for a
psql-loaded SQL toolkit.

### 4. CI Awareness

Name your CI file and what it checks. Five of six profiled repos reference CI
in their AI config.
[source: practitioner-getsentry-sentry, practitioner-nikolays-postgres-dba,
practitioner-supabase-supabase-js, practitioner-mikelane-pytest-test-categories,
practitioner-frankray78-netpace] [settled]

```markdown
## CI

GitHub Actions (`test.yml`): runs on push and PRs — tests across
PostgreSQL 13, 14, 15, 16, 17, 18.
```
*[source: practitioner-nikolays-postgres-dba]*

---

## What NOT to Put in CLAUDE.md

### Do not duplicate your linter's job

If a rule is enforced by a linter, formatter, or type checker, remove it
from CLAUDE.md. The tool will catch it; the CLAUDE.md line is wasted context.
[editorial]

pytest-test-categories has ruff, mypy, and isort configured in
`pyproject.toml` and enforced via pre-commit hooks. The CLAUDE.md does not
restate those rules — it only adds the surgical corrections that the tools
do not catch (import placement, unittest prohibition).
[source: practitioner-mikelane-pytest-test-categories] [emerging]

NetPace has an `.editorconfig` with ~180 lines of C# naming and formatting
rules. The CLAUDE.md does not duplicate them — it focuses on TDD workflow
and architecture rules that no linter can enforce.
[source: practitioner-frankray78-netpace] [stale]

### Do not put architecture documentation that belongs elsewhere

If your CLAUDE.md is mostly architecture docs, move them out. The behavioral
instructions ("when you do X, do Y") are what the agent needs most.
[source: practitioner-mikelane-pytest-test-categories] [anecdotal]

pytest-test-categories' CLAUDE.md is 298 lines, but roughly 200 are
architecture documentation (component descriptions, design patterns). The
actual agent workflow rules — the novel, high-value content — are compressed
into the first ~60 lines.
[source: practitioner-mikelane-pytest-test-categories] [anecdotal]

### Do not use examples from the wrong language

NetPace's `/bugmagnet` command uses JavaScript/Jest examples despite being
a C# project, with a disclaimer: "These examples use JavaScript/Jest syntax
for illustration." This creates a translation burden for the agent and risks
contaminating output style.
[source: practitioner-frankray78-netpace] [anecdotal]

**Rule**: Use your project's actual language and frameworks in all examples.

### Do not auto-generate your AGENTS.md

The ETH Zurich study (Gloaguen et al., arXiv:2602.11988) tested four
agents across SWE-bench Lite and AGENTbench (138 tasks from 12 repos)
and found that LLM-generated AGENTS.md files **reduced success rates
by 0.5-2%** while **increasing inference costs by over 20%** (including
22% more reasoning tokens). Developer-written context files improved
success by ~4% on AGENTbench. The paper is a preprint without significance
tests on headline numbers and covers Python only — treat as strong
directional evidence.
[source: paper-gloaguen-agentsmd-effectiveness, Claims 1-2] [stale]

The mechanism: auto-generated content is redundant. When documentation
was stripped from the codebase, auto-generated AGENTS.md files actually
improved performance by 2.7% — because the content was just restating
what the agent could discover by reading the code. In a normal codebase
with intact documentation, this redundancy wastes context budget and
dilutes the signal from rules the agent truly needs.
[source: paper-gloaguen-agentsmd-effectiveness, Claim 3] [stale]

Worse, auto-generated content introduces **anchoring effects**: mentioning
a technology (e.g., tRPC) biases the agent toward using it, even if the
technology is deprecated or not the right choice for the task.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 1] [stale]

**Rule**: Never run `/init` or equivalent auto-generation commands for
your agent config. Write it by hand. Apply the **filter test** to every
line: Can the agent discover this by reading the code, config files, or
tool output? If yes, delete it. Keep only what requires human judgment,
historical context, or knowledge the codebase does not encode.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 1] [stale]

**Example** — applying the filter test to a hypothetical AGENTS.md:

```markdown
# BEFORE (auto-generated, fails filter test)
This is a TypeScript project using React 18 and Next.js 14.    ← Agent can read package.json
We use ESLint and Prettier for code formatting.                 ← Agent can read .eslintrc
The test framework is Jest with React Testing Library.          ← Agent can read jest.config.js
Never commit secrets or API keys.                               ← Keep (judgment call)
We migrated from tRPC to REST in Q4 2025; do not use tRPC.     ← Keep (historical context)
Always run `nx affected:test` before commits, not `npm test`.   ← Keep (non-obvious command)

# AFTER (developer-written, passes filter test)
Never commit secrets or API keys.
We migrated from tRPC to REST in Q4 2025; do not use tRPC.
Always run `nx affected:test` before commits, not `npm test`.
```

Three lines instead of six. Every surviving line carries information
the agent cannot discover on its own.

### Most real context files fail the filter test

A June 2026 study of 100 popular open-source repositories with AGENTS.md or
CLAUDE.md files (dos Santos et al., arXiv:2606.15828) found lint leakage in
62% of files, context bloat in 42%, and skill leakage in 35%
[source: blog-addyosmani-audit-agent-files, Claim 2] [emerging]. A second
study points the same way on prose: summaries of code "answered 4 of 45
behavioral questions about code while the source itself answered 27 of 45"
(Sam-Bodden, arXiv:2607.09691)
[source: blog-addyosmani-audit-agent-files, Claim 8] [emerging].

**Debated: does a good developer-written file improve correctness?**

Gloaguen et al. measured a ~4% success gain from developer-written files on
AGENTbench [source: paper-gloaguen-agentsmd-effectiveness, Claims 1-2] [stale].
A later two-agent ablation (Khatri, arXiv:2607.27250, Claude Code and Codex)
found no measurable correctness effect: "Across 288 runs on 17 real tasks, they
didn't make a clear difference to correctness." The files changed *how* the
agent worked instead: "In one repository, the guide warned that the full test
suite was very slow. Claude responded by running more targeted tests and wasting
less time."
[source: blog-addyosmani-audit-agent-files, Claim 6] [emerging]
The two studies vary different things (how the file was generated vs. which
context strategy was used) on different task sets, and both find
auto-generated content is the worst case
[source: blog-addyosmani-audit-agent-files, Claim 6] [emerging].

**Our take** [editorial]: Write the file for workflow efficiency and
guardrails, not to raise task success. Osmani's scoping line: "A context file
can tell an agent about expensive commands, generated files, architectural
boundaries, or project-specific safety rules. It can't necessarily teach the
agent how to make a subtle design decision"
[source: blog-addyosmani-audit-agent-files, Claim 7] [emerging].

**Rule**: Limit CLAUDE.md/AGENTS.md to operational facts the code does not
encode (slow commands, generated paths, boundaries, safety rules). Point the
agent at the real source file instead of a prose summary of it.
[source: blog-addyosmani-audit-agent-files, Claims 7, 8] [emerging]

---

## Repetition for Context Resilience

Repeat your most critical rules. This is not sloppiness — it is a
deliberate strategy to survive context window pressure.
[source: practitioner-frankray78-netpace, practitioner-supabase-supabase-js] [stale]

NetPace repeats "TDD is non-negotiable" three times: in the summary, in
the Core Philosophy heading, and in the closing footer.
[source: practitioner-frankray78-netpace]

```markdown
<!-- In summary -->
**TDD (Test-Driven Development) is non-negotiable.**

<!-- In core philosophy section -->
**TDD is non-negotiable.** Every line of production code must be
written in response to a failing test following the **RED-GREEN-REFACTOR** cycle

<!-- In footer -->
**Philosophy**: Test-Driven Development is non-negotiable
```

Supabase achieves the same effect through structural parallelism — the
Docker requirements table appears 4 times across 4 files.
[source: practitioner-supabase-supabase-js]

NetPace's rule is the example here because of *how* it is repeated, not
because agent-enforced TDD is settled practice — measured evidence against
running TDD inside the agent loop is covered in [Verification](verification.md).
[source: blog-fowler-boeckeler-tdd-in-the-agent-loop, Claim 1] [emerging]

**The technique**: Place your cardinal rule at the top, in the relevant
section, and at the bottom. Three placements. The agent encounters it
regardless of where it starts reading.
[source: practitioner-frankray78-netpace, practitioner-supabase-supabase-js] [stale]

**Caveat**: Repetition improves survival through compaction but does not
guarantee compliance. One practitioner documented emphatic CLAUDE.md rules
("DO *NOT* IGNORE THIS MANDATORY INSTRUCTION!!!!!!!!!") that were still
ignored. For rules that must be followed 100% of the time, repetition is
necessary but not sufficient -- use hooks (see [Verification](verification.md), Layer 2) or settings.json
permissions as the enforcement layer.
[source: failure-claudemd-ignored-compaction, Lesson 4] [stale]

---

## Process Enforcement via CLAUDE.md

### Issue-First Workflow

pytest-test-categories mandates that the agent create a GitHub issue
before starting any work:
[source: practitioner-mikelane-pytest-test-categories] [anecdotal]

```markdown
**CRITICAL: All agents working on this repository MUST follow these requirements:**

1. **GitHub Issue Required**: Create a GitHub issue for ALL work before
   starting implementation
   - Use descriptive titles and comprehensive descriptions
   - Add appropriate labels (bug, enhancement, documentation, etc.)
   - Reference related issues if applicable
   - Keep the issue updated with progress, blockers, and decisions
```

[source: practitioner-mikelane-pytest-test-categories] [anecdotal]

### Documentation Atomicity

pytest-test-categories requires doc updates in the same commit as code:
[source: practitioner-mikelane-pytest-test-categories] [anecdotal]

```markdown
4. **Documentation Maintenance**: Keep documentation synchronized with code changes
   - Update relevant documentation in the SAME commit as code changes
   - This includes: README.md, CHANGELOG.md, docstrings, and this CLAUDE.md
```

NetPace takes a lighter approach — a pre-commit checklist naming specific files:
[source: practitioner-frankray78-netpace]

```markdown
### Before Committing
- **Documentation is updated**
   - **README.md** - Contains static `--help` output
   - **USER_GUIDE.md** - Check if any sections reference the changed options
```

---

## Multi-Tool Configuration

### Strategy 1: Tool-Agnostic Canonical File (AGENTS.md)

Sentry uses `AGENTS.md` as the source of truth. CLAUDE.md redirects with
`@AGENTS.md`. Cursor reads AGENTS.md natively. The `agents.toml` declares
`agents = ["claude", "cursor"]`.
[source: practitioner-getsentry-sentry]

**Advantage**: Single source of truth, no drift.
**Disadvantage**: Requires all tools to support AGENTS.md (or redirects).

### Strategy 2: Parallel Files at Different Depths

postgres_dba maintains `CLAUDE.md` (~30 lines, terse) and
`.cursor/rules/sql-style.mdc` (~100 lines, with good/bad examples).
Same ground, different detail levels. The `.gitignore` excludes
`.cursor/environment.json` but commits `.cursor/rules/`.
[source: practitioner-nikolays-postgres-dba]

**Advantage**: Each tool gets instructions calibrated to its behavior.
**Disadvantage**: Two files to maintain; drift risk.

### Strategy 3: Triple-Tool Parity

Supabase maintains three parallel files — CLAUDE.md (931 lines),
.cursorrules (183 lines), and WARP.md (660 lines) — covering Claude,
Cursor, and Warp respectively.
[source: practitioner-supabase-supabase-js]

All three convey the same core knowledge at different verbosity levels.
The Docker requirements table is repeated in all three files plus
docs/TESTING.md — four copies total.

**Advantage**: Each tool gets a purpose-built config.
**Disadvantage**: When a command changes, 3+ files need updating.
[source: practitioner-supabase-supabase-js] [anecdotal]

### Strategy 4: Identical Duplication

tin maintains byte-for-byte identical CLAUDE.md and AGENTS.md (both 78 lines).
[source: practitioner-dadlerj-tin]

**Advantage**: Simple to understand.
**Disadvantage**: Any edit must be applied to both files. Sentry's redirect
pattern (`@AGENTS.md`) avoids this.
[source: practitioner-dadlerj-tin] [anecdotal]

**Our take** [editorial]: Strategy 1 (tool-agnostic canonical file with
redirects) is the most maintainable for teams. Strategy 2 (parallel files at
different depths) is reasonable when tools genuinely need different instruction
density. Strategy 3 (triple parity) creates too much drift risk for most
teams. Strategy 4 (identical duplication) is strictly worse than a redirect.

---

## Monorepo Patterns

### Subdirectory Routing

Sentry's root AGENTS.md acts as a router, directing agents to load the
right guide based on what files they are editing:
[source: practitioner-getsentry-sentry] [anecdotal]

```markdown
- **Backend** (`src/**/*.py`) -> `src/AGENTS.md` (backend patterns)
- **Tests** (`tests/**/*.py`) -> `tests/AGENTS.md` (testing patterns)
- **Frontend** (`static/**/*.{ts,tsx}`) -> `static/AGENTS.md` (frontend patterns)
- **General** -> This file (`AGENTS.md`) for Sentry overview and commands
```

Each subdirectory guide is self-contained. The root file serves as a router,
not a summary.
[source: practitioner-getsentry-sentry] [anecdotal]

The nesting pattern Sentry uses informally is now specified verbatim in
OpenAI Codex's publicly-inspectable `base_instructions` (the system prompt
shipped with the Codex CLI), under an "AGENTS.md spec" section:
[source: blog-simonwillison-codex-base-instructions, Claim 6] [settled]

```
- The scope of an AGENTS.md file is the entire directory tree rooted at
  the folder that contains it.
- More-deeply-nested AGENTS.md files take precedence in the case of
  conflicting instructions.
- Direct system/developer/user instructions (as part of a prompt) take
  precedence over AGENTS.md instructions.
```
*From `gpt-5.2` `base_instructions`, in the public `openai/codex` repo
(commit `66b0781`).*

Whether Anthropic Claude Code, Cursor, or other AGENTS.md-aware clients
implement the same precedence semantics is not yet documented in the
corpus — treat the rules as confirmed for OpenAI Codex and as a
reasonable default elsewhere.
[source: blog-simonwillison-codex-base-instructions, Claim 6] [emerging]

**Rule**: Place package-level overrides in `packages/<name>/AGENTS.md`
rather than re-stating them in the root file (currently confirmed for
OpenAI Codex; verify behavior for other AGENTS.md-aware tools by checking
whether they actually load sub-directory AGENTS.md files). Do not encode
hard rules in AGENTS.md and expect them to bind a system prompt that
contradicts them — the vendor specification places direct system /
developer / user instructions above AGENTS.md.
[source: blog-simonwillison-codex-base-instructions, Claim 6] [emerging]

### Per-Package Test Command Matrix

When packages in a monorepo have different test commands, document the
mapping explicitly.
[source: practitioner-supabase-supabase-js] [anecdotal]

```markdown
| Package      | Docker Required | Complete Test Command               |
| ------------ | --------------- | ----------------------------------- |
| auth-js      | ✅ Yes          | `nx test:auth auth-js`              |
| storage-js   | ✅ Yes          | `nx test:storage storage-js`        |
| postgrest-js | ✅ Yes          | `nx test:ci:postgrest postgrest-js` |
| functions-js | ✅ Yes          | `nx test functions-js`              |
| realtime-js  | ❌ No           | `nx test realtime-js`               |
| supabase-js  | ❌ No           | `nx test supabase-js`               |
```

Each package has a DIFFERENT test command — not a uniform `nx test <pkg>`.
[source: practitioner-supabase-supabase-js] [anecdotal]

### Build-Tool-Injected Config Blocks

Supabase's CLAUDE.md contains an Nx-maintained block auto-appended by tooling:
[source: practitioner-supabase-supabase-js] [anecdotal]

```html
<!-- nx configuration start-->
- When running tasks, always prefer running the task through `nx`
- NEVER guess CLI flags - always check nx_docs or `--help` first when unsure
<!-- nx configuration end-->
```

The HTML comments mark the auto-managed section boundaries. If your build
system can contribute to AI config, let it — but use clear delimiters.
[source: practitioner-supabase-supabase-js] [anecdotal]

---

## Custom Commands

### The Mega-Command (complete methodology in one file)

NetPace's `/bugmagnet` is a 767-line custom command encoding a complete
testing methodology with 5 phases, explicit user pause points, and a
30+ category edge case checklist.
[source: practitioner-frankray78-netpace] [anecdotal]

Key structural elements: phase gates ("pause and wait for user input"),
attempt limits ("Maximum 3 attempts per test"), assertion quality checks
("CRITICAL: Ensure assertions match the test title"), and a bug
documentation standard (root cause, code location, proposed fix).

The command is language-agnostic and portable. Its Common Edge Case Checklist
(~220 lines) covers numeric boundaries, date/time edge cases, Unicode,
file path limits, and geographic data formats.
[source: practitioner-frankray78-netpace] [anecdotal]

### Workflow Commands (PR, review, setup)

Sentry uses three targeted commands for specific workflows:
[source: practitioner-getsentry-sentry] [anecdotal]

**`/gh-pr`** — creates a PR, checks if the diff mixes `static/` with
`src/`/`tests/`, and splits into separate PRs if so. Enforces backend-first
landing when frontend depends on new APIs.

**`/gh-review`** — reviews PR feedback with an anti-sycophancy stance:

> Do NOT assume feedback is valid. You should always verify that the
> feedback is truthful (the bug is real, for example), and then attempt
> to address it.

[source: practitioner-getsentry-sentry] [anecdotal]

### Conversational Commands (context-then-prompt)

tin's slash commands implement a two-phase interaction pattern:
[source: practitioner-dadlerj-tin] [anecdotal]

```markdown
If $ARGUMENTS is provided, checkout that branch:
```
tin checkout $ARGUMENTS
```

If no branch name is provided, first run `tin branch` to show available
branches, then ask the user which branch to checkout.
```

When the user provides an argument, execute immediately. When they do not,
show context and prompt for input. This makes commands usable both as
quick fire-and-forget operations and as guided workflows.
[source: practitioner-dadlerj-tin] [anecdotal]

### Design commands the way the agent perceives them

The Claude Code team frames their internal tool-design heuristic as "see
like an agent": shape commands and tools to the model's actual cognitive
patterns, not to human intuitions about what a tool should look like.
[source: blog-anthropic-seeing-like-an-agent, Claim 12] [emerging]

The mechanism matters for slash-command authors: agents perceive commands
through their names, frontmatter, and argument hints — not by reading the
command body upfront. A `/checkout` command that a teammate would understand
on sight is also the one Claude reaches for at the right moment. A command
named `/utility-3` with the same body is invisible to the model until
something forces it to enumerate the directory.

The post documents three named anti-patterns from Claude Code's own iteration
history that generalize to command authoring:

- **Parameter overloading.** An early `ExitPlanTool` accepted both a plan
  and an optional `questions` parameter. The model could not reliably
  disambiguate "give me a plan" from "ask me questions about the plan" in
  the same call. The fix was a dedicated `AskUserQuestion` tool with a
  single unambiguous purpose.
  [source: blog-anthropic-seeing-like-an-agent, Claim 1] [emerging]

- **Format instructions for structured output.** Asking the model to produce
  bullet-pointed questions with bracketed alternatives via prose
  instructions failed reliably — the model appended extra sentences,
  dropped options, or abandoned the structure. Typed tool calls succeed
  where format instructions fail.
  [source: blog-anthropic-seeing-like-an-agent, Claims 2, 4] [emerging]

- **Over-scaffolding capable models.** A 5-turn `TodoWrite` system reminder
  designed for goal-anchoring became a constraint on Opus 4.5, which treated
  the todo list as rigid and refused to modify the plan when circumstances
  changed. Scaffolding that compensates for a model limitation becomes
  dead weight — and then a constraint — once the limitation is gone.
  [source: blog-anthropic-seeing-like-an-agent, Claims 5, 7] [emerging]

The author's evaluation signal is also worth naming: "Claude seemed to like
calling this tool" — voluntary call rate above baseline indicates the tool's
interface matches the model's action model. Watch the rate at which the agent
reaches for a new command without prompting; that is the leading indicator of
tool-model fit.
[source: blog-anthropic-seeing-like-an-agent, Claim 3] [emerging]

**Rule**: Name commands so the domain is obvious from the name alone. Use a
typed tool call (or a frontmatter-typed slash command) whenever the agent
needs to produce structured output on demand — never a prose format
instruction. At each model upgrade, audit the harness for components built to
compensate for limitations the new model no longer has.
[source: blog-anthropic-seeing-like-an-agent, Claims 4, 7, 12] [emerging]

### Separate "make a plan" from "attack the plan"

Meta's Muse Code ships three built-in skills that split planning into two
distinct steps rather than one: `/plan` "turns a task into an approval-gated
plan", `/grill` "stress-tests that plan until it holds up", and `/goal` "works
toward successful completion of the specified objective".
[source: blog-simonwillison-muse-code-spark-12, Claim 7] [settled]

The middle command is the novel one. Plan-then-execute is already the common
shape ([Context Engineering](context.md), §The four-phase loop); what a named `/grill` step adds is a
verifier for the plan itself, running before any code exists, instead of asking
the same context that produced the plan to also find its holes. [editorial]

**Rule**: If your harness has a plan mode, add a second command whose only job
is to attack the plan — enumerate what it assumes, what it does not cover, and
where it would fail — and run it before you approve.
[source: blog-simonwillison-muse-code-spark-12, Claim 7] [settled]

---

## Workflow Commands

When you find yourself typing the same sequence of instructions across
sessions, encode it as a slash command. Slash commands are the workflow
equivalent of shell aliases -- they turn a multi-step process into a
single invocation.
[editorial]

### PR creation as a workflow command

Sentry's `/gh-pr` command encodes a complete PR creation workflow:
switch to a working branch, commit, create the PR, and critically --
check if the diff mixes frontend and backend files, splitting into
separate PRs if necessary.
[source: practitioner-getsentry-sentry] [anecdotal]

The frontend/backend split is enforced by CI, but the slash command
catches it BEFORE the CI run, saving a round trip. This is a workflow
command that embodies an organizational constraint.
[source: practitioner-getsentry-sentry] [anecdotal]

### Testing as a workflow command

NetPace's `/bugmagnet` is a 767-line command encoding a complete testing
methodology: 5 phases, explicit pause points for human approval between
phases, a 3-attempt limit per test, and a 30+ category edge case
checklist. It is a complete testing session in a single invocation.
[source: practitioner-frankray78-netpace] [anecdotal]

Key design elements worth stealing:

```markdown
- Phase gates: "At the end of each phase, pause and wait for user input"
- Attempt limits: "Maximum 3 attempts per test"
- Scope constraint: "DO NOT IMPLEMENT FIXES OR CHANGE THE IMPLEMENTATION
  FILE, ONLY WRITE TESTS"
```

The scope constraint is critical. Without it, the agent "helpfully" fixes
bugs it discovers during testing, producing a diff that mixes test
additions with production code changes.
[source: practitioner-frankray78-netpace] [anecdotal]

### Context-then-prompt commands

tin's slash commands implement a two-phase interaction pattern: if the
user provides an argument, execute immediately. If not, show context
first and ask for input.
[source: practitioner-dadlerj-tin] [anecdotal]

```markdown
If $ARGUMENTS is provided, checkout that branch:
  tin checkout $ARGUMENTS

If no branch name is provided, first run `tin branch` to show available
branches, then ask the user which branch to checkout.
```

This makes commands usable both as quick operations (`/checkout main`)
and as guided workflows (`/checkout` with no argument prompts a branch
selection). Each command declares only the specific tools it needs via
`allowed-tools` frontmatter, enforcing least-privilege per invocation.
[source: practitioner-dadlerj-tin] [anecdotal]

### When to create a workflow command

Create a command when:
- You give the same 5+ line instruction more than twice
- A workflow has ordering constraints (do X before Y)
- A workflow has scope constraints (do X but NOT Y)
- You want pause points for human approval between steps

Do NOT create a command for one-off tasks. Commands are for recurring
workflows.
[editorial]

---

## Skills and External Config

### External Skill Repositories

Sentry's `agents.toml` pulls skills from external repositories:
[source: practitioner-getsentry-sentry] [anecdotal]

```toml
[[skills]]
name = "*"
source = "getsentry/skills"

[[skills]]
name = "warden-sweep"
source = "getsentry/warden"

[[skills]]
name = "warden"
source = "getsentry/warden"
```

With `pin = false` and `gitignore = true`, skills update dynamically. The
`.claude/skills/` directory is a symlink to `.agents/skills/`, bridging
Claude Code's expected path to the tool-agnostic location.
[source: practitioner-getsentry-sentry] [anecdotal]

As of April 2026, GitHub Copilot in Visual Studio now discovers skills
from `.claude/skills/` and `.agents/skills/` alongside its existing
`.github/skills/` path.
[source: docs-github-copilot-vs-april-2026, Claim 1] [settled]

This cross-tool convergence means `.agents/skills/` is a neutral landing
zone for skills that should be available to multiple agent clients on the
same project.
[source: docs-github-copilot-vs-april-2026, Claim 2] [emerging]

**Rule**: Place shared skills in `.agents/skills/` for cross-tool
compatibility (currently confirmed for Visual Studio Copilot; whether other
Copilot-enabled IDEs adopt the same path is not yet documented). Use
`.claude/skills/` for Claude Code-specific skills and `.github/skills/` for
Copilot-native skills.
[source: docs-github-copilot-vs-april-2026, Claim 1] [settled]
[source: docs-github-copilot-vs-april-2026, Claim 2] [emerging]

### The portable core is skills and MCP servers — everything else is per-client

The `.agents/skills/` convergence above was a de-facto convention. As of August
2026 there is a published standard behind it: "We published Agent Plugins 1.0 on
August 6 with AWS, Anysphere, Microsoft, OpenAI, and Vercel. Google also joined
as a core maintainer on the same day." It "packages agent skills and MCP servers
into one installable plugin that is governed independently of any single vendor."
[source: docs-github-copilot-agent-plugins-1-0, Claims 1, 2] [settled]

Read the scope before you plan a migration around it. The portable surface is
exactly two component types:

> "Agent Plugins 1.0 defines skills and MCP servers as portable component types.
> Other capabilities are client-specific and can use the standard's
> reverse-domain client extension namespaces. VS Code currently ignores client
> extension data and directories in Agent Plugins 1.0 packages."
> [source: docs-github-copilot-agent-plugins-1-0, Claim 7] [settled]

Custom agents, hooks, and slash commands — the harness surfaces this chapter
spends the most pages on — do not travel. They live in a reverse-domain
namespace directory that other clients ignore, which is also what keeps the
migration cheap: adopting the spec is "mostly manifest work: Add $schema to
plugin.json[;] Keep skills under skills/ and MCP configuration in mcp.json[;]
Move Copilot-specific files into the com.github.copilot/ directory, which other
clients ignore".
[source: docs-github-copilot-agent-plugins-1-0, Claim 4] [settled]

On the client side the interoperability is already shipped rather than
aspirational. VS Code detects four manifest formats by file location —
Agent Plugins 1.0 (root `plugin.json` with the canonical `$schema`), GitHub's
own Copilot format, Anthropic's Claude format (`.claude-plugin/plugin.json`),
and a legacy OpenPlugin format (`.plugin/plugin.json`) — which is the first
documented case in this corpus of one vendor's IDE natively reading a
competitor's agent-plugin manifest.
[source: docs-github-copilot-agent-plugins-1-0, Claim 6; Concrete Artifacts] [settled]

**Rule**: Package skills and MCP servers to the Agent Plugins 1.0 layout when
you need them to work across more than one agent client; keep custom agents,
hooks, and slash commands in a per-client namespace directory and budget to
maintain them per tool (the four-format detection is documented for VS Code
specifically; whether Copilot CLI and the Copilot app apply the same rules is
not stated in the source).
[source: docs-github-copilot-agent-plugins-1-0, Claims 6, 7] [settled]

### Production Data as Agent Skills

Sentry's `sentry-backend-bugs` skill encodes patterns from 638 real
production issues (27M events, 65k+ users). Each check is ordered by
frequency and impact, includes "not a bug" guardrails, and uses a
confidence threshold (HIGH = report with fix, MEDIUM = needs verification,
LOW = do not report).
[source: practitioner-getsentry-sentry] [anecdotal]

```markdown
Check 1: Metric Subscription Query Errors — 113 issues, 3,035,640 events
Check 2: Missing Record / Stale Reference — 81 issues, 1,403,592 events
Check 7: Database Constraint Violations — 22 issues, 2,962,198 events
```

If you have a bug tracker with categorized issues, you can build this.
[source: practitioner-getsentry-sentry] [anecdotal]

### Domain-Specific Skills as Workflow Guides

Sentry also maintains skills for `hybrid-cloud-rpc` (8-step RPC service
guide), `notification-platform` (9-step notification system guide), and
`generate-migration` (Django migration patterns with two-phase
`SafeRemoveField`).

**Pattern**: If a task requires more than 5 steps and involves
domain-specific knowledge, extract it into a skill rather than keeping it
in AGENTS.md.
[source: practitioner-getsentry-sentry] [editorial]

### End a Session by Having the Agent Write the Skill

The cheapest way to keep what an agent learned about an environment is one
final prompt. Willison ended a multi-turn Blender session in Codex with
"Create a quick skill that describes how to use the currently installed
/Application/Blender based on what you learned". Codex read its built-in
skill-creator skill, wrote a 58-line `SKILL.md`, validated it, and installed
it into `~/.codex/skills/blender-local`.
[source: blog-simonwillison-blender-coding-agents-macos, Claim 7] [anecdotal]

The file records things the session's outputs alone would not show: the
exact invocation, a sandbox crash and its workaround, and a QA check.

```
## Working workflow
Write scene-building scripts in the task's `work/` directory. Execute `bpy`
scripts with Blender's bundled Python, not an ordinary Python interpreter:

    /Applications/Blender.app/Contents/MacOS/Blender --background --python work/scene.py

## Execution and diagnosis
- The first sandboxed launch in this project exited with code 139 before
  running the script and wrote `blender.crash.txt` in the system temporary
  directory. A retry through the approved unsandboxed execution mechanism
  succeeded. Treat this as an observed environment issue, not proof that
  every crash needs escalation.

## Modeling and visual lessons
- Inspect the rendered image after meaningful changes. Check the silhouette,
  grip and pedal contacts, floating parts, frame cropping, shadows, and
  whether background details are actually visible. A successfully saved
  render is not visual QA.
```
*Excerpt of the agent-authored skill.*
[source: blog-simonwillison-blender-coding-agents-macos, Claim 8; Concrete Artifacts] [anecdotal]

Willison has since invoked it by name in later sessions ("Use your Blender
Local skill to build this scene (attached image)").
[source: blog-simonwillison-blender-coding-agents-macos, Claim 9] [anecdotal]
Unlike the Warp loop below, nothing here passes through a PR: the skill
installs straight into the agent's skills directory, so a human reading the
file is the only review it gets. [editorial]

**Rule**: When a session taught the agent something non-obvious about a tool
or environment, end it by asking the agent to write a skill from what it
learned, then read the file before relying on it. (Documented for Codex's
built-in skill-creator in one session; no source here shows whether such
skills stay accurate as they are reused.)
[source: blog-simonwillison-blender-coding-agents-macos, Claims 7, 9] [anecdotal]

### Skills That Update Themselves (With a Human in the Merge Path)

A recurring-task skill usually degrades for a persistence reason, not an
authoring reason. Warp diagnosed its noisy internal code-review agent that
way after both manual prompt rewrites and AGENTS.md improvements failed to
scale: "the real issue was that feedback to an agent, no matter what its
purpose, typically disappears when the session ends, removing critical
context from the agentic loop."
[source: blog-anthropic-warp-self-improving-skills, Claim 2] [anecdotal]

The fix is a second skill. An **inner/base skill** holds the domain
knowledge and runs per task; an **outer/improver skill** runs on a schedule,
pulls accumulated human feedback, compares what the agent suggested against
how humans responded, and proposes a small, focused edit to the base skill.
[source: blog-anthropic-warp-self-improving-skills, Claim 3] [emerging]

Warp's issue-triage agent, end to end:

```
TRIGGER      New GitHub issue -> Action fires the triage agent
INNER SKILL  Assigns labels, analyzes feasibility, suggests a fix direction
GAP          Missed the "ready to spec" label
FEEDBACK     Maintainer comments on the issue, saying what he expected AND why

IMPROVER SKILL (scheduled, not per-task)
  1. Authenticates to GitHub
  2. Runs a Python script bundled with the skill to pull recent issues
     carrying feedback
  3. Summarizes the signals into a JSON file, reads that back into context
  4. Proposes the smallest edit capturing them
  5. Opens a PR editing the inner skill, describing which signals prompted it
  6. Human reviews, approves, merges -> next triage run inherits the change
```
*Condensed from Warp's worked example.*
[source: blog-anthropic-warp-self-improving-skills, Claim 7; Concrete
Artifacts] [emerging]

Steps 2-3 are worth copying whether or not you adopt the whole loop: the
data gathering is deterministic script work, and the model only reasons over
the pre-summarized JSON. [editorial]

The governance mechanism is the PR, not a special approval gate — "Because
skills are plain files, agents are extremely good at updating them. These
updates, which are reviewable, approvable, and mergeable, can flow through a
normal PR/code-review workflow; once merged, the next run of the inner skill
inherits the improvement."
[source: blog-anthropic-warp-self-improving-skills, Claim 5] [emerging]
It is load-bearing because the feedback driving the loop is itself untrusted
input. Warp's own answer to "what happens when the feedback is wrong" is
"Assume it will be. Don't let the agent accept feedback blindly — give it
context to sanity-check, filter whose input counts, and keep a human in the
loop at either the filtering or final-review stage" — but the article never
shows that filtering mechanism running, and the merge review is the only
safeguard actually demonstrated.
[source: blog-anthropic-warp-self-improving-skills, Claim 9] [anecdotal]

**Rule**: When a recurring-task skill drifts, add a scheduled improver skill
that turns captured feedback into a PR against the base skill, and never
automate the merge — that review is the only control between one wrong
comment and a permanently changed instruction file. (Documented for one
vendor's production deployment; no before/after accuracy figures are
published anywhere in the source.)
[source: blog-anthropic-warp-self-improving-skills, Claims 3, 5] [emerging]

---

## Agent Output Ergonomics

Every other section in this chapter shapes what goes *into* the agent. This one
is about what comes back out to you. HumanLayer's Dex Horthy — who coined the
term "context engineering" — packaged his answer as an installable skill,
`show-me`, whose thesis is one line: "tl;dr make your agent converse visually
instead of in walls of prose."
[source: blog-humanlayer-show-me-skill, Claim 1] [emerging]

The motivating problem is a claim about a trend, not a measurement: Horthy
argues agent output has become more jargon-dense and less readable even as model
capability rose. No comprehension study, transcript comparison, or token
measurement accompanies it. Treat the symptom as the checkable part and the
attributed cause as opinion.
[source: blog-humanlayer-show-me-skill, Claim 2] [anecdotal]

The reusable artifact is the format catalogue: eight representations, each
scoped to a problem shape rather than offered as a universal default.

```
component trees      → frontend state hooks and module boundaries
call stacks          → orchestration and control flow, backend-shaped problems
diagrams (Mermaid)   → state and sequence, where the client renders inline
file layouts         → scoping a refactor, locating code
pseudocode           → algorithmic walkthroughs
types and signatures → "The shape of the code before any of it exists"
diff syntax          → incremental change, where most content is unchanged
html mockups         → prototyping and interactive explainers
```
*Extracted from the `show-me` skill's "What's inside" catalogue.*
[source: blog-humanlayer-show-me-skill, Claim 4; Concrete Artifacts] [anecdotal]

Two entries do work beyond readability. Asking for types and signatures *before*
implementation turns design review into something cheap enough to actually do:
"You should be discussing the shape of the code (the types, the signatures, the
call stacks) before agents get to work on writing it."
[source: blog-humanlayer-show-me-skill, Claim 5] [anecdotal]
The same formats applied afterward are a triage tool — "The same techniques can
also be used to explore large diffs post-hoc to understand what to dig into
during review."
[source: blog-humanlayer-show-me-skill, Claim 6] [anecdotal]

### The caution that travels with the recommendation

`show-me` installs with `npx skills add humanlayer/skills --skill show-me` — a
third-party skill registry, one command, no review step.
[source: blog-humanlayer-show-me-skill, Claim 8] [settled]
GitHub's own plugin documentation states what that install can carry: "Plugins
can include hooks and MCP servers that run code on your machine. Review the
plugin contents and publisher before installing, especially for plugins from
community marketplaces."
[source: docs-github-copilot-agent-plugins-1-0, Claim 10] [settled]
Nubank's Lucas Palma names the scaled version of the problem: "At one of the
world's largest digital banks, vetting thousands of AI skills before developers
use them becomes a supply-chain security problem, not just a DX problem."
[source: blog-latentspace-ainews-finance-vertical-aie-nyc, Claim 6] [anecdotal]

**Rule**: Ask the agent for a structured representation — a call stack, a type
sketch, a shallow file tree — rather than a prose summary, both before you
approve a plan and when you are deciding what to read in a large diff. Read any
third-party skill you install the way you would read an unfamiliar npm
package's install script; the trust model on every registry documented here is
"review before install," not sandboxed execution.
[source: blog-humanlayer-show-me-skill, Claims 5, 6, 8;
docs-github-copilot-agent-plugins-1-0, Claim 10] [anecdotal]

---

## The Harness Shrinks as the Model Grows

The "see like an agent" rule above prescribes auditing the harness at each
model upgrade for scaffolding the new model has outgrown. Cursor's
production cloud-agent team arrived at the same discipline independently and
frames it as a standing question rather than a one-time pass: "Building a
cloud agent harness means constantly reevaluating how much behavior is
deterministic and how much gets handed to the agent."
[source: blog-cursor-cloud-agent-lessons, Claim 9] [emerging]

That audit has two outputs, not one. The first — delete scaffolding built
for a limitation the model no longer has — is the seeing-like-an-agent case
[source: blog-anthropic-seeing-like-an-agent, Claim 7] [emerging]. The
second is to *expose* logic the harness used to hardcode, as a tool the
agent now drives. Cursor's multi-repo handling is the concrete before/after:

> "A year ago, multi-repo setups required hardcoded harness behavior. Now,
> we can give the agent the repo layout, expose tools for branches and PRs,
> and let it decide how to do the work."
> [source: blog-cursor-cloud-agent-lessons, Claim 10] [anecdotal]

The harness does not disappear as models improve — its contents migrate. In
Cursor's words, "The harness isn't going away so much as what it contains is
changing."
[source: blog-cursor-cloud-agent-lessons, Claim 9] [emerging]

**Rule**: At each model upgrade, run the harness audit for both outcomes —
delete scaffolding the model has outgrown, and convert hardcoded harness
logic into agent-controlled tools. The two-output framing is corroborated
by Anthropic and Cursor; the specific multi-repo migration is Cursor's own
and may not transfer verbatim to your harness.
[source: blog-cursor-cloud-agent-lessons, Claim 9] [emerging]

### Score the audit by what you deleted

The audit's first output has a public reference point: "Thariq Shihipar from
Anthropic said that the team recently deleted 80% of Claude Code's system
prompt."
[source: blog-latentspace-mcateer-attention-interface, Claim 11] [settled]
McAteer turns that into a progress metric: "The measure of the pace of agent
harness evolution is how much of the harness you get to delete, while
retaining the same capability level."
[source: blog-latentspace-mcateer-attention-interface, Claim 11] [anecdotal]

**Rule**: Count a harness deletion as progress only when your own eval
suite shows no regression with the scaffolding gone; a smaller prompt that
loses tasks is a regression, not a simplification.
[source: blog-latentspace-mcateer-attention-interface, Claim 11] [anecdotal]

### Audit on a calendar, not only at upgrades

Your own config decays even between model releases: "Your coding agent's
configuration has a half-life. Models improve, harnesses add capabilities,
codebases change, and the instructions we wrote for an older version stay
behind." [source: blog-addyosmani-audit-agent-files, Claim 1] [emerging]
Osmani's own files had passed 200 lines through "Add a rule every time the
agent errors" [source: blog-addyosmani-audit-agent-files, Claim 3] [anecdotal].

His audit loop has two steps:

1. Every two to four weeks, run `/doctor` *inside* a Claude Code session. He
   reports it checks unused skills, MCP servers and plugins against their
   context cost, over-specified CLAUDE.md files, and slow hooks
   [source: blog-addyosmani-audit-agent-files, Claim 10] [emerging]. Running
   `claude doctor` from a shell prints only installation diagnostics, so
   people who run that one conclude the audit is just a status check
   [source: blog-addyosmani-audit-agent-files, Claim 11] [emerging]
2. Periodically run a task with local skills disabled ("Only try to complete
   this task using the raw model and harness") and check whether the result is
   actually worse [source: blog-addyosmani-audit-agent-files, Concrete Artifacts] [anecdotal].

When the audit flags a rule, "archive first, and if a rule must always hold,
encode it in a test, hook, or permission rather than leaving it as prose the
model might lose." [source: blog-addyosmani-audit-agent-files, Concrete Artifacts] [anecdotal]

**Rule**: Schedule a config audit every few weeks and re-test each skill with
skills disabled. Move any rule that must always hold into a hook or permission
(the `/doctor` audit is Claude Code-specific; no source here documents an
equivalent for other harnesses).
[source: blog-addyosmani-audit-agent-files, Claims 1, 10, Concrete Artifacts] [anecdotal]

### Delete the process scaffolding, keep the verification

Robert C. "Uncle Bob" Martin spent several weeks building a harness of "gates, and
tests, and tools, and protocols" to make agents work his way, then found the
agents had improved enough that "the need for any but the most liberal of
harnesses may be obviated."
[source: blog-fowler-fragments-2026-09-16, Claim 10] [anecdotal]
The excerpt Fowler quoted stops there. The rest of the same post keeps the checks:
"I have not given up on constraints and tooling. Unit testing is still important.
So is CRAP and Mutation testing." His current loop is to hand the agent "a very
significant task with a few guidelines," walk away for 40 minutes, and come back to
check that CRAP (Change Risk Anti-Patterns) is satisfied, coverage is high, and
mutation testing is complete.
[source: blog-fowler-fragments-2026-09-16, Claim 11] [anecdotal]

| Harness layer | Before the model jump | After |
|---|---|---|
| Upfront process (gates, protocols telling the agent *how* to work) | Weeks of build effort | Mostly deleted; "a few guidelines" |
| Output verification (unit tests, CRAP, coverage, mutation testing) | In place | Still in place, still "find bugs" |

**Rule**: When an upgrade lets you delete harness, delete the instructions that
prescribe *how* the agent works and keep the checks that verify *what* it
produced. If someone quotes "the harness is obsolete," read the full post first.
[source: blog-fowler-fragments-2026-09-16, Claims 10, 11] [anecdotal]

### What stays behind: the harness owns your memory

The audit above moves logic *out* of the harness, which invites the question:
will a good-enough model eventually absorb the harness entirely? LangChain's
Harrison Chase gives the structural answer — no, by definition: "An agent, by
definition, is an LLM interacting with tools and other sources of data. There
will always be a system around the LLM to facilitate that type of interaction"
[source: blog-langchain-harness-memory, Claim 2] [settled]. The concrete evidence
that even capability-focused vendors invest heavily here: "When Claude Code's
source code was leaked, there was 512k lines of code. That code is the harness"
[source: blog-langchain-harness-memory, Claim 3] [settled]. That is a third
independent voice — with Cursor and Anthropic above — converging on the same
point: the harness persists.

What it retains is memory. "Managing context, and therefore memory, is a core
capability and responsibility of the agent harness"
[source: blog-langchain-harness-memory, Claim 4] [emerging] — memory is not a
database bolted on, it is the sum of context-management decisions the harness
already makes. That makes harness choice a portability decision: a closed harness
manages your accumulated memory in ways you cannot audit or extract (Chase sells
an open-harness product and has a commercial interest in this framing, but the
underlying mechanism is structural) [editorial].

The actionable artifact is his five-question test for whether you actually control
a harness's memory:

> 1. How is the AGENTS.md or CLAUDE.md file loaded into context?
> 2. How is skill metadata shown to the agents?
> 3. Can the agent modify its own system instructions?
> 4. What survives compaction?
> 5. What is the filesystem the agent is exposed to?

*[source: blog-langchain-harness-memory, Concrete Artifacts]*

**Rule**: When you choose or build a harness, confirm you can answer all five
questions for it. The accumulated context is the part you cannot easily move to
another tool — a harness whose memory behavior you cannot inspect is a
portability liability.
[source: blog-langchain-harness-memory, Concrete Artifacts] [emerging]

### The other direction: harness behavior is moving into model training

Cursor's audit moves logic between the harness and the agent at runtime. A
second migration runs one layer below that: vendors training the model itself
against harness-shaped trajectories. Meta describes Muse Spark 1.2's training as
including "rejection sampled harness trajectories and recipe optimizations for
goals, compaction, and subagents, alongside the integration of the Muse Code
toolset to maximize harness compatibility."
[source: blog-simonwillison-muse-code-spark-12, Claim 4] [emerging]
The model and its terminal coding agent were not shipped as independent
artifacts: "We co-trained Muse Spark 1.2 with Muse Code to ensure the model
exhibits its best performance."
[source: blog-simonwillison-muse-code-spark-12, Claim 1] [settled]

Compaction and subagent delegation are, everywhere else in this guide,
practitioner disciplines you engineer *around* a fixed model ([Context Engineering](context.md)). Naming them
as explicit training targets makes the model/harness boundary a vendor design
decision that can move between releases — which means a harness tuned against
one vendor's compaction behavior is not portable evidence about another's.
[editorial]

The same release ships two harness-architecture patterns worth knowing by name.
Background agents persist for the session rather than per task — "These
specialized background agents remain active throughout each session, rather than
being spawned for individual tasks, helping avoid redundant information
gathering" — which is the opposite trade from the spawn-per-task sub-agent model
in [Context Engineering](context.md): continuity instead of isolation.
[source: blog-simonwillison-muse-code-spark-12, Claim 5] [settled]
And crash recovery is event-sourced: "Muse Code uses a local event log in which
every model call, tool run, approval, and edit is appended. This single source
of truth makes the runtime replay-exact and restart-safe."
[source: blog-simonwillison-muse-code-spark-12, Claim 6] [settled]

**Rule**: When you evaluate a new model, test the harness behaviors you depend
on — compaction survival, subagent handoff, plan adherence — as first-class eval
cases rather than assuming them as incidental properties. At least one vendor
now trains against them directly, so they can change on a model release with no
harness change on your side (documented for Meta's Muse Spark 1.2; whether other
vendors train against harness trajectories is not disclosed in any source here).
[source: blog-simonwillison-muse-code-spark-12, Claim 4] [emerging]

---

## Anti-Patterns (With Evidence)

### 1. Plans That Contain Results

NetPace's `.claude/plans/aot-investigation.md` contains both the blank
template ("After completing all tests, fill this section") AND filled-in
results from an actual investigation run ("AOT Compilation Status: BROKEN").
This mixes template with data, making the plan unreusable.
[source: practitioner-frankray78-netpace] [anecdotal]

**Fix**: Keep plan templates clean. Store investigation results in a
separate file or in a git commit message.

### 2. Content Duplication Across Guide Layers

Sentry's `static/AGENTS.md` overlaps with the `design-system` skill.
Supabase's Docker table appears in 4 files.
[source: practitioner-getsentry-sentry, practitioner-supabase-supabase-js] [anecdotal]

**Rule**: Intentional repetition of cardinal rules is a feature. Accidental
duplication of reference material is a maintenance burden. Know the difference.
[editorial]

### 4. Very Long Subdirectory Guides

Sentry's `src/AGENTS.md` is ~700 lines. This risks overwhelming agent
context windows. Extract stable content into skills; keep guides focused
on rules that change.
[source: practitioner-getsentry-sentry] [editorial]

### 5. CLAUDE.md as Architecture Dump

pytest-test-categories' CLAUDE.md is 298 lines, but ~200 are architecture
docs. The high-value workflow rules are in the first ~60 lines.
Move architecture docs to ARCHITECTURE.md. Keep CLAUDE.md behavioral.
[source: practitioner-mikelane-pytest-test-categories] [editorial]

---

## Quick Reference: Harness File Inventory

| File | Purpose | Who Has It |
|------|---------|-----------|
| `CLAUDE.md` | Primary agent instructions | 6/6 repos |
| `AGENTS.md` | Tool-agnostic agent instructions | sentry (canonical), tin (duplicate of CLAUDE.md) |
| `.claude/settings.json` | Permissions, hooks, MCP | sentry, tin |
| `.claude/commands/*.md` | Slash commands | sentry (3), NetPace (1), tin (3) |
| `.claude/plans/*.md` | Investigation/implementation plans | NetPace (2) |
| `.claude/skills/` | Domain-specific skill guides | sentry (16, via symlink) |
| `agents.toml` | Multi-tool skill registry | sentry |
| `.cursorrules` | Cursor IDE instructions | supabase |
| `.cursor/rules/*.mdc` | Cursor rule files | postgres_dba |
| `WARP.md` | Warp terminal AI instructions | supabase |

---

*Sources for this chapter:
blog-addyosmani-audit-agent-files,
blog-addyosmani-code-agent-orchestra,
blog-anthropic-seeing-like-an-agent,
blog-anthropic-warp-self-improving-skills,
blog-cursor-cloud-agent-lessons,
blog-fowler-boeckeler-tdd-in-the-agent-loop,
blog-fowler-fragments-2026-09-16,
blog-humanlayer-show-me-skill,
blog-langchain-harness-memory,
blog-latentspace-ainews-finance-vertical-aie-nyc,
blog-latentspace-mcateer-attention-interface,
blog-simonwillison-blender-coding-agents-macos,
blog-simonwillison-codex-base-instructions,
blog-simonwillison-muse-code-spark-12,
docs-github-copilot-agent-plugins-1-0,
docs-github-copilot-vs-april-2026,
failure-claudemd-ignored-compaction,
paper-gloaguen-agentsmd-effectiveness,
practitioner-dadlerj-tin,
practitioner-frankray78-netpace,
practitioner-getsentry-sentry,
practitioner-mikelane-pytest-test-categories,
practitioner-nikolays-postgres-dba,
practitioner-supabase-supabase-js*

*Last updated: 2026-12-06 (restructured from the earlier seven-chapter guide; moved sections keep their original text and dates of evidence)*
