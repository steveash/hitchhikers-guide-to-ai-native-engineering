<p align="center">
  <img src="docs/hitchhikers-guide-to-ai-native_small.png" alt="The Hitchhiker's Guide to AI-Native Engineering" width="420">
</p>

# The Hitchhiker's Guide to AI-Native Engineering

A living, opinionated, citation-backed handbook for practitioners building software
with AI coding agents. Updated weekly as new patterns emerge and old ones decay.

**This guide is point-in-time.** What works today may not work
next month. Every recommendation cites its source. Every claim states its confidence
level. When the landscape shifts, the guide shifts with it.

---

## Read the Guide

The guide lives in [`guide/`](guide/). Read in order, or jump to what you need:

**Part I: Foundations**

- [Principles](guide/principles.md) — The mental models that hold up, and the autonomy ladder
- [The Harness](guide/harness.md) — Instruction files, commands, skills
- [Context Engineering](guide/context.md) — Context as budget, compaction, caching, memory
- [Guardrails](guide/guardrails.md) — Permissions, hooks, sandboxes: bounding your own agents

**Part II: Ways of working**

- [Interactive Sessions](guide/interactive-sessions.md) — What a good attended session looks like
- [Delegation](guide/delegation.md) — Background and long-running agents, stop conditions
- [Multi-Agent Work](guide/multi-agent.md) — Subagents, teams and swarms
- [Software Factories](guide/software-factories.md) — The system around the agents, lit and dark

**Part III: Assurance**

- [Verification](guide/verification.md) — Layered verification, CI, code review at scale
- [Evals](guide/evals.md) — Measuring agents, harnesses and AI reviewers
- [Security](guide/security.md) — Adversaries, prompt injection, the supply chain

**Part IV: In an organisation**

- [Economics](guide/economics.md) — What it costs, and measuring what you get
- [Teams](guide/teams.md) — Rollout, roles, comprehension

**Tool notes** (version-specific facts, dated)

- [Claude Code](guide/ref-claude-code.md) · [Other harnesses](guide/ref-other-harnesses.md) · [GitHub Agentic Workflows](guide/ref-github-agentic-workflows.md)

**Corrections**

- [What We No Longer Recommend](guide/no-longer-recommended.md) — Advice the guide used to give and has withdrawn, with the reason for each change

The guide was reorganized and substantially rewritten on 2026-12-06.
Delegation, Multi-Agent Work, Software Factories, Evals and Economics are new
chapters. [docs/GUIDE-STRUCTURE.md](docs/GUIDE-STRUCTURE.md) says what each
chapter covers and where the sections of the old numbered chapters went.

- [Sources](guide/SOURCES.md) — Master index of every source the guide cites

### Trust Model

Every claim in the guide has a confidence tag:

| Tag | Meaning |
|-----|---------|
| `[settled]` | Multiple independent sources confirm. Safe to rely on. |
| `[emerging]` | 2-3 sources, consistent but limited evidence. Promising. |
| `[anecdotal]` | Single practitioner report. Interesting but unverified. |
| `[editorial]` | Our synthesis — not directly from a source. Flagged as opinion. |
| `[stale]` | Source is >90 days old and hasn't been re-verified. May have drifted. |

---

## Improve the Guide

Anyone can help improve the guide by submitting feedback. Two ways to contribute:

### Submit a Source

Found a practitioner repo, blog post, failure report, or community discussion that
should inform the guide? File an issue:

- [**Source submission**](.github/ISSUE_TEMPLATE/source-submission.yml) — a single article, doc, discussion, or paper
- [**Seed site**](.github/ISSUE_TEMPLATE/seed-site.yml) — a whole blog/site to scan regularly; triage auto-routes it to trusted feeds or the site crawler
- [**Practitioner repo**](.github/ISSUE_TEMPLATE/practitioner-repo.yml) — real CLAUDE.md, .claude/ configs, AGENTS.md from active repos
- [**Failure report**](.github/ISSUE_TEMPLATE/failure-report.yml) — "I tried X and it broke" reports

See [SUBMISSION.md](SUBMISSION.md) for full instructions. The agent pipeline processes
community submissions with the same rigor as automated discoveries.

### Submit Editorial Feedback

Have opinions on layout, omissions, emphasis, or framing? File a sticky note:

- [**Sticky notes**](.github/ISSUE_TEMPLATE/sticky-notes.yml) — editorial guidance for synthesis agents

Sticky notes are prescriptive or conditional rules that agents must respect when
updating guide content. They live in [`sticky-notes/`](sticky-notes/) and are
consulted during every synthesis pass.

---

### Review Guide Updates

When the Smith agent opens a `guide-update` PR, you can review and request changes
directly:

1. Read the PR diff
2. Leave as many comments as you want — what to change, tone down, add, remove
3. When you're done, post a comment containing one of:
   - **`/rework`** — incremental fix. The Smith addresses your feedback and pushes
     fixes to the existing branch.
   - **`/rebase`** — fresh start. The Smith resets the branch to current main and
     re-synthesizes the guide changes from scratch. Use this when the PR has merge
     conflicts or the guide has changed too much for incremental fixes.

The Smith reads **all** your comments holistically in one pass. The Assayer
re-reviews automatically after each push. You can use either command as many
times as needed. Only repo collaborators can trigger.

---

## How the Automation Works

The guide is maintained by a pipeline of AI agents that discover, extract, review,
synthesize, and patrol for staleness — so the guide stays current without manual
curation. For the full pipeline design, see [`agents/README.md`](agents/README.md).

Additional references:

- [**DASHBOARD.md**](DASHBOARD.md) — Content health metrics: per-chapter source counts, oldest and newest cited source, staleness percentage, weekly delta, aging sections, and topics common in recent sources that the guide barely covers
- [**changelog/**](changelog/) — Weekly executive summary of what changed in the guide; each change-week also cuts a `guide-YYYY-MM-DD` [GitHub Release](../../releases)
- [**CONTRADICTIONS.md**](CONTRADICTIONS.md) — Where sources disagree and how the guide resolves it
- [**docs/PROJECT-SETUP.md**](docs/PROJECT-SETUP.md) — Development environment and project setup
- **GitHub Project** [https://github.com/users/steveash/projects/1] — Workflow status across PRs, issues, and scanner queues
