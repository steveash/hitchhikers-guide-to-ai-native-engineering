# Guide Dashboard

_Generated 2026-12-06 (UTC) by `scripts/generate_dashboard.py`._

Content metrics for the living guide, plus pipeline health (see
[Pipeline health](#pipeline-health) below). Refreshed daily by
`.github/workflows/daily-scan.yml`.

| Chapter | Sources / cap | Ledger reviews pending | Oldest source | Newest source | Recent sources | Aging sections | Stale % | Lines (Δ7d) |
|---|---|---|---|---|---|---|---|---|
| `guide/principles.md` | 30/50 | 2 | 2026-02-12 (`paper-gloaguen-agentsmd-effectiveness`) | 2026-12-02 | 9 | 0 of 6 | 62% | 495 (n/a) |
| `guide/harness.md` | 39/50 | 1 | 2025-09-17 (`failure-claudemd-ignored-compaction`) | 2026-11-23 | 7 | 0 of 10 | 72% | 1354 (n/a) |
| `guide/context.md` | 36/50 | 1 | 2025-12-27 (`blog-sankalp-claude-code-20`) | 2026-11-24 | 12 | 1 of 7 | 66% | 1104 (n/a) |
| `guide/guardrails.md` | 35/50 | — | 2025-09-17 (`failure-claudemd-ignored-compaction`) | 2026-11-23 | 8 | 0 of 6 | 75% | 950 (n/a) |
| `guide/interactive-sessions.md` | 16/50 | 1 | 2026-04-15 (`blog-anthropic-session-management-1m-context`) | 2026-11-05 | 3 | 0 of 6 | 66% | 433 (n/a) |
| `guide/delegation.md` | 37/50 | 2 | 2026-02-26 (`blog-cursor-third-era`) | 2026-11-23 | 6 | 0 of 6 | 83% | 942 (n/a) |
| `guide/multi-agent.md` | 32/50 | 2 | 2026-03-19 (`discussion-hn-ttal-multiagent-factory`) | 2026-11-09 | 11 | 0 of 10 | 65% | 943 (n/a) |
| `guide/software-factories.md` | 30/50 | — | 2026-02-26 (`blog-cursor-third-era`) | 2026-12-03 | 15 | 0 of 8 | 40% | 789 (n/a) |
| `guide/verification.md` | 38/50 | 3 | 2025-09-17 (`failure-claudemd-ignored-compaction`) | 2026-12-01 | 14 | 1 of 7 | 62% | 1264 (n/a) |
| `guide/evals.md` | 37/50 | — | 2025-12-11 (`discussion-hn-autofix-hybrid-review`) | 2026-11-23 | 13 | 0 of 8 | 54% | 956 (n/a) |
| `guide/security.md` | 39/50 | 1 | 2026-03-16 (`blog-cursor-security-agents`) | 2026-12-03 | 18 | 0 of 6 | 48% | 991 (n/a) |
| `guide/economics.md` | 38/50 | 2 | 2025-11-06 (`paper-miller-speed-cost-quality`) | 2026-12-03 | 12 | 0 of 9 | 65% | 1068 (n/a) |
| `guide/teams.md` | 39/50 | 2 | 2025-11-06 (`paper-miller-speed-cost-quality`) | 2026-12-02 | 10 | 0 of 9 | 71% | 1003 (n/a) |
| `guide/ref-claude-code.md` | 37/50 | 1 | 2025-12-27 (`blog-sankalp-claude-code-20`) | 2026-11-24 | 11 | 0 of 18 | 67% | 1159 (n/a) |
| `guide/ref-other-harnesses.md` | 23/50 | 1 | 2026-03-04 (`research-wasnotwas-context-compaction`) | 2026-11-16 | 8 | 2 of 8 | 65% | 562 (n/a) |
| `guide/ref-github-agentic-workflows.md` | 11/50 | — | 2026-08-25 (`blog-ghaw-agent-of-the-day-2026-08-25`) | 2026-11-06 | 1 | 0 of 3 | 81% | 555 (n/a) |
| `guide/no-longer-recommended.md` | 29/50 | — | 2025-11-06 (`paper-miller-speed-cost-quality`) | 2026-11-23 | 9 | — | 58% | 550 (n/a) |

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

4 of 127 sections are aging: the newest source they cite is more than 180 days old, or at least 60% of their citations are graded `[stale]`. Sections with fewer than three citations are not judged. An aging section is a prompt to look for newer evidence, not proof that its advice is wrong.

| Page | Section | Citations | Newest source | Stale citations |
|---|---|---|---|---|
| `guide/context.md` | Principle 6: Scope Context per Query | 4 | 2026-04-08 (242d) | 100% |
| `guide/ref-other-harnesses.md` | Compaction Quality Varies by Harness | 10 | 2026-08-05 (123d) | 70% |
| `guide/verification.md` | Architectural Verification: Separate Reasoning from Computation | 4 | 2026-04-30 (220d) | 0% |
| `guide/ref-other-harnesses.md` | Cursor Bugbot Effort Levels | 4 | 2026-05-11 (209d) | 0% |

## Coverage candidates

Phrases that recur in the titles and claim headings of source notes published in the last 180 days (1094 notes, 210 of them cited somewhere in the guide) and that the guide rarely uses. These are leads, not findings: the list includes product names and topics the guide covers under other words. The Gardener triages it weekly against `docs/GUIDE-STRUCTURE.md`; a maintainer decides whether a real gap needs a new section or page. Silence a phrase with `guide.coverage.ignore_terms` in `hitchhiker.config.json`.

| Phrase | Recent notes | Of those, cited | Uses in guide | Newest example |
|---|---|---|---|---|
| open-weight models | 39 | 8 | 3 | `blog-thoughtworks-moore-singleton-mahajani-strategic-capability-ownership` |
| copilot app | 34 | 4 | 6 | `docs-github-copilot-team-default-plugins` |
| agent sessions | 33 | 4 | 4 | `blog-google-abfs-massive-git-repositories` |
| model selection | 21 | 2 | 0 | `docs-ghaw-automatic-model-selection-specification` |
| chatgpt work | 20 | 1 | 0 | `blog-openai-oracle-chatgpt-codex-case-study` |
| feedback loop | 20 | 7 | 1 | `blog-thoughtworks-wang-context-development-lifecycle` |
| github copilot app | 20 | 3 | 2 | `docs-github-copilot-enterprise-managed-settings-enforcement-oct2026` |
| reasoning traces | 20 | 1 | 0 | `blog-latentspace-naiveai-speed-verbosity-review` |
| safe outputs | 20 | 1 | 4 | `blog-ghaw-agent-of-the-day-2026-11-23` |
| model routing | 16 | 4 | 0 | `blog-ghaw-weekly-2026-11-30` |
| local models | 15 | 2 | 0 | `blog-pragmaticengineer-orosz-nadella-software-engineering-after-cheap-code` |
| copilot chat | 14 | 1 | 0 | `docs-github-copilot-vs-september-2026` |
| claude cowork | 13 | 2 | 0 | `blog-anthropic-cowork-chat-merger` |
| decision models | 13 | 1 | 0 | `blog-pragmaticengineer-orosz-nadella-software-engineering-after-cheap-code` |
| jetbrains ides | 13 | 1 | 0 | `blog-jetbrains-air-in-ides-ga` |

_4 more; run `python3 scripts/coverage_report.py` for all._

## Pipeline health

Workflow and queue status, regenerated with the table above. 
🔴 marks a failure streak at or above that workflow's alert threshold.

### Alerts

- ⚠ Smith backlog is 477 notes (> 100).

### Flow

| Signal | Value |
|---|---|
| Last guide content change | 2026-12-06 (0d ago) |
| Last release | guide-2026-12-06 · 2026-12-06 (0d ago) |
| Smith backlog (source notes not yet synthesized) | 477 (baseline 2026-09-23 (74d ago); 25 per run) |
| Open PRs (Smith in flight / needs-human / total) | 0 / 0 / 0 |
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
| Contradiction Resolver | failure · 2026-12-06 (0d ago) | 2026-12-06 (0d ago) | 1 |
| Weekly Gardener | success · 2026-12-06 (0d ago) | 2026-12-06 (0d ago) | 0 |
| Herald weekly changelog | success · 2026-12-06 (0d ago) | 2026-12-06 (0d ago) | 0 |
| Quartermaster (backlog) | success · 2026-12-05 (1d ago) | 2026-12-05 (1d ago) | 0 |

### Issue queues

Open issues: **146**

| Queue | Open | Oldest |
|---|---|---|
| Intake: awaiting pre-screen | 0 | — |
| Intake: passed pre-screen, awaiting triage | 0 | — |
| Intake: queued for mining | 55 | 2026-12-06 (0d ago) |
| Intake: stuck (sweep gave up) | 0 | — |
| Contradiction: awaiting assessment | 0 | — |
| Contradiction: awaiting approval | 4 | 2026-07-12 (147d ago) |
| Contradiction: approved, awaiting resolution PR | 85 | 2026-05-11 (209d ago) |
| Other | 2 | 2026-08-06 (122d ago) |
