---
source_url: https://simonwillison.net/2026/Dec/29/advent-calendar-retrospective/
source_type: blog-post
title: "Datasette video advent calendar retrospective"
author: "Simon Willison"
date_published: 2026-12-29
date_extracted: 2027-01-02
last_checked: 2027-01-02
status: current
confidence_overall: anecdotal
issue: "#5980"
---

# Datasette video advent calendar retrospective

> Willison's retrospective on producing 25 short Datasette demo videos in December 2026 documents a concrete non-code agent workflow: coding agents editing video from an MP4 plus SRT transcript, one long-running session carrying feedback across videos, an annotated-transcript pipeline later extracted into a skill, and an agent recovering a crashed app's lost recording.

## Source Context

- **Type**: blog-post (personal blog, published 29 Dec 2026)
- **Author credibility**: Simon Willison, creator of Datasette and a prolific first-hand documenter of coding-agent workflows. Here he is the sole practitioner reporting on his own project.
- **Scope**: Covers project goals, Descript recording/editing flow, agent-based video editing, annotated transcript pages, a crash recovery, view counts and lessons. Single-author anecdote: no controlled comparison of agent vs manual editing, and the quality judgement ("comparable (if not slightly better)") is self-assessed by a self-described video-editing novice.

## Extracted Claims

### Claim 1: Coding agents (Codex, Claude Code) can edit video from an MP4 plus SRT transcript, with quality comparable to a novice's manual editing
- **Evidence**: Author's own last few videos of the series were edited this way; no side-by-side measurement.
- **Confidence**: anecdotal
- **Quote**: "My last few videos were edited entirely by those models, and since I’m not at all experienced at video editing they did a comparable (if not slightly better) job than my own hand-editing."
- **Our assessment**: Plausible, but the baseline is a self-declared novice, so it shows agents clear a low bar, not that they match skilled editors. Useful as evidence that non-code media work is viable in the agent loop.

### Claim 2: Different models reach the same video-editing result through different perception channels
- **Evidence**: Author's description of two models: one takes audio input and a video-understanding skill fed by frames; the other takes no audio but uses waveform images as vision input and code-based audio analysis. Both use ffmpeg and contact sheets.
- **Confidence**: anecdotal
- **Quote**: "Claude Opus 5.6 doesn’t accept audio input, but it can still do a surprisingly good job of editing. It can generate waveform images and use them as vision input, and also runs all sorts of code snippets to analyze the audio."
- **Our assessment**: Reusable lesson: when a model lacks a modality, agents compensate by converting it (audio to waveform image, video to contact-sheet grid) using ordinary tools. Model capability gaps are partly closable by tool use.

### Claim 3: Contact sheets (grids of frames as one image) are an efficient way for agents to understand video layout
- **Evidence**: Stated as observed behavior of both models.
- **Confidence**: anecdotal
- **Quote**: "Both models are skilled at using ffmpeg. They make frequent use of contact sheets, creating a grid of frames as a single image to efficiently understand the layout of the videos."
- **Our assessment**: A generalizable context-efficiency trick: pack many frames into one image to save vision tokens/turns. Observed, not measured.

### Claim 4: Consistency across a series came from one long-running conversation, not from a prompt
- **Evidence**: Author used one session over the month, giving feedback on early edits and later saying e.g. "edit day 23".
- **Confidence**: anecdotal
- **Quote**: "I didn’t use a single prompt for this. Instead, I had a long running conversation that I used to edit multiple videos over the course of the month."
- **Our assessment**: A genuine counterpoint to the "fresh short sessions" orthodoxy: accumulated in-session feedback acted as implicit preferences memory. Risks not discussed (context bloat, compaction losing feedback). The same author later distilled a pattern into a skill (Claim 6), suggesting durable artifacts remain the better long-term home.

### Claim 5: A minimal, convention-based prompt suffices when the agent has accumulated context
- **Evidence**: The first Codex edit prompt is quoted in full; later prompts were just "edit dayN" with files found by directory convention.
- **Confidence**: anecdotal
- **Quote**: "I provided feedback on earlier edits, which meant that for later edits I could just say e.g. “edit day 23” and it would know to look in ~/Dropbox/Presentations/2026/advent/day23 for the .mp4 and .srt files"
- **Our assessment**: Predictable directory layout plus session memory let the prompt shrink to a few words. The first-use prompt front-loads the tricky bits (false starts, desktop switch), which is the human guidance that matters.

### Claim 6: A repeated agent session can be extracted into a reusable skill
- **Evidence**: Author had Claude Code extract the annotated-transcript pattern into `video-transcript-page` SKILL.md (linked to GitHub).
- **Confidence**: anecdotal
- **Quote**: "I eventually had Claude Code extract this pattern into a [video-transcript-page skill]."
- **Our assessment**: Concrete example of the "do it interactively several times, then have the agent write the skill" loop, applied to non-code content. The SKILL.md itself was not read for this note.

### Claim 7: Building pages from the speaker's own transcript avoids sloppy AI prose
- **Evidence**: Pipeline uses lightly edited transcript words plus selected frames, rather than generated text.
- **Confidence**: anecdotal
- **Quote**: "Something I like about this flow is that it mostly avoids the risk of sloppy AI-generated prose, because the words that appear on the page are a lightly edited version of what I said out loud while I was recording the video."
- **Our assessment**: A design principle worth recording: constrain the agent to assemble and lightly edit human-authored source material instead of generating prose. Limits the quality risk by construction.

### Claim 8: A preview server in the loop gives cheap human review before publishing
- **Evidence**: Author had Claude run a preview server, asked for few changes, and changes carried to later pages through the shared session.
- **Confidence**: anecdotal
- **Quote**: "I had Claude run a preview server so I could review each transcript before publishing it."
- **Our assessment**: Human-in-the-loop review at the artifact level (rendered page) rather than the diff level; fits publishing workflows.

### Claim 9: An agent recovered a lost screen recording from an app cache after a crash
- **Evidence**: Author pasted a screenshot and a two-sentence prompt; the agent located the raw files and then built the final edit from them. The outcome is stated without detail of the cache structure.
- **Confidence**: anecdotal
- **Quote**: "Claude found and recovered the original video files, and I then had it construct the final edit from those raw files alone."
- **Our assessment**: Good example of agents doing opportunistic forensic work on an opaque app's filesystem. Caveat: it worked once for one app; agents poking around application caches is also a risk surface (unrequested filesystem access).

### Claim 10: Recording strategy shapes how editable the result is (single take with silent gaps)
- **Evidence**: Author's process, with 15-20 minutes of footage typically cut by deleting repeats.
- **Confidence**: anecdotal
- **Quote**: "I found editing that down through deleting repeated sections to be much quicker than trying to build an edit by pasting together clips."
- **Our assessment**: Transferable input-shaping idea: record so the agent's job is deletion, guided by a transcript, rather than composition. Not AI-specific in origin.

### Claim 11: Throughput and reach figures are modest and not a controlled result
- **Evidence**: Reported numbers; 22 videos by the author, 3 by Alex Garcia.
- **Confidence**: anecdotal
- **Quote**: "I have a great flow now for putting together a usable edited video, taking as little as half an hour for five minutes of content."
- **Our assessment**: Only one throughput figure, with no pre-agent baseline. Views: 20,164 total, mean 807, median 647 (see "By the numbers"). Do not cite as productivity evidence.

### Claim 12: Bundling many large launches into a fixed-deadline series drowned them out, but artificial deadlines got work shipped
- **Evidence**: Ten major features launched inside the series; author compares to OpenAI's 2024 12-days promotion.
- **Confidence**: anecdotal
- **Quote**: "The above ten projects were all completed in December, using the advent calendar videos as artificial deadlines to help get them over the hump."
- **Our assessment**: Tangential to agent engineering; relevant only as a note on deadline-driven shipping. Low priority.

## Concrete Artifacts

First Codex video-edit prompt (from the post):

```
In ~/Dropbox/Presentations/2026/advent/day15 edit Day 15 Fly Sprites.mp4 - use the .srt to help start the process

This is going to be a tricky edit because I messed up at one point and had to re-do a lengthy segment - there are a bunch of false starts, and there's even a bit where I switch desktop and switch back again
```

Annotated-transcript kickoff prompt (from the post):

```
Try using yt-dlp to get the best available English subtitles for the most recent video

Then fetch the video file itself

Then attempt to assemble an HTML page version of the video where you combine the very lightly edited transcript interspersed with frames from the video which you identify - use your judgement for how many frames, I'm thinking less than 20 (maybe even less than 12)
```

Crash-recovery prompt (from the post):

```
Descript just appeared to lose my screen recording - that black should be what I saw on screen

I need you to dig around in the Descript cache and see if you can recover the lost data
```

Workflow summary (paraphrased from the post's flow): record single take, Descript Studio Sound, export MP4, MacWhisper to SRT, agent edits video from MP4+SRT, upload to private YouTube with SRT for final preview; annotated page via yt-dlp/local MP4+SRT, frames selection, local preview server, then `video-transcript-page` skill.

## Cross-References

- **Corroborates**: `blog-simonwillison-astra-is-a-beast-video-3d.md` Claim 1 (agent builds video via code plus existing tools rather than a dedicated video model) — both show agents doing media work by orchestrating ordinary tooling such as ffmpeg.
- **Extends**: `blog-simonwillison-shot-scraper-video.md` — that note covers agents *recording* demo videos (Claim 1, Claim 4); this one covers agents *editing and publishing* videos, and the same series includes a video on shot-scraper video (day 13, 1,625 views). Also extends `blog-anthropic-claude-code-skills-lessons.md` in spirit: a skill distilled from repeated sessions (see its skills-construction claims; not re-cited by number here).
- **Contradicts**: none found. Claim 4 (long-running session) sits in tension with advice elsewhere in the corpus to prefer fresh sessions, but it is a conditioning variable (series of similar tasks), so no contradiction issue was filed.
- **Novel**: agent video editing with model-dependent perception (audio vs frames/waveforms); contact-sheet technique; annotated-transcript pipeline constrained to the speaker's words; agent forensic recovery from a crashed app's cache.

## Guide Impact

- **Guide chapters on skills / reusable workflows**: add `video-transcript-page` as a worked example of extracting a skill from a repeated interactive session (Claim 6), non-code domain.
- **Guide chapters on context/session management**: note as a single-practitioner counterexample that one long-lived session carried feedback across a series of related tasks (Claim 4); flag as anecdotal and without compaction analysis.
- **Guide chapters on multimodal/tool use**: add the modality-substitution pattern (waveform images, contact sheets) from Claims 2-3.
- **Quality/verification**: Claim 7's "assemble from human-authored source rather than generate prose" as a risk-limiting design pattern.
- No chapter should cite the throughput or view figures as evidence of productivity.

## Extraction Notes

- Fetched the page HTML directly with curl and read the full post; quotes copied from that text (curly apostrophes preserved).
- The post's linked pages (SKILL.md, individual video pages) were not followed; the `video-transcript-page` skill contents are therefore not summarized.
- Claim 11's view-count figures are stated in the post's "By the numbers" section; the quote used is the throughput statement from "Project goals".
- Model names (GPT-6.3 Astra, Claude Opus 5.6) are as given in the post.
