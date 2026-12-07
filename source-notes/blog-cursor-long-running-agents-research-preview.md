---
source_url: https://cursor.com/blog/long-running-agents
source_type: blog-post
title: "Expanding our long-running agents research preview"
author: Cursor Team
date_published: 2026-02-12
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: anecdotal
issue: "#5244"
---

# Expanding our long-running agents research preview (Cursor Team)

> Cursor's vendor announcement of a plan-then-approve, multi-agent "long-running agent" harness, with 25–36 hour example runs and customer testimonials, but with only a qualitative merge-rate claim ("comparable") and no measured data.

## Source Context

- **Type**: blog-post (vendor product announcement, 5 min read, published Feb 12, 2026, byline "Cursor Team"; three customer quotes).
- **Author credibility**: First-party vendor; direct knowledge of its own harness, but a marketing context. Customer quotes are selected by Cursor. No methodology is given for any figure.
- **Scope**: Covers the research-preview rollout to Ultra/Teams/Enterprise, two harness principles (plan before execution; follow-through via agents checking each other), participant results, and three internal merged tasks. Does NOT cover: how the harness is built, how many agents or what roles, cost, merge-rate numbers, failure rates, or model choice per run.

## Extracted Claims

### Claim 1: The long-running agent is a custom harness built to address predictable frontier-model failures on long-horizon tasks
- **Evidence**: Asserted; refers back to the earlier browser-building experiment (see `blog-cursor-scaling-long-running-autonomous-coding.md`).
- **Confidence**: emerging
- **Quote**: "During that experiment, we saw frontier models fail in predictable ways on long-horizon tasks. We addressed these limitations by creating a custom harness that enables agents to take on more difficult work and see it through to completion."
- **Our assessment**: Plausible and consistent with the prior note, but the failure modes are not enumerated here. The prior note is the place to find them.

### Claim 2: Agents should propose a plan and wait for approval before executing, because small wrong assumptions compound over autonomous runs
- **Evidence**: Reasoned argument; no data on how often plans were rejected or edited.
- **Confidence**: emerging
- **Quote**: "Long-running agents in Cursor propose a plan and wait for approval instead of immediately jumping into execution, recognizing that upfront alignment reduces the need for follow-ups."
- **Our assessment**: A human approval gate at the start is the key delegation mechanism, trading the tight prompt-response loop for upfront alignment. The cost of the plan review is not measured. Also the post's own rationale: "a slightly wrong assumption can turn into a completely incorrect solution by the end."

### Claim 3: Follow-through on large tasks comes from a plan plus multiple different agents checking each other's work
- **Evidence**: Asserted; no description of the checker roles or any catch-rate.
- **Confidence**: anecdotal
- **Quote**: "Long-running agents use a plan and multiple different agents checking each other's work in order to follow through on larger, more complex tasks."
- **Our assessment**: Names the failure modes (forgetting the big picture, stopping at partial completion) but gives no mechanism detail. Compare the judge/planner roles in the browser swarm.

### Claim 4: Long-running agents produced substantially larger PRs with merge rates "comparable" to other agents
- **Evidence**: Research-preview results; no numbers for either PR size or merge rate.
- **Confidence**: anecdotal
- **Quote**: "The results show that long-running agents produced substantially larger PRs with merge rates comparable to other agents."
- **Our assessment**: The only aggregate claim in the post, and it is qualitative. "Comparable" is undefined and the comparison baseline is unspecified. Larger PRs merging at similar rates is a throughput claim, not a quality claim, and review burden per PR is not addressed.

### Claim 5: Agents commonly ran more than a day, with example runs of 36, 30 and 25 hours
- **Evidence**: Three listed research-preview runs with runtimes. The "52-hour" figure in the submission comes from a customer quote, not the list.
- **Confidence**: anecdotal
- **Quote**: "Building an all-new chat platform integrated with an existing open-source tool (runtime: 36 hours)"
- **Our assessment**: Duration is reported as a capability, not an outcome. The other two listed runs are "Implementing a mobile app based on an existing web app (runtime: 30 hours)" and "Refactoring an authentication and RBAC system (runtime: 25 hours)". Whether those runs merged is not stated. The post also says "Agents commonly ran for more than a day, producing PRs that merged with minimal follow-up work", which is a general claim without a denominator.

### Claim 6: A customer reports a 52-hour run producing a 151k-line PR, compressing a planned quarter into days
- **Evidence**: Single customer testimonial (Zack Jackson, Infra Architect, Rspack), selected by Cursor.
- **Confidence**: anecdotal
- **Quote**: "I can kick-off a 52-hour task that I don't have to babysit and come back to a big PR with 151k lines of code."
- **Our assessment**: The phrasing is "I can kick-off", i.e. a capability statement, and may not describe one measured run. 151k lines is a size, not a quality measure; reviewing a PR that size is a real cost. Treat as marketing anecdote.

### Claim 7: Same model, better outcomes: the harness produces more thorough, production-ready code than a synchronous agent
- **Evidence**: One customer comparison (Tejas Haveri, CTO, DevAccel-Labs): same bug-fix prompt, Codex 5.3, local vs long-running. Plus Cursor's own statement.
- **Confidence**: anecdotal
- **Quote**: "The local agent fixed it fairly quickly, but the long-running one went further to find edge cases, fix similar occurrences, and create high-coverage tests."
- **Our assessment**: n=1 and uncontrolled, but it is a useful framing: the harness, not the model, accounts for the difference. It supports the "harness matters as much as model" thesis; compare also "Frontier models can write great code, but often forget the big picture of their task, lose track of what they're doing, or stop at partial completion."

### Claim 8: Internal dogfooding produced merged work, including a Rust migration, a 10k-line network-policy proxy PR, and CLI sudo support
- **Evidence**: Three described tasks that Cursor says were merged; the proxy PR was run against "a large test suite".
- **Confidence**: anecdotal
- **Quote**: "The long-running agent created a ten-thousand line PR that had very few issues when we ran a large test suite against it."
- **Our assessment**: Concrete, and the follow-up remark ("Follow-up work consisted mainly of changes we didn't specify in our initial request") is a notable signal of underspecified requirements, not agent error. Selected successes; no failures reported.

### Claim 9: Cursor frames this as a step toward "self-driving codebases", with open work on parallel collaboration and on deploying generated code safely
- **Evidence**: Forward-looking statement.
- **Confidence**: anecdotal
- **Quote**: "As the cost of code generation continues to fall, we'll need new approaches to deploying that code to production safely."
- **Our assessment**: An implicit admission that review and deployment, not generation, are now the bottleneck. Cursor later shipped Projects (see `blog-cursor-projects-coordinator-agents.md`) as the successor direction.

## Concrete Artifacts

```
Example runs listed in the post (research preview):
- All-new chat platform integrated with existing open-source tool: 36 hours
- Mobile app based on existing web app: 30 hours
- Refactor of authentication and RBAC system: 25 hours
Availability (post): "now available at cursor.com/agents for all Ultra, Teams, and Enterprise users."
Customer quotes: Theo Browne (CEO, T3 Chat), Zack Jackson (Rspack), Tejas Haveri (DevAccel-Labs)
Theo Browne: "I can run five in parallel"
```

## Cross-References

- **Corroborates**: `blog-cursor-scaling-long-running-autonomous-coding.md` (the browser experiment this harness derives from; both say frontier models lose track on long tasks, and the later note's Claim 14 lists periodic fresh starts still needed); `blog-cursor-third-era.md` (same "self-driving codebases" direction).
- **Contradicts**: None filed. The post's plan-approval gate versus the fully autonomous planner/worker swarm in `blog-cursor-agent-swarm-model-economics.md` is a difference of product surface and scale, not a contradiction.
- **Extends**: `blog-cursor-scaling-long-running-autonomous-coding.md` (research experiment to shipped product); `blog-cursor-projects-coordinator-agents.md` (Projects, Sept 2026, is a later coordinator-based form of long-running work).
- **Novel**: The plan-then-wait-for-approval gate as a harness principle for multi-day runs; named run durations (25/30/36 h) from a shipped product; the qualitative "comparable merge rate" claim for large PRs; the customer single-model local-vs-long-running comparison.

## Guide Impact

- **delegation**: Cite as a vendor example of an upfront plan-approval gate for long autonomous runs (Claims 2, 4). Present the merge-rate claim as qualitative and unquantified, and the 52-hour/151k-line figure as one customer's statement (Claim 6), not a benchmark.
- **ref-other-harnesses**: Add Cursor long-running agents as a harness with plan approval plus cross-checking agents (Claims 2, 3). Describe it as a Feb 2026 research preview; do not state current availability (see Extraction Notes).

## Extraction Notes

- Read the full post (fetched raw HTML, 5-minute read) including customer quotes and internal-use sections. No sub-pages followed.
- The submission mentions 25 to 52 hours: 25–36 h are the listed runs; 52 h is only in a customer quote (Claim 6).
- The post does not use the name "Grind".
- Unverified: the issue says Cursor's cloud-agent release notes record long-running mode removed from the web in the week of 2026-09-21. The changelog page I could fetch lists only entries from Oct 16 2026 on and does not mention it; the changelog entry URL I guessed returned 404. Treat current availability as an open question. The live page header currently reads "Cursor is now Grok Build", showing the vendor positioning has changed since publication.
- Quotes copied from the page's extracted text.
