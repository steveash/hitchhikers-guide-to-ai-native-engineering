---
source_url: https://www.latent.space/p/lovable-future-of-saas
source_type: blog-post
title: "Lovable CTO: The Future of SaaS Is Apps That Agents Can Use"
author: Richard MacManus (interview with Fabian Hedin, Lovable CTO), Latent Space
date_published: 2026-08-26
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: anecdotal
issue: "#3425"
---

# Lovable CTO: The Future of SaaS Is Apps That Agents Can Use

> A vendor-side description of exposing apps as agent-callable "capabilities" through a hosted MCP server, with a connector gateway that keeps credentials server-side and gives apps only short-lived user-bound keys.

## Source Context

- **Type**: blog-post (written feature based on an interview with Lovable CTO Fabian Hedin)
- **Author credibility**: Hedin is CTO of a vendor selling the product described, so the architecture is first-hand but the strategic claims are product positioning. No code, benchmarks, or independent evidence are given.
- **Scope**: Covers capabilities, a hosted MCP server, connectors, credential handling, and the "company brain" vision. It does not cover prompt injection, and it gives no implementation detail beyond the high-level security design.

## Extracted Claims

### Claim 1: Published apps can expose selected functions as agent-callable "capabilities" through a hosted MCP server, so one app has two interfaces
- **Evidence**: Product description of Lovable's capabilities feature. No code or metrics.
- **Confidence**: anecdotal
- **Quote**: "exposing selected functions from the app as tools through a hosted MCP server."
- **Our assessment**: Plausible and consistent with the MCP-in-production guidance. The source gives no detail on how functions are selected or described, so it is an architectural pattern, not a recipe.

### Claim 2: The "app user connector" preserves each user's identity and source-system permissions
- **Evidence**: Vendor description of the design.
- **Confidence**: anecdotal
- **Quote**: "preserves each user's identity and source-system permissions."
- **Our assessment**: This is the per-user model, which is the opposite of the per-compartment agent identity Anthropic describes. The two are different design choices (see Cross-References).

### Claim 3: Credentials live server-side in a connector gateway, and the generated app only presents a short-lived user-bound key
- **Evidence**: Vendor description of the security design.
- **Confidence**: anecdotal
- **Quote**: "the app instead presents a short-lived key bound to the relevant user."
- **Our assessment**: The pattern is sound and matches the auth-gateway arguments. It is relevant because the app is LLM-generated code, which is untrusted by default.

### Claim 4: The application never sees raw credentials
- **Evidence**: Vendor assertion, not independently verified.
- **Confidence**: anecdotal
- **Quote**: "The application interfaces with the Lovable platform, but the application itself never gets access to those credentials."
- **Our assessment**: A strong claim with no evidence offered. Treat it as a design intent.

### Claim 5: Access control is described as a "permissioning graph"
- **Evidence**: A passing phrase in the interview. The article does not define the term.
- **Confidence**: anecdotal
- **Quote**: "kind of permissioning graph"
- **Our assessment**: Too vague to act on. The note records it only because it is the one named access-control model.

### Claim 6: Security is the biggest challenge of the agents-and-capabilities paradigm
- **Evidence**: Author or interviewee framing.
- **Confidence**: anecdotal
- **Quote**: "Perhaps the biggest challenge with the agents and capabilities paradigm is security."
- **Our assessment**: We agree, but the article never mentions prompt injection, which is the main agent-specific risk.

### Claim 7: SaaS vendors should provide the "shovel" for AI to use their capabilities
- **Evidence**: Opinion from a vendor that profits from this direction.
- **Confidence**: anecdotal
- **Quote**: "focus more on providing the shovel for AI to use their capabilities."
- **Our assessment**: Strategic framing. It is consistent with agent-usable SaaS but is not evidence of it.

### Claim 8: Vertical SaaS capabilities remain valuable even as the interface moves to an AI layer
- **Evidence**: Opinion.
- **Confidence**: anecdotal
- **Quote**: "the vertical capabilities those tools provide will remain valuable."
- **Our assessment**: Opposes the Thoughtworks piece, which argues that vertical SaaS faces the most replacement pressure. Both are opinion, and Hedin's has a commercial interest.

### Claim 9: A "company brain" connects separate capabilities through one agent that also works asynchronously
- **Evidence**: Product vision. No implementation shown.
- **Confidence**: anecdotal
- **Quote**: "Our job as a platform is to ensure that all these separate capabilities are connected through one agent"
- **Our assessment**: Vendor roadmap, not evidence. The article also says Vercel and others are building toward a similar vision.

## Concrete Artifacts

No code, configs or transcripts. Figures reported in the article (vendor-reported, unverified): over $500M annualized revenue run rate, more than 60 million projects, a $400M Series C at a $13.3B valuation.

Architecture as described (our summary, not a quote):

```
App (human UI) + hosted MCP server -> agents (ChatGPT, Claude, other MCP clients)
App -> connector gateway (holds credentials server-side, encrypted)
App presents short-lived key bound to the user -> gateway calls source system with that user's permissions
```

## Cross-References

- **Corroborates**: `blog-simonwillison-sean-lynch-mcp-auth-gateway` Claim 2 (credentials handled outside the harness; here, outside the generated app). `blog-anthropic-mcp-production-agents` Claim 4 and Claim 5 (remote MCP as the production integration layer).
- **Contradicts**: None filed. Two tensions are contextual or opinion-only and do not meet the filing bar:
  - Per-user identity here versus the per-compartment agent identity in `blog-anthropic-agent-identity-access-model` Claim 4 and Claim 5. The settings differ: this is user-facing apps, that is shared team channels.
  - Vertical SaaS stays valuable here versus `blog-thoughtworks-tiwari-saaspocalypse-hollow-core` Claim 3. Both sides are weakly supported opinion.
- **Extends**: `blog-anthropic-agent-identity-access-model` Claim 8 (credentials injected at the network boundary) with a second implementation of the same idea, applied to generated apps.
- **Novel**: Framing a published app as dual-interface (human UI plus MCP tools), and the short-lived user-bound key issued to generated app code.

## Guide Impact

- **Chapter 06 (security threat model)**: Could cite this as an example of keeping credentials out of LLM-generated app code via a gateway plus short-lived user-bound keys. It should be labeled vendor-described and unverified.
- **Chapter 02 (harness engineering)**: A possible mention that apps can ship an MCP interface next to the human UI. The evidence is thin, so a footnote-level reference is enough.

## Extraction Notes

- The page was read through a fetch tool that returns model-processed output, not raw HTML. Quotes were taken from that output, so the Assayer should spot-check them against the live page. Two have straight apostrophes normalized.
- The source is a short feature, not a full transcript, so the claim count is below the usual target.
- Strategic claims (SaaS consolidation, company brain) are treated as vendor framing, per the Prospector's guidance.
