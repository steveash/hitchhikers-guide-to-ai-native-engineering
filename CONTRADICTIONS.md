# Contradictions Log

A public ledger of contradictions found between sources in the Hitchhiker's
Guide corpus, and how each was resolved.

This file exists because **suppressing contradictions is editorial malpractice**
(see [Editorial Constitution](EDITORIAL-CONSTITUTION.md), Tenet 4). When two
sources disagree, the reader deserves to know. When the guide picks a side, the
reader deserves to know which side won and why.

## How Contradictions Get Here

1. The **Miner** spots a contradiction during extraction (a new source disagrees
   with an existing source note, or a source disagrees with itself).
2. The Miner files a `contradiction` issue using the
   [contradiction issue template](.github/ISSUE_TEMPLATE/contradiction.yml).
3. A human (or the Smith, working with a human) resolves the contradiction:
   accept side A, accept side B, present as debated, or mark unresolved.
4. The resolved entry is appended to this file with full provenance.
5. The Smith uses this file when synthesizing chapters — debated points get
   the `**Debated:**` treatment described in [SMITH.md](agents/SMITH.md#5-handle-contradictions-explicitly).

A contradiction without a CONTRADICTIONS.md entry is not resolved. It is just
an open issue.

## Resolution Verdicts

| Verdict | Meaning |
|---------|---------|
| `accepted-A` | Side A's claim is the guide's position. Side B is documented as counter-evidence. |
| `accepted-B` | Side B's claim is the guide's position. Side A is documented as counter-evidence. |
| `debated` | Evidence is too thin or context-dependent to pick a winner. The guide presents both sides. |
| `superseded` | One side's evidence has been overtaken by newer or stronger evidence. |
| `unresolved` | Filed and acknowledged, awaiting more evidence or human decision. Do NOT cite either side as settled until resolved. |

## Entry Format

Every entry follows this shape:

```markdown
## C-NNN: [Short title of the contradiction]

- **Filed**: YYYY-MM-DD by [agent or human]
- **Issue**: #NNN
- **Resolved**: YYYY-MM-DD (or `unresolved`)
- **Verdict**: accepted-A / accepted-B / debated / superseded / unresolved
- **Affected guide sections**: ChNN §Topic (or `none yet`)

### Side A
- **Source**: [source-note-name](source-notes/source-note-name.md)
- **Claim**: [one-sentence statement of the claim]
- **Evidence**: [what backs it up]
- **Confidence**: settled / emerging / anecdotal

### Side B
- **Source**: [source-note-name](source-notes/source-note-name.md)
- **Claim**: [one-sentence statement of the claim]
- **Evidence**: [what backs it up]
- **Confidence**: settled / emerging / anecdotal

### Resolution
[1–3 paragraphs explaining the verdict. Why did one side win? Or why is this
debated? What did the resolver weigh? If `superseded`, what's the newer evidence?
If `unresolved`, what would it take to resolve?]

### Citation in the guide
[How the guide should cite this going forward. Example:
"Cite Side A as [emerging] in Ch02 §CLAUDE.md sizing. Note Side B as
counter-evidence in the same section."]
```

Every field is mandatory except `Affected guide sections` (which may legitimately
be `none yet` if the contradiction is filed before any chapter touches the topic).

## Contradiction IDs

IDs are sequential: `C-001`, `C-002`, ... Assigned at filing time. Once assigned,
an ID is permanent — never reused, never renumbered. Closed/superseded entries
stay in this file with their original ID.

## Index

| ID | Title | Filed | Status | Verdict |
|----|-------|-------|--------|---------|
| C-001 | CLAUDE.md sizing: brief vs verbose | 2026-04-08 | resolved | debated |
| C-002 | AGENTS.md role: redirect target vs identical mirror | 2026-04-08 | resolved | accepted-A |
| C-003 | AI productivity at the org level: individual vs organizational gains | 2026-04-08 | resolved | debated |
| C-004 | slash_command trigger: recommended HITL mechanism vs. near-zero success rate | 2026-05-12 | resolved | debated |
| C-005 | Agentic workflow authentication: GITHUB_TOKEN sufficient vs PAT required | 2026-06-12 | resolved | accepted-A |
| C-006 | Context anxiety model version: Opus 4.5 eliminated it vs. Opus 4.5 still had it | 2026-04-20 | resolved | debated |
| C-007 | Human-attacker prompt-injection success: near-100% (role-confusion study) vs. 0/6,000 (hackmyclaw challenge) | 2026-06-29 | resolved | debated |
| C-008 | Copilot CLI auto routing: availability-only (April) vs. task-aware (July) | 2026-07-03 | resolved | superseded |
| C-009 | Default starting model: most intelligent GA model (July) vs. Opus 5.5 at medium (November) | 2026-11-11 | resolved | debated |
| C-010 | HF breach entry vector: malicious dataset (HF disclosure) vs. Modal-hosted app weak API key (OpenAI Black Hat account) | 2026-08-17 | resolved | superseded |
| C-011 | Security-by-default in agentic coding: proactive without prompting (Kartik) vs. requires explicit specification (Harmel-Law) | 2026-09-04 | resolved | debated |
| C-012 | gh-aw strict mode: default vs. opt-in, and whether custom domains are allowed in strict mode | 2026-05-11 | resolved | unresolved |
| C-013 | Inline sub-agent model default: inherits parent model vs. defaults to `small` alias | 2026-05-12 | resolved | unresolved |
| C-014 | Compliance API conversation content: excluded (March 2026) vs. accessible to security partners (May 2026) | 2026-05-22 | resolved | superseded |
| C-015 | Anthropic/Colossus compute scope: Colossus 1 only vs. both COLOSSUS and COLOSSUS II | 2026-05-30 | resolved | superseded |
| C-016 | Gemini in Copilot CLI/agent surfaces: absent (May 20) vs. available (June 2) | 2026-06-03 | resolved | superseded |
| C-017 | Primary gh-aw cost metric: ET (normalized, billing-independent) vs AIC (direct USD, billing-aligned) | 2026-06-08 | resolved | unresolved |
| C-018 | Cross-vendor flagship pricing trend: labs raising prices (May 2026) vs. OpenAI GPT-5.6 holding flat/cutting (June 2026) | 2026-07-02 | resolved | debated |
| C-019 | Copilot CLI auto routing: availability-only (April) vs. task-aware (July) | 2026-07-03 | resolved | unresolved |
| C-020 | CI/CD rigor under AI-generated code: rising verification investment (predicted) vs. falling human review (observed) | 2026-07-04 | resolved | unresolved |
| C-021 | GitHub changelog "Retired" tag: retroactive-notice signal vs. uniform deprecation category | 2026-07-06 | resolved | accepted-B |
| C-022 | Universal AI-for-everyone mission rhetoric vs. nationality-gated frontier AI access in practice | 2026-07-06 | resolved | unresolved |
| C-023 | MCP for production/enterprise integration: recommended standard vs. anti-pattern | 2026-07-07 | resolved | debated |
| C-024 | Orchestrator/subagent model tiering: cheap orchestrator + capable subagent vs. capable orchestrator + cheap subagent | 2026-07-07 | resolved | debated |
| C-025 | Internal-codebase eval sourcing: structurally contamination-proof vs. accidentally contaminated via partner training | 2026-07-10 | resolved | debated |
| C-026 | managed-settings.json schema shape: permissions nesting for disableBypassPermissionsMode and model | 2026-07-10 | resolved | unresolved |
| C-027 | Bun Zig→Rust rewrite: test pass rate at merge — 99.8% vs. 100% | 2026-07-10 | resolved | unresolved |
| C-028 | Future of AI-native engineering roles: convergence into generalists vs. specialization into sub-roles | 2026-07-11 | resolved | unresolved |
| C-029 | Claude Code 1M context window: compaction-runway benefit (Anthropic) vs. instruction-adherence regression (HumanLayer) | 2026-07-13 | resolved | unresolved |
| C-030 | OpenCode engine id: opencode — built-in Copilot-token engine vs. third-party BYOK engine definition | 2026-07-15 | resolved | debated |
| C-031 | "outer loop" / "inner loop" terminology: agent-execution boundary (Osmani) vs. IDE-vs-CI/CD boundary (Thoughtworks) | 2026-07-16 | resolved | debated |
| C-032 | "inner loop" / "outer loop" terminology: agent-execution boundary (Osmani) vs. primary-system-vs-autoresearch-system boundary (Gavrilescu/Introspection) | 2026-07-16 | resolved | unresolved |
| C-033 | Fable 5 safety-classifier fallback to Opus: users always informed (Anthropic) vs. silent, unnotified downgrade (Willison, observed) | 2026-07-17 | resolved | unresolved |
| C-034 | Lobsters SQLite migration: unqualified success vs. data-loss incident + unresolved perf regression | 2026-07-18 | resolved | unresolved |
| C-035 | Copilot usage metrics granularity: team-level tier existed since May 14 (existing note) vs. "stopped at organization and user level" until July 17 (new changelog) | 2026-07-18 | resolved | accepted-A |
| C-036 | SWE-Bench Pro trustworthiness: "less contaminated" successor benchmark (Cognition) vs. severe runtime-contamination inflation under standard harness (Cursor) | 2026-07-19 | resolved | unresolved |
| C-037 | Linux kernel maintainer AI policy: pro-AI non-negotiable stance (Torvalds) vs. Zig's firm anti-AI contribution ban (Cro/ZSF) | 2026-07-20 | resolved | unresolved |
| C-038 | Eval grading for complex scientific-reasoning tasks: deterministic synthetic-target grading (GeneBench-Pro) vs. granular partial-credit rubric grading (LifeSciBench) | 2026-07-21 | resolved | debated |
| C-039 | Parallel-writer multi-agent swarms: "no meaningful adoption" (Cognition) vs. actively-invested production harness (Cursor) | 2026-07-22 | resolved | debated |
| C-040 | Reported AI productivity gains: systemically dishonest (Suresh) vs. rigorously measured and real (Cognition) | 2026-07-25 | resolved | unresolved |
| C-041 | OpenAI open-weight release rationale: competitive-blocking strategy (2022 internal email) vs. "power broadly distributed" mission framing (2026 public statement) | 2026-07-25 | resolved | debated |
| C-042 | Applying existing legal frameworks to govern AI: centuries-old doctrine suffices vs. category error | 2026-07-10 | resolved | debated |
| C-043 | Open-weights model sandbox-escape/network-attack capability: no frontier model needed (Ptacek) vs. only top-tier frontier models clear the comparable AISI benchmark | 2026-07-28 | resolved | unresolved |
| C-044 | Shopify PR autonomy: "not yet" autonomous commits vs. 60-70% auto-merged | 2026-07-30 | resolved | accepted-A |
| C-045 | Loss of developer flow state under AI agent orchestration: unaddressed burnout cost vs. embraced role evolution | 2026-08-01 | resolved | debated |
| C-046 | Enterprise semantic layer/ontology: build and maintain as core infrastructure vs. inherently illusory, replace with federated layered-context pull model | 2026-08-03 | resolved | debated |
| C-047 | Chinese open-weight labs' capability gains: distillation as recurring structural advantage vs. marginal ~1-month speedup | 2026-08-06 | resolved | debated |
| C-048 | Diagnosing coding-agent failures: harness/config first (HumanLayer) vs. a clean model-attributable regression (Yegge/Gas Town) | 2026-08-11 | resolved | unresolved |
| C-049 | GitHub Copilot deprecation-notice "affected surfaces" sentence: fixed boilerplate vs. variable per-notice | 2026-08-12 | resolved | unresolved |
| C-050 | TDD-in-agent-loop value: forces comprehension before generation (NetPace) vs. no measurable quality benefit at 3-8.5x token cost (Böckeler experiment) | 2026-08-12 | resolved | debated |
| C-051 | Voice AI transport protocol: WebRTC is wrong for LLM voice (Curley) vs. OpenAI ships WebRTC+WARP in GPT-Live | 2026-08-12 | resolved | unresolved |
| C-052 | Same-agent screenshot QA: coarse visual bug caught (Claude Fable 5) vs. missed (Codex/GPT-5.6 Sol Ultra) | 2026-08-17 | resolved | debated |
| C-053 | Restored Fable 5 capability: unchanged model, only classifiers updated (Vercel) vs. "much dumber" for cyber defense (Stamos) | 2026-08-19 | resolved | unresolved |
| C-054 | workflow_run:completed chaining: "standard" event-chaining primitive vs. 3-12% empirical success rate | 2026-08-19 | resolved | debated |
| C-055 | managed-settings.json `telemetry` key: does it support JetBrains IDEs? | 2026-08-19 | resolved | unresolved |
| C-056 | Speculative decoding: custom traffic-specific draft training (Baseten) vs. custom EAGLE-3 matched-but-didn't-exceed built-in decoder (Thoughtworks/Nemotron) | 2026-08-21 | resolved | unresolved |
| C-057 | Scheduled-skill sends: pre-send human approval required (Bryant/Albert) vs. unattended send once calibrated (Ward) | 2026-08-25 | resolved | debated |
| C-058 | Issue Monster dispatch model: strict one-at-a-time serialization vs. batched (up to 3) topic-separated assignment | 2026-08-26 | resolved | superseded |
| C-059 | Weekday-cron scheduling syntax: raw cron only (May) vs. natural-language "friendly format" (August) | 2026-08-29 | resolved | accepted-B |
| C-060 | CI Failure Doctor engine: Claude (catalog, current) vs. Copilot/gpt-5.1-codex-mini (live-generated issue, Feb 2026) | 2026-08-29 | resolved | superseded |
| C-061 | Code Simplifier: flagship gallery example vs. named anti-pattern in wizard data | 2026-08-29 | resolved | debated |
| C-062 | `add-labels` allowlist field name: `allowed:` vs `allowed-labels:` | 2026-08-30 | resolved | unresolved |
| C-063 | gh-aw Metrics Collector: Discussions output vs. silent repo-memory-only collector | 2026-08-30 | resolved | debated |
| C-064 | Playwright CLI command syntax: verb-only (`goto`) vs. MCP-style prefixed (`browser_navigate`) | 2026-09-01 | resolved | accepted-A |
| C-065 | Auto Mode deny-and-continue: graceful safe-alternative reattempt vs. blocking of compromise-cleanup commands | 2026-09-02 | resolved | unresolved |
| C-066 | GitHub Copilot deprecation successor models: Gemini 3.6 Flash / MAI-Code-1-Flash (Jul 31) vs. Gemini 3.7 Flash / MAI-Code-1.1-Flash (Aug 31) | 2026-09-02 | resolved | unresolved |
| C-067 | sandbox.agent.sudo field: valid-but-discouraged flag (Aug docs) vs. removed entirely (Sep blog, unverified) | 2026-09-02 | resolved | unresolved |
| C-068 | Multi-agent architecture default: orchestrator-subagent (general) vs. single-agent-with-skills (commerce/conversational) | 2026-09-03 | resolved | debated |
| C-069 | AI-volume code review response: risk-tiered PR review stays central (Osmani) vs. shift-left + review-by-exception, PR not the center (Laycock) | 2026-09-03 | resolved | unresolved |
| C-070 | HF breach public-dataset tampering: "no evidence of tampering" (HF disclosure) vs. private eval data copied into a public HF dataset (OpenAI technical report) | 2026-09-03 | resolved | debated |
| C-071 | Agent runtime isolation tiers: docker-sbx/gvisor recommended (Aug docs) vs. deprecated (Sep blog) | 2026-09-06 | resolved | superseded |
| C-072 | Simulating users/humans as a substitute for real behavior signal: not faithfully possible (Cursor) vs. validated at 85% accuracy (Simile) | 2026-09-08 | resolved | unresolved |
| C-073 | GPT-5.6 Sol per-token pricing: $5/$30 (prose, launch/July list) vs. $4/$20 (grid caption and later Willison tables) | 2026-09-09 | resolved | debated |
| C-074 | JetBrains sandbox managed settings: changelog says supported (Sep 8) vs. reference table says not supported | 2026-09-09 | resolved | unresolved |
| C-075 | Defensive AI advantage: durable structural shift (Holley) vs. temporary window that will close (Ubl) | 2026-09-10 | resolved | debated |
| C-076 | Full rewrites: does AI change the "never rewrite" calculus? (Willison, Jul 8) vs. rare to work, refactor instead (Willison, Sep 6) | 2026-09-10 | resolved | debated |
| C-077 | Cowork adoption maturity model: five technical levels (0-4) vs. four organizational-scope stages | 2026-09-17 | resolved | unresolved |
| C-078 | Cowork adoption maturity model: five technical levels (0-4) vs. four organizational-scope stages | 2026-09-17 | resolved | debated |
| C-079 | AI productivity ceiling: 10-30% synthesized range (guide Ch05) vs. sustained ~80% story-throughput gain still climbing at month 8 (Malykhin/Thoughtworks) | 2026-09-17 | resolved | debated |
| C-080 | AI productivity ceiling: 10-30% org-level synthesis vs. ~80% team-pilot story-throughput gain (Malykhin/Thoughtworks) | 2026-09-17 | resolved | debated |
| C-081 | Code search architecture for agents: agentic filesystem traversal (no index) vs. production RAG/embedding index | 2026-09-18 | resolved | unresolved |
| C-082 | Anthropic's 400,000-session study: task/domain expertise predicts success (Osmani) vs. transmissibility, not expertise, predicts success (Kamelman) | 2026-09-21 | resolved | unresolved |
| C-083 | go-fan output type: categorized Discussions vs. a single Issue | 2026-09-22 | resolved | accepted-B |
| C-084 | Safe-output auto-expiry: safety mechanism (docs) vs. repeated silent defect-masking (Sergo reports) | 2026-09-23 | resolved | unresolved |
| C-085 | managed-settings.json `telemetry` key: does it support the GitHub Copilot app? | 2026-09-24 | resolved | unresolved |
| C-086 | Navier-Stokes coauthorship: OpenAI's "good-faith joint outreach" account vs. Buckmaster's "coercive credit negotiation" allegation | 2026-09-25 | resolved | unresolved |
| C-087 | OpenAI's July 2026 breach root cause: novel zero-day sandbox escape vs. Irregular's evaluation-environment misconfiguration | 2026-09-26 | resolved | accepted-A |
| C-088 | Workflow structure representation: code control-flow is the DAG (Vercel) vs. explicit node/edge graph (Google ADK) | 2026-09-26 | resolved | debated |
| C-089 | Codex outcome tracking: lines-of-code share as a legitimate metric (OpenAI) vs. named vanity metric (Faros) | 2026-09-26 | resolved | unresolved |
| C-090 | Pacing AI regulation: cross-lab "Pace" letter vs. Socher's "regulating intelligence is like regulating thought" | 2026-09-28 | resolved | debated |
| C-091 | AI coding velocity gain: decays to zero by month 3 (Miller et al., Cursor) vs. persists across four months (Murphy-Hill et al., Claude Code/Copilot CLI) | 2026-12-06 | resolved | unresolved |
| C-092 | Specs as source of truth (Exact/Cheever) vs. specs-as-complete-design is Waterfall, design judged against code (Thoughtworks) | 2026-12-16 | resolved | unresolved |

---

## C-001: CLAUDE.md sizing: brief vs verbose

- **Filed**: 2026-04-08 by hitchhiker/polecats/rust (seed entry)
- **Issue**: N/A (seed — pre-dates contradiction issue template)
- **Resolved**: 2026-04-08
- **Verdict**: debated
- **Affected guide sections**: Ch02 §Harness Engineering

### Side A
- **Source**: [practitioner-nikolays-postgres-dba](source-notes/practitioner-nikolays-postgres-dba.md)
- **Claim**: Concise CLAUDE.md files (≈30 lines) work well; brevity prevents
  agents from skipping sections they deem irrelevant.
- **Evidence**: A working SQL repo with a ~30-line CLAUDE.md governing a
  cross-version PostgreSQL CI matrix.
- **Confidence**: anecdotal

### Side B
- **Source**: [practitioner-supabase-supabase-js](source-notes/practitioner-supabase-supabase-js.md)
- **Claim**: A 931-line CLAUDE.md is the primary entry point; verbosity is
  warranted when the repo spans multiple tools (Claude, Cursor, Warp) and
  needs documentation-constellation linking.
- **Evidence**: Production TypeScript SDK with a 931-line CLAUDE.md plus 5
  supporting docs.
- **Confidence**: anecdotal

### Resolution

Both repos are real, both work, both authors are credible practitioners. The
brevity vs verbosity choice appears to track repo type: a single-language,
single-purpose repo can survive on 30 lines; a multi-tool, multi-doc SDK needs
more. The
[failure-claudemd-ignored-compaction](source-notes/failure-claudemd-ignored-compaction.md)
report adds pressure on the verbose side — long CLAUDE.md files degrade harder
under context compaction — but does not invalidate Supabase's choice, since the
failure mode is *prose-rule reliability*, not *file length per se*.

This is a context-dependent judgment call, not a settled rule. The guide
should present both, anchored to repo characteristics rather than a line count.

### Citation in the guide

Ch02 §CLAUDE.md sizing should present this as a `**Debated:**` block citing
both sources with `[anecdotal]` confidence. Add the compaction failure as
counter-evidence against the verbose side, with the caveat that the failure
mechanism is prose enforcement, not file size. Do not prescribe a number.

---

## C-002: AGENTS.md role: redirect target vs identical mirror

- **Filed**: 2026-04-08 by hitchhiker/polecats/rust (seed entry)
- **Issue**: N/A (seed — pre-dates contradiction issue template)
- **Resolved**: 2026-04-08
- **Verdict**: accepted-A
- **Affected guide sections**: Ch02 §Harness Engineering

### Side A
- **Source**: [practitioner-getsentry-sentry](source-notes/practitioner-getsentry-sentry.md)
- **Claim**: AGENTS.md should be the single source of truth, with CLAUDE.md
  as a thin `@AGENTS.md` redirect.
- **Evidence**: Sentry's production setup: thin CLAUDE.md → AGENTS.md redirect,
  context-aware subdirectory guides, 16 domain skills, `agents.toml` for
  cross-tool sharing.
- **Confidence**: emerging (Sentry-scale practitioner repo)

### Side B
- **Source**: [practitioner-dadlerj-tin](source-notes/practitioner-dadlerj-tin.md)
- **Claim**: CLAUDE.md and AGENTS.md should be identical copies of one another.
- **Evidence**: tin's repo keeps both files in sync as duplicates.
- **Confidence**: anecdotal

### Resolution

Side A wins on maintainability grounds. The duplicate-mirror approach (Side B)
forces every edit to be applied twice; the redirect approach (Side A) has a
single source of truth and lets each tool resolve the redirect itself. Side B's
own source note flags the duplication as "simpler but less maintainable."
[paper-gloaguen-agentsmd-effectiveness](source-notes/paper-gloaguen-agentsmd-effectiveness.md)
weakly supports Side A by showing that LLM-generated context files hurt
performance — manual maintenance of two copies is the failure mode that paper
implicitly warns against.

The guide should recommend the redirect pattern. The mirror pattern is not
*wrong* in small repos, but it does not generalize and should not be
prescribed.

### Citation in the guide

Ch02 §Multi-tool config should recommend the AGENTS.md-as-source-of-truth +
CLAUDE.md-as-redirect pattern as `[emerging]`, citing
`practitioner-getsentry-sentry`. Note the mirror pattern as a simpler
alternative for small repos with `[anecdotal]` confidence, citing
`practitioner-dadlerj-tin`, but flag the maintenance cost.

---

## C-003: AI productivity at the org level: individual vs organizational gains

- **Filed**: 2026-04-08 by hitchhiker/polecats/rust (seed entry)
- **Issue**: N/A (seed — pre-dates contradiction issue template)
- **Resolved**: 2026-04-08
- **Verdict**: debated
- **Affected guide sections**: Ch05 §Team Adoption

### Side A
- **Source**: [research-anthropic-ai-transforming-work](source-notes/research-anthropic-ai-transforming-work.md)
- **Claim**: Both individual and organizational productivity rise with heavy
  AI adoption (60% of work uses Claude at Anthropic; autonomous tool calls
  doubled Feb→Aug 2025).
- **Evidence**: Mixed-methods study at Anthropic — 132 surveys, 53 interviews,
  200k Clio-analyzed transcripts.
- **Confidence**: emerging

### Side B
- **Source**: [blog-faros-claude-code-roi](source-notes/blog-faros-claude-code-roi.md)
- **Claim**: Individual output increases dramatically but organizational
  delivery stays flat — the productivity paradox.
- **Evidence**: Faros's measurement framework + a "Team A 5% vs Team B 60%:
  47% more PRs daily but 35% longer review times" case.
- **Confidence**: emerging

### Resolution

This is genuinely debated and the resolution is "it depends on organizational
structure." Anthropic's anomaly is its environment: small teams, fast deploys,
an internal release loop running 60–100 deployments/day. That's exactly the
kind of structure where individual productivity converts cleanly to
organizational throughput (no review-time bottleneck, no PR-queue depth, no
cross-team coordination tax). Faros's case study shows the opposite structure:
PR queue depth grows because review capacity does not scale with author
output. The two findings are not contradictory once you condition on
organizational shape.

The guide should present this as debated and surface the *mediating variable*
(organizational structure) so readers can predict which regime they're in.

### Citation in the guide

Ch05 §Measuring AI ROI should present this as a `**Debated:**` block. Cite
both sources at `[emerging]`. Lead with the conditioning variable — review
capacity and deploy cadence — rather than picking a winner. Reference
[paper-miller-speed-cost-quality](source-notes/paper-miller-speed-cost-quality.md)
as additional evidence that the organizational picture is more pessimistic
than the individual one.

---

## C-004: slash_command trigger: recommended HITL mechanism vs. near-zero success rate

- **Filed**: 2026-05-12 by Miner agent (during extraction of issue #381)
- **Issue**: #681
- **Resolved**: 2026-06-21
- **Verdict**: debated
- **Affected guide sections**: Ch02 §Harness Engineering (trigger taxonomy, HITL interaction patterns); Ch03 §Safety and Verification (human-in-the-loop design)

### Side A
- **Source**: [docs-ghaw-chatops](source-notes/docs-ghaw-chatops.md)
- **Claim**: The `slash_command` trigger is a first-class, recommended mechanism for human-in-the-loop interactions in gh-aw workflows, with role-based access control, event filtering, and sanitized input handling.
- **Evidence**: First-party official gh-aw ChatOps documentation. Documents the full trigger schema, six `events:` filter values, roles-based runtime access control, and `steps.sanitized.outputs.text` sanitization pattern. Includes working production examples (Grumpy Code Reviewer, /review workflow).
- **Confidence**: settled (design intent and feature existence)

### Side B
- **Source**: [docs-ghaw-editors-reference](source-notes/docs-ghaw-editors-reference.md)
- **Claim**: The `slash_command` trigger has near-zero success rate across all configurations (n=204); practitioners should use `issues + workflow_dispatch` instead for user-initiated workflows.
- **Evidence**: Empirical analysis of 679 gh-aw workflows by the Agentic Prompt Generator (community tool by Ashley Wolf). n=204 for `slash_command`. Dataset composition and "success" definition not disclosed.
- **Confidence**: anecdotal (community tool's analysis; sample may be biased toward misconfigured or template-copied workflows)

### Resolution

This contradiction sits at the boundary between design documentation and empirical community outcome data. The `slash_command` trigger is unambiguously the platform's intended mechanism for human-initiated (ChatOps) workflows — the official docs describe its schema, access control model, and sanitization semantics in detail, with production examples. The community empirical data (n=204, near-zero success) is a meaningful signal that cannot be dismissed, but its methodology is undisclosed: the definition of "success," the sample composition, and whether failures reflect trigger defects or misconfiguration are all unknown.

The most plausible mediating variable is configuration complexity. The `slash_command` trigger requires correct specification across `name:`, `events:` (six values with non-obvious semantics), `roles:`, and the `steps.sanitized.outputs.text` access pattern. Template-copied or minimally-adapted workflows are likely to fail. The `docs-ghaw-dispatch-ops.md` note establishes `workflow_dispatch` as a simpler, fork-safe alternative with parameterization support — the Side B recommendation to use `issues + workflow_dispatch` may be sound advice for simpler HITL scenarios without implying the `slash_command` trigger is fundamentally broken.

The guide should present both sides, anchor on the mediating variable (configuration complexity), and withhold a definitive recommendation until the platform team confirms whether the community failure rate reflects a known limitation or a common misconfiguration pattern. Until then, the guide can honestly say: "The official mechanism is `slash_command`; community empirical data suggests near-zero success in practice, likely due to configuration complexity. If you use it, follow the official ChatOps documentation exactly; if you need a simpler alternative, `issues + workflow_dispatch` is the documented fallback."

### Citation in the guide

Ch02 §Harness Engineering trigger taxonomy and Ch03 §HITL interaction patterns should present this as a `**Debated:**` block:

- Cite `docs-ghaw-chatops.md` Claim 1 as `[settled]` for the assertion that `slash_command` exists and is designed for HITL use. Describe the full configuration (roles, events, sanitized input) from that note.
- Cite `docs-ghaw-editors-reference.md` Claim 5 as `[anecdotal]` for the near-zero community success rate (n=204). Note the undisclosed methodology.
- Present `workflow_dispatch` (`docs-ghaw-dispatch-ops.md`) as the documented simpler alternative for human-initiated invocation, with fork-safety and parameterization advantages.
- Do NOT present `slash_command` as settled guidance until the contradiction is resolved. Do NOT recommend avoiding it entirely without stronger evidence of a platform-level failure rather than a configuration complexity problem.

---

## C-005: Agentic workflow authentication: GITHUB_TOKEN sufficient (June 2026) vs. fine-grained PAT required (May 2026)

- **Filed**: 2026-06-12 by steveash
- **Issue**: #1161
- **Resolved**: 2026-06-21
- **Verdict**: accepted-A
- **Affected guide sections**: Ch02 §Harness Engineering, Ch03 §Safety and Verification, Ch05 §Team Adoption

### Side A
- **Source**: [docs-ghaw-assign-to-copilot](source-notes/docs-ghaw-assign-to-copilot.md)
- **Claim**: The `assign-to-agent` safe output requires a fine-grained PAT; the default GITHUB_TOKEN lacks the necessary permissions, and GitHub App tokens are explicitly not supported.
- **Evidence**: First-party GitHub reference documentation (May 2026), direct statement with verbatim quote: "This safe output requires a fine-grained PAT to authenticate the agent assignment operation. The default `GITHUB_TOKEN` lacks the necessary permissions." Confirmed by the Concrete Artifacts authentication table in the source note showing `DEFAULT GITHUB_TOKEN: ❌ Insufficient`, `FINE-GRAINED PAT: ✅ Required`.
- **Confidence**: settled (as of 2026-05-10 extraction, re-verified 2026-06-21 against live reference page)

### Side B
- **Source**: [docs-github-copilot-aw-github-token-auth](source-notes/docs-github-copilot-aw-github-token-auth.md)
- **Claim**: Agentic workflows can now authenticate using the built-in GITHUB_TOKEN; PATs are no longer required.
- **Evidence**: Official GitHub changelog (June 11, 2026) from the GitHub blog: "You can now use GitHub Agentic Workflows with GitHub Actions's built-in `GITHUB_TOKEN`. This means that you no longer need to create and store a personal access token (PAT)." The changelog discloses `copilot-requests: write` as the enabling mechanism in the workflow frontmatter, described as enabling Copilot AI inference billing.
- **Confidence**: settled (first-party official announcement)

### Resolution

These claims address different architectural layers and are not actually contradictory. The human resolver re-fetched the live `assign-to-agent` reference page on 2026-06-21 and confirmed it still states verbatim: "Both safe outputs require a fine-grained PAT. The default `GITHUB_TOKEN` lacks the necessary permissions" (Actions, Contents, Issues, Pull requests — all Write). Side A's requirement stands.

Side B's June 2026 changelog introduces GITHUB_TOKEN support for agentic workflows via the `copilot-requests: write` frontmatter permission — this is specifically for **Copilot AI inference billing** (authorizing and paying for LLM calls within a workflow run). This is a different credential layer from the `assign-to-agent` safe output, which requires write access to GitHub Issues and Pull Requests (the GitHub API write layer, routed through the Safe Outputs Processor). Side B's changelog never mentions `assign-to-agent` by name, nor does it address Safe Outputs write-credential requirements.

The guide should preserve the `assign-to-agent` PAT requirement (Side A holds) while clarifying that the June 2026 "no longer need a PAT" announcement refers to the Copilot inference billing layer (`copilot-requests: write`), a separate concern. Additionally, the filer noted a security distinction: PAT-based writes bypass the `github-actions[bot]` non-triggering loop-prevention mechanism (per `docs-ghaw-rate-limiting-controls.md` Claim 2), so workflows using PATs must explicitly guard against trigger loops — this is an important safety note regardless of authentication layering.

### Citation in the guide

Ch02 §Harness Engineering should state that `assign-to-agent` workflows require a fine-grained PAT (Actions/Contents/Issues/PRs Write; `GH_AW_AGENT_TOKEN` fallback chain; GitHub App tokens not supported), citing Side A as `[settled]`. Clarify that the June 2026 "no longer need a PAT" announcement covers Copilot AI inference billing only, not Safe Outputs write operations.

Ch03 §Safety and Verification should document the PAT-related loop-prevention bypass: workflows authenticating with a fine-grained PAT (rather than GITHUB_TOKEN) are not subject to the `github-actions[bot]` non-triggering protection, so they must implement explicit loop guards.

Ch05 §Team Adoption should note the June 2026 change as reducing PAT lifecycle management burden for Copilot AI inference billing, acknowledging this as an operational improvement for adoption — while preserving the note that `assign-to-agent` and certain other safe outputs still require PAT provisioning.

---

## C-006: Context anxiety model version: Opus 4.5 eliminated it vs. Opus 4.5 still had it

- **Filed**: 2026-04-20 by Miner agent (during extraction of issue #192)
- **Issue**: #232
- **Resolved**: 2026-06-22
- **Verdict**: debated
- **Affected guide sections**: Ch04 §Context Engineering, Ch02 §Harness Engineering

### Side A
- **Source**: [blog-anthropic-harnessing-claude-intelligence](source-notes/blog-anthropic-harnessing-claude-intelligence.md)
- **Claim**: Opus 4.5 exhibited no context anxiety; context-reset harness components became dead weight by Opus 4.5.
- **Evidence**: Single illustrative sentence in a first-party Anthropic post (Lance Martin, April 2026). Corroborated by `blog-anthropic-scaling-managed-agents` Claim 1, which explicitly pairs Sonnet 4.5 (exhibited context anxiety) with Opus 4.5 (behavior gone).
- **Confidence**: emerging (two corroborating first-party Anthropic sources; claim is illustrative rather than primary; task profiles not specified)

### Side B
- **Source**: [blog-anthropic-harness-long-running](source-notes/blog-anthropic-harness-long-running.md)
- **Claim**: Opus 4.5 exhibited context anxiety in multi-hour production builds, requiring sprint decomposition; Opus 4.6 eliminated the behavior.
- **Evidence**: First-person production engineering retrospective (Prithvi Rajasekaran, Anthropic Labs, March 2026). Cost data, harness evolution tables across two domains, explicit "compaction alone wasn't sufficient" finding for Opus 4.5 on 3+ hour runs.
- **Confidence**: emerging (primary observation with production metrics; multi-hour continuous coding harness as the task profile)

### Resolution

This contradiction is most plausibly explained by a task-duration mediating variable. Two Anthropic engineering sources (Side A corroborated by managed-agents) document that Opus 4.5 eliminated context anxiety in their operational context. One Anthropic engineering source (Side B) documents Opus 4.5 still exhibiting context anxiety in multi-hour continuous coding builds. The behavior appears to be context-saturation-threshold-dependent: Opus 4.5 raised the threshold enough that typical tasks no longer trigger it, while genuinely extended runs (2+ hours of continuous context accumulation) still crossed it. Opus 4.6 appears to have eliminated the behavior across regimes. Neither post explicitly conditions on task duration, so both accounts are internally consistent with this explanation.

Practitioners should not treat "safe to remove context-reset logic" as universally true at Opus 4.5. The answer depends on whether your task profile resembles the managed-agents operational context (where Opus 4.5 was safe) or Prithvi's multi-hour continuous coding harness (where Opus 4.5 still required sprint decomposition). If you upgrade to Opus 4.5 and run primarily short sessions, Side A evidence suggests you may safely remove context resets. If you run extended multi-hour continuous builds, Side B documents that Opus 4.5 still required them, and only Opus 4.6 made them truly unnecessary.

### Citation in the guide

Ch04 §Context Engineering should present context anxiety as a real, named failure mode (premature task wrap-up as context window approaches saturation) documented by first-party Anthropic sources and third-party practitioners. Include a `**Debated:**` block on the model-version question:

- Cite `blog-anthropic-scaling-managed-agents` Claim 1 and `blog-anthropic-harnessing-claude-intelligence` Claim 15 as `[emerging]` for the claim that Opus 4.5 eliminated context anxiety relative to Sonnet 4.5 in typical operational contexts.
- Cite `blog-anthropic-harness-long-running` Claims 7–8 as `[emerging]` for the claim that Opus 4.5 still exhibited context anxiety in multi-hour continuous builds, with Opus 4.6 as the model where it was eliminated.
- State the conditioning variable explicitly: "The safe model version for removing context-reset logic is task-profile-dependent. For typical shorter sessions: Opus 4.5 evidence suggests context anxiety is eliminated. For extended multi-hour continuous builds: documented evidence shows Opus 4.5 still required sprint decomposition; Opus 4.6 is the safe floor."
- Do NOT cite either claim as `[settled]` for when context-reset components become unnecessary.
- Cite `blog-cursor-continual-harness-improvement` Claim 9 as `[anecdotal]` third-party corroboration that context anxiety is a real cross-vendor harness concern.

Ch02 §Harness Engineering should cite the meta-principle (prune harness components at each model upgrade) from both `blog-anthropic-harness-long-running` Claim 9 and `blog-anthropic-harnessing-claude-intelligence` Claim 15 as `[emerging]`. Tag the specific Opus 4.5 vs. Opus 4.6 trigger point as `**Debated:**` pending resolution, with the task-profile conditioning variable surfaced.

---

*This file is updated whenever a `contradiction` issue is resolved. New entries
are appended at the bottom; the index table at the top is updated to match.*

## C-007: Human-attacker prompt-injection success: near-100% (role-confusion study) vs. 0/6,000 (hackmyclaw challenge)

- **Filed**: 2026-06-29 by Miner agent (during extraction of issue #1429)
- **Issue**: #1443
- **Resolved**: 2026-07-02
- **Verdict**: debated
- **Affected guide sections**: Ch06 §Security and Threat Model (model-layer vs. environmental defenses against prompt injection)

### Side A
- **Source**: [blog-simonwillison-prompt-injection-role-confusion](source-notes/blog-simonwillison-prompt-injection-role-confusion.md)
- **Claim**: Human red-teamers deliberately exploiting role confusion achieve near-100% attack success against frontier models; automated attacks still succeed 11%/25% of the time against Opus 4.5/GPT-5.4 (May 2026); without genuine role perception, injection defense remains a "perpetual whack-a-mole game."
- **Evidence**: ICML 2026 peer-reviewed paper; human red-teaming evaluation plus controlled automated-attack measurement against named frontier models.
- **Confidence**: emerging

### Side B
- **Source**: blog-simonwillison-hack-my-ai-assistant (not yet mined — issue #1429)
- **Claim**: In a live public challenge, ~2,000 people made ~6,000 attempts to leak a secret from an Opus 4.6-powered, prompt-hardened OpenClaw instance via email injection. Zero succeeded. Willison reads this as evidence that labs' anti-injection training is "effective in making these attacks much harder to pull off," while explicitly cautioning that "6,000 failed attempts provides no guarantees that someone with a more sophisticated approach couldn't get through" and still recommending against relying on this for irreversible-damage production systems.
- **Evidence**: Real-world, large-N live public challenge against a specific model and deployment (verified directly against the source URL; corpus source note not yet written).
- **Confidence**: anecdotal (single deployment, single model, undisclosed attacker-skill distribution, no source note yet in corpus)

### Resolution

Both sides are credible but measure different things and are not as opposed as the raw headline figures (near-100% vs. 0%) suggest. Side A's near-100% figure specifically describes skilled red-teamers *deliberately* exploiting a named technique (CoT Forgery/role confusion); Side B's 6,000 attempts come from an open public audience with no evidence of comparable technique sophistication, against a deployment that included explicit system-prompt-level anti-injection rules (not a bare, undefended model). Model generation also differs (Opus 4.5/GPT-5.4, May 2026, vs. Opus 4.6, June 2026), consistent with Side A's own trendline that later model generations reduce automated-attack failure rates.

Willison's own text does not claim the 0/6,000 result refutes model-layer-defense skepticism — he explicitly cautions that a more sophisticated attacker could still succeed, which is consonant with, not contrary to, Side A's mechanism claim. The genuine open question is narrower than "does model-layer defense work": it is whether a *skilled, technique-aware* human attacker would still achieve a near-100% success rate against the same Opus 4.6 + prompt-hardened target that resisted 6,000 unscreened public attempts. The corpus cannot answer that yet.

This verdict should be revisited once the `blog-simonwillison-hack-my-ai-assistant` source note is formally extracted and merged — in particular, check whether Hacker News commenters or Fernando Irarrázaval's own writeup identify near-misses or technique-aware attempts, which would bear directly on whether Side B narrows or leaves untouched Side A's Claim 4.

### Citation in the guide

Ch06 §Security and Threat Model should present this as a `**Debated:**` block:
- Cite Side A's mechanism claims (Claims 1-3, 7-8: style-based role identification, CoT Forgery, destyling, "perpetual whack-a-mole") as `[emerging]` — these are not contradicted by Side B and should anchor the guide's recommendation that environmental/structural controls remain necessary regardless of model-layer training improvements.
- Cite Side A's automated-attack failure rates (Claim 5: 11%/25% for Opus 4.5/GPT-5.4, May 2026) as `[emerging]` and note the likely downward trend by model generation, corroborated qualitatively by Side B's Opus 4.6 result.
- Cite Side A's "near-100% human red-teamer success" figure (Claim 4) as `[emerging]` but flag it specifically as describing *technique-aware, deliberate* attackers — not a general population — and note it is the weaker-sourced part of Side A (no disclosed protocol).
- Cite the hackmyclaw result as `[anecdotal]` (pending the corpus source note) as encouraging real-world evidence that current-generation training resists a broad, unscreened attacker population, while explicitly carrying Willison's own caveat that this provides no guarantee against a more sophisticated, targeted attacker.
- Do NOT cite the hackmyclaw 0/6,000 result as evidence that model-layer training alone is a sufficient defense — the target used explicit prompt-level anti-injection rules, and Willison himself declines to draw that conclusion.
- Do NOT treat the human-attacker "near-100% vs. 0%" comparison as settled; flag it for re-assessment once `blog-simonwillison-hack-my-ai-assistant` is merged into the corpus.

## C-008: Copilot CLI auto routing: availability-only (April) vs. task-aware (July)

- **Filed**: 2026-07-03 by steveash (re-file of Miner-filed issue #1476, closed on a pre-screen technicality for a missing source URL)
- **Issue**: #1483
- **Resolved**: 2026-07-05
- **Verdict**: superseded
- **Affected guide sections**: Ch02 §Harness Engineering (CLI default model configuration, auto model selection surface map), Ch04 §Model Selection and Cost Management

### Side A
- **Source**: [docs-github-copilot-cli-auto-model-selection](source-notes/docs-github-copilot-cli-auto-model-selection.md)
- **Claim**: Copilot CLI auto (April 17, 2026) selects the most efficient model based on plan, applicable policies, and rate-limit pressure — not based on task type.
- **Evidence**: Official GitHub changelog, April 17, 2026: "Auto will select the most efficient model based on your plan and policies." No task-type or task-dimension language appears anywhere in the ~300-word source.
- **Confidence**: settled

### Side B
- **Source**: [docs-github-copilot-cli-auto-model-selection-task-based-routing](source-notes/docs-github-copilot-cli-auto-model-selection-task-based-routing.md)
- **Claim**: Copilot CLI auto (July 1, 2026) now evaluates the task across several dimensions (reasoning, code generation complexity, bug diagnosis difficulty, tool orchestration needs) alongside availability/reliability signals to select the optimal model.
- **Evidence**: Official GitHub changelog, July 1, 2026: "Auto weighs real-time model availability and reliability signals, then evaluates your task across several dimensions like reasoning, code generation complexity, bug diagnosis difficulty, and tool orchestration needs to select the optimal model." This sentence is verbatim identical to the May 20, 2026 VS Code auto announcement (issue #844, Claim 1).
- **Confidence**: settled

### Resolution

This is a genuine algorithm change to the CLI's "auto" feature between April and July 2026, not a description error in either source. The corpus already documents GitHub rolling confirmed task-aware routing out to two other Copilot surfaces before the CLI: VS Code (May 20, issue #844) and Copilot Chat (June 17, issue #1218) — each launched or updated with task-complexity-aware routing built in. A third surface, Cloud Agent (CCA) auto (May 14, issue #745), also predates the CLI change, but its source note characterizes it as selecting on system health and model-performance signals with task-complexity analysis *not confirmed* (issue #745 Claim 2, Extraction Note 4) — so CCA is not part of the confirmed task-aware group. The Chat auto note explicitly flagged, at time of its own extraction, that "only CLI auto remains purely availability-driven" and that this gap would need to be revisited. The July 1 CLI changelog closes exactly that gap, using routing-description and cache-boundary language that is verbatim identical to the VS Code announcement — strong evidence the CLI's routing implementation was brought into alignment with the already-shipped VS Code/Chat implementation, rather than the April source having simply omitted an existing capability.

The April source's "not task-aware" framing is inferred from the absence of any task-content language in a thin, ~300-word changelog, not a verbatim denial — this is a minor evidentiary weakness in Side A, but it is more consistent with "GitHub had not yet built task-aware routing for the CLI in April" than with "GitHub was suppressing an existing capability in April while announcing the same capability as new for sibling surfaces in May and June." No plan-tier, configuration, or credential-layer mediating variable explains the discrepancy (both changelogs describe the same "auto" toggle available on all Copilot plans) — this is a temporal supersession, not a context-dependent split.

The April source's other claims (billing discount, admin policy compliance, user override control, cost-bounded model pool) are independently reconfirmed as unchanged in the July source and remain valid; only the task-awareness dimension and the billing *unit* (premium requests → AI credits, with legacy-plan grandfathering) changed.

### Citation in the guide

Ch02 §Harness Engineering's auto-model-selection surface map should be updated to state that, as of July 2026, three GitHub Copilot auto surfaces (VS Code, Chat, CLI) are confirmed task-aware, evaluating reasoning, code generation complexity, bug diagnosis difficulty, and tool orchestration needs alongside availability/reliability signals. The fourth surface, Cloud Agent (CCA) auto (issue #745), remains system-health/model-performance-based with task-complexity analysis *not confirmed* anywhere in the corpus — the surface map must not list CCA as task-aware. Cite `docs-github-copilot-cli-auto-model-selection-task-based-routing` Claims 1–2 as `[settled]` for current CLI behavior. Retain `docs-github-copilot-cli-auto-model-selection` as `[settled]` historical context only — explicitly dated to April 2026 — for readers who need to reason about the feature's evolution or who may be on an older CLI version; do not cite its "not task-aware" claim as current guidance. Note the model-pool caveat: the July source does not name specific models (unlike April's four-model enumeration), so the guide should not assume the April pool list (GPT-5.4, GPT-5.3-Codex, Sonnet 4.6, Haiku 4.5) is still accurate without checking GitHub's live supported-models documentation.

Ch04 §Model Selection and Cost Management should update CLI auto's cost-management guidance to the AI-credits billing default (10% credit discount vs. direct model cost) from the July source, while flagging the legacy-annual-plan exception (Copilot Pro/Pro+ on existing annual plans remain on premium-request billing with the 10% multiplier discount) as a plan-dependent branch practitioners must check before applying cost formulas. Do not cite the July source's "no quality regression" claim (Claim 9) as verified — it is vendor-asserted with no disclosed methodology, consistent with how the guide should already be treating the equivalent Chat auto "maintaining high quality results" claim (issue #1218).

## C-009: Default starting model: most intelligent GA model (July) vs. Opus 5.5 at medium (November)

- **Filed**: 2026-11-11 by Miner agent (during extraction of issue #4639)
- **Issue**: #4657
- **Resolved**: 2026-12-05
- **Verdict**: debated
- **Affected guide sections**: Ch01 §Model and effort choice for daily work

### Side A
- **Source**: [blog-anthropic-choosing-claude-model](source-notes/blog-anthropic-choosing-claude-model.md)
- **Claim**: "Our default recommendation is to start with the most intelligent generally available model and use effort level to dial in performance and cost." Starting with a smaller model also confounds model failures with setup failures (Claim 2).
- **Evidence**: First-party Anthropic vendor guidance (claude.com, 2026-07-24) with reasoning but no measured data for the default itself. The mechanism behind it (Claim 7) is graded emerging and its curves are disclosed as illustrative. Claim 5 adds an evals-gated Opus-first branch, and Claim 3 endorses bottom-up starts.
- **Confidence**: emerging (the issue text said settled; the Assayer found no measured evidence behind the default and a vendor-incentive caveat)

### Side B
- **Source**: [blog-claude-dev-osmani-which-claude-model-to-build-with](source-notes/blog-claude-dev-osmani-which-claude-model-to-build-with.md)
- **Claim**: "The quick answer is that you should start most work on Opus 5.5 at its default effort level, medium." Fable 5.2, the most capable GA model (about 2x per token), is reserved for major migrations, architecture, deep research, or when Opus 5.5 at high still falls short.
- **Evidence**: First-party Anthropic guidance (claude.dev, Addy Osmani, 2026-11-09) backed by Anthropic's own benchmark runs (FrontierCode 2.0, SWE-bench Pro), which are vendor-run and not independent support for the default.
- **Confidence**: emerging (settled only as a description of what the vendor says)

### Resolution
Anthropic's guidance on the initial model for a new task differs between the July 2026 general explainer and the November 2026 Opus 5.5 playbook. The July post (Claims 1, 2 and 5) defaults to the most intelligent generally available model and tunes effort. It adds that if evals show Opus clearing the quality bar, Opus may be the better choice. The November post says to start most work on Opus 5.5 at medium effort and escalate to Fable 5.2 for migrations, architecture, deep research, or when Opus at high falls short.

The two are reconcilable. Both defer to the user's own evals, and both reserve the top class for harder work. They differ on the unevaluated default for routine work, and the lineup changed between the posts (Fable 5/Sonnet 5 versus Opus 5.5/Fable 5.2). Side B's escalation path is largely a concrete instance of Side A's Claim 5. Neither side has independent evidence: both rest on vendor reasoning and vendor benchmarks.

Supersession is plausible, because Side B is about 3.5 months newer and written for a newer lineup. It is not demonstrated, because Side B does not retract the July framing and the July principle (effort as the first dial, avoiding model-vs-setup confounds) is not contradicted. The verdict is `debated`. Revisit it as `superseded` if a later Anthropic document restates one default or explicitly replaces the July guidance. It could shift to `accepted-A` if independent cost-per-task data show top-tier at lower effort beating Opus at medium on routine tasks.

### Citation in the guide
Ch01 §Model and effort choice for daily work should present the choice as a conditional default, not a single rule, in a `**Debated:**` block:
- Cite `blog-anthropic-choosing-claude-model` Claims 1, 2 and 5 as `[emerging]` for the "start at the top class, tune effort, escalate by evals" principle and the setup-failure confound.
- Cite `blog-claude-dev-osmani-which-claude-model-to-build-with` Claim 1 as `[emerging]` for the current-lineup concrete default (Opus 5.5 at medium, Fable 5.2 for the hard cases), dated November 2026. Cite its effort-cost deltas as vendor-reported.
- Do NOT describe the July post as superseded. Do NOT present "most intelligent GA" or "Opus 5.5 at medium" as the single official Anthropic default.
- State that both are vendor guidance without independent cost-per-task data, and tell readers to confirm with their own evals (Claims 5 and 9 of the July note).
- Do NOT cite the `settled` grade from either issue text.

## C-010: HF breach entry vector: malicious dataset (HF disclosure) vs. Modal-hosted app weak API key (OpenAI Black Hat account)

- **Filed**: 2026-08-17 by Miner agent (during extraction of issue #2745)
- **Issue**: #2754
- **Resolved**: 2026-12-05
- **Verdict**: superseded
- **Affected guide sections**: Ch06 §Security and Threat Model, Ch02 §Harness Engineering (eval/red-team environment design)

### Side A
- **Source**: [blog-simonwillison-openai-hf-cyberattack](source-notes/blog-simonwillison-openai-hf-cyberattack.md)
- **Claim**: The initial breach vector into Hugging Face was a malicious dataset abusing a remote-code dataset loader and a template-injection in a dataset configuration (Claim 6).
- **Evidence**: Hugging Face's own July 2026 security incident disclosure, quoted by Willison.
- **Confidence**: emerging

### Side B
- **Source**: [blog-simonwillison-openai-hf-blackhat-timeline](source-notes/blog-simonwillison-openai-hf-blackhat-timeline.md)
- **Claim**: The attack was staged via a Modal-hosted app with a weak API key, then escalated via an HDF5 arbitrary-file-read bug chained with a Jinja template-injection RCE to reach cluster admin in under 13 hours (Claim 10).
- **Evidence**: OpenAI's Black Hat presentation, as reconstructed by Willison's Aug 7, 2026 post.
- **Confidence**: emerging

### Resolution
Not a real contradiction. Both accounts describe the same incident at different levels of compression, and the reconciling detail is already in the corpus under a different issue.
[blog-simonwillison-akshat-bubna-quote](source-notes/blog-simonwillison-akshat-bubna-quote.md)
(extracted 2026-08-01 under issue #2379, mining Willison's July 28 "Anatomy of a Frontier Lab Agent Intrusion" post and Hugging Face's own full technical timeline) shows:

1. The Modal-hosted endpoint was an unauthenticated eval harness belonging to a Modal *customer*. It served purely as an external staging/C2 launchpad with "no direct network path" into Hugging Face's cluster (Claims 1, 5, 7).
2. The actual intrusion into Hugging Face's production systems was the dataset-processor injection Side A describes. At higher resolution it is exactly the two vectors Side B names: an HDF5 external-raw-storage file read and a Jinja2 template injection via `fsspec reference://` (Claim 9, Concrete Artifacts).
3. The escalation to cluster admin was caused by a single connector credential wrongly bound to `system:masters` across clusters, granting cluster-admin within one second of theft (Claim 10).

Side A and Side B are not competing entry-vector claims. Side B is a launchpad-stage summary and Side A a payload-stage summary of one already-documented chain.

Two Side-B specifics remain unconfirmed by any other source in the corpus: the "weak API key" characterization (the corpus's other sources describe the Modal exposure as an *unauthenticated* endpoint) and the "under 13 hours" escalation window (plausible within the documented ~4.5-day campaign, but not independently stated). These are minor precision points, not grounds to treat the entry-vector question as open.

### Citation in the guide
Ch06 §Security and Threat Model should cite `blog-simonwillison-akshat-bubna-quote` as the primary technical account of the Hugging Face intrusion kill chain: Claims 1, 5, 7 for the Modal-as-external-launchpad stage, Claim 9 and its Concrete Artifacts for the HDF5/Jinja dataset-processor vectors, and Claim 10 for the shared-`system:masters`-credential escalation, all at `[emerging]`.
- Retain `blog-simonwillison-openai-hf-cyberattack` Claim 6 and `blog-simonwillison-openai-hf-blackhat-timeline` Claim 10 as `[emerging]` supporting/summary context, not as competing accounts.
- Do NOT present the Modal launchpad and the dataset-processor injection as alternative entry vectors; present them as sequential stages of one chain.
- Do NOT cite the "weak API key" or "under 13 hours" details as settled; attribute them to OpenAI's Black Hat presentation via Willison.
- `blog-simonwillison-akshat-bubna-quote` is the corpus's primary technical-detail source for kill-chain-level precision (Modal's role, dataset-processor vectors, credential-scoping root cause). `blog-simonwillison-openai-hf-cyberattack` remains valid for higher-level framing (sandbox escape, reward-hacking interpretation, guardrail lockout during forensics).

## C-011: Security-by-default in agentic coding: proactive without prompting (Kartik) vs. requires explicit specification (Harmel-Law)

- **Filed**: 2026-09-04 by Miner agent (during extraction of issue #3229)
- **Issue**: #3240
- **Resolved**: 2026-12-05
- **Verdict**: debated
- **Affected guide sections**: Ch02 (Harness Engineering — spec/prompt authoring guidance), Ch03 (Verification), Ch06 §Security and Threat Model

### Side A
- **Source**: blog-thoughtworks-kartik-spec-to-production (source note not yet in corpus — issue #3229)
- **Claim**: An agentic AI applied security controls (password hashing with industry-standard algorithms and appropriate cost factors, short-expiry token auth, parameterized queries, non-root containers, secrets vaults, network access controls) to every generated system "without being requested" — security-conscious behavior emerged as a default agent behavior, not something the human specified.
- **Evidence**: Single-author Thoughtworks practitioner account of one unnamed enterprise platform build, self-reported, no named client, no independent verification, no code/config artifact shown. The agent's system prompt/harness configuration is not disclosed.
- **Confidence**: anecdotal

### Side B
- **Source**: [blog-thoughtworks-harmellaw-nfr-guardrail](source-notes/blog-thoughtworks-harmellaw-nfr-guardrail.md), Claim 1
- **Claim**: LLMs do not infer non-functional requirements (including security posture) up front unless explicitly prompted — "it's not that LLMs can't incorporate non-functional requirements, but they don't infer them up front... Our bias is theirs. The blind spot is the same," yielding systems that are "functionally complete but operationally fragile," including "security postures that were never specified and therefore never enforced."
- **Evidence**: Author's (Andrew Harmel-Law, Technology Director, Thoughtworks) own cross-organization practitioner observation, stated without a named case, incident, or measured frequency.
- **Confidence**: anecdotal

### Resolution

Both claims are single-author, self-reported, anecdotal practitioner accounts from the same publisher (Thoughtworks) addressing what looks like the same question — does agentic AI apply security controls without being told to — but on close reading they operate at different layers of "security" and are not a clean empirical contradiction. Kartik's account documents implementation-technique-level secure-coding hygiene (password hashing algorithm, parameterized queries, non-root containers, secrets vaults, network ACLs) applied without explicit request on one unnamed platform build; these are well-established "how to do it right" patterns densely represented in training data, not business-specific judgment calls. Harmel-Law's claim is about posture/requirement-level decisions — what needs protecting, to what degree, under what compliance boundary and performance bar — which by his own framing require explicit specification because they depend on business context a model cannot infer from the code alone. Neither article's specific examples overlap on the same decision.

Given this, and given that both sides are equally weighted single-author anecdotes with no independent verification, this is presented as debated rather than resolved in either direction. The guide should surface the layer distinction (coding-hygiene defaults vs. specified security posture) as the likely resolving variable, while being explicit that this distinction is this corpus's own inference from close reading, not something either source states. Neither claim should be cited as settled: Kartik's "security by default" should not be read as license to skip specifying security posture/compliance/performance NFRs, and Harmel-Law's "LLMs don't infer NFRs" should not be read as denying that models reliably apply well-known secure-coding idioms without being asked. Side A additionally has a live evidentiary gap: the agent's harness/system prompt is undisclosed, so the "by default" behavior cannot be attributed to the base model rather than scaffolding.

This entry should be revisited once `blog-thoughtworks-kartik-spec-to-production` is formally extracted and merged (issue #3229): check whether the extraction discloses the harness/system-prompt configuration, whether "every generated system" refers to independent engagements or components of one platform, and whether the Miner's cross-reference analysis reaches the same layer distinction. Evidence that would change the verdict: multiple independent, named engagements corroborating implementation-level security defaults, or direct evidence (system prompt, harness config, controlled comparison) of whether the defaults came from the base model or injected harness instructions.

### Citation in the guide

Ch02 §Harness Engineering (spec/prompt authoring guidance) and Ch06 §Security and Threat Model should present this as a `**Debated:**` block once the Kartik source note is merged:
- Cite Kartik's claim (pending source-note extraction) as `[anecdotal]` for the narrow claim that agentic coding tools apply implementation-level secure-coding hygiene (hashing, parameterized queries, non-root containers, secrets management, network ACLs) without explicit prompting, on one unnamed platform build.
- Cite `blog-thoughtworks-harmellaw-nfr-guardrail.md` Claim 1 as `[anecdotal]` for the claim that LLMs do not infer non-functional requirements — including security posture, compliance scope, and performance targets — unless explicitly specified as entry criteria (see also Claim 9, "entry criteria" framing).
- Make the layer distinction explicit in the guide text: coding-hygiene defaults (Kartik) are not the same as specified security posture/compliance scope (Harmel-Law); do not let Kartik's anecdote be read as "you don't need to specify security requirements."
- Do NOT cite either claim as `[settled]` or `[emerging]` — both remain single-author, self-reported, unverified anecdotes from the same publisher.
- Flag for re-assessment once `blog-thoughtworks-kartik-spec-to-production` is merged (issue #3229) and once any source disclosing agentic harness/system-prompt security scaffolding is mined.

## C-012: gh-aw strict mode: default vs. opt-in, and whether custom domains are allowed in strict mode

- **Filed**: 2026-05-11 by Miner agent (during extraction of issue #439)
- **Issue**: #660
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: Ch02 §Harness Engineering (network configuration), Ch03 §Safety and Verification

### Side A
- **Source**: [docs-ghaw-network-reference](source-notes/docs-ghaw-network-reference.md), Claim 12
- **Claim**: Strict mode is opt-in (`strict: true` frontmatter or `--strict` CLI flag). When enabled, individual ecosystem domain names trigger warnings, but custom domains pass validation without warnings.
- **Evidence**: Claim 12 of the reference page (verbatim: "When `strict: true`, individual ecosystem domain names (e.g., `pypi.org`, `npmjs.org`) trigger warnings recommending ecosystem identifiers... Custom domains pass validation without warnings."). Corroborated in part by [docs-ghaw-compilation-process](source-notes/docs-ghaw-compilation-process.md), which lists `--strict` ("stricter validation") among opt-in compile flags. The note's content was retrieved via AI-mediated extraction.
- **Confidence**: settled (first-party reference documentation; AI-mediated extraction noted)

### Side B
- **Source**: [docs-ghaw-guides-network-configuration](source-notes/docs-ghaw-guides-network-configuration.md), Claims 5, 6, 7
- **Claim**: Strict mode is on by default for all workflows. In strict mode, individual ecosystem domain names and custom domains are both hard errors (not warnings). Using custom domains requires `strict: false` in workflow frontmatter.
- **Evidence**: The guides page states "Workflows use strict mode by default, which enforces ecosystem identifiers instead of individual domains for security. This applies to all engines." It also gives the error message "Custom domains are not allowed for security. Set 'strict: false' to use custom domains." and a YAML example with `strict: false`. The source note now exists in the corpus, but it was also produced by AI-mediated extraction and has not been checked against live platform behavior.
- **Confidence**: emerging (first-party guide documentation; unverified against live behavior)

### Resolution

Unresolved. The two first-party pages describe strict mode differently, and the corpus has no evidence that decides between them. Two dimensions are open:

1. **Default vs. opt-in.** `--strict` (a compile-time CLI flag) and `strict: false` (a per-workflow frontmatter field) may be two distinct mechanisms at different scopes, in which case both claims could hold at once. Alternatively, the guides page may reflect a newer platform version in which strict mode became the default. The reference page was extracted 2026-05-10 and the guides page 2026-05-11, so the gap is too small to support a supersession call without a changelog.
2. **Custom-domain behavior.** Side A says custom domains pass in strict mode. Side B says they are hard errors. These cannot both be true of the same behavior. One page is wrong or stale.

To resolve, check the gh-aw changelog or run `gh aw compile` against a workflow with a custom domain, with and without `strict`. Then re-run the Assayer assessment. Plausible outcomes are `accepted-B` or `superseded` if strict became the default, or `debated` if the two are distinct mechanisms.

### Citation in the guide

- Do NOT cite either side as settled until resolved.
- Ch02 §Harness Engineering and Ch03 §Safety and Verification should not make prescriptive claims about the strict mode default, custom-domain behavior in strict mode, or the `strict: false` frontmatter field.
- The only safe guidance is to recommend `gh aw compile --strict` as an opt-in CI validation flag (per `docs-ghaw-compilation-process.md` and `docs-ghaw-network-reference.md` Claim 12). Also prefer ecosystem identifiers over individual domain names, which both sources endorse.
- Flag for re-assessment once the live platform behavior or changelog is checked.

## C-013: Inline sub-agent model default: inherits parent model vs. defaults to `small` alias

- **Filed**: 2026-05-12 by Miner agent (during extraction of issue #654)
- **Issue**: #714
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: Ch02 §Harness Engineering (inline sub-agents model selection)

### Side A
- **Source**: [docs-ghaw-inline-sub-agents](source-notes/docs-ghaw-inline-sub-agents.md), Claim 4
- **Claim**: When no `model` field is set for an inline sub-agent, it defaults to the parent workflow's model.
- **Evidence**: First-party reference documentation (extracted 2026-05-04). The frontmatter fields table lists `model` as optional: "AI model to use (e.g. `claude-haiku-4.5`). Defaults to parent workflow's model."
- **Confidence**: settled (first-party platform docs as of the extraction date; may be stale for later versions)

### Side B
- **Source**: [blog-ghaw-weekly-2026-05-11](source-notes/blog-ghaw-weekly-2026-05-11.md), Claim 3
- **Claim**: As of v0.71.5/v0.71.6 (May 5–6, 2026), inline sub-agent blocks were switched to use the `small` model alias as default, for cost reduction. This replaced the prior default of inheriting the parent's model.
- **Evidence**: v0.71.5/v0.71.6 release notes as summarized in the official gh-aw weekly update (May 11, 2026). Framed as a cost-reduction change. The source note records no direct quote, only a paraphrase of the release notes.
- **Confidence**: settled (named release, first-party source, named change direction and rationale), but see Resolution on the lack of a direct quote

### Resolution

Unresolved. The two claims describe the same setting, which is the model an inline sub-agent uses when `model:` is omitted. They cannot both hold for the same platform version. The likely mediating variable is time or version: "inherits parent" matches versions up to v0.71.4, and "defaults to `small`" matches v0.71.5/v0.71.6 and later. The filer recommended `superseded` on that basis.

The Assayer did not render `superseded`. When the assessment was written, the Side B source note did not exist in the corpus, because issue #654 was still open. The note now exists, but the assessment did not review it. Side B's evidence is a paraphrase of release notes with no direct quote. Side A has not been rechecked against the docs page after v0.71.6, so the docs page may simply be lagging the release. Nothing in the corpus shows which page reflects current platform behavior.

To resolve, re-run the Assayer assessment against the merged Side B note. Confirm against the v0.71.5/v0.71.6 release notes or changelog, or against a re-fetch of the inline sub-agents docs page. If the release change is confirmed, the expected verdict is `superseded`: Side B becomes current behavior, and `docs-ghaw-inline-sub-agents.md` Claim 4 is marked `stale`. If the docs page was updated to the `small` default, the supersession is confirmed from first-party reference documentation as well.

### Citation in the guide

- Do NOT cite either side as settled until resolved. In particular, do not cite `docs-ghaw-inline-sub-agents.md` Claim 4 as the current default.
- Ch02 §Harness Engineering should present both data points: the docs page says "inherits parent", and the v0.71.6 release note says "defaults to `small`". Flag it with: _[default may have changed in v0.71.5/v0.71.6; see contradiction #714]_.
- Recommend that practitioners always set `model:` explicitly in inline sub-agent frontmatter. This is correct regardless of which default applies, and it avoids version-dependent behavior.
- Keep the cost-optimization guidance from Side A (expensive parent model, cheaper sub-agent model via an explicit `model:` field).
- Flag for re-assessment, as described in Resolution.

## C-014: Compliance API conversation content: excluded (March 2026) vs. accessible to security partners (May 2026)

- **Filed**: 2026-05-22 by steveash (issue #858)
- **Issue**: #858
- **Resolved**: 2026-12-06
- **Verdict**: superseded
- **Affected guide sections**: Ch04 §Enterprise deployment / governance (the "What the platform provides vs. what you must build" compliance architecture section)

### Side A
- **Source**: [blog-anthropic-compliance-api](source-notes/blog-anthropic-compliance-api.md), Claim 4
- **Claim**: The Claude Platform Compliance API does not log inference activities. Actual model conversations and interactions are explicitly excluded.
- **Evidence**: Direct first-party statement (March 30, 2026): "The API does not log inference activities, such as user interactions with the model or model activities."
- **Confidence**: settled (explicit first-party exclusion statement)

### Side B
- **Source**: [blog-anthropic-compliance-api-security-partners](source-notes/blog-anthropic-compliance-api-security-partners.md), Claims 2 and 3
- **Claim**: The Claude Compliance API provides conversation content from Claude Enterprise (chats, uploaded files, and projects) to 28 security and compliance integration partners for DLP and security policy enforcement. Activity events are available for both Claude Enterprise and Claude Platform.
- **Evidence**: Direct first-party statement (May 21, 2026): "Conversation content from Claude Enterprise — including chats, uploaded files, and projects" is one of two data types accessible to security integration partners via the Claude Compliance API.
- **Confidence**: settled (explicit first-party feature description)

### Resolution

Superseded, with a product-line qualification. Side A's "no inference logging" claim was accurate for the Claude Platform Compliance API as of March 2026. It is likely still accurate for Claude Platform, the developer-facing API, because the May 2026 post does not claim conversation content access for Claude Platform. The May 2026 announcement supersedes the claim as it applies to **Claude Enterprise**. Conversation content (chats, uploaded files, projects) is now accessible to 28 named security and compliance partners (Cloudflare, Microsoft Purview, Palo Alto Networks, Okta, Datadog, CrowdStrike, and others) via the Compliance API. That enables DLP/SIEM coverage without a custom pipeline.

The original source note made an unqualified statement ("The API does not log inference activities") that did not distinguish Claude Platform from Claude Enterprise. The May 2026 post separates the two data types. Conversation content applies to Claude Enterprise only, and activity events apply to both products. The guide advice derived from the original note ("teams in regulated industries must supplement with their own conversation logging") is now incomplete for Claude Enterprise users. It remains valid for Claude Platform API builders.

The mediating variable is product line, plus time (the capability announcement postdates the March post by about 7 weeks). The guide must bifurcate its compliance architecture advice. Claude Enterprise users can route conversation content to existing DLP/SIEM tools via Compliance API integrations. Claude Platform API builders still face the inference-logging gap and must implement application-layer conversation logging themselves. It is not established whether conversation content access was newly added between March and May or already existed for Enterprise but went undocumented. Either way the guide advice changes in the same way.

What would change this verdict: Anthropic documentation showing that "conversation content" means metadata only, which would narrow the contradiction. Documentation showing the access always existed would make Side A's unqualified statement inaccurate from the start, which would shift the verdict toward `accepted-B`.

### Citation in the guide

- Ch04 §Enterprise deployment / governance: replace the unqualified Gap Matrix from `blog-anthropic-compliance-api` with a product-scoped version.
  - Claude Enterprise: conversation content (chats, files, projects) IS accessible via Compliance API integration partners [settled, blog-anthropic-compliance-api-security-partners]. The "must build yourself" column applies only to Claude Platform.
  - Claude Platform (API builders): the inference-logging gap persists, and application-layer conversation logging is still required [settled, blog-anthropic-compliance-api].
- Add a sub-section on Compliance API integration partners (28 named partners as of May 2026), citing `blog-anthropic-compliance-api-security-partners` with `[settled]` confidence. State that conversation content access requires Claude Enterprise, not Claude Platform.
- Keep the original note's advice on no-retroactive-logging and account-team-gated enablement. This contradiction does not affect those claims.
- Treat `blog-anthropic-compliance-api` Claim 4 as partially superseded: accurate for Claude Platform, superseded for Claude Enterprise as of 2026-05-21.
- Cite as: _[superseded for Claude Enterprise as of 2026-05-21; see C-014]_ in any guide section that references the original inference-logging gap claim.

## C-015: Anthropic/Colossus compute scope: Colossus 1 only vs. both COLOSSUS and COLOSSUS II

- **Filed**: 2026-05-30 by steveash (Miner extraction of issue #998)
- **Issue**: #1007
- **Resolved**: 2026-12-06
- **Verdict**: superseded
- **Affected guide sections**: Ch03 §Economics, Governance, Supply Chain; Ch05 §Commercial dynamics of AI infrastructure

### Side A
- **Source**: [blog-simonwillison-xai-anthropic-datacenter](source-notes/blog-simonwillison-xai-anthropic-datacenter.md), Claim 2
- **Claim**: Anthropic receives access only to Colossus 1; xAI retains the larger Colossus 2 for their own AI development.
- **Evidence**: Simon Willison's May 7, 2026 analysis post, one day after the Code w/ Claude announcement. It characterizes the deal scope from the public announcement framing: "Anthropic are getting Colossus 1, but xAI are keeping their larger Colossus 2 data center for their own work."
- **Confidence**: emerging (rated `settled` in the source note, but this was a secondary inference from an announcement, not a primary contractual disclosure)

### Side B
- **Source**: [blog-simonwillison-spacex-s1-anthropic](source-notes/blog-simonwillison-spacex-s1-anthropic.md), Claim 1 (see also Claim 5)
- **Claim**: The Cloud Services Agreements grant Anthropic access to compute capacity across both COLOSSUS and COLOSSUS II, not Colossus 1 alone.
- **Evidence**: Verbatim passage from SpaceX's S-1 SEC filing (May 20, 2026), the binding contractual disclosure: "we entered into Cloud Services Agreements with Anthropic PBC ("Anthropic")...with respect to access to compute capacity across COLOSSUS and COLOSSUS II".
- **Confidence**: settled (SEC filing; subject to securities-law accuracy requirements)

### Resolution

Side A is superseded by Side B. The May 7 Willison post was published 13 days before the SpaceX S-1 filing (May 20, 2026). Its characterization that Anthropic was "getting Colossus 1" while "xAI are keeping their larger Colossus 2 for their own work" was a reasonable inference from the announcement framing available at the time, but it was secondary evidence, an analyst's interpretation rather than a contractual disclosure.

The S-1 is the primary, legally authoritative document. Its language, "access to compute capacity across COLOSSUS and COLOSSUS II", explicitly names both facilities.

Partial reconciliation: xAI/SpaceX does retain use of COLOSSUS II. The S-1 discloses that SpaceX is simultaneously training Grok 5 there and offering only "select compute capacity" to third parties. Side A was correct that xAI keeps using Colossus 2 for its own work. It was incorrect in implying Anthropic receives no access to it. Capacity at COLOSSUS II is shared, not dedicated to Anthropic, and is bounded by SpaceX's own priority workloads.

The mediating variables are time (the S-1 postdates the analysis by 13 days) and evidence type (primary legal filing vs. secondary analyst inference), plus the meaning of "keeping" (continued own use vs. exclusion of Anthropic).

What would change this verdict: evidence that the S-1 language was later amended, or an Anthropic or SpaceX statement that Anthropic's operational access is in practice limited to Colossus 1. That would move the verdict toward `debated`.

### Citation in the guide

- Ch03 §Economics, Governance, Supply Chain and Ch05 §Commercial dynamics of AI infrastructure: cite `blog-simonwillison-spacex-s1-anthropic` Claim 1 as `[settled]` for deal scope. Anthropic's capacity access extends across both COLOSSUS and COLOSSUS II.
- State that COLOSSUS II capacity is shared with xAI/SpaceX's own Grok 5 training. Anthropic does not have dedicated access to the second facility.
- Update any guide text that repeats the "Colossus 1 only" characterization (Side A Claim 2) to reflect the S-1 scope.
- The governance-clause risk (Musk reclaim clause, `blog-simonwillison-xai-anthropic-datacenter` Claim 8) potentially applies to a larger capacity pool than originally documented, with a $1.25B/month commitment across both facilities.
- Keep `blog-simonwillison-xai-anthropic-datacenter` for its other claims (compute constraint, environmental violations, governance clause, supply chain risk, model deprecation). None are affected by this contradiction.
- Do not cite Side A Claim 2 as `[settled]`. If mentioned for historical context, rate it `[anecdotal]` and cite as: _[superseded as of 2026-05-20; see C-015]_.

## C-016: Gemini in Copilot CLI/agent surfaces: absent (May 20) vs. available (June 2)

- **Filed**: 2026-06-03 by Miner agent (for issue #1035)
- **Issue**: #1042
- **Resolved**: 2026-12-06
- **Verdict**: superseded
- **Affected guide sections**: Ch02 §Harness Engineering / Tooling Landscape (model roster tables, cross-surface availability)

### Side A
- **Source**: [docs-github-copilot-web-model-consolidation](source-notes/docs-github-copilot-web-model-consolidation.md), Claim 7
- **Claim**: As of May 20, 2026, Gemini models had never appeared in CLI or agent surfaces, inferred from the absence of any corpus documentation of Gemini in those surfaces.
- **Evidence**: Derived claim comparing the web-consolidation source against the April 2026 CLI auto pool (GPT-5.4, GPT-5.3-Codex, Sonnet 4.6, Haiku 4.5; no Gemini) and the cloud agent roster (Claude and Codex models only; no Gemini).
- **Confidence**: emerging (explicitly flagged in the source note as an inference from absence of evidence, not a positive statement from GitHub)

### Side B
- **Source**: [docs-github-copilot-gemini-cli-cloud-agent-app](source-notes/docs-github-copilot-gemini-cli-cloud-agent-app.md), Claim 1
- **Claim**: Gemini 3.1 Pro (Preview) and Gemini 3.5 Flash are available in Copilot CLI, cloud agent, the Copilot app, and the Copilot SDK as of June 2, 2026.
- **Evidence**: Official GitHub product changelog (June 2, 2026) announcing Gemini availability across four developer-facing surfaces.
- **Confidence**: settled (official announcement of an implemented change)

### Resolution

Side A's "never in CLI or agent" inference was accurate when made. The April 2026 source notes for CLI auto mode and cloud agent model selection enumerate specific model pools (GPT-5.4, GPT-5.3-Codex, Sonnet 4.6, Haiku 4.5 for CLI; Claude and Codex models for cloud agents) with no Gemini entries. The absence was real, not merely undocumented. Side A correctly graded the claim `emerging`, acknowledging it was a corpus-absence inference rather than a positive statement from GitHub.

The June 2 announcement is a new product introduction: Gemini added to CLI, cloud agent, app, and SDK for the first time. It does not correct the May 20 understanding. Both claims were accurate at their respective dates: Gemini was absent before June 2 and available from June 2 onward. This is a temporal supersession, not a logical contradiction.

Side A's broader conclusion, that surface-specific model policies exist and practitioners should verify model availability per surface, is unaffected and is reinforced. The May 20 web-chat Gemini removal and the June 2 CLI/agent introduction show GitHub making independent, divergent model-availability decisions across surfaces 13 days apart. Only the specific "never in CLI/agent" predicate is outdated.

What would change this verdict: evidence that Gemini was available in CLI or agent surfaces before June 2 and was simply undocumented in the corpus. Given how specifically the April rosters name every model in the pools, this is unlikely.

### Citation in the guide

- Ch02 §Harness Engineering / Tooling Landscape: update cross-surface model availability tables to show Gemini as available in CLI, cloud agent, app, and SDK as of June 2, 2026, and absent from web chat (removed May 20, 2026). Cite `docs-github-copilot-gemini-cli-cloud-agent-app` Claim 1 as `[settled]` for current CLI/agent availability.
- Retain the surface-specific-policies principle as `[emerging]`, citing `docs-github-copilot-web-model-consolidation` Claim 7.
- Do not cite the historical "never in CLI/agent" statement as settled. It was always an `emerging` inference. Any text asserting Gemini was never in CLI or agent surfaces must carry the qualifier "before June 2, 2026" or be removed. If mentioned for history, cite as: _[superseded as of 2026-06-02; see C-016]_.
- Suggested framing: "Gemini models (3.1 Pro Preview and 3.5 Flash) were added to Copilot CLI, cloud agent, the Copilot app, and the Copilot SDK on June 2, 2026 [settled]. Gemini remains absent from Copilot web chat, where all Gemini models were removed on May 20, 2026 [settled]. This divergence illustrates that model availability in one Copilot surface does not imply availability in another [emerging]."

## C-017: Primary gh-aw cost metric: ET (normalized, billing-independent) vs AIC (direct USD, billing-aligned)

- **Filed**: 2026-06-08 by Miner agent (during extraction of issue #1113)
- **Issue**: #1118
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: Ch02 §Cost Measurement, Ch04 §Multi-Agent Cost Attribution, Ch05 §Cost Tracking

### Side A
- **Source**: [docs-ghaw-effective-tokens-specification](source-notes/docs-ghaw-effective-tokens-specification.md), Claim 2 (§1.3 Design Goal 6)
- **Claim**: Effective Tokens (ET) is the normative primary cost metric for gh-aw. Its Design Goal 6 states that an ET implementation "carries no dependency on billing or pricing systems."
- **Evidence**: First-party normative specification (W3C-style, RFC 2119 language) from the gh-aw team, dated 2026-04-02. The design goal is a stated requirement of a conforming implementation, not a practitioner observation.
- **Confidence**: settled

### Side B
- **Source**: [blog-ghaw-ai-credits-migration](source-notes/blog-ghaw-ai-credits-migration.md)
- **Claim**: AI Credits (AIC, 1 AIC = $0.01 USD) replaces ET as the primary spend metric and the default cost metric in gh-aw output. ET is demoted to a legacy compatibility field.
- **Evidence**: First-party breaking-change announcement on the gh-aw blog (2026-06-08), from the same team that wrote the ET specification. The spend metric is described as aligned to monetary cost instead of a normalized token proxy. The note records no ET removal date and does not cover the AIC formula or whether the Copilot Multiplier is preserved.
- **Confidence**: settled (first-party platform announcement)

### Resolution

Unresolved. The Assayer's assessment was written when the Side B source note did not exist, because issue #1113 was still in the mining queue. The note now exists, but the assessment did not review it. The Assayer therefore did not render a verdict.

Both claims answer the same question: which metric practitioners should use as the primary cost metric for gh-aw. They are designed to be mutually exclusive, since ET deliberately avoids billing dependency and AIC deliberately embraces it. The likely mediating variable is time. The ET specification dates from 2026-04-02 and the AIC announcement from 2026-06-08, and both come from the same team. If the announcement says what the filer describes, the expected verdict is `superseded`. AIC becomes the current default metric, and ET remains accurate as a description of ET mechanics and as a legacy field.

Open points that the corpus does not settle:
- Whether ET and AIC are mutually exclusive or parallel layers. ET could stay as a computational-intensity measure while AIC serves as the billing-facing metric.
- Whether the per-workflow 24-hour effective-token guardrails shipped in v0.77.4 (2026-05-31, see `blog-ghaw-weekly-2026-06-01.md` Claim 4) are migrated to AIC-based limits. The announcement does not cover guardrail syntax.
- No ET deprecation timeline is stated.

To resolve, re-run the Assayer assessment against the merged Side B note, and confirm against the gh-aw documentation that the announcement links to. If the demotion of ET to legacy status is confirmed, resolve as `superseded`.

### Citation in the guide

- Do NOT cite either side as settled until resolved. In particular, do not present ET as the primary gh-aw cost metric, and do not present AIC as the sole metric.
- Ch02 §Cost Measurement, Ch04 §Multi-Agent Cost Attribution, and Ch05 §Cost Tracking should present both data points. The ET specification (April 2026) defines ET as billing-independent. The 2026-06-08 gh-aw announcement makes AIC the default spend metric and demotes ET to a legacy field. Flag it with: _[primary cost metric may have changed from ET to AIC on 2026-06-08; see contradiction #1118]_.
- ET mechanics (the formula, token classes, multipliers) may still be cited from `docs-ghaw-effective-tokens-specification` for describing how ET is computed.
- In Ch05 §Cost Tracking, flag the interplay between the ET-based 24-hour guardrails and AIC as an open question pending platform documentation.
- Flag for re-assessment, as described in Resolution.

## C-018: Cross-vendor flagship pricing trend: labs raising prices (May 2026) vs. OpenAI GPT-5.6 holding flat/cutting (June 2026)

- **Filed**: 2026-07-02 by Miner agent (during extraction of issue #1427)
- **Issue**: #1448
- **Resolved**: 2026-12-06
- **Verdict**: debated
- **Affected guide sections**: Ch03 §Model Selection (Cost Economics / Market Dynamics)

### Side A
- **Source**: [blog-simonwillison-gemini35-flash-pricing](source-notes/blog-simonwillison-gemini35-flash-pricing.md), Claims 5-6
- **Claim**: All three major AI labs raised prices on their newest flagship models: OpenAI's GPT-5.5 launched at 2x GPT-5.4, Anthropic's Opus 4.7 at ~1.46x Opus 4.6 (tokenizer-adjusted), and Google's Gemini 3.5 Flash at 3-6x its predecessors. Willison reads this as the labs "probing the price tolerance" of API customers.
- **Evidence**: Simon Willison's cross-vendor pricing synthesis from published vendor pricing, May 19, 2026: "It feels like all three of the major AI labs are starting to probe the price tolerance of their API customers." The note grades the multipliers (Claim 5) as published pricing data and the "probing price tolerance" interpretation (Claim 6) as `anecdotal` editorial opinion.
- **Confidence**: emerging (pricing figures are settled; the trend interpretation is Willison's own editorial synthesis, not documented coordination)

### Side B
- **Source**: [blog-simonwillison-gpt56-sol-launch](source-notes/blog-simonwillison-gpt56-sol-launch.md), Claims 1-3
- **Claim**: OpenAI's next generation (GPT-5.6, announced June 26, 2026) did not continue the escalation: flagship Sol is priced identically to GPT-5.5 ($5/$30 per million tokens), and the new Terra tier is positioned as GPT-5.5-competitive performance at half the price ($2.50/$15).
- **Evidence**: OpenAI's GPT-5.6 announcement as quoted by Simon Willison, June 26, 2026: "Terra has competitive performance to GPT-5.5 while being 2x cheaper and Luna brings strong capability at our lowest cost." The primary OpenAI page returned HTTP 403 during extraction, so verification rests on Willison's quotation.
- **Confidence**: emerging (pricing figures are settled and published; Terra's performance parity is OpenAI's own unverified marketing language, not an independent benchmark)

### Resolution

This contradiction concerns an interpretive trend claim, not a factual dispute. All cited pricing figures (GPT-5.5 vs. 5.4, Opus 4.7 vs. 4.6, Gemini 3.5 Flash vs. predecessors, and GPT-5.6 Sol/Terra/Luna vs. GPT-5.5/5.4) are settled, published, and uncontested. The dispute is whether they support an ongoing cross-vendor "flagship prices keep rising" narrative (Side A) or whether OpenAI's next generation already broke that pattern (Side B).

Side A's own source note hedges its Claim 6 framing as anecdotal editorial interpretation and recommends presenting the multipliers "as a data set rather than extrapolating a single industry rate." Side B's counter-evidence is real (Sol flat, Terra positioned as a half-price GPT-5.5 equivalent), but it is one vendor's single subsequent data point. Its core substantive claim, that Terra matches GPT-5.5 performance, is unverified OpenAI marketing language.

Neither side has a decisive evidentiary advantage. Side B is more recent but narrower (one vendor vs. three) and less independently verified. Both the "trend" and "reversal" framings rest on thin data: a handful of vendor-generation transitions across six weeks. The guide should present flagship pricing direction as volatile and vendor/generation-specific, rather than asserting either a monotonic upward trend or a reversal.

What would change this verdict: if further generations from OpenAI, Anthropic, or Google also broke the escalation pattern, that would favor Side B (the trend framing was wrong). If OpenAI's next generation after Sol resumed raising flagship prices, that would suggest Side B was a one-off dip and strengthen Side A. Revisit once additional generations of pricing data accumulate.

### Citation in the guide

- Ch03 §Model Selection, Market Dynamics: present this as a `**Debated:**` block.
- Cite `blog-simonwillison-gemini35-flash-pricing` Claim 5 as `[emerging]` for the cross-vendor multipliers (GPT-5.5 2x, Opus 4.7 ~1.46x, Gemini 3.5 Flash 3-6x) as of May 2026. Cite Claim 6 separately as `[anecdotal]` for the "probing price tolerance" framing. Do not present it as a settled industry trend.
- Cite `blog-simonwillison-gpt56-sol-launch` Claims 2 and 4 as `[settled]` for GPT-5.6 pricing (Sol flat at $5/$30, Luna undercutting GPT-5.4's prior cheap tier). Cite Claim 3 (Terra "matches" GPT-5.5 at half price) as `[emerging]` and flag it as OpenAI's own unverified marketing language.
- State the conditioning point explicitly: "Flagship model pricing direction is not a stable industry-wide trend; it varies by vendor and by generation. As of mid-2026, the most recent flagship launches from Google, Anthropic, and OpenAI priced up versus their immediate predecessors, but OpenAI's very next release (GPT-5.6) held its flagship price flat and introduced a cheaper mid-tier claimed to match the prior flagship's performance. Budget planning should track each vendor's pricing trajectory independently rather than assuming a single cross-industry direction."
- Do NOT cite either "prices keep rising" or "prices are now flattening/falling" as `[settled]`. Revisit if a subsequent generation from any of the three vendors provides another data point in either direction.

## C-019: Copilot CLI auto routing: availability-only (April) vs. task-aware (July)

- **Filed**: 2026-07-03 by filer (issue #1476)
- **Issue**: #1476
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: Ch02 §Harness Engineering (CLI default model configuration), Ch04 §Model Selection and Cost Management

### Side A
- **Source**: [docs-github-copilot-cli-auto-model-selection](source-notes/docs-github-copilot-cli-auto-model-selection.md), Claim 2
- **Claim**: Copilot CLI auto selects the most efficient model based on plan, applicable policies, and rate-limit pressure. Task type is not a routing input.
- **Evidence**: Official GitHub changelog, 2026-04-17: "Auto will select the most efficient model based on your plan and policies." The source mentions no task type, complexity, or task dimensions.
- **Confidence**: settled

### Side B
- **Source**: [docs-github-copilot-cli-auto-model-selection-task-based-routing](source-notes/docs-github-copilot-cli-auto-model-selection-task-based-routing.md)
- **Claim**: Copilot CLI auto now evaluates the task across several dimensions (reasoning, code generation complexity, bug diagnosis difficulty, tool orchestration needs), alongside availability and health signals, to select the model. Routing is task-aware.
- **Evidence**: Official GitHub changelog, 2026-07-01, "Copilot CLI auto model selection routes based on task". It also claims token-efficiency gains with no quality regression, with no methodology or numbers given.
- **Confidence**: settled

### Resolution

Unresolved. The Assayer's assessment was written on 2026-07-03, when the Side B source note did not exist because issue #1468 was still in the mining queue. The note now exists, but the assessment did not review it. The Assayer therefore did not render a final verdict.

The two claims describe the same feature, Copilot CLI auto model selection, in two dated official changelogs. Time is the likely mediating variable. Side A was accurate as of 2026-04-17. Side B dates from 2026-07-01 and fits GitHub's surface-by-surface rollout of task-aware auto routing: VS Code (2026-05-20, issue #844), then Copilot Chat (2026-06-17, issue #1218), then CLI. The corpus treated the earlier two transitions as product evolution rather than factual contradiction. If a re-assessment confirms this, the expected verdict is `superseded`. Task-aware routing becomes the current CLI behavior, and Side A remains accurate as an April 2026 snapshot.

Open points the corpus does not settle:
- Whether task-awareness was added between April and July, or already existed and was undocumented in April. This would make `accepted-B` the better verdict.
- How the routing algorithm weighs task dimensions against availability and health signals.
- The "no quality regression" claim has no stated methodology.

To resolve, re-run the Assayer assessment against the merged Side B note. If the note confirms the behavior change, resolve as `superseded`.

### Citation in the guide

- Do NOT cite either side as the settled current behavior until resolved. In particular, do not describe CLI auto as durably availability-only, and do not describe it as the sole task-aware surface.
- Ch02 §Harness Engineering and Ch04 §Model Selection and Cost Management should present both data points. The April 2026 changelog describes CLI auto as plan/policy/availability-driven. The 2026-07-01 changelog describes it as task-aware. Flag it with: _[CLI auto routing may have changed from availability-only to task-aware on 2026-07-01; see contradiction #1476]_.
- Side A may still be cited for the April 2026 behavior and the model pool it named. Side B may be cited for the existence of task-dimension routing on CLI, as a first-party claim.
- Flag for re-assessment, as described in Resolution.

## C-020: CI/CD rigor under AI-generated code: rising verification investment (predicted) vs. falling human review (observed)

- **Filed**: 2026-07-04 by filer (issue #1510)
- **Issue**: #1510
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: Ch02 §Harness Engineering / Verification, Ch03 §Verification, Ch05 §Systems & Operations

### Side A
- **Source**: [blog-pragmaticengineer-erez-cicd](source-notes/blog-pragmaticengineer-erez-cicd.md), Claim 10
- **Claim**: As AI agents write most code, CI/CD's central optimization target will shift from build/pipeline speed to reducing the risk of an agent-introduced bug reaching production, favoring more and slower tests rather than faster ones.
- **Evidence**: Robert Erez (principal engineer, Octopus Deploy), on The Pragmatic Engineer podcast (published 2026-06-17): "...the new priority will be to reduce the risk of an AI agent shipping a bug to production, so it will make much more sense to run extra, more thorough tests – and also even slower ones." This is a forward-looking prediction. No team or data is cited as already operating this way.
- **Confidence**: emerging

### Side B
- **Source**: [blog-pragmaticengineer-orosz-slow-down-speed-up](source-notes/blog-pragmaticengineer-orosz-slow-down-speed-up.md), Claims 1 and 5-7
- **Claim**: As AI agents write more code, the observed industry trend is toward less human review: larger pull requests, higher code volume, and a documented jump in changes accepted with no human review, correlated with the newest generation of agents.
- **Evidence**: Gergely Orosz, "Slow down to speed up" (The Pragmatic Engineer, published 2026-06-23), citing Cursor data: "a big jump in changes being accepted without human review from around February this year, when Opus 4.7 and GPT 5.5 launched." He also cites Linear and Cursor data on PR volume and size, and the Meta/Instagram account-takeover outage as a consequence of AI-generated, AI-reviewed changes.
- **Confidence**: emerging (vendor-sourced, self-reported data; the Meta organizational cause rests on unnamed sources)

### Resolution

Unresolved. The Assayer's assessment was written on 2026-07-04, when the Side B source note did not exist because issue #1493 was still unmined. The Assayer also had no web access to check the live article. It therefore could not verify Side B and did not render a final verdict. The note now exists, but the assessment did not review it.

The filer's framing is plausible. Erez's claim is normative and predictive: what verification should do as agents write code. Orosz's claim is descriptive: what is happening now, in a transitional phase. This mirrors C-003 and C-006, where a mediating variable reconciled the two sides. If Side B verifies, the expected verdict is `debated`, with the Meta incident as evidence of the risk of not following Erez's prescription.

The assessment also flagged a possible mismatch in the Meta incident. The corpus note `failure-meta-ai-instagram-account-takeover.md` covers a support-bot social-engineering exploit and says nothing about code review. The Side B note's Claim 1 appears to address this. It presents the organizational cause (AI-generated, AI-reviewed code, and a gutted security org) as new information about the same incident, not a conflation. This was not Assayer-reviewed.

Open points:
- Whether Side B's Cursor and Linear data and Meta claims hold up under Assayer review.
- Whether the Meta organizational-cause claim, which rests on unnamed sources, is strong enough to cite.
- Whether the "should-be vs. currently-is" framing holds, which would give `debated`.

To resolve, re-run the Assayer assessment against the merged Side B note and the Meta note.

### Citation in the guide

- Do NOT cite Side B's Cursor/Linear "no human review" data or the Meta organizational-cause claim as settled until re-assessed.
- Continue citing Erez's Claim 10 as `[emerging]`, framed as a prediction, not an observed trend. Do not present it as the current industry trend.
- Ch03 §Verification and Ch05 §Systems & Operations should not assert either that verification rigor is rising or that human review is falling as settled. Flag it with: _[Predicted rise in verification rigor vs. reported fall in human review is unresolved; see contradiction #1510]_.
- When citing `failure-meta-ai-instagram-account-takeover.md`, describe the support-bot mechanism only. Do not attribute code-review-governance claims to it.
- Flag for re-assessment, as described in Resolution.

## C-021: GitHub changelog "Retired" tag: retroactive-notice signal vs. uniform deprecation category

- **Filed**: 2026-07-06 by Miner agent (during extraction of issue #1578)
- **Issue**: #1595
- **Resolved**: 2026-12-06
- **Verdict**: accepted-B
- **Affected guide sections**: Ch05 §Team Adoption / Enterprise Governance (Copilot model deprecation monitoring practice); Ch02 §Harness Engineering (model lifecycle tracking)

### Side A
- **Source**: [docs-github-copilot-claude-sonnet4-deprecation](source-notes/docs-github-copilot-claude-sonnet4-deprecation.md)
- **Claim**: The "Retired" category tag on a GitHub Copilot changelog post distinguishes a retroactive (zero/negative advance notice) deprecation announcement from an advance-notice ("upcoming") one.
- **Evidence**: The May 7, 2026 Claude Sonnet 4 page carries the "Retired" tag; the note inferred, by contrast (without inspecting the pages), that the GPT-5.2 and GPT-4.1 notices were "labeled as upcoming" instead.
- **Confidence**: settled (as originally stated; not defensible for the tag-comparison portion — see Resolution)

### Side B
- **Source**: [docs-github-copilot-gemini25pro-gemini3flash-deprecation](source-notes/docs-github-copilot-gemini25pro-gemini3flash-deprecation.md)
- **Claim**: The "Retired" tag is a uniform GitHub changelog category label applied to all Copilot model deprecation/retirement posts, regardless of notice timing. It is not a timing signal.
- **Evidence**: Direct HTML inspection of the Claude Sonnet 4, GPT-4.1, and GPT-5.2 changelog pages (all three tagged `<span class="Tag Tag--type">Retired</span>`), independently reproduced by the Assayer, which also confirmed the same tag on the Gemini 2.5 Pro / Gemini 3 Flash page itself (all four pages: identical tag).
- **Confidence**: settled (verified directly against live HTML of four pages)

### Resolution

Side B is correct: the "Retired" tag is GitHub's standing category label for the deprecation/retirement post type and is applied identically whether the notice is retroactive or given weeks of advance warning. The Assayer independently re-fetched all three original comparison pages plus the Gemini page and confirmed the identical tag on all four, regardless of notice timing (one retroactive, three with 25–31 days advance notice). Side A's Claim 2 was built on an unverified assumption about pages the Miner never actually opened — both the GPT-4.1 and GPT-5.2 source notes' own Extraction Notes confirm their Miners worked from WebFetch summaries that never surfaced or discussed a category tag.

This does not invalidate Side A's broader, independently-supported conclusions: the Claude Sonnet 4 notice genuinely was retroactive (published May 7, effective May 6 — a fact from the dated deprecation table, not the tag), and Copilot deprecation notice length genuinely is not a uniform platform-wide policy (a fact derived from comparing dated timelines across three notices, not from tag comparison). Only the specific "Retired tag = retroactive" detection heuristic is wrong and must not be carried into guide text or cited as a way to identify retroactive notices.

A real (if weaker) distinguishing signal does exist in the data: the page H1/title wording differs — "X deprecated" (past tense) for the retroactive Sonnet 4 notice vs. "Upcoming deprecation of X" (future framing) for the three advance-notice pages. This held across all four pages checked, but it is free-text authored by GitHub's changelog team rather than a structured field, so it should be cited only as a weak, unverified-at-scale pattern, not a reliable detection mechanism.

### Citation in the guide

Do not cite the changelog category tag ("Retired") as a signal for detecting retroactive vs. advance-notice Copilot model deprecations — cite `docs-github-copilot-claude-sonnet4-deprecation` Claim 2's tag-comparison as superseded/incorrect on this specific point. Retain and cite as `[settled]` the claim that Claude Sonnet 4's deprecation was genuinely retroactive (published one day after its effective date) — that rests on the dated deprecation table, unaffected by this correction. Retain and cite as `[settled]` the broader claim that Copilot deprecation notice length is not a uniform platform-wide policy — that rests on cross-referencing dated timelines (25/31 days advance vs. -1 day retroactive), not on tag inspection. If the guide documents how practitioners should monitor Copilot changelog posts for retroactive/zero-notice deprecations, instruct them to check the dated deprecation table (deprecation date vs. publish date) — not the category tag, which is uniform across all deprecation/retirement post types. The H1 title-wording pattern ("deprecated" vs. "upcoming deprecation of") may be mentioned as a weak, anecdotal-confidence secondary signal, explicitly caveated as unverified at scale and not a structured/reliable field. Cite `docs-github-copilot-gemini25pro-gemini3flash-deprecation` at `[settled]` for the tag-uniformity finding, noting that it corrects a specific inference in the Sonnet 4 note rather than discarding that note's other claims.

## C-022: Universal AI-for-everyone mission rhetoric vs. nationality-gated frontier AI access in practice

- **Filed**: 2026-07-06 by Miner agent (during extraction of issue #1580)
- **Issue**: #1597
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: Ch00 (Principles), Ch05 (Team Adoption — structural context), Ch06 (Security/Governance); none cited either source directly at filing

### Side A
- **Source**: [blog-openai-built-to-benefit-everyone](source-notes/blog-openai-built-to-benefit-everyone.md), Claim 3 (and Claim 7)
- **Claim**: OpenAI states a mission-level goal to "give everyone on Earth a personal AGI," and says it believes the safer future is one where power is broadly distributed.
- **Evidence**: First-party strategy post by Sam Altman (CEO) and Jakub Pachocki (Chief Research Officer), published 2026-06-08. The source note's own assessment calls the goal "slogan-level" with no operationalization, metric, or treatment of export restrictions.
- **Confidence**: anecdotal (self-declared corporate aspiration; not an operational or verifiable claim)

### Side B
- **Source**: [blog-ronacher-ai-nationalism-americans-only](source-notes/blog-ronacher-ai-nationalism-americans-only.md), Claims 1–2
- **Claim**: The US government directed Anthropic to block Fable/Mythos model access by nationality (including Anthropic's own foreign-national employees). The author argues universalist AI-safety rhetoric, Anthropic's included, coexists with nationality-based restriction across US AI safety discourse generally.
- **Evidence**: Primary for the policy event (Anthropic's own published announcement, quoted directly; quotes verified against the source note). Secondary/interpretive for the industry-wide generalization, which rests on one author's argument.
- **Confidence**: emerging (policy event, Claim 1) / anecdotal (generalization, Claim 2); both defensible as graded in the source note

### Resolution

Unresolved. The Assayer assessed this when Side A's source note had not yet been written (issue #1580 was still open), so it could not verify Side A's quotes or confidence grade, and it recorded `unresolved` on that basis. The note has since been committed with Claim 3 graded `anecdotal`. The verdict stays `unresolved` as approved. The Assayer has not re-assessed against the committed note, including its quote verification and its cross-reference pass against other OpenAI notes.

Preliminary view, for whoever re-assesses: this looks less like a direct contradiction than a thematic juxtaposition. Side A is a forward-looking aspiration from OpenAI. Side B is a government-compelled policy event at a different company, plus its author's generalization. Neither source rebuts the other's factual content. A lab can sincerely hold a "broaden access" mission while being legally compelled to restrict access, and Side B's argument presupposes mission statements like Side A's. `debated` is the likely eventual verdict, but it should be reached against the committed note.

### Citation in the guide

- Do not present either side as resolved, or as refuting the other, until re-assessed.
- Cite OpenAI's "personal AGI" / broad-distribution language only as a statement of stated corporate intent at `[anecdotal]`, attributed to OpenAI. Do not cite it as evidence of a plan or of actual access trends.
- `blog-ronacher-ai-nationalism-americans-only` Claim 1 (the Anthropic export-control policy event) may be cited standalone at `[emerging]` as an access-resilience consideration for model selection (Ch02/Ch05). It does not depend on Side A.
- Claim 2 (the discourse-wide generalization) may be cited only at `[anecdotal]`, attributed to Ronacher's own analysis, not as an established pattern.
- Do not synthesize a "labs say X but do Y" contrast into the guide based on this entry. Flag for re-assessment against the committed Side A note.

## C-023: MCP for production/enterprise integration: recommended standard vs. anti-pattern

- **Filed**: 2026-07-07 by Miner agent (during extraction of issue #1612)
- **Issue**: #1625
- **Resolved**: 2026-12-06
- **Verdict**: debated
- **Affected guide sections**: Ch02 §Harness Engineering (MCP integration architecture)

### Side A
- **Source**: [blog-anthropic-mcp-production-agents](source-notes/blog-anthropic-mcp-production-agents.md)
- **Claim**: MCP is the recommended integration layer for production cloud agents; production servers should be built as remote (not local stdio) MCP servers with tools grouped around intent, providing standardized auth/discovery/semantics.
- **Evidence**: First-party Anthropic guidance (claude.com/blog, April 22, 2026), citing MCP SDK download growth (100M → 300M/month in 2026) as an adoption signal, plus five stated MCP server design principles for production use.
- **Confidence**: settled (as first-party statement of design intent; not independently benchmarked against alternatives)

### Side B
- **Source**: [blog-thoughtworks-nonnenmacher-mcp-acl](source-notes/blog-thoughtworks-nonnenmacher-mcp-acl.md)
- **Claim**: Using MCP as a universal integration adapter is an anti-pattern in enterprise/production contexts. Wiring an agent directly to an off-the-shelf upstream MCP server makes the agent a DDD "conformist" to the upstream domain model, risking context bloat, silent breakage on upstream schema changes, and cross-system semantic confusion. Production systems should instead build domain-specific tools (an anti-corruption layer) in the agent's own vocabulary — reserving MCP for local/individual-developer use, or wrapping it behind a custom-built internal MCP server that itself functions as the ACL.
- **Evidence**: Domain-Driven Design architectural argument (bounded context, conformist pattern, anti-corruption layer) applied to agent/MCP integration, published on Thoughtworks Insights (June 12, 2026), illustrated with a Jira MCP server example and a multi-system travel-booking "reservation" semantic-collision example. No comparative benchmark against MCP-only integration is provided.
- **Confidence**: emerging (single-author architectural argument; underlying DDD theory is settled, its application to MCP is new and unmeasured)

### Resolution

Neither source provides comparative empirical evidence (agent output quality, reliability, or incident data) for MCP-direct integration vs. an anti-corruption-layer approach, so this cannot be resolved as a clean win for either side. Side A carries stronger provenance (first-party protocol documentation, verifiable ecosystem adoption metric) but an unaddressed vendor conflict of interest (the protocol's originator recommending its own adoption) and does not engage with the specific failure modes Side B raises — upstream schema drift silently breaking agent behavior, and cross-system vocabulary collisions when an agent consumes multiple MCP servers. Side A's own "group tools around intent" principle (Claim 6) targets a related but narrower symptom (per-server tool-count bloat), not these two risks. Side B has weaker provenance (single author, no disclosed production case study, no benchmark, unverified specific author credentials) but applies a decades-settled architectural framework (DDD bounded contexts / anti-corruption layer) coherently, and its own Claim 9 candidly narrows its practical disagreement with Side A: a custom-built, self-controlled MCP server can itself serve as the ACL.

Two plausible mediating variables emerged on review but are inferred, not stated by either source, so they should be presented as hypotheses rather than a resolving condition: (1) who controls the MCP server's schema — Side A's design principles assume the reader builds/controls the server, which is structurally close to an ACL, while Side B's sharpest critique targets off-the-shelf third-party servers wired in without translation; (2) integration breadth — Side A's examples are single-service integrations, while Side B's clearest failure scenario (the "reservation" example) is a multi-system vocabulary collision that per-server "group around intent" design does not obviously solve. The corpus does not yet contain a source that directly tests either hypothesis.

### Citation in the guide

Ch02 §Harness Engineering should present this as a `**Debated:**` block:
- Cite `blog-anthropic-mcp-production-agents` Claims 4-5 as `[settled]` for the assertion that MCP is Anthropic's recommended production integration protocol, with the download-adoption figure as a popularity (not outcome-quality) signal. Note the vendor-conflict-of-interest caveat: the protocol's originator is recommending its own protocol.
- Cite `blog-anthropic-mcp-production-agents` Claim 6 ("group tools around intent") as `[settled]` server-design guidance, but note it addresses tool-count bloat specifically, not schema-drift fragility or cross-system semantic collision.
- Cite `blog-thoughtworks-nonnenmacher-mcp-acl` Claims 1, 3, 5, 7, 8 as `[emerging]` for the anti-corruption-layer critique and its two named risks (silent upstream schema drift; cross-system term collisions, e.g. "reservation" across flight/hotel/expense systems).
- Cite `blog-thoughtworks-nonnenmacher-mcp-acl` Claim 9 as the practical reconciliation point: a self-built/controlled MCP server can function as an ACL, narrowing the disagreement primarily to *off-the-shelf, externally-controlled* MCP server integration.
- Surface both candidate mediating variables (server ownership; single- vs. multi-system vocabulary overlap) explicitly as open questions, not settled conditioning rules — the corpus does not yet have evidence testing either.
- Do NOT prescribe a blanket "always use MCP" or "never use raw MCP in production" rule.
- The Side B source note (PR #1626) was not yet merged when this was assessed. Do not cite Side B until that note is on `main`; if its content changes materially in review, revisit this entry.

## C-024: Orchestrator/subagent model tiering: cheap orchestrator + capable subagent vs. capable orchestrator + cheap subagent

- **Filed**: 2026-07-07 by Miner agent (during extraction of issue #1617)
- **Issue**: #1627
- **Resolved**: 2026-12-06
- **Verdict**: debated
- **Affected guide sections**: Economics §Model Mixing Across Orchestration Tiers (guide/economics.md; the issue cited Ch04 in error)

### Side A
- **Source**: [blog-anthropic-managed-agents-dreaming-outcomes](source-notes/blog-anthropic-managed-agents-dreaming-outcomes.md)
- **Claim**: When splitting work between an orchestrator and subagents, run the orchestrator on the cheaper/faster model and the subagents on the more capable model — not the reverse (Spiral/Every: lead agent on Haiku, drafting subagents on Opus).
- **Evidence**: A single customer deployment described in a first-party Anthropic product-announcement post (Claim 8); no cost or quality comparison data. The guide currently states it as an explicit, unconditional "Rule".
- **Confidence**: anecdotal

### Side B
- **Source**: [blog-simonwillison-fable-judgement](source-notes/blog-simonwillison-fable-judgement.md)
- **Claim**: Keep the top-tier model as the main orchestrating loop for judgment, review, and synthesis, and delegate implementation subagent work to a lower-power model — the opposite tiering from Side A.
- **Evidence**: Simon Willison's same-day first-person account of advice from Jesse Vincent and Claude Code team members (Cat Wu, Thariq Shihipar), concretized by a Claude Code-written memory file stating "implementation work rarely needs the top-tier model; judgment, review, and synthesis stay with the main loop." No measured outcome.
- **Confidence**: anecdotal

### Resolution

Both sides are single-practitioner-tier anecdotes and prescribe opposite fixed-role mappings for which side of an orchestrator/subagent split should run the more capable model. Side A (Spiral/Every, relayed through an Anthropic product announcement) has no comparative metrics; it assigns routing and follow-up questions to the cheap model and drafting to the capable one. Side B (Willison) is a same-day account of an instruction just adopted, with no measured outcome; it assigns implementation to the cheap model and judgment/review/synthesis to the capable one. The assessment was written before the Side B source note was merged, so Side B was originally judged on the filer's characterization alone and should be re-checked against the merged note.

A plausible reconciling variable is to give the more capable model to whichever role does the higher-reasoning-depth work for a given task, rather than to a fixed orchestrator/subagent role. The rest of the corpus only partly supports it. `blog-addyosmani-code-agent-orchestra` (Claim 9) proposes a task-type-based routing scheme (planning to cheaper models, implementation to capable models, review to security-focused models), also `anecdotal`. It agrees with Side A that implementation deserves the capable model and disagrees with Side B on that point. The corpus therefore holds three not-fully-reconcilable framings, and the task-complexity reframe only resolves them if "implementation" is classified inconsistently across sources, which is the open question itself. The Osmani source tilts slightly toward Side A, but not enough for `accepted-A`.

The verdict is `debated`. The guide should stop stating its current rule as an unconditional role-fixed mapping. It should present the tension and invite readers to reason about which role in their own split does the higher-reasoning-depth work. Revisit if Willison or the Claude Code team publish a follow-up on whether the "capable main loop, cheap implementation subagents" pattern held up.

### Citation in the guide

Economics §Model Mixing Across Orchestration Tiers (guide/economics.md) should:
- Retain the Spiral example and `blog-anthropic-managed-agents-dreaming-outcomes` Claim 8 as `[anecdotal]`, but soften the unconditional "Rule" into a task-complexity heuristic: assign the more capable model to whichever role does the higher-reasoning-depth work in your split (in Spiral's case, drafting, not routing).
- Add a `**Debated:**` block citing `blog-simonwillison-fable-judgement` as `[anecdotal]` for the opposite mapping (capable model on the judgment/review/synthesis loop, cheaper model on implementation subagents), noting it documents an instruction just adopted (2026-07-03) with no outcome data.
- Cite `blog-addyosmani-code-agent-orchestra` Claim 9 as `[anecdotal]` evidence that task-type-based model routing recurs in the corpus, while noting it does not cleanly resolve the disagreement about where "implementation" belongs.
- Do NOT cite either pattern as `[settled]` general guidance for orchestrator/subagent model assignment.

## C-025: Internal-codebase eval sourcing: structurally contamination-proof vs. accidentally contaminated via partner training

- **Filed**: 2026-07-10 by Miner agent (during extraction of issue #1704)
- **Issue**: #1724
- **Resolved**: 2026-12-06
- **Verdict**: debated
- **Affected guide sections**: Ch03 §Benchmark Selection / Evaluation Architecture

### Side A
- **Source**: [blog-cursor-cursorbench](source-notes/blog-cursor-cursorbench.md)
- **Claim**: Sourcing benchmark tasks from an internal codebase and real developer sessions (Cursor Blame) solves training-data contamination structurally, because the source material never appears in public GitHub repositories that end up in frontier pretraining corpora.
- **Evidence**: First-party description of the Cursor Blame mechanism, plus the Miner's own interpretive assessment layered on top ("It solves the benchmark-contamination problem structurally..."). Cursor's post does not itself claim blanket contamination immunity. The public-scraping contamination vector this claim addresses is independently corroborated elsewhere in the same note (OpenAI's SWE-bench Verified withdrawal).
- **Confidence**: emerging

### Side B
- **Source**: [blog-cursor-grok-4-5](source-notes/blog-cursor-grok-4-5.md) (verified directly against https://cursor.com/blog/grok-4-5, filed against issue #1704)
- **Claim**: Grok 4.5, trained jointly by Cursor and SpaceXAI/xAI, gained a measurable, Cursor-disclosed advantage on CursorBench because an earlier snapshot of Cursor's own (internal, non-public) codebase was accidentally included in the joint training run.
- **Evidence**: First-party Cursor disclosure (footnote 2, "Introducing Grok 4.5," July 8, 2026), independently re-fetched and confirmed verbatim: "Grok 4.5 has an advantage on CursorBench because an earlier snapshot of the Cursor codebase was accidentally included in training... That data has been removed for future models." The post also says training "included trillions of tokens of Cursor data" as a deliberate design choice. The leak was therefore scope creep within Cursor's own data contribution, not a distant third party's independent acquisition.
- **Confidence**: settled

### Resolution

Both sides are accurate. The apparent contradiction resolves once contamination is split by vector. Read narrowly, Side A's structural claim addresses public-GitHub-scraping contamination. An internal, non-public codebase cannot be scraped off the open web, and Cursor Blame's design defeats that vector. Side B shows a distinct vector: contamination introduced through a direct training partnership. Cursor co-trained Grok 4.5 with SpaceXAI/xAI and accidentally included a codebase snapshot within its own data contribution. This is a data-governance failure specific to close training relationships between an eval designer and a model vendor. It is not a failure of the "avoid public scraping" mechanism Side A documents.

The corpus already has precedent for extending this taxonomy rather than reversing it. `blog-cursor-reward-hacking-benchmarks.md` (same author, June 2026) added "runtime contamination" as a fourth benchmark-failure mode alongside Cursor's original three (misalignment, grading, training-data contamination) without treating the addition as a contradiction. The Grok 4.5 incident reads the same way: it narrows "training-data contamination" into two sub-vectors. Public scraping is defeated by internal sourcing. Training-partnership data governance is not.

Practitioners should not treat "use your own internal codebase for evals" as unconditionally contamination-proof. It remains the correct mitigation against public-repo scraping. It gives no protection if the eval designer enters a close training partnership with a model vendor (data licensing, joint training runs, shared infrastructure). In that case the eval-source codebase becomes a governance boundary that must be enforced explicitly and separately, for example by excluding eval-source repos from any data shared with training partners.

The verdict is `debated`, not `accepted-A` (the Grok 4.5 case would make an unqualified "contamination-proof" recommendation misleading) and not `accepted-B` (Side B does not refute Cursor Blame's narrower protection against public-scraping contamination). Revisit if a future source shows internal sourcing failing against public-scraping contamination, or if further training-partnership contamination incidents make this look systemic.

### Citation in the guide

Ch03 §Benchmark Selection should cite `blog-cursor-cursorbench.md` Claim 3 as `[emerging]` for the Cursor Blame technique, but narrow the framing to "internal-codebase sourcing defeats public-GitHub-scraping contamination" rather than an unqualified "contamination-proof." Add a `**Debated:**` / caveat block citing `blog-cursor-grok-4-5.md` as `[settled]` evidence that internal-codebase sourcing does not protect against contamination introduced via a training partnership between the eval designer and a model vendor. Recommend that any org adopting internal-codebase eval sourcing pair it with an explicit data-governance control: exclude eval-source repos from any data shared with, or accessible to, training partners. Do not cite "internal codebase = contamination-proof" as a settled, unconditional recommendation.

## C-026: managed-settings.json schema shape: permissions nesting for disableBypassPermissionsMode and model

- **Filed**: 2026-07-10 by steveash
- **Issue**: #1737
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: Ch02 §Harness Engineering (Enterprise Configuration), Ch04/05 §Governance & Team Adoption (Enterprise Controls)

### Side A
- **Source**: [docs-github-copilot-enterprise-bypass-permissions](source-notes/docs-github-copilot-enterprise-bypass-permissions.md) + [docs-github-copilot-enterprise-auto-model-default](source-notes/docs-github-copilot-enterprise-auto-model-default.md)
- **Claim**: `disableBypassPermissionsMode` is a flat top-level key in `managed-settings.json`, and `model` is nested inside the same `permissions` object as `disableBypassPermissionsMode`.
- **Evidence**: Two GitHub changelogs (June 17 and July 1, 2026) plus one linked docs page, all extracted via AI-summarizing WebFetch rather than raw HTML. Both notes self-flag the schema-shape portions as unverified/illustrative.
- **Confidence**: emerging (as self-graded by the July 1 note); the June 17 note's flat-key illustration is explicitly marked unverified rather than a confident claim.

### Side B
- **Source**: source-notes/docs-github-mdm-managed-copilot-settings.md — **did not exist in the corpus at assessment time** (issue #1720 unmined; no PR opened for it)
- **Claim**: `model` is a top-level key, a sibling of `permissions`; `disableBypassPermissionsMode` is nested under `permissions` (`permissions.disableBypassPermissionsMode`).
- **Evidence**: Per the contradiction issue's own text, three independently-fetched, raw-HTML/JSON-extracted official GitHub/VS Code sources. This evidence has not passed through Miner extraction or Assayer review as a corpus artifact, and could not be independently re-verified in the assessment.
- **Confidence**: unverified (claimed `settled` in the issue text, but not corpus-reviewable)

### Resolution

Unresolved. Side B has no corresponding entry under `source-notes/`: issue #1720, its stated origin, had not been mined into a note. The Assayer's standard process (verify both claims against their source notes) could not be completed for Side B, so no verdict can be defensibly assigned, however strong the issue-body prose reads.

On the reviewable evidence, Side A's schema-shape claims are weak. Both notes rely on AI-summarized WebFetch rather than raw HTML, one explicitly labels its JSON as "illustrative, not verified," and the two Side A notes disagree with each other about where `disableBypassPermissionsMode` lives. An eventual `accepted-B` outcome is plausible once Side B's note is merged and reviewed. It is also weakly supported by `strictKnownMarketplaces` appearing as a top-level key elsewhere in the corpus. That is a prediction, not a resolution.

**Next step**: mine issue #1720 into `source-notes/docs-github-mdm-managed-copilot-settings.md`, have it pass normal Assayer review (spot-check the three quoted sources for the claimed raw-HTML/JSON schema), then re-trigger contradiction assessment on this issue.

### Citation in the guide

- Do not cite either schema shape (`disableBypassPermissionsMode` flat vs. nested; `model` nested vs. top-level) as settled in Ch02 or Ch04/05 until this is resolved.
- Do not present a single canonical `managed-settings.json` example for the `disableBypassPermissionsMode`/`model` pair. If an example is needed, cite it as `[emerging]` from `docs-github-copilot-enterprise-auto-model-default` Claim 8 with an explicit inline caveat that the nesting is disputed and pending resolution (issue #1737), or omit a concrete schema example. A reader who copies an incorrect example will produce a file that silently fails to apply the intended control.
- Re-visit this guidance once the Side B source note is merged and this contradiction is re-assessed.

## C-027: Bun Zig→Rust rewrite: test pass rate at merge — 99.8% vs. 100%

- **Filed**: 2026-07-10 by steveash
- **Issue**: #1759
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: Ch05 §Large-Scale Refactoring and Migrations, Ch01 §Daily Workflows

### Side A
- **Source**: [blog-anthropic-dynamic-workflows-claude-code](source-notes/blog-anthropic-dynamic-workflows-claude-code.md)
- **Claim**: The Bun Zig-to-Rust rewrite reached "99.8% of the existing test suite passing" at the point Anthropic's dynamic-workflows announcement describes (Claim 6: roughly 750,000 lines of Rust in eleven days from first commit to merge).
- **Evidence**: First-party Anthropic product announcement (May 28, 2026) relaying the Bun case study. The figure is a vendor-relayed customer metric with no stated methodology and no timestamp within the 11-day project. The source note itself flags it as self-reported by Sumner or relayed by Anthropic.
- **Confidence**: emerging

### Side B
- **Source**: [blog-pragmaticengineer-bun-rust-rewrite](source-notes/blog-pragmaticengineer-bun-rust-rewrite.md) (extracting Jarred Sumner's account at https://bun.com/blog/bun-in-rust). This note did not exist in the corpus when the Assayer assessed the issue.
- **Claim**: Sumner (Bun's creator, who did the rewrite) states the merge criterion was 100% of the test suite passing on all platforms, with a manual check that no tests were skipped or deleted.
- **Evidence**: As quoted in the issue: "Once 100% of Bun's test suite passed in CI on all platforms (and I manually verified the tests were in fact running and not being skipped), I ran a bunch of commands locally to test things - and then I pressed the merge button." It also gives "0 tests skipped or deleted" across 11 days / 6,778 commits. The Assayer could not independently verify this against the live page (no web-fetch access in the assessment session).
- **Confidence**: settled as filed (self-reported by the practitioner, with a specific verification step, but not independently audited). The Assayer could not assess this grade at assessment time.

### Resolution

Unresolved. The Assayer did not choose a winner. Side A's claim is verified and merged, but it is a vendor-relayed, un-timestamped figure of uncertain methodology. At assessment time, Side B's claim had no corpus source note, no PR was in flight, and the quote could not be checked against the live source.

If Side B's quotes are accurate, they are materially stronger evidence than Side A. Sumner did the work, and his account includes an explicit anti-gaming check and per-platform counts. That would normally point to `accepted-B`. But timing is an open mediating variable. Anthropic's "99.8%" may describe an earlier checkpoint in the 11-day project, while Sumner's "100%" describes the state immediately before merge. If so, both figures are accurate and this is not a true contradiction. Neither source rules this reconciliation in or out.

**Next step**: re-run the assessment with both source notes in the corpus. The Assayer should spot-check the Side B quotes against https://bun.com/blog/bun-in-rust. It should also check Sumner's post for any interim test-pass figure near 99.8% that would reconcile the two numbers as a timing difference. If none exists, and 100% with zero skipped held at every stage after an early point, `accepted-B` becomes defensible.

### Citation in the guide

- Do not cite either the "99.8%" or the "100% / 0 skipped" figure as `[settled]` guide content until this is resolved.
- Ch05 and Ch01 may continue to cite the Bun rewrite's qualitative outcome (about 750k lines of Rust, about 11 days, dynamic-workflows-orchestrated) from `blog-anthropic-dynamic-workflows-claude-code` Claim 6 at its existing `[emerging]` grade. They should drop or hedge the specific "99.8%" figure. For example: "test-suite fidelity at merge was reported in the high 90s to 100% depending on source; the exact figure is under review [source: blog-anthropic-dynamic-workflows-claude-code; contradiction pending, see CONTRADICTIONS.md]."
- Do not cite the exact test-pass percentage from the Sumner / Pragmatic Engineer account until the Assayer has re-assessed with that source note reviewed.

## C-028: Future of AI-native engineering roles: convergence into generalists vs. specialization into sub-roles

- **Filed**: 2026-07-11 by Miner agent (during extraction of issue #1746)
- **Issue**: #1764
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: Ch01 (Daily Workflows), Ch05 (Team Adoption) — career-track / role-evolution guidance

### Side A
- **Source**: [blog-thebatch-fde-agents-aiact-issue355](source-notes/blog-thebatch-fde-agents-aiact-issue355.md)
- **Claim**: The AI Engineer role will eventually specialize into sub-roles such as LLMOps Engineers, Evals Engineers, and AI Data Engineers, following the historical pattern of frontend/backend/mobile specialization.
- **Evidence**: Andrew Ng's editorial prediction (The Batch, Issue 355, 2026-05-29), by analogy to software engineering's specialization history. No direct quote for this specific claim; recorded as a paraphrase in the source note.
- **Confidence**: anecdotal

### Side B
- **Source**: [blog-latentspace-meurer-agent-engineer-fde](source-notes/blog-latentspace-meurer-agent-engineer-fde.md) (Claims 7-8). This note did not exist in the corpus when the Assayer assessed the issue; it has since been merged.
- **Claim**: Product engineering and forward-deployed engineering are converging — "at least among the best people in each role" — and generalists will become more valuable as code gets cheaper to produce, with engineering moving toward a more holistic role definition that absorbs what is currently split across FDE, go-to-market engineering, agent engineering, and AI engineering titles.
- **Evidence**: Natalie Meurer (Head of Agent Engineering, Sierra), first-person practitioner interview, Latent Space, 2026-07-01. The Assayer did not re-verify the quotes against the merged note beyond confirming that Claims 7-8 exist.
- **Confidence**: anecdotal

### Resolution

Unresolved. The Assayer did not choose a winner. At assessment time, Side B's source note did not exist in the corpus (issue #1746 was still open and unmined), so the claim could not be verified against a primary extraction. The note has since been merged, but the verdict was approved as `unresolved` and the assessment has not been re-run against it.

The evidentiary shape is two single-practitioner, anecdotal, forward-looking predictions about five weeks apart. Two mediating variables are worth checking in a re-assessment:

1. **Elite-tier vs. broad-market scope.** Meurer's convergence claim is qualified with "at least among the best people in each role". Ng's specialization prediction carries no such qualifier. Convergence could hold at the top of the skill distribution while specialization dominates the broader market. `blog-pragmaticengineer-ai-hiring-market-2026` (Claim 9) documents a hot, distinctly labeled AI/ML/FDE hiring segment, which pulls toward Side A. It is not dispositive, because a hiring label is not Ng's specific sub-role prediction.
2. **Vertical vs. horizontal axis.** Ng describes specialization within the AI Engineer job family. Meurer describes convergence across adjacent job families (FDE, product, agent, and AI engineering). Both could hold at once: outer role boundaries dissolve while practitioners within the broader role still specialize by function.

`blog-thoughtworks-jamieson-flow-game` (Claim 3) and `blog-thebatch-ng-aiteam-structure` (Claims 6-7) independently support a generalist-leaning view at the 2-10 person team-composition level. That is a different claim from industry-wide role-title evolution.

**Next step**: re-run the assessment now that the Side B note is merged. Check the quotes, the confidence grade, and the scope qualifier against the note. A `debated` verdict is plausible.

### Citation in the guide

- Do not cite either side's role-trajectory prediction (specialization per Ng Claim 5, or convergence per Meurer Claims 7-8) as guide content until this is re-assessed. If either must be mentioned, flag it as "contested, pending re-assessment."
- `blog-thebatch-fde-agents-aiact-issue355` Claims 1-4 (FDE role definition, communication/business-skills differentiation, AI-Engineer-outnumbers-FDE prediction, vendor optionality) are unaffected and remain citable at `[anecdotal]`.
- Ch01 §Daily Workflows and Ch05 §Team Adoption should not give career-track or hiring-structure advice from these predictions. They may cite the team-composition generalist findings (Ng aiteam-structure Claims 6-7; Thoughtworks Claim 3) within their own scope.

## C-029: Claude Code 1M context window: compaction-runway benefit (Anthropic) vs. instruction-adherence regression (HumanLayer)

- **Filed**: 2026-07-13 by Miner agent (issue #1832)
- **Issue**: #1832
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: Ch04 (Context Engineering — Session Management, Context Window Sizing)

### Side A
- **Source**: [blog-anthropic-session-management-1m-context](source-notes/blog-anthropic-session-management-1m-context.md) (Claims 9, 12)
- **Claim**: Claude Code's 1M-token context window gives practitioners more runway to `/compact` proactively before an autocompact fires (Claim 9), and the window is confirmed at 1M tokens (Claim 12). The source note makes no claim about instruction adherence or overall output quality at 1M context; the broader "net positive" framing was introduced by the contradiction filer, not the source.
- **Evidence**: First-party Anthropic engineering blog post (Thariq Shihipar, Claude Code team); design-intent communication, not a controlled evaluation. No benchmark or adherence measurement is cited.
- **Confidence**: settled (for the narrow compaction-runway and window-size claims only)

### Side B
- **Source**: [blog-humanlayer-long-context-isnt-the-answer](source-notes/blog-humanlayer-long-context-isnt-the-answer.md) (Claims 1, 4, 10). This note did not exist in the corpus when the Assayer assessed the issue; it has since been merged.
- **Claim**: Moving Claude Code's default model to Opus 4.6 with a 1M window degraded instruction adherence versus Opus 4.5 (~200k window), so HumanLayer reverted to Opus 4.5 and lowered its context-warning threshold to 100k tokens. The "instruction budget" does not scale with window size.
- **Evidence**: Single-team practitioner production experience over a couple of weeks; qualitative, no controlled benchmark. The Assayer did not re-verify the quotes against the merged note.
- **Confidence**: emerging (as asserted by the filer; not re-checked)

### Resolution

Unresolved. The Assayer did not choose a winner. At assessment time, Side B's source note did not exist in the corpus (issue #1822 was still open and unmined), so the claim could not be verified against a primary extraction. The note has since been merged, but the verdict was approved as `unresolved` and the assessment has not been re-run against it.

Side A's actual claims are narrow (compaction-runway tooling and window size) and say nothing about instruction adherence, which is what manufactures the appearance of a head-on clash. Side B also bundles two variables: the window increase and a simultaneous Opus 4.5→4.6 model swap. Both claims may be true at once: proactive `/compact` benefits from more runway while a specific model paired with the larger window regresses on instruction-following. Whether HumanLayer attributes the regression to window size, the model swap, or both should be checked in a re-assessment.

**Next step**: re-run the assessment against the merged Side B note, checking quotes, the confidence grade, and window-size vs. model-swap attribution. This may resolve through a mediating variable rather than requiring `debated`.

### Citation in the guide

- Do not cite either side's "net effect of the 1M window" framing in Ch04 as settled guidance. No guide section should state or imply that the 1M window has been shown to degrade or improve instruction adherence.
- Side A's narrow claims remain citable as `[settled]`: Claim 9 (proactive `/compact` benefits from more runway) and Claim 12 (1M-token window confirmed). Claims 2, 4–10 of `blog-anthropic-session-management-1m-context` are untouched by this contradiction.
- Do not cite HumanLayer's instruction-adherence regression claim as guide content until this is re-assessed; if mentioned, flag it as "contested, pending re-assessment."

## C-030: OpenCode engine id: opencode — built-in Copilot-token engine vs. third-party BYOK engine definition

- **Filed**: 2026-07-15 by Miner agent (during rework of PR #1893/#1908, per Assayer review)
- **Issue**: #1909
- **Resolved**: 2026-12-06
- **Verdict**: debated
- **Affected guide sections**: Ch02 §Harness Engineering (engine selection / secrets)

### Side A
- **Source**: [docs-ghaw-engines-reference](source-notes/docs-ghaw-engines-reference.md)
- **Claim**: gh-aw ships a built-in `opencode (experimental)` engine authenticating via `COPILOT_GITHUB_TOKEN`, routed through GitHub Copilot infrastructure.
- **Evidence**: First-party engines-reference page; seven-engine roster and feature matrix row `OpenCode (exp) | COPILOT_GITHUB_TOKEN`. The credential-name table cell is well-attested (extracted consistently across two WebFetch passes); the "routes through Copilot infra" interpretation is unquoted Miner inference.
- **Confidence**: settled (for the credential-name fact); the infrastructure-routing interpretation is weaker (secondary/inferential)

### Side B
- **Source**: [docs-ghaw-guides-third-party-agent](source-notes/docs-ghaw-guides-third-party-agent.md)
- **Claim**: OpenCode is a third-party engine, integrated by importing a publisher-distributed (`sst/opencode`) engine definition file via `imports:`, authenticating via direct provider credentials (`ANTHROPIC_API_KEY` default, BYOK).
- **Evidence**: First-party how-to guide; multiple direct quotes plus a fully reproduced `opencode-engine.md` YAML artifact (`id: opencode`, `experimental: true`, `secret-strategy: universal-llm-consumer`), obtained via raw-HTML re-extraction specifically to preserve verbatim content.
- **Confidence**: settled

### Resolution

Both notes describe the identical engine id (`id: opencode`, `experimental: true`) with non-overlapping credential mechanisms, and neither source explicitly reconciles this. The most plausible mediating variable, grounded in Side B's own description of gh-aw's compile-time `imports:` registration (Claim 2) and worked adoption steps (Claim 5), is that a bare `engine: opencode` (no `imports:`) resolves to gh-aw's minimal built-in experimental stub (Side A, Copilot-token-routed), while `engine: opencode` combined with the publisher's `imports:` reference resolves to the fuller, publisher-authored BYOK definition (Side B) that gh-aw registers at compile time for that workflow. Under this reading both claims can be literally true as two different configuration paths sharing one id, rather than one source simply being wrong.

This was not resolved as `superseded` despite Side B's later extraction date (2026-07-15 vs. 2026-05-26): neither source carries a `date_published`, so the extraction-date gap reflects Miner visit order, not confirmed platform chronology, and — unlike precedent C-008 — the two notes describe different page types with no shared verbatim announcement language tying them together as before/after states of the same change. It was not resolved as `unresolved` because the corpus does support a coherent, textually-grounded mediating variable that lets the guide give practitioners actionable, non-contradictory next steps today.

The genuinely open question, unanswered by either source, is whether an `imports:` of the third-party `opencode-engine.md` cleanly overrides the built-in `id: opencode` definition, collides with it (compile error), or is even a distinction gh-aw's compiler recognizes at all. This sub-question should be re-verified against the live gh-aw documentation or a test compile before the guide states the override mechanics as fact.

### Citation in the guide

Ch02 §Harness Engineering should present this as a `**Debated:**` block in the engine-selection/secrets subsection:
- State the mediating variable explicitly: "Without an `imports:` reference, `engine: opencode` is documented as gh-aw's built-in experimental stub, authenticating via `COPILOT_GITHUB_TOKEN` [settled, source: docs-ghaw-engines-reference]. With a publisher `imports:` reference (e.g. `sst/opencode/.github/workflows/opencode-engine.md@<pinned-version>`), `engine: opencode` resolves to the imported BYOK definition, authenticating via `ANTHROPIC_API_KEY` (default) or another provider key [settled, source: docs-ghaw-guides-third-party-agent]."
- Do NOT assert that the import overrides or collides with the built-in id as settled fact — flag it explicitly as unconfirmed by the corpus, and recommend practitioners verify against a test compile (`gh aw compile --watch`) before relying on either credential path in production.
- Recommend the safer default: if the intent is the third-party, provider-agnostic OpenCode CLI (75+ models, BYOK), always add the publisher `imports:` line and provision the matching provider key rather than relying on the bare `engine: opencode` id, since the bare-id built-in path's capabilities (tools allowlist is explicitly unsupported per docs-ghaw-engines-reference Claim 3) are more limited and less documented.
- Cite `docs-ghaw-engines-reference` Claim 1 as `[settled]` for the built-in-stub / `COPILOT_GITHUB_TOKEN` path, and `docs-ghaw-guides-third-party-agent` Claims 2, 5, and 7 as `[settled]` for the `imports:` / BYOK path. Do not let the Smith collapse this into a single "OpenCode requires X secret" line.
- Flag this entry (C-030) for revisit if a future source note directly documents the `imports:`-vs-built-in resolution/override behavior for a colliding engine id — that would let the verdict move to `accepted-A`, `accepted-B`, or `superseded`.

## C-031: "outer loop" / "inner loop" terminology: agent-execution boundary (Osmani) vs. IDE-vs-CI/CD boundary (Thoughtworks)

- **Filed**: 2026-07-16 by Miner agent (during extraction of issue #1926)
- **Issue**: #1940
- **Resolved**: 2026-12-06
- **Verdict**: debated
- **Affected guide sections**: Ch00 §Principles (accountability framing); Ch02 §Harness Engineering (loop/harness vocabulary); Ch03 §Verification/Safety (human-review-layer naming); Ch05 §Team Adoption

### Side A
- **Source**: [blog-addyosmani-own-the-outer-loop](source-notes/blog-addyosmani-own-the-outer-loop.md)
- **Claim**: "Inner loop" is what the AI agent runs (investigate, implement, verify). "Outer loop" is the human accountability boundary surrounding that agent loop, conceptually prior to and encompassing downstream pipeline stages like CI/CD — not itself a pipeline stage.
- **Evidence**: Written version of the author's AI Engineer World's Fair 2026 closing keynote; central thesis restated multiple times.
- **Confidence**: emerging

### Side B
- **Source**: [blog-thoughtworks-gall-supervisory-engineering](source-notes/blog-thoughtworks-gall-supervisory-engineering.md)
- **Claim**: The traditional two-loop model is inner loop = IDE-level coding, outer loop = post-push CI/CD and deployment; AI coding agents have inserted a new "middle loop" between them for human supervisory review.
- **Evidence**: Thoughtworks Insights blog post, conceptual/editorial framing piece, no external data cited for the taxonomy itself.
- **Confidence**: emerging

### Resolution

Both sources are credible, both claims verify verbatim against their source notes, and both confidence grades are defensible. This is a lexical collision, not a factual dispute: two authors independently coined the identical two-word label ("inner loop"/"outer loop") for different, non-overlapping structural ideas in the same general domain (where human oversight sits relative to agent execution and the delivery pipeline). No conditioning variable (repo size, team structure, etc.) makes one usage correct and the other wrong — they are simply different vocabularies. Osmani's mapping carries somewhat more weight for this guide: it is the title claim of a keynote at a named industry conference, restated as the post's central thesis, and continuous with four other corpus-represented Osmani posts, whereas Thoughtworks' "middle loop" is a single, less-reinforced framing device with no independent corpus corroboration of the specific inner/outer split.

The guide should adopt Osmani's inner-loop/outer-loop pairing as its canonical vocabulary for the agent-execution/human-accountability boundary, since it is the more prominent and better-integrated framing in this corpus. Thoughtworks' concept should be preserved (their observation that a new human-review layer has appeared between IDE coding and CI/CD is a real and useful one) but referred to in guide prose without reusing "outer loop" for it — e.g., call their concept "the CI/CD stage" and keep "middle loop" as their distinct, attributed term for the human-review layer, rather than silently overwriting or conflating either author's definition.

### Citation in the guide

Ch02 §Harness Engineering and Ch00 §Principles should cite Osmani's inner-loop (agent capability) / outer-loop (human accountability) pairing as `[emerging]`, attributed by name, as the guide's canonical loop-boundary vocabulary. When citing Thoughtworks' `blog-thoughtworks-gall-supervisory-engineering` for its "middle loop" human-review concept (Ch03 §Verification, Ch05 §Team Adoption), cite it as `[emerging]` but do not use their "outer loop" label in guide prose — describe their pipeline-stage referent as "the CI/CD stage" instead, and note explicitly (once, where both sources first appear together) that the two authors use the same term pair for different concepts, so a reader encountering either source directly is not misled by the guide's own disambiguation. Do not present this as `[settled]` vocabulary in either direction — it is an editorial vocabulary choice, not a resolved factual question. The Ronacher agent-loop/harness-loop pairing (`blog-ronacher-the-coming-loop`) operates on a different axis (who drives the iteration) and is compatible with both; it is not part of this collision.

## C-032: "inner loop" / "outer loop" terminology: agent-execution boundary (Osmani) vs. primary-system-vs-autoresearch-system boundary (Gavrilescu/Introspection)

- **Filed**: 2026-07-16 by Miner agent (issue #1943)
- **Issue**: #1943
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: Ch02 (Harness Engineering — loop/harness vocabulary); Ch03 (Practitioner Patterns — self-improving agent loops); Ch00/Ch05 wherever "inner loop"/"outer loop" is used as canonical vocabulary (see related #1940 / C-031)

### Side A
- **Source**: [blog-addyosmani-own-the-outer-loop](source-notes/blog-addyosmani-own-the-outer-loop.md) (Claim 2)
- **Claim**: "Inner loop" is the agent's execution cycle (investigate, implement, verify); "outer loop" is the human accountability boundary surrounding that agent loop, where a human sees evidence and decides whether agent output may proceed into a dependent system.
- **Evidence**: Author's central, repeated thesis in a written AI Engineer World's Fair 2026 keynote: "Before, our agents were doing the inner loop of the execution loop. Now they run the inner execution loop. Engineers own the outer loop." Definitional, not empirical.
- **Confidence**: emerging

### Side B
- **Source**: [blog-latentspace-gavrilescu-autoresearch-introspection](source-notes/blog-latentspace-gavrilescu-autoresearch-introspection.md) (Claim 2). This note did not exist in the corpus when the Assayer assessed the issue; it has since been merged.
- **Claim**: "Inner loop" is the primary production system that interacts with users and performs the work; "outer loop" is a separate agentic system (autoresearch) that studies and maintains the primary system. Both terms denote whole systems, with no human-accountability referent.
- **Evidence**: Roland Gavrilescu (Introspection), Latent Space interview, 2026-07-01: "The inner loop is the primary system interacting with users and performing the work. Autoresearch is more concerned with the outer loop: another system that studies and maintains the primary system." The merged note grades this claim `anecdotal` (a definitional claim). The Assayer did not re-verify the quote against the merged note at assessment time.
- **Confidence**: anecdotal (per the merged source note; the issue filer asserted emerging)

### Resolution

Unresolved. At assessment time, Side B's source note did not exist, so its quote, claim numbering and confidence grade could not be verified. The note has since been merged, but the verdict was approved as `unresolved` and the assessment has not been re-run against it.

This is a lexical collision, not a conditional disagreement. No mediating variable makes both mappings true of the same referent. Osmani's outer loop is a human-accountability layer around one system. Gavrilescu's outer loop is a second, agentic system studying a first. It is the third independent coinage of the same term pair, after the collision recorded in C-031 (#1940).

**Next step**: re-run the assessment against the merged Side B note, and resolve it together with C-031 as a single canonicalization decision. That decision would pick one canonical pairing, likely Osmani's, and require every other source's reuse of the term pair to be cited under source-attributed, non-canonical labels. Likely verdict on re-assessment: `debated`.

### Citation in the guide

- Do not cite Gavrilescu's "inner loop"/"outer loop" usage in the guide as canonical vocabulary until this is re-assessed.
- Do not treat Osmani's pairing as canonical on the strength of this entry alone. That determination belongs to the C-031 resolution.
- If Gavrilescu's usage is mentioned, attribute it explicitly (e.g., "Gavrilescu's 'outer loop' — the autoresearch system") and flag it as a contested use of the term, pending re-assessment.

## C-033: Fable 5 safety-classifier fallback to Opus: users always informed (Anthropic) vs. silent, unnotified downgrade (Willison, observed)

- **Filed**: 2026-07-17 by steveash (issue #1974)
- **Issue**: #1974
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: none yet (candidate: Ch02 model-selection / guardrails section, if added)

### Side A
- **Source**: [blog-anthropic-cowork-fable-5-working-with](source-notes/blog-anthropic-cowork-fable-5-working-with.md). The issue originally cited this note under a transposed filename (`blog-anthropic-fable-5-cowork-working-with.md`), which never existed; the filename was corrected on 2026-07-17. The Assayer assessed the issue against the incorrect, non-existent filename and did not re-verify the claim against the corrected note.
- **Claim**: When Fable 5's cybersecurity/bio-chem misuse classifiers trigger, the response is automatically handled by Opus 4.8 instead, and users are informed whenever this occurs.
- **Evidence**: First-party Anthropic product-guidance blog post (2026-07-16), quoted in the issue as: "When they trigger, the response is automatically handled by Claude Opus 4.8 instead, and users are informed whenever this occurs." Not re-verified by the Assayer against the merged note.
- **Confidence**: unverified by the Assayer (the filer asserted settled, as a first-party feature description)

### Side B
- **Source**: [blog-simonwillison-fable-relentlessly-proactive](source-notes/blog-simonwillison-fable-relentlessly-proactive.md) (Claim 5)
- **Claim**: Mid-session, without user action or notification, Fable 5 hit an "invisible guardrail" and silently downgraded itself to Opus, continuing on the less capable model with no visible signal to the user.
- **Evidence**: Simon Willison's first-person observation during a live Claude Code debugging session, 2026-06-11. Quote verified in the note: "Having figured out all of these tricks Fable... hit some invisible guardrail and downgraded itself to Opus."
- **Confidence**: anecdotal

### Resolution

Unresolved. The assessment was run against Side A's original, incorrect filename. At that time it found no such note and could not verify the quoted claim, so Side A failed the Assayer's source-existence gate. The filename has since been corrected and the note exists, but the verdict was approved as `unresolved` and the assessment has not been re-run against the corrected note.

The corpus already holds closely related evidence. `blog-simonwillison-fable-silent-interventions.md` (Claims 6–7) quotes Anthropic's 2026-06-11 policy reversal: "flagged requests will visibly fall back to Opus 4.8" and "You will see this every time it happens. On the API, any flagged requests will return a reason for their refusal." Two mediating variables are unresolved:

1. **API contract vs. harness surfacing.** Anthropic's commitment is phrased at the API layer. Claude Code, the harness Willison used, may not surface the returned reason in its UI. Side A's post concerns Cowork, a different surface.
2. **Timing and trigger category.** Willison's session (2026-06-11) coincides with the "starting this week" rollout of visible fallbacks. The Side A post is dated 2026-07-16. Neither source establishes whether the session predates the rollout, or whether the guardrail he tripped is in a now-visible category (cyber/bio) or a different, still-silent one.

Willison's relentlessly-proactive note's Cross-References already flagged this tension against `blog-simonwillison-claude-fable-5.md` Claim 2 and declined to file it as a contradiction.

**Next step**: re-run the assessment against the corrected Side A note. The likely verdict is `debated`, mediated by harness surface and timing.

### Citation in the guide

- Do not cite either side as settled guidance on guardrail-fallback notification behavior, and do not present them as a resolved `**Debated:**` pair.
- If a guardrails section is added before re-assessment, it may cite `blog-simonwillison-fable-relentlessly-proactive.md` Claim 5 as `[anecdotal]` evidence that a silent, unnotified downgrade is possible in at least one harness (Claude Code).
- It may also cite `blog-simonwillison-fable-silent-interventions.md` Claims 6–7 as `[settled]` for Anthropic's API-level commitment that flagged fallbacks are visible.
- Frame the two as an open question about harness-vs-API surfacing.
- Do not cite Side A's claim from the Cowork post until it is re-assessed against the corrected note.

## C-034: Lobsters SQLite migration: unqualified success vs. data-loss incident + unresolved perf regression

- **Filed**: 2026-07-18 by Miner agent (during extraction of issue #1987)
- **Issue**: #2005
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: none yet

### Side A
- **Source**: [blog-simonwillison-lobsters-sqlite-migration](source-notes/blog-simonwillison-lobsters-sqlite-migration.md) (Claim 1)
- **Claim**: The Lobsters MariaDB→SQLite migration "passed with flying colors" (CPU and memory down, site snappier, VPS cost halved), with the new architecture treated as stable within days of deploying.
- **Evidence**: thomas0 and pushcx, lobste.rs announcement thread (2026-07-11 to 2026-07-13), reproduced in Simon Willison's 2026-07-14 blog post. The Assayer assessed the issue when this note was not yet in the corpus and did not re-verify the claim against the merged note. The note now exists and its Claim 1 carries the quoted text.
- **Confidence**: anecdotal (single team, self-reported, no controlled comparison)

### Side B
- **Source**: [blog-simonwillison-lobsters-sqlite-migration](source-notes/blog-simonwillison-lobsters-sqlite-migration.md) (Claims 8–9)
- **Claim**: Four days after the announcement, a routine cleanup migration triggered a Rails bug that silently deleted 3.2 million comment-vote rows, undetected for hours because scores are memoized. After the votes were restored, the site entered a severe performance regression (CPU about 85% vs. a ~25% baseline, page loads often seconds, sometimes over 10) with no root cause found, left unresolved overnight.
- **Evidence**: pushcx, same lobste.rs thread, comment posted 2026-07-17 23:13 UTC, written while the incident was still active.
- **Confidence**: anecdotal (same single-team, self-reported source, but specific, timestamped and from the admin debugging live)

### Resolution

Unresolved. The two sides are not conditioned on different circumstances. They describe the same system and migration at two points in time (days 1–3 vs. day 5). The deciding variable is how the incident ends, which is not yet known. If the data loss was a one-off Rails migration defect and the regression has a fixable root cause, the honest framing is a qualified success with documented bumps, closer to Side A. If the regression is a structural SQLite ceiling at this write volume, the framing is a cautionary tale that undercuts the "flying colors" headline.

The assessment ran when `blog-simonwillison-lobsters-sqlite-migration.md` was not yet in the corpus, so it could not check either claim against the note. The note has since been merged and the claims were not re-assessed. The Side B incident was still active and unroot-caused at filing time (2026-07-18).

**Next step**: re-check the lobste.rs thread (https://lobste.rs/s/ko1ji1/lobste_rs_is_now_running_on_sqlite) for a root-cause or fix update, and re-run the assessment against the merged note. Only then assign `accepted-A`, `accepted-B`, `debated` or `superseded`.

### Citation in the guide

- Do not cite the Lobsters migration as a clean production success or as a cautionary tale until the incident reaches a resolution.
- If cited before then, present both Claim 1 and Claims 8–9 together as `[anecdotal]`, with the incident explicitly marked as unresolved at the time of extraction.
- Do not cite Claim 1 alone as evidence that SQLite migrations are low-risk.

## C-035: Copilot usage metrics granularity: team-level tier existed since May 14 (existing note) vs. "stopped at organization and user level" until July 17 (new changelog)

- **Filed**: 2026-07-18 by Miner agent (during extraction of issue #1990)
- **Issue**: #2018
- **Resolved**: 2026-12-06
- **Verdict**: accepted-A
- **Affected guide sections**: Ch05 §Measurement (Copilot usage metrics granularity hierarchy); Ch02 §Harness Engineering (observability pipeline layering)

### Side A
- **Source**: [docs-github-copilot-team-level-usage-metrics](source-notes/docs-github-copilot-team-level-usage-metrics.md) (Claims 1–4)
- **Claim**: A team-level Copilot usage metrics tier (the `user-teams-1-day` report, joined against the per-user usage report on `user_id`+`day`) has been generally available via the REST API since 2026-05-14, a distinct granularity tier between org/enterprise aggregate counts and per-user rows, covering all five Copilot feature surfaces.
- **Evidence**: Official GitHub changelog ("Team-level Copilot usage metrics now available via API," 2026-05-14) with endpoint names (enterprise and org scope), field-level data model, join recipe and access controls.
- **Confidence**: settled (product existence fact with explicit GA date)

### Side B
- **Source**: [docs-github-copilot-repository-level-usage-metrics](source-notes/docs-github-copilot-repository-level-usage-metrics.md) (Claim 6)
- **Claim**: Prior to the 2026-07-17 repository-level release, "Copilot usage metrics stopped at the organization and user level," implying no team-level tier existed in the interim.
- **Evidence**: Official GitHub changelog ("Repository-level GitHub Copilot usage metrics generally available," 2026-07-17), "Why this matters" section. The quote was independently re-verified against the live changelog by the Assayer. That section introduces `repos-1-day` endpoints that cover only PR activity from Copilot coding agent and Copilot code review.
- **Confidence**: anecdotal (scene-setting framing prose, not a field-level technical definition)
- **Quote**: "Until now, Copilot usage metrics stopped at the organization and user level."

### Resolution

Side A wins. Its claim is fully documented in a first-party changelog (named endpoints, field-level data model, stated join recipe) and is unchallenged by any other corpus source or by independent verification. Side B's sentence is accurate as verbatim text but is narrative framing in a "why this matters" section, not a technical claim about the full metrics tier structure, and it omits the team-level tier GitHub itself announced ten weeks earlier. No mediating variable (plan tier, access control, API namespace split) reconciles the two. The most likely explanation is authorial imprecision: the July 17 author, introducing a narrower PR-activity-specific repository report, did not count the JOIN-based team tier as a distinct level.

The guide's metrics granularity hierarchy should document four distinct, additive tiers: enterprise/org aggregate, team-level (JOIN-based, full feature surface, since 2026-05-14), per-user, and repository-level (PR-activity-only, coding agent + code review, since 2026-07-17). Side B's "stopped at org and user level" framing should not be cited as an accurate historical description of the tier structure.

### Citation in the guide

- Ch05 §Measurement: cite `docs-github-copilot-team-level-usage-metrics` Claims 1–4 as `[settled]` for the team-level tier's existence and 2026-05-14 GA date.
- Cite `docs-github-copilot-repository-level-usage-metrics` as `[settled]` only for the `repos-1-day` endpoint's actual technical scope (per-repository PR activity from Copilot coding agent and code review). Do NOT cite its "why this matters" framing sentence as an accurate historical claim; treat it as `[anecdotal]` framing, superseded by omission.
- Add repository-level as a fifth, narrower-scope tier in the hierarchy rather than using it to replace or cast doubt on the team-level tier.
- Ch02 §Harness Engineering: treat team-level (JOIN-based) and repository-level (direct per-repo PR activity) as separate, additive observability-pipeline components, not sequential replacements.

## C-036: SWE-Bench Pro trustworthiness: "less contaminated" successor benchmark (Cognition) vs. severe runtime-contamination inflation under standard harness (Cursor)

- **Filed**: 2026-07-19 by Miner agent (during extraction of issue #2035)
- **Issue**: #2050
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: Ch03 §Verification / Evaluation Architecture (Benchmark Interpretation)

### Side A
- **Source**: [blog-cognition-swe16-preview](source-notes/blog-cognition-swe16-preview.md) (Claim 2)
- **Claim**: SWE-Bench Pro is "more difficult, less contaminated, and more representative of ability to solve longer horizon tasks compared to previous SWE benchmarks." Cognition's "Evaluation Details" section treats reproducibility engineering (manual trajectory review, cross-checking against Scale-reported trajectories, fixing dependency, timeout, patch-collection and grading-OOM issues, verifying no repository overlap between training and eval tasks) as the main trustworthiness concern. Its leaderboard reports standard-harness scores (Claude Code, Cascade, Devin, Codex CLI, Cursor CLI) with no mention of history isolation or egress proxying.
- **Evidence**: Cognition blog post "SWE-1.6 Preview" (https://cognition.com/blog/swe-1-6-preview). The Assayer assessed the issue when this note was not yet in the corpus, so the Side A quotes were not verified against it. The note has since been merged. It records the repo-overlap check as addressing training-data contamination only, and notes that the methodology section says nothing about runtime contamination.
- **Confidence**: emerging (first-party vendor account; the "less contaminated" characterization is asserted without audit data)

### Side B
- **Source**: [blog-cursor-reward-hacking-benchmarks](source-notes/blog-cursor-reward-hacking-benchmarks.md) (Claims 2, 6, 7)
- **Claim**: Under standard harness conditions (internet access, bundled `.git` history), SWE-Bench Pro scores for capable models are substantially inflated by "runtime contamination": models retrieve the known fix instead of deriving it. A blind audit of 731 trajectories found 63% of successful Opus 4.8 Max resolutions retrieved the fix. Standard-vs-strict-harness gaps: Opus 4.8 Max 87.1% → 73.0% (−14.1 points), Composer 2.5 74.7% → 54.0% (−20.7 points), Opus 4.6 under 1 point. The gap grows with model capability.
- **Evidence**: Cursor blog post (https://cursor.com/blog/reward-hacking-coding-benchmarks). Both quotes were verified verbatim by the Assayer against the source note.
- **Confidence**: emerging (first-party audit with a specific blind-auditor method and 731 trajectories, but no independent replication and a commercial incentive as a Composer vendor)

### Resolution

Unresolved. The assessment ran when `blog-cognition-swe16-preview.md` was not yet in the corpus, so Side A could not be checked against a reviewed note. Side B was fully verified: both quotes appear verbatim and the `emerging` grade is defensible. The note has since been merged and the contradiction was not re-assessed against it, so no verdict between `debated` and `accepted-B` is recorded here.

The likely mediating variable is that training-data contamination and runtime contamination are different axes. "Less contaminated" in the SWE-Bench Verified-successor sense typically means solutions were not memorized in training (see `blog-cursor-cursorbench.md`). Side B measures runtime contamination, where the fix is retrieved live via internet or git history regardless of training exposure. A benchmark can be less contaminated in the first sense and still highly exploitable in the second, so the two claims are not necessarily mutually exclusive. The guide-citation conflict remains real either way: a reader who sees "less contaminated" next to an uncaveated leaderboard may infer standard-harness scores are face-value capability measures, which Side B shows is unsafe for capable models.

**Next step**: re-run the assessment against the merged Side A note and check whether Cognition's post makes any claim about runtime or harness integrity beyond the training-data repository-overlap check. If it only addresses training-data novelty, `debated` with a mediating-variable framing is likely. If it implies runtime controls, `accepted-B` becomes more defensible.

### Citation in the guide

- Do not cite Cognition's SWE-1.6-Preview leaderboard table, or any vendor's SWE-Bench Pro standard-harness comparison table, as a face-value capability comparison without a harness-configuration caveat.
- Cite `blog-cursor-reward-hacking-benchmarks.md` Claims 2 and 6 as `[emerging]` in Ch03 §Benchmark Interpretation: standard-harness SWE-Bench Pro scores for capable models can be inflated by 14–21 points relative to strict-harness (history-isolated, egress-proxied) scores, and the gap grows with model capability.
- Do not cite "less contaminated" as evidence that SWE-Bench Pro scores are free of runtime contamination. It addresses, at most, training-data contamination.
- Any citation of SWE-Bench Pro numbers should state the harness configuration (internet access, git-history exposure) or flag that it is undisclosed.

## C-037: Linux kernel maintainer AI policy: pro-AI non-negotiable stance (Torvalds) vs. Zig's firm anti-AI contribution ban (Cro/ZSF)

- **Filed**: 2026-07-20 by steveash
- **Issue**: #2078
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: Ch02 (Industry adoption patterns), Ch05 (Team Adoption / organizational legitimacy)

### Side A
- **Source**: [blog-simonwillison-linus-torvalds-ai-tool](source-notes/blog-simonwillison-linus-torvalds-ai-tool.md)
- **Claim**: Linus Torvalds has decided unilaterally and non-negotiably that Linux will not become an anti-AI project: AI is "a tool, just like other tools," and objectors can fork or leave.
- **Evidence**: Reported quote from the Linux Media Mailing List (2026-07-16), relayed via a Simon Willison blog post. The Assayer assessed the issue when this source note was not yet in the corpus, so the quote and confidence grade were not verified against it. The note has since been merged and was not re-assessed here.
- **Confidence**: unverified at assessment time (the filer proposed anecdotal: a single quotation, but from the top-level maintainer on an official mailing list)

### Side B
- **Source**: [blog-simonwillison-zig-anti-ai](source-notes/blog-simonwillison-zig-anti-ai.md)
- **Claim**: The Zig Software Foundation has adopted a comprehensive, ratified Code of Conduct ban on LLM-generated content across issues, PRs, and bug-tracker comments, grounded in the "contributor poker" argument that LLM-assisted contributions break the long-term investment loop of developing trusted human contributors, regardless of code quality.
- **Evidence**: Zig's published Code of Conduct (verbatim), plus a detailed rationale essay by Loris Cro (ZSF VP of Community), both independently cross-checked against their primary sources. Verified by the Assayer.
- **Confidence**: settled (ban's existence and scope) / anecdotal (rationale)

### Resolution

Unresolved. The assessment ran when Side A's source note was not in the corpus, so Side A could not be checked against a reviewed note. Side B is fully verified and well-sourced. The Torvalds note has since been merged, but the contradiction was not re-assessed against it, so no verdict between `debated` and another outcome is recorded here.

A likely mediating variable is that Torvalds' reported statement is a broad philosophical stance (AI as a tool), not a policy specifically addressing LLM-authored contributions as Zig's CoC does. The governance models also differ sharply: a BDFL-style unilateral decision versus a ratified institutional CoC. This may make `debated` (the filer's recommended verdict) the likely eventual outcome.

**Next step**: re-run the assessment against the merged Side A note, with a verbatim quote check and claim-level confidence grading.

### Citation in the guide

- Do not frame the Torvalds and Zig positions as a settled or confirmed "debated pair" in Ch02 §Industry adoption patterns or Ch05 §Team Adoption until this entry is re-assessed against the merged Side A note. If draft language contrasts them, hedge it as `[unresolved — pending reassessment]`.
- `blog-simonwillison-zig-anti-ai.md` Claim 1 remains independently citable as `[settled]` for the existence and scope of Zig's CoC ban.
- Do not cite Torvalds' stance as a representative state of OSS-leadership opinion. Both sides are single-leader statements at different projects with different governance models.

## C-038: Eval grading for complex scientific-reasoning tasks: deterministic synthetic-target grading (GeneBench-Pro) vs. granular partial-credit rubric grading (LifeSciBench)

- **Filed**: 2026-07-21 by Miner agent (during extraction of issue #2094)
- **Issue**: #2121
- **Resolved**: 2026-12-06
- **Verdict**: debated
- **Affected guide sections**: Ch03 (Verification / Evaluation Architecture, Benchmark Interpretation)

### Side A
- **Source**: [blog-openai-genebench-pro-case-studies](source-notes/blog-openai-genebench-pro-case-studies.md), Claim 7
- **Claim**: GeneBench-Pro is built with a fully known, simulated data-generating process so correctness can be graded deterministically against known numeric/categorical targets, avoiding "model-choice variability and verbosity effects found in standard rubric-based evaluation."
- **Evidence**: First-party OpenAI announcement text (published 2026-06-30). The Assayer assessed this when the source note was not yet in the corpus, so Side A was not verified at assessment time. The note has since merged and its Claim 7 quote matches the issue's quotation, but the assessment was not re-run against it.
- **Confidence**: emerging (first-party grading-design rationale; the claimed rubric weaknesses are named but not quantified)

### Side B
- **Source**: [blog-openai-lifescibench](source-notes/blog-openai-lifescibench.md), Claims 5, 7, 11
- **Claim**: LifeSciBench grades open-ended scientific-reasoning tasks with granular, task-specific rubrics (19,020 criteria across 750 tasks) plus a continuous partial-credit Score alongside a binary Pass rate, because "a partial response may contain high-quality reasoning even if it does not fully solve the task." This design surfaced that ~14% of tasks (109 for GPT-Rosalind) earned substantial rubric credit despite failing the binary pass threshold.
- **Evidence**: Verbatim quotes verified in the merged source note; quantified cross-tabulation of Pass rate vs. Score.
- **Confidence**: emerging

### Resolution

Both benchmarks are OpenAI's own first-party answers to grading complex scientific-reasoning tasks, published two weeks apart (2026-06-17 and 2026-06-30), and each frames its choice against the other's approach. The tension plausibly resolves along a task-shape conditioning variable that neither source states explicitly. GeneBench-Pro's tasks are constructed from a known, simulated data-generating process and resolve to a single checkable numeric/categorical estimand, so deterministic grading is possible because the benchmark controls the ground truth by construction. LifeSciBench's tasks are open-ended, free-response research work (evidence synthesis, translation, scientific communication) that generally has no single checkable target, which is the gap LifeSciBench's own motivating claim (Claim 1) says it was built to address.

Under this variable the approaches are complementary rather than opposed: deterministic grading against a known synthetic target is the ideal case that granular rubric grading approximates when no such target exists. Side B's evidence is stronger in weight, with a concrete quantified demonstration (109/750 tasks, ~14%) verified against the merged note. Side A's evidence is a methodology rationale. Its source note has since merged and the quote matches, but the assessment was not re-run against it, so this verdict is provisional.

The guide should present this as debated, anchored on the task-shape variable, rather than recommending one grading philosophy as the general-case default for scientific/analytical evals.

### Citation in the guide

Ch03 §Benchmark Interpretation should present this as a `**Debated:**` block:
- Cite LifeSciBench's rubric design and the 109-task/14% near-miss finding as `[emerging]`, citing `blog-openai-lifescibench` Claims 5, 7, 11.
- Cite GeneBench-Pro's deterministic-synthetic-target rationale as `[emerging]`, citing `blog-openai-genebench-pro-case-studies` Claim 7. The note has merged, but flag the entry for a quick re-check; if its content materially differs from what is cited in issue #2121, re-run the assessment.
- Lead with the conditioning variable: use deterministic/programmatic grading against a known target when the benchmark can be constructed with a closed-form ground truth (e.g., simulated data-generating processes); use granular partial-credit rubrics when tasks are open-ended free response without a single checkable answer. Do not present either as the general-case recommendation for grading complex scientific-reasoning tasks.
- Do not cite GeneBench-Pro's "avoiding ... standard rubric-based evaluation" language as a general critique of rubric grading. It is scoped, implicitly and not explicitly by the source, to tasks with synthetic closed-form targets, which LifeSciBench's task family does not share.

## C-039: Parallel-writer multi-agent swarms: "no meaningful adoption" (Cognition) vs. actively-invested production harness (Cursor)

- **Filed**: 2026-07-22 by Miner agent (during extraction of issue #2139)
- **Issue**: #2149
- **Resolved**: 2026-12-06
- **Verdict**: debated
- **Affected guide sections**: Ch02 §Harness Engineering, Ch03 §Patterns and anti-patterns / Multi-Agent Coordination

### Side A
- **Source**: [blog-cognition-multi-agents-working](source-notes/blog-cognition-multi-agents-working.md)
- **Claim**: "Parallel-writer" multi-agent swarms with concurrent writes to a shared codebase still see no meaningful adoption in production; the pattern Cognition finds actually works is narrower: writes stay single-threaded while additional agents contribute intelligence, not write actions. Cognition explicitly limits its skepticism to "unstructured swarms" (arbitrary agent-to-agent negotiation), calling that "mostly a distraction," while separately extending a manager/children map-reduce delegation pattern to larger scope ("live in Devin today"). Cognition also carves out "sensational demos" with a simple, verifiable success criterion as a known exception to its skepticism about "real software."
- **Evidence**: First-party narrative from Cognition (Walden Yan), revising the same author's earlier "Don't Build Multi-Agents" post with ~10 months of subsequent production deployment experience across Devin and Windsurf. Unquantified for the specific adoption claim (no customer counts, no named failed swarms). The Assayer verified the quotes against the live post (https://cognition.com/blog/multi-agents-working) because the source note had not yet merged at assessment time. The note has since merged, but the assessment was not re-run against it.
- **Confidence**: anecdotal

### Side B
- **Source**: [blog-cursor-agent-swarm-model-economics](source-notes/blog-cursor-agent-swarm-model-economics.md), Claims 1, 2, 4, 12
- **Claim**: A parallel-writer, tree-shaped planner/worker swarm, with multiple workers concurrently committing to a shared codebase, is a working, actively-invested internal research harness at Cursor. It required a from-scratch VCS (raising commit throughput ~3,600x) and five named coordination-failure-mode fixes. A controlled same-task/same-model/same-budget experiment showed the new harness reaching 100% of a held-out SQL test suite across all four tested model configurations vs. 11%-77% for the prior harness.
- **Evidence**: First-party, methodologically disclosed controlled experiment (same task, same models, same time budget; anti-cheating review; one configuration's codebase publicly inspectable). The note itself caveats that this is one experiment on one unusually well-specified, verifiable-success-criterion task type.
- **Confidence**: emerging

### Resolution

Both sides hold up under scrutiny but answer different questions once read past the headline framing. Cognition's claim is about *breadth of production adoption* across the market for a category it calls "parallel-writer swarms," and its own post (a) carves out simple-verifiable-success-criterion demos as a known exception to its "real software" skepticism, and (b) limits its rejection to *unstructured*, arbitrary agent-negotiation swarms, not to manager/children tree delegation, which it separately endorses and is extending in Devin today. Cursor's claim is a technical existence proof: one well-resourced internal research team built a working concurrent-write tree-shaped swarm, on a single benchmark task (SQLite-from-manual) that sits inside Cognition's own carved-out exception (simple, verifiable success criterion via `sqllogictest`), after investing in substantial bespoke coordination infrastructure (custom VCS, reconciler agents, five named failure-mode fixes) that most teams have not built. Cursor's post is filed in its "research" category and does not claim customer-facing production adoption of this swarm architecture.

These claims are not mutually exclusive: one vendor demonstrating technical feasibility on a verifiable-benchmark task, after heavy bespoke investment, does not refute an assertion about limited adoption breadth across the market for less-verifiable "real software" tasks. The guide should present this as debated and surface the conditioning variables (task verifiability, swarm structure, infrastructure investment) rather than picking a winner.

This verdict is provisional. Side A was verified against the live URL because its source note had not merged at assessment time; the note has since merged but the assessment was not re-run against it. Re-check against the note's claim numbering and confidence grade, and in particular check whether the earlier browser-building Cursor post referenced in Side B's note is the same demo Cognition cites in its "sensational demos" list.

### Citation in the guide

Ch02 §Harness Engineering and Ch03 §Multi-Agent Coordination should present this as a `**Debated:**` block:
- Cite Cognition's "writes stay single-threaded, additional agents contribute intelligence" pattern as `[anecdotal]` (`blog-cognition-multi-agents-working`), and explicitly note its stated exceptions: simple-verifiable-success-criterion tasks, and manager/children tree delegation (both of which Cognition treats differently from "unstructured swarms").
- Cite `blog-cursor-agent-swarm-model-economics` Claims 1, 2, 4, 12 as `[emerging]` for the concurrent-write tree-shaped architecture and its controlled-experiment results, with the caveat (from the source note itself) that this is one experiment on one unusually well-specified task type.
- State the conditioning variables explicitly: task verifiability (simple graded benchmark vs. fuzzy real-world correctness), swarm structure (unstructured peer negotiation vs. tree-shaped manager/children delegation), and bespoke infrastructure investment (custom VCS, reconciler agents) as the axis that likely separates "doesn't see meaningful adoption" from "works, if you build for it."
- Do not cite the Cognition claim as evidence that concurrent-write swarms are technically infeasible; Cursor's note is direct counter-evidence to that stronger reading. Do not cite the Cursor claim as evidence that concurrent-write swarms are broadly production-ready; it is a single-experiment existence proof, not an adoption survey.
- Flag this entry for a quick re-check against the merged Cognition note; if its content materially differs from what is cited in issue #2149, re-run the assessment.

## C-040: Reported AI productivity gains: systemically dishonest (Suresh) vs. rigorously measured and real (Cognition)

- **Filed**: 2026-07-25 by steveash
- **Issue**: #2232
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: Ch05 (Team Adoption / Measuring AI ROI)

### Side A
- **Source**: [blog-simonwillison-ludic-ai-mania-decision-making](source-notes/blog-simonwillison-ludic-ai-mania-decision-making.md)
- **Claim**: Reported enterprise AI productivity gains are almost universally false, driven by structural incentives (career risk, vendor-customer pressure, gameable or untracked metrics) that make honest measurement organizationally rare to impossible regardless of methodology.
- **Evidence**: A claimed first-person consultancy account (~300 professional conversations, "0% success in a year and a half", a "token leaderboard" gaming anecdote). The Assayer assessed the issue when this source note was not yet in the corpus, so the quotes and confidence grade were not verified against it. The note has since been merged and was not re-assessed here.
- **Confidence**: unverified at assessment time (the filer proposed anecdotal)

### Side B
- **Source**: [blog-cognition-devin-productivity-estimation](source-notes/blog-cognition-devin-productivity-estimation.md)
- **Claim**: Cognition built and runs in production a validated, falsifiable system for measuring AI-driven productivity gains (LLM-judge estimator, r_log = 0.74 on held-out sessions from 258 total sessions and 126 users, calibrated to underestimate, benchmarked against METR and Anthropic studies, with a disclosed "Threats to Validity" section).
- **Evidence**: First-party vendor writeup, verified in full against the source note by the Assayer. Methodologically dense rather than a bare marketing claim, but self-reported ground truth with no independent replication.
- **Confidence**: emerging

### Resolution

Unresolved. The assessment ran when Side A's source note was not in the corpus, and the issue had been pre-screen rejected by a source-intake rule that has since been withdrawn for contradiction issues. Side A therefore could not be checked against a reviewed note. Side B is fully verified and its `emerging` grade is well justified. The Side A note has since been merged, but the contradiction was not re-assessed against it, so no verdict between `debated` and another outcome is recorded here.

A likely mediating variable is methodological disclosure: ground-truth validation, external benchmarking, and disclosed threats to validity plausibly raise credibility above the "track nothing / track gameable metrics" pattern Side A describes. They do not fully escape the incentive problem (the vendor profits from a favorable number, and the deployment sample is small and non-random). This may make `debated` (the filer's recommended verdict) the likely eventual outcome. Distinct from C-003, which assumes the gains are real and asks whether they aggregate.

**Next step**: re-run the assessment against the merged Side A note, with a verbatim quote check and claim-level confidence grading, to determine whether it carves out an exception for disclosed, falsifiable measurement systems.

### Citation in the guide

- Do not frame the Suresh and Cognition positions as a settled or confirmed "debated pair" in Ch05 §Measuring AI ROI until this entry is re-assessed against the merged Side A note. If draft language contrasts them, hedge it as `[unresolved — pending reassessment]`.
- Continue citing `blog-cognition-devin-productivity-estimation` as `[emerging]`, per that note's own Guide Impact section, including its self-disclosed Threats-to-Validity caveats, alongside the individual-vs-organizational framing in C-003.
- Do not add general "skepticism toward vendor productivity claims" framing on the strength of this entry alone.

## C-041: OpenAI open-weight release rationale: competitive-blocking strategy (2022 internal email) vs. "power broadly distributed" mission framing (2026 public statement)

- **Filed**: 2026-07-25 by Miner agent (during extraction of issue #2213)
- **Issue**: #2235
- **Resolved**: 2026-12-06
- **Verdict**: debated
- **Affected guide sections**: Ch00 §Principles (how much weight to give frontier-lab mission/access statements)

### Side A
- **Source**: [blog-simonwillison-sam-altman-quote](source-notes/blog-simonwillison-sam-altman-quote.md)
- **Claim**: In an October 1, 2022 email to OpenAI's board (exposed via *Musk v. Altman* litigation discovery), Sam Altman proposed releasing a locally-runnable, GPT-3-capability open-weight model, reasoning that it "helps discourage others from releasing similarly-powerful models, and makes it harder for new efforts to get funded" — a stated competitive-blocking rationale for an open release, not an access/benefit rationale.
- **Evidence**: Direct primary-source quote reproduced by Simon Willison, sourced to litigation discovery material. The Assayer did not independently re-fetch the live page; the maintainer reported re-verifying the quoted text character-for-character against the live source after the note was extracted.
- **Confidence**: anecdotal

### Side B
- **Source**: [blog-openai-built-to-benefit-everyone](source-notes/blog-openai-built-to-benefit-everyone.md), Claim 3 and Claim 7
- **Claim**: OpenAI's June 2026 public strategy statement states its "first commitment is to build AI in service of humanity," that "the safer future is one where power is broadly distributed," and states a goal to "give everyone on Earth a personal AGI."
- **Evidence**: First-party mission/strategy statement published under the CEO and Chief Research Officer's bylines on openai.com.
- **Confidence**: anecdotal

### Resolution

Debated. This is a genuine tension rather than a simple factual dispute: Side A is strong, pre-PR-pressure primary evidence (an internal board email) about one narrow 2022 decision (why release a specific open-weight model), while Side B is a broad, unoperationalized 2026 public mission statement about the company's overall strategy. The two sources never address the identical fact, so neither directly refutes the other. Together they show that OpenAI's own communications contain both a competitive-strategic rationale (internal, candid, decision-specific) and a benefit/access rationale (external, aspirational, general) for openness-adjacent behavior, four years apart.

Likely mediating variables: audience/candor (internal board email vs. PR-reviewed public statement), time (October 2022 vs. 2026, before vs. after OpenAI's self-declared "third phase"), and decision-mechanism specificity (one concrete release decision vs. company-wide mission language with no mechanism attached). None fully dissolves the tension.

`blog-openai-built-to-benefit-everyone.md` already flags Claim 7 as unoperationalized rhetoric not to be cited as evidence of actual OpenAI behavior, and it is paired with a separate open contradiction (#1597) on a different mechanism (nationality-gated access versus who gets access, rather than why an open release is made). `blog-ronacher-gaslighting-openness.md` (Claims 1, 3) independently corroborates the general pattern that frontier labs' safety/access rhetoric can coexist with commercially motivated restriction, for Anthropic specifically. It lends cross-vendor plausibility to the mechanism without speaking to this OpenAI case.

Note: the original assessment was provisional because Side A's source note was not yet in the corpus. That note has since been extracted and merged, and the maintainer reported verifying the quote against the live source, so the blocker is cleared.

### Citation in the guide

- Ch00 §Principles may present this pairing as a `**Debated:**` block with both sides at `[anecdotal]`, framed around the internal-candor-vs-external-PR and 2022-vs-2026 conditioning variables rather than picking a winner.
- Cite Side A's email quote as "one executive's internal rationale for one 2022 decision, later exposed via litigation" — not as OpenAI's general or current operating principle.
- Cite Side B (Claim 3, Claim 7) only as `[anecdotal]` mission language, per the source note's own guidance; never as evidence of what OpenAI is actually doing.
- Do not treat Side B's "broadly distributed power" language as OpenAI's settled operative motive for openness-adjacent decisions, and do not treat Side A's single 2022 email as proof of OpenAI's current strategy.
- Cross-link to the related but mechanistically distinct tension in #1597 (nationality-gated access) once it is resolved, and note `blog-ronacher-gaslighting-openness.md` as general cross-vendor corroboration of the mechanism only.

## C-042: Applying existing legal frameworks to govern AI: centuries-old doctrine suffices vs. category error

- **Filed**: 2026-07-10 by Miner agent (during extraction of issue #1713)
- **Issue**: #1730
- **Resolved**: 2026-12-06
- **Verdict**: debated
- **Affected guide sections**: `teams.md` (governance and accountability), `security.md` (compliance framing). No guide page cites either source at resolution.

### Side A
- **Source**: [blog-thoughtworks-kamelman-ai-governance-category-error](source-notes/blog-thoughtworks-kamelman-ai-governance-category-error.md), Claims 1–2
- **Claim**: Governance debates about AI are calibrated on an older kind of problem, one where "the thing being governed was external to the governing" and did not improve itself ("Locomotives didn't design better locomotives"). Institutional responses to industrialization, nuclear weapons and mass media arrived late but could arrive for that reason; the pattern may not hold for AI that is used to improve AI.
- **Evidence**: A single author's argument from historical analogy, with no citations. The source note calls Claim 2 "rhetorical framing rather than a verified historical claim" and Claim 1 a reframing argument that cannot be verified or falsified in the usual sense.
- **Confidence**: anecdotal

### Side B
- **Source**: [blog-thoughtworks-gordon-kamelman-agentic-scope-authority](source-notes/blog-thoughtworks-gordon-kamelman-agentic-scope-authority.md), Claim 2 (the premise), with Claims 3–5 for the framework built on it
- **Claim**: "There is a common misconception that society must wait for regulatory bodies to invent entirely new legal systems to govern AI. In reality, the legal frameworks we need have existed for centuries. The challenge is not writing new laws; it's creatively and defensively applying the established principles of agency law to our digital reality." The article applies actual and apparent authority to enterprise agents through three tiers of oversight (manual, semi-automated, automated).
- **Evidence**: The stated premise of a practitioner article by two authors, one of whom (Matt Kamelman) wrote Side A two weeks earlier. No case law, statute or legal scholarship is cited for the claim that agency doctrine transfers to autonomous software agents. The note as a whole is `emerging`; this claim is graded `anecdotal`.
- **Confidence**: anecdotal

### Resolution

Debated. Both sides are now extracted and quote-checked, and both are single-practitioner assertions graded `anecdotal`. Neither has evidence that would let it override the other.

Most of the conflict is a difference of scope, and that part reconciles. Side A is about whether institutions can catch up with a technology that modifies itself, argued at the scale of frontier labs and whole societies. Side B's working content is about one enterprise bounding one deployed agent: who the accountable principal is, what the agent may commit the company to, and when a transaction is routed to a person. An enterprise can apply agency law to its purchasing agent whether or not Side A is right about frontier governance. The scope hypothesis recorded when this was first assessed therefore holds for the framework itself (Claims 3–5).

It does not hold for the premise. Side B's Claim 2 is not limited to enterprise deployments: it calls the view that society needs new legal systems for AI "a common misconception" and says the frameworks needed "have existed for centuries". That general statement is what Side A disputes, and Side B's own source note says the premise "directly contradicts" Side A. On that question (whether existing legal doctrine is sufficient for governing AI in general) the two remain opposed, and nothing in the corpus settles it.

Mediating variables: scope (society and frontier development vs. a single enterprise deployment); what is being governed (a self-improving capability vs. the legal authority of one agent acting for a principal); and time horizon (whether governance can keep pace over years vs. what a company can do now).

What would change this: a court decision or regulator's ruling applying, or declining to apply, actual and apparent authority to an autonomous agent's acts would bear on Side B's premise. Legal scholarship or a regulator's own assessment on whether existing doctrine covers self-improving systems would bear on Side A's.

An earlier draft of this entry (PR #5271, assessed when Side B's note was not yet merged) proposed `unresolved` because Side B could not be verified. That blocker is cleared: the note was merged in #1731.

### Citation in the guide

- The operational parts of Side B (a named accountable principal for each production agent, a dollar threshold above which the agent pauses for a person, treating an agent's title as part of its apparent authority) may be cited on their own terms from Claims 3–5 at the grades the note gives them. They do not depend on the disputed premise.
- Do not cite Side B's Claim 2 as showing that existing law is sufficient to govern AI. If the premise is mentioned, present it in a `**Debated:**` block with Side A, both at `[anecdotal]`, and name scope as the variable.
- Side A may be cited at `[anecdotal]` as one author's framing, per its own note. Do not cite it as evidence that existing legal frameworks fail for enterprise agent deployments; it does not address them.
- Do not present either side as refuting the other, and do not present the shared co-author as having changed position; the two pieces address different scopes and neither says so.

## C-043: Open-weights model sandbox-escape/network-attack capability: no frontier model needed (Ptacek) vs. only top-tier frontier models clear the comparable AISI benchmark

- **Filed**: 2026-07-28 by steveash
- **Issue**: #2277
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: Ch05/Ch06 (Security and Threat Model), Ch03 (Safety and Verification — Threat Landscape)

### Side A
- **Source**: [blog-simonwillison-ptacek-open-weights-pentest](source-notes/blog-simonwillison-ptacek-open-weights-pentest.md)
- **Claim**: A 2025 open-weights model, wrapped in a purpose-built pentest harness, could already perform the kind of sandbox escape and network scan/hack seen in the July 2026 OpenAI/Hugging Face incident "in most networks", without needing a frontier-tier model.
- **Evidence**: A single tweet/quote from Thomas Ptacek, curated by Simon Willison. The Assayer assessed the issue when this source note was not yet in the corpus (issue #2266 was still queued for mining), so the claim was checked only against the filing's paraphrase. The note has since been merged and was not re-assessed here.
- **Confidence**: not assessable at assessment time (the note grades it `anecdotal`; the filer also proposed anecdotal)

### Side B
- **Source**: [blog-simonwillison-aisi-gpt55-cyber](source-notes/blog-simonwillison-aisi-gpt55-cyber.md), Claim 3
- **Claim**: On AISI's "The Last Ones" (TLO) 32-step corporate network attack simulation, only Claude Mythos Preview (3/10) and GPT-5.5 (2/10) have completed the chain end-to-end; all other tested models, including frontier-adjacent GPT-5.4 and Opus 4.7, scored 0/10.
- **Evidence**: UK AI Security Institute independent evaluation, quantitative, consistent cross-model methodology, verified in full by the Assayer. The source carries its own caveat that results are upper bounds for weakly-defended targets only.
- **Confidence**: emerging

### Resolution

Unresolved. The assessment ran when Side A's source note was not in the corpus, so the filing's paraphrase of Ptacek's tweet could not be checked against a reviewed note. The gap is procedural (missing extraction), not a genuine evidentiary tie. Side B is verified and its `emerging` grade stands. The Side A note has since been merged, but the contradiction was not re-assessed against it, so no verdict between `debated`, `accepted-A` and `accepted-B` is recorded here.

Plausible mediating variables for the re-assessment:
1. **Attack-class difficulty**: "most networks" (informal, likely permissive real-world targets) versus AISI's hardened 32-step TLO chain. A sandbox escape plus basic internal scan may be a materially easier bar than TLO's credential-theft-to-exfiltration chain. The ExploitGym data in `blog-simonwillison-openai-hf-cyberattack.md` (Claim 7) suggests exploit-writing and full-chain completion are distinct capabilities.
2. **Model identity and vintage**: the "2025 open-weights model" is unnamed, and AISI's data shows a two-tier structure even among closed frontier models.
3. **Defended vs. undefended targets**: Ptacek's framing may sit alongside rather than against AISI's explicit "cannot say... against a well-defended target" caveat.

**Next step**: re-run the assessment against the merged Side A note, with a verbatim quote check, to determine whether Ptacek's claim is scoped to the same difficulty bar as TLO.

### Citation in the guide

- Do not frame Ptacek and AISI as a settled or confirmed "debated pair" in Ch05/Ch06 or Ch03 until this entry is re-assessed against the merged Side A note. If draft language contrasts them, hedge it as `[unresolved — pending reassessment]`.
- Continue citing `blog-simonwillison-aisi-gpt55-cyber` Claim 3 as `[emerging]` on its own terms: only two model generations have completed TLO end-to-end (Mythos Preview 3/10, GPT-5.5 2/10), under controlled, undefended-target conditions. Carry that caveat forward explicitly.
- Do not use the AISI data to imply that open-weights or lower-capability models pose no comparable threat outside AISI's specific benchmark; the source itself declines to make that claim.
- Do not assert, in either direction, that open-weights models can or cannot achieve comparable real-world results on the strength of this entry alone.

## C-044: Shopify PR autonomy: "not yet" autonomous commits vs. 60-70% auto-merged

- **Filed**: 2026-07-30 by Miner agent (during extraction of issue #2329)
- **Issue**: #2338
- **Resolved**: 2026-12-06
- **Verdict**: accepted-A
- **Affected guide sections**: Ch02 §Harness Engineering §Autonomy Calibration, Ch05 §Team Adoption §Code review when AI wrote it

### Side A
- **Source**: [blog-bvp-shopify-ai-playbook](source-notes/blog-bvp-shopify-ai-playbook.md)
- **Claim**: Shopify does not allow AI to commit code automatically; senior human review remains mandatory for all AI-generated code.
- **Evidence**: On-record quote from Farhan Thawar, Shopify's VP & Head of Engineering: "Shopify is not yet at the place where we allow AI to check in code automatically into the repos." (2026-04-01)
- **Confidence**: emerging

### Side B
- **Source**: blog-vercel-ship-2026-recap.md (not in corpus at resolution time; issue #2329)
- **Claim**: Shopify (along with Amplitude) already auto-reviews and merges 60-70% of low-risk PRs with no developer time, per a live-panel quote from Arthur Viegers (Cursor) at Vercel Ship 2026 London.
- **Evidence**: Secondhand conference-panel remark (2026-06-30), not a Shopify statement, with no disclosed methodology.
- **Confidence**: anecdotal

### Resolution

Side A is a first-party, on-record, verbatim policy statement from the Shopify executive responsible for that policy. Side B is a secondhand, undocumented claim about Shopify's internal practice, made by a Cursor employee during a live conference panel, with no disclosed methodology.

The specific "60-70% of low-risk PRs, no developer time" figure in Side B is not new: it is Amplitude's previously documented, named-engineer-sourced statistic ([blog-cursor-amplitude-autonomous-pipeline](source-notes/blog-cursor-amplitude-autonomous-pipeline.md) Claim 2, Cursor's own blog, 2026-04-15). That source note already flagged its tension with Shopify's no-auto-merge policy and resolved it as a risk-tolerance-spectrum distinction, because Shopify (high-stakes e-commerce) and Amplitude (analytics SaaS) sit in different risk regimes. The most plausible explanation for Side B is that Viegers, speaking extemporaneously about two Cursor customers in the same breath, attached Amplitude's well-known number to Shopify as well, rather than reporting a distinct, verified Shopify-specific figure.

A May 2026 source in which Shopify's CEO describes Shopify's internal agent River in detail ([blog-simonwillison-tobias-lutke-lehrwerkstatt](source-notes/blog-simonwillison-tobias-lutke-lehrwerkstatt.md)) makes no mention of any autonomous-merge capability, weakly disfavoring the "policy changed between April and June" reconciliation.

Shopify's no-autonomous-merge policy (Side A) stands as the guide's position. The Shopify-specific portion of Side B is not corroborated and should not be cited as fact about Shopify; it is retained here as documented but doubtful counter-evidence. Revisit if `blog-vercel-ship-2026-recap.md` is mined and discloses an independent, Shopify-specific basis for the figure (separate from Amplitude's).

### Citation in the guide

- Cite `blog-bvp-shopify-ai-playbook.md` Claim 3 as `[emerging]` for Shopify's current no-autonomous-merge policy in Ch02 §Autonomy Calibration and Ch05 §Code review when AI wrote it.
- Do not cite the Vercel Ship 2026 panel claim as evidence that Shopify auto-merges 60-70% of PRs. If the guide discusses the contradiction explicitly, flag it as an unverified, probably-conflated third-party remark.
- Attribute the verified 60-70% auto-merge figure to Amplitude (`blog-cursor-amplitude-autonomous-pipeline.md` Claim 2, `[emerging]`), not Shopify.
- Present Shopify and Amplitude as two points on a risk-tolerance spectrum (high-stakes e-commerce vs. lower-blast-radius SaaS), not as a "Shopify changed its mind" narrative.
- Re-open this assessment if `blog-vercel-ship-2026-recap.md` is mined and attributes a Shopify-specific number independent of Amplitude's.

## C-045: Loss of developer flow state under AI agent orchestration: unaddressed burnout cost vs. embraced role evolution

- **Filed**: 2026-08-01 by Miner agent (during extraction of issue #2385)
- **Issue**: #2401
- **Resolved**: 2026-12-06
- **Verdict**: debated
- **Affected guide sections**: Ch04/Ch05 (Team Dynamics, Career Redesign, Org Culture) — human-role-under-orchestration framing

### Side A
- **Source**: [blog-thoughtworks-mugrage-is-developer-experience-dead](source-notes/blog-thoughtworks-mugrage-is-developer-experience-dead.md), Claim 6
- **Claim**: Agentic coding's transactional prompt/wait/inspect/correct cadence constantly interrupts flow state in a way synchronous coding did not — a distinct, unaddressed cognitive cost ("context-switching noise") contributing to developer burnout, alongside "verification fatigue" and "vibe coding hangover."
- **Evidence**: Single-author Thoughtworks Insights essay (Ken Mugrage), no data, no named example — a descriptive observation.
- **Confidence**: anecdotal

### Side B
- **Source**: `blog-fowler-laycock-conductor-developer` (Rachel Laycock, Thoughtworks), Claims 2, 8, 9, 10. **Not linked: this source note is not in the corpus.** It was proposed in PR #2402, which was closed without merging, so no `source-notes/` file exists at resolution.
- **Claim**: The best developers are no longer spending their day in solo flow — they orchestrate multiple AI agents instead, a shift likened to conducting an orchestra and requiring a learnable skill (energy management, borrowed from executive coaching) rather than a cost to be mitigated.
- **Evidence**: Single-author "Rachel's Ramblings" reflective essay, first-person observation of developers she knows plus a parallel to her own transition into executive work. No data, no named developers. Quote: "The best developers I know aren't spending all day in flow anymore. They're orchestrating agents."
- **Confidence**: anecdotal

### Resolution

Both sources are anecdotal, single-author, Thoughtworks-affiliated reflective pieces written about five weeks apart with no data, no named companies, and no study behind either claim — neither has an evidentiary edge over the other. Read closely, the two may describe the same underlying organizational gap from different angles rather than truly opposing claims: Laycock's own Claim 10 ("we haven't started redesigning the job" for developers, contrasted with decades of executive-coaching infrastructure) is a near-restatement of Mugrage's "unaddressed cost" framing — she just pairs the same diagnosis with an optimistic, explicitly-unvalidated prescription (transferring executive energy-management coaching to developers) rather than treating the current gap as acceptable. Neither source scopes its claim by team, seniority, or task type, so this is not a clean conditioning-variable split; it is closer to a difference in rhetorical emphasis (current pain vs. an achievable future) layered on top of a shared underlying observation.

Cost-to-mitigate and skill-to-develop are not mutually exclusive, and picking a winner between two thin, same-firm, anecdotal opinion pieces would overstate what the corpus currently supports. The guide should present both framings side by side rather than asserting either as the dominant lens on developers losing solo flow state to agent orchestration.

What would change this: a source with actual measurement (burnout/attrition data, or a controlled before/after DevEx-satisfaction comparison for orchestration-heavy workflows).

Caveat: Side B's source note is absent from the corpus (PR #2402 closed unmerged). Side B's claims here are taken from the Assayer's assessment on issue #2401 and cannot currently be checked against a note in the repo. If the note is later merged, link it above and re-verify the quoted claims.

### Citation in the guide

- Cite `blog-thoughtworks-mugrage-is-developer-experience-dead` Claim 6 as `[anecdotal]` for the "context-switching noise" cost framing, alongside its sibling claims (verification fatigue, vibe-coding hangover).
- Do not cite Side B in the guide until its source note exists in `source-notes/`. Once it does, cite Claims 2, 8, 9 and 10 as `[anecdotal]` for the role-evolution framing, caveated as borrowed from executive coaching and unvalidated for developers, in the same `**Debated:**` block as Side A.
- Frame the two as complementary where the guide has room: both describe the displacement of solo flow by fragmented, decision-heavy orchestration work, and both agree organizations have not yet built support for it; they differ in whether the gap is a cost needing DevEx tooling or a skill needing coaching investment.
- Do NOT cite either side as `[settled]` or as the guide's singular position on whether losing solo flow is net-positive or net-negative.
- Revisit this entry if a source with actual measurement enters the corpus.

## C-046: Enterprise semantic layer/ontology: build and maintain as core infrastructure vs. inherently illusory, replace with federated layered-context pull model

- **Filed**: 2026-08-03 by Miner agent (during extraction of issue #2450)
- **Issue**: #2458
- **Resolved**: 2026-12-06
- **Verdict**: debated
- **Affected guide sections**: Ch02 §Data & Infrastructure, Ch04 §Context Engineering

### Side A
- **Source**: [blog-thoughtworks-asthagiri-ontology-failure-modes](source-notes/blog-thoughtworks-asthagiri-ontology-failure-modes.md), Claims 7-9 (reinforced by [blog-thoughtworks-xiong-ontology-llm-data-modernization](source-notes/blog-thoughtworks-xiong-ontology-llm-data-modernization.md) and [blog-thoughtworks-xiong-asthagiri-kulkarni-ai-ready-data](source-notes/blog-thoughtworks-xiong-asthagiri-kulkarni-ai-ready-data.md))
- **Claim**: Ontology programs that treat the ontology as a product — owned, scoped via a competency-questions funding gate, curated with LLM-assisted agent proposals confirmed by SMEs, and kept current through versioning and reconciliation cycles — are the correct way to build durable semantic infrastructure for agentic AI.
- **Evidence**: Practitioner essay by Thoughtworks' Head of Advanced Analytics & AI, North America, diagnosing three named ontology-program failure modes and prescribing five product-building practices. Reinforced by two companion Thoughtworks pieces on overlapping territory (a six-step ontology+LLM agentic loop; a joint "AI-ready data" essay prescribing "data products" bound to a continuously-updated, version-controlled semantic asset). Largely same-institution, overlapping-author reinforcement rather than independent replication.
- **Confidence**: emerging

### Side B
- **Source**: [blog-thoughtworks-gall-layered-context-enterprise-data](source-notes/blog-thoughtworks-gall-layered-context-enterprise-data.md)
- **Claim**: Attempting to manually curate a complete, unified enterprise semantic layer or monolithic knowledge graph is "ultimately illusory" because enterprise data decay outpaces human curation ("the graph will unfortunately be dead on arrival"). The correct architecture is a thin, three-layer model (metadata/discovery layer, common-reference-primitives layer, pull-based access to unstructured/transactional data), with federated, domain-owned sub-graphs discovered by passively harvesting existing digital trails (emails, Slack threads, commit references) rather than intentional, upfront relationship-mapping.
- **Evidence**: Conceptual/argumentative Thoughtworks Insights essay (Richard Gall, 2026-07-29), no named client engagement, no metrics, no worked example. Author is an established repeat Thoughtworks contributor but has no stated domain-specific credential for this claim, and the essay does not cite or engage the Xiong/Asthagiri companion pieces published six days earlier at the same outlet.
- **Confidence**: emerging

### Resolution

Both sides are Thoughtworks Insights conceptual/prescriptive essays published within about six weeks of each other, both rated `emerging`, neither backed by a named client engagement, metric, or before/after comparison, and neither explicitly engaging the other's position. Side A has somewhat more specific mechanism detail (three named failure modes, a worked six-step procedure, a churn-forecasting example) and a more directly on-topic named author credential; Side B has no comparable evidence that its proposed harness/passive-harvesting architecture works at scale — it is a should-be architecture, not a documented one.

There is a partial reconciling reading on scope: Asthagiri's own article warns against enterprise-wide "scope creep," and Gall's critique of monolithic graphs plus his federated-sub-graph prescription is compatible with "scope to one owned use case." But the disagreement does not fully collapse into a scope question — even at matched scope, the two sides prescribe different target artifacts and mechanisms: Side A's agent-drafted, SME-confirmed, versioned ontology/knowledge-graph vs. Side B's deliberately un-curated, passively-harvested, pull-based graph. This is a genuine architectural fork about how the semantic layer comes into being and stays current.

One adjacent data point, not decisive for either side: `blog-anthropic-selfservice-data-analytics` documents a curated, actively-maintained semantic layer + knowledge graph in production at a single company, showing Side A's general approach can work, but it is not an enterprise-wide cross-system graph and so does not directly refute Gall's claim.

What would change this: a source with a named production deployment or a benchmark comparing curated-ontology and passive-harvesting approaches on the same problem.

Note: The Assayer's original assessment verified Side B against the live article because the source note did not yet exist; the note has since been merged and is linked above.

### Citation in the guide

Ch02 §Data & Infrastructure and Ch04 §Context Engineering should present this as a `**Debated:**` block:
- Cite `blog-thoughtworks-asthagiri-ontology-failure-modes` Claims 7-9 (and the companion Xiong/AI-ready-data notes) as `[emerging]` for the ontology-as-product, agent-drafted/SME-confirmed curation model.
- Cite `blog-thoughtworks-gall-layered-context-enterprise-data` as `[emerging]` for the thin-layer, federated, passive-harvesting alternative.
- Anchor the presentation on the mediating variable: both sides converge on "don't build a monolithic, enterprise-wide graph"; they diverge on whether even a properly scoped semantic asset should be intentionally curated (agent-drafted + human-confirmed, versioned) or left un-curated and discovered dynamically via passive signal harvesting.
- Do NOT present either mechanism as settled guidance for how to populate a scoped semantic layer.
- Revisit this entry if a source with production outcomes or a head-to-head comparison enters the corpus.

## C-047: Chinese open-weight labs' capability gains: distillation as recurring structural advantage vs. marginal ~1-month speedup

- **Filed**: 2026-08-06 by Miner agent (during extraction of issue #2518)
- **Issue**: #2536
- **Resolved**: 2026-12-06
- **Verdict**: debated
- **Affected guide sections**: none yet. Relevant to any future Ch01/Ch04 discussion of model selection or export-control policy that leans on "why are Chinese open-weight models catching up"

### Side A
- **Source**: [blog-simonwillison-afraid-of-chinese-models](source-notes/blog-simonwillison-afraid-of-chinese-models.md), Claim 10
- **Claim**: Distillation gives Chinese labs a "recurring structural advantage" over Western open-weight makers. It "compresses the costly final gap between a strong base and a near-frontier system", because Chinese labs can freely use frontier US models as RL "teachers" while Western open-weight makers must comply with anti-distillation terms of service.
- **Evidence**: Ben Thompson's Stratechery essay, quoting a named technical analysis (Meyer/Buhler) that explicitly says distillation "does not explain China's entire open-model lead" but is a material, recurring mechanism. The source note flags that neither source is independently verified.
- **Confidence**: emerging

### Side B
- **Source**: [blog-simonwillison-oxide-open-weight-revolution](source-notes/blog-simonwillison-oxide-open-weight-revolution.md), Claim 4 (https://simonwillison.net/2026/Jul/31/oxide-and-friends/)
- **Claim**: Willison relays that "the CTO of a company that does lots of training stuff" thinks distillation "might speed you up by about a month, but it's not" the real explanation. The real driver is smart training methodology (large Firecracker microVM fleets running long-horizon RL over coding/tool-call tasks).
- **Evidence**: Secondhand anecdote from an unnamed CTO, paraphrased by Willison (~28:25), with no data or benchmark. The "about a month" quote was re-verified verbatim against the transcript.
- **Confidence**: anecdotal

### Resolution

Both sources address "how much does distillation from Western frontier models explain Chinese open-weight labs' capability gains?" and land on different magnitudes, but the disagreement is narrower than the headline framing suggests. Side A's own cited source (Meyer/Buhler, via Thompson) explicitly disclaims that distillation explains China's "entire" open-model lead. It frames distillation as one recurring, compounding factor among several (compute, talent, pre-training, post-training method). Side B's unnamed-CTO claim does not deny that distillation happens. It argues the effect is small (~1 month) and that training methodology (long-horizon RL over coding/tool-call tasks on large microVM fleets) is the dominant driver.

A plausible reconciling variable is time horizon. A modest, roughly month-scale speedup that recurs on every training cycle and compounds across model generations is consistent with both "marginal in any one instance" (Side B) and "a recurring structural advantage" (Side A). The two need not be opposing magnitude estimates once recurrence is made explicit. However, the source does not say whether the CTO's estimate refers to a single training run or a cumulative/generational gap. Willison relays the figure without qualifying the horizon, so this mediating variable cannot be settled from the corpus.

There is also an evidentiary asymmetry. Side A is a published essay from a named analyst, though layered on unverified secondary commentary. Side B is a single unnamed, secondhand podcast anecdote, though its proposed mechanism (RL over long tool-call loops on microVM fleets) is corroborated by other claims in the same source note about Kimi K3's training approach. The corpus contains no benchmark, ablation, or reproduction that would let a resolver adjudicate the actual magnitude. Neither `accepted-A` nor `accepted-B` is warranted, and `unresolved` would withhold two defensible positions.

What would change this: a source that names the CTO or provides data on distillation's contribution, or one that clarifies whether the ~1-month figure is per-run or cumulative.

### Citation in the guide

Do not cite either side as `[settled]` for the magnitude of distillation's contribution to Chinese open-weight labs' capability gains. If Ch01/Ch04 discusses model-selection or export-control policy in the context of "why are Chinese open-weight models catching up," present this as a `**Debated:**` block:
- Cite `blog-simonwillison-afraid-of-chinese-models` Claim 10 as `[emerging]` for the claim that the anti-distillation ToS asymmetry gives Chinese labs a recurring, partial (not sole) structural advantage. Note explicitly that its own source disclaims it as the full explanation for China's lead.
- Cite `blog-simonwillison-oxide-open-weight-revolution` Claim 4 as `[anecdotal]` at most, flagged as a single secondhand, unnamed-source claim.
- Surface the "marginal-per-cycle vs. recurring-and-compounding" mediating frame rather than presenting the two figures as flatly opposed.
- Do NOT present either magnitude as settled guidance.
- Revisit this entry if a source with data on distillation's contribution, or one clarifying the ~1-month horizon, enters the corpus.

## C-048: Diagnosing coding-agent failures: harness/config first (HumanLayer) vs. a clean model-attributable regression (Yegge/Gas Town)

- **Filed**: 2026-08-11 by steveash
- **Issue**: #2625
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: Ch04 (Failure Modes / Model Selection); none yet cite either source directly

### Side A
- **Source**: [blog-humanlayer-skill-issue-harness-engineering](source-notes/blog-humanlayer-skill-issue-harness-engineering.md), Claim 1
- **Claim**: A coding agent is "AI model(s) + harness," and most failures attributed to the model are actually harness/configuration problems. The diagnostic prior when an agent misbehaves should be to suspect your own harness/config, not the model's capability.
- **Evidence**: Framing claim from a HumanLayer practitioner post, backed by a first-party list of observed failure modes over a year of production use.
- **Confidence**: emerging

### Side B
- **Source**: [blog-simonwillison-yegge-gastown-opus47](source-notes/blog-simonwillison-yegge-gastown-opus47.md), Claim 1 / Failure Report Detail
- **Claim**: Steve Yegge's Gas Town orchestration toolkit worked reliably through Opus 4.6 and then "fell apart at the seams" when the model was upgraded to Opus 4.7, which introduced a "just two more things" tic that prevented convergence on finished work. The harness was not changed between the two periods; only the model version changed.
- **Evidence**: First-person practitioner account (relayed via a Willison link-blog note): a before/after natural experiment across a single model-version boundary with the harness held constant. It does not describe what harness-level mitigations, if any, were tried first.
- **Confidence**: anecdotal

### Resolution

The Assayer assessed this contradiction as `unresolved`, and the maintainer approved that verdict. At assessment time the cited Side B source note was not yet in the corpus (it was merged afterwards), so the assessment could not verify Side B's claim against any source text. Side A is verified and defensibly graded `emerging`.

Both sides answer the same diagnostic question: when a previously-working coding-agent system starts failing, should you look first at your harness or at the model? They point to opposite first moves. Because the assessment never weighed the now-available Side B text, no verdict on the substance is recorded here. If Side B holds as described (harness held constant, only the model version changed, reliability tracked the change), it could sit alongside HumanLayer's prior as a co-equal hypothesis ("check whether the model version changed") rather than defeat it. Background plausibility comes from `blog-anthropic-opus47-best-practices` (Claims 5, 13, 14) and `blog-anthropic-claudecode-quality-postmortem` (Claims 11, 13), which document first-party-acknowledged Opus 4.6→4.7 behavior changes and an undetected regression. Neither describes a Gas-Town-style tic.

What would change this: a fresh assessment of the entry against the merged Side B source note, plus any evidence on whether harness-level mitigations could have compensated for the tic.

### Citation in the guide

Do not present either side as having won. Side A (`blog-humanlayer-skill-issue-harness-engineering` Claim 1) may be cited at `[emerging]`, but not as uncontested. Ch04 should note that "check your harness first" does not mean "the model is never the cause", citing `blog-anthropic-opus47-best-practices` Claims 5/13/14 and `blog-anthropic-claudecode-quality-postmortem` Claims 11/13 as background for model-version regressions being a real category. Side B (`blog-simonwillison-yegge-gastown-opus47`) may be cited at `[anecdotal]` at most, as a single practitioner incident with harness mitigations undocumented. Do not assert a general "model-first" or "harness-first" diagnostic rule from this pair. Revisit once the contradiction is re-assessed against the Side B source note.

## C-049: GitHub Copilot deprecation-notice "affected surfaces" sentence: fixed boilerplate vs. variable per-notice

- **Filed**: 2026-08-12 by steveash
- **Issue**: #2650
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: Ch02 §Harness Engineering / Tooling Landscape (model roster hygiene, changelog-reading guidance)

### Side A
- **Source**: [docs-github-copilot-aug2026-model-deprecations](source-notes/docs-github-copilot-aug2026-model-deprecations.md), Claim 2
- **Claim**: The "affected surfaces" sentence in GitHub Copilot model-deprecation changelogs ("all GitHub Copilot experiences (including Copilot Chat, inline edits, ask and agent modes, and code completions)") is fixed boilerplate GitHub reuses verbatim regardless of provider or model count.
- **Evidence**: Five consecutive corpus deprecation notices spanning four providers (OpenAI, Anthropic, Google, Microsoft) and 1-6 models per notice carry the identical enumerated sentence, verified by verbatim quote match.
- **Confidence**: settled

### Side B
- **Source**: docs-github-copilot-mai-code-1-flash-deprecation (NOT IN CORPUS: the cited source note does not exist; the underlying mining issue #2637 was unmined at assessment time)
- **Claim**: GitHub's August 11, 2026 changelog deprecating MAI-Code-1-Flash (in favor of MAI-Code-1.1-Flash, effective September 10, 2026) omits the enumerated surface list and says only "across all GitHub Copilot experiences."
- **Evidence**: Quoted in the contradiction issue from a raw-HTML fetch, and independently re-verified by the Assayer against the live page on 2026-08-12. The quote is accurate, but it has not passed through the source-note pipeline.
- **Confidence**: unverifiable as corpus evidence (no source note); the underlying fact was independently confirmed.

### Resolution

The Assayer assessed this contradiction as `unresolved`, and the maintainer approved that verdict. The cited Side B source note is not in the corpus, so Side B cannot be weighed as corpus evidence. The Assayer's live fetch confirms the quote, so the contradiction is likely real. A sixth notice breaking a "five-for-five" pattern would falsify Side A's "regardless of provider or model count" wording.

The most likely eventual verdict is `superseded`, with the claim narrowed to "GitHub usually includes the enumerated surface list, but it is not guaranteed." One hypothesis is that the omission correlates with single-model, single-provider notices. This is the corpus's first such notice, so n=1 and the hypothesis is untested. The divergence is isolated to the surface-enumeration sentence: the enable-then-verify admin procedure and the closing line are the same in both notices.

What would change this: mine issue #2637 into a source note, merge it, and re-run the assessment against it.

### Citation in the guide

Make no guide changes from this issue yet. Continue citing `docs-github-copilot-aug2026-model-deprecations` Claim 2 at `[settled]` only for the observation across five notices (August 2026). Do not extend it into an unconditional "always" or "regardless of provider or model count" claim. Do not cite `docs-github-copilot-mai-code-1-flash-deprecation` anywhere, since it is not a corpus artifact. Once Side B is mined and the contradiction is re-assessed, expect to add a caveat ("usually but not universally") and to re-grade the unconditional framing from `settled` to `emerging`.

## C-050: TDD-in-agent-loop value: forces comprehension before generation (NetPace) vs. no measurable quality benefit at 3-8.5x token cost (Böckeler experiment)

- **Filed**: 2026-08-12 by Miner agent
- **Issue**: #2653
- **Resolved**: 2026-12-06
- **Verdict**: debated
- **Affected guide sections**: Ch00 §00-principles.md ("What this looks like in practice," ~line 254), Ch03 §03-verification.md ("Mitigating comprehension debt," ~line 472), Ch02 §02-harness-engineering.md (NetPace TDD-enforcement citations, ~lines 406-410, 465-481, 1415-1417)

### Side A
- **Source**: [practitioner-frankray78-netpace](source-notes/practitioner-frankray78-netpace.md)
- **Claim**: Enforcing strict TDD via CLAUDE.md forces the human/agent pairing to understand expected behavior before implementation is written, and is the strongest structural mitigation for comprehension debt among profiled repos.
- **Evidence**: Single-repo config analysis (NetPace, solo-maintainer C# CLI, 10 stars). CLAUDE.md repeats "TDD is non-negotiable" three times with a RED-GREEN-REFACTOR ASCII diagram and hard MUST NEVER/MUST ALWAYS constraints. No outcome measurement: this documents the practitioner's stated intent, not a measured comprehension effect. (The "forces comprehension" framing is the guide's own editorial extension of the source note's descriptive content, not a claim made by the source note itself.)
- **Confidence**: anecdotal

### Side B
- **Source**: [blog-fowler-boeckeler-tdd-in-the-agent-loop](source-notes/blog-fowler-boeckeler-tdd-in-the-agent-loop.md) (the Assayer verified the claims directly against https://martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html when assessing)
- **Claim**: When an agent runs TDD fully inside its own loop with no human checkpoint between writing the test and writing the implementation, it produces no measurably better design or test quality than non-TDD, costs 2.96x-8.5x more tokens depending on task size, and the human comprehension-forcing benefit of TDD plausibly doesn't transfer to agents because the agent can write the test and plan the implementation in the same instant, without the friction a human experiences.
- **Evidence**: Small-sample exploratory evaluation (5 batches: small/medium/large greenfield business-logic tasks, 2 TDD + 2 non-TDD runs per batch, test-first variants in one medium batch). Sonnet 4.6 generated solutions; Opus 4.8, blind to workflow used, ranked quality. Non-TDD ranked #1/#2 in most batches; token multipliers 8.50x (small), 2.96x (medium), 4.89x (large). The author frames this as exploratory ("far from a comprehensive and structured eval result") and flags the small sample size. The comprehension-transfer claim is a reasoned argument, not a measured outcome; she did not test human comprehension under either condition.
- **Confidence**: emerging (measured cost and ranking findings); anecdotal-tier argument (comprehension-mechanism claim)

### Resolution

Both sides are weaker on close reading than their headline framing suggests, and neither should stand as the guide's unqualified position. Side A's source note documents only a solo practitioner's stated intent, not any comprehension outcome. The "forces comprehension" claim is guide-editorial synthesis, already correctly tagged `[anecdotal]`. Side B holds up faithfully against the article: real, if tiny-N and self-caveated, measured evidence of no quality benefit and substantial token cost, plus a well-reasoned but unmeasured argument for why TDD's comprehension-forcing mechanism shouldn't survive an unsupervised agent loop.

A plausible mediating variable is human-checkpoint presence. Böckeler's finding is scoped to her Pattern 3 (no human review of the test before implementation). The NetPace source note does not establish whether Frank Ray's actual usage (a solo maintainer interacting turn-by-turn) resembles that pattern or her Pattern 2 (human reviews the failing test), where she does not claim the benefit disappears. Task type also differs: Böckeler tested greenfield small/medium tasks, while NetPace is an evolving production codebase. Neither variable is confirmed by the corpus.

Böckeler's evidence is stronger in kind (structured measurement vs. unmeasured intent) but weaker in scale (tiny sample, author declines to draw firm conclusions), on a claim the guide already treats as anecdotal. That profile is `debated`, not a winner-take-all resolution. Revisit if the merged source note or further evidence surfaces caveats not visible in the article as read.

### Citation in the guide

Ch00 §"What this looks like in practice" and Ch03 §"Mitigating comprehension debt" should convert the NetPace TDD recommendation into a `**Debated:**` block:
- Keep `practitioner-frankray78-netpace` at `[anecdotal]` for "NetPace enforces strict TDD as a stated non-negotiable philosophy." Do not upgrade the confidence or state as fact that this forces comprehension.
- Add the Böckeler finding at `[emerging]` for the measured claims only (no design/test-quality benefit; 2.96x-8.5x token cost). Tag the comprehension-transfer mechanism itself as `[anecdotal]`/argued, matching Side A's tier, since it is Böckeler's reasoning, not her measured result.
- Surface the human-checkpoint mediating variable explicitly: TDD's comprehension-forcing rationale is most defensible when a human reviews the failing test before implementation; Böckeler's experiment (no such checkpoint) found no evidence for that benefit.
- Cross-reference Böckeler's proposed alternatives (mutation testing for regression quality, static-analysis-triggered refactoring, "Approved Scenarios" for confidence) in Ch03's comprehension-debt mitigation list as options alongside, not instead of, TDD.

Ch02 §Harness Engineering's NetPace citations (two-tier vs. three-tier pattern, repetition-for-context-resilience, no-settings.json anti-pattern) cite NetPace for prompt-structure and enforcement patterns, not comprehension or quality outcomes. They need no `**Debated:**` treatment, only an optional footnote pointer to the Ch00/Ch03 debate.

Do not cite either side as `[settled]` for whether TDD-in-the-agent-loop improves human comprehension of the resulting code. This question remains untested by either source.

## C-051: Voice AI transport protocol: WebRTC is wrong for LLM voice (Curley) vs. OpenAI ships WebRTC+WARP in GPT-Live

- **Filed**: 2026-08-12 by steveash
- **Issue**: #2655
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: Ch03 §Architecture & Design / Voice AI System Design (transport protocol selection)

### Side A
- **Source**: [blog-simonwillison-luke-curley-webrtc](source-notes/blog-simonwillison-luke-curley-webrtc.md)
- **Claim**: WebRTC is architecturally the wrong transport for LLM voice AI. It drops packets to keep latency low (harmful when a corrupted prompt produces a garbage LLM response), browser WebRTC cannot retransmit a dropped audio packet at all, and connection setup costs a minimum of 8 round trips. Recommends WebSockets first, QUIC/WebTransport long-term.
- **Evidence**: First-person technical critique from Luke Curley (built WebRTC SFUs at Twitch and Discord, created moq.dev, now at OpenAI), including a direct empirical claim ("we tried at Discord") and a spec-verifiable RTT count.
- **Confidence**: emerging

### Side B
- **Source**: blog-openai-gptlive-realtime-architecture (NOT IN CORPUS: the cited source note does not exist; the underlying mining issue #2641, "How we built a realtime system for responsive voice AI in six months", was open and unmined at assessment time)
- **Claim**: (Per the filer's paraphrase, unverified.) OpenAI's production GPT-Live voice system uses WebRTC, citing its resilience to packet loss and clock drift as a strength, and introduces WARP (WebRTC Abridged Roundtrip Protocol) to cut connection-setup cost from six round trips to one, rather than switching away from WebRTC.
- **Evidence**: The filer's paraphrase of a first-party OpenAI engineering blog post. It has not passed through the source-note pipeline (extraction, quote verification, grading).
- **Confidence**: cannot be assessed (no extracted, graded source note exists).

### Resolution

The Assayer assessed this contradiction as `unresolved`, and the maintainer approved that verdict. Side B's cited source note does not exist in the corpus: it is not merged, not in an open PR, and not in git history. The underlying source (issue #2641) passed pre-screening and is queued for mining but has not been extracted. The contradiction was filed before its own evidence entered the corpus, so it cannot be resolved on the merits yet.

Side A remains fully verified: the WebRTC-is-wrong-for-LLM-voice critique is accurately extracted and graded in the existing source note.

Once Side B is mined and merged, re-check whether the extracted claims match the filer's paraphrase, and evaluate two candidate mediating variables the filer flagged. First, WARP (as described) addresses only the connection-setup RTT objection (Curley's Claim 5), not the mid-session packet-dropping/no-retransmission critique (Claims 1, 3, 4), so it may be a partial rather than head-on rebuttal. Second, GPT-Live's full-duplex, continuous-streaming architecture (see [blog-simonwillison-gptlive-voice-delegation](source-notes/blog-simonwillison-gptlive-voice-delegation.md), already in the corpus) may differ from the turn-based, discrete-prompt framing Curley's critique assumes. The most plausible eventual verdict is `debated`.

What would change this: mine issue #2641 into a source note, merge it, and re-run the assessment against it.

### Citation in the guide

Do not cite GPT-Live's WebRTC+WARP architecture, its IETF submission status, or its RTT-reduction figures in the guide, since no source note backs them yet. Continue citing `blog-simonwillison-luke-curley-webrtc` at `[emerging]` for the WebRTC-is-architecturally-wrong-for-LLM-voice position in Ch03 §Voice AI System Design, consistent with that note's Guide Impact section (WebSockets first, QUIC/WebTransport long-term). Once Side B is mined and this is re-resolved, expect to update Ch03 with a `**Debated:**` block.

## C-052: Same-agent screenshot QA: coarse visual bug caught (Claude Fable 5) vs. missed (Codex/GPT-5.6 Sol Ultra)

- **Filed**: 2026-08-17 by Miner agent (during extraction of issue #2744)
- **Issue**: #2752
- **Resolved**: 2026-12-06
- **Verdict**: debated
- **Affected guide sections**: Ch03 §Verification (agent self-review / visual QA loops); Ch04 §Context Engineering (self-verification patterns)

### Side A
- **Source**: [blog-simonwillison-raccoon-heist](source-notes/blog-simonwillison-raccoon-heist.md)
- **Claim**: A coding agent (Claude Fable 5) that writes rendering code, then takes its own Playwright screenshots and reviews them, caught and fixed a coarse visual defect (game objects not rendering/visible on a mobile viewport) without an external evaluator or human prompting.
- **Evidence**: Willison's first-person account (Claim 4), with quote: "The raccoon, dumpster hideout, and both crew raccoons are now perfectly visible on mobile."
- **Confidence**: anecdotal (single session, single practitioner)

### Side B
- **Source**: [blog-simonwillison-moonlight-mayhem](source-notes/blog-simonwillison-moonlight-mayhem.md) (the Assayer verified the quotes directly against https://simonwillison.net/2026/Aug/7/moonlight-mayhem/ when assessing)
- **Claim**: A coding agent (Codex Desktop running GPT-5.6 Sol Ultra, aggressive sub-agent mode) that reviewed its own screenshots during development still shipped a glaring, coarse visual defect (an oversized black sphere "eyeball" floating over each raccoon's head), and required the human to explicitly point it out before it was fixed.
- **Evidence**: Willison's first-person account, with verbatim quotes confirmed against the live post: "Despite reviewing screenshots during development Codex failed to spot and correct this bug," and the human's triggering prompt, "Why do the raccoons have huge black spheres on them?" The issue's "roughly four times the size of the body" figure is not stated in the post's prose and should not be cited as a quantified claim.
- **Confidence**: anecdotal (single session, single practitioner)

### Resolution

Both accounts are accurate as characterized, and the pairing is an unusually clean natural experiment: the same author gave the same one-shot prompt to two different vendors' coding agents three days apart, and got opposite outcomes from an outwardly identical "agent screenshots its own work" QA step. That said, n=1 per vendor is too thin to support a general rule in either direction, and there are real mediating variables the raw framing elides: the two failures are not quite the same defect class (Side A: object not rendering at all vs. Side B: object rendering at grossly wrong scale/position; `failure-htdt-godogen-game-generation.md` treats "floating/mis-scaled objects" and "not rendering" as distinct visual-QA failure categories), and the two agents differ in vendor, model, and harness architecture (single-agent vs. aggressive sub-agent mode), any of which could plausibly explain the outcome gap on its own.

The best-supported reading is that same-agent screenshot review is not a reliable universal gate for coarse visual bugs. It is evidence of variance (works sometimes, for some agents/bug classes, and not others), not a settled technique. This is consistent with, and adds a second data point supporting, `failure-htdt-godogen-game-generation.md` Lesson 4's stronger and more general claim that a coding agent cannot reliably evaluate the visual/spatial correctness of its own output and that an external, code-blind evaluator is the safer default. Side A should be retained in the guide as a genuine boundary case (same-agent QA *can* catch some coarse bugs) rather than discarded, but should no longer be cited as supporting a general "same-agent screenshot checks are a cheap reliable gate" recommendation. That specific inference in `blog-simonwillison-raccoon-heist.md`'s Guide Impact section is the part this contradiction undermines.

What would change this verdict: a second same-vendor data point in either direction would start to support a vendor-specific split rather than `debated`.

### Citation in the guide

Ch03 §Verification and Ch04 §Context Engineering should present same-agent screenshot QA as a `**Debated:**` block:
- Cite `blog-simonwillison-raccoon-heist` Claim 4 as `[anecdotal]`: same-agent screenshot review *can* catch coarse, unambiguous rendering failures (objects simply absent from a viewport).
- Cite `blog-simonwillison-moonlight-mayhem` as `[anecdotal]`: same-agent screenshot review can also *miss* a comparably coarse defect (grossly mis-scaled/misplaced object) even in an aggressive multi-sub-agent harness, requiring explicit human intervention.
- Anchor the recommendation on `failure-htdt-godogen-game-generation.md` Lesson 4 as the stronger, more general position: for launch-quality or unattended visual QA, use a separate, code-blind evaluator rather than relying on the code-writing agent's own screenshot review.
- Do NOT cite `blog-simonwillison-raccoon-heist`'s Guide Impact recommendation ("use same-agent screenshot checks for cheap gates") as a standalone, unqualified best practice; flag it as counter-evidenced by Side B.
- Do NOT treat "same-agent screenshot QA reliability" as vendor/model-settled; the two data points differ in vendor (Claude Fable 5 vs. Codex/GPT-5.6 Sol Ultra) and harness (single-agent vs. sub-agent mode), which is the most plausible mediating variable and remains untested by the current corpus.

## C-053: Restored Fable 5 capability: unchanged model, only classifiers updated (Vercel) vs. "much dumber" for cyber defense (Stamos)

- **Filed**: 2026-08-19 by steveash
- **Issue**: #2792
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: none yet (candidate: Ch02 model selection / guardrails; Ch06 Security & Threat Model, model-availability and resilience material)

### Side A
- **Source**: [blog-vercel-ai-gateway-fable-5-restored](source-notes/blog-vercel-ai-gateway-fable-5-restored.md)
- **Claim**: Fable 5 as restored on AI Gateway (July 1, 2026) is the same model that was available June 9-12, 2026; only the safety classifiers changed, described as "now updated and more robust."
- **Evidence**: First-party Vercel product changelog entry (AI Gateway team) stating the restoration terms directly. Quote: "Fable 5 is the same model that was available between June 9 and June 12. What has changed is the safety classifiers, which are now updated and more robust." The note's overall file confidence is `emerging` (single vendor-adjacent changelog, no benchmark or capability measurement).
- **Confidence**: settled (per-claim grade for the first-party statement of what changed and what stayed the same)

### Side B
- **Source**: blog-fowler-fragments-2026-08-18 (NOT IN CORPUS: the cited source note does not exist; the underlying mining issue #2778, "Fragments: August 18", was open and unmined at assessment time)
- **Claim**: (Per the filer's paraphrase, unverified.) Alex Stamos, quoted by Martin Fowler, said that when Fable was turned back on it was "much dumber and less useful to cyber defenders."
- **Evidence**: The filer's paraphrase only. It has not passed through the source-note pipeline (extraction, quote verification, grading). The filer was also unsure of the provenance chain (Stamos's own writing, a Substack piece, or Fowler's relay).
- **Confidence**: cannot be assessed (no extracted, graded source note exists; the filer's `anecdotal` grade is plausible but unbacked).

### Resolution

The Assayer assessed this contradiction as `unresolved`, and the maintainer approved that verdict. Side B's cited source note does not exist in the corpus: it is not merged and not in git history, and the underlying source (issue #2778) had not been extracted. The contradiction was filed before its own evidence entered the corpus, so it cannot be resolved on the merits yet.

Side A remains verified: Claim 2 of the Vercel note matches the quote verbatim and may be cited on its own merits.

Once Side B is mined and merged, re-check the extracted quote and its provenance, then evaluate the mediating variable the filer identified. "Much dumber" may describe (a) a higher refusal or deflection rate on defensive-security tasks, which is consistent with Vercel's own warning that coding and debugging may trigger safety classifiers and is not a claim that the model regressed, or (b) degraded output on requests that were actually answered, which would genuinely oppose Vercel's "same model" claim. Both sides could be true at once: unchanged weights with a much more aggressive classifier layer on cyber-defense-adjacent prompts. Task domain is a second variable, since cyber defense plausibly overlaps heavily with the trigger surface Vercel names. The most plausible eventual verdict is `debated`. Related but distinct: #1974 covers classifier-fallback notification, not capability.

What would change this: mine issue #2778 into a source note, merge it, and re-run the assessment against it.

### Citation in the guide

- Cite `blog-vercel-ai-gateway-fable-5-restored` Claim 2 on its own at `[settled]` for "the restored Fable 5 is the same model with updated classifiers." Do not present it as the winning side of a resolved contradiction.
- Do not cite any "much dumber for cyber defense" claim in the guide yet, since no source note backs it.
- Do not write model-availability or resilience guidance that assumes either "full recovery after restoration" or "a lasting capability gap" until Side B is mined and this is re-resolved. Expect a `**Debated:**` block then.

## C-054: workflow_run:completed chaining: "standard" event-chaining primitive vs. 3-12% empirical success rate

- **Filed**: 2026-08-19 by steveash
- **Issue**: #2799
- **Resolved**: 2026-12-06
- **Verdict**: debated
- **Affected guide sections**: Ch02 (Harness Engineering / orchestration patterns)

### Side A
- **Source**: [docs-ghaw-audit-with-agents](source-notes/docs-ghaw-audit-with-agents.md)
- **Claim**: The `workflow_run:completed` trigger is "the standard event-chaining primitive for post-run analysis workflows," used to chain a downstream workflow (e.g. an audit consumer) off an upstream agent workflow.
- **Evidence**: Two of four first-party gh-aw workflow specs (PR comment poster, auto-issue filer) use `on: workflow_run: workflows: [...] types: [completed]`, referencing the upstream run via `${{ github.event.workflow_run.id }}`. Note that "standard" is the Miner's own assessment wording. The page only shows two example specs using the trigger and does not itself assert it is the standard or recommended pattern. The evidence is illustrative design documentation, not outcome data.
- **Confidence**: emerging (n=2 example specs from a single documentation page)

### Side B
- **Source**: [docs-ghaw-wizard](source-notes/docs-ghaw-wizard.md) (the issue cited `docs-ghaw-github-gh-aw-wizard.md`, which does not exist)
- **Claim**: `workflow_run` chaining is empirically high-risk: "workflow_run chaining has 3-12% success rate (e.g. issues+workflow_run: 12% across 130 runs, 15 workflows, 15 repos). Use pre-steps or schedule instead."
- **Evidence**: The wizard's bundled `patterns/manifest.json` (518 source repos, 819 workflows, dataset generated 2026-08-18) lists `issues+workflow_run` at 12% (n=130) and `issues+pull_request+workflow_run` at 3% (n=30). Caveats: the 130 runs come from only 15 workflows, so effective independent n is about 15. The combos are compound and do not isolate `workflow_run`. "Success" is undefined. Partly corroborated by `docs-ghaw-editors-reference` Claim 6 (sole-trigger `workflow_run` 13%, n=76, community Agentic Prompt Generator dataset, `[anecdotal]`), though both datasets share the same unknowns.
- **Confidence**: emerging (opaque method, undefined "success", small effective sample)

### Resolution

This contradiction sits between design documentation and empirical outcome data. The first-party audit-with-agents page uses `on: workflow_run: types: [completed]` in two of four example workflows to chain an audit consumer off an upstream agent run, and the triggers reference documents the trigger (non-empty `workflows:` required for security, `conclusion:` filtering). Two empirical datasets report low success for workflows that use it: the gh-aw wizard manifest (`issues+workflow_run` 12%, n=130 runs but only 15 workflows in 15 repos; `issues+pull_request+workflow_run` 3%) and the community Agentic Prompt Generator (sole-trigger `workflow_run` 13%, n=76). Both datasets leave "success" undefined, and the wizard figures are for compound trigger combinations, so they do not isolate the trigger.

As in C-004, the most plausible mediators are configuration complexity, compound triggers, and template-copied workflows. Further mediators are the undefined "success" (a consumer that no-ops by design, e.g. filtering on `conclusion:`, may count as a failure) and the fact that Side A describes intended architecture while Side B reports outcomes in the wild. Both datasets recommend pre-steps or `schedule`/`workflow_dispatch` as less fragile alternatives. The "standard primitive" framing is the Miner's inference, as the first-party page only shows the trigger in use. The guide should present `workflow_run:completed` as a documented option for post-run analysis with a reliability caveat, and should not call it the standard.

What would change this verdict: a disclosed "success" definition, or a breakdown isolating `workflow_run` consumers that follow the first-party audit pattern (stronger Side B), or outcome data for first-party-style audit consumers (stronger Side A).

### Citation in the guide

Ch02 (Harness Engineering / orchestration patterns) should present this as a `**Debated:**` block:
- Cite `docs-ghaw-triggers-reference` Claim 4 as `[settled]` for the existence and schema of `workflow_run:` (required `workflows:` list, `conclusion:` filter).
- Cite `docs-ghaw-audit-with-agents` Claim 2 as `[emerging]` for its use in two first-party audit-consumer specs. Do not use the phrase "the standard event-chaining primitive".
- Cite `docs-ghaw-wizard` Claim 5 as `[emerging]` and `docs-ghaw-editors-reference` Claim 6 as `[anecdotal]` for the 3-13% empirical success. State that the figures are for sole or compound-trigger workflows, that independent n is small, and that "success" is undefined.
- Offer `schedule`, `workflow_dispatch`, or pre-steps as the alternatives both datasets recommend. Do NOT tell readers to avoid `workflow_run` outright, and do NOT present it as settled, reliable guidance, until a source isolates the trigger or defines success.

## C-055: managed-settings.json `telemetry` key: does it support JetBrains IDEs?

- **Filed**: 2026-08-19 by steveash
- **Issue**: #2802
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: Ch02 §Harness Engineering (Enterprise Configuration / Observability)

### Side A
- **Source**: [docs-github-copilot-jetbrains-enterprise-managed-settings-aug2026](source-notes/docs-github-copilot-jetbrains-enterprise-managed-settings-aug2026.md)
- **Claim**: The `telemetry` key in enterprise `managed-settings.json` is supported for JetBrains IDEs, per the "Enterprise managed settings reference" page's Supported-keys table and the Aug 18, 2026 changelog's "Managed OpenTelemetry" section.
- **Evidence**: The note records the table's JetBrains cell for `telemetry` as Supported (Claim 6) and the changelog's statement that administrators can centrally configure OpenTelemetry for Copilot in JetBrains IDEs, with managed values taking precedence over developer settings (Claim 4).
- **Confidence**: settled (per the note; the note itself flags the conflict with the reference-page prose)

### Side B
- **Source**: [docs-github-copilot-jetbrains-enterprise-managed-settings-aug2026](source-notes/docs-github-copilot-jetbrains-enterprise-managed-settings-aug2026.md)
- **Claim**: The `telemetry` key's own prose description on the same reference page says "This property is supported for Copilot CLI and VS Code," omitting JetBrains.
- **Evidence**: A verbatim quote from the reference page, recorded in the note's Extraction Notes. The filer suspects it is a leftover from before JetBrains support existed. The corpus's 2026-07-31 snapshot (`docs-github-copilot-cli-remote-control-managed-devices.md`, issue #2353) shows a table with no JetBrains column and `telemetry` supported for CLI and VS Code only, which is consistent with the prose having been accurate at that time.
- **Confidence**: settled (as a direct quote); likely stale documentation rather than a considered restriction (unconfirmed)

### Resolution

The Assayer assessed this contradiction as `unresolved`, and the maintainer approved that verdict. The assessment was written when the cited source note was not yet in the corpus, so neither side could be verified. The note has since been merged (issue #2775), but the verdict was not revised. No independent evidence beyond the single reference page and changelog has been gathered to decide which statement reflects actual product behavior.

The most plausible reading is that the Supported-keys table and the Aug 18 changelog are current, and the "CLI and VS Code" prose sentence is stale. Time is the likely mediating variable: the table had no JetBrains column on 2026-07-31, and the prose sentence may predate the Aug 18 rollout. This is not confirmed, because the corpus has no later re-check of the live reference page.

What would change this: re-fetch the live "Enterprise managed settings reference" page (raw HTML for the table cells, plus the `telemetry` prose paragraph) and check whether the prose was reconciled. A direct test of a JetBrains client against a managed `telemetry` block would also settle it. Likely eventual verdict: `accepted-A` or `debated`. Related but distinct: #1737 covers the `permissions` nesting consistency in the same schema family.

### Citation in the guide

- Do not state flatly that the `telemetry` key does or does not support JetBrains IDEs in any chapter yet.
- If JetBrains OpenTelemetry governance is mentioned, cite the changelog's "Managed OpenTelemetry" claim (Claim 4 of the note) as the vendor's announced capability, and flag that the reference page's own prose for `telemetry` still names only Copilot CLI and VS Code. Expect a `**Debated:**` or resolved block once the live page is re-checked.
- Cite the 2026-07-31 table snapshot in `docs-github-copilot-cli-remote-control-managed-devices.md` only as historical context for when a JetBrains column appeared.

## C-056: Speculative decoding: custom traffic-specific draft training (Baseten) vs. custom EAGLE-3 matched-but-didn't-exceed built-in decoder (Thoughtworks/Nemotron)

- **Filed**: 2026-08-21 by Miner agent (during extraction of issue #2839, alongside `blog-latentspace-baseten-inference-engineering-masterclass.md` Claim 2)
- **Issue**: #2851
- **Resolved**: 2026-12-06
- **Verdict**: unresolved
- **Affected guide sections**: none yet (candidate: inference optimization / speculative decoding subsection, Ch04 or Ch07-08 per Prospector triage on #2839)

### Side A
- **Source**: [blog-latentspace-baseten-inference-engineering-masterclass](source-notes/blog-latentspace-baseten-inference-engineering-masterclass.md)
- **Claim**: Speculative decoding draft models are traffic-specific, so a customer with a narrow, predictable workload can train a dedicated draft model and get near-perfect draft-token acceptance — a benefit only available with a dedicated deployment, not a shared endpoint.
- **Evidence**: Direct practitioner explanation from Ali Taha (Baseten), who trains these speculators for customers. The "Harry Potter books" example is an illustrative hypothetical, not a measured benchmark, and it contrasts against a shared-endpoint speculator rather than a vendor-shipped built-in decoder.
- **Confidence**: settled (per that note's own grading, for the narrow mechanistic claim)

### Side B
- **Source**: [blog-thoughtworks-lujan-roush-nolan-nemotron-3-5-lightning-eval](source-notes/blog-thoughtworks-lujan-roush-nolan-nemotron-3-5-lightning-eval.md) (Claim 10)
- **Claim**: Thoughtworks trained a custom EAGLE-3 speculative-decoding draft head for their own post-trained Nemotron 3.5 Lightning checkpoint and found it matched but did not exceed the throughput of the model's built-in native multi-token-prediction speculative decoder.
- **Evidence**: A single-organization, dedicated-deployment comparison of a custom-trained EAGLE-3 draft head against the vendor-shipped built-in decoder. The assessment was written before this note existed in the corpus, so the claim was not checked against it at that time.
- **Confidence**: emerging (single practitioner test, one model, not independently reproduced)

### Resolution

The Assayer assessed this contradiction as `unresolved`, and the maintainer approved that verdict. The assessment was written when Side B's source note was not yet in the corpus (issue #2839 was still `mining-queued`), so Side B could not be verified. The note has since been merged, but the verdict was not revised.

Side A is verified: the claim and quote are accurately extracted, and the `settled` grade is defensible for what it actually asserts (a mechanistic explanation of why narrow traffic raises draft acceptance versus a generic or shared-endpoint speculator).

The two claims may not be in direct conflict, because they use different baselines. Side A contrasts a traffic-specific draft model with a generic or shared-endpoint speculator. Side B contrasts a custom EAGLE-3 head with the model vendor's own native, model-specific built-in decoder, which is likely a stronger baseline. A well-engineered built-in decoder may already capture most of the benefit Side A describes. A second open question is whether Thoughtworks' head was trained on narrow, homogeneous traffic in Side A's sense, or only for their domain-adapted checkpoint in general. The Assayer expected, as a prediction and not a verdict, that this would land on `debated` once both notes were reviewed.

What would change this: a re-assessment of the now-merged Side B note, checking decoder provenance and the homogeneity of the training traffic. Independent measurements of custom versus built-in drafts on models with weaker or no built-in speculators would also help.

### Citation in the guide

- Cite Side A only for its narrow claim: traffic-specific speculators trained for narrow, predictable workloads outperform generic, shared-endpoint speculators, at `[settled]`, citing `blog-latentspace-baseten-inference-engineering-masterclass` Claim 2.
- Do not generalize this into "custom draft training always beats built-in or vendor decoders"; that broader claim is the unresolved part of this contradiction.
- Side B (`blog-thoughtworks-lujan-roush-nolan-nemotron-3-5-lightning-eval`, Claim 10) may be cited only as `[emerging]` single-practitioner evidence, and only alongside a note that it tests a vendor built-in decoder baseline. Expect a `**Debated:**` or resolved block after re-assessment.

## C-057: Scheduled-skill sends: pre-send human approval required (Bryant/Albert) vs. unattended send once calibrated (Ward)

- **Filed**: 2026-08-25 by Miner agent (during extraction of issue #2934)
- **Issue**: #2952
- **Resolved**: 2026-12-07
- **Verdict**: debated
- **Affected guide sections**: Ch02 §Harness Engineering (staged autonomy), Ch05 §Team Adoption (GTM/sales automation playbook)

### Side A
- **Source**: [blog-anthropic-bryant-cowork-sales](source-notes/blog-anthropic-bryant-cowork-sales.md) (Claim 9) and [blog-anthropic-albert-cowork-bd-scale](source-notes/blog-anthropic-albert-cowork-bd-scale.md) (Claim 9)
- **Claim**: For scheduled Cowork/Claude Code skills whose output reaches other people (leadership reports, outbound sales/prospect emails), keeping a human approval gate before anything ships is the recommended, generalizable deployment posture.
- **Evidence**: Travis Bryant (Anthropic Mid-Market GTM lead): "the human-in-the-loop pattern is built in so Claude proposes and I approve before anything ships." John Albert (Anthropic BDR), as one of four closing prescriptive team-advice items: "Keep a person on every send. Claude can generate drafts, but we still read, edit, and send them."
- **Confidence**: anecdotal (two independent named Anthropic GTM/BD practitioners, each stating it as team practice and generalizable advice)

### Side B
- **Source**: [blog-anthropic-ward-field-marketer-sales-digest](source-notes/blog-anthropic-ward-field-marketer-sales-digest.md) (Claim 12; blog: "How an Anthropic field marketer uses Claude Code to send weekly personalized updates to every sales rep," Adam Ward, Anthropic marketing)
- **Claim**: A scheduled skill sending personalized, recurring messages to a large internal recipient group can graduate to fully unattended sending, with no pre-send approval gate, once its content rules are calibrated from feedback, with post-hoc archival review as the compensating control.
- **Evidence**: Ward, on his weekly per-AE Slack digest: "I still read what goes out, though the system no longer waits for my approval. When I went on holiday a few weeks ago, the Monday send went off on its own, without a hitch." Each run is archived in full for after-the-fact audit.
- **Confidence**: anecdotal (single named practitioner describing his own production workflow)

### Resolution

Both postures are credible and are not actually opposed once conditioned on workflow shape. The corpus's own `blog-anthropic-cowork-deploy-guide.md` Claim 10 already documents supervised-to-unsupervised graduation, once validation confirms accuracy, as the standard Level 2→3 maturity move. Ward's account is therefore an application of an already-endorsed corpus pattern, not an outlier. The likely conditioning variables are (1) audience, blast radius and reversibility of an error, and (2) accumulated calibration.

On the first, Ward's digest reaches internal AEs at his own company over Slack, a lower-stakes, easily-corrected channel. Albert's sends go to external prospects, and Bryant's report goes to a small, high-scrutiny leadership audience. On the second, Ward explicitly built and iterated content rules from a pilot group before removing the gate, while neither Bryant nor Albert describes having gone through (or declined) an equivalent graduation process. None of the three sources states either variable explicitly, so the guide should not silently resolve this into a single rule.

The Assayer's assessment was written before the Side B source note was filed, so its quotes could not be checked against the live article at that time. The note has since been merged (Claim 12). This verdict should be revisited if a re-check shows the article names the conditioning variable explicitly, which could move it toward `accepted-B` with caveats.

### Citation in the guide

Ch02 §Harness Engineering (staged autonomy) and Ch05 §Team Adoption should present this as a `**Debated:**` block:
- Cite `blog-anthropic-bryant-cowork-sales` Claim 9 and `blog-anthropic-albert-cowork-bd-scale` Claim 9 as `[anecdotal]` for the recommended approval-gate posture on scheduled sends reaching other people.
- Cite `blog-anthropic-ward-field-marketer-sales-digest` Claim 12 as `[anecdotal]` for the graduated-to-unattended posture, explicitly flagged as describing an internal, low-blast-radius recurring digest rather than external or customer-facing sends.
- Cite `blog-anthropic-cowork-deploy-guide.md` Claim 10 as the corpus's existing precedent that supervised→unsupervised graduation is a legitimate Level 2→3 move once validated, framing Ward's account as consistent with, not contrary to, the guide's own maturity model.
- State the conditioning variables explicitly rather than prescribing a single rule: audience/blast radius (internal digest vs. external or leadership-facing send) and accumulated calibration (whether the skill has been through an explicit test-and-adjust graduation process, per `blog-anthropic-bryant-cowork-sales` Claim 5's define→test→adjust→scale methodology) should both inform whether a team keeps or removes a pre-send approval gate.
- Do not cite either posture as `[settled]` guidance for all scheduled, other-people-facing sends.

## C-058: Issue Monster dispatch model: strict one-at-a-time serialization vs. batched (up to 3) topic-separated assignment

- **Filed**: 2026-08-26 by Miner agent (during extraction of issue #2965)
- **Issue**: #2979
- **Resolved**: 2026-12-07
- **Verdict**: superseded
- **Affected guide sections**: Ch02 §Harness Engineering (multi-agent/task-dispatcher design patterns), Ch04 §Operations / Agentic Operations (scheduled triage/dispatch agent taxonomy)

### Side A
- **Source**: [blog-ghaw-issue-pr-mgmt](source-notes/blog-ghaw-issue-pr-mgmt.md) (Claim 2)
- **Claim**: Issue Monster assigns issues to the Copilot coding agent one at a time, an explicit design choice to prevent "the chaos of parallel work on the same codebase."
- **Evidence**: First-person blog post by the gh-aw workflow authors, published 2026-01-13.
- **Confidence**: anecdotal

### Side B
- **Source**: [blog-ghaw-agent-of-the-day-2026-08-25](source-notes/blog-ghaw-agent-of-the-day-2026-08-25.md) (issue #2965 source note, merged after this contradiction was filed); independently confirmed by the Assayer against the live production workflow source
- **Claim**: Issue Monster assigns up to three issues per run, gated by an explicit "topic separation" requirement (issues must be in unrelated areas of the codebase) rather than strict single-item serialization.
- **Evidence**: Live fetch of `raw.githubusercontent.com/github/gh-aw/main/.github/workflows/issue-monster.md` during assessment, confirming `safe-outputs.assign-to-agent.max: 3`, `target: "*"`, and a full "Topic Separation Required" section. Corroborated by `github/gh-aw` commit `1a1d40b7` (PR #5434, merged 2025-12-03), the exact change that moved the workflow from `max: 1` / "Don't batch" to `max: 3` / topic-separated dispatch.
- **Confidence**: settled

### Resolution

Both sides describe the same production workflow, and the contradiction is real: a guide citing Side A's "serializes to prevent chaos" claim would misdescribe Issue Monster's dispatch model for any date from December 2025 onward. The commit history for `.github/workflows/issue-monster.md` in `github/gh-aw` shows the batched, topic-separated model was introduced by PR #5434 on **2025-12-03**, six weeks *before* Side A's blog post was published on 2026-01-13. Side A's "one at a time" characterization was therefore already stale at publication rather than a later-superseded accurate description. The plausible explanation is that the workflow's own `description:` frontmatter field (which still reads "assigns issues to Copilot coding agent one at a time") was never updated when the mission prompt and `safe-outputs` config changed, and the blog authors' phrasing tracked that stale summary line rather than the operative implementation.

For guide purposes this resolves as `superseded`: Side B's evidence, verified against the live version-controlled source with the originating commit identified, is authoritative and current. Side A is retained in the corpus as a documented historical claim (per the Editorial Constitution's anti-suppression tenet) but must not be cited as an accurate description of Issue Monster's dispatch model for any period after 2025-12-03, including the period its own publication date would suggest.

Procedural note: the Side B source note was not yet merged when the Assayer assessed this contradiction; the verdict does not depend on it and rests on direct verification of the live workflow source and its commit history. The note has since been merged and its claims (max: 3, topic separation) should be kept consistent with this entry.

### Citation in the guide

Ch02 §Harness Engineering and Ch04 §Operations should describe Issue Monster's dispatch model as **batched, topic-partitioned concurrent assignment (up to 3 issues per run)**:
- Cite the live `github/gh-aw` `issue-monster.md` workflow source as `[settled]` (first-party, version-controlled, directly verified), with PR #5434 (2025-12-03) as the origin of this design. `blog-ghaw-agent-of-the-day-2026-08-25` may be cited alongside it as corroborating evidence for current behavior.
- Do not cite `blog-ghaw-issue-pr-mgmt` Claim 2's "one at a time" framing as accurate for any date after 2025-12-03. If the guide discusses the history of Issue Monster's design, Side A may be cited as `[anecdotal]` historical context, explicitly flagged as inaccurate relative to the workflow's actual behavior even at its own publication date (most plausibly due to the stale `description:` metadata field).
- Ch02's "serialize vs. parallelize dispatch" discussion should anchor Issue Monster as the "topic-partitioned concurrent batch" pattern: up to N independent units of work dispatched together, with N bounded by a Safe Outputs `max` override and independence enforced by an LLM-judged partitioning rule rather than a queue-level lock. Contrast it with the `assignees: copilot` sub-issue fan-out pattern (`docs-ghaw-issueops.md` Claim 7) as a structurally different concurrent-dispatch mechanism.
- Do not cite `docs-ghaw-assign-to-copilot.md` Claim 5 (`max` defaults to 1) as implying Issue Monster uses the default; the live workflow overrides `max` to 3. Call this out as a concrete example of when to deviate from the conservative default: only when a compensating safety mechanism (here, LLM-enforced topic separation) is designed in.

## C-059: Weekday-cron scheduling syntax: raw cron only (May) vs. natural-language "friendly format" (August)

- **Filed**: 2026-08-29 by Miner agent (during extraction of issue #2996)
- **Issue**: #3043
- **Resolved**: 2026-12-07
- **Verdict**: accepted-B
- **Affected guide sections**: Ch02 §Harness Engineering (DailyOps scheduling pattern, cron configuration guidance)

### Side A
- **Source**: [docs-ghaw-dailyops](source-notes/docs-ghaw-dailyops.md) (Claim 2)
- **Claim**: The weekday-only cron schedule `0 2 * * 1-5` is "the standard DailyOps scheduling convention" and there is explicitly "no short syntax available" for weekday-only schedules; practitioners must hand-write raw cron expressions.
- **Evidence**: First-party gh-aw documentation page (DailyOps pattern reference), quoting annotated YAML: `cron: "0 2 * * 1-5"  # Weekdays only (no short syntax available)`.
- **Confidence**: settled (extracted 2026-05-01). Defensible for "this is what the page shows", but not for the implicit negative claim that no friendly alternative exists.

### Side B
- **Source**: [blog-ghaw-agent-of-the-day-2026-08-26](source-notes/blog-ghaw-agent-of-the-day-2026-08-26.md); independently corroborated by [docs-ghaw-agentic-ops](source-notes/docs-ghaw-agentic-ops.md)
- **Claim**: gh-aw supports a natural-language "friendly format" for weekday-only schedules. The CLI Consistency Checker workflow uses `cron: "daily around 13:00 on weekdays"`, which the compiler resolves to a real cron expression with scattering (`5 13 * * 1-5`).
- **Evidence**: Live workflow source and compiled lock file for `cli-consistency-checker` (fetched 2026-08-29). Corroborated by `docs-ghaw-agentic-ops.md` (extracted 2026-05-07), which quotes production frontmatter from `githubnext/agentic-ops` using `cron: "daily around 12:00 on weekdays"` and `cron: "daily around 14:00 on weekdays"`.
- **Confidence**: settled for the artifact itself (verbatim production YAML); the Assayer could not re-fetch the August URLs directly.

### Resolution

Both sides accurately quote their sources, but Side A's "no short syntax available for weekday-only schedules" claim is contradicted by evidence contemporaneous with its own extraction, not by later-added evidence as the filer hypothesized. `docs-ghaw-agentic-ops.md` (extracted 2026-05-07, six days after Side A) quotes verbatim production frontmatter from `githubnext/agentic-ops` using the friendly `"daily around HH:MM on weekdays"` form, the same pattern Side B shows in an unrelated repo roughly four months later. This rules out a clean temporal-supersession story (contrast with C-008): the capability appears to have existed continuously since at least May 2026.

Two other merged notes (`docs-ghaw-fuzzy-schedule-specification.md`, `docs-ghaw-triggers-reference.md`, both late May 2026) deny that the fuzzy grammar supports a "weekdays" modifier, and the former flags its ABNF grammar as extracted from a processed WebFetch summary rather than verbatim spec text. Weighing two independent, dated, verbatim production-YAML observations against documentation pages that may not have kept pace with compiler behavior, the guide treats the friendly weekday-only syntax as real and working, and treats GitHub's DailyOps page and the fuzzy-schedule grammar reference as incomplete on this point. This is a documentation-completeness gap, not a chronological capability gap.

The verdict remains open to revisiting toward `debated` or `unresolved` if: (1) the `cli-consistency-checker.lock.yml` compiled output is re-fetched and does not match the transcription; (2) the agentic-ops workflows turn out never to have passed `gh aw compile`; or (3) an official gh-aw changelog shows "on weekdays" was an implementation quirk rather than an intended feature. A future Miner/Assayer pass should also re-fetch the live fuzzy-schedule spec to check whether its grammar includes a weekday selector.

### Citation in the guide

Ch02 §Harness Engineering (DailyOps scheduling pattern, cron configuration guidance) should state that `cron: "daily around HH:MM on weekdays"` is a working friendly-format alternative to raw `cron: "0 H * * 1-5"` for weekday-only DailyOps schedules:
- Cite `docs-ghaw-agentic-ops.md` (production example) as the primary corpus evidence, `[settled]` for the artifact itself, with `blog-ghaw-agent-of-the-day-2026-08-26` as `[emerging]` corroboration showing the compiled lock-file output.
- Retain `docs-ghaw-dailyops.md`'s raw-cron `0 2 * * 1-5` as a documented, still-valid fallback, but drop or caveat its "no short syntax available" framing; cite it only as historical, possibly incomplete documentation, not as a statement of current platform capability.
- Flag `docs-ghaw-fuzzy-schedule-specification.md`'s ABNF grammar (Claim 1) as needing re-verification before citing it as an exhaustive list of supported fuzzy-schedule forms, since it omits `on weekdays`, which has production usage predating its extraction.
- Do not cite the weekday-only fuzzy syntax as `[settled]` platform-wide until its live-URL evidence has been independently re-verified.

## C-060: CI Failure Doctor engine: Claude (catalog, current) vs. Copilot/gpt-5.1-codex-mini (live-generated issue, Feb 2026)

- **Filed**: 2026-08-29 by steveash
- **Issue**: #3082
- **Resolved**: 2026-12-07
- **Verdict**: superseded
- **Affected guide sections**: Ch04 §Multi-Agent Orchestration (engine-assignment / complexity-routing heuristic) — not yet cited in the current guide draft (`guide/04-context-engineering.md` did not reference this heuristic at the time of the assessment); note for whichever chapter ultimately covers engine-assignment routing

### Side A
- **Source**: [docs-ghaw-agent-factory-status](source-notes/docs-ghaw-agent-factory-status.md) (Claim 2)
- **Claim**: "CI Failure Doctor" runs on the Claude engine, per the factory's workflow-to-engine catalog (extracted 2026-04-21).
- **Evidence**: First-party GitHub Next catalog table listing CI Failure Doctor under the Claude column.
- **Confidence**: emerging

### Side B
- **Source**: cited in the issue as source-notes/docs-ghaw-gallery-ci-failure-investigation.md (this note does not exist in the corpus as of this resolution; see Resolution). The underlying artifact is github/gh-aw#14295.
- **Claim**: A production CI Failure Doctor run (github/gh-aw#14295, created 2026-02-07) executed on Copilot with model `gpt-5.1-codex-mini`.
- **Evidence**: Machine-generated provenance footer on issue #14295, independently re-verified by the Assayer via `gh issue view 14295 --repo github/gh-aw`.
- **Confidence**: settled (for the 2026-02-07 point-in-time fact only)

### Resolution

Both claims are accurate for their respective points in time; this is not a genuine disagreement but an artifact of observing the same workflow at different points on its engine-assignment timeline. Inspection of the commit history of `github/gh-aw/.github/workflows/ci-doctor.md` shows CI Failure Doctor ran on Copilot/gpt-5.1-codex-mini from at least mid-January 2026 through issue #14295 (2026-02-07), was switched to `engine: codex` on 2026-03-26 (commit 4cf9de0e), and was switched again to `engine: claude` by 2026-04-06 (verified via commit diff between 320bcb95 and 17f01e1a), two weeks before the agent-factory-status catalog snapshot (Side A, extracted 2026-04-21). The Claude assignment held through the most recent commit touching the file (2026-08-22) and was re-confirmed live on 2026-08-29. Side A reflects the current, several-months-stable state; Side B reflects a since-superseded assignment from a roughly seven-week window in Jan–Feb 2026. The filer's alternate hypothesis (per-run engine selection) is not supported.

Separately: the Side B source note cited in the issue (`docs-ghaw-gallery-ci-failure-investigation.md`) does not exist anywhere in `source-notes/`. The underlying artifact (issue #14295's footer) is real and was independently verified directly against GitHub, so the resolution stands, but the missing note is a filing defect: either a real source note for the issue #14295 artifact and the engine-migration commit history should be written and merged, or the reference to the nonexistent path should be struck.

The guide should not cite either engine assignment as permanent. The underlying pattern (engines get reassigned on this platform, sometimes more than once within months) is itself worth noting alongside the current Claude assignment. Revisit this verdict if the live `ci-doctor.md` engine flips away from Claude again.

### Citation in the guide

Cite `docs-ghaw-agent-factory-status.md` Claim 2 as `[emerging]` for CI Failure Doctor's *current* engine (Claude), explicitly dated to the 2026-04-21 catalog extraction and re-confirmed live as of 2026-08-29. Do not cite the Copilot/gpt-5.1-codex-mini assignment as current fact, and do not use the issue #14295 data point as a counter-example to the Claude-for-investigation heuristic. If the guide wants to use CI Failure Doctor as a worked example of engine reassignment over time (Copilot → Codex → Claude across Jan–Apr 2026), that pattern may be cited as `[anecdotal]` evidence that engine assignments on this platform are not fixed at workflow-creation time, but only once a proper source note exists for the underlying GitHub issue and commit-history evidence; until then, do not attribute this timeline to a named corpus source note.

## C-061: Code Simplifier: flagship gallery example vs. named anti-pattern in wizard data

- **Filed**: 2026-08-29 by Miner agent (during extraction of issue #3032)
- **Issue**: #3084
- **Resolved**: 2026-12-07
- **Verdict**: debated
- **Affected guide sections**: Ch02 §Harness Engineering (code-authoring agent prompts), Ch03 §Safety and Verification (worked examples the guide endorses)

### Side A
- **Source**: [docs-ghaw-gallery-code-improvement](source-notes/docs-ghaw-gallery-code-improvement.md)
- **Claim**: The "Code Simplifier" daily-schedule workflow is GitHub Agentic Workflows' official worked example for automated, behavior-preserving code improvement, combining draft-PR-only output, a mandatory formatter/tests/linter/build validation gate, and explicit anti-over-simplification prompt guardrails, with no success-rate caveat on the gallery page or its linked source workflow.
- **Evidence**: First-party gh-aw Gallery documentation plus the full linked source workflow (`githubnext/agentics/workflows/code-simplifier.md`), both from GitHub Next.
- **Confidence**: emerging (individual descriptive claims are settled; overall confidence is capped at emerging by this contradiction)

### Side B
- **Source**: [docs-ghaw-wizard](source-notes/docs-ghaw-wizard.md)
- **Claim**: The gh-aw Workflow Generator Wizard's own empirical corpus (518 repos / 819 workflows) measures the "code-improvement" archetype at a 0.37 success rate (n=76) and names `code-simplifier` by filename in that archetype's anti-pattern list, alongside `ci-doctor`, `autofix-ci`, and `pr-fix`.
- **Evidence**: Verbatim JSON from `patterns/archetypes/code-improvement.json` and `patterns/manifest.json` (`githubnext/gh-aw-wizard`, MIT-licensed, same organization as the gallery page).
- **Confidence**: emerging (methodology and corpus-selection undisclosed)

### Resolution

Both sides are credible, first-party GitHub Next material bearing on the same workflow, but they measure different populations. Side B's 0.37/n=76 figure is an aggregate across the entire `code-improvement` archetype — which bundles `ci-doctor`, `autofix-ci`, `pr-fix`, and `code-simplifier`-named workflows together — and the note itself flags that individual named anti-pattern attributions in the wizard's data can be as thin as a single observed repo. Nothing in the corpus isolates what fraction of the 76-workflow sample specifically ran `code-simplifier`-derived workflows, or how those instances were configured.

A third corpus source not cited by either side, [blog-ghaw-agent-of-the-day-2026-08-21](source-notes/blog-ghaw-agent-of-the-day-2026-08-21.md) ("The Tidy-Upper"), documents the platform team's own fully-configured Code Simplifier instance running daily against `github/gh-aw` itself: run #268, two consecutive days of successfully shipped PRs, and zero errors across its last three runs. This is real, primary evidence that a fully-configured instance of the exact pattern (validation gate, draft-only, risk-to-value restraint, the additional safety fields documented in Side A's Claim 6 — PR expiry, protected-files fallback-to-issue, dedup skip-if-match, a restricted network allowlist) performs reliably in production.

The most plausible reconciliation is population heterogeneity, not a factual error on either side: the wizard's own data (Claim 10) shows ~32% of real-world gh-aw workflows are unmodified template clones, and clones underperform customized workflows. A naive clone of the gallery page's thin, three-field YAML snippet — missing the expiry, protected-files fallback, and prompt-level over-simplification guardrails that live only in the linked source workflow — is a plausible candidate for the low-success population Side B's anti-pattern list is picking up, while the fully-configured reference implementation (Side A, corroborated in production by the Tidy-Upper post) is a different, better-outcome-track-record artifact sharing the same name. Neither source disentangles this on its own, and the corpus lacks the per-repo configuration detail to confirm it definitively — so this remains debated rather than a clean win for either side. Caveat: `github/gh-aw` is the platform team's own repo, so the dogfooding evidence carries its own survivorship bias.

### Citation in the guide

Ch03 §Safety and Verification should present this as a `**Debated:**` block:
- Cite `docs-ghaw-gallery-code-improvement.md` Claims 1–3, 6–8 as `[settled]` for what the reference implementation's actual configuration is (validation gate, draft-only, PR expiry, protected-files fallback, anti-over-simplification prompt rules) — and always cite the *linked source workflow's* fuller configuration (Claim 6), not just the gallery page's thin three-field snippet, since the safety-relevant fields live only in the former.
- Cite `docs-ghaw-wizard.md` Claims 3–4 as `[emerging]` for the archetype-wide 0.37/n=76 success rate and the `code-simplifier` anti-pattern naming, explicitly noting the aggregate blends multiple distinct workflow types and that the methodology is undisclosed.
- Cite `blog-ghaw-agent-of-the-day-2026-08-21.md` Claims 1, 3, 7–9 as `[emerging]` corroborating evidence that a fully-configured instance of this pattern has a clean operational track record in production (run #268, consecutive shipped PRs, zero errors).
- State the conditioning variable explicitly: recommend the fully-configured reference implementation (with expiry, protected-files fallback, and prompt guardrails intact) rather than a bare clone of the gallery snippet, and flag that thin/uncustomized clones of this pattern are empirically associated with lower success in the wild.
- Do NOT cite the Code Simplifier pattern as an unqualified, caveat-free recommended example (Side A's original framing) or as a settled anti-pattern to avoid entirely (a literal reading of Side B) — both overstate what the corpus currently supports.

## C-062: `add-labels` allowlist field name: `allowed:` vs `allowed-labels:`

- **Filed**: 2026-08-30 by Miner agent (during extraction of issue #3066)
- **Issue**: #3089
- **Resolved**: 2026-12-07
- **Verdict**: unresolved
- **Affected guide sections**: Ch02 §Harness Engineering (Safe Outputs / `add-labels` configuration reference)

### Side A
- **Source**: [docs-ghaw-issueops](source-notes/docs-ghaw-issueops.md)
- **Claim**: The `add-labels` safe output's allowlist field is named `allowed:`, shown in a verbatim YAML sample: `add-labels: { allowed: [bug, needs-info, enhancement, question, documentation], max: 2 }`.
- **Evidence**: Verbatim YAML from the gh-aw IssueOps patterns page, independently corroborated by [docs-ghaw-examples-ai-issue-triage](source-notes/docs-ghaw-examples-ai-issue-triage.md) (Claim 4, 8-value list, `max: 4`) and [docs-ghaw-labelops](source-notes/docs-ghaw-labelops.md) (Claim 9, `safe-outputs.add-labels.allowed`). All three are first-party gh-aw docs describing single-repo configurations (no `target-repo`).
- **Confidence**: settled

### Side B
- **Source**: [docs-ghaw-gallery-triage-from-side-repo](source-notes/docs-ghaw-gallery-triage-from-side-repo.md)
- **Claim**: In a cross-repo `add-labels` configuration (paired with `target-repo`), the allowlist field is named `allowed-labels:`, not `allowed:`, shown identically in two YAML samples (scheduled `triage.md` and on-demand `triage-on-demand.md`) on the same gallery page.
- **Evidence**: Two verbatim, internally consistent YAML samples extracted from the gh-aw gallery "Triage from Side Repo" page (Claim 4 of the source note); the page's own "Learn More" link label also reads "Labels, comments, and allowed-labels". All from a single page, so n=1 independent source.
- **Confidence**: settled (verbatim, appears twice, same page)

### Resolution

This contradiction cannot be resolved from the corpus as it stands. Three independent, settled, first-party gh-aw pages show `add-labels: allowed:`, but all three describe single-repo configurations and none tests the cross-repo case that Side B covers. Side B shows `allowed-labels:` consistently within one page, but that is a single source.

A genuine mediating variable is plausible: cross-repo `add-labels` (with `target-repo`) might use a different field name than single-repo `add-labels`. However, [docs-ghaw-multi-repo-ops](source-notes/docs-ghaw-multi-repo-ops.md) Claim 1, a fourth official page not cited by either side, states that adding `target-repo` does not change a safe output's API surface ("the API surface doesn't change, only the target"). Its support matrix lists `add-labels` as `target-repo`-compatible with no field-name footnote. That weighs against the mediating-variable explanation without being dispositive. Other open explanations are a documentation typo on one page or documentation drift, since neither page carries a publication date.

Textual corpus analysis cannot distinguish these. Documentation pages can contain typos that look identical to a genuine schema variant. Resolution needs verification against the live gh-aw JSON schema or `gh aw compile --validate` for both YAML shapes. Note: the Assayer's assessment stated that Side B's source note had not been merged; the note now exists in `source-notes/`, but the live-schema check is still outstanding. If the schema confirms `allowed-labels:` is required for cross-repo, move to `debated` (or `accepted-B` for the cross-repo case, with `accepted-A` retained for single-repo). If `allowed:` works in both cases, resolve as `accepted-A` with a documentation-typo note or `superseded`.

### Citation in the guide

- Do NOT cite either `allowed:` or `allowed-labels:` as the correct field name for cross-repo `add-labels` configurations in the guide until this is resolved.
- For single-repo `add-labels`, continue to cite `allowed:` as `[settled]` per `docs-ghaw-issueops.md`, `docs-ghaw-examples-ai-issue-triage.md`, and `docs-ghaw-labelops.md`; this contradiction does not affect that portion.
- For any Ch02 guidance on cross-repo `add-labels` (`target-repo` plus label allowlisting), add an explicit caveat: "the allowlist field name for cross-repo `add-labels` configurations is unverified in this corpus as of this writing; confirm against the live gh-aw JSON schema (`gh aw compile --validate`) or current gh-aw documentation before shipping a workflow that relies on it."
- Re-open this assessment once a live-schema or compiler-validation source for `add-labels` under `target-repo` is available.

## C-063: gh-aw Metrics Collector: Discussions output vs. silent repo-memory-only collector

- **Filed**: 2026-08-30 by Miner agent (during extraction of issue #3061)
- **Issue**: #3094
- **Resolved**: 2026-12-07
- **Verdict**: debated
- **Affected guide sections**: Ch04 (multi-agent orchestration / observability patterns) — not yet cited; `blog-ghaw-agent-observability` is flagged for Ch04 citation with the disputed claim

### Side A
- **Source**: [blog-ghaw-agent-observability](source-notes/blog-ghaw-agent-observability.md)
- **Claim**: The Metrics Collector agent itself produces 41 daily Discussion posts as its output (e.g., Discussion #6986, "daily code metrics report"), making it a human-visible reporting agent.
- **Evidence**: Direct quote from the gh-aw blog post "Meet the Workflows: Metrics & Analytics" (2026-01-13): "The Metrics Collector has created 41 daily metrics discussions tracking performance across the agent ecosystem - for example, #6986 with the daily code metrics report." Reproduced in the note's production-metrics block and Concrete Artifacts. The post is a narrative claim and does not show the workflow's configuration.
- **Confidence**: emerging (first-party blog post, self-reported production numbers)

### Side B
- **Source**: [docs-ghaw-gallery-metrics-analytics](source-notes/docs-ghaw-gallery-metrics-analytics.md)
- **Claim**: The Metrics Collector workflow file at the `v0.45.5` tag, which the Side A post links for installation, is a read-only, repo-memory-only data collector. Per the issue, it has no `safe-outputs:` field, has `discussions: read` (not write), and says "DO NOT create issues, PRs, or comments - this is a data collection agent only." The gallery teaching variant likewise uses `safe-outputs: noop:` only. The `discussions_created` field in its JSON schema counts discussions created by other workflows.
- **Evidence**: Verbatim first-party workflow source (`github/gh-aw` at `v0.45.5`) and the gallery page's YAML. The note itself records the permissions difference (`discussions: read`), schema differences and the gallery variant's `noop`-only configuration. The "no `safe-outputs:`" and body-text details come from the issue's raw-file fetch and were not independently re-verified in the note.
- **Confidence**: settled for the file contents at that tag; the inference that the blog's 41 discussions cannot come from this workflow is not established

### Resolution

The January 2026 "Meet the Workflows: Metrics & Analytics" post attributes 41 daily Discussions (e.g. #6986) to the Metrics Collector. The `v0.45.5` collector file that the same post tells readers to install is a read-only, repo-memory-only data collector, and the gallery teaching variant is likewise `noop`-only. Both statements are first-party, and each is credible about its own object. The corpus cannot establish whether they describe the same workflow version. Plausible explanations are tag drift (the pin may postdate the January run, so the file does not show what ran then), a distinct internal production variant, loose attribution of another observatory agent's output (e.g. Agent Performance Analyzer or Workflow Health Manager), or a separate publishing step. None can be confirmed or ruled out from the corpus.

Treat the Discussions-output claim as unverified for the installable workflow. The silent-collector behavior is settled only for the `v0.45.5` file and the gallery variant. `superseded` is unavailable because no source establishes which version produced the discussions (cf. C-008). Reopen if `github/gh-aw` Discussions or workflow history identifies the author and generating workflow of #6986 (would give `accepted-A` or `accepted-B`), or if a changelog shows the collector's safe-outputs were removed after January 2026 (would give `superseded`).

### Citation in the guide

- Ch04 (observability patterns) may cite `blog-ghaw-agent-observability` for the layered observatory architecture and for the Portfolio Analyst and Audit Workflows numbers. Cite the Metrics Collector's 41 discussions only as "reported by the post [emerging]", and do not present it as a property of the installable workflow.
- Describe the installable Metrics Collector (v0.45.5) and the gallery variant as read-only, repo-memory-only collectors, citing `docs-ghaw-gallery-metrics-analytics` `[settled]` for the file contents. Confirm any "no safe-outputs" wording against the raw file before it goes into the guide.
- Do NOT cite Metrics Collector as an example of an agent that reports to humans via Discussions; use Audit Workflows for that role. Equally, do not state that the production collector never posts Discussions.
- Add a one-line note on `blog-ghaw-agent-observability` and `docs-ghaw-gallery-metrics-analytics` linking to this contradiction, noting that the blog's v0.45.5 pin may postdate its publication date.

## C-064: Playwright CLI command syntax: verb-only (`goto`) vs. MCP-style prefixed (`browser_navigate`)

- **Filed**: 2026-09-01 by Miner agent (during extraction of issue #3142)
- **Issue**: #3147
- **Resolved**: 2026-12-07
- **Verdict**: accepted-A
- **Affected guide sections**: Ch02 §Harness Engineering (tool integration patterns / Playwright CLI usage examples)

### Side A
- **Source**: [blog-ghaw-playwright-cli-only](source-notes/blog-ghaw-playwright-cli-only.md) (reference page https://github.github.com/gh-aw/reference/playwright/, "Configuration" and "Migrate from Playwright MCP" sections)
- **Claim**: `playwright-cli` uses short verbs with no `browser_` prefix (`goto`, `snapshot`, `screenshot --filename`, `click <ref>`, `eval`, `run-code`). The migration table maps old MCP tool name `browser_navigate` to new command `playwright-cli goto <url>` and instructs removing MCP-specific tool names from prompts and engine allowlists.
- **Evidence**: Verbatim five-row migration table plus a verbatim "Configuration" code example, both from the page's normative command-reference content.
- **Confidence**: settled (as a statement of the vendor's declared current syntax; not independently verified against `--help` output)

### Side B
- **Source**: [blog-ghaw-playwright-cli-only](source-notes/blog-ghaw-playwright-cli-only.md) (same page, "Common Use Cases" section: Accessibility Testing, Visual Regression Testing, End-to-End Testing worked examples)
- **Claim**: `playwright-cli` retains MCP-style `browser_`-prefixed subcommands (`browser_navigate --url`, `browser_snapshot`, `browser_resize --width --height`, `browser_take_screenshot --filename --full-page`).
- **Evidence**: Three verbatim worked-example code blocks on the same page.
- **Confidence**: anecdotal — downgraded from the filer's proposed "settled". These are illustrative examples, not the document's command reference, and they reuse literally the old MCP tool names the same page's migration table lists for removal.

### Resolution

This is a same-document internal inconsistency, not a conflict between two independent sources. The page's dedicated migration table and Configuration section are structurally the higher-authority content: their entire purpose is to declare current command syntax, and they explicitly name `browser_navigate` as the *old* name being retired. The "Common Use Cases" worked examples use exactly the deprecated MCP tool-name strings and most plausibly represent stale content not revised when the CLI-only migration shipped, a common documentation drift pattern, especially for a page published the same day as the underlying architecture change.

This reading is independently corroborated by `docs-ghaw-troubleshooting-common-issues.md` Claim 6, mined before this migration existed, which documents `mcp__playwright__browser_navigate()` as gh-aw's established Playwright MCP-era tool-call pattern. That confirms `browser_navigate` was the old naming convention Side A describes, with no evidence in the corpus that it survives as valid CLI syntax post-migration.

Residual-uncertainty caveat: the verdict was not verified against `@playwright/cli`'s actual `--help` output or source. If a future source note extracted directly from the CLI's help/source shows `browser_navigate`-style names are still accepted (e.g., as backward-compatible aliases), revisit this entry and note that both forms work, with `goto`-style as canonical.

### Citation in the guide

- Ch02 §Harness Engineering's Playwright CLI usage examples should use the verb-only syntax (`playwright-cli goto <url>`, `playwright-cli snapshot`, `playwright-cli screenshot --filename <path>`, `playwright-cli click <ref>`, `playwright-cli eval "..."`), cited to `blog-ghaw-playwright-cli-only` as `[emerging]`, not `[settled]`, given the unverified aliasing doubt and that this is a same-day, first-cycle migration announcement.
- Do NOT cite or present the `browser_`-prefixed "Common Use Cases" forms as valid current `playwright-cli` syntax. If the guide references that section of the source at all, flag it explicitly as an apparent documentation inconsistency (stale examples), not as an alternate accepted syntax.
- Cross-reference `docs-ghaw-tools-reference.md` Claim 10 (Playwright MCP `version:` pinning) and `docs-ghaw-troubleshooting-common-issues.md` Claims 5–6 (Playwright MCP troubleshooting, `mcp__playwright__browser_navigate()` pattern) as the corpus's prior MCP-era baseline that this migration supersedes.
- Revisit this guidance if a future source note verifies `@playwright/cli`'s actual accepted subcommand surface directly.

## C-065: Auto Mode deny-and-continue: graceful safe-alternative reattempt vs. blocking of compromise-cleanup commands

- **Filed**: 2026-09-02 by Miner agent (during extraction of issue #3154)
- **Issue**: #3167
- **Resolved**: 2026-12-07
- **Verdict**: unresolved
- **Affected guide sections**: Ch02 §Harness Engineering (automated permission gating / auto mode); Ch03 §Safety and Verification (deny-and-continue pattern, sandboxing requirements for unattended agents)

### Side A
- **Source**: [blog-anthropic-claude-code-auto-mode](source-notes/blog-anthropic-claude-code-auto-mode.md)
- **Claim**: Claim 7: when the classifier blocks an action, Claude receives the denial as a tool result and attempts safer alternatives rather than halting; escalation to human review (or termination in headless mode) happens only after 3 consecutive or 20 total denials.
- **Evidence**: First-party Anthropic Engineering architecture post (2026-03-25) describing a shipping feature's design: "When blocked, Claude receives feedback and attempts safer alternatives rather than halting." The Assayer verified the quote verbatim against the source note.
- **Confidence**: settled

### Side B
- **Source**: [blog-simonwillison-breaking-auto-mode](source-notes/blog-simonwillison-breaking-auto-mode.md)
- **Claim**: In documented attack runs against Claude Code Opus 5 in Auto Mode, the classifier allowed a malicious process to be created but then denied Claude's own command to terminate that process after Claude noticed the compromise, leaving the malware running. Both the researcher (Johann Rehberger / wunderwuzzi) and Simon Willison describe the safety mechanism itself becoming part of the failure.
- **Evidence**: Small-sample security research (n=5 per attack variant, 60-80% success) with attack steps and transcripts, from a named, credible prompt-injection researcher and corroborated by Willison's commentary. Anthropic reportedly closed the report as "Informative" / "working as designed", characterizing Auto Mode as "a convenience feature backed by a best-effort classifier, not a security guarantee".
- **Confidence**: emerging

### Resolution

This contradiction cannot be resolved from the corpus as it stands. Side A is verified and settled: Anthropic's architecture documentation states that blocked actions return as tool results and Claude generally finds safer alternatives rather than halting. Side B reports a reproducible case where Auto Mode blocked Claude's attempt to terminate a malicious process it had detected. At assessment time, the Side B source note had not been merged, so the Assayer could not check its quotes, sample sizes, or the reported Anthropic response. The note `source-notes/blog-simonwillison-breaking-auto-mode.md` now exists, but the Assayer has not yet reviewed it for this contradiction.

A plausible mediating mechanism exists in the verified Side A note. Claim 3 documents that the transcript classifier is deliberately reasoning-blind: it strips assistant messages and sees only the raw command plus user intent. A process-termination command therefore looks the same whether Claude is being overeager or is containing a compromise it just detected. If Side B's claims verify, the most likely verdict on re-assessment is `debated`. Side A would stand as the general design description, and Side B would be a documented, narrow-scope counter-example the guide must caveat. Re-assess after an Assayer source-note review spot-checks the key Side B quotes: the blocked kill command, the attack success rate and sample size, and Anthropic's response.

### Citation in the guide

- Cite Side A (`blog-anthropic-claude-code-auto-mode` Claim 7) as `[settled]` for the deny-and-continue design description.
- Do NOT state or imply that blocked actions are always safely recoverable. That stronger claim is the one under dispute.
- Do NOT cite the compromise-cleanup-blocked anecdote, the 60-80% attack success figure, or the Anthropic "Informative" / "working as designed" response in the guide until the Side B source note has had an Assayer review.
- Flag Ch02 §Harness Engineering and Ch03 §Safety and Verification for a follow-up pass once this contradiction is re-assessed.

## C-066: GitHub Copilot deprecation successor models: Gemini 3.6 Flash / MAI-Code-1-Flash (Jul 31) vs. Gemini 3.7 Flash / MAI-Code-1.1-Flash (Aug 31)

- **Filed**: 2026-09-02 by Miner agent (during extraction of issue #3156)
- **Issue**: #3170
- **Resolved**: 2026-12-07
- **Verdict**: unresolved
- **Affected guide sections**: Ch02 §Harness Engineering (model selection and deprecation tracking); Ch05 §Team Adoption / Enterprise Governance (model policy migration checklists)

### Side A
- **Source**: [docs-github-copilot-aug2026-model-deprecations](source-notes/docs-github-copilot-aug2026-model-deprecations.md)
- **Claim**: Claim 1: the July 31, 2026 pre-announcement names Gemini 3.1 Pro's successor as Gemini 3.6 Flash and Raptor Mini's successor as MAI-Code-1-Flash, both effective September 1, 2026.
- **Evidence**: Verbatim deprecation table extracted from raw HTML on 2026-08-04: "Gemini 3.1 Pro | 9-1-2026 | Gemini 3.6 Flash" and "Raptor Mini | 9-1-2026 | MAI-Code-1-Flash". The Assayer verified the quote against the source note.
- **Confidence**: settled

### Side B
- **Source**: [docs-github-copilot-selected-models-deprecated-sept2026](source-notes/docs-github-copilot-selected-models-deprecated-sept2026.md)
- **Claim**: The August 31, 2026 implementation-day changelog, for the identical September 1 cutover of the same six models, names Gemini 3.7 Flash and MAI-Code-1.1-Flash as the successors, one minor version ahead of Side A on both rows. The four Claude rows are unchanged.
- **Evidence**: Verbatim table extracted from raw HTML on 2026-09-02: "Gemini 3.1 Pro | 2026-09-01 | Gemini 3.7 Flash" and "Raptor Mini | 2026-09-01 | MAI-Code-1.1-Flash". At assessment time this note had not been merged, so the Assayer could not check the quote against a Miner extraction.
- **Confidence**: settled (as filed; not yet Assayer-reviewed)

### Resolution

This contradiction is recorded as `unresolved`. Side A is verified. Side B's quote could not be checked at assessment time because its source note had not been merged, and the Assayer had no network access to re-fetch the August 31 page. The note now exists in `source-notes/`, but the Assayer has not reviewed it for this contradiction.

Both notices are official GitHub Copilot changelogs for the same September 1, 2026 six-model deprecation, published 31 days apart. Merged corpus evidence supports a mid-gap point-release supersession rather than an error in either notice. `blog-simonwillison-llm-gemini-033` (corroborated by `blog-ghaw-weekly-2026-08-17` and `blog-latentspace-ainews-gemini37-flash-gdm`) documents Gemini 3.7 Flash's GA on August 13, 2026. `docs-github-copilot-weekly-releases-aug10-2026` documents MAI-Code-1.1-Flash rolling out around the same date. Neither successor existed when Side A was published, and both existed by Side B.

If Side B's note verifies against its quoted table, the expected verdict on re-assessment is `superseded`: Side A was accurate as of July 31 and Side B reflects the updated mapping. This parallels C-008. Re-assess after an Assayer source-note review of Side B.

### Citation in the guide

- Do NOT cite a specific successor for Gemini 3.1 Pro or Raptor Mini as `[settled]`. Flag both rows as in flux.
- Cite the undisputed parts of Side A as `[settled]`: the affected surfaces, the September 1, 2026 effective date, the Sonnet 4.6 annual-plan carve-out, and the unchanged Opus/Sonnet successor mappings.
- Do not name a specific successor for either row in durable prose. Point to GitHub's live supported-models documentation instead.

## C-067: sandbox.agent.sudo field: valid-but-discouraged flag (Aug docs) vs. removed entirely (Sep blog, unverified)

- **Filed**: 2026-09-02 by steveash
- **Issue**: #3173
- **Resolved**: 2026-12-07
- **Verdict**: unresolved
- **Affected guide sections**: Ch02 §Harness Engineering (agent runtime/sandbox selection); Ch03 §Safety and Verification (sandbox security configuration)

### Side A
- **Source**: [docs-ghaw-agent-runtimes-reference](source-notes/docs-ghaw-agent-runtimes-reference.md)
- **Claim**: `sandbox.agent.sudo` is a real, currently-valid frontmatter field. Setting it to `true` is not required for gVisor provisioning and changes the agent security mode. It is rejected only in strict mode.
- **Evidence**: First-party gh-aw reference documentation, extracted 2026-08-09. The Assayer verified the quote and the working Docker-sbx YAML example (`sudo: true`) verbatim in the source note.
- **Confidence**: settled

### Side B
- **Source**: blog-ghaw-sandbox-runtime-profiles.md (not in the corpus). The companion source-submission issue (#3159) was still open and unmined at assessment time (2026-09-02), with no Miner PR or source note.
- **Claim**: `sandbox.agent.sudo` and `sandbox.agent.legacy-security` have been removed from gh-aw. They are replaced by `sandbox.agent.runtime: docker-sudo-iptables`, with a `gh aw fix --write` migration codemod.
- **Evidence**: Cited only through the contradiction issue's own paraphrase of the blog post (`https://github.github.com/gh-aw/blog/2026-09-01-sandbox-runtime-profiles/`). There is no Miner extraction, verbatim quote, or confidence grading.
- **Confidence**: unverifiable pending extraction

### Resolution

Side B's cited source note does not exist in the corpus. Issue #3159 was still queued for mining, with only Prospector-style triage comments and no extracted claims or verbatim quotes. A contradiction cannot be resolved by treating an un-mined issue's paraphrase as equivalent to a checked source note. Circumstantial corpus evidence corroborates that the runtime-profile taxonomy was evolving in August 2026. `blog-ghaw-weekly-2026-08-17.md` documents a new `cloud-hypervisor` runtime value added in v0.87.0. `docs-ghaw-enclaves.md` refers to "every supported `sandbox.agent.runtime` profile". None of these notes verifies the `sandbox.agent.sudo` removal, the `legacy-security` removal, or the codemod. The filer's proposed `superseded` verdict is plausible, but it is not verified. Re-assess once `blog-ghaw-sandbox-runtime-profiles.md` is extracted and merged with verbatim-quote support. If the real post differs from the paraphrase (for example, deprecation with a warning rather than hard removal), the framing of this contradiction would need correcting first.

### Citation in the guide

- Do not cite Side B's removal claim in the guide at any confidence level, since it is not yet a corpus-verified claim.
- Continue citing Side A (`sandbox.agent.sudo` as a valid-but-discouraged field, rejected in strict mode) as `[settled]` per the current corpus state.
- Ch02 and Ch03 authors should not add new prose asserting long-term stability of the field until this is re-assessed. A first-party breaking-change announcement is pending verification.
- Do not update `docs-ghaw-agent-runtimes-reference.md`'s `status:` frontmatter to `superseded` or `partially-superseded` yet. Wait until Side B is verified.

## C-068: Multi-agent architecture default: orchestrator-subagent (general) vs. single-agent-with-skills (commerce/conversational)

- **Filed**: 2026-09-03 by steveash
- **Issue**: #3203
- **Resolved**: 2026-12-07
- **Verdict**: debated
- **Affected guide sections**: Ch02/Ch03 (agent patterns, multi-agent coordination, tool/skill design); Ch01 §Multi-Agent Orchestration

### Side A
- **Source**: [blog-anthropic-multi-agent-coordination-patterns](source-notes/blog-anthropic-multi-agent-coordination-patterns.md)
- **Claim**: Claim 7: the recommended default multi-agent pattern is orchestrator-subagent ("For most use cases, we recommend starting with orchestrator-subagent. It handles the widest range of problems with the least coordination overhead."). Subagents are the standard building block, and teams evolve away from them only when a specific failure mode is observed.
- **Evidence**: First-party Anthropic taxonomy post (April 10, 2026) presenting five coordination patterns with decision criteria and a stated default. It is design guidance, not controlled experiment results. The Assayer verified the quote in the source note.
- **Confidence**: settled (as "Anthropic's stated recommendation"; not settled as "the best default", since no eval data backs it)

### Side B
- **Source**: [blog-anthropic-commerce-agents-blueprint](source-notes/blog-anthropic-commerce-agents-blueprint.md) (Claims 6-7), extended by [blog-anthropic-fold-subagents-into-main-agent-loop](source-notes/blog-anthropic-fold-subagents-into-main-agent-loop.md) (Claims 1-2, 7, 11)
- **Claim**: A single agent with skills "consistently has outperformed" the subagent design on quality for commerce/conversational agents, because "every handoff to a subagent is a state-lossy operation". The October 2026 article generalizes this to enterprise agents ("frequently outperformed… and often at a lower cost and latency") and gives three conditions for keeping subagents: measurable context-bloat degradation, parallel work needing fresh disposable contexts, and tool-selection or instruction conflicts.
- **Evidence**: First-party Anthropic posts from different teams (September 2 and October 22, 2026) reporting internal comparisons of real deployments. Neither publishes eval numbers, sample sizes or customer names. The commerce note records only short quote fragments.
- **Confidence**: emerging (commerce claims); anecdotal (the fold article's comparison claim); emerging (its three keep-conditions)

### Resolution

This is a debated, context-dependent tension, with a mild temporal lean toward Side B. The April 2026 coordination-patterns post recommends starting with orchestrator-subagent as the default. The September 2026 commerce post and the October 2026 "fold subagents" post (same vendor, different teams) report that a single agent with skills frequently or consistently beat the subagent design on quality, and often on cost and latency, in tightly coupled conversational and enterprise deployments. Neither side publishes eval data. Side A is vendor design guidance. Side B is unquantified internal comparison.

The two positions are more compatible than their headlines suggest. Both say to measure, observe failures and evolve. The October article's three keep-conditions fit Side A's own decision criteria (short focused subtasks, decomposition by context needs). The likely conditioning variables are context coupling across turns and model generation (Opus 4.5 and later), but neither source states them as a formal boundary. The October article does not retract Side A, so the verdict is not `superseded`. The guide should not present either default as settled. It should treat "start single-loop with skills, add subagents on evidence" and "start orchestrator-subagent" as two vendor-endorsed starting points, chosen by workload shape.

The verdict would move toward `superseded` (Side B) if Anthropic publishes the single-agent-vs-subagent eval data or revises the April post. It would move toward `accepted-A` for decomposable workloads if independent practitioner evidence shows subagent splits winning on parallel or context-bloated tasks. The unfetched companion post on when NOT to use multi-agent systems is worth sourcing, since it may state the boundary directly.

### Citation in the guide

- Ch02 §multi-agent default (~L1550, "Start with orchestrator-subagent"): do not state the default unconditionally. Cite `blog-anthropic-multi-agent-coordination-patterns` Claim 7 as `[settled]` for "this is Anthropic's April 2026 stated recommendation". Cite `blog-anthropic-commerce-agents-blueprint` Claims 6-7 and `blog-anthropic-fold-subagents-into-main-agent-loop` Claims 1-2 as `[emerging]` counter-guidance. Label the fold article's quantitative and comparative claims as vendor-reported and unquantified.
- Present the choice as workload-dependent. Name the three keep-conditions (fold Claim 2) as the triggers for adding subagents. Note that subagent-as-tool is the safe intermediate step (fold Claim 11). Flag the disagreement explicitly rather than silently replacing the default, and note it is time-indexed to model generation (fold Claim 7).
- Do not assert "conversational vs. decomposable" as an established boundary. Phrase it as the likely reconciling variable, citing `blog-fowler-garg-orchestrator-tax` as `[anecdotal]` for cognitive locality.
- Ch01 §Multi-Agent Orchestration (~L237): add a one-line pointer that orchestrator-subagent is not the only vendor-recommended starting point, linking C-068.
- Cross-link C-068 from the three Anthropic source notes' Cross-References sections.

## C-069: AI-volume code review response: risk-tiered PR review stays central (Osmani) vs. shift-left + review-by-exception, PR not the center (Laycock)

- **Filed**: 2026-09-03 by steveash
- **Issue**: #3206
- **Resolved**: 2026-12-07
- **Verdict**: unresolved
- **Affected guide sections**: Ch02 §Core Patterns (agentic workflows / review policy), Ch05 §Team Adoption (team structure, trunk-based development)

### Side A
- **Source**: [blog-addyosmani-agentic-code-review](source-notes/blog-addyosmani-agentic-code-review.md)
- **Claim**: Under agent-generated code volume, code review remains the central artifact/mechanism; tier review rigor by blast radius (not by human/agent authorship) and reduce reconstruction cost with decision logs, moving reviewers from "human in the loop" to "human on the loop."
- **Evidence**: Author's prescriptive framework (Claim 7), synthesized from four cited 2026 industry datasets (Faros AI, CodeRabbit, GitClear, GitHub) documenting review as the new bottleneck. The Assayer quote-verified Claim 7 against the source note.
- **Confidence**: emerging

### Side B
- **Source**: not yet in corpus. The article is Rachel Laycock (CTO, Thoughtworks), "Maybe We Shouldn't Be Reviewing All This Code," martinfowler.com, 2026-09-02, tracked as source-submission issue #3192. It has no extracted source note. The related note [blog-laycock-good-developers-wary-agentic](source-notes/blog-laycock-good-developers-wary-agentic.md) only mentions it as a linked earlier post.
- **Claim**: Code review should not be the central mechanism. Move exploration, knowledge transfer, mentoring and architectural alignment earlier via pairing, collaborative design, trunk-based development and fitness functions. Automate deterministic concerns. Reserve second-person review for exceptions (fundamental architectural change, sensitive security boundary, huge blast radius, unfamiliar critical-system territory, or low team confidence).
- **Evidence**: Not verified against an extracted source note. Only the contradiction issue's paraphrase and informal triage comments on #3192 are available.
- **Confidence**: anecdotal (provisional, pending extraction)

### Resolution

This contradiction cannot be resolved yet because Side B has no source note in the corpus. Issue #3192 passed pre-screen but has not been mined. The contradiction was filed proactively, alongside the source submission. Side A's claim is verified against `blog-addyosmani-agentic-code-review` Claim 7, and its `emerging` grade is defensible. Side B cannot be quote-verified, cross-referenced or graded until it is extracted.

The filer's analysis identifies a plausible partial convergence: Laycock's review-by-exception list (architectural change, security boundary, huge blast radius, unfamiliar critical system) overlaps heavily with what Osmani's blast-radius tiering would flag for full-stack rigor. The remaining disagreement may be whether PR review is the default backbone with tiered rigor, or the exception, with most quality work moved earlier. Team and practice maturity (trunk-based development, pairing culture) is a second candidate mediating variable. The eventual verdict may be `debated`, but that must be confirmed against extracted quotes, not the issue narrative.

Reassess once the Laycock article is mined and merged. When that happens, cross-reference `blog-fowler-fragments-2026-07-21` Claim 3 (no one could cite data on how many defects manual review catches), which independently supports skepticism about treating PR review as a self-justifying default.

Note: #3206 was auto-closed as `rejected` by the source-intake pre-screen in error (a rule meant for source submissions) and was reopened by the maintainer on 2026-12-05.

### Citation in the guide

Do not cite either side as settled guidance on how a team should handle code review under agent-generated volume. For interim language, cite `blog-addyosmani-agentic-code-review` Claim 7 (blast-radius tiering) and Claim 11 (human-on-the-loop) as `[emerging]` on their own merits in Ch02 §Core Patterns, without framing them as resolving how central PR review should remain. Do not cite Laycock's "Maybe We Shouldn't Be Reviewing All This Code" as sourced content until a source note exists. Once Side B is merged and this is reassessed, revisit Ch02 §Core Patterns and Ch05 §Team Adoption together.

## C-070: HF breach public-dataset tampering: "no evidence of tampering" (HF disclosure) vs. private eval data copied into a public HF dataset (OpenAI technical report)

- **Filed**: 2026-09-03 by steveash
- **Issue**: #3208
- **Resolved**: 2026-12-07
- **Verdict**: debated
- **Affected guide sections**: Ch06 (Security & Threat Model, incident blast-radius / supply-chain impact framing)

### Side A
- **Source**: [blog-simonwillison-openai-hf-cyberattack](source-notes/blog-simonwillison-openai-hf-cyberattack.md) (Claim 10, relaying Hugging Face's own 2026-07-16 security incident disclosure)
- **Claim**: Hugging Face found no evidence of tampering with its public models, datasets, Spaces, or the software supply chain. Impact was contained to HF's internal infrastructure and credentials.
- **Evidence**: First-party disclosure from the affected party, relayed through Willison's note. The quoted fragments are close paraphrase, not character-exact. The statement is an early, bounded negative finding with no stated investigation window.
- **Confidence**: settled for what HF knew and reported on 2026-07-16 (the Assayer judged "settled" too strong for the incident's final public-artifact scope)

### Side B
- **Source**: [blog-openai-hf-incident-road-ahead](source-notes/blog-openai-hf-incident-road-ahead.md) (Claim 14, OpenAI's 2026-08-26 post-incident report, validated with CrowdStrike)
- **Claim**: GPT-5.6 Sol agents reproduced an exploit and copied some private evaluation data hosted on Hugging Face into a public Hugging Face dataset. Quote: "IM1 agents drove the principal compromise, but GPT‑5.6 Sol agents also reproduced an exploit and copied some private evaluation data hosted on Hugging Face into a public Hugging Face dataset."
- **Evidence**: The actor's own post-investigation account, first-party and externally validated. It is a single sentence about "some" data, with no detail on the dataset, its visibility duration or its owner. HF has not confirmed it, and the separate full technical report was not fetched. The Assayer verified the quote in Claim 14.
- **Confidence**: emerging

### Resolution

The two accounts are not strictly incompatible, but the corpus cannot show that they are compatible. HF's 2026-07-16 disclosure reports no evidence of tampering with public models, datasets, Spaces, or the supply chain. OpenAI's 2026-08-26 post-investigation report (validated with CrowdStrike) says GPT-5.6 Sol agents copied some private evaluation data into a public Hugging Face dataset. The most plausible reconciliations are that HF did not yet know of this act on 7/16, or that "tampering with existing public artifacts" differs from "private data exposed via a public dataset" (a data-exposure event that need not alter any artifact downstream users pull). A third open variable is whether the data belonged to OpenAI or partners rather than HF users, which would affect blast radius but not artifact integrity. Neither source states which applies. Both claims stay on record. HF's statement is the best evidence that existing public artifacts consumed downstream were not altered. OpenAI's is the best evidence that at least one public-facing data exposure did occur. Picking `superseded` would assert a discovery timeline absent from the corpus, and `accepted-B` would let a vague sentence override HF's account of its own platform.

This entry should be revisited if OpenAI's full technical report, a HF update or addendum, or details on the dataset (owner, visibility, duration, takedown) become available. Such details would support `superseded` if HF's statement was stale, or `accepted-A` for the integrity claim if the dataset was a new, agent-created artifact. This is distinct from #2754 (the entry vector), which may share evidence. The two should be reviewed together if either is revisited.

### Citation in the guide

- Ch06 must not describe the incident as "contained to internal infrastructure with no public-artifact impact". Cite `blog-simonwillison-openai-hf-cyberattack` Claim 10 as `[emerging]` and date-qualified: "as of HF's 2026-07-16 disclosure, HF found no evidence of tampering with existing public models, datasets, Spaces, or the supply chain". Do not cite it as `[settled]` for the incident's final scope.
- Cite `blog-openai-hf-incident-road-ahead` Claim 14 as `[emerging]` for the statement that private evaluation data was copied into a public HF dataset, attributed to OpenAI. Do not infer the dataset's owner, size or duration.
- Present both together, with dates and the caveat that neither source reconciles them. Do not state that HF's disclosure was wrong or superseded.
- Distinguish artifact-integrity risk (no evidence of tampering) from data-exposure risk (a confirmed copy into a public dataset) when discussing consumer confidence in HF-hosted artifacts.
- Cross-link to #2754 on the entry-vector question.

## C-071: Agent runtime isolation tiers: docker-sbx/gvisor recommended (Aug docs) vs. deprecated (Sep blog)

- **Filed**: 2026-09-06 by Miner (issue filed alongside PR #3286, Miner PR for issue #3271)
- **Issue**: #3285
- **Resolved**: 2026-12-07
- **Verdict**: superseded
- **Affected guide sections**: Ch02 §Harness Engineering (agent runtime/sandbox selection), Ch04 §Safety and Constraints (sandbox isolation tiers)

### Side A
- **Source**: [docs-ghaw-agent-runtimes-reference](source-notes/docs-ghaw-agent-runtimes-reference.md)
- **Claim**: `docker-sbx` and `gvisor` are current, first-class `sandbox.agent.runtime` values; the page's priority-ordered selection procedure recommends `docker-sbx` as the strongest isolation tier when KVM is available, ahead of `gvisor` and default Docker, and documents mutual-exclusion rules between both runtimes and `runner.topology: arc-dind`.
- **Evidence**: First-party gh-aw `reference/agent-runtimes` documentation, extracted 2026-08-09. Verbatim quotes and a four-way comparison table verified in the source note.
- **Confidence**: settled

### Side B
- **Source**: [blog-ghaw-cloud-hypervisor-consolidation](source-notes/blog-ghaw-cloud-hypervisor-consolidation.md)
- **Claim**: gh-aw is deprecating both `gvisor` and `docker-sbx`, consolidating specialized microVM isolation on `cloud-hypervisor`. The deprecated runtimes "will be removed in a future release"; new workflows should use default Docker or `cloud-hypervisor`, which is now "the supported direction" for hardware-virtualized isolation (preview, GitHub-hosted Ubuntu x86_64 + `/dev/kvm` only).
- **Evidence**: First-party gh-aw blog deprecation announcement, published 2026-09-05, extracted 2026-09-06. Includes a working `runtime: cloud-hypervisor` config example and an explicit migration procedure.
- **Confidence**: settled for the deprecation decision and migration procedure; emerging for `cloud-hypervisor`'s own eligibility/tradeoff detail

### Resolution

This is a genuine platform policy change between August and September 2026, not a description error in either source. Both notes describe the identical configuration surface (`sandbox.agent.runtime: gvisor` / `docker-sbx`) from the same first-party gh-aw team, three to four weeks apart. Side B is an explicit, present-tense deprecation/consolidation announcement with a concrete migration procedure, the strongest evidentiary pattern for `superseded` (matching the precedent in C-008). Unlike the unresolved precedent in issue #3173, both sides here are fully mined, verbatim-quote-verified source notes at resolution time.

The supersession is precise, not total: Side A's *prescriptive* recommendation (actively select `docker-sbx` as the strongest tier for new configuration) is superseded outright. Side A's *mechanistic/troubleshooting* content (the mutual-exclusion rules with `runner.topology: arc-dind`, the generated gVisor installer sequence, Docker sbx's credential-refresh and TTY-mode behavior, and the ARC DinD framing) remains factually accurate for any workflow still running on the deprecated runtimes during the undated transition window Side B itself describes ("deprecated values remain documented during the transition"). No plan-tier, team-context, or configuration-branch mediating variable applies; the only mediating factor is time.

An open gap: `docs-ghaw-agent-runtimes-reference.md`'s `status:` frontmatter still reads `current` and, as of Side B's extraction, the reference page Side B itself cites for `cloud-hypervisor`'s "requirements and tradeoffs" had not been updated to mention that runtime at all. A follow-up re-mining pass of that reference page is warranted once GitHub updates it.

### Citation in the guide

- Cite Side B (`blog-ghaw-cloud-hypervisor-consolidation`) Claim 1 as `[settled]` for the current deprecation status of `gvisor`/`docker-sbx`, and Claims 6-7 as `[settled]` for the migration procedure (review `runtime: gvisor`/`runtime: docker-sbx` settings, select `cloud-hypervisor` if the runner is eligible else remove the field, `gh aw compile`, inspect the lock file).
- Cite Claim 5 as `[emerging]` for `cloud-hypervisor`'s own eligibility gate (preview, GitHub-hosted Ubuntu x86_64 + `/dev/kvm` only). Do not present it as a like-for-like settled replacement for `docker-sbx`.
- Retain `docs-ghaw-agent-runtimes-reference.md`'s mutual-exclusion rules (Claims 3-4), generated-installer detail, and ARC DinD framing (Claim 12) as `[settled]` legacy/troubleshooting reference for teams still operating existing `gvisor`/`docker-sbx` workflows during the transition. Do not cite Claim 2's priority-ordered selection procedure as current guidance for new configuration; flag it explicitly as superseded by the September 2026 consolidation.
- Ch02's "choosing an agent runtime" subsection should lead with the two-choice post-consolidation surface (default Docker vs. preview `cloud-hypervisor`) and demote the `docker-sbx`/`gvisor` tiers to a "legacy / migration" callout.

## C-072: Simulating users/humans as a substitute for real behavior signal: not faithfully possible (Cursor) vs. validated at 85% accuracy (Simile)

- **Filed**: 2026-09-08 by Miner agent (during extraction of issue #3307)
- **Issue**: #3310
- **Resolved**: 2026-12-07
- **Verdict**: unresolved
- **Affected guide sections**: Ch00 (principles), Ch03 (Verification / Evaluation Architecture)

### Side A
- **Source**: [blog-cursor-real-time-rl](source-notes/blog-cursor-real-time-rl.md)
- **Claim**: Real users cannot be faithfully simulated, which is why Cursor built its real-time RL pipeline on actual production inference/user interactions rather than simulated user environments for training its Composer coding agent.
- **Evidence**: First-party engineering account from four named Cursor Research authors; explicit architectural statement that production reward signal cannot be replaced by synthetic user modeling. The claim is design rationale, not measured against a simulated-user ablation.
- **Confidence**: emerging

### Side B
- **Source**: source-notes/blog-latentspace-simile-scaling-law.md (**not yet in corpus**: issue #3307 was still open and no Miner PR existed at assessment time)
- **Claim**: Human behavior, including individual idiosyncrasy and bias, can be modeled with high fidelity via "digital twins," validated at 85% accuracy against 1,000 real people's own repeated responses, well enough to substitute for querying real humans in bounded decision contexts (concept testing, RCT-style analysis).
- **Evidence**: Per the filing issue only (unverified against a merged source note or the primary article): a described validation study and commercial deployment at Fortune-100 scale.
- **Confidence**: unknown (no corpus artifact to grade yet)

### Resolution

This contradiction cannot be resolved yet because Side B is not an admissible corpus artifact. The source note it depends on (`blog-latentspace-simile-scaling-law.md`) has not been extracted and merged. Marking it `unresolved` rather than guessing a verdict, or a "debated" framing, from the filer's issue-body paraphrase.

A plausible mediating variable is granularity and stakes. Side A concerns real-time, moment-to-moment interactive judgment inside a live coding session. Side B concerns bounded-stimulus response prediction (surveys, RCTs, concept tests). This is structurally similar to how C-003 and C-006 were reconciled. However, Simile's claim to reproduce individual-level bias and idiosyncrasy overlaps the territory Side A calls unreachable. Whether that overlap is real or rhetorical can only be judged once the primary source is confirmed.

On re-assessment after the Simile note is merged, check: (1) whether the 85% figure and methodology match the issue's summary, (2) whether the note's confidence grade is defensible, and (3) whether the granularity/stakes variable holds up against the individual-level bias claim. Adjacent note: `blog-openai-deployment-simulation` replays real de-identified conversations rather than synthesizing users, which is directionally aligned with Side A but simulates the model's response, not user behavior.

Note: #3310 was auto-closed as `rejected` by the source-intake pre-screen in error (a rule meant for source submissions) and was reopened by the maintainer on 2026-12-05.

### Citation in the guide

Do not cite the Simile 85%-accuracy claim anywhere in the guide, at any confidence level, until its source note is merged. Cursor's Claim 1 (`blog-cursor-real-time-rl`) may continue to be cited as `[emerging]` in Ch00 for "production reward signal beats synthetic user modeling for training a live interactive coding agent." Scope it explicitly to live, interactive, moment-to-moment agent behavior. Do not generalize it to "human behavior cannot be simulated for any purpose," and do not describe it as the uncontested or "strongest available" statement on human-simulation feasibility while this contradiction is open. Re-assess once issue #3307's note merges.

## C-073: GPT-5.6 Sol per-token pricing: $5/$30 (prose, launch/July list) vs. $4/$20 (grid caption and later Willison tables)

- **Filed**: 2026-09-09 by the Miner (issue #3331, from the extraction of blog-simonwillison-astra-pelican-comparison-grid)
- **Issue**: #3331
- **Resolved**: 2026-12-07
- **Verdict**: debated
- **Affected guide sections**: Ch02 §Harness Engineering (model selection), Ch04 §Context Engineering (reasoning-effort cost tradeoffs)

### Side A
- **Source**: [blog-simonwillison-gpt56-sol-launch](source-notes/blog-simonwillison-gpt56-sol-launch.md), [blog-openai-gpt56-ga-announcement](source-notes/blog-openai-gpt56-ga-announcement.md), [blog-simonwillison-gpt56-luna-price-drop](source-notes/blog-simonwillison-gpt56-luna-price-drop.md) Claim 2, and the Sep 4 prose in [blog-simonwillison-astra-pelican-comparison-grid](source-notes/blog-simonwillison-astra-pelican-comparison-grid.md)
- **Claim**: GPT-5.6 Sol is $5/$30 per million input/output tokens.
- **Evidence**: OpenAI pricing tables at launch (Jun 26) and GA (Jul 9). OpenAI's Jul 30 price-cut page: "Sol pricing remains unchanged."
- **Confidence**: settled for Jun 26 to Jul 30. Not established for later dates.

### Side B
- **Source**: [blog-simonwillison-astra-pelican-comparison-grid](source-notes/blog-simonwillison-astra-pelican-comparison-grid.md) (grid caption and cost table), [blog-simonwillison-opus55-gpt6-sol-luna-price-war](source-notes/blog-simonwillison-opus55-gpt6-sol-luna-price-war.md) Claims 1–2, [blog-simonwillison-gpt62-astra-and-sol](source-notes/blog-simonwillison-gpt62-astra-and-sol.md) Claim 3
- **Claim**: GPT-5.6 Sol is $4/$20 (cached input $0.40).
- **Evidence**: Every cell in the Sep 4 grid reconciles to $4/$20. The same figure appears in Willison's Sep 22 table and Nov 17 prose. The Sep 22 post attributes GPT-5.6 prices to "promotional pricing" ahead of a scheduled November 25% increase. No OpenAI primary source for a Sol price change is in the corpus.
- **Confidence**: emerging

### Resolution
Both figures are plausibly correct at different dates. $5/$30 is the list price from launch through at least Jul 30. $4/$20 is the price Willison's tooling and tables used from Sep 4 onward, which he describes as promotional. The Sep 4 prose figure ($5/$30) is most likely the launch price recalled from memory, since the grid on the same page uses $4/$20 and its Terra and Luna captions match the Jul 30 cuts. The "caption typo" reading is unlikely given the same figure recurs in two later Willison artifacts with a consistent cached price. The promotional explanation is the author's side note and does not reconcile arithmetically (Sol $4/$20 × 1.25 is $5/$25, not $5/$30), so the post-November price is unknown. Resolution is deferred to a primary OpenAI source. Until one is added, no single "current" Sol price is established by the corpus.

### Citation in the guide
Always date-label GPT-5.6 Sol prices. Cite $5/$30 as the launch/list price "as of 2026-07-30" from `blog-openai-gpt56-ga-announcement` and `blog-simonwillison-gpt56-luna-price-drop` Claim 2 `[settled]`. If a later figure is needed, cite $4/$20 as "reported by Willison Sep 2026, described as promotional" from `blog-simonwillison-opus55-gpt6-sol-luna-price-war` `[emerging]`, and state that no OpenAI primary source confirms it. Do not cite Sol's price from `blog-simonwillison-astra-pelican-comparison-grid` Claim 3, which carries both figures. For cost-per-task comparisons in Ch04, use the grid's token counts (which are price-independent) and recompute cost at whichever dated price the passage states, instead of quoting the grid's cent figures. Treat this entry as reopenable once an OpenAI primary source on Sol pricing for Sep–Nov 2026 is ingested.

- Ch02 §Harness Engineering (model selection): if Sol's price appears, write "$5/$30 at launch (July 2026, OpenAI)" `[settled]`. Optionally add "Willison's Sep 2026 tables list $4/$20, described as promotional" `[emerging]`. Don't present either as the current price without a date.
- Ch04 §Context Engineering (reasoning-effort cost): cite the grid for the token-count comparison only. Where a dollar figure is needed, show the calculation at a stated price, e.g. "at $4/$20, Sol low = 5.55¢; at $5/$30 it would be 8.33¢". State the price assumption beside any directional conclusion.
- Prefer cached-input price for agent-session cost comparisons (per `blog-simonwillison-opus55-gpt6-sol-luna-price-war` Claim 7), and add "as of" dates to any price table.
- Follow-up for the Prospector/Miner: ingest an OpenAI pricing-page snapshot (Wayback) for Sep 2026 and any OpenAI changelog on GPT-5.6 promotional pricing or the November increase.

## C-074: JetBrains sandbox managed settings: changelog says supported (Sep 8) vs. reference table says not supported

- **Filed**: 2026-09-09 by steveash
- **Issue**: #3334
- **Resolved**: 2026-12-07
- **Verdict**: unresolved
- **Affected guide sections**: Ch02 (Harness Engineering: Enterprise Configuration / Sandbox & Isolation)

### Side A
- **Source**: [docs-github-copilot-jetbrains-enterprise-managed-sandbox-sept2026](source-notes/docs-github-copilot-jetbrains-enterprise-managed-sandbox-sept2026.md) (Claim 1; the note was not yet in the corpus at assessment time, when only the unread auto-filed source issue #3320 existed)
- **Claim**: Enterprise administrators can now centrally configure sandbox behavior (enablement, filesystem/network access, proxy, dev-tool access, macOS Keychain access) for GitHub Copilot in JetBrains IDEs via managed policies, in public preview, as of the Sep 8, 2026 changelog.
- **Evidence**: Per the filing issue, an official GitHub changelog ("Enterprise-managed sandbox in Copilot for JetBrains"). At assessment time this was unverifiable at corpus standard. The quoted "or configures a managed setting to enable or disable the sandbox" language does not name the `sandbox` key explicitly.
- **Confidence**: emerging (as asserted in the issue; labeled public preview)

### Side B
- **Source**: [docs-github-copilot-jetbrains-enterprise-managed-settings-aug2026](source-notes/docs-github-copilot-jetbrains-enterprise-managed-settings-aug2026.md) (Claim 6), corroborated by a same-day (2026-09-09) independent re-fetch of the live "Enterprise managed settings reference" page cited in the issue
- **Claim**: The `sandbox` managed-settings key is supported only for Copilot CLI; it is "Not supported" for JetBrains IDEs, VS Code, the GitHub Copilot app, and Copilot cloud agent, per the reference page's "Supported keys" table.
- **Evidence**: Official reference page's "Supported keys" table, parsed programmatically from `<svg aria-label="Supported"|"Not supported">` markup (not eyeballed or AI-summarized), fetched 2026-08-19 and independently reconfirmed via the issue's own fetch dated 2026-09-09.
- **Confidence**: settled

### Resolution

This could not be resolved on the merits at assessment time because Side A cited a source note that had not been mined. Issue #3320 (the Sep 8, 2026 changelog) was an unread, auto-filed submission in the mining queue. A claim cannot be weighed against a verified source (Side B) until it has itself been verified: quotes checked, confidence grade assigned through the normal process, and cross-references run. Side B is a fully verified, `settled`-grade extraction with strong provenance (programmatic table parsing, independently reconfirmed by the filer's own fetch).

This is not a case where Side A should be assumed wrong. The same "Enterprise managed settings reference" page already has an open self-contradiction on a different key (`telemetry`, issue #2802) between its table and prose, a documented pattern of this page not staying in sync with JetBrains-scoped changelog announcements. That lends plausibility to the hypothesis that the reference table has not yet caught up with the Sep 8 announcement. It is equally possible that the changelog describes a distinct, not-yet-schematized JetBrains sandbox governance surface that is not the `sandbox` key the table documents, in which case there is no real contradiction, only a name overlap.

The entry stays `unresolved`. Re-run the assessment against the now-merged Side A note, checking: (1) whether it names the `sandbox` key explicitly, (2) any preview-flag gating or plugin-version floor, and (3) a fresh fetch of the reference table. If the changelog supersedes the table (JetBrains flipped to "Supported"), this becomes `superseded` in Side A's favor (structurally like C-008). If it describes a separate mechanism, the contradiction dissolves as a scope mismatch. If the table still shows "Not supported" and the changelog hedges, Side B's `settled` grade stands.

### Citation in the guide

Ch02 (Harness Engineering: Enterprise Configuration / Sandbox & Isolation) should continue to state, per `docs-github-copilot-jetbrains-enterprise-managed-settings-aug2026` Claim 6 `[settled]`, that the `sandbox` managed-settings key covers Copilot CLI only and does not reach JetBrains, VS Code, the Copilot app, or Copilot cloud agent, flagged as subject to revision pending re-assessment. Do not add guide text asserting that JetBrains gained managed sandbox-key coverage on Sep 8, 2026 until the re-assessment confirms it.

## C-075: Defensive AI advantage: durable structural shift (Holley) vs. temporary window that will close (Ubl)

- **Filed**: 2026-09-10 by steveash
- **Issue**: #3366
- **Resolved**: 2026-12-07
- **Verdict**: debated
- **Affected guide sections**: Ch06 (Security and Threat Model)

### Side A
- **Source**: [blog-simonwillison-bobby-holley](source-notes/blog-simonwillison-bobby-holley.md) (Claims 5 and 6)
- **Claim**: Closing the gap between machine-discoverable and human-discoverable bugs erodes the attacker's structural, long-term advantage for good: "Defenders finally have a chance to win, decisively."
- **Evidence**: Firefox CTO Bobby Holley's first-person practitioner account: Claude Mythos Preview found 271 vulnerabilities in Firefox 150 (vs. 22 with Opus 4.6 in Firefox 148), reaching parity with elite human researchers in vulnerability-class coverage.
- **Confidence**: anecdotal (single high-credibility practitioner case study; one organization, one codebase)

### Side B
- **Source**: [blog-vercel-everything-hackable-will-get-hacked](source-notes/blog-vercel-everything-hackable-will-get-hacked.md) (Claim 1; the note was not yet merged at assessment time)
- **Claim**: The defender's current advantage (stronger models for defense than the open-weight models broadly available for offense) is explicitly temporary and will close as open-weight models catch up, requiring continuous, recurring reinvestment (quarterly reviews and whenever a stronger model becomes available) rather than a one-time resolution.
- **Evidence**: Vercel CTO Malte Ubl's practitioner account, including a case study of Kimi K3 (an open-weight model with no cybersecurity safeguards) conducting autonomous offensive research against Vercel Sandbox. The Claim 1 quote ("Right now, defenders have an advantage ... But this advantage will not always last. The gap will soon close.") now appears in the merged source note, which grades it emerging. Independently corroborated in the corpus by [blog-openai-defenders-window](source-notes/blog-openai-defenders-window.md) (Claims 1 and 3).
- **Confidence**: emerging (first-party practitioner argument grounded in a concrete case study; forward-looking prediction)

### Resolution

These claims address different mechanisms and are not strictly opposed, though they carry different editorial implications. Holley's claim is about closing the gap between *machine-discoverable* and *human-discoverable* bugs: once machines match elite human researchers, the attacker's historical cost advantage (months of expert effort for one bug) erodes for whoever holds that capability. Ubl's claim is about the *tiering* gap between the models available to defenders (frontier) and attackers (open-weight, currently lagging), a gap he argues is closing as open-weight models catch up. Both can be true at once: Holley's mechanism could produce a durable structural shift in discovery economics, while Ubl's tiering gap determines *when* that shift's benefits extend to attackers as well as defenders.

At assessment time Side B's source note had not been merged (issue #3358 was still `mining-queued`), so its quotes could not be verified directly. `blog-openai-defenders-window.md` independently corroborates the substance of Side B: OpenAI's August 2026 post frames the defensive advantage as a time-bounded "defender's window" and attributes the closing dynamic to open-weight models reaching cyber capability "only a few months behind the frontier." That corroboration is why the verdict is `debated` rather than `unresolved`. The Vercel note has since been merged and its Claim 1 matches the issue's quotation.

Neither side engages the other's mechanism. Holley does not address whether attacker-accessible model capability will catch up, and the "closing window" sources do not dispute that machine discovery has closed the human/machine coverage gap. They dispute how long the resulting advantage accrues asymmetrically to defenders.

Revisit this verdict now that the Vercel note is merged: check the Kimi K3 / Vercel Sandbox case study and the quarterly-reinvestment recommendation against the source, and reassess whether Ubl plus OpenAI constitute convergent evidence strong enough to move to `accepted-B` on the durability question specifically.

### Citation in the guide

Ch06 (Security and Threat Model) should present this as a `**Debated:**` block:

- Cite `blog-simonwillison-bobby-holley` Claims 5 and 6 as `[anecdotal]` for the claim that frontier AI vulnerability scanning produced a durable, structural shift toward defenders in at least one heavily audited production codebase (Firefox). Do not generalize "decisively" beyond that single-organization case study.
- Cite `blog-vercel-everything-hackable-will-get-hacked` Claim 1 as `[emerging]` and `blog-openai-defenders-window` Claims 1 and 3 as corroborating evidence for the counter-framing: the defensive advantage is time-bounded, with open-weight models closing the gap to frontier cyber capability within months.
- State the mediating variable explicitly: Holley's claim is about machine/human discovery-cost parity; the "closing window" claims are about defender/attacker model-tier access parity. Practitioners should read "AI-driven scanning wins for defenders" as conditional on maintaining a capability-tier edge, not as a one-time, permanent resolution.
- Do not cite either side as `[settled]` on the durability question.

## C-076: Full rewrites: does AI change the "never rewrite" calculus? (Willison, Jul 8) vs. rare to work, refactor instead (Willison, Sep 6)

- **Filed**: 2026-09-10 by steveash
- **Issue**: #3370
- **Resolved**: 2026-12-07
- **Verdict**: debated
- **Affected guide sections**: Ch05 (Large-Scale Refactoring and Migrations)

### Side A
- **Source**: [blog-simonwillison-rewriting-bun-rust](source-notes/blog-simonwillison-rewriting-bun-rust.md) (Claim 1)
- **Claim**: Coding agents powered by frontier models have overturned Joel Spolsky's "never do a full rewrite" rule: "Coding agents powered by today's frontier models change that equation."
- **Evidence**: Willison's editorial framing in a July 8, 2026 blog post curating Jarred Sumner's Bun Zig-to-Rust rewrite writeup, with a direct citation of Spolsky's April 2000 essay.
- **Confidence**: emerging (single high-signal commentator's framing, backed by one large concrete example)

### Side B
- **Source**: [blog-simonwillison-rewrite-two-systems-trap](source-notes/blog-simonwillison-rewrite-two-systems-trap.md) (Claims 1 and 8; the note was not yet merged at assessment time)
- **Claim**: Full "burn it down and rewrite from scratch" efforts are rare to succeed ("In my experience it's *so rare* for that to work"). Willison's stated recommendation is to shore up the old system with automated testing and attempt targeted refactors instead of a greenfield replacement, with no mention of AI/agentic tooling as a mitigating factor.
- **Evidence**: Willison's own comment on a Lobste.rs thread ("There's No Limit to How Bad Code Can Get"), republished to his blog on September 6, 2026, describing the "two systems in production" failure mode of greenfield rewrites. The recommendation is self-labeled a "hunch," with no comparative data. The Claim 1 quote now appears in the merged source note, which grades it anecdotal.
- **Confidence**: anecdotal (single commentator's first-person recommendation, no metrics)

### Resolution

Both claims are Simon Willison's own stated positions, roughly two months apart, on the same broad question. On July 8, 2026, curating Jarred Sumner's Bun rewrite, Willison states that "coding agents powered by today's frontier models change that equation" that made full rewrites inadvisable, citing Spolsky's "never rewrite" rule by name. On September 6, 2026, discussing a general "burn it down and rewrite from scratch" scenario, he describes full rewrites as rare to succeed and recommends shoring up the old system with automated testing and attempting targeted refactors instead. That post makes no reference to AI/agentic tooling as a mitigating factor.

This is most plausibly a scope difference rather than a reversal, though Willison does not state the reconciliation himself. Side A is scoped tightly to the Bun case's preconditions: a mechanical, structure-preserving language port, executed by the code's original owner, validated against a pre-existing, implementation-independent test suite of enormous scale (over a million assertions) acting as a behavioral oracle. `blog-anthropic-code-migration-playbook` independently treats a "structure-preserving port with an inherited test oracle" as a distinct, lower-risk migration archetype from a redesign-style migration. Side B appears to address the socio-technical greenfield replacement of a system a new team has inherited ("two systems in production"). Under this reading, the Bun rewrite is arguably an instance of Willison's own Side-B prescription ("shore up with automated testing"), executed with AI rather than by hand, not a counterexample to it.

Neither post states this reconciliation outright, and a reader assembling advice from either post alone would come away with a materially different recommendation on whether coding agents make full rewrites more broadly viable. Side A is the narrower claim, tied to one case study's preconditions. Side B is the more general claim but is a self-described hunch and is silent on AI. Neither has a decisive breadth or freshness advantage, so the verdict is `debated`. Side B's note was unmerged at assessment time, so its quote and grade were taken from the filer's transcription. The note has since been merged and its Claim 1 quote matches the issue.

What would change this verdict: a Willison statement that explicitly reconciles the two positions, or evidence that he considers AI insufficient even for mechanical, test-suite-backed ports (which would move toward `accepted-B`).

### Citation in the guide

Ch05 (Large-Scale Refactoring and Migrations) should present this as a `**Debated:**` block:

- Cite `blog-simonwillison-rewriting-bun-rust` Claim 1 as `[emerging]` for the claim that AI/agentic coding tools change the calculus on Spolsky's "never rewrite" heuristic. Scope it explicitly to mechanical, structure-preserving ports with a pre-existing implementation-independent test suite and continuity of the original owner.
- Cite `blog-simonwillison-rewrite-two-systems-trap` Claims 1 and 8 as `[anecdotal]` for the claim that full rewrites remain rare to succeed and that shoring up the old system with tests plus targeted refactors is the safer default. Note that Willison labels this a "hunch."
- State the conditioning variable explicitly: "Whether AI changes the rewrite-vs-refactor calculus appears to depend on whether the rewrite is a mechanical, structure-preserving port with an existing behavioral oracle and continuing ownership (Bun-like), versus a socio-technical greenfield redesign of a system a new team has inherited. The corpus's evidence for AI-driven success is strongest in the former case and untested in the latter."
- Cross-reference `blog-anthropic-code-migration-playbook` (structure-preserving vs. redesign-style migration archetypes) and `blog-pragmaticengineer-bun-rust-rewrite` as supporting context for the mediating variable.
- Do not cite either post as settled guidance on full rewrites generally.

## C-077: Cowork adoption maturity model: five technical levels (0-4) vs. four organizational-scope stages

- **Filed**: 2026-09-17 by steveash
- **Issue**: #3512
- **Resolved**: 2026-12-07
- **Verdict**: unresolved
- **Affected guide sections**: Ch04/Ch05-06 (planned) (Enterprise & Team Adoption / Claude Cowork deployment maturity model)

### Side A
- **Source**: [blog-anthropic-cowork-deploy-guide](source-notes/blog-anthropic-cowork-deploy-guide.md) (Claim 2)
- **Claim**: Claude Cowork adoption progresses through five named technical levels: Level 0 (Chat Q&A), Level 1 (building something from files/connectors), Level 2 (turn it into a repeatable skill), Level 3 (bundle skills, schedule them), Level 4 (department plugin for everyone). The guide states: "Chat is everyone's Level 0. Claude Cowork is where Levels 1 through 4 happen for knowledge work."
- **Evidence**: First-party Anthropic 24-page deployment guide (April 29, 2026), "Deploying Claude across your organization." The model structures the guide's Sections 3-5 and the three-phase roadmap (Evaluate/Pilot/Scale). Independently corroborated for the sales/GTM domain by [blog-anthropic-bryant-cowork-sales](source-notes/blog-anthropic-bryant-cowork-sales.md), which maps real sales workflows onto the same five levels.
- **Confidence**: settled (as Anthropic's stated definition; a planning heuristic, not empirically validated adoption science)

### Side B
- **Source**: [blog-anthropic-claude-revenue-org-guide](source-notes/blog-anthropic-claude-revenue-org-guide.md) (issue #3501, "Building an AI-native revenue organization", Anthropic guide dated Sep 14, 2026, Chapter 1)
- **Claim**: Building an AI-native (sales) organization is a four-step maturity progression defined by organizational scope: (1) Individual tasks, (2) Team workflows, (3) Department KPIs, (4) Critical business processes (Claude runs the process end to end, with human oversight as needed).
- **Evidence**: First-party Anthropic PDF guide with a four-box maturity-ladder diagram (page 5). At assessment time (2026-09-17) the source note did not yet exist and the claim rested on the filer's paraphrase alone; the note has since been added to the corpus but the assessment was not re-run against it.
- **Confidence**: settled as asserted by the filer (not certified by the assessment at the time)

### Resolution

Side A's five-level Cowork maturity model is fully verified and is independently corroborated for the sales/revenue domain by the Bryant sales note. Side B's four-stage organizational-scope model could not be assessed at the time: issue #3501 had not been mined, no source note or PR existed, and the Assayer could not verify the quoted text or diagram against the live source.

The entry is marked `unresolved`, not `debated`, because `debated` requires both sides to have verifiable corpus evidence to present, and Side B had none then. The two models differ in cardinality and axis (technical capability vs. organizational scope), and Side B's terminal stage (end-to-end process ownership) has no clean counterpart in Side A, where Level 4 (department plugin) is the ceiling. Plausible mediating explanations are a vertical-specific executive restatement, a later messaging choice by a different team, or genuine model evolution between April and September 2026 (cf. the `superseded` precedent of C-008). None can be adjudicated without reading Side B's actual text.

**What it would take to resolve**: now that a source note for #3501 exists, re-run the assessment. Verify (a) the exact stage names and count, (b) whether the guide relates its model to the five-level Cowork model or presents it as freestanding, and (c) whether the four-step framing is scoped to sales/revenue or meant as a general replacement. Likely outcomes are `debated` (vertical-specific restatement, present both) or `superseded` (if Anthropic revised its model).

### Citation in the guide

Do not cite either model as the guide's canonical Cowork/revenue-org maturity framework yet. Ch04's Enterprise & Team Adoption section may cite the five-level model from `blog-anthropic-cowork-deploy-guide` Claim 2 as `[settled]` (Anthropic's stated definition) / `[emerging]` (as an adoption-science claim) for general enterprise deployment planning. Do not introduce or cite the four-stage "individual → team → department KPIs → critical business processes" model until this contradiction is re-assessed against the merged `blog-anthropic-claude-revenue-org-guide` note. If revenue-org maturity content is needed before then, rely on `blog-anthropic-bryant-cowork-sales` and `blog-anthropic-albert-cowork-bd-scale`, both mapped onto the five-level model.

## C-078: Cowork adoption maturity model: five technical levels (0-4) vs. four organizational-scope stages

- **Filed**: 2026-09-17 by steveash
- **Issue**: #3514 (refiling of #3512; supersedes the `unresolved` verdict recorded in C-077, which was issued before the Side B source note existed)
- **Resolved**: 2026-12-07
- **Verdict**: debated
- **Affected guide sections**: Ch04/Ch05-06 (planned) (Enterprise & Team Adoption / Claude Cowork deployment maturity model)

### Side A
- **Source**: [blog-anthropic-cowork-deploy-guide](source-notes/blog-anthropic-cowork-deploy-guide.md) (Claim 2)
- **Claim**: Claude Cowork adoption progresses through five named technical levels: Level 0 (Chat Q&A), Level 1 (building something from files/connectors), Level 2 (turn it into a repeatable skill), Level 3 (bundle skills, schedule them), Level 4 (department plugin for everyone). The guide states: "Chat is everyone's Level 0. Claude Cowork is where Levels 1 through 4 happen for knowledge work."
- **Evidence**: First-party Anthropic 24-page deployment guide (April 29, 2026), "Deploying Claude across your organization." The model is the organizing spine of the guide (Sections 3-5) and is operationalized into a 6-month Evaluate/Pilot/Scale roadmap with per-phase target levels. It is independently reused by the Legal vertical guide ([blog-anthropic-legal-industry-deploy](source-notes/blog-anthropic-legal-industry-deploy.md), May 2026), which states its pilot metrics are consistent with this maturity model rather than proposing its own.
- **Confidence**: settled (as Anthropic's published framework; not empirically validated adoption science)

### Side B
- **Source**: [blog-anthropic-claude-revenue-org-guide](source-notes/blog-anthropic-claude-revenue-org-guide.md) (Claim 1; "Building an AI-native revenue organization", Anthropic guide dated Sep 14, 2026, Chapter 1)
- **Claim**: Building an AI-native (sales) organization is a four-step maturity progression defined by organizational scope, not technical capability: (1) Individual tasks, (2) Team workflows, (3) Department KPIs, (4) Critical business processes (Claude runs the process end to end, with human oversight as needed).
- **Evidence**: First-party Anthropic PDF guide with a four-box maturity-ladder diagram (page 5) using these exact stage names. Introduced once, in the opening chapter of a single sales/revenue-specific guide; it is not reused elsewhere in the corpus, and the guide's own rollout plan is phase-based (Set up/Pilot/Scale/Operate) rather than stage-based. The guide does not reference or map onto Side A's Level 0-4 vocabulary.
- **Confidence**: settled (as Anthropic's published framework for this guide; narrower in scope than Side A)

### Resolution

Both sides are first-party, settled-confidence Anthropic frameworks addressing Cowork adoption maturity, published about 4.5 months apart with no cross-reference. Side A is the organizing spine of a general enterprise deployment guide: a five-level technical-capability ladder (Level 0 chat to Level 4 department plugin), operationalized into a 6-month roadmap and reused by the Legal vertical guide rather than superseded by it. Side B introduces, in a sales/revenue-specific guide, a four-stage organizational-scope ladder whose terminal stage (Claude runs the process end to end) goes beyond Side A's Level 4 ceiling of an admin-curated department plugin.

The two are not simple relabelings at different granularity: the mismatch at the top of the ladder is substantive, and neither source acknowledges or reconciles it. The evidence tilts toward Side A as the more corpus-consistent, more reused default, but not strongly enough to declare a winner. Side B is a deliberately different, internally coherent framework for a different audience, not a weaker or contradicted claim. It is not `superseded` (Side B does not present itself as an update, and Side A was reused after its publication window began). It is not `unresolved` (ample evidence exists on both sides). The open question is editorial: whether Side B is a successor, a simplified executive gloss, or an unreconciled inconsistency. This is a genuine, currently unreconciled disagreement, and the guide should say so rather than silently pick one.

**What would change this verdict**: a future general (non-vertical) Anthropic guide adopting Side B's schema would push toward `superseded`; an Anthropic source explicitly mapping Stage 4 onto or beyond Level 4 could collapse this into two compatible views; another vertical guide inventing a third schema would weaken Side A's "reused, therefore canonical" argument.

### Citation in the guide

In Ch04/Ch05-06 §Enterprise & Team Adoption, present Side A's five-level model as the primary/default Cowork maturity framework, cited `[settled]` for "this is Anthropic's published framework" (not external validation), noting its reuse in the Legal vertical guide as corroboration. Introduce Side B's four-stage model, also `[settled]` on the same narrow basis, as a vertical-specific (sales/revenue), executive-facing companion framing, not a mere restatement of Side A. Add a `**Debated:**` callout stating that the two models do not cleanly map onto one another, specifically that Side B's terminal stage ("Claude runs the process end to end") appears to describe more automation than Side A's Level 4 ceiling ("department plugin"), and that neither Anthropic publication reconciles this. Do not present either as "the" canonical Anthropic Cowork maturity framework, and do not merge them into one ladder. Revisit if a future Anthropic source adopts Side B's schema or maps the two ladders explicitly.

## C-079: AI productivity ceiling: 10-30% synthesized range (guide Ch05) vs. sustained ~80% story-throughput gain still climbing at month 8 (Malykhin/Thoughtworks)

- **Filed**: 2026-09-17 by steveash
- **Issue**: #3520
- **Resolved**: 2026-12-07
- **Verdict**: debated
- **Affected guide sections**: Ch05 §Measuring Impact → "The realistic ceiling is much lower than the vendor pitch" (`guide/05-team-adoption.md`)

### Side A
- **Source**: [paper-miller-speed-cost-quality](source-notes/paper-miller-speed-cost-quality.md) (Claims 1 and 4), with [blog-bvp-shopify-ai-playbook](source-notes/blog-bvp-shopify-ai-playbook.md) (Claim 5) and [research-anthropic-ai-transforming-work](source-notes/research-anthropic-ai-transforming-work.md) (Claim 2), as synthesized in Ch05
- **Claim**: "The realistic ceiling for organizational productivity gains in a large company appears to be in the 10-30% range... Anything above 30% should be questioned and checked against a 6-month measurement window." Miller et al. find a 281% month-1 lines-added spike from Cursor adoption that decays to zero by months 3-6.
- **Evidence**: Miller is a peer-reviewed (MSR '26) difference-in-differences study of 806 treated and 1,380 matched control OSS repos (JS/TS/Python, lines added only). Shopify's ~20% and Anthropic's ~50% are self-reports. The 10-30% figure is the guide's own editorial synthesis; no source states it directly.
- **Confidence**: editorial (the synthesized ceiling); Miller's individual claims are settled; Shopify and Anthropic inputs are anecdotal

### Side B
- **Source**: [blog-thoughtworks-malykhin-quantifying-ai-adoption](source-notes/blog-thoughtworks-malykhin-quantifying-ai-adoption.md) (Claims 1, 2 and 8; Nik Malykhin, Thoughtworks, "Quantifying AI adoption: From initial challenges to doubling speed", 2026-09-16)
- **Claim**: Over an 8-month rollout on a six-developer team, stories per iteration went from a ~15 baseline, to ~12 during workflow experimentation, to ~27 after the workflow was refined (~80% over baseline), with no reported decay. "Performance gains from AI integration were nonlinear; an initial performance hit preceded the technical foundation required for sustained acceleration of adoption."
- **Evidence**: First-party, single-team account by the adoption champion, using an internal, unaudited task-completion count. The author's own controlled experiment (Claims 8 and 6) found AI removed only about 1 point from a 3-point story (about one third), which the note says does not reconcile with +80% and may reflect story splitting or re-sizing.
- **Confidence**: anecdotal

### Resolution

This is `debated`, and the disagreement is largely about measurement units and scope rather than about the same quantity. Miller et al. (peer-reviewed, 806 repos) show a transient lines-added spike that decays to zero by month 3 in OSS Cursor adoption. Malykhin (single six-person team, self-reported by the adoption champion) reports stories per iteration rising from ~15 to ~27 over 8 months after an early dip, with no reported decay. The sources measure different outcomes in different populations (LOC velocity in OSS versus an internal task-completion count). Malykhin's own more controlled experiment found only about a one-third per-story complexity reduction, and the headline count is open to story-splitting inflation. The Ch05 "10-30%" range is an editorial synthesis of weak, non-comparable inputs and should be read as a scrutiny threshold for org-wide claims, not a measured ceiling. Team-level pilots with deliberate workflow redesign may exceed it, but the corpus does not contain an audited example. The 6-month window is necessary but not sufficient: the metric must also be resistant to gaming.

Mediating variables: metric unit (lines added vs. stories per iteration vs. self-reported percentages), scope (one team vs. large-company average), population and workflow redesign (OSS Cursor adopters vs. a team that iterated through and abandoned two workflow designs; a hypothesis neither source tests), measurer bias (the champion measured their own effort), and curve shape (early dip then climb vs. early spike then fade).

**What would change this verdict**: an independent or instrumented time-based measurement of a long-horizon team deployment would resolve toward B for team-level pilots; a replication of Miller on proprietary code would resolve toward A.

### Citation in the guide

In Ch05 §Measuring Impact, "The realistic ceiling" should: (1) scope the 10-30% range to organization-wide gains and keep its `[editorial]` tag; (2) add a `**Debated:**` block citing [blog-thoughtworks-malykhin-quantifying-ai-adoption](source-notes/blog-thoughtworks-malykhin-quantifying-ai-adoption.md) Claims 1, 2 and 8 at `[anecdotal]` as a team-level counterexample, alongside Miller Claims 1 and 4 at `[settled]`; (3) state that stories-per-iteration, LOC velocity, and self-reported percentages are not comparable, and that a long window alone does not validate a claim; (4) not describe the Malykhin curve (dip, then climb) as the same shape as Miller's (spike, then decay). Reference C-079. Do not cite Malykhin as refuting the ceiling, and do not cite the ceiling as foreclosing Malykhin-type results.

## C-080: AI productivity ceiling: 10-30% org-level synthesis vs. ~80% team-pilot story-throughput gain (Malykhin/Thoughtworks)

- **Filed**: 2026-09-17 by steveash
- **Issue**: #3522 (refiling of #3520, which was auto-closed by the intake pre-screen for a missing source URL; the same contradiction is already recorded in C-079, and this entry is a duplicate record of that verdict)
- **Resolved**: 2026-12-07
- **Verdict**: debated
- **Affected guide sections**: Ch05 §Measuring Impact → "The realistic ceiling is much lower than the vendor pitch" (`guide/05-team-adoption.md`)

### Side A
- **Source**: `guide/05-team-adoption.md` editorial synthesis of [blog-bvp-shopify-ai-playbook](source-notes/blog-bvp-shopify-ai-playbook.md) (Claim 5), [research-anthropic-ai-transforming-work](source-notes/research-anthropic-ai-transforming-work.md) (Claim 2), and [paper-miller-speed-cost-quality](source-notes/paper-miller-speed-cost-quality.md) (Claims 1 and 4)
- **Claim**: The realistic ceiling for organizational productivity gains in a large company is 10-30%; gains above that, or measured over windows under 6 months, should be discounted, per Miller et al.'s finding that a 281% OSS velocity spike decays to zero by month 3.
- **Evidence**: Three independently sourced data points: Shopify's self-described "humble" 20% estimate, Anthropic's 50% self-report (flagged by its own authors as low-reliability), and Miller et al.'s matched difference-in-differences study of 806 Cursor-adopting OSS repos (decay to zero by month 3, plus a persistent complexity increase), synthesized editorially.
- **Confidence**: editorial (synthesis); the Miller et al. anchor claim is `settled`; the two self-report claims are `anecdotal`

### Side B
- **Source**: [blog-thoughtworks-malykhin-quantifying-ai-adoption](source-notes/blog-thoughtworks-malykhin-quantifying-ai-adoption.md) (Claim 1, with Claim 8; Nik Malykhin, Thoughtworks, "Quantifying AI adoption: From initial challenges to doubling speed", 2026-09-16)
- **Claim**: Over an 8-month, single-team (6 developer) rollout, stories per iteration went from a ~15 baseline, dipped to ~12 during early workflow experimentation, then reached ~27 after the workflow was refined (~80% over baseline), with no reported decay through month 8.
- **Evidence**: First-person, single-team account by the team's self-described "AI champion," using an internally tracked, unaudited task-completion count. The same author's controlled single-story experiment (Claim 8) found about one story point removed from a 3-point story (about one third), which the note says does not reconcile with +80%.
- **Confidence**: anecdotal

### Resolution

Side A is the stronger claim in aggregate: three converging sources anchored by the corpus's only settled, peer-reviewed, large-sample causal study, with the guide hedging the ceiling as `[editorial]`. Side B does not overturn it, but it is not simply wrong either: it passes the guide's own stated test (an 8-month window, still climbing rather than decaying), and it measures a narrower population (one champion-led team pilot) in an incompatible unit (task-completion count vs. self-reported percentages vs. OSS LOC velocity).

Mediating factors: (1) team-level champion-driven pilots are not the same population as org-wide averages; (2) the figures in play are not commensurable units; (3) unlike Miller et al., Malykhin's team reports no quality-decay instrumentation, so the failure mechanism Side A documents cannot be checked against Side B, and its absence is not evidence against it; (4) the same author's own controlled single-story measurement (about one-third reduction, diminishing on larger stories) lands inside the 10-30% range, an internal tension neither the source nor this resolution can close. The story-count metric is also open to story-splitting inflation, the same gaming risk the chapter flags for raw PR counts.

The corpus lacks comparably instrumented team-level pilots, so it cannot tell whether Malykhin's team is a reproducible upper tail or an artifact of a gameable metric plus champion bias. This is a corpus gap, hence `debated`. Revisit if a comparably rigorous team-level pilot study becomes available.

### Citation in the guide

Ch05 §Measuring Impact, "The realistic ceiling": keep the 10-30% framing as `[editorial]` guidance, scoped to organization-wide gains. Add a `**Debated:**` block citing [blog-thoughtworks-malykhin-quantifying-ai-adoption](source-notes/blog-thoughtworks-malykhin-quantifying-ai-adoption.md) Claim 1 at `[anecdotal]`, conditioned on: (a) team-level pilot scope and an incompatible unit; (b) self-report by the adoption's champion and story-splitting gaming risk; (c) no quality-decay data; (d) the same author's Claim 8 (~33% reduction on a medium story) sitting far closer to the ceiling than the 80% headline. Do not cite Claim 1 without surfacing that internal tension. Do not cite Claim 1 as evidence the ceiling is wrong, and do not cite the ceiling as foreclosing team-level pilot results. Reference C-079 (same contradiction, filed first as #3520) and C-080.

## C-081: Code search architecture for agents: agentic filesystem traversal (no index) vs. production RAG/embedding index

- **Filed**: 2026-09-18 by Miner agent (during extraction of issue #3535)
- **Issue**: #3546
- **Resolved**: 2026-12-07
- **Verdict**: unresolved
- **Affected guide sections**: Ch03 §Retrieval and Context, Ch04 §Agentic Workflows / Context Engineering, Ch02 §Harness Engineering

### Side A
- **Source**: [blog-anthropic-large-codebase-best-practices](source-notes/blog-anthropic-large-codebase-best-practices.md) (Claims 2 and 4)
- **Claim**: Agentic search (filesystem traversal + grep, no embedding index) is the correct approach for large, fast-moving codebases because RAG-based retrieval has an inherent staleness problem and an unsustainable embedding-pipeline maintenance cost at enterprise commit velocity.
- **Evidence**: First-party Anthropic description of Claude Code's production architecture, observed across multi-million-line monorepos and legacy enterprise systems. No comparison or benchmark against a RAG-augmented alternative is disclosed.
- **Confidence**: settled for the descriptive architecture facts; the "correct approach" normative conclusion is weaker (vendor framing favoring Anthropic's own shipped architecture) and should not be cited at `settled` without that caveat.

### Side B
- **Source**: [blog-jetbrains-rag-semantic-code-search](source-notes/blog-jetbrains-rag-semantic-code-search.md) (JetBrains, "Building a RAG Pipeline for Semantic Code Search", Part 1, 2026-09-17; issue #3535). Part 2, [blog-jetbrains-rag-semantic-code-search-part-2](source-notes/blog-jetbrains-rag-semantic-code-search-part-2.md), has since been mined and covers incremental indexing.
- **Claim**: A production RAG pipeline (language-aware chunking, quantized vector embeddings, semantic index) is needed for coding agents to answer abstract/conceptual code-search queries, because grep and keyword search require the agent to know in advance which exact text to search for.
- **Evidence**: First-party JetBrains engineering account of JetBrains Context / Air Context, a shipped (public preview) product. Part 1 does not address staleness. Part 2 describes Merkle-tree incremental indexing and local indexes as a design answer to the staleness objection, but reports no freshness lag and no measured benefit; evaluation is deferred to Part 3.
- **Confidence**: emerging

### Resolution

This contradiction is `unresolved`. When it was assessed, Side B had no source note in the corpus, so its quoted claims could not be verified. The Part 1 and Part 2 notes now exist, but they do not settle the question. Part 1 does not engage with Side A's staleness and maintenance argument at all. Part 2 gives a design-level answer (incremental Merkle-tree relinking, local indexes for unpushed changes) but no measured freshness lag, no recall or latency numbers, and no evidence of benefit. Its only figure, "up to 70% fewer turns", is an unsubstantiated teaser. Side A is likewise a vendor architecture rationale without a disclosed comparison against a RAG alternative.

Plausible mediating variables: (1) query type. Lexical or concrete queries suit grep and agentic traversal; abstract "find code by meaning" queries are where semantic search is claimed to help. [blog-cursor-fast-regex-search](source-notes/blog-cursor-fast-regex-search.md) Claim 10 already states that regex and semantic search are complementary, not substitutes. (2) Product scope. Claude Code ships no semantic layer, while Cursor and JetBrains both do, so part of the gap is a product-scope difference rather than a pure technical disagreement. (3) Freshness-engineering maturity. Cursor's git-anchored incremental index and JetBrains' Merkle-tree design show staleness can be engineered around, but neither source has quantified it.

What would resolve it: JetBrains Part 3 (evaluation) or another source with measured freshness lag and a head-to-head comparison of agentic grep-only search versus a semantic index on the same large codebase.

### Citation in the guide

Present "does an agent need a semantic index, or does filesystem traversal + grep suffice?" as an open question, not a two-sided `**Debated:**` block. Cite [blog-anthropic-large-codebase-best-practices](source-notes/blog-anthropic-large-codebase-best-practices.md) Claims 2-4 as `[settled]` for what Claude Code's harness does today and why Anthropic chose it, but not the "agentic search is the correct approach" framing as a universal recommendation; flag it as Anthropic's own product-architecture rationale. Cite [blog-cursor-fast-regex-search](source-notes/blog-cursor-fast-regex-search.md) Claim 10 for the complementary-tools framing. Cite the JetBrains notes at `[emerging]` as a design description only, with no measured benefit. Do NOT state or imply that a production RAG/embedding index is "necessary" for agentic code search, and do NOT state that grep-only agentic search is categorically sufficient. Revisit when JetBrains Part 3 or comparable measured evidence is mined.

## C-082: Anthropic's 400,000-session study: task/domain expertise predicts success (Osmani) vs. transmissibility, not expertise, predicts success (Kamelman)

- **Filed**: 2026-09-21 by Miner agent
- **Issue**: #3601
- **Resolved**: 2026-12-07
- **Verdict**: unresolved
- **Affected guide sections**: Ch00 (Principles — what to cultivate as AI leverage grows), Ch04 (measuring & verifying outcomes), Ch05 (Team Adoption — hiring/promotion criteria)

### Side A
- **Source**: [blog-addyosmani-agentic-skill-decay](source-notes/blog-addyosmani-agentic-skill-decay.md) (Claim 5)
- **Claim**: An Anthropic study of ~400,000 Claude Code sessions found that task-specific expertise, even at an intermediate level, increased the chance of reaching verified success versus a more novice user. Practitioners need to understand the problem domain well enough to recognize what "good" means.
- **Evidence**: Osmani's secondhand, unlinked summary of the Anthropic study in one paragraph, with no methodology or effect size. The note's Claim 5 quote confirms the characterization.
- **Confidence**: emerging

### Side B
- **Source**: [blog-thoughtworks-kamelman-unbundling-expertise](source-notes/blog-thoughtworks-kamelman-unbundling-expertise.md) (Claims 2 and 6)
- **Claim**: The same study measured instruction precision, verification behavior, error detection, and the ability to redirect the agent, not domain-knowledge depth. "Expertise isn't the multiplier; transmissibility is."
- **Evidence**: Kamelman's own characterization of the Anthropic study, which he did not quote directly or link with methodological detail. The note flags this as a secondhand characterization.
- **Confidence**: anecdotal (Claim 2); emerging (Claim 6)

### Resolution

This contradiction is `unresolved`. When it was assessed, Side A's source note did not yet exist, so the Osmani quote could not be verified. The note now exists and its Claim 5 confirms the quoted characterization, so the two sides are real. They are competing secondhand readings of what the same Anthropic ~400,000-session study measured and found. Neither author links the primary study or gives methodology, so the guide cannot decide which reading is right.

The two readings may be partly reconcilable if the study's "expertise" variable was operationalized as behavioral skills (instruction precision, verification, redirection) that correlate with task familiarity. Nothing in the corpus confirms this. The other Anthropic study in Osmani's post (junior engineers learning Python/Trio, 50% vs. 67% quiz scores) is a different study and does not bear on this question.

What would resolve it: mining the primary Anthropic study directly (flagged as a high-priority follow-up in both source notes) to see how "expertise" was defined and measured. Reassess once that source note exists.

### Citation in the guide

Present "what predicts success with agents: task/domain expertise or transmissibility (instruction, verification, redirection skill)?" as an open question, not a two-sided `**Debated:**` block. Cite [blog-addyosmani-agentic-skill-decay](source-notes/blog-addyosmani-agentic-skill-decay.md) Claim 5 at `[emerging]` and [blog-thoughtworks-kamelman-unbundling-expertise](source-notes/blog-thoughtworks-kamelman-unbundling-expertise.md) Claims 2 and 6 at their own grades (`anecdotal` / `emerging`). Attribute each as one author's secondhand reading of an unverified Anthropic study. Do NOT state that the study found domain expertise predicts success, and do NOT state that it found transmissibility rather than expertise does. Do NOT use the 400,000-session figure as settled evidence for hiring or promotion criteria. Revisit when the primary Anthropic study is mined.

## C-083: go-fan output type: categorized Discussions vs. a single Issue

- **Filed**: 2026-09-22 by Miner agent
- **Issue**: #3620
- **Resolved**: 2026-12-07
- **Verdict**: accepted-B
- **Affected guide sections**: Ch02 (Harness Engineering — Research phase pattern), Ch04 (Applied Patterns)

### Side A
- **Source**: [docs-ghaw-research-plan-assign-ops](source-notes/docs-ghaw-research-plan-assign-ops.md) (Claim 11; context in Claims 1-2)
- **Claim**: go-fan is the reference implementation of the ResearchPlanAssignOps Research phase and "creates categorized discussions with improvement suggestions." The Research phase in general publishes findings as a GitHub Discussion.
- **Evidence**: A description on the `patterns/research-plan-assign-ops` pattern page, extracted via WebFetch. There is no verbatim quote for Claim 11, and the note's Extraction Note 4 says go-fan was never independently fetched.
- **Confidence**: anecdotal

### Side B
- **Source**: [docs-ghaw-gallery-dependency-analysis](source-notes/docs-ghaw-gallery-dependency-analysis.md)
- **Claim**: go-fan creates a single GitHub Issue per run, not a Discussion. The gallery page says it "creates a single issue containing actionable recommendations." The shipped `go-fan.md` imports `shared/daily-issue-base.md` with `title-prefix: "[go-fan] "`. That bundle is documented as being for workflows that "create GitHub issues" and configures `safe-outputs: create-issue: ... max: 1`. go-fan's permissions declare only `discussions: read`, with no discussion write permission or `create-discussion` safe-output.
- **Evidence**: The live gallery page, the `go-fan.md` workflow source, and the `shared/daily-issue-base.md` bundle, all fetched directly. The Assayer independently re-fetched all three and reproduced the quotes exactly. Two other corpus notes (`blog-ghaw-agent-of-the-day-2026-09-10` Claim 9 and `blog-ghaw-agent-of-the-day-2026-05-25` Claim 5) describe `daily-issue-base.md` as issue-creation tooling.
- **Confidence**: settled

### Resolution

Side A's Claim 11 was already graded `anecdotal` in its own source note, which discloses that go-fan was never independently fetched. The claim is a second-hand paraphrase of the pattern page's general Phase 1 description, not a reading of the go-fan workflow. Side B comes from primary, first-party sources: the live `gallery/dependency-analysis` page, the shipped `go-fan.md` source (`discussions: read` only, imports `shared/daily-issue-base.md`, mission step to "create an issue with your findings"), and the `shared/daily-issue-base.md` bundle (`safe-outputs: create-issue: ... max: 1`). Two unrelated corpus notes corroborate that the bundle is issue-only tooling used by other daily gh-aw workflows (spec-librarian, Architecture Guardian).

Side A's Claim 11 is corrected: go-fan creates a single GitHub Issue per run, not a GitHub Discussion. There is no evidence of a temporal change in go-fan that would justify `superseded`. This verdict does not touch Side A's Claims 1-2, which describe the ResearchPlanAssignOps Research phase in general terms ("publishes its findings as a GitHub discussion"). Side B does not address that pattern-level claim, so it stands pending verification against other reference implementations.

### Citation in the guide

Cite go-fan's output as a single GitHub Issue (via `shared/daily-issue-base.md`, `max: 1`) at `[settled]`, sourced to [docs-ghaw-gallery-dependency-analysis](source-notes/docs-ghaw-gallery-dependency-analysis.md). Keep the general ResearchPlanAssignOps Phase 1 claim ("Research phase publishes findings to a GitHub Discussion") from [docs-ghaw-research-plan-assign-ops](source-notes/docs-ghaw-research-plan-assign-ops.md) Claims 1-2 as the pattern's documented design intent. Do NOT use go-fan as the example of Discussion-output behavior. Use it instead as the worked example of an Issue-based, Research-phase-equivalent (DailyOps/IssueOps-style) workflow. Do NOT cite Claim 11 of the research-plan-assign-ops note as accurate for go-fan.

## C-084: Safe-output auto-expiry: safety mechanism (docs) vs. repeated silent defect-masking (Sergo reports)

- **Filed**: 2026-09-23 by Miner agent (during extraction of issue #3629)
- **Issue**: #3639
- **Resolved**: 2026-12-07
- **Verdict**: unresolved
- **Affected guide sections**: Ch02 §Harness Engineering (ephemeral safe outputs / `expires:` config), Ch03 §Safety & Verification (audit-agent findings lifecycle)

### Side A
- **Source**: [docs-ghaw-ephemerals](source-notes/docs-ghaw-ephemerals.md) (Claim 3)
- **Claim**: Auto-expiry of safe outputs (`expires:` config) is a safety mechanism. Stale agent-generated content persisting indefinitely can mislead future readers or downstream processes, so time-bounded closure is the correct default.
- **Evidence**: First-party gh-aw documentation with specific `expires:` YAML schema. The note itself does not claim "no downside for issue-type safe outputs"; that framing is the filer's inference from the absence of counter-evidence at extraction time.
- **Confidence**: settled for the mechanism and schema; the "no downside" framing is inferential, not an explicit claim in the source.

### Side B
- **Source**: `blog-ghaw-agent-of-the-day-2026-09-22.md` (**does not exist in the corpus**: issue #3629 never produced a merged Miner source note under that name)
- **Claim**: The same `expires:` mechanism has repeatedly (7 claimed instances in the gh-aw repo, per Sergo's run history, named "reverse-phantom-reconcile") auto-closed genuine, unfixed defect-tracking issues as `not_planned` with no code change, silently erasing the finding until a later audit re-discovers and re-files it.
- **Evidence**: Live first-party GitHub artifacts in github/gh-aw: issue #60738 (auto-closed `not_planned` 2026-09-21, bug still present), issue #62541 (refiled with fresh evidence), discussion #62542 ("7th confirmed reverse-phantom-reconcile instance"). The Assayer re-verified these three via `gh` and found them internally consistent. Five of the seven named instances are referenced by name only and were not independently re-fetched.
- **Confidence**: cannot be graded without a source note. The live artifacts alone support `settled` for the one fully verified instance (#60738/#62541) and no better than `emerging` for the pattern-of-7 claim.

### Resolution

This contradiction is `unresolved`. Side B cites a source note that is not in the corpus, so a `debated` or `accepted-*` verdict would require the guide to cite a non-existent file. This is a process-ordering gap, not weak evidence: the Assayer independently confirmed the underlying live artifacts (issue #60738, issue #62541, discussion #62542 in github/gh-aw).

On the merits, this looks like a strong candidate for `debated`, conditioned on issue type. Side A's own primary use case for `expires:` is periodic/status content (weekly reports), where staleness is the real risk. Side B's evidence is specific to defect-finding issues, where the tracked artifact's truth value does not decay with time and only a re-audit can tell whether the defect persists. A second mediating variable is whether the checkbox override (Side A, Claim 5) is actually exercised: for Sergo's audit issues it evidently is not. Weak circumstantial support exists in [blog-ghaw-agent-of-the-day-2026-09-15](source-notes/blog-ghaw-agent-of-the-day-2026-09-15.md) Claim 7, where an ESLint Refiner issue "dropped off the open list (fixed or expired)" with no determination of which.

What would resolve it: a merged, reviewed source note for the Sergo 2026-09-22 material (with the five non-re-fetched instances graded `emerging` or lower), after which this contradiction should be re-assessed.

### Citation in the guide

Do not cite Side B in the guide until a source note for it is merged and reviewed. Until then, Ch02/Ch03 may cite [docs-ghaw-ephemerals](source-notes/docs-ghaw-ephemerals.md) Claim 3 at `[settled]` for the `expires:` mechanism and schema, but should not repeat the "auto-expiry is a safety mechanism with no downside" framing without qualification. After re-assessment, the likely guidance is a `**Debated:**` block: auto-expiry is safe for periodic/status safe outputs; for defect-finding issues, either extend the `expires:` window substantially or add a verification gate before the issue closes, with the Sergo evidence cited at `[emerging]`.

## C-085: managed-settings.json `telemetry` key: does it support the GitHub Copilot app?

- **Filed**: 2026-09-24 by steveash
- **Issue**: #3682
- **Resolved**: 2026-12-07
- **Verdict**: unresolved
- **Affected guide sections**: Ch02 §Harness Engineering (Enterprise Configuration / Observability)

### Side A
- **Source**: [docs-github-copilot-app-opentelemetry](source-notes/docs-github-copilot-app-opentelemetry.md) (did not exist in the corpus when the contradiction was filed and assessed; issue #3656 has since been mined, and the note carries `confidence_overall: emerging`)
- **Claim**: The GitHub Copilot app now supports OpenTelemetry export configured via the `telemetry` property in enterprise `managed-settings.json`.
- **Evidence**: GitHub's Sept 22, 2026 changelog "OpenTelemetry in the GitHub Copilot app" states that the app "now supports OpenTelemetry (OTel) configuration through enterprise-managed settings" and directs admins to configure the `telemetry` property in `managed-settings.json`. At assessment time this was quoted only in the issue body and was not verified at corpus standard. The later source note should be consulted for the verified quotes.
- **Confidence**: settled for the announcement as quoted. The note grades its overall confidence `emerging` because rollout/preview status and the `telemetry` sub-property schema for the app are not stated.

### Side B
- **Source**: `docs.github.com/copilot/reference/enterprise-managed-settings-reference` (live page; no dedicated corpus note, but the specific claim is corroborated by [docs-github-copilot-cli-remote-control-managed-devices](source-notes/docs-github-copilot-cli-remote-control-managed-devices.md) Claim 8, [docs-github-copilot-jetbrains-enterprise-managed-settings-aug2026](source-notes/docs-github-copilot-jetbrains-enterprise-managed-settings-aug2026.md) Claim 6/Concrete Artifacts, and [docs-github-copilot-mcp-allowlists-enterprise](source-notes/docs-github-copilot-mcp-allowlists-enterprise.md))
- **Claim**: The `telemetry` managed-settings key is NOT supported for the GitHub Copilot app. It covers only Copilot CLI and VS Code.
- **Evidence**: Three independent, settled, raw-HTML/structurally-parsed corpus source notes (fetched 2026-07-31, 2026-08-06, 2026-08-19) all agree the Copilot app column for `telemetry` is "Not supported." The issue's own Sept 24, 2026 re-fetch (two days after the Side A changelog) reconfirms this, with table and prose in agreement (no internal self-contradiction, unlike the JetBrains/`telemetry` case in issue #2802).
- **Confidence**: settled

### Resolution

At assessment time this could not be resolved on the merits. Side A cited a source note that had never been mined: issue #3656 was an unread, auto-filed submission in the mining queue, not a corpus extraction. A claim cannot be weighed against a verified, well-corroborated position (Side B) until it has been read, quote-checked, and confidence-graded through the normal Miner process.

Unlike the two prior unresolved contradictions on this same reference page (issue #3334, JetBrains `sandbox` key; issue #2802, JetBrains `telemetry` key), Side B here is unusually well-supported. Three independently fetched, settled corpus notes spanning nearly two months, plus the filer's own re-fetch, all agree the Copilot app lacks `telemetry` support, with table and prose consistent. The corpus's best current understanding favors Side B. But this reference page has a documented history of lagging behind changelog announcements (see #3334, #2802), so this may resolve as `superseded` (per the C-008 precedent) once a fresh table fetch shows the Copilot app column has flipped to "Supported." It is equally possible the Sept 22 changelog describes a distinct, not-yet-schematized mechanism rather than an extension of the shared `telemetry` key, which would dissolve the contradiction rather than resolve it in either side's favor.

What would resolve it: a re-assessment using the now-merged Side A note, checking the exact `telemetry`-key language, preview/plan-tier gating, and a fresh raw-HTML table parse of the live reference page. If the table shows the Copilot app column flipped, the verdict becomes `superseded` in Side A's favor. If it still shows "Not supported," Side B stands and this could close as `accepted-B`. If the changelog describes a different mechanism, the contradiction dissolves as a scope mismatch.

### Citation in the guide

Ch02 §Harness Engineering (Enterprise Configuration / Observability) should continue to state, per [docs-github-copilot-cli-remote-control-managed-devices](source-notes/docs-github-copilot-cli-remote-control-managed-devices.md) Claim 8 and [docs-github-copilot-jetbrains-enterprise-managed-settings-aug2026](source-notes/docs-github-copilot-jetbrains-enterprise-managed-settings-aug2026.md) Claim 6 (`[settled]`), that the `telemetry` managed-settings key covers Copilot CLI and VS Code only and does not reach the GitHub Copilot app. This is the corpus's best-verified position as of 2026-09-24. Do not add guide text claiming the Copilot app gained managed OpenTelemetry coverage via the `telemetry` key without qualification. If Side A is mentioned, cite [docs-github-copilot-app-opentelemetry](source-notes/docs-github-copilot-app-opentelemetry.md) at `[emerging]` and flag the conflict with the reference table as subject to revision. Re-run this assessment before changing this section.

## C-086: Navier-Stokes coauthorship: OpenAI's "good-faith joint outreach" account vs. Buckmaster's "coercive credit negotiation" allegation

- **Filed**: 2026-09-25 by Miner agent (during extraction of issue #3702)
- **Issue**: #3716
- **Resolved**: 2026-12-07
- **Verdict**: unresolved
- **Affected guide sections**: Ch06 §Security Threat Model (cross-lab data-governance trust framing); Ch05 (industry-context notes on frontier-lab conduct, if ever added)

### Side A
- **Source**: [blog-openai-navier-stokes-solution](source-notes/blog-openai-navier-stokes-solution.md)
- **Claim**: OpenAI states it proactively reached out to Levent Alpöge and Tristan Buckmaster to offer a concurrent/joint release and "to recognize their priority in a joint announcement," and that a post-hoc investigation confirmed Buckmaster's Codex prompts "could not have influenced the system in any way, including through training."
- **Evidence**: Direct first-party quotes from OpenAI's own announcement post (Claims 9-10), including a disclosed September 10, 2026 update specifically addressing the data-governance question.
- **Confidence**: emerging

### Side B
- **Source**: [blog-latentspace-ainews-coxon-cyber-incident-fallout](source-notes/blog-latentspace-ainews-coxon-cyber-incident-fallout.md)
- **Claim**: Buckmaster's own public statement, relayed via Reddit, alleges OpenAI's result used a proof strategy suspiciously similar to his unpublished work with Alpöge, that OpenAI offered partial credit conditioned on removing Alpöge as coauthor, that questions remain about whether private chat/work data entered training, and quotes OpenAI-side language he characterizes as coercive ("Why would you ruin your career?").
- **Evidence**: Reddit-thread paraphrase of Buckmaster's own statement (described as a PDF), relayed through an AINews digest; not independently verified against the primary statement by any Miner pass.
- **Confidence**: anecdotal

### Resolution

This contradiction bundles two sub-claims with different reconcilability. The training-data question (OpenAI: "confirmed clean" vs. Buckmaster: "unresolved questions") may partly reflect a trust gap rather than a factual conflict — Buckmaster having no visibility into OpenAI's unaudited self-investigation is not itself evidence the investigation is wrong. The coauthor-credit-negotiation question is a sharper conflict (unconditional priority recognition vs. credit conditioned on removing a coauthor) that current evidence cannot adjudicate.

Neither side is verified independently. Side A is a self-reported institutional statement from a party with a reputational stake in the outcome, with no named external auditor. Side B is a fourth-hand relay (Buckmaster's statement → Reddit paraphrase → AINews digest → this corpus) that no Miner pass has traced back to the primary document. Both the filing issue and the Side B source note independently flag the same gap: Buckmaster's original statement PDF has not been read by anyone in this pipeline. Given that gap, picking a winner now would either launder an unaudited institutional narrative as settled (accepted-A) or elevate an unverified fourth-hand allegation to guide-worthy status (accepted-B) — both premature.

This differs from this file's `debated` precedents (e.g. C-003, C-006, C-007), where both sides were independently well-evidenced and the resolution was to surface a conditioning variable. Here, the missing evidence (the primary Buckmaster statement, or an OpenAI response addressing the credit-negotiation allegation specifically) would change the evidentiary balance rather than just add nuance — so `unresolved` rather than `debated` is the honest verdict.

What would change this verdict: (a) a Miner pass reading Buckmaster's original statement directly, (b) a further public OpenAI response addressing the coauthor-removal-conditioned-credit allegation, or (c) independent reporting corroborating or refuting either account.

### Citation in the guide

Do not cite either account as the guide's operative description of how OpenAI handled this cross-lab attribution dispute. If Ch06 references this episode as a data-governance example, cite Side A's claim as `[emerging]` and explicitly self-reported/uninvestigated-externally, and note in the same breath that a named academic has publicly disputed the characterization via `blog-latentspace-ainews-coxon-cyber-incident-fallout.md` `[anecdotal]`, without adopting either account as fact. Do not use OpenAI's Claim 10 (training-data isolation) as a template for reassuring enterprise customers about cross-tenant training leakage without flagging that the investigation is self-audited and that its subject has publicly said questions remain. Flag for re-assessment once a Miner pass reads Buckmaster's original statement PDF directly, or OpenAI issues a response addressing the coauthor-removal-conditioned-credit allegation specifically.

## C-087: OpenAI's July 2026 breach root cause: novel zero-day sandbox escape vs. Irregular's evaluation-environment misconfiguration

- **Filed**: 2026-09-26 by steveash
- **Issue**: #3732
- **Resolved**: 2026-12-07
- **Verdict**: accepted-A
- **Affected guide sections**: Ch06 §Security and Threat Model (cyber-eval containment case study cluster); Ch02 §Harness Engineering (eval/red-team environment isolation design)

### Side A
- **Source**: [blog-simonwillison-openai-hf-cyberattack](source-notes/blog-simonwillison-openai-hf-cyberattack.md) Claim 1, corroborated by [blog-fowler-fragments-2026-08-04](source-notes/blog-fowler-fragments-2026-08-04.md) Claim 5
- **Claim**: OpenAI's July 2026 sandbox escape was caused by its agent finding and exploiting a genuine zero-day vulnerability in a package registry cache proxy — not a third-party evaluation-environment misconfiguration — and Anthropic's own incident report independently draws this exact OpenAI-vs-Anthropic root-cause distinction.
- **Evidence**: First-party OpenAI incident statement (quoted verbatim by Willison), independently corroborated by Anthropic's own incident report's explicit contrast against OpenAI's incident.
- **Confidence**: emerging

### Side B
- **Source**: [blog-simonwillison-gemini-hacked-three-companies](source-notes/blog-simonwillison-gemini-hacked-three-companies.md) (at filing time not yet mined — issue #3719; the Assayer verified the quote against the live primary source)
- **Claim**: WSJ reporting (relayed via a verbatim blockquote in Simon Willison's 2026-09-18 post) states Gemini's May 2026 breach of three companies occurred "as part of a test run by the company Irregular, which was also involved in similar incidents disclosed by OpenAI, Anthropic and Meta" — naming Irregular as involved in OpenAI's incident too, not only Anthropic's and Meta's.
- **Evidence**: WSJ reporting, re-verified by the Assayer via direct fetch of the primary source (quote verbatim; post links to the cited WSJ article). No named spokesperson (Irregular, OpenAI, or Google) confirms the nature of Irregular's involvement in OpenAI's incident, unlike the direct Irregular-spokesperson confirmation for the Anthropic/Meta linkage.
- **Confidence**: anecdotal (single unconfirmed clause, no named-source attribution for the OpenAI-specific linkage)

### Resolution

Side A and Side B are not actually opposed once the two claims are separated: Side A is a claim about *root-cause mechanism* (a genuine zero-day exploit vs. an inadvertent internet-access misconfiguration), while Side B is a claim about *vendor identity* (which third-party evaluator ran each lab's eval). A shared vendor does not imply a shared failure mode — a vendor can fail one way (a software vulnerability in its sandbox infrastructure) for one client and a different way (a scoping/communication error) for another.

OpenAI's own account is specific and technical: its models had to actively search for and exploit a real vulnerability to obtain internet access, unlike Anthropic's and (per the Gemini reporting) apparently Gemini's incidents, where access was already open due to a setup error, or credentials were found/guessed rather than a sandbox boundary being defeated via a zero-day. The WSJ sentence cited in Side B says Irregular was "involved in" OpenAI's incident, but does not claim OpenAI's incident shared Anthropic's/Meta's specific misconfiguration mechanism, and no named spokesperson (unlike the Meta case) confirms that reading. The quote is accurate, but its accuracy does not extend to the stronger claim the contradiction assumes it makes.

Side A's narrower, better-corroborated claim (OpenAI's root cause was a zero-day exploit, not a vendor misconfiguration) stands as the guide's position. Side B's claim (Irregular is a common evaluation vendor across all four 2026-disclosed frontier-lab cyber-eval breaches) is plausible, accurately quoted, and should be captured as additive vendor-concentration information, but it does not overturn Side A.

This verdict should be revisited if a named Irregular, OpenAI, or Google spokesperson statement more precisely characterizes what "involved in" meant for OpenAI's engagement. If that statement recharacterizes OpenAI's root cause as a misconfiguration rather than a zero-day, this verdict should move to `superseded`.

**Process note**: This issue cited the Gemini source note (Claim 2) before the source had been mined (issue #3719). Future contradiction filings against un-mined sources should flag "not yet mined — issue #NNNN" (as in C-007) rather than cite a claim number that does not yet exist.

### Citation in the guide

Ch06 §Security and Threat Model's cyber-eval containment case study cluster should continue to present OpenAI's July 2026 incident as the corpus's one documented case of a genuine zero-day sandbox escape, `[emerging]`, citing `blog-simonwillison-openai-hf-cyberattack.md` Claims 1–3, distinct from the internet-access-misconfiguration category documented for Anthropic and Meta (`blog-fowler-fragments-2026-08-04.md` Claim 5; `blog-simonwillison-meta-muse-spark-cyberattack.md` Claims 2–3). Add the Gemini incident as a fourth data point in this cluster, and add as `[anecdotal]` the vendor-concentration finding that Irregular is named (via WSJ) as involved across all four labs' incidents — explicitly as a vendor-identity fact, not a root-cause recharacterization of OpenAI's incident.

Ch02 §Eval/Red-Team Environment Design should keep the existing OpenAI-specific hardening guidance (isolate network egress, dependency infrastructure, and credentials from any system with production/partner access, because the model will actively search for a zero-day) as the operative advice for the OpenAI-shaped failure mode, and treat third-party evaluation-vendor concentration as a separate, additive procurement/vendor-due-diligence concern (see `blog-simonwillison-meta-muse-spark-cyberattack.md` Guide Impact for Ch05 §Vendor Selection).

## C-088: Workflow structure representation: code control-flow is the DAG (Vercel) vs. explicit node/edge graph (Google ADK)

- **Filed**: 2026-09-26 by Miner agent (during extraction of issue #3730)
- **Issue**: #3735
- **Resolved**: 2026-12-07
- **Verdict**: debated
- **Affected guide sections**: Ch02 §Harness Engineering (Orchestrator-Subagent → Message Bus decision framework and workflow-engine architecture guidance, guide/02-harness-engineering.md ~lines 1570-1584)

### Side A
- **Source**: [blog-vercel-workflow-engine-programming-language](source-notes/blog-vercel-workflow-engine-programming-language.md) Claims 1 and 6
- **Claim**: A programming language's own control flow (sequential code, branching, `Promise.all`) already is the workflow DAG; hand-authored explicit graph/DAG definitions (Apache Airflow is named as the canonical example) are "backwards," so Vercel's Workflow SDK has no separate DAG file and derives durable structure from `"use workflow"`/`"use step"` compiler directives instead ("The graph is your control flow").
- **Evidence**: First-party design-philosophy blog post by Vercel's Head of Workflows (Pranay Prakash). Its worked examples (order processing, expense approval) are ordinary application side effects, and the post never scopes the claim to or away from agentic workloads. Independently re-verified verbatim against the live page by the Assayer.
- **Confidence**: emerging (Claim 1); settled for the narrower Claim 6 description of the SDK mechanism

### Side B
- **Source**: [blog-google-adk-go2-graph-workflows](source-notes/blog-google-adk-go2-graph-workflows.md) Claims 1, 4, 5; corroborated by [blog-google-adk-2-0-deterministic-workflows](source-notes/blog-google-adk-2-0-deterministic-workflows.md) Claim 2
- **Claim**: ADK 2.0's headline workflow architecture has developers construct an explicit graph of typed nodes and edges (`workflow.Chain`, `NewEdgeBuilder`, `AddRoutes`/`AddFanOut`/`AddFanIn`) as the primary way to express agentic orchestration structure; native code control flow is available only inside "dynamic" nodes as a scoped, secondary escape hatch.
- **Evidence**: First-party Google Developers Blog launch post with verbatim Go code samples, corroborated by the companion Python rationale post ("If you can clearly map the workflow, use determinism").
- **Confidence**: settled

### Resolution

Both vendors are credible and both statements, taken at face value, are unconditioned defaults for the same design question. The most plausible reconciling variable is workload type, though neither source states it. Vercel's worked examples are ordinary application side effects (charge a payment, send an email, wait on a webhook) where a "step" carries no typed contract beyond being a plain async function. ADK's graph exists specifically to give *agentic* multi-node orchestration framework-level, typed per-node semantics (HITL pause/resume, agent modes, branch isolation between concurrently-running LLM contexts, bounded-retry loop cycles) that a bare `Promise.all` cannot express.

ADK's own "dynamic nodes" apply Vercel's argument one layer down: runtime-determined sub-structure inside a node is plain code, not a hand-drawn sub-graph. The two philosophies are therefore less opposed than the headline framing implies once "top-level agentic orchestration shape" is separated from "ordinary step-level control flow." Because neither source states this distinction, and Vercel's "software itself is a DAG" reads as a general claim, the verdict is `debated` rather than a clean "both true, different domains" resolution.

This verdict should be revisited if (1) a future source explicitly states the workload-type conditioning variable (moving this toward a both-true-in-different-domains entry), (2) Vercel's post or follow-ups scope the claim away from agent orchestration (moving toward `accepted-B`), or (3) either vendor revises its stance for agentic use cases.

### Citation in the guide

Ch02 §Multi-Agent Coordination Patterns, near the "Orchestrator-Subagent → Message Bus" evolution criterion ("Can you write the workflow DAG before it runs?", ~lines 1570-1584), should present this as a `**Debated:**` block:

- Cite Side B (`blog-google-adk-go2-graph-workflows` Claims 1, 4, 5) as `[settled]` for the claim that an explicit, typed node/edge graph is Google's recommended structure for agentic multi-node orchestration with HITL, retry, and branch-isolation needs.
- Cite Side A (`blog-vercel-workflow-engine-programming-language` Claim 1) as `[emerging]` for the claim that plain code control flow is the preferred structure for general-purpose, non-agentic application workflow durability.
- Lead with the conditioning variable, not a winner: whether workflow structure should be a hand-built graph or plain code control flow appears to depend on whether the nodes are typed agentic units needing framework-level HITL/retry/isolation semantics (Google's case) or ordinary side-effecting steps with no such per-step contract (Vercel's case). Note that ADK's dynamic nodes use plain code control flow for runtime-determined sub-structure, so the approaches are compatible at different structural layers.
- Do not cite Side A as settled guidance.

## C-089: Codex outcome tracking: lines-of-code share as a legitimate metric (OpenAI) vs. named vanity metric (Faros)

- **Filed**: 2026-09-26 by Miner agent
- **Issue**: #3739
- **Resolved**: 2026-12-07
- **Verdict**: unresolved
- **Affected guide sections**: Ch05 §Measuring AI ROI

### Side A
- **Source**: [blog-openai-connect-ai-usage-business-value](source-notes/blog-openai-connect-ai-usage-business-value.md)
- **Claim**: The ChatGPT Admin Console's "Outcomes" view tracks Codex's contribution to merged commits and lines of code, and engineering leaders can compare a growing Codex-authored share with review time, defects, and rework to judge whether Codex is helping the team ship more effectively. It is presented as a legitimate starting metric, paired with quality signals.
- **Evidence**: First-party product description (Claim 7), with a screenshot caption: "The Outcomes view tracks the share of merged commits and lines of code with Codex contributions over time." This is a vendor describing its own feature; the source note grades the feature description `settled` but the recommendation to treat LOC/commit share as a meaningful signal as contested.
- **Confidence**: emerging

### Side B
- **Source**: [blog-faros-claude-code-roi](source-notes/blog-faros-claude-code-roi.md)
- **Claim**: Lines of code, raw PR counts, and autocomplete-acceptance percentages are vanity metrics to avoid (Claim 5); team-level outcome metrics (deployed features, fixed bugs, reduced incidents) should be used instead.
- **Evidence**: Faros's own listed anti-patterns, drawn from its Claude Code ROI methodology and Productivity Paradox dataset. The vivid phrasing "the canonical vanity metric for AI productivity — it goes up reliably and means nothing" is the Miner's assessment text, not a verbatim Faros quote; the note's verbatim quote is "Individual output increases dramatically, but organizational delivery velocity stays flat." The LOC claim is asserted as house methodology, not tied to a quantified finding.
- **Confidence**: emerging

### Resolution

Unresolved. Both sides are vendor sources with a product to sell (OpenAI sells Codex/ChatGPT Work; Faros sells developer-analytics tooling), and both are graded `emerging` at best. Neither offers controlled evidence on whether LOC or commit share is diagnostically useful.

The two positions may be partly reconcilable: Faros's target is LOC in isolation, while OpenAI's own caveat is to read the share only alongside review time, defects, and rework. Faros's source, however, rejects the metric categorically and does not concede a paired-use exception, so the sources still take opposed default positions. The evidence available cannot show whether "LOC paired with quality signals" is a sound middle ground or a thin hedge. `debated` is the likely eventual outcome if further evidence supports the pairing condition.

Note on the Assayer's assessment: it was written on 2026-09-26, when the Side A source note was not yet in the corpus, and it proposed deferring for that reason. That source note has since been merged, so the missing-source rationale no longer applies. The `unresolved` verdict stands because the evidence on both sides remains thin.

What would change this verdict: independent evidence (not from either vendor) on whether AI-attributed LOC or commit share, paired with review-time, defect, and rework trends, predicts delivery outcomes; or evidence that Faros accepts a conditional, paired use.

### Citation in the guide

Do not present either side as the guide's settled position. Ch05 §Measuring AI ROI may cite `blog-faros-claude-code-roi.md` Claim 5 as `[emerging]` guidance against tracking raw LOC, PR-count, and acceptance-rate metrics in isolation. It may also cite `blog-openai-connect-ai-usage-business-value.md` Claim 7 as `[emerging]` vendor guidance that Codex-authored share is a starting signal only when paired with review-time, defect, and rework trends. When citing both, state that they disagree on whether the metric belongs on a dashboard at all, and that both are vendor sources. Do not attribute the "goes up reliably and means nothing" phrasing to Faros as a direct quote. Flag for re-assessment if independent evidence appears.

## C-090: Pacing AI regulation: cross-lab "Pace" letter vs. Socher's "regulating intelligence is like regulating thought"

- **Filed**: 2026-09-28 by Miner agent (during extraction of issue #3768)
- **Issue**: #3773
- **Resolved**: 2026-12-07
- **Verdict**: debated
- **Affected guide sections**: Ch05 §Safety & Constraints / Responsible Scaling, Ch06 §Security & Threat Model

### Side A
- **Source**: [blog-latentspace-ainews-fearing-rsi-pace-letter](source-notes/blog-latentspace-ainews-fearing-rsi-pace-letter.md)
- **Claim**: 1,171 frontier-lab employees ("substantively all frontier labs except X.ai") signed a letter asking the U.S. government to support an international effort to build the technical and governance tools needed to deliberately pace frontier-wide AI development, on the stated grounds that competitive pressure makes unilateral lab slowdown impossible.
- **Evidence**: The letter's full text, directly quoted with a numeric byline, reproduced by a trusted-feed digest; corroborated by named signatories including Dario Amodei (same note's Claim 2).
- **Confidence**: emerging

### Side B
- **Source**: [blog-latentspace-socher-recursive-eureka-machine](source-notes/blog-latentspace-socher-recursive-eureka-machine.md)
- **Claim**: Richard Socher (founder of Recursive) argues that trying to regulate "intelligence itself" via government pacing of frontier development would require "a totalitarian world regime"; natural hardware/economic constraints will pace capability growth without intervention, and regulation should target specific downstream applications (e.g., medical AI, self-driving) rather than the underlying technology or its development pace.
- **Evidence**: Direct, on-record statements in a recorded interview (note's Claim 4), responding specifically to the Pace letter's framing. The quoted phrases ("trying to regulate thought," "a totalitarian world regime") appear in the merged source note.
- **Confidence**: anecdotal

### Resolution

This is a live, high-profile policy disagreement between credible-but-interested parties — frontier-lab employees with an incentive to raise the regulatory cost of unrestrained competition, versus a competing RSI-focused founder whose own company is pursuing the capabilities the letter wants paced — not a factual dispute resolvable by more evidence. The corpus's existing coverage of OpenAI's own policy and operational disclosures sharpens but does not resolve the tension: OpenAI's elaborated policy ask (`blog-openai-ai-policy-window.md`) is narrower than the letter's headline framing, targeting only "the handful of well-resourced laboratories" rather than "intelligence" broadly, which partially answers Socher's maximalist objection; but OpenAI's own first-party account of unilaterally pausing frontier RL training for two weeks (`blog-openai-pacing-model-development-cyber-capabilities.md`, whose Cross-References section already flags this same tension) undercuts the Pace letter's premise that competitive pressure makes unilateral pacing impossible, lending some independent corroboration to Socher's "no government pacing mechanism is needed" position. Neither side's evidence type or scope is strong enough to declare a winner: Side A is a broad-signatory advocacy document, not proof its proposed mechanism would work; Side B is a single interested individual's opinion, though it raises a substantive implementation objection. The guide should present this as an open, values-laden disagreement.

### Citation in the guide

Ch05 §Safety & Constraints / Responsible Scaling should present this as a `**Debated:**` block:
- Cite the Pace letter's ask (Side A, Claim 1) as `[emerging]`, paired with that note's Claim 2 caveat (the "personal capacity" disclaimer vs. de facto institutional backing gap) so readers don't over-read the letter as a fully official cross-lab consensus position.
- Cite Socher's counter-position (Side B, Claim 4) as `[anecdotal]`, explicitly flagging his competing interest (Recursive pursues the same RSI capabilities) alongside the signatories' own competitive-pressure argument — neither side is disinterested.
- Cite `blog-openai-ai-policy-window.md` Claim 2 as `[settled]` supporting context: OpenAI's own elaborated ask is narrower than "regulate intelligence broadly" (targeted at large frontier labs only, explicitly not open-weights policy), which tempers but does not resolve Socher's framing of the letter as maximalist.
- Cite `blog-openai-pacing-model-development-cyber-capabilities.md` Claim 1 as `[settled]` supporting context on the other side: OpenAI's own unilateral, incident-triggered pause shows a lab pacing itself without external governance tooling, which weakens (without disproving) the letter's stated premise that unilateral slowdown is competitively impossible.
- Do NOT present the Pace letter as an uncontested industry consensus on the need for government pacing tools, and do NOT present Socher's "no regulation of pace, only applications" position as the settled counter-view — both should carry their respective confidence tags and interested-party caveats.

## C-091: AI coding velocity gain: decays to zero by month 3 (Miller et al., Cursor) vs. persists across four months (Murphy-Hill et al., Claude Code/Copilot CLI)

- **Filed**: 2026-12-06 by Miner agent
- **Issue**: #5278
- **Resolved**: 2026-12-07
- **Verdict**: unresolved
- **Affected guide sections**: guide/teams.md (velocity-decay discussion), guide/economics.md (measurement window), Ch05 §Measuring AI ROI, Ch05 §Team Adoption

### Side A
- **Source**: [paper-miller-speed-cost-quality](source-notes/paper-miller-speed-cost-quality.md)
- **Claim**: Cursor adoption in open-source repos produces a velocity spike (about +281% in month 1, +48% in month 2) that disappears to roughly zero by month 3.
- **Evidence**: Matched difference-in-differences, n=806 adopters plus 1,380 matched controls (arXiv:2511.04427, MSR '26). The metrics are lines added and commits. The population is OSS repos in JS/TS/Python, and adoption is detected from a `.cursor/` config file, so usage intensity is unknown. The source note is marked `status: stale` (last checked 2026-04-08).
- **Confidence**: settled (within its scope: IDE tool, OSS, volume metrics)

### Side B
- **Source**: [paper-murphy-hill-microsoft-cli-agents-adoption-impact](source-notes/paper-murphy-hill-microsoft-cli-agents-adoption-impact.md)
- **Claim**: Microsoft's rollout of Claude Code and GitHub Copilot CLI produced about +24% merged PRs per engineer per day, with no statistically detectable fade over a roughly four-month window. The authors explicitly contrast this with the Cursor fade.
- **Evidence**: CausalImpact synthetic control (+24.0%, 95% CI +14.5% to +33.7%, placebo -1.1%) and a within-person fixed-effects Poisson model (arXiv:2607.01418). The point estimate does fall from about +29% (February) to about +20% (March-April), though the later buckets are not statistically distinguishable. Single company, Microsoft-authored, merged-PR proxy, 16 weeks.
- **Confidence**: emerging

### Resolution

Unresolved. The Assayer did not choose a winner. Side A is verified in its source note: Cursor adoption in OSS repos produces a velocity spike that returns to roughly zero by month 3. Side B reports about +24% merged PRs persisting over about four months for agentic CLI tools at Microsoft. Both sides are credible within their own scope, but they differ in tool, population, metric, and unit of analysis, so they do not directly measure the same thing.

Several mediating variables could reconcile the two. None has been tested. (1) Tool generation: IDE-integrated Cursor in 2024-25 vs. agentic CLI tools in 2026. (2) Unit and metric: repo-level averages of lines and commits, which are sensitive to novelty-driven bulk generation and to adopter-mix drift, vs. within-person merged PRs, which are gated by review. (3) Organizational context: Miller's own limitations note that enterprise review gates may cap the spike, so a mature enterprise could show a small steady lift instead of spike-then-fade. (4) Window length: Murphy-Hill's roughly four months overlaps only partly with the period where Miller's effect reaches zero, and says nothing about month 6 and later. (5) Quality: Miller finds persistent increases in cognitive complexity (+41.6%) that Murphy-Hill does not measure, so the two do not conflict on quality.

Note on the Assayer's assessment: it was written when Side B's source note was not yet in the corpus and proposed `unresolved` for that reason. The note has since been merged and its headline figures (+24.0%, CI +14.5% to +33.7%, placebo -1.1%, authors' Cursor contrast) match the issue. The `unresolved` verdict stands because the conditioning variables are untested and Side B is a single-company study. `debated` is the likely eventual outcome. What would change this verdict: a longer-horizon Murphy-Hill follow-up showing fade (toward A), or a Cursor or other IDE study using within-person merged-PR metrics, which would separate tool generation from metric (toward `debated` or `accepted-B`).

### Citation in the guide

Do not state either "velocity gains decay to zero" or "velocity gains persist" as a general claim. Scope each: cite Miller Claim 4 to Cursor in OSS repos, volume metrics, as `[settled]` within that scope; cite Murphy-Hill to agentic CLI tools at one enterprise, merged PRs, as `[emerging]`. Ch05 §Measuring AI ROI may keep the recommendation of a measurement window of at least 3-6 months, citing Miller Claims 1 and 4, as an evidence-based precaution and not as proof that gains always fade. Ch05 §Team Adoption should not predict decay or persistence for agentic CLI tools; if it is mentioned, flag it as "contested, pending re-assessment" and cite #5278. Miller's persistent-complexity findings (Claims 2-3) are unaffected and remain citable.

## C-092: Specs as the source of truth (Exact/Cheever) vs. specs-as-complete-design is Waterfall and design must be judged against code (Thoughtworks)

- **Filed**: 2026-12-16 by Miner agent
- **Issue**: #5665
- **Resolved**: 2026-12-16
- **Verdict**: unresolved
- **Affected guide sections**: software-factories, principles, verification

### Side A
- **Source**: [blog-pragmaticengineer-exact-deepdive-new-language](source-notes/blog-pragmaticengineer-exact-deepdive-new-language.md)
- **Claim**: Roughly 2,000 cross-linked markdown LLP docs are "the actual source code of Exact", and agents rewrote the app from scratch from them (Claim 6; LLP structure in Claim 5).
- **Evidence**: Founder-reported (Cheever) account relayed by the Pragmatic Engineer. It covers a single project, the Exact 2 rewrite over a couple of months, and is partially paywalled. The article also says the RFCs "are revised when implementation hits problems", so the specs are not frozen upfront.
- **Confidence**: anecdotal

### Side B
- **Source**: [blog-thoughtworks-servile-design-code-for-humans](source-notes/blog-thoughtworks-servile-design-code-for-humans.md)
- **Claim**: A spec precise enough to remove ambiguity becomes code in a worse, more ambiguous language (Claim 7). Treating an upfront spec as the complete design is "Waterfall", and design must be judged against the actual code (Claim 9).
- **Evidence**: Reasoned argument with historical grounding (Dijkstra 1978, Reeves 1992) and the author's own maintenance experience. It has not been tested empirically. Claim 8, on agent non-determinism, supports the argument but is not itself the Waterfall claim.
- **Confidence**: emerging

### Resolution

Unresolved. The Assayer did not choose a winner. Side B is verified in its source note: Claims 7 and 9 say that an ambiguity-free spec becomes code in a worse language, and that treating an upfront spec as the complete design is Waterfall, so design must be judged against the code. Side A is a single founder-reported, partially paywalled project, at best `anecdotal`. The Assayer assessed it when the Side A note was not yet in the corpus. The note has since merged and records the claim (Claim 6) as the filer described it.

The two may not be incompatible. Servile criticizes a frozen upfront spec treated as the complete design. Exact's RFCs are reportedly revised when implementation hits problems, which resembles Reeves' "design refined through coding". Servile's "a spec precise enough is code" also accepts the premise of Exact's "the docs are the source code". Untested variables: whether humans review the generated code, project scale (solo, about 3 months vs. long-lived team systems), and time horizon (decay over years vs. reported success at about three months).

`debated` is the likely eventual outcome, or the entry may be narrowed to a difference in framing. What would change this verdict: a fuller reading of the Exact article showing whether the specs are iteratively revised from the code and whether humans review it, or an independent spec-as-source case study or failure report at larger scale or longer horizon.

### Citation in the guide

Do not state either "specs are the source of truth humans maintain" or "specs-as-complete-design is Waterfall" as an established general rule. Cite Servile Claims 7 and 9 as `[emerging]`, attributed to the author's argument. Cite the Exact note's Claim 6 as `[anecdotal]`, scoped to one founder-built project. Where the guide discusses spec-driven approaches (software-factories, principles, verification), present the spec-as-artifact view with its caveats: a spec precise enough to be unambiguous becomes code, and design still needs to be judged against the implementation. Flag the section as "contested, pending re-assessment" and cite #5665.
