---
source_url: https://vercel.com/blog/ai-sdk-7-1
source_type: blog-post
title: "AI SDK 7.1"
author: Gregor Martynus (Technical Lead, AI SDK, Vercel); contributors Aayush Kapoor, Felix Arntz, Josh Singh, Nick Oates
date_published: 2026-12-03
date_extracted: 2026-12-29
last_checked: 2026-12-29
status: current
confidence_overall: emerging
issue: "#5934"
---

# AI SDK 7.1

> Vercel's incremental release note extending AI SDK 7's harness and durable-agent model with five more `HarnessAgent` adapters, Codex mid-turn steering, steering for in-flight `generateText`/`streamText`/`ToolLoopAgent` runs, code mode and tool search, tool-call concurrency caps, mid-stream retries, durable `WorkflowAgent.generate()` with one OpenTelemetry trace per run, and a published fixed release/support cadence.

## Source Context

- **Type**: blog-post (first-party Vercel engineering blog release note, ~9 min read, with ~20 TypeScript examples).
- **Author credibility**: Gregor Martynus is listed on the page as "Technical Lead, AI SDK". First-party vendor source: API names and behaviours are authoritative, but there are no benchmarks, adoption numbers or failure reports. Many features are `experimental_`-prefixed.
- **Scope**: Nine feature categories. Only four matter much to this guide: harnesses and tools, steering, agent/streaming controls, and durable agents. Typed decisions, batch processing, realtime/streaming audio, WebSocket chat transport and async video are peripheral. We only note them. This note extends `blog-vercel-ai-sdk-7-release.md` and does not repeat it.

## Extracted Claims

### Claim 1: Five more runtimes (Cline, Cursor, fx, GitHub Copilot, Grok Build) plug into `HarnessAgent`, each normalized to the same harness contract so harnesses can be swapped without changing the integration layer
- **Evidence**: Release-note statement plus a Cursor-in-Vercel-Sandbox example (`new HarnessAgent({ harness: cursor, ... })`, `agent.createSession({ sandboxSession })`, `agent.generate(...)`). There is no cross-harness behaviour comparison.
- **Confidence**: emerging
- **Quote**: "Like the existing adapters, each new adapter normalizes the runtime's sessions, stream events, tools, and usage into the harness contract, so you can swap harnesses without changing your integration layer."
- **Our assessment**: Extends the 7.0 `HarnessAgent` claim to 10 or more adapters. The "swap without changes" claim is about the API surface, not equivalent behaviour. Harness-specific capabilities such as steering still leak through, as Claim 2 shows.

### Claim 2: The Codex adapter now connects to the Codex app-server, so a user message can be sent into a running turn (`agent.experimental_steer`) instead of waiting for the turn to finish
- **Evidence**: Description and code example (`agent.stream(...)`, then `agent.experimental_steer({ session, text: 'Actually, I meant Paris, Texas.' })`).
- **Confidence**: emerging
- **Quote**: "which lets you steer a turn: you can send another user message while the turn is still running instead of waiting for it to finish."
- **Our assessment**: Mid-turn steering is a harness capability that an adapter layer can expose only where the underlying harness supports it. The post mentions Codex only. Steering support is not claimed for the other adapters.

### Claim 3: Steering for `generateText`, `streamText` and `ToolLoopAgent` has two modes: `steer()` injects a user message at the next step boundary without interrupting running tools, and `queue()` holds a follow-up until the agent finishes its current task
- **Evidence**: API description and example with `experimental_createSteering()` passed as `experimental_steering`. Messages carry optional ids so retries are idempotent, and the outcome says whether the message was delivered.
- **Confidence**: emerging
- **Quote**: "steer() adds a user message at the next step boundary without interrupting running tools. queue() holds a follow-up until the agent has finished its current task."
- **Our assessment**: The steer vs. queue split is a concrete design for human-in-the-loop correction. Steering lands only at step boundaries, so a long-running tool delays it. The idempotency-id detail matters for retried messages.

### Claim 4: Before steering, a user who noticed a problem mid-run had to wait for the turn to end or abort and restart
- **Evidence**: Problem statement, no data.
- **Confidence**: anecdotal
- **Quote**: "Previously, users who noticed a problem in the middle of a run had to wait until the end of the turn or abort the job and start over."
- **Our assessment**: Plausible and matches common experience. It is the motivation for steering, not a measured cost.

### Claim 5: Code mode lets the model write JavaScript/TypeScript that calls tools inside an isolated QuickJS sandbox, so tool calls run concurrently and large results are filtered before returning to the model's context
- **Evidence**: Description of `@ai-sdk/code-mode` and `experimental_toolCallers`, with an example where `getDemand` is callable only via `code_mode` and `getInventory` also via `DIRECT_TOOL_CALL`. No measurements.
- **Confidence**: emerging
- **Quote**: "Code mode and tool search address these problems by moving multi-tool orchestration into code outside the context window and loading tool definitions on demand instead of up front."
- **Our assessment**: Vendor-shipped support for the code-mode pattern. The Thoughtworks note measures similar savings, and this post gives none. `experimental_toolCallers` is a per-tool routing policy (code-only vs. code-or-direct), which fits the observation that direct calls are better for small tasks.

### Claim 6: `toolSearch()` with `deferLoading: true` lets agents with many tools discover tools on demand; matching tools become available on the next step after a search
- **Evidence**: API description and example combining `toolSearch()` with deferred `bash` and `webFetch` tools.
- **Confidence**: emerging
- **Quote**: "Mark tools with deferLoading: true; matching tools become available on the next step after a search."
- **Our assessment**: Provider-independent tool search. The one-step delay between search and availability is a real latency/step-budget cost, since the example allows `isStepCount(5)`.

### Claim 7: First-party `@ai-sdk/tool-bash` and `@ai-sdk/tool-web-fetch` tools work with any tool-calling model; bash runs in a sandbox session passed as `experimental_sandbox`, and web fetch supports domain allowlists or blocklists
- **Evidence**: Package descriptions and example using `createJustBashNetworkSandboxSession()` and `session.restricted()`.
- **Confidence**: emerging
- **Quote**: "@ai-sdk/tool-bash runs commands in the sandbox session you pass as experimental_sandbox. @ai-sdk/tool-web-fetch reads web pages and documents by URL, with domain allowlists or blocklists."
- **Our assessment**: Shell access is tied to an explicit sandbox session, and the example passes a `restricted()` one. That is a sound default. Domain allow/blocklists on fetch are the relevant exfiltration control.

### Claim 8: Tool calls in a step run concurrently by default, and `toolCallConcurrency` caps this. `1` runs calls sequentially in model-generated order for cases where later calls depend on earlier side effects
- **Evidence**: API description and `toolCallConcurrency: 1` example ("Update the file, then read it.").
- **Confidence**: settled
- **Quote**: "By default, AI SDK runs multiple tool calls in a step concurrently."
- **Our assessment**: Concrete evidence that parallel tool execution is the default in a major SDK. Any tool with order-dependent side effects must be serialized explicitly. This is a real footgun for file-editing tools.

### Claim 9: `streamText` gets opt-in `streamRetries` to recover from provider errors that arrive mid-stream. Each retry reruns only the failed model step, preserving earlier steps, tool results and emitted output
- **Evidence**: API description, with `maxRetries` contrasted as covering only pre-stream failures. A `firstChunkMs` timeout and an `onStepError` hook (runs instead of `onStepEnd` when a step fails without a result) round out the recovery controls.
- **Confidence**: emerging
- **Quote**: "Each retry reruns only the failed model step, preserving earlier completed steps, their tool results, and any output already emitted to the stream."
- **Our assessment**: Step-granular retry is the right unit. The post does not say how a partially emitted step's text is reconciled on rerun, or what happens to tool calls with side effects inside the failed step. Compare the at-least-once warning in the Fowler/Prakash note.

### Claim 10: `prepareStep` can override call settings (temperature, maxOutputTokens, reasoning) per step, for example deterministic sampling on tool-calling steps
- **Evidence**: Example setting `temperature: 0, maxOutputTokens: 300` on step 0 of a `ToolLoopAgent` whose default is 0.7.
- **Confidence**: anecdotal
- **Quote**: "This is useful when tool-calling steps need more deterministic sampling than the final response."
- **Our assessment**: Reasonable but unmeasured. The post does not show that lower temperature improves tool-call reliability. Treat it as a capability, not a recommendation.

### Claim 11: `WorkflowAgent` gains non-streaming `generate()` using the same durable tool loop as `stream()`
- **Evidence**: Description and a `'use workflow'` example.
- **Confidence**: settled
- **Quote**: "It uses the same durable tool loop as stream()."
- **Our assessment**: A minor API addition. It matters mainly because batch and background callers no longer need to drain a stream to get a durable result.

### Claim 12: A durable OpenTelemetry bridge stitches steps of a `WorkflowAgent` run that suspends and resumes across processes into a single trace, preserving original timestamps on model and tool spans
- **Evidence**: Description and `instrumentation.ts` example using `OpenTelemetryIdGenerator` and `registerTelemetry(new OpenTelemetry({ durable }))`.
- **Confidence**: emerging
- **Quote**: "Because a WorkflowAgent run can suspend and resume across different processes, it's hard to view the full execution as a single trace."
- **Our assessment**: Names a real observability problem for durable agents: one logical run spans many processes. The note does not say how trace identity is persisted. Its own text only says the bridge preserves timestamps.

### Claim 13: AI SDK commits to a fixed release cadence: monthly minors, one major per year (in June), one year of full support for prior majors, then six months of critical security fixes only
- **Evidence**: Explicit policy list with dates: AI SDK 5 support ends at the end of 2026 and AI SDK 6 on June 1, 2027.
- **Confidence**: settled
- **Quote**: "AI SDK 5 support ends at the end of 2026. AI SDK 6 support ends on June 1, 2027."
- **Our assessment**: Useful for dating advice. Anything we say about AI SDK 5 or 6 patterns has a known expiry. A one-major-per-year cadence also suggests migration skills and codemods will keep recurring.

### Claim 14: `experimental_decide` answers several named choice, score, boolean and bounding-box questions about one shared state in a single call, with typed answers and probabilities for booleans
- **Evidence**: API description and a ticket-triage example with a routing threshold `probability >= 0.8`.
- **Confidence**: anecdotal
- **Quote**: "Boolean answers include a probability, the model's estimate that the answer is true, so you can route on a threshold."
- **Our assessment**: A peripheral API for classification-in-the-loop. The probability is described as the model's estimate, so calibration is unverified. Don't build on it without checking.

## Concrete Artifacts

```ts
// Source: vercel.com/blog/ai-sdk-7-1, "Codex steering"
await agent.experimental_steer({
  session,
  text: 'Actually, I meant Paris, Texas.',
});
```

```ts
// Source: same post, "Steering"
const steering = experimental_createSteering();
const result = streamText({ /* ... */ experimental_steering: steering });
await steering.steer('I meant Paris, Texas.');          // next step boundary
steering.queue('Then compare it with the weather in Austin.'); // after current task
```

```ts
// Source: same post, "Tool call concurrency"
const result = await generateText({
  model, tools,
  prompt: 'Update the file, then read it.',
  toolCallConcurrency: 1,
});
```

```ts
// Source: same post, "Stream retries"
const result = streamText({ model, prompt, streamRetries: 2 });
```

```ts
// Source: same post, "Durable tracing"
const durable = new OpenTelemetryIdGenerator();
new NodeSDK({ idGenerator: durable, sampler: durable }).start();
registerTelemetry(new OpenTelemetry({ durable }));
```

Release policy (same post, "Release cadence"): monthly minors on the Monday closest to the 1st (except January); one major per year in June; one year of full support for prior majors plus six months of critical security fixes.

## Cross-References

- **Corroborates**: `blog-thoughtworks-soni-mcp-code-mode-over-sdk.md` Claim 1 (plain tool calls pass every result through the model) and Claim 2 (code mode replaces many tools with search + execute). This post ships the same pattern as `@ai-sdk/code-mode` + `toolSearch()` but gives no measurements. `blog-fowler-prakash-long-horizon-agents-durable-execution.md` Claim 3 (durable step/log/replay model) is the model underlying `WorkflowAgent`.
- **Contradicts**: None found. No contradiction issue filed.
- **Extends**: `blog-vercel-ai-sdk-7-release.md` Claim 4 (`HarnessAgent` wrapping Claude Code, Codex, Deep Agents, OpenCode, Pi) gains five adapters. Claim 7 (`WorkflowAgent`) gains `generate()`. Claim 10 (OpenTelemetry redesign) gains durable-run trace stitching. `blog-vercel-ai-sdk-harness-subscription-auth.md` Claim 6 (switch coding agents without changing application code) is the same adapter-swap framing.
- **Novel**: Steer-vs-queue semantics for in-flight runs, with idempotency ids. `toolCallConcurrency` as an explicit knob. Opt-in mid-stream `streamRetries` at step granularity. A published SDK support-window policy with concrete end dates.

## Guide Impact

- **Chapter harness.md**: Where `HarnessAgent` is cited, update the adapter list to include Cline, Cursor, fx, GitHub Copilot and Grok Build, citing this note. Add that capabilities such as mid-turn steering are adapter-specific (Codex only in 7.1) even when the contract is uniform.
- **Chapter ref-other-harnesses.md**: Add the five new adapters as evidence that a vendor-neutral harness contract is converging. This is vendor claim only, with no behavioural comparison.
- **Chapter multi-agent.md / delegation.md**: Cite steer vs. queue as a pattern for correcting running agents, and `toolCallConcurrency: 1` as the fix for order-dependent tool side effects under default parallel execution. Cite the durable OpenTelemetry bridge in discussion of tracing long-running delegated runs.
- **Context/tooling chapters on code mode**: Add `@ai-sdk/code-mode` and `toolSearch()` as a second implementation of the code-mode/deferred-tool-loading pattern alongside the Thoughtworks measurements, noting this post gives no numbers.

## Extraction Notes

- The page was read in full from the raw HTML (extracted text, ~26k characters), because the fetch tool's summarizer would not return verbatim text. Quotes were copied from that extracted text.
- No sub-pages were followed. The post links "Learn more" docs for each feature, but they are not part of this source.
- Claim numbers cited from other notes were checked against their `### Claim N` headings.
- Confidence is `emerging`: first-party and detailed, but unmeasured, with most APIs still `experimental_`.
