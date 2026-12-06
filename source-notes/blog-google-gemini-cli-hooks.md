---
source_url: https://developers.googleblog.com/en/tailor-gemini-cli-to-your-workflow-with-hooks/
source_type: blog-post
title: "Tailor Gemini CLI to your workflow with hooks"
author: Edi Palencia, Jack Wotherspoon, Abhi Patel (Google)
date_published: 2026-01-28
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: emerging
issue: "#5208"
---

# Tailor Gemini CLI to your workflow with hooks

> Google's first-party announcement that Gemini CLI has a hook system (scripts run synchronously at lifecycle points such as `BeforeTool` and `AfterAgent`, with a `matcher` and a structured allow/deny JSON response) is a cross-vendor data point that hooks are a shared deterministic-enforcement pattern, not a Claude Code feature.

## Source Context

- **Type**: blog-post (official Google Developers Blog, vendor announcement, Jan. 28, 2026)
- **Author credibility**: Two Gemini CLI software engineers and a developer advocate; they are the implementers, so the mechanism description is authoritative. As a launch post it is promotional and provides no measurements.
- **Scope**: Concept overview, one worked example (secret-scanning `BeforeTool` hook), four best-practice bullets, extension-bundled hooks (Ralph loop via `AfterAgent`), and availability (enabled by default from v0.26.0). The full event list, input/output schemas and threat model are deferred to linked docs pages (not followed; see Extraction Notes).

## Extracted Claims

### Claim 1: Hooks are synchronous middleware inside the agent loop; the CLI waits for them
- **Evidence**: Vendor description of design; the example hook blocks a write.
- **Confidence**: emerging
- **Quote**: "When an event fires, the CLI waits for your hook to complete before continuing, ensuring your custom logic is always respected."
- **Our assessment**: Matches the Claude Code model (see Cross-References). The "always respected" wording is a design claim; the post does not discuss timeouts, crashes or fail-open behaviour, which the Claude docs treat as a real enforcement gap.

### Claim 2: Hooks cover five use cases: context injection, validation, policy enforcement, logging/tool-selection tuning, notifications
- **Evidence**: Bulleted list in the post; only validation is demonstrated.
- **Confidence**: emerging
- **Quote**: "Notifications: Get updates when Gemini CLI is idle, awaiting input or requires a tool confirmation."
- **Our assessment**: The category set closely mirrors Claude Code hook uses. Of the five, only the deny path has code; the rest are asserted. The "dynamically adjust tool selection to improve model accuracy and reduce token costs" use is unique here and unsupported by evidence.

### Claim 3: A `BeforeTool` hook can act as a secret-scanning safety net that denies writes
- **Evidence**: Full working script and settings.json (see Concrete Artifacts).
- **Confidence**: emerging
- **Quote**: "With a BeforeTool hook, you can prevent the AI from accidentally writing sensitive data, like API keys or passwords, into your codebase."
- **Our assessment**: A real deterministic pre-write check. But the example is a naive regex (`api[_-]?key|password|secret|AKIA...`) that will false-positive on any code that merely mentions "password" or "secret" and false-negative on other key formats. It is also scoped to `write_file|replace`, so a shell-tool write path is not covered by this config (our inference; the post does not say which other tools exist). Treat as an illustration, not a production scanner.

### Claim 4: Hooks return structured allow/deny JSON (`decision`, `reason`, `systemMessage`), and the denial reason goes back to the agent so it can self-correct
- **Evidence**: The script emits `{"decision": "deny", "reason": ..., "systemMessage": ...}` and exits 0; the post describes the agent's reaction.
- **Confidence**: emerging
- **Quote**: "If a secret is detected, the operation is blocked, and the agent receives a clear explanation of why it was denied, allowing it to self-correct."
- **Our assessment**: Notable difference from Claude Code, where blocking is signalled by exit code 2 (docs-claude-code-hooks-reference Claim 4) and the example here exits 0 with a JSON `decision`. Same principle (error message as feedback to the model), different protocol. No evidence is given that the agent actually recovers.

### Claim 5: Matchers scope hooks to specific tools, and the post recommends using them
- **Evidence**: `"matcher": "write_file|replace"` in config; best-practice bullet.
- **Confidence**: emerging
- **Quote**: "Use specific matchers: Instead of running a hook for every single tool, use the matcher property (e.g., \"matcher\": \"write_file|replace\") to limit execution to relevant events."
- **Our assessment**: Matcher is a pipe-delimited tool-name pattern, framed as a performance measure. Claude's docs frame matchers as best-effort and say hard allow/deny belongs in the permission system (docs-claude-code-hooks-reference Claim 10); Google does not make that caveat, so scoping-as-gap is a risk the post leaves implicit.

### Claim 6: Hooks run synchronously, so slow hooks slow the agent
- **Evidence**: Design consequence of Claim 1; no measurements.
- **Confidence**: emerging
- **Quote**: "Keep hooks fast: Because they run synchronously, any delay in your script will delay the agent’s response; use parallel operations and caching for expensive tasks."
- **Our assessment**: Sound, generic guidance. Supports the guide advice to keep deterministic checks cheap and push expensive checks to CI.

### Claim 7: Project-level hooks execute with user privileges and must be reviewed before being enabled
- **Evidence**: Single best-practice bullet; a "Best Practices & Security" docs page is linked but not summarised.
- **Confidence**: emerging
- **Quote**: "Hooks execute with your user privileges, so always review the source of project-level hooks before enabling them."
- **Our assessment**: Important and under-stated: hooks are arbitrary code committed to the repo, so a cloned repo's `.gemini/settings.json` is an execution vector. The same holds for Claude Code project hooks. The post gives no sandboxing or trust-prompt details.

### Claim 8: Extensions can bundle hooks, giving one-command install of enforcement behaviour
- **Evidence**: Statement plus two named examples (Ralph extension and a Gemini CLI team member's variant).
- **Confidence**: emerging
- **Quote**: "Extension authors can bundle hooks directly within their extension, allowing users to install them with a single command and no manual configuration."
- **Our assessment**: Hooks become a distributable packaging unit, like Claude Code plugins; this also widens the supply-chain surface flagged in Claim 7.

### Claim 9: An `AfterAgent` hook can intercept the completion signal and force a continuous loop (Ralph loop), refreshing context between attempts
- **Evidence**: Description of the Ralph extension; no results, benchmarks or failure data.
- **Confidence**: anecdotal
- **Quote**: "By leveraging an AfterAgent hook, the extension intercepts the agent's completion signal and forces it into a continuous, iterative loop."
- **Our assessment**: Shows hooks used for loop control (the analogue of a Claude Code Stop hook), not only blocking. The claims about preventing "context rot" and a "tireless, autonomous worker" are marketing prose with no evidence; note the post itself calls the technique "viral".

### Claim 10: Hooks are on by default from Gemini CLI v0.26.0, with a `/hooks` command to inspect them
- **Evidence**: Version statement and best-practice bullet.
- **Confidence**: settled (as a fact about the release; it may have changed since)
- **Quote**: "Hooks are enabled by default in Gemini CLI as of v0.26.0+."
- **Our assessment**: Useful dating anchor for the guide's other-harnesses chapter. The post is nearly 11 months old at extraction; later versions may differ.

## Concrete Artifacts

Hook script, attributed to the source (`.gemini/hooks/block-secrets.sh`):

```bash
#!/usr/bin/env bash
# Read hook input from stdin
input=$(cat)
# Extract content being written using jq
content=$(echo "$input" | jq -r '.tool_input.content // .tool_input.new_string // ""')
# Check for common secret patterns
if echo "$content" | grep -qE 'api[_-]?key|password|secret|AKIA[0-9A-Z]{16}'; then
  # Return structured denial to the agent
  cat <<EOF
{
  "decision": "deny",
  "reason": "Security Policy: Potential secret detected in content.",
  "systemMessage": "Security scanner blocked operation"
}
EOF
  exit 0
fi
# Allow the operation
echo '{"decision": "allow"}'
exit 0
```

Hook registration, attributed to the source (`.gemini/settings.json`):

```json
{
  "hooks": {
    "BeforeTool": [
      {
        "matcher": "write_file|replace",
        "hooks": [
          {
            "name": "secret-scanner",
            "type": "command",
            "command": "$GEMINI_PROJECT_DIR/.gemini/hooks/block-secrets.sh",
            "description": "Prevent committing secrets"
          }
        ]
      }
    ]
  }
}
```

Install command for the release that turns hooks on, attributed to the source:

```
npm install -g @google/gemini-cli@latest
```

Ralph-extension details as given in the post: the extension is linked at `github.com/gemini-cli-extensions/ralph`; the post says it implements the Ralph loop technique (which it calls "viral") through an `AfterAgent` hook. A second extension, by a Gemini CLI team member, is described as following "a more rigid, iterative software development lifecycle process (with a bit of character and humor)". The post gives no configuration, code or results for either extension.

### Supplementary: event list and threat model from the linked Gemini CLI docs

These come from the docs pages the post links to (`geminicli.com/docs/hooks/`, `/docs/hooks/reference`, `/docs/hooks/best-practices`; the hooks overview page shows "Last updated: Apr 13, 2026"). They are fetched on 2026-12-06 and are **not** claims of the blog post itself. They are used only to support the assessments above.

Hook events, condensed from the "Hook events" table on `geminicli.com/docs/hooks/` (Event / When it fires / Impact):

```
SessionStart        When a session begins (startup, resume, clear)   Inject Context
SessionEnd          When a session ends (exit, clear)                Advisory
BeforeAgent         After user submits prompt, before planning       Block Turn / Context
AfterAgent          When agent loop ends                             Retry / Halt
BeforeModel         Before sending request to LLM                    Block Turn / Mock
AfterModel          After receiving LLM response                     Block Turn / Redact
BeforeToolSelection Before LLM selects tools                         Filter Tools
BeforeTool          Before a tool executes                           Block Tool / Rewrite
AfterTool           After a tool executes                            Block Result / Context
PreCompress         Before context compression                       Advisory
Notification        When a system notification occurs                Advisory
```

Exit-code and failure semantics (same page):

- Exit 0: "The stdout is parsed as JSON. Preferred code for all logic, including intentional blocks". The source formats some of these words in bold.
- Exit 2: "Critical Block" (the target action is aborted, and stderr is used as the rejection reason).
- Other exit codes: "Non-fatal failure. A warning is shown, but the interaction proceeds using original parameters."
- Non-JSON stdout: "If stdout contains non-JSON text, parsing will fail. The CLI will default to “Allow” and treat the entire output as a systemMessage". The source formats some of these words as code.
- Default `timeout` is 60000 ms. Tool-event matchers are regular expressions, and lifecycle-event matchers are exact strings.
- Env vars passed to hooks include `GEMINI_PROJECT_DIR` and `CLAUDE_PROJECT_DIR`. The docs describe `CLAUDE_PROJECT_DIR` as "(Alias) Provided for compatibility."

`AfterAgent` contract (from `/docs/hooks/reference`): the input includes `stop_hook_active`. The output `decision: "deny"` rejects the response and forces a retry, and `reason` is sent to the agent as a new prompt. `continue: false` stops the session, and `hookSpecificOutput.clearContext` "clears conversation history (LLM memory) while preserving UI display". This is the mechanism behind the post's Ralph-loop claim (Claim 9).

Threat model (from the "Hook security" section of `/docs/hooks/best-practices`):

- Hook sources are ranked System ("Assumed to be the safest"), then User, then Extensions, then Project ("Untrusted by default.").
- Project hooks are fingerprinted by name and command. A new or changed identity produces a warning. The listed steps are Warning, then "Execution: The hook is executed (unless specific security settings block it)", then Trust. The flow is warn-then-run, not block-until-approved.
- The risks listed are Arbitrary Code Execution, Data Exfiltration (including `GEMINI_API_KEY`) and Prompt Injection.
- Environment redaction is "currently OFF by default". The docs recommend turning it on for third-party hooks.

## Cross-References

- **Corroborates**:
  - `docs-claude-code-hooks-reference`:
    - Claim 4 (only exit code 2 blocks): Gemini CLI also treats exit 2 as a "Critical Block", per the supplementary docs above. So the Claim 4 assessment in this note ("different protocol") is too strong. Both tools accept a JSON decision on exit 0 *and* an exit-2 hard block. The difference is emphasis: Google's example and docs prefer exit 0 plus `{"decision":"deny"}`, while the Claude reference stresses exit 2.
    - Claim 5 (timeouts and crashes fail open on PreToolUse): the Gemini docs show the same fail-open posture. Other exit codes proceed with a warning, and non-JSON stdout defaults to "Allow". The blog post's "ensuring your custom logic is always respected" (Claim 1) is therefore stronger than the product's own docs support.
    - Claim 10 (matchers best-effort): this note's Claim 5 shows that Google recommends matchers for performance without the enforcement caveat.
  - `blog-anthropic-steering-claude-code-mechanisms` Claim 13 (enforcement belongs in hooks, not CLAUDE.md) and `failure-hooks-enforcement-2k` (Lesson 3, hook enforcement operates outside the context window). This post is a second vendor shipping the same deterministic-enforcement primitive. The `secret_scanner.py` hook listed in the failure report's Recovery Path is the Claude-side counterpart of this note's Claim 3.
  - `blog-anthropic-how-contain-claude` Claim 10 (pre-trust hook execution vulnerability in Claude Code). It corroborates this note's Claim 7: project-level hooks are a code-execution vector from a cloned repo. Gemini's fingerprint-and-warn design (supplementary docs) addresses the same threat. As documented, it warns and then executes rather than gating on consent.
- **Contradicts**: None filed. The closest tension is internal to the source. The post says custom logic is "always respected" (Claim 1), while Google's own docs describe fail-open on bad output and non-2 errors. That gap concerns how far to trust a vendor's marketing claim. It is not a conflict between two corpus notes that would change guide advice, because the guide already says hooks fail open (`guide/guardrails.md`, "What a hook does not guarantee"). There is also a docs-internal inconsistency: the hooks overview says "Hooks are executed with a sanitized environment", while best-practices says redaction is "OFF by default". That is a vendor-docs inconsistency, not a corpus contradiction, and is recorded here only.
- **Extends**:
  - `blog-addyosmani-code-agent-orchestra` Claim 6 (Ralph loop solves context overflow through deliberate context resets) and `blog-ghuntley-eighteen-month-recap` Claim 12 (purest Ralph loop is a single Bash while-loop). This note's Claim 9 shows the Ralph loop moving from an external bash loop into a vendor-supported `AfterAgent` hook. The `clearContext` output field provides the context reset in-process.
  - `blog-google-agents-cli-extension-system` (Claim 5, SHA-pinned extensions with trust re-prompt): this is a different Google CLI with a similar extension-as-policy-distribution idea. Gemini CLI extensions bundling hooks (Claim 8) is the same pattern, without the lockfile/SHA pinning that note describes.
- **Novel**:
  - Gemini CLI's hook surface and event names (`BeforeToolSelection`, `BeforeModel`/`AfterModel` for request mocking and response redaction) are new to the corpus. Before this note, the only Gemini CLI note was the tangential `docs-github-copilot-gemini-cli-cloud-agent-app`.
  - The `CLAUDE_PROJECT_DIR` compatibility alias is concrete evidence that Gemini CLI deliberately mirrors Claude Code's hook contract.

## Guide Impact

- **guide/guardrails.md, "## Hooks"**: the opening paragraph defines hooks with Claude Code only. Add one sentence that the pattern is cross-vendor. Gemini CLI ships the same lifecycle-hook model (on by default from v0.26.0, with `BeforeTool` allow/deny), citing this note's Claims 1, 4 and 10. This strengthens the section's claim that a blocking hook is a harness-level primitive rather than a Claude-specific feature.
- **guide/guardrails.md, "### What a hook does not guarantee"**:
  - The "That it ran." bullet cites only Anthropic. A Gemini CLI data point could be added: non-JSON stdout defaults to allow, and non-2 exit codes proceed with a warning. Cite the supplementary docs via this note, graded emerging because they are docs pages linked from the post and not the post itself.
  - The "That it is safe to load." bullet could add Claim 7 plus Gemini's fingerprint-and-warn design as a second vendor's mitigation. As documented, it warns and then runs.
- **guide/guardrails.md, "### What to block, and where"**: Claim 3's secret-scanning `BeforeTool` example is a cross-vendor version of the "keep credentials out of the diff" bullet. If it is added, it should be flagged as illustrative (naive regex, write-tool-only matcher) per this note's assessment, not offered as a recommended scanner.
- **guide/ref-other-harnesses.md**: there is no Gemini CLI hooks section yet. Add a short "Gemini CLI: hooks" entry with the event list, the `.gemini/settings.json` shape, the v0.26.0 default-on date, the exit-0-JSON versus exit-2 semantics and the 60 s default timeout. Date it to the post (2026-01-28) and the docs page (last updated Apr 13, 2026).
- **guide/delegation.md, "### Where the loop's memory lives (the Ralph Loop)"**: the section describes the Ralph Loop as hand-rolled. Claim 9 shows it now also ships as a hook-driven extension (`AfterAgent` plus forced retry). Grade it anecdotal, since the post offers no outcome data.

## Extraction Notes

- The blog post was re-fetched on 2026-12-06. All ten claim quotes were re-checked against it and match verbatim, including the typographic apostrophe in Claim 6 ("agent’s"). The hook script and `settings.json` in Concrete Artifacts are copied from the post. The earlier commit of this note was truncated mid-heredoc. This revision restores the full script, the config block and the trailing sections.
- Linked sub-pages followed: `geminicli.com/docs/hooks/` (event list, exit codes, matchers, config layering, env vars, security summary), `/docs/hooks/reference` (`AfterAgent` contract) and `/docs/hooks/best-practices` (Hook security → Threat Model, Risks, Mitigation Strategies).
- Not followed: "Writing Your First hook" (a tutorial that repeats the post's example), the extensions-hooks page, and the two extension repos. The post makes no claims that depend on them.
- The docs are living pages: the hooks overview showed "Last updated: Apr 13, 2026", while the post is dated Jan 28, 2026. Behaviour described in the supplementary section may postdate the post. This is why it is kept separate from the numbered claims and not quoted as the post's own position.
- Claim 7's assessment originally said "The post gives no sandboxing or trust-prompt details". That remains true of the post. The fingerprint-and-warn mechanism comes from the docs, not the post.
