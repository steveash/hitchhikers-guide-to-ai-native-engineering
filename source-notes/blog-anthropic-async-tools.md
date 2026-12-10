---
source_url: https://claude.com/resources/articles/async-tools
source_type: blog-post
title: "Keep agents working while they wait for tools"
author: Anthropic (product announcement)
date_published: 2026-12-09
date_extracted: 2026-12-10
last_checked: 2026-12-10
status: current
confidence_overall: anecdotal
issue: "#5510"
---

# Keep agents working while they wait for tools

> Anthropic announces async tools (Messages API GA, Managed Agents public beta): the app tells Claude a tool result will arrive later, so Claude continues other work instead of blocking the agent loop.

## Source Context

- **Type**: blog-post (vendor product announcement, ~3-min read)
- **Author credibility**: Anthropic, the platform vendor, so authoritative on the mechanism. It is also marketing, with no independent evaluation.
- **Scope**: Covers the concept, one example, use cases, per-call opt-in, Managed Agents enablement, model requirement and platform availability. It does not cover ordering semantics, timeouts, failure handling for results that never arrive, or measured latency gains. It links to API docs on platform.claude.com, which were not followed.

## Extracted Claims

### Claim 1: Deferring a tool result lets the agent continue other work instead of blocking on each tool call
- **Evidence**: Mechanism description plus one illustrative example (writing release notes while a 20-minute test suite runs, then investigating failures when results arrive). No metrics.
- **Confidence**: emerging
- **Quote**: "waiting for one tool no longer holds up the rest of the task"
- **Our assessment**: The pattern is plausible and useful for long-running tools (tests, large data analysis, many-document search). The gain depends on the agent having independent work, which the article concedes. The quote is as relayed by the fetch tool, not verified against raw page text.

### Claim 2: The application, not the model, signals deferral, and this is chosen per call
- **Evidence**: Prose description. Existing tool definitions are kept, and the developer decides call by call which results are sent later. The Prospector triage comment quotes the phrasing "tells Claude that a result is coming later".
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Opt-in without redefining tools lowers the adoption cost. It also moves correctness onto the harness author, who must track outstanding calls and deliver results later in a valid form. The article specifies none of that.

### Claim 3: Managed Agents supports async tools at session creation, so subagents keep working and Claude can respond to user messages while tools run
- **Evidence**: Product description only. The feature is enabled when creating a session (public beta).
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Interleaving user messages with pending tool results is a notable interaction model. It raises state questions (what does Claude assume about a pending result?) that are unaddressed.

### Claim 4: Async tools require Claude Opus 4.8 or newer, with availability varying by platform
- **Evidence**: Availability matrix. Messages API and Managed Agents on Claude Platform, Claude Platform on AWS and Anthropic-managed Claude on Google Cloud. Messages API only on Bedrock, Google-managed and Microsoft Foundry.
- **Confidence**: settled (as of 2026-12-09)
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Vendor-specific and time-sensitive. Treat as a footnote and do not put it in guide prose.

## Concrete Artifacts

No code, config or transcripts in the article. The only worked example is conceptual:

```
Example (paraphrased from source): Claude writes release notes while a
~20-minute test suite runs; when tests finish, the app sends the result
and Claude investigates failures.
```

## Cross-References

- **Corroborates**: none directly.
- **Contradicts**: none found. No contradiction issue filed.
- **Extends**: `blog-anthropic-claude-managed-agents.md` (Claim 6, multi-agent coordination and sub-agent parallelism in Managed Agents). Same platform. Async tools parallelize tool latency inside an agent, whereas that claim covers parallel agents.
- **Novel**: Deferred tool results as a first-class API feature (app signals "result later" per call). Nothing else in the corpus describes this.

## Guide Impact

- **harness.md (agent loop / tool-call handling)**: Could add one sentence noting that the synchronous request-result loop is not the only shape. Vendor APIs now support deferred results, so harnesses can overlap long tools with other work. Hold off on prescriptive advice until ordering, timeout and failure semantics are documented, since the source gives none.
- **multi-agent.md**: Minor pointer only. Managed Agents subagents continue working while tools run.

## Extraction Notes

- The page was read through a summarizing fetch tool, not raw HTML. Verbatim quoting was therefore limited, and Claims 2-4 carry no direct quote by design. The Claim 1 quote came from that relayed text and the Assayer should spot-check it.
- Thin source: a short announcement with no metrics, code or practitioner experience. Product claims (GA, model and cloud matrix) are vendor-only.
- Docs page on platform.claude.com not followed. A docs extraction would be the way to fill the semantic gaps.
