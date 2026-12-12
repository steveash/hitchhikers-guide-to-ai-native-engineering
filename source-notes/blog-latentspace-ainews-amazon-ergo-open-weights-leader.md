---
source_url: https://latent.space/p/ainews-amazon-ergo-1-1t-a55b-new-us-open-weights-leader-beating-thinky/
source_type: blog-post
title: "[AINews] Amazon Ergo 1.1T-A55B: new US Open Weights Leader... beating Thinky?"
author: swyx / Latent Space AINews (daily aggregated digest of tweets and social posts)
date_published: 2026-12-01
date_extracted: 2026-12-12
last_checked: 2026-12-12
status: current
confidence_overall: anecdotal
issue: "#5564"
---

# [AINews] Amazon Ergo 1.1T-A55B: new US Open Weights Leader... beating Thinky?

> A daily digest whose model-launch news is out of scope; three tweet-sourced engineering items (team sizing, merge-readiness of agent fixes, an RL harness adapter on Terminal-Bench 2.1) are worth tracking but cannot be cited without the primary sources.

## Source Context

- **Type**: blog-post (Latent Space "AINews" daily digest, bylined "swyx .ai", Dec 1, 2026, 23 min read).
- **Author credibility**: Latent Space is a well-known AI engineering publication. The digest aggregates other people's posts; it does no independent verification, and each item is one or two lines attributed to a handle.
- **Scope**: Mostly model launches and benchmarks (Amazon Ergo, Anthropic lattice-cryptography papers, hardware, inference kernels, science/math). Per the Prospector triage, only three items bear on the guide. The rest was skipped as out of scope.

## Extracted Claims

### Claim 1: Ten teams of ten agents beat 100 independent agents on 10 of 12 long-horizon tasks
- **Evidence**: One-line tweet summary attributed to @omarsar0 under "Systems research". No task list, metric, model, or paper link in the digest.
- **Confidence**: anecdotal
- **Quote**: "Ten teams of ten agents beat 100 independent agents on 10 of 12 long-horizon tasks (@omarsar0)."
- **Our assessment**: Directionally consistent with the guide's multi-agent material (structure beats raw agent count), but the digest gives no way to judge the benchmark. Do not cite until the underlying paper is found. The "10 of 12" figure also says nothing about effect size or cost.

### Claim 2: 57% of passing agent fixes were not merge-ready
- **Evidence**: Reported from the "agent-eval-loop" plugin, via @FeiziSoheil. No sample size, repo set, or merge-ready definition given.
- **Confidence**: anecdotal
- **Quote**: "This plugin found 57% of passing agent fixes were not merge-ready."
- **Our assessment**: Plausible and important: passing tests is a weaker bar than being mergeable. But the rubric is unknown, so the 57% cannot be compared to other numbers.

### Claim 3: Tuning the setup raised Claude Code's merge-ready rate on Vue from 23% to 49%
- **Evidence**: Same tweet-level report; no description of what "tuning" changed (prompts, CLAUDE.md, hooks, tools).
- **Confidence**: anecdotal
- **Quote**: "Tuning the setup raised Claude Code's merge-ready rate on Vue from 23% to 49% (@FeiziSoheil)."
- **Our assessment**: Suggests measuring merge-readiness per repo and iterating on harness config is worthwhile. The size of the gain is unverified and the intervention is undescribed, so it supports only the general idea.

### Claim 4: An RL-trained LoRA adapter for the pi coding agent lifted Terminal-Bench 2.1 pass@3 from 56.2% to 70.8%
- **Evidence**: Publisher results from Hugging Face's harness-hub team (@ben_burtenshaw). Also reported: the adapter matched the base model's one-hour score in 25 minutes, and Qwen3.8-27B rose from 39% to 55% pass@1.
- **Confidence**: emerging (vendor results plus two independent replications, both informal)
- **Quote**: "On Terminal-Bench 2.1 pass@3, the score rose from 56.2% to 70.8% with a one-hour budget."
- **Our assessment**: Training a model against a specific harness is a distinct lever from prompting or tooling, and it is notable that gains are reported on both a base and a second model. Replication caveats below limit confidence.

### Claim 5: Independent replications of the adapter were mixed
- **Evidence**: @pratikg local runs and @anusheel_sf B300 test, both tweets.
- **Confidence**: anecdotal
- **Quote**: "Local runs found working apps rose from 3 to 5 of 8 at lower tokens per app, though decode speed fell (@pratikg)."
- **Our assessment**: An 8-app sample is tiny. The B300 report ("60% fewer output tokens and no degradation on raw API calls") is about efficiency, not task success. Treat as weakly corroborating at best.

### Claim 6: Codex Cloud agents now get a browser and desktop to build, test and reproduce bugs
- **Evidence**: Product update attributed to @OpenAIDevs; usage metrics from @yankatch.
- **Confidence**: anecdotal
- **Quote**: "Agents now get a browser and desktop to build, test and reproduce bugs, plus SSH, OIDC credentials, Tailscale networking, GitLab support and HIPAA eligibility (@OpenAIDevs, updates)."
- **Our assessment**: Peripheral item, outside the triage's three. Notable only as a data point that cloud agents are gaining GUI verification and scoped credentials.

## Concrete Artifacts

```
Figures reported in the digest (all secondhand, tweet-sourced):
- Team sizing (@omarsar0): 10 teams x 10 agents > 100 independent agents on 10/12 long-horizon tasks
- agent-eval-loop (@FeiziSoheil): 57% of passing fixes not merge-ready; Claude Code on Vue 23% -> 49% merge-ready
- Inkling-2-Mini pi adapter (@ben_burtenshaw): Terminal-Bench 2.1 pass@3 56.2% -> 70.8% (1h budget);
  Qwen3.8-27B pass@1 39% -> 55%; release includes Apache 2.0 weights, GGUF builds, recipe,
  and UltraTerminal's 2,597 RL environments
- Replications: 3 -> 5 of 8 working apps (@pratikg); 60% fewer output tokens on B300 (@anusheel_sf)
```

## Cross-References

- **Corroborates**: `blog-anthropic-safely-scaling-multi-agent-teams-fable-5-2.md` (Claim 1) loosely: both treat coordination structure as central to multi-agent results, though that note is about infrastructure at 1,000 agents rather than team-vs-independent comparison. `docs-github-copilot-fusion-terminal-bench-surfaces-nov2026.md` (Claims 1-2) is another harness-level Terminal-Bench result.
- **Contradicts**: None found. No contradiction issue filed.
- **Extends**: `blog-anthropic-human-agent-teams.md` (Claim 1, shift to multiplayer) with a numeric team-structure claim, unverified.
- **Novel**: The 57% not-merge-ready figure and the 23% to 49% merge-ready improvement. A search of `source-notes/` for merge-ready filenames found no note on this metric. The RL-trained harness adapter approach is also new here.

## Guide Impact

- **Multi-agent chapter**: Candidate sidebar that team structure may matter more than agent count, but only after the @omarsar0 underlying paper is located and mined. Do not cite this digest as the evidence.
- **Evals/verification chapter**: Could note that "tests pass" overstates quality and recommend tracking a merge-readiness rate, citing the agent-eval-loop figures as an unverified illustration pending a primary source.
- **Harness chapter**: Mention RL-adapting a model to a specific harness as an emerging alternative to prompt/tool tuning, flagged as vendor-reported with thin replication.

## Extraction Notes

- Read the full page text (about 48K characters, fetched directly). Followed no sub-pages: every item is a one- or two-line summary with only a tweet handle, so there was nothing substantive to follow in this pass.
- Per Prospector triage, skipped the Amazon Ergo release, the lattice-cryptography items, and hardware/inference/science sections.
- Follow-up: find the primary sources for the team-sizing paper and agent-eval-loop and mine those instead.
