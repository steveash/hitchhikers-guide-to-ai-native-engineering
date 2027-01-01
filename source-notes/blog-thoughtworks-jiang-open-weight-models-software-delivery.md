---
source_url: https://www.thoughtworks.com/insights/articles/open_weight_AI_models_in_software_delivery
source_type: blog-post
title: "Open-weight AI models in software delivery"
author: Yixiong Jiang (Thoughtworks)
date_published: 2026-12-31
date_extracted: 2027-01-01
last_checked: 2027-01-01
status: current
confidence_overall: emerging
issue: "#5970"
---

# Open-weight AI models in software delivery

> A Thoughtworks field report combining a live benchmark tracker, five short pilots and one full enterprise sprint run 100% on open-weight models (Kimi, DeepSeek), arguing that model choice decays within weeks and that teams should build switchable workflows and measure cost per merged PR rather than per-token price.

## Source Context

- **Type**: blog-post (Thoughtworks Insights article, "Technology strategy" / "AI and ML"; subtitle "What benchmarks and delivery experience tell us"; auto-discovered via the trusted `thoughtworks` feed)
- **Author credibility**: Yixiong Jiang, Thoughtworks. Vendor/consultancy-authored, drawing on Thoughtworks' own benchmark tracker and "six engagements". All pilot and sprint numbers are self-reported, unreplicated, and small-sample; the article ends with an architecture recommendation that promotes Thoughtworks' own Agent/works platform.
- **Scope**: Benchmark decay (Aug–Dec 2026), cost per standardized task, five pilots (Aug–Oct 2026), one two-week field sprint (Nov 2026), five routing patterns, and a four-step getting-started plan. Does not publish raw data, harness configs, or the benchmark pipeline itself. The claim that Technology Radar Vol. 35 placed open-weight models in Trial was NOT verified against the Radar.

## Extracted Claims

### Claim 1: Point-in-time model evaluations go stale within weeks; leaders and benchmarks both churn
- **Evidence**: Thoughtworks' watchlist snapshots of Oct 27 vs Dec 25, 2026: 10 of 13 tracked models turned over; active benchmarks went 18 to 23 with four retired; monthly top model flipped Aug→Sep→Oct (Opus 5 0.75, GPT-6 Astra 0.68, Gemini 4 Argon 0.73).
- **Confidence**: emerging (first-party tracker, not independently auditable from the article)
- **Quote**: "Between late October and late December 2026, 10 of the 13 frontier models on our delivery benchmark watchlist were superseded or dropped, and four major industry benchmarks retired."
- **Our assessment**: Plausible and consistent with the fast release cadence elsewhere in the corpus. The practical upshot (don't hardcode a model choice into process) is well supported; the specific percentile numbers are relative standings on their own scale and shouldn't be cited as absolute.

### Claim 2: Open-weight models can be several times cheaper per standardized task but trail proprietary leaders by 12–22 points on coding boards
- **Evidence**: Artificial Analysis suite cost per task: DeepSeek V4.1 Flash 1214 at USD 1.17 vs Sonnet 5.6 USD 7.96 (6.8x), Opus 5.6 USD 11.54 (9.9x), Fable 5.2 USD 32.67 (27.9x). Coding gaps: Terminal-Bench 4.1 56.97% vs 69.39%/70.30%; LiveBench Coding 70.63 vs 92.70/93.00; FrontierCode-AA 2.0 28.4% vs 48.9%/50.9%.
- **Confidence**: emerging
- **Quote**: "DeepSeek trailed Sonnet 5.6 and Opus 5.6 by 12 to 22 points on coding boards"
- **Our assessment**: The price ratio comes from third-party AA data and is credible as a snapshot. Note the same paragraph shows DeepSeek beating GPT-6.2 Sol and Kimi K3.1 Pro on SWE Atlas (62.12 vs 60.48 and 61.11), so the gap is not uniform. The issue's "12 to 22 points" holds for the three named boards only.

### Claim 3: Mid-tier proprietary models are also cost-competitive, so "open vs closed" is the wrong axis for cost
- **Evidence**: GPT-6.2 Sol ranked third overall at USD 1.14 per standardized task (12.1 min); Gemini Helium fourth at USD 3.80 (11.9 min).
- **Confidence**: emerging
- **Quote**: "Mid-tier proprietary models are also becoming cost-competitive"
- **Our assessment**: Useful counterweight to an open-weight-as-cost-saver narrative; the article itself says non-price factors (control, sovereignty, vendor dependency) are the real open-weight differentiator.

### Claim 4: Per-token price does not predict per-story cost: Kimi K3 matched velocity but cost ~5.6x more per story point than K2.7 because agentic loops consumed more tokens
- **Evidence**: Automotive pilot (four developer pairs alternating weekly). K2.7 USD 8.63/SP vs ~USD 33.01 approximate proprietary baseline; K3 USD 48.05/SP "despite matching velocity".
- **Confidence**: anecdotal (one-week arms, approximate baseline cost; the article's own table flags this)
- **Quote**: "Kimi K3 pushed spend to USD 48.05 per SP despite matching velocity because agentic loops consumed more tokens."
- **Our assessment**: The most decision-relevant finding in the piece, and it mirrors the cost-per-task framing in the Kimi K3.1 Pro note. Caveat: the baseline is "approximate" and K3 ended up costlier than the proprietary baseline, which inverts the headline "open-weight is cheaper" claim.

### Claim 5: Upgrading the open-weight model version materially changed acceptance and velocity within one pilot
- **Evidence**: Kimi K2.7 → K3: code acceptance 66.23% → 80.12%; days per SP 1.86 → 1.58 vs 1.6 proprietary baseline. On a two-story-point UI build K3 beat Opus 5 on visual fidelity (74.8 vs 60.4) and speed; GPT-5.6 Sol failed to compile.
- **Confidence**: anecdotal
- **Quote**: "Upgrading from Kimi K2.7 to Kimi K3 raised code acceptance from 66.23% to 80.12%"
- **Our assessment**: Note a wording slip in the source: it says this "lifted velocity from 1.86 to 1.58 days per story point", which is a speed-up (fewer days). A single-pair, one-UI-task bake-off should not be generalized.

### Claim 6: Open-weight suitability has a task-complexity boundary: well-scoped work ships; multi-step RCA and deep refactors fail or need proprietary follow-up
- **Evidence**: Automotive: stories touching 12–30 files shipped but both RCA stories failed acceptance. Publishing: DeepSeek V4 Flash 0731 built a TypeScript agent prototype in 3 days (130 commits, USD 4) while Opus 5 did 13 days of hardening (436 commits, ~USD 200). Cloud/Terraform: GLM-5.3 with OpenCode 100% simple / 80% complex at USD 0.50/task.
- **Confidence**: anecdotal
- **Quote**: "Well-scoped stories touching 12 to 30 files shipped cleanly, yet both multi-step root-cause analysis (RCA) stories failed acceptance."
- **Our assessment**: Supports a "route prototyping/routine work cheap, hard debugging to frontier" split. Note that the publishing row is a phased build, not an A/B, and pricing pre-dated a later API rate increase. Also, the source's summary table has apparent copy errors (e.g., the $0.50/task figure and the "six to seven times lower cost" line appear against different rows than the prose), so prefer the prose figures.

### Claim 7: A full two-week sprint on Kimi K3 / K3.1 Pro / DeepSeek V4.1 Flash matched the team's proprietary-AI delivery metrics
- **Evidence**: Team with 25 prior AI-assisted sprints (~+25% velocity vs pre-AI, cycle time ~4.5 → ~3.4 days). Open-weight sprint: ~+28% velocity, ~3.3 days cycle time, zero blocked time, ~0.5 day review turnaround, zero defects. Forced by a regional access restriction that cut off Claude.
- **Confidence**: anecdotal (n=1 sprint, slightly lower planned capacity, more investigation work, per the author)
- **Quote**: "While one sprint isn't enough to draw general conclusions, the experience suggests that established delivery practices can help teams adapt to a sudden change in model availability."
- **Our assessment**: Interesting natural experiment, and the authors are appropriately hedged. But the team had just adopted explicit spec/plan/build stages (Oct 2026), had AI-assisted pre-review and daily standups, so the result is confounded with process maturity. "Zero defects" over one sprint is weak evidence. The honest reading: process discipline can absorb a 12–22 point benchmark gap for one mature team.

### Claim 8: Heavyweight spec-driven workflows can degrade frontier-model output, while weaker/faster open-weight models benefit from structured planning and review guardrails
- **Evidence**: Author's "broader field work"; no data presented. Teams are "testing structured workflows" to offset shallow first solutions from DeepSeek Flash.
- **Confidence**: anecdotal
- **Quote**: "forcing heavyweight spec-driven workflows onto frontier models sometimes degrades quality versus executing from a clear product requirements document (PRD)"
- **Our assessment**: Novel and potentially important for the guide's spec-driven guidance, but asserted without evidence here. Treat as a hypothesis to test; the article points to SpecBench (launched Nov 2026) as a way to test such changes empirically.

### Claim 9: Serving latency and hangs, not model quality, drove low developer ratings for one open-weight model, and were fixable
- **Evidence**: Two-week September survey, 35 ratings across two product groups: GLM-5.2 (16 ratings) averaged 2.9/5.0 despite strong reasoning praise; GPT-5.6 Sol 4.4 across 11 ratings; DeepSeek V4 Pro scored 1.0 on one rating. Team later confirmed serving speed issue resolved.
- **Confidence**: anecdotal (self-reported, single-submission samples for some models)
- **Quote**: "indicating latency is an operational hurdle teams can engineer away."
- **Our assessment**: Reasonable, and consistent with the Kimi K3.1 Pro note's point that host/serving fidelity varies. Sample is too small for model comparison.

### Claim 10: Five routing patterns for multi-model delivery, led by "optimize full delivery cost per merged PR"
- **Evidence**: Recommendations; no measured results. Patterns: benchmarks shortlist / private evals gate routing with fallback to proven default; route by task role via workflow metadata without inspecting prompts; session stickiness for prefix caching and scale effort before switching providers; optimize cost per merged PR; staged rollout (screening, shadow, canary, auto-rollback).
- **Confidence**: emerging (practitioner recommendations from a vendor with a product to sell)
- **Quote**: "Optimize full delivery cost per merged pull request (PR), not per-token price: Measure total spend across the full coding loop rather than raw token rates, avoiding cheap planning turns that trigger five costly retry cycles or extra review rework."
- **Our assessment**: Sound engineering guidance and consistent with Claim 4's evidence. Note these are presented as what to do, not as patterns validated in the pilots (the pilots used "manual model switching").

### Claim 11: Manual model switching works for one mature squad but does not scale to dozens of teams, needing a governed control plane
- **Evidence**: Author's observation across engagements; followed by a pitch for Thoughtworks' Agent/works platform.
- **Confidence**: anecdotal
- **Quote**: "That approach holds up for one mature squad over a sprint or two, yet it doesn't scale across dozens of teams when frontier rankings shift in weeks"
- **Our assessment**: The problem framing is credible; the product solution is promotional and should be discounted. The vendor-neutral takeaway is decoupling harness, prompts and instruction files from a single provider.

### Claim 12: Open-weight licensing and data residency differ per release and must be audited
- **Evidence**: Author's guidance: permissive MIT/Apache 2.0 weights carry no revenue caps; modified-MIT or custom licenses can add attribution or Model-as-a-Service scale clauses.
- **Confidence**: emerging
- **Quote**: "Free to download doesn't mean cheap to run."
- **Our assessment**: Consistent with the Kimi K3 license observations in the much-ado-open-weights note. Short on specifics here.

## Concrete Artifacts

```
Field sprint table (Thoughtworks, Jiang 2026-12-31; self-reported, one sprint)
Metric                      Pre-AI     25-sprint AI baseline   Pure open-weight sprint
Velocity vs pre-AI          ~0%        ~+25%                   ~+28%
Average cycle time          ~4.5 d     ~3.4 d                  ~3.3 d
Blocked time / quality      ref        low blocked, steady     zero blocked; ~0.5 d review; zero defects
Models: proprietary Claude/OpenAI (Opus 5.5, Sonnet 5.5, GPT-6.1)
        vs Kimi K3, Kimi K3.1 Pro, DeepSeek V4.1 Flash 1017

Cost per standardized task (Artificial Analysis suite, Dec 25 2026)
DeepSeek V4.1 Flash 1214  $1.17   (23.3 min)
GPT-6.2 Sol               $1.14   (12.1 min)
Gemini Helium             $3.80   (11.9 min)
Sonnet 5.6                $7.96   (22.0 min)
Opus 5.6                  $11.54
Fable 5.2                 $32.67

Automotive pilot spend per story point
Proprietary baseline (approx) $33.01 | Kimi K2.7 $8.63 | Kimi K3 $48.05

"How to get started" (paraphrased steps): benchmark on 10-20 brownfield tickets;
decouple harness/prompts/instruction files from single-vendor APIs; run a 2-4 week
shadow or session-sticky canary on one mature team; monthly benchmark review.
```

## Cross-References

- **Corroborates**: `blog-latentspace-ainews-kimi-k31-pro-cost-per-task.md` Claim 1 (lower per-token prices did not make completed work uniformly cheaper; cost depends on token consumption) — this note supplies a delivery-level instance ($48.05/SP for K3). Also Claim 9 there (provider deployment fidelity varies) parallels the serving-latency finding. `blog-thoughtworks-gall-kimi-k3-multi-model-era.md` Claim 4 (multi-model routing pattern with a common interface and intelligent switching) — this article operationalizes it with five routing patterns.
- **Contradicts**: None filed. Mild tension with `blog-simonwillison-deepseek-v4-flash-0731.md` Claims 4–5 (DeepSeek V4 Flash as best value per intelligence at very low per-task cost): this article shows cheap per-token models can still cost more per story (Claim 4) and that DeepSeek's shallow solutions needed ~USD 200 of Opus hardening. This is a conditioning difference (price-per-task vs full delivery cost), not a direct contradiction.
- **Extends**: `blog-thoughtworks-gall-kimi-k3-multi-model-era.md` Claim 10 (open-weight as "insurance and pricing power") — the forced-switch sprint is a concrete test of that insurance value. `blog-latentspace-ainews-much-ado-open-weights.md` (open-weight ecosystem context).
- **Novel**: (1) a full production sprint on open-weight models with velocity/cycle-time/defect numbers against a 25-sprint proprietary baseline; (2) per-story-point token spend showing price/cost inversion; (3) the hypothesis that spec-heavy workflows can hurt frontier models; (4) "cost per merged PR" as the routing objective; (5) benchmark turnover rate figures (10 of 13 models in two months).

## Guide Impact

- **economics.md**: Add the K2.7 vs K3 USD/SP data point (Claim 4) as evidence that token price ≠ delivery cost, and recommend cost per merged PR as the unit metric, attributed as vendor-reported and approximate.
- **evals.md**: Cite the benchmark turnover figures (Claim 1) to support private, workflow-level evals with public benchmarks used only for shortlisting; suggest the "10 to 20 brownfield tickets" mini-eval as a concrete starting recipe.
- **multi-agent.md / harness.md**: Add routing-by-task-role, session stickiness for prefix caching, and effort-scaling-before-provider-switching as patterns (Claim 10), flagged as recommendations rather than validated results.
- **teams.md**: Note the forced-switch sprint (Claim 7) as weak evidence that process discipline (spec/plan/build, pre-review checks, standups) cushions model changes; flag confounds.
- **Spec-driven guidance (wherever it lives)**: Record Claim 8 as an open hypothesis that workflow weight should match model strength; do not state it as settled.

## Extraction Notes

- The article was read in full from the raw page HTML (including the pilot table, sprint table and lesson sections). Figures/images were not inspected (captions only). No sub-pages were followed; related-content links (harness engineering, AI coding sensors) were not read.
- Quotes were copied from the page text; the article uses curly quotes in a few places, which were avoided.
- Not verified: the statement that Technology Radar Volume 35 placed open-weight models in Trial (Nov 2026); benchmark numbers against AA or other maintainers.
- The pilot summary table appears to contain cross-row copy errors relative to the prose (e.g., the cloud/Terraform "~61 CNY vs ~$58" figures belong to the RFI bake-off in prose). Prose values were used.
- No contradiction issue filed: the tension with the DeepSeek Flash note is contextual (per-task price vs full delivery cost).
