---
source_url: https://martinfowler.com/articles/never-send-slides/owning-the-story.html
source_type: blog-post
title: "Owning the story and outsourcing visuals to AI"
author: Sumeet Gayathri Moghe (Global Head of Culture and Organisational Design, Thoughtworks)
date_published: 2026-12-17
date_extracted: 2026-12-18
last_checked: 2026-12-18
status: current
confidence_overall: anecdotal
issue: "#5716"
---

# Owning the story and outsourcing visuals to AI (Sumeet Gayathri Moghe)

> A single-author, anecdotal case that delegating slide and video creation to AI works when the human first writes the narrative as a speech/script (a tight specification) plus design constraints, and fails ("generic, wordy slides", "slop") when the whole process is one-shotted.

## Source Context

- **Type**: blog-post, a detour article in Moghe's "Never Send The Slides" series on martinfowler.com (published 2026-12-17, labelled "first draft"). Previous post in the series: "Build your slide template".
- **Author credibility**: Per the article's bio, Moghe is "the global head of culture and organisational design at Thoughtworks" and was "a software technologist for over two decades." Evidence here is first-person experimentation with Claude on one example talk; no measurements.
- **Scope**: Using AI (Claude, with shared Claude Code skills) to generate slide decks (PowerPoint/Keynote) and motion-graphics videos (Hyperframes or Remotion) from a script/voiceover. Does not cover quality metrics, other models, or cost.

## Extracted Claims

### Claim 1: A written narration script is a "tight specification" that scopes what AI produces
- **Evidence**: Worked example: the author took the speech from an existing video about the perils of brainstorming (via downloaded subtitles), gave it to Claude, and asked for a deck with controllable pacing and clear presenter notes. Output decks are embedded but not independently evaluated.
- **Confidence**: anecdotal
- **Quote**: "And finally, a written speech provides a tight specification for AI to produce your slides."
- **Our assessment**: Plausible and consistent with spec-first delegation generally. Caveat: the script in the example already existed as a finished video, so it is the best possible spec; the article doesn't test weaker scripts or measure effort to write the script.

### Claim 2: AI cannot supply the narrative; the human must own it before delegating
- **Evidence**: Argument from the author's practice and the Fourthought pattern (Ford, McCollough, Schutta), where the slide deck is the last of four stages and a 2010 RailsConf keynote's slides were built 24 hours before the talk.
- **Confidence**: anecdotal
- **Quote**: "But AI can’t get into your head and figure out what you want to say."
- **Our assessment**: Restates the intent-is-tacit problem. It's the delegation precondition in this article: the hard thinking stays with the human.

### Claim 3: With only a script and no visual references, Claude produced minimalist, heavily sequenced slides (66 slides, 155 builds/transitions) rather than the typical wordy output
- **Evidence**: Embedded "clean room" deck; the author's stated counts. He notes Claude "left a few placeholders" for images and calls it "a solid starting point to fine-tune."
- **Confidence**: anecdotal
- **Quote**: "There are 66 slides and 155 builds and transitions — atypical for the standard presentation deck."
- **Our assessment**: One run, one talk. The prompt also asked explicitly for pacing control and presenter notes, so the minimalism is likely driven by the prompt as well as the script. Not reproducible from the article alone.

### Claim 4: Adding constraints (a shortlisted image pack, brand guidelines) improves results further
- **Evidence**: Second deck from script plus image pack: 61 slides, 107 builds/transitions. Both decks followed Thoughtworks brand guidelines because "I set that design constraint at the start." Same approach for video: output "improved further" with shortlisted visual assets and brand.
- **Confidence**: anecdotal
- **Quote**: "This is a way to exert another level of creative control over AI."
- **Our assessment**: "Improved" is the author's subjective judgment; no side-by-side criteria. The pattern (human supplies assets and style constraints, AI does assembly/animation) is a reasonable division of labour.

### Claim 5: One-shotting from a lengthy document or messy transcript with unconstrained style yields wordy slides that undermine the presenter
- **Evidence**: Figure 1 in the article (an example wordy slide); observation of speakers at a recent event who "admitted to using AI for their slides" and apologised for unverified or irrelevant content.
- **Confidence**: anecdotal
- **Quote**: "When you provide AI with a lengthy document or a messy transcript and don’t constrain the slide style, you’ll often get wordy slides like the one below."
- **Our assessment**: Matches common experience that unconstrained generation defaults to document-like output. The conference observation is anecdotal and uncontrolled.

### Claim 6: One-shotting video risks "good-looking slop" because AI produces plausible text with little meaning
- **Evidence**: Author's assertion; no example of a failed one-shot video is shown.
- **Confidence**: anecdotal
- **Quote**: "If you don’t exercise creative control on the narrative, you may end up with good-looking slop."
- **Our assessment**: A failure mode asserted rather than demonstrated here. Useful as a warning label, weak as evidence.

### Claim 7: A voiceover plus subtitle file acts as a "spine" that constrains AI-generated motion graphics, and video generation that would take hours becomes feasible
- **Evidence**: Embedded clean-room and constrained videos; a shared skill that takes a voiceover/talking head and optional subtitles, asks for a style guide, and outputs video via Hyperframes or Remotion (programmatic, HTML/React based, editable by hand or by prompting scene edits).
- **Confidence**: anecdotal
- **Quote**: "Generating motion graphics-powered videos can take hours, so I welcome the ability to create these videos using AI."
- **Our assessment**: The more interesting engineering point is choosing a code-based rendering target (HTML/React) so output stays editable and AI can modify "specific scenes". It parallels preferring text-based, diffable artifacts for agent output. Time saved is not quantified.

### Claim 8: Hand-building slides is a form of thinking, and AI generation skips that "cognitive struggle"
- **Evidence**: Author's personal experience; he says he would suggest handcrafting if you prefer to engage this way.
- **Confidence**: anecdotal
- **Quote**: "Generating slides using AI deprives me of this cognitive struggle."
- **Our assessment**: A skill-atrophy / understanding-debt argument, here framed as personal preference. Notably it reframes the earlier claim that AI costs more effort than it saves (see Cross-References) into "AI removes a useful thinking step", compensated by writing the speech first.

### Claim 9: AI output is most useful to skilled practitioners, by analogy with AI coding
- **Evidence**: Analogy only.
- **Confidence**: anecdotal
- **Quote**: "Much like AI coding is most useful to skilful engineers, AI-generated slides and videos are most useful to skilful presenters."
- **Our assessment**: Common view, asserted without data. Consistent with the guide's emphasis on engineer judgment, but not evidence for it.

### Claim 10: Synthetic avatars, footage and voiceovers sound inauthentic and signal low care; keep the human voice/face
- **Evidence**: Author's opinion, with a caveat that high-end models (Seedance) may differ.
- **Confidence**: anecdotal
- **Quote**: "the effort you put into your communication signals how much you care."
- **Our assessment**: Audience-perception opinion, off-topic for engineering workflows. Low relevance.

## Concrete Artifacts

Workflow recommended by the article (synthesized from its sections; not a verbatim block):

```
1. Nail the narrative (outline/mind map; Fourthought: capture, organise, drop, then build)
2. Write it as a speech (~1,500 words ≈ 10 min; budget double for Murphy's law)
3. Rehearse/read aloud to test coherence without slides
4. Give script (subtitles/voiceover) + style guide/brand + shortlisted images to Claude
5. Ask explicitly for pacing control (builds/transitions) and presenter notes
6. Hand-refine the Keynote/PowerPoint or Hyperframes/Remotion project
```

Reported metrics (author's counts): no-reference deck 66 slides / 155 builds and transitions; image-constrained deck 61 slides / 107 builds and transitions.

Shared tools: a Claude Code skill (script + style guide in, Keynote/PowerPoint out) and a video skill (voiceover/talking head + optional subtitles + style guide in; Hyperframes or Remotion video out). The skills were linked but not inspected here.

AI use disclosed: "Claude helped me package the skills I'm sharing as part of this article." and Grammarly for copy-editing.

## Cross-References

- **Corroborates**:
  - `blog-fowler-moghe-slide-principles.md` Claim 3 (wordy slides "steal the narrative"): this article repeats the point for AI-generated slides (Claim 5 above), using the same "stolen narrative" framing.
- **Contradicts**: None filed. There is a partial tension with `blog-fowler-moghe-slide-principles.md` Claim 6 (delegating slide construction to AI "may cost more effort than building from scratch"). This is conditional rather than direct: Claim 6 there concerns fine-grained snapshots whose intent is tacit and unwritten, while this article makes delegation viable by first writing the intent down as a script. Both are anecdotal and from the same author, so it reads as a conditioning variable (spec exists vs. not), not a contradiction under MINER.md §4a. No contradiction issue filed.
- **Extends**:
  - `blog-fowler-moghe-slide-principles.md` Claim 6: adds the condition under which the author now finds delegation worthwhile (a finished written narrative plus constraints).
  - `blog-fowler-moghe-need-presentation.md` Claim 3 (linear document structure reduces hallucination risk in LLM summarisation): both treat well-structured written prose as the input that makes LLM output better.
- **Novel**: Script-as-specification for AI-generated decks/videos, with two concrete decks and slide/build counts; code-based video frameworks (Hyperframes/Remotion) as an editable AI target; the "cognitive struggle" trade-off of skipping hand-construction.

## Guide Impact

- **Chapter delegation** (`delegation.md`): At most a minor illustrative example: delegate artifact creation against a human-owned written spec plus style constraints rather than from a raw document. Evidence is anecdotal (one author, one talk, no effort or quality comparison), so do not make it a rule; if cited, label it as practitioner anecdote.
- **Chapter context** (`context.md`): Optional corroborating anecdote that a finished narrative document works as the context the model designs against, and that adding explicit constraint assets (brand guide, image pack) changed output. No change recommended without stronger corroboration.
- **Slide-principles note Claim 6**: Any guide text citing that note's "AI costs more than it saves" claim should add this article's conditional counterpoint.

## Extraction Notes

- Fetched raw HTML with curl, stripped markup, and read the full article (one page, no sub-pages). Embedded Google Docs/Slides/Drive iframes (script, decks, videos) and the two linked Claude Code skills were not inspected; deck/video claims rely on the author's prose and counts.
- Quotes were copied from the stripped text; typographic apostrophes preserved.
- The article is marked "first draft" in its revision history and may change.
- Cross-referenced claim numbers were checked against the headings in the cited notes.
