---
source_url: https://simonwillison.net/2026/Dec/23/boris-cherny/
source_type: blog-post
title: "Quoting Boris Cherny (We are entering the software singularity)"
author: Simon Willison (quoting Boris Cherny, Head of Claude Code, Anthropic)
date_published: 2026-12-23
date_extracted: 2026-12-30
last_checked: 2026-12-30
status: current
confidence_overall: emerging
issue: "#5939"
---

# Quoting Boris Cherny (We are entering the software singularity)

> Simon Willison excerpts two paragraphs from Boris Cherny's essay giving self-reported, unverified metrics: Claude's share of merged code at Anthropic (low single digits in Feb 2025, >80% fifteen months later, "nearly 100%" now) and the collapse of the Claude Code team's planning horizon until they abandoned long-term roadmaps.

## Source Context

- **Type**: blog-post (Willison "quotation" post: two excerpted paragraphs, no Willison commentary). The quote's `cite` attribute points to Cherny's essay at https://borischerny.com/ai/2026/12/21/software-singularity.html, which was also read in full for this note (the essay is the primary source; claims below marked "essay" come from it, not from Willison's excerpt).
- **Author credibility**: Cherny leads Claude Code at Anthropic and is first-party for his own team's practice. He is also a vendor employee describing his own product, and the essay is an opinion piece with a promotional-leaning thesis.
- **Scope**: Two metrics (code share, roadmap horizon). No methodology, no definition of "code written by Claude", no denominators. The full essay adds a friction framing, output-multiplier and defect claims, and a candid failure anecdote.

## Extracted Claims

### Claim 1: Claude's share of merged code at Anthropic rose from a low single-digit percentage to nearly 100% in under two years
- **Evidence**: Self-report by the Claude Code lead; no methodology, no definition of "written by Claude", no data published.
- **Confidence**: emerging
- **Quote**: "When Claude Code launched in February 2025, Claude wrote a low single-digit percentage of the code merged at Anthropic. Fifteen months later, it wrote more than 80%. Today it’s nearly 100%, and I haven’t written a line by hand in over a year."
- **Our assessment**: Directionally consistent with other Anthropic first-party reports, but an unverified insider figure, not a benchmark. Note the scope: "merged at Anthropic" in the quote, whereas the triage framed it as Claude Code team code. Do not generalize to other organizations.

### Claim 2: Planning horizon on the Claude Code team collapsed until long-term roadmapping was abandoned
- **Evidence**: First-person account of successive roadmaps; durations given but no dates or scope.
- **Confidence**: emerging
- **Quote**: "Our first roadmap took 4-6 months to complete; the one after took 2-3 months; then one month; we have since given up on long-term roadmapping, and instead focus on improving our process for iterating and figuring out what to build next."
- **Our assessment**: Extends Fung's "out of date by month three" anecdote with a trajectory and an endpoint (no long roadmap). Single team, strongly tool-builder context; treat as a data point, not a prescription.

### Claim 3 (essay): The bottleneck shifts from coding to articulating what to build
- **Evidence**: Author's experience; no measurement.
- **Confidence**: anecdotal
- **Quote**: "I am increasingly finding that most of the work it takes to build software is no longer the coding; rather, it is articulating what should be built: the product problem, the high level system design, the process for verifying assumptions."
- **Our assessment**: Compatible with the corpus theme that specification and verification replace typing as the scarce skill.

### Claim 4 (essay): Team operating model is goal + shared approach, with individuals deciding execution
- **Evidence**: Description of own team's practice.
- **Confidence**: anecdotal
- **Quote**: "As a team we set a goal, agree on a shared approach, then we leave it up to individuals and sub-teams to decide how to get there."
- **Our assessment**: Concrete replacement for the abandoned roadmap; no detail on how alignment or failure is handled.

### Claim 5 (essay): Per-engineer output multiplier of 10-100x, with fewer shipped defects
- **Evidence**: Assertion only; no metric definition.
- **Confidence**: anecdotal
- **Quote**: "At Anthropic, the output of one product engineer is what the output of 10-100 engineers used to be a couple of years ago"
- **Our assessment**: Extremely wide range, undefined "output"; the weakest claim here. Also claims "shipped defects have decreased substantially", also unquantified.

### Claim 6 (essay): A bug passed every human and automated check; the response is to turn each failure into automation
- **Evidence**: Specific incident described: a March change that made Claude "forgetful" for two weeks; replayed review missed it with Opus 4.6, caught with Opus 4.7.
- **Confidence**: emerging (specific, and consistent with the published Anthropic quality postmortem in the corpus)
- **Quote**: "each failure is a test case that I examine, iterate on, and automate the solution for so that it does not happen again."
- **Our assessment**: Most actionable claim: the failure-to-regression-test loop, plus the observation that review models improve over time. Contrasts usefully with the 100%-AI-code headline: verification layers still missed a bug.

### Claim 7 (essay): Large projects shrink, but coordination with non-engineering functions remains the slowdown
- **Evidence**: Author's observation across his work and conversations.
- **Confidence**: anecdotal
- **Quote**: "In most cases the slowdown is caused by coordination with non-engineering functions, other teams and organizations, or a company’s own processes."
- **Our assessment**: A useful self-limiting caveat that tempers the singularity framing.

## Concrete Artifacts

```
Metric timeline (Cherny, essay, Dec 21 2026; excerpted by Willison Dec 23 2026):
  Feb 2025:  Claude-written share of merged code at Anthropic: low single-digit %
  ~May 2026 (+15 months): >80%
  Dec 2026:  "nearly 100%"
Roadmap horizon: 6-month plan -> first took 4-6 months -> 2-3 months -> 1 month -> long-term roadmapping dropped
Essay also cites: task length a model can finish ~50 min (Mar 2025) -> ~30-40 hours (skilled human time)
```

## Cross-References

- **Corroborates**: `blog-anthropic-ai-native-engineering-org.md` Claim 2 (six-month roadmap out of date by month three; same team, different author, same direction). Its Claim 1 (verification/review/security became bottlenecks) fits Claim 6 here.
- **Contradicts**: None filed. The 10-100x output claim sits in tension with more cautious corpus sources on measured productivity (e.g. the Pragmatic Engineer pieces), but the difference is evidence quality, not an opposing position on the same measurable claim.
- **Extends**: `blog-simonwillison-boris-cherny-quote.md` (Sep 2026, Claim 1: Claude-written code held to a higher bar; this note adds the adoption-share figures and the planning-horizon claim from the same author).
- **Novel**: A dated adoption-share trajectory (low single digit % -> >80% -> ~100%) and a stepwise roadmap-horizon collapse ending in abandoning long-term roadmaps; the "forgetful" bug replay across Opus 4.6/4.7.

## Guide Impact

- **teams.md**: Could cite the roadmap-horizon trajectory alongside Fung's Claim 2 as a vendor-reported, single-team data point, explicitly labeled unverified. Not a recommendation to drop roadmaps.
- **principles.md**: The failure-to-automation loop (Claim 6) supports an existing verification principle; the "articulation is the work" framing (Claim 3) supports spec-first emphasis.
- Do not use the 80%/100% figures as benchmarks; no methodology.

## Extraction Notes

- Willison's page is only the two excerpted paragraphs; the full essay at the cited URL was fetched and read. Claims 3-7 come from the essay and are labeled so.
- Opus 4.6/4.7 and other dates are as stated by the essay; not independently checked.
