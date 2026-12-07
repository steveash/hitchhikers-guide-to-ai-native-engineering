---
source_url: https://www.thoughtworks.com/radar/techniques
source_type: blog-post
title: "Thoughtworks Technology Radar Vol. 35 (November 2026): Techniques"
author: Thoughtworks Technology Advisory Board
date_published: 2026-11
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: emerging
issue: "#5211"
---

# Thoughtworks Technology Radar Vol. 35 (November 2026): Techniques

> The Radar's technique index (45 blips: 6 Adopt, 17 Trial, 12 Assess, 10 Caution) gives ring placements and short reasoning on agent sandboxing, mutation testing, progressive context disclosure, risk-tiered oversight, instruction bloat, context compression and model-tier routing. These bear directly on guide rules about verification, context and harness design.

## Source Context

- **Type**: blog-post (Radar index page plus individual blip pages; the 13 blips below were read individually)
- **Author credibility**: Thoughtworks' Technology Advisory Board; blips reflect what its project teams report ("Our teams find..."). It is practitioner judgment, not controlled measurement.
- **Scope**: Covers the 45 technique blips. Read in full per blip: agent sandboxing, mutation testing, progressive context disclosure, risk-tiered human oversight, human-in-the-loop theater, agent instruction bloat, naive context compression, blanket frontier model usage, self-improving harness, feedback flywheel, subagents for better context management, unattended overnight agentic builds, coding harness for general-purpose agents. The other 32 blips are only listed in the index (see Artifacts). Pages have no numeric figures except where noted. Placements are opinions, and several rest on unmeasured benefit.

## Extracted Claims

### Claim 1: Agent sandboxing is now a default for all agents (Adopt), sized by risk and threat modeling
- **Evidence**: Authority/editorial. Promoted from the earlier Trial blip "Sandboxed execution for coding agents" (Apr 2026); no metrics.
- **Confidence**: settled
- **Quote**: "We now consider agent sandboxing a sensible default for all agents."
- **Our assessment**: Buy it. The scope widening from coding agents to business-system agents is the new part. The blip says "We recommend teams apply a risk-based approach to sandboxing, informed by threat modeling", which fits the Adopt placement of Threat modeling in the same volume.

### Claim 2: Mutation testing beats coverage as a measure of test quality, and matters more with AI-generated tests (Adopt)
- **Evidence**: Practitioner reasoning; named tools Stryker, Pitest, cargo-mutants. Moved Trial (Apr 2026) to Adopt. Advises targeting specific packages or incremental runs because full runs are slow.
- **Confidence**: emerging
- **Quote**: "If tests pass despite the code change, the mutation survives, revealing gaps in test coverage or assertion quality."
- **Our assessment**: Plausible and consistent with the two mutation papers in the corpus. The "perpetually green" test description (missing assertions, decoupled mocks) is a useful failure symptom of agent-written tests.

### Claim 3: Progressive context disclosure is Adopt; keep AGENTS.md lean and link to docs
- **Evidence**: Practitioner guidance; references AGENTS.md, MCP tools, Agent Skills, RAG/GraphRAG and Chroma's context-rot research. Moved Trial to Adopt.
- **Confidence**: emerging
- **Quote**: "keep your AGENTS.md lean and provide links to documentation that the agent can look up when needed"
- **Our assessment**: Agrees with HumanLayer's progressive-disclosure advice. No quantification is given; the cost and context-rot benefits are asserted.

### Claim 4: Agent instruction bloat is a Caution; convert instructions to deterministic hooks, prune per model, disclose progressively
- **Evidence**: Cites Anthropic removing over 80% of Claude Code's system prompt for its latest models "with no measurable loss" (second-hand), and arXiv 2601.20404 saying hand-written context files beat LLM-generated ones.
- **Confidence**: emerging
- **Quote**: "First, convert any instructions you can into deterministic hooks or checks."
- **Our assessment**: A strong, actionable rule (hook over prose). The 80% figure is second-hand and unverified here. It runs against "add a rule every time the agent errs" habits, but the Feedback flywheel blip (Claim 9) reconciles this by requiring removal as well as addition.

### Claim 5: Human-in-the-loop theater (Caution): approvals the human cannot realistically evaluate are accountability sinks
- **Evidence**: Editorial argument; links an "accountability sink" book reference. Recommends shifting to steering via mutation testing, property-based testing and formal modeling (TLA+, Quint).
- **Confidence**: emerging
- **Quote**: "The human approves actions, prompts or diffs they can't realistically evaluate."
- **Our assessment**: Directly challenges blanket "a human reviews everything" rules. Complements the Primeradiant claim that approving every action is poor safety. Note the geraldo note uses the same phrase for evals without an owner.

### Claim 6: Risk-tiered human oversight (Trial): review depth should match what a change could break; low-risk changes auto-merge
- **Evidence**: Teams' reported experience; references Meta's published process (arXiv 2605.30208) combining code zones with LLM change classification, which the blip calls fallible.
- **Confidence**: emerging
- **Quote**: "Low-risk changes can be auto-merged by coding agents through a continuous integration pipeline."
- **Our assessment**: The constructive counterpart to Claim 5. Trial, not Adopt, so the tiering mechanism is unsettled; the classifier's fallibility is the key risk. Matches Elliott's rule that irreversible calls keep human gates.

### Claim 7: Naive context compression (Caution) can raise real bills by breaking prompt caches and can degrade accuracy
- **Evidence**: Reasoned argument; names Headroom, RTK, Tamp. No benchmarks. Suggests compressing tool outputs while keeping references to raw data, and pruning history only at task boundaries.
- **Confidence**: emerging
- **Quote**: "reducing token counts while missing cache hits can lead to higher actual bills"
- **Our assessment**: Credible mechanism (cache prefix invalidation) but unmeasured here. Useful counterweight to token-count-as-cost thinking; pairs with Assess-ring Context profiling.

### Claim 8: Blanket frontier model usage (Caution): route routine work to smaller models, switching at natural boundaries
- **Evidence**: Authors' own experience ("We've sometimes caught ourselves..."); notes each model has its own prompt cache, and that stronger models sometimes use fewer tokens overall.
- **Confidence**: emerging
- **Quote**: "Each model has its own prompt cache, so you can also switch at natural boundaries."
- **Our assessment**: Sensible; the caveat that cheaper does not always mean fewer total tokens is worth preserving. Check against any guide advice to default to the best model.

### Claim 9: Feedback flywheel moves to Trial because harness edits are now routine, and it must remove as well as add
- **Evidence**: Placement rationale; names Backpass and Agent suggestion box. Earlier (Assess) entry said a human must stay in the loop to avoid context rot.
- **Confidence**: emerging
- **Quote**: "The flywheel needs to remove as well as add."
- **Our assessment**: The pruning requirement is the novel, practical piece. "what worked with one model may not be necessary with the next" supports re-evaluating harnesses on model change.

### Claim 10: Self-improving harness (Trial): agents analyze traces and eval feedback to modify prompts, tools and memory, under bounded experiments with regression tests
- **Evidence**: References research (Meta-Harness, VERSE, Lilian Weng's overview) and programmable harnesses (Pi extensions, Claude Code Mods, DeepSeek Harness). No results quoted.
- **Confidence**: anecdotal
- **Quote**: "We recommend bounded experiments with regression testing"
- **Our assessment**: Early; the blip itself says gains need validation. Treat as emerging direction, not a recommendation to automate harness edits.

### Claim 11: Subagents for context management (Trial): benefit is unmeasured; use two to four at a time
- **Evidence**: Practitioner accounts only; authors admit no systematic measurement.
- **Confidence**: anecdotal
- **Quote**: "We're placing the technique in Trial because its benefit hasn't been measured systematically."
- **Our assessment**: Honest hedge. "the same model with the same prompt uses subagents differently depending on the harness" is a useful caveat against portable subagent advice.

### Claim 12: Unattended overnight agentic builds (Trial) require sandboxing, specs, feedback sensors and a tested harness, because a night's output cannot be line-reviewed
- **Evidence**: Placement rationale, no metrics. One agent suffices; swarms not required.
- **Confidence**: anecdotal
- **Quote**: "A night's work can be too large a batch to review effectively line by line."
- **Our assessment**: Gives explicit prerequisites. Consistent with Claims 1, 2, 6.

### Claim 13: Teams increasingly build non-coding agents on a coding harness (Trial), trading control for a tested runtime
- **Evidence**: Observations of Thoughtworks teams; names Claude Agent SDK, Codex SDK, OpenCode, Pi. Warns of coding-oriented defaults and token cost.
- **Confidence**: emerging
- **Quote**: "the trade-off is less control in exchange for a runtime that's already been tested extensively"
- **Our assessment**: Real trend; guardrail differences (Pi leaves them to extensions) matter for security reviews.

## Concrete Artifacts

```
Ring placements, Technology Radar Vol. 35 techniques index (thoughtworks.com/radar/techniques)
Adopt (6): Agent sandboxing; Mutation testing; Path-to-production mapping; Post-quantum cryptography; Progressive context disclosure; Threat modeling
Trial (17): Agent plugin marketplace; Agent-maintained knowledge bases; Anchoring coding agents to a reference application; Coding harness for general-purpose agents; Feedback flywheel; Graph-grounded codebase reasoning; Grilling; Interactive visual plans with agents; Managed agents runtime; Open-weight models; Risk-tiered human oversight; Self-improving harness; Small language models; Stateful guardrails; Subagents for better context management; Toxic flow analysis for AI; Unattended overnight agentic builds
Assess (12): Agent pipeline responsibility; Agent suggestion box; Context profiling; Enterprise harness; Foundation models for structured data; Harness quality evaluation; Local coding models; MITRE ATLAS; Production-aware coding agents; Programmatic tool calling; Semantic review of AI-edited prose; Tests as data over tests as code
Caution (10): Agent instruction bloat; Agent skill cognitive surrender; AI-accelerated shadow IT; AI-driven documentation sprawl; Blanket frontier model usage; Coding throughput as a measure of productivity; Human-in-the-loop theater; Meat proxy; Naive context compression; Stacked pull requests
```

```
Risk-tiered oversight tiers (paraphrase of blip): riskiest/hardest-to-reverse changes -> humans apply; intermediate -> human review; low-risk -> auto-merge via CI. Tier assignment via codebase zones and LLM change classification.
```

## Cross-References

- **Corroborates**: `blog-humanlayer-writing-a-good-claude-md` (Claim 8, progressive disclosure; Claim 7, keep it short) on Claims 3-4; `blog-primeradiant-external-sandboxes-coding-agents` (Claim 3, manual approval of every action is a poor safety mechanism) on Claim 5; `blog-thoughtworks-elliott-judgment-checkpoints` (Claim 6, irreversible calls keep human gates; Claim 7, gates stay forever or are cut on instinct) on Claim 6; `blog-thoughtworks-geraldo-harness-is-a-product` (Claim 3, harness decays into configuration debt; Claim 8, "human-in-the-loop theater") on Claims 4, 5, 9; `blog-thoughtworks-moore-singleton-mahajani-best-model-stop-being-best` (Claim 1, model choice not one-and-done) on Claim 8; `paper-sun-swe-mutation-reliable-test-suites` and `paper-zhao-coverage-mutation-llm-tests-replication` on Claim 2.
- **Contradicts**: None filed. Claim 4's "convert to hooks, prune per model" and Claim 3's lean AGENTS.md are in tension only with any guide advice to keep accumulating rules; no existing source note opposing them was found. Not verified against `CONTRADICTIONS.md` beyond a title search of open contradiction issues.
- **Extends**: `blog-green-sandboxing-rogue-agents` (sandbox limits) with a default-for-all-agents stance; `blog-thoughtworks-sonawane-context-rot-in-ai-agents` and `research-wasnotwas-context-compaction` on compression costs (Claim 7).
- **Novel**: Ring placements as a dated Vol. 35 snapshot; the cache-breaking cost argument against compression; model-tier switching at cache boundaries; "overnight builds" prerequisites; the 2-4 subagents guideline; the removal requirement for flywheels. Issue #5212 (coding agent swarms, Caution) is a separate blip not mined here.

## Guide Impact

- **Chapter verification**: Add mutation testing as an Adopt-level check on agent-written tests (Claim 2), and distinguish human review that can be genuinely judged from theater (Claims 5-6).
- **Chapter context**: Note that instruction files should be lean with deterministic hooks replacing prose rules, and that compression should be judged on cache hits and accuracy, not token count (Claims 3, 4, 7).
- **Chapter harness**: Cite the feedback flywheel's "remove as well as add" and re-evaluate harness on model change (Claim 9); mark self-improving harnesses as emerging (Claim 10).
- **Chapter delegation**: Subagent context-protection guideline of 2-4, flagged as unmeasured (Claim 11); model-tier routing (Claim 8).
- **Chapter guardrails/security**: Sandbox as default for all agents, risk-sized (Claim 1).

## Extraction Notes

- The index page was fetched, then 13 blip pages. The fetch tool summarizes pages and limits quote length, so quotes are short fragments taken as reported by the tool; the Assayer should spot-check against the live pages.
- The 32 other blips were not read individually; they are listed only. Several (Context profiling, Harness quality evaluation, Stateful guardrails, Agent skill cognitive surrender, Coding throughput as a measure of productivity) merit follow-up issues.
- The "over 80% of Claude Code's system prompt" figure and arXiv IDs are second-hand claims within the blips; not independently verified.
