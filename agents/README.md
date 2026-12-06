# Agent Pipeline

Seven agents form the source-to-guide pipeline. Each has a defined role,
clear ownership boundaries, and explicit triggers.

## Pipeline Flow

```
Discovery                    Extraction              Review           Synthesis
─────────                    ──────────              ──────           ─────────
                             ┌─────────┐
REPO SCOUT ──[new-repo]────→│         │
                             │  MINER  │──[PR]──→ ASSAYER ──[merge]─→ SMITH
FAILURE SCANNER ──[new]────→│  or     │              ▲                 │
                             │  REPO   │              │                 ▼
COMMUNITY ──[submission]──→ PROSPECTOR │  SCOUT  │              │              Guide
                      │      └─────────┘              │            chapters
                      │                               │                │
                      ├──[reject]                     │         GARDENER
                      │                               │    (staleness patrol)
                      └──[feed-candidate]──[PR]───────┘

Editorial                                                      ┌─────────────┐
─────────                                                      │    SMITH    │
COMMUNITY ──[sticky-notes issue]──→ SCRIBE ──→ sticky-notes/ ─→│  (consults  │
                                                               │   during    │
                                                               │  synthesis) │
                                                               └─────────────┘
```

## Agents

| Agent | Role | Trigger | Owns | Cannot |
|-------|------|---------|------|--------|
| [Prospector](PROSPECTOR.md) | Source triage | New issues | Issue labels | Edit notes or guide |
| [Miner](MINER.md) | Deep extraction (text sources) | Triaged text issues | Source note PRs | Edit guide, merge |
| [Repo Scout](REPO-SCOUT.md) | Discovery + extraction (repos) | Weekly scan / triaged repo issues | Practitioner profiles, registry | Edit guide, merge |
| [Assayer](ASSAYER.md) | Quality gate | PRs with source-note/guide-update/feed-candidate labels | PR approval | Create notes, edit guide |
| [Smith](SMITH.md) | Report synthesis | source-notes merge (diff-aware) / weekly batch | Guide chapter PRs | Create notes, approve, merge |
| [Gardener](GARDENER.md) | Staleness patrol + source-cap steward | Weekly | Staleness tags, metadata; reviews chapter-ledger swaps, prunes saturated chapters, moves caps (with ledger entries) | Add new guide content, create notes |
| [Quartermaster](QUARTERMASTER.md) | Backlog steward | Weekly (Mon) | Duplicate closures, label fixes, mining priority, `needs-human` escalation, weekly report on the `quartermaster-report` issue | Close contradictions or human-commented issues, reopen issues, edit repo files |
| [Scribe](../.github/workflows/scribe.yml) | Parse sticky-note issues into structured repo files | `issues.labeled` with `sticky-notes` | `sticky-notes/*.md` files, SN-ID assignment | Edit guide chapters, approve notes into the guide |
| [Bard](BARD.md) | Video storyboards | Herald's weekly release / monthly cron (1st) | Episode storyboards, `video/episodes/` records | Edit guide or changelog, invent changes |

### Prospector Outcomes

The Prospector has four triage outcomes:

| Outcome | Label | Next step |
|---------|-------|-----------|
| Triaged (text) | `triaged:text` | Miner extracts a source note |
| Triaged (repo) | `triaged:repo` | Repo Scout profiles the repository |
| Rejected | `rejected` | Issue closed, no further action |
| Feed candidate | `feed-candidate` | Prospector opens a PR to add the feed to `registry/trusted-feeds.json`; Assayer reviews |

### Scribe Model

The Scribe runs as a GitHub Actions workflow using Haiku (cheap parsing task).
It has no agent definition file — the prompt is inline in
`.github/workflows/scribe.yml`.

## Key Principle: Separation of Concerns

No agent can both create content AND approve it. The Miner writes source
notes but the Assayer reviews them. The Smith writes guide chapters but
the Assayer reviews those too. This separation is what prevents the
"same LLM talking to itself" problem that plagued the original approach.

## How agents run (automation status)

All agents run as GitHub Actions workflows. There is no manual orchestration
in steady state — a human files an issue or comments `/rework` and the
pipeline does the rest.

### Trigger and model per workflow

| Workflow file | Agent | Trigger | Model | Notes |
|---------------|-------|---------|-------|-------|
| `daily-scan.yml` | Site/feed scanners | Daily cron 06:00 UTC + workflow_dispatch | Haiku (site crawl synthesis) | Uses `PROJECT_PAT` so the issues it files trigger downstream `source-pipeline.yml` |
| `source-pipeline.yml` (pre-screen job) | Pre-screen | `issues:[opened, labeled]` for intake issues only (`new-source` / `source-submission` / `new-repo` / `new-failure` / `new-seed` / `seed-submission`) + `workflow_dispatch` (intake sweep) | Haiku | ~$0.01/issue. Rejects obvious bad submissions (no URL, paywall, marketing, dupes) before the Prospector. One run per issue (concurrency group); a guard step skips or resumes stages that already completed |
| `source-pipeline.yml` (prospector job) | Prospector | After pre-screen passes (job dependency) | Haiku | Triages into `triaged:text` / `triaged:repo` / `triaged:failure` / `feed-candidate` / `rejected`. Applies `mining-queued` for text and failure triages. Opens a feed-candidate PR if the source is a feed |
| `miner-batch.yml` | Miner | Hourly cron at `:17` + workflow_dispatch | Sonnet | Picks 2 oldest priority-sorted (high → medium → unset → low) `mining-queued` issues. Branch is `miner/issue-N-r<run_id>` (the `-rXXX` suffix avoids per-branch dispatch suppression on retries) |
| `assayer.yml` | Assayer review | `pull_request:[opened, synchronize, reopened, labeled]` with `source-note` / `guide-update` / `feed-candidate` | Sonnet | Auto-merges `source-note` PRs on APPROVE. On REQUEST CHANGES for `guide-update` PRs, runs the auto-rework Smith one time (gated by `rework-attempted` label) |
| `assayer.yml` (auto-rework Smith step) | Smith | Inside Assayer when guide-update PR fails review and `rework-attempted` is absent | Opus | Pushes a fix commit to the PR branch using `PROJECT_PAT` so the resulting `synchronize` event re-triggers Assayer |
| `smith-on-source-merge.yml` | Smith (batch synthesis) | Twice-weekly cron (Sat 15:17 UTC, Thu 00:00 UTC) + 2-hourly backlog-drain cron + workflow_dispatch | Opus | Reads source-note changes since `smith-last-run` in chunks of `smith.max_notes_per_run` (cut at a commit boundary), plus notes from `synthesis-dropped` PRs (one retry each). Runs diff-aware synthesis and opens a `smith/source-merge-<run_id>` `guide-update` PR. Only one Smith PR is in flight at a time. The tag advances to the end of the chunk only on success. The drain cron proceeds only when a full chunk is pending, so in steady state notes still batch twice a week. Stays within each chapter's cap by swapping, logged in `chapter-ledgers/` |
| `smith-rework.yml` | Smith | `issue_comment` or `pull_request_review` containing `/rework` or `/rebase` on a `guide-update` PR (owner/collaborator/member only) | Opus | `/rework` = incremental fix on the existing branch. `/rebase` = reset branch to `main` and re-synthesize from scratch. Either resets the `rework-attempted` label so the auto-cycle can run one more time |
| `contradiction-resolver.yml` (assess job) | Assayer (contradiction mode) | `issues:[labeled]` with `contradiction` | Sonnet | Reads both source notes, weighs evidence, posts the proposed verdict comment with structured fields. Adds `assessment-complete` label |
| `contradiction-resolver.yml` (resolve job) | Assayer (commit phase) | `resolution-approved` label (a human adds it, or it's added automatically for verdicts in repo var `CONTRADICTION_AUTO_APPROVE`, default `debated`) + 20-minute drain cron | Sonnet | Mechanical edit to `CONTRADICTIONS.md`. Opens a `guide-update` PR for the entry. One resolution PR in flight at a time, because C-NNN IDs are sequential |
| `scribe.yml` | Scribe | `issues:[labeled]` with `sticky-notes` | Haiku | Parses the issue into structured `sticky-notes/chNN-*.md` entries. Inline prompt — no agent definition file |
| `gardener.yml` (garden job) | Gardener | Weekly cron Sun 09:00 UTC + workflow_dispatch | Python (no LLM) | Tags source notes with `last_checked > 90 days` as stale (never overwriting `archived`/`dead-link`); demotes confidence grades in chapters that cite them; opens a `guide-update` PR labeled `gardener` if anything changes |
| `gardener.yml` (ledger-review job) | Gardener | Same schedule | Opus | Reviews pending SWAP/PRUNE entries in `chapter-ledgers/` (upholds them or reverts them), prunes chapters at or over their cap, and re-evaluates each cap with a justified CAP entry. Opens one `guide-update` PR |
| `quartermaster.yml` | Quartermaster | Weekly cron Mon 10:00 UTC + workflow_dispatch (dry run by default) | Sonnet (plan only) | `backlog_audit.py` audits the tracker; the agent writes a JSON action plan with read-only `gh`; `apply_backlog_actions.py` applies only the actions that pass its guardrails and posts the weekly report |
| `daily-scan.yml` (sweep + dashboard steps) | — | Daily 06:00 UTC | Python (no LLM) | `requeue_stuck_intake.py` re-dispatches `source-pipeline.yml` for intake issues whose run failed (spaced, capped, max 3 tries, then `intake-stuck`). `generate_dashboard.py` writes the content metrics and the **Pipeline health** section of `DASHBOARD.md` |
| `bard-video.yml` | Bard | `release:[published]` for `guide-*` tags (weekly), cron 1st of month 18:00 UTC (monthly roll-up), workflow_dispatch | Opus (storyboard) + ElevenLabs (voice) + Remotion (render) | Writes a storyboard from the changelog + guide diff, voices and renders it, then (in the `youtube` environment) uploads to YouTube, adds it to the weekly/monthly playlist, attaches the MP4 to the release and archives `video/episodes/<episode>.json`. See `video/README.md` |

## Failure modes and self-healing

The pipeline is designed to recover from transient failures without
human intervention. The recovery mechanism for each common failure:

| Failure | Agent | Human needed? | Recovery |
|---------|-------|---------------|----------|
| Run fails mid-extraction (Anthropic stream timeout, network blip) | Miner | No | Issue keeps `mining-queued`, doesn't get `mining-complete`. Next hourly cron picks it up automatically |
| Real source rejected by mistake | Pre-screen | Yes | Issue is closed with `rejected` label. A human can reopen and remove `rejected` to re-run, or file a fresh issue |
| Triages incorrectly (e.g. should be `triaged:text` not `triaged:repo`) | Prospector | Yes | Human swaps labels — the Miner picks up `triaged:text` + `mining-queued` automatically |
| Source-note PR fails Assayer review | Miner | Yes | No automated rework path for source-note PRs. Default action: close the PR, requeue the source issue (`mining-queued`, remove `mining-complete`); the next batch re-mines on a fresh `-r<run_id>` branch |
| Guide-update PR fails review (first time) | Smith | No | Auto-rework Smith fires inside the Assayer workflow once, addressing the feedback. Gated by the `rework-attempted` label so it can't loop |
| Guide-update PR fails again after auto-rework | Smith | Yes | Sits waiting for human to comment `/rework <specific guidance>` or `/rebase`. Either resets the `rework-attempted` label so the auto-cycle gets one more chance |
| `/rework` comment is the only human comment (feedback file would be empty) | Smith | No | smith-rework.yml falls back to using the trigger-comment body (with the slash-command line stripped) as guidance, so guidance the user wrote alongside `/rework` isn't lost |
| Hallucinated citations or fabricated quotes | Smith | Yes | Assayer rejects on Accuracy or Cross-references. `/rework` cycle can usually fix; `agents/SMITH.md` §3a forbids fabrication explicitly |
| Hallucinated cross-references | Miner | Yes | Same pattern — `agents/MINER.md` §4b/§2a require verbatim verification of every cited claim and quote. If a specific source keeps hallucinating, label its issue `miner-blocked` |
| Workflow YAML broken by an edit | | Yes | Workflow runs fail at startup. Other workflows continue normally. Diagnose with `gh run view --log-failed` and push a fix |
| Cron schedule miss after a `cron:` change | | No | First tick after the change can be skipped (GitHub propagation delay). Subsequent ticks fire normally. Manual `workflow_dispatch` covers the gap |
| `pull_request` workflow events silently dropped on a recreated branch | | No | Per-branch dispatch suppression. Mitigated: every Miner attempt uses a fresh `miner/issue-N-r<run_id>` branch so the suppression state can't carry over. If it still recurs, label the source issue `miner-blocked` |
| 3rd+ PR opened in tight succession from the same user — workflow doesn't dispatch | | No | `BATCH_SIZE=2` in `miner-batch.yml` keeps each batch under GitHub's abuse-detection threshold. If a manual workflow_dispatch produces a stuck PR, recycle via close + requeue |
| Source URL is unreachable, paywalled, or otherwise unreadable | Miner | No | Marks the issue `miner-blocked`, closes it (the label on the closed issue is the record), and exits without opening a PR. Reopen if the source becomes accessible |

## When humans need to step in

Most of the pipeline is autonomous. Human action is required for:

| Phase | Human action |
|-------|--------------|
| **Source filing** | File `[source]` issues from blog posts / docs / discussions / failure reports. Or trust the daily scanner to discover them via feeds and site crawls |
| **Repo discovery** | Repo Scout is event-driven; human files `[source]` issues with the repo URL, Prospector triages them as `triaged:repo` |
| **Sticky-note authoring** | File a `sticky-notes` issue when an editorial directive should constrain Smith synthesis going forward (e.g., "always include a failure case in §tooling"). The Scribe parses it into `sticky-notes/chNN-*.md` |
| **Contradiction resolution** | When a `contradiction` issue gets `assessment-complete`, the Assayer's proposed verdict appears as a comment. A human reviews, optionally corrects with a comment, and adds `resolution-approved` to fire the resolve job |
| **Guide-update PR merging** | `auto-merge` only fires for `source-note` PRs (single-file additions). All `guide-update` PRs (Smith batch, Smith rework, Gardener, contradiction-resolver) require a human merge — usually after Assayer APPROVE |
| **Persistent Assayer rejections on a Smith PR** | If `auto-rework` and one round of human `/rework` both fail to address feedback, judgment-call: comment `/rebase` for fresh synthesis, or close the PR and re-trigger Smith via a forced empty commit on `main` |
| **Persistent Miner failures on the same source** | If a source issue cycles through 2-3 stuck PRs (e.g., dead-branch state, persistent cross-ref hallucination on a hard-to-cite source), label the issue `miner-blocked` and move on. Loss is acceptable |
| **Backlog drain** | The hourly Miner cron drains 48 issues/day. If the queue exceeds ~80 issues, dispatch extra batches via `gh workflow run miner-batch.yml` to keep latency reasonable |
| **Workflow YAML changes** | Rare — only when adding a new agent, changing triggers, or fixing a bug uncovered by a new failure mode |
| **Re-triage of an old backlog** | If issues were filed before automation was complete and never triaged, toggle the `source-submission` label off and on each one (with ~30s spacing to avoid rate limits) to re-fire `source-pipeline.yml` |
