# Guide Dashboard

_Generated 2026-12-12 (UTC) by `scripts/generate_dashboard.py`._

Content metrics for the living guide, plus pipeline health (see
[Pipeline health](#pipeline-health) below). Refreshed daily by
`.github/workflows/daily-scan.yml`.

| Chapter | Sources / cap | Ledger reviews pending | Oldest source | Newest source | Recent sources | Aging sections | Stale % | Lines (Δ7d) |
|---|---|---|---|---|---|---|---|---|
| `guide/principles.md` | 31/50 | 2 | 2026-01-28 (`paper-lulla-agentsmd-efficiency`) | 2026-12-02 | 8 | 0 of 6 | 63% | 499 (n/a) |
| `guide/harness.md` | 44/50 | 1 | 2025-09-17 (`failure-claudemd-ignored-compaction`) | 2026-11-23 | 10 | 0 of 10 | 69% | 1477 (n/a) |
| `guide/context.md` | 39/50 | 1 | 2025-12-27 (`blog-sankalp-claude-code-20`) | 2026-11-24 | 14 | 1 of 7 | 61% | 1181 (n/a) |
| `guide/guardrails.md` | 49/50 | — | 2025-09-17 (`failure-claudemd-ignored-compaction`) | 2026-12-08 | 17 | 0 of 6 | 55% | 1296 (n/a) |
| `guide/interactive-sessions.md` | 19/50 | 1 | 2026-04-15 (`blog-anthropic-session-management-1m-context`) | 2026-12-08 | 6 | 0 of 6 | 55% | 544 (n/a) |
| `guide/delegation.md` | 38/50 | 2 | 2026-02-26 (`blog-cursor-third-era`) | 2026-11-23 | 7 | 0 of 6 | 81% | 958 (n/a) |
| `guide/multi-agent.md` | 39/50 | 2 | 2026-01-14 (`blog-cursor-scaling-long-running-autonomous-coding`) | 2026-11-09 | 12 | 0 of 10 | 56% | 1075 (n/a) |
| `guide/software-factories.md` | 40/50 | — | 2025-12-09 (`blog-spotify-honk-feedback-loops-verifiers-judge`) | 2026-12-08 | 17 | 0 of 8 | 35% | 960 (n/a) |
| `guide/verification.md` | 50/50 ⚠ | 3 | 2025-09-17 (`failure-claudemd-ignored-compaction`) | 2026-12-01 | 22 | 1 of 7 | 48% | 1580 (n/a) |
| `guide/evals.md` | 49/50 | 1 | 2025-12-11 (`discussion-hn-autofix-hybrid-review`) | 2026-12-07 | 20 | 0 of 8 | 46% | 1325 (n/a) |
| `guide/security.md` | 50/50 ⚠ | 2 | 2026-01-14 (`failure-cursor-allowlist-env-var-bypass-cve-2026-22708`) | 2026-12-03 | 27 | 0 of 6 | 38% | 1232 (n/a) |
| `guide/economics.md` | 46/50 | 2 | 2025-11-06 (`paper-miller-speed-cost-quality`) | 2026-12-03 | 16 | 0 of 9 | 54% | 1210 (n/a) |
| `guide/teams.md` | 44/50 | 2 | 2025-11-06 (`paper-miller-speed-cost-quality`) | 2026-12-02 | 10 | 0 of 9 | 65% | 1126 (n/a) |
| `guide/ref-claude-code.md` | 45/50 | 1 | 2025-12-27 (`blog-sankalp-claude-code-20`) | 2026-12-04 | 14 | 0 of 18 | 55% | 1344 (n/a) |
| `guide/ref-other-harnesses.md` | 28/50 | 1 | 2026-03-04 (`research-wasnotwas-context-compaction`) | 2026-11-16 | 10 | 2 of 10 (1 lack publication dates) | 53% | 753 (n/a) |
| `guide/ref-github-agentic-workflows.md` | 21/50 | — | 2026-08-25 (`blog-ghaw-agent-of-the-day-2026-08-25`) | 2026-12-05 | 11 | 0 of 10 (3 lack publication dates) | 42% | 896 (n/a) |
| `guide/no-longer-recommended.md` | 30/50 | — | 2025-11-06 (`paper-miller-speed-cost-quality`) | 2026-11-23 | 8 | — | 60% | 569 (n/a) |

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

4 of 136 sections are aging: the newest source they cite is more than 180 days old, or at least 60% of their citations are graded `[stale]`. Sections with fewer than three citations are not judged. An aging section is a prompt to look for newer evidence, not proof that its advice is wrong.

4 assessed sections lack publication dates. Only their stale-citation share could be evaluated.

- `guide/ref-other-harnesses.md` — GitHub Copilot: Where Customizations Live and Where They Work (newest source check: 2026-12-07)
- `guide/ref-github-agentic-workflows.md` — Multi-Repo Coordination Topologies (newest source check: 2026-08-29)
- `guide/ref-github-agentic-workflows.md` — Sanitized Input: `steps.sanitized.outputs.text` (newest source check: 2026-05-01)
- `guide/ref-github-agentic-workflows.md` — Cost Management (newest source check: 2026-05-25)

| Page | Section | Citations | Newest source | Stale citations |
|---|---|---|---|---|
| `guide/context.md` | Principle 6: Scope Context per Query | 4 | 2026-04-08 (248d) | 100% |
| `guide/ref-other-harnesses.md` | Compaction Quality Varies by Harness | 10 | 2026-08-05 (129d) | 70% |
| `guide/verification.md` | Architectural Verification: Separate Reasoning from Computation | 4 | 2026-04-30 (226d) | 0% |
| `guide/ref-other-harnesses.md` | Cursor Bugbot Effort Levels | 4 | 2026-05-11 (215d) | 0% |

## Coverage candidates

Phrases that recur in the titles and claim headings of source notes published in the last 180 days (1109 notes, 274 of them cited somewhere in the guide) and that the guide rarely uses. These are leads, not findings: the list includes product names and topics the guide covers under other words. The Gardener triages it weekly against `docs/GUIDE-STRUCTURE.md`; a maintainer decides whether a real gap needs a new section or page. Silence a phrase with `guide.coverage.ignore_terms` in `hitchhiker.config.json`.

| Phrase | Recent notes | Of those, cited | Uses in guide | Newest example |
|---|---|---|---|---|
| open-weight models | 40 | 8 | 3 | `blog-thoughtworks-moore-singleton-mahajani-strategic-capability-ownership` |
| chatgpt work | 21 | 1 | 0 | `blog-openai-gilbert-tobin-ceo-qa-nickless` |
| reasoning traces | 20 | 1 | 0 | `blog-latentspace-naiveai-speed-verbosity-review` |
| model routing | 17 | 6 | 4 | `blog-ghaw-release-notes-v1-4-8` |
| local models | 15 | 2 | 0 | `blog-pragmaticengineer-orosz-nadella-software-engineering-after-cheap-code` |
| claude cowork | 13 | 2 | 0 | `blog-anthropic-cowork-chat-merger` |
| jetbrains ides | 13 | 1 | 0 | `blog-jetbrains-air-in-ides-ga` |
| copilot model | 12 | 0 | 0 | `docs-github-copilot-oct2026-model-deprecations` |
| gemini enterprise | 9 | 1 | 1 | `blog-google-gemini-enterprise-m2m-agent-access` |
| ai engineer | 8 | 3 | 0 | `blog-latentspace-macmanus-codex-new-ways-of-working` |

## Pipeline health

Workflow and queue status, regenerated with the table above. 
🔴 marks a failure streak at or above that workflow's alert threshold.

### Alerts

- ⚠ 1 Smith PR(s) labeled `synthesis-abandoned`: their notes failed review twice.
- ⚠ 2 open PR(s) labeled `needs-human`.

### Flow

| Signal | Value |
|---|---|
| Last guide content change | 2026-12-10 (2d ago) |
| Last release | guide-2026-12-06 · 2026-12-06 (6d ago) |
| Smith backlog (source notes not yet synthesized) | 13 (baseline 2026-12-09 (3d ago); 25 per run) |
| Open PRs (Smith in flight / needs-human / total) | 0 / 2 / 4 |
| Smith PRs abandoned after a retry | 1 |
| Ledger decisions awaiting Gardener review | 21 |

### Workflows

| Workflow | Last meaningful run | Last success | Failure streak |
|---|---|---|---|
| Daily Scanner | success · 2026-12-11 (1d ago) | 2026-12-11 (1d ago) | 0 |
| Source Processing Pipeline | success · 2026-12-12 (0d ago) | 2026-12-12 (0d ago) | 0 |
| Batch Miner | success · 2026-12-12 (0d ago) | 2026-12-12 (0d ago) | 0 |
| Smith synthesis | success · 2026-12-12 (0d ago) | 2026-12-12 (0d ago) | 0 |
| Assayer (PR gate) | success · 2026-12-11 (1d ago) | 2026-12-11 (1d ago) | 0 |
| Contradiction Resolver | — | none in last 60 runs | 0 |
| Weekly Gardener | success · 2026-12-06 (6d ago) | 2026-12-06 (6d ago) | 0 |
| Herald weekly changelog | success · 2026-12-06 (6d ago) | 2026-12-06 (6d ago) | 0 |
| Quartermaster (backlog) | success · 2026-12-07 (5d ago) | 2026-12-07 (5d ago) | 0 |

### Issue queues

Open issues: **102**

| Queue | Open | Oldest |
|---|---|---|
| Intake: awaiting pre-screen | 0 | — |
| Intake: passed pre-screen, awaiting triage | 1 | 2026-12-12 (0d ago) |
| Intake: queued for mining | 8 | 2026-12-12 (0d ago) |
| Intake: stuck (sweep gave up) | 0 | — |
| Contradiction: awaiting assessment | 0 | — |
| Contradiction: awaiting approval | 5 | 2026-07-12 (153d ago) |
| Contradiction: approved, awaiting resolution PR | 85 | 2026-05-11 (215d ago) |
| Other | 3 | 2026-08-06 (128d ago) |
