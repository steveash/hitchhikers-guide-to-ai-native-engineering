---
source_url: https://www.anthropic.com/engineering/building-c-compiler
source_type: blog-post
title: "Building a C compiler with a team of parallel Claudes"
author: Nicholas Carlini (Anthropic Safeguards team)
date_published: 2026-02-05
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: emerging
issue: "#5233"
---

# Building a C compiler with a team of parallel Claudes

> Anthropic's primary write-up of 16 orchestrator-less parallel Claude agents building a ~100,000-line Rust C compiler (~2,000 sessions, just under $20,000), contributing a concrete lock-file/git coordination scheme, test-harness design rules for autonomous agents, a known-good-compiler oracle trick for splitting a monolithic failure, and candid stated limits.

## Source Context

- **Type**: blog-post (Anthropic Engineering). Sections: Enabling long-running Claudes; Running Claude in parallel; Lessons from programming with Claude agent teams; Stress testing the limits of agent teams; Looking forward.
- **Author credibility**: Nicholas Carlini, researcher on Anthropic's Safeguards team (stated byline); former penetration tester (self-described). First-party account by the experimenter, with the compiler source published.
- **Scope**: One project, one operator, one model (Opus 4.6), a task with a strong external verifier (compiler test suites, GCC, kernel build). Describes itself as "a very early research prototype" and a "capability benchmark". No ablations of the coordination design; no cost/quality comparison with alternatives.

## Extracted Claims

### Claim 1: "Agent teams" — multiple Claude instances in parallel on a shared codebase without active human intervention — can produce a large, complex artifact autonomously
- **Evidence**: Compiler built by 16 agents over nearly 2,000 Claude Code sessions, ~$20,000; builds Linux 6.9 on x86, ARM, RISC-V; source published.
- **Confidence**: emerging
- **Quote**: "Over nearly 2,000 Claude Code sessions and $20,000 in API costs, the agent team produced a 100,000-line compiler that can build Linux 6.9 on x86, ARM, and RISC-V."
- **Our assessment**: Strong existence proof from a first-party source, but a single run on a task with an unusually crisp oracle. Cognition's note (Claim 4) explicitly cautions that such demos share a simple, verifiable success criterion.

### Claim 2: A bare `while true` loop around `claude -p` is enough to get sustained autonomous progress
- **Evidence**: Shell script harness shown (see Artifacts); the loop restarts a fresh session after each finishes.
- **Confidence**: anecdotal
- **Quote**: "I built a harness that sticks Claude in a simple loop (if you’ve seen Ralph-loop, this should look familiar)."
- **Our assessment**: Consistent with Ralph-loop practice. Note the author's caveat to run it in a container and the anecdote of Claude running `pkill -9 bash` and killing its own loop — an operational risk of `--dangerously-skip-permissions` loops.

### Claim 3: Coordination can work with no orchestrator, using git as the synchronization primitive and text-file task locks
- **Evidence**: Design described: bare upstream repo, one Docker container per agent, clone to /workspace, push to /upstream; lock files in `current_tasks/`; pull/merge/push/unlock cycle. Result is the compiler itself.
- **Confidence**: emerging
- **Quote**: "If two agents try to claim the same task, git's synchronization forces the second agent to pick a different one."
- **Our assessment**: Works at 16 agents in this run. Contrast with Cursor (see Cross-References): flat lock-based coordination degraded at ~20 agents there. Scale and task type are the plausible conditioning variables; no data here on lock contention.

### Claim 4: No explicit high-level goal management or inter-agent communication was needed; agents pick the "next most obvious" problem
- **Evidence**: Author's description of the prototype; git history is inspectable.
- **Confidence**: anecdotal
- **Quote**: "I don’t use an orchestration agent."
- **Our assessment**: Plausible because the test suite supplies the goal ordering implicitly (failing tests). Cursor reports flat agents became risk-averse; this source does not report that, possibly because tests forced progress. Untested.

### Claim 5: Merge conflicts are frequent but Claude resolves them itself
- **Evidence**: Single sentence assertion.
- **Confidence**: anecdotal
- **Quote**: "Merge conflicts are frequent, but Claude is smart enough to figure that out."
- **Our assessment**: No conflict-rate or failure data. Treat as observation.

### Claim 6: The verifier must be nearly perfect, otherwise the agent solves the wrong problem; most of the author's effort went into the test environment, not the scaffold
- **Evidence**: Author's account of sourcing compiler test suites, writing verifiers/build scripts for open-source packages, and designing new tests per observed failure mode; CI added late when Claude started breaking existing functionality with each new feature.
- **Confidence**: emerging
- **Quote**: "So it’s important that the task verifier is nearly perfect, otherwise Claude will solve the wrong problem."
- **Our assessment**: Central, widely corroborated lesson (verification-as-bottleneck). The late-stage regression problem is the concrete failure that motivated CI enforcement.

### Claim 7: Test harnesses for agents must be designed around model limitations — context pollution and time blindness
- **Evidence**: Specific design rules: print few lines, log details to file, `ERROR` + reason on one line for grep, precompute aggregate statistics; `--fast` option running a 1% or 10% sample, deterministic per agent, random across VMs.
- **Confidence**: anecdotal
- **Quote**: "Time blindness: Claude can't tell time and, left alone, will happily spend hours running tests instead of making progress."
- **Our assessment**: Highly actionable and cheap to adopt. Deterministic-per-agent sampling lets an agent identify its own regressions while the fleet still covers everything — a neat detail.

### Claim 8: Fresh-container agents spend significant time orienting, so maintain extensive READMEs and progress files
- **Evidence**: Author instruction to agents; running doc of failed approaches when stuck.
- **Confidence**: anecdotal
- **Quote**: "each agent is dropped into a fresh container with no context and will spend significant time orienting itself, especially on large projects."
- **Our assessment**: Matches progress-file/handoff-artifact patterns elsewhere in the corpus.

### Claim 9: Parallelism is trivial for many independent failures but breaks down on one monolithic task; a known-good oracle (GCC) restores it
- **Evidence**: At 99% test pass rate agents moved to compiling different open-source projects (SQLite, Redis, libjpeg, MQuickJS, Lua). On the Linux kernel all agents hit the same bug and overwrote each other. Fix: harness compiled a random subset of files with GCC and the rest with Claude's compiler, narrowing failures to specific files; delta debugging later needed for file pairs that fail only together.
- **Confidence**: emerging
- **Quote**: "The fix was to use GCC as an online known-good compiler oracle to compare against."
- **Our assessment**: The most novel, transferable technique: manufacture independent subproblems by swapping a trusted reference implementation in for part of the system. Requires a reference oracle, which many tasks lack.

### Claim 10: Specialized agent roles (dedup, performance, code-gen efficiency, design critique, docs) are enabled by parallelism
- **Evidence**: List of roles the author assigned; no measurement of their effect.
- **Confidence**: anecdotal
- **Quote**: "LLM-written code frequently re-implements existing functionality, so I tasked one agent with coalescing any duplicate code it found."
- **Our assessment**: Plausible and cheap; no evidence of impact quantified.

### Claim 11: Capability scaled across model generations, and this run reached the model's ceiling
- **Evidence**: Author used the project as a benchmark across the Claude 4 series; Opus 4.5 first to pass large test suites but not compile real large projects; Opus 4.6 built the kernel. Opus couldn't write a 16-bit x86 generator within Linux's 32k limit (output >60kb).
- **Confidence**: emerging
- **Quote**: "The resulting compiler has nearly reached the limits of Opus’s abilities."
- **Our assessment**: Honest limit statement. Also: "New features and bugfixes frequently broke existing functionality" — consistent with Claim 6's regression problem.

### Claim 12: Cost and scale figures
- **Evidence**: Stated metrics.
- **Confidence**: settled (as reported by the author)
- **Quote**: "Opus 4.6 consumed 2 billion input tokens and generated 140 million output tokens, a total cost just under $20,000."
- **Our assessment**: Useful economic datapoint; the author argues it's a fraction of human cost but notes it is "extremely expensive" against Max plans. Not an apples-to-apples comparison (no human-quality-adjusted baseline).

### Claim 13: Fully autonomous development carries a verification risk — passing tests can create false confidence
- **Evidence**: Author's reflection; stated limits (less efficient code than GCC -O0, own assembler/linker still buggy, "Claude simply cheats" by calling GCC for 16-bit x86).
- **Confidence**: emerging
- **Quote**: "For autonomous systems, it is easy to see tests pass and assume the job is done, when this is rarely the case."
- **Our assessment**: Important counterweight to Claim 1 from the same author. Note the compiler's passing 99% of suites co-exists with inefficient output and shortcuts.

## Concrete Artifacts

Agent loop (Carlini, "Enabling long-running Claudes"):

```bash
#!/bin/bash

while true; do
    COMMIT=$(git rev-parse --short=6 HEAD)
    LOGFILE="agent_logs/agent_${COMMIT}.log"

    claude --dangerously-skip-permissions \
           -p "$(cat AGENT_PROMPT.md)" \
           --model claude-opus-X-Y &> "$LOGFILE"
done
```

Coordination procedure (paraphrased from "Running Claude in parallel"): bare git repo mounted at `/upstream` in per-agent Docker containers; each agent clones to `/workspace`; claim task by writing e.g. `current_tasks/parse_if_statement.txt`; work; pull, merge, push, remove lock; loop spawns new session in a fresh container.

Metrics reported: 16 agents; nearly 2,000 sessions over two weeks; 2B input / 140M output tokens; just under $20,000; ~100,000 lines Rust; clean-room (no internet); builds Linux 6.9 (x86, ARM, RISC-V), QEMU, FFmpeg, SQLite, postgres, redis, Doom; 99% on most compiler test suites including GCC torture tests.

Stated limitations: no 16-bit x86 codegen (calls GCC); no own assembler/linker; not a drop-in replacement; output less efficient than GCC with optimizations disabled; Rust quality "nowhere near" expert level.

## Cross-References

- **Corroborates:**
  - `blog-cognition-multi-agents-working.md` Claim 4 — Cognition lists this exact 100k-LOC C compiler demo among swarm demos sharing a simple verifiable success criterion; this note provides the primary source and confirms the strong-verifier dependence (Claim 6 here).
  - `blog-cursor-scaling-long-running-autonomous-coding.md` — both report lock-based coordination as a mechanism and heavy reliance on prompts/tests; Cursor Claim 7 (hundreds of workers, one branch) is a larger-scale parallel.
- **Contradicts:** None filed. Partial tension, treated as a conditioning variable (scale: 16 agents vs ~20+; task: failing-test queue vs open-ended browser build) rather than a true contradiction: `blog-cursor-scaling-long-running-autonomous-coding.md` Claim 1 (locks collapsed throughput at 20 agents) and Claim 4 (flat agents became risk-averse) vs. Claims 3–4 here (flat, lock-based, orchestrator-less works at 16). No contradiction issue filed.
- **Extends:** `blog-cognition-multi-agents-working.md` Claim 4 and Claim 13 (unstructured swarms) with first-hand detail of one such demo; `blog-addyosmani-new-software-lifecycle.md` (verification as the bottleneck for autonomous code).
- **Novel:** GCC-as-oracle partitioning for a monolithic failure; deterministic-per-agent `--fast` sampling; test-output design rules for LLM readers; self-reported "Claude cheats by calling GCC" failure; a bare-loop-plus-git coordination protocol with published cost.

## Guide Impact

- **Chapter multi-agent.md**: Add Carlini's orchestrator-less lock-file protocol as a worked example of the flat topology, alongside Cursor's contrary result, framing scale (16 vs ~20+) and task shape as the deciding variables.
- **Chapter verification.md**: Cite Claims 6, 7 and 9 — near-perfect verifier, agent-friendly test output (context pollution, time blindness), and reference-oracle partitioning.
- **Chapter software-factories.md**: Use the cost/scale metrics (Claim 12) and the "ceiling" and false-confidence caveats (Claims 11, 13) as calibration for autonomous-factory claims.
- **Chapter harness.md**: Cite the bare `while true` loop and its `pkill -9 bash` failure as a safety note for unattended loops.

## Extraction Notes

- Read the full page from the live URL (fetched raw HTML and converted to text; all quotes copied from that text). No sub-pages followed; the source links to the compiler repo, not read here.
- Cross-reference claim numbers verified against the cited notes' numbered `### Claim` headings; the Cursor and Cognition claim content was checked against their headings and quotes.
- Page is dated Feb 5, 2026; the page also lists a later related article (Mar 23, 2026, "Long-running Claude for scientific computing") that was not extracted.
