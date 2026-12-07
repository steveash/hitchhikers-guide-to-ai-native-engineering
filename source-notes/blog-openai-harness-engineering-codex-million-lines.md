---
source_url: https://openai.com/index/harness-engineering/
source_type: blog-post
title: "Harness engineering: leveraging Codex in an agent-first world"
author: Ryan Lopopolo (OpenAI, Member of the Technical Staff)
date_published: 2026-02-11
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: emerging
issue: "#5215"
---

# Harness engineering: leveraging Codex in an agent-first world

> OpenAI's primary-source account of a five-month, zero-hand-written-code product build with Codex (~1M lines, ~1,500 merged PRs, 3 then 7 engineers), including the repository-as-system-of-record, mechanical architecture enforcement, agent-to-agent review, and "garbage collection" patterns. It is a vendor self-report with no independent measurement.

## Source Context

- **Type**: blog-post (first-party OpenAI engineering post; the page header gives the author as Ryan Lopopolo and the date as February 11, 2026)
- **Author credibility**: A member of the OpenAI team that built and ran the experiment; first-hand but with obvious vendor interest in showcasing Codex. All figures are team estimates ("We estimate..."), not audited.
- **Scope**: Covers the team's process, repo layout, context management, architectural constraints, merge philosophy, autonomy level, and entropy management. Does NOT give: the product's identity, defect/incident rates, token or dollar cost, the human-review sampling rate, or any comparison against a hand-coded baseline other than the 1/10th estimate. The post itself warns the autonomy level "should not be assumed to generalize without similar investment".

## Extracted Claims

### Claim 1: A product was built over five months with zero manually written code, at roughly 1M lines and ~1,500 merged PRs
- **Evidence**: Team self-report. Repo started late August 2025 from an empty repository; scaffold and the initial AGENTS.md were themselves Codex-generated (GPT-5 via Codex CLI). Product has internal daily users and external alpha testers.
- **Confidence**: emerging (first-party, unverified; the lines figure is "on the order of")
- **Quote**: "Over that period, roughly 1,500 pull requests have been opened and merged with a small team of just three engineers driving Codex."
- **Our assessment**: The most concrete public software-factory data point from a frontier lab, but it measures volume, not quality. Note the post says it is an "internal beta", not a production system at scale. Lines of code and PR counts are weak productivity proxies.

### Claim 2: Throughput was 3.5 PRs per engineer per day and increased as the team grew from three to seven engineers
- **Evidence**: Stated arithmetic from the PR count and team size; no per-PR size or complexity distribution given.
- **Confidence**: anecdotal
- **Quote**: "This translates to an average throughput of 3.5 PRs per engineer per day"
- **Our assessment**: The "throughput increased with team growth" claim is interesting because it contradicts the usual coordination-overhead expectation, but PRs here are "short-lived" and gated minimally (Claim 8), so PR count inflates relative to conventional PRs. Do not compare directly with human PR rates.

### Claim 3: The authors estimate the build took about one-tenth of the time hand-coding would have
- **Evidence**: Team estimate, no method disclosed.
- **Confidence**: anecdotal
- **Quote**: "We estimate that we built this in about 1/10th the time it would have taken to write the code by hand."
- **Our assessment**: Counterfactual estimate by the people with a stake in the result. Cite as vendor-reported, never as measured.

### Claim 4: The engineer's job shifts to "depth-first" environment building: decompose goals into building blocks, have the agent build them, and treat failure as a missing capability, never "try harder"
- **Evidence**: Process description; early progress was slower than expected because "the environment was underspecified".
- **Confidence**: emerging
- **Quote**: "In practice, this meant working depth-first: breaking down larger goals into smaller building blocks (design, code, review, test, etc), prompting the agent to construct those blocks, and using them to unlock more complex tasks."
- **Our assessment**: Matches the harness-engineering framing elsewhere in the corpus; the useful diagnostic question is quoted in the source: "what capability is missing, and how do we make it both legible and enforceable for the agent?"

### Claim 5: Review is mostly agent-to-agent; humans may review PRs but are not required to
- **Evidence**: Described loop: Codex reviews its own changes locally, requests further agent reviews locally and in the cloud, answers feedback, and iterates until all agent reviewers are satisfied (called a "Ralph Wiggum Loop"). Agents "often squash and merge their own pull requests."
- **Confidence**: emerging
- **Quote**: "Humans may review pull requests, but aren’t required to. Over time, we’ve pushed almost all review effort towards being handled agent-to-agent."
- **Our assessment**: Key claim for the chapter's review discussion. What the page leaves unstated: what fraction of PRs got human eyes, what reviewer-agent configuration was used, and escape/defect rates. The paragraph on autonomy says the agent escalates "to a human only when judgment is required", but gives no criteria. Compare with the risk-tiered scheme in the Pragmatic Engineer note, which is more explicit about when humans are mandatory.

### Claim 6: A single large AGENTS.md failed; a ~100-line AGENTS.md as table of contents into a structured docs/ directory enables progressive disclosure
- **Evidence**: Four stated failure modes of the monolithic file (crowds out context; too much guidance becomes non-guidance; rots instantly; hard to verify mechanically). Repo layout shown (ARCHITECTURE.md, docs/design-docs, exec-plans, product-specs, references, QUALITY_SCORE.md, etc.). Linters and CI jobs validate freshness and cross-links; a "doc-gardening" agent opens fix-up PRs.
- **Confidence**: emerging
- **Quote**: "So instead of treating AGENTS.md as the encyclopedia, we treat it as the table of contents."
- **Our assessment**: Consistent with the Gloaguen finding that bloated/LLM-generated context files hurt, and with HumanLayer's short-file advice. Anecdotal for OpenAI's repo; no ablation shown.

### Claim 7: Anything not in the repository is invisible to the agent, so team knowledge (Slack, docs, heads) must be pushed into versioned repo artifacts
- **Evidence**: Argument by analogy to a new hire joining three months later; reinforced by preferring in-repo, "boring" dependencies and sometimes reimplementing small libraries (a map-with-concurrency helper in place of a p-limit-style package, with 100% test coverage).
- **Confidence**: emerging
- **Quote**: "From the agent’s point of view, anything it can’t access in-context while running effectively doesn’t exist."
- **Our assessment**: Strong, practical principle. The reimplement-instead-of-depend advice is a notable tradeoff (more owned code) that the post justifies only for this agent-generated context.

### Claim 8: Architecture is enforced mechanically (fixed layers, custom linters with remediation-bearing error messages, structural tests), and merge gates are minimal because corrections are cheap and waiting is expensive
- **Evidence**: Layer rule Types → Config → Repo → Service → Runtime → UI with cross-cutting concerns through a single "Providers" interface; "taste invariants" (structured logging, naming, file size limits). Test flakes often handled by follow-up runs.
- **Confidence**: emerging
- **Quote**: "Because the lints are custom, we write the error messages to inject remediation instructions into agent context."
- **Quote (merge philosophy)**: "The repository operates with minimal blocking merge gates."
- **Our assessment**: The remediation-message-in-lint technique is a concrete, reusable harness pattern. The minimal-gates stance is explicitly conditioned by the authors ("This would be irresponsible in a low-throughput environment"), so it should not be generalized to production-critical systems.

### Claim 9: Making the app and its telemetry legible to the agent (per-worktree app instances, Chrome DevTools Protocol, ephemeral per-worktree observability stack) lets agents reproduce bugs, validate fixes, and work for hours unattended
- **Evidence**: Specific tooling described: LogQL/PromQL queries; prompts like "ensure service startup completes in under 800ms"; single runs of "upwards of six hours". The post says human QA capacity became the bottleneck as code throughput rose.
- **Confidence**: emerging
- **Quote**: "We regularly see single Codex runs work on a single task for upwards of six hours (often while the humans are sleeping)."
- **Our assessment**: Concrete verification-infrastructure recipe; aligns with the verification-as-bottleneck argument in the Addy Osmani note.

### Claim 10: Full autonomy causes entropy (agents replicate existing, even suboptimal, patterns), addressed by encoded "golden principles" and recurring background cleanup agents
- **Evidence**: Humans previously spent every Friday (20% of the week) cleaning "AI slop", which "didn’t scale". Replacement: background Codex tasks scan for deviations, update quality grades, and open targeted refactoring PRs, most reviewable in under a minute and automerged.
- **Confidence**: emerging
- **Quote**: "Codex replicates patterns that already exist in the repository—even uneven or suboptimal ones."
- **Our assessment**: Valuable failure-mode evidence (a real cost reported by a pro-agent source). Describes the "garbage collection" analogy for tech debt. No numbers on how much drift remains.

### Claim 11: The end-to-end autonomous feature loop exists but is repo-specific and the authors do not claim it generalizes
- **Evidence**: Listed single-prompt capability: reproduce bug, record video, fix, validate, record second video, open PR, handle feedback, remediate build failures, escalate, merge.
- **Confidence**: anecdotal
- **Quote**: "This behavior depends heavily on the specific structure and tooling of this repository and should not be assumed to generalize without similar investment—at least, not yet."
- **Our assessment**: Important self-caveat that secondary coverage tends to drop. Preserve it wherever the guide cites this post.

### Claim 12: Long-term architectural coherence of a fully agent-generated system is an open question
- **Evidence**: Authors' own "What we're still learning" section; success claimed only "up through internal launch and adoption at OpenAI".
- **Confidence**: settled (as an acknowledgement of uncertainty)
- **Quote**: "What we don’t yet know is how architectural coherence evolves over years in a fully agent-generated system."
- **Our assessment**: The time horizon is five months. Evidence about maintainability over years does not yet exist, which is the same gap Osmani's comprehension-debt argument targets.

## Concrete Artifacts

```
Repository knowledge layout (OpenAI, "Harness engineering", section "We made repository knowledge the system of record"):
AGENTS.md
ARCHITECTURE.md
docs/
├── design-docs/ (index.md, core-beliefs.md, ...)
├── exec-plans/ (active/, completed/, tech-debt-tracker.md)
├── generated/db-schema.md
├── product-specs/ (index.md, new-user-onboarding.md, ...)
├── references/ (design-system-reference-llms.txt, nixpacks-llms.txt, uv-llms.txt, ...)
├── DESIGN.md, FRONTEND.md, PLANS.md, PRODUCT_SENSE.md,
└── QUALITY_SCORE.md, RELIABILITY.md, SECURITY.md
```

```
Layered dependency rule (same source, "Enforcing architecture and taste"):
Types -> Config -> Repo -> Service -> Runtime -> UI
Cross-cutting (auth, connectors, telemetry, feature flags) enter only via a single interface: Providers.
```

Metrics reported by the page: first commit late August 2025; ~5 months; "on the order of a million lines"; ~1,500 PRs opened and merged; 3 engineers growing to 7; 3.5 PRs/engineer/day; ~1/10th of hand-coding time (estimate); AGENTS.md roughly 100 lines; weekly human cleanup previously 20% of the week; single runs over six hours.

## Cross-References

- **Corroborates**: `blog-pragmaticengineer-orosz-openai-software-factory.md` Claim 11 and Claim 12 (agent-driven review, risk-tiered review) are consistent with this post's agent-to-agent review (Claim 5 here) and minimal merge gates (Claim 8 here); this is the primary-source counterpart to that secondary account. `blog-humanlayer-skill-issue-harness-engineering.md` Claim 2/3 (short AGENTS.md/CLAUDE.md) and `paper-gloaguen-agentsmd-effectiveness.md` Claim 1/Claim 2 (generated context files hurt, human-written help) are consistent with Claim 6 here, though note OpenAI's initial AGENTS.md was itself Codex-written.
- **Contradicts**: None filed. Tension to note but not a filed contradiction: this post's minimal human review and "dark-ish" posture versus `blog-addyosmani-software-factories-light-dark.md` Claim 3/Claim 4 (comprehension debt; harness engineering alone insufficient beyond small changes). The post's five-month, internal-beta scope is a conditioning variable rather than a direct opposing claim.
- **Extends**: `blog-addyosmani-software-factories-light-dark.md` Claim 1 (loop/harness/factory) and Claim 5 (back pressure/verification) with a concrete implementation: ephemeral per-worktree observability and mechanical linters as the verification layer.
- **Novel**: Lint error messages written as remediation instructions for agents; AGENTS.md as ~100-line table of contents plus doc-gardening agent; "golden principles" garbage-collection loop replacing a 20%-of-week manual cleanup; explicit rule against hand-written code as a forcing function; throughput-increase-with-team-growth report.

## Guide Impact

- **Chapter software-factories (`guide/software-factories.md`)**: Add this as the primary-source case study (currently relies on secondary coverage), labeled vendor self-report, with the figures above and the Claim 11/12 caveats retained.
- **Chapter harness (`guide/harness.md`)**: Add (a) remediation-message custom lints as a harness technique, (b) AGENTS.md-as-table-of-contents with mechanical freshness checks, (c) entropy/garbage-collection agents as the counter to pattern replication.
- **Review/merge guidance**: Cite the "minimal blocking merge gates" stance only together with the authors' own "irresponsible in a low-throughput environment" condition.

## Extraction Notes

- Fetched the full page HTML directly and read the whole text; all quotes were checked character-for-character against the extracted page text. The page has no sub-pages followed (links go to OpenAI/external references such as the Ralph Wiggum Loop and architecture/execution plan pages, not read).
- The issue's figures (1M lines, 1,500 PRs) were confirmed; the issue's "review mostly agent-to-agent" is accurate to the page. The "three engineers" figure refers to the period of the 1,500 PRs; the team had grown to seven by writing.
- No contradiction issue filed.
