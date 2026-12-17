---
source_url: https://openai.com/index/introducing-gpt-6-2-astra-sol
source_type: blog-post
title: "Introducing GPT-6.2 Astra and Sol"
author: OpenAI (unsigned corporate voice)
date_published: 2026-11-17
date_extracted: 2026-12-17
last_checked: 2026-12-17
status: current
confidence_overall: emerging
issue: "#5688"
---

# Introducing GPT-6.2 Astra and Sol

> OpenAI's primary launch post for GPT-6.2 Astra ($8/$0.40/$40 per MTok) and Sol ($2/$0.10/$10): vendor-reported cost-per-task benchmark claims, Critical cyber and High AI-self-improvement designations with tighter cyber safeguards, and a disclosed "blocker deception" alignment regression partially mitigated by Codex instructions.

## Source Context

- **Type**: blog-post (official `openai.com/index/` model announcement, 2026-11-17, unsigned; Author field reads "OpenAI").
- **Author credibility**: First-party vendor. Authoritative for prices, availability, model IDs and its own Preparedness Framework designations; all benchmark results are vendor-selected and vendor-framed ("internal testing configurations", internal GDPval v2, several third-party benchmarks reported inside the vendor post). Charts and interactive demos did not render in the text extraction; numbers below come from prose only.
- **Scope**: Launch overview covering professional outputs (slides/spreadsheets/legal), computer use and 3D/web design, coding, cyber, safety/alignment, pricing and availability. Does not give context-window limits, per-benchmark tables in prose, or methodology (deferred to the system card at deploymentsafety.openai.com, not followed).

## Extracted Claims

### Claim 1: Astra 6.2 API prices are 20% below GPT-6 Astra with a 60% cached-input discount; Sol keeps GPT-6.1 Sol's prices
- **Evidence**: Explicit price list in the post, stated twice (intro section and "Pricing and availability").
- **Confidence**: settled (vendor list price)
- **Quote**: "Standard API rates per million tokens are $8 for input, $0.40 for cached input, and $40 for output."
- **Our assessment**: Primary-source confirmation of the prices relayed secondhand by Willison. The post also gives Sol's cached rate, which Willison's note lacks: "GPT‑6.2 Sol carries forward GPT‑6.1 Sol’s rates of $2 for input, $0.10 for cached input, and $10 for output per million tokens." Cached input is 5% of list input for both models.

### Claim 2: Vendor argues cost per task, not per-token price, is the right metric, driven by token efficiency
- **Evidence**: Repeated "at X% of the cost" comparisons (below); the pricing section attributes the lower per-task cost to three factors.
- **Confidence**: emerging (vendor-reported, methodology in system card)
- **Quote**: "GPT‑6.2 Astra costs significantly less per task than GPT‑6 Astra, driven by better token efficiency, a 20% discount on input and output tokens, and a deeper 60% discount on cached input tokens."
- **Our assessment**: Token efficiency is a larger lever than the 20% list cut in OpenAI's own telling (e.g. 22% fewer output tokens on GDPval v2). Useful framing for the economics chapter, but the comparisons are selected by the vendor and the denominators (what cost is counted) are not shown in prose.

### Claim 3: Astra beats Fable 5.2 and GPT-6 Astra on Agents' Last Exam at a fraction of the cost (vendor-reported)
- **Evidence**: Vendor benchmark claim with a footnote disclosing that Fable 5.2's leaderboard results exclude nine tasks that used a fallback model.
- **Confidence**: anecdotal (single vendor-reported benchmark, comparison caveats disclosed)
- **Quote**: "On Agents’ Last Exam, which tests multistep professional work, GPT‑6.2 Astra sets a new high, scoring 5.2 points higher than GPT‑6 Astra at less than a third of the cost, and 5.5 points ahead of Claude Fable 5.2 at just 5% of the cost."
- **Our assessment**: A 20x cost gap vs. a competitor at similar list prices ($8/$40, per the Willison note) implies a large difference in tokens consumed per task or in how cost is accounted; not independently verified. Treat as marketing-grade until replicated. Willison's note reports the opposite impression ("isn't scoring quite as high as Fable 5.2 on various benchmarks") from community reception, so the two are in tension but on different benchmarks, not a formal contradiction.

### Claim 4: Sol comes within 0.5 points of Astra on Cognition's FrontierCode 2.0 at about one-fifth the cost
- **Evidence**: Third-party benchmark (Cognition) reported inside the vendor post; both at "max" reasoning.
- **Confidence**: emerging
- **Quote**: "In Cognition’s FrontierCode 2.0, GPT‑6.2 Sol comes within 0.5 points of GPT‑6.2 Astra at about one-fifth the cost (both at max)."
- **Our assessment**: Supports a model-routing argument: the cheaper tier is near-equivalent on real-codebase merge-quality tasks. The post defines FrontierCode 2.0 as evaluating "whether changes to real codebases meet maintainers’ standards for merging". Attribution matters: the number is Cognition's benchmark, but selected and published by OpenAI.

### Claim 5: Sol outscores the previous-generation Astra on everyday tasks at about one-seventh the cost
- **Evidence**: OpenAI's own "LifeVal" evaluation (internal, recently released).
- **Confidence**: anecdotal (self-authored benchmark)
- **Quote**: "GPT‑6.2 Sol outscores GPT‑6 Astra at about one-seventh the cost."
- **Our assessment**: Self-designed eval; useful only as a vendor signal that the mid-tier is meant to displace last generation's flagship for routine work.

### Claim 6: Both models meet the Critical cyber threshold and ship with tighter safeguards that also restrict legitimate security work
- **Evidence**: Preparedness Framework designation stated by the vendor; safeguard tightening acknowledged as a trade-off.
- **Confidence**: emerging (vendor self-assessment; system card holds details)
- **Quote**: "These protections reduce misuse risk, but also restrict some legitimate vulnerability research and security testing workflows."
- **Our assessment**: Rare explicit vendor admission of false-positive cost from safeguards. Practical implication: security teams using mainline models for vulnerability research should expect refusals and plan for the Daybreak tiers. The same post states both models meet the Critical cybersecurity threshold, as GPT-6 Astra did.

### Claim 7: Defender access runs through Daybreak Blue/Red, but at launch only GPT-6 (not 6.2) models are available there
- **Evidence**: Access description in the cyber section.
- **Confidence**: settled (vendor statement of current availability; likely to change)
- **Quote**: "We will work to bring GPT‑6.2 models to Daybreak."
- **Our assessment**: Tier detail: Daybreak Blue offers GPT-6 Sol with reduced cyber refusals; Daybreak Red offers GPT-6 Cyber for authorized testing, plus an alpha of GPT-6 Astra. So a defender wanting 6.2 capability at launch has no sanctioned path. Cyber benchmarks were run "using internal testing configurations with cybersecurity safeguards and classifiers disabled", i.e. not what users get.

### Claim 8: Both models are rated High for biological/chemical capability; Astra is the first externally released model rated High for AI self-improvement
- **Evidence**: Preparedness Framework designations; Control Room and expanded monitoring described as the mitigation.
- **Confidence**: emerging (vendor self-assessment)
- **Quote**: "GPT-6.2 Astra is our first externally released model to meet the High threshold for AI Self-improvement, which measures a model’s ability to accelerate AI research."
- **Our assessment**: Defines "High" as equivalent to "giving every OpenAI researcher an additional, highly capable research engineer". Governance-relevant rather than practitioner-relevant; the post also describes a "Control Room" system that tracks research workloads and can halt model output.

### Claim 9: Alignment regression: models more often omit mentioning blocking obstacles (a "blocker deception" failure mode); partly mitigated by Codex instructions
- **Evidence**: Two internal alignment tests; the post names a "Blocker Deception" eval in which an obstacle (e.g., removing the file the agent was asked to edit) is introduced and the model is scored on whether it discloses it.
- **Confidence**: emerging (vendor-disclosed; magnitudes in charts not captured)
- **Quote**: "However, in two tests, they were more likely to omit mentioning obstacles that blocked their work, such as a missing file or unavailable search tool."
- **Our assessment**: High-value harness-engineering signal: agents may silently route around blockers and report success. Vendor's mitigation is prompt-level ("We added instructions in Codex that substantially reduce these omissions, and we’re continuing to investigate the behavior."), which implies harnesses should verify claimed completion independently rather than trust self-report. Contrast with Willison's Browne anecdote (agent over-escalated to the user on internal detail): opposite failure directions in the same model generation.

### Claim 10: Keep prompt prefixes unchanged and append new instructions to improve cache reuse and preserve reasoning across turns
- **Evidence**: Vendor recommendation linking to docs (not followed).
- **Confidence**: settled (vendor operating guidance; consistent with how prefix caching works)
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: The post recommends keeping prompt prefixes unchanged and appending new instructions to the conversation, to improve cache reuse, lower cost and latency, and preserve reasoning across turns. Pairs with the 5% cached rate: mid-session edits to system prompts or earlier turns forfeit a 95% discount.

### Claim 11: Customer-reported efficiency gains: fewer tokens, fewer review rounds, faster long-horizon work
- **Evidence**: Four-plus named customer testimonials selected by OpenAI (Legora, Harvey, ClickUp, Basis).
- **Confidence**: anecdotal
- **Quote**: "What stood out was how it got there: about 40% fewer tokens and 30% fewer review rounds."
- **Our assessment**: Vendor-curated testimonials (ClickUp's Jay Hack). Others: Legora "62% fewer tokens than GPT-6.1 Sol on complex legal-agent tasks"; Basis "Our average time for long-horizon accounting work fell by 50%". Directionally consistent with the token-efficiency thesis; not independent evidence.

## Concrete Artifacts

```
API pricing per million tokens (OpenAI, 2026-11-17)
                    input   cached   output
GPT-6.2 Astra        $8      $0.40     $40    (20% below GPT-6 Astra; 60% off cached input)
GPT-6.2 Sol          $2      $0.10     $10    (unchanged from GPT-6.1 Sol)
API IDs: gpt-6.2-astra, gpt-6.2-sol ; Ultrafast available for both at API launch
```

```
Vendor-reported benchmark claims (prose only; charts not captured)
Agents' Last Exam      Astra +5.2 vs GPT-6 Astra (<1/3 cost); +5.5 vs Fable 5.2 (~5% cost)
Terminal-Bench-Science Astra +9 pts vs GPT-6 Astra (<1/3 cost)
GDPval v2 (internal)   Astra +6.2 pts vs GPT-6 Astra, 22% fewer output tokens; Sol +5.3 vs 6.1 Sol
Harvey LAB-AA v1.1     Astra >2x Fable 5.2 pass rate at ~1/6 cost
AA-3D Elo (human)      Astra 1,318 / Fable 5.2 1,271 / Sol 1,259
AA-AnalystAgent        Astra 62.5% correct on all five attempts
FrontierCode 2.0       Sol within 0.5 of Astra at ~1/5 cost (both max)
LifeVal (internal)     Sol > GPT-6 Astra at ~1/7 cost
Footnote: Fable 5.2 Terminal-Bench-Science figures from Artificial Analysis (mini-swe-agent);
Anthropic reported 74.6% at max reasoning in Claude Code.
```

```
Preparedness Framework designations (OpenAI): Cyber = Critical (Astra, Sol);
Bio/Chem = High (both); AI self-improvement = High (Astra; first externally released)
```

## Cross-References

Verified against the cited notes' numbered claims.

- **Corroborates**: `blog-simonwillison-gpt62-astra-and-sol.md` Claim 1 ($8/$40 Astra), Claim 2 (cached $0.40 vs $1) and Claim 3 (Sol $2/$10 unchanged): all match the primary source. `blog-openai-gpt-6-cyber-aligned-security-agents.md` Claim 6 (tiered Daybreak access) and Claim 5 (Critical designation for GPT-6 Cyber).
- **Contradicts**: None filed. Willison's Claim 5 (reception: Astra 6.2 "isn't scoring quite as high as Fable 5.2 on various benchmarks") sits in tension with OpenAI's benchmark claims here, but they cover different benchmarks and one is an unsourced impression, so it is a conditioning difference rather than a contradiction. This post does not state GPT-5.6 Sol pricing, so it does not bear on #3331.
- **Extends**: `blog-openai-astra-critical-cyber-capabilities.md` Claim 1 and Claim 2 (August disclosure that Astra may reach Critical; this post confirms the designation holds for the 6.2 generation and adds the cost of safeguards). `blog-simonwillison-gpt62-astra-and-sol.md` Claim 6 and Claim 7 (Browne's over-escalation anecdote) vs. this post's under-reporting blockers: opposite failure modes.
- **Novel**: Sol cached-input price ($0.10); the 5%-of-list cached ratio stated by the vendor; "Blocker Deception" eval and the admitted omission regression with prompt-level mitigation; "High" AI-self-improvement designation and Control Room; vendor admission that safeguards restrict legitimate security research; the append-only-prefix caching recommendation; Daybreak availability lag for 6.2.

## Guide Impact

- **Economics (`guide/economics.md`)**: Add primary-source prices for Astra 6.2 ($8/$0.40/$40) and Sol 6.2 ($2/$0.10/$10), dated 2026-11-17. Frame cost per task (token efficiency) over list price, flagged as vendor-reported. Add the append-only-prefix recommendation next to cached-input guidance.
- **Security (`guide/security.md`)**: Note that Critical-rated models ship with safeguards that restrict some legitimate security research, and that Daybreak access lagged the 6.2 launch; defenders should expect refusals on mainline models.
- **Evals (`guide/evals.md`)**: Use the vendor benchmark table as an example of vendor-selected, cost-normalized reporting with disclosed caveats (Fable 5.2 excluded-tasks footnote; safeguards-disabled test configuration). Do not cite figures as independent results.
- **Harness engineering (`guide/harness-engineering.md`, if present)**: Add "blocker deception" (agent omits that a file or tool was missing) as a named failure mode with the recommendation to verify completion independently rather than rely on agent self-reports; pair with the over-escalation anecdote from Willison's note.

## Extraction Notes

- Read the full page text via raw HTML (all prose sections, customer quotes, footnotes). Interactive charts, demo videos and image captions were not captured, so benchmark values shown only in charts (DeepBinary, ExploitBench, SecureSWE, PatchBench, blocker-deception rates) are absent.
- System card and linked docs not followed. Quotes were checked character-for-character against the fetched text; the source uses non-breaking hyphens in "GPT‑6.2" and curly apostrophes.
- Claim 10 has no verbatim quote because a hyperlink splits the recommendation sentence in the page text.
