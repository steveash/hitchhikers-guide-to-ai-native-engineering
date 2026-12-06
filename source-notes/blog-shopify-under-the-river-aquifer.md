---
source_url: https://shopify.engineering/under-the-river
source_type: blog-post
title: "Under the River"
author: Burke Libbey / Javier Moreno (Shopify Engineering; credited co-author: River, the agent)
date_published: 2026-05-28
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: emerging
issue: "#5243"
---

# Under the River

> Shopify describes Aquifer, the platform beneath its Slack-native agent River: durable Postgres-backed append-only sessions, a harness kept outside a disposable sandbox, ephemeral "session cells", and "profile is data" agent bundles serving interactive, automation, and job modes, with 30-day usage figures.

## Source Context

- **Type**: blog-post (first-party engineering blog, Infrastructure category, "10 minute read", ~1,900 words).
- **Author credibility**: Shopify engineers describing their own production system. All figures are self-reported (the post says they come from a `river_sessions` table River writes itself). Marketing-adjacent framing ("Is a River Alive?"); no independent verification, no failure data.
- **Scope**: Covers the 2024 monorepo/Nix bet, River's public-only Slack surface, usage figures, and the Aquifer decomposition (session / harness / sandbox / cells / profiles / modes). Does NOT cover: model choice, orchestrator, harness language details beyond "Go runtime", security policy contents, cost, quality/revert rates, or any overnight/queued PR-run pattern (the only "overnight" is figurative).

## Extracted Claims

### Claim 1: Agent-friendly changes to a codebase are also human-friendly; legibility to agents is debt owed to human engineers
- **Evidence**: Anecdote/authority: list of changes (monorepo, reproducible environments, written-down skills, clean fast CI) that were already on the wishlist.
- **Confidence**: emerging
- **Quote**: "The work to make a codebase legible to an agent is simply the debt you owe to your human engineers."
- **Our assessment**: Plausible and consistent with other corpus sources; but it is an assertion without measurement. Useful framing for justifying environment investment.

### Claim 2: A 2024 bet on a monorepo ("World") and Nix-built reproducible environments was painful but became the substrate for agents
- **Evidence**: Narrative; lists breakages (CI scaled by an order of magnitude, merge queues load-bearing, build cache as a product, test infra rebuilt).
- **Confidence**: anecdotal
- **Quote**: "Code is going to be increasingly written with AI, and our infrastructure needs to be the substrate for that."
- **Our assessment**: Honest about cost; but survivorship narrative and no counterfactual. The quote is Shopify quoting itself from early 2024.

### Claim 3: Local, per-engineer agents have a learning ceiling because their work is private
- **Evidence**: Argument plus a quote from Tobi Lütke ("Learning on the Shop floor") cited in the post.
- **Confidence**: anecdotal
- **Quote**: "Every engineer has their own agent. That agent runs on their laptop, in their terminal, in their editor."
- **Our assessment**: A design motivation, not evidence. Counter-considerations (privacy, noise) are not discussed.

### Claim 4: River works only in public Slack channels; the public transcript corpus is mined to improve skills, prompts and defaults without model retraining
- **Evidence**: Design description; no measurement of the improvement.
- **Confidence**: anecdotal
- **Quote**: "River only works in the open. No direct messages."
- **Our assessment**: Notable team-level pattern (multiplayer by construction). The "gets smarter" claim is unquantified. The post's text: "The agent gets smarter without requiring model retraining."

### Claim 5: Reported adoption: one in eight merged PRs coauthored by River; 59,918 sessions, 5,170 channels, 7,000+ people, 3,536 coauthored PRs merged in 30 days; median session 19 min and 50 tool calls
- **Evidence**: Self-reported metrics from River's own `river_sessions` table. "Coauthored" is not defined (no revert/quality rate, no human-edit share).
- **Confidence**: emerging
- **Quote**: "In a recent 30 day period: 59,918 River sessions happened in 5,170 Slack channels, touching the work of 7,000+ people inside the company"
- **Our assessment**: Credible as scale evidence of a Slack-native agent; weak as productivity evidence. Note 3,536 PRs / 59,918 sessions ≈ 6% of sessions yield a merged coauthored PR. Also: "Now, one in eight merged pull requests across Shopify is coauthored by it."

### Claim 6: Design constraint: the session must survive; cells, sandboxes and machines die but the conversation doesn't
- **Evidence**: Architecture description; sessions are an append-only Postgres event log, "the canonical truth about what's happened so far".
- **Confidence**: emerging
- **Quote**: "Cells die, sandboxes die, machines die. The conversation doesn't."
- **Our assessment**: Matches the session/harness/sandbox split in Anthropic's Managed Agents; Shopify cites that essay as validation of what it was "circling".

### Claim 7: The harness lives outside the sandbox, yielding safety, replaceability and observability
- **Evidence**: Stated rationale per property; no incident data or benchmarks.
- **Confidence**: emerging
- **Quote**: "Safety: the agent loop is not in the same blast radius as rm -rf"
- **Our assessment**: Strong convergent design claim (also Anthropic, Prime Radiant). Other two: "Replaceability: you can swap models, runtimes, even languages on the harness side without disturbing the sandbox" and "Observability: the entire decision stream is on the harness side, visible to one place". The "can't retrofit it" warning is an opinion.

### Claim 8: Session cells are ephemeral processes (Go runtime + harness in one process group) that exit when idle and resume on a possibly different host — "cattle, not pets" at the session level
- **Evidence**: Architecture description; no cost or latency numbers.
- **Confidence**: emerging
- **Quote**: "The work picks up where it left off because the work lives in Postgres, not in memory."
- **Our assessment**: Concrete durable-execution pattern. Unlike Google's parking post, no economics are given. The post deliberately declines to name its orchestrator.

### Claim 9: "A profile is data" — a new agent product is a bundle (system prompt, skills, extensions, sandbox policy, model defaults), built with Nix, not a new platform
- **Evidence**: Examples: River, PR review, "Vanilla" headless "pi" agent.
- **Confidence**: emerging
- **Quote**: "A profile is data: a system prompt, a set of skills, a set of extensions, a sandbox policy, model defaults."
- **Our assessment**: Useful organizational pattern for fleets of agents; compare Ramp's 200+ agents on Inspect and Stripe's Toolshed. Rollout is described as in progress ("rolling out underneath it, profile by profile").

### Claim 10: One substrate serves three modes — interactive, automation (PR review, often no human in loop), job (CI/batch, ephemeral, session log optional)
- **Evidence**: Design claim backed by the authors' experience re-inventing modes.
- **Confidence**: anecdotal
- **Quote**: "every time we tried a different architecture, we found ourselves re-inventing one of these three modes."
- **Our assessment**: Good taxonomy for the guide's delegation material; no data on how often each mode is used.

### Claim 11: Builder takeaways: decouple brain from hands; make agents multiplayer by construction; treat the next agent as a profile
- **Evidence**: Synthesis by authors.
- **Confidence**: emerging
- **Quote**: "If your second agent forces a second platform, you haven't built the substrate yet."
- **Our assessment**: Reasonable heuristics; the "privacy of an agent thread is a disadvantage" stance is contestable for sensitive work.

## Concrete Artifacts

```
Aquifer decomposition (source: "Part III · What's underneath")
Session: Durable identity. Append-only event log. Postgres-backed.
Harness: The agent loop. Reads history, calls the model, emits tool intents. Cheap to recreate, disposable.
Sandbox: Where the code runs. Filesystem, shell, the repo. Disposable.
Session cell: ephemeral process on a host, Go runtime + harness in same process group; exits if idle.
Modes: Interactive (River) / Automation (PR review) / Job (CI, batch)
```

```
Reported 30-day figures (source: "At scale")
59,918 sessions | 5,170 Slack channels | 7,000+ people | 3,536 River-coauthored PRs merged
Median session: 19 minutes; median tool calls: 50
Overall: one in eight merged PRs at Shopify coauthored by River
```

## Cross-References

- **Corroborates**: `blog-anthropic-scaling-managed-agents.md` Claim 2 (session/harness/sandbox virtualization), Claim 3 (coupled design as a "pet"), Claim 5 (stateless harness resumes from event log), Claim 7 (credentials outside the sandbox). Shopify explicitly cites that essay. `blog-primeradiant-external-sandboxes-coding-agents.md` Claim 1 (agent outside the sandbox preferable). `blog-stripe-minions-part-2.md` Claim 4 (devboxes as "cattle, not pets"). `blog-pragmaticengineer-orosz-ramp-inspect.md` Claim 4 (platform hosting 200+ internal agents) parallels the profile-as-data idea; Claim 2 (75% of merged PRs) is a comparable adoption metric.
- **Contradicts**: None filed. Note a tension, not a contradiction: `blog-bvp-shopify-ai-playbook.md` Claim 3 says Shopify does not allow AI to commit code automatically and requires senior human review; this post reports River-coauthored merged PRs without describing the review policy, so the two are not shown to conflict. (Related open issue #2338 concerns Shopify PR autonomy.)
- **Extends**: `blog-google-agents-are-sessions-not-requests-gke-node-pools.md` Claim 3 (suspend sandbox, restore elsewhere) by describing the analogous suspend-and-resume at the session-cell level; `blog-bvp-shopify-ai-playbook.md` with the platform behind Shopify's agents.
- **Novel**: Public-only (no DMs) agent as a learning-corpus strategy; "profile is data" bundles built with Nix; the interactive/automation/job mode taxonomy over one session model; Shopify-reported 1-in-8 PR share.

## Guide Impact

- **Software factories / delegation chapters**: Add Aquifer as a worked example of a durable-session substrate, alongside Stripe Minions and Ramp Inspect, with the three-mode taxonomy; cite adoption figures as self-reported.
- **Guardrails / security chapters**: Cite the harness-outside-sandbox boundary and its three stated benefits as corroboration for existing guidance (with Anthropic and Prime Radiant).
- **Teams chapter**: Add the public-by-default agent pattern (corpus mined into skills/prompts) as an option, flagging the privacy trade-off and lack of measured benefit.
- **Harness chapter**: Add "profile as data" as a pattern for running many agents on one platform.
- Chapter numbers should be checked against the current guide before use.

## Extraction Notes

- Full article read (fetched raw HTML and stripped markup; the summarizing fetch tool refused verbatim output, so quotes were copied from the stripped text). No sub-pages followed; the Tobi Lütke post and Anthropic essay were not re-read for this note.
- The issue body mentioned an overnight/queued PR run; the source does not describe one, and it is not extracted.
- All quantitative claims are Shopify self-reports without methodology beyond the source table.
