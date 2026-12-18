---
source_url: https://developers.googleblog.com/beyond-the-chat-window-calling-gemini-enterprise-agents-with-a2a/
source_type: blog-post
title: "Beyond the chat window: Calling Gemini Enterprise agents with A2A"
author: Neeraj Agrawal and Madhav Sood (Forward Deployed Engineers, Google Cloud)
date_published: 2026-12-17
date_extracted: 2026-12-18
last_checked: 2026-12-18
status: current
confidence_overall: emerging
issue: "#5721"
---

# Beyond the chat window: Calling Gemini Enterprise agents with A2A

> A vendor how-to explaining that headless v1 `streamAssist` calls to custom registered agents stall at an interactive confirmation gate, while Gemini Enterprise's managed A2A 0.3.0 HTTP+JSON proxy invokes them directly, with a decision matrix, least-privilege IAM rules, and four production pitfalls.

## Source Context

- **Type**: blog-post (vendor how-to with curl, Python and ADK snippets; code not run by us)
- **Author credibility**: Two Google Cloud Forward Deployed Engineers describing Google's own product; the same authors as the M2M access post. First-hand product knowledge, but no metrics, incident data or independent validation.
- **Scope**: Calling agents registered in Gemini Enterprise (ADK on Agent Runtime, remote A2A, Dialogflow, Workflow Builder chat agents) from non-chat clients such as ServiceNow, Slack/Teams bots, portals and other ADK orchestrators. Does not cover the full IAM identity patterns (see the M2M note) or A2A 1.0 / JSON-RPC bindings. Figures 1-3 (architecture, gate comparison, decision matrix) are images and could not be read as text.

## Extracted Claims

### Claim 1: Calling the underlying agent runtime directly bypasses per-agent sharing and governance, so API callers should go through Gemini Enterprise instead of a duplicate deployment
- **Evidence**: Author assertion framing the problem.
- **Confidence**: emerging
- **Quote**: "calling the underlying runtime directly bypasses the per-agent sharing controls, centralized visibility, and governance you configured in Gemini Enterprise."
- **Our assessment**: A real architectural trade-off: the front door is where policy lives, so the second caller path must reuse it. Generalizes beyond this vendor.

### Claim 2: Registered custom agents get a managed A2A proxy with no A2A server code to write
- **Evidence**: Description of three endpoints (`message:send`, `message:stream`, optional `/v1/card`) and the URL template.
- **Confidence**: emerging
- **Quote**: "Gemini Enterprise automatically exposes a managed A2A proxy speaking A2A protocol version 0.3.0 over HTTP+JSON under the /v1 path prefix in front of each registered agent"
- **Our assessment**: Lowers the cost of agent-to-agent interop, at the price of being pinned to A2A 0.3.0 (see Claim 7).

### Claim 3: Headless v1 streamAssist calls to custom ADK, A2A or Dialogflow agents stop at a confirmation gate and return HTTP 200 without running the agent
- **Evidence**: Behavioral description plus Figure 2; no transcript or reproduction.
- **Confidence**: emerging
- **Quote**: "the interactive assistant planner pauses at the initial agent hand-off and returns HTTP 200 with \"Confirmation is required to execute the agent.\""
- **Our assessment**: The key gotcha. A success status code with no agent execution is a silent failure for webhooks and B2B jobs; callers must check the body, not just the status. Vendor-asserted; not independently reproduced.

### Claim 4: The A2A proxy skips the assistant synthesis layer, so machine-readable output returns verbatim
- **Evidence**: Mechanism asserted by the authors; the example prompt requests a Markdown table and JSON summary.
- **Confidence**: emerging
- **Quote**: "strict Markdown tables, policy codes, and machine-readable JSON return verbatim on both message:send and message:stream."
- **Our assessment**: Useful for machine consumers: an LLM synthesis hop between agent and caller can rewrite structured output. No test shown.

### Claim 5: Choose the endpoint by agent type: A2A proxy for custom agents; streamAssist for Google-managed agents and native Workflow Builder workflows
- **Evidence**: Prose plus a decision-matrix image (Figure 3, unreadable as text) and a closing pointer to the StreamAssist guide for Deep Research and multi-step workflows.
- **Confidence**: emerging
- **Quote**: "That works well for Google-managed agents and native Workflow Builder workflows, but custom agents behave differently in v1 streamAssist."
- **Our assessment**: Gives a usable rule, but the matrix details are only in an image; the Assayer/Smith should not cite cell-level content from it.

### Claim 6: Per-agent sharing is enforced at the proxy, but admin/editor roles include `agents.manage` and bypass it; the card endpoint should not be called at runtime
- **Evidence**: Specific role names and permission (`discoveryengine.agents.manage`), HTTP 403 behaviors.
- **Confidence**: emerging
- **Quote**: "Both include discoveryengine.agents.manage, which bypasses per-agent sharing."
- **Our assessment**: Corroborates the M2M post's warning on broad roles with the specific permission responsible. The card-endpoint 403 for standard callers is a practical operations tip.

### Claim 7: The proxy enforces the A2A 0.3.0 HTTP+JSON schema, and clients emitting A2A 1.0 or JSON-RPC payloads get HTTP 400
- **Evidence**: Error strings and required fields given.
- **Confidence**: emerging
- **Quote**: "This proxy speaks A2A 0.3.0 HTTP+JSON, which requires \"role\": \"ROLE_USER\", text inside content[].text (not parts), and a unique messageId."
- **Our assessment**: Version skew is a practical interop hazard: standard A2A SDKs may not work unchanged. Note the A2A retrospective note records Python/Go at 1.0 GA, so SDK defaults may mismatch this proxy.

### Claim 8: The simple send/stream pattern does not handle mid-turn pauses; with async task handling they return a task object instead of a message
- **Evidence**: Named states `TASK_STATE_INPUT_REQUIRED` and `TASK_STATE_AUTH_REQUIRED`; the Python sample only prints the task id and state.
- **Confidence**: emerging
- **Quote**: "the stateless message:send and message:stream pattern shown earlier doesn't handle agents that pause mid-turn for interactive user input, action confirmation, or 3-legged OAuth (3LO) authorization."
- **Our assessment**: Honest limitation: the proxy removes only the first hand-off gate, not human-in-the-loop pauses an agent raises itself. Headless clients need a task-polling or escalation path.

### Claim 9: Card discovery is brittle: only `/v1/card` works, `capabilities.streaming` can be wrong, and some built-in agents return errors
- **Evidence**: Specific paths and status codes (404, 501 UNIMPLEMENTED, 400 INVALID_ARGUMENT).
- **Confidence**: emerging
- **Quote**: "capabilities.streaming in the card can be omitted or false even though POST A2A_ENDPOINT_URL/v1/message:stream works."
- **Our assessment**: Clients that gate streaming on the card's capabilities will wrongly fall back; trust observed behavior over card metadata.

### Claim 10: Registered agents can be attached to another ADK orchestrator as governed remote sub-agents via Agent Registry
- **Evidence**: ADK snippet using `AgentRegistry.get_remote_a2a_agent` (requires `google-adk[a2a]>=1.29.0`).
- **Confidence**: emerging
- **Quote**: "If your agent is in Agent Registry, another ADK orchestrator can attach it as a remote sub-agent"
- **Our assessment**: Concrete example of A2A used for black-box delegation between teams' agents; code is unverified.

## Concrete Artifacts

```
Source: Google Developers Blog, 2026-12-17 (verbatim)
https://LOCATION-discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/default_collection/engines/ENGINE_ID/assistants/default_assistant/agents/AGENT_ID/a2a
```

```
Source: same post (verbatim curl example)
ACCESS_TOKEN=$(gcloud auth application-default print-access-token)
curl -s -X POST \
  -H "Authorization: Bearer ${ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
  -H "X-Goog-User-Project: PROJECT_ID" \
  "A2A_ENDPOINT_URL/v1/message:send" \
  -d '{
    "message": {
      "messageId": "inc-10042",
      "role": "ROLE_USER",
      "content": [
        {
          "text": "Return the P1 SLA escalation table and JSON summary."
        }
      ]
    }
  }'
```

```
Source: same post (verbatim ADK remote sub-agent)
from google.adk.agents import Agent
from google.adk.integrations.agent_registry import AgentRegistry
registry = AgentRegistry(project_id="PROJECT_ID", location="LOCATION")
remote_agent = registry.get_remote_a2a_agent(
    agent_name="agents/AGENT_RESOURCE_ID"
)
root_agent = Agent(
    name="incident_orchestrator",
    model="gemini-3.5-flash",
    instruction="Delegate SLA compliance checks to the remote auditor agent.",
    sub_agents=[remote_agent],
)
```

```
Source: same post (error symptoms, condensed)
streamAssist, custom agent, headless: HTTP 200 "Confirmation is required to execute the agent."
Wrong payload shape (A2A 1.0 / JSON-RPC): HTTP 400 Unknown name "parts" / invalid enum for role
Wrong card path (/.well-known/agent-card.json, /v1:getCard): 404
Unshared restricted agent: 403 Permission Denied
Some built-in system agents: 501 UNIMPLEMENTED on /v1/card; 400 INVALID_ARGUMENT on :send/:stream
```

## Cross-References

- **Corroborates**: `blog-google-gemini-enterprise-m2m-agent-access.md` Claim 3 (broad project editor/admin roles bypass restricted sharing); this post names the responsible permission (`discoveryengine.agents.manage`) and adds `agentspaceAdmin`.
- **Contradicts**: None. The M2M note's Claim 5 says the built-in A2A endpoint runs agents "without interactive confirmation prompts"; this post is consistent and adds that mid-turn pauses can still occur (Claim 8 here).
- **Extends**: `blog-google-gemini-enterprise-m2m-agent-access.md` Claim 5 (A2A endpoint for headless execution): adds the reason (the streamAssist confirmation gate), the endpoint decision guidance, and error/pitfall catalog. `blog-google-a2a-collaborative-agents.md` Claim 1 (black-box handoff) and Claim 10 (SDK maturity: Python/Go 1.0 GA while this proxy requires 0.3.0) gain a concrete product example and a version-skew caveat. `blog-google-gemini-enterprise-custom-ui-auth.md` Claims 5-6 (root-level auth coupled to the built-in UI) is a sibling case of UI-coupled behavior breaking API callers.
- **Novel**: The streamAssist "Confirmation is required" silent HTTP 200 stall; the A2A 0.3.0 proxy as the bypass; `agents.manage` as the specific permission defeating per-agent sharing; card-endpoint and `capabilities.streaming` unreliability.

## Guide Impact

- **guide/multi-agent.md**: add a short "remote sub-agent over A2A" example noting version pinning (A2A 0.3.0 proxy vs 1.0 SDKs, Claim 7) and that simple message/stream clients must handle task responses for mid-turn pauses (Claim 8). Cite as vendor-asserted, `emerging`.
- **guide/security.md**: in the non-human-caller sidebar proposed from the M2M note, add that the controlling permission is one that includes agent management, and that calling the underlying runtime directly skips sharing controls (Claims 1, 6).
- **guide/guardrails.md**: note that a 200 status can mean "paused for human confirmation, nothing executed" (Claim 3); headless integrations must validate response bodies.

## Extraction Notes

- Read the full article text from the page HTML; did not open the linked official docs. The WebFetch summarizer could not return verbatim text, so quotes were copied from a raw HTML-to-text dump; escaped inner quotes in Claims 3 and 7 reflect the source's own double quotes.
- Figures 1-3 are images with captions only; the decision matrix content could not be extracted.
- Overlap with the M2M note was cross-referenced rather than re-extracted, per the Prospector's guidance. No contradiction issue filed.
