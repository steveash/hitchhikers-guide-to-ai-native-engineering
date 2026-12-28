---
source_url: https://lucumr.pocoo.org/2026/12/27/endings-and-beginnings/
source_type: blog-post
title: "Endings and Beginnings"
author: Armin Ronacher
date_published: 2026-12-27
date_extracted: 2026-12-28
last_checked: 2026-12-28
status: current
confidence_overall: anecdotal
issue: "#5918"
---

# Endings and Beginnings

> Ronacher's year-end reflection argues that the bottleneck has moved from humans to slow verification systems, that agent-first languages and tooling will shut out non-agent users, and that people who opt out face a hard transition; it is first-hand but opinion-heavy.

## Source Context

- **Type**: blog-post (end-of-year essay on lucumr.pocoo.org; sections "New Bottlenecks", "Looking At Code", "Bringing My Friends Along", "No Going Back", "The Music Has Stopped", "Machines of Power", "The Next Generation"). Read in full from the markdown mirror `https://lucumr.pocoo.org/2026/12/27/endings-and-beginnings.md`.
- **Author credibility**: Armin Ronacher (Flask, Jinja2, Sentry; Pi coding agent author, now at Earendil). Heavily represented in this corpus as a practitioner.
- **Scope**: Personal reflection. Concrete experience reports are first-hand but unquantified; Blood figures and the Rust claim are asserted without measurement. Roughly half the essay (open source, governance, access, children) is values commentary rather than engineering evidence.

## Extracted Claims

### Claim 1: The bottleneck has shifted from humans to slow systems, with verification taking minutes instead of milliseconds
- **Evidence**: Author observation (rooms full of spinning laptop fans; engineers moving to ephemeral cloud boxes). No measurements.
- **Confidence**: anecdotal
- **Quote**: "What holds us back now are our inefficient systems."
- **Our assessment**: Revises his February "humans are the bottleneck" position. Plausible for loop-heavy workflows. Iteration speed (build, test, verify latency) is a harness-level investment, but no data is given. The cloud-box claim is a generalisation from his peer group.

### Claim 2: Cloud development boxes do not fix the problem, because verification latency is the same there
- **Evidence**: Author assertion.
- **Confidence**: anecdotal
- **Quote**: "But the problem is the same there: it takes us minutes to verify instead of milliseconds where we want to land."
- **Our assessment**: Worth flagging against the guide's cloud-agent advice: moving execution off the laptop is not the same as making feedback fast.

### Claim 3: There is a push toward languages and environments that are fundamentally faster to iterate on
- **Evidence**: Author observation; links to his "A Language For Nobody" post.
- **Confidence**: emerging
- **Quote**: "There is now a push to not just make languages that are more efficient for agents, but also to create programming environments that are just fundamentally faster to iterate on."
- **Our assessment**: Directionally consistent with his earlier post; no new evidence.

### Claim 4: Blood is 1.5 million lines written in two months and should not be dismissed as slop
- **Evidence**: Secondhand figures about someone else's project; the author gives no audit.
- **Confidence**: anecdotal
- **Quote**: "Blood is 1.5 million lines of code and was written in two months."
- **Our assessment**: Note the inconsistency with his Dec 13 post, which relays "under 12 hours" initial build and "35k commits". The two time scales are not necessarily contradictory (initial build vs. total) but the figures are unverified. Treat as an illustration of agent-built scale, not a quality claim; "not slop" is the author's judgement.

### Claim 5: Agent-oriented languages will ship without human documentation and with agent-only tooling and minimal, human-unreadable compiler output
- **Evidence**: Author observation of "new agentic languages"; no named examples beyond Blood.
- **Confidence**: emerging
- **Quote**: "Their compiler output is minimal and largely human unreadable but perfect for an agent to work with."
- **Our assessment**: Concrete design pattern (agent-targeted diagnostics) that would matter for harness design. The "throw all the things overboard" framing is a prediction, not a finding.

### Claim 6: Documentation hill-climbed for agents becomes terse and unreadable to people, which excludes non-agent users
- **Evidence**: Reasoned consequence; no examples cited.
- **Confidence**: anecdotal
- **Quote**: "The documentation, to the degree that it exists, is now frequently hill climbed to be efficient for agents rather than people, with exactly the results that you expect: terse and unreadable."
- **Our assessment**: Useful as a risk: optimising docs/context for agents can degrade human legibility. Compare with the guide's advice on writing for agents.

### Claim 7: Some projects are entirely agent-made and impenetrable to non-agent contributors; their authors may not be able to work in them without agents
- **Evidence**: Author observation, unnamed projects.
- **Confidence**: anecdotal
- **Quote**: "In some cases the developers that created those projects don't even know how to contribute to their own code bases without the help of agents, as script runners, makefiles and build setups are no longer maintained or might not even exist."
- **Our assessment**: A real failure mode: agent dependence with no human-runnable build path. A concrete mitigation (keep a human-runnable build/test entry point) is implied, not stated by the author.

### Claim 8: The argument over whether the technology works is settled, and the skeptic debate has moved to moral and community concerns
- **Evidence**: Author assertion.
- **Confidence**: anecdotal
- **Quote**: "The argument about whether this technology works is settled as the evidence is overwhelming."
- **Our assessment**: Strong claim stated without evidence; opinion. It conflicts with sources in the corpus reporting poor outcomes, but it is about adoption debate, not measured outcomes.

### Claim 9: Rust could fix most rustc performance with agents quickly, but its review- and RFC-driven culture cannot operate at agent speed
- **Evidence**: Author "knows for a fact" because "people do it"; no links.
- **Confidence**: anecdotal
- **Quote**: "But the Rust project cannot and does not want to be run the way Blood is run."
- **Our assessment**: Illustrates a governance mismatch between review-based maintenance and agent throughput. Unverified; the Rust project's own position is not represented.

### Claim 10: Agents can clone an existing project into a better version (faster, tailored, without legacy cruft)
- **Evidence**: Author experience: new Python and JavaScript implementations in three months, router firmware replacement, AirPlay-compatible implementation (tvpipe), Linux on an old iPhone, an agent deployed to a CarPlay adapter, vibecoded replacements for Photoshop/Premiere.
- **Confidence**: anecdotal
- **Quote**: "Today you can take a pre-existing project and have an agent clone it."
- **Our assessment**: First-hand but no quality or cost metrics. "Better version" is subjective. Fits the oracle-based reimplementation pattern in his Dec 13 post.

### Claim 11: When anyone can build impressive software fast, the output stops being impressive and effort can no longer be inferred from the artifact
- **Evidence**: Author reflection; says most of what he built is no longer even published on GitHub, and the work that mattered was Pi and Roam.
- **Confidence**: anecdotal
- **Quote**: "It's impossible to judge these things by the human creative energy that went into them, because you cannot tell any more."
- **Our assessment**: Relevant to hiring, portfolios and OSS signalling. Single-author observation.

### Claim 12: Some practitioners will leave the industry rather than adopt agents, and the choice is principled rather than about ability or money
- **Evidence**: Author's circle of acquaintances.
- **Confidence**: anecdotal
- **Quote**: "For most of the people I know, that is not a question of ability or even of money."
- **Our assessment**: Extends the "Communities of Not" note; sample is his own network.

### Claim 13: Open source could be destroyed by floods of low-quality generated code, or enable more ambitious software; which one happens depends on human collaboration
- **Evidence**: Scenario speculation.
- **Confidence**: anecdotal
- **Quote**: "There is a version of the future where Open Source will die a sorry death, destroyed by this newfound abundance of generated code."
- **Our assessment**: Framing only. Access skew (US$200/month plans) and open-weight models are stated as policy goals.

## Concrete Artifacts

No code, configs or transcripts. Concrete items from the source:

```
Experience report (Ronacher, "No Going Back", last three months of 2026):
- new implementations of Python and JavaScript (github.com/earendil-works/djs)
- several programming languages designed
- router firmware replaced with a custom one
- platform-independent AirPlay implementation for Jackbox-style games (github.com/mitsuhiko/tvpipe)
- Linux running on an old iPhone; a custom operating system
- an agent deployed to a hacked-up CarPlay adapter
- "vibecoded" replacements for Photoshop and Premiere
Blood: "1.5 million lines of code and was written in two months"
```

## Cross-References

- **Corroborates**: `blog-ronacher-the-coming-loop.md` (Claim 12: humans leave the loop; Claim 9: opting out is not feasible). This post cites it for "leaving the loop". `blog-ronacher-a-language-for-nobody.md` (Claim 8: agent-oriented code is not written for human readers; Claim 10: machine-made languages lose human community). `blog-ronacher-communities-of-not.md` (Claim 4: LLMs show up in work environments regardless of opt-in; Claim 1: identity from opposition).
- **Contradicts**: None filed. Minor discrepancy: Blood is described here as "1.5 million lines... written in two months" while `blog-ronacher-a-language-for-nobody.md` (Claim 5) relays "under 12 hours" initial build. These measure different things and both are unverified, so no contradiction issue was filed.
- **Extends**: `blog-ronacher-a-language-for-nobody.md` by adding the human-exclusion consequence (Claims 5-7 here), and `blog-ronacher-debugging-routers.md` (router work) as part of a broader experience list.
- **Novel**: (1) Explicit reversal that the human is no longer the bottleneck and verification latency is; (2) the risk that agent-built projects lose human-runnable build scripts; (3) agent-hill-climbed docs becoming unreadable to humans; (4) the claim that review-driven projects like Rust cannot absorb agent-speed change.

## Guide Impact

- **software-factories.md**: Add a caution that agent-only projects can lose human-runnable build/test entry points (Claim 7), citing this note as anecdotal; and that agent-targeted compiler output and docs reduce human legibility (Claims 5-6).
- **harness.md**: Add verification latency as a first-class harness metric (Claims 1-2): moving to cloud boxes does not help if verification still takes minutes. Anecdotal; pair with stronger sources such as the verification-loop notes.
- **principles.md / teams.md**: Cite Claims 11-12 only as attributed opinion on effort signalling and opt-outs; do not present as evidence.
- **CONTRADICTIONS.md**: No new entry.

## Extraction Notes

- Full text read from the `.md` mirror (about 14 KB); the HTML fetch tool returned only a summary, so all quotes were copied from the mirror text.
- No sub-pages followed; linked posts ("the-final-bottleneck", "the-coming-loop", "a-language-for-nobody") are either already in the corpus or not needed. "The Final Bottleneck" (Feb 2026) has no source note here and could be a candidate.
- Per triage, the "Bringing My Friends Along", governance and children sections are treated as attributed opinion.
- Cross-reference claim numbers were checked against the headings in the cited notes.
