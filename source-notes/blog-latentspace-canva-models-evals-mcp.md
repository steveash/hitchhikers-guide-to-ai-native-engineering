---
source_url: https://latent.space/p/canva/
source_type: blog-post
title: "How Canva Competes in the AI Era: Models, Evals & MCP"
author: Richard MacManus (Latent Space), interviewing Stef Corazza (Canva Head of AI Research)
date_published: 2026-11-30
date_extracted: 2026-12-10
last_checked: 2026-12-10
status: current
confidence_overall: anecdotal
issue: "#5518"
---

# How Canva Competes in the AI Era: Models, Evals & MCP

> A vendor-exec interview in which Canva says its eval rubric is part of model training (a "constant feedback loop"), that in-editor edits give richer preference signal than thumbs up/down, and that its GA MCP server has full functional parity with the product. It is thin on measured results.

## Source Context

- **Type**: blog-post (interview write-up, Latent Space)
- **Author credibility**: Corazza leads AI research at Canva and speaks first-hand about Craft and Brush. The account is promotional and single-vendor, and all numbers are either self-reported or from the public DesignArena leaderboard.
- **Scope**: Covers Canva's Craft (image generation/editing), Brush (vision-language design model), the eval rubric, and MCP/API availability. It does not cover the full list of rubric criteria, training details, or measured MCP usage.

## Extracted Claims

### Claim 1: Evals are built together with the model, as a constant feedback loop, not after it
- **Evidence**: Interview statement from Canva's Head of AI Research. A nine-part design rubric is said to score Craft output and feed back into training.
- **Confidence**: anecdotal
- **Quote**: "the evals are an integral part in building the model, because it's a constant feedback loop."
- **Our assessment**: Consistent with the eval-as-training-signal framing elsewhere in the corpus. Only two of the nine criteria are named (design readability and contrast), so the rubric cannot be reused or assessed. Treat it as a pattern, not a recipe.

### Claim 2: Product-embedded editing gives richer per-user preference signal than thumbs up/down
- **Evidence**: Assertion only. No data on how edit signals are converted into training or eval data.
- **Confidence**: anecdotal
- **Quote**: "the level of detail it can get about user preferences"
- **Our assessment**: Plausible. Implicit behavioral feedback (edits, rejections) is known to be richer than explicit ratings. No evidence is given that it improves the model.

### Claim 3: The nine-criterion design rubric includes design readability and contrast
- **Evidence**: Article states the rubric is applied to Craft output and feeds training. Only two criteria are disclosed.
- **Confidence**: anecdotal
- **Quote**: "These nine evaluation criteria include design readability and contrast."
- **Our assessment**: The key detail is that the rubric is domain-specific and multi-dimensional, rather than a single quality score. It is a useful shape for a rubric but is not enough to copy.

### Claim 4: Differences between top models are now smaller than differences in human taste
- **Evidence**: Opinion. Offered to explain why a model can rank well on a public leaderboard and still not fit a given user's preferences.
- **Confidence**: anecdotal
- **Quote**: "the variability in the top five or top 10 models now is smaller than the variability in human taste."
- **Our assessment**: Supports per-user preference evals over only leaderboard ranking. It also serves the speaker's commercial interest.

### Claim 5: Public leaderboard rank is unstable
- **Evidence**: Per the article, Craft was ranked 4th on DesignArena's Image leaderboard at launch and is now 12th. Priced at about 3 cents per image, compared with $0.053 for OpenAI's leading image model and $0.035 for Microsoft's top model.
- **Confidence**: emerging (public leaderboard figures, relayed by the article)
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: A concrete example of a ranking falling within weeks and of why one-time benchmark results are weak evidence. The article does not say how many votes support the rank.

### Claim 6: Canva's MCP server is GA with the same functionality as the UI
- **Evidence**: Corazza's statement. No tool counts, schema details, or usage data.
- **Confidence**: anecdotal
- **Quote**: "no difference in terms of functionality"
- **Our assessment**: This is vendor positioning, not evidence for SaaS-via-MCP as an effective pattern. The claim of parity is unverified and no tool-surface design is described.

### Claim 7: Brush is a visual reasoning model built on an unnamed open-weights base, not trained from scratch
- **Evidence**: Company description relayed in the article. Corazza confirms that it can "understand and judge designs".
- **Confidence**: anecdotal
- **Quote**: "Craft generates the image, and Brush refines the design around it."
- **Our assessment**: The point of interest is a split of roles: a generator model and a separate model that reviews and refines. This resembles maker/checker patterns in the corpus. No performance data.

### Claim 8: AI delivers only part of user intent, so editing remains essential
- **Evidence**: Corazza's rationale for editability in Craft.
- **Confidence**: anecdotal
- **Quote**: "We think AI only delivers 70, 80% of what the user's intent is."
- **Our assessment**: An unmeasured estimate. It is the reasoning behind Claim 2: the human's final 20-30% of edits is the signal.

## Concrete Artifacts

```
Reported figures (Latent Space article, 2026-11-30; DesignArena data as relayed):
- Craft price: ~$0.03 per image (OpenAI leading image model $0.053; Microsoft top model $0.035)
- DesignArena Image leaderboard: 4th at launch -> 12th later
- Design rubric: 9 criteria, scored on Craft output, feeds back into training
  (named criteria: design readability, contrast)
```

## Cross-References

- **Corroborates**: `blog-anthropic-automating-eval-design-hillclimbing.md` and `blog-google-agents-cli-eval-hill-climbing.md` on the general idea of evals as an iterated feedback loop (the loop framing only; those notes address agent evals, not image-model training).
- **Contradicts**: None found.
- **Extends**: `blog-openai-jiostar-ai-discovery-evals-maker-checker.md` (generator plus reviewer split) in a design-model context.
- **Related, peripheral**: `blog-anthropic-enterprise-managed-auth.md` (names Canva as an MCP connector launch partner); `blog-latentspace-databricks-agent-clouds.md` (same feed, different article).
- **Novel**: Rubric-in-training for generative design output, and implicit editor behavior as a preference signal.

## Guide Impact

- **evals chapter**: At most a short illustrative example: domain-specific multi-criterion rubrics that double as training signals, and implicit behavioral feedback vs. explicit ratings. Do not cite the MCP-parity or leaderboard claims as established. Single anecdotal source, so it needs corroboration before any recommendation.
- **MCP / integration**: No change. The parity claim is unverified vendor positioning.

## Extraction Notes

- Read via a page-fetch tool that returns summaries, not raw text. Quotes are the fragments it reported as direct quotes, so the Assayer should spot-check them against the page. Full transcript wording and the other seven rubric criteria were not retrievable.
- The article's byline was reported as Richard MacManus. The publish date is Nov 30 per the feed entry (year taken from the issue).
- No sub-pages followed. The source is thin on engineering practice, in line with the Prospector's low-priority note.
