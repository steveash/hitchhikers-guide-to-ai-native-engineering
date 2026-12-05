---
source_url: https://sourcegraph.com/blog/your-mcp-server-has-a-user-experience
source_type: blog-post
title: "Your MCP server has a user experience"
author: Constantin Nicolae (Sourcegraph)
date_published: 2026-12-03
date_extracted: 2026-12-05
last_checked: 2026-12-05
status: current
confidence_overall: emerging
issue: "#5107"
---

# Your MCP server has a user experience

> Sourcegraph's Agentic Batch Changes (ABC) team derives concrete MCP tool-design rules for work that outlives a single tool call: form elicitation with fallback, version-based long-poll waits, failure-first response budgeting, and stop-vs-stop-and-close semantics.

## Source Context

- **Type**: blog-post
- **Author credibility**: Sourcegraph engineer writing about their own ABC MCP integration; first-hand, vendor-authored. Product claims are unverified; the interaction-design observations are the useful part.
- **Scope**: Covers ABC's MCP tools (start, wait/read state, elicitation, stop). Evidence is from local tests and "local response replay" fixtures (Claude Code, Conductor 0.92.1), not controlled studies. No metrics. Does not cover auth or tool count/context cost.

## Extracted Claims

### Claim 1: A user-facing question that the client fails to follow up on is an integration bug, not a user problem
- **Evidence**: Anecdotal, from the team's own integration testing.
- **Confidence**: anecdotal
- **Quote**: "We treat that unnecessary “continue” as an integration bug because it asks the user to coordinate work they have already delegated."
- **Our assessment**: Good framing: after the user answers, the harness should pass the answer back and resume the background job without a manual nudge. Observed locally, not generalized.

### Claim 2: Native form elicitation preserves question structure that a model-rewritten question distorts
- **Evidence**: Local Claude Code test with before/after replay screenshots.
- **Confidence**: anecdotal
- **Quote**: "In a local Claude Code test, the model turned an optional text question into choices including “No sentence” and “Skip question.” The native form preserved the text field."
- **Our assessment**: Plausible and consistent with elicitation being a protocol feature. One fixture; the post notes it "did not run workspaces or create changesets."

### Claim 3: Elicitation is requested via `input_required` and retried with answers; unsupported clients get a chat fallback
- **Evidence**: Description of ABC's implementation, MCP 2026-07-28+.
- **Confidence**: emerging
- **Quote**: "With compatible clients using MCP 2026-07-28 or later, ABC requests form elicitation through an input_required response. The client displays the form and retries the tool call with the answers. Other clients fall back to chat."
- **Our assessment**: Concrete pattern a server author can copy: keep a non-form fallback because client support is uneven.

### Claim 4: Clients may return `decline` without showing the form; servers should treat decline/cancel as "no answer" and not loop
- **Evidence**: Observed with Conductor 0.92.1 (single client/version).
- **Confidence**: anecdotal
- **Quote**: "In our tests with Conductor 0.92.1, the client returned decline without displaying the form. ABC records no answer for either decline or cancel, leaving the question pending."
- **Our assessment**: A local, version-specific observation, not a general claim about Conductor. The design rule (decline ≠ answer; offer chat fallback; tell the client not to reopen the same form repeatedly) is sound.

### Claim 5: Start calls should be idempotent via a client-supplied request key, because the run lives on the server
- **Evidence**: Design description.
- **Confidence**: emerging
- **Quote**: "If the response to start_batch_change is lost, retrying with the same request_key and identical input returns the existing run instead of starting another."
- **Our assessment**: Standard idempotency-key pattern applied to agent tool calls; matters because agents retry on lost/timeouted responses.

### Claim 6: Long-poll waits must be bounded by client time limits, and an unchanged version is not completion
- **Evidence**: Design description; wait capped at 50 seconds; next action stated in tool instructions.
- **Confidence**: emerging
- **Quote**: "An unchanged version or an expired wait is not completion."
- **Our assessment**: Key insight: tool *instructions* must say what to do when a read returns with no change, otherwise the caller may treat a timeout as done. Corroborated in spirit by MCP Tasks (see cross-refs).

### Claim 7: Newer status must override older reassuring status; verify PR links before reporting success
- **Evidence**: Local replay: latest message said "Publishing now. No errors so far." and the next read showed missing publication permissions; Claude used the newer status correctly.
- **Confidence**: anecdotal
- **Quote**: "We now prioritize current failures over older answers and tell the client to verify PR links before reporting success."
- **Our assessment**: Directly relevant to agents that summarize optimistically. Single replay; the remedy (failure-first ordering plus explicit verification instruction) is cheap.

### Claim 8: When a response has a size budget, trim by meaning, not by length; offer separate drill-down reads
- **Evidence**: Design rationale.
- **Confidence**: emerging
- **Quote**: "Cutting text without regard to its meaning could remove the failure while leaving the older answer intact."
- **Our assessment**: A concrete failure mode of naive truncation: the newest (failure) info is dropped while stale-good info survives. Pair with separate reads for workspaces, diffs and logs.

### Claim 9: "Stop" is ambiguous once PRs exist; make closing PRs explicit and report cleanup state on later reads
- **Evidence**: Design description of ABC's stop tool.
- **Confidence**: emerging
- **Quote**: "Closing them takes time and can fail independently."
- **Our assessment**: Good rule for destructive/async tools: acknowledge queued cleanup, then expose running/stalled/left-open states.

### Claim 10: Per-retry timeouts, not timeouts measured from the original stop
- **Evidence**: A real bug found and fixed.
- **Confidence**: anecdotal
- **Quote**: "We found a bug in that distinction: a fresh cleanup attempt could be reported as stalled because the timeout still referred to the original stop."
- **Our assessment**: Specific failure report; fix is a five-minute window per retry. Generalizes to any retried async operation.

### Claim 11: A client permission block on a tool call must be explained and never bypassed via another tool
- **Evidence**: Tool-guidance description.
- **Confidence**: emerging
- **Quote**: "The caller must not bypass the block through another tool."
- **Our assessment**: Encodes a security norm in the server's own tool instructions; server-side guidance is advisory, so the client must still enforce.

## Concrete Artifacts

```
Source (Nicolae, Sourcegraph, 2026-12-03) — tool-instruction text and design parameters:
- Tool guidance string: "An unchanged version or an expired wait is not completion."
- Long-poll: each state response includes a version; caller sends it back to wait for change, max 50 seconds.
- Idempotency: start_batch_change retried with same request_key + identical input returns the existing run.
- Elicitation: input_required response -> client shows form -> retries tool call with answers (MCP 2026-07-28+); else chat fallback.
- Cleanup retry window: five minutes per retry.
- Stale-status example: "Publishing now. No errors so far." followed by a read reporting missing publication permissions.
```

## Cross-References

- **Corroborates**: `blog-anthropic-skills-over-mcp-tasks-elicitation.md` Claim 6 (tasks let servers run long operations while the client continues), Claim 7 (tool calls previously had to finish first) and Claim 8 (elicitation pauses mid-call for user input via form) — this post gives the failure-mode detail those announcement-level claims lack. `blog-simonwillison-datasette-agent-askuser.md` Claim 2 (unanswered questions suspend the turn and render as a form) is a similar ask-the-user pattern in a different stack.
- **Contradicts**: None found.
- **Extends**: `blog-sourcegraph-preston-agentic-batch-changes.md` (ABC introduction; no MCP-UX detail); `blog-anthropic-mcp-production-agents.md` Claim 8 (elicitation as a human-in-the-loop extension) with real client behavior.
- **Novel**: Client `decline`-without-render behavior; "unchanged version/expired wait is not completion"; stale-status-masks-failure with failure-first truncation; per-retry cleanup timeouts; stop vs stop-and-close.

## Guide Impact

- **Chapter 02**: Add a short "long-running tool" design checklist (idempotent start key, bounded version-based wait with explicit not-complete instruction, explicit question/failed/pending states), citing this note.
- **Chapter 04**: Note that size-limited tool responses should be prioritized by meaning (current failures first) rather than truncated by length, with drill-down reads.
- **Chapter 06**: Note that tool guidance should tell the caller not to bypass a client permission denial via alternate tools; also that destructive "stop" tools should separate halt from close/cleanup.

## Extraction Notes

Read the full page (fetched raw HTML and stripped markup; no linked sub-pages followed, the referenced "Agentic Batch Changes over MCP guide" was not read). Quotes were copied from the extracted text. All evidence is vendor-authored local testing; Conductor and Claude Code observations are marked as local tests, not general claims. Cross-reference claim numbers verified against the cited notes' headings.
