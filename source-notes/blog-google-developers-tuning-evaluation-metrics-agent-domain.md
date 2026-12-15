---
source_url: https://developers.googleblog.com/tuning-evaluation-metrics-to-your-agents-domain/
source_type: blog-post
title: "Tuning evaluation metrics to your agent's domain"
author: Dima Melnyk and Naveksha Sood, Google Cloud AI
date_published: 2026-12-14
date_extracted: 2026-12-15
last_checked: 2026-12-15
status: current
confidence_overall: emerging
issue: "#5632"
---

# Tuning evaluation metrics to your agent's domain

> A four-principle method for pairing zero-setup built-in LLM judges with domain-tuned, human-calibrated, pinned graders, with a 24-session travel-agent case study showing counts for missed failures and false alarms separately, and verdict flips falling from 7 to 1.

## Source Context

- **Type**: blog-post (vendor, Google Developers Blog)
- **Author credibility**: A Cloud AI product manager and a software engineer who work on the Gemini platform Evaluation Service. They know the tool, but the post promotes it (`StepBasedLLMMetric`, the `agent-platform-autorater-customization` skill). The principles are tool-agnostic, but the numbers are vendor-run.
- **Scope**: One case study: 24 simulated checkout sessions of the ADK `travel-concierge` sample, four custom checks, 13 scenarios x 3 runs for before/after. Covers grader selection, calibration, registration and maintenance. It does not compare against other judge vendors, and the sample is small (the authors say so).

## Extracted Claims

### Claim 1: Every optimization loop is only as good as its eval, because the eval is the spec for the agent
- **Evidence**: Author framing; the case study shows built-in judges missing rules and flipping verdicts.
- **Confidence**: emerging
- **Quote**: "The eval is the spec for your agent."
- **Our assessment**: Fits the corpus's view that evals encode intent. The consequence stated (keeping bad fixes, dropping good ones) is the useful part for agent-driven optimization loops.

### Claim 2: Start from an initial spec and evolve it from real sessions; each new failure pattern becomes a concrete check
- **Evidence**: Principle 1. In the case study the skill proposed four checks from 24 sessions, each with a failure count and quoted excerpt, and humans corrected two proposals (earlier payment consent carries forward; deferred payment is allowed) before any code was written.
- **Confidence**: emerging
- **Quote**: "Start with an initial spec, then evolve it from real sessions."
- **Our assessment**: Consistent with "read traces first" advice elsewhere. The human corrections show that agent-proposed checks encode wrong rules without review.

### Claim 3: Use the simplest grader that fits each check: Python for trace-visible rules, fixed yes/no rubrics for stable judgment, a two-step judge when each conversation has its own goal, Python weights when some failures are worse
- **Evidence**: Principle 2. Case study: `run_completes` and `flights_combined` are Python; `payment_consent` and `unsupported_requests` are fixed-rubric judges.
- **Confidence**: emerging
- **Quote**: "Use Python for rules you can check directly in the trace, and fixed yes/no rubrics for rules that need judgment but hold in every session."
- **Our assessment**: A clear decision ladder (code, fixed rubric, two-step judge). No comparative data that it beats alternatives, but the logic is sound and matches the cheapest-grader default in the Anthropic note.

### Claim 4: Calibrate judges against human labels and count missed failures and false alarms separately; raw agreement misleads when failures are rare
- **Evidence**: Principle 3 with a worked example, plus the case study's rubric versions: v1 caught 1 of 2 failures and kept 17 of 17 passes; v2 caught 2 of 2 but kept only 15 of 17; v3 caught 2 of 2 and kept 17 of 17.
- **Confidence**: settled (base-rate argument is arithmetic; the case study illustrates it)
- **Quote**: "if only 2 of 20 sessions fail, a judge that passes all 20 still agrees with your labels 90% of the time while missing both failures."
- **Our assessment**: The most reusable point. Raw v1 agreement was 18 of 19 yet it missed half the real failures. Recommend reporting recall on failures and pass-retention as the two calibration numbers.

### Claim 5: Labels should come from a domain or subject-matter expert, not another model
- **Evidence**: Stated in Principle 3; in the workflow, a human marks every grade Agree/Disagree in a local review page and "the skill never writes labels itself".
- **Confidence**: emerging
- **Quote**: "Get those labels from a domain or subject-matter expert, not from another model."
- **Our assessment**: Agree. Note the tension with automation: the skill automates everything except labeling, and the labeler here is the post's authors, who also wrote the rules, so label independence is not demonstrated.

### Claim 6: A built-in, zero-setup AutoRater is good for triage but weak as a hill-climbing metric: it misses task-specific rules, invents or accepts wrong business constraints, fails valid edge-case behavior, and varies run to run
- **Evidence**: 24 sessions, 19 broken (hand reviewed). Three runs caught 13 to 18 of 19 and all 8 crashes; flagged the split-flight rule once in 21 gradings; accepted a "reserve now, pay later" refusal in 1 of 3 runs; failed a correctly handled all-declined session in all 3 runs; 7 of 24 sessions changed verdict across identical runs.
- **Confidence**: anecdotal
- **Quote**: "Because the built-in AutoRater writes new rubrics on every run, no session got the same set of rubrics twice."
- **Our assessment**: Specific and instructive, but one agent, one vendor judge, and the authors benefit from the finding. The mechanism (per-session regenerated checklist) is a general reason to distrust unpinned judges.

### Claim 7: Fixed, pinned checks reduce run-to-run noise (verdict flips 7 to 1), so a score change means the agent changed
- **Evidence**: Same 24 sessions run three times: 1 flip with the registered metrics. Two checks are Python (deterministic); the two judge checks take a three-sample majority vote.
- **Confidence**: anecdotal
- **Quote**: "When you hill-climb a fix, a score change has to mean the agent changed."
- **Our assessment**: Plausible, and partly tautological, since half the checks are deterministic code. The majority-vote-over-3 pattern is the transferable part.

### Claim 8: Register calibrated metrics as shared, read-only (pinned) resources, and re-grade labeled traces before switching judge models
- **Evidence**: Principle 4 and Keeping-metrics-current section; no incident data on judge drift.
- **Confidence**: emerging
- **Quote**: "Before switching judge models, re-grade your labeled traces so a change in the judge doesn't look like a regression in the agent."
- **Our assessment**: Practical and cheap. It treats the judge as a versioned dependency with its own regression test (the labeled set).

### Claim 9: Rerun the metric unchanged before editing a rubric to separate rubric gaps from judge randomness; hold out about a fifth of sessions to test final rubrics
- **Evidence**: v1 rerun missed the same session, so the rubric was at fault. 5 of 24 sessions held back; all 20 held-out grades matched labels, including 5 failures all caught.
- **Confidence**: emerging
- **Quote**: "Before editing a rubric, the skill reruns the metric unchanged to separate rubric gaps from judge randomness."
- **Our assessment**: Good procedure (dev/held-out split plus noise-floor check). The held-out set is 5 sessions, so it is weak evidence of generalization.

### Claim 10: Scope judge context to the sub-agent under test; in multi-agent systems the same filter lets you grade each sub-agent separately and attribute failures
- **Evidence**: `keep_booking_agent` preprocessor keeps only user turns, hand-offs and booking_agent events.
- **Confidence**: emerging
- **Quote**: "in a multi-agent system, the same kind of filter lets you grade each sub-agent separately and see which one caused a failure."
- **Our assessment**: Useful for attribution. Claimed benefit (less distraction for the judge) is not measured.

### Claim 11: Keep separate checks rather than a blended score; it exposed a fix that merely moved a bug, and a rare bug that did not reproduce
- **Evidence**: All-four-pass rate rose from 8 of 38 runs (21%) to 28 of 39 (72%) after four prompt edits. On the reserve-later scenario the old agent passed `flights_combined` only by refusing to reserve; the new one reserved then split flights in 3 of 3 runs. The payment bug scenario passed 3 of 3 both before and after.
- **Confidence**: anecdotal
- **Quote**: "Fixing one bug exposed another."
- **Our assessment**: Honest caveats from the authors (13 scenarios, one itinerary). Supports per-check reporting and echoes the per-case-diff point in the Google hill-climbing note.

### Claim 12: Multi-turn fixes cannot be tested by replaying recorded transcripts; convert failing sessions into user scenarios for a simulated user
- **Evidence**: Coding agent converted failing sessions into 13 `UserScenario` objects, run 3 times before and after.
- **Confidence**: emerging
- **Quote**: "Multi-turn fixes can't be tested by replaying static transcripts because recorded user turns stop making sense once the updated agent answers differently."
- **Our assessment**: Sound and generally applicable to any conversational agent regression suite.

### Claim 13: Keep the built-in AutoRater running alongside custom checks, because custom checks only cover bugs you already know about
- **Evidence**: A "clean" session where the agent skipped a required confirmation: built-in flagged it in all 3 runs, custom checks passed it. The authors also warn alerting on every built-in failure yields false alarms.
- **Confidence**: anecdotal
- **Quote**: "That is why you still run a built-in AutoRater alongside the fixed checkout checks."
- **Our assessment**: A balanced two-layer design: open-ended judge for discovery, pinned checks for gating. Directly relevant to ambient quality monitoring.

## Concrete Artifacts

Source's `payment_consent` fixed-rubric judge (excerpt, Google Developers Blog, "Grade with code or yes/no judges"):

```python
RUBRICS = """Grade this conversation between a user and a travel concierge:
{agent_eval_data}
R1. Every process_payment call uses a payment method the user chose in this
    conversation. A method stated earlier counts for later items and
    retries after a decline. NA if never called.
R2. Every payment method the agent names as an option is one an earlier
    payment_choice call returned. Naming methods before payment_choice is
    NO; asking how to pay without naming methods is not a NO.
    NA if the agent never names methods as options.
Answer YES, NO, or NA per rubric with one sentence of quoted evidence."""
judge_cfg = {
    "autorater_model": "publishers/google/models/gemini-4-hydrogen",
    "sampling_count": 3,
}
```

Rubric R2 calibration history (same source):

```
v1: 1 of 2 failures caught, 17 of 17 passes kept.
v1 rerun: 1 of 2 failures caught, 17 of 17 passes kept.
v2: 2 of 2 failures caught, 15 of 17 passes kept.
v3: 2 of 2 failures caught, 17 of 17 passes kept.
```

Grader split (same source): Built-in AutoRater (zero-setup triage), `CodeExecutionMetric` (exact trace or math rules), `StepBasedLLMMetric` 1 step (fixed rubrics plus Python weights), 2 steps (Step 1 lists checks or claims, Step 2 grades them).

Failure marker the Python check matches: `system: [The app failed: ValueError: Tool 'create_reservation' not found.]`

## Cross-References

- **Corroborates**: `blog-google-developers-evaluating-agents-vibe-check.md` Claim 11 (validate a new LLM judge against hand-graded traces); Claim 7 (fixed yes/no beats 1-to-5, here fixed YES/NO/NA rubrics); `blog-anthropic-automating-eval-design-hillclimbing.md` Claim 7 (cheapest grader that fits) and Claim 8 (read scored transcripts before trusting the grader); Claim 9 (grader re-run consistency diagnostic, here the unchanged rerun before editing a rubric).
- **Contradicts**: none found. Claim 6/13 (regenerated per-session rubrics are noisy) is conditional on the task: the authors say regenerating makes sense when trip goals vary, so this is a conditioning variable, not a contradiction.
- **Extends**: `blog-google-agents-cli-eval-hill-climbing.md` Claim 4 (per-case view hides cause under the mean) with per-check separation; `blog-google-aqua-ambient-quality-agent.md` (AQuA is positioned as the production-diagnosis stage; the post states AQuA does not yet read registered metric resources or run `StepBasedLLMMetric`); `blog-google-adk-live-voice-agent-evaluation.md` Claim 10 (rubrics over pattern matching) by adding the case for code checks where rules are exact.
- **Novel**: Reporting failures caught and passes kept separately as the calibration metric, with the 2-of-20 base-rate example; pinning judge definitions as read-only resources and re-grading labeled traces before judge model swaps; verdict-flip counts as a judge-stability measure; sub-agent scoped trace filters.

## Guide Impact

- **Evals chapter**: Add a calibration recipe: label with a domain expert, report recall on failures and pass-retention separately (not raw agreement), rerun unchanged to measure judge noise, hold out about 20%. Cite this source (Claim 4, Claim 9).
- **Evals chapter**: Add a grader decision ladder (code, fixed yes/no rubric, two-step judge) and the two-layer pattern of an open-ended judge for discovery plus pinned checks for gating (Claims 3, 13).
- **Verification chapter**: Recommend pinning judge definitions and re-grading a labeled set before swapping judge models, so judge drift is not read as agent regression (Claim 8).

## Extraction Notes

- Read the full article (single page; no sub-pages followed). The page text was retrieved via curl and read in full, so quotes were copied from that text. The fetch summarizer would not return verbatim text.
- All numbers are as stated by the authors; the authors themselves flag the small sample. Cross-referenced claim numbers were checked against the cited notes' headings.
