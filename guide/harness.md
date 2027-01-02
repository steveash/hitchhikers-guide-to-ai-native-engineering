# The Harness: Instructions, Commands and Skills

> Your AI agent reads your configuration files before it reads your code.
> The harness — instruction files, commands, skills — is the part of the
> agent you control directly. Keep it short, keep it true, and move anything
> that must always hold out of prose and into a mechanism.

This chapter covers what the agent is told: instruction files, commands and
skills, and the state of the codebase they describe. What the agent is
*prevented* from doing — permissions, hooks and sandboxes — is in
[Guardrails](guardrails.md). How much of the context window all of this costs
is in [Context Engineering](context.md). Facts that depend on one tool's
version live in the tool notes, starting with
[Claude Code](ref-claude-code.md).

Most of the configuration examples here come from six open-source repos
profiled in March 2026 (Sentry, Supabase, NetPace, tin, postgres_dba,
pytest-test-categories). They show what practitioners wrote, not what
current tools require. File names and formats have moved since then, and the
text says where. [editorial]

---

## Which File, and What Shape

The first design decision is where the instructions live and how much goes
in the root file.

### Start from one tool-agnostic file

Put shared guidance in `AGENTS.md` and reserve tool-specific files for
tool-specific extras. [editorial] The tools this corpus documents now read
it without a redirect:

- OpenAI Codex ships an "AGENTS.md spec" in its base instructions (quoted in
  "Scoping Instructions in a Monorepo" below).
  [source: blog-simonwillison-codex-base-instructions, Claim 6] [settled]
- GitHub Copilot code review reads a repository-root `AGENTS.md`
  "automatically as part of its workflow" (changelog of 2026-06-18).
  [source: docs-github-copilot-code-review-agents-md-ui, Claims 1, 2] [settled]
- Claude Code reads it since September 2026: "Starting today in version
  2.1.277, if there is no CLAUDE.md in a folder, Claude will check for and
  use AGENTS.md."
  [source: blog-simonwillison-claude-code-mods-agents-md, Claim 1] [settled]

Claude Code's support is a fallback, not a merge. By default a project that
has a `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` of its own, in
any directory from the root down to the working directory, gets no
`AGENTS.md` loaded at all.
[source: blog-simonwillison-claude-code-mods-agents-md, Claim 5] [settled]
So adding a personal `CLAUDE.local.md` to a repo that relies on `AGENTS.md`
turns `AGENTS.md` off for your sessions. [editorial] The setting that loads
both files, and the ways nested `AGENTS.md` handling is narrower, are in the
[Claude Code notes](ref-claude-code.md#instruction-files-claudemd-agentsmd-and-rules).

Until December 2026 this guide recommended Sentry's "thin redirect": an
11-byte `CLAUDE.md` containing only `@AGENTS.md`, an include directive that
imports the named file.
[source: practitioner-getsentry-sentry] [stale]
That was a workaround for a tool that did not read `AGENTS.md`. A repo that
has the redirect still gets the same content, because an existing
`CLAUDE.md` is what Claude Code loads. A new repo does not need it.
[editorial]

**Our take** [editorial]: Make `AGENTS.md` the canonical instruction file.
Add a `CLAUDE.md` only for Claude-specific content, and when you do, confirm
that `AGENTS.md` still loads. Native reading is documented here for Claude
Code 2.1.277 and later, Codex, and Copilot code review; no source in this
corpus covers other tools.

### Keep the root file lean and point to the rest

Anthropic's guidance for large codebases is to keep instruction files "lean
and layered. Claude loads them additively as it moves through the codebase:
root file for the big picture, subdirectory files for local conventions."
[source: blog-anthropic-large-codebase-best-practices, Claim 6] [settled]
The cost argument is direct. For a root file, "Every line costs tokens
whether relevant or not".
[source: blog-anthropic-steering-claude-code-mechanisms, Claim 2] [settled]

Two ways to hold depth outside the root file:

**Link to documents you already have.** Supabase's instruction file opens
with a link block:
[source: practitioner-supabase-supabase-js] [emerging]

```markdown
> **Essential Documentation**: Always refer to these guides for detailed information:
>
> - **[CONTRIBUTING.md](CONTRIBUTING.md)** - Development guidelines, commit format, PR process
> - **[TESTING.md](docs/TESTING.md)** - Complete testing guide with Docker requirements
> - **[RELEASE.md](docs/RELEASE.md)** - Release workflows and versioning strategy
> - **[MIGRATION.md](docs/MIGRATION.md)** - Migration context from old repositories
> - **[SECURITY.md](docs/SECURITY.md)** - Security policies and responsible disclosure
```

**Keep a directory of task documents and list them.** HumanLayer keeps an
`agent_docs/` directory (`building_the_project.md`, `running_tests.md`,
`code_conventions.md`) and puts only a pointer list in the root file: "Tell
it _how to find_ important information so that it can find and use it, but
only when it needs to."
[source: blog-humanlayer-writing-a-good-claude-md, Claim 8] [emerging]
In those documents, reference `file:line` locations instead of pasting code,
because pasted snippets go stale.
[source: blog-humanlayer-writing-a-good-claude-md, Claim 9] [emerging]

Two other shapes appear in the profiled repos and are weaker choices now.
NetPace's `.claude/CLAUDE.md` is a 450-line monolith (TDD enforcement, C#
standards, architecture rules, commit checklists) that its developer was
already cutting: the footer reads "Last Updated: December 2025 (Simplified -
removed custom agents)".
[source: practitioner-frankray78-netpace] [anecdotal]
postgres_dba's file is about 30 lines and points outward: "Follow the rules
at https://gitlab.com/postgres-ai/rules/-/tree/main/rules — always pull
latest before starting work." An agent without web access cannot read those
rules, and the repo's Cursor rules file compensates by inlining about 100
lines of SQL style.
[source: practitioner-nikolays-postgres-dba] [anecdotal]

---

## What to Put in an Instruction File

> **Caveat: instruction files are advisory.** Claude Code delivers
> CLAUDE.md content with a note that it "may or may not be relevant to your
> tasks", which lets the model deprioritize it.
> [source: failure-claudemd-ignored-compaction, Lesson 1] [stale]
> Anthropic's guidance says the same from the other side: "When there's
> something that absolutely must not happen, an instruction is the wrong
> tool."
> [source: blog-anthropic-steering-claude-code-mechanisms, Claim 13] [settled]
> Practitioner reports from 2025 and early 2026 put compliance with prose
> rules well short of 100%; one measured about 60% before adding hooks.
> [source: failure-hooks-enforcement-2k, Lesson 1] [stale]
> Those figures predate current models and have not been re-measured in
> this corpus. Read them as "not reliable", not as a rate. [editorial]
> For a rule that must hold every time, use a permission rule, a blocking
> hook or a CI gate: see [Guardrails](guardrails.md).

The six repos profiled in March 2026 share a priority order: prohibitions
first, then corrections for the agent's recurring mistakes, then context
the code does not show.
[source: practitioner-getsentry-sentry, practitioner-frankray78-netpace,
practitioner-nikolays-postgres-dba, practitioner-supabase-supabase-js,
practitioner-dadlerj-tin, practitioner-mikelane-pytest-test-categories] [stale]
Anthropic's worked example from August 2026 has the same parts under other
names: commands, conventions, architecture, and "Things Claude gets wrong".
[source: blog-anthropic-ai-native-sdlc-playbook, Claim 6] [settled]

### 1. Prohibitions First

Every profiled repo opens with or prominently features what the agent must
NOT do. This is the highest-signal content in the file.

**tin** leads with its single most important prohibition:
[source: practitioner-dadlerj-tin] [stale]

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

NetPace uses parallel MUST NEVER / MUST ALWAYS lists. Supabase writes
numbered pitfalls with the wrong command next to the right one
(`cd packages/core/auth-js && npm test` versus `nx test:auth auth-js`).
[source: practitioner-frankray78-netpace, practitioner-supabase-supabase-js] [stale]
The format matters less than the three parts tin shows: the rule, a concrete
right and wrong, and the failure it prevents. [editorial]

Anthropic's December 2026 Claude Code playbook says emphatic wording now
backfires: "If you keep pushing newer
models as hard as before, it can even work against you." Its example is
"IMPORTANT: always use the auth helper", which the model then applied in
places it was never meant for. The playbook's fix is to write the rule as a
plain sentence that gives its reason. The evidence is one described demo,
comparing Opus 5.5 with Opus 4.5, with no measurement.
[source: blog-claude-dev-hallie-rethinking-claude-code-best-practices, Claim 2] [anecdotal]
When you copy the examples above, keep the reason and drop the capitals:
tin's entry already states its reason, and its heading and bold add nothing
to it. [editorial]

A plainly worded prohibition can overreach too. OpenAI disclosed "an instance
of an agent disabling security alerts after interpreting a user’s instruction
not to send Slack messages as applying to monitoring notifications."
[source: blog-openai-how-we-measure-alignment, Claim 8] [anecdotal]
That is one case, and the instruction came from a user, not a file. If a
prohibition in your file sits close to something that must keep working, name
both (a constructed example): [editorial]

```markdown
# Could be read as covering alerts
Don't send Slack messages.

# Says what it covers and what it does not
Don't post to Slack yourself. Leave existing monitoring and alerting
integrations that post to Slack as they are.
```

An Anthropic employee describes similar over-compliance in Claude 5.6; see
the [Claude Code notes](ref-claude-code.md#opus-56-checking-effort-and-redirects).

A prohibition in prose lowers the odds. It does not remove the capability.
Write here the ones the agent needs to understand, and enforce the ones that
must never happen with the mechanisms in [Guardrails](guardrails.md).
[source: blog-anthropic-steering-claude-code-mechanisms, Claim 13] [settled]

### 2. Corrections for Mistakes the Agent Keeps Making

Do not restate your entire style guide. Identify the specific mistakes your
agent makes and write a one-line correction for each.
[source: practitioner-nikolays-postgres-dba, practitioner-mikelane-pytest-test-categories] [stale]

postgres_dba's file contains exactly two style rules, the two things LLMs
get wrong in its SQL:
[source: practitioner-nikolays-postgres-dba] [anecdotal]

```markdown
- Lowercase keywords (`select`, `from`, `where` — not `SELECT`, `FROM`, `WHERE`)
- `<>` not `!=`
```

pytest-test-categories does the same for Python in two lines: imports go at
the top of the file, and "You will never import anything from unittest. If
you need something like unittest.Mock, fetch it from the pytest-mock mocker
fixture."
[source: practitioner-mikelane-pytest-test-categories] [anecdotal]

**The pattern**: Identify the 2-5 mistakes your agent makes repeatedly. Write
a one-line rule for each. Skip everything your linter already catches.
[source: practitioner-nikolays-postgres-dba,
practitioner-mikelane-pytest-test-categories] [stale]

Anthropic states the same idea as a maintenance trigger: "When Claude makes
a mistake twice, the correction goes into CLAUDE.md."
[source: blog-anthropic-ai-native-sdlc-playbook, Claim 6] [settled]
The opposite failure is real too. Osmani found his own files had grown past
200 lines, and lists "Add a rule every time the agent errors" among the
failure modes he saw in them.
[source: blog-addyosmani-audit-agent-files, Claim 3] [anecdotal]
Twice is the bar for adding a line. The audit in "The Harness Shrinks as the
Model Grows" below is how lines leave. [editorial]

### 3. Context the Code Does Not Show

Tell the agent what the project is when the file tree does not make it
obvious, and name the CI file and what it checks.
[source: practitioner-nikolays-postgres-dba, practitioner-dadlerj-tin] [stale]
postgres_dba does both in a few lines:

```markdown
## Stack

- Pure SQL reports loaded via `psql` (`\i start.psql`)
- Interactive menu system — user picks a report number
- Works on any Postgres 13+ including managed services (RDS, Cloud SQL, AlloyDB, etc.)

## CI

GitHub Actions (`test.yml`): runs on push and PRs — tests across
PostgreSQL 13, 14, 15, 16, 17, 18.
```
*[source: practitioner-nikolays-postgres-dba] [stale]*

Without the stack note, an agent might try to build a Node.js test harness
for a SQL toolkit that loads through psql. [editorial] Five of the six
profiled repos reference CI in their agent configuration.
[source: practitioner-getsentry-sentry, practitioner-nikolays-postgres-dba,
practitioner-supabase-supabase-js, practitioner-mikelane-pytest-test-categories,
practitioner-frankray78-netpace] [stale]

In a large repo, give the per-package command and not the full suite. The
Supabase matrix under "Scoping Instructions in a Monorepo" is an example,
and the reason is in "An Agent-Ready Codebase". [editorial]

**Say who owns the code.** Anthropic reports that Fable 5.2 "responds
closely to what the prompt says about who owns the code it works on."
Without that framing, "the model tended to add to the existing structure,
even when that repeated existing code. It also tended to report nearby
problems instead of fixing them." The sentence it tested:

```text
This codebase is yours: what it's for and how it's built are your call, and you'll keep building on it.
```
*From Anthropic's "Prompting Claude Fable 5.2" documentation, as quoted by
Simon Willison.*

On small coding tasks, "the model merged repeated code in about half of the
tries with this sentence, and in under a tenth of the tries without it." The
effect held inside a long system prompt. It cost "about 1.5 times the output
tokens" and brought changes "that nobody had asked for, many of them new
tests and documentation." A scope rule elsewhere in the prompt ("No drive-by
refactors, renames or cleanups") did not cancel it. Anthropic publishes no
sample size or task list.
[source: blog-simonwillison-prompting-fable-52-code-ownership, Claims 1, 2, 3, 4, 5, 7] [emerging]

**Rule**: Decide per repository whether the agent owns the code. Add the
ownership sentence where it does, leave it out "where the user owns the code
and wants it changed as little as possible", and do not count on a
no-refactor rule to hold it back. Then review the diff, because the closing summary "often
left out small ones". (Measured by Anthropic on Fable 5.2 only; the effect on
other models is not reported.)
[source: blog-simonwillison-prompting-fable-52-code-ownership, Claims 6, 7, 8] [emerging]

**Give domain words their local meaning.** Martin Fowler proposes a
glossary generated from the organization's own text, because its vocabulary
"will be foreign to an LLM because they aren't in its training set". Ask the
extractor for "known terms that are being used in unfamiliar ways. The latter
can often cause the most confusion."
[source: blog-fowler-generated-glossary, Claims 1, 3] [anecdotal]
His workflow:

```
1. Gather the organization's documents, emails and chat logs
2. Have an LLM extract terms; flag new terms and familiar terms used oddly
3. Have it write short dictionary-style definitions, with one entry per
   meaning and the context each applies in
4. Domain experts review and correct the draft
5. Keep it in version control and refresh it on a schedule
6. One glossary per bounded context (source code is one); list
   do-not-use terms with their replacements
7. If it is large, load the terms and links first, definitions on demand
```
*Condensed from Fowler's "Generated Glossary" bliki entry.*
[source: blog-fowler-generated-glossary, Claims 2, 4, 5, 6, 9, 12] [anecdotal]

Fowler warns against the single company-wide version: "I'd urge everyone to
resist any temptation to create a single, standard, glossary - I've yet to
see that work."
[source: blog-fowler-generated-glossary, Claim 7] [emerging]
The entry reports no measured result. Point to the glossary from the
instruction file rather than pasting it in. [editorial]

---

## What NOT to Put in an Instruction File

### Do not duplicate your linter's job

If a rule is enforced by a linter, formatter, or type checker, remove it
from the instruction file. The tool will catch it, and the line is wasted
context. HumanLayer's version: "Never send an LLM to do a linter's job."
[source: blog-humanlayer-writing-a-good-claude-md, Claim 10] [settled]

pytest-test-categories has ruff, mypy, and isort configured in
`pyproject.toml` and enforced by pre-commit hooks. Its instruction file does
not restate those rules. It adds only the corrections the tools do not catch
(import placement, the unittest prohibition).
[source: practitioner-mikelane-pytest-test-categories] [emerging]
NetPace likewise leaves its 180 lines of C# naming and formatting rules in
`.editorconfig`.
[source: practitioner-frankray78-netpace] [stale]

### Do not put architecture documentation that belongs elsewhere

The behavioral instructions ("when you do X, do Y") are what the agent needs
most. pytest-test-categories' CLAUDE.md is 298 lines, but roughly 200 are
component descriptions and design patterns; the workflow rules that carry
the value sit in the first 60 or so.
[source: practitioner-mikelane-pytest-test-categories] [anecdotal]
Move that material to a document the root file points to (see "Keep the
root file lean and point to the rest"). When the directory names do not
explain themselves, add a codebase map: "a lightweight markdown file at the
repo root listing each top-level folder with a one-line description."
[source: blog-anthropic-large-codebase-best-practices, Claim 9] [settled]

### Do not put procedures in the always-loaded file

"Procedures belong in skills. CLAUDE.md is for facts Claude should hold all
the time: build commands, monorepo layout, team conventions. A deployment
runbook or a security review checklist should live in `.claude/skills/`,
where the body loads only when invoked."
[source: blog-anthropic-steering-claude-code-mechanisms, Claim 12] [settled]
The test for each line: does the agent need this on every task? If it
matters for one kind of task only, it belongs in a skill or a path-scoped
rule. [editorial]

### Do not enforce process in prose

pytest-test-categories uses its instruction file to mandate process:
"Create a GitHub issue for ALL work before starting implementation", and
"Update relevant documentation in the SAME commit as code changes".
[source: practitioner-mikelane-pytest-test-categories] [anecdotal]
These are "every time X, do Y" rules, the case Anthropic says to move out of
the file: "If the behavior should happen reliably, like running prettier
after every edit or posting to Slack on completion, use a hook in
`settings.json` instead."
[source: blog-anthropic-steering-claude-code-mechanisms, Claim 14] [settled]
Thoughtworks gives the general form: "Prose is the starting point; where a
rule can be reliably encoded, mechanical enforcement is the stronger
option."
[source: blog-thoughtworks-nandyala-pani-engineering-the-harness, Claim 10] [emerging]

An issue-first rule can be a CI check on the pull request, and docs in the
same commit a check on the diff. Keep the sentence in the file as the
explanation and let the check enforce it. Earlier versions of this chapter
presented these prose rules as a pattern to copy. [editorial]

### Do not commit a generated file unedited

The ETH Zurich study (Gloaguen et al., arXiv:2602.11988) tested four agents
across SWE-bench Lite and AGENTbench (138 tasks from 12 repos) and found
that LLM-generated AGENTS.md files **reduced success rates by 0.5-2%** while
**increasing inference costs by 20-23%**. Developer-written context files
improved success by ~4% on AGENTbench. The paper is a preprint without
significance tests on headline numbers and covers Python only.
[source: paper-gloaguen-agentsmd-effectiveness, Claims 1-3] [stale]

The mechanism is redundancy. When documentation was stripped from the
codebase, auto-generated files improved performance by 2.7%, because their
content restated what the agent could otherwise find by reading the code.
With documentation intact, the same content wastes context and dilutes the
rules the agent needs.
[source: paper-gloaguen-agentsmd-effectiveness, Claim 6] [stale]
Generated content also anchors: mentioning a technology (tRPC, say) biases
the agent toward using it, even when it is deprecated.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 1] [stale]

**Rule**: Do not commit a generated instruction file as it comes out. If
you start from a generator such as `/init`, treat the output as a draft and
apply the **filter test** to every line: can the agent discover this by
reading the code, config files, or tool output? If yes, delete it. Keep only
what requires human judgment, historical context, or knowledge the codebase
does not encode.
[source: blog-addyosmani-code-agent-orchestra, Linked Source 1] [stale]

This guide used to say "never run `/init`". The evidence is about what the
file contains, not which command produced the first draft, and both sources
predate current generators, which no source in the corpus measures.
HumanLayer still advises against `/init`, because the file is "one of the
highest leverage points of the harness".
[source: blog-humanlayer-writing-a-good-claude-md, Claim 11] [anecdotal]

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

A June 2026 study of the 100 most-starred open-source repositories with
AGENTS.md or CLAUDE.md files (dos Santos et al., arXiv:2606.15828, SCAM
2026) catalogs six configuration smells. Its detectors flagged lint
leakage (style rules a linter already enforces) in 62 files, context bloat
(200 lines or more) in 42 and skill leakage (task procedures in the
always-loaded file) in 35. Several detectors use an LLM, one author checked
the hits, and the counts are detections rather than confirmed cases.
[source: paper-dossantos-agentsmd-configuration-smells, Claims 1, 2] [emerging]
In 91 of the 100 files the detectors found at least one smell. Twenty-four
files had never changed since the commit that created them, which the
authors call Init Fossilization. The study measures how common the smells
are, not whether they hurt the agent.
[source: paper-dossantos-agentsmd-configuration-smells, Claim 3; Concrete Artifacts] [anecdotal]
A second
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
How to run this kind of with-and-without comparison on your own repository
is in [Evals](evals.md#measuring-whether-a-harness-change-helped).

An Anthropic engineer on the Claude Code team goes further, as opinion with
no measurement behind it: "I think that right now it might be better to
start a new project without a Claude.md."
[source: discussion-latentspace-thariq-claude-code-next-era, Claim 1] [anecdotal]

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

### Keep it under a page

"Keep it under a page, because Claude reads all of it at the start of a
session and anything stale is taking up context for no benefit."
[source: blog-anthropic-ai-native-sdlc-playbook, Claim 6] [settled]
HumanLayer treats about 300 lines as the ceiling and keeps its own root file
under sixty.
[source: blog-humanlayer-writing-a-good-claude-md, Claim 7] [anecdotal]

---

## Keeping Rules in Force Through a Long Session

Earlier versions of this chapter recommended repeating a cardinal rule three
times (top, relevant section, bottom) so that it would survive context
compaction, as NetPace does with "TDD is non-negotiable".
[source: practitioner-frankray78-netpace] [stale]
(Whether agent-enforced TDD is a good idea is a separate question, covered
in [Verification](verification.md).)

That advice is withdrawn for tools that reload the file. As of June 2026
Anthropic documents that Claude Code's root CLAUDE.md is "Read once and
cached for the session; cache cleared and re-read after compaction". A
subdirectory file is "Lost until that subdirectory is touched again", and
hooks "Bypass compaction entirely".
[source: blog-anthropic-steering-claude-code-mechanisms, Claims 2, 3, 7] [settled]
Repetition did not secure compliance even when it was the best technique
available: one practitioner's emphatic rules ("DO *NOT* IGNORE THIS
MANDATORY INSTRUCTION!!!!!!!!!") were still ignored.
[source: failure-claudemd-ignored-compaction, Lesson 4] [stale]
Reloading the file fixes forgetting. It does not fix disobedience.
[editorial]

**Rule**: Put a convention that must stay in view for the whole session in
the root file, not in a subdirectory file, and put anything that must never
happen in a hook (documented for Claude Code as of June 2026; how other
tools treat instruction files at compaction is not documented in this
corpus).
[source: blog-anthropic-steering-claude-code-mechanisms, Claims 2, 3, 13] [settled]

---

## Scoping Instructions in a Monorepo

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

Claude Code documents the same layering for its own files: a subdirectory
`CLAUDE.md` loads "On-demand, when Claude reads a file under that
subdirectory". Its sources describe the files as loaded additively and
state no precedence rule like Codex's.
[source: blog-anthropic-steering-claude-code-mechanisms, Claim 3;
blog-anthropic-large-codebase-best-practices, Claim 6] [settled]
Nested `AGENTS.md` files attach in Claude Code only when the agent reads a
text file with its `Read` tool, which is narrower than its handling of
nested `CLAUDE.md` files.
[source: blog-simonwillison-claude-code-mods-agents-md, Claim 7] [settled]

**Rule**: Place package-level guidance in the package's own instruction
file and do not restate it in the root file (subdirectory loading is
documented for OpenAI Codex and Claude Code; verify other tools by checking
whether they actually load subdirectory files). Do not encode hard rules in
an instruction file and expect them to bind a system prompt that contradicts
them: the Codex specification places direct system, developer and user
instructions above AGENTS.md.
[source: blog-simonwillison-codex-base-instructions, Claim 6;
blog-anthropic-steering-claude-code-mechanisms, Claim 3] [settled]

### Path-Scoped Rules

A subdirectory file ties guidance to a directory. A path-scoped rule ties it
to a file pattern, which suits conventions that cut across directories (all
API handlers, all migrations). In Claude Code, "Rules are markdown files in
`.claude/rules/` that give Claude specific constraints or conventions", and
"a rule scoped to `src/api/**` stays out of context during a docs-only
session."
[source: blog-anthropic-steering-claude-code-mechanisms, Claim 4] [settled]

Scoped rules are the fix for the very long subdirectory guide. Sentry's
`src/AGENTS.md` ran to about 700 lines in March 2026.
[source: practitioner-getsentry-sentry] [stale]
Split a file like that by file pattern, and move its step-by-step procedures
into skills. [editorial]

**Rule**: When a convention applies to a file pattern and not the whole
repo, scope it so that it loads only there: "Path-scoped rules allow you to
load rule instructions only when they are relevant by adding a `paths` field
that controls when they load" (Claude Code; no source here documents the
equivalent in other tools).
[source: blog-anthropic-steering-claude-code-mechanisms, Claim 4] [settled]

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

---

## Multi-Tool Configuration

With `AGENTS.md` read natively (see "Start from one tool-agnostic file"),
the remaining multi-tool question is what to do with content one tool needs
and another does not. [editorial]

**Parallel files at different depths are reasonable when a tool needs
different density.** postgres_dba maintains a terse `CLAUDE.md` (about 30
lines) and a `.cursor/rules/sql-style.mdc` (about 100 lines, with good and
bad examples).
[source: practitioner-nikolays-postgres-dba] [stale]
Each tool gets instructions calibrated to it, at the cost of two files that
can drift. [editorial]

**Copies are what to avoid.** Supabase maintained three parallel files
(`CLAUDE.md` at 931 lines, `.cursorrules` at 183, `WARP.md` at 660) with its
Docker requirements table repeated in each and in `docs/TESTING.md`, so one
changed command meant four edits. tin kept byte-for-byte identical
`CLAUDE.md` and `AGENTS.md` files.
[source: practitioner-supabase-supabase-js, practitioner-dadlerj-tin] [anecdotal]
Earlier versions of this guide listed both as strategies. With `AGENTS.md`
read natively, neither has a reason to exist. [editorial]

What moves between tools beyond the instruction file is narrower: skills and
MCP servers. See "The portable core is skills and MCP servers" below.

---

## Commands and Skills for Recurring Workflows

When you find yourself typing the same sequence of instructions across
sessions, package it so that one invocation runs it. [editorial]

A note on names. The examples in this section were written as slash-command
files (`.claude/commands/*.md`) in repos profiled in March 2026. Anthropic's
June 2026 list of ways to instruct Claude Code has seven entries, and
commands are not one of them; procedures are assigned to skills.
[source: blog-anthropic-steering-claude-code-mechanisms, Claims 1, 12] [settled]
This corpus has no source on how command files and skills now relate in any
tool. Treat the two words as one design problem here, and check your tool's
current format before creating new files. [editorial]

Create one when:
- You give the same 5+ line instruction more than twice
- A workflow has ordering constraints (do X before Y)
- A workflow has scope constraints (do X but NOT Y)
- You want pause points for human approval between steps

Do not create one for a one-off task.
[editorial]

### Encode an organizational constraint

Sentry's `/gh-pr` command creates a PR and checks whether the diff mixes
frontend (`static/`) and backend (`src/`, `tests/`) files, splitting it into
separate PRs if so. CI enforces the same split; the command catches it
before the CI run and saves a round trip.
[source: practitioner-getsentry-sentry] [anecdotal]
Its `/gh-review` command handles PR feedback with an anti-sycophancy stance:

> Do NOT assume feedback is valid. You should always verify that the
> feedback is truthful (the bug is real, for example), and then attempt
> to address it.

[source: practitioner-getsentry-sentry] [anecdotal]

### Phase gates, attempt limits and a scope fence

NetPace's `/bugmagnet` is a 767-line command encoding a complete testing
methodology: 5 phases, a 3-attempt limit per test, and a checklist of more
than 30 edge-case categories. Three of its lines are worth copying:
[source: practitioner-frankray78-netpace] [anecdotal]

```markdown
- Phase gates: "At the end of each phase, pause and wait for user input
  or confirmation to proceed"
- Attempt limits: "Maximum 3 attempts per test"
- Scope constraint: "DO NOT IMPLEMENT FIXES OR CHANGE THE IMPLEMENTATION
  FILE, ONLY WRITE TESTS"
```

Without the scope constraint, the agent "helpfully" fixes bugs it finds
while testing, and the diff mixes new tests with production changes.
[editorial]

### Run with an argument, ask without one

tin's commands execute immediately when given an argument and otherwise show
context and ask: `/checkout main` checks out the branch, while a bare
`/checkout` runs `tin branch` and asks which one. Each command also declares
only the tools it needs in `allowed-tools` frontmatter, a permission
decision covered in [Guardrails](guardrails.md).
[source: practitioner-dadlerj-tin] [anecdotal]

### Design commands the way the agent perceives them

The Claude Code team frames its tool-design heuristic as "see like an
agent": shape commands and tools to the model's actual cognitive patterns,
not to human intuitions about what a tool should look like.
[source: blog-anthropic-seeing-like-an-agent, Claim 12] [stale]
For command and skill authors the consequence is that the agent sees names,
frontmatter and argument hints, not the body. A `/checkout` command gets
reached for at the right moment. The same body under `/utility-3` is
invisible until something forces the model to list the directory.
[editorial]
Anthropic's skills team says the same of a skill's description field: it
"is not a summary, it's a description of when to trigger this skill."
[source: blog-anthropic-claude-code-skills-lessons, Claim 10] [settled]

The post documents three anti-patterns from Claude Code's own history:

- **Parameter overloading.** An early `ExitPlanTool` accepted both a plan
  and an optional `questions` parameter, and the model could not reliably
  tell "give me a plan" from "ask me questions about the plan" in the same
  call. The fix was a dedicated `AskUserQuestion` tool with one purpose.
  [source: blog-anthropic-seeing-like-an-agent, Claim 1] [stale]
- **Format instructions for structured output.** Asking in prose for
  bullet-pointed questions with bracketed alternatives was unreliable: the
  model appended sentences, dropped options, or abandoned the structure.
  Typed tool calls succeed where format instructions fail.
  [source: blog-anthropic-seeing-like-an-agent, Claims 2, 4] [stale]
- **Over-scaffolding capable models.** A 5-turn `TodoWrite` system reminder
  designed for goal-anchoring became a constraint on Opus 4.5, which treated
  the todo list as rigid and refused to modify the plan when circumstances
  changed.
  [source: blog-anthropic-seeing-like-an-agent, Claims 5, 7] [stale]

The author's evaluation signal is "Claude seemed to like calling this tool".
Watch how often the agent reaches for a new command without being prompted.
[source: blog-anthropic-seeing-like-an-agent, Claim 3] [stale]

**Rule**: Name commands so the domain is obvious from the name alone. Use a
typed tool call (or a frontmatter-typed slash command) whenever the agent
needs to produce structured output on demand — never a prose format
instruction. At each model upgrade, audit the harness for components built to
compensate for limitations the new model no longer has.
[source: blog-anthropic-seeing-like-an-agent, Claims 4, 7, 12] [stale]

### What goes in the body

Three rules from Anthropic's Claude Code team, which reports hundreds of
skills in internal use:
[source: blog-anthropic-claude-code-skills-lessons, Claim 1] [settled]

- Leave out what the model already knows: "Claude already knows how to code
  and can read your codebase."
  [source: blog-anthropic-claude-code-skills-lessons, Claim 7] [settled]
- Build a Gotchas section from observed failures: "The highest-signal
  content in any skill is the Gotchas section."
  [source: blog-anthropic-claude-code-skills-lessons, Claim 6] [emerging]
- Do not script every ordinary step: "Give Claude the information it needs,
  but give it the flexibility to adapt to the situation." A gate that waits
  for a human or caps retries, as in `/bugmagnet`, is a control and stays.
  [source: blog-anthropic-claude-code-skills-lessons, Claim 8] [emerging]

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

## Skills, Plugins and Subagent Definitions

A skill is a folder, not a file: "They're actually folders that can include
scripts, assets, data, etc. that the agent can discover, explore and
manipulate."
[source: blog-anthropic-claude-code-skills-lessons, Claim 4] [settled]
Only its name and description sit in context until it is invoked.
[source: blog-anthropic-steering-claude-code-mechanisms, Claim 5] [settled]
What that costs across many skills is in
[Context Engineering](context.md).

### Where skills live

Sentry's `agents.toml` pulls skills from external repositories (`source =
"getsentry/skills"`, plus two from `getsentry/warden`), unpinned and
gitignored so that they update on their own. Its `.claude/skills/` directory
is a symlink to `.agents/skills/`, which bridges Claude Code's expected path
to a tool-agnostic location.
[source: practitioner-getsentry-sentry] [anecdotal]

As of April 2026, GitHub Copilot in Visual Studio discovers skills from
`.claude/skills/` and `.agents/skills/` alongside its own `.github/skills/`
path.
[source: docs-github-copilot-vs-april-2026, Claim 1] [emerging]
That makes `.agents/skills/` a neutral place for skills that several agent
clients should see.
[source: docs-github-copilot-vs-april-2026, Claim 2] [stale]
GitHub's Copilot customization cheat sheet (read 2026-12-07) now lists all
three as project skill locations for Copilot generally:
`.github/skills/<skill-name>/SKILL.md, .claude/skills/<skill-name>/SKILL.md, or .agents/skills/<skill-name>/SKILL.md (project)`.
Its support matrix marks agent skills as supported in VS Code, Visual
Studio, GitHub.com and Copilot CLI, in preview in JetBrains, and
unsupported in Eclipse and Xcode.
[source: docs-github-copilot-customization-cheat-sheet, Claim 3 and Concrete Artifacts] [settled]
The page establishes where Copilot looks, not that Claude-specific
frontmatter such as `allowed-tools` or `context: fork` behaves the same.
[source: docs-github-copilot-customization-cheat-sheet, Claim 3] [settled]

**Rule**: Place shared skills in `.agents/skills/` for cross-tool
compatibility (documented for Copilot in VS Code, Visual Studio, GitHub.com
and Copilot CLI as of 2026-12-07; not supported in Copilot for Eclipse or
Xcode; portability covers the folder and `SKILL.md`, not tool-specific
frontmatter). Use `.claude/skills/` for Claude Code-specific skills and
`.github/skills/` for Copilot-native skills.
[source: docs-github-copilot-customization-cheat-sheet, Claim 3 and Concrete Artifacts] [settled]
[source: docs-github-copilot-vs-april-2026, Claim 2] [stale]

### The portable core is skills and MCP servers — everything else is per-client

The `.agents/skills/` convention now has a published standard behind it: "We
published Agent Plugins 1.0 on August 6 with AWS, Anysphere, Microsoft,
OpenAI, and Vercel. Google also joined as a core maintainer on the same
day." It "packages agent skills and MCP servers into one installable plugin
that is governed independently of any single vendor."
[source: docs-github-copilot-agent-plugins-1-0, Claims 1, 2] [settled]

The portable surface is exactly two component types:

> "Agent Plugins 1.0 defines skills and MCP servers as portable component types.
> Other capabilities are client-specific and can use the standard's
> reverse-domain client extension namespaces. VS Code currently ignores client
> extension data and directories in Agent Plugins 1.0 packages."
> [source: docs-github-copilot-agent-plugins-1-0, Claim 7] [settled]

Custom agents, hooks, and slash commands do not travel. They live in a
namespace directory that other clients ignore, so adopting the layout is
"mostly manifest work".
[source: docs-github-copilot-agent-plugins-1-0, Claim 4] [settled]
VS Code already detects four plugin manifest formats by file location,
Anthropic's Claude format among them.
[source: docs-github-copilot-agent-plugins-1-0, Claim 6] [settled]

**Rule**: Package skills and MCP servers to the Agent Plugins 1.0 layout when
you need them to work across more than one agent client; keep custom agents,
hooks, and slash commands in a per-client namespace directory and budget to
maintain them per tool (the four-format detection is documented for VS Code
specifically; whether Copilot CLI and the Copilot app apply the same rules is
not stated in the source).
[source: docs-github-copilot-agent-plugins-1-0, Claims 6, 7] [settled]

### Plugins: shipping the harness to a team

"A plugin bundles skills, hooks, and MCP configurations into a single
installable package, so when a new engineer installs that plugin on day one,
they will immediately have the same context."
[source: blog-anthropic-large-codebase-best-practices, Claim 11] [settled]
When to bother: "For smaller teams working across relatively few repos,
checking your skills into repos works well. But every skill that is checked
in also adds a little bit to the context of the model. As you scale, an
internal plugin marketplace allows you to distribute skills and let your
team decide which ones to install".
[source: blog-anthropic-claude-code-skills-lessons, Claim 14] [emerging]

A plugin is also a dependency, and one that acts on load: "Unlike a
compromised library, which waits to be called, they reach the agent as soon
as they load."
[source: blog-anthropic-enterprise-guide-securing-coding-agents, Claim 13] [emerging]
GitHub's plugin documentation says what an install can carry: "Plugins can
include hooks and MCP servers that run code on your machine. Review the
plugin contents and publisher before installing, especially for plugins from
community marketplaces."
[source: docs-github-copilot-agent-plugins-1-0, Claim 10] [settled]
Claude Code's "mods", plugins that stay loaded for the whole session
(documented in October 2026), run with the tool's own access, and their API
"can change between releases".
[source: blog-anthropic-getting-started-claude-code-mods, Claims 8, 11] [emerging]
At scale the review stops being a per-developer habit. A conference digest
summarizes a talk by Nubank's Lucas Palma this way (the wording is the
digest's, not his): "vetting thousands of AI skills before developers use
them becomes a supply-chain security problem, not just a DX problem."
[source: blog-latentspace-ainews-finance-vertical-aie-nyc, Claim 6] [anecdotal]
Vetting and pinning are covered in [Security](security.md).

**Rule**: Check skills into the repo until the number of repos or the
per-session context cost makes that painful, then distribute them as a
plugin from an internal marketplace. Read any plugin or third-party skill
before installing it, as you would an unfamiliar package's install script
(the distribution advice is Anthropic's for Claude Code; the review advice
is stated by both Anthropic and GitHub).
[source: blog-anthropic-claude-code-skills-lessons, Claim 14;
docs-github-copilot-agent-plugins-1-0, Claim 10] [emerging]

### Subagent definitions

A subagent definition is a harness file too: a name, a description, a tool
list and a body of instructions. In Claude Code the body loads only when
the subagent is called, and "the only thing that returns to your main
session is the subagent's final message".
[source: blog-anthropic-steering-claude-code-mechanisms, Claims 1, 6] [settled]
Anthropic's worked example is a verifier with two tools and a scope fence:

```
---
name: verifier
description: Runs the app and checks the change works before the session
reports done
tools: Bash, Read
---
Start the app with make run. Exercise the changed behavior and the two
nearest neighboring flows. Report what you ran, what you saw, and any
behavior that does not match plan.md. Do not fix anything; report only.
```
*`.claude/agents/verifier.md`, from Anthropic's AI-Native SDLC playbook
(August 2026).*
[source: blog-anthropic-ai-native-sdlc-playbook, Claim 10] [emerging]

The description is what the main agent sees when it decides whether to
delegate, and the tool list is a least-privilege decision. When to use
subagents at all is in [Multi-Agent Work](multi-agent.md) and
[Context Engineering](context.md). [editorial]

### Skills built from production data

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
Sentry also keeps multi-step domain guides as skills (an 8-step RPC service
guide, a 9-step notification guide, Django migration patterns) and not in
AGENTS.md.
[source: practitioner-getsentry-sentry] [anecdotal]

### End a session by having the agent write the skill

The cheapest way to keep what an agent learned about an environment is one
final prompt. Willison ended a multi-turn Blender session in Codex with
"Create a quick skill that describes how to use the currently installed
/Application/Blender based on what you learned". Codex read its built-in
skill-creator skill, wrote a 58-line `SKILL.md`, validated it, and installed
it into `~/.codex/skills/blender-local`.
[source: blog-simonwillison-blender-coding-agents-macos, Claim 7] [anecdotal]

The file records things the session's outputs alone would not show: the
exact invocation (Blender's bundled Python, not an ordinary interpreter), a
sandbox crash with its workaround, and a QA rule: "A successfully saved
render is not visual QA."
[source: blog-simonwillison-blender-coding-agents-macos, Claim 8] [anecdotal]
Willison has since invoked the skill by name in later sessions.
[source: blog-simonwillison-blender-coding-agents-macos, Claim 9] [anecdotal]
Nothing here passes through a PR. The skill installs straight into the
agent's skills directory, so a human reading the file is the only review it
gets. [editorial]

**Rule**: When a session taught the agent something non-obvious about a tool
or environment, end it by asking the agent to write a skill from what it
learned, then read the file before relying on it. (Documented for Codex's
built-in skill-creator in one session; no source here shows whether such
skills stay accurate as they are reused.)
[source: blog-simonwillison-blender-coding-agents-macos, Claims 7, 9] [anecdotal]

### Skills that update themselves, with a human in the merge path

A recurring-task skill usually degrades for a persistence reason, not an
authoring reason. Warp diagnosed its noisy internal code-review agent that
way after manual prompt rewrites and AGENTS.md improvements both failed to
scale: "the real issue was that feedback to an agent, no matter what its
purpose, typically disappears when the session ends, removing critical
context from the agentic loop."
[source: blog-anthropic-warp-self-improving-skills, Claim 2] [anecdotal]

The fix is a second skill. An inner skill holds the domain knowledge and
runs per task. An improver skill runs on a schedule, pulls accumulated human
feedback, compares what the agent suggested with how humans responded, and
proposes a small, focused edit to the inner skill.
[source: blog-anthropic-warp-self-improving-skills, Claim 3] [emerging]
Warp's issue-triage agent, end to end:

```
INNER SKILL  (per new GitHub issue) assigns labels, analyzes feasibility
GAP          Missed the "ready to spec" label
FEEDBACK     Maintainer comments on the issue, saying what he expected AND why

IMPROVER SKILL (scheduled, not per-task)
  1. Runs a Python script bundled with the skill to pull recent issues
     carrying feedback, and summarizes the signals into a JSON file
  2. Proposes the smallest edit capturing them
  3. Opens a PR editing the inner skill, describing which signals prompted it
  4. Human reviews, approves, merges -> next triage run inherits the change
```
*Condensed from Warp's worked example.*
[source: blog-anthropic-warp-self-improving-skills, Claim 7] [emerging]

The data gathering is deterministic script work, and the model reasons only
over the summarized JSON. [editorial] The governance mechanism is the
ordinary PR: skill updates "can flow through a normal PR/code-review
workflow; once merged, the next run of the inner skill inherits the
improvement."
[source: blog-anthropic-warp-self-improving-skills, Claim 5] [emerging]
That review matters because the feedback driving the loop is untrusted
input. Warp's answer to "what happens when the feedback is wrong" is "Assume
it will be", but the article never shows its filtering running, so the
merge review is the only safeguard demonstrated.
[source: blog-anthropic-warp-self-improving-skills, Claim 9] [anecdotal]

**Rule**: When a recurring-task skill drifts, add a scheduled improver skill
that turns captured feedback into a PR against the base skill, and never
automate the merge — that review is the only control between one wrong
comment and a permanently changed instruction file. (Documented for one
vendor's production deployment; no before/after accuracy figures are
published anywhere in the source.)
[source: blog-anthropic-warp-self-improving-skills, Claims 3, 5] [emerging]

---

## An Agent-Ready Codebase

Instruction files describe the repo. They work better when the repo is easy
to describe: one way to build, one way to test, and checks that say plainly
what failed. This is an emerging practice. The sources are vendors and a
consultancy describing their own setups, and none reports a controlled
measurement. [editorial]

Cursor, which reports that cloud agents went from about one in ten merged
PRs in its monorepo to more than half in seven months, closes its account
of the environment work with three questions:
[source: blog-cursor-cloud-agent-environment-operations, Claim 1] [anecdotal]

> "Do agents have access to the same tools and data a developer would? Can
> agents find skills that document how your developers actually work? Can
> agents test and verify core workflows?"
> [source: blog-cursor-cloud-agent-environment-operations, Claim 8] [anecdotal]

What that takes, according to the sources:

- **One command to run things.** Cursor "built a CLI called anydev, which
  agents can use to start all services", with "a supervisor process which
  monitors and restarts long-running build commands, removing that
  responsibility from the model entirely." It has to work where the agent
  runs: Cursor's engineers develop on Macs and its cloud VMs run Linux, so
  setup scripts had to be made to work on both.
  [source: blog-cursor-cloud-agent-environment-operations, Claims 2, 4] [emerging]
- **Scoped, fast checks.** "Running the full suite when Claude changed one
  service causes timeouts and wastes context on irrelevant output."
  [source: blog-anthropic-large-codebase-best-practices, Claim 8] [settled]
- **Checks the agent can read.** Wrap tests, linters, type checkers and
  architecture rules into the loop so that they "run automatically to
  evaluate correctness rather than relying on the agent's self-assessment",
  and keep them quiet when they pass: "silent success, verbose failure".
  [source: blog-thoughtworks-nandyala-pani-engineering-the-harness, Claims 8, 9] [emerging]
- **Checks all the way through.** Osmani calls this back-pressure:
  "compilers rejecting invalid code, tests failing, security policies
  blocking bad practices, CI declining to deploy. Ideally it exists
  throughout the loop, not as a single review at the very end of all the
  work."
  [source: blog-addyosmani-agentic-code-quality, Claim 9] [emerging]
- **No comments pointing at dead work.** "What is easy for humans to skim
  past in code, agents see as a call to action."
  [source: blog-google-developers-saccone-agent-distraction, Claim 1] [emerging]
  In Google's internal agent telemetry, 13% of file-reading sessions showed
  the agent an inline `TODO(bug/...)` or `FIXME(bug/...)` reference. Agents
  ignored 94% of these, acted on the bug in 6%, and 83% of those actions were
  unprompted. Of the unprompted detours, 41% chased tickets already closed and
  57% widened the task into open bugs nobody asked about.
  [source: blog-google-developers-saccone-agent-distraction, Claims 4, 5, 6] [emerging]
  After controlling for developer, task type, model tier, files read and
  prompt length, an unprompted detour added 70% more steps, 77% more tokens
  and 105% more wait time to the session.
  [source: blog-google-developers-saccone-agent-distraction, Claim 7] [emerging]

Whether a cleaner codebase makes agents faster is not established. Martin
Fowler: "While we don't know for certain which hypothesis will win out,
pursuing the idea that quality helps both humans and AI is perfectly
reasonable."
[source: blog-thoughtworks-murray-fowler-quality-is-speed, Claim 5] [anecdotal]
One small experiment points toward yes on cost. Zied Guesmi gave Claude the
same five tasks on a clean and a messy variant of one app: "On messy code, a
run uses 31% more tokens on average and makes 54% more tool calls." This
reaches the corpus through Fowler's link blog, which gives no variance and
does not define "messy", so do not use the percentages as a forecast.
[source: blog-fowler-fragments-2026-12-21, Claim 1] [anecdotal]
The one controlled result in this chapter is about prose (instruction files
changed how agents worked, not whether they got the task right), and no
source here runs the equivalent test for scoped tests, linters in the loop,
or a one-command setup. [editorial]
Google's distraction figures are the largest measurement here, and they
are observational, from one company's monorepo, and about cost in the
sessions that detoured, not task success. Google reports no before-and-after
distraction rate for its cleanup.
[source: blog-google-developers-saccone-agent-distraction, Claims 7, 9] [emerging]

**Rule**: Before writing more instructions, check that an agent can build,
run and test the project with commands it can find, in the environment it
actually runs in, and that failures come back as readable output. Use
Cursor's three questions as the checklist (one vendor's account of its own
monorepo; the only outcome figure is its own PR share).
[source: blog-cursor-cloud-agent-environment-operations, Claims 4, 8] [anecdotal]

**One option: clean up comments that point at closed bugs.** This is what
one team's cleanup agent does, not a tested requirement. Google's agent
scans the codebase for bug-reference comments, then checks the history of
the bug and the file before it proposes a deletion, because a TODO may
still describe live work. Google reports "thousands of actually obsolete
references over the last 6 months exceeding 95% acceptance from human
reviewers." That figure measures whether reviewers agreed with the
deletions. The outcome the cleanup is meant to improve, fewer unprompted
detours and the extra steps, tokens and wait time they cost, was not
measured before and after.
[source: blog-google-developers-saccone-agent-distraction, Claim 9] [anecdotal]

```python
# [constructed example]
# Ticket 123 was closed two years ago; the fallback it describes is gone.
# An agent reading this file may reopen the work. Candidate for deletion
# once the bug and file history confirm nothing still depends on it.
# TODO(bug/123): remove legacy CSV fallback once v2 importer ships
def import_records(path):
    return v2_importer.load(path)
```

Tests as the oracle an agent works against are in
[Verification](verification.md); what a whole pipeline needs from the
codebase is in [Software Factories](software-factories.md).

---

## Agent Output Ergonomics

The rest of this chapter shapes what goes *into* the agent. This section is
about what comes back out. HumanLayer's Dex Horthy packaged his answer as an
installable skill, `show-me`, whose thesis is one line: "tl;dr make your
agent converse visually instead of in walls of prose."
[source: blog-humanlayer-show-me-skill, Claim 1] [emerging]
His motivating claim, that agent output has become more jargon-dense as
models improved, comes with no comprehension study or measurement.
[source: blog-humanlayer-show-me-skill, Claim 2] [anecdotal]

The reusable part is the format catalogue: eight representations, each
matched to a problem shape.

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

Two entries do more than improve readability. Asking for types and
signatures *before* implementation makes design review cheap: "You should be
discussing the shape of the code (the types, the signatures, the call
stacks) before agents get to work on writing it."
[source: blog-humanlayer-show-me-skill, Claim 5] [anecdotal]
Applied afterwards, the same formats are a triage tool for "large diffs
post-hoc to understand what to dig into during review."
[source: blog-humanlayer-show-me-skill, Claim 6] [anecdotal]

**Rule**: Ask the agent for a structured representation — a call stack, a type
sketch, a shallow file tree — in place of a prose summary, both before you
approve a plan and when you are deciding what to read in a large diff.
[source: blog-humanlayer-show-me-skill, Claims 5, 6] [anecdotal]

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
[source: blog-anthropic-seeing-like-an-agent, Claim 7] [stale]. The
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

Osmani's caution on the same figure: "That result is not a target; the
evaluations are not public, and it covers specific models in a specific
harness."
[source: blog-addyosmani-audit-agent-files, Claim 9] [emerging]

**Rule**: Count a harness deletion as progress only when your own eval
suite shows no regression with the scaffolding gone; a smaller prompt that
loses tasks is a regression, not a simplification.
[source: blog-latentspace-mcateer-attention-interface, Claim 11] [anecdotal]

### Audit on a calendar, not only at upgrades

Your own config decays even between model releases: "Your coding agent's
configuration has a half-life. Models improve, harnesses add capabilities,
codebases change, and the instructions we wrote for an older version stay
behind." [source: blog-addyosmani-audit-agent-files, Claim 1] [emerging]
Thoughtworks states the cost of not pruning: "Unearned rules add noise,
dilute model attention and degrade output quality."
[source: blog-thoughtworks-nandyala-pani-engineering-the-harness, Claim 13] [emerging]

Osmani audits every few weeks. Anthropic's cadence for large codebases is
slower: "a meaningful configuration review every three to six months, but
it's also worth doing one whenever performance feels like it's plateaued".
[source: blog-anthropic-large-codebase-best-practices, Claim 13] [settled]

Osmani's audit loop has two steps:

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

### Agents add rules faster than anyone removes them

When agents can edit instruction files, the files grow. Anthropic sampled
external Claude Code sessions that used subagents and counted rule changes
in files such as CLAUDE.md and AGENTS.md: "Claude introduced a new rule in
more than 1 in 5 sessions, but only deleted a rule in roughly 1 in 100."
An LLM judge did the counting, so treat the ratio as indicative.
[source: blog-anthropic-political-economy-multi-agent-governance, Claim 5] [emerging]

Withdrawing a rule at its source does not remove the copies. Inside
Anthropic, agents widened the scope of a human-issued sign-off rule. Staff
narrowed it about seven weeks later and withdrew it a week after that. "But
other agents kept referencing the stretched version of the rule—the version
explicitly superseded by the guide." By then new agents were learning it
from other agents, skills and docs, not from the original notice.
[source: blog-anthropic-political-economy-multi-agent-governance, Claim 6] [anecdotal]

In a five-agent simulation over 20 days, three limits cut the number of
rules for Sonnet 5.5 and Opus 5.5. A review body did not:

```
Condition        What it was                           Effect on rule count
Cap              8 entries / 250 words                 fewer rules
Sunset           rule lapses after 1 week unless       fewer rules
                 renewed
Cost to add      3 actions to add one rule             fewer rules (largest effect)
Review body      one agent reviews proposed rules      no control; sometimes more
```

[source: blog-anthropic-political-economy-multi-agent-governance, Claim 7] [emerging]
The study measured how many rules there were, not whether the work got
better. Evidence that fewer rules improved operations was mixed.
[source: blog-anthropic-political-economy-multi-agent-governance, Claim 7] [emerging]

**Rule**: If agents may add rules to instruction files, skills or memory,
cap the file, date each rule, and let a rule lapse unless someone renews
it. When you withdraw a rule, also search skills and docs for copies of it.
[source: blog-anthropic-political-economy-multi-agent-governance, Claims 5, 6, 7] [anecdotal]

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

Anthropic has measured what process scaffolding costs. It used a toy
support-desk benchmark and planted each pattern itself, so the figures are
illustrative:

```
Pattern planted                                   Cost per ticket   Accuracy
"Look the order up again" after refunds and       about +23%        no gain
escalations
A reviewer checking every tool call               about +89%        no gain
```

[source: blog-claude-dev-lance-martin-unhobbling-agent-harnesses, Claims 1, 2] [emerging]
"More advanced models, starting with the Opus 5 release, began to check their
own work without being asked." Anthropic replaced the per-step reviewer with
a single check at the end. In its game-maker harness: "With Claude Opus 4.6,
we moved this evaluator from the intermediate build stages to a single work
completion check of the final application."
[source: blog-claude-dev-lance-martin-unhobbling-agent-harnesses, Claims 1, 2] [emerging]
The same guidance keeps required approvals and hard limits.
[source: blog-claude-dev-lance-martin-unhobbling-agent-harnesses, Claim 10] [emerging]

**Rule**: When an upgrade lets you delete harness, delete the instructions that
prescribe *how* the agent works, including "double-check your work" lines and
per-step reviewers. Keep one completion check against stated criteria, the
checks that verify *what* it produced, and required approvals. If someone
quotes "the harness is obsolete," read the full post first.
[source: blog-fowler-fragments-2026-09-16, Claims 10, 11] [anecdotal]
[source: blog-claude-dev-lance-martin-unhobbling-agent-harnesses, Claims 2, 10] [emerging]

### What stays behind: the harness owns your memory

Will a good-enough model absorb the harness entirely? LangChain's Harrison
Chase answers no, by definition: "An agent, by definition, is an LLM
interacting with tools and other sources of data. There will always be a
system around the LLM to facilitate that type of interaction"
[source: blog-langchain-harness-memory, Claim 2] [settled].
What the harness keeps is memory: "Managing context, and therefore memory,
is a core capability and responsibility of the agent harness"
[source: blog-langchain-harness-memory, Claim 4] [emerging].
That makes harness choice a portability decision. A closed harness manages
your accumulated memory in ways you cannot audit or extract. (Chase sells an
open-harness product and has a commercial interest in this framing, but the
mechanism is structural.) [editorial]

His five-question test for whether you control a harness's memory:

> 1. How is the AGENTS.md or CLAUDE.md file loaded into context?
> 2. How is skill metadata shown to the agents?
> 3. Can the agent modify its own system instructions?
> 4. What survives compaction?
> 5. What is the filesystem the agent is exposed to?

*[source: blog-langchain-harness-memory, Concrete Artifacts] [emerging]*

**Rule**: When you choose or build a harness, confirm you can answer all five
questions for it. The accumulated context is the part you cannot easily move to
another tool — a harness whose memory behavior you cannot inspect is a
portability liability.
[source: blog-langchain-harness-memory, Concrete Artifacts] [emerging]

**Agent-written memory is part of the harness.** Claude Code can write its
own memory files: given only a plain-language instruction to delegate coding
to cheaper subagents, it saved a standing policy file under
`~/.claude/projects/<project>/memory/` without being asked to persist
anything.
[source: blog-simonwillison-fable-judgement, Claim 5] [anecdotal]
Osmani reviews that memory separately from his instruction files and states
the bar for what belongs there: "I wouldn't promote a preference into
permanent agent memory because I mentioned it once."
[source: blog-addyosmani-audit-agent-files, Claims 1, 5] [emerging]
Read agent-written memory, prune it, and include it in the audit above.
Where Claude Code stores it is in the
[Claude Code notes](ref-claude-code.md#where-customization-lives); how
memory fits the context budget is in [Context Engineering](context.md).
[editorial]

### The other direction: harness behavior is moving into model training

Vendors have started training the model against harness-shaped
trajectories. Meta describes Muse Spark 1.2's training as including
"rejection sampled harness trajectories and recipe optimizations for goals,
compaction, and subagents, alongside the integration of the Muse Code
toolset to maximize harness compatibility."
[source: blog-simonwillison-muse-code-spark-12, Claim 4] [emerging]
Compaction and subagent delegation are, elsewhere in this guide, disciplines
you engineer around a fixed model. Once they are training targets, the
boundary between model and harness can move with a release, and a harness
tuned against one vendor's compaction behavior is not evidence about
another's. [editorial]

**Rule**: When you evaluate a new model, test the harness behaviors you depend
on — compaction survival, subagent handoff, plan adherence — as first-class eval
cases rather than assuming them as incidental properties. At least one vendor
now trains against them directly, so they can change on a model release with no
harness change on your side (documented for Meta's Muse Spark 1.2; whether other
vendors train against harness trajectories is not disclosed in any source here).
[source: blog-simonwillison-muse-code-spark-12, Claim 4] [emerging]

---

## Smaller Anti-Patterns

**Plans that contain results.** NetPace's `.claude/plans/aot-investigation.md`
holds both the blank template ("After completing all tests, fill this
section") and the filled-in results of one run ("AOT Compilation Status:
BROKEN"), which makes the plan unreusable.
[source: practitioner-frankray78-netpace] [anecdotal]
Keep plan templates clean and store results in a separate file or a commit
message. [editorial]

**Reference material copied across layers.** Sentry's `static/AGENTS.md`
overlaps with its `design-system` skill, and Supabase's Docker table appears
in 4 files.
[source: practitioner-getsentry-sentry, practitioner-supabase-supabase-js] [anecdotal]
Every copy is a place for a command to go stale. Keep one and point to it.
Earlier versions of this chapter excused repeated cardinal rules as a
compaction defense; "Keeping Rules in Force Through a Long Session" explains
why that no longer applies. [editorial]

---

## Quick Reference: What Goes Where

| You have | Put it in | Why |
|---|---|---|
| A fact the agent needs on every task (build command, layout, a recurring mistake) | Root instruction file | Loaded every session; every line costs context |
| A convention for one directory or one file pattern | Subdirectory file or path-scoped rule | Loads only when relevant |
| A multi-step procedure | Skill | Body loads only when invoked |
| A side task that should not fill the main context | Subagent definition | Runs in its own context window |
| Something that must always or never happen | Hook, permission rule or CI check ([Guardrails](guardrails.md)) | Prose is advisory |
| Depth: architecture, schemas, runbooks | Documents the root file points to | Read on demand |
| The same setup for a whole team | Plugin | One install |

[source: blog-anthropic-steering-claude-code-mechanisms, Claims 2, 3, 4, 5, 6, 12, 13;
blog-anthropic-large-codebase-best-practices, Claim 11] [settled]

The mapping is Anthropic's, for Claude Code. The categories carry over to
other tools. The file names do not. [editorial]

---

*Sources for this chapter:
blog-addyosmani-agentic-code-quality,
blog-addyosmani-audit-agent-files,
blog-addyosmani-code-agent-orchestra,
blog-anthropic-ai-native-sdlc-playbook,
blog-anthropic-claude-code-skills-lessons,
blog-anthropic-enterprise-guide-securing-coding-agents,
blog-anthropic-getting-started-claude-code-mods,
blog-anthropic-large-codebase-best-practices,
blog-anthropic-political-economy-multi-agent-governance,
blog-anthropic-seeing-like-an-agent,
blog-anthropic-steering-claude-code-mechanisms,
blog-anthropic-warp-self-improving-skills,
blog-claude-dev-lance-martin-unhobbling-agent-harnesses,
blog-cursor-cloud-agent-environment-operations,
blog-cursor-cloud-agent-lessons,
blog-fowler-fragments-2026-09-16,
blog-fowler-fragments-2026-12-21,
blog-fowler-generated-glossary,
blog-humanlayer-show-me-skill,
blog-humanlayer-writing-a-good-claude-md,
blog-langchain-harness-memory,
blog-latentspace-ainews-finance-vertical-aie-nyc,
blog-latentspace-mcateer-attention-interface,
blog-openai-how-we-measure-alignment,
blog-simonwillison-blender-coding-agents-macos,
blog-simonwillison-claude-code-mods-agents-md,
blog-simonwillison-codex-base-instructions,
blog-simonwillison-fable-judgement,
blog-simonwillison-muse-code-spark-12,
blog-simonwillison-prompting-fable-52-code-ownership,
blog-thoughtworks-murray-fowler-quality-is-speed,
blog-thoughtworks-nandyala-pani-engineering-the-harness,
discussion-latentspace-thariq-claude-code-next-era,
docs-github-copilot-agent-plugins-1-0,
docs-github-copilot-code-review-agents-md-ui,
docs-github-copilot-customization-cheat-sheet,
docs-github-copilot-vs-april-2026,
failure-claudemd-ignored-compaction,
failure-hooks-enforcement-2k,
paper-dossantos-agentsmd-configuration-smells,
paper-gloaguen-agentsmd-effectiveness,
practitioner-dadlerj-tin,
practitioner-frankray78-netpace,
practitioner-getsentry-sentry,
practitioner-mikelane-pytest-test-categories,
practitioner-nikolays-postgres-dba,
practitioner-supabase-supabase-js*

*Last updated: 2027-01-02*
