---
source_url: https://www.theregister.com/security/2026/11/24/an-ai-coding-agent-a-browser-and-a-mac-tool-found-a-financial-firms-access-key-in-under-6-minutes/5311922
source_type: failure-report
title: "An AI coding agent, a browser, and a Mac tool found a financial firm's access key in under 6 minutes (Jesta 'VibeOffense' case)"
author: Jessica Lyons (The Register); primary report by Lior Finkelshtein (Jesta)
date_published: 2026-11-24
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: anecdotal
issue: "#5229"
---

# An AI coding agent, a browser, and a Mac tool found a financial firm's access key in under 6 minutes

> A vendor-reported single incident (2026-11-16) in which a free open-source coding agent (OpenCode) plus Chrome and system curl probed a financial firm for 5m44s, and was identified by behavioural-sequence signals rather than blocklists, then fed decoys.

## Source Context

- **Type**: failure-report (secondary news coverage; primary is Jesta's blog post "VibeOffense", https://jesta.ai/blog/vibeoffense, also dated 2026-11-24). The "failure" is a third-party target being probed, not a defect in an agent the team runs.
- **Author credibility**: Register cybersecurity editor relaying an exclusive from Jesta, a Tel Aviv startup that sells AI-attack detection. The primary post is vendor marketing; timings, attribution and detection results are all Jesta-reported and uncorroborated. The customer is unnamed.
- **Scope**: One incident: timeline, client signatures, detection signals, outcome. Does not identify the model used, the attacker's identity beyond an ISP/city, or any general prevalence data.

## Extracted Claims

### Claim 1: A commodity setup (free open-source coding agent + Chrome + system curl) was enough to run an autonomous-style probe of a financial firm at zero cost
- **Evidence**: Jesta incident timeline, 2026-11-16: OpenCode (open source, many model providers), Chrome 157 (desktop and Pixel 10 preset), curl/8.7.1 (macOS 15+). Attacker model unknown.
- **Confidence**: anecdotal
- **Quote**: "Nothing in OpenCode was built for hacking," (Finkelshtein, as quoted in The Register)
- **Our assessment**: Credible as an illustration that general-purpose coding agents lower attacker skill. One case, vendor-reported, and the attempt failed, so it shows low barrier, not high capability.

### Claim 2: The agent behaved like an adaptive reader of documentation: after refusals it switched client identity, tried a neighbouring path, and followed a link found only in an API document
- **Evidence**: Timeline: front page refused (403) → retry as Pixel 10 ~6s later, refused → API description refused → another path ~5s later returned 200 (a planted decoy) → followed a link inside that document ~13s later.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Matches how a browsing coding agent would behave; also fits a human. Jesta itself says the browser and CLI phases may be one person and an agent together, so "autonomous" is not established.

### Claim 3: Detection came from behavioural sequence across clients and keys, not from IP reputation
- **Evidence**: Jesta flagged the visitor as an AI agent at 4:26:01 ET (~64s after first request). Signals listed: three clients from one address in six minutes; mobile-mode switch after refusal; neighbouring-address retry; link-following from an API description within seconds; key reuse across browser and CLI; testing real/missing/fake same-length key; bursts consistent with one generated command; malformed paths retried unchanged from a different client; abandoning without submitting. Source address was a Romanian business ISP line, no VPN/Tor/hosting, on no threat-intel feed Jesta checked.
- **Confidence**: anecdotal
- **Quote**: "No blocklist would have helped"
- **Our assessment**: The most reusable content. Signals are plausible but each is weak alone; Jesta's comparison to 1,300+ recorded agent runs from 12 model families (most "submitted their work", this one did not) is unpublished and unverifiable here.

### Claim 4: Decoys (a planted API document and key) turned the probe into a harmless, observable session
- **Evidence**: After flagging, the session was moved to a fake environment; the agent tested the decoy key, no key, and a fake key (`deadbeef` repeated), then three submission attempts failed (two 404s from a double-slash path, one 405 wrong method). Last request 4:30:41 ET; nothing real was exposed.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: A concrete production use of decoys against an agent, parallel to the honeytoken approach. The Register headline ("found ... access key") is misleading: the key found was the decoy.

### Claim 5: AI-agent clients leave distinctive fingerprints, some self-identifying
- **Evidence**: OpenCode's web-fetch tool sent user agent `OpenCode-User/1.0` (4:27:07 ET request); older versions sent a Chrome 143 user agent.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Easily changed by an attacker; useful only against unsophisticated use.

### Claim 6: Defenders should assume attackers who read docs, follow links, test defenses and adapt quickly, without appearing on blocklists
- **Evidence**: Jesta's conclusion; the single case.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Reasonable directionally but a vendor conclusion from n=1, and Jesta sells the remedy.

## Concrete Artifacts

```
Timeline (Nov 16, 2026, ET) — Jesta "VibeOffense" post / Register summary
04:24:57  desktop Chrome 157 requests front page -> 403
+~6s      same client as Pixel 10 -> refused
next      API description -> refused; ~5s later decoy path -> 200
+~13s     follows link that exists only in the API document
04:26:01  Jesta flags visitor as AI agent, opens case, moves to fake environment
04:27:07  request identifies as OpenCode web fetch (OpenCode-User/1.0)
CLI phase 4 handwritten protocol messages in 13s; key tested 3 ways in 10s
          (decoy key, no key, "deadbeef"-style fake)
submit    3 attempts fail (404, 404, 405)
04:30:41  last request (5m44s after first); no return visit
Source: DIGI Romania business IPv6 (AS8708), Bucharest; no VPN/Tor/hosting
```

## Cross-References

- **Corroborates**: `blog-anthropic-honeytokens-containing-agents.md` (decoy credentials as an agent-detection mechanism; here applied to an external attacker's agent at the network edge rather than to your own agent via inference hooks). `blog-anthropic-ai-accelerated-offense.md` Claim 1 (widely available models lowering the offensive barrier), as a small real-world instance.
- **Contradicts:** None found. No contradiction issue filed.
- **Extends**: `blog-simonwillison-openai-hf-cyberattack.md` (offensive-agent incidents) with the opposite end of the scale: a low-skill, failed, commodity probe versus a sandbox escape with zero-days.
- **Novel**: Behavioural-signal list for identifying coding-agent traffic; named OpenCode user-agent fingerprint; a decoy-based real-world capture with timestamps.

## Guide Impact

- **Security chapter (threat model, offensive AI)**: Can cite this as one concrete, vendor-reported commodity-agent probe (2026-11-16), labelled anecdotal and vendor-sourced; it supports "low barrier" but not "high capability" (the attacker obtained nothing real).
- **Security chapter (detection)**: Could add behavioural-sequence detection and decoy API docs/keys as a complement to blocklists, with a caveat that signals are vendor-claimed and unvalidated.

## Extraction Notes

- The Register article and Jesta post were read via a fetch tool that returns summaries, not raw page text, and said it could not reproduce full text. Therefore only two short quotes (both attributed to the Register's rendering of Finkelshtein) are given verbatim; the fragment "No blocklist would have helped" and the "Nothing in OpenCode was built for hacking," quote should be spot-checked against the page. All other fields are paraphrase, marked as such.
- Figures (timestamps, 1,300 runs / 12 model families) come from the Jesta post as summarized; the Register agrees on the timeline. No independent corroboration.
- Linked Register items (Binance heist, ARTEX coverage) were not followed.
