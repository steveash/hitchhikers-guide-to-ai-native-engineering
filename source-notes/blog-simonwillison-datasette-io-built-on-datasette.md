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

> A one-paragraph link post that points to a video transcript page. The page shows a single long-running Claude Code thread, backed by a `video-transcript-page` skill built by iterating, which produces each transcript page end to end and asks for human approval before it commits and deploys.

## Source Context

- **Type**: blog-post (link post to a video transcript page on datasette.io)
- **Author credibility**: Simon Willison, creator of Datasette and a prolific practitioner and commentator on LLM tooling. Everything below is his first-party account of his own site.
- **Scope**: The blog post is one paragraph. The substance is on the linked transcript page https://datasette.io/videos/day-19-how-datasette-io-works ("Transcript of this video (7:56), day 19 of Datasette Advent 2026."). I fetched that page's full HTML on 2026-12-27 and quote from it verbatim below. The site architecture (Baked Data, Fly.io deploy) is background. The AI-engineering content is the transcript-page workflow from 5:05 onward.

## Extracted Claims

### Claim 1: Claude Code and MacWhisper are used to construct the video transcript pages on datasette.io
- **Evidence**: The author's first-party statement in the blog post. The post itself contains no prompts, metrics or failure data.
- **Confidence**: anecdotal
- **Quote**: "how the video transcript pages are constructed using MacWhisper and Claude Code" (blog post, only paragraph)
- **Our assessment**: Credible but unquantified. The post only confirms which tools are used. Claims 2–5 carry the detail, from the linked page.

### Claim 2: The transcript pages are "almost entirely" built by Claude Code from reviewed subtitles plus video snapshots, and stored as Markdown files with YAML front matter
- **Evidence**: The author describes his own repository and shows an example file in the video (transcript section "5:40 A transcript as a Markdown file").
- **Confidence**: anecdotal
- **Quote**: "And the secret behind these is that they are almost entirely built for me by Claude Code, based on the YouTube subtitles, which I've already reviewed, and taking snapshots of that video to help illustrate the transcript." (transcript page, after "5:05 A video page")
- **Our assessment**: The output format is plain text in the repo ("each one of them is a Markdown file"), so every page the agent produces can be diffed and reviewed like code. The human has already reviewed the input (the subtitles), which limits what the agent can get wrong.

### Claim 3: One long-running Claude Code thread built every video, and the per-video instruction is now a single sentence; the thread runs the whole pipeline and stops for approval before commit and deploy
- **Evidence**: The author's description, plus an on-screen agent prompt and the author's reply, shown in the video (transcript sections "6:15" and "6:35 Approving the commit").
- **Confidence**: anecdotal
- **Quote**: "I've actually got a single long-running thread for that Advent calendar. And because this one thread has built all of these videos, I'm now at a point where I can literally say to it, \"New video, check my blog's Atom feed and do your thing.\"" (transcript page, after "5:40")
- **Quote**: "it even shows me a local preview here so I can approve it before it goes ahead and commits and then publishes that to datasette.io." (transcript page, before "6:35")
- **Quote**: "See, it says, \"Want me to commit the day 18 calendar entry and transcript and push them to main, which deploys datasette.io?\" I said yes, and it did that work for me." (transcript page, before "6:35")
- **Our assessment**: The human gate sits at a single point, before the irreversible step (push to main triggers the deploy). Everything upstream (fetch, download, frame extraction, assembly, local preview) runs unattended. Part of the short prompt's effectiveness comes from accumulated thread context ("because this one thread has built all of these videos"), not only from the skill. The source does not say how the thread survives compaction or restarts.

### Claim 4: The workflow works well partly because the author iterated on it first and then captured it as a reusable skill (`video-transcript-page`)
- **Evidence**: The author's own attribution. The skill file is shown in the video (transcript section "6:50 The video-transcript-page skill"), but its contents are not reproduced on the page.
- **Confidence**: anecdotal
- **Quote**: "Part of the reason this works so well is that I iterated on it quite a bit at first and used that to build a Claude skill. And here's that Claude skill here. This is a skill called video-transcript-page, and it turns YouTube videos into readable HTML pages with a whole bunch of guidelines about how to do that, where to put the folders, which files to read in." (transcript page, before "6:50")
- **Our assessment**: This is a practitioner instance of the pattern of iterating interactively first and then codifying the procedure as a skill. The skill holds layout and file-location conventions ("where to put the folders, which files to read in"). The author relies on the model's general tool knowledge for the mechanics (Claim 5).

### Claim 5: The model's own tool knowledge (yt-dlp, FFmpeg) and video understanding do the mechanics, and aligning to a MacWhisper transcript fixes spellings
- **Evidence**: The author's description. There is no failure rate or count of corrections.
- **Confidence**: anecdotal
- **Quote**: "But really here I'm taking advantage of the fact that Claude Fable 5.2 is excellent at video understanding. It knows how to use FFmpeg. It knows how to use yt-dlp to download a video, can then use FFmpeg to split that into different thumbnails. And it can align that with a transcript that I create using MacWhisper to make sure that it's got the correct spelling of everything." (transcript page, after "6:50")
- **Quote**: "It'll even sometimes say, \"Hey, you've got a typo in the blog entry about this, but I fixed that for you in the transcript.\"" (transcript page, after "6:50")
- **Our assessment**: The model is named (Claude Fable 5.2). Using two transcripts, YouTube subtitles plus MacWhisper, gives the agent a cross-check. The source also shows a side effect: the agent spots errors in neighbouring human-written content (the blog entry).

### Claim 6: The author trusts the output because it comes from his own spoken words, which leaves "very few opportunities to hallucinate"
- **Evidence**: The author's reasoning. There is no measured error rate.
- **Confidence**: anecdotal
- **Quote**: "And I feel confident in the content because the content comes from the transcript, which comes from the words that I've said out loud myself. So it has very few opportunities to hallucinate details or put words in my mouth that I didn't say at all." (transcript page, closing section)
- **Our assessment**: This is a grounding argument: restrict the agent to transforming source material the human has already vetted, not generating new claims. It is plausible, but the source offers no verification data. The approval gate in Claim 3 is the actual safety net.

### Claim 7: datasette.io uses the Baked Data pattern, and its deploy runs a `datasette --get` smoke-test script before publishing to Fly.io
- **Evidence**: The author describes his public repo (simonw/datasette.io) and shows its GitHub Actions workflow and scripts (transcript sections "1:25" to "2:45").
- **Confidence**: anecdotal (background, not AI-specific)
- **Quote**: "The key idea is that the data behind the site, in our case that's SQLite databases, is deployed alongside the application code itself." (transcript page, before "1:25")
- **Quote**: "The test script runs a bunch of tests using the datasette --get option." (transcript page, before "2:25")
- **Our assessment**: Background. Agent-pushed changes go through the same `scripts/test.sh` soundness check as human changes before deploy, so an agent-built page that breaks the site would be caught before publishing. The source does not say this explicitly; it is our inference.

## Concrete Artifacts

```
Source post text (simonwillison.net, 2026-12-19), verbatim:
"A behind-the-scenes look at how datasette.io runs on top of Datasette, how the new Advent calendar works, and how the video transcript pages are constructed using MacWhisper and Claude Code."
```

```
Per-video prompt to the long-running Claude Code thread (datasette.io transcript page, section "6:15"), verbatim:
"New video, check my blog's Atom feed and do your thing."
```

```
Agent's approval request before deploy (datasette.io transcript page, before "6:35"), verbatim as quoted by the author:
"Want me to commit the day 18 calendar entry and transcript and push them to main, which deploys datasette.io?"
```

```
Pipeline steps as listed by the author (datasette.io transcript page, before "6:35"), verbatim:
"fetch the latest YouTube URL from my blog, download that video, turn that video into thumbnails so it can identify which of those is the best candidate for those illustrations, extract the transcript from YouTube, put everything together, and it even shows me a local preview here so I can approve it before it goes ahead and commits and then publishes that to datasette.io."
```

Skill name: `video-transcript-page`. The page does not reproduce the skill body.

## Cross-References

- **Corroborates / extends**: `blog-simonwillison-datasette-blog-codex-session.md`. It covers the same repository (simonw/datasette.io), built with a different agent (Codex Desktop):
  - Its **Claim 6** (Codex "ran the project's test suite (scripts/test.sh) repeatedly as a verification mechanism") refers to the same `scripts/test.sh` that this source describes as running "a bunch of tests using the datasette --get option" (our Claim 7).
  - Its **Claim 8** (blog infrastructure "built in a single Codex Desktop session", including the `/blog/YYYY/...` entry pages) is the feature whose result this video walks through. The video shows the template filename "blog/{yyyy}/{slug}.html" (before "3:50"), and the template runs a query "selecting * from blog_posts where year = :year and slug = :slug" (before "4:00").
  - Both sources show the same author keeping one long continuous agent session per project. In that note it is a single Codex session; here it is "a single long-running thread" in Claude Code (our Claim 3). The two notes differ in the human gate. The Codex note's Claim 8 describes the developer "reviewing output" throughout. This source gates once, at commit and deploy.
- **Corroborates**: `blog-anthropic-claude-oncall-cicd.md` **Claim 10** (a 617-line investigation skill "the author built by having Claude turn a real troubleshooting session into a reusable file"). It shows the same iterate-then-codify path as our Claim 4, in a different domain (incident investigation versus content publishing).
- **Corroborates**: `blog-anthropic-albert-cowork-bd-scale.md` **Claim 9** (team advice includes "keeping a human on every send"). It is the same pattern as our Claim 3: the agent drafts and a human approves before the outward-facing action. Here the action is a push that deploys a public site; there it is outbound email.
- **Extends**: `blog-simonwillison-datasette-agent.md` and `blog-simonwillison-datasette-lite-service-workers.md` are in the same Datasette ecosystem but on different topics. They have no claim-level overlap.
- **Contradicts**: None found. No contradiction issue filed.
- **Novel**: The "Baked Data" pattern appears in no other source note (grep of `source-notes/` for "Baked Data" returns only this note). The specific combination is also new to the corpus: a long-running single thread whose accumulated context reduces the per-task prompt to one sentence, together with a skill and a single pre-deploy approval gate. The individual parts (skills from iteration, human approval gates) are already covered by the notes above.

## Guide Impact

- **guide/harness.md → "Commands and Skills for Recurring Workflows"**: The "Create one when" list is currently tagged `[editorial]` only. Recommend adding this source as an `[anecdotal]` citation next to it. Claim 4 supports packaging a workflow as a skill after repeated interactive iteration. Claim 3 supports the bullet "You want pause points for human approval between steps". The approval gate comes before the irreversible push and deploy. This is a supporting citation only. The source does not justify changing the recommendation.
- **guide/ref-claude-code.md**: No change recommended. The source describes no Claude Code feature behaviour (no settings, hooks or permission configuration) beyond the facts that a skill exists and that a long thread was reused.

## Extraction Notes

- The blog post is a single paragraph. I followed its one substantive link (the datasette.io transcript page). On rework I fetched that page's raw HTML directly and extracted the text, so every quote from it is verbatim, taken from the published transcript. A previous version of this note relied on a summarizing fetch tool and marked those details unverified. Those details are now replaced by direct quotes, and the earlier unsupported `settled` grade on Baked Data is downgraded to `anecdotal`.
- I did not watch the video itself. The quotes are from the transcript page that the author says Claude Code generated from his reviewed subtitles, so the wording comes from the author's speech as transcribed. The `video-transcript-page` skill body is shown on screen in the video but not in the transcript, so its contents are not extracted.
- Overall value is low to moderate. The source is a concrete single-practitioner workflow with no metrics.
