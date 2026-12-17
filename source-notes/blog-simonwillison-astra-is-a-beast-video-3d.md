---
source_url: https://simonwillison.net/2026/Dec/13/astra-is-a-beast/
source_type: blog-post
title: "GPT-6.3 Astra is a beast at video creation and 3D modeling"
author: Simon Willison
date_published: 2026-12-13
date_extracted: 2026-12-17
last_checked: 2026-12-17
status: current
confidence_overall: anecdotal
issue: "#5680"
---

# GPT-6.3 Astra is a beast at video creation and 3D modeling

> Willison shows that Astra makes a 30-second animated video with no video model, by combining image-generation reference art with a purpose-built C++/Python/JS toolchain. He also reports a concrete case of ChatGPT memory silently injecting personal context into a prompt.

## Source Context

- **Type**: blog-post (hands-on experiments, with a linked GitHub repo of build scripts)
- **Author credibility**: Simon Willison is a long-running LLM tooling commentator. He runs repeatable personal benchmarks (the pelican-on-a-bicycle test) and usually publishes prompts and artifacts. The author is on the $200/month OpenAI plan and used "Ultra" mode.
- **Scope**: Covers four experiments: a 2D animated "AI slop" video (ChatGPT iOS "Work" session), an open-ended game-improvement run in Codex, a Blender kakapo video in Codex, and a list of community 3D projects. It has no controlled comparison and no benchmarks. All results are single runs judged by eye.

## Extracted Claims

### Claim 1: Astra produced a 30-second video without a video model, by pairing a static image model with code
- **Evidence**: Willison inspected the session. Astra used the `image_gen` tool to create reference images (he extracted the prompts into a markdown file). It then wrote an animation pipeline, and the build scripts are in a linked GitHub repo, so the claim is checkable. He notes Sora was retired earlier this year.
- **Confidence**: emerging
- **Quote**: "Unsurprisingly, the answer is code, combined with their static image generation model."
- **Our assessment**: Plausible and checkable via the repo. It extends the "code as the media interface" pattern from video-adjacent work to full video. It is one run on one prompt.

### Claim 2: The model built a bespoke multi-language toolchain sized like a small project
- **Evidence**: Willison's line counts for the zip Astra produced: C++ animation engine, Python for TTS and music, Node script for captions. Component files named: `tears.h` (fluid simulation), `money.h` (coins and bank notes), `cycling.h` (extracts and deforms the pelican's leg parts).
- **Confidence**: emerging
- **Quote**: "It used 1,635 lines of C++, 660 of Python, and 158 of JavaScript."
- **Our assessment**: Line counts are self-reported but verifiable in the repo. The notable point is the choice of C++ (see Claim 3) and how many external pieces were orchestrated (Flite, FluidSynth, sound font, Noto fonts) in a single session.

### Claim 3: Astra chooses C++ unusually readily for a custom engine
- **Evidence**: Author's impression across models he has used. The model's own description: it generated six images, then wrote the engine.
- **Confidence**: anecdotal
- **Quote**: "Astra is the first model I’ve used which seems keen to use C++!"
- **Our assessment**: Subjective, with no systematic evidence. Worth noting only as a behavioral observation on language choice for performance-sensitive generated tooling.

### Claim 4: ChatGPT memory silently injected personal context into the prompt, which looked like emergent model behavior
- **Evidence**: Willison first suspected the pelican came from benchmark knowledge in the model weights. He then found the memory feature had added notes, including "an alarmingly long list of other pieces of personal context". The model's explanation also referenced "previous conversations".
- **Confidence**: anecdotal
- **Quote**: "it turned out the ChatGPT memory feature had injected notes about pelicans on bicycles (and an alarmingly long list of other pieces of personal context) invisibly into the conversation without me asking it to. I continue to dislike this feature."
- **Our assessment**: A concrete failure mode of hidden context injection. The surprising output is easy to misattribute to the model, which confounds benchmarking and evals, and the user cannot see what was injected in the session. It is a single user report, and the author does not say whether the injected notes were inspectable in settings.

### Claim 5: The model's self-explanation of its choice is a reasoning claim, not verified
- **Evidence**: Asked why it picked a pelican, the model gave a narrative ("deliberate Easter egg"). It matches what the memory injection supplied, but the explanation is only the model's account.
- **Confidence**: anecdotal
- **Quote**: "It was a deliberate Easter egg for you. I know from previous conversations that a pelican riding a bicycle is your signature AI image-generation benchmark."
- **Our assessment**: Here the explanation happens to agree with the externally discovered cause (memory). That is a weak sign that self-explanations can be right. It is not evidence that they are reliable in general.

### Claim 6: The agent could explain and document its own pipeline on request
- **Evidence**: Willison asked how it worked and Astra built an explainer video showing how each animated scene is constructed. He also had it provide a zip with all build scripts.
- **Confidence**: anecdotal
- **Quote**: "I had it provide me a zip file with all of the build scripts, which I’ve pushed to this GitHub repository."
- **Our assessment**: Asking the agent to export a reproducible artifact bundle is a cheap verification and handoff practice that makes the output checkable by a third party.

### Claim 7: Astra has a strong default aesthetic for game projects
- **Evidence**: Willison ran an open-ended prompt ("be ambitious and wildly creative") in Codex on a game mostly built by Claude Opus 5.5. It added an "Afterglow arcade mode" and tire tracks. David Cramer independently reported seeing "a half dozen" similar-looking game projects in one day.
- **Confidence**: anecdotal
- **Quote**: "It turns out Astra has a very obvious preferred aesthetic for game projects, which really stands out once you’ve seen a few examples."
- **Our assessment**: Two independent observers, but a small sample. Implication: vague "be creative" prompts converge on a model-specific house style, so specs need to carry art direction if you want variety.

### Claim 8: In a Blender task the model optimized away unseen geometry and the result was internally inconsistent
- **Evidence**: The kakapo render had good feathers in frame one, but the face moved in a way that did not connect to the body. The 130MB Blender file contained only the visible parts of the bird.
- **Confidence**: anecdotal
- **Quote**: "found that it had only bothered with the areas of the bird that would be in the shot:"
- **Our assessment**: A small failure report. The model did shot-scoped modeling, which is efficient but fragile once the animation exercises other parts. The author suggests (without testing) that giving it reference videos might help.

### Claim 9: The 3x usage allowance makes defaulting to the highest reasoning mode affordable on a $200 plan
- **Evidence**: Author's own usage on the $200/month plan across ChatGPT Work and Codex.
- **Confidence**: anecdotal
- **Quote**: "the 3x usage allowance for 6.3 compared to 6.2 means defaulting to Ultra is still staying well within my credit budget."
- **Our assessment**: A single power user's budget experience. It is consistent with the 3x limit increase reported in the Dec 11 launch note.

## Concrete Artifacts

Prompts and settings (source: Willison, Dec 13 2026):

```
Make the most AI-slop video you possibly can   (ChatGPT iOS app, "Work" session, GPT-6.3 Astra Ultra)

In ~/dev/battledrones start your own worktree branch and be ambitious and wildly creative in improving this game - make it much more fun and give the graphics a significant upgrade too   (Codex)

You have Blender on this machine. Use it to create a short extremely realistic 3D video of a kakapo parrot - research online for reference images first   (Codex)
```

Pipeline components named in the post: six triptych reference images from `image_gen`; C++ engine (`tears.h`, `money.h`, `cycling.h`); CMU Flite TTS driven from Python ctypes (`speech.py`); FluidSynth plus TimGM6mb.sf2 for music; `type.js` Node caption renderer using OpenSans-ExtraBold.ttf and NotoColorEmoji.ttf. A hard-coded `captions` array of `[scene, offset, frame, text, emoji, color]` entries drives the captions.

## Cross-References

- **Corroborates**: `blog-simonwillison-code-driven-ai-illustrations.md` Claim 5 (a coding-agent environment generalizes to any image mechanism representable as a file or script output) and Claim 6 (code-driven asset creation, tweaks are just more code). This post extends that pattern to video and audio.
- **Contradicts**: None found.
- **Extends**: `blog-simonwillison-gpt63-astra.md` (Dec 11 launch post). Claim 3 there (usage limits raised 3x) matches this post's budget remark. `blog-simonwillison-astra-pelican-comparison-grid.md` covers the same pelican benchmark, which is the reason the memory injection confounded this run. `blog-openai-higgsfield-astra-one-day-features.md` is the vendor-side view of Astra creative-tool work.
- **Related**: `blog-openai-chatgpt-memory-dreaming.md` Claim 9 says curated memories are visible and editable via a memory summary page. This post reports the user experiencing memory as invisible within a conversation. These are compatible (settings visibility vs in-session visibility), so no contradiction is filed.
- **Novel**: A first-hand report of memory injection being mistaken for model behavior, the end-to-end image-model-plus-code video pipeline, and the "house aesthetic" observation for game generation.

## Guide Impact

- **Chapter context.md**: Add the memory injection anecdote as a failure example. Hidden persistent-memory content enters the prompt without a visible trace, so debugging and benchmarking runs should use memory-off or temporary sessions.
- **Chapter evals.md / verification.md**: Note that benchmark-style prompts can be contaminated by personalization memory, and that model self-explanations are unverified unless cross-checked. Also note the pattern of exporting a build-script bundle so a third party can check the work.
- **Chapter harness.md**: Cite the video pipeline as an example of code plus a narrow generation tool replacing a dedicated media model, as a supplement to the code-driven illustrations note.

## Extraction Notes

- Read the full post via the page HTML. Embedded videos, images, and the tweet-embed gallery were not viewable, so claims about visual quality rest on Willison's description. I did not open the GitHub repo or the extracted prompts file, so line counts and file names are as stated in the post.
- Cross-referenced claim numbers were checked against the headings in the cited notes.
