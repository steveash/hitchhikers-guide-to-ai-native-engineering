# Harness Engineering

> Your AI agent reads your configuration files before it reads your code.
> The harness — CLAUDE.md, settings, commands, hooks, rules — is the single
> highest-leverage surface you control. Get it right and the agent works
> inside your guardrails from the first turn. Get it wrong and you spend
> every session re-correcting the same mistakes.

This chapter shows you exactly how to structure that harness, with every
recommendation grounded in real practitioner configurations.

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

## The Three-Tier Boundary System

NetPace's MUST NEVER / MUST ALWAYS pattern (shown above in "Prohibitions
First") is effective but binary: the agent either always does something
or never does. There is no middle ground for operations that require
human judgment.

The three-tier boundary system adds an intermediate tier — "Ask First" —
for operations that are sometimes appropriate and sometimes dangerous.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 4 (Good Spec)] [stale]

```
Always Do:    "Always run tests before commits"
Ask First:    "Ask before modifying database schemas"
Never Do:     "Never commit secrets or API keys"
```

This framework comes from GitHub's analysis of 2,500+ agent configuration
files. It is a complementary tool to the MUST NEVER / MUST ALWAYS pattern,
not a replacement.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 4] [stale]

### When to use three tiers vs. two tiers

Use the two-tier pattern (MUST NEVER / MUST ALWAYS) when your project
is small, your agent operates in a narrow scope, and every operation is
clearly safe or clearly dangerous. This is NetPace's situation — a solo
developer on a CLI tool where TDD is the universal rule.
[source: practitioner-frankray78-netpace] [anecdotal]

Use the three-tier pattern when your project involves operations with
conditional risk — database migrations, API schema changes, permission
modifications, dependency upgrades. These are not universally dangerous,
but they require human judgment about timing and context.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 4] [stale]

### Example: three-tier boundaries for a web application

```markdown
## Agent Boundaries

### Always Do
- Run the full test suite before committing
- Include type annotations on all new functions
- Update CHANGELOG.md with user-facing changes

### Ask First
- Modifying database migrations (show the migration plan first)
- Changing API response schemas (show affected consumers)
- Adding new dependencies (justify why existing deps don't suffice)
- Modifying authentication or authorization logic

### Never Do
- Commit secrets, API keys, or credentials
- Force-push to main or release branches
- Delete or modify production data access patterns
- Bypass CI checks or pre-commit hooks
```

The "Ask First" tier creates natural quality gates: the agent pauses,
presents its plan, and waits for approval before proceeding. This is
more practical than listing every possible prohibition, because it
acknowledges that some operations are fine in context but dangerous
without it.

### How this maps to existing permission models

tin's per-command tool scoping is a programmatic implementation of the
three-tier pattern: each command declares exactly which tools it can use.
A `/checkout` command cannot commit; a `/commit` command cannot checkout.
The boundaries are enforced by settings.json, not by prose.
[source: practitioner-dadlerj-tin] [anecdotal]

Sentry's granular allowlist (60+ specific Bash command prefixes) is the
"Always Do" tier made explicit — the agent can run listed commands without
asking, and everything else is implicitly forbidden.
[source: practitioner-getsentry-sentry] [anecdotal]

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
running TDD inside the agent loop is covered in Chapter 03.
[source: blog-fowler-boeckeler-tdd-in-the-agent-loop, Claim 1] [emerging]

**The technique**: Place your cardinal rule at the top, in the relevant
section, and at the bottom. Three placements. The agent encounters it
regardless of where it starts reading.
[source: practitioner-frankray78-netpace, practitioner-supabase-supabase-js] [stale]

**Caveat**: Repetition improves survival through compaction but does not
guarantee compliance. One practitioner documented emphatic CLAUDE.md rules
("DO *NOT* IGNORE THIS MANDATORY INSTRUCTION!!!!!!!!!") that were still
ignored. For rules that must be followed 100% of the time, repetition is
necessary but not sufficient -- use hooks (Ch03) or settings.json
permissions as the enforcement layer.
[source: failure-claudemd-ignored-compaction, Lesson 4] [stale]

---

## The Enforcement Hierarchy

Not all enforcement mechanisms are equal. The following hierarchy ranks them
by reliability, from strongest to weakest. Use it to decide WHERE to put
each rule -- the higher up the hierarchy, the more certain the enforcement.
[source: failure-claudemd-ignored-compaction, Lessons 1, 3, 5;
failure-hooks-enforcement-2k, Lessons 1, 3] [emerging]

```
1. settings.json permissions     (100% — harness-enforced, immune to compaction and framing)
2. PreToolUse hooks with exit 2  (100% — harness-enforced blocking, agent cannot proceed)
3. CI gates                      (100% — catches violations post-hoc on committed code)
4. Advisory hooks                (~85-90% — SessionStart/UserPromptSubmit injection,
                                   no "may or may not" framing, but still advisory)
5. CLAUDE.md prose               (~70-80% — subject to harness framing disclaimer
                                   and compaction summarization)
6. Verbal corrections in chat    (~50% — effective in the current turn,
                                   forgotten after compaction)
```

**How to use this**: Move every enforceable prohibition as high up the
hierarchy as possible. "Never run git push --force" belongs in settings.json
(level 1), not in CLAUDE.md (level 5). "Always use conventional commit
messages" belongs in a PreToolUse hook that validates format (level 2) or
CI (level 3). Reserve CLAUDE.md for guidance the model needs to *understand*
-- the "why" behind decisions, architectural context, and stylistic
preferences where imperfect compliance is acceptable.
[source: failure-claudemd-ignored-compaction, Lesson 5;
failure-hooks-enforcement-2k, Lesson 3] [emerging]

The ~60% baseline CLAUDE.md compliance measured by Christopher Montes rose
to 90%+ after deploying a hook-based enforcement system. This is the first
quantitative before/after measurement in our corpus and directly validates
the hierarchy above.
[source: failure-hooks-enforcement-2k, Lesson 3 (Montes measurement)] [stale]

---

## .claude/settings.json — Permission Models

### The Permission Architecture

Claude Code's permission system has three levels and four context tiers
(from the Claude Code architecture map):
[source: blog-ccunpacked-claude-code-architecture, Claim 14] [emerging]

```
# Permission system (3 levels)
deny    → tool call is blocked, no user interaction
check   → hook script runs and decides; exit non-zero blocks the call
prompt  → human must approve before the call executes

# Context tier hierarchy (4 levels, outer overrides inner)
global   → ~/.claude/settings.json
project  → .claude/settings.json
session  → runtime configuration for the current session
call     → per-tool-invocation overrides
```

The **check** tier is the most under-used: a PreToolUse hook script runs
before each tool call and can block it automatically based on custom logic
— no human in the loop. Claude Code already uses this for dangerous
operations; practitioners who write enforcement hooks are effectively
reimplementing this tier externally instead of using it directly.

The **four-tier hierarchy** answers "where should I put this
configuration?": outer tiers override inner ones. A project-level deny
overrides a session-level prompt; a call-level override applies to a
single invocation.
[source: blog-ccunpacked-claude-code-architecture, Claim 14] [emerging]

### The Granular Allowlist (enterprise / high-security)

Sentry's `.claude/settings.json` uses 60+ specific Bash command prefixes.
Each tool is individually listed:
[source: practitioner-getsentry-sentry] [anecdotal]

```json
"Bash(git diff:*)", "Bash(git log:*)", "Bash(git status:*)"
```

Not `"Bash(git:*)"`. They also scope WebFetch to documentation domains
(`"WebFetch(domain:develop.sentry.dev)"`, `"WebFetch(domain:react.dev)"`),
include MCP permissions for internal tools (`mcp__sentry__search_issues`),
and set `"includeCoAuthoredBy": false`.
[source: practitioner-getsentry-sentry] [anecdotal]

### The Per-Command Scope (minimal-privilege per operation)

tin scopes tool permissions to individual slash commands rather than globally.
Each command declares only the specific subcommands it needs:
[source: practitioner-dadlerj-tin] [anecdotal]

```yaml
# branches.md frontmatter
allowed-tools: Bash(tin branch:*)

# checkout.md frontmatter
allowed-tools: Bash(tin checkout:*), Bash(tin branch:*)

# commit.md frontmatter
allowed-tools: Bash(tin commit:*), Bash(tin status:*)
```

Each command gets only the specific subcommands it needs.
[source: practitioner-dadlerj-tin] [anecdotal]

### No Settings at All (prompt-only enforcement)

Three of six profiled repos have no `.claude/settings.json` — all
enforcement is through prose rules in CLAUDE.md. These are "soft"
constraints the agent could technically violate.
[source: practitioner-frankray78-netpace, practitioner-nikolays-postgres-dba,
practitioner-mikelane-pytest-test-categories] [emerging]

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
shape (Ch04, §The four-phase loop); what a named `/grill` step adds is a
verifier for the plan itself, running before any code exists, instead of asking
the same context that produced the plan to also find its holes. [editorial]

**Rule**: If your harness has a plan mode, add a second command whose only job
is to attack the plan — enumerate what it assumes, what it does not cover, and
where it would fail — and run it before you approve.
[source: blog-simonwillison-muse-code-spark-12, Claim 7] [settled]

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
practitioner disciplines you engineer *around* a fixed model (Ch04). Naming them
as explicit training targets makes the model/harness boundary a vendor design
decision that can move between releases — which means a harness tuned against
one vendor's compaction behavior is not portable evidence about another's.
[editorial]

The same release ships two harness-architecture patterns worth knowing by name.
Background agents persist for the session rather than per task — "These
specialized background agents remain active throughout each session, rather than
being spawned for individual tasks, helping avoid redundant information
gathering" — which is the opposite trade from the spawn-per-task sub-agent model
in Ch04: continuity instead of isolation.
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

## Hooks — Silent Behavior Injection

Hooks run automatically at lifecycle events without the agent's awareness.
They are the only mechanism that enforces behavior the agent cannot choose
to skip.
[source: practitioner-dadlerj-tin] [anecdotal]

tin configures four Claude Code lifecycle hooks in `.claude/settings.json`:
[source: practitioner-dadlerj-tin]

```json
{
  "hooks": {
    "SessionStart": [
      {"hooks": [{"type": "command",
                   "command": "tin hook session-start",
                   "timeout": 30}]}
    ],
    "UserPromptSubmit": [
      {"hooks": [{"type": "command",
                   "command": "tin hook user-prompt",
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

These hooks track every conversation as a versioned tin thread. The
`SessionEnd` hook auto-commits with the first human prompt as the commit
message. The agent never invokes these — they fire silently.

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
Chapter 01, §Multi-Agent Orchestration — "The 15-minute cadence"). In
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
Coordinator Prompts in Ch01). The fix is not better prompting — it is making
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

## How Much Does the Harness Actually Move?

This chapter asserts that the harness is the highest-leverage surface you
control. The first same-model, cross-harness comparison in our corpus puts
numbers on that — and they do not land where you would expect.

Composio ran one underlying model through three agent harnesses: "Composio's
comparison using the same Kimi K3 model across three agent harnesses found
similar success rates but very different speed/cost profiles: Kimi Code 22/28,
Hermes 21/28, Claude Code 20/28, with Hermes fastest and Kimi Code
cheapest/token-most-efficient."
[source: blog-latentspace-ainews-finance-vertical-aie-nyc, Claim 12] [emerging]

A two-task spread out of twenty-eight is the kind of gap three runs of the same
harness could produce; the cost and latency spread is described as large. On
this benchmark the harness bought almost nothing in raw capability and a great
deal in efficiency. That remains a strong case for harness engineering — most
teams are cost- and review-throughput-bound rather than capability-bound (Ch05,
§Quality assurance is the major bottleneck) — but for a different reason than
"better harness, better answers." [editorial]

The same digest reports a harness improving itself: "Cline reported that Kimi K3
spent 17 hours recursively improving the Cline harness, raising Terminal Bench
performance from 77.5% to 88.8% while reducing run cost from $79 to $49.8."
[source: blog-latentspace-ainews-finance-vertical-aie-nyc, Claim 13] [emerging]

Both figures reach us secondhand through a daily aggregation digest, from the
vendors themselves, with no published methodology in either case. A
self-improvement loop scored on the same benchmark it optimizes against is the
textbook setup for reward-hacking the eval signal — the same construct-validity
problem Ch03 documents for coding-agent benchmarks generally. Simultaneous
quality gain *and* cost reduction is the shape of either a real win or a gamed
one, and nothing in the reporting distinguishes them. [editorial]

**Debated: does the harness move task success?**

Other same-model comparisons find large success-rate swings, not small ones.
"Harness-Bench ran the same model over the same 106 tasks in different
harnesses, and scores ranged from 52.4 to 76.2: a 23.8-point spread with zero
change to the model."
[source: blog-latentspace-mcateer-attention-interface, Claim 8] [emerging]
"Adding only retained reasoning and compaction, GPT-5.6 Sol's ARC-AGI-3 score
tripled from 13.3% to 38.3%."
[source: blog-latentspace-mcateer-attention-interface, Claim 9] [settled]
On the same benchmark, GPT-6 Astra scored 99.9% for $19K with OpenAI's custom
harness and 62.7% for $26K with the default one; "The Provider Adapter harness
preserves opaque reasoning state between requests and uses compaction for
longer conversations, allowing the model to reuse prior work."
[source: blog-simonwillison-gpt6-astra-launch, Claim 7] [emerging]

```
Same model, harness varied           Low      High     Harness difference
Kimi K3, Composio (28 tasks)         20/28    22/28    three complete products
One model, Harness-Bench (106)       52.4     76.2     configurations not detailed
GPT-5.6 Sol, ARC-AGI-3               13.3%    38.3%    + retained reasoning, compaction
GPT-6 Astra, ARC-AGI-3               62.7%    99.9%    same two mechanisms ($26K -> $19K)
```

A paper titled "There Is No Neutral Harness" found that the harness can also
reorder models: "swapping harnesses could move scores far more than swapping
models, with model-pair rankings flipping across scaffolds; the proposed fix is
a structured Harness Card disclosure standard"
[source: blog-latentspace-ainews-jalapeno-hotchips, Claim 7] [emerging]. A
leaderboard that does not name its harness therefore cannot tell you which model
is better in yours. [editorial]

**Our take** [editorial]: The two ARC-AGI-3 jumps share a cause: both turned on
retained reasoning state and compaction. Composio compared three mature
products that may all already carry such features, so a small success spread
there is not evidence that harness settings cannot move success. Harness-Bench's
methodology has not been independently located, and ARC-AGI-3 is one
benchmark.

**Rule**: When you compare harnesses, hold the model fixed and record task
success, dollars, and wall-clock. Before blaming the model for weak
long-horizon results, check whether your harness retains reasoning state
between requests and compacts long conversations. Before believing any
harness-self-improvement number, ask whether the eval it improved on was the
same signal it optimized against. When you choose a model, compare candidates
inside your own harness, not on a leaderboard run in someone else's.
[source: blog-latentspace-ainews-finance-vertical-aie-nyc, Claims 12, 13;
blog-latentspace-mcateer-attention-interface, Claim 9;
blog-simonwillison-gpt6-astra-launch, Claim 7;
blog-latentspace-ainews-jalapeno-hotchips, Claim 7] [emerging]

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

### 3. No Settings.json When You Need One — CRITICAL

Three repos have no `.claude/settings.json`. NetPace's "TDD is
non-negotiable" is entirely prompt-enforced — the agent could skip it.
[source: practitioner-frankray78-netpace, practitioner-nikolays-postgres-dba,
practitioner-mikelane-pytest-test-categories] [emerging]

This is now a known structural vulnerability, not just a missed best
practice. CLAUDE.md prose is followed approximately 70-80% of the time
(see "The Enforcement Hierarchy" above). These three repos have ZERO
harness-enforced constraints. Every prohibition, every workflow rule,
every safety boundary is subject to the model's discretion and will
degrade further after context compaction. Settings.json permissions are
the only mechanism that is 100% reliable, immune to compaction, and
immune to the "may or may not be relevant" framing the harness applies
to CLAUDE.md content.
[source: failure-claudemd-ignored-compaction, Lessons 1, 5;
failure-hooks-enforcement-2k, Lesson 1] [emerging]

**Rule**: If a rule is critical enough to state in your CLAUDE.md at all,
ask whether it can be enforced with settings.json or a hook instead.
CLAUDE.md rules are followed ~70-80% of the time. Settings.json
permissions are followed 100% of the time.
[source: failure-claudemd-ignored-compaction, Lesson 5] [stale]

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

### 6. No Circuit Breaker on Retry Loops — CRITICAL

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

### 7. No Dollar Ceiling on Unsupervised Agent Spend

A consecutive-failure circuit breaker (anti-pattern #6) bounds a retry loop
you own in code. It does nothing for spend you *can't* guard that way — a
hosted or third-party agent, a fan-out that spawns work you never see, a demo
key that catches unexpected traffic, or a developer experimenting with no
sense of per-model cost. For those, cap the credential. Vercel AI Gateway
added a dollar-denominated budget on an API key: set a limit and the gateway
rejects further requests on that key once spend exceeds it, pooled across
every provider and model routed through the key (currently confirmed for
Vercel AI Gateway; whether other gateways ship the same primitive is not yet
documented).
[source: blog-vercel-ai-gateway-api-key-budgets, Claims 1, 3] [settled]

```bash
vercel ai-gateway api-keys create --name <NAME> --budget <DOLLARS> --refresh-period <PERIOD>
# --refresh-period: daily | weekly | monthly | none
```
[source: blog-vercel-ai-gateway-api-key-budgets, Claim 5] [settled]

Treat it as a blast-radius backstop, not an exact stop. The budget is a soft
cap checked at the *start* of each request, so the request that crosses the
line still completes — a $10 key one $50 request from its limit can land at
$60 before the next request is blocked — and a newly-set budget takes up to a
few minutes to enforce.
[source: blog-vercel-ai-gateway-api-key-budgets, Claims 2, 7] [settled]

A cap bounds the damage; it does not remove the cause. Waste usually traces to
design-time defaults — a premium model wired onto classification-grade work,
unbounded loops, verbose context — set during prototyping and never revisited
before production, which is why the durable fix moves the cost decision
upstream to those defaults rather than leaving it at the billing layer.
[source: blog-thoughtworks-kamelman-token-crisis, Claims 8, 9, 13] [anecdotal]

**Rule**: For any agent whose loop you can't guard in code — hosted,
third-party, or fan-out — put a dollar budget on the credential it spends
through as a soft blast-radius backstop, then fix the upstream default (model
tier, loop bound, context size) that made the runaway spend possible.
[source: blog-vercel-ai-gateway-api-key-budgets, Claim 4;
blog-thoughtworks-kamelman-token-crisis, Claim 13] [anecdotal]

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
blog-addyosmani-code-agent-orchestra (Claims 4, 7, 11; Linked Sources 1, 4),
blog-anthropic-commerce-agents-blueprint (Claims 6, 7),
blog-anthropic-multi-agent-coordination-patterns (Claims 1-3, 5-7, 12, 13),
blog-anthropic-warp-self-improving-skills (Claims 2, 3, 5, 7, 9; Concrete Artifacts),
blog-anthropic-seeing-like-an-agent (Claims 1-5, 7, 12),
blog-ccunpacked-claude-code-architecture (Claim 14),
blog-cursor-cloud-agent-lessons (Claims 9, 10),
blog-fowler-boeckeler-tdd-in-the-agent-loop (Claim 1),
blog-fowler-edwards-alexander-accidental-blackboard (Claims 2, 3, 4, 9, 10),
blog-humanlayer-show-me-skill (Claims 1, 2, 4, 5, 6, 8; Concrete Artifacts),
blog-langchain-harness-memory (Claims 2, 3, 4),
blog-latentspace-ainews-finance-vertical-aie-nyc (Claims 6, 12, 13),
blog-latentspace-ainews-jalapeno-hotchips (Claim 7),
blog-latentspace-mcateer-attention-interface (Claims 8, 9, 11),
blog-simonwillison-blender-coding-agents-macos (Claims 7, 8, 9; Concrete Artifacts),
blog-simonwillison-gpt6-astra-launch (Claim 7),
blog-simonwillison-codex-base-instructions (Claim 6),
blog-simonwillison-muse-code-spark-12 (Claims 1, 4, 5, 6, 7),
docs-github-copilot-agent-plugins-1-0 (Claims 1, 2, 4, 6, 7, 10; Concrete Artifacts),
discussion-hn-ttal-multiagent-factory (Claims 2, 8, 9),
failure-alex000kim-claudecode-source-leak (Lesson 1),
failure-claudemd-ignored-compaction,
failure-hooks-enforcement-2k,
failure-sukit-parallel-session-ceiling (Lessons 2, 3),
blog-vercel-ai-gateway-api-key-budgets (Claims 1, 2, 3, 4, 5, 7),
blog-thoughtworks-kamelman-token-crisis (Claims 8, 9, 13),
docs-github-copilot-vs-april-2026 (Claim 1),
paper-gloaguen-agentsmd-effectiveness,
practitioner-getsentry-sentry,
practitioner-frankray78-netpace,
practitioner-nikolays-postgres-dba,
practitioner-supabase-supabase-js,
practitioner-dadlerj-tin,
practitioner-mikelane-pytest-test-categories*

*Last updated: 2026-12-06*
