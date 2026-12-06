---
source_url: https://simonwillison.net/2026/Sep/8/on-navier-stokes/
source_type: blog-post
title: "Some thoughts on the Navier–Stokes Millennium Prize Problem"
author: Simon Willison
date_published: 2026-09-08
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: anecdotal
issue: "#3421"
---

# Some thoughts on the Navier–Stokes Millennium Prize Problem

> Willison's commentary on OpenAI's Navier–Stokes announcement contributes one governance point not in the corpus: vendor language that customer data is "used to improve model performance" is opaque, and a user's agent sessions and drafts could plausibly influence later models (the "regurgitation" concern).

## Source Context

- **Type**: blog-post (link-blog commentary quoting Buckmaster's complaint and OpenAI's post)
- **Author credibility**: Simon Willison is a widely read practitioner-commentator on LLM tooling. Here he reports secondhand, quoting primary sources, and offers interpretation, not independent evidence.
- **Scope**: Brief recap of the dispute, then opinion on lab data use. Does not cover the mathematics, and adds no new facts on the event. The event itself is covered in `blog-openai-navier-stokes-solution.md`. This note extracts only the data-use governance point, per the Prospector's triage.

## Extracted Claims

### Claim 1: A user who puts all drafts into a vendor's agent product asked whether the model trained on those sessions and did not get an answer on training
- **Evidence**: Willison quotes Tristan Buckmaster's published complaint (secondhand; the PDF was not read in this pass).
- **Confidence**: anecdotal
- **Quote**: "I asked whether the model had been trained on, or had access to, our sessions in Codex, into which we had been putting all our drafts for the whole of this project. I was told the model did not look up user data. I asked again, about training, and I did not get an answer."
- **Our assessment**: One party's account of a dispute. It shows the failure mode: an answer about runtime access ("did not look up user data") is not an answer about training use. Teams should not treat the two as equivalent.

### Claim 2: OpenAI said it could not rule out that de-identified usage data helped improve its models
- **Evidence**: Willison quotes OpenAI's "Concurrent work" section. The existing note covers the later, stronger OpenAI claim (Sept 10 update) that Buckmaster's prompts could not have influenced the system.
- **Confidence**: emerging
- **Quote**: "While unlikely, we cannot rule out that de-identified data derived from their usage of our products helped improve our models."
- **Our assessment**: A first-party admission that customer-product usage may feed model improvement even when no specific data is accessed. Willison's quote predates the OpenAI update the existing note records in its Claim 10, so the two should be read together. The vendor position moved between versions.

### Claim 3: "Used to improve model performance" is opaque to users
- **Evidence**: Willison's opinion, with a personal anecdote of asking someone at OpenAI.
- **Confidence**: anecdotal
- **Quote**: "When an AI lab says that my data is “used to improve model performance”, what does that actually mean?"
- **Our assessment**: A fair statement of the gap between marketing wording and verifiable guarantees. It is not evidence of any actual leakage.

### Claim 4: Accidentally-captured secrets in agent context raise a "regurgitation" risk, and vendors assert mitigations without describing them
- **Evidence**: Anecdote: Willison asked someone at OpenAI once.
- **Confidence**: anecdotal
- **Quote**: "If I’m running Codex and one of my API keys accidentally gets consumed in the context, what are the chances that someone else might ask for an API key in the future and get mine back?"
- **Our assessment**: Practical for Ch06. It is an argument for keeping secrets out of agent context regardless of vendor assurances. The follow-up that OpenAI "take great pains to prevent that... but wouldn’t describe how" is unverifiable.

### Claim 5: Competitive/strategic brainstorming in a chat product is a leakage concern to a future competitor
- **Evidence**: Hypothetical posed by the author. No incident is cited.
- **Confidence**: anecdotal
- **Quote**: "If I brainstorm with ChatGPT about potential new directions for my company, what’s the chance that information might be exposed to a competitor in six months’ time who asks “what might company X plan to do next”?"
- **Our assessment**: Hypothetical and unquantified. It is useful as a framing question for team policy, not as a finding.

### Claim 6: Partial research work in a vendor product could influence training so that a later model helps someone else finish first
- **Evidence**: A new hypothetical from the author, motivated by the Buckmaster/OpenAI dispute.
- **Confidence**: anecdotal
- **Quote**: "If I use ChatGPT to help me partially solve a Millennium Prize problem, what are the chances that my work will influence training such that a later model helps someone else solve it first?"
- **Our assessment**: Generalizes the concern to any pre-publication work (research, product plans, unreleased code). OpenAI's own investigation claim (existing note, Claim 10) is the counterweight: it asserts isolation for one customer's prompts, though self-audited.

### Claim 7: A rumour that a solution exists can trigger large agent spend to get there first
- **Evidence**: Willison's analogy to Anil Madhavapeddy's point about security bugs. OpenAI's figures are quoted from its post.
- **Confidence**: emerging
- **Quote**: "Just knowing that there is an unpublished solution to a problem might trigger millions of dollars in LLM spending to get there first."
- **Our assessment**: Extends the rumour-of-a-bug pattern. See `blog-simonwillison-rumour-of-a-bug.md`. Willison's own estimate (300B output tokens at public GPT-6 Astra prices would cost $15,000,000) is a back-of-envelope figure, not a disclosed cost.

## Concrete Artifacts

```
Timeline as recounted by Willison (secondhand):
- ~1 year: Buckmaster and Alpöge work on the problem with Claude and Codex
- Aug 15: their breakthrough
- Sep 1: OpenAI hears rumors, launches effort
- Sep 5: agents reach resolution (~88 h); +17 h Lean verification
- Sep 8: both sides publish
Willison's cost estimate: 300B output tokens at public API prices ≈ $15,000,000
```

## Cross-References

- **Corroborates**: `blog-openai-navier-stokes-solution.md`. Its Claim 9 and Claim 10 are the primary account of the rumour trigger and the data-isolation investigation. Willison quotes the pre-update wording.
- **Contradicts**: none filed. The "cannot rule out" wording differs from the later "could not have influenced the system in any way" claim, but OpenAI's post presents the latter as an update after investigation, so this is a revision, not a contradiction between sources.
- **Extends**: `blog-simonwillison-rumour-of-a-bug.md` (rumour-driven agent spend, applied to mathematics).
- **Novel**: Willison's framing of the "regurgitation" concern and the user-side question of training use versus runtime access.

## Guide Impact

- **Chapter 06**: Add a short point that vendor answers about "not looking up user data" do not address training use. Teams should get the training/retention terms in writing, and keep secrets and pre-publication work out of agent sessions unless contractually covered. Cite this note with `blog-openai-navier-stokes-solution.md` (Claim 10). The evidence is anecdotal, so present it as a risk-framing example.
- **Chapter 05**: Team policy on what goes into vendor tools could use the Claim 4–6 hypotheticals as checklist prompts.

## Extraction Notes

- Read the full post (fetched raw HTML). The linked Buckmaster PDF and Madhavapeddy post were not followed. Quotes are as reproduced by Willison.
- Thin source by design: Prospector triage restricted extraction to the data-use point. Event facts are not re-extracted.
