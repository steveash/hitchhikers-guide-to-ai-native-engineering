---
source_url: https://www.anthropic.com/research/AI-assistance-coding-skills
source_type: paper
title: "How AI assistance impacts the formation of coding skills"
author: Judy Hanwen Shen, Alex Tamkin (Anthropic)
date_published: 2026-01-29
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: emerging
issue: "#5230"
---

# How AI assistance impacts the formation of coding skills

> Primary-source RCT (52 mostly junior engineers learning Python's Trio) showing AI assistance cut post-task quiz scores from 67% to 50% (d=0.738, p=0.01) with no significant speedup, and that *how* people used AI (comprehension-seeking vs. delegation) mattered more than whether they used it.

## Source Context

- **Type**: paper (Anthropic research post summarizing the arXiv paper 2601.20245, "How AI Impacts Skill Formation")
- **Author credibility**: Shen and Tamkin led the study at Anthropic (Safety Fellows Program). First-party research from an AI vendor on its own product category, which cuts both ways: direct access to the design, but a vendor with an interest in "learning mode" features (the post mentions them).
- **Scope**: One short lab session (10-min warm-up, 35-min Trio task, 25-min quiz, 5-min survey per the study-design figure alt text), chat-sidebar AI (not agentic), immediate-recall quiz. Does not measure long-term retention, agentic tools, or experienced engineers.

## Extracted Claims

### Claim 1: AI assistance produced a statistically significant decrease in mastery of a new library
- **Evidence**: Randomized controlled trial, 52 software engineers, AI group vs. hand-coding group, quiz on concepts used minutes earlier. Reported d=0.738, p=0.01.
- **Confidence**: emerging (a real RCT, but n=52, one library, one session, immediate quiz; the authors call it "preliminary")
- **Quote**: "the AI group averaged 50% on the quiz, compared to 67% in the hand-coding group—or the equivalent of nearly two letter grades (Cohen's d=0.738, p=0.01)"
- **Our assessment**: The headline figure the corpus has cited second-hand. Note the 17-point gap is described as "17% lower" in the intro, so "17%" and "17 percentage points" are used loosely. The page's own figure alt text gives about 65% for the control group (see Extraction Notes), so the exact gap is ~15-17 points; I could not check the paper's primary tables.

### Claim 2: The AI group was only about two minutes faster, and the speedup was not significant
- **Evidence**: Task-time comparison; figure alt text gives about 23 min (AI) vs. about 25 min (no AI), p = 0.391.
- **Confidence**: emerging
- **Quote**: "On average, participants in the AI group finished about two minutes faster, although the difference was not statistically significant."
- **Our assessment**: Important counterweight to productivity claims: when learning something new, the time saved was small and noisy while the learning cost was significant. The authors explicitly note this is not in conflict with their earlier 80% task-speedup finding because that studied tasks where people already had the skills.

### Claim 3: The largest score gap was on debugging questions
- **Evidence**: Per-question-type breakdown (debugging, code reading, code writing, conceptual); assessment weighted toward debugging, code reading, conceptual.
- **Confidence**: emerging
- **Quote**: "The largest gap in scores between the two groups was on debugging questions, suggesting that the ability to understand when code is incorrect and why it fails may be a particular area of concern if AI impedes coding development."
- **Our assessment**: Debugging is exactly the skill needed to review agent output, so this is the most guide-relevant sub-result. Per-type numbers are not on the page; the abstract of the arXiv paper says AI "impairs conceptual understanding, code reading, and debugging abilities".

### Claim 4: Participants spent substantial time interacting with the AI, which explains the missing speedup
- **Evidence**: Manual annotation of screen recordings.
- **Confidence**: emerging
- **Quote**: "Several took up to 11 minutes (30% of the total time allotted) composing up to 15 queries."
- **Our assessment**: Plausible and consistent with METR-style findings that AI overhead eats nominal gains. Authors expect gains on "repetitive or familiar tasks".

### Claim 5: How AI is used determines learning; low-scoring patterns involve delegation and AI-as-debugger
- **Evidence**: Qualitative clustering (non-causal). Low scorers (avg quiz <40%): AI delegation (n=4), progressive AI reliance (n=4), iterative AI debugging (n=4). Figure alt text: delegation 19.5 min/39%, progressive reliance 22 min/35%, iterative debugging 31 min/24%.
- **Confidence**: anecdotal (12 low-scoring participants in 3 clusters of 4; authors disclaim causality)
- **Quote**: "They showed less independent thinking and more cognitive offloading."
- **Our assessment**: Iterative AI debugging was both slowest and lowest-scoring, a notable result against the intuition that using AI to verify/debug is a safe use. Tiny cell sizes.

### Claim 6: High-scoring patterns combine generation with comprehension-seeking
- **Evidence**: Clusters: generation-then-comprehension (n=2), hybrid code-explanation (n=3), conceptual inquiry (n=7). Figure alt text: 86%/24 min, 68%/24 min, 65%/22 min.
- **Confidence**: anecdotal
- **Quote**: "Interestingly, this approach looked nearly the same as that of the AI delegation group, except for the fact that they used AI to check their own understanding."
- **Our assessment**: Actionable: a cheap follow-up "explain this" step after generation separated 86% from 39%. The post is explicit that "Our qualitative analysis does not draw a causal link between interaction patterns and learning outcomes".

### Claim 7: Cognitive effort and getting stuck are likely important for mastery; the no-AI group's errors may have built debugging skill
- **Evidence**: No-AI participants hit more syntax and Trio-concept errors that mapped to quiz topics; stated as a hypothesis.
- **Confidence**: anecdotal
- **Quote**: "Cognitive effort—and even getting painfully stuck—is likely important for fostering mastery."
- **Our assessment**: Matches Osmani's "mistakes force reflection" argument (`blog-addyosmani-agentic-skill-decay.md` Claim 3) and `paper-oertel-comprehension-gap-llm-assisted-development.md` Claim 8, but here it is hypothesis, not tested.

### Claim 7b (scope caveat): The study used a chat-sidebar assistant; agentic tools likely worsen the effect
- **Evidence**: Footnote 1; no data.
- **Confidence**: anecdotal
- **Quote**: "this setup is different from agentic coding products like Claude Code; we expect that the impacts of such programs on skill development are likely to be more pronounced than the results here."
- **Our assessment**: Authors' expectation, untested. Useful, but should be cited as a prediction.

### Claim 8: Managers should design deployment so engineers keep learning, because oversight depends on skills AI use may erode
- **Evidence**: Authors' conclusion, reasoned from results; they call results "preliminary".
- **Confidence**: emerging
- **Quote**: "Managers should think intentionally about how to deploy AI tools at scale, and consider systems or intentional design choices that ensure engineers continue to learn as they work—and are thus able to exercise meaningful oversight over the systems they build."
- **Our assessment**: A reasonable inference, though the study did not test any intervention. Learning modes are mentioned but not evaluated.

### Claim 9: Limits: small sample, immediate quiz, unresolved long-term effect
- **Evidence**: Authors' own limitations paragraph.
- **Confidence**: settled (as a statement of what the study did not show)
- **Quote**: "Whether immediate quiz performance predicts longer-term skill development is an important question this study does not resolve."
- **Our assessment**: Guide text should not state that AI "causes skill loss" in practitioners; it showed slower acquisition of a new library in a one-session lab task.

## Concrete Artifacts

```
Study structure (source: study-design figure alt text, Anthropic page):
warm-up 10 min -> Trio task 35 min -> quiz 25 min -> survey 5 min
Treatment: AI assistant in sidebar only during the Trio task. Control: no AI.

Quiz question types (source: "Evaluation design" section):
Debugging / Code reading / Code writing / Conceptual

Interaction patterns (source: page text + figure alt text), n, quiz score:
Low:  AI delegation (4) 39% | Progressive AI reliance (4) 35% | Iterative AI debugging (4) 24%
High: Generation-then-comprehension (2) 86% | Hybrid code-explanation (3) 68% | Conceptual inquiry (7) 65%
```

## Cross-References

- **Corroborates**: `paper-oertel-comprehension-gap-llm-assisted-development.md` Claim 1 (self-written code understood better than LLM-generated) and Claim 4 (high reliance with low engagement predicts worse comprehension); `blog-addyosmani-agentic-skill-decay.md` Claim 3 (finishing a task is not a rep).
- **Contradicts**: none filed. Tension to note (not a contradiction): Oertel Claim 3 found the comprehension debt "small and promptly repaid" given large time savings, whereas this study found no significant time savings.
- **Extends**: `blog-addyosmani-own-the-outer-loop.md` Claim 7 and `blog-addyosmani-agentic-skill-decay.md` Claim 4 cite the 50%/67% figures second-hand; this note is the primary source and adds design, p-values, effect size, the time result, debugging gap, and six interaction patterns. `blog-metr-uplift-update-experiment-redesign.md` for the productivity-measurement context.
- **Novel**: Interaction-pattern taxonomy with quiz scores; the non-significant ~2 min speedup; effect size; footnote predicting agentic tools worsen it.

## Guide Impact

- **Teams chapter (comprehension debt)**: Replace the Osmani-mediated citation with this primary source; state the result precisely (n=52, one library, immediate quiz, d=0.738) and note the debugging-gap finding.
- **Principles chapter**: Add the generation-then-comprehension practice (ask follow-up/explanatory questions after generating code) as an evidence-backed habit, flagged as correlational (n=2-7 per cluster).
- **Teams chapter (junior onboarding)**: Cite the finding that delegation and AI-as-debugger scored lowest when guiding juniors; avoid presenting it as proof of long-term skill loss.

## Extraction Notes

- Read the full Anthropic page (fetched raw HTML and stripped markup) and the arXiv abstract page. I did not read the full PDF, so per-question-type scores and the paper's primary tables are not verified.
- Inconsistency: body text says 50% vs 67%; the main-figure alt text says "about 50% versus about 65%". Both appear on the page; the body figure is used in claims and the discrepancy is flagged.
- The arXiv abstract mentions "randomized experiments" (plural) and the page counts six interaction patterns; the page itself describes one trial. Assayer may want to check against the paper.
- Quotes are verbatim from the page text.
