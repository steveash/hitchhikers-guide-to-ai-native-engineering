---
source_url: https://www.thoughtworks.com/insights/blog/generative-ai/from-calling-tools-to-writing-scripts--mcp-code-mode-over-an-sdk
source_type: blog-post
title: "From calling tools to writing scripts: MCP code mode over an SDK"
author: Anu Soni, P Pooja, Pallavi Sinha (Thoughtworks AI/Works Product Research Team)
date_published: 2026-12-11
date_extracted: 2026-12-12
last_checked: 2026-12-12
status: current
confidence_overall: emerging
issue: "#5562"
---

# From calling tools to writing scripts: MCP code mode over an SDK

> A small, vendor-authored experiment compares plain MCP, code mode over an MCP server, and code mode over an SDK with a thin two-tool MCP wrapper, reporting large cost and call-count savings on multi-step questions and a clear loss on easy ones.

## Source Context

- **Type**: blog-post (experiment write-up)
- **Author credibility**: Thoughtworks' AI/Works Product Research Team. A consultancy research group, not an independent lab. No code, raw numbers or prompts are published.
- **Scope**: One mock "spec-to-code platform" (builds, services, files behind an HTTP API), a 13-method Python SDK, three multi-step questions, and one safety probe. It reports relative deltas only, with no absolute costs, latencies, model names or accuracy figures. Despite the triage prompt, the post reports no accuracy or latency measurements.

## Extracted Claims

### Claim 1: Plain MCP gets costlier with each step because every result flows back through the model
- **Evidence**: Mechanism description; no measurement of per-step growth.
- **Confidence**: settled (well-understood mechanism)
- **Quote**: "Every result flows back through the model, and the model re-reads the whole conversation at every step."
- **Our assessment**: Correct and consistent with the corpus. The post gives no per-step cost curve.

### Claim 2: Code mode replaces dozens of tools with two (search and execute), and intermediate data never enters the conversation
- **Evidence**: Design description of the authors' implementation.
- **Confidence**: emerging
- **Quote**: "Code mode gives the agent two tools instead of dozens: one to search for what it can call, and one to run code."
- **Our assessment**: Same two-tool pattern as in `blog-latentspace-rocha-resend-designing-for-agents.md` Claim 8 and `blog-anthropic-mcp-production-agents.md` Claim 7. This note adds a measured comparison.

### Claim 3: SDK-first design builds each capability once for both developers and agents; the MCP layer is a thin wrapper
- **Evidence**: Architecture argument. The SDK has 13 methods, typed results and typed errors; the MCP server exposes only search and execute.
- **Confidence**: emerging (argument, not tested against an alternative build effort)
- **Quote**: "If the SDK is the core and the MCP layer sits on top, each capability is built once and is available to both developers and agents."
- **Our assessment**: A useful design principle not yet in the corpus. The cost of maintaining the SDK is not discussed. It fits best where an SDK is wanted anyway.

### Claim 4: Methods carry self-describing metadata that the search tool reads, so the agent learns to call them without guessing
- **Evidence**: Design description; metadata covers read/write, parameter meanings, return values and raised errors.
- **Confidence**: emerging
- **Quote**: "Search reads that, so the agent learns how to call a method without guessing."
- **Our assessment**: Search quality is the likely bottleneck. The authors themselves say "better search" could narrow the easy-question gap (Claim 9).

### Claim 5: Against plain MCP, code mode over the SDK was about 75% cheaper, with about 73% fewer tool calls and about 98% less data returned to the conversation
- **Evidence**: Three multi-step lookup questions across many builds, on a mock platform. Relative figures only.
- **Confidence**: emerging (vendor experiment, n=3 questions, no absolute numbers or variance)
- **Quote**: "Against plain MCP, the SDK version cost about 75% less, needed about 73% fewer tool calls and sent about 98% less data back into the conversation."
- **Our assessment**: Directionally plausible and in line with Anthropic's 37% programmatic-tool-calling figure (`blog-anthropic-mcp-production-agents.md` Claim 11). The magnitude is much larger, but it is chosen for questions that suit the approach. Treat as an upper bound for aggregate-heavy lookups.

### Claim 6: Code mode over the SDK also beat code mode over an MCP server, by about 46% in cost and 31% in tool calls
- **Evidence**: Same three questions.
- **Confidence**: emerging
- **Quote**: "Compared with code mode over an MCP server, it cost about 46% less and needed about 31% fewer tool calls."
- **Our assessment**: This is the novel result, since it isolates the benefit of typed SDK access from code mode itself. The post does not explain why the SDK wins, whether through typed results, fewer retries or less search overhead. No breakdown is given.

### Claim 7: A policy enforced outside the sandbox refused an agent's attempt to delete all builds
- **Evidence**: A single safety probe on OpenShell with a YAML policy limiting access to the server and a scratch folder.
- **Confidence**: anecdotal (one test)
- **Quote**: "It tried, the policy refused, and nothing was deleted."
- **Our assessment**: A useful demonstration of out-of-band enforcement, but one prompt is not a security evaluation. Compare the layered-controls and default-deny arguments in `blog-anthropic-nvidia-openshell-agent-safety.md` Claims 1 and 6.

### Claim 8: Models are better at writing code than at making tool calls
- **Evidence**: Training-data argument; not measured here.
- **Confidence**: anecdotal
- **Quote**: "Models have seen far more real code than examples of tool calls, which are mostly synthetic training data."
- **Our assessment**: Plausible but unsupported by data in the post. The efficiency results (Claim 5) are explained better by context savings than by this.

### Claim 9: On easy questions, code mode cost about 80% more than plain MCP, so direct tool calls are better for small tasks
- **Evidence**: A task needing only a few calls in the same experiment.
- **Confidence**: emerging
- **Quote**: "In our experiment, a task that needed only a few calls cost about 80% more with code mode than with plain MCP."
- **Our assessment**: The most decision-relevant caveat. It argues for routing by task size rather than adopting code mode wholesale. No threshold is given for where break-even lies.

### Claim 10: Sandbox start-up latency is a real cost, mitigated by reuse or pre-warming
- **Evidence**: Stated as a caveat; no latency numbers.
- **Confidence**: anecdotal
- **Quote**: "A sandbox can take a while to start before the script runs."
- **Our assessment**: Latency was not measured, so the economic case rests on cost alone.

### Claim 11: Agent-written code is only safe in a locked-down sandbox, with a policy deciding what the script can reach and write
- **Evidence**: Design argument and the OpenShell setup.
- **Confidence**: emerging
- **Quote**: "Code written by an agent is only safe if it runs in a locked-down sandbox."
- **Our assessment**: Consistent with the corpus. Security is the cost that code mode adds in exchange for efficiency.

### Claim 12: The SDK's quality limits agent success, and a compiled core (for example Rust) exposed to Python or TypeScript is suggested
- **Evidence**: Recommendation only; not tested.
- **Confidence**: anecdotal
- **Quote**: "The agent can only use the SDK as well as it understands it, so each method needs a clear name, typed results and errors and a good description of its parameters, results and edge cases."
- **Our assessment**: The documentation advice is sound and mirrors tool-description guidance elsewhere. The Rust suggestion is speculative.

### Claim 13: Code mode moves agents toward more deterministic operation, "a gear we shift into" for bigger tasks
- **Evidence**: The authors' conclusion.
- **Confidence**: emerging
- **Quote**: "For bigger tasks, it's a gear we shift into."
- **Our assessment**: The framing as a mode switch, not a replacement, is the right takeaway.

## Concrete Artifacts

```
Setup (from the post, "How we set it up"):
- SDK: Python library, 13 methods, typed results, typed errors
- search tool: reads per-method metadata (read/write, parameter meanings,
  return values, raised errors)
- execute tool: runs the agent's Python script in an OpenShell sandbox
- OpenShell (NVIDIA, open source): gateway (creates/deletes sandboxes),
  sandbox (small image with Python + SDK), supervisor (checks every
  request against a policy). All run as Docker containers.
- Policy: one YAML file; script may talk only to the server, only through
  certain requests, and write only to a scratch folder.

Reported deltas (3 multi-step questions, mock platform):
  SDK code mode vs plain MCP:        ~75% cheaper, ~73% fewer tool calls,
                                     ~98% less data into conversation
  SDK code mode vs MCP code mode:    ~46% cheaper, ~31% fewer tool calls
  Easy task, code mode vs plain MCP: ~80% more expensive
  "Delete all builds" probe:         policy refused; nothing deleted
```

The post does not include the YAML policy, the SDK code or the prompts.

## Cross-References

- **Corroborates**: `blog-anthropic-mcp-production-agents.md` Claim 7 (thin code-accepting tool surface for large APIs) and Claim 11 (processing results in a sandbox cuts tokens; 37% there versus 75% here, on different workloads); `blog-ronacher-what-is-codemode.md` Claim 4 (composition without passing through the LLM context); `blog-anthropic-nvidia-openshell-agent-safety.md` Claim 6 (OpenShell enforces policy outside the agent).
- **Contradicts**: None found. Claim 9 (code mode loses on small tasks) qualifies the general enthusiasm in the sources above by task size, so it is a conditioning variable and not a contradiction. Related background thread: #1625 (MCP for production integration), which this note does not resolve.
- **Extends**: `blog-latentspace-rocha-resend-designing-for-agents.md` Claim 8, which only points at Cloudflare's two-tool Code Mode, and Claim 7 (result size, not tool count, is the real context cost). The 98% data reduction here is a measured instance. Also `blog-bswen-mcp-token-cost.md` Claims 1 and 5 on MCP token overhead.
- **Novel**: A three-way comparison (plain MCP, MCP code mode, SDK code mode); the SDK-first, MCP-as-thin-wrapper architecture; the measured penalty (~80%) on easy tasks; the YAML-policy refusal demo.

## Guide Impact

- **context.md / economics.md**: Add a note that aggregate-heavy, many-item lookups are where tool-result round-trips dominate cost. Cite Claims 1, 5 and 6 as emerging, vendor-experiment evidence alongside `blog-anthropic-mcp-production-agents.md` Claim 11.
- **harness.md**: Add a routing principle: direct tool calls for small tasks, code mode for large ones (Claim 9, Claim 13). Add the SDK-first pattern with a thin search/execute MCP layer (Claim 3).
- **guardrails.md**: Cite Claims 7 and 11 as an example of policy enforced outside the model. Flag that it rests on a single probe.

## Extraction Notes

- The article is short and was read in full (raw HTML fetched and stripped; quotes are copied from that text). No sub-pages were followed; the related-reading links ("The harness is a product", Technology Radar Vol. 35) were not read. A related note, `blog-thoughtworks-geraldo-harness-is-a-product.md`, already exists.
- The triage comment asked for accuracy and latency deltas. The post reports neither, and this note says so rather than inferring.
- No contradiction issue filed.
