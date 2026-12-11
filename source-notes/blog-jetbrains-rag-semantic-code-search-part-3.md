---
source_url: https://blog.jetbrains.com/ai/2026/12/building-a-rag-pipeline-for-semantic-code-search-a-developer-diary-and-field-notes-2/
source_type: blog-post
title: "Building a RAG Pipeline for Semantic Code Search: A Developer Diary and Field Notes (Part 3: Agent Integration and Evaluation)"
author: Kirill Shcherbakov and Alisa Malakhova (JetBrains)
date_published: 2026-12-10
date_extracted: 2026-12-11
last_checked: 2026-12-11
status: current
confidence_overall: emerging
issue: "#5542"
---

# Building a RAG Pipeline for Semantic Code Search — Part 3: Agent Integration and Evaluation

> Final installment of JetBrains' Air Context series: how a semantic-search CLI is wired into Claude Code, Codex and Junie CLI (instructions, prefetch hook, explorer subagent, session hooks), plus the evaluation design and a single aggregated "up to" result (68% fewer turns, 59% lower latency, 48% lower cost) on private JetBrains repos, with no per-benchmark numbers published.

## Source Context

- **Type**: blog-post (JetBrains AI blog, 2026-12-10; Part 3 of 3; follows `blog-jetbrains-rag-semantic-code-search.md` and `blog-jetbrains-rag-semantic-code-search-part-2.md`)
- **Author credibility**: JetBrains engineers describing a shipped product ("it is already included with your JetBrains AI subscription"). Vendor-authored and vendor-run evaluation on private code; not independently reproducible.
- **Scope**: Agent integration design, search policy, per-agent defaults, evaluation framework (retrieval track and end-to-end track), metric definitions, and one headline aggregate. It does NOT publish per-benchmark tables, run counts, model versions, resolve-rate values, or the baseline agent configuration. Page contained no charts extractable as text; if figures existed they were not captured.

## Extracted Claims

### Claim 1: Merely exposing a semantic-search command is not enough; agents either ignore it or loop on broad queries
- **Evidence**: Authors' experience tuning integrations across three agents; no frequencies given.
- **Confidence**: emerging
- **Quote**: "Without that guidance, agents typically fall into one of two failure modes: They ignore semantic search completely, or they overuse it by repeatedly issuing broad queries instead of reading the code returned by their first search."
- **Our assessment**: Credible and useful failure taxonomy for any new retrieval tool added to an agent harness; unquantified.

### Claim 2: Claude Code skipped search in many tasks despite strong instructions, whereas Codex searched almost always; a prefetch hook fixes this by deciding before turn one
- **Evidence**: "In our test runs" observation; no skip rate given.
- **Confidence**: anecdotal
- **Quote**: "In our test runs, Codex searched in almost every task when instructed to, whereas Claude Code skipped search in many tasks, even with strong instructions."
- **Our assessment**: Notable evidence that written instructions are an unreliable way to make an agent adopt a tool, and that deterministic hooks are the stronger lever. Agent/model versions unspecified, so may not hold for later releases.

### Claim 3: The prefetch hook runs a toolless model call to write up to three queries, runs them in parallel, and injects results into the first prompt
- **Evidence**: Mechanism description.
- **Confidence**: emerging
- **Quote**: "The agent starts with relevant code already in its context instead of deciding whether to search."
- **Our assessment**: Concrete, reusable pattern (retrieval before the first turn, once per session, may choose not to search). No ablation isolates its effect on turns or cost.

### Claim 4: A prescribed search policy ("one semantic bootstrap followed by local navigation") with an explicit skip list prevents both failure modes
- **Evidence**: Policy description; skip cases are exact file/symbol known, file already open, and non-discovery tasks (tests, Git, known config, diff review).
- **Confidence**: emerging
- **Quote**: "The ideal pattern is simple: one semantic bootstrap followed by local navigation."
- **Our assessment**: Positions semantic search as a complement to grep/read, not a replacement. Supports a hybrid reading of the RAG-vs-agentic debate.

### Claim 5: A context-explorer subagent keeps exploration out of the main context and returns file/line references, snippets and a confidence assessment
- **Evidence**: Design description; enabled by default for Codex, opt-in for Claude Code and Junie.
- **Confidence**: emerging
- **Quote**: "keeping intermediate exploration out of the main agent’s context."
- **Our assessment**: Extends Part 2's capped sub-agent. Codex notes: instructions must account for asynchronous subagent spawning and waiting.

### Claim 6: More integration components do not monotonically improve the agent; each must earn its token and latency cost per model/harness
- **Evidence**: Per-agent defaults differ (table below); tool-watching hooks left opt-in because reminders can add overhead.
- **Confidence**: emerging
- **Quote**: "These components do not form a simple ladder where turning everything on automatically produces a better agent."
- **Our assessment**: Good counter to "turn on every extension point"; consistent with lean-config advice elsewhere in the corpus. No ablation data shown.

### Claim 7: End-to-end headline: with Air Context, agents used up to 68% fewer turns, up to 59% lower latency, up to 48% lower execution cost, while preserving patch quality and resolve rates
- **Evidence**: Same agent with/without tool on SWE-bench-style tasks (26 IntelliJ monorepo tasks of 500k–1.2M files; 73 multi-file tasks on other private repos) plus Code Localization and 247-question Q&A. Multiple runs per task, count unstated.
- **Confidence**: anecdotal (vendor-run, aggregate maxima only)
- **Quote**: "Across the SWE-bench-style and Q&A benchmarks described above, Air Context reduced agent turns by up to 68%, latency by up to 59%, and execution cost by up to 48%."
- **Our assessment**: Resolves the Part 2 "up to 70%" teaser into a (slightly lower) figure but only as best-case across benchmarks. The "preserved patch quality and resolve rates" claim is asserted in the conclusion with no numbers, effect sizes or variance. The three maxima may come from different benchmarks/agents, so they cannot be read as a joint outcome. Median or typical gain is unknown.

### Claim 8: Evaluate software-engineering gains on private code, because agents recall public repo paths from pretraining
- **Evidence**: Authors observed baseline agents citing real repo paths/classes in first tool calls on public IntelliJ Community and SWE-Bench Pro tasks, sometimes the files needing edits.
- **Confidence**: emerging
- **Quote**: "This suggests that the agents were relying on memorized training data rather than genuine codebase exploration."
- **Our assessment**: Important methodological point about contamination: public-repo benchmarks understate the value of navigation tools. Flip side: private-only results cannot be checked by outsiders, and the authors' own post admits public evaluation "would dramatically underestimate" the effect, which is a convenient framing for a vendor.

### Claim 9: Indexing cost is reported separately and amortized over 100 tasks
- **Evidence**: Metric definition; no indexing cost value is published.
- **Confidence**: emerging
- **Quote**: "we amortize the one-time indexing cost across 100 tasks, giving us a realistic baseline without assigning its full cost to every task."
- **Our assessment**: Right accounting idea, but the headline 48% is stated as "execution cost"; the indexing-inclusive figure is never given, so the net economic benefit is unverified. The 100-task horizon is a choice that favors the tool for small teams only if they run that many tasks per index.

### Claim 10: Patch quality is measured beyond pass/fail with API reuse, bloat ratio, risk safety (0–4), practice alignment (1–5, median of 5 judges), relative taste (1–5, median of 5 judges), plus exploration precision
- **Evidence**: Metric definitions only; no values.
- **Confidence**: emerging
- **Quote**: "Exploration precision measures how much of what the agent read was needed for the fix."
- **Our assessment**: A reusable evaluation rubric for harness changes. LLM-judge metrics are unvalidated here.

### Claim 11: Retrieval is evaluated separately (Code Localization, 1,953 instances, 5k–69k-file repos, Recall@K) from end-to-end agent runs, and both are used as dev-time regression gates
- **Evidence**: Dataset description; a fast curated agent gate catches prompt/hook regressions "in minutes".
- **Confidence**: emerging
- **Quote**: "The first tells us whether we retrieve the right code. The second tells us whether finding that code actually helps an agent solve problems faster and cheaper."
- **Our assessment**: Two-track eval (component vs. end-to-end) is a transferable practice. No Recall@K values are published.

### Claim 12: Integration is delivered as an idempotent, scope-selectable (user/project) bundle with a diagnostic command
- **Evidence**: CLI flags and commands listed.
- **Confidence**: settled (shipped, documented behavior)
- **Quote**: "Setup is idempotent: Running it again updates the Air Context-managed configuration while preserving unrelated settings."
- **Our assessment**: Project-scope install writes config into the repo for review and sharing; useful model for distributing agent tooling to a team.

## Concrete Artifacts

Install command (source: Part 3, "Integrating Air Context with agents"):

```
jbcontext setup-agent \
  --agent <claude|codex|junie> \
  --auto \
  --scope <user|project>
```

Default bundle per agent as of jbcontext CLI 0.9.23 (source: Part 3 table, reproduced):

```
Component                 Claude Code  Codex      Junie CLI
Instructions              CLAUDE.md    AGENTS.md  AGENTS.md
Prefetch hook             Enabled      N/A        N/A
context-search skill      Opt-in       Opt-in     Opt-in
context-explorer subagent Opt-in       Enabled    Opt-in
Session indexing hooks    Enabled      Enabled    Enabled
Tool-watching hooks       Opt-in       Opt-in     Opt-in
MCP                       Opt-in       Opt-in     Opt-in
Execution-policy rules    N/A          Enabled    N/A
```

Four-step search workflow (source: Part 3, "The search policy"):

```
1. Run one broad jbcontext search using a natural-language description.
2. Open and read at least one returned file.
3. Continue exploring nearby code using direct reads and exact local search.
4. If another semantic search is necessary, narrow its scope (-p <directory> in CLI, pathFilter via MCP).
```

Metrics: Recall@K = relevant files found in the top K results / total relevant files. Reported aggregate: turns up to -68%, latency up to -59%, execution cost up to -48%. Benchmarks: 1,953 Code Localization instances; 26 IntelliJ monorepo SWE tasks; 73 multi-file private tasks; 247 monorepo Q&A questions.

## Cross-References

- **Contradicts:** Contradiction C-081 (code search architecture for agents: agentic filesystem traversal vs. production RAG/embedding index; issue #3546) already covers this. This post is first-party measured-ish evidence for the RAG side against `blog-anthropic-large-codebase-best-practices.md` (Claim 2: agentic search rather than RAG; Claim 4: no embedding pipeline or centralized index to maintain). No new contradiction filed; no verdict picked. Conditioning note: JetBrains' gains are on 500k–1.2M-file private repos with a hybrid policy (semantic bootstrap, then grep/read), so the two positions may differ less than framed.
- **Corroborates**:
  - `blog-jetbrains-rag-semantic-code-search-part-2.md` (Claim 9 capped-step retrieval sub-agent, Claim 10 sub-agent context isolation) via Claim 5 here.
  - `blog-anthropic-large-codebase-best-practices.md` (Claim 12: subagents split exploration from editing) via Claim 5 here.
  - `blog-cursor-fast-regex-search.md` (Claim 10: semantic and regex search are complementary) via Claim 4 here.
- **Extends**: `blog-jetbrains-rag-semantic-code-search-part-2.md` (Claim 12 left the "does it help the agent?" question and the "up to 70% fewer turns" teaser to Part 3; this post supplies the "up to 68%" aggregate, still without methodology detail). `blog-jetbrains-rag-semantic-code-search.md` (Part 1) series completed.
- **Novel**: (a) prefetch-hook pattern with toolless query-writing call; (b) agent-specific finding that Claude Code under-invokes a new tool while Codex over-invokes; (c) memorization/contamination argument for private-code evaluation; (d) amortized-indexing cost metric; (e) exploration-precision metric; (f) per-agent default bundle table.

## Guide Impact

- **Ch04 (context engineering) / Ch02**: In the RAG-vs-agentic-search discussion (tied to C-081), add this as the first vendor-published end-to-end comparison favoring a semantic tool, labeled `anecdotal`/vendor-run: "up to" maxima only, private repos, no per-benchmark numbers, indexing-inclusive cost not stated. Recommend the guide present a hybrid (one semantic bootstrap then exact local navigation) rather than declaring a winner.
- **Ch02 (harness engineering)**: Add the lesson that instructions alone do not reliably make an agent adopt a new tool (Claim 2), and that a pre-first-turn prefetch hook is a deterministic alternative. Add that each integration component should be justified per agent (Claim 6).
- **Evaluation chapter (if any; otherwise Ch04)**: Add the contamination caveat (Claim 8): public-repo benchmarks may understate navigation-tool value because models memorize paths; and the amortized indexing cost metric (Claim 9).
- **Smith note**: Update guide text citing Part 2's "up to 70%" teaser to the Part 3 figure ("up to 68% fewer turns") and keep the caveat.

## Extraction Notes

- WebFetch returned HTTP 403; fetched with curl into an isolated directory (HTTP 200) and converted to text. Quotes copied from that text; curly apostrophes preserved.
- Read the full post; no linked sub-pages followed (GitHub repo JetBrains/context is referenced but not load-bearing).
- The triage comment asked to record "limitations the post itself states". The post states only the private-code rationale (Claim 8); the vendor-run and "up to" caveats are the Miner's assessment, not statements in the post. Likewise the triage's "resolve rate ... 500k to 1M+ files" matches the post (500,000–1.2 million).
- Cross-reference claim numbers were verified against headings in the cited notes (Anthropic Claims 2, 4, 12; Cursor Claim 10; Part 2 Claims 9, 10, 12). C-081 confirmed present in CONTRADICTIONS.md as resolved/unresolved.
- Confidence `emerging`: first-party and detailed on integration design, but results are aggregate maxima without data.
