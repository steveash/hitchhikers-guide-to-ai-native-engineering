---
source_url: https://openai.com/index/asana-browser-agent
source_type: blog-post
title: "Asana cuts model costs 76x in browser tests with GPT-6.1 Sol"
author: OpenAI (customer case study, featuring Frank Hidalgo, StackAI CTO at Asana, and Arnab Bose, CPO at Asana)
date_published: 2026-10-09
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: anecdotal
issue: "#4318"
---

# Asana cuts model costs 76x in browser tests with GPT-6.1 Sol

> An OpenAI customer story in which a coding agent (GPT-6 Astra in Codex) found that a browser agent cached its fixed prompt but not its growing page/screenshot history, then ran a 144-run study showing that history-edit policy, history budget and caching together drive cost, speed and whether the agent finishes at all.

## Source Context

- **Type**: blog-post (OpenAI customer story, published 2026-10-09). Includes a metadata block (Enterprise, North America, Technology, Codex), headline stats, charts, a model table, and a link to a "complete study" hosted on Asana/StackAI pages (not read; see Extraction Notes).
- **Author credibility**: Published by OpenAI, which has a commercial incentive to showcase GPT-6.1 Sol and Codex. Quotes come from Asana executives. The technical detail (study design, table, caveats such as "≥" lower bounds) is more specific than typical case studies, but run-level data and prompts are not in the post.
- **Scope**: One browser-agent task (collect six fields for each of 32 books from a public demo catalog), four models (three anonymized), two history budgets, six caching/screenshot policies, three repeats. Does not cover: other tasks, accuracy beyond "correct answer", prompts, the exact six policies, or the baseline's real production cost.

## Extracted Claims

### Claim 1: The browser agent cached its static prefix but not its growing history, so the history was resent at full price on every request
- **Evidence**: Finding by GPT-6 Astra in Codex after mapping the codebase and how each model request was built.
- **Confidence**: emerging
- **Quote**: "GPT‑6 Astra discovered that the agent cached its fixed instructions and tool definitions, but not the growing history of page text and screenshots it gathered, so every request resent that history at full price."
- **Our assessment**: Plausible and common in agent loops; consistent with prefix-caching guidance. Evidence is the vendor's narrative, not a trace.

### Claim 2: Per-step history edits (dropping screenshots, trimming text) defeat caching, so caching alone would not have helped
- **Evidence**: Mechanistic explanation; each edit changes the prefix.
- **Confidence**: emerging
- **Quote**: "Each edit altered the history, so caching the history alone would not have helped, and losing those facts could require the agent to revisit pages it had already read."
- **Our assessment**: Strong, transferable insight: context trimming and cache hit rate are coupled design decisions. The "revisit pages" cost is a second hidden cost of aggressive trimming.

### Claim 3: Best policy: let screenshots accumulate to 20, then cut back to the most recent one, keeping earlier history stable between removals
- **Evidence**: Winner among six policies in the 144-run study (4 models × 2 budgets × 6 policies × 3 repeats).
- **Confidence**: emerging
- **Quote**: "The best-performing policy allowed screenshots to accumulate to 20 before cutting back to the most recent one. This kept earlier history unchanged for longer stretches between removals."
- **Our assessment**: A concrete batched-eviction pattern. The threshold of 20 is tuned to one task; treat as an example, not a constant.

### Claim 4: A larger history budget (120k → 480k characters) took Sol from 3/18 runs producing an answer to 18/18, all correct
- **Evidence**: Study result on GPT-6.1 Sol.
- **Confidence**: emerging
- **Quote**: "Giving GPT‑6.1 Sol more room to retain its browsing history increased the number of runs that produced an answer from three of 18 with the smaller history budget to all 18 with the larger budget, each with the correct answer."
- **Our assessment**: Shows that a too-small budget is a reliability failure, not just a cost trade-off. Single task; budgets are in characters, not tokens.

### Claim 5: On Sol, caching plus the screenshot policy cut cost 4x ($1.97 → $0.47); each call was ~3x cheaper because 89% of input was cache reads at 5% of uncached price
- **Evidence**: Reported means of 3 runs; costs are estimates.
- **Confidence**: emerging
- **Quote**: "On GPT‑6.1 Sol alone, with the larger history budget, the new caching and screenshot policy reduced cost 4x, from $1.97 to $0.47 per run. Each call was about 3x cheaper, because 89% of the input came from cache at 5% of the uncached price."
- **Our assessment**: The cleanest, model-controlled number in the post. The 4x vs 3x gap implies runs also got shorter or needed fewer calls (not explained in the post).

### Claim 6: The headline 76x is a lower bound against the original production setup on Model B, mixing model switch and workflow changes
- **Evidence**: Baseline runs hit the step limit; footnotes mark "≥".
- **Confidence**: emerging
- **Quote**: "For Model B, the optimization reduced estimated model cost from at least $36.21 (some original runs reached the step limit before they finished) to $1.24 per run, a reduction of 29x. The optimized workflow on GPT‑6.1 Sol was 2.6x cheaper still, at $0.47."
- **Our assessment**: Decomposition: ~29x from workflow on the same model, ~2.6x from model change. The 76x headline conflates both and rests on capped baselines; cite 29x/4x for workflow effects.

### Claim 7: Runtime fell from at least 22.5 minutes to roughly four minutes
- **Evidence**: Reported run times; baseline includes capped runs.
- **Confidence**: emerging
- **Quote**: "at least 22.5 minutes on the original setup on Model B, roughly four minutes with the optimized workflow on GPT‑6.1 Sol."
- **Our assessment**: Consistent with fewer wasted steps and cheaper cached prefill; again a lower-bound baseline.

### Claim 8: A coding agent can run the optimization study end to end, including refactoring code for controlled experiments, with human selection of fixes and separate-session review
- **Evidence**: Hidalgo's account; ~1 week versus an estimated 1–2 months by hand.
- **Confidence**: anecdotal
- **Quote**: "This would have taken me one to two months by hand. With GPT-6 Astra in Codex, it took about a week: I’d set a /goal before going to bed and review the results in the morning."
- **Our assessment**: Useful as a workflow pattern (human picks 3 fixes from agent proposals; agent builds experiment harness; separate sessions review; traces recorded). Speedup is self-estimated.

### Claim 9: The code was not built for controlled experiments, so the agent first refactored it so one frontend/backend could run many differently configured workflows in parallel
- **Evidence**: Process description.
- **Confidence**: emerging
- **Quote**: "Because the code was not designed for controlled experiments, it then refactored the code so one frontend and backend could support many workflows in parallel, each with its own settings."
- **Our assessment**: Experiment-ability of the harness is a prerequisite for evaluation; a reusable lesson for Ch03.

### Claim 10: Asana plans to build cost/runtime/quality comparison into platform evals, and uses the agent to test features pre-release
- **Evidence**: Stated plans; changes released in StackAI.
- **Confidence**: anecdotal
- **Quote**: "Over time, the team plans to incorporate this testing into the platform’s evaluations, so customers and internal teams can compare cost, runtime, and answer quality when configuring their agents."
- **Our assessment**: Forward-looking claim; no evidence of delivery.

### Claim 11: Human attention, not shipping speed, is the new bottleneck
- **Evidence**: Executive opinion.
- **Confidence**: anecdotal
- **Quote**: "Shipping speed is no longer the bottleneck; human attention is."
- **Our assessment**: Opinion; consistent with themes elsewhere but unsupported here.

## Concrete Artifacts

Study design (source: OpenAI post, "From an estimated two months of research to one week" section):

```
Task:     collect six fields for each of 32 books from a public demo catalog
Models:   GPT-6.1 Sol + Model A (smaller, half price, Fall 2025)
          + Model B (original production, Summer 2026, same price as Sol)
          + Model C (updated B, Fall 2026, same price as Sol)
Budgets:  120,000 and 480,000 characters of history
Policies: six caching/screenshot policies; 3 repeats each (144 runs)
Fixes:    (1) cache browsing history (2) retain more text
          (3) remove screenshots in batches, not every step
Best:     accumulate screenshots to 20, then keep only most recent
```

Reported results (same post):

```
Model B: >= $36.21 -> $1.24 per run (29x)
Sol:     $1.97 -> $0.47 per run (4x, larger budget); 89% of input from cache at 5% price
Vs original Model B production: 76x cheaper, 5x faster (>=22.5 min -> ~4 min)
Sol answers produced: 3/18 (120k) -> 18/18 (480k), all correct
```

## Cross-References

- **Corroborates**: `blog-anthropic-prompt-caching-everything.md` Claim 3 ("static content first, dynamic content last") and Claim 4 (cache-breaking pitfalls) — here the pitfall is mid-history mutation rather than prompt/tool changes. Claim 10 there (compaction pays full uncached rate) is the same cost mechanism seen from another angle.
- **Contradicts**: None found.
- **Extends**: `blog-anthropic-session-management-1m-context.md` Claim 6 and Claim 8 (lossy compaction/trimming cost) by adding a quantified case where history trimming harms both cost and task completion.
- **Novel**: Quantified evidence for batched screenshot eviction in a browser agent; the cost decomposition (workflow 29x vs model 2.6x); a history budget that flips completion from 3/18 to 18/18; a coding agent running a controlled 144-run cost study. Related but distinct: `blog-openai-asana-codex-case-study.md` (different Asana story).

## Guide Impact

- **Chapter 04**: Add a worked example: trimming history every step defeats prefix caching; batch evictions (e.g., screenshots to 20, then cut) and size the history budget so the agent doesn't re-read pages. Cite the 4x / 89%-cache-read numbers as anecdotal, single-task.
- **Chapter 03**: Add as an eval-design example: factorial study over model × budget × policy with repeats, tracking cost, runtime and correctness together; note the lower-bound baseline caveat.
- **Chapter 02**: Note that making a harness parameterizable for parallel controlled experiments is worth the refactor; agents can do it.

## Extraction Notes

- Read the full post via raw HTML. The linked "complete study" on Asana/StackAI pages was not followed (link target was cut off in the page text); run-level data and prompts are not in the post.
- Caveats to keep: 76x is a lower bound (capped baseline runs), costs are estimated, one task only, models A/B/C anonymized, chart markers described in the page as approximate reconstructions.
- Cross-referenced claim numbers were verified against the headings in the cited notes.
