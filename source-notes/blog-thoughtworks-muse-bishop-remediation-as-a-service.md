---
source_url: https://www.thoughtworks.com/insights/blog/security/remediation-as-a-service-turning-security-findings-changes-teams-can-ship
source_type: blog-post
title: "Remediation as a service: turning security findings into changes teams can ship"
author: Bob Muse and Gary Bishop (Thoughtworks)
date_published: 2026-12-20
date_extracted: 2026-12-21
last_checked: 2026-12-21
status: current
confidence_overall: anecdotal
issue: "#5805"
---

# Remediation as a service: turning security findings into changes teams can ship

> Thoughtworks describes a shared-engineering operating model that converts scanner findings into tested pull requests (via recipes, AI-assisted changes, or engineer-led fixes) while leaving the merge decision with the owning team, plus four metrics for judging it.

## Source Context

- **Type**: blog-post (Thoughtworks Insights, Security / Managed services; auto-discovered via the `thoughtworks` trusted feed).
- **Author credibility**: Thoughtworks consultants writing about a program they "designed". It is vendor content that ends with a "Contact us" call to action. No client names, numbers, or case study are given.
- **Scope**: Operating model for the finding-to-merge pipeline: prioritization, method selection, PR contents, feedback loop, metrics, and a starting plan. It does NOT cover: any quantitative results, specific tools or models, code or recipe examples, or how AI-assisted changes are validated beyond running checks.

## Extracted Claims

### Claim 1: With cheaper AI-assisted scanning, the bottleneck moves twice, from finding to fixing and then from fixing to merging, and most programs only plan for the first move
- **Evidence**: Assertion by the authors; no data.
- **Confidence**: anecdotal
- **Quote**: "In practice, the bottleneck moves twice: first from finding to fixing, then from fixing to merging. Most programs plan for the first move and get caught by the second."
- **Our assessment**: Plausible and consistent with other remediation sources, which stress review and coordination limits. It is a framing, not a measured result.

### Claim 2: Remediation as a service is a shared engineering capability that turns known issues into tested changes, and its scope includes routine maintenance as well as vulnerabilities
- **Evidence**: Definition from the authors.
- **Confidence**: anecdotal
- **Quote**: "It’s a shared engineering capability that turns known issues in existing software into tested changes for application teams to review."
- **Our assessment**: Useful scope definition. Treating runtime upgrades and image replacement as the same pipeline as CVEs is a broader framing than the scanner-centric notes in the corpus.

### Claim 3: The service is tool-agnostic and picks a fix method per issue: deterministic recipe, AI-assisted change, or engineer-led fix
- **Evidence**: Design principle; the dependency-upgrade walkthrough illustrates all three (recipe where predictable, model-assisted where adaptation is needed, individual handling for unusual repositories).
- **Confidence**: anecdotal
- **Quote**: "Each issue gets the most reliable method for it, whether that’s a deterministic recipe, an AI-assisted change or an engineer-led fix."
- **Our assessment**: Strong, practical point: AI is one option among several, and deterministic recipes are preferred where the change is predictable. Fits a "use the most reliable tool" stance rather than agents everywhere.

### Claim 4: Prioritize by severity weighed against application importance and exposure, and build a reusable fix only when enough applications or enough risk justify it
- **Evidence**: Described process; no thresholds given.
- **Confidence**: anecdotal
- **Quote**: "A reusable fix is only worth building when an issue affects enough applications or carries enough risk; the rest go to the owning team with guidance."
- **Our assessment**: A sensible economic rule for when to invest in automation. The "enough" threshold is left undefined.

### Claim 5: Repository eligibility is assessed from dependency chains, build setups and available tests before applying a fix
- **Evidence**: Described process.
- **Confidence**: anecdotal
- **Quote**: "It checks which repositories can take the upgrade by looking at their dependency chains, build setups and available tests."
- **Our assessment**: Test availability as a gating input ties remediation to verification maturity. Credible, and unquantified.

### Claim 6: The service's output ends at a tested PR that states what changed, why, how it was tested and how to roll back, and the owning team keeps the merge decision
- **Evidence**: Design rule, with a stated rationale about integration breakage and code drift.
- **Confidence**: anecdotal
- **Quote**: "Its job ends at a tested pull request, and the owning team decides whether to merge."
- **Our assessment**: A clear human-in-the-loop boundary. The rationale quoted below is concrete and worth citing: "a change that passes tests in isolation can still break an integration, and the code can move on between preparing a fix and merging it."

### Claim 7: PR quality drives merge throughput
- **Evidence**: Assertion.
- **Confidence**: anecdotal
- **Quote**: "Pull requests that make the reviewer’s job easy get merged; the rest wait."
- **Our assessment**: Intuitive and matches the reviewer-attention concern in the Sourcegraph note. No data.

### Claim 8: A feedback loop updates the recipe when a team hits a problem, so later teams benefit
- **Evidence**: Described process.
- **Confidence**: anecdotal
- **Quote**: "If a team finds a problem, the service helps diagnose it and updates the recipe, so the next team benefits from what it learned."
- **Our assessment**: Recipes as accumulating, version-controlled organizational knowledge is the most transferable idea here.

### Claim 9: Reporting should separate the service's own delays from waits on application or platform teams, and stalled stages diagnose the service
- **Evidence**: Design guidance, with an example: changes that pass first checks but stall in integration testing signal missing context or weak validation.
- **Confidence**: anecdotal
- **Quote**: "Reporting should separate the service’s own delays from those waiting on application or platform teams, so one team’s backlog doesn’t read as the service falling behind."
- **Our assessment**: Good measurement hygiene; attribution of wait time is often missing from remediation dashboards.

### Claim 10: Four suggested metrics, and risk drops only when changes are live and verified
- **Evidence**: Proposed metrics; no benchmarks.
- **Confidence**: anecdotal
- **Quote**: "A batch of pull requests may represent hours of engineering time saved, but risk drops only when the changes go live and the team verifies the issue is resolved."
- **Our assessment**: The four metrics are: how long priority issues stay open, how many proposed fixes need rework, how long fixes wait between PR and merge, and how many reach production. Outcome-oriented, and it deliberately rejects PR count and onboarding headcount as success measures ("by repositories covered and changes merged, not by the number of people onboarded").

### Claim 11: Start with one recurring high-priority issue on a small, varied set of repositories, with owner agreement and a pre-agreed scale-up criterion
- **Evidence**: Recommended rollout.
- **Confidence**: anecdotal
- **Quote**: "Get owners’ agreement before running against their repositories, and agree up front what result would justify scaling."
- **Our assessment**: Standard pilot advice, but the pre-agreed scaling criterion and the diverse-repo sample are useful specifics.

## Concrete Artifacts

No code, configs, or transcripts. The only concrete structure is the PR contents list and the metric list.

```
PR contents (Muse & Bishop): what changed / why / how it was tested / how to roll it back
Metrics (Muse & Bishop):
  1. How long priority issues stay open
  2. How many proposed fixes need rework
  3. How long fixes wait between pull request and merge
  4. How many reach production
```

## Cross-References

- **Corroborates**: `blog-sourcegraph-tanner-vulnerability-remediation-scale.md` Claim 8 (ticket-per-team, PR-per-repo remediation does not scale) and Claim 12 (coordinated cross-repo PR remediation with centralized status tracking). `blog-cognition-devin-security-vulnerability-remediation-program.md` Claim 8 (security teams drive remediation without pulling product engineers off the roadmap) and Claim 4 (scanner findings shipped as validated PRs).
- **Contradicts**: None found. Cognition's vendor-run, agent-first program differs in emphasis from this note's method-agnostic design where agents are one option, but that is a difference in framing, not an opposed claim.
- **Extends**: Both notes above with a vendor-neutral operating model: the prioritization-to-method rule, the PR contract with the application team keeping the merge decision, wait-time attribution, and the four metrics.
- **Novel**: Deterministic recipe vs AI-assisted vs engineer-led as a per-issue routing decision; the recipe feedback loop; separating service delay from owner-team delay in reporting; routine maintenance (runtime and image upgrades) in the same pipeline.

## Guide Impact

- **Chapter security** (`guide/security.md`): Add an operating-model subsection on remediation at scale. Cover routing by severity times exposure, building a reusable recipe only when enough repositories are affected, and choosing among recipe, AI-assisted, and engineer-led fixes. Cite alongside the Sourcegraph and Cognition notes, flagged as conceptual and without data.
- **Chapter verification** (`guide/verification.md`) and **software-factories** (`guide/software-factories.md`): Cite the "output ends at a tested PR; owning team merges" boundary and the PR contract (what/why/tested/rollback) as an example of a human merge gate on automated changes.
- **Metrics**: Where the guide discusses measuring remediation or agent throughput, cite the four metrics and the rule to count merged and live changes, not PRs opened.

## Extraction Notes

- Read the full article text by fetching the raw HTML; the page is a single short blog post with no sub-pages. Quotes were copied from that text. The first fetch tool returned only a paraphrase, so it was not used for quotes.
- The article is fully conceptual: no data, code, client names, or results. Confidence is therefore `anecdotal`.
- The page lists related Thoughtworks Mythos security posts; not followed because they were outside this issue's scope.
