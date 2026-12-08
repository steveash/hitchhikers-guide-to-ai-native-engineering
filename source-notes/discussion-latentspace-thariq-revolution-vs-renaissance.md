---
source_url: https://latent.space/p/the_revolution_vs_the_renaissance_thariq_shihipar_openai/
source_type: discussion
title: "The Revolution vs The Renaissance — Thariq Shihipar, OpenAI"
author: Thariq Shihipar (guest); swyx and co-hosts, Latent Space
date_published: 2026-11-25
date_extracted: 2026-12-08
last_checked: 2026-12-08
status: current
confidence_overall: anecdotal
issue: "#5463"
---

# The Revolution vs The Renaissance — Thariq Shihipar, OpenAI

> A 54-minute AIE Code podcast in which a Claude Code engineer argues that cheap, factory-style software production should be paired with putting the human back in the build loop (a `/human` folder of readable code, personal software, hands-on playtesting); useful as first-hand opinion on craft and taste, with no measured evidence.

## Source Context

- **Type**: discussion (podcast episode; show notes plus full VTT transcript at the "Transcript" link on the page)
- **Author credibility**: Thariq Shihipar worked on Claude Code at Anthropic and announced a move to OpenAI the day of release. The page title says OpenAI while the newsletter panel still says Anthropic; affiliation at recording time was Anthropic. Treat current affiliation as unverified. He speaks from personal projects (a fighting/avatar-style game, a card game, personal Mac software), not from controlled experience.
- **Scope**: Where his predictions were wrong, the `/human` folder, game balance, "decision models" (small fast models used for routing/classification), personal software, 2026 recap, recursive self-improvement (RSI) and who allocates compute. Contains no code, metrics or benchmarks he ran himself beyond his own anecdotes.
- **Reading note**: The HTML page has only show notes and chapters. I read the full 54-minute transcript (VTT, ~60k characters). It is auto-generated, so quotes carry disfluencies ("um", repeated words); they are copied as transcribed. The triage comment said the "land/water test" and "decision models" were unexplained on the page; the transcript explains both (Claims 5 and 6). The transcript refers to some products by garbled or pseudonymous names ("JeV", "Luna", "Sol"); I do not attribute those to specific vendors.

## Extracted Claims

### Claim 1: Models get wider as they get better, so "one weird alien format" bets (Bash-only, CLI-only, React-only) were wrong
- **Evidence**: Speaker's self-assessment of his own past predictions; example that a more capable model can use computer use to draw a front end in Figma rather than only writing React.
- **Confidence**: anecdotal
- **Quote**: "I was like very Bash is all you need pilled."
- **Our assessment**: A useful counterweight to harness advice that over-fits to current model quirks. He also says "the models as they get more general will just be able to work in whatever format you want". Single-person opinion, but it agrees with the "harnesses go out of date quickly" claim in the earlier Thariq note.

### Claim 2: Vibe coding is disorienting because the model makes unstated assumptions; a human-readable code layer restores understanding
- **Evidence**: His own game project. He keeps a `/human` folder holding a scripting language with different lint rules (comment-dense, no single-character names, limited line length) so files read like specs but are real code he can tweak.
- **Confidence**: anecdotal
- **Quote**: "I don't like that about how vibe coding works, right?"
- **Our assessment**: Concrete, copyable pattern (separate, strictly linted, human-legible layer on top of a model-written engine). N=1 and no outcome data. See Concrete Artifacts.

### Claim 3: Factory-style software (reliability, standard quality) and renaissance-style software (every marginal quality increment valued) can coexist in one project
- **Evidence**: Framing by the speaker; example plan to write the game engine in WebAssembly with a lighter scripting layer on top, and to receive automated balance reports while keeping his own opinion.
- **Confidence**: anecdotal
- **Quote**: "AI is both, uh, like a industrial revolution and a renaissance, you know?"
- **Our assessment**: A framing, not a finding. Host swyx adds that "a lot of slop is produced because the human is not really dogfooding and testing enough" (hosts' intro, not the guest). Useful as a statement of why craft still matters when production is cheap.

### Claim 4: Agents are bad at fixing game balance found by large-scale simulation
- **Evidence**: He built a card game ("Frontier Lab"), had Claude run thousands of simulated games, found economic victory always won, asked Claude to fix it and it failed.
- **Confidence**: anecdotal
- **Quote**: "It's really bad at it."
- **Our assessment**: Real failure-style anecdote: agents can detect imbalance via simulation but not tune system-level parameters over thousands of turns. He frames it as "kind of an eval". Single project, no numbers.

### Claim 5: Small fast "decision models" are under-used by harnesses and sit between hard-coded logic and a full tool-calling loop
- **Evidence**: Speaker's reasoning: after one forward pass a model already "knows" much, so when the answer is a choice from a defined set, generating extra tokens is wasted (mystery-novel "The killer is X" example). Proposed use: support bots as decision trees that opt into full inference when needed.
- **Confidence**: emerging
- **Quote**: "I think probably, like, the harnesses are under-utilizing decision models right now."
- **Our assessment**: Interesting design idea for the delegation chapter (which decisions need a smart model). He has not built one: asked for examples he offers only what "I would try now". A host pushes back that cheap and fast models are usually dumber; the guest replies that one generation can be cheaper, faster and smarter together. Unresolved, and decision-model quality is untested here.

### Claim 6: The "land/water test" measures how much a model knows after a single forward pass
- **Evidence**: He cites a demo (attributed to "Parthi") that asks every model whether each longitude/latitude point is land or water and plots the result; he says one Opus version "knows basically the entire shape of Earth" while others are "quite blurry".
- **Confidence**: anecdotal
- **Quote**: "That's the one forward pass amount of intelligence."
- **Our assessment**: Second-hand description of a visual pre-training eval; no data on the page. Cite only as a named concept. Model-version claims are as transcribed and unverified.

### Claim 7: Personal software is cheap to build but hard to know you will use; building it clarifies what you want
- **Evidence**: His Mac Dock/focus-state app: built, demoed, then dropped because the real need was "am I scrolling or not". A host says he built a rewind-style monitor and a health-sync app he does not use, and that the build "used a lot of tokens" but left "a slightly more clear version of what I like and don't like".
- **Confidence**: anecdotal
- **Quote**: "do I even know what I want, right?"
- **Our assessment**: Two independent anecdotes of "technically fine, never used" artifacts. Supports prototyping-as-requirements-discovery; evidence is entirely anecdotal. Do not generalize to team software.

### Claim 8: Humans should decide which experiments get compute, even if models do the research
- **Evidence**: Opinion on RSI: with fixed compute budgets and multi-billion-dollar training runs, allocation is something he says you ultimately want a person to do; RSI would turn AI research into knowledge work.
- **Confidence**: anecdotal
- **Quote**: "do we want the model to truly improve itself completely headlessly?"
- **Our assessment**: Opinion with no evidence; the speaker says he is "still workshopping some of this". Marginally relevant to delegation boundaries (keep resource allocation and goal choice with humans). A host adds a speculative claim that models would not invent speculative decoding unprompted; not evidenced.

### Claim 9: Ambition and working methods, not tokens or intelligence, are his current bottleneck
- **Evidence**: Personal experience on a $200 plan.
- **Confidence**: anecdotal
- **Quote**: "I am not bottlenecked by tokens."
- **Our assessment**: He says he is instead bottlenecked on ways of working with the model (paraphrase). Single heavy user; do not generalize to teams with budgets.

## Concrete Artifacts

```
# /human folder pattern (Thariq Shihipar, transcript ~00:06:47 chapter)
- A folder, called "/human", holding a scripting language for the game.
- Different lint rules for this folder: high density of comments,
  no single-character variable names, limited line length.
- Goal: each file "feel like specs" but remain real, runnable code.
- Model builds the underlying primitive (engine); the human tweaks the
  scripted behavior (e.g. "what if this character fired three fireballs").
- Engine planned in WebAssembly, scripting language a lighter layer on top.
```

```
# Game-balance loop (Thariq, card game "Frontier Lab")
1. Build rules (resources, tech trees, multiple victory conditions).
2. Have Claude simulate thousands of games.
3. Result: one strategy (economic victory) always wins.
4. Ask Claude to rebalance: reportedly "really bad at it".
Proposed: get a report of imbalances from automated + real play;
human keeps an opinion; add variance (roguelike-style random choices).
```

```
Show-note chapters (page): 00:23 Intro and move to OpenAI; 03:22 Where agents
surprised him; 06:47 The /human folder; 09:07 Software as craft; 11:11 Game
balance; 15:07 Ambition; 19:06 Decision models; 26:34 The land/water test;
30:25 Personal software; 37:46 Adoption; 42:24 Autoresearch; 48:29 Work
people can see
```

## Cross-References

- **Corroborates**: `discussion-latentspace-thariq-claude-code-next-era.md` Claim 5 (harnesses go out of date very quickly), with Claim 1 here (format-specific bets go stale). Same speaker, so not independent.
- **Contradicts**: None found. (Claim 5's small-model-for-decisions idea does not oppose any existing note; the host disagreement is internal and unresolved.)
- **Extends**: `blog-addyosmani-earning-taste-judgment.md` and `blog-latentspace-ainews-high-taste-testers-ep1.md` on taste and human judgment; this adds a concrete mechanism (a separately linted, human-legible code layer, and playing the thing during the build). `blog-claude-dev-thariq-spending-your-effort.md` is the same author's effort-level post; this episode does not discuss effort.
- **Novel**: The `/human` folder pattern; "decision models" / one-forward-pass framing as a harness design lever; agent failure at simulation-driven game balancing; the "built it, never used it" personal-software anecdotes.

## Guide Impact

- **principles.md (craft vs. speed / taste)**: Optionally cite Claims 2, 3 and 7 as anecdotal practitioner support for "keep a human in the loop to try the thing during the build". Mark as anecdotal; no data.
- **delegation.md**: Claim 5 could be cited as an idea (route closed-set choices to small fast models) and Claim 8 as an opinion on keeping compute/experiment allocation with humans. Neither should become advice without corroboration.
- No existing guide claim needs correction.

## Extraction Notes

- Read the full transcript (VTT linked from the page); the page itself is show notes only. I did not follow the linked keynote or X posts (not text sources reachable here).
- Source is conversational and unmeasured, hence `confidence_overall: anecdotal`. Triage novelty was "low"; I agree.
- The transcript is machine-generated with some garbled names and product pseudonyms; affiliation and model-version statements are unverified.
