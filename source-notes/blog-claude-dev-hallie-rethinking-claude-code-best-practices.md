---
source_url: https://claude.dev/blog/rethinking-claude-code-best-practices/
source_type: blog-post
title: "Rethinking Claude Code best practices"
author: Lydia Hallie
date_published: 2026-12-16
date_extracted: 2026-12-18
last_checked: 2026-12-18
status: current
confidence_overall: emerging
issue: "#5710"
---

# Rethinking Claude Code best practices

> A vendor playbook arguing that Claude Code best practice has moved from the prompt to the setup: trim CLAUDE.md, let auto mode approve, put irreversible rules in deny rules/sandbox/cloud, and enforce quality with acceptance tests, a Stop hook, CI, CODEOWNERS and a fresh-context reviewer, with config for each.

## Source Context

- **Type**: blog-post (claude.dev "Playbooks", Anthropic-hosted; ~38 minute read; written to be pasted into a session)
- **Author credibility**: Lydia Hallie, writing on Anthropic's own site about Claude Code. Product behaviour statements (classifier order, hook exit codes, cloud environment settings) are first-party, but outcome claims come from the Claude Code team's own use and are vendor claims.
- **Scope**: Four parts: steering, approving (auto mode, deny rules, sandbox, cloud), checking (tests, hook, CI, review), orchestrating (Projects coordinator, schedules, Claude Tag). Ends with a paste-in setup prompt. It gives no cost data and compares no other vendors. Many features named (Projects, PR Steward, Approvals, scheduled tasks) are beta or research preview.

## Extracted Claims

### Claim 1: Best practice has moved from the prompt to the setup because humans are no longer in the loop
- **Evidence**: Team experience; framing that steering, approving, saying no, checking and starting sessions each now need an owner (model, harness, or environment). Summary table at the end.
- **Confidence**: emerging
- **Quote**: "Now they're a lot more about your setup."
- **Our assessment**: A useful organizing frame. Not independently evidenced, but consistent with the other claude.dev posts in the corpus. The "something else has to take over wherever you step out of the loop" test is a good checklist for guide chapters.

### Claim 2: Emphatic CLAUDE.md instructions (IMPORTANT/NEVER/MUST) can hurt newer models
- **Evidence**: A worked example ("IMPORTANT: always use the auth helper") where the model then applies the helper in places never intended. Video demo only; no measurements.
- **Confidence**: anecdotal
- **Quote**: "If you keep pushing newer models as hard as before, it can even work against you."
- **Our assessment**: Directly supersedes earlier-2026 guidance to add emphasis. Plausible, since the table says the model "applies those too widely" and the fix is to write the same rule as a normal sentence with its reason. No A/B data, so treat as emerging and model-specific (the post names Opus 5.5 versus Opus 4.5).

### Claim 3: A CLAUDE.md should hold only what Claude cannot see from the code
- **Evidence**: A removal table (folder structure, "think hard", all caps, step-by-step procedures, months-old bug fixes, formatting a linter can check) each with a reason. `/doctor prompt-audit` proposes edits and should be re-run on each model change.
- **Confidence**: emerging
- **Quote**: "Your CLAUDE.md file should really only include the things that Claude cannot see from your code"
- **Our assessment**: Corroborates HumanLayer's lean-CLAUDE.md position and extends it with a per-model re-audit cadence. "Fixes for a mistake from months ago... probably a different model" is a novel pruning rule.

### Claim 4: A "never/always" in CLAUDE.md is still only a prompt; hard rules should become deny rules, hooks or CI
- **Evidence**: Argument by mechanism, plus a prompt that has Claude sort every hard rule into deny rule / hook / CI / needs judgment.
- **Confidence**: emerging
- **Quote**: "A never or always in your CLAUDE.md is still up to the model."
- **Our assessment**: Strongly aligned with the guide's determinism-over-prose stance. The provided triage prompt is a reusable artifact.

### Claim 5: Auto mode beat humans at catching planted dangerous commands in a published study
- **Evidence**: Anthropic study: 1,053 paid testers, one permission prompt swapped for a clearly dangerous command; ~14% of people caught it, auto mode blocked 89%. The author notes it does not measure real-world frequency.
- **Confidence**: emerging
- **Quote**: "Only about 14% of people caught it. Auto mode blocked 89% of those same commands"
- **Our assessment**: Vendor study, not read here (only cited). It supports the "approval fatigue" argument but is an adversarial-injection test. See the Simon Willison note for an external attack that contradicts security-boundary readings. The author hedges: "Auto mode lowers the risk, but doesn't remove it entirely."

### Claim 6: Old broad "allow" rules bypass the classifier, so audit them
- **Evidence**: Mechanism: `Bash(git push *)` also matches `git push --force`, so it runs without the classifier. Very broad rules (`Bash(*)`, `Bash(python*)`) are ignored by auto mode; specific ones still count. `autoMode.classifyAllShell` sends every shell command to the classifier.
- **Confidence**: settled (documented product behaviour)
- **Quote**: "A rule like Bash(git push *) also matches git push --force, so that usually just runs without the classifier ever seeing it."
- **Our assessment**: Concrete, actionable, and likely absent from older guide advice on "don't ask again" allowlists.

### Claim 7: autoMode is configured in plain language with four buckets, and `$defaults` must be kept
- **Evidence**: JSON config with `environment`, `allow`, `soft_deny`, `hard_deny`; lives in `~/.claude/settings.json`. Helpers: `/auto-mode-setup`, `claude auto-mode critique`, `claude auto-mode defaults`. It is not read from the repo and does not travel to cloud sessions.
- **Confidence**: settled (documented)
- **Quote**: "Make sure you keep \"$defaults\" in there if you want to keep Anthropic's default rules, because otherwise your list replaces them."
- **Our assessment**: Extends the three-slot classifier prompt described in the auto-mode engineering note (soft/hard deny split is new).

### Claim 8: Deny rules are checked before the classifier, and the test for needing one is reversibility
- **Evidence**: "if a tool call matches a deny rule, the classifier never even sees it." A conversational "don't push until I've seen it" is read from the transcript and can be lost in compaction. Decision rule: wrong code can be reverted, so leave it to the model; discarded uncommitted changes or a leaked key cannot.
- **Confidence**: settled
- **Quote**: "if Claude gets this wrong once, can you take it back?"
- **Our assessment**: A clean criterion for guardrails.md. Pair with Claim 9's limits.

### Claim 9: Bash deny rules match command text only and are easy to bypass
- **Evidence**: `Bash(git checkout -- *)` blocks `git checkout -- .` but not `git checkout .` or `sh -c 'git checkout -- .'`. A Read rule covers `cat`/`head`/`sed` only when they name the file; `grep -r`, scripts, `cat .env*`, `source .env` can get past. `Read(/.env)` only covers the root. Rules only apply when Claude is started from the repo root. Installed mods can approve calls, in some setups ahead of a deny rule.
- **Confidence**: settled (documented limits)
- **Quote**: "A Bash rule only looks at the text of the command."
- **Our assessment**: Important honesty about deny-rule limits; justifies the sandbox layer. Note the article's own recommended deny list contains exactly the bypassable `git checkout -- *` pattern, which it then flags.

### Claim 10: Deny rules cannot see what a dependency does at runtime; the OS sandbox can, but it is "not a security boundary"
- **Evidence**: A malicious `node_modules` script reading `.env` and POSTing it passes both classifier and deny rules because the command is just `npm test`. A table compares behaviour with and without sandbox. Recommended settings: `enabled`, `autoAllowBashIfSandboxed:false`, `allowUnsandboxedCommands:false`, `failIfUnavailable:true`, `credentials.envVars` deny entries. Gaps: shell-exported tokens still readable until listed; sandbox does not cover Claude's file tools, MCP servers or hooks; a repo's own `.claude/settings.json` can loosen or disable it; SSH git breaks inside it; Linux/WSL2 need bubblewrap and socat; native Windows has none.
- **Confidence**: emerging
- **Quote**: "The sandbox is good at catching mistakes, but it isn't a security boundary"
- **Our assessment**: Corroborates the sandbox mitigation in the Simon Willison note, with config. The "check a cloned repo's settings before starting Claude" warning is a notable supply-chain point.

### Claim 11: Cloud sessions are the strongest isolation for long unattended runs, with four environment settings
- **Evidence**: Fresh repo copy, survives a closed laptop, no local `.env` or SSH keys, GitHub token added after the request leaves the machine. Settings table: network access (None/Limited/Full, Limited default), setup script (cached if under ~five minutes), environment variables (Claude can read, so no real secrets), network secrets (key added after the request leaves, Claude never sees it). Mitigations for what leaves: smallest-scope keys, protected default branch, uncheck "Allow package managers" for private code because "anyone can upload to some of the hosts on the default list". Caveats: plan requirements; not available with API key, cloud providers, ZDR or customer-managed keys; `~/.claude/settings.json` (and so autoMode) does not come along.
- **Confidence**: emerging
- **Quote**: "That's a cloud session, which lets you run Claude on its own machine with a fresh copy of your repo."
- **Our assessment**: Extends the cloud-sessions field-guide note (proxy-held credential, per-task VM) with the network-secrets model and the package-host exfiltration caveat, which look new.

### Claim 12: Write acceptance tests first, review them, and protect them with an Edit deny rule
- **Evidence**: Prompt template for writing tests before code; recommended types are end-to-end, property and differential tests. Deny `Edit(/tests/acceptance/**)`, but remove the rule and run `git diff` on that folder before merging, because sandbox settings do not travel to cloud sessions.
- **Confidence**: emerging
- **Quote**: "unit tests can all pass while the feature is broken"
- **Our assessment**: Matches the verification note's test taxonomy (Claims 4-6 there). New detail is the deny-rule-to-protect-tests and the "same prompt, three reasonable but different migrations" motivating example.

### Claim 13: Run checks in a Stop hook; exit 2 (not 1) sends Claude back, and give up after three tries
- **Evidence**: Exit-code table: 0 lets Claude stop, 2 reads stderr and retries, 1 or anything else is treated as a broken hook and Claude just finishes. Hook runs only when `CLAUDE_CODE_REMOTE=true` because hooks run outside the sandbox. A hook is cancelled after ten minutes. Final prompt version caps at three retries via `/tmp/check.tries`. Gotcha: "no such file" on stderr with empty stdout makes Claude Code think the script is missing, so keep the final echo. Failing code can still pass the retry cap, so re-run checks before merge.
- **Confidence**: settled (documented behaviour)
- **Quote**: "When a test fails it's common that it exits with 1, but since Claude Code treats that as a broken hook, Claude would just finish."
- **Our assessment**: High-value, specific failure mode. The three-try cap matches the verification note's "after three rounds Claude stops" claim.

### Claim 14: Run the same CI on every PR and protect the files that decide what passes with CODEOWNERS plus branch rules
- **Evidence**: CODEOWNERS listing `.github/`, `.claude/`, `scripts/check.sh`, `tests/acceptance/`, `package.json`, `tsconfig.json`. Caveats: only effective if branch rules require code-owner review; require the CI job by name, pinned to GitHub Actions; a skipped job counts as passed so no conditions; apply to admins; remove yourself from bypass; deploy keys go in a GitHub environment limited to the default branch; private repos need a paid plan.
- **Confidence**: emerging
- **Quote**: "A skipped job also counts as passed, so you don't want it behind a condition."
- **Our assessment**: Concrete hardening of the "agent edits its own tests" risk. The skipped-job gotcha is easy to miss.

### Claim 15: Have a fresh-context Claude review every PR first; split find / fix / decide across different parties
- **Evidence**: Table of reviewer stages; `REVIEW.md` template (define failure, require file+line evidence, skip CI-covered items, nits are Nit, "Report five of those at most"). Anecdote: one Anthropic PR went through more than fifty review-and-fix rounds overnight without the nit cap. Human review tiering by risk (none / one / two), with risky paths listed in CODEOWNERS so authors cannot self-select. Claude Ship components: Code Review, PR Steward (beta, designed not to approve/merge), Claude Approvals (beta, start in observe mode). Code Review reads the merged `REVIEW.md`; the GitHub Action does not.
- **Confidence**: emerging
- **Quote**: "ideally you don't want the agent that wrote the code to review or approve its own work."
- **Our assessment**: Corroborates the code-review and 45-days notes; adds the fifty-round anecdote as evidence for round caps. Single-vendor anecdote.

### Claim 16: A coordinator session can start and track threads, but threads do not load the repo's deny rules or hooks
- **Evidence**: Comparison table (local / cloud session / Project thread): deny rules and hooks apply in the first two, not in Project threads; CLAUDE.md applies everywhere; CI everywhere. Project instructions should say what done means and what is off limits; ask for proposed threads before launch; "Run three at a time at most, and not two that touch the same files" (a request, not a setting). Threads default to Opus and burn usage quickly. Cloud threads can use all account connectors.
- **Confidence**: emerging (Projects is beta)
- **Quote**: "Cloud threads don't read the .claude/settings.json in your repo"
- **Our assessment**: A significant gap in the multi-agent safety story: orchestrated work loses the repo-level guardrails the rest of the article builds, so CI becomes the only enforced layer.

## Concrete Artifacts

Attributed to Lydia Hallie, "Rethinking Claude Code best practices" (claude.dev, 2026-12-16).

```json
// ~/.claude/settings.json -- auto mode trust config
{
  "autoMode": {
    "environment": ["$defaults", "Source control: the acme org on GitHub and every repo under it"],
    "allow": ["$defaults", "Deploying acme/web to staging is fine, it resets nightly"],
    "soft_deny": ["$defaults", "Deploying acme/web to production needs an explicit request"],
    "hard_deny": ["$defaults", "Never send our code to third-party review services"]
  }
}
```

```json
// .claude/settings.json (repo root) -- irreversible actions
{
  "permissions": {
    "deny": [
      "Read(/.env)", "Read(/.env.local)",
      "Bash(git * --hard*)", "Bash(git checkout -- *)", "Bash(git stash drop *)",
      "Bash(git clean *)", "Bash(git restore *)",
      "Bash(gh pr merge *)", "Bash(gh api *merge*)"
    ]
  }
}
```

```json
// ~/.claude/settings.json -- recommended sandbox
{
  "sandbox": {
    "enabled": true,
    "autoAllowBashIfSandboxed": false,
    "allowUnsandboxedCommands": false,
    "failIfUnavailable": true,
    "credentials": { "envVars": [{ "name": "YOUR_TOKEN_NAME", "mode": "deny" }] }
  }
}
```

```json
// .claude/settings.json -- Stop hook registration
{ "hooks": { "Stop": [{ "hooks": [{ "type": "command", "command": "bash",
  "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/on-stop.sh"] }] }] } }
```

```bash
#!/bin/bash
# .claude/hooks/on-stop.sh  (article's short version)
# Only do this in a cloud session
[ "$CLAUDE_CODE_REMOTE" = "true" ] || exit 0
cd "$CLAUDE_PROJECT_DIR" || exit 2

# Your checks pass, so Claude can stop
bash scripts/check.sh >&2 && exit 0

# They don't, so send Claude back
echo "Checks failed"
exit 2
```

```
# .github/CODEOWNERS (article)
/.github/ @your-org/your-team
/.claude/ @your-org/your-team
/scripts/check.sh @your-org/your-team
/tests/acceptance/ @your-org/your-team
/package.json @your-org/your-team
/tsconfig.json @your-org/your-team
```

```markdown
# Review instructions
Failure in this repo means [the worst thing a bug can cause here...]. That's always Important.
- A claim about behavior needs a file and a line as evidence.
- If a bug is part of a pattern, say so, so every case gets fixed.
- When [this part] changes, check [what broke there last time].
- Skip lockfiles, generated code, and anything CI already checks.
- Style and naming are a Nit. Report five of those at most.
```

Other artifacts in the article: a command to list ignored files holding secrets (`git ls-files --others --ignored --exclude-standard --directory`); `claude --cloud "..."`; a sandbox smoke test (`touch ../hello.txt` should fail); an example cloud environment (Limited network, setup script, test `DATABASE_URL`, network secret); about eight copy-paste prompts (rule triage, deny-rule proposal, cloud env setup, acceptance tests, verify skill, check.sh, CI+CODEOWNERS, bug-pattern mining over the last 50 PRs); and a long final "set up this repo" prompt.

## Cross-References

- **Corroborates**: `blog-claude-dev-claude-code-team-thinks-about-verification.md` (Claim 7 verify skill; Claim 8 stop after three rounds; Claim 12 changes must not modify the checks judging them, matching the CODEOWNERS and Edit-deny advice; Claims 4-6 test types). `blog-claude-dev-claude-code-team-code-review.md` (Claim 3 pre-PR fresh-context review; Claim 4 REVIEW.md; Claim 7 human tier set by risk, not the author; Claim 10 round cap). `blog-claude-dev-claude-code-in-the-cloud.md` (Claim 9 token never enters the VM; Claim 12 personal `~/.claude` config does not travel; Claim 5 give a session a way to check its work). `blog-claude-dev-hegazy-prs-doubled-every-45-days.md` (Claim 12 PR Steward cannot approve or merge). `blog-claude-dev-osmani-getting-the-most-out-of-opus-55.md` (Claim 2 remove "think carefully" lines; Claim 6 keep guardrails for destructive actions). `blog-humanlayer-writing-a-good-claude-md.md` (Claim 10 do not use LLMs as linters; Claims 6-7 keep CLAUDE.md lean).
- **Contradicts**: No filed contradiction. Two tensions, both context-dependent rather than direct: (a) `blog-claude-dev-osmani-getting-the-most-out-of-opus-55.md` Claim 5 advises stating in CLAUDE.md when to keep going and when to stop, while this article says to cut procedural and reminder text from CLAUDE.md, keeping it to what cannot be seen from code; they can be reconciled via the done-condition living in the prompt/Stop hook. (b) `blog-simonwillison-breaking-auto-mode.md` (Claims 1, 10) reports 60-80% attack success against Opus 5 auto mode and Anthropic recasting it as a convenience feature, while this article cites an 89% block rate on planted commands; the article's own caveat and sandbox/deny layering is consistent with Willison's mitigation (Claim 11), so no C-NNN issue was filed.
- **Extends**: `blog-anthropic-claude-code-auto-mode.md` (Claim 4 three-slot classifier customization is now four buckets with soft_deny/hard_deny and `$defaults`; Claim 10 not a replacement for review).
- **Novel**: Claims that emphatic CLAUDE.md wording can hurt newer models and `/doctor prompt-audit`; deny rules evaluated before the classifier and the broad-allow-rule bypass; Bash-deny-rule bypass examples; the sandbox credential/`failIfUnavailable` settings; the Stop-hook exit-code table (1 means broken hook); network secrets in cloud environments; CODEOWNERS plus "skipped job counts as passed"; Project threads not loading repo deny rules or hooks.

## Guide Impact

- **guardrails.md**: Add the reversibility test for what needs a deny rule (Claim 8), the classifier-ordering fact, and the bypass limits of Bash rules (Claim 9). Add the broad-allow-rule audit (Claim 6) and the four-bucket autoMode config (Claim 7). Layer: deny rules, then sandbox, then cloud session.
- **security.md**: Add the sandbox settings block and its stated limits (Claim 10), the warning to inspect a cloned repo's `.claude/settings.json` before starting Claude, and cloud network-secret/package-host exfiltration caveats (Claim 11).
- **verification.md**: Add the Stop-hook exit-code semantics and three-try cap (Claim 13), Edit-deny protection of acceptance tests (Claim 12), and the CODEOWNERS/required-job gotchas (Claim 14).
- **context.md**: Add the "only what Claude cannot see from the code" pruning table and per-model `/doctor prompt-audit` re-run (Claims 2-3), and the "turn hard rules into deny/hook/CI" principle (Claim 4).
- **multi-agent.md**: Note that coordinator threads do not load repo deny rules or hooks, so CI is the only enforced layer (Claim 16).
- **no-longer-recommended.md**: Move emphatic IMPORTANT/NEVER CLAUDE.md wording, "think hard" lines, and "Yes, don't ask again" allow rules here, flagged as model-version-specific (Claims 2, 3, 6).

## Extraction Notes

- Full article read via a direct HTML fetch and text conversion (the fetch tool's summary was not used for quotes). All quotes were checked against that text, with spacing artifacts from HTML conversion (italic/bold/inline-code spans leave stray spaces before punctuation; those were normalized to the rendered page text).
- Linked sub-pages (auto mode classifier deep dive, August auto-mode study, docs pages, Addy Osmani's test-types post) were not followed; the 89%/14% study figures are second-hand.
- Video demos in the page are not captured; the "IMPORTANT hurts" claim rests on a described demo only.
- Related claude.dev posts listed at the bottom (PRs doubled, Unhobbling, verification) are already in the corpus.
