---
source_url: https://claude.com/resources/articles/dont-let-infrastructure-slow-down-your-agent-build
source_type: blog-post
title: "Don't let infrastructure slow down your agent build"
author: Alexander Bricken (Anthropic, Notes from the Field series)
date_published: 2026-12-14
date_extracted: 2026-12-15
last_checked: 2026-12-15
status: current
confidence_overall: emerging
issue: "#5626"
---

# Don't let infrastructure slow down your agent build

> Anthropic FDEs argue enterprise agent delivery is gated by surrounding infrastructure (data access, gateway, runtime, observability, eval harness, CI/CD) rather than agent difficulty, and give a seven-component "production-ready stack", a week-one request table, and a frozen-copy-of-real-data eval pattern routed through the same MCP gateway as production.

## Source Context

- **Type**: blog-post (claude.com/resources/articles, "Notes from the Field" series, Best practices / Claude Platform, 20 min read, December 14, 2026)
- **Author credibility**: Alexander Bricken, with acknowledged contributions from five other Anthropic Applied AI / Forward Deployed Engineering staff. First-party, based on FDE customer engagements. The quantitative evidence is a small internal survey (15 FDEs) plus anecdotes; no methodology beyond that is given.
- **Scope**: Custom-built agents in enterprises. Uses a hypothetical accounts-payable invoice-exception agent as a running example. Explicitly does NOT cover security/governance/compliance in depth, and notes that Claude Managed Agents changes which components you own.

## Extracted Claims

### Claim 1: Enterprise agent projects are delayed by surrounding infrastructure, not by agent difficulty
- **Evidence**: Survey of 15 Anthropic forward deployed engineers; one project waited ~5 months for data access, another ~2 months for production MCP servers. Plus an analysis of ~1M API tool calls where about half were software engineering.
- **Confidence**: emerging
- **Quote**: "When we asked 15 of our forward deployed engineers about their recent deployments, 14 said the infrastructure the agent needed wasn't in place when work began."
- **Our assessment**: Plausible and consistent with the FDE note, but a 15-person internal survey with no breakdown by project type is weak evidence. The two timelines are single anecdotes, not distributions.

### Claim 2: Software engineering dominates agent use because software teams already have code, a place to run, and tests
- **Evidence**: Anthropic analysis of nearly a million tool calls on the public API (finance, sales and customer service each only a few percent); the causal explanation is the authors' hypothesis.
- **Confidence**: anecdotal
- **Quote**: "We think part of the reason is that software teams already have what an agent needs: code it can read, a place to run, and tests that show whether the work is right."
- **Our assessment**: The explanation is framed as opinion ("We think"). Useful framing for why non-coding enterprise agents need explicit eval infrastructure; the causal link is untested.

### Claim 3: Definition of production-ready: one governed route, a transcript per run, and quality evals on realistic data
- **Evidence**: Authority/experience of the FDE team.
- **Confidence**: emerging
- **Quote**: "An agent is production-ready when it reaches systems through one governed route, records a transcript of every run, and has quality eval results on realistic business data."
- **Our assessment**: A crisp, checkable three-part gate. Missing from it: human-in-the-loop and rollback, which the FDE note covers (Claim 11 there).

### Claim 4: Closed business cases form a "frozen copy" that gives eval ground truth before the agent exists; hide the resolution at eval time
- **Evidence**: Worked AP example (exception arrives, person investigates, resolution saved in same system); Figure 4; one FDE engagement where PII forced work to stay inside the customer's network.
- **Confidence**: emerging
- **Quote**: "Every closed case is a worked example, so the test set grows from a few handwritten test cases to a representative sample without a redesign."
- **Our assessment**: Strong, practical pattern. Related instruction: "When you run the agent on these examples, hide each case's resolution and anything recorded after it, so the agent can't look up the answer." This leakage guard parallels leftover-state leakage in the eval-design note (Claim 4 there).

### Claim 5: Agree a test-case schema with experts up front; improvised schemas get redone
- **Evidence**: Experience; no metrics.
- **Confidence**: anecdotal
- **Quote**: "A schema improvised for the first five test cases often has to be redone later."
- **Our assessment**: Cheap advice, low risk. The week-one table asks for "5 test cases written by experts" in the agreed schema.

### Claim 6: Experts articulate rules by critiquing concrete agent outputs, not by documenting their knowledge
- **Evidence**: AP example ("that's wrong, a small overage from this supplier is always the freight surcharge").
- **Confidence**: emerging
- **Quote**: "We've found that showing experts real examples is the most reliable way to turn what they know into rules the agent follows."
- **Our assessment**: Matches the FDE note's SME-grading emphasis. Implies expert review UI is a first-class deliverable (see Claim 9).

### Claim 7: An MCP gateway is one authenticated endpoint that authorizes tools, logs every call, and routes eval vs production by credential
- **Evidence**: Worked example with three MCP servers (Purchasing, Invoices, Supplier master); Figure 5; recommends per-environment credentials held in a secrets vault.
- **Confidence**: emerging
- **Quote**: "Give the agent one URL and a separate credential for each environment, and let the gateway check identity, authorize each tool, log every call, and pick the route based on that credential."
- **Our assessment**: The novel bit versus the MCP note is that the gateway doubles as the eval/prod switch, so moving to production needs no agent change (one of the article's readiness questions). Caveat: no evidence on gateway cost or latency, and the article says the tools behind the gateway "decide how well the agent works".

### Claim 8: Internal systems are built for humans, so agent capacity (rate limits, concurrency) is a frequently overlooked blocker
- **Evidence**: Experience; recommendation to estimate peak load and load test against a replica.
- **Confidence**: anecdotal
- **Quote**: "The servers are rate limited, so a human clicking is usually fine, but the limit isn't set to support multiple concurrent agent tool calls."
- **Our assessment**: Credible and under-discussed in the corpus.

### Claim 9: Observability must serve expert reviewers and debugging, and a trace fixed a one-line tool bug
- **Evidence**: One engagement where summaries only said data was unavailable; traces showed the data-fetch tool failed on every call because an input key needed trimming.
- **Confidence**: anecdotal
- **Quote**: "How fast an agent improves depends on how easily an expert can trace a failed test case to the business logic that caused it."
- **Our assessment**: Good illustration that agent self-reports can mask tool failures. The same article warns that transcripts need their own approvals ("compliance will want to decide where they are stored, who can open them, and how long they are kept").

### Claim 10: Transcripts enable self-improving loops, with a holdout set to detect overfitting
- **Evidence**: Authors say many deployed agents use such a loop (Figure 7); no metrics.
- **Confidence**: emerging
- **Quote**: "Keep some evals out of this loop as a holdout set, so you can tell whether the agent is improving or overfitting."
- **Our assessment**: Consistent with the train/test split guardrail in the hillclimbing note (Claim 12 there).

### Claim 11: A shared containerized runtime is needed so eval scores reflect the deployed environment and runs are reproducible
- **Evidence**: Arithmetic example: 100 test cases x 5 trials is 500 runs; laptop runs are slow and unreproducible.
- **Confidence**: emerging
- **Quote**: "The score also means less, because the environment you tested is not the one you deploy."
- **Our assessment**: Reasonable; also notes the egress-proxy allowlist as a common enterprise snag.

### Claim 12: Build the eval harness early on synthetic data, and maintain evals as the business process changes
- **Evidence**: Authors' recommendation.
- **Confidence**: emerging
- **Quote**: "We recommend building the harness on synthetic data in parallel with work on the rest of the stack."
- **Our assessment**: Not a contradiction with the FDE note's "do not rely on synthetic data beyond first prototypes" (Claim 5 there): this is synthetic data for harness plumbing, while real frozen data is used for scoring. Worth stating that distinction explicitly in the guide. Maintenance advice: "refresh the frozen copy and the test cases" when the process changes, and have experts verify graders.

### Claim 13: Ownership split across teams
- **Evidence**: Authors' suggestion.
- **Confidence**: anecdotal
- **Quote**: "the team building the agent owns the evaluation harness and the observability platform."
- **Our assessment**: Rest of the split: system owners own MCP servers and capacity; security and data governance own access and retention; the business owns the test set and expert time. Useful RACI starting point; untested.

### Claim 14: Do not build the full stack for prototypes, single-call tasks, static-document agents, or low-risk quick wins; pick real use cases to drive platform work
- **Evidence**: One engagement where a customer asked for agent platform infrastructure and agreed to pick real use cases first.
- **Confidence**: emerging
- **Quote**: "We recommend prioritizing value over building a holistic system that covers all use cases."
- **Our assessment**: An important scoping counterweight to the 7-component stack. Also: "Claude is very good at working backwards from prototypes".

## Concrete Artifacts

The seven-component stack (Source: "The production-ready stack" section):

```
1. Backend access and capacity
2. Test case schema and data intake (frozen copies of real data)
3. MCP gateway (decides frozen copy vs production)
4. Agent runtime (same in evals and production)
5. Observability platform (transcripts + versions; expert review)
6. Evaluation harness (grades, reports, gates release, shadow mode)
7. Agent release CI/CD pipeline (regression evals before promotion)
(+ security, governance, compliance - not covered in depth)
```

Week-one request table (Source: "What to request in week one"; condensed to component -> owner -> slowdown):

```
Production data access  -> Business unit IT / central platform -> approvals and sign-offs
Backend access/capacity -> System owners -> exposing an API, provisioning the replica
Test case schema/intake -> Sponsor, experts, data governance, system owners -> expert availability, data access sign-off
MCP gateway             -> Platform, security -> designing authentication, opening a network path to private systems
Agent runtime           -> Platform, security -> security review of sandbox and outbound network
Observability platform  -> Compliance, platform -> deciding transcript sensitivity, deploy approval
Evaluation harness      -> The agent-building team -> lack of dedicated engineering bandwidth
Security/compliance reqs-> Security, compliance, audit -> requirements spread across several teams
```

Readiness questions (verbatim from the article):

```
Can the agent read realistic data today without touching prod (in an eval environment)? Can it retrieve production data?
If you run the same test case twice, a week apart, will the inputs be identical?
Does switching from eval to production require any change to the agent itself?
Can someone other than the agent's author start a full run of an evaluation?
Is there an approved place to deploy the agent, with its network policy reviewed?
For a failed test case from last week, can you open the transcript and name the agent version that produced it?
Do your experts know how many test cases to write, in what format, and by when?
Do you have the security and compliance requirements in writing?
Do you know how much agent traffic each live system can handle?
```

## Cross-References

- **Corroborates**: `blog-anthropic-fde-ideas-to-ai-agents.md` Claim 10 (delays come from environment setup, access, expert availability, sign-off, not the build) and Claim 4 (eval data as a snapshot of production systems served through mock MCP servers). `blog-anthropic-mcp-production-agents.md` Claim 4 (MCP as integration layer). `blog-anthropic-agent-observability-claude-platform.md` Claim 7 (real traces turned into evals) and Claim 9 (auditor timeline). `blog-anthropic-automating-eval-design-hillclimbing.md` Claim 12 (train/test split guardrails).
- **Contradicts**: None filed. Apparent tension with `blog-anthropic-fde-ideas-to-ai-agents.md` Claim 5 (avoid synthetic data) is a context difference (synthetic for harness plumbing vs real data for scoring), so no contradiction issue was filed.
- **Extends**: `blog-anthropic-fde-ideas-to-ai-agents.md` Claim 11 (shared agent platform) by enumerating the components and owners. `blog-anthropic-self-hosted-claude-managed-agents.md` Claims 6-9 (credentials outside sandbox, host allowlists, OTel records) by framing which of those parts Managed Agents covers (loop and several components) and which remain yours (backend access, test cases, expert review). `blog-anthropic-claude-apps-gateway.md` is a different gateway (Claude Code SSO/spend control) but the article's remark that the same gateway can serve every AI tool in the company is conceptually adjacent.
- **Novel**: The 14/15 FDE survey figure and timelines; gateway-level eval-vs-production routing by credential; the readiness-question checklist; the week-one request/owner/slowdown table; the explicit "when you don't need all of this" scoping.

## Guide Impact

- **Evals chapter**: Add the frozen-copy pattern (closed cases replayed through the production gateway with resolution hidden), citing this source with `blog-anthropic-fde-ideas-to-ai-agents.md` Claim 4; add a schema-first and "5 expert test cases in week one" step.
- **Harness chapter**: Add the seven-component stack as a checklist and the nine readiness questions as a self-assessment; note the scoping caveat (Claim 14) so readers do not over-build.
- **Security chapter**: Note that transcripts and gateway credentials need their own approvals (storage location, access, retention, SSO-hosted review UI) and that the gateway credential per environment belongs in a secrets vault.
- **Process/org section (if any)**: Use the ownership split and week-one table as a lead-time planning aid, flagged as single-vendor, anecdotal evidence.

## Extraction Notes

- Read the full article via raw HTML fetch (text extracted locally) so quotes are verbatim. Figures are described only through their captions (images not viewed).
- Linked articles (Demystifying evals for AI agents, Scaling Managed Agents, Writing effective tools for agents) were not followed; the corpus has notes for the other linked Anthropic posts, which were used for cross-references.
- All cross-referenced claim numbers were checked against the headings in the cited notes.
- Evidence is first-party and anecdotal; the only quantitative figure is the 14/15 internal survey.
