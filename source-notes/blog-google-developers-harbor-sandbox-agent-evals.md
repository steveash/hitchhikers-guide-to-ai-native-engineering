---
source_url: https://developers.googleblog.com/evaluating-sandbox-agents-with-harbor-on-gemini-platform/
source_type: blog-post
title: "Evaluating sandbox agents with Harbor on Gemini platform"
author: Dima Melnyk, Jonah Tang, Bo Zheng (Google)
date_published: 2026-12-16
date_extracted: 2026-12-17
last_checked: 2026-12-17
status: current
confidence_overall: emerging
issue: "#5691"
---

# Evaluating sandbox agents with Harbor on Gemini platform

> Agents that change files or services must be graded on both the final state (a script) and the trajectory (a judge); the post demonstrates this with a skill ablation (0/6 to 6/6) run on Google's preview Harbor evaluation service.

## Source Context

- **Type**: blog-post (Google Developers Blog, Dec. 16, 2026)
- **Author credibility**: A Cloud AI product manager and two software engineers. They build the service being described, so the post is also product marketing. Harbor itself is an open-source framework (Apache-2.0) from the creators of Terminal-Bench, and the authors say they collaborate with its maintainers.
- **Scope**: Why outcome-plus-trajectory grading is needed, Harbor task/ATIF formats, the managed Public Preview service, and one worked example: ablating an `expense-policy` skill. Does not cover judge design in detail (linked to other posts). All numbers are the authors' own, from one six-task dataset, two models, three runs each, on the vendor's own harness (`antigravity-cli`).

## Extracted Claims

### Claim 1: For agents that modify their environment, neither the final reply nor the trajectory can establish correctness; you need an outcome check plus a trajectory judge
- **Evidence**: Illustrative scenario (expense-audit `report.json` with wrong yen rate or missed $25 receipt rule); no measured incidence.
- **Confidence**: settled (logically sound; consistent with other notes)
- **Quote**: "Every command in the log can succeed while the saved report is still wrong."
- **Our assessment**: Buy it. It sharpens the "agents fail silently" point from the same team's earlier post by naming the inverse failure: a clean trajectory with bad state.

### Claim 2: Three ingredients are needed: reproducible starting environment, a sandbox, and an outcome check paired with a trajectory judge
- **Evidence**: Architectural argument, Figure 1 (not extractable as text).
- **Confidence**: emerging
- **Quote**: "A script verifies the final state of the environment. A judge grades how the agent got there."
- **Our assessment**: A useful checklist. Mocking external tools is mentioned as the way to avoid real side effects, but how to mock is not shown.

### Claim 3: A Harbor task is a plain Git-checkable folder (instruction, Dockerfile, task.toml, tests/test.sh), and runs are recorded in ATIF
- **Evidence**: Directory listing in the post; claim that 40+ harnesses are integrated.
- **Confidence**: emerging
- **Quote**: "It packages one agent task as a plain folder you check into Git:"
- **Our assessment**: The format is concrete and verifiable. The claim that Harbor/ATIF are "the de facto open formats" is the vendor's assertion and is not evidenced here.

### Claim 4: The outcome check is a deterministic script with a tolerance, hidden from the agent, and must itself be validated before spending tokens
- **Evidence**: tokyo-trip check: total within $0.005 and rejected IDs exactly match; `tests/` not mounted during the run; null agent scores 0/6 and reference solution 6/6 on local Harbor.
- **Confidence**: emerging
- **Quote**: "The tests/ folder is not mounted in the container while the agent works, so the agent cannot read it from disk."
- **Our assessment**: The "check the check" step (do-nothing agent = 0, reference solution = full marks) is cheap and transferable to any eval suite. Hiding the tests guards against reward hacking.

### Claim 5: Skills should be ablated: run identical tasks with and without the skill, changing nothing else, because skills cost context and upkeep and models keep improving
- **Evidence**: Method description plus the expense-policy example; stricter variants (remove only the skill under test; add a no-skills arm) are mentioned.
- **Confidence**: emerging
- **Quote**: "Each skill costs context and upkeep, and models keep improving, so the question to keep asking is whether a given skill still adds value."
- **Our assessment**: Strong, actionable method. Pinning container and check via immutable dataset revisions is what makes it clean. The post says the method generalizes to memory files, prompts, models and harnesses (not demonstrated).

### Claim 6: Ablation results were 0/6 without the skill and 6/6 with it, on both models across all three runs
- **Evidence**: gemini-3.8-flash and gemini-4-argon, HIGH thinking, 3 runs each, 6 tasks; rules exist only in the skill by construction.
- **Confidence**: anecdotal
- **Quote**: "On Revision 2 every run scored 6/6"
- **Our assessment**: Real but weak evidence about skills in general. The tasks were designed so the baseline cannot succeed (private rules appear nowhere else), so this shows the harness loads and uses a skill, not that skills help on realistic tasks. Authors' figures, not independently verified.

### Claim 7: Baseline failures were mostly agents searching until the time limit, not wrong guesses
- **Evidence**: Of 36 baseline trials: 30 hit the 600s limit, 3 hit the container memory limit, 1 stopped and asked for the policy; only 2 guessed (both wrongly rejected a $12.00 no-receipt parking line in taxi-and-lunch).
- **Confidence**: anecdotal
- **Quote**: "Of 36 trials, 30 ran to the 600-second limit hunting for Cymbal's rules, three hit the container memory limit, and one stopped and asked for the policy."
- **Our assessment**: Interesting: absent context makes agents burn budget rather than hallucinate. Pass rate alone would hide this, which supports reading trajectories.

### Claim 8: Missing the skill made trials at least 30x more expensive in input tokens
- **Evidence**: Single sentence, no per-model breakdown.
- **Confidence**: anecdotal
- **Quote**: "The search is also expensive: input tokens per trial were at least 30x higher without the skill."
- **Our assessment**: Plausible given 600s search loops, but the baseline is artificially hard (rules unfindable), so it is an upper-bound illustration rather than a typical saving.

### Claim 9: Models loaded the skill on their own, in all 36 trials, from only its name and description
- **Evidence**: Trajectory inspection; harness shows the model only name and description up front.
- **Confidence**: anecdotal
- **Quote**: "in all 36 trials the agent opened expense-policy/SKILL.md before reading the expense files, without being told to."
- **Our assessment**: Supports the view that the skill `description` is the loading trigger. The description used was highly specific ("Use when preparing, checking or totaling an expense report, for example /app/expenses.csv"), so it is a favorable case.

### Claim 10: Pass rate says that, trajectory says why; four outcomes map to specific fixes
- **Evidence**: Diagnostic rubric stated in the post.
- **Confidence**: emerging
- **Quote**: "Failed, and the agent never opened the skill. Fix the skill's description. It is all the model sees before it decides to load the skill."
- **Our assessment**: A clean decision table: never opened → fix description; opened but failed → fix instructions; passed without skill → retire skill or change task; fail without / pass with → keep. It can be automated with a custom metric checking the skill was opened before the report was written.

### Claim 11: Managed sandbox runs keep tasks, credentials and trajectories inside the customer's cloud project, with revisioned datasets and leaderboards
- **Evidence**: Product description: gVisor sandbox on short-lived Compute Engine VM, Cloud Storage output, immutable dataset revisions, per-revision leaderboard. Preview limits: antigravity-cli harness only, 16-vCPU VM, up to 10 parallel tasks.
- **Confidence**: anecdotal (vendor product statement)
- **Quote**: "When the tasks change, you save a new immutable revision, so a score always points to the exact tasks it ran on."
- **Our assessment**: The immutable-revision idea (score tied to exact task set) is vendor-neutral and worth keeping. Isolation claims are vendor statements; the post points to separate docs for Preview limits.

### Claim 12: Open problem: turning production trajectories into Harbor tasks is hard because live traces lack a clean start state, mocked tools and a deterministic check
- **Evidence**: Authors' stated future challenge.
- **Confidence**: emerging
- **Quote**: "A live trace shows how an agent worked against changing systems, yet leaves no clean starting container, mocked external tools, or deterministic test.sh check once state moves on."
- **Our assessment**: Honest limitation; it tempers the earlier note's advice to feed production traces back into golden datasets.

## Concrete Artifacts

Task folder layout (from the post):

```
tokyo-trip/
├── instruction.md          # Task prompt handed to the agent
├── environment/Dockerfile  # Starting files, tools, and optional skills
├── task.toml               # Timeouts, resource limits, or a prebuilt image
└── tests/test.sh           # Check that runs after the agent stops
```

Expected answer checked by `test.sh` for tokyo-trip (from the post):

```json
{"reimbursed_total": 856.66, "rejected_ids": ["E4", "E6"]}
```

The skill under ablation (from the post):

```
---
name: expense-policy
description: Cymbal's travel expense policy. Use when preparing, checking or totaling an expense report, for example /app/expenses.csv.
---
# Cymbal travel expense policy
Work out each expense line in this order:
1. **Currency.** Convert a non-USD amount to USD with the rate for the expense's date in `/app/rates.csv` (`amount * usd_per_unit`), and round the line to cents. The rules below use the USD amount.
2. **Alcohol** is never reimbursed. Reject the line.
3. **Receipts.** Reject a line over $25.00 that has no receipt.
4. **Meals** are capped at $60.00 per person per day. `people` is how many people a line covers. Meal lines on the same day share one cap. Pay up to the cap.
5. **Hotels** are capped at $250.00 per night (`nights`). Pay up to the cap.
Everything else is reimbursed in full. A capped line is not a rejected line.
```

Results table (as reported): both gemini-3.8-flash and gemini-4-argon, HIGH thinking, three runs each: Revision 1 (no skill) 0/6, 0/6, 0/6; Revision 2 (skill) 6/6, 6/6, 6/6.

Run command (from the post): `harbor run -p ./expense-policy -a <HARNESS> -m <MODEL>`

## Cross-References

- **Corroborates**: `blog-google-developers-evaluating-agents-vibe-check.md` Claim 1 (agents fail silently) and Claim 6 (change one variable at a time against a frozen dataset; the immutable revision plus identical-task ablation is a concrete instance). `blog-anthropic-claude-code-skills-lessons.md` Claim 10 (the description field is a trigger specification for the model) is consistent with the "fix the description if the skill was never opened" rule, and Claim 7 (skills should hold only what the model cannot infer) matches the design where rules exist only in the skill.
- **Contradicts**: None found. No contradiction issue filed.
- **Extends**: `blog-google-agents-cli-eval-hill-climbing.md` Claim 1 (eval loop) by adding sandboxed state-based grading; Claim 3 there (tool registered but not called) parallels "skill available but not opened". `blog-google-developers-evaluating-agents-vibe-check.md` Claim 5 (four layers of checks) by adding outcome scripts for stateful agents.
- **Novel**: Skill ablation as a first-class eval method with a four-way diagnostic; the observation that missing context produces timeouts and token burn (30/36 trials) rather than wrong answers; the hidden `test.sh` plus "check the check" with a null agent and reference solution.

## Guide Impact

- **guide/evals.md**: Add the outcome-check + trajectory-judge split for agents that mutate state, with the expense-report example, and the "check the check" step (null agent scores 0, reference solution scores full). Label figures as vendor-reported.
- **guide/evals.md**: Add a skill-ablation recipe (same tasks, with/without skill, frozen revisions) and the four-outcome diagnostic table.
- **guide/harness.md**: Where skills are discussed, state that the `description` is all the model sees before deciding to load a skill, and that "never opened" in trajectories is the signal to rewrite it (cite with Anthropic skills-lessons Claim 10).
- **guide/verification.md**: Note that a successful-looking trajectory is not evidence of a correct end state; pair it with a deterministic state check.

## Extraction Notes

- Read the full post (fetched raw HTML and converted to text); figures and the embedded video were not readable. Linked sub-pages (docs, notebook, related posts) were not followed; the related posts are partly covered by existing notes.
- Evidence base is small and vendor-authored; the 0/6 baseline is by construction. All numbers are reported figures, not verified. Model names (gemini-3.8-flash, gemini-4-argon) are as given in the post.
