---
source_url: https://openai.com/business/customer-stories/leave-a-nest
source_type: blog-post
title: "How Leave a Nest's CIO caught an outdated slide with his dot"
author: OpenAI (customer story; quotes from George Yoshida, CIO, Leave a Nest)
date_published: 2026-12-02
date_extracted: 2026-12-29
last_checked: 2026-12-29
status: current
confidence_overall: anecdotal
issue: "#5931"
---

# How Leave a Nest's CIO caught an outdated slide with his dot

> OpenAI customer story in which a CIO's Slack-connected "dot" agent proactively flags stale content and handles admin requests (ChatGPT usage-limit changes) in a Slack thread where the human reviews each request and directs the change — a thin, anecdotal example of human-gated agent-initiated admin actions.

## Source Context

- **Type**: blog-post (first-party vendor customer story, openai.com; tags: Codex, mid-market, Asia-Pacific & Oceania, Services; published 2026-12-02; auto-discovered via the `openai-news` trusted feed).
- **Author credibility**: OpenAI marketing content with a commercial interest. The only substantive voice is George Yoshida, CIO of Leave a Nest. No independent verification; the only figures are counts ("44 active dots", a 1 MB HTML file limit).
- **Scope**: Covers one executive's use of a "dot" (OpenAI agent) connected to Slack, Gmail, Google Calendar and Salesforce; a Slack-thread admin workflow; a morning walking/voice routine ("Away from Keyboard", AFK). Does NOT cover: implementation, permissions model, how the dot is authorized to change usage limits, audit logging, failures, or any measured outcome. No code, config, or failure detail.
- **Extraction caveat**: The page was read through a fetch tool that returned a condensed summary rather than verbatim text, so only phrases the tool returned in quotation marks are quoted below; other claims are recorded as paraphrase.

## Extracted Claims

### Claim 1: A human-in-the-loop Slack-thread pattern: employees request an admin change, the human reviews each request, and directs the agent to execute it in the same thread
- **Evidence**: Single described workflow at one company; no metrics, no description of safeguards (summary: employees who hit their ChatGPT usage limit reply in a daily Slack thread; Yoshida reviews each request and directs his dot to adjust the limit within that thread). The headline result is "One Slack thread used to request, review, and change an employee's ChatGPT usage limit".
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: The useful pattern is that request, approval and execution share one auditable surface (a thread), and that the agent does not act on the requester's say-so alone — the human is the approver. Note it is the human who "directs" the change, so the agent is an executor, not a decider; this is human-approval gating of a low-risk admin action. Nothing is said about what happens on denial, abuse, or error, so treat as an illustration, not a validated design.

### Claim 2: A connected agent proactively flags stale content before a deadline
- **Evidence**: Anecdote: the day before a Salesforce World Tour Tokyo workshop (Nov 2026) the dot flagged slide 37 as outdated (Slack mobile app can open HTML files under 1 MB) and suggested replacement text.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Plausible and low-risk (a suggestion, not an edit), but it is a single success story with no hit/false-positive rate. Shows value of cross-source context (calendar + deck + product knowledge) for review-type agent tasks.

### Claim 3: The agent is connected to multiple work systems and summarizes across them to suggest next steps
- **Evidence**: Stated integrations: Slack, Gmail, Google Calendar, Salesforce. Also alerted the CIO to a Slack post from an outsider worried about a possible data leak, which turned out to be a misunderstanding resolved the same morning.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Illustrates delegation of monitoring/triage rather than action. Broad read access to email, CRM and chat plus access to two work Macs raises obvious permission-scoping questions the story does not address.

### Claim 4: Division of labor between a coding agent and a general "dot" agent
- **Evidence**: CIO statement on when he uses each; he has used Codex since May 2025 and now uses it with customers to build agreed-upon features during meetings.
- **Confidence**: anecdotal
- **Quote**: "I use Codex when I want to build something. I turn to dots to gather and organize information, flag things I might miss, or talk through an idea that's still taking shape."
- **Our assessment**: A clean user-level statement of build-agent vs. awareness/thinking-partner agent. Self-reported preference only.

### Claim 5: "Away from Keyboard" (AFK) workflow: talking through the day's priorities with the agent while walking
- **Evidence**: Each morning Yoshida talks through priorities with his dot while walking; the dot has access to his two work Macs and cloud services; the company labels this "Away from Keyboard" (AFK).
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Weak evidence; useful only as a naming/example of voice-driven, away-from-desk agent use. No detail on interface or safeguards.

## Concrete Artifacts

```
No code, config, or transcripts in the source. Concrete figures only:
- "44 active dots" across Leave a Nest
- Slack mobile app opens HTML files under 1 MB (the fact in the flagged slide 37)
- Workflow (paraphrased from source): employee hits ChatGPT usage limit
  -> replies in daily Slack thread -> CIO reviews -> CIO directs dot
  to adjust limit, all in the same thread
```

## Cross-References

- **Corroborates**: `blog-openai-fyxer-executive-assistant-case-study.md` and `blog-openai-codex-knowledge-work.md` (general theme of agents acting as assistants over email/chat/calendar; no specific numbered claims cited).
- **Contradicts**: none found.
- **Extends**: `blog-openai-chatgpt-asking-to-doing.md` (shift from asking to delegating tasks) with one concrete admin-action example.
- **Novel**: The specific Slack-thread request/review/execute pattern for agent-executed admin changes; the "AFK" label. Little else.

## Guide Impact

- **guardrails.md**: Optionally cite as a single anecdotal example of human-approval gating for agent-executed admin changes (approval and execution in one thread). Do not rely on it for design guidance; no safeguards are described.
- **delegation.md**: Optional anecdote of an agent monitoring several systems and surfacing items to a human.
- **interactive-sessions.md**: At most a footnote on voice/walking "AFK" use; stronger sources exist (see `blog-simonwillison-gptlive-voice-delegation.md`).

## Extraction Notes

- Prospector triage: low novelty; instructed to extract the human-gated Slack pattern only and ignore product claims.
- The article is short; no linked sub-pages were followed. Fetch tool returned a summary, limiting verbatim quotes (see Source Context).
