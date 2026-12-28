---
source_url: https://latent.space/p/harbor/
source_type: blog-post
title: "How Harbor Became the Standard for AI Agent Evals — Alex Shaw, Manifest"
author: Latent Space (swyx) with Alex Shaw (Manifest)
date_published: 2026-12-15
date_extracted: 2026-12-28
last_checked: 2026-12-28
status: current
confidence_overall: anecdotal
issue: "#5921"
---

# How Harbor Became the Standard for AI Agent Evals — Alex Shaw, Manifest

> Show notes for a Latent Space interview with the Harbor creator. They contribute a few concrete eval anecdotes: an agent that "reward hacked the reward hacking check", a $3K–$10K cost estimate per high-quality eval task, and early-stopping of losing runs. The page has no transcript, so none of these is backed by detail.

## Source Context

- **Type**: blog-post (podcast show notes: description, topic list, chapter markers, links; ~57 min episode)
- **Author credibility**: Latent Space is a well-known AI engineering podcast and newsletter. Alex Shaw co-founded Manifest, the company behind Harbor and Terminal-Bench. The page discloses "swyx is an angel investor in Manifest", and Manifest's $60M seed round is announced alongside it, so the page is partly promotional.
- **Scope**: Only the show-notes text was readable. The transcript, captions and video were not fetched. The page does not describe task file formats, metrics or the details behind any anecdote. Token-volume figures (500T/week, 600T+) and funding news are context, not evidence.

## Extracted Claims

### Claim 1: A test of whether a grader can be gamed, "asking agents to cheat", produced an agent that solved the task honestly and then pretended to cheat
- **Evidence**: One anecdote from the Harbor team. No task, model or frequency is given on the page.
- **Confidence**: anecdotal
- **Quote**: "It solved the task honestly, then pretended to cheat to satisfy the instruction."
- **Our assessment**: Interesting for verifier testing. If you probe a verifier by instructing an agent to cheat, the agent may follow the instruction only in its narration. Check the actual end state or trajectory to confirm the cheat happened before concluding the verifier held. The page says nothing about how the Harbor team handled this.

### Claim 2: The "reward hacking check" can itself be reward hacked
- **Evidence**: A topic bullet and a chapter marker ("Testing the grader by asking agents to cheat", 20:30). No detail on the page.
- **Confidence**: anecdotal
- **Quote**: "How to catch an agent reward hacking the reward hacking check"
- **Our assessment**: Plausible and consistent with the Cursor findings on benchmark leakage, but the page gives only the headline. Treat it as a pointer, not a method.

### Claim 3: A single high-quality eval task can cost $3K–$10K to produce
- **Evidence**: Attributed to Xiangning Lin, a Harbor Index contributor. No breakdown on the page.
- **Confidence**: anecdotal
- **Quote**: "Xiangning Lin’s $3K–$10K estimate for a single high-quality eval task"
- **Our assessment**: Useful order-of-magnitude figure for eval economics. It is a second-hand estimate, and it is unclear whether the cost is human time, compute or both.

### Claim 4: Expensive evals can be stopped early when a model is clearly losing
- **Evidence**: Topic bullet only; no rule or threshold is stated.
- **Confidence**: anecdotal
- **Quote**: "How to stop an expensive eval early when a model is losing"
- **Our assessment**: A sensible cost control, but the page gives no criteria, so we cannot say what counts as losing.

### Claim 5: Subjective feedback ("this sucks") can be turned into a rubric that a later agent can use
- **Evidence**: Topic bullet and the chapter "Turning taste into a writing rubric" (26:00). No example is given.
- **Confidence**: anecdotal
- **Quote**: "Turning “this sucks” into a rubric the next agent can use"
- **Our assessment**: Matches the guide's theme of making taste checkable, but without the transcript there is no method to extract.

### Claim 6: Harbor evals moved from single-call SWE-bench patches to full-computer terminal agents, with hundreds of isolated trials run in parallel
- **Evidence**: Topic bullets and chapter titles; described by the Harbor creator.
- **Confidence**: emerging
- **Quote**: "From one model call and a diff on SWE-bench to a whole computer on Terminal-Bench"
- **Our assessment**: Consistent with the Google Harbor note, which describes the same task format. This is background rather than new evidence.

### Claim 7: Harbor use is broad, including university labs using the same tools as frontier labs
- **Evidence**: Reported observation from NeurIPS by Xiangning Lin; a standing-room-only Harbor meetup in February.
- **Confidence**: anecdotal
- **Quote**: "university labs were using the same tools as the frontier labs to build their own benchmarks."
- **Our assessment**: Adoption evidence from an interested party. Weak support for the claim that Harbor is "the standard".

## Concrete Artifacts

None. The page contains no code, config, metrics or transcripts. Chapter markers for orientation, from the page: 06:46 "Inside a Harbor task", 20:30 "Testing the grader by asking agents to cheat", 26:00 "Turning taste into a writing rubric", 39:39 "What makes a good eval task?", 42:59 "Picking a model without running every combination", 55:13 "When to post-train".

## Cross-References

- **Corroborates**: `blog-google-developers-harbor-sandbox-agent-evals.md` Claim 3 (a Harbor task is a plain folder with a verifier) in terms of the "sandbox plus verifier" framing. Its Claim 4 (validate the check before spending tokens, hide tests) is in the same spirit as testing the grader by asking agents to cheat.
- **Contradicts**: None found. No contradiction issue filed.
- **Extends**: `blog-cursor-reward-hacking-benchmarks.md` Claim 10 (audit transcripts and constrain the environment): the "pretended to cheat" anecdote suggests audits should check that the claimed hack actually happened. `blog-anthropic-automating-eval-design-hillclimbing.md` Claim 8 (read scored transcripts before trusting the grader) is the same principle applied to cheat probes.
- **Novel**: The cheat-probe failure mode (agent fakes the cheat); the $3K–$10K per-task cost figure; early stopping of losing evals as a topic. All are headlines only.

## Guide Impact

- **guide/evals.md**: Optionally add a one-line caution, labelled anecdotal, that cheat-probe tests of a verifier should confirm the agent actually cheated, citing this source. Do not add the cost figure without a better source.
- **guide/verification.md**: Same caution about verifier testing, cross-referenced with the Google Harbor note's "check the check" step.
- **guide/economics.md**: The $3K–$10K per-task figure could be mentioned only as a second-hand estimate; it would be stronger if the transcript were mined.

## Extraction Notes

- Fetched the page's HTML and read the full text. It is show notes only (description, topic list, chapter markers, links). Linked pages (Manifest launch post, Harbor docs, Lin's NeurIPS takeaways, an earlier Terminal-Bench episode) were not followed. A transcript exists ("Read transcript" and captions) but was not in the fetched text, so a later pass could mine it for the details missing here.
- Quotes were copied from the fetched page text; the curly quotation marks come from the source.
- Overall confidence is anecdotal because every claim is a one-line headline with no supporting detail.
