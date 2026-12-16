---
source_url: https://martinfowler.com/fragments/2026-12-15.html
source_type: blog-post
title: "Fragments: December 15"
author: Martin Fowler (curator); retreat participants unattributed (Chatham House Rule); linked sources — Kent Beck, Marcus Olang', Lawrence Lessig, Paul Krugman, The Economist
date_published: 2026-12-15
date_extracted: 2026-12-16
last_checked: 2026-12-16
status: current
confidence_overall: anecdotal
issue: "#5657"
---

# Fragments: December 15 (Fowler's notes from the Thoughtworks Rishikesh retreat on integration, build-vs-buy, and LLM-driven attacks)

> Fowler reports unattributed retreat discussion: computational-first extraction with inferential layers on top, agents finding data without provenance, an unmeasured-in-source "60% of cycle time is integration" figure, build-vs-buy reasoning, and an observation that zero-trust teams cope better with LLM-driven attacks; all of it second-hand or anecdotal.

## Source Context

- **Type**: blog-post (Fowler's "Fragments" link-blog, 15 December 2026). Trusted-feed source.
- **Author credibility**: Martin Fowler is Chief Scientist at Thoughtworks and hosted/attended the Future of Software Development retreat in Rishikesh, India. He attended only some open-space sessions, and the content is held under the Chatham House Rule, so no claim is attributed to a named person or organization.
- **Scope**: Per the Prospector triage, extracted: retreat items on ROI/extraction pattern, integration, build-vs-buy, security; the Krugman token-share figure. Relayed only: Kent Beck. Skipped as off-topic: LLM Voice (Olang'), Lessig ghost-writing, The Economist remote-work item (beyond one-line mention).
- **Primary sources**: Only the Fowler page was read (fetched via curl and read in full). Linked pages (Kent Beck's newsletter, Krugman's Substack, NYT, Economist, Lessig on X) were not fetched. Fowler's linked internal pages (Bayer article, harness-engineering, data contracts, context layer) were not followed; existing notes cover several.

## Extracted Claims

### Claim 1: A common ROI pattern is to do as much extraction as possible with computational tools and layer inferential (LLM) tools on top
- **Evidence**: Retreat discussion; several examples of gathering information from unstructured data, one named: Bayer extracting pre-clinical trial information from years of PDF reports. No measurements.
- **Confidence**: emerging
- **Quote**: "Since computational tools are faster and cheaper, it pays to do as much work with them as possible."
- **Our assessment**: Consistent with the computational-vs-inferential distinction in Fowler's harness-engineering framing and with the Bayer PRINCE case already in the corpus. Reasoning (cost/speed) is sound but no numbers.

### Claim 2: There are fewer examples of agents carrying out important tasks than of agents extracting information
- **Evidence**: Retreat observation; a single example given (optimizing a marketing campaign across multiple web environments).
- **Confidence**: anecdotal
- **Quote**: "There was less examples so far on agents actually carrying out important tasks."
- **Our assessment**: A useful honesty signal about enterprise maturity, but a sample of one room under Chatham House; do not generalize.

### Claim 3: Guardrails, not model turns, dominate chatbot latency: ~10 seconds versus ~1 second, with a dozen or more guardrail calls per query
- **Evidence**: Retreat discussion; no measurement shown.
- **Confidence**: anecdotal
- **Quote**: "A single query from a user to a model can easily involve a dozen or more calls to guardrail systems."
- **Our assessment**: Plausible and a concrete cost-of-safety datum for the economics/security chapters; the figures ("a second or so" vs "ten seconds") are rough. Narrow purpose-built guardrail models are claimed to help ("tokenize in different ways ... higher accuracy and faster response time") without evidence.

### Claim 4: AI's value to scammers comes from persistence rather than intelligence
- **Evidence**: Retreat observation, no data.
- **Confidence**: anecdotal
- **Quote**: "This is a consequence less of super-intelligence and more of AI’s super-persistence."
- **Our assessment**: Echoes the "super-persistence" framing in `blog-fowler-fragments-2026-09-29.md` (Claim 6 there). Same wording, so likely Fowler's recurring theme rather than independent corroboration.

### Claim 5: Agents can find hidden data but often without provenance, and AI duplicating business logic makes answers inconsistent
- **Evidence**: Retreat discussion; qualitative.
- **Confidence**: emerging
- **Quote**: "We see problems when agents find data but don’t provide information on the provenance of that data. This issue is made worse by AI building systems that duplicate business logic, making it harder to get consistent answers."
- **Our assessment**: Credible and matches the cross-system semantic-gap failure in the Thoughtworks Xiong note. No incident details here.

### Claim 6: One participant measured integration over 6 years at a large enterprise and found 60% of cycle time due to integration issues
- **Evidence**: Single unattributed participant's measurement, relayed second-hand; no methodology, company, or definition of "cycle time".
- **Confidence**: anecdotal
- **Quote**: "They found 60% of cycle time was due to integration issues, leading to the phrase “integration is where design happens”."
- **Our assessment**: Interesting number but unverifiable and pre-dates agents (the measurement is of "integration hell"). Cite only as an anecdote; the phrase is the more reusable contribution.

### Claim 7: Shared abstractions such as a context layer, and aligned enterprise terminology, matter even more with agents
- **Evidence**: Anecdote of one company's CEO spending significant time aligning terminology.
- **Confidence**: anecdotal
- **Quote**: "One company’s CEO spent significant time aligning  terminology across the enterprise. That work made integration much simpler."
- **Our assessment**: Supports the context-layer theme (Xiong; Harrer/Wider) but is a single unnamed anecdote. (The source has a double space after "aligning".)

### Claim 8: Data contracts help but miss implicit expectations; AI can help by building fuzzy tests and inspecting source code and binaries for unstated conditions
- **Evidence**: Retreat discussion; the participants themselves say it is unclear whether the gaps are inherent or due to under-skilled use.
- **Confidence**: anecdotal
- **Quote**: "It’s not clear how many of these problems are inherent limitations of data contracts or due to under-skilled use."
- **Our assessment**: Good hedge. The "AI builds fuzzy tests for contracts" idea is a concrete practice to track but is untested here.

### Claim 9: Separate structured extraction from integration rather than adopting contract-less integration of unstructured data
- **Evidence**: Fowler's own opinion in response to some attendees.
- **Confidence**: anecdotal
- **Quote**: "have discrete steps for extracting structured information from documents, and integrate with that structured extracted data."
- **Our assessment**: A design heuristic that fits Claim 1 (computational first, inferential layered). No evidence offered.

### Claim 10: Fowler prefers many small composable services to a general view favoring fewer applications, citing Unix pipelines
- **Evidence**: Opinion; Unix analogy.
- **Confidence**: anecdotal
- **Quote**: "I think the best route is many small services with a good mechanism to compose them together."
- **Our assessment**: A disagreement with the retreat consensus ("There was a general view that enterprise landscapes should be simplified ...") that is a position, not a finding. He flags the composition mechanism as the hard part.

### Claim 11: Buying packaged software buys embedded domain knowledge and accountability, which agent-built software does not replace
- **Evidence**: Fowler's reasoning (order management edge cases, tax rules); no data.
- **Confidence**: anecdotal
- **Quote**: "When we buy software, we’re not just buying the code, we’re buying the knowledge in the code."
- **Our assessment**: Sensible counterweight to "build everything with agents" narratives. Add the competitive-advantage vs industry-standard test he mentions.

### Claim 12: Outsourcing all technical capability removes the ability to make sensible build/buy decisions, and sending first-party data to externally controlled agents is a confidentiality risk
- **Evidence**: Retreat discussion; Fowler himself notes the confidentiality concern applies to SaaS too.
- **Confidence**: anecdotal
- **Quote**: "Many enterprises made the mistake of outsourcing all their technical capability to vendors. This removes their ability to make sensible build/buy decisions."
- **Our assessment**: The confidentiality point is weakened by Fowler's own bracketed aside ("wasn’t this always true with SasS systems storing corporate data?"; typo in source).

### Claim 13: The business/technology barrier remains the main obstacle to in-house software; agents don't change it
- **Evidence**: Retreat view; Fowler also wonders whether business people building software will tire of maintenance.
- **Confidence**: anecdotal
- **Quote**: "The biggest barrier to building our own software is the barrier between technology and business. Agents don’t change that, and if that barrier is still in place then that bottleneck continues to hobble in-house software."
- **Our assessment**: Speculative; the maintenance-fatigue question is a prediction without evidence.

### Claim 14: Teams using zero-trust architecture and building security into development from the start coped better against LLM-driven attacks
- **Evidence**: Retreat observation ("We observed"); no data, no named teams. Participants also noted media under-coverage because enterprises don't publicize vulnerability, and several invitees couldn't attend due to the attacks.
- **Confidence**: anecdotal
- **Quote**: "We observed that teams that follow a zero-trust approach to security architecture, and follow practices that build security thinking into software development from the beginning, were coping better against the cyber-attacks."
- **Our assessment**: Directionally consistent with Anthropic's zero-trust guidance but it is an observation, not a controlled comparison. The "immense load" on defensive teams claim is also unquantified.

### Claim 15: Closed-weight models supplied ~70% of tokens in late 2024 and ~20% now; switching costs are minimal (Krugman, via Fowler)
- **Evidence**: Krugman cites data (not shown on Fowler's page, source not identified); Fowler relays it. Krugman's paywalled post was not read.
- **Confidence**: anecdotal
- **Quote**: "He quotes data showing that while closed-weight models supplies around 70% of token in late 2024, now they only supply 20%."
- **Our assessment**: Secondary-source figure with unknown underlying dataset (likely a token-routing platform, which would be non-representative of enterprise usage; this is my inference, not stated). Do not use in the guide without locating the primary data.

### Claim 16: Kent Beck reports feeling "empty" after days of augmented development and will spend a month focusing on making the genie respond to human needs
- **Evidence**: Beck's quoted words, relayed by Fowler; Beck has used the genie for ~18 months.
- **Confidence**: anecdotal
- **Quote**: "Emptiness. I would get to the end of a day of augmented development & feel empty."
- **Our assessment**: Relay of a note already extracted in `blog-kentbeck-human-need-beauty.md`; adds nothing new beyond Fowler's framing.

## Concrete Artifacts

No code, config, or transcripts. The only quantitative items are the unverified figures: integration = 60% of cycle time over 6 years (Claim 6); closed-weight token share ~70% (late 2024) → ~20% (Claim 15); chatbot latency ~1s → ~10s with 12+ guardrail calls per query (Claim 3).

```
"integration is where design happens"
— phrase coined at the Rishikesh retreat, per Fowler (fragments, 2026-12-15)
```

## Cross-References

- **Corroborates**:
  - `blog-fowler-harrer-wider-data-contracts.md` Claim 1 (agents need contract-supplied metadata they would otherwise guess), on contracts as the answer to provenance/implicit expectations.
  - `blog-thoughtworks-xiong-data-agents-context-resolution.md` Claim 6 (cross-system context resolution is the uncontrolled failure point), matching Claim 5 here.
  - `blog-anthropic-zero-trust-ai-agents.md` Claim 11 (zero-trust maturity tiers raised due to AI-accelerated offense), matching Claim 14 here directionally.
  - `blog-fowler-fragments-2026-09-29.md` Claim 6 (super-persistence), matching Claim 4 here.
- **Contradicts**: None filed. Fowler's preference for many small services (Claim 10) disagrees with the retreat's "general view" within the same source, but this is an in-source opinion difference, not a conflict between evidence-backed claims.
- **Extends**:
  - `blog-fowler-bayer-prince-agentic-rag.md`: Bayer is cited again as an extraction ROI example (Claim 1); the PRINCE note covers the system itself.
  - `blog-kentbeck-human-need-beauty.md`: this page only relays Beck's opening passage.
- **Novel**: The 60%-of-cycle-time integration figure and "integration is where design happens" phrase; guardrail-call latency observation; build-vs-buy discussion in an agent era; the Krugman closed-vs-open token-share figure (second-hand). Not found in the corpus by filename search; no exhaustive claim-level check was done.

## Guide Impact

- **context.md**: Optional anecdote under context layer / data contracts: agents find data without provenance and duplicate business logic (Claim 5), cited alongside Xiong Claim 6 and Harrer/Wider Claim 1. Label as retreat anecdote. Do not cite the 60% figure as a finding.
- **security.md**: Add Claim 14 as a low-confidence observation supporting zero-trust and security-from-the-start; cite with Anthropic zero-trust Claim 11 as the stronger source.
- **economics.md**: Guardrail overhead on latency (Claim 3) is a small data point; hold the Krugman token-share number (Claim 15) until primary data is found.
- **teams.md**: No change recommended (the remote-work/junior item is off-topic and not extracted).

## Extraction Notes

- Read the full Fowler page via curl (raw HTML stripped to text); WebFetch only returns a summary, so all quotes were copied from the stripped text. Source typos ("less examples", "supplies", "SasS") are preserved.
- Retreat content is Chatham House Rule, so none of it can be attributed to a person or company; weigh accordingly.
- Linked external sources were not fetched. Fowler's own internal links were not followed.
- Claim numbers cited from other notes were checked against their `### Claim` headings.
