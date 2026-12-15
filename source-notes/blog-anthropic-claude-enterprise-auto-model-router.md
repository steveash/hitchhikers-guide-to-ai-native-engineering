---
source_url: https://claude.com/resources/articles/auto-model-router
source_type: blog-post
title: "Introducing a model router for Claude Enterprise"
author: Anthropic
date_published: 2026-12-14
date_extracted: 2026-12-15
last_checked: 2026-12-15
status: current
confidence_overall: emerging
issue: "#5625"
---

# Introducing a model router for Claude Enterprise

> Anthropic's beta "Auto" router for Claude Enterprise picks Haiku/Sonnet/Opus 5.5 plus an effort level from a chat's first message, then pins the chat to that model because each model has its own prompt cache. The post gives concrete cache-economics and access-exclusion details, but its cost claim is a self-report with no data.

## Source Context

- **Type**: blog-post (vendor product announcement; claude.com Resources, category "Product updates"; December 14, 2026; ~5 min read)
- **Author credibility**: First-party Anthropic house post, so mechanics of the shipping feature (what Auto does, what it overrides, who is excluded) are reliable. Performance and cost claims ("roughly cost neutral") are unaudited vendor testing, and the tone is promotional (includes a customer testimonial from Tourplan).
- **Scope**: Covers the Claude Enterprise unified Claude experience (chat + Cowork) only, not the API or Claude Code. Covers routing behavior, cache implications, cost, admin analytics, and access management. Does not give router accuracy, the test methodology, or how the first-message classifier works.

## Extracted Claims

### Claim 1: Auto selects the model (Haiku 5.5, Sonnet 5.5, or Opus 5.5) and the effort level by reading only the first message of each new chat
- **Evidence**: Product description of a shipping beta feature.
- **Confidence**: settled
- **Quote**: "Claude then reads the first message of each new chat to choose the model (Claude Haiku 5.5, Sonnet 5.5, or Opus 5.5) and effort level."
- **Our assessment**: Credible as a description of behavior. It is a one-shot, first-message router, not per-turn routing, which differs from the per-request routers already in the corpus. Fable is not routed.

### Claim 2: Task-type mapping: Haiku for short simple tasks, Sonnet for everyday work, Opus for multi-step or high-stakes work; the mapping may change
- **Evidence**: Examples listed in the post; no classifier details or accuracy.
- **Confidence**: emerging
- **Quote**: "Opus 5.5 takes on multi-step or high-stakes work, such as data analysis, and strategy and planning."
- **Our assessment**: Useful as Anthropic's own heuristic for matching tiers to tasks, consistent with its model-selection posts. The post says "How Auto matches models to tasks may change over time, including as new models become available," so the mapping is not stable.

### Claim 3: Greetings or general questions start on Sonnet 5.5 until a concrete task appears, and then the chat generally stays on the chosen model
- **Evidence**: Behavioral description.
- **Confidence**: settled
- **Quote**: "If a chat opens with a greeting like \"Hi, Claude\" or a general question, it usually starts on Sonnet 5.5 until there's a task to match."
- **Our assessment**: Implies a default tier and a deferred-decision rule. A practical quirk: a vague opener can lock in a mid-tier model for a chat that later turns hard (inference from the stay-on-model rule; the post does not say how a mid-chat escalation is handled).

### Claim 4: Stickiness exists to preserve the prompt cache; cached input costs roughly 5-10% of standard input, and each model has its own cache
- **Evidence**: Vendor statement of billing mechanics.
- **Confidence**: settled
- **Quote**: "Each model has its own cache, so switching mid-chat means reprocessing the full conversation at a higher cost."
- **Our assessment**: The key operational insight: model switching in a long conversation is a cache-miss event priced at full input rate. This is a design constraint for any router and for manual mid-session model switching. The "about 5–10%" figure is slightly different from the 10% cited in the existing cost-visibility note, probably because it covers cache reads as typically experienced rather than a flat price.

### Claim 5: In Anthropic's testing Auto was roughly cost neutral overall, but organizations that previously defaulted to smaller models tended to pay slightly more
- **Evidence**: Anthropic internal testing; no data, sample size, or method given.
- **Confidence**: anecdotal
- **Quote**: "In Anthropic’s testing, Auto was roughly cost neutral overall, though results varied by organization."
- **Our assessment**: Treat as a self-report. The notable honest detail is the cost increase for orgs that used Sonnet/Haiku defaults: a router upgrades work to Opus where warranted, so it is a spend-allocation tool rather than a saver.

### Claim 6: Auto is positioned as a replacement for blunt model controls, directing frontier spend to work that benefits, not as a cheaper option
- **Evidence**: Positioning statement.
- **Confidence**: emerging
- **Quote**: "Although Auto isn’t designed to cost less than those controls, it helps you direct frontier model spend to the work that benefits most."
- **Our assessment**: Frames routing as a quality-per-dollar allocation problem. Whether it actually does that is unproven in the post.

### Claim 7: The router itself is free, and each chat is billed at the standard rate of the model Auto picks
- **Evidence**: Pricing statement.
- **Confidence**: settled
- **Quote**: "There’s no additional charge for using the router, and each chat session is billed at the standard rate for the model Auto picks."
- **Our assessment**: Straightforward. Contrasts with routing layers that add a markup.

### Claim 8: Enabling Auto overrides existing Haiku/Sonnet/Opus model and effort limits, while limits on other models such as Fable are unchanged
- **Evidence**: Admin behavior description.
- **Confidence**: settled
- **Quote**: "Turning on Auto overrides any model and effort limits you’ve set for Haiku 5.5, Sonnet 5.5, and Opus 5.5 in the unified Claude experience, so members with Auto can use all three models."
- **Our assessment**: A governance gotcha: an admin who restricted Opus for a team loses that restriction for Auto-enabled members. Worth a warning in any cost-governance guidance.

### Claim 9: Auto is opt-in, scoped to the whole org or custom roles, and unavailable to Efficient-mode members and to ZDR, HIPAA-ready, or customer-managed-key orgs
- **Evidence**: Availability description.
- **Confidence**: settled
- **Quote**: "Members on Efficient mode don’t have access to Auto, and it isn’t yet available for some organizations, including those that use zero data retention, a HIPAA-ready configuration, or customer-managed encryption keys."
- **Our assessment**: Regulated orgs are excluded for now ("isn't yet"), so the people with the strongest cost-governance needs may not be able to use it.

### Claim 10: Admins get an Analytics page showing Auto adoption, which models handle chats, and spend change since enablement
- **Evidence**: Feature description.
- **Confidence**: settled
- **Quote**: "which shows how many members and chats use Auto, which models handle those chats, and how usage and spend have changed since Auto was enabled."
- **Our assessment**: Gives a before/after measurement path, which partially addresses the lack of public data behind the cost-neutral claim.

### Claim 11: Users keep the ability to override and pick another model manually
- **Evidence**: Behavioral description.
- **Confidence**: settled
- **Quote**: "Team members can still switch to any other model available to them."
- **Our assessment**: Combined with Claim 4, a manual mid-chat switch carries the cache-reprocessing cost; the post does not warn users about this in the picker.

## Concrete Artifacts

```
Auto routing table at launch (source: Anthropic post, "Matching the model to the task")
Haiku 5.5  - short, simple tasks (summarize an email thread, extract data, fix grammar)
Sonnet 5.5 - everyday work (draft documents, update records across connected apps, finance/accounting tasks)
Opus 5.5   - multi-step or high-stakes work (data analysis, strategy and planning)
Greeting / general question opener -> starts on Sonnet 5.5 until a task appears
```

## Cross-References

- **Corroborates**: `blog-anthropic-cost-visibility-control.md` Claim 11 (prompt caching on cache hits at 10% of normal input rate; this post says about 5-10%) and Claim 7 (model controls via entitlements and defaults, which Auto overrides for the three tiers). `blog-anthropic-choosing-claude-model.md` Claim 2 (matching capability to task affects cost per task).
- **Contradicts**: None found. Cost-neutral claim is unverified, not contradicted. Not filing a contradiction issue.
- **Extends**: `blog-anthropic-cost-visibility-control.md` Claim 5 (recommended order of controls: access, model controls, spend caps) with a fourth option, automated routing. Also sits beside the router notes `blog-cursor-router-model-classifier.md` and `blog-google-cost-per-task-classifier-routing.md` as a first-message, sticky variant of routing, and `blog-anthropic-prompt-caching-everything.md` on cache economics.
- **Novel**: Per-model caches making mid-conversation model switches a full reprocessing event; one-shot first-message routing with stickiness; admin override semantics (Auto supersedes tier limits except Fable); exclusions for ZDR/HIPAA/CMEK orgs.

## Guide Impact

- **guide/economics.md**: Add a note that switching models mid-conversation forfeits the cache (each model has its own cache), citing this source; present the "roughly cost neutral" figure only as a vendor self-report.
- **guide/context.md**: In the prompt-caching discussion, add that caches are per model, so model choice should be made at the start of a session.
- **Governance/cost guidance**: Warn that enabling a router can silently override per-tier limits.

## Extraction Notes

- Read the full article (fetched raw HTML and stripped markup so quotes are verbatim; the summarizing fetch tool refused verbatim output). No sub-pages followed; the Help Center link was not substantive here.
- The post is short and promotional; claims are mostly mechanics. No data behind the cost claim. Curly apostrophes in quotes are as in the source.
