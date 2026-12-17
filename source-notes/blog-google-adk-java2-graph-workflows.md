---
source_url: https://developers.googleblog.com/announcing-adk-for-java-20-graph-based-workflows-for-production-jvm-agents/
source_type: blog-post
title: "Announcing ADK for Java 2.0: Graph-Based Workflows for Production JVM Agents"
author: Guillaume Laforge (Developer Advocate, Google), Google Developers Blog
date_published: 2026-12-16
date_extracted: 2026-12-17
last_checked: 2026-12-17
status: current
confidence_overall: emerging
issue: "#5690"
---

# Announcing ADK for Java 2.0: Graph-Based Workflows for Production JVM Agents

> Google's ADK for Java 2.0 brings the same graph-workflow model as the Python, Go and Kotlin SDKs to Java, adding construction-time port/edge type validation, a thresholded `ClassifierNode` for routing, and a `JoinNode` barrier with `anyOf`/`otherwise` routing and bounded review loops.

## Source Context

- **Type**: blog-post (first-party vendor announcement, Google Developers Blog, Dec. 16, 2026, with inline Java samples)
- **Author credibility**: Guillaume Laforge is listed as Developer Advocate on the post. First-party content about a Google-authored open-source library (`github.com/google/adk-java`), so feature descriptions are accurate to what shipped. Reliability and "deterministic" framing is vendor-stated. No metrics are given.
- **Scope**: Covers the Java 2.0 graph API, four sample patterns (classifier routing, fan-out/fan-in with loops, typed records/retries/HITL, single-turn sub-agents as typed tools), Spring Boot/Spring AI integration, and a list of other 2.0 changes. It does not cover migration from 1.x. It has no benchmarks or failure analysis. I did not open the linked `examples/workflows` code, so the snippets are taken from the post only.

## Extracted Claims

### Claim 1: Graph workflows are justified for enterprise Java because production needs guarantees that hierarchical LLM-coordinated agents do not give
- **Evidence**: Authority/rationale only; no data.
- **Confidence**: emerging
- **Quote**: "production workflows frequently demand strict guarantees: deterministic policy checks that a model cannot skip, parallel fan-out and fan-in synchronization, bounded retries for flaky downstream APIs, and durable human-approval checkpoints."
- **Our assessment**: Same thesis as the Go and Python ADK posts. It is a useful concise list of four requirements that justify graph orchestration over `SequentialAgent`/`ParallelAgent`/`LoopAgent`. The post lists them as requirements and offers no evidence that hierarchical agents fail at them.

### Claim 2: Everything is a Node: agents, Java methods, tools and whole sub-workflows compose in one graph, and a Workflow is itself a Node
- **Evidence**: API description and code (`App.builder().name("my_app").rootNode(workflow).build()`; `ToolNodes.asNode`; nested `fraudCheck`/`inventory` workflows in the order example).
- **Confidence**: settled (as a description of the shipped API)
- **Quote**: "Everything is a Node: BaseAgent now extends BaseNode, and Workflow is itself a Node."
- **Our assessment**: This matches the Go note's "graph is itself an agent" claim, so it corroborates rather than adds. It is recursive composition: a workflow can be dropped in anywhere an agent can.

### Claim 3: Typed Java ports are validated when the workflow is constructed, so miswired pipelines fail before runtime
- **Evidence**: Stated feature. The samples show typed `FunctionNodes.of("process_input", String.class, String.class, ...)` and `TypeReference<Map<String, Object>>`. The post shows no failing-build example or error message.
- **Confidence**: emerging
- **Quote**: "ADK validates graph structure and edge port assignability when the workflow is constructed (catching miswired pipelines before runtime)."
- **Our assessment**: This is the main Java-specific addition. Static types give a fail-fast check that the Go and Python notes do not describe. Whether it validates routed edges (`r.on("billing")` strings) is not shown. The claim only covers port types and structure, not routing-key correctness. Treat it as vendor-stated until checked in the repo.

### Claim 4: Nodes pass typed return values directly to downstream nodes instead of shuttling data through session state
- **Evidence**: API description; the `consume_structured_output` sample receives a `TopicDetails` record.
- **Confidence**: emerging
- **Quote**: "Each node passes its typed return value directly to downstream nodes as input, reducing boilerplate around shuttling intermediate values through session state."
- **Our assessment**: Relevant to context isolation. Direct data flow narrows what each step sees, in line with the "Strict State Boundaries" idea in the ADK 2.0 deterministic-workflows note. The post does not say whether session state is still available to nodes.

### Claim 5: A thresholded `ClassifierNode` replaces free-form LLM text plus string parsing for routing
- **Evidence**: Full code sample (`ClassifierNodeWorkflow.java`) with a multi-way `Question.Choice` triage and a `Question.Binary` urgency check with `.threshold(0.7)`. No accuracy data.
- **Confidence**: emerging
- **Quote**: "Rather than prompting an LLM for free-form text and writing fragile string parsing, ADK 2.0 provides ClassifierNode backed by LlmClassifier, supporting both multi-way Question.Choice and thresholded Question.Binary decisions."
- **Our assessment**: A concrete pattern: constrain the model to a closed label set, put a numeric confidence cutoff in code, and let edges route on the result. The 0.7 value is a sample setting with no calibration shown. The post does not say what `LlmClassifier` does internally to produce a probability, so the threshold's meaning is unclear (token logprobs vs. self-reported).

### Claim 6: `JoinNode` gives a fan-in barrier, with `anyOf`/`otherwise` routing and a bounded review loop (`reviewGate(maxRounds)`)
- **Evidence**: `OrderProcessingWorkflow.java` sample: three concurrent branches (two nested workflows plus a tool node) join at `risk_join`, route on the risk decision, fan out to two review nodes, join again, then `reviewGate(/* maxRounds= */ 2)` routes `recheck` back to `assessRisk`.
- **Confidence**: emerging
- **Quote**: "A JoinNode barrier waits for all three branches before handing off to a risk-assessment LlmAgent, routing with anyOf(...) and otherwise(...), and optionally looping back for a bounded recheck"
- **Our assessment**: The loop bound is implemented by a user-written `reviewGate` function node taking `maxRounds`. The post shows the call, not its body, so we cannot tell whether the framework enforces it or it is application code. Also notable: `r.on("fraud").then(freezeAccount, alertSecOps)` fans out to several nodes from a single route, and `otherwise(cancelOrder)` gives a default branch, which is a fail-safe shape.

### Claim 7: Retries, timeouts and progress events are declarative per-node configuration
- **Evidence**: `RetryWorkflow.java` sample with `NodeConfig`/`RetryConfig` (`maxAttempts(5)`, `initialDelay(Duration.ofSeconds(1))`), plus `context.emit(...)` and `context.attemptCount()`.
- **Confidence**: settled (API fact)
- **Quote**: "Attach a NodeConfig with RetryConfig to any node to handle transient downstream failures automatically, and emit intermediate progress updates with context.emit(...)"
- **Our assessment**: Corroborates the Go note's per-node retry policy (Claim 6 there). The Java sample shows only max attempts and initial delay. The post does not state backoff or jitter defaults, so do not assume they match Go's.

### Claim 8: Human-in-the-loop pause/resume is a function call, and progress is reconstructed from session events
- **Evidence**: Stated; `RequestInputWorkflow.java` and `RequestInputAdvancedWorkflow.java` are referenced but not shown.
- **Confidence**: emerging
- **Quote**: "ADK reconstructs workflow node progress from session events and resumes right where it left off"
- **Our assessment**: Matches the Go note's Claim 2 (resumption by scanning session history). Durability then depends on the session service in use. The post does not say whether Java and Python interrupts are interchangeable, as the Go post says for Go and Python.

### Claim 9: A `SINGLE_TURN` sub-agent with input/output schemas is exposed to its parent as a typed tool, while its own tool calls stay visible in session history
- **Evidence**: Stated; refers to `SingleTurnSubAgentDemo.java` and `InputOutputSchemaDemo.java`. No code shown.
- **Confidence**: emerging
- **Quote**: "ADK automatically exposes that sub-agent to the parent as a typed tool, while keeping the sub-agent's own tool calls visible in the session history"
- **Our assessment**: A contract-first delegation pattern: a sub-agent with a schema looks like a function to the parent. It also pairs history isolation with auditability. The post does not discuss the cost (extra LLM call) or failure behaviour when output does not match the schema.

### Claim 10: Structured LLM output can be decoded straight into Java records for the next node
- **Evidence**: `NodeOutputWorkflow.java` sample using `TopicDetails` record.
- **Confidence**: settled (API fact)
- **Quote**: "the next FunctionNode can receive that output decoded directly into a Java record"
- **Our assessment**: Schema-constrained output at the node boundary, with the type system enforcing it. The post is silent on what happens when the JSON does not decode, which is the interesting failure mode.

### Claim 11: Java 2.0 supplies agent modes, a unified Context, context caching and Spring/LangChain4j adapters alongside the workflow engine
- **Evidence**: Feature list.
- **Confidence**: settled (feature list)
- **Quote**: "Configure LlmAgent with AgentMode (SINGLE_TURN, TASK, or CHAT)"
- **Our assessment**: Corroborates the Go note's three-mode claim (Claim 9 there). Context caching, Spring AI and the Dev UI graph view are Java ecosystem extras with no data on token or latency savings.

## Concrete Artifacts

Source: Google Developers Blog post, Dec. 16, 2026 (code as printed in the post, excerpted).

```java
// ClassifierNodeWorkflow.java: thresholded binary classifier node
ClassifierNode isUrgent = ClassifierNode.builder()
    .name("is_urgent")
    .classifier(classifier)
    .question(Question.Binary.builder()
        .instructions("Is this an outage, or does it block the customer's production use?")
        .build())
    .threshold(0.7)
    .answerKey("urgency_answer")
    .build();
```

```java
// OrderProcessingWorkflow.java: fan-out / join barrier / routing / bounded loop
g.fromStart()
    .then(parseOrder)
    .then(fraudCheck, inventory, creditCheck)
    .joinTo(JoinNode.create("risk_join"))
    .chain(assessRisk, riskDecision)
    .route(r -> {
      r.on("auto_approve").then(chargeCard);
      r.on(r.anyOf("manual_review", "high_value"))
          .then(financeReview, complianceReview);
      r.on("fraud").then(freezeAccount, alertSecOps);
      r.otherwise(cancelOrder);
    });
g.from(financeReview, complianceReview)
    .joinTo(JoinNode.create("review_join"))
    .then(reviewGate(/* maxRounds= */ 2))
    .route(r -> {
      r.on("approved").then(chargeCard);
      r.on("recheck").then(assessRisk); // Loops back for another assessment
      r.otherwise(cancelOrder);
    });
```

```java
// RetryWorkflow.java: per-node retry config
.config(NodeConfig.builder()
    .retryConfig(RetryConfig.builder()
        .maxAttempts(5)
        .initialDelay(Duration.ofSeconds(1))
        .build())
    .build())
```

## Cross-References

- **Corroborates**: `blog-google-adk-go2-graph-workflows.md` Claim 1 (graph is itself an agent), Claim 5 (edges carry routing; fan-out/fan-in/cycles), Claim 6 (per-node retry/timeout), Claim 2 (HITL resumption from session history), Claim 9 (Chat/Task/SingleTurn modes). `blog-google-adk-2-0-deterministic-workflows.md` Claim 6 (programmatic routing and strict state boundaries) and Claim 9 (single-turn nodes receive only relevant inputs).
- **Contradicts**: None filed from this source. Existing contradiction candidate #3735 (code control-flow DAG vs. explicit node/edge graph) applies to the whole ADK 2.0 family. Java uses the explicit edge-builder style, so it sits on the explicit-graph side. This source adds no new opposing claim, so I filed no new issue.
- **Extends**: `blog-google-adk-go2-graph-workflows.md` by adding construction-time typed-port validation, `ClassifierNode` thresholding and `JoinNode`/`anyOf`/`otherwise` routing. `blog-google-adk-kotlin-android-agents.md` is a sibling-language note; Java 2.0 is described as following Kotlin 2.0 ("Hot on the heels of our ADK for Kotlin 2.0 release").
- **Novel**: (1) Static type checking of node ports at graph build time. (2) The thresholded binary `ClassifierNode` as a replacement for parsing free-form LLM output. (3) A named `reviewGate(maxRounds)` loop bound combined with join barriers.

## Guide Impact

- **Multi-agent chapter (orchestration topology)**: Where ADK 2.0 graph workflows are cited, add Java as a fourth language with the same model, and note construction-time port validation as an example of moving wiring errors from runtime to build time. Mark as vendor-stated.
- **Harness chapter (deterministic vs. LLM-driven control flow)**: Add the `ClassifierNode` pattern (closed label set plus code-side threshold) as a concrete way to keep routing decisions out of free-form model text. Do not quote 0.7 as a recommended value; the post gives no calibration.
- **Guardrails chapter**: Use the order-processing example as an illustration of a bounded review loop with an `otherwise` fail-safe branch. Say that the bound is a user-written gate in the sample, not shown as framework-enforced.

## Extraction Notes

- Read the full article from the raw HTML (all four sample sections, the Spring Boot section, the "What Else Is New" list and the getting-started block). I did not follow the linked docs or `examples/workflows` repo files, so claims about `reviewGate`, `LlmClassifier` internals and HITL durability are limited to what the post says.
- The Prospector's three extraction targets (typed port validation, `JoinNode` with `anyOf`/`otherwise` and `reviewGate`, `ClassifierNode` threshold) are Claims 3, 6 and 5.
- No metrics, benchmarks or failure reports are in the post. All confidence ratings reflect a first-party announcement. No contradiction issue was filed (see Cross-References).
