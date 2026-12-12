---
source_url: https://cognition.com/agent-memory-repo
source_type: docs
title: "Agent Memory Repo (open spec)"
author: Cognition
date_published: unknown
date_extracted: 2026-12-12
last_checked: 2026-12-12
status: current
confidence_overall: anecdotal
issue: "#5566"
---

# Agent Memory Repo (open spec)

> Cognition's open spec for agent memory as a git repo of Markdown notes: a short `MEMORY.md` index, one-line entries with `[source: ...]` metadata, `[[path]]` cross-links, and a periodic "dreaming" consolidation agent, with git as the conflict layer for parallel writers.

## Source Context

- **Type**: docs (vendor-published open spec and landing page; Cognition, maker of Devin)
- **Author credibility**: Cognition builds Devin and originated the spec. It is vendor material, and no measured results are given.
- **Scope**: Covers the memory loop, dreaming, repo layout, entry and metadata format, cross-links, multi-repo composability, and two illustrative walkthroughs (a swarm debugging case and a saved SQL query). It does not cover retrieval quality, scale limits, security or prompt injection, access control, or any benchmark.
- **Date**: The page shows no publication date. Its examples use dates in 2026 (e.g. `2026-09-03`, `2026-10-15`), so it is very likely after the 2025-12-01 cutoff. This is inferred and not confirmed. A page-source search found no date metadata.

## Extracted Claims

### Claim 1: Memory should be a repo-backed loop of clone, search/follow links, update, push after every edit
- **Evidence**: Spec description only. Four numbered steps, no measurements.
- **Confidence**: anecdotal
- **Quote**: "Update entries as the agent learns, with no human in the loop."
- **Our assessment**: A clear, simple protocol. The "no human in the loop" and "push after every edit" choices trade review for freshness. Nothing here covers poisoned or wrong memories.

### Claim 2: The entry point `MEMORY.md` must be short, loaded every session, and link out to everything else
- **Evidence**: Normative statement plus a sample `MEMORY.md` with one fact and an `## Index` of `[[links]]`.
- **Confidence**: emerging
- **Quote**: "Agents load it at the start of every session, so keep it short: include only what every session needs, plus links to everything else."
- **Our assessment**: Matches Claude Code's own auto-memory design (an index with on-demand topic files; see docs-claude-code-memory-and-instruction-files Claim 9). Two vendors converging on the same index-plus-topic-files shape is mild corroboration.

### Claim 3: Each entry is a single-line bullet with inline `[key: value; ...]` metadata, recommended keys `source` and `added`
- **Evidence**: Format spec and examples such as `[source: https://example.com/sessions/102; added: 2026-09-03]`.
- **Confidence**: emerging
- **Quote**: "Metadata uses [key: value; key: value]. Keys are open."
- **Our assessment**: The useful idea is provenance per fact: a link back to the session that produced it. That is what lets a later agent "check sources to resolve contradictions" (Claim 5). One-line entries also keep diffs and merges line-granular (Claim 6). The cost is that every writer must attach a resolvable session link, which not every harness can supply.

### Claim 4: Cross-links use `[[path]]` from the memory root, and each fact should live in one place
- **Evidence**: Format spec with examples such as `[[projects/payments]]` and `[[metrics/autocomplete_keep_rate.sql]]`.
- **Confidence**: emerging
- **Quote**: "Keep information in one place and link to it elsewhere. Update links when moving or renaming files."
- **Our assessment**: A single-source-of-truth rule is sound and cheap to adopt. Root-relative paths make links stable across clones. Link rot on rename is acknowledged but left to the agent.

### Claim 5: A dedicated periodic "dreaming" agent both adds cross-session patterns and cleans up memory (merge duplicates, remove outdated entries, resolve contradictions against sources)
- **Evidence**: Description only. The trial instructions state "Automatic startup and scheduled Dreaming are not included", so the dreaming loop is not part of the local trial.
- **Confidence**: anecdotal
- **Quote**: "Merge duplicates, remove outdated entries, and check sources to resolve contradictions."
- **Our assessment**: Same consolidation idea as OpenAI's dreaming (blog-openai-chatgpt-memory-dreaming Claim 3) and Anthropic's (blog-anthropic-managed-agents-dreaming-outcomes Claim 1). This one is distinctive in that contradiction resolution is tied to the per-entry `source` links. There is no evidence it works, and no description of how a dreaming agent avoids deleting correct facts.

### Claim 6: Git is the conflict-detection layer when parallel agents write the same memory repo
- **Evidence**: Swarm walkthrough with four agents writing `findings.md` and `questions.md`. Illustrative, not measured.
- **Confidence**: anecdotal
- **Quote**: "When two agents edit the same line, git rejects the second push, and that agent reads both versions before writing one."
- **Our assessment**: Reasonable and reuses existing tooling. It resolves textual conflicts, not semantic ones: two agents can append contradictory lines and git merges them cleanly. Contrast with docs-ghaw-repo-memory-ledger-specification Claim 8, which handles concurrency by keeping multiple DAG heads and converging by identity, not by locking.

### Claim 7: A shared message-board folder (README rules, findings, questions, per-agent notes, shared benchmark script) lets a swarm solve a problem no single agent could
- **Evidence**: A worked example with invented numbers: p99 falls from 2.4 s to 310 ms. It is a constructed narrative, not an experiment.
- **Confidence**: anecdotal
- **Quote**: "No agent could have found this alone."
- **Our assessment**: Treat the layout as a pattern, not a result. Useful details: a README that fixes the rules ("Measure only with ... bench.sh, so numbers compare"), a rule to record what is ruled out, and a `questions.md` for peer queries. The walkthrough is the vendor's own and the causal claim is untested.

### Claim 8: Saving non-obvious domain facts and artifacts (naming aliases, a SQL query) removes repeated explanation in later sessions
- **Evidence**: Walkthrough: the agent greps for "autocomplete", finds the alias note linking a saved SQL file, and runs it. The 31% to 24% figure is illustrative.
- **Confidence**: anecdotal
- **Quote**: "John did not explain what the feature is called in the code or how the team measures it."
- **Our assessment**: Good illustration that memory should hold runnable artifacts as well as prose. The repo "can contain Markdown notes, SQL queries, scripts, and other files". Plain grep plus links is the retrieval mechanism, with no embeddings.

### Claim 9: Memory repos compose, with one repo per person that stays separate and keeps its own ownership, permissions, and history
- **Evidence**: Alice/Bob directory diagram. A repo is cloned in only if its owner chooses to share it.
- **Confidence**: anecdotal
- **Quote**: "The repos stay separate. The agent tracks who said what and writes each memory to the right repo"
- **Our assessment**: An interesting multi-user privacy model. It depends on the agent routing writes correctly ("When the destination is unclear, the agent asks"), which is an unverified behavioral dependency. No leakage testing is described.

## Concrete Artifacts

```
# Source: https://cognition.com/agent-memory-repo (Repository layout)
memory-john/
  MEMORY.md
  team_structure.md
  using_datadog_mcp.md
  projects/
    autocomplete.md
    payments.md
    website.md
  metrics/
    autocomplete_keep_rate.sql
```

```
# Source: same page (MEMORY.md example)
# Memory: John
- John leads the product team [source: https://example.com/sessions/100]
## Index
- [[team_structure]]
- [[projects/payments]]
- [[projects/website]]
```

```
# Source: same page (entry with metadata)
- Payments and website share a 2026-10-15 launch deadline [source: https://example.com/sessions/102; added: 2026-09-03]
```

```
# Source: same page (swarm folder)
swarms/
  slow-checkout/
    README.md      <- the goal and the rules
    findings.md    <- what each agent has measured
    questions.md   <- agents ask each other
    agents/        <- one notes file per agent
    scripts/bench.sh
```

```
# Source: same page ("Try with your local agent")
devin plugins install AgentMemoryRepo/agentmemoryrepo
```

## Cross-References

- **Corroborates**: docs-claude-code-memory-and-instruction-files Claim 9 (short `MEMORY.md` index loaded each session, detail in on-demand topic files). blog-openai-chatgpt-memory-dreaming Claim 3 and blog-anthropic-managed-agents-dreaming-outcomes Claim 1 (a periodic background consolidation agent).
- **Contradicts**: None found. docs-ghaw-repo-memory-ledger-specification takes a different design (hash-chained JSONL ledger, multiple DAG heads for concurrency; its Claim 1 and Claim 8) for a different goal (integrity and security), so this is a design difference and not a contradiction. No contradiction issue filed.
- **Extends**: docs-claude-code-memory-and-instruction-files Claim 9 and Claim 11 (index plus typed topic notes) with per-entry provenance, `[[path]]` links, and multi-writer git semantics. blog-anthropic-components-of-agent-memory (not re-read for numbered claims; cited for topic overlap only).
- **Novel**: The one-line-entry-with-`[source:]` convention, `[[root-relative]]` links with a one-fact-one-place rule, git push rejection as conflict detection, a swarm message-board folder layout, and per-user composable memory repos.

## Guide Impact

- **Chapter context.md**: Add the Agent Memory Repo convention as a concrete, vendor-neutral file-based memory example (index file, one-line entries with provenance, root-relative links, single place per fact). Label it vendor-published and untested.
- **Chapter harness.md**: Note git as a memory store with push-rejection conflict detection for parallel agents, and flag that it catches textual, not semantic, conflicts.
- **Chapter ref-other-harnesses.md**: Add Devin's `agent-memory-repo` skill (`devin plugins install AgentMemoryRepo/agentmemoryrepo`), which the page also lists for Claude Code and Cursor.
- Do not carry over the swarm timing or SQL numbers as evidence. They are illustrative.

## Extraction Notes

- Read the full page (about 11k characters of text). It has no sub-pages worth following beyond the linked GitHub repo, which was not fetched.
- No publication date was found on the page. Frontmatter uses `date_published: unknown`.
- The numbers in both walkthroughs are constructed examples and are not measurements.
- Quotes were copied from the fetched page text.
