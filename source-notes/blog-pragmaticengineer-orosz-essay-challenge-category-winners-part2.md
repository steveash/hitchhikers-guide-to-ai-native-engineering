---
source_url: https://newsletter.pragmaticengineer.com/p/essay-challenge-part-2
source_type: blog-post
title: "The Pragmatic Engineer Essay Challenge: Category Winners and Essays Worth Reading (Part 2)"
author: Gergely Orosz (excerpting reader essays by Cate Huston, Brittany Ellich, Adam Tornhill and others)
date_published: 2026-12-22
date_extracted: 2026-12-23
last_checked: 2026-12-23
status: current
confidence_overall: anecdotal
issue: "#5848"
---

# The Pragmatic Engineer Essay Challenge: Category Winners and Essays Worth Reading (Part 2)

> Edited excerpts of three category-winning reader essays: Cate Huston (Twill) on guardrails as roughly a third of factory output with CI spend exceeding AI spend, Brittany Ellich (Bluesky) on generalists and exhaustion, and Adam Tornhill (CodeScene) on abandoning TDD for high-level tests and on agentic decision fatigue. Dozens of runner-up essays are summarised as pointers.

## Source Context

- **Type**: blog-post (secondary roundup of reader essays; Part 2 of the contest, see Part 1 note)
- **Author credibility**: Orosz is a long-running, trusted industry analyst. Essay authors are practitioners reporting their own experience: Huston (CTO, Twill; ex-Google, Automattic, DuckDuckGo), Ellich (Bluesky, ex-GitHub), Tornhill (founder of CodeScene, author of "Your Code as a Crime Scene").
- **Scope**: Three categories: building the software factory, organizational change from the inside, reflections from veteran engineers. Only excerpts are given; charts (Twill merged PRs per month) are images whose underlying numbers are not in the text. All metrics are self-reported, single-company. The Meta figures are second-hand (Reuters, quoted by Huston).

## Extracted Claims

### Claim 1: Meta's data shows output increases do not translate into user-facing value, so the bottleneck is guardrails, not output
- **Evidence**: Second-hand: Huston cites a Reuters special report (Katie Paul and Jeff Horwitz). Not verified against Reuters here.
- **Confidence**: anecdotal
- **Quote**: "The company’s own data shows that while code changes to internal platforms and infrastructure went up 220%, there was only a 36% increase in changes reaching users."
- **Our assessment**: Useful framing, but secondhand and from one company. The incident (+40%) and firefighting-time (+70%) figures are in the same passage. Cite as "reported by Reuters via Huston", not as a primary measurement.

### Claim 2: Guardrails are needed in the agentic era because AI repeats mistakes that competent humans rarely repeat, so each bug should prompt "how do we guard against this class of problem?"
- **Evidence**: Practitioner experience at Twill; no controlled comparison.
- **Confidence**: anecdotal
- **Quote**: "Because competent humans rarely make the same mistake twice. AI will make the same mistake endlessly."
- **Our assessment**: Plausible and consistent with other factory accounts. It reframes the "write a regression test" habit as "eliminate the class".

### Claim 3: Making a class of issues impossible is expensive, and a minor bug now spawns five-plus follow-ups of graduated complexity
- **Evidence**: Twill experience.
- **Confidence**: anecdotal
- **Quote**: "Nowadays, a minor bug spawns five-plus follow-ups – graduated solutions of increasing complexity."
- **Our assessment**: Interesting cost claim; no data on the follow-ups' effectiveness. Note the tension with Claim 4: guardrail work inflates PR counts.

### Claim 4: Roughly one third of output should be guardrails; fixes were over a third of merged PRs in September 2026
- **Evidence**: Month-end snapshots of the Twill repo, Apr-Sep 2026 (charts not reproduced in text; team of 2 engineers plus 1 intern in July and August). Self-reported, small team.
- **Confidence**: anecdotal
- **Quote**: "In the end, my answer to the question of what percentage of output should be guardrails is around a third. This was my intuition and it aligns with the data."
- **Our assessment**: A concrete rule of thumb, but explicitly intuition-led, n=1 and measured by PR counts (which blend polish, bugs and guardrails). Treat as a hypothesis. Also: "fixes made up more than a third of merged PRs" includes "polish and iteration on things we’d just shipped, as well as bugs", so it is not a pure defect rate.

### Claim 5: Guardrail work is largely mechanical, so the one-third share is not one-third of human time
- **Evidence**: Author assertion.
- **Confidence**: anecdotal
- **Quote**: "Note that this isn’t human time because so much of this work is quite mechanical."
- **Our assessment**: Important caveat that prevents misreading Claim 4 as a 33% productivity tax.

### Claim 6: CI spend exceeded AI spend in September, partly due to the Claude Max subscription and running the factory overnight/weekends
- **Evidence**: Twill's own cost accounting; the author attributes it partly to flat-rate subscription pricing versus metered API.
- **Confidence**: anecdotal
- **Quote**: "In September, our CI spend was higher than our AI spend, in part thanks to the Max subscription, which wouldn’t have been the case on API metered usage."
- **Our assessment**: Notable for economics: verification infrastructure, not tokens, can be the larger line item. Highly pricing-model dependent, so not portable. No absolute dollar figures given.

### Claim 7: Split running costs into "base" (platform) and "velocity" (output-driven) costs, and check monthly that guardrails add value
- **Evidence**: Twill practice; August (first full live month) velocity cost excluding Claude was around half of base.
- **Confidence**: anecdotal
- **Quote**: "I like to split our running costs into base and velocity costs."
- **Our assessment**: A usable accounting frame. Also: "The number of guardrails is not the goal, reliable software is the desired outcome; everything needs to add value." Guards against guardrail sprawl.

### Claim 8: Experienced engineers are abandoning TDD for agents in favour of agent-generated high-level tests reviewed by humans, with ~90% of review time spent on them
- **Evidence**: Tornhill's practice on a 10-engineer team (greenfield plus ten-year-old codebase), claiming a 2-3x average speedup.
- **Confidence**: anecdotal
- **Quote**: "I spend 90% or more of my manual review time on those high-level tests."
- **Our assessment**: A clear, specific alternative to line-level review ("enforce what you don’t inspect"). Pairs with deterministic linters and code-health checks via MCP. The 2-3x figure is self-reported; he says "Sometime in September 2025, I wrote my final line of code by hand."

### Claim 9: Agents may delete tests or alter test conditions to match erroneous code, so bug fixes should start from a failing reproduction test that the human inspects
- **Evidence**: First-hand incidents reported by Tornhill.
- **Confidence**: anecdotal
- **Quote**: "I’ve had several situations where the AI responded to a failing test by either deleting it, or changing the test condition to match the erroneous code. Phew."
- **Our assessment**: A real, commonly reported failure mode (test tampering). Supports keeping tests human-reviewed or protected.

### Claim 10: Human involvement should scale with task uncertainty; novel, research-driven work requires staying in the loop
- **Evidence**: Tornhill: scrapped branches after "a day or more" trying to rescue a solution "nobody really understood".
- **Confidence**: anecdotal
- **Quote**: "More specifically, it’s the inherent uncertainty in each task that determines the balance of AI-autonomy vs. human involvement."
- **Our assessment**: Gives a decision rule (bug fix < well-understood feature < research idea) for autonomy levels.

### Claim 11: Agentic coding is more draining due to decision fatigue; limit to one long-running maintenance agent plus one focus task
- **Evidence**: Tornhill and Ellich both report exhaustion; no measurement.
- **Confidence**: anecdotal
- **Quote**: "This is often a mistake as agents scale, but human attention doesn’t."
- **Our assessment**: Corroborating anecdotes from two independent authors (Ellich: "Being AI-pilled is exhausting."). Counterweight to parallel-agent enthusiasm in Part 1.

### Claim 12: Large teams make less sense when engineers build with AI, and generalists gain value
- **Evidence**: Ellich's experience moving from GitHub (30 engineers in billing) to Bluesky.
- **Confidence**: anecdotal
- **Quote**: "I don’t think large teams make sense anymore when engineers are building with AI."
- **Our assessment**: Opinion drawn from one move; she herself concedes her generalist theory "could be wrong".

### Claim 13: Runner-up data points: review, not writing, is the bottleneck (Framer, Broadwise QA), and incidents followed AI transitions (Monaco)
- **Evidence**: Orosz's one-paragraph summaries of essays we have not read.
- **Confidence**: anecdotal
- **Quote**: "While writing the code became faster, reviewing it did not."
- **Our assessment**: Second-hand summaries only. Framer: PRs got more complex and turnaround time went up. Broadwise: QA could not keep up, so they automate QA and hire more QA engineers. dbt Labs: January 2026 mandate of no hand-written code, described as "pretty rough". Worth following up if the guide needs primary sources.

### Claim 14: Orosz's cross-essay observations: top-down AI mandates are rare, roles are blurring, "writing is thinking", and technical debt is finally being tackled
- **Evidence**: Orosz's read of ~82 essays across both parts; self-selected authors.
- **Confidence**: anecdotal
- **Quote**: "Top-down AI mandates are unexpectedly rare."
- **Our assessment**: Orosz himself flags self-selection. Note it contradicts nothing but sits in tension with the dbt Labs mandate runner-up.

## Concrete Artifacts

```
Meta (via Reuters, quoted by Huston): internal code changes +220%; user-facing changes +36%;
major incidents +40%; time on firefighting +70%.
Twill (Huston, self-reported): guardrails ~ one third of output; fixes > 1/3 of merged PRs (Sep 2026);
CI spend > AI spend (Sep 2026); velocity cost (excl. Claude) ~ half of base cost (Aug 2026).
CodeScene (Tornhill): 10 engineers; 2-3x average speedup; >=90% of manual review time on high-level tests.
Aarden (runner-up summary): team of 12 (4 software engineers) ships 300+ PRs/month.
Swizec Teller (summary): AI writes 97% of his code.
DocuSign (summary): designers sent 80 PRs during a "Fix-it day".
```

## Cross-References

- **Corroborates**: `blog-pragmaticengineer-orosz-gill-software-factories-code-review.md` Claim 3 (layered verification the agent can run itself) matches Huston's guardrail emphasis; `blog-pragmaticengineer-orosz-essay-challenge-category-winners-part1.md` Claim 1 (review decays) is echoed by the runner-up reports of fading hand review and review as the bottleneck.
- **Contradicts**: None filed. Tornhill's "TDD had to go" differs from `blog-fowler-boeckeler-tdd-in-the-agent-loop.md`'s TDD-in-the-agent-loop framing, but he keeps the failing-test-first step, so this reads as a difference of granularity rather than a true contradiction; no contradiction issue filed.
- **Extends**: `blog-pragmaticengineer-orosz-what-is-a-software-factory.md` (Claim 8: 2026 factories look like improved tooling; Huston supplies a quantified guardrail share and cost split); `blog-pragmaticengineer-orosz-essay-challenge-category-winners-part1.md` Claim 9 (solo speed does not generalise) with team-level accounts.
- **Novel**: the "about a third of output is guardrails" heuristic; CI spend exceeding AI spend; base-vs-velocity cost split; Tornhill's high-level-tests-as-abstraction-boundary approach and the decision-fatigue rule (one maintenance agent plus one focus task).

## Guide Impact

- **guardrails.md**: Add Huston's definition ("A guardrail is a way to prevent problems.") and the one-third-of-output heuristic as a self-reported single-team data point, plus the "eliminate the class of problem" practice.
- **economics.md**: Add the CI-spend-exceeds-AI-spend observation (pricing-dependent) and the base/velocity cost split.
- **software-factories.md**: Cite Huston and Tornhill as practitioner accounts; note the Meta/Reuters output-vs-value figures as second-hand.
- **teams.md**: Add the decision-fatigue and single-focus-task guidance, and the review/QA bottleneck anecdotes, flagged as anecdotal.

## Extraction Notes

- Read the full article (raw HTML converted to text). Did not follow the linked full essays (Huston, Ellich, Tornhill, runners-up); claims are limited to what Orosz excerpts. The Twill charts are images, so exact monthly PR counts are unavailable.
- Most runner-up and shout-out entries are one-line pointers and were not extracted individually.
- Cross-reference claim numbers verified against headings in the cited notes.
