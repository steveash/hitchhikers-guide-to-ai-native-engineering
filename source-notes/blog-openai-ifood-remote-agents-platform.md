---
source_url: https://openai.com/business/customer-stories/ifood
source_type: blog-post
title: "How iFood scales coding agents across 15,000 repositories"
author: OpenAI (customer story featuring iFood engineer Victor Coelho)
date_published: 2026-11-24
date_extracted: 2026-12-22
last_checked: 2026-12-22
status: current
confidence_overall: anecdotal
issue: "#5822"
---

# How iFood scales coding agents across 15,000 repositories

> A vendor-published customer story describing a fleet-scale, asynchronous coding-agent runtime (deterministic bookends around an agentic middle, schema-checked results) with self-reported per-run cost and volume figures.

## Source Context

- **Type**: blog-post (vendor customer story; OpenAI-published)
- **Author credibility**: Published by OpenAI about a customer; numbers come from iFood/OpenAI with no independent baseline. The story promotes OpenAI's model and Structured Outputs feature, so treat as marketing-adjacent.
- **Scope**: iFood's internal "Remote Agents Platform": REST API, isolated sandboxes, GPT-5.6 Luna as the agent model, a security-remediation use case, and lessons. Does not give architecture diagrams, failure rates, or review/merge-rate data.

## Extracted Claims

### Claim 1: The bottleneck at fleet scale was a shared execution runtime, not individual use cases
- **Evidence**: iFood has 15,000+ repositories; individual teams built fragmented solutions that hit the same obstacle (no shared runtime).
- **Confidence**: anecdotal
- **Quote**: "Solving this for one repository is easy. The challenge is solving it at scale."
- **Our assessment**: Plausible and consistent with other fleet reports (Spotify). A single-company claim; the transferable point is to build the runtime once and let teams supply tasks.

### Claim 2: Workflow shape: deterministic steps bookend a single agentic step
- **Evidence**: Per the article, deterministic steps clone the repo, import skills, and set up the branch; then publish the merge request and artifacts. The agentic step in between runs GPT-5.6 Luna.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Keeping the non-judgment parts deterministic limits what the model can break and makes runs reproducible. Matches the Spotify Fleet Management/Honk split. No data comparing against an all-agentic design.

### Claim 3: Each run executes in an isolated remote sandbox with a broad toolchain and enterprise integrations
- **Evidence**: Ubuntu sandbox with toolchains for Python, Java, Kotlin, C#, TypeScript, Rust, JavaScript, Go; access to Nexus, GitLab, Docker, Snyk, Kubernetes, AWS. Results return as a merge request; progress can be monitored in real time.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Notable that the sandbox has reach into Kubernetes and AWS; the article does not describe permission scoping or credential handling, a gap for security-minded readers.

### Claim 4: Task completion is decided by forcing the session result into a Structured Outputs contract
- **Evidence**: Each session's result must follow a predefined schema so outcomes are automatically classed as positive or negative; success or failure is always returned.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: A cheap, mechanical completion signal. It verifies the agent *reports* in a valid shape, not that the change is correct; downstream CI/MR review is still needed. The article does not discuss false "positive" reports.

### Claim 5: Average cost is about US$0.04 per run; 25,000+ runs consumed 27B+ tokens
- **Evidence**: Self-reported platform totals across 15,000+ repositories.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Vendor-reported. Arithmetic check: 27B tokens / 25,000 runs is ~1.1M tokens per run, so $0.04/run implies a very low blended token price (or heavy caching); the figures are hard to reconcile without pricing detail and should not be used as a benchmark. Flag for Assayer/Smith.

### Claim 6: Security remediation doubled in accuracy and volume after migrating to the platform
- **Evidence**: Internal security product scans all repos for vulnerable dependencies and attempts fixes; article says fix accuracy more than doubled and vulnerabilities fixed rose more than twofold. No baseline defined.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Self-reported by vendor and customer, no baseline or methodology. Single data point only; do not cite as a finding without this caveat.

### Claim 7: Asynchronous delegation's main gain is not having to monitor the work
- **Evidence**: Developers hand off routine tasks (code fix, performance analysis) and check back later.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Aligns with the delegation chapter's async framing. Unquantified.

### Claim 8: Cost per run should be treated as an architectural decision, and model choice weighed on intelligence, efficiency, and speed
- **Evidence**: GPT-5.6 Luna chosen for balance of these; the article says cost per task determines how sustainable expanding to further use cases is.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Reasonable but generic; no comparison with alternative models was presented.

### Claim 9: Platform API design drew on batch/agent API patterns (interface design, resource organization, asynchronous result retrieval)
- **Evidence**: Article states the platform resembles OpenAI's Batch API and Agents API.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Useful design hint: model agent runs as submit/poll/retrieve jobs.

## Concrete Artifacts

```
Remote Agents Platform run lifecycle (paraphrased from the article's description; not a verbatim diagram):
  [deterministic] clone repo -> import skills -> create branch
  [agentic]       GPT-5.6 Luna in isolated Ubuntu sandbox
  [deterministic] publish merge request + artifacts
  [verification]  session result must match Structured Outputs contract -> positive / negative
Reported metrics (vendor-reported): 15,000+ repos; 25,000+ runs; 27B+ tokens; ~US$0.04 avg/run
```

## Cross-References

- **Corroborates**: `blog-spotify-coding-no-longer-the-constraint.md` Claim 5 (agent run in Kubernetes pods with CI verification) and Claim 7 (orchestration separated from the modification agent), same fleet-wide maintenance pattern with a shared runtime.
- **Contradicts**: None found.
- **Extends**: `blog-spotify-coding-no-longer-the-constraint.md` Claim 3 (large-scale maintenance automation) by adding a schema-contract completion check and per-run cost figures. Compare `blog-stripe-minions-part-2.md` and `blog-sourcegraph-preston-agentic-batch-changes.md` for related multi-repo agent execution.
- **Novel**: Structured Outputs schema as the success/failure signal for unattended runs; reported per-run cost at 15k-repo scale.

## Guide Impact

- **guide/delegation.md**: Add iFood as an example of async fleet delegation with deterministic bookends; cite as vendor-reported.
- **guide/economics.md**: Optionally cite $0.04/run and 27B tokens as a vendor-reported data point, with the caveat in Claim 5.
- **guide/verification.md**: Mention schema-contract completion checks as a mechanical signal, noting they verify report shape, not correctness.
- **guide/multi-agent.md**: Fleet-scale execution pattern: shared runtime plus per-repo isolated sandboxes.

## Extraction Notes

- The page was fetched through a summarizing fetcher that would not reproduce the full text; only one verbatim quote (Claim 1) was captured. All other claims use the no-direct-quote form to avoid fabricated quotes. The Assayer may want to re-verify wording against the live page.
- No sub-pages were followed. Model name "GPT-5.6 Luna" is as given by the source.
