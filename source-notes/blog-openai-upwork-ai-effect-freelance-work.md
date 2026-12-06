---
source_url: https://openai.com/index/ai-effect-on-freelance-work
source_type: blog-post
title: "Work at the Frontier: AI's effect on freelance work"
author: "OpenAI and Upwork (Caroline Chin, Shagun Kala, Nadav Kunievsky, Teng Liu, Alex Martin Richmond, Carl Shan)"
date_published: 2026-11-10
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: emerging
issue: "#5157"
---

# Work at the Frontier: AI's effect on freelance work

> A joint OpenAI x Upwork labor-market study finding that AI-related freelance postings bundle a broader mix of tasks (about 15 to about 21 equally common tasks, early 2023 to late 2025) and carry larger fixed-price budgets at similar hourly rates, and that ChatGPT use share does not predict which categories gain or lose Upwork share; it has no direct engineering-practice content, so its guide value is limited to context on work-scope broadening.

## Source Context

- **Type**: blog-post (OpenAI company blog; third item in the "Work at the Frontier" series), summarizing a research report titled "The Rebundling of Freelance Work in the AI Age" with a full PDF (`https://cdn.openai.com/pdf/openai-upwork-full-report.pdf`) and key-takeaways PDF (`https://cdn.openai.com/pdf/openai-upwork-key-takeaways.pdf`).
- **Author credibility**: First-party OpenAI Economic Research jointly with Upwork, which supplied marketplace posting data. Both parties have commercial interests in AI-driven work. The data (ChatGPT usage shares, Upwork postings) is proprietary and not independently auditable.
- **Scope**: Compares the share of 63 matched work subcategories in ChatGPT use (Jan 2025 to Jun 2026) against Upwork posting shares (H1 2026 for the main comparison; H1 2023 to H2 2025 for the change chart), plus task-diversity analysis of AI-related postings through 2025 and budget/hours analysis through April 2026. Does NOT cover software engineering practice, code quality, agent workflows, or employee (non-freelance) work. Per triage, video/marketing category detail was deliberately skipped. Only the blog page was read; the full PDF was downloaded but could not be text-extracted in this environment, so methodology beyond the page text is unverified.

## Extracted Claims

### Claim 1: Heavy ChatGPT use of a category does not map simply to lost freelance demand: 43 of 63 categories moved in the "substitution-like" direction, 20 the opposite
- **Evidence**: Scatter of 63 matched Upwork subcategories comparing ChatGPT use share to Upwork share change (H1 2025 to H1 2026 in percentage points for the share comparison).
- **Confidence**: emerging
- **Quote**: "Of the 63 work categories analyzed, 43 followed this pattern."
- **Our assessment**: The 43/63 (about 68%) split is a descriptive tally, not a causal estimate. The authors' own caveat ("ChatGPT use alone does not explain changes in freelance demand.") limits what can be inferred. The page also notes the comparison captures "only the largest changes", so selection of displayed categories may bias the visual.

### Claim 2: The authors reject a simple substitution story
- **Evidence**: The mixed 43/20 split and the broader task mix and budgets in AI-related postings.
- **Confidence**: emerging
- **Quote**: "The findings do not point to a simple substitution story."
- **Our assessment**: Reasonable given the data, but it is an interpretation, not a tested hypothesis. Consistent with OpenAI's framing in the earlier Work at the Frontier notes that AI changes who does tasks and what is bundled.

### Claim 3: The ChatGPT-usage comparison understates what AI can do, a gap OpenAI calls the "capability overhang"
- **Evidence**: Authors' methodological caveat about the usage-share axis.
- **Confidence**: anecdotal (assertion, not measured here)
- **Quote**: "The comparison also captures how people currently use ChatGPT, not the full range of tasks AI can support—a gap OpenAI calls the capability overhang."
- **Our assessment**: A vendor-originated framing that is useful as a reminder that observed usage is a lower bound on capability, but it is also convenient for the vendor. Not evidenced in this report.

### Claim 4: AI-related postings combine tasks that rarely appeared together before, without listing more tasks overall
- **Evidence**: Posting-level task analysis; one worked example of a single brief combining AI-generated video, editing, and motion graphics.
- **Confidence**: emerging
- **Quote**: "AI-related postings listed about as many tasks as other postings but more often combined tasks that had rarely appeared together in earlier jobs."
- **Our assessment**: The example is from video work, not engineering. The structural observation (the role bundle changes, not its length) parallels the cross-occupation finding in `blog-openai-work-frontier-task-crossover.md` but is measured on client demand rather than worker behaviour.

### Claim 5: Task mix of AI-related postings became about 45% more diverse between early 2023 and late 2025
- **Evidence**: Diversity metric expressed as an "effective number" of equally common tasks.
- **Confidence**: emerging
- **Quote**: "Between early 2023 and late 2025, the mix of tasks in AI-related postings became 45% more diverse—the equivalent of an increase from about 15 equally common tasks to about 21."
- **Our assessment**: Specific, checkable number, but the definition of "AI-related" posting and the diversity metric are only partially described on the page. Whether the broadening is caused by AI or by the postings self-selecting for generalist clients is not separated.

### Claim 6: AI-related fixed-price projects had larger budgets and more hours at similar hourly rates, suggesting broader scope rather than pricier labor
- **Evidence**: Comparison of AI-related and other postings; the page's chart notes say adjusted estimates compare "within the same type of work and the same posting month" (Upwork data through April 2026).
- **Confidence**: emerging
- **Quote**: "Although posted hourly rates were similar for AI-related and other work, AI-related projects had larger fixed-price budgets and involved more hours of work. This pattern suggests that higher budgets may partly reflect a broader scope of work."
- **Our assessment**: The inference to scope is hedged ("may partly reflect"). No effect sizes appear in the page text. Posted budgets are client expectations, not realized outcomes.

### Claim 7: Clients requested AI in many more kinds of work by late 2025
- **Evidence**: Upwork posting taxonomy trend.
- **Confidence**: emerging
- **Quote**: "By late 2025, clients were requesting the use of AI in many more, different kinds of work."
- **Our assessment**: Sentence as quoted is descriptive and uncontroversial; it is context, not evidence about engineering workflows.

## Concrete Artifacts

```
Dataset windows stated on the page (OpenAI x Upwork, 2026-11-10):
- ChatGPT shares: Jan 2025 - Jun 2026
- Upwork shares: H1 2026 (main comparison); changes H1 2025 -> H1 2026
- Category-change chart: H1 2023 -> H2 2025
- Task diversity: Upwork postings through 2025
- Budgets/hours: Upwork through April 2026
- Unit: 63 matched work subcategories in the Upwork taxonomy
Headline numbers: 43 of 63 categories followed the "common in ChatGPT, lost share on Upwork" pattern; 20 reversed.
Task diversity: ~15 -> ~21 equally common tasks (+45%).
```

## Cross-References

- **Corroborates**: `blog-openai-work-frontier-task-crossover.md` (Claim 2: AI is changing who does work and which tasks are bundled) and `blog-openai-work-frontier-unlocking-new-ways.md` (Claim 7: workers "borrow expertise" across fields). Both findings point to scope broadening, here seen from the client-demand side.
- **Contradicts**: None found.
- **Extends**: The "Work at the Frontier" series (same OpenAI Economic Research programme, different dataset: Upwork postings instead of ChatGPT message telemetry).
- **Novel**: Labor-market demand-side data (freelance postings) and the 43/63 category tally; nothing else in the corpus covers freelance marketplaces.

## Guide Impact

- **Chapter 05 (team adoption)**: At most an optional one-line pointer that task bundles in AI-related work are broadening (about 15 to about 21 effective tasks), as context for role-scope discussions. Treat as weak, vendor-sourced evidence; not engineering-specific.
- **All other chapters**: No change recommended. The study contains no findings on software engineering practice and no chapter link should be forced.

## Extraction Notes

- Read the full article text from the page HTML (all quotes were verified verbatim against it). The full PDF report was downloaded but no PDF text extractor was available, so methodology details (definition of "AI-related", diversity metric, effect sizes) were not extracted.
- Per Prospector triage, extracted only scope/bundling and substitution claims; video/marketing category detail omitted.
- The intro "38% of skilled U.S. knowledge workers freelance" statistic comes from Upwork's own index and is background, not a finding of this study.
- Cross-references checked against the cited notes' numbered claims.
