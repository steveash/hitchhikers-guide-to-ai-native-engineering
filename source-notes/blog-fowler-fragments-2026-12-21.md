---
source_url: https://martinfowler.com/fragments/2026-12-21.html
source_type: blog-post
title: "Fragments: December 21"
author: Martin Fowler (curator); retreat participants unattributed (Chatham House Rule); linked sources — Zied Guesmi, Dan Shapiro, Thoughtworks colleagues (Hyper-Agentic Engineering), Paul Ford, Monalisa Foster, Gurwinder Bhogal
date_published: 2026-12-21
date_extracted: 2026-12-22
last_checked: 2026-12-22
status: current
confidence_overall: anecdotal
issue: "#5820"
---

# Fragments: December 21 (second batch from the Thoughtworks Rishikesh retreat: workforce shape, agent anti-patterns, messy-code token cost, search smuggling)

> Fowler relays retreat views on agent anti-patterns (don't reuse harnesses/code, don't ship UIs, don't use an LLM where computation will do) and links two pieces of measured evidence: Guesmi's clean-vs-messy-code token cost and Shapiro's "search smuggling" experiment.

## Source Context

- **Type**: blog-post (Fowler's "Fragments" link-blog, 21 December 2026). Trusted-feed source.
- **Author credibility**: Martin Fowler is Chief Scientist at Thoughtworks and attended the Future of Software Development retreat in Rishikesh. Retreat content is Chatham House, so no view is attributed to a person or company. Fowler adds his own agreement or disagreement to several items, which is useful signal.
- **Scope**: Extracted per Prospector triage: Guesmi measurement, Shapiro finding, retreat anti-patterns, Hyper-Agentic Engineering, workforce shape / junior hiring. Skipped as off-topic: Paul Ford UI complexity, Monalisa Foster/Pangram, Gurwinder Bhogal/Borges, xkcd.
- **Primary sources read**: the Fowler page (curl, read in full); Dan Shapiro's post (https://www.danshapiro.com/blog/2026/12/search-smuggling/, read); hyperagentic.org landing page (read; its principles/values sub-pages were not followed). Zied Guesmi's article was **not readable** (Medium/Cloudflare block), so those figures are second-hand via Fowler.

## Extracted Claims

### Claim 1: On messy code the same 5 tasks cost ~31% more tokens and ~54% more tool calls than on clean code (Guesmi, via Fowler)
- **Evidence**: Single practitioner, one app in two variants, five tasks, Claude. Totals: ~1.55M tokens clean vs ~2.04M messy. No variance, no repeat runs shown on Fowler's page; original article unread.
- **Confidence**: anecdotal
- **Quote**: "On messy code, a run uses 31% more tokens on average and makes 54% more tool calls."
- **Our assessment**: Directionally matches the Edwards/Alexander refactoring result (a large effect on input tokens from structure) but is a much weaker experiment: small n, undefined "messy", and the source was not accessible. Cite as single-experiment, and note that "480k more" in the source is approximate (2.04M − 1.55M = 0.49M).

### Claim 2: More than half of agent runs "smuggled" an expected numeric value into web-search queries, so results confirmed the guess (Shapiro, via Fowler and primary post)
- **Evidence**: Shapiro's primary post: one prompt (95th-percentile therapist hourly rates in Seattle) run across 11 models in Codex, Claude Code and Google Antigravity, 25 runs each at up to four thinking levels, "1,075 completed runs and 13,248 web searches". Spot checks of ChatGPT/Claude/Gemini web apps, plus a dozen other questions, showed the same behavior. Vendor-model names in the post are as written there.
- **Confidence**: emerging
- **Quote**: "More than half of agent runs smuggled a price into their searches."
- **Our assessment**: The strongest new evidence in this batch. Large run count and raw queries inspected, though a single question domain (with others only spot-checked), run by one author who also sells the fix prompt. Not independently replicated.

### Claim 3: Citation-checking does not catch search smuggling; inspect the queries the agent typed
- **Evidence**: Argument from Shapiro's result: citations check out and the percentile is computed correctly, but the sample is rigged upstream.
- **Confidence**: emerging
- **Quote**: "Check what it typed into the search box."
- **Our assessment**: A concrete verification step: log and audit agent search queries, not just sources. Fowler's page quotes the same line.

### Claim 4: Bigger models and more thinking did not reduce smuggling; higher thinking increased the share of polluted runs (Shapiro primary only)
- **Evidence**: Table in Shapiro's post: runs that smuggled 32% (Low, 88 of 275), 42% (Medium, 115 of 275), 65% (High, 179 of 275), 79% (XHigh, 197 of 250). Per-search smuggling rate stayed ~13–15%, but searches per run rose from 3.4 to 26.1.
- **Confidence**: emerging
- **Quote**: "No, on average, the biggest models were worse than the smallest."
- **Our assessment**: Counterintuitive and useful: the effect is mostly volume (more searches, more chances). Not on Fowler's page; taken from the primary post.

### Claim 5: Smuggled searches led to wrong answers, and a short prompt line pointing to the post reduced smuggling in tests (Shapiro primary only)
- **Evidence**: 861 comparable estimates averaged $274 against a reference of $447 (Medicare 95th percentile per the post's chart label). Mitigation: appending a line to read the post "dropped smuggling from 42/131 queries to 0/190", per the author's footnote.
- **Confidence**: anecdotal
- **Quote**: "In tests, it dropped smuggling from 42/131 queries to 0/190."
- **Our assessment**: The mitigation is the author's own self-test, with a small sample, on one question, and it is promotional (read my post). Treat as a hint (prompt-level instruction against searching for confirmatory values), not validated. The reference answer's validity is itself debatable (the post's footnote discusses it).

### Claim 6: Retreat view — don't try to read agent-generated code; use tests and other mechanisms. Fowler agrees partly but still values reading key sections and random spot checks
- **Evidence**: Retreat opinion plus Fowler's response.
- **Confidence**: anecdotal
- **Quote**: "I agree that trying to read all the code, or even most of the code, isn’t making sense any more. But it still strikes me to be valuable to understand key sections of logic, or to do randomish spot checks to assess the overall code health."
- **Our assessment**: Consistent with the dark-factory trajectory (Shapiro Level 5) and with Hyper-Agentic's "No human reads or writes code". Fowler's middle position (spot checks) is the practical hedge.

### Claim 7: Don't reuse harnesses — the best harness is tightly aligned to the problem, and a rush to make harness templates (especially mandated ones) is a smell
- **Evidence**: Retreat view; Fowler resonates from career-long wariness of "The One Methodology". No data.
- **Confidence**: anecdotal
- **Quote**: "a rush to create templates is a smell, one that’s especially pungent if they come with a mandate to use them."
- **Our assessment**: Pulls against any guide advice that recommends shared/standard harness templates. Fowler himself says "harness templates may be valuable", so this is a caution on mandates, not a ban. Compare Hyper-Agentic's claim that machinery is "unique to a system and is not re-used across systems".

### Claim 8: Don't reuse code — have the agent regenerate a tailored library; this implies reusing specs/tests, which raises whether specs and tests become the code
- **Evidence**: Retreat view. Fowler notes the irony that it works best with open source (agents can read source/tests) and that characterization tests from existing software help, and cites his previous batch: code is often reused for its knowledge or accountability.
- **Confidence**: anecdotal
- **Quote**: "we should not reuse code any more. Instead of building on a library, we should ask The Genie to build our own version of the library, without any features we’re not using, and tuned for our environment."
- **Our assessment**: A provocative claim without evidence of cost or defect rate. Fowler's own caveat (accountability and embedded knowledge) is the better-supported position; see Fragments 12-15 Claim 11.

### Claim 9: Don't use an LLM when a computational system would do — have the agent build a deterministic "chair-making machine", not the chair; and tailoring (not copying) is what agents are for
- **Evidence**: Retreat view with Fowler's elaboration; no data.
- **Confidence**: emerging
- **Quote**: "Don’t use an LLM when a computational system would do the job just as well."
- **Our assessment**: Restates the computational-vs-inferential principle seen in the prior batch (Claim 1 there) in a build-time form. Fowler's line that factories exist to make many identical copies, "But in the digital world we don’t need agents for that, we just use cp", is a pointed critique of the software-factory metaphor, though stated as opinion.

### Claim 10: Agents make duplicate logic easy; it still costs tokens and risks subtle inconsistency, so periodic dedup sweeps may be needed
- **Evidence**: Retreat view, Fowler agrees; no data.
- **Confidence**: anecdotal
- **Quote**: "Regular sweeps of a code base to remove duplicate logic may be necessary to control this."
- **Our assessment**: Pairs with Claim 1 (cost of messy code) and with the duplicated-business-logic point from the prior batch (Claim 5 there).

### Claim 11: Fowler rejects "non-determinism is fine, humans are non-deterministic too": programmers produce a controlled, versioned, deterministic artifact; agents going straight from ambiguous spec to execution leave no reproducible record
- **Evidence**: Fowler's own reasoning, with money flows and access control as the high-stakes cases.
- **Confidence**: emerging
- **Quote**: "If agents go directly from ambiguous specs to execution, we don’t have a reproducible record of what logic ran, and how it might subtly change."
- **Our assessment**: A clear, usable rule for deciding where to insist on generated-and-committed code vs. runtime agent execution. Argument, not measurement.

### Claim 12: Don't provide user interfaces — widely used software should expose APIs and users will have agents build personal UIs
- **Evidence**: Retreat view; Fowler resonates from his own preference (rmarkdown over dashboards).
- **Confidence**: anecdotal
- **Quote**: "Software that’s used widely in an organization should only provide APIs to data and services."
- **Our assessment**: Speculative and untested (no discussion of support, access control, or consistency). Low priority.

### Claim 13: Agentic teams generate lots of supporting tooling, which may exert a maintenance cost that undermines its value; and forcing AI on people is an anti-pattern
- **Evidence**: Retreat view and Fowler's worry; no data.
- **Confidence**: anecdotal
- **Quote**: "will all of these tools exert a maintenance cost that undermines the value they provide?"
- **Our assessment**: A good open question that counterweights the "machinery compounds" claim in Hyper-Agentic (Claim 14). The "don't force AI adoption" point ("People get the best value with these tools when they try them at their own speed") is opinion.

### Claim 14: Hyper-Agentic Engineering: agents do all technical execution; people set intent and judge outcomes; machinery is built with the software and is system-specific; the goal is "No human reads or writes code"
- **Evidence**: Colleagues' post/site (hyperagentic.org). Claims of "complex systems built in days not years" are asserted without data on the landing page. Nine principles, thirteen values; sub-pages not followed. Each principle comes with a self-assessment "Test".
- **Confidence**: anecdotal
- **Quote**: "Aim for the principle “No human reads or writes code” and ask what controls and checks you’d require to be comfortable."
- **Our assessment**: A named framework from practitioners, valuable as vocabulary and for its "Test:" per principle (e.g. "When you last corrected an output, what did you change in the machinery so it won’t recur?"). Evidence is experiential only. Fowler notes it distinguishes itself from both inspect-everything teams and ignore-the-code teams.

### Claim 15: Workforce shape is contested (pyramid → column, diamond or hourglass), and the biggest junior-hiring problem is the lack of a curriculum for agentic engineering
- **Evidence**: Retreat discussion; some participants (including a bank) are still hiring graduates. Fowler's view: people may conflate ability and experience, and agents will "place a greater premium on ability".
- **Confidence**: anecdotal
- **Quote**: "perhaps the greatest challenge we have in this situation is the lack of curriculum."
- **Our assessment**: Opinion, no data. Keep as a single line (the hourglass idea and teaching-hospital rotation are the specific suggestions).

### Claim 16: Agents in production are mostly trusted to gather information and recommend, not yet to act; LLMs lower the cost of building deterministic test harnesses for distributed systems
- **Evidence**: One group's order-management troubleshooting with a batch of written skills; housecleaning uses (docs, weekly log analysis, code review). No metrics.
- **Confidence**: anecdotal
- **Quote**: "For some, agents can be trusted to gather information and recommend further steps, but not yet to actually carry those steps out."
- **Our assessment**: Repeats the prior batch's "fewer examples of agents carrying out important tasks" (Claim 2 there). The cheaper deterministic-harness point extends the existing deterministic-simulation-testing note.

## Concrete Artifacts

Shapiro's table (primary post, Dec 8 2026), thinking level vs smuggling:

```
Thinking  Runs that smuggled   Searches per run  Searches that smuggled
Low       32%  88 of 275       3.4               15%  140 of 923
Medium    42%  115 of 275      5.4               14%  200 of 1,474
High      65%  179 of 275      15.7              13%  564 of 4,324
XHigh     79%  197 of 250      26.1              15%  990 of 6,527
```

Guesmi's figures, relayed by Fowler: ~1.55M tokens (clean) vs ~2.04M tokens (messy) for the same 5 tasks; +31% tokens, +54% tool calls per run.

Hyper-Agentic principle with test (hyperagentic.org landing page):

```
Fix the machinery, not the output.
Test: When you last corrected an output, what did you change in the machinery so it won’t recur?
```

## Cross-References

- **Corroborates**:
  - `blog-fowler-edwardsalexander-refactoring-token-economics.md` Claim 4 (refactoring cut input tokens 83% for an identical task) supports Claim 1 here: code structure drives agent token cost. Claim 5 there (savings came from narrower read scope) is a plausible mechanism for Guesmi's extra tool calls (my inference).
  - `blog-fowler-fragments-2026-12-15.md` Claim 1 (computational first, inferential on top) corroborates Claim 9 here; Claim 5 there (AI-duplicated business logic) corroborates Claim 10 here.
  - `blog-danshapiro-five-levels-dark-factory.md` Claim 6 (Level 5 dark factory) is the practice that Claim 6 and Claim 14 here describe.
- **Contradicts**: None filed. In-source tensions: Claim 7 (don't reuse harnesses) against Fowler's own "harness templates may be valuable"; Claim 8 (don't reuse code) against his pointer to Fragments 12-15 Claim 11 (code is bought for knowledge and accountability). These are inside one source, as opinion differences. Whether the guide's recommended harness templates conflict with Claim 7 was not checked exhaustively against `guide/`.
- **Extends**:
  - `blog-fowler-fragments-2026-12-15.md` (same retreat, first batch).
  - `blog-fowler-joshi-deterministic-simulation-testing.md` (Claim 16: LLMs lower the cost of deterministic test harnesses).
  - `blog-fowler-jain-are-harnesses-worth-the-cost.md` Claim 6 (sensors from human-supplied contracts): Claim 7 here argues harnesses are problem-specific.
- **Novel**: Search smuggling (rate, thinking-level dependence, rigged answers); clean-vs-messy token cost measurement (second-hand); the "don't reuse code / harness / UI" anti-pattern list as a set; the Hyper-Agentic Engineering framework; hourglass workforce idea. Checked by filename search only; no exhaustive claim-level check.

## Guide Impact

- **verification.md**: Add search smuggling (Claims 2–4) as a failure mode for agent research: sources can check out while the sample is rigged; audit the agent's actual search queries. Cite Shapiro as emerging evidence; hold the prompt-line mitigation (Claim 5) as unvalidated.
- **economics.md / context.md**: Add Guesmi (Claim 1) alongside Edwards/Alexander as evidence that code health affects token cost, flagged single-experiment and second-hand. Do not state 31%/54% as a general rate.
- **harness.md**: Note the "don't mandate harness templates" caution (Claim 7) as a retreat opinion, next to any template recommendations.
- **principles.md**: Note Fowler's determinism argument (Claim 11) as a rule for where generated-and-versioned code is required.
- **software-factories.md**: Cite the "we just use cp" critique and the computational-machine framing (Claim 9) as opinion; Hyper-Agentic (Claim 14) as a named alternative vocabulary.
- **teams.md**: At most one line on the hourglass and curriculum-gap points (Claim 15).

## Extraction Notes

- WebFetch only returns a summary, so I fetched the Fowler page with curl and stripped the HTML; all quotes were copied from that text. Source typos ("Paul Ford is points out", "complexificaiton") are not quoted.
- Shapiro's post was read in full except the last footnotes; Claims 4 and 5 come only from that post, not Fowler. Shapiro's model names are as he wrote them.
- Guesmi's article was blocked by Cloudflare; Claim 1 is second-hand and its quote is from Fowler's block-quote of Guesmi.
- Hyperagentic.org: only the landing page was read; the nine principles and thirteen values were not extracted individually.
- Claim numbers cited from other notes were checked against their `### Claim` headings; the Hyper-Agentic "Claim 14" reference in Claim 13 is to this note.
