---
source_url: https://claude.com/resources/articles/how-t-mobile-uses-claude
source_type: blog-post
title: "How T-Mobile uses Claude to reimagine the customer experience"
author: Anthropic (claude.com Resources; no byline; quotes T-Mobile CIO Jeff Simon)
date_published: 2026-12-17
date_extracted: 2026-12-18
last_checked: 2026-12-18
status: current
confidence_overall: anecdotal
issue: "#5711"
---

# How T-Mobile uses Claude to reimagine the customer experience

> Vendor-published enterprise customer story: T-Mobile builds a knowledge graph of a system before changing code, runs an in-house platform (NexCode) that generates code and tests and reviews as code is written, and uses an RCA agent system (MIRA) whose fixes are human-approved. All figures are vendor-reported and unvalidated.

## Source Context

- **Type**: blog-post (vendor customer story, Enterprise / Claude Code category, 8 min read)
- **Author credibility**: Published by Anthropic about a paying customer, so it is marketing with a commercial interest on both sides. The only named speaker is Jeff Simon, EVP and CIO of T-Mobile. No methodology, baselines, sample sizes or measurement periods are given.
- **Scope**: Covers the T-Mix launch, the knowledge-graph workflow, NexCode, MIRA and the human-oversight statement. It does not describe NexCode's or MIRA's architecture, model configuration, prompts, review rules or failure modes. It does not say how "critical issues" are defined or what the 70% is a percentage of. Per the Prospector's triage, all numbers are treated as vendor-reported claims.

## Extracted Claims

### Claim 1: Before changing code on interconnected legacy systems, T-Mobile engineers first ask Claude to build a knowledge graph of the system and use it to find dependencies
- **Evidence**: Narrative description; one anecdote of mapping "one of its most complex systems over a single weekend" and proposing fixes for recent customer problems. No metrics on accuracy of the map or the fixes.
- **Confidence**: anecdotal
- **Quote**: "Before changing any code, they use that map to understand how neighboring applications behave and identify dependencies."
- **Our assessment**: A concrete, transferable workflow: map first, then change. It matches the "understand before editing" pattern in many notes, but the article gives no detail on how the graph is represented, stored or kept current. It also does not say whether the graph is reused across sessions or regenerated. Worth recording as a pattern, not as evidence of effectiveness.

### Claim 2: Most of the knowledge-graph work happens in Claude Code in the terminal
- **Evidence**: A single sentence of assertion.
- **Confidence**: anecdotal
- **Quote**: "Most of this work happens in Claude Code, directly in the terminal where engineers already work."
- **Our assessment**: Notable mainly as a vendor statement that exploration and mapping on large systems are done with a general-purpose terminal agent rather than a bespoke tool. The bespoke platform (NexCode) is used for generation and review.

### Claim 3: NexCode, an in-house AI development platform, turns requirements and designs into standards-compliant code plus unit tests, and reviews code as it is written
- **Evidence**: Description only. No architecture given.
- **Confidence**: anecdotal
- **Quote**: "It also reviews new code as it's written to catch problems before customers see them."
- **Our assessment**: Illustrates the "wrap the model in an in-house platform that encodes company standards" pattern, similar to NAB's context library. Details that would make it actionable (how standards are encoded, how review is triggered) are absent.

### Claim 4: After NexCode rollout T-Mobile reports 2x feature delivery speed in T-Life, 70% of critical issues caught at first review level, 3x screen/analytics development, and doubled app release cadence
- **Evidence**: Vendor-reported figures with no baseline, definition or measurement method. The "about three days down to one" is the only unpacking of the 3x.
- **Confidence**: anecdotal
- **Quote**: "70% of critical issues are now caught at the first level of review, before customers see them."
- **Our assessment**: Do not treat as independent evidence. The 70% is ambiguous (of what denominator? caught by AI review or by human review?). The 2x speed and 2x release cadence are plausibly the same underlying change counted twice. Attribute to T-Mobile/Anthropic whenever cited.

### Claim 5: MIRA agents search systems and code for a root cause, write a proposed fix, and route it to the owning developer, who reviews and approves before shipping
- **Evidence**: Process description plus one metric: root-cause time cut by more than half for straightforward API failures.
- **Confidence**: anecdotal
- **Quote**: "They send the fix to the developer who owns that code, and an engineer reviews and approves it before it ships."
- **Our assessment**: The routing-to-code-owner step is the useful design detail: the agent proposes, the owner of the code approves. Note the scope qualifier: the ">50%" applies only to "straightforward API failures", whereas the hours-to-minutes claim (Claim 6) is broader and from an executive.

### Claim 6: Tracing issues through a transaction flow went from hours or days to minutes
- **Evidence**: Executive testimonial, no data.
- **Confidence**: anecdotal
- **Quote**: "Before we started working with Claude, tracing issues through a transaction flow would commonly take hours, if not days,"
- **Our assessment**: Inconsistent in magnitude with the article's own measured claim ("more than half" for straightforward API failures, i.e. not a 100x improvement). The gap suggests the headline "minutes" applies to a best-case subset. Treat as a ceiling, not a typical result.

### Claim 7: Cheaper investigation lets engineers address low-impact issues that would otherwise not be prioritized
- **Evidence**: Assertion by the article.
- **Confidence**: anecdotal
- **Quote**: "Some issues affect only a small number of people and can be particularly difficult to track down."
- **Our assessment**: An economic argument (lower cost of investigation shifts the prioritization threshold) that is plausible and useful for the economics chapter, but unquantified here.

### Claim 8: Human oversight and a security/governance review preceded expansion
- **Evidence**: Statement of policy.
- **Confidence**: anecdotal
- **Quote**: "T-Mobile also completed security and governance reviews before expanding Claude's use across its software engineering teams."
- **Our assessment**: Consistent with other enterprise stories: governance review first, then wide rollout, with humans retaining production decisions. No detail on what the review covered.

### Claim 9: T-Mix, a nationwide launch on November 5, was delivered in a few months with Claude assisting requirements review, coding, testing and refinement
- **Evidence**: Single case; no counterfactual timeline.
- **Confidence**: anecdotal
- **Quote**: "T-Mobile brought T-Mix to life in just a few months."
- **Our assessment**: The article credits Claude together with "modernized technology and engineering expertise", so the AI contribution cannot be isolated.

## Concrete Artifacts

```
Workflow described (claude.com article, "Building better customer experiences starts behind the scenes"):
1. Ask Claude (in Claude Code, terminal) to build a knowledge graph of the system and what it connects to.
2. Use the map to understand neighboring applications and find dependencies.
3. Only then change code.

MIRA flow (article, section on MIRA):
trace customer transaction across apps -> identify potential root cause -> write proposed fix
-> send to developer who owns the code -> engineer reviews and approves -> ship

Vendor-reported metrics (unvalidated):
- 2x speed of new feature delivery in T-Life
- 70% of critical issues caught at first level of review
- 3x screen/analytics development (about 3 days -> about 1)
- 2x app software release cadence
- >50% faster root cause for straightforward API failures
- 140M+ customers (context)
```

## Cross-References

- **Corroborates**: `blog-cursor-nab-legacy-migration.md` (enterprise wrapping coding agents in an in-house context/standards layer, and legacy comprehension before change); `blog-pragmaticengineer-ai-sre-oncall.md` (AI investigation agents accelerate root-cause work while engineers keep decisions).
- **Contradicts**: None found.
- **Extends**: `blog-anthropic-accenture-pilot-to-production.md` and `blog-anthropic-block-fable-orchestration-migrations.md` as further Anthropic-published customer stories, adding a telecom/consumer-app example.
- **Novel**: The named "knowledge graph first, then change code" workflow on legacy interconnected systems; NexCode and MIRA (no prior note mentions them or T-Mobile); the route-fix-to-code-owner approval step.

## Guide Impact

- **Chapter harness (`harness.md`)**: Candidate anecdote for a "map the system before editing" pattern, cited as a single vendor-reported case.
- **Chapter economics (`economics.md`)**: Use only as an attributed vendor-reported data point; note the inconsistent magnitudes (Claims 5 and 6) and missing baselines.
- **Chapter teams (`teams.md`)**: Supports "governance review, then rollout, humans approve production changes" and route-agent-output-to-code-owner.

## Extraction Notes

- The page was fetched in full from claude.com, including the introduction, three sections and closing. It contains no sub-pages of substance; the linked "customer story" was not followed.
- Quotes were copied from the raw page text. Claim 6's quote ends with a comma as in the source because it is a split quotation.
- Per the Prospector's guidance, only the three items asked for (knowledge graph, NexCode, MIRA) are treated as the core; the other claims are minor.
