---
source_url: https://claude.dev/blog/our-prs-doubled-every-45-days/
source_type: blog-post
title: "Our PRs doubled every 45 days. Here's how code review kept up."
author: Mohamed Hegazy
date_published: 2026-12-08
date_extracted: 2026-12-10
last_checked: 2026-12-10
status: current
confidence_overall: emerging
issue: "#5508"
---

# Our PRs doubled every 45 days. Here's how code review kept up.

> A first-party follow-up to the Claude Code team's October code-review post: outcome-based evals built from incidents and reverts, a simple prompt-described risk classifier that beat a multi-vector decision tree, re-approval only on intent/shape change, a daily "outer loop", and self-reported volume, revert, and latency numbers.

## Source Context

- **Type**: blog-post (first-party, Anthropic claude.dev Engineering blog; 13 min read)
- **Author credibility**: Mohamed Hegazy writes in the first person about the team's own pipeline ("In my experience..."). Primary-source practice, but every metric is internal, vendor-reported, and unbaselined, with no raw data. Attribute numbers as the team's own.
- **Scope**: Covers the PR-volume problem, Claude Approvals (beta), eval construction from outcomes, Code Review tuning, risk classification and the path to zero-human approval, the outer loop, per-team policies, PR Steward (beta), and developer-experience latencies. It does not publish classifier prompts, eval size, or the precision/recall numbers. The land/release flow is deferred to a follow-up post.

## Extracted Claims

### Claim 1: PR volume grew fast enough (about 2x every 45 days) that human-reviews-everything cannot keep up, and neither stamping nor holding the line worked
- **Evidence**: FIG A: merged changes per week grew from 3,099 to 38,876 (Jun 1 to Nov 9 chart axis; headline "more than 12x in 23 weeks"). Two observed anti-patterns: Slack "stamp channels" and weeks-long review backlogs. Cites a Harvard study of 655 firms (not independently checked by us).
- **Confidence**: emerging
- **Quote**: "In my experience, adding an AI reviewer alone is not enough. If a person still has to approve every change, people are still the limit."
- **Our assessment**: Names the two failure modes (rubber-stamping vs backlog) concretely. The volume numbers are Anthropic-specific and agent-heavy; do not generalize the 45-day figure.

### Claim 2: Outcome data (incidents, public issues, reverts, fix-forwards, blocked canaries) is a better eval ground truth than review comments
- **Evidence**: Described method: 12 months of activity, with each incident traced to the causing changes; trending GitHub issues; all reverts; fix-forwards; for the CLI, every failed canary promotion.
- **Confidence**: emerging
- **Quote**: "We originally looked at code review comments. That did not turn out to be useful because code review comments can be subjective."
- **Our assessment**: Strong, reusable design principle: pick ground truth with "a single source of truth". Extends the incidents-as-evals idea in the October note with the concrete list of signal types.

### Claim 3: Code Review tuned on that set caught close to 80% of real incidents in the eval by end of September
- **Evidence**: Self-reported; the eval is the same one it was optimized on, plus "other public data sets" and industry benchmarks. Eval size and false-positive rate not given.
- **Confidence**: anecdotal
- **Quote**: "By the end of September, Code Review was catching close to 80% of the real incidents in our eval."
- **Our assessment**: Tuned-on-the-eval number, so it is an upper-bound-style figure; no held-out recall is stated for the reviewer (held-out is mentioned only for the classifiers, see Claim 5). Do not cite as a general catch rate.

### Claim 4: Reviewer design changes (and clearer coding standards) cut rounds and time to land
- **Evidence**: FIG B charts 95th-percentile review rounds and median hours-to-land weekly (no readable absolute values in the text). Listed reviewer behaviors: skips drafts, comments on the pattern not every instance, prioritizes important issues over nits and pre-existing issues, later rounds focus on new changes without reopening closed findings.
- **Confidence**: emerging
- **Quote**: "And later rounds focus on the new changes, without reopening findings that were already closed."
- **Our assessment**: Corroborates the October note's convergence controls (its Claims 9-10). The "two-way street" point, changing coding standards so Claude gets it right first time, is a useful complement.

### Claim 5: A simple classifier prompt describing the product and its risk areas beat a multi-vector decision tree on precision
- **Evidence**: First attempt used files, general risk analysis, change content and size; "The recall was fine" but it flagged too many safe changes. The replacement describes the system, where risks are, and where cost of fixing is high, then asks the model whether the change needs more human input. Tuned on historic data with a held-out set, and replayed on last year's PRs before production enablement.
- **Confidence**: emerging
- **Quote**: "What worked best, interestingly, was a much simpler solution."
- **Our assessment**: Counter-intuitive and actionable: prose risk description plus LLM judgment over engineered feature trees. No numbers are given, so the size of the precision gain is unknown. Replaying the classifier on a year of history is the real confidence-builder.

### Claim 6: Lower-risk changes land with one human (usually the person who instructed Claude); high-risk areas keep two; billing, user data, security, login, credentials, and compliance paths stay human-gated
- **Evidence**: Description of the two-set split and the inherent-risk list. By early November, 96% of changes landed with "one human or fewer" and about a third with no human review, where policy allows (FIG C; the metric counts a human author plus anyone who approved the final commit).
- **Confidence**: emerging
- **Quote**: "By early November, 96% of our changes across our web and desktop, mobile and CLI repos went in with one human or fewer, and about a third went in with no human review at all, where policy allows."
- **Our assessment**: Note that "one human" is typically the author, so 96% is a weaker claim than "96% independently reviewed". Compare the October note's tiering (its Claim 7: low risk none, medium one, high two); this post reports the realized shares.

### Claim 7: Risky areas that resist automation are a design smell; the CLI startup path was restructured to isolate risk
- **Evidence**: Worked example: a crash on startup, before auto-update, is costly to recover from, and loading most components in the startup path made other code risky. Fix: shrink the startup path to the minimum and handle exceptions normally afterwards.
- **Confidence**: anecdotal
- **Quote**: "Why is this change riskier than we thought? Usually it meant that our design needed to be revisited."
- **Our assessment**: Novel and valuable: using approval-policy friction as a signal to re-architect for a smaller blast radius, rather than just adding review.

### Claim 8: Re-approval should trigger only when PR intent or shape changes, not on every push
- **Evidence**: Described behavior of Claude Approvals: approve, leave a comment, and the PR lands if follow-up changes stay within the comments without adding risk or scope. No measured effect given beyond "improved the quality of life of our engineers significantly".
- **Confidence**: anecdotal
- **Quote**: "Claude Approvals can detect whether the intent or the shape of the PR has changed enough to require a reapproval, rather than blindly asking for one after every push."
- **Our assessment**: Addresses a real friction (stale-approval dismissal). The detection mechanism is not described, so it is hard to assess false-negative risk. Note tension with the October note's "approvals bind to a specific commit" (its Claim 8): this relaxes that for in-scope changes.

### Claim 9: Technical policy is not enough; trust took time, and engineers kept self-blocking on reviews even after zero-human approval was enabled
- **Evidence**: Observation after enabling zero-human approvals. The outer loop is credited as the trust builder.
- **Confidence**: anecdotal
- **Quote**: "What we learned is that the tools to enable the policy were only part of the puzzle."
- **Our assessment**: Useful adoption caveat for any team rolling out tiered approval: expect a cultural lag.

### Claim 10: A daily outer loop (outcomes, eval baselines, classifier updates) is what keeps quality invariant while volume grows
- **Evidence**: FIG D. Reported results: reverts per 1,000 merged changes 4.9 (Jun, 13,362 merged), 3.6 (Jul), 2.5 (Aug), 1.6 (Sep, 58,235), 1.6 (Oct, 100,788); fix-forwards not counted as reverts. API availability reportedly rose from 99.76% to 99.988% (chat) and 99.82% to 99.985% (Claude Code) over three months.
- **Confidence**: emerging
- **Quote**: "We have established eval baselines that tell us when there is a problem. When there is, we go look at the problem and update our classifiers."
- **Our assessment**: The monthly table is concrete and the best evidence in the post, but it is observational, with no control; the author themself says the availability gains came from "A lot of work from a lot of teams". Revert rate excluding fix-forwards could undercount regressions. Partially answers the October note's admission (its Claim 14) that circuit breakers were missing: this is a daily monitor, not an automatic tightening.

### Claim 11: Cross-cutting, single-policy risk classification fails; use a default policy with team/folder overrides and nested policy files
- **Evidence**: Experience moving from one policy for web/desktop/mobile/CLI to a default plus per-project overrides. Custom classifier types seen: risk, architecture, decisions, break glass (relax rules during incident response). Security team uses it to fast-track vulnerability fixes.
- **Confidence**: emerging
- **Quote**: "Then we discovered that cross-cutting risk classification does not work, especially when the product is different, e.g. a CLI or a desktop app, an API or a backend service."
- **Our assessment**: Good guidance for federated policy. The "break glass" classifier is an interesting but unevidenced pattern.

### Claim 12: A separate agent (PR Steward) handles post-approval toil (conflicts, failing tests, broken main) and deliberately cannot approve or merge
- **Evidence**: Tool description (beta). When main breaks, it waits for the fix and then updates the other branches rather than each branch fixing it.
- **Confidence**: anecdotal
- **Quote**: "It is designed not to approve or merge anything itself."
- **Our assessment**: Clean separation of duties: automation that prepares a PR vs the authority that approves. No metrics.

### Claim 13: Median latency for claude.ai web fell as these changes shipped, but Approvals is only one contributor
- **Evidence**: Table: waiting for approval 5h to 2h; landing to production 11h to 4h; first push to production 21h to 8h (about three months ago vs early November).
- **Confidence**: anecdotal
- **Quote**: "Approvals is one part of that. Continuous deployment and faster, more reliable review are in there too."
- **Our assessment**: Honest attribution caveat. Single product, medians only.

## Concrete Artifacts

```
Metrics reported by the author (FIG A, E and text; all self-reported):
Merged changes/week: 3,099 -> 38,876 (Jun 1 to Nov 9 axis); ">12x in 23 weeks"
Reverts per 1,000 merged changes (fix-forwards excluded):
  Jun 4.9 (13,362 merged) | Jul 3.6 (13,098) | Aug 2.5 (30,527)
  Sep 1.6 (58,235)        | Oct 1.6 (100,788)
Early Nov: 96% of changes with one human or fewer; ~1/3 with no human review
claude.ai web median: approval wait 5h->2h; landing->prod 11h->4h; first push->prod 21h->8h
```

```
Outcome-based eval dataset sources (author's list, last 12 months):
Incidents | Public issues (trending / multi-user reactions) | Reverts |
Fix-forwards | App-specific signals (CLI: failed canary-to-stable promotions)
```

```
Outer loop (FIG D, paraphrased from labels):
Inner loop, every change: change -> signals and policy (code review, security scan, risk classifiers) -> lands with two humans, one, or none
Outer loop, every day: look at outcomes -> check baselines (run evals) -> update classifiers
```

## Cross-References

- **Corroborates**: `blog-claude-dev-claude-code-team-code-review.md` Claim 7 (classifier-set tiers) and Claim 11 (incidents become evals): this post adds the data-source list and realized shares. Its Claims 9-10 (convergence controls) match the "later rounds focus on new changes" behavior here. `docs-claude-code-code-review.md` Claim 4 (risk-tiered approval as stated use) and Claim 3 (`.claude/approvals.yml`) describe the product surface of Claude Approvals.
- **Contradicts**: None filed. Mild tension (a conditioning difference, not a contradiction): re-approval only on intent/shape change (Claim 8 here) vs "approvals bind to a specific commit" in `blog-claude-dev-claude-code-team-code-review.md` Claim 8.
- **Extends**: `blog-claude-dev-claude-code-team-code-review.md` Claim 14, whose stated lack of circuit breakers is partly answered by the daily outer loop; `blog-claude-dev-claude-code-team-thinks-about-verification.md` (same team, verification framing).
- **Novel**: Simple-prompt classifier beating a multi-vector decision tree; replaying classifiers on a year of historic PRs with held-out data; using approval friction to drive re-architecture (startup path); per-team/nested policies with a break-glass classifier; realized volume, revert, and latency figures; the self-blocking trust lag.

## Guide Impact

- **verification.md / guardrails.md**: Add the outcome-based ground-truth pattern (incidents, reverts, fix-forwards, blocked canaries) and the daily outer-loop monitor, attributed as Anthropic's self-reported results; pair with the October note's admission that automatic tightening is missing.
- **evals.md**: Add the "outcomes over review comments" argument and the caveat that the ~80% catch rate is measured on the set the reviewer was tuned on.
- **delegation.md**: Cite the tiering outcome (lower risk: one human, usually the instructing author; high risk: two; fixed human-gated domains such as billing, security, credentials, compliance) and the re-approval-on-intent/shape-change rule. Flag that "one human" often means the author.
- **economics.md**: Use throughput figures only with a self-reported, unbaselined label.

## Extraction Notes

- Read the full article text (retrieved raw HTML and stripped to text; quotes copied from that text). Charts (FIG A-E) contribute only their captions and labeled data points; FIG B values are not readable as text.
- The post cites a Harvard study of 655 firms; not followed or verified. The related posts listed on the page were not read, apart from existing notes in the corpus.
- Cross-referenced claim numbers were verified against the existing note files.
