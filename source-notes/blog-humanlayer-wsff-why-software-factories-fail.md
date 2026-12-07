---
source_url: https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/wsff.md
source_type: blog-post
title: "Why Software Factories Fail, or: harness engineering is not enough (essay)"
author: Dex Horthy (HumanLayer)
date_published: 2026
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: anecdotal
issue: "#5236"
---

# Why Software Factories Fail, or: harness engineering is not enough (essay)

> Full-text essay version of Horthy's World's Fair 2026 keynote: argues lights-off factories fail because coding-agent RL rewards passing tests and never prices maintainability, and prescribes four human-led planning phases (product, architecture, program design, vertical slices) with code review restored.

## Source Context

- **Type**: Blog-post / long-form essay in a GitHub repo (`wsff.md`, ~700 lines, many embedded images and animations not readable as text). The file carries no publication date; internal references (a Hacker News edit "on July 23", a podcast "July 2026") place it around July 2026, so `date_published` is year-only.
- **Author credibility**: Dex Horthy, founder of HumanLayer, author of "12-Factor Agents", and first-hand reporter of HumanLayer's own lights-off attempt. **Disclosed commercial interest**: the opening NOTE says "I run a company (HumanLayer) building tools in the human/agent collaboration space, so what I'm gonna say below may be a tad biased", and the PS pitches HumanLayer.
- **Scope**: History of the software factory; why RL on test-pass rewards under-trains maintainability; frontier evals; the four-phase human-led workflow with concrete artifacts (call-stack trees, file-tree diffs, signatures); the vertical-slice argument; closing "theory of constraints". It has no measured data of its own; the Faros numbers are third-party and correlational (the essay says so).
- **Relationship to #5235**: This is the full-text version of the talk covered in `talk-horthy-aiewf-why-software-factories-fail.md`, which is an editorial write-up of the same keynote. Claims here that repeat that note are marked as such; new material is flagged **New vs talk note**. Treat the two as ONE source (same speaker, same argument) for corroboration purposes.

## Extracted Claims

### Claim 1: No amount of harness engineering fixes what is fundamentally a model-training problem
- **Evidence**: Argument from how RLVR and coding benchmarks are built; no experiment. Footnote 3 concedes strong models can do brilliant refactors if told to.
- **Confidence**: anecdotal
- **Quote**: "What I'm gonna try to convince you is that no amount of harness engineering or loopsmaxxing can solve what is fundamentally a model-training issue."
- **Our assessment**: The thesis. It is a causal hypothesis, not a finding. Footnote 3 ("to tell it to do that you had to understand your codebase well enough to know it needed doing") is the most honest statement of the real limit: the human supplies the maintainability judgment. Same claim as talk note Claim 1.

### Claim 2: HumanLayer's July 2025 lights-off attempt ended in a from-scratch rewrite that took one cofounder two weeks
- **Evidence**: First-hand anecdote. Timeline given: started July 2025, a first "two weeks digging through claude spaghetti", and by roughly the third such incident in November the team rewrote. Single team, single codebase, no counts of incidents or cost.
- **Confidence**: anecdotal
- **Quote**: "By the ~third time in november, we decided it would be easier to rewrite from scratch, and my cofounder spent **two whole weeks** in VS Code (not even cursor) plumbing out all the patterns by hand."
- **Our assessment**: **New vs talk note**: the rewrite and the "two weeks" figure; the talk note only has "investigate code they stopped reading". Also recorded: site down, users upset. This is one anecdote, not a measured result, and the author's incentive is to show lights-off failing. The Pragmatic Engineer note (Claim 2) gives a "four months" breakdown; same experiment, not an independent report.

### Claim 3: Agent-built codebases start to struggle after "maybe three to six months"
- **Evidence**: Author's impression only; hedged with "feels like" and "maybe".
- **Confidence**: anecdotal
- **Quote**: "at the pace we can ship now, it feels like an agent-built codebase starts to struggle after maybe **three to six months**"
- **Our assessment**: Unsourced estimate; usable only as a hypothesis for how long drift stays hidden. Consistent with the ~3-4 month failure window in his own anecdote (not independent).

### Claim 4: Models are no better at improving codebase quality over time, though better at one-off problems, and there are no benchmarks to prove it
- **Evidence**: Author's experience plus a hand-drawn chart (image) showing one-off-problem ability rising 2025 to 2026 while codebase-quality improvement barely moved. He concedes he cannot prove it.
- **Confidence**: anecdotal
- **Quote**: "I can't prove this. You can't prove it either. There are no good benchmarks for a model's ability to maintain codebase quality."
- **Our assessment**: Good epistemic honesty; the claim is an unfalsified vibe. Do not cite as a finding. The "not much better" judgment dated against July 2025 models is stale-prone.

### Claim 5: Claude Code stood out because Anthropic RL'd the model inside the harness; a harness builder who doesn't own the weights is at a disadvantage
- **Evidence**: Author's account, the SWE-Agent paper (tool-shape effects), and a cited OpenAI talk (November). Revenue figures (~$4B, "now something like ~$9B") are given without sourcing.
- **Confidence**: anecdotal
- **Quote**: "the canonically-accepted explanation is that claude code won because it was better, and that it was better because Anthropic RL'd the model **inside the harness**"
- **Our assessment**: Plausible; "canonically-accepted" is an appeal to consensus, not evidence. Do not cite the revenue figures. Same as talk note Claim 6.

### Claim 6: Test-pass rewards give no penalty for eroding maintainability, which is how try/catch-everything and lazy type casts arise
- **Evidence**: Worked walk-through of a SWE-bench Multilingual task (`fastlane__fastlane-19304`): FAIL_TO_PASS and PASS_TO_PASS, hidden test patch, model edits to test files discarded. Images of "bad code" (try/catch around JSON parse, type casts) are illustrative, not sampled.
- **Confidence**: emerging (the grading procedure is public benchmark design; "this is why models write sloppy code" is the author's inference)
- **Quote**: "How the model got to a correct answer doesn't matter. If the tests pass, we win, but there is **no penalty** for eroding codebase maintainability."
- **Our assessment**: The most checkable part of the argument and the core causal claim. The essay itself adds a caveat that benchmarks are not the RL verifiers ("Benchmarks are not verifiers"), and concedes "RL != Benchmarks", so the leap from benchmark shape to production RL reward is an assumption. Same as talk note Claim 7.

### Claim 7: The cost of bad architecture lands weeks to years later, so it cannot be backpropagated to the decision that caused it
- **Evidence**: Conceptual argument and diagrams ("no way to backprop the incident to the decision"); contrast with tests giving signal in seconds, which lets RL run millions of loops.
- **Confidence**: anecdotal
- **Quote**: "Tests give you feedback in seconds, but the cost function of bad architecture is measured in weeks, months, maybe even years"
- **Our assessment**: A clean statement of the credit-assignment problem. **New vs talk note**: the "software is discovering problems as you go, but benchmarks disclose the whole problem up front" point (image alt text) as a second reason benchmarks do not reward changeability.

### Claim 8: Maintainability has no fast oracle, so more review agents raise the floor but not the ceiling
- **Evidence**: Argument; cites SWE-Marathon, DeepSWE and Frontier Code as early attempts, noting Frontier Code runs a judge model over the diff plus a check penalizing tests that do not fail on pre-patch code. The author says "I still wouldn't bet my codebase on any of these."
- **Confidence**: anecdotal
- **Quote**: "if a model could reliably tell good code from bad, it might have written the good version to begin with"
- **Our assessment**: The "floor vs ceiling" argument is the strongest argument in the essay against "add adversarial review bots". Unverified: we did not read the three benchmark pages. Same as talk note Claim 9.

### Claim 9: Faros AI data (31.3% of PRs skip review; incidents per PR +242.7%) is correlational, not a smoking gun
- **Evidence**: Faros "AI acceleration whiplash" report via two screenshots: +25% review comments, +22.7% longer comments, +31.3% PRs skip review; incidents per PR +242.7%, monthly incidents +57.9%, bugs per developer +54%. The essay's own caveat is that it is correlation.
- **Confidence**: emerging (telemetry; causality unestablished)
- **Quote**: "This report is more of a correlation signal than a verifiable smoking gun[^6], and the whole point of this post is to be wary of slop data, but it *feels* directionally valid based on what I've seen."
- **Our assessment**: Figures are only in images; the prose lists direction (comments, no-review merges, incidents, bugs "way up") and the numbers are from the image alt text. The essay attributes the change to adoption of AI tools in Jan/Feb (footnote says the big uptick was December 2025). Not independent evidence for the causal claim; any citation should go to Faros, not to Horthy. Overlap with existing Osmani notes (see Cross-References).

### Claim 10: Restore human code review ("the judge is you"), and make it cheap by front-loading four phases
- **Evidence**: HumanLayer's own practice; no measurements. Phases: Product Requirements, System Architecture, Program Design, Vertical Slices. Author-opt-in review: the author picks the PR's eventual reviewer and walks through specs with them first.
- **Confidence**: anecdotal
- **Quote**: "For now, the judge is you -- so we're gonna put the code review back"
- **Our assessment**: **New vs talk note**: the task-triage distribution and the opt-in reviewer practice (see Claim 12 and Artifacts). The ladder itself matches talk note Claim 10 and the Osmani "move judgment upstream" claim.

### Claim 11: "Program design" (types, signatures, file layout, call stacks) is an underemphasized phase between architecture and implementation
- **Evidence**: HumanLayer practice; first version of their program-design skill "sucked", and mermaid was replaced with pseudocode visualizations. Cites Dillon Mulroy on call graphs in planning.
- **Confidence**: anecdotal
- **Quote**: "every one of them is a decision you'd otherwise be making implicitly during code review -- at the most expensive possible time to change your mind."
- **Our assessment**: Strong, actionable, cheap to adopt: the concrete artifact formats (call-stack diff trees, file-tree diffs, signatures) are the best reusable content in the essay and the talk note has only the layer name. Evidence is purely experiential.

### Claim 12: Models plan horizontally (DB, service, API, frontend); vertical slices let humans touch and review as work proceeds
- **Evidence**: Author's habit of working "in the middle outward" pre-AI (mock API with curl, then frontend, then services, then DB), plus observation that frontier models will not plan this way unprompted. Review of 100-200 lines at a time is cheaper than 2k+ lines.
- **Confidence**: anecdotal
- **Quote**: "Most frontier models won't design a plan like this without human steering, and it's hard to generalize per codebase or even per task, so I prefer to stay in the loop here."
- **Our assessment**: **New vs talk note**: the horizontal-vs-vertical plan argument and the 1-3 slices-at-a-time review rhythm. Reasonable and testable, though no data.

### Claim 13: Not everything needs the full process; roughly 40% of tasks are oneshot, medium tasks get one combined plan doc, large ones get all phases
- **Evidence**: Author's guess, flagged "I would guess".
- **Confidence**: anecdotal
- **Quote**: "~40% of tasks get oneshot or oneshot w/ 1-2 rounds of light feedback"
- **Our assessment**: **New vs talk note**. A rough calibration of when to apply the ceremony; useful as a triage heuristic, not as a statistic. Product review is explicitly skipped for refactors and for tiny changes ("A copy tweak, a one-off script, a bug with an obvious repro").

### Claim 14: Planning up front shortens review; a PR needing even 20% rework burdens author and reviewer, and AI oneshot PRs trend closer to 50%
- **Evidence**: Illustrative time bars (image alt text: "~1 hour up front decreases rework and cuts review from 6hr to 20m") and the author's impression. The 50% figure is "I'd say".
- **Confidence**: anecdotal
- **Quote**: "You don't have too many PRs. You have too many bad PRs."
- **Our assessment**: Memorable framing but numbers are illustrative; do not cite "6hr to 20m" or "50%" as measurements. The heading "30 minutes of planning saves hours of review" matches talk note Claim 11.

### Claim 15: Aim for 2-3x faster safely rather than 10-100x with no review
- **Evidence**: None; closing opinion. The PS ties it to HumanLayer's product ("move 2-3x faster while maintaining a human ... level of code quality").
- **Confidence**: anecdotal
- **Quote**: "when you could embrace the constraints and move 2-3x faster, safely."
- **Our assessment**: The 2-3x number is unmeasured and is the product's marketing line. Weigh against the commercial disclosure. Compare the 30-50% figure from the Pragmatic Engineer note (Claim 12) for full-review factories.

### Claim 16: Closing advice: learn the constraints, optimize within them, seek leverage, read the code
- **Evidence**: Conclusion of the essay; no data.
- **Confidence**: anecdotal
- **Quote**: "4. Read the dang code"
- **Our assessment**: Summary of the position, not an independent claim.

## Concrete Artifacts

Call-stack diff tree used in program design (Horthy essay, "Program design"):

```diff
 entrypoint
   runCommand
+    handleCreateResource
+      ResourceClient.create(input)
+        POST /resources
+      renderResult
-    legacyCreateFlow
```

File-tree diff (same section):

```diff
 src
 └── resource
+    ├── resource-client.ts      # NEW - wraps API contract calls
+    ├── resource-client.test.ts # NEW - covers request/response mapping
~    └── resource-route.ts       # MODIFIED - wires create action into UI
```

Types and signatures (same section):

```ts
interface Item {
  id: ItemId
  parentId: ItemId | null
  // ...
}

interface Cursor {
  position: ItemId
  direction: 'up' | 'down'
  // ...
}

resolveTarget(items: Item[], cursor: Cursor) -> ItemId | null
```

SWE-bench Multilingual grading steps, as worked in the essay (fastlane example):

```
1. We keep whatever patch it produced, then 
2. Throw away any edits it made to the test files (we've caught a model quietly commenting out the failing test or splicing in a mock that makes the test useless) 
3. Apply the benchmark's test patch on top, and 
4. Run the whole suite: the existing zip tests (`PASS_TO_PASS`) plus the new one (`FAIL_TO_PASS`) to see if they both pass
```

Process: the four human-in-the-loop phases and the vertical-slice order the author prefers (middle outward):

```
1. Create API contract and serve mock data, test with curl
2. Create frontend to consume mock data, iterate+polish in browser
3. Wire API to services layer (services serves mock data/behavior)
4. Add database migrations, wire services to database
5. Add a bunch of business logic
6. Add a bunch of error handling
```

Faros AI figures as printed in the essay's image alt text (third-party, correlational): "+25% more review comments, +22.7% longer comments, +31.3% of PRs skip review entirely"; "incidents per PR +242.7%, monthly incidents +57.9%, bugs per developer +54%".

## Cross-References

- **Corroborates**: `talk-horthy-aiewf-why-software-factories-fail.md` (same argument, same speaker; not independent): its Claims 1, 4, 5, 7, 8, 9, 10, 11 correspond to Claims 1, 3, 4, 6, 7, 8, 10, 14 here. `blog-pragmaticengineer-orosz-horthy-context-engineering.md` Claim 2 (lights-off breakdown) and Claim 3 (training makes codebases worse); same speaker again. `blog-addyosmani-software-factories-light-dark.md` Claim 4 (harness engineering alone cannot beat comprehension debt) and Claim 6 (move human judgment upstream) reach a similar conclusion by a different route, and Osmani is thanked in the essay, so only partly independent.
- **Contradicts**: None found. The Faros figures appear in `blog-addyosmani-agentic-code-quality.md` and are used there as supporting evidence; no source note opposes the claims here.
- **Extends**: `blog-humanlayer-skill-issue-harness-engineering.md` Claim 10 (model over-fit to its post-training harness) and Claim 1 (agent = model + harness): this essay argues the harness side has a ceiling. `blog-addyosmani-software-factories-light-dark.md` Claim 7 (architectural discipline, legible call stacks) with concrete artifact formats. `blog-danshapiro-five-levels-dark-factory.md` and `blog-simonwillison-strongdm-software-factory.md` (the lights-off / StrongDM framing the essay argues against). `blog-cursor-reward-hacking-benchmarks.md` (benchmark gaming) is complementary: a different mechanism.
- **Novel**: The two-week from-scratch rewrite (talk note has no rewrite); the horizontal-vs-vertical plan argument with the "middle outward" order; program-design artifact formats (call-stack diff, file-tree diff, signatures); author-opt-in review ("pick the person who would review the PR"); ~40% oneshot triage guess; footnote 3's concession that refactors need a human who knows the codebase needs it; the essay's "floor, not ceiling" statement about review agents.

## Guide Impact

- **Software factories chapter**: Attribute to Horthy, as a hypothesis, the argument that lights-off failure is a training-signal problem; cite this note and the talk note as ONE source, with the disclosed commercial interest. Use the rewrite anecdote as a single unmeasured case, and do not cite "3-6 months" as a threshold.
- **Verification chapter**: Add "test-green is a weak oracle for maintainability" with the held-out-test procedure as illustration, and the "floor, not ceiling" point against relying only on review bots. Carry the Faros numbers only via the Faros-based notes, labelled correlational.
- **Principles chapter**: Support for "human review restored" as a position, not a measured result; cite the program-design and vertical-slice practices as concrete ways to make review cheaper.
- Do not cite 2-3x, 10-100x, 50% rework, "6hr to 20m", or the Claude Code revenue figures as measurements.

## Extraction Notes

- Fetched the raw `wsff.md` and read all of it (title through footnotes and the resources list). Images, GIFs and videos are not readable; figures from them (Faros numbers, "6hr to 20m") come only from alt text and are marked as such.
- Did not follow external links (Faros report, benchmarks, YouTube talks). The talk-note overlap (#5235) was checked claim by claim to avoid double-counting; the Claim numbers cited from other notes were checked against their `### Claim` headings.
- Quotes were copied from the raw file; claim 14's heading and quote is prose in "You probably feel like you have too many pull requests".
