# Guide Dashboard

_Generated 2026-12-05 (UTC) by `scripts/generate_dashboard.py`._

Content metrics for the living guide, plus pipeline health (see
[Pipeline health](#pipeline-health) below). Refreshed daily by
`.github/workflows/daily-scan.yml`.

| Chapter | Sources / cap | Ledger reviews pending | Oldest source | Stale % | Lines (Δ7d) |
|---|---|---|---|---|---|
| `guide/00-principles.md` | 9/40 | — | 2026-02-12 (`paper-gloaguen-agentsmd-effectiveness`) | 100% | 300 (+0) |
| `guide/01-daily-workflows.md` | 14/40 | — | 2026-03-09 (`discussion-hn-agentic-coding-jobs`) | 100% | 747 (+0) |
| `guide/02-harness-engineering.md` | 28/40 | — | 2025-09-17 (`failure-claudemd-ignored-compaction`) | 100% | 1857 (+0) |
| `guide/03-verification.md` | 29/40 | — | 2025-09-17 (`failure-claudemd-ignored-compaction`) | 100% | 1291 (+0) |
| `guide/04-context-engineering.md` | 18/40 | — | 2025-12-27 (`blog-sankalp-claude-code-20`) | 100% | 1420 (+0) |
| `guide/05-team-adoption.md` | 26/40 | — | 2025-11-06 (`paper-miller-speed-cost-quality`) | 100% | 1749 (+0) |
| `guide/06-security-threat-model.md` | 16/40 | — | 2026-03-16 (`blog-cursor-security-agents`) | 100% | 614 (+0) |

**Source cap**: each chapter's movable cap is recorded in its ledger 
(`chapter-ledgers/`). Chapters at the cap are marked ⚠; there the 
Smith must swap out a weaker citation or justify a cap change, and the 
Gardener prunes or re-evaluates the cap weekly. *Ledger reviews pending* 
counts SWAP/PRUNE decisions awaiting the Gardener's double-check.

**Staleness**: percentage of cited source notes whose `last_checked` 
frontmatter field is more than 90 days old. Matches the 
`[stale]` confidence tag defined in README.md.

**Δ7d**: line-count delta vs. the most recent commit from at least 7 
days ago. `n/a` means the repo (or this chapter) is younger than a week.

## Pipeline health

Workflow and queue status, regenerated with the table above. 
🔴 marks a failure streak at or above that workflow's alert threshold.

### Alerts

- ⚠ **Smith synthesis** has failed 28 run(s) in a row.
- ⚠ No release in 55 days.
- ⚠ 51 intake issue(s) waiting for the pipeline, oldest 83 days.

### Flow

| Signal | Value |
|---|---|
| Last guide content change | 2026-10-04 (62d ago) |
| Last release | guide-2026-10-11 · 2026-10-11 (55d ago) |
| Smith backlog (source notes not yet synthesized) | 0 (baseline 2026-12-05 (0d ago); 25 per run) |
| Open PRs (Smith in flight / needs-human / total) | 0 / 0 / 0 |
| Smith PRs abandoned after a retry | 0 |
| Ledger decisions awaiting Gardener review | 0 |

### Workflows

| Workflow | Last meaningful run | Last success | Failure streak |
|---|---|---|---|
| Daily Scanner | success · 2026-12-05 (0d ago) | 2026-12-05 (0d ago) | 0 |
| Source Processing Pipeline | success · 2026-12-05 (0d ago) | 2026-12-05 (0d ago) | 0 |
| Batch Miner | success · 2026-12-05 (0d ago) | 2026-12-05 (0d ago) | 0 |
| Smith synthesis | failure · 2026-12-05 (0d ago) | 2026-08-29 (98d ago) | 28 🔴 |
| Assayer (PR gate) | success · 2026-12-05 (0d ago) | 2026-12-05 (0d ago) | 0 |
| Contradiction Resolver | — | none in last 60 runs | 0 |
| Weekly Gardener | success · 2026-11-29 (6d ago) | 2026-11-29 (6d ago) | 0 |
| Herald weekly changelog | success · 2026-11-29 (6d ago) | 2026-11-29 (6d ago) | 0 |

### Issue queues

Open issues: **121**

| Queue | Open | Oldest |
|---|---|---|
| Intake: awaiting pre-screen | 51 | 2026-09-13 (83d ago) |
| Intake: passed pre-screen, awaiting triage | 3 | 2026-08-14 (113d ago) |
| Intake: queued for mining | 0 | — |
| Intake: stuck (sweep gave up) | 0 | — |
| Contradiction: awaiting assessment | 5 | 2026-07-17 (141d ago) |
| Contradiction: awaiting approval | 38 | 2026-07-06 (152d ago) |
| Contradiction: approved, awaiting resolution PR | 0 | — |
| Other | 24 | 2026-08-06 (121d ago) |
