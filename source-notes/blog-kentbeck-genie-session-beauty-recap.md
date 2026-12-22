---
source_url: https://newsletter.kentbeck.com/p/genie-session-recap-using-googles
source_type: blog-post
title: "Genie Session Recap: Using Google’s Antigravity to Search for Beauty"
author: Kent Beck
date_published: 2026-12-22
date_extracted: 2026-12-22
last_checked: 2026-12-22
status: current
confidence_overall: anecdotal
issue: "#5825"
---

# Genie Session Recap: Using Google's Antigravity to Search for Beauty (Kent Beck)

> Kent Beck's recap of a live session applying the "beauty" human need to a Rust B+ tree: he reports fatigue from augmented development, lists design choices he considers beautiful, and shows an "ugliest code left" prompt that led to a cleanup refactor.

## Source Context

- **Type**: blog-post (Kent Beck's *Software Design: Tidy First?* newsletter; short video-session recap, no metrics; filed via the `kent-beck` trusted feed).
- **Author credibility**: Creator of XP and TDD; see `blog-kentbeck-trust-factory.md`. Reports his own sessions, with an explicitly exploratory stance.
- **Scope**: A short written recap (the live session is a video, not read). Covers the B+ tree design points and one cleanup prompt. No code, diffs, prompts beyond one quoted question, or results data. The Rust repo is named but not linked in the body; not followed.
- **Sponsorship**: Google Antigravity sponsored the newsletter for December 2026 (the post says so) and the post ends with a sponsored Antigravity advert. Product claims from the advert are NOT extracted. The session itself used Antigravity, so the "genie" behaviour reported is from one sponsored tool.
- **Comments**: Not examined.

## Extracted Claims

### Claim 1: Augmented development can leave a developer drained, because the genie erodes what nourished hand-coding and breaks flow
- **Evidence**: Author's personal experience on one day, about a month before the post.
- **Confidence**: anecdotal
- **Quote**: "About a month ago, I finished a full day of augmented development and realized I felt drained. Numb."
- **Our assessment**: A single-person report, but from a heavy practitioner, and consistent with the flow note. It frames fatigue as a tool-design problem, not a discipline problem.

### Claim 2: Slow responses are long enough to break flow and invite multitasking, which costs both energy and output
- **Evidence**: Assertion from experience; no measurement.
- **Confidence**: anecdotal
- **Quote**: "Meanwhile, responses take just long enough to shatter your flow, tempting you into multitasking, which is a disaster for both energy and getting anything done."
- **Our assessment**: Matches the turn-length/attention argument in `blog-kentbeck-human-need-flow.md`. The multitasking-is-a-disaster part is stated as fact without evidence.

### Claim 3: Humans are being asked to adapt to the genie's needs instead of the reverse
- **Evidence**: Framing question for the "human needs" series; no data.
- **Confidence**: anecdotal
- **Quote**: "More and more, we’re being asked to give up our human needs so the genie can get its needs met."
- **Our assessment**: A design stance, not a finding. Useful as the series' thesis; treat as a claim.

### Claim 4: Beauty in a performance-critical codebase comes from confining unsafe code to one module and forbidding it elsewhere
- **Evidence**: Author's description of his sixth iteration of a Rust B+ tree, originally one-shotted with Gemini and tuned to beat the standard library's BTreeMap. Code is not shown.
- **Confidence**: anecdotal
- **Quote**: "Quarantining all unsafe raw-pointer math into a single node module while forbidding it everywhere else"
- **Our assessment**: A sound, well-known containment idea; the useful part for the guide is that it makes agent output reviewable (one place to audit). Beck does not claim an agent-specific benefit. Unverified here (repo not examined).

### Claim 5: Fast-path leaf insertion and cache-line packing are cited as signs of a "singing" design
- **Evidence**: Description only; "19 out of 20" is Beck's figure for how often a leaf isn't full, with no measurements.
- **Confidence**: anecdotal
- **Quote**: "fast-path leaf insertions that avoid tracking parent splits the 19 out of 20 times a leaf isn’t full"
- **Our assessment**: Domain-specific design detail with little transferable guidance; mostly shows what Beck counts as beauty (nothing left to remove).

### Claim 6: A register-sized cursor wrapped in thin permission types localizes subtle boundary cases to one place
- **Evidence**: Description of the design; type names given.
- **Confidence**: anecdotal
- **Quote**: "a 5-word, register-sized RawCursor wrapped by thin permission types (LeafCursor, LeafCursorMut, OwnedLeafCursor) so five subtle boundary cases only have to be right in one place."
- **Our assessment**: Another instance of encoding invariants in types so correctness is checkable locally. Plausible and agent-friendly, but the post does not say whether the genie or Beck produced it.

### Claim 7: Asking the genie "What's the ugliest code left?" beats asking it to lecture on aesthetics, and surfaces cleanup targets humans agree with
- **Evidence**: One live-session example: the genie pointed at nested drop-guard code in `drop_nodes` and `clone_tree`; the group agreed it looked bad. No count of attempts or failures.
- **Confidence**: anecdotal
- **Quote**: "Rather than having the genie lecture us on aesthetics, we asked: “What’s the ugliest code left in this codebase?”"
- **Our assessment**: The most reusable item: a cheap, concrete prompt that turns the untested "show me 3 ugly places" idea in `blog-kentbeck-human-need-beauty.md` into a reported (n=1) use. Agreement came from a live audience of ~300, not a test or benchmark.

### Claim 8: The cleanup replaced nested inline drop guards with two small top-level primitives that rely on Rust's reverse drop order
- **Evidence**: Author's summary; committed and pushed. No diff or test results shown.
- **Confidence**: anecdotal
- **Quote**: "replaced the nesting with two small top-level primitives that let Rust’s reverse drop order handle the sequencing"
- **Our assessment**: A concrete outcome, but not verified, and no mention of tests guarding the refactor (a B+ tree with sharp invariants would normally need them). Do not generalize.

### Claim 9: The current genie can simulate a future tool environment, so it is the fastest way to prototype it
- **Evidence**: Assertion; the session itself is the example.
- **Confidence**: anecdotal
- **Quote**: "Since the fastest way to prototype a future environment is to get the current genie to simulate it"
- **Our assessment**: A method claim (prompt the current tool to act as the imagined one). Reasonable, unvalidated. Note it was made in a sponsored post about an IDE.

## Concrete Artifacts

Source: Beck, "Genie Session Recap" (2026-12-22), verbatim prompt:

```
What’s the ugliest code left in this codebase?
```

Source: same post, types named in the B+ tree design: `RawCursor`, `LeafCursor`, `LeafCursorMut`, `OwnedLeafCursor`; functions flagged as ugly: `drop_nodes`, `clone_tree`.

## Cross-References

- **Corroborates**: `blog-kentbeck-human-need-flow.md` (Claim 3 there: loss of flow is a real cost of agentic coding; this post's Claim 2 repeats the experience).
- **Contradicts**: None filed.
- **Extends**: `blog-kentbeck-human-need-beauty.md`. That essay (Claim 5) listed untested ideas such as showing ugly places in the code; this recap reports one being tried in a live session (n=1). Also same series as `blog-kentbeck-human-need-mastery.md`.
- **Novel**: The "ugliest code left" prompt with a reported result; the B+ tree design points as Beck's examples of beauty.

## Guide Impact

- **interactive-sessions.md**: Could add "ask the agent for the ugliest code left" as a cleanup-targeting prompt, labelled as a single practitioner's session (Claim 7).
- **principles.md**: If fatigue from augmented development is discussed, cite Claims 1-3 as an anecdotal practitioner report, together with the flow note.
- No chapter should present any claim here as validated; no metrics exist.

## Extraction Notes

- Raw page HTML was fetched with curl and tags stripped; quotes are copied from that text with smart apostrophes preserved. The short post was read in full.
- The video itself and the linked Rust repo were not viewed. The sponsored advert at the end was ignored for claims.
- Low novelty beyond the cleanup prompt; kept thin by design.
