---
source_url: https://lucumr.pocoo.org/2027/1/1/agents-dont-hallucinate/
source_type: blog-post
title: "Agents Don’t Hallucinate"
author: Armin Ronacher
date_published: 2027-01-01
date_extracted: 2027-01-02
last_checked: 2027-01-02
status: current
confidence_overall: anecdotal
issue: "#5981"
---

# Agents Don’t Hallucinate

> Ronacher argues, from one annotated reverse-engineering session, that agents with feedback tools can learn a completely novel compiled language from its compiler binary alone, and that in an agent loop hallucinations are wasted tokens rather than blockers.

## Source Context

- **Type**: blog-post (lucumr.pocoo.org; first-person practitioner post with embedded session transcripts; published 2027-01-01)
- **Author credibility**: Armin Ronacher created Flask/Jinja2 and the Pi coding agent; `trusted-feed` author in this repo. He designed the experiment and the toy language himself, so he controls both the test and the reporting.
- **Scope**: The "LLMs are good at in-context learning" stance, a worked compiler-to-documentation-to-programs experiment (Claude Opus 5.6 in pi; DeepSeek V4.1 Flash reportedly also succeeds), why error feedback makes hallucination cheap, and a security aside. Does NOT cover: metrics, repeat-run statistics, cost/token counts, or an explicit "not tested" list. The session transcripts are JavaScript-rendered viewers and were not readable in the extraction; only the article text was read.

## Extracted Claims

### Claim 1: "LLMs are bad at X" is a weak default; a better prior is that LLMs are good at anything that lends itself to in-context learning
- **Evidence**: Author's stated working view, backed by the experiment in Claims 2–4.
- **Confidence**: emerging
- **Quote**: "“LLMs are good at everything that lends itself to in-context learning”, which turns out to be a ton."
- **Our assessment**: Useful framing, but unfalsifiable as stated ("lends itself to" carries the weight). Treat it as a heuristic for what to test, not a capability guarantee.

### Claim 2: On current models an agent can acquire a completely novel compiled language from the compiler binary alone, and produce working examples and preliminary documentation in about five minutes
- **Evidence**: One annotated session (Claude Opus 5.6 in pi) plus a second session that writes programs from the generated LANGUAGE.md. No repeat-run counts.
- **Confidence**: anecdotal
- **Quote**: "After about five minutes of trial and error the model knows enough to write an example program and preliminary documentation."
- **Our assessment**: Plausible and concrete, but one author-built toy language on an author-chosen trajectory. The language borrows from existing languages (the author says it "does not map cleanly onto any one in particular"), so transfer from pretraining is still doing much of the work.

### Claim 3: The method is a probe-and-narrow loop: read `--help`, dump strings/symbols, guess syntax, then use each compiler error to narrow the search, using scripts that batch many tiny programs
- **Evidence**: Step-by-step description; the callback-binding search tried `let x <- f();`, `let x = <- f(); ` and `let (x) = f();`, then a script that tried tokens in different positions and grouped errors, surfacing `let fn (`.
- **Confidence**: anecdotal
- **Quote**: "Every error it encountered, it utilized to narrow down the search."
- **Our assessment**: The most transferable part. It is a general recipe: give the agent a fast, cheap, error-rich oracle and let it write its own batch-testing harness. (The triage comment mentioned ~120 probe programs; that figure is not in the article text and is not claimed here.)

### Claim 4: Inspecting the binary leaks a lot (keywords, error messages, embedded stdlib source), but the experiment still works, just slower, when the stdlib source and doc strings are hidden
- **Evidence**: Postscript: a second pair of sessions against a compiler with the stdlib encoded and no doc strings.
- **Confidence**: anecdotal
- **Quote**: "I also ran the same experiment with a compiler that hides all of that and it succeeds as well but takes a bit longer but equally successful."
- **Our assessment**: Important qualifier: the headline five-minute result was the easy variant, chosen "because it’s nicer to read" per the author. The hard variant's time was not quantified.

### Claim 5: The result is reproducible across models, with different trajectories
- **Evidence**: Author states DeepSeek V4.1 Flash does well too; no transcript or numbers are given in the text.
- **Confidence**: anecdotal
- **Quote**: "It takes a very different trajectory but it also completes in about the same amount of time with an initial documentation and also successfully builds programs with it."
- **Our assessment**: Cross-model replication by the same author, unverified. A cheap-model success would matter for cost-sensitive setups, but it needs independent confirmation.

### Claim 6: Reverse-engineered documentation is imprecise in exactly the places where nothing pushed back
- **Evidence**: The first doc claimed `unit` has no literal; a later program showed `()` works. Every complete program in the docs compiles, but the docs were "somewhat imprecise" and left open questions.
- **Confidence**: anecdotal
- **Quote**: "What survives is what nothing pushed back on, like the claim about unit."
- **Our assessment**: Strong, practical insight: verification coverage, not model confidence, determines which errors survive. Generated docs need a second, program-writing pass to correct themselves, as the author did.

### Claim 7: In an agent loop, hallucinations are mostly wasted tokens, and for unknown problems some "making things up" is beneficial
- **Evidence**: The wrong callback bindings were invented guesses whose rejection led to the correct one.
- **Confidence**: emerging
- **Quote**: "In a loop, hallucinations are better thought of as potentially wasted tokens while solving a problem, and not an issue that prevents a solution from being found."
- **Our assessment**: True where the environment provides a reliable rejection signal (Claim 8). It fails where wrong guesses are accepted silently (e.g., unchecked prose, side-effecting actions), which the author only hints at via Claim 6.

### Claim 8: What makes it work is good error messages and validators (interpreters, strict-format validators, formal verification such as Lean)
- **Evidence**: Author's explanation of the experiment; no comparison against poor-error-message toolchains.
- **Confidence**: emerging
- **Quote**: "What makes this work is good error messages."
- **Our assessment**: Consistent with the guide's verification-first stance. The untested corollary is that poor or misleading diagnostics would degrade the result.

### Claim 9: Being less descriptive up front and relying on errors from bad tool calls is a form of progressive disclosure that saves tokens
- **Evidence**: Argument from the experiment; no token measurements.
- **Confidence**: anecdotal
- **Quote**: "Errors from bad tool calls are a great way to put progressive disclosure of capabilities into agents without having to waste tokens upfront describing every possible scenario, even if those might not matter at all for some tasks."
- **Our assessment**: Interesting and somewhat counter to "document everything in context" advice, but only supported where errors are informative and retries are cheap. Risky for destructive or slow tools.

### Claim 10: Engineers should test what agents can do rather than assume "LLMs can’t do that", and retry things that failed a year ago
- **Evidence**: Opinion drawn from the experiment.
- **Confidence**: emerging
- **Quote**: "“LLMs can’t do that” is not a default position one should have."
- **Our assessment**: Reasonable, actionable advice; consistent with fast model improvement, though a single success is weak evidence for any particular task.

### Claim 11: The same reverse-engineering ability makes agents effective against proprietary systems they can only probe from outside
- **Evidence**: Extrapolation from the binary-only experiment; no security case study.
- **Confidence**: anecdotal
- **Quote**: "They don’t just work well understanding Open Source code that is in their training set but also proprietary systems that they can only poke at from the outside, even without source access as demonstrated in the example above."
- **Our assessment**: Plausible extrapolation, not demonstrated on a real target. Worth a threat-model note: obscurity and binary-only distribution provide less protection.

## Concrete Artifacts

Toy-language snippet from the post (author's own language, shown to illustrate what the model "was up against"):

```
// An operation: it has no body, the caller's scope provides one.
let log: fn(str) -> unit;

let with_book = fn(use: fn(Book) -> i64) -> i64 {
    use(Entry("Ada", "101", Entry("Lin", "102", Empty)))
};

let main = fn() -> i64 {
    // The rest of the block becomes the callback passed to with_book.
    let fn(book: Book) -> i64 = with_book();
    ...
};
```

Method/workflow as described (paraphrased in our words, not a quote): (1) one agent builds the language and compiler; (2) a second session gets only the binary; (3) `--help`, strings/symbols dump; (4) guess syntax, batch-test tokens, group errors; (5) write probe scripts over tiny programs; (6) emit LANGUAGE.md; (7) a third session writes programs from LANGUAGE.md and fixes the doc.

## Cross-References

- **Corroborates**: `blog-ronacher-a-language-for-nobody.md` (Claim 6: existing implementations act as oracles agents hillclimb against, the same feedback-oracle mechanism as here).
- **Contradicts**: none filed. The post frames hallucination as low-cost in loops, whereas `blog-simonwillison-turnbull-hallucinate-classify.md` (Claims 1–2) deliberately uses hallucination plus embedding resolution as a technique; those agree in spirit (invented output is fine when an external check grounds it), so this is not a contradiction.
- **Extends**: `blog-simonwillison-turnbull-hallucinate-classify.md` (hallucination is useful when followed by external grounding; here the grounding is compiler errors).
- **Novel**: A worked, transcript-backed example of binary-only language acquisition; the "what survives is what nothing pushed back on" failure mode of self-generated docs; errors-as-progressive-disclosure as a token-saving design choice.

## Guide Impact

- **Chapter `guide/verification.md`**: Add the point that cheap, informative error feedback is what makes agent hallucination harmless, and that unverified claims (e.g., in generated docs) are what persist. Cite this note as anecdotal.
- **Chapter `guide/context.md`**: Qualify "put everything in context" advice with the progressive-disclosure-via-errors option (Claim 9), flagged as untested for destructive or slow tools.
- **Chapter on trust/skepticism of capability claims (placement to be confirmed by Smith)**: Recommend "test, don't assume" for "LLMs are bad at X" claims, with this single-session experiment as an illustrative, not statistical, example.

## Extraction Notes

- Read the full article text (fetched raw HTML and stripped markup). The four embedded session viewers require JavaScript and were not read; claims about sessions rely on the author's prose.
- The triage comment mentioned "~120 small probe programs" and the author's own "not tested" list; neither appears in the article text, so they are not extracted. The stated limits captured here are the imprecise docs (Claim 6), the hidden-stdlib variant being slower (Claim 4), and the single-author, single-session evidence.
- No contradiction issue filed; no existing claim opposes this source.
