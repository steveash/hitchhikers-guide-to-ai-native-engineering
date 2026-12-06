# Guide Dashboard

_Generated 2026-12-06 (UTC) by `scripts/generate_dashboard.py`._

Content metrics for the living guide, plus pipeline health (see
[Pipeline health](#pipeline-health) below). Refreshed daily by
`.github/workflows/daily-scan.yml`.

| Chapter | Sources / cap | Ledger reviews pending | Oldest source | Stale % | Lines (Δ7d) |
|---|---|---|---|---|---|
| `guide/principles.md` | 11/40 | — | 2025-12-02 (`research-anthropic-ai-transforming-work`) | 88% | 346 (n/a) |
| `guide/harness.md` | 23/40 | — | 2025-09-17 (`failure-claudemd-ignored-compaction`) | 85% | 1366 (n/a) |
| `guide/context.md` | 18/40 | — | 2025-12-27 (`blog-sankalp-claude-code-20`) | 94% | 1301 (n/a) |
| `guide/guardrails.md` | 18/40 | — | 2025-09-17 (`failure-claudemd-ignored-compaction`) | 94% | 709 (n/a) |
| `guide/interactive-sessions.md` | 6/40 | — | 2026-03-26 (`blog-addyosmani-code-agent-orchestra`) | 100% | 283 (n/a) |
| `guide/delegation.md` | 6/40 | — | 2026-03-09 (`discussion-hn-agentic-coding-jobs`) | 100% | 278 (n/a) |
| `guide/multi-agent.md` | 8/40 | — | 2026-03-19 (`discussion-hn-ttal-multiagent-factory`) | 100% | 502 (n/a) |
| `guide/software-factories.md` | 0/40 | — | — | 0% | 32 (n/a) |
| `guide/verification.md` | 34/40 | — | 2025-09-17 (`failure-claudemd-ignored-compaction`) | 87% | 1177 (n/a) |
| `guide/evals.md` | 10/40 | — | 2026-04-08 (`blog-anthropic-carta-healthcare-context-engineering`) | 60% | 371 (n/a) |
| `guide/security.md` | 14/40 | — | 2026-03-16 (`blog-cursor-security-agents`) | 92% | 487 (n/a) |
| `guide/economics.md` | 17/40 | — | 2025-11-06 (`paper-miller-speed-cost-quality`) | 88% | 562 (n/a) |
| `guide/teams.md` | 21/40 | — | 2025-11-06 (`paper-miller-speed-cost-quality`) | 95% | 1199 (n/a) |
| `guide/ref-claude-code.md` | 5/40 | — | 2025-12-27 (`blog-sankalp-claude-code-20`) | 100% | 128 (n/a) |
| `guide/ref-other-harnesses.md` | 2/40 | — | 2026-03-04 (`research-wasnotwas-context-compaction`) | 100% | 128 (n/a) |
| `guide/ref-github-agentic-workflows.md` | 3/40 | — | — | 100% | 168 (n/a) |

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

- ⚠ Smith backlog is 464 notes (> 100).
- ⚠ No release in 56 days.

### Flow

| Signal | Value |
|---|---|
| Last guide content change | 2026-12-06 (0d ago) |
| Last release | guide-2026-10-11 · 2026-10-11 (56d ago) |
| Smith backlog (source notes not yet synthesized) | 464 (baseline 2026-09-19 (78d ago); 25 per run) |
| Open PRs (Smith in flight / needs-human / total) | 0 / 0 / 2 |
| Smith PRs abandoned after a retry | 0 |
| Ledger decisions awaiting Gardener review | 0 |

### Workflows

| Workflow | Last meaningful run | Last success | Failure streak |
|---|---|---|---|
| Daily Scanner | failure · 2026-12-06 (0d ago) | 2026-12-05 (1d ago) | 1 |
| Source Processing Pipeline | success · 2026-12-06 (0d ago) | 2026-12-06 (0d ago) | 0 |
| Batch Miner | success · 2026-12-06 (0d ago) | 2026-12-06 (0d ago) | 0 |
| Smith synthesis | success · 2026-12-06 (0d ago) | 2026-12-06 (0d ago) | 0 |
| Assayer (PR gate) | success · 2026-12-06 (0d ago) | 2026-12-06 (0d ago) | 0 |
| Contradiction Resolver | success · 2026-12-06 (0d ago) | 2026-12-06 (0d ago) | 0 |
| Weekly Gardener | success · 2026-12-05 (1d ago) | 2026-12-05 (1d ago) | 0 |
| Herald weekly changelog | success · 2026-11-29 (7d ago) | 2026-11-29 (7d ago) | 0 |
| Quartermaster (backlog) | success · 2026-12-05 (1d ago) | 2026-12-05 (1d ago) | 0 |

### Issue queues

Open issues: **93**

| Queue | Open | Oldest |
|---|---|---|
| Intake: awaiting pre-screen | 0 | — |
| Intake: passed pre-screen, awaiting triage | 0 | — |
| Intake: queued for mining | 3 | 2026-09-13 (84d ago) |
| Intake: stuck (sweep gave up) | 0 | — |
| Contradiction: awaiting assessment | 0 | — |
| Contradiction: awaiting approval | 3 | 2026-07-12 (147d ago) |
| Contradiction: approved, awaiting resolution PR | 85 | 2026-05-11 (209d ago) |
| Other | 2 | 2026-08-06 (122d ago) |
