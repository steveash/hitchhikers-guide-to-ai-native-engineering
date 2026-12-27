---
source_url: https://simonwillison.net/2026/Dec/19/datasette-io/
source_type: blog-post
title: "How datasette.io (and the Datasette advent calendar) are built on top of Datasette (Advent Day 19)"
author: Simon Willison
date_published: 2026-12-19
date_extracted: 2026-12-27
last_checked: 2026-12-27
status: current
confidence_overall: anecdotal
issue: "#5902"
---

# How datasette.io (and the Datasette advent calendar) are built on top of Datasette (Advent Day 19)

> A thin link post pointing to a video whose transcript pages are built largely by a long-running Claude Code thread plus a reusable skill; the post itself carries almost no detail.

## Source Context

- **Type**: blog-post (link post to a video page on datasette.io)
- **Author credibility**: Simon Willison, Datasette creator and prolific practitioner-commentator on LLM tooling.
- **Scope**: The blog post is one paragraph. The substance is on the linked page https://datasette.io/videos/day-19-how-datasette-io-works (followed once). Site architecture (Baked Data, Fly.io deploy) is background, not AI-engineering content.

## Extracted Claims

### Claim 1: Claude Code and MacWhisper are used to construct the video transcript pages on datasette.io
- **Evidence**: Author's first-party statement; no prompts, metrics or failure data in the post.
- **Confidence**: anecdotal
- **Quote**: "how the video transcript pages are constructed using MacWhisper and Claude Code"
- **Our assessment**: Credible but unquantified. Only confirms the tools used.

### Claim 2: datasette.io uses the Baked Data pattern (data shipped with the application code)
- **Evidence**: The post links to the author's 2021 "Baked Data" post and the simonw/datasette.io repo; the linked video page describes SQLite databases deployed alongside the code (paraphrased from a fetched summary of that page, not verified verbatim).
- **Confidence**: settled (the author's own pattern, long established)
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Background only. Relevant to agents because static, build-time data is easy for an agent to inspect and test.

### Claim 3 (from linked page, unverified wording): A single long-running Claude Code thread plus a `video-transcript-page` skill handles each new video end to end
- **Evidence**: Per the linked page as summarized by a fetch tool: Claude Code checks the blog's Atom feed, downloads the video (yt-dlp), extracts frames (FFmpeg), aligns the transcript with frames to check spelling, shows a local preview, and asks approval before commit/publish. Not read verbatim; verify against the page before relying on details.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: A concrete reusable pattern: encode page-building guidelines as a skill, keep a human approval gate before publishing, and ground generated content in the author's own spoken words to limit hallucination.

## Concrete Artifacts

```
Source post text (simonwillison.net, 2026-12-19):
"A behind-the-scenes look at how datasette.io runs on top of Datasette, how the new Advent calendar works, and how the video transcript pages are constructed using MacWhisper and Claude Code."
```

Workflow (paraphrased from linked page, unverified): new video -> Claude Code reads Atom feed -> yt-dlp download -> FFmpeg frames/thumbnails -> transcript (MacWhisper/YouTube subtitles) aligned to frames -> Markdown file with YAML front matter in `videos/` -> local preview -> human approval -> commit/publish via GitHub Actions + `datasette publish fly`.

## Cross-References

- **Corroborates**: None verified at claim level.
- **Contradicts**: None.
- **Extends**: `blog-simonwillison-datasette-agent.md` and `blog-simonwillison-datasette-lite-service-workers.md` (same Datasette ecosystem, different topics).
- **Novel**: Claude Code skill used for a repeatable content-publishing workflow with an approval gate; "Baked Data" is not otherwise covered in the corpus.

## Guide Impact

- **ref-claude-code.md**: Optionally cite as a small anecdotal example of a skill (`video-transcript-page`) driving a repeatable publishing task with human approval before commit. Too thin to change recommendations.
- **harness.md**: No change recommended.

## Extraction Notes

- The blog post is a single paragraph; I followed the one substantive link (the datasette.io video page). That page was only accessible via a summarizing fetch tool, so its details are paraphrased and flagged unverified; the only verbatim quotes are from the blog post itself. Video content/transcript was not watched. Overall low value, as the Prospector expected.
