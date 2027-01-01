---
source_url: https://openai.com/business/customer-stories/sierra-internal-ai-codex
source_type: blog-post
title: "Sierra completes 3 months of work in 2 days with Codex"
author: OpenAI (customer case study, featuring Allen Chen, Engineer, AI Acceleration, Sierra)
date_published: 2026-12-04
date_extracted: 2027-01-01
last_checked: 2027-01-01
status: current
confidence_overall: anecdotal
issue: "#5967"
---

# Sierra completes 3 months of work in 2 days with Codex

> An OpenAI customer case study in which Sierra built an internal AI platform (Pinecone) on top of Codex's harness via the Codex app server instead of writing its own harness, then used Codex sub-agents plus an orchestrator doing browser-based verification to ship a role-based access control (RBAC) overhaul in two days; all figures are vendor-published and come from a single engineer.

## Source Context

- **Type**: blog-post (OpenAI customer story on openai.com, dated December 4, 2026). Standard customer-story layout: metadata block (Company size: Startup, Industry: Technology, Products: Codex), three "Results" stats, narrative body, and two pull quotes plus further quoted fragments from one engineer.
- **Author credibility**: Published by OpenAI as promotional content, so OpenAI has an incentive to present Codex favorably. The only named person is Allen Chen, an engineer on Sierra's AI Acceleration team, who both did the work and supplied the estimates. Sierra itself builds agent products and "had spent its early years developing" an agent harness, so the harness-cost claim comes from a party with real experience, though not an independent one.
- **Scope**: Covers (1) the decision to reuse Codex's harness via the app server, (2) internal adoption of Pinecone, (3) one RBAC overhaul done with a plan-approve / sub-agent / orchestrator-verify workflow. Does NOT cover: the prompts or AGENTS.md used, how sub-agent PRs were reviewed or merged, the verification report's contents, defects found after rollout, cost or token spend, how the 3-month counterfactual was derived, or the Pinecone architecture beyond the app-server integration. Only the single source page was read; it has no substantive sub-pages (the linked Sierra and Codex pages are product pages).

## Extracted Claims

### Claim 1: Sierra chose to adopt an existing agent harness (Codex's) rather than build one, because harness work takes entire teams months
- **Evidence**: Engineer's statement; supported by Sierra's own prior experience building a harness for its customers.
- **Confidence**: anecdotal (first-person, single company; but the speaker has direct relevant experience)
- **Quote**: "Allen says building an agent harness can take entire teams months."
- **Our assessment**: A build-vs-buy data point from a company whose core product is agents, which makes it more credible than a generic endorsement. The stated motive is to free engineering capacity for Sierra-specific features ("ways to keep internal and customer data separate and custom tools for testing and evaluating agents"). "Months" is an unquantified estimate; no independent measurement.

### Claim 2: Pinecone integrates with Codex through the Codex app server, which handles tools, MCP connections, skills, thread lifecycle, side threads, and steering
- **Evidence**: Description of the integration surface in the case study.
- **Confidence**: emerging (concrete, checkable architecture description, but only one sentence and vendor-authored)
- **Quote**: "Pinecone relies on the app server to manage tools, MCP connections and skills, start and stop threads, create side threads, and steer work in progress."
- **Our assessment**: The most novel item for our corpus: a third-party product embedding a coding-agent harness as a service (harness-as-a-dependency) rather than shelling out to a CLI or writing its own loop. It lists the capabilities an embedder gets. The note gives no detail on limits, versioning, or what Sierra had to build around it.

### Claim 3: An end-to-end cloud agent was running in about one week using the app server
- **Evidence**: Headline stat and body text.
- **Confidence**: anecdotal (self-reported timeline; "end-to-end" is not defined)
- **Quote**: "Using the Codex app server, it had an end-to-end cloud agent running in just one week."
- **Our assessment**: Plausible given the reuse premise, but the bar for "running" is unspecified (no hardening, security review, or evals mentioned). The preceding sentence adds that the team "mapped out much of the sandbox infrastructure and product in a couple of days," so sandbox design was still Sierra's own work.

### Claim 4: Sierra reports over 90% internal adoption within three months, across non-engineering functions
- **Evidence**: Headline stat; list of use cases (open enrollment, product/data questions, meeting notes and agendas, code review and Slack triage).
- **Confidence**: anecdotal (adoption is self-reported; "using" is undefined; an internal tool at an AI company is a favorable setting)
- **Quote**: "Three months after Pinecone’s internal launch, more than 90% of Sierra was using it."
- **Our assessment**: Says little about agent quality or depth of use. Interesting mainly as evidence that the same harness serves GTM, HR, finance, and agent development. Note the headline tile says "90%" while the body says "more than 90%".

### Claim 5: Adoption created reliability and permissions pressure, which drove the RBAC overhaul
- **Evidence**: Narrative of growth followed by feature and reliability requests.
- **Confidence**: anecdotal
- **Quote**: "Our whole company now depends on it,” Allen says."
- **Our assessment**: A small but realistic signal that an internal agent platform needs authorization controls once it is widely used. No detail on what went wrong before RBAC existed.

### Claim 6: RBAC work was estimated at a quarter or more manually, and done in two days with Codex
- **Evidence**: Engineer's own estimate versus his actual experience; scope listed as 80 permissions, code changes, access-request and admin tools, testing, rollout.
- **Confidence**: anecdotal (one side of the ratio is a hypothetical; the source says he "estimates")
- **Quote**: "He estimates that this work would have taken at least a quarter without Codex."
- **Our assessment**: Same caveat as other vendor case studies in the corpus: the counterfactual never happened, so the headline "3 months → 2 days" mixes a measured number (2 days) with a guessed one. Also, "rollout across Sierra" in two days is a claim about deployment, not about post-rollout quality, and no defect data is given.

### Claim 7: The workflow was plan, human approval, parallel sub-agent PRs, then orchestrator verification, with the human directing each phase
- **Evidence**: Step-by-step narrative of the RBAC work.
- **Confidence**: emerging (a concrete, reproducible-looking workflow shape, but single instance and no prompts shown)
- **Quote**: "Once he approved the plan, Codex delegated work to sub-agents that produced the pull requests in parallel."
- **Our assessment**: Matches the now-common planner/worker/verifier shape. The human gate is at plan approval, and the source says Allen "directed the workflow through planning, implementation, and verification," so this is human-steered rather than autonomous. We don't learn how the "hundreds of steps" plan was partitioned to avoid conflicts between parallel PRs, or whether a human read the PRs.

### Claim 8: A separate Codex orchestrator verified every PR using browser tools in a dev environment and returned a testing matrix
- **Evidence**: Description of the verification step and its output artifact.
- **Confidence**: emerging (concrete mechanism, but the report contents and false-pass rate are not shown)
- **Quote**: "Allen then asked the Codex orchestrator to verify each pull request using browser tools in Sierra’s development environment."
- **Our assessment**: Relevant to verification: end-to-end browser checks in a dev environment as the acceptance signal, with an enumerated scenario matrix as a reviewable artifact ("a report with a testing matrix showing the scenarios it had checked"). Caveat: verification by the same agent family that wrote the code; no independent check of the matrix's coverage is described. For an authorization feature, missed negative cases (access that should be denied) are the main risk, and the source does not say whether those were covered.

### Claim 9: Output was over 100 PRs and 50,000 lines of code in two days, "agentically verified"
- **Evidence**: First-person quote from the engineer.
- **Confidence**: anecdotal (self-reported volume; no review or defect data)
- **Quote**: "With Codex, I was able to output over a hundred pull requests and 50,000 lines of code and have it agentically verified with browser use all within just two days."
- **Our assessment**: Volume metrics say nothing about quality or reviewer burden; one person reviewing 100+ PRs in two days implies either light review or heavy reliance on the orchestrator's verification, which the source doesn't clarify. Treat as a throughput anecdote, not evidence of correctness.

### Claim 10: Agent-generated planning artifacts (architecture diagrams, a plan with hundreds of steps) were part of the workflow
- **Evidence**: One sentence in the body.
- **Confidence**: anecdotal
- **Quote**: "Pinecone and Codex helped him draw architecture diagrams and lay out the hundreds of steps."
- **Our assessment**: Shows the planning artifact was itself agent-drafted and human-approved. Also a small recursion note: the platform built with Codex (Pinecone) was used to help with its own upgrade ("The team then used Pinecone to accelerate further development").

## Concrete Artifacts

Headline results (source page stat tiles, vendor-published):

```
1 week   - To get an end-to-end cloud agent running with Codex
90%      - Of the team using Pinecone within 3 months of launch
2 days   - To build role-based access control vs. an estimated 3 months without Codex
```

RBAC workflow as described in the source (our structuring of the narrative, not a verbatim procedure):

```
1. Human defines scope: roles, permissions, apply at each relevant point, access requests, admin tools
2. Pinecone + Codex draft architecture diagrams and a plan of "hundreds of steps"
3. Human approves the plan
4. Codex delegates to sub-agents -> PRs produced in parallel (100+ PRs, ~50k LOC, 80 permissions)
5. Human asks the Codex orchestrator to verify each PR via browser tools in the dev environment
6. Orchestrator returns a report with a testing matrix of scenarios checked
7. Rollout across Sierra
```

Codex app server responsibilities named by the source: tools, MCP connections, skills, start/stop threads, side threads, steering work in progress.

## Cross-References

- **Corroborates**: `blog-openai-harness-engineering-codex-million-lines.md` Claim 9 (making the app legible to the agent, including driving it via browser tooling so agents can validate their own work) is the same browser-verification idea, at the scale of a whole product; this note is a small, single-feature instance. `blog-openai-notion-codex-case-study.md` Claim 7 (two weeks → three to four hours, self-estimated by the engineer) and `blog-openai-asana-codex-case-study.md` Claim 1 (five years → two weeks) share the same genre of self-estimated counterfactual.
- **Contradicts**: None found. No claim here opposes an existing note, so no contradiction issue was filed.
- **Extends**: `blog-openai-harness-engineering-codex-million-lines.md` (OpenAI's own harness practice) by showing an external company consuming that harness through the app server rather than building one. `blog-openai-asana-codex-case-study.md` Claim 5 (up to four parallel agents from a five-sentence prompt) by adding a plan-approval gate before fan-out and an orchestrator verification pass afterward.
- **Novel**: The Codex app server as an embeddable harness (and the list of responsibilities it takes on); the build-vs-reuse-harness decision from a company that had built one; an orchestrator-produced testing matrix as the verification artifact. A grep of `source-notes/` found no other note mentioning the Codex app server.

## Guide Impact

- **harness.md**: Add a short build-vs-reuse example: Sierra, having built an agent harness for its own customers, chose to embed Codex's harness via the app server and spend engineering effort on data separation and agent-testing tools. Cite as a vendor-published anecdote (Claims 1-3).
- **multi-agent.md**: Add the plan-approve, parallel sub-agent PRs, orchestrator-verify pattern as a worked example with a human gate at plan approval (Claims 7-8); flag that partitioning and merge-conflict handling are not described.
- **verification.md**: Cite the browser-based, dev-environment verification with a testing-matrix report as an example of a reviewable verification artifact (Claim 8), with the caveat that the verifier is the same agent family and negative-case coverage is not shown.
- **economics.md**: If productivity figures are cited, mark the 100+ PRs / 50k LOC / "3 months in 2 days" numbers as self-reported and counterfactual-based (Claims 6, 9); do not use them as measured speedups.

## Extraction Notes

- Read the full page via raw HTML fetch (text extraction of the article body). All quoted strings were copied from that text; curly apostrophes are preserved as in the source.
- Quote for Claim 1 and Claim 5 include the source's own attribution wording ("Allen says"), which is narrator text, not a direct engineer quote.
- No sub-pages were followed; linked pages are product pages, and the "Keep reading" items are other customer stories (not fetched).
- The source is short (~700 words). All substantive claims were extracted; several are thin because the source gives no methodology.
