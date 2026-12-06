---
source_url: https://arxiv.org/abs/2610.33588
source_type: paper
title: "Developers as Managers of AI Agents: A Workplace Shadowing Study"
author: Yi-Hung Chou, June Hyung Kim, Vasisht Kartik, Victoria Jackson, Tobias Schimmer, Thomas Zimmermann, James A. Jones
date_published: 2026-10-24
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: emerging
issue: "#5193"
---

# Developers as Managers of AI Agents: A Workplace Shadowing Study

> Observational field data (11 developers, ~15 hours) showing that about a third of working time goes to prompting and checking agent output, with verification-by-reading-the-response the dominant checking mode, and three distinct ways of working with agents (Supervisor, Delegator, Learner).

## Source Context

- **Type**: paper (arXiv cs.SE, v1, submitted 24 Oct 2026; observational workplace study)
- **Author credibility**: Academic/industry SE-research team including Thomas Zimmermann and James A. Jones; the coding scheme is adapted from an earlier study by Chou et al. (2026). Method is qualitative-observational with two-researcher coding review.
- **Scope**: 11 professional developers (9 using Claude Code, 2 using Codex) at a multinational enterprise software company and an open-source foundation, observed in ~90-minute meeting-free sessions. Authors state findings are not prevalence estimates. Does not measure correctness of outputs or productivity.

## Extracted Claims

### Claim 1: Developers spent on average about a third of observed time formulating prompts or checking AI responses
- **Evidence**: Screen recordings of ~15 hours, coded by observable action. Per the paper's results: 11.3% prompt formulation + 22.1% checking AI responses (individual ranges 6.0–18.6% and 6.6–59.4%); one participant (P6) spent 77.9% on the combined activities. For 10 of 11 participants, agent-related activity exceeded direct code inspection (8.9% on average).
- **Confidence**: emerging (n=11, two workplaces)
- **Quote**: "33.4% of observed time formulating prompts or checking AI responses"
- **Our assessment**: The 33.4% is a mean across participants of *prompting + checking*, not "verification alone"; the verification-only share is ~22%. Useful as a rough economic datapoint on where human time goes, but small-n and wide variance (6.6–59.4% checking). The issue's framing "verification is the binding constraint" is an interpretation, not the paper's wording.

### Claim 2: Most checking is of the AI response itself, not of artifacts or execution
- **Evidence**: Checking the AI response was the sole observed follow-up for 40% of prompts (0% for P1 and P5, 72% for P7). Other follow-ups: opening code 18%, executing code/checking data 15%, reviewing documentation 11%. Follow-up verification prompts ("are you sure?") followed 12% of prompts. Authors caution checks do not establish outputs were validated for correctness.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Supports the guide's concern that human verification is often shallow (reading the agent's prose). Consistent with Oertel's "superficial verification" finding. Caveat: observation shows visible actions only, not what the developer concluded.

### Claim 3: Task switching varies enormously, from 0 to 101.6 switches per hour
- **Evidence**: Participants worked on 1–17 tasks; P3 had 0 switches, P6 101.6/hour; P8 had 79 switches across 17 tasks. Nine participants had median task runs under three minutes. Window switching averaged 4.6% of session time. Interview-reported drivers: mental load, work responsibilities (support requests, multiple sub-teams), agent orchestration ("context switching hell", P2), CI/CD blockers.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Transitions count any move between tasks, even a brief check, so this measures visible movement, not depth of focus. Agents ease re-entry within a task (conversation history) but add cross-task attention overhead. Supports treating attention management as a first-class constraint of parallel-agent workflows.

### Claim 4: Three recurring patterns of working with agents: Supervisor, Delegator, Learner
- **Evidence**: Patterns derived by comparing dominant prompt purpose, ratio of response-only checks to artifact/execution checks, and degree of task interleaving. Supervisor: P1, P2, P5 (requests 78% of prompts, response-only checks 5%, inspects/runs the artifact). Delegator: P6, P7, P8 (dialogue-heavy, response-only checks 69%, 11.7 tasks and 79.7 switches on average). Learner: P3, P4, P9 (inquiries 76%, response-only checks 39%, 3.3 tasks / 18.3 switches). P10, P11 labeled Mixed. Patterns can shift within a session (P9 was Learner while exploring, Supervisor on another task).
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: A useful descriptive taxonomy, but derived qualitatively from 11 people; the authors say these are ways of working, not fixed types. Note Delegators check least rigorously by artifact (69% response-only), which is where verification risk concentrates.

### Claim 5: Prompts do much more than request artifacts
- **Evidence**: 255 retained prompts (of 280 episodes). Categories: requests (produce/modify artifact), inquiries (retrieve/explain), replies. Purposes on average: implementation 21%, code explanation 17%, documentation 9%, external tools/dependencies 9%, program output 7%, execution 6%, agent information/config 8% (29 prompts across six participants; eight changed agent configuration). Reviewing an AI response was the sole observed input for 41% of prompts; developers still pasted context in 26% (files, prior responses, Git, terminal output).
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Implementation is only ~21% of prompts; understanding and coordination make up much of the rest. Warns against sizing agent value purely by code-output metrics.

### Claim 6: Developers calibrate checking depth by harnesses, personal expertise, and trust
- **Evidence**: Interview-derived bases: pre-set harnesses (tests, scoped tasks, plan alignment, proof such as recordings), expertise ("gut feeling", P11), and model trust. Trust grew over time for P6 and P10; P8 reads every pull request.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Corroborates the view that harness investment substitutes for manual review, but evidence is interview anecdote.

### Claim 7: Team norms can let agent output land with minimal human review
- **Evidence**: Interview statements: P6 "you just click override, merge, done."; P7 trusted agent output to land changes; P8 "we self-merge."
- **Confidence**: anecdotal
- **Quote**: "you just click override, merge, done."
- **Our assessment**: Striking but three self-reports from two workplaces. Pair with the 40% response-only checking figure as a risk signal, not as a prevalence claim.

### Claim 8: Agents answer technical questions; colleagues still own organizational context, intent and access
- **Evidence**: Interviews: colleagues handled intent, historical reasons, permissions, scope and alignment; agents handled questions answerable from code, docs or public knowledge. P8: "I mostly only talk to humans now about intent and access."
- **Confidence**: anecdotal
- **Quote**: "I mostly only talk to humans now about intent and access."
- **Our assessment**: Plausible division of labor; relevant to what context belongs in repo docs versus human channels.

### Claim 9: Documentation purpose is shifting toward agent context, with developers questioning its value
- **Evidence**: Documentation took 7.3% of session time and served preserving human knowledge and providing agent context. P6 asked "What's the point of documenting more?"; P8 said agents write docs up front but still need cleanup. Messaging/email took 9.9% of time (content not analyzed).
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Minor; includes a reported time share but interpretation is from two participants.

### Claim 10: Authors recommend tooling for verification evidence, agent-task coordination, and linking explanations to artifacts
- **Evidence**: Supervisors: surface verification evidence, flag fragile code, show test results. Delegators: coordination interfaces for progressing/blocked/awaiting-approval agent tasks and dependencies between sessions. Learners: link explanations to underlying artifacts and preserve reasoning.
- **Confidence**: emerging (author recommendations, untested)
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Design suggestions, not validated interventions.

## Concrete Artifacts

```
Source: Chou et al., arXiv:2610.33588, results as read from HTML v1 (figures reproduced, not quotes)
Time share (mean across 11 devs): prompting 11.3% + checking AI responses 22.1% = 33.4%
Direct code inspection: 8.9% | window switching: 4.6% | docs: 7.3% | messaging/email: 9.9%
Task switches/hour: min 0 (P3), max 101.6 (P6)
Pattern table (tasks / switches / retained prompts):
 Supervisor: P1 4/33/12, P2 4/31/16, P5 8/17/5
 Delegator:  P6 5/124/49, P7 13/36/39, P8 17/79/42
 Learner:    P3 1/0/34, P4 7/30/16, P9 2/25/25
 Mixed:      P10 2/1/17, P11 2/21/17
Methods: 13 recorded -> 11 analysed; ~15h; 280 prompt episodes -> 255 retained; 11 interviews, 4.6h total
```

## Cross-References

- **Corroborates**: `paper-oertel-comprehension-gap-llm-assisted-development.md` Claim 7 (superficial verification is common) — the 40% response-only checking figure is independent observational support. `blog-kentbeck-trust-factory.md` Claim 2 (code accumulating faster than trust) — the self-merge norms (Claim 7 above) are an in-the-wild example.
- **Contradicts**: None found; no contradiction issue filed.
- **Extends**: `blog-cognition-verifying-agentic-development.md` Claim 3 (engineers running many agents in parallel) — adds measured task-switching load for humans managing concurrent agents.
- **Novel**: First observational (shadowing) time-allocation data in the corpus; Supervisor/Delegator/Learner taxonomy; the prompt-purpose breakdown. Note the unrelated 33.4% figure in the Anthropic Cowork note is a different statistic.

## Guide Impact

- **verification.md**: Add the finding that ~22% of observed time is spent checking AI responses and that response-only checking is the sole follow-up for ~40% of prompts, as evidence that human verification is often shallow; cite this note alongside the Oertel note.
- **economics.md**: Cite the 33.4% (prompting + checking) as an observed share of developer time, stating clearly it is a mean over n=11 and not verification alone.
- **interactive-sessions.md**: Introduce Supervisor/Delegator/Learner as descriptive ways of working, with the authors' caveat that they are not fixed types.

## Extraction Notes

- The arXiv abstract page and the HTML v1 full text were read. The first 100,000 of ~116,400 characters of the HTML were processed; the final ~16,000 characters (likely references/appendices) were not read. The PDF could not be parsed by the fetch tool.
- The fetch tool returns summaries, so only short fragments it surfaced as quotations are used in `Quote` fields; other claims are marked as having no direct quote. The Assayer should verify the quoted fragments against the source.
- The issue's figures (33.4%, 11 developers, 101.6) were confirmed against the paper; the issue's "verification is the binding constraint" framing is not stated by the paper.
