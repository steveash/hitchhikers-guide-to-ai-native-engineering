---
source_url: https://openai.com/index/gilbert-tobin-sam-nickless
source_type: blog-post
title: "Gilbert + Tobin rethinks the business of law with AI"
author: OpenAI (Executive Function series; interviewee Sam Nickless, Partner and Chief Executive Officer, Gilbert + Tobin)
date_published: 2026-11-12
date_extracted: 2026-12-10
last_checked: 2026-12-10
status: current
confidence_overall: anecdotal
issue: "#5513"
---

# Gilbert + Tobin rethinks the business of law with AI

> A first-person CEO Q&A that extends the earlier Gilbert + Tobin customer story with three net-new details: ChatGPT Work used on a confidential 120-partner annual review (about $62 in usage), a CEO "digital twin" shared with direct reports as a pre-meeting feedback channel, and the CEO's advice to other CEOs.

## Source Context

- **Type**: blog-post (executive interview, OpenAI "Executive Function" series, ~800 words, published November 12, 2026; auto-discovered via the `openai-news` trusted feed). Companion to the customer story already in the corpus: `blog-openai-gilbert-tobin-legal-ai-governance.md`.
- **Author credibility**: OpenAI-edited vendor content. The speaker, Sam Nickless, is the CEO of the firm and speaks first-hand about his own usage. Every figure is self-reported, and OpenAI chose the questions and framing.
- **Scope**: Covers the firm's goals, three adoption phases, how leadership shaped adoption, the CEO's personal ChatGPT use, and advice to CEOs. It does not cover Codex examples, recruitment/marketing use cases, or Harvey. Those are in the earlier note.
- **Triage guidance followed**: The Prospector asked for net-new material only. The 87% figure, data residency and "AI is not cheating" are not re-extracted as separate claims. They appear only in Cross-References.

## Extracted Claims

### Claim 1: The CEO ran a confidential annual review of 120 partners through ChatGPT Work — updating files from a spreadsheet, creating PDFs and bundling the output — in minutes, at about $62 of usage
- **Evidence**: First-person account by the CEO, including a cost figure read off the usage dashboard.
- **Confidence**: anecdotal (one task, self-reported, no description of the checking done on the output)
- **Quote**: "I also used ChatGPT Work in a confidential annual review process involving our 120 partners. I asked it to update files with data from a spreadsheet, create PDFs and bundle the finished material. It completed the work in minutes."
- **Our assessment**: This is a concrete cost-per-task data point for an agentic knowledge-work product, which is rare in vendor case studies. The comparison is soft ("several other people over multiple days") and gives no baseline cost, so it shows the order of magnitude, not savings. It is also a sensitive HR-type task handled by the CEO himself, which suggests admin controls and data residency were what allowed it.

### Claim 2: Granular usage and cost data in the admin dashboard is part of what makes powerful agentic tools acceptable
- **Evidence**: CEO statement tied to the $62 example.
- **Confidence**: anecdotal
- **Quote**: "With a product as powerful as ChatGPT Work, it’s important to have the right admin controls behind the scenes, and it now provides detailed, granular data on usage."
- **Our assessment**: It ties cost visibility to governance: after-the-fact cost and usage inspection is treated as a control for agentic work, not just billing. This is a first-person leader view and not an evaluated practice.

### Claim 3: A CEO "digital twin" custom GPT became more valuable once shared with direct reports as a way to test their thinking before meetings, with an explicit limit that it neither decides nor speaks for him
- **Evidence**: First-person description of how the tool was built and how its use changed.
- **Confidence**: anecdotal
- **Quote**: "It started as a tool for me and became more valuable when I shared it with my direct reports."
- **Our assessment**: The existing note's Claim 8 describes the same tool from the CMO's side. The new detail is the origin story (personal tool first, shared second) and the CEO's own statement of the boundary: "It does not make decisions or speak for me; it helps our conversations start from a stronger place." The boundary and the "start from a stronger place" framing are what an assistant-as-feedback-channel pattern needs. There is no usage data. The page also notes the custom GPT is "now shifting to Plugins", which dates the mechanism.

### Claim 4: Value so far is framed as freeing people for human work (client meetings, coaching, mentoring), not cost or headcount reduction
- **Evidence**: CEO's stated objectives and observation.
- **Confidence**: anecdotal
- **Quote**: "The real value we’ve seen from AI so far hasn’t been about reducing cost or needing fewer people, but freeing our people to focus on the more human side of their work, meeting with clients, coaching their teams and mentoring the future leaders of our industry."
- **Our assessment**: This is a stated position from a firm with a partnership model, so it is not independent evidence about labor effects. It is still a useful counterpoint to headcount-reduction framings, and the opposite of what the "needing fewer people" narrative would predict.

### Claim 5: Adoption was driven by leader modeling plus relevance, without usage-target mandates — via tailored workflow demos, videos, showcases, challenges and an early "AI bounty"
- **Evidence**: CEO description of mechanisms. No before/after data beyond the 87% figure already in the existing note.
- **Confidence**: anecdotal
- **Quote**: "We did not mandate usage targets. Instead, we made the technology relevant."
- **Our assessment**: The net-new items are the explicit absence of mandates and the named mechanisms (videos, showcases, challenges, "AI bounty"). The existing note's Claim 2 covers the tailored demos. The sequence "experiment under a no-confidential-data rule, then a secure enterprise channel, then agentic workflows" (three phases) is also stated here as a firm-level journey.

### Claim 6: CEO advice: use the technology yourself on real work, pair it with governance and role-tailored enablement, keep people accountable, and aim for quality and volume, not just speed
- **Evidence**: Direct advice, no supporting data.
- **Confidence**: anecdotal
- **Quote**: "The opportunity is bigger than doing the same work a little more quickly."
- **Our assessment**: The advice is generic, but it matches the corpus's recurring pattern that leader modeling comes before enablement. The "quality and volume, not just speed" point is the part with some originality. It is aspirational and not measured.

### Claim 7: Governance is framed as an enabler of scale, with people still defining the task, checking output and owning the result
- **Evidence**: CEO statement in the answer on getting started.
- **Confidence**: anecdotal
- **Quote**: "Governance should enable responsible use."
- **Our assessment**: It restates the existing note's Claim 3 from the CEO's perspective and adds nothing factual. Kept only as the CEO's own wording of the principle.

## Concrete Artifacts

```
Source: OpenAI, "Gilbert + Tobin rethinks the business of law with AI"
(Executive Function series), https://openai.com/index/gilbert-tobin-sam-nickless

Net-new first-person detail (all from Sam Nickless):
- ChatGPT Work, confidential annual review of 120 partners: update files from a
  spreadsheet -> create PDFs -> bundle finished material; "completed the work
  in minutes"; usage-dashboard cost "about $62"
- Digital twin custom GPT: built from his writing, feedback received, firm
  context and working style; shared with direct reports to "get 'my feedback'";
  "does not make decisions or speak for me"
- Phases: experimentation -> personal productivity -> organisational productivity
```

## Cross-References

- **Corroborates**: `blog-openai-gilbert-tobin-legal-ai-governance.md` Claim 1 (87% active usage, "AI is not cheating"), Claim 4 (Australian data residency as a precondition to scale) and Claim 8 (the CEO digital-twin custom GPT). This page repeats those points in the CEO's own voice.
- **Contradicts**: none found.
- **Extends**: `blog-openai-gilbert-tobin-legal-ai-governance.md` Claim 8, with the personal-tool-first origin and the explicit "does not make decisions or speak for me" boundary. `blog-openai-friar-ai-native-finance-function.md` Claim 3 describes a comparable grounded custom GPT (IR-GPT); the Gilbert + Tobin twin is the individual-leader variant.
- **Novel**: a stated dollar cost (about $62) for an agentic ChatGPT Work task, and the confidential 120-partner review as a use case.

## Guide Impact

- **Chapter 05 (Team Adoption)**: Add the "no usage mandates; make it relevant" mechanism list (showcases, challenges, AI bounty) and the "share a personal assistant with direct reports" pattern as one anecdotal example, citing this note alongside `blog-openai-gilbert-tobin-legal-ai-governance.md`.
- **Chapter 08 (Governance)**: Optionally cite the per-task dashboard cost check ($62) as an example of usage visibility serving as a control for agentic work. Low weight: a single vendor-edited anecdote.

## Extraction Notes

- Read the full page text (fetched directly). The Q&A is short, so claims are few by design; the Prospector asked for incremental material only. The linked case study was already mined in the existing note, so I didn't re-fetch it.
- Quotes were copied from the page text; the page uses curly apostrophes.
- The Prospector suggested merging into the existing note. I created a separate note because it has a distinct URL and date, and cross-referenced instead.
