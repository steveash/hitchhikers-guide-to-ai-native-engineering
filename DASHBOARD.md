# Guide Dashboard

_Generated 2027-01-02 (UTC) by `scripts/generate_dashboard.py`._

Content metrics for the living guide, plus pipeline health (see
[Pipeline health](#pipeline-health) below). Refreshed daily by
`.github/workflows/daily-scan.yml`.

| Chapter | Sources / cap | Ledger reviews pending | Oldest source | Newest source | Recent sources | Aging sections | Stale % | Lines (Δ7d) |
|---|---|---|---|---|---|---|---|---|
| `guide/principles.md` | 32/50 | — | 2026-01-28 (`paper-lulla-agentsmd-efficiency`) | 2026-12-08 | 7 | 0 of 6 | 74% | 533 (+0) |
| `guide/harness.md` | 48/50 | — | 2025-09-17 (`failure-claudemd-ignored-compaction`) | 2026-12-21 | 9 | 1 of 10 | 71% | 1561 (+0) |
| `guide/context.md` | 42/50 | — | 2025-12-27 (`blog-sankalp-claude-code-20`) | 2026-12-11 | 11 | 1 of 7 | 64% | 1221 (+0) |
| `guide/guardrails.md` | 49/50 | — | 2026-03-28 (`failure-hooks-enforcement-2k`) | 2026-12-22 | 13 | 0 of 6 | 65% | 1417 (+2) |
| `guide/interactive-sessions.md` | 19/50 | — | 2026-04-15 (`blog-anthropic-session-management-1m-context`) | 2026-12-08 | 5 | 1 of 6 | 72% | 544 (+0) |
| `guide/delegation.md` | 39/50 | — | 2026-02-26 (`blog-cursor-third-era`) | 2026-12-25 | 7 | 0 of 6 | 79% | 988 (+30) |
| `guide/multi-agent.md` | 41/50 | — | 2026-01-14 (`blog-cursor-scaling-long-running-autonomous-coding`) | 2026-12-09 | 10 | 0 of 10 | 58% | 1152 (+0) |
| `guide/software-factories.md` | 42/50 | — | 2025-12-09 (`blog-spotify-honk-feedback-loops-verifiers-judge`) | 2026-12-27 | 16 | 0 of 8 | 40% | 1010 (+12) |
| `guide/verification.md` | 49/50 | — | 2025-12-09 (`blog-spotify-honk-feedback-loops-verifiers-judge`) | 2026-12-27 | 22 | 1 of 7 | 44% | 1651 (+5) |
| `guide/evals.md` | 48/50 | — | 2026-03-24 (`paper-zhang-c-crab-code-review-agent-benchmark`) | 2026-12-21 | 20 | 0 of 8 | 45% | 1406 (+6) |
| `guide/security.md` | 49/50 | — | 2026-01-14 (`failure-cursor-allowlist-env-var-bypass-cve-2026-22708`) | 2026-12-21 | 20 | 0 of 6 | 46% | 1300 (+26) |
| `guide/economics.md` | 49/50 | — | 2025-11-06 (`paper-miller-speed-cost-quality`) | 2026-12-23 | 16 | 0 of 9 | 61% | 1259 (+32) |
| `guide/teams.md` | 46/50 | — | 2025-11-06 (`paper-miller-speed-cost-quality`) | 2026-12-17 | 8 | 0 of 9 | 73% | 1167 (+0) |
| `guide/ref-claude-code.md` | 48/50 | — | 2025-12-27 (`blog-sankalp-claude-code-20`) | 2026-12-21 | 13 | 1 of 19 | 56% | 1397 (+11) |
| `guide/ref-other-harnesses.md` | 31/50 | — | 2026-03-04 (`research-wasnotwas-context-compaction`) | 2026-12-17 | 9 | 3 of 11 | 64% | 865 (+53) |
| `guide/ref-github-agentic-workflows.md` | 27/50 | — | 2026-08-25 (`blog-ghaw-agent-of-the-day-2026-08-25`) | 2026-12-29 | 15 | 1 of 10 (2 lack publication dates) | 37% | 1017 (+33) |
| `guide/no-longer-recommended.md` | 30/50 | — | 2025-11-06 (`paper-miller-speed-cost-quality`) | 2026-11-23 | 6 | — | 76% | 569 (+0) |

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

9 of 138 sections are aging: the newest source they cite is more than 180 days old, or at least 60% of their citations are graded `[stale]`. Sections with fewer than three citations are not judged. An aging section is a prompt to look for newer evidence, not proof that its advice is wrong.

2 assessed sections lack publication dates. Only their stale-citation share could be evaluated.

- `guide/ref-github-agentic-workflows.md` — Multi-Repo Coordination Topologies (newest source check: 2026-08-29)
- `guide/ref-github-agentic-workflows.md` — Sanitized Input: `steps.sanitized.outputs.text` (newest source check: 2026-05-01)

| Page | Section | Citations | Newest source | Stale citations |
|---|---|---|---|---|
| `guide/context.md` | Principle 6: Scope Context per Query | 4 | 2026-04-08 (269d) | 100% |
| `guide/verification.md` | Architectural Verification: Separate Reasoning from Computation | 4 | 2026-04-30 (247d) | 100% |
| `guide/ref-github-agentic-workflows.md` | Sanitized Input: `steps.sanitized.outputs.text` | 4 | unknown | 100% |
| `guide/ref-other-harnesses.md` | Compaction Quality Varies by Harness | 10 | 2026-08-05 (150d) | 70% |
| `guide/interactive-sessions.md` | What to Carry Over | 5 | 2026-11-05 (58d) | 60% |
| `guide/harness.md` | Keeping Rules in Force Through a Long Session | 4 | 2026-06-18 (198d) | 50% |
| `guide/ref-claude-code.md` | Where Customization Lives | 10 | 2026-06-18 (198d) | 10% |
| `guide/ref-other-harnesses.md` | Cursor Bugbot Effort Levels | 4 | 2026-05-11 (236d) | 0% |
| `guide/ref-other-harnesses.md` | Session and Key Spend Limits | 7 | 2026-07-01 (185d) | 0% |

## Coverage candidates

Phrases that recur in the titles and claim headings of source notes published in the last 180 days (1077 notes, 280 of them cited somewhere in the guide) and that the guide rarely uses. These are leads, not findings: the list includes product names and topics the guide covers under other words. The Gardener triages it weekly against `docs/GUIDE-STRUCTURE.md`; a maintainer decides whether a real gap needs a new section or page. Silence a phrase with `guide.coverage.ignore_terms` in `hitchhiker.config.json`.

| Phrase | Recent notes | Of those, cited | Uses in guide | Newest example |
|---|---|---|---|---|
| open-weight models | 35 | 7 | 3 | `blog-thoughtworks-jiang-open-weight-models-software-delivery` |
| chatgpt work | 21 | 1 | 0 | `blog-openai-gilbert-tobin-ceo-qa-nickless` |
| reasoning traces | 21 | 1 | 0 | `blog-openai-combatting-adversarial-distillation` |
| local models | 12 | 2 | 0 | `blog-simonwillison-datasette-llama-server-local-llms` |
| claude cowork | 11 | 2 | 0 | `blog-anthropic-cowork-chat-merger` |
| jetbrains ides | 10 | 1 | 0 | `blog-jetbrains-air-in-ides-ga` |
| programming language | 9 | 1 | 0 | `blog-ghuntley-quine-9502-languages` |
| code search | 8 | 0 | 1 | `blog-sourcegraph-dorfman-escape2shell-cve-2026-128988-find-php-shell-escaping` |
| copilot models | 8 | 0 | 0 | `docs-github-copilot-oct2026-model-deprecations` |
| frontier intelligence | 8 | 0 | 0 | `blog-openai-demand-for-frontier-intelligence` |

## Pipeline health

Workflow and queue status, regenerated with the table above. 
🔴 marks a failure streak at or above that workflow's alert threshold.

### Alerts

- ⚠ **Contradiction Resolver** has failed 16 run(s) in a row.
- ⚠ 1 Smith PR(s) labeled `synthesis-abandoned`: their notes failed review twice.
- ⚠ 2 open PR(s) labeled `needs-human`.

### Flow

| Signal | Value |
|---|---|
| Last guide content change | 2026-12-31 (2d ago) |
| Last release | guide-2026-12-27 · 2026-12-27 (6d ago) |
| Smith backlog (source notes not yet synthesized) | 17 (baseline 2026-12-28 (5d ago); 25 per run) |
| Open PRs (Smith in flight / needs-human / total) | 0 / 2 / 4 |
| Smith PRs abandoned after a retry | 1 |
| Ledger decisions awaiting Gardener review | 0 |

### Workflows

| Workflow | Last meaningful run | Last success | Failure streak |
|---|---|---|---|
| Daily Scanner | success · 2027-01-01 (1d ago) | 2027-01-01 (1d ago) | 0 |
| Source Processing Pipeline | success · 2027-01-02 (0d ago) | 2027-01-02 (0d ago) | 0 |
| Batch Miner | success · 2027-01-02 (0d ago) | 2027-01-02 (0d ago) | 0 |
| Smith synthesis | success · 2027-01-02 (0d ago) | 2027-01-02 (0d ago) | 0 |
| Assayer (PR gate) | success · 2027-01-01 (1d ago) | 2027-01-01 (1d ago) | 0 |
| Contradiction Resolver | failure · 2027-01-02 (0d ago) | none in last 60 runs | 16 🔴 |
| Weekly Gardener | success · 2026-12-27 (6d ago) | 2026-12-27 (6d ago) | 0 |
| Herald weekly changelog | success · 2026-12-27 (6d ago) | 2026-12-27 (6d ago) | 0 |
| Quartermaster (backlog) | success · 2026-12-28 (5d ago) | 2026-12-28 (5d ago) | 0 |

### Issue queues

Open issues: **98**

| Queue | Open | Oldest |
|---|---|---|
| Intake: awaiting pre-screen | 0 | — |
| Intake: passed pre-screen, awaiting triage | 0 | — |
| Intake: queued for mining | 3 | 2027-01-02 (0d ago) |
| Intake: stuck (sweep gave up) | 0 | — |
| Contradiction: awaiting assessment | 0 | — |
| Contradiction: awaiting approval | 5 | 2026-07-12 (174d ago) |
| Contradiction: approved, awaiting resolution PR | 86 | 2026-05-11 (236d ago) |
| Other | 4 | 2026-08-06 (149d ago) |
