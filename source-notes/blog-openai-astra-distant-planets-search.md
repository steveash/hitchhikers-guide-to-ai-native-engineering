---
source_url: https://openai.com/index/searching-for-distant-planets-with-astra
source_type: blog-post
title: "Searching for distant planets with Astra"
author: OpenAI
date_published: 2026-11-24
date_extracted: 2026-12-24
last_checked: 2026-12-24
status: current
confidence_overall: anecdotal
issue: "#5869"
---

# Searching for distant planets with Astra

> OpenAI case study of two amateur astronomers using Codex and Astra to search public Kepler and TESS data, with a scanner/checker agent split, a known-planet recovery check, a test loop on the search code, and independent expert cross-checks, while stating that no planet is confirmed.

## Source Context

- **Type**: blog-post (OpenAI vendor case study, category Science, byline "OpenAI")
- **Author credibility**: Vendor-published. The two searchers are amateur astronomers: Kevin Bond (an OpenAI engineer, so not independent of the vendor) and Ethan Byrd (founder of Primitive). Outside validators named are a SETI Institute astronomer (Vishal Gajjar is quoted) and TESS researchers.
- **Scope**: Workflow and validation story for agent-generated candidates. It gives only counts (about 100,000 Kepler stars, about 19 million TESS stars, 200+ signals, 49 first-pass candidates). It has no code, prompts, or accuracy metrics, and no planet is confirmed. Section headings: "Looking for dips in starlight", "What does it take to confirm a planet?", "Taking part in the search", "About the visualization".

## Extracted Claims

### Claim 1: The search used a two-agent split, a scanner and a checker
- **Evidence**: Single sentence description of the setup; no implementation detail.
- **Confidence**: anecdotal
- **Quote**: "One AI agent scanned the light curves for promising signals."
- **Our assessment**: Matches the generate-then-verify split common in the corpus, here with the second agent doing "more detailed checks" on the first agent's flagged output. The article does not say whether the checker is a separate model or session, or how often it overruled the scanner. The follow-up sentence is: "Another ran more detailed checks on the candidates the first one flagged."

### Claim 2: The agent was asked to research published methods, build the search software, and run first checks (Byrd's TESS search)
- **Evidence**: Narrative description. Byrd searched about 19 million TESS stars and got 49 first-pass candidates; one strong candidate was sent to TESS researchers and two more await submission.
- **Confidence**: anecdotal
- **Quote**: "Byrd then asked Astra to review published methods, build the search software, and run initial checks on promising signals."
- **Our assessment**: The agent builds the instrument (search software) rather than only running it. That makes the code, not just the outputs, something to verify. The article gives no detail on how the built software was reviewed.

### Claim 3: Recovering known planets was used as a calibration check on the search program
- **Evidence**: The Kepler search flagged 200+ signals, 10 of which came from previously confirmed planets. The count of recovered known planets is given, but not how many known planets were in the searched set, so a recall rate cannot be computed.
- **Confidence**: anecdotal
- **Quote**: "Finding those known planets gave Bond confidence that the program could pick out the kinds of signals he was looking for."
- **Our assessment**: This is the most reusable pattern here: seed or confirm the pipeline against known positives before trusting novel output. It is a sanity check, not a recall measurement. With no denominator it is weak evidence of sensitivity, and it says nothing about false-positive rate.

### Claim 4: Code changes to the search were checked for measured improvement
- **Evidence**: One clause, with no description of the metric or test set.
- **Confidence**: anecdotal
- **Quote**: "test whether changes to the code improved the search."
- **Our assessment**: This is an iterate-and-test loop on the artifact. It is probably tied to the known-planet recovery in Claim 3, but the article does not say so. Treat that link as our inference.

### Claim 5: Independent human experts re-found some of the signals, which the article treats as encouraging but not confirmation
- **Evidence**: A SETI Institute astronomer ran an independent search and found two of the same signals in the Kepler data. Vishal Gajjar is quoted. A separate amateur, Kuber Mehta, also independently found one of them (per the article's summary).
- **Confidence**: anecdotal
- **Quote**: "Our initial checks are encouraging, and follow-up observations will tell us more."
- **Our assessment**: Independent re-derivation by a different method or person is a stronger check than agent self-review. The wording stays hedged, and Gajjar's quote is the only external voice in the article.

### Claim 6: Confirmation is slow and sits outside the agent loop
- **Evidence**: The article describes the need to rule out other causes (for example eclipsing stars and instrument effects), further observations, radial velocity measurements, and peer review.
- **Confidence**: settled (this describes the astronomy workflow, not an AI result)
- **Quote**: "Confirming what caused them could take months or years."
- **Our assessment**: The article is clear that the agent output is candidate generation, not verification. For the guide this is a useful honesty benchmark: the headline count (200+ signals) is explicitly unconfirmed, and the vendor says so.

### Claim 7: Agents have long been used in this area, and the contribution here is lowering the barrier for amateurs
- **Evidence**: Background in the article: a neural network helped find an eighth Kepler-90 planet in 2017, and over 6,400 exoplanets are confirmed. Amateurs are pointed to NASA's Exoplanet Watch, the AAVSO Exoplanet Observing Program, and the Unistellar Network.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: The "amateurs can do survey-scale work" framing is marketing-leaning. The article gives no compute, cost, or time figures that would let us check it.

## Concrete Artifacts

Counts reported (OpenAI, 2026-11-24): Kepler search of about 100,000 stars gave 200+ signals including 10 from known planets, and candidates KIC 5689121 (13.8-day period) and KIC 6691030 (4.8-day period). TESS search of about 19 million stars gave 49 first-pass candidates. No code, prompts, or configs are published.

Workflow as described:
```
scanner agent (light curves) -> flagged candidates -> checker agent (detailed checks)
 -> sanity check: known planets recovered? -> independent expert search -> follow-up observation / peer review
```
This diagram is our reconstruction of the article's narrative, not a diagram from the source.

## Cross-References

- **Corroborates**: `blog-openai-codex-quantum-computing-experiments.md` (same vendor case-study shape; agent doing science with humans verifying, and candid limits). `blog-openai-genesis-mission-national-science.md` (AI-for-science framing).
- **Contradicts**: None found.
- **Extends**: `blog-claude-dev-claude-code-team-thinks-about-verification.md` and `blog-anthropic-claude-code-verification-loops-skills.md` (verification themes), with a scientific-candidate example of calibrating against known positives and independent re-derivation.
- **Novel**: The known-positive recovery check as a trust gate for novel agent-generated findings, and an explicit statement that confirmation lies months or years outside the agent loop.

## Guide Impact

- **Verification chapter**: Add as a short example of a calibration gate (recover known positives before trusting new findings), with the caveat that there is no denominator, so it is not a recall measurement.
- **Multi-agent chapter**: Cite as a light example of a scanner/checker split; evidence is a single sentence, so do not use it to support claims about effectiveness.
- **Evals chapter**: Note the measured-improvement loop on code changes, with the caveat that the metric is not published.

## Extraction Notes

- The page was read through the fetch tool, which returned summaries and a limited set of short verbatim sentences rather than the full text. Only the quoted strings above were returned as exact article wording; other content is paraphrased and marked as such. The Assayer should spot-check against the live page.
- The triage comment says "about 19M stars" for the whole effort; the article attributes about 100,000 stars to Bond's Kepler search and about 19 million to Byrd's TESS search.
- No sub-pages were followed. The source is thin on technical detail, hence `anecdotal` confidence.
