---
source_url: https://cursor.com/changelog/08-19-26
source_type: docs
title: "Cloud Agents and Cursor Harness Improvements (Cursor changelog, Aug 19, 2026)"
author: Cursor (Anysphere)
date_published: 2026-08-19
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: anecdotal
issue: "#5245"
---

# Cloud Agents and Cursor Harness Improvements (Cursor changelog, Aug 19, 2026)

> Dated primary record of Cursor's `/goal`, event-driven subscriptions for cloud agents, custom modes, subagents on separate VMs, and non-interrupting steering. Product copy with no metrics, limits, or failure modes.

## Source Context

- **Type**: docs (vendor changelog entry)
- **Author credibility**: Cursor's own release notes, so authoritative on what shipped and when. They are not evidence that the features work as described.
- **Scope**: Five short feature sections (Subscriptions, Custom modes, Subagents on their own machines, `/goal`, Steering improvements). It does NOT say how a goal is judged "met", what stops a goal, how subscriptions are billed or limited, or how failures are handled. No dedicated Cursor docs page for `/goal` was found (per the issue); the page links only to adjacent changelog posts.

## Extracted Claims

### Claim 1: Cursor frames the release as enabling always-on cloud agents that operate "as a system" without intervention at each loop
- **Evidence**: Vendor framing in the intro. No data.
- **Confidence**: anecdotal
- **Quote**: "so always-on agents can operate as a system, building and shipping software on their own without the need for intervention at each loop"
- **Our assessment**: Direction-of-travel statement. Consistent with Projects (see Cross-References) but unsupported here.

### Claim 2: Cloud agents can pick up work in response to events, hold a goal until it's met, and stay on course through long sessions
- **Evidence**: Summary sentence only; the "stay on course" mechanism is not described.
- **Confidence**: anecdotal
- **Quote**: "cloud agents can automatically pick up work in response to events, hold a goal until it's met, and stay on course through long-running sessions"
- **Our assessment**: Treat "until it's met" as a vendor claim. The page states no stop limit, budget, or failure behaviour.

### Claim 3: Subscriptions let an agent subscribe to an event source and wake when something happens
- **Evidence**: Feature description. Sources named: PRs, Slack thread, scheduled tasks. No trigger semantics (debounce, ordering, cost) given.
- **Confidence**: anecdotal
- **Quote**: "Cursor Agent subscribes to an event source (a thread or conversation) and wakes when something happens."
- **Our assessment**: The useful design idea is sleep-until-event instead of a polling loop. Mechanics are unspecified.

### Claim 4: Subscriptions are cloud-agent-only at launch
- **Evidence**: Explicit statement.
- **Confidence**: settled (as of the post date)
- **Quote**: "Subscriptions are available for cloud agents only, for now."
- **Our assessment**: Useful scoping caveat. Event-driven wake-up needs a persistent host, which fits the Temporal-backed durability described in the cloud-agent lessons note.

### Claim 5: Cloud agents auto-subscribe to PRs they create and drive them to completion, including fixing CI and addressing bot comments
- **Evidence**: Feature description; no merge-rate or CI-fix-rate figures.
- **Confidence**: anecdotal
- **Quote**: "Cloud agents automatically subscribe to PRs they create and drive them to completion, fixing CI and addressing bot comments."
- **Our assessment**: Plausible and a common pattern (PR ownership by the authoring agent). "Completion" is undefined: it does not say whether it means merged, green, or reviewer-approved.

### Claim 6: Subscriptions can be set conversationally from Slack as a time-delayed, feedback-gated instruction
- **Evidence**: Example prompt.
- **Confidence**: anecdotal
- **Quote**: "@cursor check back in an hour and keep going until that feedback is in"
- **Our assessment**: Shows natural-language scheduling plus an event condition. No details on max duration.

### Claim 7: `/goal` gives the agent a long-lived objective to work towards until fully complete
- **Evidence**: One-sentence description and one example; no evaluator, criteria format, or stop rule documented.
- **Confidence**: anecdotal
- **Quote**: "Use /goal to give the agent a long-lived objective to work towards until it's fully complete."
- **Our assessment**: The page does not say whether completion is judged by the same agent or by a separate evaluator. The Claude Code `/goal` note describes a separate evaluator model; here that is unknown, so do not assume parity.

### Claim 8: `/goal` is meant to be composed with custom modes (playbooks) and `/loop` (recurring check-ins)
- **Evidence**: Composition advice in one sentence.
- **Confidence**: anecdotal
- **Quote**: "Pair it with a custom mode to follow a playbook, or /loop for recurring check-ins."
- **Our assessment**: Mirrors the goal/time/proactive loop taxonomy in the Anthropic loops note.

### Claim 9: Any skill can be pinned in a chat as a Custom Mode, keeping the agent focused on it
- **Evidence**: Feature description with UI shortcut.
- **Confidence**: anecdotal
- **Quote**: "Custom modes keep agents focused on a skill - you can think about it like \"always on\" skills."
- **Our assessment**: Notable as a counterpart to on-demand skill loading: a skill held persistently in context. No evidence on context cost or adherence.

### Claim 10: Subagents can run on their own VMs with an isolated project copy and clean context
- **Evidence**: Feature description plus example prompt.
- **Confidence**: anecdotal
- **Quote**: "Each gets an isolated copy of the project with clean context in its own cloud environment."
- **Our assessment**: Isolation avoids collisions among parallel fixes. The page pitches fresh-environment testing of the parent's changes, which ties to the "environment is the bottleneck" claims in Cursor's other notes.

### Claim 11: Steering messages are queued until the next tool call rather than interrupting the agent mid-action
- **Evidence**: Feature description.
- **Confidence**: anecdotal
- **Quote**: "Follow-ups wait for the next tool call instead of cutting the agent off mid-action."
- **Our assessment**: Small but concrete interaction design for long-running agents. Not a measured result.

## Concrete Artifacts

```
# Source: https://cursor.com/changelog/08-19-26 (Aug 19, 2026)
/goal fix all flaky tests and make CI green
@cursor check back in an hour and keep going until that feedback is in
run a swarm of subagents to test my app for bugs, each in its own environment
```

Custom Mode UI: from `/`, pick a skill and press ⌥⏎ (Mac) or Alt+Enter (Windows), or choose "Use as Mode". Steering: type a follow-up and hit "Send now", or press ⏎ twice.

## Cross-References

- **Corroborates**: `blog-cursor-projects-coordinator-agents` Claim 7 (coordinator subscribed to Slack, schedule, or PR streams; fixing CI). This changelog is the earlier dated record (Aug 19 vs Sep 10, 2026) of the underlying subscription primitive.
- **Contradicts**: None found. No contradiction issue filed.
- **Extends**: `blog-cursor-cloud-agent-lessons` Claims 4 and 5 (durable multi-day cloud agent loops; large share of internal PRs from cloud agents) by adding the event-wake and goal-persistence features on top; `blog-cursor-long-running-agents-research-preview` (earlier long-running harness) with the later `/goal` primitive; `blog-anthropic-getting-started-with-loops` Claim 3 (Claude Code `/goal` with a separate evaluator) and Claim 4 (`/loop`, `/schedule`) as a parallel vendor implementation.
- **Novel**: Dated Cursor record of `/goal`; Custom Modes (skills pinned as "always on"); subagents on separate VMs; queued steering.

## Guide Impact

- **Delegation chapter**: Where goal-driven or event-woken agents are discussed, add Cursor `/goal` and subscriptions as a second vendor implementation alongside Claude Code `/goal`, labelled as a vendor claim with undocumented completion criteria.
- **ref-other-harnesses**: Add a Cursor row for `/goal`, subscriptions (cloud-only), Custom Modes, per-VM subagents, and non-interrupting steering, citing this note. Mark subscriptions as cloud-only as of 2026-08-19.
- Do not cite this note for efficacy; no metrics are given.

## Extraction Notes

- Read the full changelog entry from the raw page HTML (all five sections). Quotes were copied from that text. Markdown emphasis in the original was dropped, and one quote's inner quotation marks are escaped.
- Followed no sub-pages: the page has only prev/next changelog links, and no `/goal` docs page was found.
- Source is thin by nature (product copy), hence `anecdotal` overall confidence.
