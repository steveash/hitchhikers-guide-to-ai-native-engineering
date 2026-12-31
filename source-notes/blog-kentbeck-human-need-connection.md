---
source_url: https://newsletter.kentbeck.com/p/human-need-connection
source_type: blog-post
title: "Human Need: Connection"
author: Kent Beck
date_published: 2026-12-30
date_extracted: 2026-12-31
last_checked: 2026-12-31
status: current
confidence_overall: anecdotal
issue: "#5957"
---

# Human Need: Connection (Kent Beck)

> Beck argues that agent-assisted development should be designed to encourage human connection, critiques one-repo-per-developer "re-soloing" as driving collaboration underground, and offers three untested genie prompts for finding peers who share your code.

## Source Context

- **Type**: blog-post (Kent Beck's *Software Design: Tidy First?* newsletter; short essay; fifth post in the "Human Need" series after `blog-kentbeck-human-need-flow.md`, `blog-kentbeck-human-need-beauty.md`, `blog-kentbeck-human-need-mastery.md` and `blog-kentbeck-human-need-significance.md`; filed via the `kent-beck` trusted feed).
- **Author credibility**: Creator of XP and TDD; see `blog-kentbeck-trust-factory.md`. Speaks from personal experience and explicitly says he lacks answers for part of the topic.
- **Scope**: Connection with peers (shared codebase) and with customers/users. No data, code or tooling results. A sponsored Google Antigravity block mid-essay is ignored. Reader comments were not extracted.

## Extracted Claims

### Claim 1: The ability to create value is mostly gated by the ability to connect with people
- **Evidence**: Author's personal experience (he describes himself as autistic and finding people baffling, yet works better when connected).
- **Confidence**: anecdotal
- **Quote**: "Turns out that my ability to create value is mostly gated by my ability to connect with people."
- **Our assessment**: Plausible and consistent with the rest of the series, but a single-person anecdote. It frames connection as productivity-relevant, not merely pleasant.

### Claim 2: The design question is what a genie optimized for human connection would look like, and Beck has no complete answer
- **Evidence**: Framing of the post; he explicitly declines to argue connection is good.
- **Confidence**: anecdotal
- **Quote**: "Ask it & then mostly answer, “I dunno but sure would be nice.”"
- **Our assessment**: Same hypothesis-generating method as the siblings. Treat everything below as idea generation, not findings.

### Claim 3: Smaller teams have inverted "people per project" into "projects per person", and solo repos only drive collaboration underground
- **Evidence**: Assertion by an experienced practitioner; no data on team outcomes.
- **Confidence**: anecdotal
- **Quote**: "making every developer a solo developer with their own repo doesn’t eliminate collaboration, it just drives it underground."
- **Our assessment**: A direct challenge to the "one developer + agents per repo" pattern. Plausible (duplicated work, hidden coupling), but untested here; the triage question about team-level evidence remains open.

### Claim 4: Peers working with agents share a "kitchen" and need a collective consciousness of the problem, the solution, and its futures
- **Evidence**: Builds on Ward Cunningham's Episodes pattern language, mentioned earlier in the series.
- **Confidence**: anecdotal
- **Quote**: "He describes the need to build & maintain a collective consciousness about the problems being solved, the solution as it currently stands, & what I’d now call “futures”, the optionality embedded in the problem & the solution."
- **Our assessment**: Links to the "futures" idea in `blog-kentbeck-features-and-futures.md`. Useful vocabulary for shared context across agent-assisted developers.

### Claim 5: Genie prompts can already help find collaborators among peers, but the output must be followed by actually talking to people
- **Evidence**: Three suggested prompts (see Concrete Artifacts); no reported results.
- **Confidence**: anecdotal
- **Quote**: "And then follow up by actually talking to the people identified."
- **Our assessment**: The prompts are cheap to try (git history analysis, cross-repo search) and plausible, but unvalidated. The key point is the agent is a matchmaker, not a substitute for the conversation.

### Claim 6: Connecting with customers/users is a different problem (common ground), and Beck cannot yet say how a genie would help
- **Evidence**: Author's admission; notes usage-data analysis is not what he means, and raises privacy and "creepy" concerns.
- **Confidence**: anecdotal
- **Quote**: "I’m drawing a blank on how I’d ask the genie to help me connect with, for example, users."
- **Our assessment**: An honest open problem. Useful as a gap statement: agent tooling for user-conversation introductions is unaddressed.

### Claim 7: Direct conversations with users produce his best work
- **Evidence**: Personal experience.
- **Confidence**: anecdotal
- **Quote**: "I just know that I do my best work when I have those conversations."
- **Our assessment**: Consistent with Significance post's emphasis on seeing real users; anecdotal.

## Concrete Artifacts

Prompts suggested by Beck (untested; Source: "Human Need: Connection", 2026-12-30):

```
Look back through the last 1000 commits. Who would be most interested in the changes I’ve just made?
Has anyone recently solved a similar problem to what I’m working on?
Are there big areas of duplication across code bases? Who worked on them? What abstractions would simplify & unify them?
```

## Cross-References

- **Corroborates**: `blog-kentbeck-human-need-significance.md` (value of seeing real users; same series framing). `blog-kentbeck-human-need-flow.md` and `blog-kentbeck-human-need-mastery.md` share the series' "genie" design-question method.
- **Contradicts**: None. No contradiction issue filed.
- **Extends**: The Human Need series (adds connection as a fifth need); `blog-kentbeck-features-and-futures.md` ("futures" vocabulary reused for shared team awareness).
- **Novel**: The "re-soloing" critique (projects per person) and concrete peer-finding prompts; not present in sibling notes.

## Guide Impact

- **teams.md**: Add a caveated note that solo-developer-plus-agents setups may push collaboration underground, citing Claim 3 as practitioner opinion, not evidence. The three prompts could be listed as optional experiments.
- **delegation.md** / **interactive-sessions.md**: At most a brief mention that agent workflows can include a "who else should know about this" step; Beck proposes no mechanism beyond the prompts.

## Extraction Notes

- Full page fetched with curl and the post body read in full; quotes copied from it with curly quotes preserved. No sub-pages followed.
- Thin by design (no data), consistent with sibling notes. Comments not extracted.
