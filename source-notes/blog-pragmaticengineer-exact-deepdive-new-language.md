---
source_url: https://newsletter.pragmaticengineer.com/p/exact-deepdive
source_type: blog-post
title: "One dev, a new language, three months: the story of Exact"
author: Gergely Orosz and Ivan Klaric (The Pragmatic Engineer)
date_published: 2026-12-15
date_extracted: 2026-12-16
last_checked: 2026-12-16
status: current
confidence_overall: anecdotal
issue: "#5660"
---

# One dev, a new language, three months: the story of Exact

> A paywalled-after-section-3 deepdive on Charlie Cheever's near-solo build of Exact (a cross-platform framework plus the Contract language), contributing the "Linked Literate Programming" pattern (specs as source), a concrete multi-machine agent fleet, and the claim that new languages are viable for agents when compiler errors are written for them.

## Source Context

- **Type**: blog-post (Pragmatic Engineer deepdive, labeled "Paid"). The free preview contains the intro, the "today we cover" list, section 1 (why a new language), section 2 (six-platform fleet) and most of section 3 (performance). The remaining sections (native-performance walkthrough, unified codebase, language design principles, "new rules" of software development) are paywalled and NOT used here.
- **Author credibility**: Gergely Orosz is a trusted corpus author (see other `blog-pragmaticengineer-*` notes). The subject, Charlie Cheever, is the Expo co-founder/CEO, early Facebook engineer and Quora cofounder. Technical claims and benchmarks originate from Cheever, relayed by the authors after "a few hours" of conversation; the article does not state independent verification.
- **Scope**: One project, one founder, self-reported productivity and benchmark figures. Covers process and tooling; the language-design principles section is behind the paywall.

## Extracted Claims

### Claim 1: Growing agent capability makes human code review less common, which makes designing a language for agents rather than humans plausible
- **Evidence**: Authority/observation by Orosz; contrasted with Chris Lattner's earlier view that readability for humans matters most. No data given in the preview.
- **Confidence**: anecdotal
- **Quote**: "Many engineering teams generate so much code today that human code review"
- **Our assessment**: Quote is a fragment (the sentence continues via a link, "is starting to become less commonplace"); the framing is the authors' premise, not a finding. Useful as a counterpoint to Lattner's quoted position: "I don’t think that optimizing for the LLM is the right thing to do at all because the [most] important thing is reading the code." Treat the disagreement as live.

### Claim 2: The "agents only work in languages they were trained on" convention is weaker than assumed; a new language can be viable
- **Evidence**: Founder's experience building Contract; reasons listed: performance (whole-stack dependency awareness), full control of the stack, agents learn by trial and error from compiler errors, and more ambitious thinking with AI.
- **Confidence**: anecdotal
- **Quote**: "Conventional wisdom states that agents are only good at the languages they’ve been trained on."
- **Our assessment**: Interesting but N=1 and founder-sourced; the article's own framing ("Charlie debunked this widely held view") is stronger than a single project supports. The mechanism (good compiler errors substitute for training data) is plausible and testable.

### Claim 3: Agents correctly interpret compiler errors, so investing in agent-readable compiler errors makes a new language adoptable
- **Evidence**: Cheever's observation; the paywalled section 6 is said to cover "Error messages become first-class citizens".
- **Confidence**: anecdotal
- **Quote**: "Charlie noticed early on that agents correctly interpret compiler errors."
- **Our assessment**: Generalizes to any tool: error output is agent-facing UX. Consistent with feedback-loop/verification themes. No measurements shown.

### Claim 4: A single developer built a compiler/runtime-scale project in months that previously took teams years
- **Evidence**: Comparison to Kotlin ("two years ... with a small team"); timeline Jan 2026 (kernel, weekends) → ~Jun v1 (dropped React for Contract) → Sep v2 (Rust + Contract rewrite from scratch) → Nov public pre-alpha → Dec v3 (own JS engine replacing Hermes).
- **Confidence**: anecdotal
- **Quote**: "In all, Exact was rewritten from scratch between September and November."
- **Our assessment**: Strong evidence of repeated whole-system rewrites being cheap, which changes the economics of "plan upfront". Self-reported; quality/adoption not yet demonstrated (pre-alpha).

### Claim 5: Linked Literate Programming (LLP): ~2,000 cross-linked markdown docs define the system, and code links to them
- **Evidence**: Document categories (research notes, RFCs, specs, explainers, plans, principles), example LLP 1197 (RFC on Windows problems with decisions D1-D4 referenced in source code), tooling linking code↔LLP and LLP↔LLP so agents discover docs without loading all of them.
- **Confidence**: anecdotal
- **Quote**: "LLP supports tooling for linking code to LLPs, and LLPs to each other, so that agents can discover documentation as they go, without having to load all 2,000 into their context upfront."
- **Our assessment**: The most novel pattern: progressive disclosure via links from code to decision docs. The article itself notes it resembles pre-AI RFC/planning docs. We cannot inspect the repo's doc quality from the preview.

### Claim 6: Specs, not code, are the source of the system and enable from-scratch regeneration
- **Evidence**: Cheever's rewrite of Exact 2 in a couple of months; he prefers well-described issues over PRs from outside contributors because agents implement them.
- **Confidence**: anecdotal
- **Quote**: "The specs – the LLP docs – are the actual source code of Exact!"
- **Our assessment**: Directly opposes the Thoughtworks position (see Cross-Reference; contradiction #5665). Mitigating detail from the article: RFCs "are revised when implementation hits problems", so specs are not frozen upfront.

### Claim 7: Agents make ~100x more changes than a single engineer, shown by commit volume
- **Evidence**: 5,600 commits in November, circa 180 per day, 75% by Cheever. (Intro text elsewhere says "over 5,000".)
- **Confidence**: anecdotal
- **Quote**: "Agents can do~100x more changes within such a setup than a single engineer, Charlie told us."
- **Our assessment**: Commits are an activity metric, not outcome; "100x" is the founder's estimate. Quote retains the source's missing space.

### Claim 8: A heterogeneous machine fleet with agent-driven load balancing provides cross-platform verification
- **Evidence**: 19 machines (Macs, Linux mini PCs, Hetzner boxes, Windows) plus physical iOS/Android devices including an iPhone 12; Tailscale + SSH; a single Dropbox file lists machines, strength scores and capabilities; agents pick machines and avoid loaded ones for benchmarks.
- **Confidence**: anecdotal
- **Quote**: "Machine load balancing is delegated directly to agents by simply telling the agent: “use the fleet if you want”."
- **Our assessment**: Concrete, reproducible verification-infrastructure pattern; low-tech coordination (one shared file) is notable.

### Claim 9: Work tracking can be plain markdown issue files, with a multi-model orchestrator/implementer/reviewer split
- **Evidence**: Issues as markdown in an `issues` dir moved to `closed` on completion; Fable 5.2 or Opus 5.5 orchestrate, Codex models write code, Codex plus a second model do review with two "pedantic reviewers" for foundational code; harnesses Claude Code, Codex, Antigravity.
- **Confidence**: anecdotal
- **Quote**: "Charlie tracks work through issues organized as markdown files in a directory called issues on GitHub."
- **Our assessment**: Corroborates cross-model adversarial review (cf. Bun note). Cheever himself says his setup is "definitely suboptimal".

### Claim 10: AI-generated cross-platform code may remove the performance penalty of cross-platform frameworks
- **Evidence**: Founder's benchmarks on scrolling (FPS, late frames/sec, worst frame time): faster than SwiftUI, near UIKit; comparable to Jetpack Compose on Android. Video, not independently replicated.
- **Confidence**: anecdotal
- **Quote**: "Exact is faster than SwiftUI and nearly identical to UIKit in performance terms"
- **Our assessment**: Self-reported on one scenario (scrolling); pre-alpha. Do not cite as general evidence. Out of scope for most guide chapters.

## Concrete Artifacts

```
LLP document categories (source: section 1, "Literate programming"):
- Research notes: record AI conversations and decisions, plus benchmarks
- RFCs: design proposals iterated with agents; different models can review them
- Specs: rules that agents must follow (often child of an accepted RFC)
- Explainers: teaching material for a subsystem; every LLP system starts with a root explainer
- Plans: step-by-step implementation plan
- Principles: cross-cutting concerns or past experiments
```

```
Fleet (source: section 2): 2 Mac Studios, 2 Mac Mini M5s, 2 Mac Mini M4s, 5 MacBooks;
2 Linux mini PCs + 3 Hetzner Linux boxes; 3 Windows machines; physical iOS/Android devices.
Tailscale + SSH; one Dropbox file lists machines, strength scores, capabilities.
```

```
Timeline: Jan 2026 experiments -> ~Jun v1 (Contract) -> Sep v2 (Rust+Contract rewrite)
-> Nov public pre-alpha (5,600 commits, ~180/day, 75% Cheever) -> Dec v3 (own JS engine)
```

## Cross-References

- **Corroborates**: `blog-pragmaticengineer-bun-rust-rewrite.md` Claim 7 (adversarial multi-instance review, here two pedantic reviewers across models) and Claim 9 (one-engineer effort with heavy agent leverage); `blog-addyosmani-software-factories-light-dark.md` for the factory/orchestrator framing.
- **Contradicts:** `blog-thoughtworks-servile-design-code-for-humans.md` Claims 7 and 9 (a precise-enough spec is code in a worse language; spec-as-complete-design is "Waterfall") vs. Claim 6 here. Filed as contradiction issue #5665; no verdict is taken in this note. Also Lattner's quoted view (Claim 1) opposes designing languages for LLMs, though that is a quote within this source.
- **Extends**: `blog-pragmaticengineer-orosz-gill-software-factories-code-review.md` and `blog-pragmaticengineer-orosz-code-review-approaches.md` (code review becoming less common) with a concrete case.
- **Novel**: LLP (code-linked, progressively disclosed spec docs); agent-facing compiler errors as a substitute for training data; agent-managed heterogeneous device fleet; markdown-file issue tracking for agents.

## Guide Impact

- **software-factories**: Add LLP as a case study of specs-as-source with from-scratch regeneration, marked `[anecdotal]` and `**Debated:**` against the Thoughtworks note (#5665).
- **verification**: Add the multi-OS/physical-device fleet with an agent-readable capability file as an example of verification infrastructure.
- **principles**: Possible principle: write tool/compiler errors for agent consumption. Needs corroboration before promotion.
- **economics**: Cheap repeated rewrites (Exact 1→2→3 in ~9 months) as evidence against big upfront planning; pair with Bun rewrite cost data.

## Extraction Notes

- Fetched the page HTML directly; the preview text through the start of section 3 and the table of contents were read verbatim. The paywall begins after section 3 ("Native performance..."), so sections 4-7 (language design principles, "new rules") were not read and no claims come from them.
- All quotes were copied from the preview text; Claim 1's quote is deliberately a contiguous fragment.
- Headline figures (100x, native-equivalent performance) are self-reported by the founder.
- Linked pages (LLP examples, GitHub repo, benchmark video) were not followed.
