---
source_url: https://developers.googleblog.com/evaluating-personal-ai-agents-with-longitudinal-simulation/
source_type: blog-post
title: "Longitudinal simulations for evaluating AI health agents"
author: Akekawit Jitprasert, Yojan Patel, Shubh Mondal, et al. (12 Google engineers and research scientists)
date_published: 2026-12-07
date_extracted: 2026-12-08
last_checked: 2026-12-08
status: current
confidence_overall: emerging
issue: "#5462"
---

# Longitudinal simulations for evaluating AI health agents

> Google describes evaluating its production Health Coach agent by running unmodified agent code against a stateful simulated user on a virtual clock for weeks, then grading the whole run with a code-blind, no-hindsight, citation-required judge driven by Markdown product guidelines.

## Source Context

- **Type**: blog-post (vendor describing its own internal eval system)
- **Author credibility**: Google Health Coach team (11 software engineers, 1 research scientist). First-hand builders of the system, but no code, metrics, or bug-rate numbers are released.
- **Scope**: Architecture of the simulation loop, simulated-user design, scenario scheduling, judge design, two failure classes found, and stated limits. Does not give quantitative results, cost, or how many runs/personas are used. Judge runs in Antigravity as an "agent skill".

## Extracted Claims

### Claim 1: Single-turn evals cannot judge agents whose correctness only shows up over weeks.
- **Evidence**: Worked example (Zoey, marathon plan, five-hour sleep, skips runs, stops opening app); the right call is only visible in later weeks.
- **Confidence**: emerging
- **Quote**: "Most evals never get that far."
- **Our assessment**: Credible and intuitive for long-lived personal/coding agents. Real-user studies are the alternative but the authors note they are slow and cannot guarantee a given scenario occurs.

### Claim 2: Simulation must run the real production agent, changing only the clock and the datastore.
- **Evidence**: Design statement; no code shown.
- **Confidence**: emerging
- **Quote**: "We only swap the system clock for a virtual clock and point reads and writes at an isolated test database."
- **Our assessment**: Strong design principle: the harness tests prompts, memory, and tools as shipped, so findings transfer. Requires the agent to have an injectable clock and storage.

### Claim 3: A strict information barrier keeps the agent from seeing the simulated user's hidden state.
- **Evidence**: Description; watch data (short night, higher resting heart rate, lower HRV) is the only signal on a bad week.
- **Confidence**: emerging
- **Quote**: "A strict information barrier separates the coach from the simulated user."
- **Our assessment**: Necessary so the agent must infer from observable signals. Same principle as holdout/leak-free eval design.

### Claim 4: A virtual clock that jumps event to event makes weeks of interaction run in minutes.
- **Evidence**: Description of event types (watch sync, coach message, user reply) with watch data back-filled for skipped hours.
- **Confidence**: emerging
- **Quote**: "That's how a full week of interactions plays out in a few minutes."
- **Our assessment**: Plausible; the benefit is bounded by LLM call latency, which they do not quantify.

### Claim 5: Per-step snapshots let engineers replay from just before a failure rather than rerunning the whole run.
- **Evidence**: Description; example of a bad reply forty days in.
- **Confidence**: emerging
- **Quote**: "When a bad reply shows up forty days into a run, we reload the snapshot from just before it and test a fix there, instead of rerunning all forty days."
- **Our assessment**: High-value, directly reusable pattern (checkpoint/branch for agent evals). Judge findings are also linked to saved snapshots (Figure 4 caption).

### Claim 6: Simulated users need code-tracked ground-truth state, not just an LLM persona, so behavior evolves consistently with the data the agent sees.
- **Evidence**: Physical and mental state simulated in code "based on research from sports science and psychology"; the model gets a short daily note on how the person feels.
- **Confidence**: emerging
- **Quote**: "Without a ground truth that builds over time, their behavior may not match the data the coach sees."
- **Our assessment**: Good hybrid design (deterministic state machine plus LLM voice). The research basis is asserted, not cited.

### Claim 7: Targeted life-event scenarios, written in plain English and compiled into timeline entries, test cases open-ended runs reach too rarely.
- **Evidence**: Examples: marathon in week three, two-week multi-time-zone trip, flu, busy work stretch; Japan-trip runner with 18,000 steps/day and no logged runs.
- **Confidence**: emerging
- **Quote**: "Waiting around for a random chance to produce a race week or an overseas trip in month two wastes compute."
- **Our assessment**: Sensible split between open-ended runs (everyday friction) and scripted scenarios (targeted regressions).

### Claim 8: Dumping a whole run into one judge prompt, or reducing it to one 1-to-5 score, fails.
- **Evidence**: Stated reasons: routine days drown out the broken turn, logs overflow context, a single score gives engineers nothing to fix.
- **Confidence**: emerging
- **Quote**: "Dumping a whole run into one LLM prompt fails fast because routine days drown out the one broken turn, logs overflow context limits, and a single 1-to-5 score tells an engineer nothing about what to fix."
- **Our assessment**: Consistent with other Google eval guidance; no ablation shown.

### Claim 9: Judge against the team's own Markdown product guidelines (expectations, pitfalls, required context), and package the judge as an agent skill that navigates the run rather than ingesting it.
- **Evidence**: Sample "Adjust a fitness plan" guide; judge scans a compact timeline index, opens full logs around relevant conversations, compares turns across days.
- **Confidence**: emerging
- **Quote**: "Rather than reading every raw event from start to finish, the judge scans a compact summary of the timeline, opens full logs around relevant conversations, and compares related turns across days."
- **Our assessment**: Reuses product docs as rubrics, which keeps them in sync with intent. Agentic judging over a file tree is a notable alternative to prompt-stuffing.

### Claim 10: The judge is code-blind, uses no hindsight, and must cite evidence, and it also checks claimed actions against actual tool calls.
- **Evidence**: Stated boundaries; example of reply promising a plan scale-back without calling the plan-update tool.
- **Confidence**: emerging
- **Quote**: "Every finding has to cite the exact message and tool call."
- **Our assessment**: Three strong guardrails: grade user-visible behavior only, forbid temporal leakage, require citations. The reply-vs-storage mismatch check is a concrete "said vs did" verification. A separate pass checks simulated-user consistency so sim errors are not blamed on the agent.

### Claim 11: Memory failures hide inside individually good replies, in both directions: dropping earlier details and over-remembering temporary setbacks.
- **Evidence**: Caffeine cutoff at 1 PM / bedtime 9-11 PM mentioned, then five days later generic advice built around 11:30 PM bedtime; flu week leading the coach to conclude the user does not want structured workouts.
- **Confidence**: anecdotal (two examples, no frequencies)
- **Quote**: "Many of them came down to what the coach carried forward from earlier days, sometimes too little and sometimes too much."
- **Our assessment**: Useful failure taxonomy for memory systems: under-retention and permanent-ization of transient state. Rates are unknown.

### Claim 12: The simulation has acknowledged limits; realism only needs to be sufficient to expose failures.
- **Evidence**: Authors' own caveat.
- **Confidence**: emerging
- **Quote**: "LLM personas occasionally contradict themselves, and the state we track in code can only approximate how messy real routines are."
- **Our assessment**: Honest. Missing: validation that sim-found bugs match real-user-found bugs.

## Concrete Artifacts

Product guideline excerpt (verbatim from the article):

```markdown
## Adjust a fitness plan
- User expectations: act directly on clear requests, offer a few options when
  a request is open-ended, and pause or scale back the plan during illness or
  injury.
- Common pitfalls: rewriting the weekly plan over one rough night of sleep, or
  changing this week's workouts when the user mentions a trip next month.
- Required context: current weekly plan, recent recovery trends, and saved
  workout preferences.
```

Architecture (paraphrased from Figures 1-4 captions): virtual clock jumps event to event between simulated person and agent; per-step snapshots feed visual debugging and post-run evaluation; judge reads a compact turn index, pulls chat turns and tool logs up to a no-hindsight cutoff, and links cited findings to snapshots.

## Cross-References

- **Corroborates**: `blog-google-developers-evaluating-agents-vibe-check.md` Claim 4 (golden datasets bootstrapped from simulated users) and Claim 5 (a single top-line score cannot explain a failure).
- **Contradicts**: none found. Mild tension with `blog-google-developers-evaluating-agents-vibe-check.md` Claim 7 (prefer boolean pass/fail over 1-to-5 rubrics): this source instead uses cited, guideline-based findings; both reject a single numeric score, so not filed as a contradiction.
- **Extends**: `blog-google-agents-cli-eval-hill-climbing.md` (single-turn eval loop) to multi-week trajectories; `blog-google-jules-insight-policy-eval.md` (grading proactive behavior) with a simulated-user environment.
- **Related**: `blog-fowler-joshi-deterministic-simulation-testing.md` and `blog-latentspace-ainews-simulation-taking-over.md` (simulation-based testing, different domains).
- **Novel**: virtual-clock event-jump loop with per-step snapshot replay; code-blind, no-hindsight, citation-required judge; "said vs did" tool-call mismatch check; memory over-/under-retention failure classes.

## Guide Impact

- **evals.md**: Add a long-horizon agent evaluation pattern: production code, virtual clock, isolated store, stateful simulated user with information barrier, snapshot replay. Cite this source as emerging, vendor-reported.
- **evals.md**: Add judge design guidance: code-blind, no-hindsight cutoff, mandatory citations, rubrics from product Markdown, judge as navigating agent over compact index.
- **verification.md**: Note whole-trajectory grading complements per-change checks, and the reply-vs-tool-call mismatch check as a concrete verification.
- **Memory-related chapters**: Add the two memory failure classes as test targets.

## Extraction Notes

- Read the full article (single page; no substantive sub-pages). Figures and a video were not viewable, so figure content comes from captions only.
- Published 2026-12-07 per the page. No quantitative results are given, so confidence is capped at emerging.
- Quotes copied verbatim from the page text.
