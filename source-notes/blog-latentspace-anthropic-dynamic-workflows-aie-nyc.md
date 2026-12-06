---
source_url: https://latent.space/p/claude-dynamic-workflows/
source_type: blog-post
title: "How Anthropic's Dynamic Workflows Coordinate Claude Agents"
author: Richard MacManus (Latent Space)
date_published: 2026-10-12
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: anecdotal
issue: "#4339"
---

# How Anthropic's Dynamic Workflows Coordinate Claude Agents

> Secondary reporting on an Anthropic talk at AI Engineer New York that adds Q&A detail on dynamic workflows ("flows") not in the launch post: Claude chooses the multi-agent topology, the model cannot see its budget, fan-out is governed by "evals and lower defaults", subagents share only a filesystem, and "dreaming" is suggested for making repeated flows cheaper.

## Source Context

- **Type**: blog-post (conference coverage of a live Anthropic workshop, AI Engineer NYC, 2026-10-12; secondary reporting, not first-party)
- **Author credibility**: Richard MacManus is a journalist writing for Latent Space; speakers are CJ Avilla and Harrison Stall, Members of Technical Staff at Anthropic, so statements are first-party but filtered through a reporter's paraphrase.
- **Scope**: Covers the flows concept, a toy stock-watchlist example, and audience Q&A on budgets, self-improvement, inspection, and subagent communication. No numbers, benchmarks, or code. The embedded video was not reviewed; only the article text.

## Extracted Claims

### Claim 1: In flows, Claude itself chooses the multi-agent topology, versus developer-configured coordinator plus roster in Managed Agents
- **Evidence**: Speaker statements reported by the author; slide image not extractable.
- **Confidence**: emerging
- **Quote**: "Flows are essentially the next version of multi-agent orchestration,"
- **Our assessment**: Clear architectural distinction: a configured roster (developer-designed topology) versus model-designed topology. The author's own wording: "With dynamic workflows, Claude itself determines how to divide and orchestrate the work." Consistent with the official launch post; the roster-vs-flow framing is the new contribution.

### Claim 2: The lead agent plans, then writes an orchestration program that launches agents, collects results, and manages information flow
- **Evidence**: Talk description relayed by the author.
- **Confidence**: emerging
- **Quote**: "Claude then writes an orchestration program, which launches agents, collects results, and manages information flow."
- **Our assessment**: Matches the launch post's "writes its own orchestration scripts". Orchestration is code, not conversation, which is what makes phases verifiable.

### Claim 3: Developers can still supply pre-configured specialist subagents
- **Evidence**: Avilla in the talk.
- **Confidence**: anecdotal
- **Quote**: "It’s also possible in the agent config to pass in pre-configured sub-agents,"
- **Our assessment**: Flows and rosters are not mutually exclusive; a hybrid is possible. Details of the config were not shown.

### Claim 4: Fan-out is controlled by evals and lower defaults, not by prompting; ambitious tasks need explicit encouragement to parallelize
- **Evidence**: Stall's answer to whether a simple ticker scan could spawn hundreds of subagents.
- **Confidence**: anecdotal
- **Quote**: "The answer really is evals and lower defaults,"
- **Our assessment**: Honest about the risk: it admits there is no hard guarantee, only tuned defaults. Practitioners should rely on a session budget (Claim 5) rather than trust the default.

### Claim 5: The model does not know its budget at runtime; developers set a session budget
- **Evidence**: Stall's Q&A answer, reported by the author.
- **Confidence**: anecdotal
- **Quote**: He added that informing models of their budgets could make the agents “a little bit anxious,”
- **Our assessment**: The "anxious" remark is a joking rationale (reporter's paraphrase of the no-budget-awareness fact is in the article body). Budget enforcement is therefore external to the agent. Relates to the "context anxiety" theme in blog-anthropic-scaling-managed-agents.md Claim 1.

### Claim 6: Flows cost "much more" than a single agent but are "much more effective at finding all of the details" — unquantified
- **Evidence**: Avilla on the watchlist scanner comparison; no figures.
- **Confidence**: anecdotal
- **Quote**: "much more effective at finding all of the details."
- **Our assessment**: Directionally plausible (coverage bought with tokens) but there are no multipliers or accuracy numbers; the example is a toy scan the author himself calls "far removed from the big, ambitious projects". Treat as unquantified.

### Claim 7: Subagents exchange information only through a shared filesystem; developers cannot direct one subagent to message another via the API
- **Evidence**: Stall's Q&A answer.
- **Confidence**: anecdotal
- **Quote**: "Stall said the agents share a filesystem and can use it to exchange information, but developers cannot directly instruct one workflow subagent to message another through the API."
- **Our assessment**: Note this is the author's paraphrase of the speaker, though the text is verbatim from the article. Coordination via files fits the Unix lineage the speakers invoked. Note a tension with blog-anthropic-managed-agents-dreaming-outcomes.md Claim 7 (lead agent can check back with other agents) which concerns the roster mode, not flows; context-dependent, not filed as a contradiction.

### Claim 8: Subagent behavior is inspectable via a graph in Claude Console showing the payload passed at each transition
- **Evidence**: Avilla's answer.
- **Confidence**: anecdotal
- **Quote**: "You can tell, what did the lead agent actually pass to the sub-agent?"
- **Our assessment**: Observability is by inspecting delegation payloads, which is where most multi-agent failures originate (bad briefs). Useful pattern regardless of vendor.

### Claim 9: "Dreaming" (research preview) can consolidate memory across flow runs to make repeated flows cheaper/better; self-improvement of the flow itself is not built in
- **Evidence**: Avilla's suggestion; documentation definition quoted by author. Speculative in the talk.
- **Confidence**: anecdotal
- **Quote**: “crystallize and basically improve the memory store that is related to those sessions.”
- **Our assessment**: Speculative. Stall said self-modifying scheduled runs "wasn't built in", suggesting hill-climbing plus dreaming as a DIY loop. No evidence of effect on flow cost. The docs definition: a dream “reads an existing memory store alongside past session transcripts, then produces a new, reorganized memory store,”.

### Claim 10: Agent orchestration shifts the human bottleneck to PR review
- **Evidence**: Avilla's opening framing.
- **Confidence**: anecdotal
- **Quote**: "I think a lot of us who are orchestrating and managing lots of agents now might start to feel this feeling of being the bottleneck and being the breaking point"
- **Our assessment**: Common claim; here it is the motivation for flows (move verification inside the orchestration). No data.

### Claim 11: Flows are positioned as a way to apply test-time compute to hard problems
- **Evidence**: Stall's answer on scientific research.
- **Confidence**: anecdotal
- **Quote**: "Flows are basically a way to throw test-time compute at hard problems and get more capability faster out of the models,"
- **Our assessment**: Aspirational vendor framing; no results shown.

## Concrete Artifacts

```
Watchlist scanner example (described, not shown as code; Latent Space article):
  scan phase  -> individual tickers distributed to agents with isolated contexts
  review phase -> findings examined before a report is produced
```

No code, config, or metrics were published in the article.

## Cross-References

- **Corroborates**: blog-anthropic-dynamic-workflows-claude-code.md Claim 2 (Claude writes orchestration scripts) and Claim 8 (substantially more tokens; this talk likewise gives no multiplier).
- **Contradicts**: None found.
- **Extends**: blog-anthropic-dynamic-workflows-claude-code.md (budget/fan-out controls, filesystem-only communication, inspection); blog-anthropic-managed-agents-dreaming-outcomes.md Claim 1 (dreaming applied to flows); docs-github-copilot-dynamic-workflows-cli-app.md Claim 1 (competing code-defined workflow model, with human checkpoints that this talk does not mention).
- **Novel**: Roster vs. flows framing; "evals and lower defaults" for fan-out; model has no runtime budget awareness; filesystem-only subagent communication.

## Guide Impact

- **Chapter 02**: Where dynamic workflows/Managed Agents orchestration is discussed, add the roster-vs-model-chosen-topology distinction and note that budget is enforced externally (session budget), not by agent self-awareness (cite this note Claims 1, 4, 5), flagged as secondary reporting.
- **Chapter 04**: Note that subagent coordination in flows is filesystem-mediated (Claim 7); dreaming for memory consolidation is a research preview with unproven cost benefit (Claim 9).
- **Chapter 01**: Optional: the PR-approval bottleneck framing (Claim 10).

## Extraction Notes

Read the full article text (about 5 minutes); no sub-pages followed beyond the existing notes. The video was not watched. Several quotes are the reporter's, not the speakers'. The article is a short secondary report, so confidence is anecdotal.
