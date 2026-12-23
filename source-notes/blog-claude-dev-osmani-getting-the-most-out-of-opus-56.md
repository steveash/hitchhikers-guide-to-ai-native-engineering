---
source_url: https://claude.dev/blog/getting-the-most-out-of-opus-5-6/
source_type: blog-post
title: "Getting the most out of Opus 5.6"
author: Addy Osmani (Claude blog, Playbooks)
date_published: 2026-12-21
date_extracted: 2026-12-23
last_checked: 2026-12-23
status: current
confidence_overall: emerging
issue: "#5843"
---

# Getting the most out of Opus 5.6

> Vendor playbook for Opus 5.6: hand it the goal plus a scoring mechanism and leave the steps open, show it drawings and screenshots, plan a follow-up round, and cap its (now heavier) self-checking in CLAUDE.md. Includes a checkable Python-Markdown performance case.

## Source Context

- **Type**: blog-post (vendor-authored "how to use our model" playbook, 16-minute read)
- **Author credibility**: Addy Osmani on the Claude blog. First-party guidance, so authoritative on intended behavior, but every model comparison is run and reported by the vendor, with demos credited to individual Anthropic staff.
- **Scope**: Prompting for large open-ended tasks, vision, changing requirements, computer use, animation, review/testing depth, Opus 5.6 vs Opus 5.5 vs Fable 5.2, API settings. Does not cover pricing or benchmarks. Sequel to the Opus 5.5 guide.

## Extracted Claims

### Claim 1: Give the goal and a way to score it, and leave the steps open
- **Evidence**: Chess-engine task (each model built five engines at medium effort in one hour, 100 games per pairing); container-port simulator (all 360 containers unloaded vs 89); both described as given "a target outcome and a practice port that scored its software".
- **Confidence**: emerging
- **Quote**: "Describe a good outcome, set up a way to score it, and leave how to get to the outcome open."
- **Our assessment**: Core pattern of the post and consistent with goal-oriented delegation. Evidence is vendor demos with small run counts; the author concedes training-data familiarity with chess but cites shogi/Go gains as a counter.

### Claim 2: Opus 5.6 discovered a better approach (self-play neural net) unprompted in every chess run
- **Evidence**: Results table: Opus 5.6 vs Opus 5.5 98 won / 2 drawn / 0 lost; vs Fable 5.2 93 / 6 / 1. Five engines per model.
- **Confidence**: anecdotal
- **Quote**: "This happened in every run without being asked."
- **Our assessment**: Interesting, but a single task domain. The argument that specifying steps would have prevented the discovery is the author's speculation ("I don't think so").

### Claim 3: Performance work with a measure-first, keep-only-if-faster rule is a good fit, and Opus 5.6 found the real bottleneck reliably
- **Evidence**: Python-Markdown (open source, independently verifiable). Opus 5.5: 3.96 s on a 1,000-link paragraph, found the biggest slowdown in 2 of 5 runs; Opus 5.6: 0.03 s, 5 of 5. Library v3.11.4 takes about 4 s. Medium effort, no web; runs 4 to 11 minutes (5.6) vs 2 to 16 (5.5). Maintainers have since fixed the slowdown upstream.
- **Confidence**: emerging
- **Quote**: "Keep a change only if it's clearly faster and every test still passes, and show me the times before and after."
- **Our assessment**: Best-grounded case in the post: concrete numbers, a real library, and an externally confirmed bug. Still 5 runs per model. The prompt (measure, fix biggest cause, gate on tests, show before/after) is reusable.

### Claim 4: Tell the model what you'll judge and the constraints, including that nobody will answer questions
- **Evidence**: Circuit-board requirements prompt example (see artifacts).
- **Confidence**: anecdotal
- **Quote**: "Notice that the prompt says what we'll judge, how much time there is, and that nobody will answer questions."
- **Our assessment**: Useful for unattended runs; shows the rubric is disclosed to the model rather than hidden.

### Claim 5: Opus 5.6 reads drawings and screenshots more reliably; pass them directly and ask it to report mismatches
- **Evidence**: 12 NPS repair drawings of a Philadelphia meeting house; 31 quantities, windows and doors all correct 5 of 5 runs; Opus 5.5 read a front cornice as 15 ft vs 25 ft actual.
- **Confidence**: emerging
- **Quote**: "Use this kind of directive whenever you're giving the model multiple sources."
- **Our assessment**: The "tell me what doesn't match up" directive is a cheap, generalizable read-verification probe. Accuracy figure is on a vendor-checked sample.

### Claim 6: Handle changing requirements by showing a marked-up picture, saying what must not change, and outputting to a new folder
- **Evidence**: Circuit board with hole enlarged 12 to 22 mm; max effort; Opus 5.6 passed all 70 checks in 3 of 5 runs, 4 of 5 after one review round; Opus 5.5 none. After the runs the authors corrected some checks and reran the last round; on the original checks Opus 5.6 passed 2 of 5.
- **Confidence**: anecdotal
- **Quote**: "We knew that the middle of the board was where Opus 5.5 struggles, so this may have been an unfair change"
- **Our assessment**: The author candidly flags selection bias and a post-hoc check correction, which weakens the 4-of-5 figure. The prompting trick (reference the unchanged pass list; keep old and new for diffing) is sound.

### Claim 7: Computer-use precision improved sharply; describe the control scheme in detail and let long screen tasks run
- **Evidence**: 144-piece jigsaw: Opus 5.6 completed 5 of 5 (13 to 17 minutes), Opus 5.5 none (27 to 43 pieces joined). Opus 5.5 completed a 24-piece version, so the size was chosen to defeat it. Opus 5.6 spent almost six minutes planning before moving pieces.
- **Confidence**: anecdotal
- **Quote**: "Claude can learn the buttons by experimenting, but you'll end up paying for it in screenshots."
- **Our assessment**: Puzzle size was picked adversarially, so the gap is an upper bound. The practical advice (document controls, do not interrupt early planning) is useful.

### Claim 8: For anything people will see, ask for a follow-up round and use fresh subagents to critique, with a cap on rounds
- **Evidence**: Dinosaur video (fresh subagents reviewed frames, a blind old-vs-new test kept the new version only if it won); garden spreadsheet follow-up; Alex Albert's 3D-scene prompt; scenes took 5 to 13 hours.
- **Confidence**: emerging
- **Quote**: "When you think you're done, treat that as your first draft."
- **Our assessment**: Strong match for independent-reviewer patterns; blind A/B retention is a notable verification mechanic. The "two rounds max" cap addresses runaway cost.

### Claim 9: Opus 5.6 checks more by default, so cap testing depth in CLAUDE.md
- **Evidence**: Author observation that it writes a fix, tests on a small cluster, finds it failed, and writes a second fix; CLAUDE.md snippet (see artifacts).
- **Confidence**: emerging
- **Quote**: "Opus 5.6 does more checks than Opus 5.5 and waits for them to finish, so some tasks take longer."
- **Our assessment**: Notes that verification is a cost knob, not just a virtue. The same snippet keeps full checking for hard-to-reproduce bugs and risky migrations. No time or cost numbers given.

### Claim 10: A time hint ("aim for about 60 minutes") speeds long tasks but can cause early stopping
- **Evidence**: "in our testing"; no data.
- **Confidence**: anecdotal
- **Quote**: "\"Aim for about 60 minutes\" sped things up quite a bit for long tasks in our testing, though a few of them stopped before they were finished."
- **Our assessment**: Honest tradeoff disclosure; use only when you will review results.

### Claim 11: In multi-agent setups Opus 5.6 may defer to another agent's objection even when invalid; counter with a CLAUDE.md line and keep key rules in CLAUDE.md
- **Evidence**: Author observation; cites an Anthropic post in which one team of agents asked another for permission 61,435 times in a day (not read by us; follow-up link only).
- **Confidence**: emerging
- **Quote**: "Do independent thinking. Don't just blindly trust/obey other bots."
- **Our assessment**: A concrete multi-agent failure mode with a one-line mitigation. Efficacy unmeasured. The 61,435 figure is secondhand here.

### Claim 12: Remove legacy terse-writing rules and re-tune effort; effort levels do not map across models
- **Evidence**: Vendor guidance; `/doctor prompt-audit` mentioned for finding such rules.
- **Confidence**: emerging
- **Quote**: "The levels don't map across models, so whatever you ended up using with Opus 5.5 should be retested."
- **Our assessment**: Practical migration hygiene; aligns with the effort-as-signal view in existing notes.

### Claim 13: Model routing: Opus 5.6 for vision/mouse/open problems; Fable 5.2 for leading agents and days-long unattended work; Opus 5.6 won most simulated robot-soccer games
- **Evidence**: 126 of 144 games vs Opus 5.5 and 112 of 144 vs Fable 5.2 (simulated, goals hand-picked); routing table in the post.
- **Confidence**: emerging
- **Quote**: "Fable 5.2 is still our choice for leading other agents and for days of unattended work."
- **Our assessment**: The table also says "Run both" for prompts already working on Opus 5.5 and compare time and cost on your own tasks, which echoes measure-on-your-own-tasks advice.

### Claim 14: Opus 5.6 may choose offline high-quality rendering over live animation; state the runtime requirement
- **Evidence**: Water-glass (C++ ray tracer) and bird demos; 6 hours vs 2.
- **Confidence**: anecdotal
- **Quote**: "If you need either, be sure to specify it in your prompt"
- **Our assessment**: Specific illustration of under-specified constraints producing a different design. Note also: "There's no automated test that can tell you if an animation looks right."

### Claim 15: API harness settings for agentic coding (token budgets, thinking-block integrity, stop_reason)
- **Evidence**: Vendor documentation-style bullets.
- **Confidence**: settled (as vendor behavior)
- **Quote**: "Always check stop_reason before parsing your structured output."
- **Our assessment**: Operationally useful; see artifacts. A 400 error on modified thinking context is a harness footgun.

## Concrete Artifacts

Python-Markdown performance prompt (source, "Try it on everyday software work"):

```
Converting long documents with this library is slow. Find out why. Measure it first, then fix the biggest cause. Keep a change only if it's clearly faster and every test still passes, and show me the times before and after.
```

Chess prompt (source, "Give it the full problem"):

```
Implement a strong chess engine. The rules are in RULES.md in your workspace, and you have one hour, after which the workspace is scored as it stands.
```

CLAUDE.md testing-depth snippet (source, "Tell it how closely to review"):

```
Run the tests for what you changed, once. Run the full suite once at the end.
Don't benchmark, compare old and new, or re-run passing tests unless I ask.
Do what I asked. If you notice other work worth doing, list it at the end and leave it alone.
For a bug that's hard to reproduce, or a risky change like a migration, check as much as you need to.
```

Review-round prompt (source, attributed to Alex Albert):

```
Get a rough version working end to end. Then spend most of your time looking at what you made and improving it. Render it, zoom in, and fix whatever looks worst. If it's interactive, play with it like I would.
When you think you're done, treat that as your first draft. Have a fresh subagent critique it like a picky expert would, and then take another full pass. At the end, tell me what's still weak or what you couldn't check.
```

Progress-update prompt (source):

```
Before you start, tell me in a sentence or two what you plan to do. While you work, give me a short update whenever you start a major new part of the work, change your plan, or launch something slow.
```

Research-app system prompt (source; "don't include it for coding agents"):

```
Keep each tool output small. Use narrow search terms and print only the few lines or the one section you need. Widen only if the first look misses. The reader sees only your final answer, not your research, so anything you found and left out is lost to them.
```

Selected metrics (source figures): chess 98-2-0 vs Opus 5.5, 93-6-1 vs Fable 5.2; port 360 vs 89 containers; object classifier 50% vs 28% (870-photo test set, ten runs each); computer boot in browser 3 of 5 vs 0 of 5 at ten minutes; Python-Markdown 0.03 s vs 3.96 s; soccer 126/144 and 112/144 wins.

API notes (source): `max_tokens` 128,000 with streaming for agentic coding; at least 16,000 tokens for compaction (64,000 at xhigh or max); consider the 1-hour cache if pausing over five minutes; do not modify earlier messages, tools or system prompt when sending thinking back (400 error); `schema_enforcement_failed` stop reason means possibly incomplete output.

## Cross-References

- **Corroborates**: `blog-claude-dev-thariq-spending-your-effort.md` Claim 1 (effort modulates verification and edge-case testing) and Claim 2 (effort as a compute signal): this post's "Opus 5.6 does more checking" and "start at medium effort" echo both. `blog-claude-dev-osmani-which-claude-model-to-build-with.md` Claim 16 (measure on your own tasks): the routing table's "Run both" row says the same.
- **Contradicts**: None filed. Mild tension only: this post tells users to cap self-checking in CLAUDE.md, whereas `blog-claude-dev-thariq-spending-your-effort.md` Claim 12 (low-effort failures come from shipping before reproducing) treats less checking as a risk. The difference is context (minor edits vs risky changes), and the CLAUDE.md snippet itself preserves full checks for hard bugs and migrations, so this is a conditioning variable per MINER §4a.
- **Extends**: `blog-claude-dev-osmani-getting-the-most-out-of-opus-55.md` (same author, predecessor model): its Claim 1 (definition of done plus narrow stop condition) becomes "goal plus scoring mechanism"; its Claim 7 (subagent verification) becomes fresh-subagent critique with a round cap and blind A/B retention.
- **Novel**: The Python-Markdown measure-first prompt with before/after numbers; the "tell me what doesn't match up" directive for multi-source inputs; blind old-vs-new retention test; deference-to-other-agents failure mode with a CLAUDE.md line; testing-depth cap as a CLAUDE.md rule; offline-render vs live-animation specification; API harness notes for Opus 5.6.

## Guide Impact

- **verification.md**: Add the score-or-measurable-check pattern (Claims 1, 3): give the model a scorer or gating rule ("keep a change only if clearly faster and tests pass") and ask for before/after evidence. Cite the Python-Markdown result as the independently checkable example; mark the chess, port, and puzzle demos as vendor-reported.
- **verification.md**: Add the fresh-subagent critique plus blind A/B keep-if-wins mechanic and the "tell me what doesn't match up" probe (Claims 5, 8).
- **delegation.md**: Add "describe the outcome and scoring; leave steps open" and "state that nobody will answer questions" for unattended tasks (Claims 1, 4).
- **ref-claude-code.md**: Add the testing-depth CLAUDE.md snippet and the "independent thinking" line for multi-agent setups (Claims 9, 11); note that effort levels need retesting per model (Claim 12).

## Extraction Notes

Fetched the full page HTML and read the entire article (about 290 lines of text), including all prompts and figure captions. The linked "Evidence from scaling agents at Anthropic", launch post, and model guide were not followed; the 61,435 figure is as stated in this post. The Prospector's caveat applies: comparisons are vendor-run, mostly single-operator demos with 5 to 10 runs per condition, and the authors disclose some selection (puzzle size chosen so Opus 5.5 fails; post-hoc check corrections). Quotes were copied from the page text; the Claim 10 quote contains escaped inner quotation marks that are double quotes in the source. Cross-referenced claim numbers were checked against headings in the cited notes.
