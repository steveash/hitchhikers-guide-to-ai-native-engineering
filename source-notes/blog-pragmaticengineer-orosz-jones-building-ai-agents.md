---
source_url: https://newsletter.pragmaticengineer.com/p/building-ai-agents-with-angie-jones
source_type: blog-post
title: "Building AI agents with Angie Jones"
author: Gergely Orosz (host) with Angie Jones (guest)
date_published: 2026-12-16
date_extracted: 2026-12-17
last_checked: 2026-12-17
status: current
confidence_overall: anecdotal
issue: "#5689"
---

# Building AI agents with Angie Jones

> A write-up of an 82-minute Pragmatic Engineer podcast episode in which Angie Jones says ~95% AI adoption at Block barely moved shipping speed until agents took delegated work in Slack/CI. It also gives a 6-level maturity model and a five-primitive mental model of agents.

## Source Context

- **Type**: blog-post (podcast episode page: intro, "10 interesting parts" takeaways by Gergely Orosz, timestamps, links). The page's transcript is rendered client-side and was not in the fetched HTML, so only the written summary was available.
- **Author credibility**: Angie Jones is VP of Developer Experience at the Agentic AI Foundation, a Java Champion, and a Goose maintainer. She formerly headed AI education at Block. Orosz is a well-known engineering writer. All figures are the guest's own account, not independently measured.
- **Scope**: Covers Block's adoption-vs-velocity gap, the maturity model, agent primitives, MCP origins, AAIF, Block's layoffs, and career advice. The sections on evals/testing (56:57), agent security (1:01:25), reliability (48:31), model routing (35:24), and skills vs AGENTS.md (31:37) appear only as timestamps and one-line teasers. No concrete detail on them is available from this page.

## Extracted Claims

### Claim 1: At Block, ~95% of ~3,500 engineers used AI, yet developer velocity stayed flat
- **Evidence**: Guest's account. She "looked into it" and found that engineers mostly used AI for autocomplete at the end of 2025. No metrics are given on the page.
- **Confidence**: anecdotal
- **Quote**: "At Block, 95% of ~3,500 engineers used AI, but developer velocity stayed flat."
- **Our assessment**: A useful counterpoint to adoption-rate metrics. It is consistent with the pattern that autocomplete-level use gives little throughput gain. The 95% and "flat" figures are unsourced, and "flat" is a qualitative impression.

### Claim 2: Velocity rose once agents became sprint-team members that pick up tickets and take delegated work via Slack and CI
- **Evidence**: Guest's account. The goal was making agents members of sprint teams who pick up tickets from the board. Productivity rose as agents became more autonomous. Goose fixing a bug from Slack is linked as an example (a LinkedIn post, not fetched).
- **Confidence**: anecdotal
- **Quote**: "so she and her team set the goal of making agents members of sprint teams, and be able to pick up tickets from the board."
- **Our assessment**: Plausible, and it matches Spotify's Slack-invoked Honk. No before/after numbers are given, so the causal story rests on the guest's word alone.

### Claim 3: Angie's AI maturity model has six levels (0-5), from not using AI to an agent that picks and ships its own work
- **Evidence**: Stated as the guest's framework. Orosz suggests comparing it with Steve Yegge's eight levels of AI adoption.
- **Confidence**: anecdotal
- **Quote**: "Level 3: delegating a piece of a bigger task"
- **Our assessment**: The levels are 0 not using, 1 autocomplete, 2 conversational, 3 delegate a piece of a task, 4 delegate entire pieces of work, 5 agent picks its own work and ships it. The ladder is defined by delegation granularity, not tool. That makes it a good fit for the delegation chapter. It is not validated empirically.

### Claim 4: An agent decomposes into five primitives: loop (harness), model, system instructions, tools, and context + memory
- **Evidence**: The guest's mental model, as relayed by Orosz.
- **Confidence**: emerging
- **Quote**: "It’s stateless and nondeterministic"
- **Our assessment**: The quote describes the model primitive. The decomposition is common harness-engineering framing. It is useful as a teaching taxonomy and adds nothing mechanistically new. The page defines tools as "CLIs and MCPs", and it lists system instructions as a separate primitive.

### Claim 5: Goose was the first MCP client, and Block heavily influenced MCP v1 as Anthropic's design partner
- **Evidence**: Origin story relayed from the guest. ML engineer Bradley Axen built an agent before tool calling existed, wrote one-off integrations, and saw the need for a protocol. Block contacted Anthropic, which was building MCP and seeking a design partner.
- **Confidence**: anecdotal
- **Quote**: "Block went on to heavily influence the first version of the MCP protocol!"
- **Our assessment**: Plausible insider history, but it is the speaker's own attribution and Anthropic's side was not consulted. It is context only.

### Claim 6: Agentic AI Foundation (AAIF) governs MCP, AGENTS.md, Goose and OpenSandbox, with 300+ members
- **Evidence**: The page states the founders (Anthropic, OpenAI, Block), 300+ members, and 10 projects. It also mentions a fortnightly Visa/Shopify/Stripe agentic-commerce protocol effort.
- **Confidence**: emerging
- **Quote**: "Founded by Anthropic, OpenAI, and Block, the AAIF has more than 300 member companies today"
- **Our assessment**: Relevant to standards stability (MCP, AGENTS.md under neutral governance). The "fastest-growing" label is unquantified in the page.

### Claim 7: Testing matters more for AI systems than for deterministic software
- **Evidence**: Jones' 2018 post "The Reality of Testing in an Artificial World" argued AI applications need far more testing. The page says Goose combines unit tests with evals, with no further detail.
- **Confidence**: anecdotal
- **Quote**: "argues that AI applications require a"
- **Our assessment**: The quote is a verbatim fragment (the page italicizes "lot more" after it). It supports the existing line that non-deterministic systems need eval layers. There is no concrete eval design, so the triage's hoped-for Goose testing and red-team detail is absent from this page.

### Claim 8: Engineers should learn to build agents from scratch, ideally on a non-coding task with a framework such as Mastra
- **Evidence**: Jones' advice, quoted by Orosz, who agrees.
- **Confidence**: anecdotal
- **Quote**: "“Start building agents from scratch"
- **Our assessment**: The quote is a verbatim fragment (the original continues with an italicized "now."). This is opinion and career advice. It is relevant to skills and hiring framing. Jones also predicts coding interviews will give way to agent-building track records, which is an unsupported prediction.

### Claim 9: Jones, a C++/Java expert who never learned Rust, became a top Goose contributor using agents
- **Evidence**: The page says she is the #5 contributor to Goose by lines added and deleted, citing GitHub.
- **Confidence**: anecdotal
- **Quote**: "never learned Rust – but with AI agents, she can make complex changes"
- **Our assessment**: An anecdote about language-barrier reduction. Line count is a weak proxy for quality.

### Claim 10: Block laid off ~40% of its staff in February 2026, including Jones' AI team, despite leading AI adoption
- **Evidence**: The page says it "remains the biggest AI-related layoff in tech" and links Jack Dorsey's SEC letter. Jones was unsure about her role in it.
- **Confidence**: anecdotal
- **Quote**: "Block was well ahead of the industry in AI adoption and usage"
- **Our assessment**: Context only. The causal link between AI adoption and the layoffs is not established by this page.

## Concrete Artifacts

```
Angie Jones' AI maturity model (as listed on the page):
Level 0: not using it
Level 1: autocomplete
Level 2: conversational usage
Level 3: delegating a piece of a bigger task
Level 4: delegating entire pieces of work
Level 5: the agent picks its own work and ships it

Agentic primitives (as listed on the page):
The agent loop: the harness
The model: ... stateless and nondeterministic
System instructions: setup instructions passed to the model
Tools: CLIs and MCPs the agent can access to get things done
Context + memory: additional information passed to the model, and a system to store and recall context that does not fit into its context window
```
Attribution: Pragmatic Engineer episode page, 2026-12-16.

## Cross-References

- **Corroborates**: `blog-spotify-coding-no-longer-the-constraint.md` (Claim 1 adoption near-universal; Claim 8 Slack invocation). Both show delegation, not adoption, as the lever. `blog-anthropic-block-fable-orchestration-migrations.md` is the same company's later orchestration practice, a related Block data point.
- **Contradicts**: none found. Spotify's Claim 1 reports a 76% PR frequency rise with near-universal adoption, which is in tension with Block's "flat" velocity. The two have different measures and contexts, so no contradiction issue was filed.
- **Extends**: `blog-anthropic-accenture-pilot-to-production.md` (Claim 16, copilots vs end-to-end automation) with a per-engineer delegation ladder. `blog-pragmaticengineer-orosz-pocock-ai-skills.md` (Claims 6-7 on agent autonomy) is adjacent. The Yegge eight-level model referenced by Orosz could not be verified in `blog-simonwillison-steve-yegge.md` (no level taxonomy found there).
- **Novel**: A six-level delegation-based maturity model attributed to a named practitioner. The Goose/MCP origin story. AAIF membership and project facts.

## Guide Impact

- **Teams / delegation chapters**: Add the Block 95%-adoption/flat-velocity anecdote as a hedged data point (speaker's account) alongside Spotify's figures. Cite the 0-5 maturity ladder, which is delegation-granularity based, as a candidate framing next to existing level models.
- **Harness chapter**: The five-primitive decomposition could serve as a plain-language intro to the guide's harness vocabulary. No new mechanism is added.
- **Evals/security chapters**: Do not cite this page for Goose eval or red-team specifics. The episode body may contain them, but the page doesn't.

## Extraction Notes

- The fetched HTML held the intro, 10 takeaways, links and timestamps. The transcript was not present (JS-rendered), so the evals, security, reliability, and routing segments could not be mined. Re-mine if a transcript becomes available.
- Quotes are verbatim fragments from the takeaways text. Claims 7 and 8 use fragments cut at formatting boundaries (italics) deliberately.
- Linked talks and posts (Did Skills Kill MCP?, Build Systems Not Code) were not followed. They are candidates for separate issues.
