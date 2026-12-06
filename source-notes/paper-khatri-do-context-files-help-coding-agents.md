---
source_url: https://aclanthology.org/2026.realm-1.5/
source_type: paper
title: "Do Context Files Help Coding Agents? A Two-Agent Ablation Study on Real Repositories"
author: Prakhar Khatri
date_published: 2026-10-29
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: emerging
issue: "#5188"
---

# Khatri (REALM 2026): Do Context Files Help Coding Agents?

> A pre-registered, two-agent ablation (Claude Code and Codex, 288 evaluated runs) finds that how AGENTS.md/CLAUDE.md context is injected does not measurably change correctness, that the real file never rescues a near-miss, and that the null is explained by failures of implementation skill rather than missing repository knowledge.

## Source Context

- **Type**: paper (peer-reviewed workshop paper, Proceedings of the Second Workshop for REsearch on Agent Language Models (REALM 2026), pp. 57-67, ACL Anthology 2026.realm-1.5; single author, independent researcher). Read from the full PDF (the landing page carries only the abstract). Code, data and analysis are released at github.com/codeprakhar25/context-files-coding-agents.
- **Author credibility**: Independent researcher, no institutional affiliation. The methodology is unusually self-critical (pre-registered arms, equivalence testing, explicit "not a powered equivalence claim", 8 enumerated limitations, released SQLite data). The paper's Ethics Statement says an AI assistant was used for drafting and scaffolding, with results verified against released data.
- **Scope**: 3 Python repositories (pdm, firebase-admin-python, opshin), 17 tasks mined from merged PRs (15 shared by both agents, 2 Codex-only), agents claude-sonnet-4-6 and gpt-5.5, 3 repeats per cell. It covers naturalistic style/architecture/convention AGENTS.md files only. It does NOT test purpose-built task-specific context, other languages, large monorepos, or a CLAUDE.md that imports AGENTS.md.

## Extracted Claims

### Claim 1: Context-injection strategy does not measurably move correctness on either Claude Code or Codex
- **Evidence**: Three pre-registered arms (NONE, ALWAYS ON, SELECTIVE), within-task paired design, hidden gold tests from the merged PR (SWE-bench Tier-C style). Claude (15 tasks): NONE 53.3% (24/45), ALWAYS ON 55.6% (25/45), SELECTIVE 55.6% (25/45), omnibus p=1.000. Codex (17 tasks): 58.8% (30/51), 56.9% (29/51), 52.9% (27/51), omnibus p=0.66. Largest Codex gap 5.9pp, largest Claude gap 2.3pp.
- **Confidence**: emerging
- **Quote**: "Context strategy does not measurably move correctness on either agent (bounded to ≤10–15pp via descriptive equivalence testing, not a powered equivalence claim: our design’s minimum detectable effect exceeds 30pp)."
- **Our assessment**: Credible as a "no large effect" finding in this setting, but the author is right to disclaim it: with 15-17 tasks the study could only catch ≥30pp effects reliably (57% power at 30pp). Read it as "no evidence of a large benefit", not "proven zero".

### Claim 2: The null is not just a floor/ceiling artifact — it holds on tasks with dynamic range
- **Evidence**: On 4 Codex-borderline tasks (17-67% baseline pass rate, 12 runs per strategy) NONE passed 7/12 (58%), ALWAYS ON 5/12 (42%), SELECTIVE 5/12 (42%). The author notes the omnibus permutation test is "close to mechanical" at p=1.00 because floor/ceiling tasks leave little variance to permute.
- **Confidence**: emerging
- **Quote**: "context injection does not help even where the design has power to detect an effect."
- **Our assessment**: Directionally useful, but 12 runs per arm is far too small to detect anything but a huge effect, so the "has power" wording is generous. The direction (NONE >= context) matches the manipulation-check trend (Claim 4).

### Claim 3: Leaving the repository's real AGENTS.md in the workspace for the agent to discover (as-deployed) also shows no effect
- **Evidence**: NATURAL arm, Codex only, 51 runs: 32/51 = 62.7% (Wilson CI 49.0-74.7%) vs 58.8% NONE. NATURAL matched NONE on 15 of 17 tasks; the 2 differing tasks (firebase 906, 932) were diff-overlap scored. Paired deltas (Appendix C): NATURAL−NONE +3.9pp [0.0, +9.8]; vs ALWAYS ON +5.9pp; vs SELECTIVE +9.8pp [+3.9, +17.6], sign p=0.062. Ran three months later on codex-cli 0.154 vs 0.137, so correctness only.
- **Confidence**: emerging
- **Quote**: "ordinary discovery of a real context file behaves like no context file at all"
- **Our assessment**: This is the condition practitioners actually run, so it matters most. Caveat: the NATURAL arm used a different agent build, and the one contrast near significance (vs SELECTIVE) runs in favor of context, though SELECTIVE was the weakest arm.

### Claim 4: Manipulation check — across 36 cells and both agents, the real AGENTS.md never converts a near-miss to a pass
- **Evidence**: Two near-miss tasks chosen by the authors as most "convention-related" (opshin 554, firebase 907), 3 strategies × 3 repeats × 2 agents. Codex 907: 0/3·0/3·0/3; Claude 907: 2/3 (NONE)·1/3 (ALWAYS ON)·0/3 (SELECTIVE); 554 is 0/3 everywhere. 554's base commit predates its repo's AGENTS.md, so its ALWAYS ON cells injected nothing — the evidence "rests mainly on 907". The author declines to claim a general downward effect (single task, n=3).
- **Confidence**: anecdotal (one effective task)
- **Quote**: "no condition converts a near-miss to a pass"
- **Our assessment**: Good design instinct (proves the manipulation was live, not inert) but the evidence is thin: effectively one task. The non-positive trend on 907 is a flag, not a finding.

### Claim 5: Agents fail on implementation skill (feature design, pattern choice, exact wiring), not on missing repository knowledge a context file could supply
- **Evidence**: Qualitative triage of four near-miss failures (1-4 failing gold tests): opshin 510 built a union-expansion optimization with a correctness bug ("engineering precision"); firebase 907 implemented reactive retry instead of proactive auth-token refresh ("architectural pattern choice"); opshin 554 "knew the V3 rule (from the code) but miswired the check"; opshin 593 needed type-narrowing through isinstance + assert ("deep type-system reasoning"). The author flags it as "a qualitative reading of four cases, not a quantified claim."
- **Confidence**: anecdotal
- **Quote**: "None of these four cases isolate a knowable-fact gap that an AGENTS.md could fill; they instead read as implementation skill—feature design, pattern selection, exact wiring—rather than missing repository-private knowledge."
- **Our assessment**: Plausible mechanism, selected from the failures most likely to flip, which is the right place to look. n=4 and author-judged, so treat as hypothesis. It aligns with the independent practitioner synthesis in Osmani's note (see Cross-References).

### Claim 6: Context files can change process (how the agent works) even when correctness is unchanged — dose-dependent on opshin, but exploratory
- **Evidence**: On opshin, whose AGENTS.md warns "the full test suite takes >20 minutes", Claude's blind full-suite pytest runs per cell fell NONE 3.67 → ALWAYS ON 2.44 → SELECTIVE 1.67, and wall-clock 2689s → 2066s → 2032s (~24% lower). Fewer full-suite runs on 3 of 4 tasks (p=0.25, n=4; task 605 ran counter). Firebase showed the opposite direction (+82s); Codex duration was flat. Post-hoc, not part of the Holm-corrected family.
- **Confidence**: anecdotal
- **Quote**: "Stripped of the AGENTS.md warning, the agent repeatedly runs the slow full suite; given the warning, it runs targeted tests instead."
- **Our assessment**: The most actionable nuance: operational warnings (slow suites, expensive commands) are the one kind of content with an observable effect. Single repo, n=4, not significant — a hypothesis to test, as the author says.

### Claim 7: The selective (on-demand wiki) strategy's cache-token reduction is an artifact of delivery mechanics, not a capability gain
- **Evidence**: Claude SELECTIVE used significantly fewer cache-creation tokens than NONE (13/15 tasks lower, p=0.002, pHolm=0.024). Directional but non-significant: cache-read (p=0.064), ALWAYS ON vs SELECTIVE duration (p=0.064). Claude read a wiki file in 30/45 SELECTIVE runs (66.7%, 58 reads) vs 0/93 in controls. Codex efficiency flat (tool calls 32/32/32, tokens and duration ±3.8%). Caveat: the splitter left duplicated wiki section files (up to ~10× pdm, ~18× firebase).
- **Confidence**: emerging
- **Quote**: "the footprint difference follows from the delivery mechanics, not from context making the agent more capable."
- **Our assessment**: Sensible: a short retrieval hint in the system prompt is cheaper than re-presenting the whole file each turn. Supports progressive disclosure as a cost lever, not a quality lever.

### Claim 8: Task difficulty bands are agent-specific (Spearman ρ=0.75), a candidate explanation for contradictory prior context-file studies
- **Evidence**: Across 15 shared tasks, ρ=0.75 (95% bootstrap CI [0.42, 0.93], p=0.001; Pearson r=0.77); 6 tasks borderline for exactly one agent, 6 differ in floor/ceiling status. Example: pdm#3790 borderline for Claude only (1/3·2/3·1/3 vs Codex 0/3 throughout); pdm#3769 borderline for Codex only. Borderline set calibrated on Codex gives Claude mostly floor/ceiling tasks. Offered as a hypothesis since Lulla/Gloaguen task sets were not available.
- **Confidence**: emerging
- **Quote**: "ablation studies must screen tasks per agent; a borderline set calibrated on one agent gives another agent mostly floor/ceiling tasks, where no manipulation can show an effect."
- **Our assessment**: Strong, general eval-design lesson independent of the context-file question. The reconciliation of prior work remains speculative.

### Claim 9: The efficiency gain reported by Lulla et al. likely reflects injection mechanics, since Gloaguen et al. found the opposite sign on cost
- **Evidence**: Author's reconciliation argument (§5.3): Lulla reports lower runtime/output tokens (Codex-family); Gloaguen reports context files "increase inference cost by over 20%"; sign depends on setup, hence mechanics rather than capability.
- **Confidence**: anecdotal (inference by the author, untested)
- **Quote**: "injection mechanics, not agent capability, driving these numbers in either direction depending on setup."
- **Our assessment**: A reasonable hypothesis but not tested here; we have only Gloaguen as a corpus note, not Lulla.

### Claim 10: Detecting a 10pp context effect needs ~120-200 tasks; more repeats barely help
- **Evidence**: Monte Carlo power analysis: at n=17, reps=3, a 30pp effect is caught only 57% of the time; raising reps 3→10 lifts power for Δ=15pp only from 13% to 58%.
- **Confidence**: emerging
- **Quote**: "Task-level variance dominates: scaling requires more tasks, not more repeats."
- **Our assessment**: Directly useful for anyone running harness/instruction ablations internally: add tasks, not repeats. It also tells us how much weight any 10-20 task internal A/B can bear.

### Claim 11: Claude Code does not auto-load AGENTS.md (it reads CLAUDE.md), so as-deployed comparison across agents is not symmetric
- **Evidence**: Section 3.3 and Limitation 4: documented and "confirmed by direct test on claude-code 2.1.267". NATURAL arm therefore Codex-only. A CLAUDE.md that imports the file (as pdm ships) is an untested condition.
- **Confidence**: settled (documented behavior, directly tested)
- **Quote**: "Codex CLI reads AGENTS.md natively, whereas Claude Code reads CLAUDE.md and never auto-loads AGENTS.md"
- **Our assessment**: Consistent with the corpus's AGENTS.md-vs-CLAUDE.md redirect guidance (C-002). Version-pinned (2.1.267), so re-check if behavior changes.

### Claim 12: Turn-count effort classifiers are non-portable across agents (Codex emits one turn.completed per session)
- **Evidence**: A classifier splitting on turns≥30 labeled every Codex task "trivial"; eight genuinely high-effort tasks (18-51 tool calls, 410-1220s) were dropped until reclassified on tool calls.
- **Confidence**: settled (concrete, reproducible instrumentation bug)
- **Quote**: "turn-based metrics are non-portable across agent architectures."
- **Our assessment**: Small but concrete failure report relevant to any cross-agent eval or telemetry harness.

## Concrete Artifacts

```
Table 1 (Khatri 2026, §4.1): pass-rate by strategy and agent
Strategy     Claude (15 tasks)   Codex (17 tasks)
NONE         53.3% (24/45)       58.8% (30/51)
ALWAYS ON    55.6% (25/45)       56.9% (29/51)
SELECTIVE    55.6% (25/45)       52.9% (27/51)
NATURAL      n/a                 62.7% (32/51)
Omnibus p    1.000               0.66
```

```
Table 2 (Khatri 2026): Claude on opshin, blind full-suite pytest runs per cell
Strategy     Full-suite runs/cell   Duration (s)
NONE         3.67                   2689
ALWAYS ON    2.44                   2066
SELECTIVE    1.67                   2032
```

```
Injection mechanics (Khatri 2026, §3.4)
Claude Code (claude-sonnet-4-6): claude --print --bare --output-format stream-json ; context via --append-system-prompt ; $6/run cap
Codex CLI (gpt-5.5): codex exec --json ; context prepended to user prompt (no system-prompt flag) ; 120-turn watchdog
Strategies: NONE (file removed) / ALWAYS ON (full AGENTS.md in system prompt each turn) / SELECTIVE (wiki/*.md split by section + retrieval hint) / NATURAL (file left in workspace, Codex only)
```

## Cross-References

- **Corroborates**: `paper-gloaguen-agentsmd-effectiveness.md` (Claims 2, 3, 10) — Gloaguen finds no significant effect on correctness and ~20% cost increase; Khatri independently confirms the correctness null on a different task set and explicitly cites it. `blog-addyosmani-audit-agent-files.md` (Claims 6 and 7) — Osmani already cites this paper (as an arXiv preprint, arXiv:2607.27250) and draws the same "facts, not judgment" scoping rule; this note provides the primary-source figures and caveats. `blog-humanlayer-writing-a-good-claude-md.md` (Claim 6, Claim 8) — keep the file lean and route detail via progressive disclosure; Khatri's SELECTIVE cost result supports the cost side of that advice.
- **Contradicts**: None filed. Gloaguen's Claim 2 (developer-written files, ~+4% success on AGENTbench) differs in magnitude from Khatri's near-zero, but Gloaguen itself reports that no single repository shows a significant effect (its Claim 10), and Khatri's equivalence bound (≤10-15pp) contains +4pp, so the two are compatible rather than opposed. Differences in agent, benchmark and file type are conditioning variables. The tension with guide text that strongly recommends instruction files is a framing issue for the Smith, not a source-vs-source contradiction.
- **Extends**: `paper-gloaguen-agentsmd-effectiveness.md` — adds injection-strategy variation (always-on vs selective vs as-deployed), a manipulation check, and the agent-specific-difficulty hypothesis.
- **Novel**: (1) an as-deployed arm showing discovered AGENTS.md ≈ no file; (2) the manipulation probe and failure-mode triage mechanism; (3) agent-specific borderline difficulty (ρ=0.75) as an eval-design pitfall; (4) the power-analysis result that ~120-200 tasks are needed for 10pp; (5) the turn-count classifier portability bug; (6) the verified claim that Claude Code does not auto-load AGENTS.md (v2.1.267).

## Guide Impact

- **Chapter harness (`guide/harness.md`)**: The guide already references this paper via the Osmani note. Where it recommends AGENTS.md/CLAUDE.md, cite the primary source and temper the claim: in this study, generic style/architecture context files showed no measurable correctness benefit (bound ≤10-15pp, MDE >30pp); recommend scoping files to operational facts (slow suites, expensive commands, generated files) where the only observed benefit was process efficiency (Claim 6).
- **Chapter context (`guide/context.md`)**: Add progressive disclosure / selective retrieval as a cost mechanism (Claim 7: lower cache-creation tokens, no correctness change), explicitly not as a quality lever. Note that Claude Code reads CLAUDE.md not AGENTS.md (Claim 11).
- **Chapter verification (`guide/verification.md`)**: Add eval-design guidance: screen tasks per agent (Claim 8), add tasks rather than repeats (Claim 10), and include a manipulation check so a null is not mistaken for an inert treatment (Claim 4).

## Extraction Notes

- Fetched the PDF via the ACL Anthology (`2026.realm-1.5.pdf`) and extracted text locally with pypdf; read all 11 pages including appendices. Quotes were checked against the extracted text and contain no line-break hyphenation artifacts.
- The Prospector's headline figures (288 runs, 17 tasks, 3 repos, ≤10-15pp, ρ=0.75) all verified against the paper. The paper's own limitations (MDE >30pp, 3 Python repos, injection-channel asymmetry, model-version snapshot of claude-sonnet-4-6 / gpt-5.5, single-task manipulation check) are why confidence is `emerging`, not `settled`.
- Osmani's note says Claude "responded by running more targeted tests"; the paper's version is the dose-dependent reduction in blind full-suite runs on opshin only (Claim 6), a narrower finding than the blog implies.
- Lulla et al. (arXiv:2601.20404) has no note in the corpus; not followed up.
