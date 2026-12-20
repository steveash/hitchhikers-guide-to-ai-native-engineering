---
source_url: https://simonwillison.net/2026/Dec/15/fly-sprites-datasette-agent/
source_type: blog-post
title: "Using Fly Sprites as a sandboxed code execution environment for Datasette Agent (Advent Day 15)"
author: Simon Willison
date_published: 2026-12-15
date_extracted: 2026-12-20
last_checked: 2026-12-20
status: current
confidence_overall: anecdotal
issue: "#5772"
---

# Using Fly Sprites as a sandboxed code execution environment for Datasette Agent (Advent Day 15)

> Short link post announcing `datasette-agent-sandbox-sprites`, the first backend for a planned general `datasette-agent-sandbox` abstraction, motivated by data import and cleanup tasks that SQL alone cannot express.

## Source Context

- **Type**: blog-post (short link post; the substance is a demo video at datasette.io/videos/day-15-fly-sprites, which was not transcribed)
- **Author credibility**: Simon Willison, creator of Datasette and the `llm` CLI, and author of both Datasette Agent sandbox plugins. First-party. He discloses that Fly.io has sponsored his work in the past but says he was not compensated for this video.
- **Scope**: About 100 words of text. Covers the motivation (sandboxed code execution for Datasette Agent), the Sprites 2.0 release context, and the plugin/abstraction relationship. Does NOT cover the abstraction's interface contract, security model, costs, or any evaluation. Those would be in the video or the GitHub repos, which were not read.

## Extracted Claims

### Claim 1: Datasette Agent needs sandboxed code execution for tasks SQL cannot express, such as importing arbitrary data and data cleanup
- **Evidence**: Author's stated motivation; no demonstration in the text (the video is not transcribed).
- **Confidence**: anecdotal
- **Quote**: "I've been looking for ways to add sandboxed code execution to Datasette Agent, to support things like importing arbitrary data and running data cleanup operations that can't be expressed using just SQL queries."
- **Our assessment**: This is a concrete use-case justification: a read-only SQL agent (see the write-SQL and micropython notes) hits a ceiling on messy ingestion and transformation work, and code execution is the escape hatch. It is stated, not measured.

### Claim 2: Sandbox backends are intended to be pluggable behind a general `datasette-agent-sandbox` abstraction, with Sprites as the first backend
- **Evidence**: Author's statement; two GitHub repos are linked (`datasette/datasette-agent-sandbox`, `datasette/datasette-agent-sandbox-sprites`). The repos were not inspected, so the interface contract is unknown.
- **Confidence**: emerging (planned design, one backend so far)
- **Quote**: "Today's video is a demo of the brand new datasette-agent-sandbox-sprites plugin, the first backend for my planned general datasette-agent-sandbox abstraction."
- **Our assessment**: The architecture point is that sandboxing is a swappable capability. The earlier `datasette-agent-sprites` (remote) and `datasette-agent-micropython` (local WASM) were two independent plugins. This post signals consolidating them behind one interface. The word "planned" means the abstraction is not yet proven.

### Claim 3: Fly.io released Sprites 2.0, an upgrade to its Sprites sandboxing product, on the day of the post
- **Evidence**: Author's statement, linking Fly's own announcement (fly.io/blog/sprites-2/, not read) and his January 2026 post on Sprites.
- **Confidence**: settled (the release itself; its contents are not described here)
- **Quote**: "Fly.io released Sprites 2.0 today - the upgraded version of their Sprites sandboxing product, which I first wrote about back in January."
- **Our assessment**: This gives release context only. No Sprites 2.0 features are described in this post.

### Claim 4: The author separates sponsorship from endorsement
- **Evidence**: Explicit disclaimer on the page.
- **Confidence**: settled (as a disclosure)
- **Quote**: "Fly.io have sponsored my work in the past, but I am independently excited about Sprites and have not been compensated for this video. I don't do sponsored content."
- **Our assessment**: Relevant for weighing the enthusiasm. A past sponsorship relationship exists, and readers should read the praise with that in mind.

## Concrete Artifacts

No code or config in the post text. Linked resources:

```
Plugin (Sprites backend):  https://github.com/datasette/datasette-agent-sandbox-sprites
Abstraction (planned):     https://github.com/datasette/datasette-agent-sandbox
Sprites 2.0 announcement:  https://fly.io/blog/sprites-2/
Demo video:                https://datasette.io/videos/day-15-fly-sprites
(Attribution: links extracted from simonwillison.net/2026/Dec/15/fly-sprites-datasette-agent/)
```

## Cross-References

- **Corroborates**:
  - `blog-simonwillison-datasette-agent.md` Claim 5 (plugin-based extensibility) and Claim 6 (Fly Sprites code execution shipped as one of three launch plugins). This post shows that plugin continuing to evolve.
- **Contradicts**: None identified.
- **Extends**:
  - `blog-simonwillison-datasette-agent-micropython.md`, which treats `datasette-agent-sprites` as the remote sibling of the local WASM backend and notes that no source covered it in depth. This post adds that the two are heading toward a shared `datasette-agent-sandbox` interface. The micropython note's framing ("embedded vs. remote") now looks like a pair of backends rather than separate designs.
- **Novel**: The planned `datasette-agent-sandbox` backend-abstraction, and the stated use case (data import/cleanup beyond SQL). Little else; the post is thin.

## Guide Impact

- **Chapter 04 (sandboxed agent code execution)**: At most a one-line addition to any existing Datasette Agent sandbox example: sandbox backends (local WASM, remote Sprites) are being put behind a single pluggable interface. Do not cite the interface's design until the repo contract is mined. Confidence is low, so this should not carry a claim by itself.

## Extraction Notes

- The page was read in full (about 100 words). The video was not transcribed and the linked repos and the Fly.io Sprites 2.0 post were not followed, so the abstraction's contract and the remote-vs-local tradeoffs asked about in triage are not answered here. A follow-up on the `datasette-agent-sandbox` README would be the better source.
- Quotes were taken from the raw page HTML (tags stripped), not from a summarizer, and are verbatim.
- Cross-reference claim numbers were checked against headings in `blog-simonwillison-datasette-agent.md` (Claim 5 at line 113, Claim 6 at line 131).
