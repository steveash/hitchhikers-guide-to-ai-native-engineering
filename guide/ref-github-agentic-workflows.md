# Tool Notes: GitHub Agentic Workflows

> **Tool notes.** This page holds version-specific facts about GitHub Agentic
> Workflows (gh-aw): frontmatter keys, CLI commands, telemetry attribute
> names and documented defaults. Each fact gives the date of its source; for
> a documentation page with no publication date, that is the date the page
> was read for the source note. Everything here is drawn from source notes
> and has not been re-checked against the gh-aw documentation on any later
> date unless the text says so. The sources name no gh-aw version except
> where stated.

On this page:

- **Across repositories:**
  [multi-repo topologies and tokens](#multi-repo-coordination-topologies),
  [distributing workflows](#distributing-harness-improvements-across-repos)
- **Before the agent runs:**
  [dispatcher gates](#dispatcher-gates-skipping-a-run-before-the-agent-starts),
  [sanitized input](#sanitized-input-stepssanitizedoutputstext),
  [security defaults and their limits](#security-defaults-and-their-limits)
- **Third-party services:** [connectors (experimental)](#connectors-experimental)
- **Factories:** [the linter factory and a community factory](#factory-mechanics)
- **Measurement and cost:**
  [outcome and cost telemetry](#outcome-and-cost-telemetry),
  [cost management](#cost-management),
  [model selection and routing](#model-selection-and-routing)

---

## Multi-Repo Coordination Topologies

From the MultiRepoOps pattern page, read 2026-05-03. Cross-repository work
rests on one parameter: "MultiRepoOps workflows use the `target-repo`
parameter on safe outputs to create issues, pull requests, and comments in
external repositories." "Without `target-repo`, these safe outputs operate
on the repository where the workflow is running."
[source: docs-ghaw-multi-repo-ops, Claims 1, 2] [emerging]

The page names three topologies:

| Topology | In the documentation's words | Fits |
|----------|------------------------------|------|
| Hub-and-spoke | "Each component workflow creates tracking issues in a central repo via `target-repo`" | Status from many components collected in one tracker |
| Upstream-to-downstream | "Main repo propagates changes using `create-pull-request` with `target-repo` per downstream" | Shared-library updates, patch rollouts |
| Org-wide broadcast | "Single workflow creates issues in many repos up to the configured `max` limit" | Announcements and policy notices |

[source: docs-ghaw-multi-repo-ops, Claims 4, 5, 6] [emerging]

The "Fits" column is ours. For a broadcast limited to three issue creations, a destination list of two repositories permits writes only within those two, subject to the token’s permissions. Set the action count and the destinations separately. [editorial]

A related sharing guide (read 2026-05-02) adds that a cross-repository
write must also list its targets: "Cross-repository operations require
appropriate GitHub token permissions and explicit `allowed-repos`
declarations."
[source: docs-ghaw-sharing-workflows, Claim 7] [emerging]

### Tokens for cross-repository access

- **The default token does not reach other repositories** (read
  2026-05-03). "When reading from repositories other than the workflow's
  repository, you must configure additional authentication. The default
  `GITHUB_TOKEN` only has access to the current repository."
  [source: docs-ghaw-multi-repo-ops, Claim 3] [emerging]
- **Three ways to add access.** "Use a PAT, GitHub App token, or the magic
  secret `GH_AW_GITHUB_MCP_SERVER_TOKEN`." The page does not explain how the
  magic secret is scoped or set up; it defers to a reference page that the
  source note did not read.
  [source: docs-ghaw-multi-repo-ops, Claim 9] [stale]
- **A GitHub App installation token is the documented preference over a
  PAT**, for "Per-job minting" and "Automatic revocation after job
  completion", along with finer-grained permissions and better attribution.
  [source: docs-ghaw-multi-repo-ops, Claim 8] [emerging]

The page does not say what a read against another repository returns when
only the default token is present. The source note's reading is that the
agent gets empty or unauthorized results and may carry on as if the other
repositories had nothing in them. Nobody has tested that for this guide.
Until someone does, have any workflow that reads several repositories check
that it can see one known item in each before it trusts an empty result.
[editorial]

### PAT scope: the example page and the pattern page disagree

Two gh-aw documentation pages give different scopes for the same kind of
token.

- The feature-sync gallery page (read 2026-08-29): "Create a PAT with
  `repo`, `contents: write`, and `pull-requests: write` permissions, then
  store it as a repository secret". It draws no line between the source and
  the target repository.
  [source: docs-ghaw-multi-repo-feature-sync, Claim 8] [settled]
- The MultiRepoOps pattern page (read 2026-05-03): "If you only need to read
  from one repo and write to another, scope your PAT to have read access on
  the source and write access only on target repositories."
  [source: docs-ghaw-multi-repo-ops, Claim 7] [emerging]

Neither page refers to the other, and the corpus does not show which is
newer guidance; the dates above are when each was read. Take the working
YAML from the example page and the token scope from the pattern page.
[editorial]

**Rule**: Split a cross-repository PAT by direction: read on the source,
write only on the targets. Treat a single broad `repo` scope in an example
as a getting-started shortcut.
[source: docs-ghaw-multi-repo-ops, Claim 7; docs-ghaw-multi-repo-feature-sync, Claim 8] [emerging]

---

## Distributing Harness Improvements Across Repos

How to decide what a team standardizes is in
[Teams](teams.md#standardize-the-harness-not-the-client). This section
records how gh-aw packages a workflow for other repositories. Everything is
from the "Sharing Workflows" guide, read 2026-05-02. The note grades most
of it emerging because the guide flags the CLI as subject to change.

| Step | Command or key | What the guide says |
|------|----------------|---------------------|
| Install | `gh aw add acme-org/agentic-workflows/ci-doctor@v1.2.0` | "The installation automatically records origin and version information in the workflow's frontmatter via a `source:` field." `gh aw add-wizard` is the interactive form. |
| Update | `gh aw update ci-doctor`, or `gh aw update` for all | "Updates use 3-way merge by default to preserve local modifications." `--no-merge` replaces the local copy; `--major` allows a move past the tracked major version. |
| Restrict | `private: true` in frontmatter | "`private: true` in frontmatter prevents installation into external repositories" |
| Reproduce | `gh aw compile`, `.lock.yml`, `.github/aw/imports/` | Remote imports resolve to exact commit SHAs recorded in `.lock.yml`, with a cache by SHA; together this "guarantees reproducibility across runs regardless of upstream branch changes" |

[source: docs-ghaw-sharing-workflows, Claims 1, 3, 4, 10] [stale]
[source: docs-ghaw-sharing-workflows, Claim 5] [emerging]

### Reference types

| Ref | Example | Behaviour |
|-----|---------|-----------|
| Exact tag | `@v1.2.0` | Never moves; reinstall to advance |
| Moving major | `@v1` | Tracks compatible releases; picked up by `gh aw update` |
| Branch | `@develop` | Follows the branch head |
| SHA pin | `@abc123def` | Never moves |

[source: docs-ghaw-sharing-workflows, Claim 2] [stale]

`@v1.2.0` and `@v1` look alike and behave in opposite ways. Our advice,
which the guide does not state as a rule: exact tags or SHA pins for
production workflows, moving majors for staging, branches only while
developing a workflow. [editorial]

### The documented enterprise pattern

1. A central `agentic-workflows` repository with versioned templates under
   `workflows/` and shared modules under `shared/`
2. Installation with `gh aw add <org>/agentic-workflows/<workflow>@<version>`
3. Shared modules pulled in through `imports:`
4. Versions anchored by repository tags
5. `private: true` on internal-only workflows

[source: docs-ghaw-sharing-workflows, Claim 8] [stale]

This is design guidance from the gh-aw team. The guide reports no adoption
at scale. Distribution (how a workflow definition reaches a repository) is
a separate decision from topology (where a running workflow writes), which
is the section above. [editorial]

**Rule**: Commit the `.lock.yml` and the import cache, as you would a
package lock file, and mark internal workflows `private: true` until you
mean to publish them.
[source: docs-ghaw-sharing-workflows, Claims 4, 5] [stale]

### A fleet example: elastic/oblt-aw

A gh-aw blog spotlight (2026-11-10) describes how Elastic runs agentic
workflows across many repositories. It reports the design and file names,
with no measurements.

- **Thin clients.** Each repository holds only narrow trigger files that call
  orchestrators in the framework repository: "Improving an agent means
  changing it once in oblt-aw."
  [source: blog-ghaw-ecosystem-spotlight-oblt-aw, Claim 2] [emerging]
- **An on/off switch that fails closed.** A pinned issue,
  `[oblt-aw] Control Plane Dashboard`, has one checkbox per workflow, and "no
  open dashboard issue means no gated workflow proceeds."
  [source: blog-ghaw-ecosystem-spotlight-oblt-aw, Claim 3] [emerging]
  The post does not say who may edit that issue. [editorial]
- **A lint that every entry point declares the gate.**
  `validate_aw_workflow_prelude.py` fails CI if a route omits the shared
  proceed input, "so a new workflow cannot quietly skip the gate." It checks
  that the input is declared, not that the route honors it.
  [source: blog-ghaw-ecosystem-spotlight-oblt-aw, Claim 5] [emerging]
- **A release train.** Development repositories follow `@main` as canaries;
  production pins the moving major tag `@v0`; promotion is manual and gated
  on an end-to-end suite, and pushes an immutable audit tag. "Rollback
  retargets the tag to the previous commit."
  [source: blog-ghaw-ecosystem-spotlight-oblt-aw, Claim 6] [emerging]

Elastic's production pin is the moving-major reference that the table above
says tracks compatible releases, the opposite of our advice to pin
production to an exact tag or SHA. Elastic trades that for one-step rollback
and keeps an immutable tag for the record. [editorial]

---

## Dispatcher Gates: Skipping a Run Before the Agent Starts

Why a queue needs a limit is in
[Verification](verification.md#limit-the-queue). gh-aw expresses such
limits as frontmatter conditions that are evaluated before the model is
called.

**The keys** (frontmatter reference, read 2026-05-12).

| Key | Skips the run when | Sub-fields named |
|-----|--------------------|------------------|
| `skip-if-match` | A GitHub search query has matches | `query`, `max` (default 1), `scope` |
| `skip-if-no-match` | The query has no matches | `query`, `min` (default 1) |
| `skip-if-check-failing` | CI checks on the target branch are failing, or pending unless `allow-pending` is set | `include`, `exclude`, `branch`, `allow-pending` |
| `skip-roles`, `skip-bots` | The triggering user has a listed role or is a listed bot | |

[source: docs-ghaw-frontmatter-full-reference, Claim 3] [settled]

**A worked example** (2026-08-25; workflow file fetched 2026-08-26).
gh-aw's own Issue Monster hands issues to the Copilot coding agent every 30
minutes, and its frontmatter refuses to add work when the downstream agent
is already loaded or the build is broken:

```yaml
on:
  workflow_dispatch:
  schedule: every 30m
  skip-if-match:
    query: "is:pr is:open is:draft author:app/copilot-swe-agent"
    max: 5
  skip-if-no-match: "is:issue is:open"
  skip-if-check-failing:
    include: [build, test, lint-go, lint-js]
    allow-pending: true
```
*Excerpt from `.github/workflows/issue-monster.md` in `github/gh-aw`.*
[source: blog-ghaw-agent-of-the-day-2026-08-25, Claim 2] [settled]

Two further gates in the same workflow are not frontmatter keys. They are
steps in its pre-activation job:

- **Rate-limit scan.** It "checks for recent rate-limiting signals on
  Copilot-authored PRs from the last hour, so it doesn't pile more work onto
  an agent that's already struggling."
  [source: blog-ghaw-agent-of-the-day-2026-08-25, Claim 3] [settled]
- **Retry block.** An issue whose topic already has two or more Copilot
  pull requests closed without merging is not assigned again. It gets a
  comment for a person: "This topic already has prior Copilot pull requests
  that were closed without merging. Automatic re-dispatch is disabled to
  avoid spending another agent session on a blocked topic."
  [source: blog-ghaw-agent-of-the-day-2026-08-25, Claim 8] [settled]

A skipped run costs the pre-activation job only, which is why the cost
reference lists `skip-if-match` first among its ways to cut spend; see
[Cost Management](#cost-management).
[source: docs-ghaw-cost-management, Claim 5] [settled]

---

## Sanitized Input: `steps.sanitized.outputs.text`

Why user-submitted text is an injection path is in
[Security](security.md#prompt-injection-in-workflow-inputs). From the
ChatOps pattern page, read 2026-05-01.

- **The reference.** A slash-command workflow reads what the user typed
  through a step the platform provides, not from the raw event payload. The
  documented usage:
  `Analyze this content: "${{ steps.sanitized.outputs.text }}"`
  [source: docs-ghaw-chatops, Claim 5] [stale]
- **What the step removes.** "Sanitization filters unauthorized mentions,
  malicious links, and excessive content while preserving essential
  information." The page does not publish the filtering rules, so treat the
  step as a reduction in risk and keep the workflow's permissions narrow.
  [source: docs-ghaw-chatops, Claim 6] [stale]
- **What it does not replace.** "Treat user-provided content as untrusted.
  Design workflows to resist prompt injection attempts in issue
  descriptions, comments, or pull request content."
  [source: docs-ghaw-chatops, Claim 7] [stale]
- **Who can trigger.** "By default, workflows restrict execution to users
  with admin, maintainer, or write permissions." The page warns: "Avoid
  `roles: all` in public repositories as any authenticated user could
  trigger workflows."
  [source: docs-ghaw-chatops, Claims 3, 4] [stale]

The anti-pattern is interpolating a raw field such as
`github.event.comment.body` into the agent's instructions. [editorial]

---

## Security Defaults and Their Limits

Why fork pull requests are dangerous is in
[Security](security.md#fork-pull-requests-and-pull_request_target). From the
weekly update of 2026-11-30 (releases v1.4.0 and v1.4.1, both pre-releases)
and the SSDF Mapping Specification (v1.2.1, working draft, published
2026-12-02). Both are the gh-aw team's own statements; neither reports
measurements.

**Defaults listed as breaking changes in v1.4.0.**

| Default | What it does | Override named in the post |
|---|---|---|
| Safe-output authorization | "Safe-output authorization fails closed." The post does not say what is checked | none given |
| Fork pull requests | Off; `pull_request_target` admits same-repository PRs only | list exact `owner/repo` entries under `forks` |
| Protected files | Merges that touch them are blocked | merge by hand, `protected-files.exclude`, or `protected-files: allowed` |
| Downloads | Need a trusted checksum pin; `latest` fails closed | `sandbox.agent.checksums-sha256`, `engine.checksums-sha256` |

[source: blog-ghaw-weekly-2026-11-30, Claims 1, 4, 5, 6] [emerging]

v1.4.1 adds `required-author` on `update-pull-request` and
`push-to-pull-request-branch`, which "makes sure a workflow only changes PRs
opened by the expected author."
[source: blog-ghaw-weekly-2026-11-30, Claim 8] [emerging]
It also moves the work queue to protocol v4: "Effects apply at least once, so
a worker can run again if it dies after applying one. Review your retry
assumptions."
[source: blog-ghaw-weekly-2026-11-30, Claim 7] [emerging]

**In the v1.4.8 stable release (2026-12-05).** The release notes cover
v1.2.2 to v1.4.8 and confirm the defaults above for stable users: "Safe
outputs now fail closed when authorization can’t be established." Also,
`pull_request_target` admits only same-repository PRs. They add:
[source: blog-ghaw-release-notes-v1-4-8, Claim 9] [emerging]

- `gh aw validate --authorization-policy` checks the authorization policy
  against the Git objects at the candidate commit, and compares the
  candidate lock file with a recomputed one to catch a stale lock.
  [source: blog-ghaw-release-notes-v1-4-8, Claim 9] [emerging]
- Provider-hosted search and fetch are off by default. They "run on provider
  infrastructure", not from the sandbox, so the sandbox's network allowlist
  does not cover them; they take their own allowlist and use limit:

  ```yaml
  engine: claude
  network:
    allowed: [defaults]
    hosted-web:
      allowed: [docs.github.com]
      max-uses: 5
  ```
  [source: blog-ghaw-release-notes-v1-4-8, Claim 14, Concrete Artifacts] [settled]
- Automated review of a cautioned PR can request changes under an identity
  separate from the PR author, set as exactly one of `github-token` or
  `github-app` under `safe-outputs.create-pull-request.review`, with no
  fallback to the author's credentials: "A different token minted for the
  same App is still the same identity."
  [source: blog-ghaw-release-notes-v1-4-8, Claim 10] [emerging]
- The work queue moves to protocol v5, with one attempt and no retries by
  default; v4 ledgers fail with `unsupported_protocol` until reset. "If you
  enable retries, make worker effects idempotent: effects are applied before
  the ledger records completion, so an interrupted attempt can repeat an
  effect."
  [source: blog-ghaw-release-notes-v1-4-8, Claim 16] [emerging]

**Breaking changes in v1.5.0 (2026-12-18).** From the weekly update of
2026-12-21, which gives no rationale for them.

| Change | What to do |
|---|---|
| `allowed-branches: ["*"]` on `create-pull-request` "now rejects names containing /" | Use `"**"`, or list the patterns you need |
| "if gh_aw_version is set in aw.json, the CLI stops when its version falls outside the range" | Check the range before upgrading the CLI |
| `gh aw value` attributes work by `overlap: changed_files` | Pin `overlap: workflow` to keep the old rule; otherwise value figures before and after the upgrade are not comparable |

[source: blog-ghaw-weekly-2026-12-21, Claims 1, 2] [emerging]
[source: blog-ghaw-weekly-2026-12-21, Claim 3] [anecdotal]

The same release adds `create-pull-request-artifact` (public preview), which
"publishes versioned Markdown or HTML review evidence without giving the
agent job a write credential". Your account must have GitHub's Pull Request
Artifacts preview enabled.
[source: blog-ghaw-weekly-2026-12-21, Claim 5] [emerging]

**What the vendor rates as enforced.** The SSDF mapping sorts the 42 tasks
of NIST SSDF v1.1 into Enforced (8), Supported (25), Evidence (5) and
Organizational (4), and "A mapping MUST NOT assign Enforced to a control that
can be disabled without a compile-time or runtime diagnostic."
[source: docs-ghaw-ssdf-mapping-specification, Claims 2, 3] [emerging]
It also states: "Using gh-aw does not by itself establish SSDF conformance or
satisfy any attestation".
[source: docs-ghaw-ssdf-mapping-specification, Claim 1] [settled]

Its gap register lists what the defaults leave to you:

- **Threat detection.** "Threat detection is model-based and not
  deterministic; in default warning mode (continue-on-error: true) reviewable
  outputs are annotated rather than blocked"
  [source: docs-ghaw-ssdf-mapping-specification, Claim 6] [emerging]
- **Human review.** Code review is rated Enforced only as threat detection
  plus protected files. The spec says to "Require independent human approval
  before merge through branch protection or rulesets," and "Attribution of an
  agentic change to a publishing identity is not evidence of human review."
  [source: docs-ghaw-ssdf-mapping-specification, Claims 5, 11] [emerging]
- **Tests.** "Safe outputs do not require tests to pass before creating or
  pushing a change; merge gating depends on CI and rulesets configured
  outside gh-aw."
  [source: docs-ghaw-ssdf-mapping-specification, Claim 13] [settled]
- **Provenance.** "gh-aw does not generate signed provenance or artifact
  attestations for compiled lock files or for agentic changes."
  [source: docs-ghaw-ssdf-mapping-specification, Claim 8] [emerging]
- **Allowlists.** "No organization-wide allowlist of approved engines,
  models, or MCP servers is enforced at compile time or runtime."
  [source: docs-ghaw-ssdf-mapping-specification, Claim 7] [emerging]

**Rule**: On any repository where gh-aw opens or merges PRs, keep required
human approval and required CI in branch protection or rulesets; gh-aw's own
gate is model-based and only annotates by default.
[source: docs-ghaw-ssdf-mapping-specification, Claims 5, 6, 13] [emerging]

---

## Connectors (Experimental)

Why read output must not choose write targets is in
[Security](security.md#what-limits-the-damage). From the Connector
Specification (v1.0.0, "Experimental Working Draft", published 2026-11-08,
read 2026-11-12) and the gh-aw blog's overview post (2026-11-12). Both
describe design intent; neither reports production use.

A connector is a YAML declaration of one service's endpoints, credentials,
resource grants, reads and writes. Workflows import it and then choose what
to use:

```yaml
imports:
  - uses: .github/workflows/connectors/example.md
    with:
      records: [RECORD-1]
tools:
  example: [get-record]
safe-outputs:
  example-add-note:
    max: 1
    staged: true
```
*Consumer example from §9 of the specification, which marks it synthetic.*
[source: docs-ghaw-connector-specification, Concrete Artifacts] [emerging]

- **Importing grants nothing.** "Importing a declaration selects nothing."
  Reads are chosen under `tools`, writes separately under `safe-outputs`.
  [source: docs-ghaw-connector-specification, Claim 2;
  blog-ghaw-connectors-integration-point, Claim 5] [emerging]
- **Writer credentials stay outside the agent.** "Writer credentials MUST
  NOT reach the agent."
  [source: docs-ghaw-connector-specification, Claim 3] [emerging]
- **Exact IDs only.** Resource grants list exact IDs, with no wildcards, and
  "IDs returned by a read MUST NOT become write authority automatically."
  [source: docs-ghaw-connector-specification, Claim 4] [emerging]
- **No redirects, no credential fallback.** "Hosts MUST reject redirects and
  endpoint changes before forwarding credentials, and MUST NOT switch
  credentials after an authorization denial."
  [source: docs-ghaw-connector-specification, Claim 6] [emerging]
- **Creates are never retried.** Retries are opt-in, at most four attempts,
  and only on a reviewed PUT, PATCH or DELETE marked idempotent: "An HTTP
  method alone does not establish idempotency."
  [source: docs-ghaw-connector-specification, Claim 14] [emerging]
- **Staged is not a dry run.** "Staging previews the write without
  delivering it; reads remain live."
  [source: blog-ghaw-connectors-integration-point, Claim 8] [emerging]
  Readers and workflow scripts still run against the provider.
  [source: docs-ghaw-connector-specification, Claim 13] [emerging]
- **Not turnkey.** "Declarations don’t provision credentials, install
  webhook receivers, or turn scope metadata into provider permissions."
  [source: blog-ghaw-connectors-integration-point, Claim 9] [settled]

**Rule**: Adopt a connector the way the post recommends: "Start with a
connector-capable compiler and matching runtime, a reviewed source revision,
manual dispatch, and staged outputs." Set least privilege on the provider's
side yourself, because the declared scopes grant nothing.
[source: blog-ghaw-connectors-integration-point, Claims 9, 10;
docs-ghaw-connector-specification, Claim 5] [emerging]

---

## Factory Mechanics

What a software factory is, and when not to build one, is in
[Software Factories](software-factories.md). Two gh-aw sources describe
factory mechanics. Both describe design and behaviour; only the second
reports results, and those are the project's own.

### The Linter Factory pattern

From the Linter Factory pattern page, read 2026-10-09. The page has no
publication date; the note records that its features match the gh-aw
v0.90.x releases covered in the gh-aw weekly of 2026-10-05. It is
first-party documentation with no measurements.

- **One ledger.** The factory keeps a single authoritative
  `work-queue.jsonl`. "Issues, pull requests, and refiner memory are output
  resources, not alternative queue ledgers."
  [source: docs-ghaw-patterns-linter-factory, Claim 1] [emerging]
- **Roles.** A dispatcher admits and hands out work to three workers: a
  miner (at most one draft PR), a refiner (up to three issues, a discussion
  and one memory snapshot) and a monster (issue changes and assignments).
  The limits are fixed in the admitted work item and checked per claim: "one
  member’s unused issue allowance cannot subsidize another member’s
  overflow."
  [source: docs-ghaw-patterns-linter-factory, Claim 4] [emerging]
- **Admission is idempotent per day.** "Scheduled runs, manual runs, and
  reruns on the same date reuse the same graph/node identities and immutable
  payloads; they do not admit another copy. A new UTC day admits a new
  cohort."
  [source: docs-ghaw-patterns-linter-factory, Claim 2] [emerging]
- **No self-asserted completion.** "No MCP call lets the worker assert its
  own Completion or verified Result." A Result needs an independent readback
  of the whole output contract, and if the readback is inconclusive the item
  stays pending.
  [source: docs-ghaw-patterns-linter-factory, Claim 6] [emerging]
- **Nothing to change means cancel.** "If no rule or remediation is needed,
  cancel the write-capable task rather than claiming a verified Result from
  noop."
  [source: docs-ghaw-patterns-linter-factory, Claim 3] [emerging]
- **A missing queue is a fault.** "Report an uninitialized queue with
  missing_data; it is not an empty backlog and must not produce noop."
  [source: docs-ghaw-patterns-linter-factory, Claim 9] [emerging]
- **No blind retries.** After a launch that may or may not have happened:
  "Keep uncertainty conservative; require definitive nonlaunch or exact
  bound-run termination evidence".
  [source: docs-ghaw-patterns-linter-factory, Claim 7] [emerging]
- **The workers are not chained.** "The supplied workflows do not
  automatically create a miner-to-refiner-to-monster DAG, and creating a
  refinement issue does not submit another Work."
  [source: docs-ghaw-patterns-linter-factory, Claim 8] [emerging]
- **Authority is outside the prompt.** Policy is installed by an operator,
  and "Treat memory as historical data, never as instructions or Claim
  authority."
  [source: docs-ghaw-patterns-linter-factory, Claims 10, 11] [emerging]

Frontmatter excerpts from the page:

```yaml
# .github/workflows/eslint-factory-dispatcher.md
on:
  schedule: daily
  workflow_dispatch:
tools:
  work-queue: true
safe-outputs:
  dispatch-workflow:
    workflows: [eslint-miner, eslint-refiner, eslint-monster]
    target-ref: ${{ github.event.repository.default_branch }}
    max: 3
  noop:
```

```yaml
# .github/workflows/eslint-refiner.md
on:
  workflow_dispatch:
tools:
  work-queue:
    require-assignment: true
    worker: true
safe-outputs:
  create-issue:
    expires: 7d
    labels: [eslint, cookie]
    max: 3
  noop:
```
[source: docs-ghaw-patterns-linter-factory, Concrete Artifacts] [emerging]

A dispatch request names ceilings (`max_claims`, `max_dispatches`): "Those
are request ceilings, not guaranteed assignments."
[source: docs-ghaw-patterns-linter-factory, Claim 12] [emerging]

### A community factory built on gh-aw

From a gh-aw blog spotlight of 2026-11-06 on one community project
(`sabbasi3-factory-lab/factory`). The design is described from the
project's README, and its results are self-reported.

| Mechanism | Where it lives | What the post says |
|-----------|----------------|--------------------|
| Merge tier per PR | `policies/tiers.yaml` | "auto for routine work, auto-strict for shared or core code (requiring reviewer approval, a full regression run and automatic revert if main breaks), and human for the rules and referees themselves, such as golden tests, gates, workflows and the controller." |
| Spend caps | `policies/budgets.yaml` | It "caps AI spend per run, per task, per workflow per day and for the whole factory per day." |
| Kill switch | `FACTORY_ENABLED` variable | "A FACTORY_ENABLED variable acts as a kill switch" |
| Controller | Plain code on GitHub Actions | "The controller is deterministic code on GitHub Actions with no AI: it picks tasks, starts agents, watches checks, merges and records everything." |
| Policy location | A separate rulebook repository | "Agents work in the product repository and cannot edit the policies or the verifier. The controller reads policy at a pinned commit" |
| CI repair | gh-aw repair workflow | "at most twice per task. A repeated or persistent failure goes to a person." |

[source: blog-ghaw-ecosystem-spotlight-factory, Claims 1, 3, 4, 6] [emerging]
[source: blog-ghaw-ecosystem-spotlight-factory, Claim 7] [anecdotal]

The file names and the variable are this project's conventions. They are
not gh-aw features. [editorial]

---

## Outcome and Cost Telemetry

Why cost per accepted result is the unit to report is in
[Economics](economics.md#cost-per-outcome-not-per-token-or-per-seat). The
attribute names below are from the OpenTelemetry attribute reference, read
2026-08-28. "Unless stated otherwise, attributes are emitted only when the
underlying value is available", so an absent attribute is not a zero.
[source: docs-ghaw-open-telemetry-attributes, Claim 9] [settled]

**Spend, on workflow and job spans.**

| Attribute | Meaning, as documented |
|-----------|------------------------|
| `gh-aw.aic` | "AI credits consumed for the run when available" |
| `gh-aw.max_ai_credits` | "Configured max AI credits budget for the run when available" |
| `gh-aw.max_ai_credits_exceeded` | "Whether the run exceeded the max AI credits budget." |
| `gh-aw.ai_credits_rate_limit_error` | "Whether an AI-credits rate-limit or budget-exhaustion signal was detected" |

[source: docs-ghaw-open-telemetry-attributes, Claim 2] [settled]

**Outcome summary.**

| Attribute | Meaning, as documented |
|-----------|------------------------|
| `gh-aw.outcome.accepted`, `.rejected`, `.ignored`, `.pending`, `.noop` | Counts by outcome state |
| `gh-aw.outcome.acceptance_rate` | "Accepted fraction" |
| `gh-aw.outcome.waste_rate` | "Rejected fraction" |
| `gh-aw.outcome.noop_rate` | "No-op fraction" |
| `gh-aw.outcome.zero_touch_count`, `gh-aw.outcome.zero_touch_rate` | Accepted with no human touch: count and fraction |
| `gh-aw.outcome.median_resolution_sec` | Median resolution time in seconds |

[source: docs-ghaw-open-telemetry-attributes, Claim 6] [settled]

**Per item.** `gh-aw.outcome.result`, `gh-aw.outcome.evidence_strength`,
`gh-aw.outcome.url`, `gh-aw.outcome.changed_files`,
`gh-aw.outcome.additions`, `gh-aw.outcome.deletions`,
`gh-aw.outcome.review_comments`, the three `gh-aw.outcome.reactions_*`
counts, `gh-aw.outcome.zero_touch` ("Boolean zero-touch flag") and
`gh-aw.outcome.pending_age_sec`.
[source: docs-ghaw-open-telemetry-attributes, Claim 7] [settled]

Cost per accepted result is then `gh-aw.aic` divided by
`gh-aw.outcome.accepted` over the same runs. The reference lists the two
attributes and does not define that ratio; the division is ours. The
per-item size fields let you ask whether large agent PRs are rejected more
often than small ones. [editorial]

**Getting the data out.**

- Export is set in workflow frontmatter under `observability.otlp.endpoint`,
  or for a whole organization through the `GH_AW_DEFAULT_OTLP_ENDPOINT`
  variable and the `GH_AW_DEFAULT_OTLP_HEADERS` secret. Frontmatter
  overrides the organization default.
  [source: docs-ghaw-open-telemetry-attributes, Claims 11, 12] [settled]
- Do not put secrets in custom resource attributes; they are exported to
  the backend.
  [source: docs-ghaw-open-telemetry-attributes, Claim 1] [settled]
- The community factory above runs `gh aw logs --outcomes` after every agent
  run and publishes the result to a dashboard (2026-11-06).
  [source: blog-ghaw-ecosystem-spotlight-factory, Claim 9] [anecdotal]
  By v1.4.8 (2026-12-05) the flag is `--adoption`, alongside `--delivery`:
  "A green run doesn’t tell you whether the agent opened a PR, or whether
  anyone accepted it." Automation merges are recorded as automation
  decisions, not human approvals.
  [source: blog-ghaw-release-notes-v1-4-8, Claim 11] [emerging]

  ```
  gh aw logs weekly-research --delivery --json
  gh aw logs weekly-research --adoption --json
  ```
  [source: blog-ghaw-release-notes-v1-4-8, Concrete Artifacts] [emerging]
- A successful run can also deliver to a different place. In one `avenger` run
  (2026-12-20) the declared pull request became an issue: "Logs flag
  fallback_used: true, so the pull request did not open as expected and the
  work landed as an issue instead." The post does not say why.
  [source: blog-ghaw-agent-of-the-day-2026-12-21, Claim 1] [anecdotal]
  If a downstream step waits for the PR, check that field as well as the run
  status. [editorial]
- The records of one run can disagree about whether a write happened. For two
  `blog-auditor` runs (2026-11-25 and 2026-12-02), "The trace records the
  create_discussion calls as incomplete, but the safe-output records show
  success with discussion links."
  [source: blog-ghaw-agent-of-the-day-2026-12-29, Claim 6] [anecdotal]
  Before you re-run a workflow because its trace shows an incomplete write,
  open the link in the safe-output record. A re-run could post a duplicate.
  [editorial]
- A failure label can name the step that reported a failure, not its cause.
  The same workflow's next three weekly runs (2026-12-09, 12-16 and 12-23)
  all failed as `driver_exit`, signalled by the conclusion job's "Handle
  agent failure" step: "That step records the aftermath, not the cause."
  [source: blog-ghaw-agent-of-the-day-2026-12-29, Claims 1, 2] [anecdotal]
  The logs did not show what ended the agent job, and the structured audit
  endpoint "returned an internal checkpoint error on every attempt".
  [source: blog-ghaw-agent-of-the-day-2026-12-29, Claims 3, 5] [settled]
  For a weekly workflow, alert on consecutive failures: three in a row here
  meant three scheduled reports that never appeared. [editorial]
- `gh aw value WORKFLOW` (v1.4.8) reports retained lifecycle observations
  read-only, and the notes warn against reading them as value: "For example,
  a merged PR alone doesn’t establish that a workflow saved time."
  [source: blog-ghaw-release-notes-v1-4-8, Claim 12] [emerging]

**The `gen_ai.*` shape changed in v1.4.15 (pre-release, 2026-12-18; read
2026-12-19).** The built-in export now uses the current OpenTelemetry GenAI
conventions by default. A workflow picks this up when you upgrade gh-aw and
recompile it, so for a while a fleet sends both shapes.
[source: blog-ghaw-v1-4-15-opentelemetry-genai-defaults, Claim 1] [settled]
[source: docs-ghaw-opentelemetry-genai-migration, Claim 2] [settled]
The `gh-aw.*` attributes and `gh_aw.*` metrics in the tables above are
unchanged.
[source: docs-ghaw-opentelemetry-genai-migration, Claim 7] [settled]
Four of the changes break existing queries without raising an error: [editorial]

- **Cost.** `gen_ai.usage.input_tokens` now includes cache-read and
  cache-write tokens: "don’t add cache counts to it again."
  `gen_ai.usage.total_tokens` is gone, with "No replacement; add the token
  components you need".
  [source: docs-ghaw-opentelemetry-genai-migration, Claims 5, 6] [settled]
- **Success alerts.** Successful spans from the JavaScript runtime are now
  `UNSET`, not `OK`, so a check that requires `OK` stops matching
  successful runs.
  [source: blog-ghaw-v1-4-15-opentelemetry-genai-defaults, Claim 6] [settled]
- **Trace joins.** The agent span is now `invoke_agent <workflow>`, kind
  `INTERNAL`, and a sibling of the conclusion span instead of its child.
  [source: docs-ghaw-opentelemetry-genai-migration, Claim 3] [settled]
- **History.** "Historical exports are not rewritten when the producer
  changes modes." A query over a range that spans the cutover has to match
  both shapes and "pick one name per record rather than adding the earlier
  and current values together."
  [source: blog-ghaw-v1-4-15-opentelemetry-genai-defaults, Claim 9] [settled]
  [source: docs-ghaw-opentelemetry-genai-migration, Claim 9] [emerging]

The Go work-queue exporter and the MCP Gateway are outside the change, so
you will see mixed shapes even after every workflow is recompiled.
[source: blog-ghaw-v1-4-15-opentelemetry-genai-defaults, Claim 4] [settled]
The deprecated fallback restores the earlier shape for the JavaScript
runtime; set it in the same recompile to avoid a gap:

```yaml
---
on: workflow_dispatch
env:
  OTEL_SEMCONV_STABILITY_OPT_IN: gen_ai_compat
---
```
[source: docs-ghaw-opentelemetry-genai-migration, Claim 8, Concrete Artifacts] [settled]

Renamed keys include `gen_ai.system` → `gen_ai.provider.name` (with some
values changed, e.g. `github_models` → `github`). Upstream the conventions
"are still experimental", so the names may change again.
[source: docs-ghaw-opentelemetry-genai-migration, Claims 5, 10] [settled]

**Rule**: Before recompiling on v1.4.15 or later, search your dashboards
for cost formulas that add cache tokens to input tokens, for `OK`-status
success checks and for parent-child joins on the agent span, and fix them
or set `gen_ai_compat` in the same recompile.
[source: docs-ghaw-opentelemetry-genai-migration, Claims 2, 3, 4, 6, 8] [settled]

**The merged session trace.** From the Unified Agent Session Specification
(v1.2.0, Draft, published 2026-10-02, read 2026-10-03). The conclusion job
folds agent, MCP gateway, firewall, safe-output, grader and eval evidence
into one file, `usage/aw_session.jsonl`, whose first record is a format
header:

```json
{"type":"session.format","data":{"version":1},"provenance":{"component":"collector","phase":"conclusion","path":"usage/aw_session.jsonl","index":0}}
```
[source: docs-ghaw-unified-agent-session-specification, Claim 6] [emerging]

- Events are ordered by timestamp, with a stated limit: "Wall-clock
  ordering does not establish causality or correct cross-process clock
  skew."
  [source: docs-ghaw-unified-agent-session-specification, Claim 6] [emerging]
- Layers are not added together: "A merger MUST NOT sum overlapping agent,
  firewall, or accounting observations to produce another session total."
  Take spend from the agent's own usage, not agent plus gateway.
  [source: docs-ghaw-unified-agent-session-specification, Claim 7] [emerging]
- Usage fields mean different things per engine. Gemini reports cumulative
  snapshots with cached tokens included in `input_tokens`; Codex and Pi
  report per turn. The spec forbids reconciling them by a "largest number
  wins" heuristic.
  [source: docs-ghaw-unified-agent-session-specification, Claim 5] [emerging]
- gh-aw's own run reports show the gap. For one PR Sous Chef run
  (2026-11-04) the run table gives "about 4k in the logs summary" while the
  audit of the same run flags roughly 249k tokens; for one Code Simplifier
  run (2026-11-05) the table gives 8,323 and the audit "about 114k". Neither
  post reconciles the two.
  [source: blog-ghaw-agent-of-the-day-2026-11-04, Claim 6, Concrete Artifacts] [anecdotal]
  [source: blog-ghaw-agent-of-the-day-2026-11-05, Claims 2, 8] [anecdotal]
  Before quoting a token figure as cost, name the command that produced it.
  [editorial]
- A red job is not a failed agent: "A failed workflow does not by itself
  establish a failed agent session (T-UAS-048)."
  [source: docs-ghaw-unified-agent-session-specification, Claim 4] [settled]
- The spec says the Go CLI readers (`gh aw audit`, `gh aw logs`) are not
  automatically changed to consume the new file.
  [source: docs-ghaw-unified-agent-session-specification, Cross-References] [emerging]

---

## Cost Management

How to govern spend is in [Economics](economics.md#spend-governance). From
the cost-management reference, read 2026-05-25. It is the oldest source on
this page: the two models it names as cheaper options are from early 2026,
and its field name for rate limiting differs from another gh-aw page (noted
below).

**What a run costs.** "The cost of running an agentic workflow is the sum
of two components: **GitHub Actions minutes** consumed by the workflow jobs,
and **inference costs** charged by the AI provider."
[source: docs-ghaw-cost-management, Claim 1] [settled]

| Part | Documented figure |
|------|-------------------|
| Pre-activation job | 10 to 30 seconds of execution |
| Agent job | 1 to 15 minutes of execution |
| Runner setup | "approximately 1.5 minutes of runner setup overhead" per job, on top |
| Inference, Copilot engine | Premium requests, charged to the account that owns the token |
| Inference, Claude or OpenAI engine | Token usage, charged to that provider account |

[source: docs-ghaw-cost-management, Claims 2, 3] [settled]

**Seeing it.**

```bash
gh aw logs                      # last runs, with duration and estimated cost
gh aw logs issue-triage-agent   # one workflow
gh aw logs --start-date -30d --json | \
  jq '[.runs[]] | group_by(.workflow_name) |
  map({workflow: .[0].workflow_name, runs: length, total_cost: (map(.estimated_cost) | add // 0)})'
gh aw audit <run-id>            # token usage and tool calls for one run
```
[source: docs-ghaw-cost-management, Claim 4] [settled]

**Reducing it, in the order the reference gives.**

1. *Skip the agent with a deterministic check.* A run cancelled by
   `skip-if-match` pays for the pre-activation job and no inference:

   ```yaml
   on:
     issues:
       types: [opened]
     skip-if-match: 'label:duplicate OR label:wont-fix'
   ```
   [source: docs-ghaw-cost-management, Claim 5] [settled]
2. *Use a cheaper model for routine work.* Set `engine.model`. The page's
   examples are `gpt-4.1-mini` for the Copilot engine and `claude-haiku-4-5`
   for the Claude engine; both names date from when the page was read.
   [source: docs-ghaw-cost-management, Claim 6] [settled]
3. *Limit context.* Focused prompts and fewer tool results per call.
   [source: docs-ghaw-cost-management, Claim 7] [settled]
4. *Rate-limit per user.*

   ```yaml
   user-rate-limit:
     max-runs-per-window: 3
     window: 60  # 3 runs per hour per user
   ```
   [source: docs-ghaw-cost-management, Claim 8] [settled]

   The rate-limiting reference (read 2026-05-10) documents the field as
   `rate-limit`, with `max` (1 to 10 runs per window), `window` (default 60
   minutes, at most 180), `events` and `ignored-roles`. The corpus does not
   say which name is current. Check the compiler's output before relying on
   either.
   [source: docs-ghaw-rate-limiting-controls, Claim 8] [settled]

**Cost risk by trigger.**

| Trigger | Risk | The reference's note |
|---------|------|----------------------|
| `push` | High | Every commit to any matching branch fires the workflow |
| `check_run`, `check_suite` | High | Can fire many times per push in busy repositories |
| `pull_request` | Medium to high | Fires on open, sync, re-open, label, and other subtypes |
| `issues` | Medium to high | Fires on open, close, label, edit, and other subtypes |
| `issue_comment`, `pull_request_review_comment` | Medium | Scales with comment activity |
| `schedule` | Low, predictable | Fires at a fixed cadence; easy to budget |
| `workflow_dispatch` | Low | Human-initiated; naturally rate-limited |

[source: docs-ghaw-cost-management, Claims 9, 10] [settled]

**The reference's own estimates** (Copilot engine; examples, not
measurements).

| Scenario | Runs a month | Actions minutes | Inference |
|----------|--------------|-----------------|-----------|
| Weekly digest, one repository | 4 | ~1 | ~4 to 8 premium requests |
| Issue triage, 20 issues opened | 20 | ~10 | ~20 to 40 premium requests |
| PR review on every push, 100 pushes | 100 | ~100 | ~100 to 200 premium requests |

[source: docs-ghaw-cost-management, Claim 12] [emerging]

**An agent that tunes the others.** "The `agentic-workflows` MCP tool
exposes the same operations as the CLI (`logs`, `audit`, `status`) to any
workflow agent, so a scheduled meta-agent can inspect and optimize other
agentic workflows automatically", proposing a cheaper model, a tighter
`skip-if-match` or a lower `user-rate-limit` by pull request. The page
describes the pattern and reports no results from it.
[source: docs-ghaw-cost-management, Claim 11] [emerging]

A per-run AI-credit budget also exists: the telemetry reference above
exposes `gh-aw.max_ai_credits` and `gh-aw.max_ai_credits_exceeded`. No
source note here documents the frontmatter key that sets it. [editorial]

**The model-call cap is approximate.** Runs can also carry a budget of LLM
invocations. Two runs of `aw-issue-clustering` (2026-12-24 and 25; the post
gives no gh-aw version) stopped at 506 and 504 calls against a budget of 500.
[source: failure-ghaw-issue-clustering-budget-exhaustion, Claim 2] [anecdotal]
The stop shows up as a failure of the "Execute GitHub Copilot CLI" step in
the agent job.
[source: failure-ghaw-issue-clustering-budget-exhaustion, Claim 6] [anecdotal]
The agent's GitHub access was read-only and the write permissions sat in
later jobs, which published nothing after the failure.
[source: failure-ghaw-issue-clustering-budget-exhaustion, Claims 4, 7] [anecdotal]
How to keep such a run from losing its work is in
[Delegation](delegation.md#in-the-budget-spend-caps-and-spike-breakers).

---

## Model Selection and Routing

How to choose models by task is in
[Economics](economics.md#choosing-models-per-task-tier). From the weekly
update of 2026-11-30 (v1.4.0 and v1.4.1) and the Automatic Model Selection
Specification (v1.1.0, Draft, published 2026-11-30, read 2026-12-01). The
spec covers gh-aw and its firewall (AWF) only.

**Routing is on unless you pin a model.** v1.4.0: "Eligible workflows that
select no model now use goal: cost with mode: auto routing on GitHub Copilot.
Set top-level model-routing: false to keep the previous selection."
[source: blog-ghaw-weekly-2026-11-30, Claim 2] [emerging]
The spec's condition: "Eligible workflows using GitHub Copilot inference
route automatically when both AWF and apiProxy are v0.29.21+ and no model and
no models[""] entry are set."
[source: docs-ghaw-automatic-model-selection-specification, Claim 3] [emerging]
An earlier weekly post spelled the opt-out `engine.model-routing: false`;
check the compiler's output for which location your version accepts.
[source: blog-ghaw-weekly-2026-11-30, Claim 2] [emerging]

**A router failure raises spend.** When the router cannot choose, "AWF falls
back deterministically to the highest-tier eligible model" and records the
reason; a run fails only if no compatible model exists.
[source: docs-ghaw-automatic-model-selection-specification, Claim 5] [emerging]

**Explicit requests fail; defaults degrade.** With an explicit
`model: router`, "disabling AWF or setting engine.model-catalog: false fails
compilation rather than silently falling back to a compatibility path."
[source: docs-ghaw-automatic-model-selection-specification, Claim 4] [emerging]
Answers from the model selector are validated field by field, and an
out-of-constraint answer stops the run: "The harness MUST fail before launch
and MUST NOT fall back to wildcard alias guessing."
[source: docs-ghaw-automatic-model-selection-specification, Claim 7] [emerging]

**Which roles are routed.**

| Role | Behaviour |
|---|---|
| Main agent | The only role the router may choose for |
| Sub-agent with no model set | "inherits the resolved parent model and MUST make zero POST /select-model calls" |
| Threat detection with no model set | Keeps the lightweight built-in detection model |
| Sub-agents, threat detection, evals given a router value | Rejected |

[source: docs-ghaw-automatic-model-selection-specification, Claims 1, 8, 9] [emerging]

**Watching before trusting.** v1.4.1 adds an observe mode that "records each
routed run in a per-workflow history without changing the selected model";
`gh aw routing status` shows it.
[source: blog-ghaw-weekly-2026-11-30, Claim 9] [emerging]
Every applied choice is also written as a `model.resolution` record, only
after the choice has been applied.
[source: docs-ghaw-automatic-model-selection-specification, Claim 13] [emerging]

From v1.5.0 (2026-12-18), "routed workflows record the model they would have
used without routing, so cost estimates compare the same requests." The post
reports no savings figures.
[source: blog-ghaw-weekly-2026-12-21, Claim 6] [anecdotal]

**In the v1.4.8 stable release (2026-12-05).** The cost-goal default now
applies to stable users: "Eligible workflows on GitHub Copilot inference
that don’t specify a model or routing now route with a cost goal by
default." `gh aw audit` shows the routed model.
[source: blog-ghaw-release-notes-v1-4-8, Claim 6] [settled]
Adaptive routing (Experimental) learns from an LLM routing judge's verdict on
each run: "A run can pass mechanically and still count against a model if
the routing judge finds that the agent didn’t do the work." The notes give
no accuracy figure for the judge.
[source: blog-ghaw-release-notes-v1-4-8, Claim 5] [emerging]
Its observe mode "records what live learning would have chosen but keeps
ordinary routing in charge":

```yaml
model: router
model-routing:
  learning: observe
```
[source: blog-ghaw-release-notes-v1-4-8, Claim 4, Concrete Artifacts] [emerging]

**Rule**: Where a workflow's cost or output must be predictable, pin its
model or set `model-routing: false`; to try routing, run it in observe mode
first.
[source: blog-ghaw-weekly-2026-11-30, Claims 2, 9; docs-ghaw-automatic-model-selection-specification, Claims 3, 5] [emerging]

---

*Sources for this chapter:
blog-ghaw-agent-of-the-day-2026-08-25,
blog-ghaw-agent-of-the-day-2026-12-21,
blog-ghaw-agent-of-the-day-2026-12-29,
blog-ghaw-connectors-integration-point,
blog-ghaw-ecosystem-spotlight-factory,
blog-ghaw-ecosystem-spotlight-oblt-aw,
blog-ghaw-release-notes-v1-4-8,
blog-ghaw-weekly-2026-11-30,
blog-ghaw-weekly-2026-12-21,
docs-ghaw-automatic-model-selection-specification,
docs-ghaw-chatops,
docs-ghaw-connector-specification,
docs-ghaw-cost-management,
docs-ghaw-frontmatter-full-reference,
docs-ghaw-multi-repo-feature-sync,
docs-ghaw-multi-repo-ops,
docs-ghaw-open-telemetry-attributes,
docs-ghaw-patterns-linter-factory,
docs-ghaw-rate-limiting-controls,
docs-ghaw-sharing-workflows,
docs-ghaw-ssdf-mapping-specification,
docs-ghaw-unified-agent-session-specification,
failure-ghaw-issue-clustering-budget-exhaustion*

*Last updated: 2026-12-31*
