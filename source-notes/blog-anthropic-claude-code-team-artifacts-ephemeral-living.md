---
source_url: https://claude.com/resources/articles/how-the-claude-code-team-uses-artifacts
source_type: blog-post
title: "How the Claude Code team uses Artifacts"
author: Kevin Martin (Anthropic)
date_published: 2026-12-16
date_extracted: 2026-12-17
last_checked: 2026-12-17
status: current
confidence_overall: emerging
issue: "#5686"
---

# How the Claude Code team uses Artifacts

> First-party practitioner guidance from the Claude Code team: classify each artifact as ephemeral or living by asking how long it stays relevant, keep living ones current via connectors, stored data and scheduled tasks, and harvest the prompt or layout of ephemeral ones as skills before discarding.

## Source Context

- **Type**: blog-post (claude.com resources article, "Best practices" category, 9 min read, December 16, 2026)
- **Author credibility**: Kevin Martin, writing for Anthropic about the Claude Code team's own usage; named colleagues are thanked for letting the author describe their work. First-party and anecdotal, with no metrics.
- **Scope**: Covers the ephemeral/living taxonomy, a comparison table, examples of each, the upkeep mechanisms for living artifacts, and what to salvage from ephemeral ones. Does NOT cover costs, failure modes, how often living artifacts go stale, or any quantitative outcome. Images are illustrative only and do not contain real data (per the article).

## Extracted Claims

### Claim 1: Ask "how long will this artifact remain relevant?" to sort artifacts into ephemeral vs living
- **Evidence**: Team practice; the Project Tracker (living) vs the meeting brief (never reopened) created the same day in October.
- **Confidence**: anecdotal
- **Quote**: "To quickly identify which bucket an artifact falls into, simply ask \"How long will this artifact remain relevant?\""
- **Our assessment**: A cheap, memorable triage heuristic. It is a decision rule rather than a measured result, but it maps well to deciding how much upkeep investment to make. The article admits artifacts can drift between buckets.

### Claim 2: Living artifacts need an owner and upkeep, often delegated to Claude through a routine; ephemeral ones don't
- **Evidence**: Team practice, plus the comparison table row "Upkeep: None / A named owner, or a routine".
- **Confidence**: anecdotal
- **Quote**: "A living artifact, one a team depends on, needs an owner and upkeep, which we often delegate to Claude through a routine (a task Claude runs on a schedule)."
- **Our assessment**: Plausible and consistent with general docs-drift concerns. It treats an artifact like maintained infrastructure, with an ownership requirement.

### Claim 3: The ephemeral/living comparison across five dimensions (job, audience, data, upkeep, end condition)
- **Evidence**: Table in the article (see Concrete Artifacts).
- **Confidence**: anecdotal
- **Quote**: "Ends when | Someone has acted on it | The initiative the artifact was supporting ends"
- **Our assessment**: Useful as a checklist. The "last refresh time shown" requirement for living data is a concrete design rule worth borrowing for any generated dashboard.

### Claim 4: Living artifacts stay current via four mechanisms: one URL with versions, live connector calls per viewer, capped stored data, and scheduled tasks
- **Evidence**: The "Keeping a living artifact current" section.
- **Confidence**: emerging (first-party product behaviour, but no independent verification)
- **Quote**: "By default, these calls use each viewer's own connectors, not the publisher's."
- **Our assessment**: Per-viewer connector identity is a notable security/permission design: the artifact cannot leak the publisher's access. Stored data is "capped at 100MB by default", with the advice to "use a separate backend and expose it through a connector" for more.

### Claim 5: Scheduled tasks can be pointed at an already-published artifact, and should run in the cloud so they survive a closed laptop
- **Evidence**: Upkeep instructions; the personal review queue example kept current by scheduled tasks.
- **Confidence**: emerging
- **Quote**: "Run the routine in the cloud (opens in new tab) so it keeps running when the owner's laptop is closed."
- **Our assessment**: Practical operational advice. Note terminology drift: the article says "scheduled tasks (formerly routines, in research preview)" and also still says "routine" and "Routines in Claude Tag".

### Claim 6: Ephemeral artifacts have recurring roles: hypothesis testing, temporary catch-all, review briefs, and "midputs"
- **Evidence**: Four examples: a rollout-time timeline whose hypothesis proved false after one refresh; community-event feedback gathered in one artifact overnight; review briefs discarded after merge; design-decision midputs.
- **Confidence**: anecdotal
- **Quote**: "Our user research (UXR) team calls the half-finished work Claude makes between the inputs and the outputs \"midputs.\""
- **Our assessment**: The midput framing (idea → prototype artifact → formal CR) is a useful name for an intermediate review surface. Review briefs "from first principles, for a reviewer who often has little or no context" are a specific code-review aid.

### Claim 7: A design-decisions artifact let an engineer review and overrule agent recommendations before implementation
- **Evidence**: Single engineer anecdote: every design decision on one page with description, diagram, example, and recommendation with evidence; the engineer overruled a couple and Claude then built it in the repo.
- **Confidence**: anecdotal
- **Quote**: "The next morning that engineer submitted their picks, overruled Claude on a couple, and Claude started building it in the repo."
- **Our assessment**: A concrete human-in-the-loop design-review pattern placed before code is written, comparable to plan review. N=1, no outcome measurement.

### Claim 8: Before discarding an ephemeral artifact, save its prompt or layout as a skill or move it into a permanent tool
- **Evidence**: Two examples: the design-decisions format saved as a rerunnable skill; a survey explorer's topic list and filters moved into the team's permanent research tool.
- **Confidence**: anecdotal
- **Quote**: "Before you let an ephemeral artifact go, check whether the prompt or the layout are worth keeping."
- **Our assessment**: Ties artifacts to the skills-extraction loop: one-off work becomes reusable procedure. Novel framing; a plausible habit, though no evidence on how often it pays off.

### Claim 9: Living examples: a tracker kept up to date by routines with logged changes, a Data Science dashboard on live connector data, and a personal review queue
- **Evidence**: Three team examples.
- **Confidence**: anecdotal
- **Quote**: "Routines in Claude Tag keep it up to date and we log each change, so we have a history of how things shift over time."
- **Our assessment**: The change log gives auditability for agent-maintained documents. The review queue (before/after states, UX-flow videos) shows artifacts as a per-person work surface.

## Concrete Artifacts

Comparison table (source: article, "Ask how long an artifact will stay relevant"):

```
             Ephemeral                               Living
Job          Supports one moment, like a meeting     Supports ongoing work, like a project or a product launch
             or review
Who opens it You and a few others, for that point    Someone comes back on an ongoing basis, even if only you
             in time
Data         A snapshot                              Live through Claude Data or refreshed by a routine,
                                                     with the last refresh time shown
Upkeep       None                                    A named owner, or a routine
Ends when    Someone has acted on it                 The initiative the artifact was supporting ends
Examples     Meeting brief or page, rollout          Program or project tracker, standing dashboard,
             timeline, review brief, mockup          reference page
```

Prompts (source: article, "Getting started"):

```
Make an artifact that shows [what you want to see].
```

```
Make an artifact my team can use daily. Pull live data from [connector], and show when the data was last refreshed.
```

## Cross-References

- **Corroborates**: `blog-anthropic-claude-code-artifacts.md` Claim 4 (publishes create versions at the same URL) and Claim 2 (connectors as session context); `blog-anthropic-claude-code-routines.md` Claim 1 (cloud execution removes the local-machine requirement), matching this article's "run in the cloud" advice.
- **Contradicts**: None found. (Apparent tension: the June note's Claim 6 says artifacts are private to the author by default and org-scoped; this article only adds per-viewer connector identity, which is complementary.)
- **Extends**: `blog-anthropic-claude-code-artifacts.md` (June product announcement) with a usage taxonomy, upkeep model, and salvage practice; `blog-anthropic-claude-code-routines.md` Claim 3 (scheduled cadences) by applying scheduled tasks to maintaining a published artifact. Related: `blog-anthropic-claude-code-skills-lessons.md` for the skills side; `docs-ghaw-artifacts-reference.md` is a different artifact concept and was not compared.
- **Novel**: The ephemeral/living taxonomy and "how long will this stay relevant?" test; the "midput" term; per-viewer connector calls; 100MB default stored-data cap; the save-the-prompt-as-a-skill-before-discarding practice; the terminology change from "routines" to "scheduled tasks".

## Guide Impact

- **Chapter 01 (Daily Workflows)**: Add the ephemeral-vs-living triage question and the midput/design-decisions-before-implementation pattern as a daily workflow, citing this note's Claims 1, 6, 7.
- **Chapter 02 (Harness Engineering)**: Add the habit of harvesting a one-off artifact's prompt/layout into a skill (Claim 8), and note scheduled-task upkeep with logged changes (Claims 5, 9).
- **Chapter 04 (Team Collaboration)**: Add living artifacts (tracker, dashboard) with a named owner or routine as a shared source of truth, plus per-viewer connector permissions (Claim 4). Keep confidence "emerging"; evidence is first-party anecdote.

## Extraction Notes

- The page was read in full via the raw HTML (the fetch summarizer was not verbatim); quotes were copied from the extracted page text. Article links ("opens in new tab") point to Claude docs pages for artifacts, connectors, and scheduled tasks and were not followed.
- Product names in the article (Claude Tag, Claude Data, Claude Meetings beta) are mentioned only in passing; no details were given.
- The source has no metrics, so all confidence ratings are anecdotal or emerging.
