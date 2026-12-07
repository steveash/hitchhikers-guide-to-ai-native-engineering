---
source_url: https://www.danshapiro.com/blog/2026/01/the-five-levels-from-spicy-autocomplete-to-the-software-factory/
source_type: blog-post
title: "The Five Levels: from Spicy Autocomplete to the Dark Factory"
author: Dan Shapiro
date_published: 2026-01-23
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: anecdotal
issue: "#5234"
---

# The Five Levels: from Spicy Autocomplete to the Dark Factory

> Shapiro maps AI-coding adoption onto the NHTSA driving-automation levels (Level 0 to Level 5), names Level 5 the "dark factory" (a black box that turns specs into software), and warns that every level from 2 up "feels like you are done" when it is not. The population figures are his own observation, not measured data.

## Source Context

- **Type**: blog-post (personal blog, short, ~700 words; published January 23, 2026; follow-up to his "technical deflation" post).
- **Author credibility**: Dan Shapiro, per the blog masthead "Glowforge CEO, Wharton Research Fellow, Robot Turtles creator". Basis for claims is first-hand observation: "I've now seen dozens of companies struggling to put AI to work writing code". He places himself at Level 4 ("I'm here.").
- **Scope**: A taxonomy of how a developer's role changes as they hand off more work. It does not give evidence, metrics, verification practices, or an account of how to move between levels. The post does not name its levels beyond the numbers and driving analogies; the names "Manual", "Assistance" etc. used in secondary summaries are not the post's wording. In this note the level labels are our paraphrase; quoted text is verbatim.

## Extracted Claims

### Claim 1: Companies adopting AI for code move through five clear tiers of automation, which map onto the NHTSA driving-automation levels
- **Evidence**: Author's observation of "dozens of companies"; the analogy to NHTSA levels (created 2013 per the post). No data.
- **Confidence**: anecdotal
- **Quote**: "I've now seen dozens of companies struggling to put AI to work writing code, and each one has moved through five clear tiers of automation."
- **Our assessment**: Useful as a shared vocabulary; the stated purpose of the NHTSA original is "a common language for both where things were, and where things were going". The "each one has moved through" sequence is asserted, not demonstrated. Note the levels are 0 to 5, which is six levels; the post's footnote jokes about this.

### Claim 2: Levels 0 and 1 are manual coding and discrete task hand-off, and neither changes the developer's job
- **Evidence**: Definitions and examples ("Write a unit test for this." "Add a docstring.").
- **Confidence**: anecdotal
- **Quote**: "You’re seeing speedups, but your job is unchanged. You’re still moving at the rate you type."
- **Our assessment**: Fair. Level 0 is described as "not a character hits the disk without your approval"; Level 1 as offloading "specific, discrete tasks to your AI intern". The framing that typing speed is the unchanged bottleneck is the key point.

### Claim 3: Level 2 (pairing with an AI-native tool) is where most developers sit, feels highly productive, and is not the finish line
- **Evidence**: Author estimate; no survey cited.
- **Confidence**: anecdotal
- **Quote**: "But here is the danger: level 2, and every level after it, feels like you are done. But you are not done."
- **Our assessment**: This is the post's central warning. The "90% of 'AI-native' developers" figure is a guess ("This is where 90% of “AI-native” developers are living right now"), not a measurement; do not cite it as a statistic. The "feels done at every level" point is a plausible and useful caution, though the post does not say what "done" is.

### Claim 4: Level 3 turns the developer into a reviewer-manager, and many people find it worse; almost everyone stops here
- **Evidence**: Author observation. Level 3 is the "Waymo with a safety driver" analogy: multiple agent tabs, a day of reviewing diffs.
- **Confidence**: anecdotal
- **Quote**: "Your life is diffs. For many people, this feels like things got worse."
- **Our assessment**: Matches the corpus's review-bottleneck theme. The claim "almost everyone tops out here" (verbatim: "And almost everyone tops out here.") is unquantified. The post offers no reason for why people stop, though the implication is that review burden is the barrier.

### Claim 5: Level 4 shifts the human to PM-style spec, plan and skill authoring, with long unattended runs checked by tests
- **Evidence**: Author's own practice ("I’m here."). Mentions crafting skills "for Claude Code, because most folks at level 4 seem to find their way to Claude Code".
- **Confidence**: anecdotal
- **Quote**: "You write a spec. You argue with it about the spec."
- **Our assessment**: The concrete loop is: spec, argue, craft skills, plan schedules, review plans, "leave for 12 hours, and check to see if the tests pass". The success check is a test pass/fail, which links to verification-as-constraint (Osmani). The Claude Code tool preference is a single author's observation.

### Claim 6: Level 5 is a "dark factory": a black box that turns specs into software, practised by a handful of teams under five people
- **Evidence**: Author says he knows "a handful of people" doing it; none named, no outputs shown. Fanuc analogy.
- **Confidence**: anecdotal
- **Quote**: "It’s a black box that turns specs into software."
- **Our assessment**: Origin of the "dark factory" usage in our corpus as far as we can tell (dated Jan 2026, before Osmani's July 2026 post). Shapiro's gloss, "It’s dark, because it’s a place where humans are neither needed nor welcome", is enthusiasm, not analysis; the post says nothing on verification, comprehension, or risk. The small-team claim ("They’re small teams, less than five people") is unverifiable here.

### Claim 7: Falling code costs only pay off if the way of working changes; using chat for snippets is just typing faster
- **Evidence**: Argument from "technical deflation" (prior post, not read).
- **Confidence**: anecdotal
- **Quote**: "If you are just using ChatGPT to write your regex, you aren’t really getting the benefits of deflation. You’re just typing faster."
- **Our assessment**: Reasonable framing for why the ladder matters; the economic argument itself lives in the earlier post.

## Concrete Artifacts

Level definitions, as the post states them (verbatim openings; level names are the post's driving analogies):

```
Level 0: "your parents’ Volvo" - "not a character hits the disk without your approval"
Level 1: "lanekeeping and cruise control" - offload "specific, discrete tasks to your AI intern"
Level 2: "Autopilot on the highway" - "pairing with the AI like a colleague"
Level 3: "a Waymo with a safety driver" - "You are the human in the loop."
Level 4: "a robotaxi" - "you’re a PM"; leave for 12 hours, "check to see if the tests pass"
Level 5: "a black box that turns specs into software" (the "dark factory", after Fanuc)
-- Source: Dan Shapiro, Jan 23, 2026
```

Footnote 1 on the numbering (verbatim): "Actually they made four, which was really five because it was zero-based. Then they realized they had to add a fifth. Which was actually the sixth."

## Cross-References

- **Corroborates**: `blog-addyosmani-software-factories-light-dark.md` Claim 2 on the "dark factory" and the Fanuc lights-out analogy. Shapiro uses it as an aspiration; Osmani names it as a risk.
- **Contradicts**: None filed. The two posts differ in valence on Level 5 (Shapiro: "it will likely be our future"; Osmani: comprehension-debt risk, Claims 3-4), which is a difference in stance and scope rather than a contradicted factual claim, so no contradiction issue was opened.
- **Extends**: `blog-pragmaticengineer-orosz-openai-software-factory.md` (a concrete large-company pipeline that could be placed on the Level 4-5 range); `blog-fowler-fragments-2026-10-28.md` (a different, Endsley and Kiris-derived five-level scale for AI coding; Shapiro's is the driving-automation scale).
- **Novel**: The NHTSA-based level scheme and the warning that each level "feels like you are done"; the explicit "almost everyone tops out at Level 3" observation.
- **Relationship to the guide's Autonomy Ladder**: `guide/principles.md` has a four-rung ladder (attended session, delegated task, several agents, pipeline) organised by what you hand off, and its text attributes the rungs to Anthropic's loop progression, not to this post. Shapiro's scale is organised by the developer's role (writer, pairing partner, reviewer, PM, none). Nothing in the post shows the guide's ladder derives from it; they are parallel. The issue text calls this the "origin" of the ladder; we found no evidence for that in the post itself.

## Guide Impact

- **Chapter principles (Autonomy Ladder)**: Optionally add a sentence noting that the "ladder" idea has a popular precursor in Shapiro's driving-automation analogy, labelled anecdotal, and map his Level 3 to the guide's attended/delegated rungs and Levels 4-5 to the several-agents/pipeline rungs. Do not claim derivation.
- **Chapter software-factories**: Use Shapiro's "black box that turns specs into software" as the naming source for "dark factory" alongside Osmani's risk framing, with the population claims marked anecdotal.
- **Chapter teams**: The "feels like you are done" warning supports pilot framing that teams plateau at review-heavy Level 3. Cite as anecdotal and do not use the 90% figure as a statistic.
- **Chapter interactive-sessions**: The Level 2 "flow state" description can illustrate the first rung's appeal and its limits.

## Extraction Notes

- Read the full post (fetched raw HTML and stripped markup; the WebFetch summary was not used for quotes). All quotes were copied from that text; curly apostrophes preserved.
- The post is short and thin on evidence; no data, code, or named case studies. Confidence is anecdotal throughout.
- Did not follow the linked earlier "technical deflation" post or the Noah Radford piece.
