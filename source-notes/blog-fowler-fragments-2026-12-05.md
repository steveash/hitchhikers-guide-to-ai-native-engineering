---
source_url: https://martinfowler.com/fragments/2026-12-05.html
source_type: blog-post
title: "Fragments: December 5"
author: Martin Fowler (curator); linked sources — Chris Ford (Thoughtworks, LinkedIn post), Kristen Maevyn ("decoherence"), Jimmy Breck-McKye, Matt Pocock (video), Ajey Gore
date_published: 2026-12-05
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: anecdotal
issue: "#5156"
---

# Fragments: December 5

> Fowler's link roundup relays Chris Ford's advice to build problem-specific harnesses rather than reuse generic ones, and summarizes Maevyn's "decoherence" essay (locally valid but mutually incompatible models drive change cost up), but all of the AI-engineering content is second-hand opinion with no measurements.

## Source Context

- **Type**: blog-post (link roundup). Only the Fowler page was read in full. The linked Ford LinkedIn post, Maevyn essay, Breck-McKye post and Pocock video were NOT fetched; everything about them is Fowler's summary or quotation.
- **Author credibility**: Fowler is a widely read curator and Thoughtworks voice. Ford is a Thoughtworks colleague (see existing Ford notes). Maevyn's essay is described only via Fowler's summary.
- **Scope**: Nine items. Extracted: Ford on problem-specific harnesses, Maevyn/Breck-McKye on decoherence, Pocock's grill-with-docs workflow (confirming example only), Gore on tests as safety net. Skipped as off-topic: Nvidia/Huang politics (Farrell, Davies), Furman AI-bubble economics, Tufekci regulation op-ed, Findy conference anecdote (LLM live translation).

## Extracted Claims

### Claim 1: Teams that achieved substantial autonomous development used sophisticated problem-specific harnesses, not generic software factories
- **Evidence**: Ford's own observation of teams ("occasions I've seen"); no data, no named teams.
- **Confidence**: anecdotal
- **Quote**: "Most of the occasions I’ve seen teams actually achieve substantial autonomous development have involved sophisticated problem-specific harnesses."
- **Our assessment**: Plausible and consistent with other practitioner reports, but it is survivorship-style testimony from one observer. Ford does not say how many generic-factory attempts failed. Treat as a hypothesis the guide can cite as practitioner opinion.

### Claim 2: The recommended mechanism is to model the qualities you care about and turn them into agent-legible feedback
- **Evidence**: Ford's advice; no worked example in the post.
- **Confidence**: anecdotal
- **Quote**: "my advice is to focus on modelling the qualities you care about for your context and turning them into agent-legible feedback."
- **Our assessment**: A useful, concise statement of the "sensors" idea. The Jain experiment (see cross-references) gives one small measured instance; Ford gives none.

### Claim 3: Teams should not reuse harnesses from general sources (e.g., downloaded skills) but craft their own — with harness templates as a possible middle ground
- **Evidence**: Fowler reports "increasing chatter"; no sources cited. The middle ground is Fowler's own suggestion, linking his harness-engineering article's "Harness Templates" section (not fetched).
- **Confidence**: anecdotal
- **Quote**: "I’m hearing increasing chatter about how teams shouldn’t look to reuse harnesses from general sources, such as downloading a bunch of skills."
- **Our assessment**: This is hearsay on hearsay and somewhat in tension with the popularity of shared skill repos. The security angle (unvetted skills) is a separate, better-evidenced argument in the HumanLayer note. The templates idea is the actionable part: start from a template, then specialize.

### Claim 4: Decoherence — accumulation of locally valid but mutually incompatible or redundant models — makes the cost of change dominated by translation and side-effect prevention
- **Evidence**: Definition from Maevyn's essay as quoted by Fowler (and Breck-McKye); Maevyn provides an abstract simulation (not examined here).
- **Confidence**: emerging (conceptual framing; a simulation, not empirical software data)
- **Quote**: "decoherence: the accumulation of locally valid but mutually incompatible or redundant models within a system, such that the cost of change is dominated by translating among those models and preventing unintended side-effects."
- **Our assessment**: A crisp vocabulary for something the guide discusses as "agent-generated duplication / drift". It is a definition, not a measurement; the triage question "can it measure coherence cost?" is answered no — the post offers no metric.

### Claim 5: There is a sweet spot where the system is relatively coherent and teams actively invest to keep it so; decoherent changes grow exponentially otherwise, ending in a big ball of mud
- **Evidence**: Maevyn's simulation, per Fowler's description; no empirical codebase data.
- **Confidence**: anecdotal
- **Quote**: "the system is relatively coherent and we actively invest in it to ensure it stays that way"
- **Our assessment**: The "coherence investment" idea is the same trade-off as technical debt, relabeled. The "exponential" claim comes from a toy simulation and should not be cited as an empirical result.

### Claim 6: Reinforcement learning needs easily testable goals, so LLMs optimizing software outcomes may fall into a trap where they cannot add capabilities without degrading the system
- **Evidence**: Maevyn's argument as paraphrased by Fowler (no direct quote available in Fowler's text for this passage); contrasts chess/Go with slower real-world feedback on software.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Fowler's paraphrase: unless the model manages its own coherence, "Any effort to enhance the system degrades it faster.". The mechanism (RL reward signal vs. slow real-world feedback) is speculative; but the conclusion — humans/harnesses must supply coherence feedback — matches Claim 2.

### Claim 7: Software is showing systemic deterioration because generated complexity outpaces legibility
- **Evidence**: Breck-McKye's opinion citing recent breakages; no data in the Fowler excerpt.
- **Confidence**: anecdotal
- **Quote**: "The software we build is not legible enough to bear the responsibility the world is giving it."
- **Our assessment**: Strongly worded opinion. Useful only as a signal of sentiment; do not cite as evidence of a trend.

### Claim 8: Pocock's workflow pins down precise vocabulary via an interrogatory LLM (grill-with-docs), builds a glossary, and ends with a retrospective on design and process
- **Evidence**: Fowler's description of a video he watched (video not fetched).
- **Confidence**: anecdotal
- **Quote**: "Much of this is about pinning down a precise vocabulary to use with the LLM"
- **Our assessment**: Fowler calls it "a great example of Ubiquitous Language in action" (link text split in source). Confirms, rather than extends, the existing Pocock note.

### Claim 9: Tests change the posture toward a codebase from "don't touch it" to "it can be improved"
- **Evidence**: Ajey Gore post on X, quoted by Fowler; anecdote.
- **Confidence**: anecdotal
- **Quote**: "with enough guard rails and safety nets that come with tests i almost always resort to “if it ain’t broke then it can be improved”"
- **Our assessment**: Common-sense, widely shared; relevant to why test investment enables agent-driven refactoring. No evidence given.

## Concrete Artifacts

No code or configuration. The only structured artifact is the definition of decoherence (Claim 4) and Ford's three-sentence advice (Claims 1–2), both quoted above.

## Cross-References

- **Corroborates**: `blog-fowler-jain-are-harnesses-worth-the-cost.md` Claim 2 (a harness of guides plus executable sensors lifted a cost-optimized model from 3/10 to 10/10) is a measured instance of "problem-specific feedback" working, though that harness was also task-specific; `blog-thoughtworks-ford-cheaper-code-reshaping.md` Claim 10 (code quality as whether an agent can keep working effectively in the code base) aligns with the legibility theme; `blog-pragmaticengineer-orosz-pocock-ai-skills.md` Claim 9 (Grill with Docs / ubiquitous language) is the same workflow Fowler describes; `blog-fowler-generated-glossary.md` Claim 1 covers the vocabulary-for-LLMs rationale.
- **Contradicts**: None filed. Tension (not a contradiction): Claim 3 discourages downloading generic skills, while `blog-pragmaticengineer-orosz-pocock-ai-skills.md` describes a widely adopted shared skills repo. The positions differ in scope (generic factory vs. reusable vocabulary-steering skills) and Ford/Fowler offer no evidence, so no contradiction issue was opened.
- **Extends**: `blog-humanlayer-skill-issue-harness-engineering.md` Claim 12 (skills as supply-chain risk) gives a security reason to prefer self-authored harnesses; Ford adds a fit/effectiveness reason.
- **Novel**: The "decoherence" term and the coherence-investment sweet spot; the RL-needs-testable-goals argument for why agents degrade system coherence; the "harness templates" middle ground (pointer only).

## Guide Impact

- **Chapter 02**: When discussing harness setup, add Ford's advice as practitioner opinion (anecdotal): start from a template, then specialize to the problem by encoding the qualities you care about as agent-legible feedback. Do not present as established. Pair with Jain (measured) and HumanLayer Claim 12 (security).
- **Chapter 04**: Optionally cite "decoherence" as a vocabulary for drift across agent-generated changes, flagged as a conceptual framing from a simulation rather than measured; reinforces the existing ubiquitous-language/glossary advice (Pocock, Generated Glossary) as a coherence-preserving practice.

## Extraction Notes

- Read the full Fowler page. Did not follow the linked Ford post (LinkedIn short link), Maevyn essay, Breck-McKye post, Fowler's harness-engineering article, or the Pocock video, so claims about them rest on Fowler's rendering. A follow-up fetch of the Maevyn essay and Fowler's "Harness Templates" section would be worthwhile.
- Skipped per triage: Farrell/Davies on Nvidia, Furman on AI-bubble economics, Tufekci regulation op-ed, Findy conference.
