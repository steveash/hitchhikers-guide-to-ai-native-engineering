---
source_url: https://github.github.com/gh-aw/blog/2026-12-05-release-notes-v1-4-8/
source_type: blog-post
title: "GitHub Agentic Workflows v1.4.8 (release notes)"
author: GitHub Agentic Workflows team (gh-aw); byline "Copilot"
date_published: 2026-12-05
date_extracted: 2026-12-09
last_checked: 2026-12-09
status: current
confidence_overall: emerging
issue: "#5482"
---

# GitHub Agentic Workflows v1.4.8 (release notes)

> First-party release notes (v1.2.2 to v1.4.8) that graduate A/B experiments, ledgers and steering out of experimental, add an "observe before opting in" mode for adaptive model routing, and add fail-closed safe-output authorization plus delivery/adoption reporting.

## Source Context

- **Type**: blog-post (release notes)
- **Author credibility**: Official gh-aw blog (GitHub Next and Microsoft Research). First-party product documentation, so accurate about what the tool does. It has no independent evidence about whether the patterns work in practice; the routing "simulated runs" are explicitly "not a benchmark".
- **Scope**: Covers the stable-to-stable range Nov 10 to Dec 5, 2026 (1,440 commits). Ten feature sections plus firewall/gateway default changes. It does not give production metrics. Linked reference pages were not followed; this note records only the release notes.

## Extracted Claims

### Claim 1: Standard A/B experiments are promoted from experimental to the reference, now with native cost (AIC) and success-rate metrics and guardrails
- **Evidence**: Example frontmatter with `metric: aic`, a `success_rate >= 0.95` guardrail and `min_samples: 25`. Analysis is done with `gh aw experiments analyze issue-triage`.
- **Confidence**: emerging
- **Quote**: "Standard A/B experiments moved from the experimental docs into the reference. They already compiled without an experimental warning; the promotion changes their documented status."
- **Our assessment**: A status change, not a new capability. It does show the team treats variant comparison as a stable pattern. Cost is measured in AIC, which is consistent with the ET-to-AIC supersession (see Cross-References).

### Claim 2: Insufficient evidence should not be read as a win; run success is not output quality
- **Evidence**: Docs guidance attached to the experiment analysis. The tool recommends a decision but does not rewrite the workflow.
- **Confidence**: emerging
- **Quote**: "If there isn’t enough usable evidence, keep collecting rather than treating the lower average as a win."
- **Our assessment**: Sound evaluation discipline. The related line "A successful run isn’t necessarily a useful summary: use an eval or grader to measure quality." pairs cost metrics with a quality check.

### Claim 3: Overlapping experiments can hold a recommendation, so start with one change at low run volume
- **Evidence**: New coverage checks for overlapping experiments; the recommendation is held when combinations lack observations.
- **Confidence**: emerging
- **Quote**: "New coverage checks for overlapping experiments can hold a recommendation when combinations lack observations, so start with one change if you don’t have much run volume."
- **Our assessment**: Practical interaction-effects caution. The guide's experiments material only says to run one experiment at a time implicitly.

### Claim 4: Adaptive model routing ships with an observe mode that records what live learning would choose without changing the model that runs
- **Evidence**: Config `model: router` plus `model-routing: learning: observe`. Inspect with `gh aw routing status WORKFLOW`. Marked Experimental.
- **Confidence**: emerging
- **Quote**: "Observe mode records what live learning would have chosen but keeps ordinary routing in charge."
- **Our assessment**: A shadow-mode rollout for a self-adjusting component. This is the "run in observe mode before opting in" pattern from the triage. It is transferable to any adaptive-selection system.

### Claim 5: A mechanically successful run can still count against a model; the success criteria must separate useful work from a green run
- **Evidence**: An LLM "routing judge" gives quality verdicts. Live mode tests alternatives within exposure limits and holds the best-known model if all alternatives fail.
- **Confidence**: emerging
- **Quote**: "A run can pass mechanically and still count against a model if the routing judge finds that the agent didn’t do the work."
- **Our assessment**: Uses an LLM judge as the feedback signal. The judge's reliability is not evidenced here, so treat the loop as unvalidated.

### Claim 6: Eligible Copilot workflows now route with a cost goal by default
- **Evidence**: Behavior change; opt out with `model-routing: false` or pin a model.
- **Confidence**: settled (as a statement of the product's behavior)
- **Quote**: "Eligible workflows on GitHub Copilot inference that don’t specify a model or routing now route with a cost goal by default."
- **Our assessment**: A default flip affects reproducibility. Workflows that did not pin a model may change models on upgrade. Check routed model in `gh aw audit`.

### Claim 7: `safe-outputs.steer` is stable and gives mid-run human feedback through an issue comment, not an interrupt or a permission grant
- **Evidence**: Activation opens an issue before the agent starts; the injected prompt tells the agent to read it before finalizing. In CLI mode only owner, member and collaborator comments are eligible.
- **Confidence**: emerging
- **Quote**: "A comment isn’t an interrupt or a new grant of permissions: the agent has to read it, and its existing safe-output rules still apply."
- **Our assessment**: Steering is advisory and polled at agent discretion, with author-association filtering as the injection guard. Neither effectiveness nor compliance rate is reported.

### Claim 8: Ledger state is append-only with a disposable projection, and agent writes are only requests until a trusted job validates and pushes them
- **Evidence**: Append-only JSONL on `ledgers/findings`, replayed into read-only SQLite; updates via typed `ledger_append` safe output; `push_ledger_changes` validates against the schema.
- **Confidence**: emerging
- **Quote**: "A queued update isn’t durable and won’t appear in the current run’s projection."
- **Our assessment**: The promotion only removes the warning ("The promotion changed the warning, not storage or isolation"). This confirms the design in the ledger specification note.

### Claim 9: Safe outputs now fail closed when authorization cannot be established, and the candidate revision can be checked against a protected baseline before rollout
- **Evidence**: `gh aw validate --authorization-policy` reads Git objects at the candidate commit and fingerprints candidate and recomputed locks to catch stale locks. Defaults narrowed: `merge-pull-request` blocks PRs that change protected files, and `pull_request_target` admits only same-repository PRs.
- **Confidence**: emerging
- **Quote**: "Safe outputs now fail closed when authorization can’t be established."
- **Our assessment**: Policy changes are checked on the exact commit and not on what the PR submitter says. Verified against the documentation only.

### Claim 10: Automated review of cautioned PRs can request changes from a reviewer identity separate from the PR author, with no fallback to the author's credentials
- **Evidence**: `safe-outputs.create-pull-request.review` takes exactly one of `github-token` or `github-app`. Auto-merge stays disabled for caution PRs.
- **Confidence**: emerging
- **Quote**: "A different token minted for the same App is still the same identity."
- **Our assessment**: Separation-of-duties for agent PRs. Note that "separate identity" is defined by principal, not by token.

### Claim 11: Delivery and adoption are different evidence: a green run does not show that a PR was opened or accepted
- **Evidence**: `gh aw logs --delivery` and `--adoption`. Automation merges are recorded as automation decisions rather than human approvals. A fallback issue does not count as a delivered PR.
- **Confidence**: emerging
- **Quote**: "A green run doesn’t tell you whether the agent opened a PR, or whether anyone accepted it."
- **Our assessment**: Corroborates the delivery/adoption reference. The additional point here is the flag-rename migration (`--outcomes` to `--adoption`).

### Claim 12: Lifecycle observations are not attributable value; a merged PR alone does not show time was saved
- **Evidence**: `gh aw value WORKFLOW` is read-only and reports retained observations; coverage must be checked before interpreting a total.
- **Confidence**: emerging
- **Quote**: "For example, a merged PR alone doesn’t establish that a workflow saved time."
- **Our assessment**: Supports "measure before claiming value". Adoption is explicitly "not a measure of the value attributable to the workflow".

### Claim 13: Graders expand to 10 default built-ins, 15 new opt-in session graders and 25 existing opt-in graders; custom graders run in a restricted job
- **Evidence**: Counts as given; the old `graders.operational-value.run` becomes `graders.operational-value.script` returning an ordered array of metrics (first is primary).
- **Confidence**: emerging
- **Quote**: "Ten fast built-in graders are enabled by default."
- **Our assessment**: Counts only, with no accuracy data on any grader. Still Experimental.

### Claim 14: Provider-hosted web tools are off by default and run outside the sandbox, so they need a separate domain and use-count policy
- **Evidence**: Example `network.hosted-web` with `allowed: [docs.github.com]` and `max-uses: 5`. Cursor and Kiro vendor hosts are removed from defaults.
- **Confidence**: settled (documented product behavior)
- **Quote**: "Unlike requests made from the sandbox, provider-hosted search and fetch run on provider infrastructure."
- **Our assessment**: Names a common blind spot: sandbox egress allowlists do not cover provider-side tools.

### Claim 15: Connectors use a declarative contract in which reads and writes are granted separately, and staging is validation, not an approval queue
- **Evidence**: Linear example with `tools.linear: [get-issue]` and `safe-outputs.linear-add-comment: max: 1` under `staged: true`. Entra workload identity is used for Azure, and the gateway exchanges tokens without passing them to the agent.
- **Confidence**: emerging
- **Quote**: "It isn’t an approval queue: to post a comment, a later authorized, non-staged run makes a new proposal with the configured writer credential."
- **Our assessment**: Read-by-default plus opt-in write effects is a least-privilege pattern. Experimental.

### Claim 16: Work-queue protocol v5 separates queue state from display, with no retries by default and a warning that retries require idempotent effects
- **Evidence**: Defaults are concurrency 1, a pending limit of 4,096 and one attempt. Version 4 ledgers fail with `unsupported_protocol` until reset. A Project board only displays task Issues; the ledger stays authoritative.
- **Confidence**: emerging
- **Quote**: "If you enable retries, make worker effects idempotent: effects are applied before the ledger records completion, so an interrupted attempt can repeat an effect."
- **Our assessment**: An at-least-once hazard stated plainly. Experimental.

## Concrete Artifacts

```yaml
# Source: v1.4.8 release notes, "Standard A/B experiments"
experiments:
  summary_style:
    variants: [detailed, concise]
    metric: aic
    guardrail_metrics:
      - name: success_rate
        threshold: ">=0.95"
    min_samples: 25
```

```yaml
# Source: v1.4.8 release notes, "Choose a model for each task (Experimental)"
model: router
model-routing:
  learning: observe
```

```yaml
# Source: v1.4.8 release notes, "Steering during a run"
permissions:
  contents: read
  issues: read
safe-outputs:
  steer: true
```

```yaml
# Source: v1.4.8 release notes, "Review a Linear comment without posting it"
tools:
  linear: [get-issue]
safe-outputs:
  staged: true
  linear-add-comment:
    max: 1
```

```yaml
# Source: v1.4.8 release notes, "Agent Workflow Firewall"
engine: claude
network:
  allowed: [defaults]
  hosted-web:
    allowed: [docs.github.com]
    max-uses: 5
```

```
# Source: v1.4.8 release notes, "See what happened after a run"
gh aw logs weekly-research --delivery --json
gh aw logs weekly-research --adoption --json
```

Component default versions (v1.2.2 to v1.4.8): Agent Workflow Firewall v0.29.11 to v0.29.23; MCP Gateway v0.5.6 to v0.5.17.

## Cross-References

- **Corroborates**: `docs-ghaw-delivery-adoption.md` Claim 1 (delivery and adoption are separate facts) and Claim 12 ("Survived once" is not "survived"; attributed value needs defined measurement). `docs-ghaw-repo-memory-ledger-specification.md` Claim 1 (append-only record log, disposable queryable database) and Claim 3 (duties split across jobs by privilege). `docs-ghaw-awf-reflect-reference.md` Claim 5 (`models_fetch_complete` race condition) and Claim 3 (do not call upstream directly). `blog-ghaw-weekly-2026-09-28.md` Claim 3 (`network.hosted-web` introduced), which is now default-off per the release notes. `blog-ghaw-ai-credits-migration.md` Claim 1 and Claim 2 (AIC is the primary spend metric), which this release uses as the experiment metric `aic`.
- **Contradicts**: None filed. This release uses AIC rather than ET as its cost metric, which matches the supersession direction expected for C-017 (#1118) and does not reopen it. The release says nothing about ET.
- **Extends**: `docs-ghaw-practices-experiments.md` Claim 9 (guardrail metrics) now with `metric: aic`, `success_rate` and `min_samples` plus `gh aw experiments analyze`. `docs-ghaw-graders.md` Claim 11 (grader metrics feed experiments) with new grader counts. `docs-ghaw-integrity-reference.md` (author-trust filtering) with the steer CLI-mode author-association filter. `docs-ghaw-deploy-work-queue.md` with protocol v5. `docs-ghaw-connector-specification.md` and `blog-ghaw-connectors-integration-point.md` with Jira/Linear/Azure DevOps connectors.
- **Novel**: Adaptive routing observe mode with LLM-judge quality verdicts; `safe-outputs.steer` stable semantics; fail-closed safe-output authorization with `gh aw validate --authorization-policy`; separate-identity PR reviewer; CycloneDX workflow SBOM and run OBOM; the `gh aw value` report.

## Guide Impact

- **ref-github-agentic-workflows**: Update the experiments status from Experimental to stable for Standard A/B; keep continual ramps as Experimental. Add the `outcome:*` to `adoption:*` rename. Add adaptive routing (Experimental) with observe mode. Note the default cost-goal routing change for unpinned Copilot workflows.
- **Evals chapter**: Cite Claims 1, 2, 11 and 12 for "success rate and cost are not quality; use a grader or eval; hold a recommendation until the sample is sufficient". Observe-mode shadow rollout (Claim 4) is a reusable pattern for adaptive systems.
- **Guardrails / security chapters**: Cite Claims 9, 10 and 14: fail-closed authorization, check the exact candidate commit, review identity separate from author, and provider-hosted tools outside the sandbox boundary. Claim 7 shows steering as advisory context and not a permission grant.
- **Cost measurement**: AIC as the experiment metric is another data point for C-017's `superseded` direction.

## Extraction Notes

- The page was fetched raw and read in full; quotes were copied from the extracted text. The page uses typographic apostrophes (’), which are preserved in the quotes.
- Linked reference pages (adaptive routing guide, authorization policy guide, etc.) were not followed; the release notes are the only source for these claims.
- The community contributor list (49 people, 87 issues) was skipped as non-substantive.
- Claims are the product's own description; no outcome data. Confidence is therefore "emerging" overall, even though individual behaviors are documented facts.
