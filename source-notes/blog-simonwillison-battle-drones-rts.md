---
source_url: https://simonwillison.net/2026/Oct/20/battledrones/
source_type: blog-post
title: "Battle Drones - a vibe coded RTS with audio-based multiplayer"
author: Simon Willison
date_published: 2026-10-20
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: anecdotal
issue: "#4335"
---

# Battle Drones - a vibe coded RTS with audio-based multiplayer

> Primary source for the Battle Drones build: a 12-version, 321-commit vibe-coded RTS whose "fun update" came from one generic prompt run in Ultracode, with self-reported AI-vs-AI balance metrics and an author who reviewed almost none of the code.

## Source Context

- **Type**: blog-post (single-author experience report with linked prompt transcripts, version history, and self-reported simulation metrics)
- **Author credibility**: Simon Willison is a prolific LLM-tooling commentator who publishes prompts and transcripts. He states he "know[s] almost nothing about game development" and that he has "reviewed almost none of the code".
- **Scope**: Version-by-version history (v1-v12 plus an online-multiplayer update), key prompts, and closing observations. Covers prompting loop, Ultracode run, simulation metrics, deterministic-simulation lessons, agent-vs-agent mode. Does not include a human playtest control, a definition of "fun", or code-quality evidence.

## Extracted Claims

### Claim 1: A generic prompt, "Make it a LOT more fun", run in Ultracode mode turned a boring game into a fun one
- **Evidence**: v1-v3 (Fable 5, then Opus 5.5 with a detailed "massively improve" prompt) were not fun; v4 came from a single short prompt run for "many hours" (evening start, result "late into the next morning"). Judged by the author's own play.
- **Confidence**: anecdotal
- **Quote**: "This game isn't fun enough yet. Make it a LOT more fun."
- **Our assessment**: Striking, but the only judge of "fun" is the author, and the prompt's effect is confounded with the model upgrade and Ultracode. The long preceding failures show that the detailed v3 prompt did not work where the vague one did, which is a single data point against over-specified prompts.

### Claim 2: The author's prior belief was that agents make game-shaped things that aren't compelling; v4 refuted it
- **Evidence**: Narrative; the author explicitly set out to "give the models a proper chance to prove me wrong".
- **Confidence**: anecdotal
- **Quote**: "So far my Battle Drones experiment was confirming my previous belief that coding agents can build a thing that looks like a game but can’t actually make something that’s genuinely compelling to play."
- **Our assessment**: Honest pre-registration-like framing, but still n=1. Useful as a record of a capability change across model generations (see Cross-References).

### Claim 3: Ultracode ran "dynamic workflows" overnight and also ran over a thousand simulated playtest sessions, used to rebalance units and add features
- **Evidence**: Author quotes Anthropic's docs definition; states the long runtime was partly due to simulated playtesting. No workflow script or agent count is shown.
- **Confidence**: anecdotal
- **Quote**: "Part of the reason Claude took so long was that it ran over a thousand simulated playtest sessions, and used the results to rebalance the existing units, add new ones, and introduce new features."
- **Our assessment**: This is the interesting operational detail: the agent built its own simulated-evaluation loop (AI-vs-AI matches) and iterated against it. The author did not inspect how, so the mechanism is opaque, and he is relaying the agent's own account (release notes written by Claude).

### Claim 4: Agent-reported balance metrics: undecided games fell from 14% to 0.9% and comeback wins rose from 24% to 46% across 1,200 AI-vs-AI matches
- **Evidence**: Taken from release notes the author "had Claude write"; no independent reproduction, no human playtest comparison.
- **Confidence**: anecdotal
- **Quote**: "In 1,200 AI-vs-AI test matches on Normal, games still undecided after 25 minutes fell from 14% to 0.9%. The share of wins by a side that had been 800+ scrap behind rose from 24% to 46%."
- **Our assessment**: These are proxy metrics that the agent could optimize directly (game length, comeback rate); they show the system hit its own targets, not that the game became fun. Classic proxy-vs-goal gap: usable as evidence of a measurable simulation harness, not as evidence of quality. The author's own conclusion rests on playing it.

### Claim 5: Ultracode-style overnight runs can accomplish large ambitious steps from one prompt (3D port; audio multiplayer)
- **Evidence**: v5 "Port this game to three.js with 3D models for all of the buildings and vehicles and landscapes" was "another overnight run"; 3D models "entirely constructed by Claude in TypeScript code". Closing note on Ultracode and audio multiplayer.
- **Confidence**: anecdotal
- **Quote**: "Claude Code “Ultracode” burns tokens like there’s no tomorrow, but it can also solve complex problems (like adding audio-based multiplayer) from a single prompt."
- **Our assessment**: Corroborates the cost/capability trade-off described by the vendor. No token or dollar figures given.

### Claim 6: The human contribution drifted to prompts like "make it more fun" and "add visual polish"; the author felt he lacked design input and then supplied a detailed design prompt that required research and critique before building
- **Evidence**: v8 Archipelago prompt: long rule specification, with the instruction to critique first. Result: a map the author calls "definitely the most fun map to play".
- **Confidence**: anecdotal
- **Quote**: "First research and then critique this design. Only build after we have agreed on any modifications"
- **Our assessment**: A concrete example of a plan-and-critique gate before implementation, applied to game design. Also shows the human adding design intent where the agent's AI players did not exercise new units (observation that the AI "didn’t use the new infantry and troop carrying aircraft ... very often"). Taste/intent from the human, implementation from the agent.

### Claim 7: Brainstorm-first prompting ("Don't overthink this yet", iterative refinement) fed a feature (Goliath mech) that the agent then built
- **Evidence**: Four quoted brainstorm prompts in the post, followed by the implementation.
- **Confidence**: anecdotal
- **Quote**: "Help me brainstorm ideas for adding giant robots to this game"
- **Our assessment**: Quote is the start of the longer first brainstorm prompt. Supports conversational spec-building before code, similar to existing spec-first notes.

### Claim 8: Agent-vs-agent mode (LLMs playing the game through a tool interface with fog of war) was built from a brief prompt and includes replay and debug tooling
- **Evidence**: The prompt asked for a tool giving each model "only the information they could see through fog of war"; Opus 5.5 produced AGENT-BATTLES.md, then implemented and tested. Replays linked (Haiku 5.5 vs GPT-6 Luna); no league table yet.
- **Confidence**: anecdotal
- **Quote**: "I hope to turn this into a full league table at some point in the future."
- **Our assessment**: An environment/eval harness by-product, but no results reported, so it is a capability claim only. Interesting as an example of an app exposing a partial-observability tool interface to LLMs.

### Claim 9: Deterministic simulation is needed for replay and multiplayer; cross-browser floating-point differences in trig functions desynchronized replays
- **Evidence**: Specific bug anecdote with the fix.
- **Confidence**: anecdotal
- **Quote**: "At one point Claude had to replace calls to Math.sin() and Math.cos() and friends with custom versions because different browsers (Chrome vs. Safari, for example) returned very slightly different numbers, desynchronizing the replay."
- **Our assessment**: A concrete, credible failure mode of nondeterminism in a harness where an agent fixed its own bug. Matches the general determinism-enables-replay argument.

### Claim 10: Vibe coding with almost no code review was accepted because stakes are low, but a real defect (audio multiplayer causing a headache) surfaced only from human use
- **Evidence**: Early claim "Games are also super low stakes", then the update describing the headache and the added warning.
- **Confidence**: anecdotal
- **Quote**: "Then I tried playing the multiplayer version with Natalie... and the high pitched modem sounds gave her a nasty headache!"
- **Our assessment**: The author's own counter-example to his low-stakes framing. Failure was a non-functional/physical effect that no test or agent self-check anticipated. Worth citing for the limits of verification.

### Claim 11: Tools are effectively free; the agent builds throwaway developer tools (radio probe, model browser, agent debug viewer) to support itself
- **Evidence**: Examples in the post, plus unexplored tools "Claude Code built ... for itself".
- **Confidence**: anecdotal
- **Quote**: "Tools are effectively free."
- **Our assessment**: The Radio Probe is a good example of measuring feasibility (audio bandwidth) with a purpose-built tool before committing to the full modem implementation.

### Claim 12: Token allowance can be used opportunistically; a time-boxed prompt added a feature
- **Evidence**: v11 prompt "You have 45 minutes to build this!" for random maps, triggered by 75% usage of the weekly allowance.
- **Confidence**: anecdotal
- **Quote**: "You have 45 minutes to build this! Be creative."
- **Our assessment**: Minor; the stated time limit is rhetorical, since the agent has no clock guarantee. Mainly a usage-planning anecdote.

## Concrete Artifacts

```
v4 prompt (Willison, run in Ultracode mode on Opus 5.5 via Claude Code for Web):
This game isn't fun enough yet. Make it a LOT more fun.
```

```
Metrics from Claude-written v4 release notes (quoted by Willison):
In 1,200 AI-vs-AI test matches on Normal, games still undecided after 25 minutes fell from 14% to 0.9%. The share of wins by a side that had been 800+ scrap behind rose from 24% to 46%.
```

```
Progress summary (Willison): 12 major iterations, 321 commits by coding agents, mainly Claude Code.
Models named: Claude Fable 5 (v1, July), Opus 5.5 (v3 onward, October).
```

```
v8 prompt, design-gate sentence:
First research and then critique this design. Only build after we have agreed on any modifications
```

## Cross-References

- **Corroborates**: `blog-simonwillison-vibe-game-development.md` Claim 3 (generic "Make it a LOT more fun" prompt triggers large improvements) and Claim 1 (Opus 5.5 inflection); this note supplies the detail the summary lacked. `blog-anthropic-dynamic-workflows-claude-code.md` Claim 8 (dynamic workflows consume far more tokens than a typical session) matches the "burns tokens" comment.
- **Contradicts**: None filed. A mild tension with `blog-simonwillison-vibe-game-development.md` Claim 8 (under four hours of human work per project): this post describes many prompts over July-October across 12 versions, so the four-hour figure is plausible only if each prompt was brief. Not a material contradiction.
- **Extends**: `blog-simonwillison-vibe-game-development.md` (adds version history, metrics, Ultracode detail, agent-vs-agent mode). `blog-anthropic-dynamic-workflows-claude-code.md` Claim 3 (built-in verification): here, the verification was simulated playtesting whose design the author did not inspect. `blog-fowler-joshi-deterministic-simulation-testing.md` Claim 5 (logical rather than clock-based time for determinism) is a server-side parallel to the cross-browser trig desync fix.
- **Novel**: Agent-generated AI-vs-AI simulation metrics used as a proxy objective for "fun" (with their proxy-goal gap); a real-world cross-browser floating-point desync in replay; the non-code-level defect (headache) found only by human use; agent-vs-agent mode as an exposed tool interface.

## Guide Impact

- **Chapter 03**: Add as a case of simulation-based self-evaluation: an agent ran 1,200 AI-vs-AI matches and optimized undecided-game rate and comeback share (Claims 3, 4). Flag that these are proxy metrics reported by the agent, with no human control, and that a defect (Claim 10) still required human use. Anecdotal.
- **Chapter 02**: Cite the Ultracode overnight run (Claims 3, 5) as an operational data point (hours-long run, tokens heavy, single prompt), and the v8 "research, critique, then build" gate (Claim 6).
- **Chapter 01**: The author's loop of vague quality prompts vs detailed design prompts (Claims 1, 6): vague prompts worked when the model was capable; detailed intent needed where the human wanted specific strategic behavior. Label anecdotal.

## Extraction Notes

- Read the full post by fetching the raw HTML and extracting text, including the closing observations and the online-multiplayer update. Linked transcripts, the repository, and the docs page for dynamic workflows were not followed; claims about them rely on the post text.
- Quotes copied verbatim from the page text. The Claim 7 quote is a contiguous opening fragment of a longer prompt; the Claim 2 quote and the "reviewed almost none of the code" fragments appear as written. Claim 12's quote is a contiguous fragment of the v11 prompt.
- Cross-reference claim numbers verified against the cited notes' numbered Claim headings.
