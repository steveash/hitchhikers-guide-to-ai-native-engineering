---
source_url: https://www.thoughtworks.com/insights/articles/beyond-copilots-what-it-takes-to-run-agents-across-the-enterprise
source_type: blog-post
title: "Beyond copilots: what it takes to run agents across the enterprise"
author: Mike Sutcliff (Thoughtworks), relaying views of R "Ray" Wang (Constellation Research)
date_published: 2026-12-11
date_extracted: 2026-12-14
last_checked: 2026-12-14
status: current
confidence_overall: anecdotal
issue: "#5609"
---

# Beyond Copilots: What It Takes to Run Agents Across the Enterprise

> A short Thoughtworks Insights interview summary relaying an industry analyst's six enterprise-agent takeaways, contributing a practitioner-level cost-per-task routing checklist, an "accountability test" for shipping agents, and a "humans where being wrong costs most" design framing.

## Source Context

- **Type**: blog-post (short interview write-up; six takeaways plus a link to a full recording that was not watched or transcribed for this note)
- **Author credibility**: Mike Sutcliff writes for Thoughtworks; the substantive opinions are attributed to Ray Wang, founder and principal analyst at Constellation Research. Both are industry commentators, not researchers. The article reports no measurements. Views are opinion and experience-based. Some statements are in Sutcliff's own voice (e.g., "Here's what we learned this year") and some are Wang's; the two are separated below.
- **Scope**: Enterprise-level agent strategy: outcome-based design, build-vs-not, context layer, failure modes, pilot-to-portfolio, cost per task. Does not cover implementation detail, code, or evals data. The video (forward-deployed engineers, agent-to-agent auditing) was not covered.

## Extracted Claims

### Claim 1: Ask "when and where should a human step in?" rather than "where can we automate?"; humans belong where an error costs most
- **Evidence**: Wang's opinion, illustrated with a healthcare vs payroll example (illustration, not data).
- **Confidence**: anecdotal
- **Quote**: "Ray argues that asking \"where can we automate?\" leads to the wrong design."
- **Our assessment**: Useful framing for delegation (risk-weighted human placement). The 85% vs 79% physician figures are a hypothetical in a spoken example; do not treat as measured accuracy. The payroll contrast is a good intuition pump: acceptable accuracy is domain-dependent.

### Claim 2: Accountability is the first trust test: if you cannot name who is accountable for an agent's mistake, do not ship it
- **Evidence**: Wang's stated rule of thumb; no case study.
- **Confidence**: anecdotal
- **Quote**: "His first test for trust is direct: if an agent makes a mistake, who is accountable? If you can't answer, don't ship it."
- **Our assessment**: Short and quotable; it is the shipping-gate version of the ownership rule in `blog-thoughtworks-westerhold-death-of-natural-selection.md` Claim 8 (no named owner → no). Two independent Thoughtworks voices converge, though both are opinion.

### Claim 3: Human judgment shifts toward designing loops, controls and delegation authority
- **Evidence**: Sutcliff's own view, no data.
- **Confidence**: anecdotal
- **Quote**: "Human judgment is shifting too, toward designing the loops, controls and delegation authority that determine what agents do on their own."
- **Our assessment**: Consistent with the "harness engineering" thesis; assertion only.

### Claim 4: Agents need an enterprise-controlled context layer (permissions, past decisions, cross-system record links)
- **Evidence**: Wang's view; "It's a mess" describes current state. No implementation detail.
- **Confidence**: anecdotal
- **Quote**: "The context layer is the information agents need to act safely: their permissions, past decisions and how records connect across systems."
- **Our assessment**: Defines context broadly to include authorization and decision history, beyond retrieval. The competitive-advantage/ownership argument is partly strategic (vendor lock-in) and should be read as such.

### Claim 5: Failure-mode lessons: thin tool layer, loop guards on event backbones, trusted vs untrusted context, silent API drift
- **Evidence**: Sutcliff's "what we learned this year" list; no incidents or metrics given.
- **Confidence**: anecdotal
- **Quote**: "Agent evals run as a contract across APIs, so API drift makes agents break silently."
- **Our assessment**: Four terse practitioner lessons from Thoughtworks' own work (not Wang). The list: "Agents work best with fewer task-level loops, so we put a thin tool layer such as MCP over finer-grained services"; "Agents retry and arrive in bursts, so the event backbone needs loop guards"; "Agents can be misled by what they read, so trusted and untrusted context matters". Corroborative but unevidenced. The United Airlines agent-blocking item is secondhand news that we did not verify; do not cite it as fact.

### Claim 6: Regulated industries are making the most progress because they already operate under clear rules ("compliant execution")
- **Evidence**: Sutcliff's observation from client work, Wang agrees it is counterintuitive. No data.
- **Confidence**: anecdotal
- **Quote**: "We're seeing the companies making the most progress with AI in regulated industries, which may be surprising, since most people expect heavy regulation to slow a company down."
- **Our assessment**: Plausible mechanism (explicit rules and standard procedures are automatable and checkable), but a sample-of-clients claim with selection bias risk.

### Claim 7: Measure cost per task, not cost per token; there is no benchmark for a comparable task yet
- **Evidence**: Authorial statement; no numbers.
- **Confidence**: emerging (corroborated by a measured source, see Cross-References)
- **Quote**: "Companies still confuse cost per token with cost per task, the total cost of completing a piece of work, and there is no benchmark yet for a comparable task."
- **Our assessment**: Agrees with `blog-google-cost-per-task-classifier-routing.md` Claim 1, which has actual measurements. The "no benchmark" point is a fair gap statement.

### Claim 8: Wang's four-point routing guidance: route once per task phase, avoid mid-conversation switching (breaks prompt cache), verify routing overhead pays off, pair with caching/output limits/compaction, benchmark on edge cases
- **Evidence**: Wang's advice, relayed; no experiment in this article.
- **Confidence**: emerging (cache-binding is corroborated elsewhere; the rest is advice)
- **Quote**: "Route once per task phase and avoid switching models mid-conversation, which breaks your prompt cache."
- **Our assessment**: Phase-level routing is a concrete, actionable granularity that complements the Google note's finding (Claim 9) that caching is bound to one model so per-turn routing conflicts with caching. Remaining bullets: "Confirm routing overhead costs less than it saves." / "Pair routing with prompt caching, output limits and context compaction." / "Benchmark routing rules with evals, especially on edge cases." Consistent with `blog-thoughtworks-omahony-fugu-model-routing-critique.md` Claim 5 (only your own evals establish that routing helps).

### Claim 9: Most client effort moved from frontier to open models within three months
- **Evidence**: Sutcliff's unsourced observation about "the organizations we work with"; no counts or definitions.
- **Confidence**: anecdotal
- **Quote**: "Three months ago, most of the organizations we work with put 80 to 90% of their effort into frontier models. Today a majority goes to open models."
- **Our assessment**: Do NOT treat as fact. Uncorroborated, undefined ("effort"), and unclear sample. Recorded only so the Smith knows it exists and was rejected as evidence.

### Claim 10: Move from pilots to a portfolio; "purgatory POCs" are over; set ambitious targets and fund agent security first
- **Evidence**: Wang's budget predictions for 2027.
- **Confidence**: anecdotal
- **Quote**: "Ray says the era of \"purgatory POCs,\" proof-of-concept projects that never reach production, is over."
- **Our assessment**: Analyst forecast; low relevance to the engineering guide beyond a pointer that agent security spend is expected to rise.

## Concrete Artifacts

```
Routing checklist (R "Ray" Wang, via Mike Sutcliff, Thoughtworks Insights, 2026-12-11):
- Route once per task phase and avoid switching models mid-conversation, which breaks your prompt cache.
- Confirm routing overhead costs less than it saves.
- Pair routing with prompt caching, output limits and context compaction.
- Benchmark routing rules with evals, especially on edge cases.
```

```
Agent failure lessons (Thoughtworks, same article):
- Agents work best with fewer task-level loops, so we put a thin tool layer such as MCP over finer-grained services.
- Agents retry and arrive in bursts, so the event backbone needs loop guards.
- Agents can be misled by what they read, so trusted and untrusted context matters.
- Agent evals run as a contract across APIs, so API drift makes agents break silently.
```

## Cross-References

- **Corroborates**: `blog-google-cost-per-task-classifier-routing.md` Claim 1 (cost per successful task as governing metric) and Claim 9 (prompt caching bound to one model, conflicts with per-turn routing); `blog-thoughtworks-omahony-fugu-model-routing-critique.md` Claim 5 (routing value only establishable by your own evals); `blog-thoughtworks-westerhold-death-of-natural-selection.md` Claim 8 (no named owner → don't build) aligns with the accountability test; `blog-thoughtworks-moore-singleton-mahajani-best-model-stop-being-best.md` Claim 4 (use your own prompts and data, not public benchmarks) aligns with "benchmark routing rules with evals".
- **Contradicts**: None found. Claim 9 (shift to open models) is in tension with nothing in the corpus but is unsupported, so no contradiction issue was filed.
- **Extends**: Adds phase-level routing granularity and the "pair routing with caching, output limits, compaction" bundle to the Google note's routing findings.
- **Novel**: The accountability test as a shipping gate; "where being wrong costs most" as a human-placement criterion; a short failure-mode list (loop guards for agent retry bursts on event backbones, API drift as silent eval breakage).

## Guide Impact

- **economics.md**: Could cite Claim 8 as practitioner guidance (attributed to Ray Wang via Thoughtworks) for phase-level routing, with the Google note carrying the measured evidence. Do not cite Claim 9.
- **delegation.md**: Claims 1 and 2 as framing for risk-weighted human placement and an accountability pre-ship check; mark as opinion.
- **guardrails.md**: Claim 5 as a short list of failure modes (loop guards, trusted/untrusted context, API drift); low evidence, best used as corroboration.
- **context.md**: Claim 4's broader definition of context (permissions, decision history) is a possible addition; low priority.

## Extraction Notes

- Read the full article (fetched raw HTML and stripped markup). Quotes were copied from that text. The embedded video recording was not watched, so topics covered only there (forward-deployed engineers, agent-to-agent auditing) are not extracted.
- Attribution: views are Ray Wang's as relayed by Mike Sutcliff; the "80 to 90%" shift and the failure-lessons list are Sutcliff/Thoughtworks voice. The 85% vs 79% physician example is an illustration, not data.
- Cross-referenced claim numbers were checked against the claim headings in the cited notes.
