---
source_url: https://www.thoughtworks.com/insights/articles/judgment-checkpoints
source_type: blog-post
title: "Judgment checkpoints: Using AI feedback to turn tacit knowledge into explicit knowledge"
author: John Elliott (Global Managing Director, Thoughtworks)
date_published: 2026-12-03
date_extracted: 2026-12-05
last_checked: 2026-12-05
status: current
confidence_overall: anecdotal
issue: "#5111"
---

# Judgment checkpoints: Using AI feedback to turn tacit knowledge into explicit knowledge

> A Thoughtworks article proposing a four-move loop (place checkpoint where the rule cannot be stated, log accept/edit/override with a reason, convert repeated reasons into skill instructions, retire the checkpoint against a preset override-rate threshold), with an explicit never-retire exception for irreversible calls; evidence is one first-person case and borrowed research.

## Source Context

- **Type**: blog-post (Thoughtworks Insights article, Technology strategy / Generative AI)
- **Author credibility**: Senior Thoughtworks executive and author of the book *What Must Be True*. The basis is one self-built research skill (later the application "Vantage") plus citations to Polanyi, Klein, Nonaka and Takeuchi, DAgger, and the automation literature. No metrics, no second-party replication.
- **Scope**: Method for converting expert judgment into written skill instructions; four channels for eliciting expert reactions; the case where expert and builder differ; limits and failure modes; organizational ownership. Does not give logging schemas, concrete thresholds, or tooling. Note the author is a consulting-firm leader, and the framing includes firm-asset/ownership arguments.

## Extracted Claims

### Claim 1: Experts cannot state most of what they know but reliably recognize wrong answers, so a flawed AI draft is the best elicitation device
- **Evidence**: Opening vignette (a strategist who cannot state her rule but spots a flaw in a draft); Polanyi and Klein cited. Conceptual, not measured.
- **Confidence**: emerging
- **Quote**: "Experts can’t write down most of what they know, but they reliably recognize a wrong answer when they see one."
- **Our assessment**: Well grounded in decades of cognitive research (recognition vs recall) and matches practitioner experience. The AI-specific step (use the draft as the stimulus) is plausible; no comparison against interviews is shown.

### Claim 2: The logged reason, not the decision, is the unit of captured knowledge
- **Evidence**: Argument; the author's case example where overrides with reasons became rules.
- **Confidence**: anecdotal
- **Quote**: "The one line matters more than the decision. Without it you have a record of outcomes and nothing to codify."
- **Our assessment**: Sound and actionable. Cheap to implement; the same observation applies to code review comments vs approve/reject counts.

### Claim 3: Checkpoint placement test: put a human gate wherever you cannot yet write the instruction
- **Evidence**: Stated as the first of four moves; applied in the author's research skill ("pauses at every fork").
- **Confidence**: anecdotal
- **Quote**: "If you can only say “I’d know it when I saw it,” that is where the skill should stop and show you its work."
- **Our assessment**: A useful, simple heuristic that turns "where should humans review?" from risk-only into knowledge-gap-driven. Relies on honest introspection, which is the very thing the article says is unreliable.

### Claim 4: Repeated reasons become rules; rerun the same case to test the rule
- **Evidence**: Step three of the method; case example where five overrides became five written rules.
- **Confidence**: anecdotal
- **Quote**: "If the override recurs, the rule is wrong or incomplete, and the expert’s next reaction will say how."
- **Our assessment**: Rerunning the same case is a cheap regression test for each new rule. Good fit with eval-driven skill iteration.

### Claim 5: Retire a checkpoint when its override rate stays under a threshold set in advance for a preset number of runs
- **Evidence**: Stated method; grounded by analogy to scaffolding fading and automation literature (autonomy expands only as reliability is demonstrated). In the case example the pauses "came out over the following months". No actual thresholds or run counts given.
- **Confidence**: anecdotal
- **Quote**: "Set a threshold for the override rate and a number of runs in advance. When a gate stays under the threshold for that many runs, it has given up what it had. Remove it."
- **Our assessment**: The most novel element for our corpus: an explicit exit criterion for human review gates. Missing: how to pick numbers, and how to handle low-volume gates where "N runs" is statistically thin.

### Claim 6: Irreversible or non-delegable calls keep a human gate regardless of override rate
- **Evidence**: Stated exception; later tied to "taste" tier where never-retire checkpoints "mark where it sits".
- **Confidence**: emerging
- **Quote**: "Calls that are irreversible, or that carry consequences the author wouldn’t delegate to a junior colleague, keep a human in place regardless of the override rate."
- **Our assessment**: Consistent with the corpus's reversibility-based autonomy calibration. The "wouldn’t delegate to a junior colleague" test is a handy phrasing.

### Claim 7: Most teams treat review as a safety control with no way to tell when a gate has finished its work, so gates either stay forever or are cut on instinct
- **Evidence**: Assertion about the field; no survey.
- **Confidence**: anecdotal
- **Quote**: "That view offers no way to tell when a review step has finished its work."
- **Our assessment**: Reframes HITL as a learning mechanism with a lifecycle rather than a static control. Plausible and matches common experience; unsupported by data.

### Claim 8: Only the written-down rule is an asset the author owns; model improvement accrues to the vendor's customers collectively
- **Evidence**: Argument; author concedes "some of the gain is theirs" (models improved over the same period as his skill).
- **Confidence**: anecdotal
- **Quote**: "A rule written into a skill can be read, audited, shared with a colleague, and carried to a different model."
- **Our assessment**: Good argument for externalizing judgment into skills/instructions (portable, auditable). The attribution of gains to rules vs. model is not isolated in the case, so treat "the rules are the asset" as a position, not a finding.

### Claim 9: Four channels elicit expert reactions with different yield: marked-up drafts, gamified rating, live checkpoints, agentic red teaming
- **Evidence**: Comparison table (what each captures, reason attached, new expert time). Qualitative.
- **Confidence**: emerging
- **Quote**: "A team that trains only on published work is studying the answers with the working erased."
- **Our assessment**: Marked-up drafts (e.g., past PR review comments) as zero-cost tacit-knowledge source is a practical, under-used idea. For gamified rating, the advice to ask "why" on a fraction of ratings, concentrated where raters disagree, is specific. Red teaming "adds no new knowledge" is an honest limit.

### Claim 10: Agentic red-team judges should run on a mix of models, since single-model judges share blind spots
- **Evidence**: Assertion.
- **Confidence**: anecdotal
- **Quote**: "Agents built on a single model share its blind spots and will approve each other’s errors."
- **Our assessment**: Plausible and consistent with multi-model review practice; no evidence given here.

### Claim 11: When expert and builder are different people the method fails for organizational reasons; three commitments must precede the build
- **Evidence**: Author experience described in general terms; no cases.
- **Confidence**: anecdotal
- **Quote**: "Three commitments made before the build prevent it: access to marked-up drafts as well as finished work, a fixed allotment of expert hours each week, and a place in the interface where the reason for a correction can be captured."
- **Our assessment**: Actionable adoption checklist. Also notes the common sequence failure (recover knowledge after launch from users), which matches thumbs-up/down feedback being too late and reasonless.

### Claim 12: Expert judgment falls into three tiers (rules, contextual judgment, taste); the loop works on the first, partly on the second, and not on the third
- **Evidence**: Taxonomy drawing on Harry Collins; conceptual.
- **Confidence**: emerging
- **Quote**: "Taste. This stays with the person. The checkpoints that never retire mark where it sits."
- **Our assessment**: Honest scoping that prevents over-claiming. Useful for deciding which gates are candidates for retirement.

### Claim 13: Three failure modes of retiring gates: author skill decay, fluent-but-wrong output passing review, and recalibration after model changes
- **Evidence**: Bainbridge (1983) cited for decay; mitigations proposed (spot audits, cold reread of sampled accepts, reopen retired gates after a model change). No empirical test.
- **Confidence**: emerging
- **Quote**: "After a model change, reopen the retired gates for a few runs."
- **Our assessment**: Valuable because it closes the loop on Claim 5: retirement is reversible and should be re-verified on model upgrades. Logging accepts "as carefully as overrides" is a notable, specific recommendation.

### Claim 14: Skill authorship should be held by the most senior experts, with budgeted time; otherwise junior judgment is encoded at scale
- **Evidence**: Argument for leaders; no data.
- **Confidence**: anecdotal
- **Quote**: "Delegating it to whoever is most comfortable with the tools produces skills that encode junior judgment at scale."
- **Our assessment**: Directionally persuasive; may be impractical (senior experts are the scarcest resource) and the article does not discuss that tradeoff beyond "budget".

### Claim 15: The author's case: five overrides on day one became written rules; three more the next day; pauses were removed over months
- **Evidence**: First-person account of one research skill built in May, run on public companies; later used as basis of the Vantage application.
- **Confidence**: anecdotal
- **Quote**: "I hadn’t written any of them down before the skill showed me a draft that broke them."
- **Our assessment**: Only empirical support in the piece: n=1, self-reported, author-promoted product, model gains not separated. Illustrative, not evidentiary.

## Concrete Artifacts

```
Four moves (verbatim step headings, John Elliott, "Judgment checkpoints"):
1. Place a checkpoint wherever you cannot yet state the rule.
2. Log every decision with its reason.
3. Convert repeated reasons into instructions, then rerun.
4. Retire the checkpoint when your decision becomes predictable.
Exception: gates for irreversible / non-delegable calls never retire.
```

```
Channel comparison table (source's "Four ways to get the reaction"; condensed):
Marked-up drafts   | past corrections         | reason: yes, in margin | new expert time: none
Gamified rating    | quick judgments, many users | reason: only if asked | seconds per rating
Live checkpoints   | corrections at the fork  | reason: yes, if logged | high at first, then falling
Agentic red teaming| breaches of rules captured | reason: yes, by rule | only on disputed cases
```

```
Suggested measures (source, "Who should hold the pen"):
"rules captured, checkpoints retired, and the override rate at the gates that remain."
Examples of rules from the author's research skill: inventory source types before analysis;
test whether question framing contaminated findings; anchor the central argument, then verify it.
```

## Cross-References

- **Corroborates**: `blog-langchain-human-judgment-improvement-loop.md` Claim 1 (most critical organizational knowledge is tacit; explicit extraction from experts needed) and Claim 6 (judge calibration against expert examples). `blog-thoughtworks-tiffany-beyond-quick-win-human-judgment.md` Claim 6 (expert human decisions should feed back to improve the AI system). `blog-addyosmani-earning-taste-judgment.md` Claim 9 (keep a "wrong log"; calibrate autonomy per task by cost and reversibility) is close to this note's reason-log and never-retire exception.
- **Contradicts**: None filed. Mild tension, which is a difference of framing rather than a contradiction: `blog-thoughtworks-tiffany-beyond-quick-win-human-judgment.md` Claim 1 treats human-in-the-loop as "not a temporary measure", whereas this note treats most gates as retirable. Both agree some judgment stays human (this note's Claim 6 and 12), so it is a conditioning variable (which gate), not a contradiction.
- **Extends**: `blog-thoughtworks-kumar-govindarasu-sonawane-human-in-the-loop-not-enough.md` Claims 1-2 (review that cannot keep up is not a safeguard): this note supplies a lifecycle and a retirement criterion for review gates. `blog-langchain-human-judgment-improvement-loop.md` Claim 5 (manual review scales poorly; convert judgment to automated evaluators): this note gives the mechanism for deriving the rules. `blog-thoughtworks-kamelman-unbundling-expertise.md` Claim 3 and Claim 6 (externalizing a coherent model is the bottleneck; experts who never made reasoning explicit may be disappointed): this note offers a concrete method for forcing the externalization.
- **Novel**: (a) preset override-rate threshold and run count as a gate-retirement rule; (b) one-line reason logging as the codification unit; (c) reopening retired gates after a model change and rereading sampled accepts cold; (d) marked-up drafts and gamified "why" ratings as tacit-knowledge sources; (e) three-tier rules/contextual/taste split to decide what can ever retire; (f) mixed-model judge panels as successors to retired gates.

## Guide Impact

- **Chapter 03 (verification)**: Add a "gate lifecycle" subsection: human review gates should have an explicit retirement criterion (override-rate threshold over N runs, set in advance), a never-retire class (irreversible/non-delegable), and a re-open trigger on model change. Cite as anecdotal/emerging; pair with the Kumar et al. note for the scale-failure argument.
- **Chapter 00 (principles)**: Where human judgment placement is discussed, add the placement test ("can you write the instruction?") and the recognition-over-recall rationale.
- **Chapter 05 (team adoption)**: Add the pre-build commitments (access to drafts, fixed expert hours, a place to capture reasons) and the recommendation that senior experts author skills; flag the cost tradeoff.
- Any skills/instructions chapter: frame rules written into skills as portable, auditable owned artifacts, noting the author's own caveat that model gains are not separable from rule gains.

## Extraction Notes

- Full article read from the raw HTML text (page is a single article; no sub-pages needed). The WebFetch summarizer refused verbatim reproduction, so quotes were taken from the downloaded page text; the source uses typographic apostrophes and quotes, preserved here.
- No code, metrics or sample sizes in the source; the case example is n=1 and author-reported. Hence `confidence_overall: anecdotal`.
- Linked books/papers (Polanyi, Klein, Nonaka & Takeuchi, DAgger, Bainbridge, Parasuraman et al.) were cited but not independently verified.
- No contradiction issue filed; see Cross-References.
