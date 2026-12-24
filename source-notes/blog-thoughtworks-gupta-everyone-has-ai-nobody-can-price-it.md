---
source_url: https://www.thoughtworks.com/insights/blog/machine-learning-and-ai/everyone-has-ai-nobody-can-price-it
source_type: blog-post
title: "Everyone has AI. Nobody can price it"
author: Nikunj Gupta (Thoughtworks)
date_published: 2026-12-23
date_extracted: 2026-12-24
last_checked: 2026-12-24
status: current
confidence_overall: emerging
issue: "#5872"
---

# Everyone has AI. Nobody can price it

> A Thoughtworks practitioner argues that vendor-measured adoption numbers describe only phase two of a five-phase money-to-return chain, and offers four value drivers (Change, Cost, Ownership, Durability), a "spread" metric, and a "record baselines now" practice as a way to judge AI value claims when no historical baseline exists.

## Source Context

- **Type**: blog-post (Thoughtworks Insights, "AI and ML" / "Technology strategy"; published 2026-12-23; discovered via the trusted `thoughtworks` feed). Read in full from the page HTML; the page links mostly to external survey reports, which were not followed (the article's figures are treated as secondary context).
- **Author credibility**: Nikunj Gupta, Thoughtworks. The article is first-person ("A team I worked with", "In 18 months of working this way") and carries the standard disclaimer: "The statements and opinions expressed in this article are those of the author(s) and do not necessarily reflect the positions of Thoughtworks." The framework is explicitly the author's own derivation, not an empirical finding.
- **Scope**: Covers measuring AI *value* (not usage) at the organization level, with one delivery-team example. It does not cover tooling, telemetry setup, or engineering practice. All survey figures (McKinsey, Bain, Thoughtworks CIO Survey, Deloitte) are cited second-hand and self-reported.

## Extracted Claims

### Claim 1: Adoption numbers are vendor-measured and answer a different question than "what came back"
- **Evidence**: Argument from billing structure; Intercom's $0.99-per-resolution Fin pricing is given as a contrast case. McKinsey State of AI 2026 (1,719 respondents) is cited for "nearly nine in ten" using AI regularly and 37% attributing some EBIT impact.
- **Confidence**: emerging
- **Quote**: "What nobody bills for is whether the work itself changed, so nobody measures that."
- **Our assessment**: Plausible and consistent with other corpus notes. The billing-drives-measurement explanation is the author's inference, but it is a useful framing. The 37% figure is self-reported belief, which the author acknowledges.

### Claim 2: Money becomes return in five ordered phases, and adoption metrics cover only the second
- **Evidence**: Conceptual model (bought and switched on, used, work done differently, new way better, gain banked in a budget/headcount plan/delivery date). No empirical test.
- **Confidence**: emerging
- **Quote**: "The number reported as adoption describes the second phase of five, and the three that carry the money are measured by nothing at all."
- **Our assessment**: A clean, citable decomposition. Note the article is slightly inconsistent in its own text (the pull-quote says "One conversion rate out of four is known" against a five-phase chain), so cite the five-phase model, not the pull-quote's counts. The "measured by nothing at all" is overstated, since the article itself later describes two studies and a team column that measure phase three.

### Claim 3: Adoption became the default measure because buying outpaced building baseline records
- **Evidence**: Thoughtworks Global CIO Survey 2026 (3,200 CIOs, July 2026): 88% agree AI adoption is moving faster than governance structures can adapt (95% among retail CIOs). Bain survey of 951 companies (June 2026): among those that measured, nearly 40% came in below 10% savings against targets of 11% to 20%, yet 90% are increasing AI budgets.
- **Confidence**: emerging
- **Quote**: "So the only measurement in place when the tool lands is the one that came with it, and that one counts usage."
- **Our assessment**: Persuasive mechanism. The author correctly flags that "Every figure in this field is self-reported". The survey numbers are context only and were not independently verified here.

### Claim 4: A same-unit "actuals" board column gives a cheap directional signal that work changed
- **Evidence**: Anecdote of one team: a feature broken into 10 stories estimated at 50 points before AI; a board column added for what the work actually took, in the same unit as the estimate. The 35-point outcome is a hypothetical ("Say those 10 stories came in at 35 points"), not a reported result.
- **Confidence**: anecdotal
- **Quote**: "Estimates drift once everyone knows they are being compared against actuals, so treat what follows as a directional signal about whether work changed rather than as a financial figure."
- **Our assessment**: Low-cost and practical, and the drift caveat is honest. Note that the example gives no real measured outcome. Compare Malykhin's story-point re-estimation, which has the same bias risk.

### Claim 5: Saved time is not value until it is converted into something that can be pointed at
- **Evidence**: Reasoning from the example: 15 "freed" points could go into the next story, the backlog, untracked spare time, or a moved release date, and "Only the last is money."
- **Confidence**: emerging
- **Quote**: "Saving time is not the same as creating value. The gap between the two is where most AI business cases quietly fail."
- **Our assessment**: Agree with the distinction. "Most AI business cases" is an unsupported generalization. Note that "only the last is money" is a strict view, since capacity moved into the next story is arguably also delivered value.

### Claim 6: Four value drivers (Change, Cost, Ownership, Durability), derived from Koller et al., separate value from activity
- **Evidence**: Author maps the four cornerstones of *Value: The Four Cornerstones of Corporate Finance* (Koller, Dobbs & Huyett, 2010) to four driver questions. The author states the derivation is theirs.
- **Confidence**: emerging
- **Quote**: "The four drivers below are my derivation from those cornerstones, not the book's."
- **Our assessment**: A reasoned framework, not evidence. The Ownership mapping is the stretchiest (the book's principle concerns which company owns an asset), which the author admits. Useful as a checklist.

### Claim 7: A claim's failed driver, not its score, is the actionable output; ownership is not a stage
- **Evidence**: The delivery team passed Change but could not answer Cost because "the licenses, the enablement and the platform bill sit with a central team".
- **Confidence**: anecdotal
- **Quote**: "When a claim reaches you, the useful question is not how many of the four it passes. It is which one it fails, because that failure is the instruction."
- **Our assessment**: Good diagnostic framing. Ordering (Change, then Cost, then Durability, with Ownership spanning all three) is reasoned, not tested.

### Claim 8: A gain is only bankable when one person holds both the metric and the budget line
- **Evidence**: Argument plus the Thoughtworks CIO survey: a third of CIOs held personally accountable for AI ROI lack authority to fully influence how it is managed, rising to 42% at organizations above 1,000 employees.
- **Confidence**: emerging
- **Quote**: "converting it into money needs one person who holds both."
- **Our assessment**: Strong organizational point with a survey data point. The author claims a central team can't change the work and the work team has no budget line, which matches the pattern of split ownership in the Kamelman note.

### Claim 9: Redesigning workflows correlates with EBIT impact, but the evidence is weak
- **Evidence**: McKinsey: among organizations saying AI reached at least 5% of EBIT, nearly three-quarters report fundamentally redesigned workflows against a quarter of everyone else. Bain (June 2026) is cited for the same conclusion.
- **Confidence**: anecdotal
- **Quote**: "It is the weakest number in this article, because the same respondents reported both halves of it"
- **Our assessment**: The author's own caveat is the right reading; treat as a hint at best.

### Claim 10: Rigorous AI measurement existed only where per-unit work records and staged rollouts pre-existed
- **Evidence**: Two studies cited second-hand: 5,179 customer support agents (about three million chats) with 14% more issues resolved per hour; 4,867 software developers with 26% more completed tasks. Both used staged release to leave a comparison group.
- **Confidence**: emerging (studies are real per the author but not verified here)
- **Quote**: "The record gave them something to count. The staged release gave them something to count it against."
- **Our assessment**: Useful for explaining why most orgs cannot measure. The 26% developer figure is likely from the multi-company RCT work already known in the field; the source does not name the studies, so don't cite the figures from this note.

### Claim 11: If a baseline was never recorded it cannot be recreated, so record three not-yet-AI workflows now
- **Evidence**: Argument; the delivery team did it "with a single extra column on a board they were already using."
- **Confidence**: anecdotal
- **Quote**: "Recording work is cheap. Recreating a record afterward cannot be done."
- **Our assessment**: Simple, actionable and low-risk advice. "Three" is arbitrary. Strongly worth echoing: baseline before rollout.

### Claim 12: Leadership should track "spread" (how many parts of the business produced value) rather than an enterprise average
- **Evidence**: Reasoning only; no data.
- **Confidence**: anecdotal
- **Quote**: "an enterprise average describes nobody."
- **Our assessment**: Interesting and cheap to adopt. Compare how the guide treats team-level versus org-level metrics.

### Claim 13: There is no published guidance on adjusting AI value measurement to org size, or on measuring when no baseline exists
- **Evidence**: Author's literature search; McKinsey's five-layer framework (April 2026) and the Accenture/SEI maturity model (June 2026) are named as assuming measurable baselines.
- **Confidence**: anecdotal
- **Quote**: "I could find no published guidance anywhere on how AI value measurement should change with organization size."
- **Our assessment**: A negative claim from one author's search, so treat as a gap flag, not fact.

## Concrete Artifacts

Five-phase chain (paraphrase of article text, not a quote): bought and switched on, used, work done differently, new way better, gain removed from a budget/headcount plan/delivery date.

Four-driver table (from the article's "Expand table" section):

```
Cornerstone (Koller et al.)   -> Driver     -> Question
The conservation of value     -> Change     -> Did anything downstream actually move?
The core of value             -> Cost       -> Did it return more than it cost to get here?
The best owner                -> Ownership  -> Can whoever holds the number act on it?
The expectations treadmill    -> Durability -> Does it hold once it is the new normal?
```
Source: Gupta, "Everyone has AI. Nobody can price it" (Thoughtworks, 2026-12-23).

Delivery-team example numbers: one feature, 10 stories, 50 points estimated pre-AI; a board column records actuals in the same unit; hypothetical outcome of 35 points leaves 15 points of freed capacity.

## Cross-References

- **Corroborates**: `blog-thoughtworks-kamelman-token-crisis.md` Claim 5 (Duolingo reversed AI-activity metrics because usage does not correlate with value) agrees that activity is a poor proxy for value; Claim 9 (no one owns the aggregate outcome) parallels this article's Ownership driver. `blog-anthropic-claude-code-google-cloud-costs-roi.md` Claim 9 (ROI along adoption, satisfaction and impact versus a baseline) and Claim 11 (define a unit of work) match the "record the unit of work" advice.
- **Contradicts**: None found. No contradiction issue filed.
- **Extends**: `blog-thoughtworks-malykhin-quantifying-ai-adoption.md` Claim 8 (AI reduced a 3-point story by about one point) is the kind of story-point-versus-actuals signal this article endorses, with its drift caveat; this article adds the step from "work changed" to "gain banked". `blog-anthropic-claude-code-google-cloud-costs-roi.md` Claim 10 (time/effort/volume impact metrics) is extended with a "converted to money" test.
- **Novel**: The five-phase money-to-return chain, the Change/Cost/Ownership/Durability checklist, the "which driver fails" diagnostic, the "spread" metric, and the argument that unrecorded baselines cannot be recreated.

## Guide Impact

- **Economics chapter (`guide/economics.md`)**: Add a short passage distinguishing adoption/usage metrics from "work changed" and "gain banked", citing this note (Claims 1, 2, 5) alongside the Anthropic ROI note's adoption/impact split. Add the four-driver checklist as an optional claim-testing tool, flagged as one author's derivation.
- **Verification/evals chapters (`guide/evals.md`, `guide/verification.md`)**: Add a one-line recommendation to record baselines (unit-of-work actuals in the same unit as estimates) before AI reaches a workflow, with the drift caveat (Claims 4, 11).
- **Economics chapter**: Note the ownership split (metric holder versus budget holder) as a failure mode for ROI accounting (Claim 8).

## Extraction Notes

- Read the full article from the page HTML. No linked external reports were followed; survey figures are second-hand and self-reported, per the Prospector's guidance.
- The article contains duplicated pull-quotes and a minor internal inconsistency ("One conversion rate out of four" versus five phases); noted under Claim 2.
- Quotes were copied from the extracted page text; the second Claim 9 quote is a contiguous fragment ending before the following clause.
