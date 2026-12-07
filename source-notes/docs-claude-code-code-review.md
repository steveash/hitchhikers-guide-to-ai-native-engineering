---
source_url: https://code.claude.com/docs/en/code-review
source_type: docs
title: "Claude Code docs: Code Review (managed review service)"
author: Anthropic (Claude Code documentation)
date_published: unknown
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: emerging
issue: "#5204"
---

# Claude Code docs: Code Review (managed review service)

> Vendor documentation of Claude's managed GitHub PR review (four-stage find/verify/rank/post pipeline, Quick/Standard/Deep levels, base-branch-only REVIEW.md, read-only non-executing reviewer) and how its result feeds a Claude Approvals policy file; mechanism detail only, no outcome metrics.

## Source Context

- **Type**: docs (first-party vendor documentation; overview page of a multi-page set)
- **Author credibility**: Anthropic documenting its own product. Authoritative on what the product does; silent on how well it works. No benchmarks, recall/precision, or cost figures appear on this page.
- **Scope**: Covers the pipeline, review levels, access/trust boundary, availability limits, and a comparison of review options. Setup, costs, severity levels, and troubleshooting live on sub-pages. Read in addition: the Claude Approvals overview (`/docs/en/approvals.md`) and Customize Code Review (`/docs/en/code-review-customize.md`). Other sub-pages (setup, costs, pull-requests, policy reference, classifiers) were not read.

## Extracted Claims

### Claim 1: A review runs as four stages: Find, Verify, Rank, Post
- **Evidence**: Product description with a pipeline diagram; no measurements of the verification step's effect.
- **Confidence**: settled (as a description of the product); effectiveness unmeasured
- **Quote**: "**Verify**: a verification step checks the candidate findings against the code and filters out false positives."
- **Our assessment**: Same find-then-verify shape as the Claude Code team's voting design (see cross-references), now documented as the shipped product. Precision gain is asserted, not shown.

### Claim 2: A review by itself neither approves nor blocks a PR; its result counts only where a Claude Approvals policy uses it
- **Evidence**: Statement in the overview; the Approvals page shows the mechanism (Claim 3).
- **Confidence**: settled
- **Quote**: "By itself, a review doesn't approve or block the pull request. Its result counts toward approvals in a repository whose [Claude Approvals](https://code.claude.com/docs/en/approvals.md) policy file uses it."
- **Our assessment**: Important separation: review is advisory evidence; gating is a separate policy layer. Matches the "agent findings never approve" stance elsewhere in the corpus.

### Claim 3: Approvals is a separate PR check driven by `.claude/approvals.yml` that sets per-path human seat counts and whether Claude may approve
- **Evidence**: Example policy and field explanations on the Approvals page. Beta, Team/Enterprise, github.com only.
- **Confidence**: emerging (public beta)
- **Quote**: "To evaluate a pull request, Approvals reads the policy, finds the rules that apply, and counts approvals:"
- **Our assessment**: Gives the exact config name and keys. Rules can be conditioned on PR facts (lines changed, author, target branch) and on classifier answers (e.g. risk). A condition "can't read CI results", so CI must remain its own required check. The diagram text says the strictest applicable rule wins.

### Claim 4: Risk-tiered approval is the stated use: more people on risky paths, fewer on routine ones once Code Review passes
- **Evidence**: Worked example in the Approvals page.
- **Confidence**: emerging
- **Quote**: "For example, you can require two people for billing code, and one person for test fixtures once [Code Review](https://code.claude.com/docs/en/code-review.md) passes."
- **Our assessment**: A productized version of blast-radius tiering. Claim 5 lists how the tiers can be bypassed.

### Claim 5: Several configurations let a PR merge with no human review, and the docs enumerate them
- **Evidence**: "Merges without human review" list: check left optional (must be a required GitHub check and enforced), `seats: 1` (author can satisfy alone) or `seats: 0`, GitHub branch rules counting Claude's approving review, and `claude: approves` on a rule.
- **Confidence**: settled (vendor-stated)
- **Quote**: "With `seats: 0`, a pull request can merge without any human review, whether a person or a bot wrote it."
- **Our assessment**: Valuable honesty about footguns. Mitigation is an unconditional `claude: comments` rule in an enforced root policy with `nested: inherit`, or letting Claude approve only when Code Review passes.

### Claim 6: Automatic Code Reviews can silently stop under a policy unless a rule names `claude/code_review`
- **Evidence**: "Keep automatic Code Reviews" section; example policy uses `advisory: [claude/code_review]`. Applies in observe mode too.
- **Confidence**: settled (vendor-stated)
- **Quote**: "Automatic reviews normally stop on a pull request whose changed files are each under a directory with a policy file, unless a rule for those files names the `claude/code_review` classifier."
- **Our assessment**: A non-obvious interaction; adopting Approvals can turn reviews off for covered paths without any visible error.

### Claim 7: Review levels (Quick / Standard / Deep) trade thoroughness against cost; Standard is default; set org-wide with per-repo override
- **Evidence**: Three-level list. No dollar or token figures on this page.
- **Confidence**: settled (as description)
- **Quote**: "**Standard**: balanced depth, speed, and cost. The default level."
- **Our assessment**: The docs suggest Quick for a routine codebase and Deep for a critical one, i.e. risk-tiering review effort per repo. Models are chosen by the service; admins cannot pick one.

### Claim 8: The reviewer is read-only and does not build or run code; it runs on Anthropic infrastructure only
- **Evidence**: "What a review can access" section.
- **Confidence**: settled
- **Quote**: "a review works from reading the diff and the surrounding code, without building or running your code."
- **Our assessment**: Defines a hard limit: findings are static-analysis-by-LLM, so behavior bugs needing execution must be covered by CI. Reviews do not run in self-hosted environments. Not available under ZDR, HIPAA, or CMEK.

### Claim 9: Review instructions come only from the base/default branch, never from the PR's own changes; honoring them depends on branch protection
- **Evidence**: Trust-boundary statements on overview and customize pages; protection table (classic rule or ruleset on default branch; ruleset only elsewhere). On a protected default branch, lowering severity, excluding paths, and nit caps from root `REVIEW.md` are honored.
- **Confidence**: settled
- **Quote**: "Code Review reads `REVIEW.md` from the pull request's base branch or from the default branch, never from the pull request's own changes."
- **Our assessment**: Prevents a PR from editing its own reviewer's rules. The table has a fail-closed row: if protection cannot be confirmed, no `REVIEW.md` is read.

### Claim 10: REVIEW.md and CLAUDE.md differ in scope, and the managed service and local `/code-review` read different files
- **Evidence**: Customize page note; REVIEW.md supports `@file` includes (max eight files, 150,000 bytes combined), skill includes (`.claude/skills/<folder>/SKILL.md`, 30,000 bytes), and subdirectory REVIEW.md on protected branches.
- **Confidence**: settled
- **Quote**: "The `/code-review` command, which you run inside a Claude Code session on your own machine, reads your `CLAUDE.md` files and not `REVIEW.md`."
- **Our assessment**: Practical rule: shared guidance in CLAUDE.md, PR-review-only rules in REVIEW.md. Exclusions and nit caps must not live in an included skill; the service ignores skill text as grounds for either.

### Claim 11: The vendor states the reviewer may miss bugs; a clean review is not a safety signal
- **Evidence**: Note box on overview.
- **Confidence**: settled
- **Quote**: "A review with no findings doesn't mean your code is error-free or secure."
- **Our assessment**: No miss-rate is given. Supports pairing review with CI and human tiers rather than treating a clean check as approval.

## Concrete Artifacts

Example policy (source: Claude Approvals page, "Example policy"):

```yaml
# .claude/approvals.yml
version: 1
mode: observe
rules:
  - purpose: "A change takes two people, and Claude doesn't approve."
    paths: ["**"]
    verdict: { claude: comments, seats: 2 }
    advisory: [claude/code_review]
```

Example REVIEW.md (source: Customize Code Review page):

```markdown
# Review instructions

## What Important means here

Reserve Important for findings that would break behavior, leak data,
or block a rollback: incorrect logic, unscoped database queries, PII
in logs or error messages, and migrations that aren't backward
compatible. Style, naming, and refactoring suggestions are Nit at
most.

## Cap the nits

Report at most five Nits per review.

## Do not report

- Anything CI already enforces: lint, formatting, type errors
- Generated files under `src/gen/` and any `*.lock` file
- Test-only code that intentionally violates production rules

## Always check

- New API routes have an integration test
- Log lines don't include email addresses, user IDs, or request bodies
- Database queries are scoped to the caller's tenant
```

Review-options comparison (source: overview, "Compare ways to get a review"): Code Review (managed, Anthropic infra, Team/Enterprise + GitHub); `/code-review` (your session, any plan); Ultrareview (cloud sandbox, claude.ai sign-in); Claude in your own CI via GitHub Actions/GitLab CI; your own reviewer as subagent or skill.

PR artifacts: inline comments, summary in review body, check run named "Claude Code Review"; Approvals check named "Claude Approvals" with titles like "Waiting on human review from any person (1/2)" and an "(observe mode)" prefix when not enforced. Comment command: `@claude review` (write access required).

## Cross-References

- **Corroborates**:
  - `blog-claude-dev-claude-code-team-code-review.md` Claim 5 (parallel finders plus verification before posting) and Claim 4 (REVIEW.md configures the reviewer, nit cap, skip paths, evidence requirement; the docs' "require evidence" example matches).
  - `blog-claude-dev-claude-code-team-code-review.md` Claim 7 (risk-tiered human approval set by classifier) and Claim 8 (an agent's approval never counts as a person's): Approvals supplies a classifier-conditioned rule and `claude: comments` as the config form.
  - `blog-anthropic-ai-native-sdlc-playbook.md` Claim 13 (REVIEW.md policy; findings never approve or block alone).
- **Contradicts**: None. Tension to note, not filed: `blog-claude-dev-claude-code-team-code-review.md` Claim 6 says open findings block merge; this page says a review "by itself" doesn't block. Reconcilable since blocking is delivered by Approvals/branch rules, but the blog does not say which mechanism it uses.
- **Extends**: `blog-claude-dev-claude-code-team-code-review.md` (practice) with the shipped product's exact config surface, branch-protection trust rules, and bypass list.
- **Novel**: `.claude/approvals.yml` keys; the `claude/code_review` advisory interaction; base-branch-only REVIEW.md with a protection table; the enumerated no-human-review merge paths; static-only reviewer limitation; ZDR/HIPAA/CMEK exclusions.

## Guide Impact

- **`guide/verification.md` ("Tier human review by blast radius")**: Add the managed-product implementation: a policy file sets seats per path and conditions on PR facts or a risk classifier, with review as input. Cite Claims 3-5. Add the warning that `seats: 0/1`, optional checks, and GitHub rules counting Claude's approval each remove human review.
- **`guide/verification.md` ("Code Review When AI Wrote It")**: State that the managed reviewer is read-only and does not execute code (Claim 8), so CI must stay a separate required check (Claim 3), and that a clean review is not evidence of correctness (Claim 11).
- **Ch02 / instruction files**: Add that REVIEW.md is read only from the protected base/default branch and that CLAUDE.md vs REVIEW.md are read by different tools (Claims 9-10).
- **ref-claude-code**: Add Code Review levels, `@claude review`, the "Claude Code Review" check, and Approvals as a reference entry. Mark Approvals as public beta.

## Extraction Notes

- Fetched the overview page in full, plus the Approvals overview and Customize Code Review pages. Not read: setup, costs, pull-requests (severity levels), troubleshooting, approvals-policy, approvals-classifiers, github-rules.
- Page has no publication date; `date_published` left unknown. Docs change; re-check periodically.
- No dollar or token figures appear on the pages read; none are stated here. "Strictest rule wins" is from the Approvals diagram alt text.
- Fetched via a summarizing fetch tool; quotes were taken from returned page text.
