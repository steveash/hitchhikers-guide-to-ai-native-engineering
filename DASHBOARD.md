# Guide Dashboard

_Generated 2026-12-07 (UTC) by `scripts/generate_dashboard.py`._

Content metrics for the living guide, plus pipeline health (see
[Pipeline health](#pipeline-health) below). Refreshed daily by
`.github/workflows/daily-scan.yml`.

| Chapter | Sources / cap | Ledger reviews pending | Oldest source | Newest source | Recent sources | Aging sections | Stale % | Lines (Δ7d) |
|---|---|---|---|---|---|---|---|---|
| `guide/principles.md` | 30/50 | 2 | 2026-02-12 (`paper-gloaguen-agentsmd-effectiveness`) | 2026-12-02 | 8 | 0 of 6 | 62% | 493 (n/a) |
| `guide/harness.md` | 39/50 | 1 | 2025-09-17 (`failure-claudemd-ignored-compaction`) | 2026-11-23 | 7 | 0 of 10 | 72% | 1354 (n/a) |
| `guide/context.md` | 37/50 | 1 | 2025-12-27 (`blog-sankalp-claude-code-20`) | 2026-11-24 | 13 | 1 of 7 | 64% | 1126 (n/a) |
| `guide/guardrails.md` | 41/50 | — | 2025-09-17 (`failure-claudemd-ignored-compaction`) | 2026-11-23 | 13 | 0 of 6 | 64% | 1068 (n/a) |
| `guide/interactive-sessions.md` | 16/50 | 1 | 2026-04-15 (`blog-anthropic-session-management-1m-context`) | 2026-11-05 | 3 | 0 of 6 | 66% | 433 (n/a) |
| `guide/delegation.md` | 37/50 | 2 | 2026-02-26 (`blog-cursor-third-era`) | 2026-11-23 | 6 | 0 of 6 | 83% | 942 (n/a) |
| `guide/multi-agent.md` | 33/50 | 2 | 2026-03-19 (`discussion-hn-ttal-multiagent-factory`) | 2026-11-09 | 12 | 0 of 10 | 63% | 975 (n/a) |
| `guide/software-factories.md` | 30/50 | — | 2026-02-26 (`blog-cursor-third-era`) | 2026-12-03 | 14 | 0 of 8 | 40% | 789 (n/a) |
| `guide/verification.md` | 39/50 | 3 | 2025-09-17 (`failure-claudemd-ignored-compaction`) | 2026-12-01 | 14 | 1 of 7 | 60% | 1287 (n/a) |
| `guide/evals.md` | 39/50 | 1 | 2025-12-11 (`discussion-hn-autofix-hybrid-review`) | 2026-11-23 | 14 | 0 of 8 | 53% | 1004 (n/a) |
| `guide/security.md` | 39/50 | 1 | 2026-03-16 (`blog-cursor-security-agents`) | 2026-12-03 | 18 | 0 of 6 | 48% | 991 (n/a) |
| `guide/economics.md` | 39/50 | 2 | 2025-11-06 (`paper-miller-speed-cost-quality`) | 2026-12-03 | 11 | 0 of 9 | 64% | 1052 (n/a) |
| `guide/teams.md` | 40/50 | 2 | 2025-11-06 (`paper-miller-speed-cost-quality`) | 2026-12-02 | 10 | 0 of 9 | 70% | 1035 (n/a) |
| `guide/ref-claude-code.md` | 40/50 | 1 | 2025-12-27 (`blog-sankalp-claude-code-20`) | 2026-12-04 | 12 | 0 of 18 | 62% | 1148 (n/a) |
| `guide/ref-other-harnesses.md` | 24/50 | 1 | 2026-03-04 (`research-wasnotwas-context-compaction`) | 2026-11-16 | 9 | 2 of 8 | 62% | 593 (n/a) |
| `guide/ref-github-agentic-workflows.md` | 12/50 | — | 2026-08-25 (`blog-ghaw-agent-of-the-day-2026-08-25`) | 2026-11-06 | 2 | 0 of 7 (4 lack publication dates) | 75% | 585 (n/a) |
| `guide/no-longer-recommended.md` | 30/50 | — | 2025-11-06 (`paper-miller-speed-cost-quality`) | 2026-11-23 | 8 | — | 56% | 569 (n/a) |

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

**Recent sources**: cited source notes published in the last 90 days. **Aging sections**: see 
[Section freshness](#section-freshness).

## Section freshness

4 of 131 sections are aging: the newest source they cite is more than 180 days old, or at least 60% of their citations are graded `[stale]`. Sections with fewer than three citations are not judged. An aging section is a prompt to look for newer evidence, not proof that its advice is wrong.

4 assessed sections lack publication dates. Only their stale-citation share could be evaluated.

- `guide/ref-github-agentic-workflows.md` — Multi-Repo Coordination Topologies (newest source check: 2026-08-29)
- `guide/ref-github-agentic-workflows.md` — Distributing Harness Improvements Across Repos (newest source check: 2026-05-02)
- `guide/ref-github-agentic-workflows.md` — Sanitized Input: `steps.sanitized.outputs.text` (newest source check: 2026-05-01)
- `guide/ref-github-agentic-workflows.md` — Cost Management (newest source check: 2026-05-25)

| Page | Section | Citations | Newest source | Stale citations |
|---|---|---|---|---|
| `guide/context.md` | Principle 6: Scope Context per Query | 4 | 2026-04-08 (243d) | 100% |
| `guide/ref-other-harnesses.md` | Compaction Quality Varies by Harness | 10 | 2026-08-05 (124d) | 70% |
| `guide/verification.md` | Architectural Verification: Separate Reasoning from Computation | 4 | 2026-04-30 (221d) | 0% |
| `guide/ref-other-harnesses.md` | Cursor Bugbot Effort Levels | 4 | 2026-05-11 (210d) | 0% |

## Coverage candidates

Phrases that recur in the titles and claim headings of source notes published in the last 180 days (1088 notes, 221 of them cited somewhere in the guide) and that the guide rarely uses. These are leads, not findings: the list includes product names and topics the guide covers under other words. The Gardener triages it weekly against `docs/GUIDE-STRUCTURE.md`; a maintainer decides whether a real gap needs a new section or page. Silence a phrase with `guide.coverage.ignore_terms` in `hitchhiker.config.json`.

| Phrase | Recent notes | Of those, cited | Uses in guide | Newest example |
|---|---|---|---|---|
| open-weight models | 40 | 7 | 3 | `blog-thoughtworks-moore-singleton-mahajani-strategic-capability-ownership` |
| chatgpt work | 20 | 1 | 0 | `blog-openai-oracle-chatgpt-codex-case-study` |
| feedback loop | 20 | 7 | 1 | `blog-thoughtworks-wang-context-development-lifecycle` |
| model selection | 20 | 1 | 0 | `docs-ghaw-automatic-model-selection-specification` |
| reasoning traces | 20 | 1 | 0 | `blog-latentspace-naiveai-speed-verbosity-review` |
| model routing | 16 | 4 | 0 | `blog-ghaw-weekly-2026-11-30` |
| local models | 15 | 2 | 0 | `blog-pragmaticengineer-orosz-nadella-software-engineering-after-cheap-code` |
| claude cowork | 13 | 2 | 0 | `blog-anthropic-cowork-chat-merger` |
| decision models | 13 | 1 | 0 | `blog-pragmaticengineer-orosz-nadella-software-engineering-after-cheap-code` |
| jetbrains ides | 13 | 1 | 0 | `blog-jetbrains-air-in-ides-ga` |
| copilot model | 12 | 0 | 0 | `docs-github-copilot-oct2026-model-deprecations` |
| ai engineer | 8 | 3 | 0 | `blog-latentspace-macmanus-codex-new-ways-of-working` |
| claude platform | 8 | 2 | 0 | `blog-anthropic-message-threads` |
| gemini enterprise | 8 | 1 | 1 | `blog-google-cloud-run-mcp-gemini-enterprise-private` |

## Pipeline health

Workflow and queue status, regenerated with the table above. 
🔴 marks a failure streak at or above that workflow's alert threshold.

### Alerts

- ⚠ Smith backlog is 353 notes (> 100).
- ⚠ 2 open PR(s) labeled `needs-human`.

### Flow

| Signal | Value |
|---|---|
| Last guide content change | 2026-12-07 (0d ago) |
| Last release | guide-2026-12-06 · 2026-12-06 (1d ago) |
| Smith backlog (source notes not yet synthesized) | 353 (baseline 2026-10-10 (58d ago); 25 per run) |
| Open PRs (Smith in flight / needs-human / total) | 0 / 2 / 4 |
| Smith PRs abandoned after a retry | 0 |
| Ledger decisions awaiting Gardener review | 20 |

### Workflows

| Workflow | Last meaningful run | Last success | Failure streak |
|---|---|---|---|
| Daily Scanner | failure · 2026-12-06 (1d ago) | 2026-12-05 (2d ago) | 1 |
| Source Processing Pipeline | success · 2026-12-07 (0d ago) | 2026-12-07 (0d ago) | 0 |
| Batch Miner | success · 2026-12-07 (0d ago) | 2026-12-07 (0d ago) | 0 |
| Smith synthesis | success · 2026-12-07 (0d ago) | 2026-12-07 (0d ago) | 0 |
| Assayer (PR gate) | success · 2026-12-07 (0d ago) | 2026-12-07 (0d ago) | 0 |
| Contradiction Resolver | — | none in last 60 runs | 0 |
| Weekly Gardener | success · 2026-12-06 (1d ago) | 2026-12-06 (1d ago) | 0 |
| Herald weekly changelog | success · 2026-12-06 (1d ago) | 2026-12-06 (1d ago) | 0 |
| Quartermaster (backlog) | success · 2026-12-05 (2d ago) | 2026-12-05 (2d ago) | 0 |

### Issue queues

Open issues: **124**

| Queue | Open | Oldest |
|---|---|---|
| Intake: awaiting pre-screen | 0 | — |
| Intake: passed pre-screen, awaiting triage | 1 | 2026-12-07 (0d ago) |
| Intake: queued for mining | 32 | 2026-12-06 (1d ago) |
| Intake: stuck (sweep gave up) | 0 | — |
| Contradiction: awaiting assessment | 0 | — |
| Contradiction: awaiting approval | 4 | 2026-07-12 (148d ago) |
| Contradiction: approved, awaiting resolution PR | 85 | 2026-05-11 (210d ago) |
| Other | 2 | 2026-08-06 (123d ago) |
