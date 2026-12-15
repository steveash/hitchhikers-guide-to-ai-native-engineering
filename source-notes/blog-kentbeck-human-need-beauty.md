---
source_url: https://newsletter.kentbeck.com/p/human-need-beauty
source_type: blog-post
title: "Human Need: Beauty"
author: Kent Beck
date_published: 2026-12-14
date_extracted: 2026-12-15
last_checked: 2026-12-15
status: current
confidence_overall: anecdotal
issue: "#5633"
---

# Human Need: Beauty (Kent Beck)

> Kent Beck argues that hand-coding gave developers a balanced diet of beauty and ugliness while reading code, that agentic coding leaves them with only ugliness, and sketches untested prompts for a "genie" that serves the human need for beauty; a reader comment adds that beauty is a proxy for care that models cannot supply.

## Source Context

- **Type**: blog-post (Kent Beck's *Software Design: Tidy First?* newsletter; short essay, no data or code; second in the "Human Need" series after `blog-kentbeck-human-need-flow.md`; filed via the `kent-beck` trusted feed).
- **Author credibility**: Creator of XP and TDD; see `blog-kentbeck-trust-factory.md`. Speaks here as a practitioner, and explicitly says he has not studied the topic.
- **Scope**: The essay's argument (beauty/ugliness while reading code, why agentic coding removes the beauty), and a short list of things Beck would try. Does NOT include any measurements, experience reports, or results. A sponsored Google Antigravity block is ignored.
- **Reader comments**: The page has ~18 comments. Two were read in the page's embedded data: the "care as proxy" comment (Sean Levin, per the WebFetch summary) and one by Bob Royce (seen only via summary). Comment content is attributed to the commenters, NOT to Beck, and is marked as such below.

## Extracted Claims

### Claim 1: Optimizing the economics of programming directly is not where novelty lies; human needs are idea generators
- **Evidence**: Assertion; "my gut says".
- **Confidence**: anecdotal
- **Quote**: "This series on human needs >> genie needs (really need a better name but it’ll come) will yield economic benefit as a second order effect."
- **Our assessment**: Methodological framing only. Same stance as the Flow note: treat needs as "Thinkies", not as validated requirements.

### Claim 2: Reading code was a hidden function of hand-coding, and it produced moments of beauty (clear implementation, design ready for change, feature fitting the user)
- **Evidence**: Author's experience; three illustrative forms of beauty.
- **Confidence**: anecdotal
- **Quote**: "Turns out that while we were coding in the Before Times, producing code was only one of the things we were accomplishing."
- **Our assessment**: A useful reframe: agents replace producing code but also silently remove reading, which had side benefits. Consistent with corpus concerns about comprehension loss, but no evidence offered.

### Claim 3: Beauty plausibly acts as a reward and a memory aid; ugliness in small doses prompts tidying, in large doses depresses initiative
- **Evidence**: Self-described speculation.
- **Confidence**: anecdotal
- **Quote**: "I haven’t really dug into the effects of beauty on engineering but it seems like it serves as a reward"
- **Our assessment**: Beck flags this as unstudied. The "small doses encourage tidying" point links to his Tidy First? work. Do not cite as a finding.

### Claim 4: Agentic coding creates a feedback loop in which developers only see code when it has gone bad, so they experience only ugliness
- **Evidence**: Reasoned narrative with one example (a tide-station ID duplicated in 12 places); no data.
- **Confidence**: anecdotal
- **Quote**: "And so we flip around the loop: don’t usually look → code gets worse → look → experience ugliness → look less."
- **Our assessment**: The most substantive idea. It is a plausible mechanism for review avoidance and disengagement, and fits "review fatigue" themes. It is a single practitioner's model, untested.

### Claim 5: Untested ideas — ask the genie to optimize for beauty as a separate pass; show 3 beautiful and 3 ugly places; read all the code and note beauty/ugliness
- **Evidence**: A list Beck says he will try; not tried in the post.
- **Confidence**: anecdotal
- **Quote**: "Ask the genie to optimize for beauty. I’d still do this as a separate pass in the Make It Run, Make It Right, Make It Fast sense."
- **Our assessment**: Cheap prompts that mirror existing "refactor pass" advice. No outcome reported; do not present as a finding.

### Claim 6 (reader comment, not Beck): Beauty is a visible proxy for care, which comes from empathy and accountability; models can imitate the proxy but cannot care
- **Evidence**: Commenter's argument; analogy to a Monet painting reaction. No data.
- **Confidence**: anecdotal
- **Quote**: "These genies can’t care because they can’t suffer and they don’t sacrifice."
- **Our assessment**: Interesting but philosophical, and a commenter's view. Practical corollary: polished-looking AI output is a weaker signal of attention than polished human output, so review should not treat clean formatting as evidence of correctness or intent. The triage comment attributed this phrasing to the post; it is in the comment thread.

### Claim 7 (reader comment, not Beck): Caring in the agent era means holding people accountable for slop, e.g. frequent demos and human-written PR descriptions
- **Evidence**: Commenter's proposals; the commenter is unsure whether they slow work down.
- **Confidence**: anecdotal
- **Quote**: "Requiring human-written PR descriptions that humans have to read."
- **Our assessment**: A concrete process suggestion to weigh against corpus advice on AI-generated PR descriptions. Single untested opinion.

## Concrete Artifacts

Source: Beck, "Human Need: Beauty" (2026-12-14), "To Do" section (verbatim):

```
Ask the genie to optimize for beauty. I’d still do this as a separate pass in the Make It Run, Make It Right, Make It Fast sense.
Ask the genie to show me 3 beautiful places in the code.
Ask the genie to show my 3 ugly places in the code & beautify them, just because.
Read all the code myself I note where I had the sense of beauty & where I had the sense of ugliness.
```

## Cross-References

- **Corroborates**: None directly.
- **Contradicts**: None filed.
- **Extends**: `blog-kentbeck-human-need-flow.md` (same series, same genie framing; both offer only untested hypotheses). Adds reading-code/comprehension as a human need distinct from flow. Related framing in `blog-kentbeck-trust-factory.md` and `blog-kentbeck-smalltalk-genie.md`.
- **Related, loosely**: `blog-addyosmani-earning-taste-judgment.md` (taste and judgment in AI-era work).
- **Novel**: The "don't look → worse code → look → ugliness → look less" loop as a disengagement mechanism; beauty as a proxy for care (commenter).

## Guide Impact

- **principles.md**: Possibly a brief, caveated note that removing code reading from the loop also removes positive signals; cite Claim 4 as one practitioner's hypothesis.
- **interactive-sessions.md**: Optionally mention the "separate beautify pass" and "show me 3 ugly places" prompts as untested ideas (Claim 5), clearly labelled.
- No chapter should present any claim here as validated.

## Extraction Notes

- WebFetch returned only a summary, so quotes were taken verbatim from the raw page HTML (curl, tags stripped); smart apostrophes preserved.
- Short essay read in full; no sub-pages followed. Only two comments were examined; Claims 6-7 are from the comment thread and attributed accordingly.
- Low novelty per triage; kept thin by design. No contradiction issue filed.
