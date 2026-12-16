---
source_url: https://simonwillison.net/2026/Dec/11/adding-graphql-support-to-datasette/
source_type: blog-post
title: "Adding GraphQL support to Datasette, and assembling queries with Datasette Agent (Advent Day 11)"
author: Simon Willison
date_published: 2026-12-11
date_extracted: 2026-12-16
last_checked: 2026-12-16
status: current
confidence_overall: anecdotal
issue: "#5650"
---

# Adding GraphQL support to Datasette, and assembling queries with Datasette Agent (Advent Day 11)

> A short link post announcing that datasette-graphql 3.2a0 integrates with Datasette Agent so an LLM can help construct GraphQL queries; the substance is a YouTube demo, so the text supports only thin, anecdotal claims.

## Source Context

- **Type**: blog-post (link post for a YouTube video; part of the "Datasette Advent 2026" series, Day 11)
- **Author credibility**: Simon Willison is the creator of Datasette and the primary developer of Datasette Agent and datasette-graphql. First-party authority on the feature; no independent evidence.
- **Scope**: Covers one sentence of description for the datasette-graphql plugin, the 3.2a0 release adding Datasette Agent support, and a teaser about a GPT-6.3 Astra moment in the video. Does NOT cover how the agent integration works (tools exposed, schema introspection, permissions), nor any metrics. The video content was not readable by the Miner; only the post text and link targets were extracted.

## Extracted Claims

### Claim 1: datasette-graphql 3.2a0 adds Datasette Agent support, giving AI assistance in constructing GraphQL queries
- **Evidence**: First-party release announcement linking to the GitHub 3.2a0 release tag and a demo video. No transcript, code, or metrics in the post text.
- **Confidence**: anecdotal
- **Quote**: "The latest release of that plugin adds support for Datasette Agent"
- **Our assessment**: Credible as a feature statement (author owns both projects), but it is a plugin release note. It shows Datasette Agent being extended by third-party-style plugins to target another query language, not a new agent pattern. The post gives no detail on which tools the agent gets.

### Claim 2: The purpose of the integration is AI assistance in constructing GraphQL queries over SQLite data
- **Evidence**: Single-sentence description; demonstrated only in the video.
- **Confidence**: anecdotal
- **Quote**: "so you can get AI assistance constructing your GraphQL queries."
- **Our assessment**: Fits the established "agent as query builder over structured data" use in earlier Datasette Agent notes. Whether GraphQL is a better target than SQL for agent query construction is not argued here.

### Claim 3: In the demo, GPT-6.3 Astra found a creative workaround for the author's mistakenly denormalized pelican data
- **Evidence**: Anecdote in the video, only teased in the text.
- **Confidence**: anecdotal
- **Quote**: "a moment where the new GPT-6.3 Astra comes up with a creative workaround for my mistakenly denormalized pelican data."
- **Our assessment**: Interesting as a hint that the model compensated for a flawed schema, but without the video transcript or the workaround itself it cannot be assessed. Not usable as evidence.

## Concrete Artifacts

None in the post text. Referenced (not extracted): YouTube demo (youtube.com/watch?v=3t8vW4eu6eM), github.com/simonw/datasette-graphql release 3.2a0, agent.datasette.io.

## Cross-References

- **Corroborates**: `blog-simonwillison-datasette-agent.md` (Datasette Agent as an extensible, plugin-driven assistant over SQLite data) — this post is one more plugin integration.
- **Contradicts**: None.
- **Extends**: `blog-simonwillison-datasette-agent-write-sql.md` and `blog-simonwillison-datasette-agent-askuser.md` (Datasette Agent tool/approval notes) only in showing a further query-language target; nothing about approval or permissions is stated here.
- **Related**: `blog-simonwillison-gpt63-astra.md` (same-day post on GPT-6.3 Astra, the model used in the demo).
- **Novel**: Only the fact that datasette-graphql 3.2a0 exists with Datasette Agent support. No new pattern.

## Guide Impact

- **No chapter change recommended.** The text supports no claim beyond a plugin release. If the guide's Datasette Agent coverage lists integrations, this could be a one-line mention (datasette-graphql 3.2a0), but it should not be cited as evidence for any practice.

## Extraction Notes

- Fetched the post page only; it is a very short link post. The YouTube video was not viewed or transcribed, so any claims about the demo's content (including the Astra workaround) are unverified.
- Per Prospector triage, "no new pattern" was an expected valid outcome; the note is deliberately thin rather than padded.
