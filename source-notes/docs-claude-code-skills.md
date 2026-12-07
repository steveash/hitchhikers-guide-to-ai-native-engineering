---
source_url: https://code.claude.com/docs/en/skills
source_type: docs
title: "Extend Claude with skills (Claude Code docs)"
author: Anthropic (Claude Code documentation)
date_published: unknown (living docs page; names Claude Code versions up to v2.1.335)
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: settled
issue: "#5269"
---

# Extend Claude with skills (Claude Code docs)

> First-party reference for where Claude Code skills load from, which one wins on a name clash, the frontmatter fields, invocation controls, and the context limits (1,536-character description cap, 1%-of-window listing budget, 500-line SKILL.md advice, 5,000/25,000-token post-compaction re-attachment).

## Source Context

- **Type**: docs (living reference page, read in full from the raw markdown at `https://code.claude.com/docs/en/skills.md`, 1,125 lines / ~112,000 characters; the page itself has no publication date).
- **Author credibility**: Anthropic's own documentation of the product's behavior. Primary source for mechanics and limits; it says nothing about how well any of this works in practice.
- **Scope**: Bundled skills, load locations and precedence, claude.ai sync, MCP skills, frontmatter, string substitution, invocation control, content lifecycle, `allowed-tools`, forked subagent skills, `skillOverrides`, `/skill-doctor`, evals, troubleshooting. Does not cover skill authoring style (points to the separate best-practices page) or plugin internals.

## Extracted Claims

### Claim 1: A skill's body loads only when used, so long reference material is nearly free until needed; only the description sits in context
- **Evidence**: Stated mechanism, plus an invocation table (default: "Description in context, full skill loads when invoked").
- **Confidence**: settled
- **Quote**: "Unlike CLAUDE.md content, a skill's body loads only when it's used, so long reference material costs almost nothing until you need it."
- **Our assessment**: Primary-source confirmation of the progressive-disclosure rationale for moving procedures out of CLAUDE.md. The page itself recommends it when "a section of CLAUDE.md has grown into a procedure rather than a fact."

### Claim 2: The combined `description` + `when_to_use` text is truncated at 1,536 characters in the skill listing; put the key use case first
- **Evidence**: Frontmatter table; repeated in troubleshooting, where the cap is stated to apply "regardless of budget" and to be configurable via `skillListingMaxDescChars`.
- **Confidence**: settled
- **Quote**: "Put the key use case first: the combined `description` and `when_to_use` text is truncated at 1,536 characters in the skill listing to reduce context usage."
- **Our assessment**: Concrete, citable limit. `when_to_use` counts toward the cap, so trigger phrases cannot be used to get around it. The cap is per entry, independent of the overall budget in Claim 3.

### Claim 3: The listing of all skill names and descriptions has a budget of 1% of the context window; overflow drops descriptions from least-invoked skills first, never names
- **Evidence**: Troubleshooting section "Skill descriptions are cut short". Remedies named: `skillListingBudgetFraction` (e.g. `0.02`), `SLASH_COMMAND_TOOL_CHAR_BUDGET`, `"name-only"` in `skillOverrides`. `/doctor` estimates listing cost; `/context` Skills row reports post-budget size; a debug-log warning is written on overflow.
- **Confidence**: settled
- **Quote**: "The budget scales at 1% of the model's context window. When the listing overflows, Claude Code drops descriptions starting with the skills you invoke least, so the skills you use most keep their full text."
- **Our assessment**: Confirms directly the 1% figure that `blog-addyosmani-audit-agent-files` (Claim 12) reported second-hand. The failure mode is subtle: a skill that is rarely invoked loses its description, so it becomes harder to trigger, so it is invoked even less (a self-reinforcing decay). That inference is ours, not the page's.

### Claim 4: Keep SKILL.md under 500 lines and move reference material into supporting files
- **Evidence**: A tip box and a directory layout (`SKILL.md`, `reference.md`, `examples.md`, `scripts/helper.py`) where scripts are "executed, not loaded."
- **Confidence**: settled (as a vendor recommendation; no data is given for why 500)
- **Quote**: "Keep `SKILL.md` under 500 lines. Move detailed reference material to separate files."
- **Our assessment**: A guideline, not an enforced limit. Pairs with the conciseness advice: once loaded, "every line is a recurring token cost."

### Claim 5: After auto-compaction, only the most recent invocation of each skill is re-attached, truncated to its first 5,000 tokens, within a shared 25,000-token budget filled newest-first
- **Evidence**: "Skill content lifecycle" section; troubleshooting repeats it and advises putting the most important instructions near the top of `SKILL.md`.
- **Confidence**: settled
- **Quote**: "Claude Code re-attaches the most recent invocation of each skill after the summary, keeping the first 5,000 tokens of each. Re-attached skills share a combined budget of 25,000 tokens."
- **Our assessment**: Matches `docs-claude-code-context-window` Claim 6. The practical consequences are that instructions at the bottom of a long skill can vanish after compaction, and that a session invoking many skills can lose older ones entirely (the page: "older skills can be dropped entirely after compaction"). Recovery is to re-invoke the skill.

### Claim 6: Invoked skill content persists as a single message for the rest of the session and is not re-read from disk; write guidance as standing instructions
- **Evidence**: Lifecycle section; identical re-invocation adds only a "already loaded" note, whereas changed rendered content (new arguments or new dynamic-context output) appends the full content again.
- **Confidence**: settled
- **Quote**: "Claude Code does not re-read the skill file on later turns, so write guidance that should apply throughout a task as standing instructions rather than one-time steps."
- **Our assessment**: Useful authoring rule with an example from the page: "Run the tests after every edit" rather than "Run the tests". Also means edits to a skill file during a session do not change an already-invoked copy.

### Claim 7: Rules that must hold every time belong in a hook, not a skill
- **Evidence**: Troubleshooting "Claude stops following a skill" gives three fixes depending on the symptom (hook, whole-task wording, re-invoke after compaction).
- **Confidence**: settled (first-party guidance)
- **Quote**: "**Claude skipped a rule that must hold every time**: move the rule into a [hook](https://code.claude.com/docs/en/hooks-guide.md) in a [settings file](https://code.claude.com/docs/en/hooks.md#hook-locations) or a plugin's `hooks/hooks.json`."
- **Our assessment**: Anthropic's own docs concede skills are advisory. Consistent with `docs-claude-code-memory-and-instruction-files` Claim 1 (instructions are context, not enforcement).

### Claim 8: On a name clash, enterprise beats personal beats project; a skill beats a same-named `.claude/commands/` file; plugin skills are namespaced and never clash
- **Evidence**: "Resolve skills that share a name" table covering 11 cases, including bundled skills and built-in commands (user skill wins unless the name is reserved; aliases still run the built-in), nested skills (both load, directory-qualified variant), `--add-dir` directories (first-added wins, others get a `/<prefix>:<name>` form) and claude.ai-synced skills (lose the short name to any other command).
- **Confidence**: settled
- **Quote**: "Enterprise over personal, and personal over project. With `deploy` in both `~/.claude/skills/` and the project's `.claude/skills/`, `/deploy` runs the personal one"
- **Our assessment**: Notable inversion: a personal skill silently shadows the team's committed project skill of the same name. Reserved names: `synced`, `anthropic-skills`, and a user skill named `ship`, `ship-local` or `steward` is not loaded where bundled `/ship` is available.

### Claim 9: Invocation is controlled by `disable-model-invocation` and `user-invocable`; the former also removes the description from context entirely
- **Evidence**: Three-row table (default / `disable-model-invocation: true` / `user-invocable: false`). `disable-model-invocation` also blocks subagent preloading and scheduled-task firing, and Claude Code blocks a model-initiated call unless the user's message includes `/name` as a separate word.
- **Confidence**: settled
- **Quote**: "**Hide individual skills** by adding `disable-model-invocation: true` to their frontmatter. This removes the skill from Claude's context entirely."
- **Our assessment**: Side-effecting workflows (`/deploy`, `/commit`) should set it, and it doubles as a context-cost lever. Trap: `user-invocable: false` only hides the skill from the human; Claude can still invoke it.

### Claim 10: `skillOverrides` sets four visibility states from settings without editing SKILL.md
- **Evidence**: Table: `"on"` (name and description), `"name-only"`, `"user-invocable-only"` (hidden from Claude, in `/` menu), `"off"` (hidden everywhere). Written by the `/skills` menu to `.claude/settings.local.json`. Not applied to plugin skills; a skill absent from the map counts as `"on"`.
- **Confidence**: settled
- **Quote**: "Use it for skills whose SKILL.md you don't want to edit, such as ones checked into a shared project repo."
- **Our assessment**: `"name-only"` is the middle option for freeing listing budget (Claim 3) without losing discoverability by name. Also the mechanism for the "skill off" arm of a baseline eval (Claim 14).

### Claim 11: `/skill-doctor` and `/doctor` report the context cost of skills and flag never-invoked ones
- **Evidence**: "Find unused skills" section; requires v2.1.252+, unavailable where feature-flag fetching is skipped; excludes bundled and enterprise skills; advises starting with highest context cost. `/doctor` also flags "unused skills, MCP servers, and plugins compared with their context cost" and offers to migrate always-loaded CLAUDE.md guidance into skills. `/doctor prompt-audit` (v2.1.283+) audits instructions for outdated or conflicting content.
- **Confidence**: settled
- **Quote**: "Every skill in the [skill listing](#skill-descriptions-are-cut-short) adds to your context on every turn, whether or not Claude ever uses it."
- **Our assessment**: The audit tooling that the Osmani post (Claims 10-11) describes second-hand is documented here. Note the unqualified "every turn" cost is the listing entry, bounded by Claim 3, not the body.

### Claim 12: `allowed-tools` pre-approval is temporary, does not restrict unlisted tools, and a repo's skill can grant itself broad tool access even in an untrusted folder
- **Evidence**: "Pre-approve tools for a skill": the grant clears when the user sends the next message after the invoking turn; applies to a project skill's `allowed-tools` even in a `-p` run in a never-trusted folder; ignored for MCP skills and under `allowManagedPermissionRulesOnly`; auto-mode classifier can still block a listed command.
- **Confidence**: settled
- **Quote**: "A skill can grant itself broad tool access, so review the `allowed-tools` of skills checked into a repository before you run Claude Code there."
- **Our assessment**: A supply-chain-relevant caveat: skills in a cloned repo are executable policy, not just prose. Bears on the guide's security material.

### Claim 13: Dynamic context injection (`` !`cmd` ``) runs before Claude sees the skill; a failing command aborts the whole invocation
- **Evidence**: Example skills using `!` `git diff HEAD` and `gh pr diff`; any non-zero exit aborts (exit 1 from search/comparison commands excepted); each command has the Bash tool's 2-minute timeout; `PreToolUse` hooks do not fire for injected commands (use a `PreSkillShellCommand` hook); `disableSkillShellExecution` turns it off.
- **Confidence**: settled
- **Quote**: "A failed command aborts the entire skill invocation, not just its own placeholder. Claude never sees the skill content for that invocation."
- **Our assessment**: Strong pattern (ground the prompt in live state) with a sharp edge: append `|| true` to commands expected to exit non-zero.

### Claim 14: `context: fork` runs a skill as a subagent that does not see conversation history, and Explore/Plan agents start without CLAUDE.md
- **Evidence**: "Run skills in a subagent": forked subagent runs in the background by default, with a narrower background tool set; the skill must contain an explicit task or the subagent "returns without meaningful output"; background-fork edits are outside `/rewind` checkpoints.
- **Confidence**: settled
- **Quote**: "The subagent doesn't see your conversation history, so the skill's instructions have to stand on their own."
- **Our assessment**: Distinguishes `context: fork` from forking the conversation, a common confusion. Use for self-contained tasks, not for "guidelines" skills.

### Claim 15: A skill is only known to work after a baseline comparison with and without it, run in a fresh session
- **Evidence**: "Evaluate and iterate" section; tools `claude plugin eval` (CI-gate capable, plugin skills) and the `skill-creator` plugin (`evals/evals.json`, `grading.json`, `benchmark.json`, blind A/B, description tuning). The two eval formats "aren't interchangeable."
- **Confidence**: emerging (a recommended method; the page gives no results from using it)
- **Quote**: "Seeing a skill trigger tells you Claude found it, not that it did what you intended."
- **Our assessment**: Separates two measurements (did it trigger; was the output right). Fresh-session requirement avoids authoring context masking gaps.

### Claim 16: Skills sync from claude.ai in terminal sessions, but cloud and Cowork sessions do not read `~/.claude/skills/`
- **Evidence**: Sync section (download only, never upload; checks ~every 10 minutes while active, ~40 idle; v2.1.273+). Scheduled cloud tasks calling a personal-only skill report skill not found; desktop scheduled tasks run locally and do load it.
- **Confidence**: settled
- **Quote**: "If a skill exists only in `~/.claude/skills/` on your machine, Claude Code reports that the skill was not found when a [cloud scheduled task](https://code.claude.com/docs/en/routines.md) invokes it."
- **Our assessment**: Operational gotcha for anyone automating with scheduled agents: commit the skill to the repo or enable it on claude.ai.

## Concrete Artifacts

From the page's "Choose where skills load" table (attribution: code.claude.com/docs/en/skills):

```
Enterprise  .claude/skills/<skill-name>/SKILL.md in the managed settings directory
Personal    ~/.claude/skills/<skill-name>/SKILL.md
Project     .claude/skills/<skill-name>/SKILL.md
Nested      <subdir>/.claude/skills/<skill-name>/SKILL.md
Plugin      <plugin>/skills/<skill-name>/SKILL.md   (as /plugin-name:skill-name)
```

Limits and settings named on the page:

```
description + when_to_use cap   1,536 chars per entry   (skillListingMaxDescChars)
Listing budget                  1% of context window    (skillListingBudgetFraction, SLASH_COMMAND_TOOL_CHAR_BUDGET)
SKILL.md advice                 under 500 lines
Post-compaction re-attach       first 5,000 tokens per skill; 25,000 combined; newest first
Injected !`cmd` timeout         Bash tool default 2 minutes
```

`skillOverrides` example (verbatim from the page):

```json
{
  "skillOverrides": {
    "legacy-context": "name-only",
    "deploy": "off"
  }
}
```

Verbatim deploy skill that only the user can trigger:

```yaml
---
name: deploy
description: Deploy the application to production
disable-model-invocation: true
---

Deploy $ARGUMENTS to production:

1. Run the test suite
2. Build the application
3. Push to the deployment target
4. Verify the deployment succeeded
```

Pre-approved bundled-script pattern (verbatim):

```yaml
---
name: render-chart
description: Render a chart from a CSV file
allowed-tools: Bash("${CLAUDE_SKILL_DIR}/scripts/render.sh" *)
---

Run `"${CLAUDE_SKILL_DIR}/scripts/render.sh" <csv-file>` to render the chart.
```

Error text for non-spec frontmatter on claude.ai/Skills API upload:

```
Unexpected key(s) in SKILL.md frontmatter: argument-hint. Allowed properties are: allowed-tools, compatibility, description, license, metadata, name
```

## Cross-References

- **Corroborates**: `docs-claude-code-context-window` Claim 6 (5,000-token / 25,000-token re-injection, newest kept) and Claim 1 (skill descriptions load at startup). `blog-addyosmani-audit-agent-files` Claim 12 (1% listing budget, body loads on invocation) is confirmed in the source's own words. `docs-claude-code-memory-and-instruction-files` Claim 1 (instructions are context, enforcement needs hooks) and Claim 14 (`/doctor prompt-audit`). `blog-anthropic-claude-code-skills-lessons` Claim 5 (skill folder as progressive disclosure) and Claim 10 (description is a trigger spec).
- **Contradicts**: None found. No contradiction issue filed.
- **Extends**: `blog-anthropic-claude-code-skills-lessons` (practitioner advice) with the mechanical limits behind it. `blog-anthropic-claude-code-verification-loops-skills` Claim 2 (built-in `/verify`) with the page's recorded-recipe behavior (`/run-skill-generator`, `/verify` writes `.claude/skills/verify/SKILL.md`, and the "run before each commit" rule for a skill named `verify` or `simplify`, v2.1.286+).
- **Novel**: Precedence table (including personal shadowing project); `skillOverrides` states; `disable-model-invocation` as a context lever; per-entry 1,536-character cap and its settings; `allowed-tools` self-grant risk; injected-command abort semantics; cloud/Cowork skill availability; `/skill-doctor`; non-spec frontmatter upload failure.

## Guide Impact

- **Context-budget chapter(s)**: State the skill cost model with this source: each listed skill costs one listing entry per turn (capped at 1,536 characters, whole listing capped at 1% of the window, least-invoked descriptions dropped first); the body costs nothing until invoked, then stays in context. Replace any unsourced figures with these. Cite alongside `docs-claude-code-context-window` Claim 6.
- **Harness / skills chapter**: Add the authoring rules the docs give: key use case first; SKILL.md under 500 lines; standing-instruction wording; critical instructions at the top because of 5,000-token truncation after compaction; rules that must always hold go in hooks.
- **Harness / security material**: Add that project skills' `allowed-tools` apply even in an untrusted folder, and `disableSkillShellExecution` / `allowManagedPermissionRulesOnly` as org controls.
- **ref-claude-code**: Add the precedence table, `skillOverrides` states, frontmatter field list and `/skill-doctor`, version-stamped (page names versions up to v2.1.335).
- **Audit/maintenance advice**: `blog-addyosmani-audit-agent-files` can now be backed by this first-party page for the 1% claim.

## Extraction Notes

- Read the full raw markdown (1,125 lines), not the rendered page, so quotes are verbatim from the source text. The issue's note that only the first 100,000 of ~112,000 characters were read is resolved: the listing-budget section is under "Skill descriptions are cut short" and confirms the 1% figure.
- Did not follow linked sub-pages (`settings-reference`, `hooks`, `sub-agents`); the figures needed are on this page. Version numbers are as stated on the page and will date.
- The page has no date; `date_published` is unknown, and `last_checked` is the fetch date.
- Quotes keep source markdown (links, backticks) where the sentence contained them.
