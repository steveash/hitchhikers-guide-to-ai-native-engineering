---
source_url: https://arxiv.org/abs/2607.26375
source_type: paper
title: "(Im)Paired Programming: Coding Agents Improve Productivity but Harm Understanding"
author: Nishant Balepur, Connor Baumler, Valerie Chen, Eunsol Choi, Rachel Rudinger, Jordan Lee Boyd-Graber
date_published: 2026-07-29
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: emerging
issue: "#5192"
---

# (Im)Paired Programming: Coding Agents Improve Productivity but Harm Understanding

> A between-subjects study (n=54 CS students) finds an editing agent speeds up a first website-building task but leaves users understanding their own code less than a chatbot condition does, with passive interaction patterns (copy-pasted criteria, auto-accepted edits) associated with the lowest comprehension.

## Source Context

- **Type**: paper (arXiv v1, cs.CL; in-progress preprint, submitted 2026-07-29)
- **Author credibility**: NLP/HCI academics (Boyd-Graber, Choi, Rudinger and colleagues). Controlled user study with IRB approval, attention checks, and rubric/judge validation. Not yet peer reviewed.
- **Scope**: 59 recruited, 54 analysed CS students (17 B.S., 31 M.S., 11 Ph.D.) at two U.S. colleges; randomly assigned to an Aider-based agent (GPT-4.1) that edits code as accept/reject diffs, or a chatbot limited to short syntax help or snippets of five lines or fewer. Task: "zic-zac-zoe" (5x5 tic-tac-toe variant in HTML/CSS/JS, 50 min), then a 20-minute extension task without agents, plus a comprehension test. Does not cover professionals, other domains, or tools like Cursor/Codex.

## Extracted Claims

### Claim 1: Agents raise first-task productivity but lower comprehension of the code
- **Evidence**: Agent users were more accurate and faster on the initial task (Figures 1 and 4) but scored substantially lower on comprehension (reported p < 0.002, Cohen's d > 0.80).
- **Confidence**: emerging
- **Quote**: "Coding agents do not support understanding." (Figure 4 caption)
- **Our assessment**: Credible direction, consistent with the Anthropic Trio study and Oertel. Large effect size, but a single task, students, and an LLM-generated comprehension test limit generalisation.

### Claim 2: The productivity advantage largely does not carry into extending the code without agents
- **Evidence**: Extension accuracy was not meaningfully higher for agent users, despite their better initial accuracy.
- **Confidence**: emerging
- **Quote**: "Our study shows that coding agents allows users to finish tasks without comprehending the code they write." (Section 9)
- **Our assessment**: Key "comprehension debt" evidence: the debt comes due when the human must modify the code. Note the extension task bans agents, which tests the human alone, not a human-plus-agent workflow.

### Claim 3: Comprehension is distinct from task completion
- **Evidence**: Regression: adding initial accuracy raised adj. R² for comprehension only slightly (0.40 → 0.42); agent users still had significantly lower comprehension after controlling for initial accuracy. Background ability predicted initial accuracy for chatbot users but not agent users (agents equalize scores).
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Working output is not a proxy for understanding; supports verification chapters that warn against equating "it passes" with "the team understands it". Caveat: the paper's text and Figure 7 caption disagree on the adj. R² for extension accuracy (0.05→0.34 vs. 0.05→0.22), so treat that number cautiously.

### Claim 4: Copying criteria into the prompt is associated with the lowest comprehension
- **Evidence**: Table 1 (mean comprehension, users): explain codebase 0.635 (6); copy criteria into prompt 0.654 (25); iterative debugging 0.692 (5); turn criteria into code syntax 0.743 (9). Exploratory, n=27 agent users in Section 5.
- **Confidence**: anecdotal
- **Quote**: "Users who copied criteria had the lowest comprehension and users adding code syntax had the highest" (Section 5.1)
- **Our assessment**: Directionally interesting (rewriting intent in technical terms forces engagement) but the cells are tiny and "asking agent to explain" scored lowest of all, which the headline takeaway glosses over.

### Claim 5: Passive review (auto-accept) is associated with lower comprehension than per-file review
- **Evidence**: Table 2: auto-accept via prompt 0.615 (6 users); override changes 0.661 (15); Accept All 0.664 (20); Accept each file 0.777 (7). Exploratory.
- **Confidence**: anecdotal
- **Quote**: "Agent users who review each file have higher comprehension than those who auto-accept edits" (Section 5.2)
- **Our assessment**: Supports guidance against auto-accept for code the team must own, but groups are 6-7 users and self-selected, so causality is unproven. Note "Accept All" (0.664) is near auto-accept, not near per-file.

### Claim 6: Less verbose, less commented agent code correlates with higher comprehension
- **Evidence**: Figure 8 (n=27 agent users): fewer lines of JS, lower proportion of comments, lower volume associated with higher comprehension; exact coefficients not visible in the text read.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Counter-intuitive versus "more comments help"; qualitative themes suggest comments and modularity ease extension but resemble onboarding rather than understanding. Weak evidence; correlation only.

### Claim 7: Users know they understand less yet still prefer agents
- **Evidence**: Table 3 (1-5 Likert, agent vs chatbot): helpful 4.7 vs 3.3; mental effort 1.9 vs 3.7; "I understand how my code works" 3.3 vs 4.2; "code I submitted feels like my own" 2.5 vs 3.7; "could easily extend" 3.1 vs 3.2; prefer agent in new tasks 4.2 vs 3.9; prefer switching between agent and chatbot 4.6 vs 4.1.
- **Confidence**: emerging
- **Quote**: "Users may prefer ai that optimizes for task completion" (Section 6.1)
- **Our assessment**: Implies comprehension safeguards cannot rely on user preference; they must be process or policy. Self-reports align with measured deficit here, unlike Oertel's finding of only partial alignment.

### Claim 8: Qualitative: low mental effort, loss of control, and polarized valuing of understanding
- **Evidence**: Section 6.2 themes: who needs to think, loss of control (unexpected or unrequested agent changes), code quality, polarization.
- **Confidence**: anecdotal
- **Quote**: "I didn’t have to think at all." (U10, Section 6.2)
- **Our assessment**: Colour, not proof. Another participant asked "What’s the point of learning all this when the AI can build it out for you?" (U49): a reminder that value of understanding must be made explicit to teams.

### Claim 9: Authors recommend design changes: discourage low-effort prompting, engage review, generate readable code, make understanding's value explicit
- **Evidence**: Discussion section; proposals are untested (e.g., refusal training, flagging copy-paste prompts, routing implementation between user and AI, plan modes as future work).
- **Confidence**: anecdotal
- **Quote**: "A core challenge in agent design is making benefits of understanding explicit" (Section 6.2)
- **Our assessment**: Recommendations are for tool vendors; team-level analogues (review-per-file, rewrite intent, no blind accept) are our extrapolation, not tested.

## Concrete Artifacts

```
Design (from arXiv:2607.26375v1, Section 3):
- Agent condition: Aider-based, GPT-4.1, edits code as diffs users accept/reject
- Chatbot condition: GPT-4.1, syntax help / snippets <= 5 lines
- Initial task: "zic-zac-zoe", 5x5 board, HTML/CSS/JS, 50 min, 15-rule hidden rubric, LLM judge (Gemini-3.1 Pro)
- Extension task: no agents, 20 min, four-corner win, red/blue symbols, Reset button; 12-rule rubric
- Limits (Section 8): two U.S. colleges, CS students, two website tasks, LLM-generated
  comprehension questions, Section 5 analyses exploratory with n=27 agent users
```

## Cross-References

- **Corroborates**: `paper-anthropic-ai-assistance-coding-skills.md` Claim 1 (AI assistance decreased mastery) and Claim 5 (delegation patterns score low); `paper-oertel-comprehension-gap-llm-assisted-development.md` Claim 1 (self-written code understood better) and Claim 7 (superficial verification common).
- **Contradicts**: none found. Oertel Claim 3 says the debt was "small and promptly repaid" in a setting where LLM use halved time, while this study sees no carry-over benefit to extension; the settings differ (professionals' own code vs. students, extension without agents), so this is a conditioning difference, not a filed contradiction.
- **Extends**: `blog-addyosmani-agentic-skill-decay.md` Claim 4 (Anthropic Trio quiz numbers) by testing a real agent (not a chat sidebar, Anthropic note Claim 7b) and breaking down by interaction type; adds controlled evidence behind `blog-addyosmani-intent-debt.md` Claim 10 (comprehension debt warning).
- **Novel**: Auto-accept vs per-file review comprehension breakdown; prompt-strategy breakdown; preference-despite-weaker-understanding Likert data for an editing agent.

## Guide Impact

- **Teams chapter (comprehension debt)**: cite as controlled evidence that agent-produced code is less understood by its author, with the caveat that it is a student preprint; pair with Anthropic Trio and Oertel.
- **Verification / interactive-sessions chapters**: add that reviewing per file (0.777) beat auto-accept (0.615) on comprehension in exploratory data; frame as hypothesis, not rule.
- **Delegation chapter**: note that delegation to the agent equalizes initial output regardless of ability but not comprehension.

## Extraction Notes

- Read via the arXiv HTML v1 page (the PDF exceeded the fetch size limit); the first ~100k of ~190k characters were read, so appendices and references were not covered. The abstract was only summarised by the fetch tool; quotes were taken from the body text via that tool and should be spot-checked against the HTML.
- The paper's own text and Figure 7 caption disagree on one R² value (noted in Claim 3).
- Issue-body figures came from a review, not this read; all numbers above come from the paper.
