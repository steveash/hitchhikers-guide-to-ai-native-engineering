# Guide Dashboard

_Generated 2026-12-06 (UTC) by `scripts/generate_dashboard.py`._

Content metrics for the living guide, plus pipeline health (see
[Pipeline health](#pipeline-health) below). Refreshed daily by
`.github/workflows/daily-scan.yml`.

| Chapter | Sources / cap | Ledger reviews pending | Oldest source | Stale % | Lines (Δ7d) |
|---|---|---|---|---|---|
| `guide/principles.md` | 30/40 | 2 | 2026-02-12 (`paper-gloaguen-agentsmd-effectiveness`) | 62% | 495 (n/a) |
| `guide/harness.md` | 39/40 | 1 | 2025-09-17 (`failure-claudemd-ignored-compaction`) | 72% | 1354 (n/a) |
| `guide/context.md` | 36/40 | 1 | 2025-12-27 (`blog-sankalp-claude-code-20`) | 66% | 1104 (n/a) |
| `guide/guardrails.md` | 35/40 | — | 2025-09-17 (`failure-claudemd-ignored-compaction`) | 75% | 950 (n/a) |
| `guide/interactive-sessions.md` | 16/40 | 1 | 2026-04-15 (`blog-anthropic-session-management-1m-context`) | 66% | 433 (n/a) |
| `guide/delegation.md` | 37/40 | 2 | 2026-02-26 (`blog-cursor-third-era`) | 83% | 942 (n/a) |
| `guide/multi-agent.md` | 32/40 | 2 | 2026-03-19 (`discussion-hn-ttal-multiagent-factory`) | 65% | 943 (n/a) |
| `guide/software-factories.md` | 30/40 | — | 2026-02-26 (`blog-cursor-third-era`) | 40% | 789 (n/a) |
| `guide/verification.md` | 38/40 | 3 | 2025-09-17 (`failure-claudemd-ignored-compaction`) | 62% | 1264 (n/a) |
| `guide/evals.md` | 37/40 | — | 2025-12-11 (`discussion-hn-autofix-hybrid-review`) | 54% | 956 (n/a) |
| `guide/security.md` | 39/40 | 1 | 2026-03-16 (`blog-cursor-security-agents`) | 48% | 991 (n/a) |
| `guide/economics.md` | 38/40 | 2 | 2025-11-06 (`paper-miller-speed-cost-quality`) | 65% | 1068 (n/a) |
| `guide/teams.md` | 39/40 | 2 | 2025-11-06 (`paper-miller-speed-cost-quality`) | 71% | 1003 (n/a) |
| `guide/ref-claude-code.md` | 37/40 | 1 | 2025-12-27 (`blog-sankalp-claude-code-20`) | 67% | 1159 (n/a) |
| `guide/ref-other-harnesses.md` | 23/40 | 1 | 2026-03-04 (`research-wasnotwas-context-compaction`) | 65% | 562 (n/a) |
| `guide/ref-github-agentic-workflows.md` | 11/40 | — | 2026-08-25 (`blog-ghaw-agent-of-the-day-2026-08-25`) | 81% | 555 (n/a) |
| `guide/no-longer-recommended.md` | 29/40 | — | 2025-11-06 (`paper-miller-speed-cost-quality`) | 58% | 550 (n/a) |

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

- ⚠ Smith backlog is 486 notes (> 100).
- ⚠ No release in 56 days.

### Flow

| Signal | Value |
|---|---|
| Last guide content change | 2026-12-06 (0d ago) |
| Last release | guide-2026-10-11 · 2026-10-11 (56d ago) |
| Smith backlog (source notes not yet synthesized) | 486 (baseline 2026-09-19 (78d ago); 25 per run) |
| Open PRs (Smith in flight / needs-human / total) | 0 / 0 / 2 |
| Smith PRs abandoned after a retry | 0 |
| Ledger decisions awaiting Gardener review | 19 |

### Workflows

| Workflow | Last meaningful run | Last success | Failure streak |
|---|---|---|---|
| Daily Scanner | failure · 2026-12-06 (0d ago) | 2026-12-05 (1d ago) | 1 |
| Source Processing Pipeline | success · 2026-12-06 (0d ago) | 2026-12-06 (0d ago) | 0 |
| Batch Miner | success · 2026-12-06 (0d ago) | 2026-12-06 (0d ago) | 0 |
| Smith synthesis | success · 2026-12-06 (0d ago) | 2026-12-06 (0d ago) | 0 |
| Assayer (PR gate) | success · 2026-12-06 (0d ago) | 2026-12-06 (0d ago) | 0 |
| Contradiction Resolver | — | none in last 60 runs | 0 |
| Weekly Gardener | success · 2026-12-06 (0d ago) | 2026-12-06 (0d ago) | 0 |
| Herald weekly changelog | success · 2026-11-29 (7d ago) | 2026-11-29 (7d ago) | 0 |
| Quartermaster (backlog) | success · 2026-12-05 (1d ago) | 2026-12-05 (1d ago) | 0 |

### Issue queues

Open issues: **140**

| Queue | Open | Oldest |
|---|---|---|
| Intake: awaiting pre-screen | 1 | 2026-12-06 (0d ago) |
| Intake: passed pre-screen, awaiting triage | 0 | — |
| Intake: queued for mining | 49 | 2026-12-06 (0d ago) |
| Intake: stuck (sweep gave up) | 0 | — |
| Contradiction: awaiting assessment | 0 | — |
| Contradiction: awaiting approval | 3 | 2026-07-12 (147d ago) |
| Contradiction: approved, awaiting resolution PR | 85 | 2026-05-11 (209d ago) |
| Other | 2 | 2026-08-06 (122d ago) |
