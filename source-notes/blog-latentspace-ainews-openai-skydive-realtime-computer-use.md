---
source_url: https://latent.space/p/ainews-template-substack-style-6ccd999f58f86e89/
source_type: blog-post
title: "[AINews] OpenAI's Skydive makes for 10x-26x faster Realtime Computer Use"
author: swyx / Latent Space AINews (daily digest; editorial lead plus aggregated Twitter/Reddit recaps)
date_published: 2026-12-14
date_extracted: 2026-12-27
last_checked: 2026-12-27
status: current
confidence_overall: emerging
issue: "#5908"
---

# [AINews] OpenAI's Skydive makes for 10x-26x faster Realtime Computer Use

> OpenAI's Skydive replaces the screenshot-act-screenshot computer-use loop with a live desktop video stream plus audio tokens over WebRTC; the speedups (17x/26x, 11 min to ~2 min on OSWorld 2.1) are vendor-reported and the independent tests are mixed.

## Source Context

- **Type**: blog-post (AINews daily digest). Hand-written editorial lead by swyx, then an "AI Twitter Recap" with Skydive as the top story, then Reddit recaps. The page is about 35 minutes of reading; only the Skydive material and its context were extracted. The DeepSeek V4.1-Flash-1214, GPT-6.3 Astra and Reddit sections are mostly out of scope.
- **Author credibility**: swyx runs Latent Space and interviewed Ari Weinstein (OpenAI computer-use lead) at DevDay. The recap sections are aggregated tweets, so most claims are second-hand or vendor-reported.
- **Scope**: Covers the launch, architecture as described on the livestream and in tweets, vendor latency claims, two independent tests, reactions and same-day context. It does not cover the underlying OpenAI post, API availability, safety or permission model, or a measured accuracy comparison. The OpenAI launch post (https://openai.com/index/meet-skydive/) was not read; claims about it are as relayed by the digest.

## Extracted Claims

### Claim 1: The old computer-use loop is a serial screenshot, model, action, screenshot cycle, and Skydive replaces it with continuous perception
- **Evidence**: OpenAI's architecture diagram as described by swyx. No measurements for this claim itself.
- **Confidence**: emerging
- **Quote**: "The old computer use loop had to request a screenshot, send it to the model, take an action and ask for another screenshot to find out what happened."
- **Our assessment**: A clear statement of the structural latency source in step-based computer use. It is a design contrast from the vendor, not an independent finding.

### Claim 2: Skydive streams the entire desktop as live video and sends voice as audio tokens directly to the model
- **Evidence**: OpenAI diagram plus the livestream, relayed by swyx.
- **Confidence**: emerging
- **Quote**: "The entire desktop streams in as live video, and your voice goes straight into the model as audio tokens."
- **Our assessment**: This changes the harness unit from "step" to "stream". Context management practices built around screenshot pruning no longer map directly, and the digest gives no detail on how long-session context is managed.

### Claim 3: The model keeps watching while it acts, so it can start before the user finishes speaking and the user can interrupt mid-action
- **Evidence**: Product description from OpenAI and OpenAIDevs tweets; reactions from OpenAI staff (@reach_vb) and others.
- **Confidence**: emerging
- **Quote**: "The model keeps watching while it acts."
- **Our assessment**: The interaction shift is that human and agent share the same screen concurrently. The digest asks "What changes when you and the model can use the same Mac at the same time?" but does not answer it for conflicts such as the user and agent both clicking.

### Claim 4: Vendor-reported latency is 17x faster (Default) and 26x faster (Fastest) at the see-change-then-click step, and OSWorld 2.1 task time fell from about 11 minutes to about 2 at similar accuracy
- **Evidence**: OpenAI timing, relayed via @scaling01. The comparison is against the same model using existing ChatGPT computer use. No independent replication. The metric is the time for the model to see a screen change and click in response, not end-to-end task success.
- **Confidence**: anecdotal
- **Quote**: "Response time is 17× faster on the Default tier and 26× faster on the Fastest tier than the same model using existing ChatGPT computer use"
- **Our assessment**: Do not treat as established. "Similar accuracy" is unquantified in the digest. The headline title says "10x-26x" while the body's own phrasing is "17x" and "26x". The reaction-time metric is narrower than the OSWorld task-time figure.

### Claim 5: Even with a much faster model, remaining latency is bounded by the target application
- **Evidence**: Author caveat attached to the latency claim.
- **Confidence**: emerging
- **Quote**: "You still have to wait for the app to do its part."
- **Our assessment**: Consistent with the DevDay interview that remaining time is dominated by app response. It limits how much a faster perception loop can buy.

### Claim 6: Transport is WebRTC, with tuning claimed to beat human reaction time
- **Evidence**: Tweets from @juberti (a vendor engineer) citing a reaction-time test against a 273 ms human median, a piano demo, and @giffmana citing about 300 clicks per minute in fast mode. These are demos and tweets, not published methodology.
- **Confidence**: anecdotal
- **Quote**: "Transport is WebRTC"
- **Our assessment**: The architectural detail (a real-time media transport for an agent) is more interesting than the demos. The 300 clicks per minute figure shows capability, not task reliability.

### Claim 7: Skydive runs on a fast continuous-streaming model based on "6.1 Terra", rather than the strongest available model
- **Evidence**: Per the livestream, relayed in the recap.
- **Confidence**: emerging
- **Quote**: "Skydive runs on a fast continuous-streaming model based on 6.1 Terra."
- **Our assessment**: Suggests a speed-optimized tier is used for the perception-action loop. The digest says nothing about escalating to a stronger model for planning.

### Claim 8: Independent tests were mixed: impressive plays in a Minecraft livestream but being trapped at night, and uneven results in a live ThursdAI session
- **Evidence**: Vals AI Minecraft livestream; ThursdAI live session with Peter Gostev and Alex Volkov (wrong person picked at first, correct transcription 13 minutes later; opened Google for a GeoGuessr task; typed an answer into ElevenLabs to explain a drawing).
- **Confidence**: anecdotal
- **Quote**: "Later got spawn-trapped by mobs at night"
- **Our assessment**: Single live sessions, not benchmarks. They are the only independent evidence in the source and do not confirm or refute the speedup claims. Reliability, not speed, is the open question, which the digest also notes via @scaling01.

### Claim 9: Launch is macOS-only with region and plan limits
- **Evidence**: OpenAI, OpenAIDevs and docs, as relayed.
- **Confidence**: settled
- **Quote**: "macOS only."
- **Our assessment**: The source lists ChatGPT Pro outside the EEA, UK and Switzerland plus Business Premium everywhere, with Windows promised "soon". It limits near-term applicability for harness designers.

### Claim 10: Watching and interrupting a live agent is argued to improve discoverability, and Skydive sessions can be converted into reusable Codex skills
- **Evidence**: Opinions from @TheTuringPost and @nicdunz. No data.
- **Confidence**: anecdotal
- **Quote**: "Watching it work and interrupting"
- **Our assessment**: Speculative, but the "explore live, then codify as skill" workflow connects to existing skill-authoring guidance.

### Claim 11: Skeptics point to reliability, voice-first preference and regional limits, and note OpenAI staff are strongly positive
- **Evidence**: Tweets. @aidan_clark (OpenAI) says "Computer Use is effectively solved."; @teortaxesTex dislikes voice; @scaling01 points to reliability.
- **Confidence**: anecdotal
- **Quote**: "Computer Use is effectively solved."
- **Our assessment**: Staff enthusiasm is not evidence. The claim is contradicted by the same digest's own independent tests.

## Concrete Artifacts

```
Metrics as reported (vendor-reported, via the AINews digest):
- 17x faster (Default tier), 26x faster (Fastest tier) vs existing ChatGPT computer use, same model
- OSWorld 2.1: ~11 min/task -> ~2 min/task, "similar accuracy"
- Human reaction median cited by @juberti: 273 ms
- Fast mode: ~300 clicks per minute (@giffmana)
Availability: macOS only; ChatGPT Pro outside EEA/UK/Switzerland; Business Premium everywhere
Transport: WebRTC; input: live desktop video + audio tokens
```

## Cross-References

- **Corroborates**: `blog-latentspace-openai-devday-cua-and-api-interview.md` Claim 5 (remaining time dominated by waiting on the target app, so step triggering should be event-driven) is consistent with Claim 5 here; Claim 1 there (computer use slow and brittle a year ago) matches the digest's "Six months ago the knock on computer use was slow".
- **Contradicts**: None filed. No existing note makes an opposing claim; the closest tension is conditional (Anthropic notes describe screenshot-based, early and slower computer use, which Skydive claims to supersede for OpenAI on macOS).
- **Extends**: `blog-anthropic-computer-use-best-practices.md` (Claim 9 on rolling-buffer screenshot pruning and Claim 1 on screenshot downscaling assume a screenshot loop; Skydive's video stream is a different perception model). `blog-anthropic-dispatch-computer-use.md` Claim 6 (computer use early, slower, less reliable than direct integrations) gives the contrast baseline.
- **Novel**: Live video plus audio-token input for desktop control over WebRTC; concurrent human/agent use of the same machine with mid-action interruption; first independent live-session tests of such a loop in the corpus.

## Guide Impact

- **harness.md**: Add a short note that computer-use harnesses are splitting into step-based (screenshot loop) and streaming designs. Present the 17x/26x and 11-to-2-minute figures only as vendor-reported, alongside the independent mixed results (Claim 4, Claim 8).
- **interactive-sessions.md**: Add voice-first, interruptible, concurrent-control interaction as an emerging pattern, with the source's caveats on reliability and typing preference (Claims 3, 11).
- **guardrails.md**: Flag as an open question that the source does not describe the permission or safety model for an agent acting on a live desktop while the user is present; do not assume the existing screenshot-loop guardrails carry over.

## Extraction Notes

- Read the full page text from the source URL (raw HTML converted to text), covering the editorial lead and the Skydive top story, plus the "Context" section. Skimmed the DeepSeek, GPT-6.3 Astra and Reddit sections for relevance only.
- The OpenAI launch post and the linked tweets/docs were not fetched, so everything is second-hand through the digest.
- Latency numbers are quoted as vendor-reported per the triage instruction. The URL slug is a Substack template slug but resolves to the Skydive article.
