---
source_url: https://latent.space/p/inside_the_ai_training_data_market_gabe_greenberg_g2i/
source_type: discussion
title: "Inside the AI Training Data Market — Gabe Greenberg, G2i"
author: Gabe Greenberg (G2i founder/CEO), interviewed by swyx (Latent Space)
date_published: 2026-11-27
date_extracted: 2026-12-09
last_checked: 2026-12-09
status: current
confidence_overall: anecdotal
issue: "#5489"
---

# Inside the AI Training Data Market — Gabe Greenberg, G2i

> A sponsored vendor interview that contributes a practitioner's framing of RL-environment/task design (difficulty calibration, verifiers, seed data, rubrics) plus a view of how frontier labs buy human-expert data; engineering yield is thin and mostly anecdotal.

## Source Context

- **Type**: discussion (32-min podcast recorded at AI Engineer CODE; transcript read via the VTT file linked from the episode page)
- **Author credibility**: Greenberg runs G2i, a vendor that sells human-expert data and RL environments to frontier labs (self-reported ~$15M revenue last year, ~$100M this year). First-hand market view, but he is a seller with a commercial interest; the episode is sponsored by G2i.
- **Scope**: Covers how labs buy data, task/verifier design for RL environments, pricing by average handling time, and demand outlook. Gives no verifier implementations, metrics, code, or labeling pipelines. Business content (revenue, TAM, fundraising, the ORC pitch) is deliberately not extracted.

## Extracted Claims

### Claim 1: Good training tasks must sit just beyond the model's current ability; too hard and they become evals
- **Evidence**: Practitioner assertion from a vendor producing tasks for labs; no data.
- **Confidence**: anecdotal
- **Quote**: "But if you make them too hard, they become evals."
- **Our assessment**: A useful, memorable framing of the train/eval boundary: the same artifact (task plus verifier) is a training signal when it is solvable in a few steps and an eval when it is out of reach. Consistent with common RL curriculum intuition, but unquantified.

### Claim 2: The target difficulty is "a few steps away" from what the model does today, so the task is efficiently trainable
- **Evidence**: Assertion; no measured pass-rate band given.
- **Confidence**: anecdotal
- **Quote**: "So you need to make them just hard enough that they're a few steps away from what the model can do today, so they're trainable and efficiently trainable."
- **Our assessment**: Directionally right, but the source offers no operational definition (pass-rate range, number of samples). Do not cite as a threshold.

### Claim 3: Building RL environments is a distinct discipline from production software; it has more layers (verifiers, tasks, seed data) and different anti-patterns
- **Evidence**: Based on screening and training senior engineers; no examples of specific anti-patterns given.
- **Confidence**: anecdotal
- **Quote**: "Like there's verifiers, there's tasks, there's the seed data you put in."
- **Our assessment**: Names the components of an environment (task, seed data, verifier) that map onto agent eval design. The specific anti-patterns are not enumerated, so little is actionable.

### Claim 4: Task calibration is a learned skill that even staff-level engineers must be trained in
- **Evidence**: G2i runs large trainings where a contributor is paid only if the task meets a quality bar.
- **Confidence**: anecdotal
- **Quote**: "That's a science and an art, and you have to teach people almost like playing, instead of playing one poker game at a time, you know, online you can play four or five."
- **Our assessment**: Suggests task/eval authoring is a skill with a learning curve, not a mechanical step. Supports treating eval authoring as dedicated work.

### Claim 5: SWE-bench's original instructions had "massive holes", and instructions that spell out the fix are poor benchmark prompts
- **Evidence**: Greenberg's characterization, with G2i having helped on a later benchmark; no specifics on which instances.
- **Confidence**: anecdotal
- **Quote**: "it was just from the out, the get-go the instructions were bad."
- **Our assessment**: Consistent with the broader literature on benchmark validity problems, but a passing remark, not an audit. Cite only as corroboration, and note the transcript is auto-generated, so the wording may be imperfect.

### Claim 6: Screening for "agentic" fluency is the key hiring filter for RL-environment builders, and the test keeps changing
- **Evidence**: Anecdote; initially watching candidates code agentically, plus a 30-minute systems-design exercise contrasting production-app vs RL-environment design.
- **Confidence**: anecdotal
- **Quote**: "we're looking for people who are agentically pilled."
- **Our assessment**: Interesting that the test is "can you execute" on a product-like task rather than algorithm puzzles, and that the speaker admits it goes stale within three months. Low weight.

### Claim 7: Lab demand has shifted from volume and raw correctness to behavior, taste, and gap analysis
- **Evidence**: Vendor's observation of customer requests; Claude Opus cited as an example of refinement.
- **Confidence**: anecdotal
- **Quote**: "Now, there's so much more about behavior and taste."
- **Our assessment**: Relevant to eval design: correctness-only verifiers are being supplemented by rubrics and judgment-based criteria. Supported by the later remark that single tasks can carry "hundreds of rubrics".

### Claim 8: Tasks can carry hundreds of rubrics, and are priced by average handling time, with iterate-and-return review cycles
- **Evidence**: Description of G2i's pricing and workflow; quoted rate of $250/hour for staff engineers.
- **Confidence**: anecdotal
- **Quote**: "Average handling time, AHT."
- **Our assessment**: Gives a rough cost model for high-quality expert-authored tasks (hours to weeks each, with revision loops). Useful as a cost reference for anyone budgeting a custom eval suite; vendor pricing, not independently verified.

### Claim 9: Labs buy off-the-shelf datasets that rivals can also buy, trading exclusivity for a lower price
- **Evidence**: Vendor's account of contract practice.
- **Confidence**: anecdotal
- **Quote**: "If you sell off-the-shelf data-"
- **Our assessment**: Business-side; the engineering implication is that training-data (and by extension benchmark/environment) overlap between labs may be larger than assumed. Weakly supported; not guide-critical.

### Claim 10: Multi-system, long-horizon company data (the same entities across Slack, email, GitHub, Linear) is valued because computer-use agents fail on entity confusion
- **Evidence**: A concrete failure illustration (two similar names conflated by the third environment).
- **Confidence**: anecdotal
- **Quote**: "By the third, you know, um, environment, it's confusing these two and screwing things up."
- **Our assessment**: A rare concrete failure mode for computer-use agents: cross-application entity disambiguation. Anecdotal but plausible and usable as a test-design idea for agent evals.

### Claim 11: Verifiability is expected to shape the next domains (CAD, mechanical engineering, chip design)
- **Evidence**: Prediction; the interviewer notes chips suit "formally verifiable" work with Verilog.
- **Confidence**: anecdotal
- **Quote**: "I feel like chips, chips is a more for, like, a formally verifiable thing-"
- **Our assessment**: The remark is the interviewer's, not Greenberg's. It echoes the idea that domains with checkable outputs get automated first, but it is speculation.

## Concrete Artifacts

```
Components of an RL environment named by the guest (G2i, ~6:46 "Tasks, seed data, and verifiers"):
  - task
  - seed data
  - verifier
Pricing unit: average handling time (AHT); e.g. staff engineers at $250/hour x ~10 hours => long-horizon task.
Review loop: delivered tasks are ~80-90% accepted; remaining ~10% sent back for iteration.
```
Attribution: paraphrased from the interview transcript (VTT) at the episode page; figures are spoken, vendor-reported estimates. No code or configs in the source.

## Cross-References

- **Corroborates**: `blog-cursor-reward-hacking-benchmarks.md` (benchmark quality problems and verifier/benchmark exploitation, in general terms); `blog-anthropic-automating-eval-design-hillclimbing.md` (eval authoring as engineered work with a difficulty target, in general terms).
- **Contradicts**: None found. No contradiction issue filed.
- **Extends**: `blog-hamel-eval-smell.md` (eval design pitfalls), by adding the vendor-side view that eval and training tasks differ mainly by difficulty.
- **Novel**: The training-data vendor market view (exclusivity vs off-the-shelf, AHT pricing, why labs do not build in-house data operations); no existing note covers it.

## Guide Impact

- **Evals/verification chapters**: Optionally cite the "too hard, they become evals" framing as an anecdotal one-liner on the relationship between training tasks and evals; do not make a chapter claim on this source alone.
- **Economics chapter**: AHT pricing and the $250/hour staff-engineer figure could serve as an illustrative cost point for expert-authored eval or environment tasks, flagged as vendor-reported.
- No changes recommended to core engineering guidance; yield is low.

## Extraction Notes

- The episode page has only a summary, show notes, and chapters; the full transcript was obtained from the VTT file linked on the page (auto-generated, so wording may contain transcription artifacts). All quotes are verbatim fragments from that transcript.
- No sub-pages followed. The page is sponsored by G2i; treat the guest's claims as vendor perspective.
- Business content (revenue, TAM, pricing negotiations, ORC product pitch) intentionally omitted per Prospector guidance.
